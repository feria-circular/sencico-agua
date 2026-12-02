#!/usr/bin/env python3
"""Genera dos archivos únicos con todo incrustado para abrirlos sin internet:
- catalogo-sencico-offline.html  (catálogo 3D: fuentes, three.js, imágenes)
- libro-sencico-offline.html     (libro con efecto de paso de página)
Uso: python3 tools/build_offline.py   (desde la raíz del repositorio)"""
import base64, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'index.html').read_text(encoding='utf-8')
MIME = {'.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2'}
def uri(rel):
    f = root / rel
    return f'data:{MIME[f.suffix]};base64,' + base64.b64encode(f.read_bytes()).decode()

# 1. fuentes incrustadas
css = (root / 'fonts/fonts.css').read_text()
css = re.sub(r'url\(([^)]+\.woff2)\)', lambda m: f'url({uri("fonts/" + m.group(1))})', css)
html = html.replace('<link rel="stylesheet" href="fonts/fonts.css">', f'<style>{css}</style>')
# 2. sin manifest ni enlaces a iconos externos; favicon incrustado
html = re.sub(r'<link rel="manifest"[^>]*>\n?', '', html)
html = re.sub(r'<link rel="apple-touch-icon"[^>]*>\n?', '', html)
html = html.replace('<link rel="icon" href="icons/icon-192.png">', f'<link rel="icon" href="{uri("icons/icon-192.png")}">')
# 3. imágenes (atributos src, url() en CSS y cadenas en JS)
html = re.sub(r'img/[\w\-]+\.(?:jpg|png)', lambda m: uri(m.group(0)), html)
# 4. three.js incrustado y arranque directo de la escena
three = (root / 'vendor/three-r128.min.js').read_text(encoding='utf-8').replace('</script', '<\\/script')
loader = re.search(r"const s=document\.createElement\('script'\);s\.src='vendor/three-r128\.min\.js';.*?document\.body\.appendChild\(s\);", html, re.S)
assert loader, 'no se encontró el cargador de three.js'
html = html.replace(loader.group(0), "try{start3d()}catch(e){console.error(e);no3d()}")
html = html.replace('<script>\n{\nconst EMP', f'<script>{three}</script>\n<script>\n{{\nconst EMP', 1)
# 5. marca de versión de archivo único
html = html.replace('<html lang="es">', '<html lang="es" data-single="1">', 1)
out = root / 'catalogo-sencico-offline.html'
out.write_text(html, encoding='utf-8')
print(out.name, round(out.stat().st_size / 1024 / 1024, 2), 'MB')

# ---------- libro ----------
lib = (root / 'libro.html').read_text(encoding='utf-8')
lib = lib.replace('<link rel="stylesheet" href="fonts/fonts.css">', f'<style>{css}</style>')
lib = re.sub(r'<link rel="manifest"[^>]*>\n?', '', lib)
lib = re.sub(r'<link rel="apple-touch-icon"[^>]*>\n?', '', lib)
lib = lib.replace('<link rel="icon" href="icons/icon-192.png">', f'<link rel="icon" href="{uri("icons/icon-192.png")}">')
lib = re.sub(r'img/[\w\-]+\.(?:jpg|png)', lambda m: uri(m.group(0)), lib)
# las páginas se arman con plantillas en JS: se pasa una tabla de imágenes incrustadas
pages = {f'p-{i:02d}': uri(f'libro/p-{i:02d}.jpg') for i in range(1, 14)}
pages.update({f't-{i:02d}': uri(f'libro/t-{i:02d}.jpg') for i in range(1, 14)})
import json
lib = lib.replace("const SRC=n=>`libro/p-${pad(n)}.jpg`, TH=n=>`libro/t-${pad(n)}.jpg`;",
                  "const IMG=" + json.dumps(pages) + ";const SRC=n=>IMG['p-'+pad(n)], TH=n=>IMG['t-'+pad(n)];")
assert 'const IMG=' in lib, 'no se encontró SRC/TH en libro.html'
pfjs = (root / 'vendor/page-flip-2.0.7.js').read_text(encoding='utf-8').replace('</script', '<\\/script')
lib = lib.replace('<script src="vendor/page-flip-2.0.7.js"></script>', f'<script>{pfjs}</script>')
lib = lib.replace('href="./" aria-label="Volver al catálogo interactivo"', 'href="https://feria-circular.github.io/sencico-agua/" aria-label="Abrir el catálogo interactivo en línea"')
lib = lib.replace('<html lang="es">', '<html lang="es" data-single="1">', 1)
out2 = root / 'libro-sencico-offline.html'
out2.write_text(lib, encoding='utf-8')
print(out2.name, round(out2.stat().st_size / 1024 / 1024, 2), 'MB')
