# Guía «Las cinco casillas a los 50» (vídeo del 10/1/2027)

Fuentes de la guía en PDF, de su landing y del carrusel, preparadas el 22/12/2026. Las imágenes de arcilla las generó Pelayo (38, en cinco zips); aquí están las de la guía, ya reducidas.

- `build.py` + `guia.css` + `lobo.txt` + `img/`: pintan el PDF de 11 páginas (`python3 build.py`). Avisa si una página se pasa de alto. Las imágenes son opcionales: si falta una, su hueco se cierra. Al cambiar el PDF hay que copiarlo a `pdf/guia-las-cinco-casillas-a-los-50.pdf` y a `guia-cinco-casillas/` (va dos veces: el primero lo entrega el correo, del segundo lee las páginas la página de guías) y rehacer `correo/boletin/2027-01-10-guia.jpg` (240 px de ancho) y `fuente/guias-pdf/portadas/guia-cinco-casillas.webp`.
- `landing.py`: escribe `guia-cinco-casillas/` a partir de la cabecera, `extra.css` y `extra.js` de `guia-primeras-semanas/`. El formulario es el común de las guías de la web («Guías (web) · todas»), con «Guía pedida» = `guia-las-cinco-casillas-a-los-50`: no hay que tocar MailerLite.
- `carrusel/genera.py` y `carrusel/teselas.py`: las diez diapositivas del carrusel (lienzo de Design «Carrusel · Las cinco casillas a los 50») y el recorte de los objetos con los bordes fundidos.

Las rutas del principio de cada script apuntan a la carpeta de trabajo de aquella sesión (`/home/claude/trabajo/...`): hay que cambiarlas antes de volver a ejecutarlos.

Cifras: todas salen del guion del vídeo y están comprobadas en PubMed (diciembre de 2026). Tres decisiones que no vienen tal cual en el guion: la casilla de la mano se marca con 27 kg o más en hombres y 16 o más en mujeres (lectura del corte de alarma del consenso europeo); la tabla del suelo añade antebrazo, lado de la pierna y mano sobre la propia rodilla (del artículo de 2026); y «descalzo» en la prueba a una pierna viene del guion, no se pudo confirmar en el texto del estudio.

La última diapositiva del carrusel anuncia el vídeo («El domingo a las 17:00, el vídeo completo», con el título y la fecha, y «El enlace está en mi perfil»); la guía queda en una línea («La guía gratuita está en la descripción del vídeo»). Lo pidió Pelayo el 22/12/2026: los carruseles son para anunciar el vídeo en YouTube, no la guía. Lleva la imagen de cierre del vídeo. En este, `carrusel/cierre_video.py` recorta la imagen de cierre y escribe ese bloque en los tres generadores.
