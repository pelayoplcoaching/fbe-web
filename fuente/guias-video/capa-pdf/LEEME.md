# Capa «futuro» sobre un PDF ya hecho (22/12/2026)

Pedido de Pelayo: 50 mejoras de belleza en cada página de las guías de los vídeos del 27/12/2026 («Un año de fuerza: qué cambia mes a mes») y del 3/1/2027 («Cómo empezar: las primeras 4 semanas»), con el estilo vanguardista/futurista de las de enero, sin tocar el contenido.

Estas dos guías salieron de ReportLab el 19/11/2026 y su generador no está en el repositorio, así que la capa se pinta sobre el propio PDF: con pikepdf se lee el dibujo de cada página, se reconoce cada pieza (fondo, tarjetas, píldoras, discos, tablas, líneas, imágenes) y cada adorno se escribe en el dibujo justo antes o después de la pieza a la que acompaña. Así queda debajo del texto. El texto, su sitio, los enlaces y las imágenes no se tocan.

- `original/`: los dos PDF tal como estaban publicados. **La capa se pinta siempre sobre estos**, nunca sobre uno ya pintado.
- `analiza.py`: lee un PDF y devuelve, por página, sus formas (caja, relleno, trazo, radio, tipo), sus bloques de texto, sus imágenes y sus enlaces.
- `capa.py`: el lienzo (rectángulos, círculos, líneas, degradados, recortes) y la edición del dibujo (meter algo debajo o encima de una pieza, cambiar un relleno o un trazo por un degradado, cambiar el color de un texto, transparencias).
- `futuro_pdf.py`: los adornos (marco de la página, pie, frase, cabecera, cuerpo, portada, cierre).
  - `python3 futuro_pdf.py aplica <antes.pdf> <despues.pdf> [detalle]`: pinta y dice cuántas mejoras lleva cada página.
  - `python3 futuro_pdf.py texto <antes.pdf> <despues.pdf>`: comprueba que páginas, texto y enlaces son los mismos y están en el mismo sitio.
- `publica.py`: lo hace todo: pinta desde `original/`, comprueba el texto, deja el PDF en su carpeta con el mismo nombre y rehace lo que sale de él: las hojas de la landing (`<carpeta>/img/portada-guia.webp` y `calendario-guia.webp` o `hoja-sesiones.webp`), la portada de «Guías gratis» (`fuente/guias-pdf/portadas/`) y la portada del boletín (`correo/boletin/<fecha>-guia.jpg`). Después, `bash fuente/generar.sh`.

Corrección del 29/12/2026 en «primeras semanas», para que diga lo mismo que el vídeo del 3/1/2027: página 3, «en mayo» en lugar de «en marzo» (dos veces); página 5, descanso «al menos minuto y medio o dos» y plancha «entre quince y veinte segundos». Está hecha dentro del PDF de `original/` y del publicado, sin mover nada más: volver a pintar la capa la conserva.

A 22/12/2026: mes a mes, entre 51 y 69 mejoras por página; primeras semanas, entre 51 y 68. 3.000 y 2.382 palabras, 32 y 15 enlaces: los mismos. Cada PDF pesa 868 KB (antes, unos 980).

Reglas que se siguieron:

- Las casillas, los huecos y las celdas para escribir se quedan vacíos.
- Aro y sombra solo en las imágenes de esquinas redondeadas; las que traen su propio fondo (el espejo, la gráfica) se dejan como están.
- Único cambio que no es adorno: en la página 6 de «mes a mes», el pie «la báscula marca lo mismo, o más» de la caja «= igual» era letra oscura sobre caja oscura y 2 pt más ancho que la caja; ahora va en claro y al 90 % de su tamaño. Las palabras son las mismas. Si Pelayo lo prefiere como estaba, se quita ese ajuste de `futuro_pdf.py`.

Para volver a la guía de antes: copiar el PDF de `original/` a su carpeta y llamar a `publica.miniaturas(<guía>)`.

Hace falta: pikepdf, pdfplumber, Pillow y `pdftoppm` (Poppler).
