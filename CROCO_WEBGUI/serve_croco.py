#!/usr/bin/env python3
"""Serve a folder of CROCO outputs and the CROCO 4D Viewer (index.html) over HTTP.

Copyright © 2026 Andrés Sepúlveda. All rights reserved.

Supports HTTP byte-range requests, so the viewer reads only the time steps it
shows from NetCDF-3 files instead of downloading whole files.
Standard library only (Python 3.7+).

Usage:
    python3 serve_croco.py [folder] [--port 8000] [--bind 0.0.0.0]

Then open, from another computer:
    http://SERVER:8000/index.html?file=croco_his.nc
    http://SERVER:8000/index.html?file=croco_his.nc&file=croco_grd.nc
"""
import argparse
import os
import re
import shutil
from functools import partial
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

RANGE_RE = re.compile(r"bytes=(\d*)-(\d*)$")


class RangeHandler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      ".nc": "application/x-netcdf", ".nc4": "application/x-netcdf"}

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Range")
        self.send_header("Access-Control-Expose-Headers", "Content-Range, Content-Length, Accept-Ranges")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(HTTPStatus.NO_CONTENT)
        self.end_headers()

    def send_head(self):
        self._range = None
        header = self.headers.get("Range")
        path = self.translate_path(self.path)
        if not header or os.path.isdir(path):
            return super().send_head()
        m = RANGE_RE.match(header.strip())
        if not m or not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        first, last = m.groups()
        if first == "":                      # suffix range: last N bytes
            start, end = max(0, size - int(last)), size - 1
        else:
            start = int(first)
            end = min(int(last), size - 1) if last else size - 1
        if start >= size or start > end:
            self.send_response(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
            self.send_header("Content-Range", f"bytes */{size}")
            self.end_headers()
            return None
        f = open(path, "rb")
        f.seek(start)
        self._range = end - start + 1
        self.send_response(HTTPStatus.PARTIAL_CONTENT)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(self._range))
        self.end_headers()
        return f

    def copyfile(self, source, outputfile):
        if getattr(self, "_range", None) is None:
            return shutil.copyfileobj(source, outputfile)
        left = self._range
        while left > 0:
            chunk = source.read(min(1 << 20, left))
            if not chunk:
                break
            outputfile.write(chunk)
            left -= len(chunk)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default=".", help="folder with index.html and the NetCDF files")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--bind", default="0.0.0.0", help="use 127.0.0.1 to allow only SSH-tunnel access")
    a = ap.parse_args()
    folder = os.path.abspath(a.folder)
    httpd = ThreadingHTTPServer((a.bind, a.port), partial(RangeHandler, directory=folder))
    print(f"Serving {folder} on http://{a.bind}:{a.port}/  (Ctrl+C to stop)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
