# Web de Estraperlo (carpeta única)
Esta carpeta ES el proyecto y es la que va a GitHub: index.html (CA), es/, en/, assets/, alergenos/, sitemap.xml, robots.txt.
- `_fuente/content.py` = única fuente de contenido (textos, precios, horario, fotos). Ejecuta `cd _fuente && python3 build.py` para regenerar las 3 páginas, sitemap y robots.
- Busca `PENDIENTE` en las páginas: salen resaltados y build.py los lista.
- Fotos: WebP en `assets/img/` + nombre en `PHOTOS` de content.py + build.py.
- `make_assets.py` regenera iconos y og-image provisional (sustituir og-image.jpg por foto de fachada 1200x630).
