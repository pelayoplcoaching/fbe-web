# Web de Fuerza Basada en Evidencia (fbe-web)

Sitio estático de Pelayo Fernández Cidón (médico internista y entrenador). Se publica con GitHub Pages desde `main`, carpeta raíz. Dirección: https://fuerzabasadaenevidencia.com (en marcha desde el 23/11/2026, 21:30; la de prueba, https://pelayoplcoaching.github.io/fbe-web/, redirige al dominio).

**Este archivo es el índice.** Aquí van las reglas que valen siempre, cómo generar y publicar, y dónde está cada cosa. El detalle de cada parte está en `fuente/notas/` (mapa más abajo): antes de tocar una parte, lee su archivo. Lo nuevo que se aprenda se apunta en el archivo de su tema (o en uno nuevo, añadido al mapa), no aquí; aquí solo entra lo que vale para cualquier tarea. Reorganizado el 18/12/2026 con el OK de Pelayo: el texto de antes está entero en esos archivos, palabra por palabra.
Si una tarea programada o un documento dice «sección X de CLAUDE.md», esa sección está en el archivo que indica el mapa, con el mismo título.

## Cómo se genera
Los `.html`, `fbe.css`, `fbe.js` e `img/` de la raíz son SALIDA. No se editan a mano: se regeneran desde `fuente/`.

```
bash fuente/generar.sh                 # genera todo, imágenes para compartir, repone noindex/robots y pasa ver3.mjs
node fuente/pruebas/todas.mjs rapidas  # pruebas de funciones y enlaces
node fuente/pruebas/todas.mjs          # todas (también desbordes, tarjetas y accesibilidad)
```
(Lo que hace generar.sh por dentro: `cat sitio-cab.py interior.py > sitio.py && python3 sitio.py`, `node og.mjs`, reponer noindex y `node ver3.mjs`. Con `FBE_PUBLICAR=1` no repone el noindex: solo al pasar al dominio.)
- Pruebas en `fuente/pruebas/` (ver su LEEME.md). Antes vivían en /tmp y se perdían al reiniciar.

- `sitio-cab.py`: portada. Encadena `landing5.py` -> `landing4.py` -> `landing3.py` -> `landing2.py` (cada uno parchea al anterior) con `estilo3/4/5.css` y `guion3/4/5.js`. Capturas de la app en `w3/`.
- `interior.py`: Quién soy, Programas, Puesta a punto, Guías, Newsletter, Dudas, 404, favicon, sitemap, robots.
- `portada_corta.py` (22/12/2026): al final, saca siete bloques de la portada, enteros, a `la-app-por-dentro.html`. Si cambias un bloque de la portada, mira ahí (detalle: «Tanda 4» en `fuente/notas/diseno.md`). Desde el 23/12/2026 pone también en su cabecera el vídeo en bucle de la app (`fuente/web-vid/` → `vid/`; detalle: «Vídeo en bucle de la app» en la misma nota). FBE Esencial lleva el suyo (`esencial-bucle`, se graba con `fuente/capturas-app/bucle.mjs`); el de FBE Equipo (`app-bucle`) no va ahí.
- `orto.py` (22/12/2026): lo último; une cada cifra con su unidad (`<x-nb>`) sin cambiar el texto.
- `conector.py` (24/12/2026): después de `ia.py`, escribe `conector-indice.json`, lo que busca el conector para ChatGPT y Claude (`fuente/conector/`). Se actualiza solo con cada publicación; no hay que tocar el conector. Netlify lo publica solo desde la rama `conector` (no borrarla; cada empujón gasta 15 créditos).
- `piezas_pag.py` (22/12/2026): `piezas.html`, hoja interna con todas las piezas juntas (sin enlazar, noindex). Si creas una pieza nueva, añádela ahí (detalle: «Balance de las 150 y los once añadidos» en `fuente/notas/diseno.md`).
- `sitio.css` y `mini.js`: estilos y guion comunes de las interiores (se añaden por tandas al final).
- `ext/`: el trazo del lobo (copiado de la app) y 10 recetas de muestra.
- Todo lo demás de cómo está hecha (imágenes de `web-img/`, letra, `futuro.css`, `luz.js`, formulario del boletín, `correo/`, desvíos, og.mjs...): `fuente/notas/estructura.md`.

