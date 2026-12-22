# Pruebas automáticas

Todo se ejecuta contra la web ya generada (la carpeta raíz del repo), con un servidor local parecido a GitHub Pages.

```
bash fuente/generar.sh                 # regenera la web (modo pruebas: noindex)
node fuente/pruebas/todas.mjs rapidas  # pruebas de funciones y enlaces (~4 min)
node fuente/pruebas/todas.mjs          # además: desbordes, tarjetas y accesibilidad en todas las páginas (~20 min)
```

- `comun.mjs`: raíz del sitio, Playwright y servidor (gzip, caché de 10 min).
- `calculadoras-1*.mjs`, `calculadoras-2.mjs`, `calculadoras-3.mjs`, `diez-mejoras.mjs`: cálculos e interacción de las herramientas.
- `extras.mjs`, `mitos.mjs`, `resaltado.mjs`, `secciones.mjs`: buscador, glosario, archivo, Mis resultados, sin conexión, mitos y secciones nuevas.
- `enlaces.mjs`: enlaces internos, anclas, imágenes y sitemap.
- `esencial.mjs`: FBE Esencial. La función de reserva (`formularios/funciones/esencial.mjs`) con Stripe simulado: ventanas, plazas, pago y comprobación; y los estados de `esencial.html` (pronto, abierto, casi, lleno, cerrado, error) y la página de gracias.
- `estrecho.mjs` (22/12/2026): a 320 px de ancho ninguna página de la raíz ensancha el documento (tarda 1 min 20 s y va también en las rápidas). Acepta ancho y páginas: `node estrecho.mjs 360 glosario`. Los desvíos cortos no cuentan; la landing `guia-fuerza-segun-nivel/` se sale 20 px a 320 y está pendiente.
- `portada-corta.mjs` (22/12/2026): los siete bloques que salieron de la portada están enteros y en orden en `la-app-por-dentro.html`, la portada lleva a ella, está en el mapa del sitio y en el buscador, ninguna captura repetida se queda sin imagen y el guion de la portada funciona en las dos. Va en las rápidas.
- `desbordes.mjs`: nada se sale de la pantalla (1280 y 390 px, claro y oscuro). Acepta páginas sueltas: `node desbordes.mjs glosario mitos`.
- `cajas.mjs`: ningún texto se sale de su tarjeta (1280, 1100 y 390 px).
- `accesibilidad.mjs`: axe-core (WCAG 2.2 AA). Necesita `npm i` en esta carpeta. Falla si hay errores graves.
- Las capturas y el informe de axe van a la carpeta temporal del sistema (`fbe-pruebas`).
- `anadidos.mjs` (22/12/2026): los once añadidos pequeños de las 150 mejoras. La fila de medios sale de «En los medios» y va sin logotipos; los tres avisos usan `.tool-aviso`; Gracias de Pedir plaza lleva su foto; `piezas.html` tiene noindex y no está en el mapa del sitio, el buscador, llms.txt, `sw.js` ni enlazada desde ninguna página; en móvil, los puntos del mapa miden 36 px o más y la barra de filtros aparece, filtra de verdad y se quita en el pie; ningún botón de herramienta baja de 44 px; y los enlaces de texto que salen de la web y los PDF llevan su marca. Puerto 4288.
- Ojo con `todas.mjs` entero (22/12/2026): con 197 páginas, `desbordes.mjs` de todas tardaba más de media hora guardando una captura de página entera por tamaño y se cortaba. Desde `todas.mjs` va con `FBE_SIN_FOTOS=1` (comprueba lo mismo, sin guardar capturas) y cada prueba tiene 45 min. Para ir más rápido a mano, dos mitades a la vez: `FBE_SIN_FOTOS=1 FBE_PUERTO=4292 node fuente/pruebas/desbordes.mjs <páginas>` junto a otra tanda con el puerto de siempre.
- `video-bucle.mjs` (23/12/2026): el vídeo en bucle de la app en «La app por dentro». Lleva `muted`, `loop`, `playsinline`, `preload="none"`, póster, tamaño y descripción, y no lleva `autoplay`; está solo en esa página; `sw.js` no lo toca. Con el navegador: el hueco tiene su forma antes de cargar, se pone en marcha al verse, se para al dejar de verse, el botón lo para y lo reanuda, se para con `html.quieto`, y con «reducir movimiento» ni arranca ni se descarga hasta pulsar. Puerto 4289. Si el navegador de pruebas no reprodujera H.264, se salta lo que depende de reproducir y lo dice. Desde el 23/12 (00:40) comprueba también FBE Esencial: no nombra nunca `app-bucle` (el vídeo de FBE Equipo) y solo lleva vídeo si existe el suyo en `fuente/web-vid/esencial-bucle.*`.
