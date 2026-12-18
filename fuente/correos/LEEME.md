# Correos automáticos de MailerLite (bienvenida y series de las guías)

Copia de lo que hay en MailerLite desde el 10/12/2026. El generador de la web no toca esta carpeta y no se publica en ninguna página.

- `textos.md`: los textos del documento «Correos automáticos FBE: bienvenida y series de las guías» (Claude Docs, https://claude.ai/artifact/JZiXmVQVd19RTmZJ27HAav), tal como estaban el 10/12/2026. Si Pelayo cambia un texto en el documento, se cambia también aquí.
- `plantilla.html`: el diseño (el de `correo/bienvenida.html`: cabecera noche con el lobo, una idea, un botón y su firma; pie con Instagram @fuerzabasadaenevidencia, YouTube, baja y la dirección).
- `python3 hacer.py`: escribe `html/<serie>-<n>.html` desde `textos.md` (lo que va después de «Botón:» en cada correo son notas, no salen). Para subir un correo cambiado: apagar su automatización solo si está encendida, `update_automation_email_content` con el HTML completo y el mismo `step_index`, y volver a encenderla.
- Imagen de cabecera de cada correo (tanda 1 de imágenes, 11/12/2026): `correo/cabeceras/<serie>-<n>.jpg` en la raíz del repo (1200 × 600), publicada en la web. Sale debajo del título con `CON_IMAGEN` de `hacer.py`, ENCENDIDA desde el 11/12/2026 con el visto bueno de Pelayo: ese día se puso en los 26 pasos de correo de las ocho automatizaciones (los 23 correos; bienvenida-2, 4 y 5 están también en «tras una guía»), apagando cada una unos segundos y con una edición que solo mete la fila de la imagen justo antes de la línea de color (`<tr><td height="3"`), así que lo demás quedó como estaba; `html/` volvió a quedar igual que lo que hay allí (comprobado con uno). En los pasos, el orden (`step_index`) es el del número del correo; en «tras una guía», 0 = bienvenida-2, 1 = bienvenida-4 y 2 = bienvenida-5. Sin imagen, para comparar: `FBE_IMG=0 FBE_SALIDA=/otra/carpeta python3 hacer.py`.

Automatizaciones (todas con remitente pelayofbe@fuerzabasadaenevidencia.com desde el 18/12/2026, antes newsletter@pelayoplcoaching.com; «Fuerza Basada en Evidencia (Pelayo Fernández Cidón)», respuestas a pelayofbe@fuerzabasadaenevidencia.com, idioma 8):

| Automatización | Id | Arranca con | Correos |
| --- | --- | --- | --- |
| Bienvenida FBE | 206450371311174708 | entrar en «Atletas PL coaching»; a las 8:00 mira si está en «Guía web · en serie» y, si no, la copia a «Bienvenida FBE · recibida» | bienvenida-1 a 5, días 1, 4, 7, 10 y 13 |
| Bienvenida FBE tras una guía | 206450379484824727 | entrar en «Guía web · terminada», salvo si está en «Bienvenida FBE · recibida» | bienvenida-2, 4 y 5, a los 3, 6 y 9 días |
| Serie · Fuerza según nivel | 206450384301983551 | formulario 204587498885612635 | fsn-1 a 3, días 1, 4 y 8 |
| Serie · Dos días de gimnasio | 206450389282719628 | formulario 204586384051144094 | dos-1 a 3, días 1, 4 y 8 |
| Serie · Plan de Navidad | 206450395178861595 | formulario 204589069243516107; pone la fecha de hoy en el campo «Fecha guía Navidad» (2945253) y solo sigue si es anterior al 1/1/2027 | navidad-1 a 3, día 1, día 3 y 4/1/2027 a las 8:00 |
| Serie · La fuerza de tus padres | 206450400050546078 | formulario 204590587402257566 | padres-1 a 3, días 1, 4 y 8 |
| Serie · Mes a mes | 206450404823664334 | formulario 204591139047605578 | mes-1 a 3, días 1, 4 y 8 |
| Serie · Primeras 4 semanas | 206450409437398787 | formulario 204591782207424496 | semanas-1 a 3, días 1, 8 y 26 |

Cada serie copia a la persona a «Guía web · en serie» (206450175996069070) al empezar y, tras el tercer correo, la mueve a «Guía web · terminada» (206450176572786591), que pone en marcha la bienvenida corta. «Bienvenida FBE · recibida»: 206450177146357229.

Creadas el 10/12/2026, con una prueba de cada correo mandada a pelayofbe@fuerzabasadaenevidencia.com, y ENCENDIDAS ese mismo día con el visto bueno de Pelayo. Ese día se apagó «Bienvenida boletín (web nueva)» (204687892192167670) y se cambió en las seis landings de guías la frase de lo que se recibe. Las 28 altas reales de diciembre entraron en la bienvenida el 10/12 a las 8:32, al volver a meterlas en «Atletas PL coaching» por la API (sí la dispara, aunque la actividad tardó en verse en la API) y el 11/12 a las 8:00 recibieron el primer correo, sin fallos. Las 11 altas de robots de diciembre se dieron de baja ese día (10 entraron por el formulario de la web antigua de MailerLite, sitio «FuerzaBasadaEnEvidencia»); siguieron entrando por ese sitio después de pausarlo (ver `fuente/notas/correos.md`, «Altas de robots»). Cuando FBE Esencial abra a todos, añadir su párrafo a bienvenida-5 y a semanas-3 (está anotado en `textos.md`).
