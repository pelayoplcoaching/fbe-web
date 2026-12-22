# Guía «La tabla de los botes y la hoja de la analítica» (vídeo del 31/1/2027)

Fuentes de la guía en PDF, de su landing y del carrusel del vídeo «Testosterona después de los 40: qué la sube y qué es humo», preparadas el 22/12/2026. Las imágenes de arcilla las generó Pelayo (30, en dos zips); aquí están las de la guía, ya recortadas y reducidas.

- `build.py` + `img/`: pintan el PDF de 11 páginas (`python3 build.py`). Usa `guia.css` y `lobo.txt` de `../cinco-casillas/` (son los mismos). Avisa si una página se pasa de alto. Las imágenes son opcionales: si falta una, su hueco se cierra (`GUIA_IMG=<carpeta>` usa otra carpeta, para probar). `prepara.py <carpeta con los PNG originales>` recorta cada imagen alrededor del objeto y la deja en `img/`. Al cambiar el PDF hay que copiarlo a `pdf/guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica.pdf` y a `guia-testosterona/` (va dos veces: el primero lo entrega el correo, del segundo lee las páginas la página de guías) y rehacer `correo/boletin/2027-01-31-guia.jpg` (240 px de ancho) y `fuente/guias-pdf/portadas/guia-testosterona.webp`.
- `landing.py`: escribe `guia-testosterona/` a partir de la cabecera, `extra.css` y `extra.js` de `guia-primeras-semanas/`, copia el PDF y rehace las muestras de página que enseña la landing (portada, tabla y hoja de la analítica). El formulario es el común de las guías de la web («Guías (web) · todas»), con «Guía pedida» = `guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica`: no hay que tocar MailerLite. Dirección corta: `/testosterona`.
- `carrusel/genera.py`, `carrusel/teselas.py` y `carrusel/blobs.json`: las diez diapositivas del carrusel (lienzo de Design «Carrusel · Testosterona después de los 40»), el recorte de los objetos con los bordes fundidos y qué objeto subido lleva cada diapositiva.

Las rutas del principio de cada script apuntan a la carpeta de trabajo de aquella sesión (`/home/claude/trabajo/...`): hay que cambiarlas antes de volver a ejecutarlos.

Cifras: salen del guion del vídeo. Lo que se decidió aparte, lo que se comprobó en PubMed y las correcciones que pidió Pelayo están en `fuente/notas/guias-y-revision.md`.

La última diapositiva del carrusel anuncia el vídeo («El domingo a las 17:00, el vídeo completo», con el título y la fecha, y «El enlace está en mi perfil»); la guía queda en una línea («La guía gratuita está en la descripción del vídeo»). Es la regla de Pelayo del 22/12/2026: los carruseles son para anunciar el vídeo en YouTube, no la guía.