## Reglas
- Responder a Pelayo en español llano (no es programador), resultado primero.
- Desde el 23/11/2026 la web va en el dominio: hay `CNAME` en la raíz y `generar.sh` publica siempre (sin noindex, robots que deja entrar). Llevan noindex fijo solo gracias, pedir plaza, tarifas, Mi panel, Mis resultados, sin conexión, la 404 y los desvíos viejos; en las landings de guías, solo su gracias.html. `FBE_PRUEBAS=1` vuelve al modo pruebas (no usarlo para publicar).
- Correo publico aprobado por Pelayo el 20/11/2026: pelayofbe@fuerzabasadaenevidencia.com (buzon de IONOS). Va por defecto en `FBE_CORREO` (sitio-cab.py), escrito con entidades HTML para despistar a los robots. Su Gmail personal no se publica nunca.
- No cambiar DNS ni nada en IONOS o MailerLite sin su visto bueno expreso. Nunca tocar los registros MX ni los subdominios `atletas.` y `calculadoradeproteina.`.
- No inventar datos (precios, plazos, cifras, testimonios). Los textos de testimonios son extractos de su web actual.
- CSS nuevo: solo ASCII, colores por tokens (`--noche`, `--marca`, `--marca-clara`, `--oro`, `--sup`, `--fondo`, `--tinta`, `--lila`...) con versión oscura, movimiento respetando `prefers-reduced-motion`.
- Redondeos de esquina: solo las seis fichas `--r-1`…`--r-6` de `fuente/equi.css` (.2, .4, .7, 1, 1.4 y 2 rem), la píldora (99px) y el círculo; lo vigila `pruebas/piezas.mjs`. Lo futurista no se quita (pedido de Pelayo, 22/12/2026): ver «150 mejoras «equilibrio»» en `fuente/notas/diseno.md`.
- La clase `.tema` es el botón claro/oscuro: no reutilizarla. Fuera de un artifact hace falta `[hidden]{display:none!important}` e `img{height:auto}`.
- Las fotos de personas reales (retrato, testimonios) deben ser fotos reales, nunca generadas. De Pelayo valen también los retoques de fotos suyas (luz, fondo, nitidez) que él apruebe. Única excepción generada, decidida por él el 22/12/2026: las dos escenas de manos, sin cara ni cuerpo (`foto-ia-teclado` y `foto-ia-barra`), siempre con la etiqueta «Imagen generada con IA». Las escenas generadas con su cara o su cuerpo las descartó y no se publican (ver «Fotos de Pelayo» en `fuente/notas/diseno.md`).

## Otras reglas de Pelayo (valen siempre)
- No cambiar nada en IONOS, MailerLite, Stripe ni el dominio sin su OK expreso. En MailerLite, nunca pulsar «Enviar» ni cambiar ajustes de la cuenta.
- Si falta un dato (precio, plazo, cifra, testimonio), preguntárselo: nunca rellenarlo.
- No publicar su correo sin que lo diga. El público es pelayofbe@fuerzabasadaenevidencia.com; su Gmail, nunca.
- Antes de subir cambios: que nada se salga de la pantalla en móvil (`node fuente/pruebas/desbordes.mjs <páginas>`) y que no haya enlaces rotos (`node fuente/pruebas/todas.mjs rapidas`).
- La app de atletas es otro repositorio (pelayoplcoaching/fbe-equipo) y se lleva en otra conversación: aquí se puede leer, nunca editar ni subir.
- Nunca manejar contraseñas, tokens, claves de Stripe ni secretos de webhooks: los pone Pelayo donde toque.
- Boletines: el botón de la guía va siempre directo al PDF. Remitente de todos los correos de MailerLite (campañas y automáticos), desde el 22/12/2026 con el OK de Pelayo: **newsletter@pelayoplcoaching.com**, con «responder a» pelayofbe@fuerzabasadaenevidencia.com (del 18 al 22/12 salieron de pelayofbe@ y caían en spam en Hotmail, Outlook y Yahoo; detalle en `fuente/notas/correos.md`).
- La web antigua de MailerLite (sitio 177580634923861136) se borró el 18/12/2026. Si aun así entrara alguna alta por ella, se da de baja sin preguntar (detalle en `fuente/notas/correos.md`).
- FBE Esencial (esencial.html) sigue oculta hasta el vídeo del 3/1/2027 y el botón del App Store, apagado: los dos se encienden solo con su OK (detalle en `fuente/notas/esencial.md`).
- «Recomienda FBE Esencial» (recomienda.html) y el curso para sanitarios (curso-sanitarios.html), del 25/12/2026, están ocultos. Precio, mínimo, comisión y topes ya los decidió Pelayo; lo que sale como «por confirmar» es propuesta y espera su OK. No se encienden ni se toca Stripe sin él (detalle al final de `fuente/notas/esencial.md` y de `fuente/notas/secciones.md`, y en `fuente/recomienda/LEEME.md`). Tampoco el curso «Pasa la ITV: tu cuerpo a partir de los 45» (curso-45.html, 27/12/2026): oculto, y sin precio, mínimo ni fecha decididos.

