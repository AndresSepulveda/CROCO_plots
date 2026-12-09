#!/usr/bin/env python3
"""Convert CROCO NetCDF output to a Zarr store laid out for the CROCO 4D Viewer.

Copyright © 2026 Andrés Sepúlveda. All rights reserved.

Each time-dependent variable is stored with one chunk per time step (all levels
and the whole grid), compressed with zlib, so the viewer downloads exactly one
compressed chunk per variable and step. Static variables (grid, s-coordinate)
are stored whole. Metadata are consolidated (.zmetadata), so the viewer opens
the store with a single request. Zarr format 2 is written for the widest
compatibility; the viewer also reads Zarr format 3.

Requires: xarray, zarr, numcodecs, netCDF4; dask recommended for large files
    (pip install xarray zarr numcodecs netCDF4 dask)

Usage:
    python3 croco_to_zarr.py croco_his.nc croco_his.zarr
    python3 croco_to_zarr.py croco_his.nc croco_his.zarr --grid croco_grd.nc
    python3 croco_to_zarr.py croco_his.nc croco_his.zarr --vars temp salt u v w zeta
    python3 croco_to_zarr.py croco_his_*.nc croco_his.zarr          # several files along time
    python3 croco_to_zarr.py croco_blk.nc croco_blk.zarr             # forcing files work too

Then serve the folder that holds index.html and the store:
    python3 serve_croco.py /path/to/folder
and open  http://SERVER:8000/index.html?file=croco_his.zarr
"""
import argparse
import glob
import inspect
import os
import shutil
import sys

import numcodecs
import numpy as np
import xarray as xr

GRID_VARS = ["h", "mask_rho", "lon_rho", "lat_rho", "x_rho", "y_rho", "pm", "pn", "angle", "f"]
SCOORD_VARS = ["Cs_r", "Cs_w", "sc_r", "sc_w", "hc", "Vtransform", "Vstretching", "theta_s", "theta_b"]
TIME_DIMS = ("time", "ocean_time", "bulk_time", "sms_time", "srf_time", "wnd_time", "frc_time")


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="CROCO NetCDF file(s); wildcards allowed; the last argument is the output store")
    ap.add_argument("--grid", help="grid file (croco_grd.nc) to copy h, mask_rho, coordinates and metrics from, if the output lacks them")
    ap.add_argument("--vars", nargs="+", help="time-dependent variables to keep (default: all)")
    ap.add_argument("--level", type=int, default=4, help="zlib compression level 1-9 (default 4)")
    ap.add_argument("--float64", action="store_true", help="keep double precision (default: store floats as float32)")
    ap.add_argument("--overwrite", action="store_true", help="replace the output store if it exists")
    a = ap.parse_args()
    if len(a.inputs) < 2:
        ap.error("give at least one input file and the output store")
    a.output = a.inputs.pop()
    files = []
    for pat in a.inputs:
        hits = sorted(glob.glob(pat))
        if not hits:
            ap.error(f"no file matches {pat}")
        files += hits
    a.inputs = files
    return a


def time_dim(ds):
    for d in TIME_DIMS:
        if d in ds.dims:
            return d
    unlimited = ds.encoding.get("unlimited_dims") or ()
    return next(iter(unlimited), None)


