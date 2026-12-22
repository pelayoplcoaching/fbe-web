# Capa «vanguardia» de las landings de las guías de vídeo (22/12/2026)

Pedido de Pelayo: 100 mejoras visuales por landing, estilo vanguardista/futurista, sin tocar el contenido. Se aplica a las cuatro landings de enero de 2027: `guia-cinco-casillas/`, `guia-cintura/`, `guia-ultima-serie/` y `guia-testosterona/`.

- `vanguardia.css`: la hoja de estilos de la capa. Solo pinta (sombras duras, esquineras, filos de luz, rombos, reglas de marcas, órbitas): no cambia medidas ni saltos de línea. Solo ASCII. Lo poco que se mueve (el satélite del fondo y la órbita de la flecha) va dentro de `prefers-reduced-motion:no-preference`.
- `vanguardia.py`: `pon(carpeta)` añade a `index.html` la línea que carga la hoja y los adornos sin texto (`aria-hidden`): el fondo fijo (`.vg-fondo`), los de la cabecera (`.vg-h`), los de cada sección (`.vg-s`, con su número en `--k`) y las esquineras de la cita (`.vg-esq`); y copia `vanguardia.css` a la carpeta. Lleva la lista numerada de mejoras (`L`) con el selector que tiene que existir para que cada una cuente.
- Cada `landing.py` termina llamando a `vanguardia.pon(SAL)`. Con `FBE_VANGUARDIA=0` sale la landing de antes.
- `python3 vanguardia.py cuenta <carpeta> [detalle]`: cuántas mejoras tocan a esa landing. A 22/12/2026: cinco casillas 158, cintura 162, última serie 158 y testosterona 158 (de 163 de la lista).

Reglas que se siguieron y que conviene mantener:

- Los adornos van detrás del texto: la cabecera y cada sección son un contexto de apilamiento (`z-index:0`) y sus adornos van con `z-index:-1`.
- Nada que sobresalga por la derecha de una caja de texto: en móviles estrechos crea barra de desplazamiento. Las sombras y los contornos (`outline`) no cuentan; las cajas de verdad (los `::before`/`::after` y lo inyectado), sí.
- Al añadir una sombra a una pieza que ya tenía resplandor hay que repetir el resplandor en la misma regla (`box-shadow` no se suma).
- Los círculos, casillas y huecos que son para marcar se quedan vacíos.

Comprobaciones hechas (con Playwright, a 1280, 390 y 320 px): el texto visible, los enlaces, las imágenes y el título son los mismos que antes; ninguna pieza cambia de sitio ni de tamaño; nada desborda. Además, `node fuente/pruebas/desbordes.mjs guia-cinco-casillas/index guia-cintura/index guia-ultima-serie/index guia-testosterona/index` y `node fuente/pruebas/todas.mjs rapidas`.

## Las dos landings hechas a mano: 27/12/2026 y 3/1/2027 (22/12/2026)

Pedido de Pelayo: lo mismo (100 mejoras por landing, sin tocar el contenido) para `guia-mes-a-mes/` y `guia-primeras-semanas/`. Estas dos no tienen `landing.py`: son carpetas sueltas con su `index.html` escrito a mano. Usan las mismas piezas `.fbe-*` que las de enero, así que les vale la misma hoja.

- `python3 fuente/guias-video/vanguardia/vanguardia.py fija [carpeta…]`: pone en `index.html` la línea de la hoja y los adornos (igual que `pon`), pone en `gracias.html` la hoja y el fondo fijo, y escribe `<carpeta>/vanguardia.css` = `vanguardia.css` + las hojas propias de esa carpeta (`FIJAS`). Se puede repetir: si ya está puesta, solo rehace la hoja. Al cambiar `vanguardia.css` o un `mas-*.css` hay que volver a pasarlo.
- `mas-mes-a-mes.css`: la cabecera de esta landing es oscura (trazos de la capa en lila claro, esquineras de visor, etiqueta y casillas a su color) y lleva el calendario de cuatro tramos (`.fbe-tl`): sombra dura (la del último tramo, de oro), número en trazo hueco, píldora con aro, rombo delante del título, marca de regla delante de «Notas» y «Es», fila «Toca» con borde de trazos, y en móvil el carril con remate de oro.
- `mas-primeras-semanas.css`: el bloque de FBE Esencial (`.fbe-esen`), que la página enseña sola del 3 al 10/1/2027 (se ve antes con `?esencial=abierto` o `?esencial=cerrado`).
- `mas-gracias.css`: la tarjeta de la página de gracias (`.fbe-ok`). No entra en la cuenta de las 100.
- Recuento (`L` + `L_MAS`): `guia-mes-a-mes` 148 (136 de la lista común + 12 propias) y `guia-primeras-semanas` 159 (151 a la vista hoy + 8 del bloque de FBE Esencial).
- Ojo en móviles de 320 px: en «mes a mes» la etiqueta de «Descarga gratuita» es más ancha y la línea de luz de la capa sacaba la página 1 px; va más corta por debajo de 360 px (`mas-mes-a-mes.css`).
- El formulario de estas dos es el insertado de MailerLite (`.ml-embedded` dentro de `.fbe-form`): la capa solo adorna el marco, con piezas que no reciben clics, y no toca nada de dentro.

Comprobado igual que las de enero (texto, enlaces, imágenes, título, alto de página y cada pieza en su sitio y de su tamaño, a 1280, 390 y 320 px, también con el bloque de FBE Esencial abierto y cerrado y en las dos páginas de gracias), más `desbordes.mjs` en las cuatro páginas y `todas.mjs rapidas`.

Las landings de 2026 anteriores a estas no llevan la capa.