## Archivos que no se borran ni se renombran
- `google81c653d59577a92c.html` (verificación de Search Console) y `CNAME` (dominio).
- `condiciones-<fecha>.pdf`: copia fechada de cada versión publicada de las condiciones.
- `correo/` entero (bienvenida, `correo/revision/`, `correo/boletin/`, `correo/cabeceras/`): los correos ya enviados cargan de ahí sus imágenes.
- `revision/pago.css`: lo carga la página de pago de la Revisión en MailerLite.
- `baraja/` y `pdf/baraja-fbe.pdf`: las cartas y la hoja para imprimir. No las escribe `generar.sh`, sino `node fuente/baraja/haz.mjs`.
- `pdf/`: las guías gratuitas y sus muestras. No la escribe `generar.sh` (sale de `fuente/guias-pdf/publica.py`) y los correos enlazan a sus archivos.
- `conector-indice.json`, `chatgpt-y-claude.html` y `privacidad-conector.html`: la biblioteca, la ayuda y la privacidad del conector para ChatGPT y Claude; los directorios guardan esas direcciones (detalle en `fuente/notas/herramientas.md` y `fuente/conector/LEEME.md`).
- `a-moverse/`: la sesión que abre la madre o el padre desde «Entrena con tus padres» (`fuente/padres.py`). Los enlaces mandados por WhatsApp apuntan ahí: ni se borra, ni se renombra, ni se reordenan las variantes de `fuente/padres/ejercicios.json` (detalle al final de `fuente/notas/herramientas.md`).
- `pegatinas-lobo/`: las 200 pegatinas de `pegatinas.html`. No las escribe `generar.sh`, sino `fuente/pegatinas/coloca.py`.
- `postura/`: el detector de la prueba de la silla con la cámara (silla-camara.html). Va en la propia web para que el vídeo no salga del móvil.
- `img/foto-pelayo.webp` (retrato principal, 720×900): la cargan también la página de pago de la Revisión en MailerLite y las landings de guías. Para cambiar la foto se sustituye `fuente/web-img/foto-pelayo.webp` con el mismo tamaño (ver «Retrato principal y cabecera de la portada» en `fuente/notas/diseno.md`).

## Ojo: nombres que ya tienen dueño
- `.tema` (botón claro/oscuro), `.sube` (aparición al hacer scroll), `.fin`, `.m`, `.v`, `.linea`, `.an`, `.ans` (globales de la portada; las animaciones usan `.anim`), `.late` (estrella), `.aviso-app`/`.aviso-t` (avisos), `.escena` (el móvil de la cabecera de la portada), `.hero-yo`/`.hero-yo-m` (su foto en la cabecera de la portada): no reutilizarlos. En el semáforo se usan `l-r/l-a/l-v` y `k-*`; los puntos de tipo, `km`, `kv`, `kf`.
- `.btn::after` es la flecha de los botones y `.btn::before` su brillo (estilo4.css).
- `.vb`, `.vb-m`, `.vb-v`, `.vb-b`, `.vb-on` y el id `vb` son el vídeo en bucle de la app (cabecera de «La app por dentro»).
- `.rubrica` y el id `rub` son la rúbrica de Pelayo (una marca dibujada, no su firma legal): el trazo va una sola vez por página, en el pie común, y el resto lo repite con `<use>` (ver «La rúbrica» en `fuente/notas/diseno.md`).
- `data-n` lo usa el contador de cifras de la portada (guion3.js) y machaca el contenido: no ponerlo en nada que pueda salir en la portada.
- `.empieza .fases.claras button` pisa el estado pulsado: se repone con `[aria-pressed="true"]`.
- En `content:` de CSS, tras un escape va un espacio («\DA ltimo»). Los degradados SVG, con `style="stroke:url(#id)"` en el propio SVG. El formulario de las herramientas es una rejilla: `float` no hace nada dentro.
- Clases que un guion pone y no están en el HTML: el CSS por página (PurgeCSS) las quita; añadir el prefijo a `SEGURAS` de `fuente/estilos.mjs` o rehacer `fuente/css-dinamicas.json` (ver `estructura.md`).

