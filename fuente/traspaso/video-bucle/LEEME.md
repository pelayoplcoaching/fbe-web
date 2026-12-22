# El vídeo en bucle de la app, para la web (traspaso)

Escrito el 22/12/2026 a las 23:40 por la sesión de la app (FBE Equipo). **Pelayo pidió a las 23:16: «quiero colocar esto».** La sesión de la app no toca el repositorio de la web: lo coloca la sesión de la web, que esa noche estaba publicando (commit de las 23:17).

## Qué es

- La demo de FBE Equipo en un móvil, sin datos reales (la cuenta de muestra, «Ana López»): Hoy → abrir la sesión → apuntar una serie → Progreso.
- `bucle.mp4`: 480 × 1040 px (vertical, proporción de iPhone), 16,7 segundos, 30 fps, H.264, **sin sonido**, 937 KB. Hecho para repetirse.
- `bucle.jpg`: su primera imagen, para el póster (57 KB).
- Grabado el 21/12/2026, antes de «la tanda de ordenar» de la app (v0.363–0.368): la barra de abajo y algún detalle han cambiado un poco desde entonces. Si se quiere al día, se puede volver a grabar desde la sesión de la app.

## Dónde están los archivos

En el repositorio `fbe-web`, **rama `video-bucle`** (sale de `main` 683589f; no toca nada más): carpeta `fuente/traspaso/video-bucle/` con `bucle.mp4`, `bucle.jpg` y esta nota. La rama no se publica sola: GitHub Pages solo sirve `main`.

Si la rama no estuviera, Pelayo tiene los dos archivos en el chat de la app.

## Dónde lo pondría (criterio de la sesión de la app; decide la de la web)

1. **«La app por dentro»** (`la-app-por-dentro.html`), arriba, junto a la cabecera corta: es la página que enseña la app y hoy solo tiene capturas quietas.
2. **FBE Esencial** (`esencial.html`), cuando se abra el 3/1/2027. Lo propuso la revisión de negocio del 9/12 («la demo de la app en bucle en la página de FBE Esencial»). Ojo: este vídeo es el de FBE Equipo; el de Esencial que existe (`ficha-esencial.mp4`, 27 s) es el de la ficha del App Store, no un bucle.

No lo pondría en la portada: se acaba de acortar (tanda 4).

## Cómo ponerlo

- `<video>` con `muted`, `loop`, `playsinline`, `preload="none"` y `poster`; `width` y `height` reales para que no salte la página.
- **Que no se mueva solo si la persona tiene «reducir movimiento»** ni con «sin animaciones» del panel Aa: en esos casos, el póster y un botón de reproducir. Es movimiento continuo: la regla de la casa pide que se pare cuando su sección no se ve (lo hace `luz.js` con las animaciones).
- Empezar a reproducir solo cuando entra en pantalla.
- Un texto alternativo o `aria-label` que diga lo que se ve («La app en marcha: el día, la sesión, apuntar una serie y el progreso»). **La frase que salga a la vista, si hay alguna nueva, la tiene que leer Pelayo.**
- Sin marco de teléfono dibujado si la página ya usa capturas con su marco: el mismo que ellas.
- Revisar el peso: 937 KB con `preload="none"` no cuenta al abrir la página.

## Lo que Pelayo ha dicho

Solo «quiero colocar esto». No ha elegido página ni ha visto ninguna frase nueva.
