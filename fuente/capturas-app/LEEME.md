# Capturas de la app (demo de FBE Esencial)

Hace capturas de móvil (1170 × 2532) de la cuenta de demostración de la app de atletas, sin datos reales.
No toca el repositorio de la app: lo clona en solo lectura, lo construye y sirve `dist/` en local.

```
git clone https://github.com/pelayoplcoaching/fbe-equipo /tmp/fbe-equipo && cd /tmp/fbe-equipo
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci && npm run build
node /home/claude/fbe-web/fuente/capturas-app/capturas.mjs todo   # o: marina | tomas
```
(Se lanza desde la carpeta de la app; `FBE_APP_DIST=<ruta>` si `dist/` está en otro sitio.)

Salen en /tmp/capturas. La fecha de la app se fija en el lunes 11/1/2027 y se ocultan la banda «Demo», la tarjeta de aniversario y el aviso de notificaciones.

- Marina (nueva): cuestionario de salud, Hoy de la semana 1, portada del Día 1, ejercicio, kilos con el teclado, descanso y serie apuntada.
- Tomás: tarjeta y ventana de «Tus marcas» (semana 4) y su Hoy de la semana 5 («Novato 2 días», «Desde aquí, la app»).

Hechas el 30/11/2026 para el clip 5 del vídeo del 3/1/2027. Si la app cambia antes, se rehacen igual.