## Mapa de las notas (`fuente/notas/`)
- `estructura.md`: cómo está hecha la web por dentro. «Cómo se genera (detalle)» (imágenes de `web-img/`, fotos reales, letra Archivo, privacidad, `futuro.css`, `luz.js`, formulario del boletín, imágenes de `correo/`, gracias.html, desvíos de la web vieja, og.mjs), «Mejoras del 24/11/2026» (direcciones cortas y QR, letra de reserva, recetas con foto, Umami, CSS por página, boletines como artículos) y «Análisis del 8/12/2026» (Lighthouse, cabecera compacta, recetas en móvil, correo de confirmación de Pedir plaza con Resend).
- (En `secciones.md`, al final: artículos de vídeo, «En un minuto», Mapa de la evidencia y Tu cuerpo, por partes, 21/12/2026. En `herramientas.md`, al final: la silla con la cámara, la hoja de la nevera, curvas y balanceo; el conector, «Entrena con tus padres», «La gran prueba de la silla» y «Febrero de 28 días», estas dos ocultas hasta su OK (24/12/2026). Animaciones y sus vídeos, prensa, preguntas, gráficas, Tu año y la página en inglés, 22/12/2026: también al final de `secciones.md`. «Fuerza a partir de los 45», 23/12/2026, «Radiografía de la fuerza en España» y «10 buenas noticias de 2026», 24/12/2026, «La baraja FBE», 24/12/2026, y «Pegatinas del lobo», 25/12/2026: lo último de `secciones.md`.)
- `herramientas.md`: Herramientas y Pauta Activa; las cinco primeras calculadoras; la segunda tanda; «Otros cinco» (ajustes de lectura, historial, OMS, cintura/altura, prensión); «Diez mejoras más» (calorías, test de mitos, calendario, Mis resultados, escuchar, compartir, datos para buscadores, imagen por página). Cifras y fuentes de cada calculadora.
- `secciones.md`: Empieza aquí, Vídeos, Profesionales, Mitos, En los medios; buscador, Mis resultados, web instalable, glosario y archivo del boletín; las «20 mejoras» M1-M19 (accesibilidad, Fuentes, firma y fecha, Cómo trabajo la evidencia, páginas de tema, 404, Mi evolución, chequeo, compartir resultado, recetas, vídeos en cuadrícula); «la web como app» (pestañas, Mi panel, favoritos, Mis datos, Aprende, sin conexión, cinco herramientas nuevas, vídeos conectados, logros, Ayuda); tres programas y tarifas; texto definitivo del 23/11; formación y número de colegiado.
- `diseno.md`: las tandas de mejoras visuales (futurista 501-1000, capa de app 1-50, 100 mejoras del 7-8/12) y las cuatro tandas de imágenes del 11/12 (nombres, recortes y dónde sale cada una; banco de cabeceras de artículos y cuáles se han usado) y la tanda 6 del 22/12 (fondos de las animaciones, páginas nuevas y preguntas).
- `dominio-y-servicios.md`: paso al dominio (DNS de IONOS, Stripe, formularios de MailerLite, Search Console); avisos de Search Console (lo visto cada mes: la revisión mensual apunta aquí su línea); calculadora de proteína en Netlify; formulario propio «Pedir plaza»; Netlify sin créditos.
- `guias-y-revision.md`: landings de guías (carpetas sueltas, formularios de MailerLite), las quince guías antiguas rehechas (`guia-*.html`, `pdf/`, `fuente/guias-pdf/LEEME.md`), todas las gratuitas juntas (`guias-gratis.html`), el archivo de la Revisión y la Revisión de evidencia (página del número 1 y página de pago en MailerLite).
- `esencial.md`: FBE Esencial (página, cifras, cobro en Stripe, función de reservas, correos del lanzamiento, plan B), condiciones de contratación, reservas abiertas y condiciones publicadas, pago en la propia web y botón del App Store.
- `correos.md`: correos de MailerLite (responder a, guías antiguas, bienvenida y series, altas de robots, felicitaciones, boletines de los domingos y modo oscuro de Gmail) y el panel mensual.

