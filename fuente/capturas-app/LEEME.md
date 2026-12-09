# Capturas y clips de la app (demo de FBE Esencial)

Hace capturas y clips de vídeo de móvil (1170 × 2532) de la cuenta de demostración de la app de atletas, sin datos reales.
No toca el repositorio de la app: lo clona en solo lectura, lo construye y sirve `dist/` en local.

```
git clone https://github.com/pelayoplcoaching/fbe-equipo /tmp/fbe-equipo && cd /tmp/fbe-equipo
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci && npm run build
node /home/claude/fbe-web/fuente/capturas-app/capturas.mjs todo   # capturas; o: marina | tomas
node /home/claude/fbe-web/fuente/capturas-app/clips.mjs todo      # clips de vídeo; o: marina | tomas
node /home/claude/fbe-web/fuente/capturas-app/montaje.mjs         # el montaje 16:9 con los clips
```
(Se lanza desde la carpeta de la app; `FBE_APP_DIST=<ruta>` si `dist/` está en otro sitio.)

La fecha de la app se fija en el lunes 11/1/2027 y se ocultan la banda «Demo», la tarjeta de aniversario y el aviso de notificaciones.

## Capturas (`capturas.mjs`, salen en /tmp/capturas)
- Marina (nueva): cuestionario de salud, Hoy de la semana 1, portada del Día 1, ejercicio, kilos con el teclado, descanso y serie apuntada.
- Tomás: tarjeta y ventana de «Tus marcas» (semana 4), su Hoy de la semana 5 («Novato 2 días», «Desde aquí, la app») y Progreso (Destacados y Fuerza).

Las dos de la página de FBE Esencial (`fuente/web-img/esencial-hoy.webp` y `esencial-progreso.webp`, 702 × 1519) salen de `05-semana5-hoy` y `06a-progreso-destacados` hechas con `FBE_OUT=/tmp/capturas-web FBE_ALTO=797 node .../capturas.mjs tomas`, con una franja de 141 px arriba del color de la cabecera (el hueco de la barra de estado del móvil: sin ella, la esquina redonda del marco cortaba el título) y reducidas a 702 × 1519.

Hechas el 30/11/2026 para el clip 5 del vídeo del 3/1/2027. Si la app cambia antes, se rehacen igual.

## Clips de vídeo (`clips.mjs` y `montaje.mjs`, salen en /tmp/clips; 9/12/2026)
Graba la pantalla con el screencast de Chromium (un fotograma cada vez que cambia, con su hora) y ffmpeg lo pasa a MP4 (H.264, 30 fps, sin sonido). Imita la app instalada en un iPhone: el servidor local cambia `env(safe-area-inset-top/bottom)` por 47 y 34 px (`FBE_SIN_HUECOS=1` lo quita). Cada toque deja un círculo blanco suave (`FBE_SIN_TOQUES=1` lo quita).

- `1-cuestionario-salud`: Marina contesta «No» a las preguntas de salud, envía y sale «No hace falta que te vea un médico antes de empezar».
- `2-semana-1`: la bienvenida, «Lo que vas a hacer» (los cinco ejercicios con «Te sobran 4-5») y la portada del Día 1.
- `3-apuntar-kilos`: 40 kg y 12 repeticiones con el teclado de la app, «sobran 4», serie hecha y el descanso.
- `4-tus-marcas`: Tomás abre «Tus marcas» de la semana 4.
- `5-semana-5`: la semana 5 de Tomás, que prepara la app («Desde aquí, la app»).
- `marcas.json`: el segundo de cada momento de cada clip (lo usa el montaje para cortar).
- `clip5-demo-app-16x9.mp4` (montaje.mjs): 1920 × 1080, unos 13 s, los cuatro primeros trozos en un móvil con el rótulo «FBE Esencial · fuerzabasadaenevidencia.com/esencial» (dirección del clip 5 en el doc del proyecto «claude/esencial-lanzamiento-enero.md»), y `rotulo-transparente.png`.

Hechos el 9/12/2026 con la app v0.306 y mandados a Pelayo para Dylan (en un zip, con una nota de qué trozo encaja con cada frase).
