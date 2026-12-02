# Catálogo interactivo SENCICO · Sector agua potable y saneamiento

Versión web interactiva (3D) y libro hojeable del catálogo de **programas de estudio profesionales técnicos** de SENCICO con enfoque dual:

- **Redes de Agua Potable y Aguas Residuales**: 3 años, presencial, 3 360 horas, 136 créditos.
- **Producción de Agua Potable y Tratamiento de Aguas Residuales**: 3 años, presencial, 3 184 horas, 129 créditos.

Admisión 2027-I (marzo).

**En línea:** https://feria-circular.github.io/sencico-agua/ · libro: https://feria-circular.github.io/sencico-agua/libro.html

## Qué incluye
- Maqueta 3D (Three.js) del ciclo urbano del agua, con puntos interactivos que llevan a cada carrera.
- Ficha por programa: módulos en tarjetas giratorias, malla curricular en carrusel 3D, formación dual, inversión y empleabilidad.
- Diseño responsive (laptop y celular), modo claro/oscuro, movimiento reducido respetado.

## Publicación
Sitio estático, sin compilación. Se publica con **GitHub Pages** (Settings → Pages → Deploy from a branch → `main` / root).

Enlaces directos a cada programa: `#redes` y `#produccion`.

## Libro interactivo
`libro.html` muestra las 13 páginas reales del folleto como un libro que se hojea, con efecto de paso de página (StPageFlip, MIT). Incluye:
- Doble página en pantallas anchas y una página en celular; se pasa arrastrando la esquina, deslizando, con las flechas o con el teclado.
- Bandeja de miniaturas, sonido de hoja (se puede apagar), pantalla completa y enlaces activos en la contraportada.
- Enlace directo a cada página: `libro.html#pagina-5`.

Las imágenes de página están en `libro/` (`p-XX.jpg` a 200 ppp, `t-XX.jpg` miniaturas). Si cambia el PDF, se regeneran con:
```
pdftoppm -r 200 -jpeg -jpegopt quality=80,progressive=y folleto.pdf libro/p
pdftoppm -r 30  -jpeg -jpegopt quality=70 folleto.pdf libro/t
```

## Uso sin conexión
Hay dos formas, y ninguna necesita internet después:

1. **App instalable (PWA).** Al abrir el sitio por primera vez, un *service worker* (`sw.js`) guarda todos los archivos. Desde ahí funciona sin conexión y puede instalarse con el botón «Instalar app» (Chrome/Edge/Android) o con Compartir → «Agregar a inicio» (iPhone).
2. **Archivos únicos**: `catalogo-sencico-offline.html` (≈2,3 MB) y `libro-sencico-offline.html` (≈3,5 MB). Lleva todo incrustado: fuentes, three.js e imágenes. Se abre con doble clic, se copia a una USB o se envía por WhatsApp o correo.

### Al cambiar el contenido
1. Edita `index.html` (o las imágenes en `img/`).
2. Regenera los archivos únicos: `python3 tools/build_offline.py`
3. Sube la versión de caché en `sw.js` (por ejemplo `sencico-v5` → `sencico-v6`) para que los dispositivos instalados reciban la actualización.

## Estructura
```
index.html                     página completa (HTML + CSS + JS)
libro.html                     libro con efecto de paso de página
libro/                         páginas del folleto en imagen
catalogo-sencico-offline.html  catálogo en un solo archivo (generado)
libro-sencico-offline.html     libro en un solo archivo (generado)
sw.js, manifest.webmanifest    app instalable y caché sin conexión
img/                           fotografías y logos extraídos del catálogo PDF
fonts/, vendor/                Montserrat, three.js r128 y page-flip 2.0.7 locales (sin CDN)
icons/                         iconos de la app
tools/build_offline.py         genera los archivos únicos
```

Contenido basado en el catálogo oficial de SENCICO. Información oficial: https://escuela.sencico.gob.pe/

## Historial de contenido
- **2 dic 2026** — Actualizado a la última versión del folleto: «programas de estudio» en lugar de «carreras», modalidad presencial, Admisión 2027-I, nueva descripción de Redes, títulos profesionales y redes sociales @sencicoperu.
- **2 dic 2026** — Se eliminó «virtual» del texto de metodología (web y págs. 6 y 11 del libro) y se corrigió el título: «Título de profesional técnico en Producción de Agua Potable y Tratamiento de Aguas Residuales a nombre de la Nación».
- **2 dic 2026** — Libro, pág. 5 (Ciclo IV de Redes): se quitó la «Computación» suelta y se unió «Mantenimiento e instalación de tuberías secundarias y domiciliarias» en una sola viñeta.