## Actualización semanal (cada lunes)
- Lanzamiento de FBE Esencial: el boletín del 3/1/2027 lleva su anuncio y los correos del 6, 8 y 10/1 son de venta. No se convierten en artículo; si su nombre empieza por «Newsletter · », solo su línea en boletin.json.
Pelayo publica el vídeo y el boletín los domingos. La tarea programada «Web FBE: vídeo y boletín de la semana» (lunes, 18:31 de Madrid) hace esto; a mano es igual:
1. Vídeo nuevo del canal (https://www.youtube.com/@FuerzaBasadaEnEvidencia/videos, solo vídeos largos, no shorts): una línea en `videos.json` (id, `f` fecha de publicación, `p` fecha y hora exactas pasadas a Madrid, `d` duración, `t` título tal cual, `g` temas de `VID_G` según el título; `p` sale del `"uploadDate"` de la página del vídeo, p. ej. con `fetch('/watch?v=<id>')` desde una pestaña de youtube.com en su Chrome; si falta, el generador avisa y pone las 17:00) y su entrada en `videos-extra.json` (capítulos `c` y guía `g`/`gt` tal como están en la descripción; descartar capítulos que pasen de la duración; `r`, dos o tres páginas relacionadas que ya existan).
   Además, desde el 21/12/2026: el texto del vídeo en `fuente/dicho/` (ver su LEEME.md; si no se puede leer la transcripción, se deja y se dice), sus tres o cuatro ideas en `en-un-minuto.txt` y su artículo. Si el boletín de esa semana va del vídeo, su artículo es ese y lleva `video: <id>` en la cabecera; si no, un `articulos/v-<nombre>.md` con `tipo: video`. Estudios nuevos, en `mapa.txt`. El generador avisa de lo que falte (`AVISO`).
2. Envío nuevo del boletín: en MailerLite (solo lectura), la campaña enviada más reciente cuyo nombre empieza por «Newsletter · »: una línea en `boletin.json` (`f` fecha de envío, `tema` el nombre sin «Newsletter · », `asunto`, `u` su preview_url).
3. Desde el 27/12/2026, si existe `fuente/semanas/<fecha del domingo>.md`: poner en él `u:` (y `video:`), cotejar el texto con lo que se envió (manda lo enviado) y `python3 fuente/correos/semana.py <fecha> --web`, que escribe el artículo y la línea de `boletin.json` (ver `fuente/semanas/LEEME.md`). Si no existe, a mano: su artículo en `fuente/articulos/<nombre>.md` (ver arriba), con el texto del correo: Pelayo recibe su propio boletín en su Gmail, así que no hace falta su ordenador (conector de Gmail, solo lectura: `search_threads` con from:newsletter@pelayoplcoaching.com (solo el del 20/12/2026 salió de pelayofbe@fuerzabasadaenevidencia.com) y `get_thread` en formato FULL_CONTENT; el texto está en `htmlBody`, el `plaintextBody` es un aviso genérico de MailerLite). Si no está, su versión web (preview.mailerlite.io) desde el Chrome de Pelayo (la primera carga suele fallar: cargar dos veces). El vídeo sí necesita su Chrome; si no está, se deja para cuando lo pida. Saltarlo si es un imán de captación, si cita fuentes que no se pueden comprobar o si el texto no está.
4. `bash fuente/generar.sh` y `node fuente/pruebas/todas.mjs rapidas`; además `node fuente/pruebas/desbordes.mjs` con la página del artículo, videos e index. Solo si todo pasa: commit y push a `main`.
   Después del push, comprobar que GitHub Pages publica ESE commit: `gh api "repos/pelayoplcoaching/fbe-web/deployments?per_page=1" --jq '.[0].sha'` tiene que coincidir con `git rev-parse origin/main`. El 11/12/2026 un push justo después de otro se publicó con el commit anterior (el despliegue cogió la versión vieja); se arregla con el siguiente push. Y que el despliegue acabe bien, no solo que exista: `gh api "repos/pelayoplcoaching/fbe-web/actions/runs?per_page=2" --jq '.workflow_runs[]|"\(.id) \(.head_sha[0:7]) \(.conclusion)"'`. El 22/12/2026 GitHub falló (error 502) y dos cambios se quedaron sin publicar aunque el commit coincidía: se repite con `gh api -X POST repos/pelayoplcoaching/fbe-web/actions/runs/<id>/rerun-failed-jobs`, primero el que falló antes. Desde aquí no se puede pedir una reconstrucción (la API de Pages está bloqueada).
5. Resumen a Pelayo en español llano: qué se ha añadido, enlaces y cualquier cosa que no se haya podido hacer.
