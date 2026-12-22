# Guías gratuitas de los vídeos, con el diseño nuevo (22/12/2026)

Las quince guías que se regalaban con los vídeos anteriores al 6/12/2026, sacadas de sus PDF antiguos (de MailerLite) y pintadas otra vez con la marca de ahora. El texto es el de Pelayo: solo cambia lo que está en `correcciones.py`.

- `lee.py <antiguo.pdf> <datos/id.json>`: lee un PDF antiguo y saca su texto por bloques (comprobado: no se pierde ninguna palabra). Los PDF antiguos no están en el repo.
- `correcciones.py`: cambios frase a frase, después de `lee.py` y una sola vez (cifras puestas al día, erratas, palabras que el PDF antiguo partía). Lo que cambia de contenido se cuenta en la guía («Qué ha cambiado en esta edición», `cambios` en `guias.json`).
- `guias.json`: la ficha de cada guía (archivo, imagen de portada, nombre corto, enlaces del final, cambios). `sub_web` es la frase de su página si la de la portada es muy corta.
- `python3 pinta.py <id|todas> /tmp/guias`: escribe el HTML y saca el PDF con `pdf.mjs`, que reparte el texto en páginas y avisa (`AVISO`) si algo se corta. Estilos en `guia.css`.
- `python3 publica.py [id ...]`: deja en `pdf/` (raíz) el PDF ligero, la portada y dos páginas de muestra, y apunta páginas y peso en `paginas.json`.

Para cambiar una guía: tocar `datos/<id>.json` (y su `cambios`), `pinta.py <id> /tmp/guias`, `publica.py <id>`, generar la web. La dirección del PDF no cambia nunca: la llevan los correos ya enviados.
Para una guía nueva hecha así: su `datos/`, su ficha en `guias.json` y `g` del vídeo en `videos-extra.json` con `<archivo>.html`. No hay que tocar MailerLite: el formulario y el correo sirven para todas.
La `pdf/` de la raíz no la escribe `generar.sh`: no borrarla.
