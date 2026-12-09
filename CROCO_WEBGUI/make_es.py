#!/usr/bin/env python3
"""Build index_es.html (Spanish interface) from index.html.

Copyright © 2026 Andrés Sepúlveda. All rights reserved.

Every pair below is an exact piece of text in index.html and its Spanish
replacement. Pairs include enough context (quotes, tags) to touch only text the
person sees, never code. The script stops if any piece is no longer found, so
after changing index.html it shows exactly what needs a new translation.

Usage:  python3 make_es.py [index.html] [index_es.html]
"""
import sys

PAIRS = [
    # ---- document -------------------------------------------------------
    ('<html lang="en">', '<html lang="es">'),
    ('<title>CROCO 4D Viewer</title>', '<title>Visor CROCO 4D</title>'),
    ('<meta name="claude:search" content="An interactive 3D plus time WebGL viewer for CROCO and ROMS ocean model NetCDF output, read entirely in the browser. Open history or average files to see bathymetry, a colour-mapped model layer, vertical sections, current arrows and drifting particles, and animate through time. Works like a lightweight oceanographic scene viewer, with a built-in synthetic fjord demo.">',
     '<meta name="claude:search" content="Visor WebGL interactivo en 3D y en el tiempo para salidas NetCDF y Zarr de los modelos oceánicos CROCO y ROMS, leídas en el navegador. Muestra batimetría, una capa coloreada, secciones verticales, corrientes, viento y partículas, y anima la simulación. Incluye un fiordo sintético de demostración; interfaz en español.">'),
    ('<meta name="copyright" content="© 2026 Andrés Sepúlveda. All rights reserved.">', '<meta name="copyright" content="© 2026 Andrés Sepúlveda. Todos los derechos reservados.">'),

    # ---- 3D view overlays ----------------------------------------------
    ('<h1 id="vtitle">CROCO 4D Viewer</h1>', '<h1 id="vtitle">Visor CROCO 4D</h1>'),
    ('>Loading the synthetic demo fjord…<', '>Cargando el fiordo sintético de demostración…<'),
    ('<div class="busy" id="busy">Reading…</div>', '<div class="busy" id="busy">Leyendo…</div>'),
    ('>Click the map to add section points · Backspace undoes · Esc or Finish when done<', '>Haga clic en el mapa para agregar puntos · Retroceso deshace · Esc o Terminar al acabar<'),
    ('>Drop CROCO NetCDF files here<', '>Suelte aquí los archivos NetCDF de CROCO<'),
    ('<div class="rec" id="recBadge">Recording…</div>', '<div class="rec" id="recBadge">Grabando…</div>'),

    # ---- panel: data ----------------------------------------------------
    ('<h2>Data</h2>', '<h2>Datos</h2>'),
    ('>Open NetCDF…</label>', '>Abrir NetCDF…</label>'),
    ('>Open Zarr folder…</label>', '>Abrir carpeta Zarr…</label>'),
    ('<button id="demoBtn">Demo fjord</button>', '<button id="demoBtn">Fiordo de demostración</button>'),
    ('placeholder="croco_his.nc, croco_his.zarr or https://…" aria-label="NetCDF file or Zarr store URL"',
     'placeholder="croco_his.nc, croco_his.zarr o https://…" aria-label="URL del archivo NetCDF o del almacén Zarr"'),
    ('<button class="pri" type="submit">Open URL</button>', '<button class="pri" type="submit">Abrir URL</button>'),
    ('>Select a CROCO his/avg file. If it has no grid variables, select the grid file with it.<',
     '>Elija un archivo his/avg de CROCO. Si no tiene las variables de malla, elija también el archivo de malla.<'),
    ('>Copy share link</button>', '>Copiar enlace para compartir</button>'),

    # ---- panel: variable / time ----------------------------------------
    ('<h2>Variable</h2>', '<h2>Variable</h2>'),
    ('aria-label="Variable"', 'aria-label="Variable"'),
    ('aria-label="Colormap"', 'aria-label="Mapa de colores"'),
    ('<button id="autoBtn">Auto range</button>', '<button id="autoBtn">Rango automático</button>'),
    ('aria-label="Colour minimum"', 'aria-label="Mínimo de la escala"'),
    ('aria-label="Colour maximum"', 'aria-label="Máximo de la escala"'),
    ('> Keep range fixed through time</label>', '> Mantener el rango fijo en el tiempo</label>'),
    ('> Reverse colormap</label>', '> Invertir el mapa de colores</label>'),
    ('<h2>Time</h2>', '<h2>Tiempo</h2>'),
    ('id="playBtn" aria-label="Play"', 'id="playBtn" aria-label="Reproducir"'),
    ('aria-label="Time step"', 'aria-label="Paso de tiempo"'),
    ('<span>Step</span><b id="tLab">', '<span>Paso</span><b id="tLab">'),
    ('<span>Speed</span><b id="fpsLab">6 frames/s</b>', '<span>Velocidad</span><b id="fpsLab">6 cuadros/s</b>'),
    ('aria-label="Playback speed"', 'aria-label="Velocidad de reproducción"'),

    # ---- panel: horizontal layer ---------------------------------------
    ('<h2>Horizontal layer</h2>', '<h2>Capa horizontal</h2>'),
    ('aria-label="Layer mode"><option value="k">Follow an s-level</option><option value="z" selected>Constant depth</option><option value="off">Hidden</option>',
     'aria-label="Modo de la capa"><option value="k">Seguir un nivel s</option><option value="z" selected>Profundidad constante</option><option value="off">Oculta</option>'),
    ('<span id="layLabT">s-level</span>', '<span id="layLabT">Nivel s</span>'),
    ('aria-label="Layer level or depth"', 'aria-label="Nivel o profundidad de la capa"'),
    ('<span>Layer opacity</span>', '<span>Opacidad de la capa</span>'),
    ('aria-label="Layer opacity"', 'aria-label="Opacidad de la capa"'),

    # ---- panel: sections -----------------------------------------------
    ('<h2>Vertical sections</h2>', '<h2>Secciones verticales</h2>'),
    ('> Section A — along ξ, row j</label>', '> Sección A — a lo largo de ξ, fila j</label>'),
    ('aria-label="Section A row"', 'aria-label="Fila de la sección A"'),
    ('> Section B — along η, column i</label>', '> Sección B — a lo largo de η, columna i</label>'),
    ('aria-label="Section B column"', 'aria-label="Columna de la sección B"'),
    ('<span>Depth range of the sections (m)</span><b id="drLab">full water column</b>', '<span>Rango de profundidad de las secciones (m)</span><b id="drLab">toda la columna de agua</b>'),
    ('aria-label="Top of the depth range in metres"', 'aria-label="Límite superior del rango, en metros"'),
    ('placeholder="bottom" aria-label="Bottom of the depth range in metres"', 'placeholder="fondo" aria-label="Límite inferior del rango, en metros"'),
    ('<span style="color:var(--mute)">to</span><input type="number" id="dBot"', '<span style="color:var(--mute)">a</span><input type="number" id="dBot"'),
    ('<button id="dFull" style="flex:none">Full</button>', '<button id="dFull" style="flex:none">Todo</button>'),
    ('> Cut away the block in front of the sections</label>', '> Recortar el bloque delante de las secciones</label>'),
    ('> Boundary walls (domain box)</label>', '> Paredes del borde (caja del dominio)</label>'),

    # ---- panel: custom section -----------------------------------------
    ('<h2>Custom section</h2>', '<h2>Sección propia</h2>'),
    ('<button id="drawBtn">Draw section</button>', '<button id="drawBtn">Trazar sección</button>'),
    ('<button id="undoPt">Undo point</button>', '<button id="undoPt">Deshacer punto</button>'),
    ('<button id="clearPts">Clear</button>', '<button id="clearPts">Borrar</button>'),
    ('<button id="copyPts">Copy points</button>', '<button id="copyPts">Copiar puntos</button>'),
    ('> Show custom section</label>', '> Mostrar la sección propia</label>'),
    ('<div class="info" id="custInfo">Choose Draw section, then click points on the map. The section follows the polyline through them.</div>',
     '<div class="info" id="custInfo">Pulse Trazar sección y haga clic en puntos del mapa. La sección sigue la línea que los une.</div>'),
    ('aria-label="Field shown on the custom section"', 'aria-label="Campo de la sección propia"'),
    ('<option value="var">Selected variable</option>', '<option value="var">Variable elegida</option>'),
    ('<option value="along">Along-path velocity (+ forward)</option>', '<option value="along">Velocidad a lo largo (+ hacia adelante)</option>'),
    ('<option value="across">Across-path velocity (+ to the left)</option>', '<option value="across">Velocidad a través (+ hacia la izquierda)</option>'),
    ('<option value="speed">Horizontal current speed</option>', '<option value="speed">Rapidez horizontal</option>'),
    ('> Current arrows in the section plane</label>', '> Flechas de corriente en el plano de la sección</label>'),
    ('aria-label="Arrow placement"><option value="z" selected>Arrows at z levels</option><option value="s">Arrows at model s-levels</option><option value="sigma">Arrows at uniform sigma</option>',
     'aria-label="Posición de las flechas"><option value="z" selected>Flechas en niveles z</option><option value="s">Flechas en niveles s del modelo</option><option value="sigma">Flechas en sigma uniforme</option>'),
    ('placeholder="Δz auto (m)" aria-label="Arrow spacing"', 'placeholder="Δz auto (m)" aria-label="Separación de las flechas"'),
    ('<span>Profile along the path</span>', '<span>Perfil a lo largo de la línea</span>'),
    ('aria-label="Section points"', 'aria-label="Puntos de la sección"'),

    # ---- panel: flow ----------------------------------------------------
    ('<h2>Flow</h2>', '<h2>Flujo</h2>'),
    ('> Drifting particles on the layer</label>', '> Partículas a la deriva en la capa</label>'),
    ('> Current arrows on the layer</label>', '> Flechas de corriente en la capa</label>'),
    ('<span>Particle speed</span>', '<span>Velocidad de las partículas</span>'),
    ('aria-label="Particle speed"', 'aria-label="Velocidad de las partículas"'),

    # ---- panel: wind ----------------------------------------------------
    ('<h2>Wind</h2>', '<h2>Viento</h2>'),
    ('> Show the wind as an overlay</label>', '> Mostrar el viento superpuesto</label>'),
    ('aria-label="Wind variables"', 'aria-label="Variables de viento"'),
    ('aria-label="Wind style"><option value="streaks">Moving streaks</option><option value="arrows">Arrows</option><option value="both">Streaks and arrows</option>',
     'aria-label="Estilo del viento"><option value="streaks">Estelas animadas</option><option value="arrows">Flechas</option><option value="both">Estelas y flechas</option>'),
    ('>Add forcing file…</label>', '>Agregar forzante…</label>'),
    ('<span>Height above the sea</span>', '<span>Altura sobre el mar</span>'),
    ('aria-label="Wind layer height"', 'aria-label="Altura de la capa de viento"'),
    ('>Looks for uwnd/vwnd, Uwind/Vwind, u10/v10 or sustr/svstr in the open files. Add a forcing file such as croco_blk.nc if the output has no wind.<',
     '>Busca uwnd/vwnd, Uwind/Vwind, u10/v10 o sustr/svstr en los archivos abiertos. Si la salida no trae viento, agregue un forzante como croco_blk.nc.<'),

    # ---- panel: scene ---------------------------------------------------
    ('<h2>Scene</h2>', '<h2>Escena</h2>'),
    ('> Bathymetry and land</label>', '> Batimetría y tierra</label>'),
    ('> Land topography from an elevation server</label>', '> Topografía terrestre desde un servidor de elevación</label>'),
    ('<span>Land relief</span>', '<span>Relieve terrestre</span>'),
    ('aria-label="Land relief scale"', 'aria-label="Escala del relieve terrestre"'),
    ('>Elevation tile server</summary>', '>Servidor de teselas de elevación</summary>'),
    ('aria-label="Elevation tile URL template"', 'aria-label="Plantilla de URL de las teselas de elevación"'),
    ('>Terrarium-encoded PNG tiles: elevation = R·256 + G + B/256 − 32768 m.<', '>Teselas PNG en formato Terrarium: elevación = R·256 + G + B/256 − 32768 m.<'),
    ('>Needs lon_rho and lat_rho. Elevation: AWS Terrain Tiles (Mapzen), from SRTM, GMTED2010, ETOPO1 and other sources.<',
     '>Necesita lon_rho y lat_rho. Elevación: AWS Terrain Tiles (Mapzen), a partir de SRTM, GMTED2010, ETOPO1 y otras fuentes.<'),
    ('<span>Vertical exaggeration</span>', '<span>Exageración vertical</span>'),
    ('aria-label="Vertical exaggeration"', 'aria-label="Exageración vertical"'),
    ('<button id="v3d">3D view</button><button id="vTop">Top view</button>', '<button id="v3d">Vista 3D</button><button id="vTop">Vista superior</button>'),
    ('<button id="vSide">Side view</button><button id="vSpin">Auto-rotate</button>', '<button id="vSide">Vista lateral</button><button id="vSpin">Rotación automática</button>'),

    # ---- panel: export --------------------------------------------------
    ('<h2>Export</h2>', '<h2>Exportar</h2>'),
    ('aria-label="Export size"><option value="view">This view ×2</option>', 'aria-label="Tamaño de exportación"><option value="view">Esta vista ×2</option>'),
    ('1080 × 1920 (vertical)</option>', '1080 × 1920 (vertical)</option>'),
    ('aria-label="Export background"><option value="ocean">Ocean background</option><option value="white">White background</option><option value="transparent">Transparent (PNG only)</option>',
     'aria-label="Fondo de exportación"><option value="ocean">Fondo oceánico</option><option value="white">Fondo blanco</option><option value="transparent">Transparente (solo PNG)</option>'),
    ('> Title, time and colour bar</label>', '> Título, fecha y barra de colores</label>'),
    ('> Custom-section profile inset</label>', '> Recuadro con el perfil de la sección propia</label>'),
    ('>Save figure (PNG)</button>', '>Guardar figura (PNG)</button>'),
    ('<span>Animation steps</span>', '<span>Pasos de la animación</span>'),
    ('aria-label="First step"><span style="color:var(--mute)">to</span>', 'aria-label="Primer paso"><span style="color:var(--mute)">a</span>'),
    ('aria-label="Last step"', 'aria-label="Último paso"'),
    ('aria-label="Frames per second"', 'aria-label="Cuadros por segundo"'),
    ('> Orbit the camera once during the clip</label>', '> Girar la cámara una vez durante el video</label>'),
    ('>Record animation (MP4 / WebM)</button>', '>Grabar animación (MP4 / WebM)</button>'),

    # ---- panel: notes ---------------------------------------------------
    ('>© 2026 Andrés Sepúlveda. All rights reserved. Colormaps: cmocean (MIT License). 3D: three.js (MIT License).<',
     '>© 2026 Andrés Sepúlveda. Todos los derechos reservados. Mapas de colores: cmocean (licencia MIT). 3D: three.js (licencia MIT).<'),
    ('>Files are read in your browser and never uploaded. To share a run, serve this page from the same web server as the NetCDF files and open it as index.html?file=croco_his.nc (add &amp;file=croco_grd.nc for a separate grid). NetCDF-3 (classic, 64-bit offset, CDF-5) is read in slices, so large history files are fine; NetCDF-4 files are loaded whole into memory. Depths follow CROCO s-coordinates (Vtransform 1 or 2) with the free surface. Drag to orbit, right-drag or two fingers to pan, scroll or pinch to zoom; hover or tap a surface to probe values. Keys: space plays, ← → step.<',
     '>Los archivos se leen en el navegador y nunca se suben. Para compartir una simulación, sirva esta página desde el mismo servidor web que los archivos y ábrala como index_es.html?file=croco_his.nc (agregue &amp;file=croco_grd.nc si la malla está aparte); también acepta almacenes Zarr (croco_his.zarr). NetCDF-3 (clásico, 64-bit offset, CDF-5) se lee por partes, así que los archivos grandes no son problema; NetCDF-4 se carga completo en memoria. Las profundidades siguen las coordenadas s de CROCO (Vtransform 1 o 2) con la superficie libre. Arrastre para girar, arrastre con el botón derecho o con dos dedos para desplazar, use la rueda o pellizque para acercar; pase el cursor o toque una superficie para consultar valores. Teclas: espacio reproduce, ← → cambian de paso.<'),

    # ---- export dialog --------------------------------------------------
    ('<h2 id="exTitle">Export ready</h2>', '<h2 id="exTitle">Exportación lista</h2>'),
    ('>If the file is not saved, right-click (or long-press) the preview and choose Save.<', '>Si el archivo no se guarda, haga clic derecho (o mantenga presionado) sobre la vista previa y elija Guardar.<'),
    ('<button class="pri" id="exSave">Download</button><button id="exClose">Close</button>', '<button class="pri" id="exSave">Descargar</button><button id="exClose">Cerrar</button>'),
    ('<div class="copy">© 2026 Andrés Sepúlveda</div>', '<div class="copy">© 2026 Andrés Sepúlveda</div>'),

    # ---- script: messages -----------------------------------------------
    ("'Unsupported NetCDF version '", "'Versión de NetCDF no soportada: '"),
    ("'Could not load the NetCDF-4 reader'", "'No se pudo cargar el lector de NetCDF-4'"),
    ("busy('Copying ' + (file.size/1048576).toFixed(1) + ' MB into memory…');", "busy('Copiando ' + (file.size/1048576).toFixed(1) + ' MB a la memoria…');"),
    ("'Zarr compressor \"' + c.id + '\" is not supported (use zlib, gzip, blosc, zstd or lz4).'", "'El compresor Zarr \"' + c.id + '\" no está soportado (use zlib, gzip, blosc, zstd o lz4).'"),
    ("'data type ' + a.dtype + ' not supported' : a.order === 'F' ? 'Fortran order not supported' : 'Zarr filters not supported'", "'tipo de dato ' + a.dtype + ' no soportado' : a.order === 'F' ? 'orden Fortran no soportado' : 'filtros Zarr no soportados'"),
    ("label + ' has no .zmetadata or zarr.json. Write the store with consolidated metadata (croco_to_zarr.py does this).'", "label + ' no tiene .zmetadata ni zarr.json. Escriba el almacén con metadatos consolidados (croco_to_zarr.py lo hace).'"),
    ("label + ' is Zarr format 3 without consolidated metadata: in Python run zarr.consolidate_metadata(\"' + label + '\").'", "label + ' es Zarr formato 3 sin metadatos consolidados: en Python ejecute zarr.consolidate_metadata(\"' + label + '\").'"),
    ("'data type ' + a.data_type + ' not supported' : 'codecs not supported (' + codecs.map(c => c.name).join(', ') + ')'", "'tipo de dato ' + a.data_type + ' no soportado' : 'códecs no soportados (' + codecs.map(c => c.name).join(', ') + ')'"),
    ("'No readable arrays in ' + label + '.'", "'No hay arreglos legibles en ' + label + '.'"),
    ("title:'Synthetic fjord demo'", "title:'Fiordo sintético de demostración'"),
    ("a:{units:'second', long_name:'time since initialization'}", "a:{units:'second', long_name:'tiempo desde el inicio'}"),
    ("a:{long_name:'free-surface', units:'meter'}", "a:{long_name:'superficie libre', units:'meter'}"),
    ("a:{long_name:'potential temperature', units:'Celsius'}", "a:{long_name:'temperatura potencial', units:'Celsius'}"),
    ("a:{long_name:'salinity', units:'PSU'}", "a:{long_name:'salinidad', units:'PSU'}"),
    ("a:{long_name:'u-momentum component', units:'meter second-1'}", "a:{long_name:'componente u de la velocidad', units:'meter second-1'}"),
    ("a:{long_name:'v-momentum component', units:'meter second-1'}", "a:{long_name:'componente v de la velocidad', units:'meter second-1'}"),
    ("a:{long_name:'surface u-wind component', units:'meter second-1'}", "a:{long_name:'componente u del viento en superficie', units:'meter second-1'}"),
    ("a:{long_name:'surface v-wind component', units:'meter second-1'}", "a:{long_name:'componente v del viento en superficie', units:'meter second-1'}"),
    ("a:{long_name:'vertical momentum component', units:'meter second-1'}", "a:{long_name:'componente vertical de la velocidad', units:'meter second-1'}"),
    ("'Synthetic demo fjord (sample data, not a model run)'", "'Fiordo sintético de demostración (datos de muestra, no es una simulación)'"),
    ("['Other', ['viridis','turbo']]", "['Otros', ['viridis','turbo']]"),
    ("'cmocean · sequential'", "'cmocean · secuenciales'"),
    ("'cmocean · diverging'", "'cmocean · divergentes'"),
    ("'cmocean · cyclic'", "'cmocean · cíclico'"),
    ("'No bathymetry (h) found. Select the grid file together with the output file.'", "'No se encontró la batimetría (h). Elija el archivo de malla junto con la salida.'"),
    ("busy('Reading step ' + t + '…');", "busy('Leyendo el paso ' + t + '…');"),
    ("$('ferr').textContent = 'Could not draw this step: ' + e.message;", "$('ferr').textContent = 'No se pudo dibujar este paso: ' + e.message;"),
    ("if (!S.times) return 'Step ' + (t + 1);", "if (!S.times) return 'Paso ' + (t + 1);"),
    ("return 'Day ' + (sec/86400)", "return 'Día ' + (sec/86400)"),
    ("busy('Reading grid…');", "busy('Leyendo la malla…');"),
    ("throw new Error('No time-varying fields on the CROCO grid were found.');", "throw new Error('No se encontraron campos que varíen en el tiempo sobre la malla de CROCO.');"),
    ("$('exRangeLab').textContent = S.nt + ' available';", "$('exRangeLab').textContent = S.nt + ' disponibles';"),
    ("why.push([n, `${sh.length} dimensions (expected 3 or 4)`]);", "why.push([n, `${sh.length} dimensiones (se esperaban 3 o 4)`]);"),
    ("why.push([n, `horizontal size ${a}×${b} does not match the grid ${G.M}×${G.L}`]);", "why.push([n, `tamaño horizontal ${a}×${b} distinto de la malla ${G.M}×${G.L}`]);"),
    ("why.push([n, `${sh[1]} levels (the grid has N = ${G.N}; expected ${G.N} or ${G.N + 1})`]);", "why.push([n, `${sh[1]} niveles (la malla tiene N = ${G.N}; se esperaban ${G.N} o ${G.N + 1})`]);"),
    ("why.push([n, `has its own time axis (${sh[0]} records); shown with the Wind layer`]);", "why.push([n, `tiene su propio eje temporal (${sh[0]} registros); se muestra con la capa de viento`]);"),
    ("why.push([n, `first dimension ${sh[0]} does not match the ${nt} time steps of ${S.tName || 'the output'}`]);", "why.push([n, `la primera dimensión (${sh[0]}) no coincide con los ${nt} pasos de tiempo de ${S.tName || 'la salida'}`]);"),
    ("$('skipSum').textContent = why.length + ' variable' + (why.length === 1 ? '' : 's') + ' not shown — why';", "$('skipSum').textContent = why.length + ' variable' + (why.length === 1 ? '' : 's') + (why.length === 1 ? ' no mostrada' : ' no mostradas') + ' — por qué';"),
    ("(ds.label ? 'Showing built-in sample data. ' : '') + `${S.vars.length} fields: ${S.vars.slice(0, 8).join(', ')}${S.vars.length > 8 ? '…' : ''}. N = ${G.N} levels, Vtransform ${G.vtr}, hc ${fmt(G.hc)} m.`",
     "(ds.label ? 'Datos de muestra incluidos en el visor. ' : '') + `${S.vars.length} campos: ${S.vars.slice(0, 8).join(', ')}${S.vars.length > 8 ? '…' : ''}. N = ${G.N} niveles, Vtransform ${G.vtr}, hc ${fmt(G.hc)} m.`"),
    ("$('vtitle').textContent = ds.label || 'CROCO output';", "$('vtitle').textContent = ds.label || 'Salida de CROCO';"),
    ("`${G.L}×${G.M}×${G.N} grid · ${S.nt} time steps · ${sz} km across · max depth ${Math.round(G.hmax)} m`", "`malla ${G.L}×${G.M}×${G.N} · ${S.nt} pasos de tiempo · ${sz} km de extensión · profundidad máxima ${Math.round(G.hmax)} m`"),
    ("busy('Opening ' + f.name + '…');", "busy('Abriendo ' + f.name + '…');"),
    ("busy('Opening ' + st.name + '…');", "busy('Abriendo ' + st.name + '…');"),
    ("busy('Loading the NetCDF-4 reader (about 6 MB, once)…');", "busy('Cargando el lector de NetCDF-4 (unos 6 MB, una vez)…');"),
    ("throw new Error(f.name + ' is not a NetCDF file.');", "throw new Error(f.name + ' no es un archivo NetCDF.');"),
    ("busy('Downloading ' + name + ': ' + (got/1048576).toFixed(1) + (total ? ' of ' + (total/1048576).toFixed(1) : '') + ' MB');", "busy('Descargando ' + name + ': ' + (got/1048576).toFixed(1) + (total ? ' de ' + (total/1048576).toFixed(1) : '') + ' MB');"),
    ("throw new Error(this.name + ': the server answered HTTP ' + r.status + '.');", "throw new Error(this.name + ': el servidor respondió HTTP ' + r.status + '.');"),
    ("this.note = 'whole file downloaded (server does not support byte ranges)';", "this.note = 'se descargó el archivo completo (el servidor no acepta lecturas parciales)';"),
    ("busy('Connecting to ' + abs + '…');", "busy('Conectando con ' + abs + '…');"),
    ("'Could not reach ' + list.join(', ') + '. Opening by URL works when this page is served from the same web server as the data (or one that allows CORS); it does not work from a page opened as a local file or from the copy published inside Claude.'",
     "'No se pudo acceder a ' + list.join(', ') + '. La apertura por URL funciona cuando esta página se sirve desde el mismo servidor web que los datos (o uno que permita CORS); no funciona con la página abierta como archivo local ni en la copia publicada en Claude.'"),
    ("$('shareBtn').textContent = 'Link copied';", "$('shareBtn').textContent = 'Enlace copiado';"),
    ("$('finfo').textContent = 'Share link: ' + link;", "$('finfo').textContent = 'Enlace para compartir: ' + link;"),
    ("$('shareBtn').textContent = 'Copy share link';", "$('shareBtn').textContent = 'Copiar enlace para compartir';"),
    ("'No Zarr store in that folder: pick the .zarr folder itself, or a folder that contains one (it must hold .zmetadata or zarr.json).'", "'No hay un almacén Zarr en esa carpeta: elija la carpeta .zarr o una que la contenga (debe tener .zmetadata o zarr.json).'"),
    ("$('layLabT').textContent = 'Depth';", "$('layLabT').textContent = 'Profundidad';"),
    ("$('layLabT').textContent = 's-level';", "$('layLabT').textContent = 'Nivel s';"),
    ("(v + 1) + ' of ' + S.G.N + (v === S.G.N - 1 ? ' (surface)' : v === 0 ? ' (bottom)' : '')", "(v + 1) + ' de ' + S.G.N + (v === S.G.N - 1 ? ' (superficie)' : v === 0 ? ' (fondo)' : '')"),
    ("$('vex').textContent = 'Vertical ×' + S.exag;", "$('vex').textContent = 'Vertical ×' + S.exag;"),
    ("$('fpsLab').textContent = e.target.value + ' frames/s';", "$('fpsLab').textContent = e.target.value + ' cuadros/s';"),
    ("e.target.value === '0' ? 'paused' :", "e.target.value === '0' ? 'detenidas' :"),
    ("$('playBtn').setAttribute('aria-label', 'Play');", "$('playBtn').setAttribute('aria-label', 'Reproducir');"),
    ("$('playBtn').setAttribute('aria-label', 'Pause');", "$('playBtn').setAttribute('aria-label', 'Pausa');"),
    ("'Choose Draw section, then click points on the map. The section follows the polyline through them.'", "'Pulse Trazar sección y haga clic en puntos del mapa. La sección sigue la línea que los une.'"),
    ("(S.drawing ? 'Click on the map to place the first point.'", "(S.drawing ? 'Haga clic en el mapa para el primer punto.'"),
    ("n === 1 ? 'One point placed. Click again to add the next one.'", "n === 1 ? 'Un punto. Haga clic de nuevo para agregar el siguiente.'"),
    ("`${n} points · ${km.toFixed(km < 10 ? 2 : 1)} km along the path`", "`${n} puntos · ${km.toFixed(km < 10 ? 2 : 1)} km a lo largo de la línea`"),
    ("' · pick a 3D variable to see the section.'", "' · elija una variable 3D para ver la sección.'"),
    ("' · currents need 3D u and v in the file.'", "' · las corrientes necesitan u y v 3D en el archivo.'"),
    ("' · no w in the file, arrows are horizontal.'", "' · el archivo no tiene w; las flechas son horizontales.'"),
    ("along:['along-path velocity','m/s'], across:['across-path velocity','m/s'], speed:['horizontal speed','m/s']", "along:['velocidad a lo largo','m/s'], across:['velocidad a través','m/s'], speed:['rapidez horizontal','m/s']"),
    ("text:`Arrows every ${fmt(dz)} m, at ${depths.length ? fmt(depths[0]) + ', ' + (depths[1] !== undefined ? fmt(depths[1]) + ', … ' : '') : ''}m depth (z levels).`",
     "text:`Flechas cada ${fmt(dz)} m, a ${depths.length ? fmt(depths[0]) + ', ' + (depths[1] !== undefined ? fmt(depths[1]) + ', … ' : '') : ''}m de profundidad (niveles z).`"),
    ("text:`One arrow per ${stride === 1 ? '' : stride + ' '}model s-level${stride === 1 ? '' : 's'} (${Math.ceil(nk/stride)} of ${nk}); positions follow the s-coordinate.`",
     "text:`Una flecha cada ${stride === 1 ? '' : stride + ' '}nivel${stride === 1 ? '' : 'es'} s del modelo (${Math.ceil(nk/stride)} de ${nk}); siguen la coordenada s.`"),
    ("text:'Arrows evenly spaced between seabed and surface in each column (uniform sigma).'", "text:'Flechas repartidas por igual entre el fondo y la superficie en cada columna (sigma uniforme).'"),
    ("b.textContent = on ? 'Finish drawing' : 'Draw section';", "b.textContent = on ? 'Terminar trazado' : 'Trazar sección';"),
    ("$('copyPts').textContent = 'Copied';", "$('copyPts').textContent = 'Copiado';"),
    ("$('copyPts').textContent = 'Select & copy below';", "$('copyPts').textContent = 'Seleccione y copie abajo';"),
    ("$('copyPts').textContent = 'Copy points';", "$('copyPts').textContent = 'Copiar puntos';"),
    ("$('arrDz').placeholder = m === 'z' ? 'Δz auto (m)' : m === 's' ? 'every n levels' : '—';", "$('arrDz').placeholder = m === 'z' ? 'Δz auto (m)' : m === 's' ? 'cada n niveles' : '—';"),
    ("$('drLab').textContent = D.full ? 'full water column' : `${fmt(D.top)} – ${isFinite(D.bot) ? fmt(D.bot) + ' m' : 'bottom'}`;", "$('drLab').textContent = D.full ? 'toda la columna de agua' : `${fmt(D.top)} – ${isFinite(D.bot) ? fmt(D.bot) + ' m' : 'fondo'}`;"),
    ("'<option value=\"\">No wind variables found</option>'", "'<option value=\"\">No hay variables de viento</option>'"),
    ("${u} / ${v} (${k})</option>", "${u} / ${v} (${k === 'wind' ? 'viento' : 'esfuerzo del viento'})</option>"),
    ("`${found.length} wind source${found.length > 1 ? 's' : ''} found.`", "`${found.length} fuente${found.length > 1 ? 's' : ''} de viento encontrada${found.length > 1 ? 's' : ''}.`"),
    ("'No uwnd/vwnd, Uwind/Vwind, u10/v10 or sustr/svstr in the open files. Add a forcing file such as croco_blk.nc.'", "'No hay uwnd/vwnd, Uwind/Vwind, u10/v10 ni sustr/svstr en los archivos abiertos. Agregue un forzante como croco_blk.nc.'"),
    ("`${stress ? 'Wind stress' : 'Wind'} (${un}, ${vn}) · max ${fmt(mx)} ${unit}`", "`${stress ? 'Esfuerzo del viento' : 'Viento'} (${un}, ${vn}) · máx. ${fmt(mx)} ${unit}`"),
    ("$('wInfo').textContent = 'Could not read the wind: ' + e.message;", "$('wInfo').textContent = 'No se pudo leer el viento: ' + e.message;"),
    ("busy('Opening ' + f.name + '…');", "busy('Abriendo ' + f.name + '…');"),
    ("throw new Error(f.name + ' is not a NetCDF file.');", "throw new Error(f.name + ' no es un archivo NetCDF.');"),
    ("' (sea ×' + S.exag + ')'", "' (mar ×' + S.exag + ')'"),
    ("'This grid has no lon_rho/lat_rho, so the elevation server cannot be used (the demo fjord has none).'", "'Esta malla no tiene lon_rho/lat_rho, así que no se puede usar el servidor de elevación (el fiordo de demostración no las tiene).'"),
    ("throw new Error('the elevation server answered HTTP ' + r.status + ' for ' + url);", "throw new Error('el servidor de elevación respondió HTTP ' + r.status + ' para ' + url);"),
    ("busy(`Downloading elevation tiles ${++done} of ${tiles.length} (zoom ${z})…`);", "busy(`Descargando teselas de elevación ${++done} de ${tiles.length} (zoom ${z})…`);"),
    ("'Could not reach the elevation server. Inside Claude the page cannot connect to outside servers: use the standalone HTML file or the copy served by serve_croco.py (with internet access).' : 'Topography failed: ' + e.message",
     "'No se pudo acceder al servidor de elevación. Dentro de Claude la página no puede conectarse a servidores externos: use el HTML local o la copia servida por serve_croco.py (con acceso a internet).' : 'Falló la topografía: ' + e.message"),
    ("`${tiles.length} tiles at zoom ${z}; highest land point in the domain ${Math.round(emax)} m. Elevation: AWS Terrain Tiles (Mapzen), from SRTM, GMTED2010, ETOPO1 and other sources.`",
     "`${tiles.length} teselas con zoom ${z}; punto más alto del dominio ${Math.round(emax)} m. Elevación: AWS Terrain Tiles (Mapzen), a partir de SRTM, GMTED2010, ETOPO1 y otras fuentes.`"),
    ("ctx.fillText('Vertical exaggeration ×' + S.exag + ($('topoOn').checked && S.G.topo ? ' · land ×'", "ctx.fillText('Exageración vertical ×' + S.exag + ($('topoOn').checked && S.G.topo ? ' · tierra ×'"),
    ("ctx.fillText('Custom section · ' + $('profLen').textContent", "ctx.fillText('Sección propia · ' + $('profLen').textContent"),
    ("$('exTitle').textContent = kind === 'video' ? 'Animation ready' : 'Figure ready';", "$('exTitle').textContent = kind === 'video' ? 'Animación lista' : 'Figura lista';"),
    ("el.alt = 'Exported figure';", "el.alt = 'Figura exportada';"),
    ("$('exSave').textContent = 'Download'; $('exModal').hidden = false;", "$('exSave').textContent = 'Descargar'; $('exModal').hidden = false;"),
    ("b.textContent = 'Saved'; }", "b.textContent = 'Guardado'; }"),
    ("catch(e){ b.textContent = 'Download'; $('exNote').textContent = e && e.code === 'declined' ? 'Download cancelled.' : 'Saving is not available here (' + ((e && e.code) || 'error') + '). Right-click or long-press the preview and choose Save.'; }",
     "catch(e){ b.textContent = 'Descargar'; $('exNote').textContent = e && e.code === 'declined' ? 'Descarga cancelada.' : 'Aquí no se puede guardar (' + ((e && e.code) || 'error') + '). Haga clic derecho o mantenga presionado sobre la vista previa y elija Guardar.'; }"),
    ("b.textContent = 'Downloaded';", "b.textContent = 'Descargado';"),
    ("$('exInfo').textContent = 'This browser could not create the PNG.';", "$('exInfo').textContent = 'Este navegador no pudo crear el PNG.';"),
    ("info.textContent = 'This browser cannot record video. Use a recent Chrome, Edge, Firefox or Safari.';", "info.textContent = 'Este navegador no puede grabar video. Use una versión reciente de Chrome, Edge, Firefox o Safari.';"),
    ("info.textContent = 'No supported video format in this browser.';", "info.textContent = 'Este navegador no tiene un formato de video compatible.';"),
    ("$('recBadge').textContent = `Recording step ${S.t + 1} (${n + 1} of ${nf})…`;", "$('recBadge').textContent = `Grabando el paso ${S.t + 1} (${n + 1} de ${nf})…`;"),
    ("info.textContent = 'Recording failed: ' + e.message;", "info.textContent = 'Falló la grabación: ' + e.message;"),
    ("info.textContent = `${nf} frames at ${fps} fps, ${W}×${H}, ${ext.toUpperCase()}.`;", "info.textContent = `${nf} cuadros a ${fps} cuadros/s, ${W}×${H}, ${ext.toUpperCase()}.`;"),
]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    dst = sys.argv[2] if len(sys.argv) > 2 else "index_es.html"
    s = open(src, encoding="utf-8").read()
    missing = []
    for old, new in PAIRS:
        if old not in s:
            if new in s:      # already translated (a duplicated pair)
                continue
            missing.append(old)
            continue
        s = s.replace(old, new)
    if missing:
        print("These pieces were not found in", src, "- update make_es.py:", file=sys.stderr)
        for m in missing:
            print("  ", m[:110], file=sys.stderr)
        sys.exit(1)
    s = s.replace("CROCO 4D Viewer — interactive 3D + time viewer for CROCO ocean model output.",
                  "Visor CROCO 4D — visor interactivo 3D + tiempo para salidas del modelo oceánico CROCO (versión en español).", 1)
    open(dst, "w", encoding="utf-8").write(s)
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
