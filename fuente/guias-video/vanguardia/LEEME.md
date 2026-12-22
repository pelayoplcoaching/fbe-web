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

Las landings anteriores (`guia-primeras-semanas/` y las de 2026) no llevan esta capa.
