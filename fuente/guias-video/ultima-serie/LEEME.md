# Guía «La última serie y la hoja de doce semanas» (vídeo del 24/1/2027)

Fuentes de la guía en PDF, de su landing y del carrusel del vídeo «Ganar músculo después de los 50: lo que nadie te explica», preparadas el 22/12/2026. Las imágenes de arcilla las generó Pelayo (28, en tres zips); aquí están las de la guía, ya recortadas y reducidas.

- `build.py` + `img/`: pintan el PDF de 11 páginas (`python3 build.py`). Usa `guia.css` y `lobo.txt` de `../cinco-casillas/` (son los mismos). Avisa si una página se pasa de alto. Las imágenes son opcionales: si falta una, su hueco se cierra. `prepara.py <carpeta con los PNG originales>` recorta cada imagen alrededor del objeto y la deja en `img/`. Al cambiar el PDF hay que copiarlo a `pdf/guia-la-ultima-serie-y-la-hoja-de-doce-semanas.pdf` y a `guia-ultima-serie/` (va dos veces: el primero lo entrega el correo, del segundo lee las páginas la página de guías) y rehacer `correo/boletin/2027-01-24-guia.jpg` (240 px de ancho) y `fuente/guias-pdf/portadas/guia-ultima-serie.webp`.
- `landing.py`: escribe `guia-ultima-serie/` a partir de la cabecera, `extra.css` y `extra.js` de `guia-primeras-semanas/`, copia el PDF y rehace las muestras de página que enseña la landing. El formulario es el común de las guías de la web («Guías (web) · todas»), con «Guía pedida» = `guia-la-ultima-serie-y-la-hoja-de-doce-semanas`: no hay que tocar MailerLite. Dirección corta: `/pesas`.
- `carrusel/genera.py` y `carrusel/teselas.py`: las diez diapositivas del carrusel (lienzo de Design «Carrusel · Ganar músculo después de los 50») y el recorte de los objetos con los bordes fundidos.

Las rutas del principio de cada script apuntan a la carpeta de trabajo de aquella sesión (`/home/claude/trabajo/...`): hay que cambiarlas antes de volver a ejecutarlos.

Cifras: salen del guion del vídeo. Lo que se decidió aparte, lo que se comprobó en PubMed y las correcciones que pidió Pelayo están en `fuente/notas/guias-y-revision.md`.

La última diapositiva del carrusel anuncia el vídeo («El domingo a las 17:00, el vídeo completo», con el título y la fecha, y «El enlace está en mi perfil»); la guía queda en una línea («La guía gratuita está en la descripción del vídeo»). Lo pidió Pelayo el 22/12/2026: los carruseles son para anunciar el vídeo en YouTube, no la guía. Lleva la imagen de cierre del vídeo.