def main():
    a = parse_args()
    if os.path.exists(a.output):
        if not a.overwrite:
            sys.exit(f"{a.output} exists; use --overwrite to replace it")
        shutil.rmtree(a.output)

    opts = dict(decode_times=False, decode_timedelta=False, mask_and_scale=True)
    if len(a.inputs) == 1:
        ds = xr.open_dataset(a.inputs[0], **opts)
    else:
        first = xr.open_dataset(a.inputs[0], **opts)
        td = time_dim(first)
        first.close()
        if td is None:
            sys.exit("several input files need a time dimension to join them")
        ds = xr.open_mfdataset(a.inputs, combine="nested", concat_dim=td, data_vars="minimal",
                               coords="minimal", compat="override", **opts)

    td = time_dim(ds)

    if a.vars:
        keep = set(a.vars)
        missing = keep - set(ds.data_vars)
        if missing:
            sys.exit("not in the input: " + ", ".join(sorted(missing)))
        drop = [v for v in ds.data_vars
                if td in ds[v].dims and v not in keep and v not in (td, "ocean_time", "scrum_time", "time")
                and ds[v].ndim > 1]
        ds = ds.drop_vars(drop)

    if a.grid:
        g = xr.open_dataset(a.grid, **opts)
        for v in GRID_VARS + SCOORD_VARS:
            if v in g.variables and v not in ds.variables:
                ds[v] = g[v]
        for k, v in g.attrs.items():
            ds.attrs.setdefault(k, v)
    if "h" not in ds.variables:
        print("warning: no h in the store; the viewer will need the grid file as well (use --grid)", file=sys.stderr)

    comp = numcodecs.Zlib(level=a.level)
    import zarr
    COMP_KEY = "compressors" if int(zarr.__version__.split(".")[0]) >= 3 else "compressor"
    encoding = {}
    for name, var in ds.variables.items():
        enc = {COMP_KEY: comp}
        is_time = name in TIME_DIMS or name in ("scrum_time",) or name in ds.dims
        if var.dtype.kind == "f" and not a.float64 and not is_time:
            var = var.astype("float32")
            ds[name] = var
        if td and td in var.dims and var.ndim > 1:
            enc["chunks"] = tuple(1 if d == td else ds.sizes[d] for d in var.dims)
        else:
            enc["chunks"] = tuple(ds.sizes[d] for d in var.dims) if var.ndim else ()
        if var.dtype.kind == "f":
            enc["_FillValue"] = np.nan
        encoding[name] = enc
    for name in ds.variables:
        for k in ("chunks", "preferred_chunks", "zlib", "complevel", "shuffle", "contiguous", "chunksizes",
                  "source", "original_shape", "dtype", "_FillValue", "missing_value", "coordinates",
                  "scale_factor", "add_offset", "units_encoding", "calendar_encoding", "compressor", "compressors", "filters"):
            ds[name].encoding.pop(k, None)
    for k in list(ds.attrs):
        v = ds.attrs[k]
        if isinstance(v, np.ndarray):
            ds.attrs[k] = v.tolist()
        elif isinstance(v, np.generic):
            ds.attrs[k] = v.item()

    try:
        import dask  # noqa: F401  (streams large files one time step at a time)
        for name in list(ds.variables):
            v = ds[name]
            if td and td in v.dims and v.ndim > 1:
                ds[name] = v.chunk({d: (1 if d == td else -1) for d in v.dims})
            elif v.chunks is not None:
                ds[name] = v.chunk({d: -1 for d in v.dims})
    except ImportError:
        print("note: dask is not installed, so each variable is loaded whole into memory while writing; "
              "install dask for large files (pip install dask)", file=sys.stderr)
    kw = dict(mode="w", consolidated=True, encoding=encoding)
    params = inspect.signature(ds.to_zarr).parameters
    if "zarr_format" in params:      # xarray >= 2024.10 (zarr-python 2 or 3)
        kw["zarr_format"] = 2
    elif "zarr_version" in params:   # older xarray: format 2 is already the default
        kw["zarr_version"] = 2
    ds.to_zarr(a.output, **kw)

    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(a.output) for f in fs)
    nt = ds.sizes.get(td, 1) if td else 1
    src = sum(os.path.getsize(f) for f in a.inputs)
    print(f"wrote {a.output}: {len(ds.data_vars)} variables, {nt} time steps, "
          f"{human(size)} (inputs {human(src)})")


def human(n):
    for unit in ("bytes", "kB", "MB", "GB", "TB"):
        if n < 1000 or unit == "TB":
            return f"{n:.0f} {unit}" if unit == "bytes" else f"{n:.1f} {unit}"
        n /= 1000


if __name__ == "__main__":
    main()
