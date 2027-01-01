# Una sola fuente por semana

Cada domingo hay un archivo, `semanas/<fecha>.md`. De ahí salen el correo de MailerLite y el artículo de la web: el texto se escribe (y se corrige) una vez.

## Antes de enviar
1. Copiar el de la semana anterior y cambiar la cabecera y el texto. En `video:`, solo el código del vídeo (lo que va detrás de youtu.be/).
2. `python3 fuente/correos/semana.py <fecha>` escribe `correos/boletines/<fecha>-semana.html`, que se sube tal cual al borrador de MailerLite. Avisa si falta el vídeo o la portada de la guía.
3. Pasar el comprobador de bandeja de MailerLite al borrador. Lo programa o lo envía Pelayo.

## Cuando ya ha salido (la tarea de los lunes)
1. Poner en `u:` la dirección de la versión web del envío.
2. `python3 fuente/correos/semana.py <fecha> --web` escribe el artículo (`articulos/<archivo>.md`) y añade la línea de `boletin.json`.
3. `bash fuente/generar.sh` y las pruebas de siempre.
Si Pelayo cambió algo en MailerLite a última hora, se cambia también aquí antes del paso 2: manda lo que se envió.

## La cabecera
- Para los dos: `archivo` (nombre del .md del artículo), `slug`, `tema` (el nombre de la campaña sin «Newsletter · »), `titulo`, `corto`, `desc`, `img`, `rel`, `video`, `u`.
- Solo el correo: `asunto`, `pre` (lo que se lee en la bandeja), `cabecera` (clara u oscura), `h1` (línea | línea en morado; ` / ` parte), `entradilla`, `foto` (dirección | descripción), `minutos`, `signo` (el del recuadro negro; si no se pone, !), `tarjetas` (3 o 4: `arriba=abajo`, con * la morada), `pie_tarjetas`, `etiquetas` (una tanda por estudio, separadas por ;), `imagen`, `pasos` (cuatro), `claves` (tres: icono=título=texto), `frase`, `tarea`, `guia` (PDF de la web | nombre | texto; el botón va siempre directo al PDF), `pie_video`, `turno`.
- Diseño 2 (los cuatro de enero de 2027, 22/12/2026): `diseno: 2` hace que el correo lo pinte `correos/semana2.py` (mismo texto, otra ropa; sin esa línea sale el diseño de siempre, byte a byte). Con él: `motivo` (casillas, cinta, discos o gotas: el dibujo pequeño sobre cada sección) y `graficos` (uno por cifra, separados por `;`: `-`, `puntos N M`, `marcas N`, `rango A B MAX` o `barras P1 P2`). Las miniaturas de arcilla son opcionales y van por nombre en `correo/boletin/`: `<fecha>-p1`…`-p5`, `-analogia`, `-c1`…`-c3`, `-tarea`, `-cierre`, `-video` (las deja `correos/boletines/imagenes2.py`); la que falte cierra su hueco. Después de generar: `python3 fuente/correos/boletines/mismo_texto.py <antes> <después>`.
- Diseño 3 (27/12/2026 y 3/1/2027, 22/12/2026): `diseno: 3` lo pinta `correos/semana3.py`, que es el diseño 2 con una capa futurista encima (esquineras de visor, nodos, sombras duras, trazos) y sin ninguna imagen nueva: el fonendo vuelve a ser el emoji. Vale con `cabecera: clara` u `oscura`, y trae dos motivos más: `motivo: meses` y `motivo: semanas`. Mismas piezas que el diseño 2 (`graficos`, `promo`, `promo_final`; a las tarjetas les puede faltar el pie). `semana3.HECHAS` dice qué mejoras de la capa han entrado en el último correo pintado.
- Botón del vídeo también arriba (1/1/2027, con el OK de Pelayo): `boton_arriba: si` pone un segundo «VER EL VÍDEO» tras la entradilla, dorado sobre cabecera oscura y morado sobre clara. Sale con el mismo enlace que el de abajo (`video:`; sin él, el canal). **Ojo al cambiar el enlace a mano en MailerLite: ahora son dos botones.**
- `guia_arriba: si` (con `boton_arriba: si`) pone debajo «Descargar la guía gratis (PDF)», directo al PDF, en hueco para que mande el vídeo. La tarjeta de la guía de abajo se queda. Lo llevan los cinco de enero de 2027 (pedido de Pelayo).
- `--siempre` pinta el diseño de siempre aunque el .md diga `diseno: 2` o `3` y escribe `boletines/<fecha>-siempre.html`, que es lo que está subido a MailerLite en los cinco de enero de 2027.
- Tarjetas moradas de aviso: `promo` (tras la evidencia) y `promo_final` (tras el vídeo): etiqueta | sobretítulo | título | párrafo // párrafo | botón | enlace | pie. Nunca pasan a la web. Con `diseno: 2` admiten un octavo campo, la imagen de cabecera de la tarjeta (ruta dentro de la web, p. ej. `correo/cabeceras/revision-suscripcion.jpg`), y el pie puede ir vacío.

## El texto
Markdown sencillo, el de los artículos. Primer párrafo: la entrada. `**Etiqueta:** texto` en un párrafo suelto: recuadro negro. Tres puntos que empiezan por una cifra en negrita: las tres cifras. `> `: cita del vídeo. Tres secciones, con estos títulos: «Lo que cambia» (una frase y `1. **título** texto`), «La evidencia» (por estudio: referencia en negrita, comentario y doi) y «Qué hacer con esto».
Un párrafo que empieza por `[correo] ` sale solo en el correo; por `[web] `, solo en la web; por `[medico] `, en el recuadro del fonendo.

El 27/12/2026 y el 3/1/2027 están pasados a este formato y dan, palabra por palabra, los borradores que hay en MailerLite (comprobado el 22/12/2026).
