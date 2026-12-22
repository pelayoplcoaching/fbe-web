# Correo que entrega las guías gratuitas de la web (guias_web.py, 22/12/2026). Automatización «Guías de la web · entrega» de MailerLite.
# El título y el enlace salen de los dos campos ocultos del formulario: {$titulo_guia_pedida} y {$guia_pedida} (nombre del archivo en pdf/).
# Escribe html/entrega-1.html con la plantilla de la casa.
import os, html, re
BASE = os.path.dirname(os.path.abspath(__file__))
P = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read(); WEB = 'https://fuerzabasadaenevidencia.com/'
ASUNTO, PRE = 'Tu guía: {$titulo_guia_pedida}', 'En PDF, con todos sus estudios al final.'
CUERPO = ['Hola:', 'Aquí tienes «{$titulo_guia_pedida}», en PDF y con todos sus estudios al final.', 'No la guardes para luego. Ábrela hoy y quédate con una sola cosa para esta semana.']
EXTRA = 'A partir de ahora te escribo los domingos: una idea y el estudio que la sostiene. Si te surge una duda, responde a este correo. Te leo.'
st = lambda t: '<p style="margin:0 0 16px;">%s</p>' % html.escape(t, quote=False)
h = (P.replace('{{TITULO}}', 'Tu guía').replace('{{PRE}}', PRE + '&#847;&zwnj;&nbsp;' * 30).replace('{{KICKER}}', 'La guía que me pediste').replace('{{H1}}', '{$titulo_guia_pedida}').replace('{{IMAGEN}}', '')
  .replace('{{CUERPO}}', '\n'.join(map(st, CUERPO))).replace('{{BOTON_URL}}', WEB + 'pdf/{$guia_pedida}.pdf').replace('{{BOTON_TXT}}', 'Abrir la guía')
  .replace('{{EXTRA}}', '<p style="margin:22px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:15px; line-height:1.6; color:#55546A;">%s</p>' % EXTRA)
  .replace('{{PIE}}', 'Recibes este correo porque pediste una guía en fuerzabasadaenevidencia.com. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'))
h = '\n'.join(l.strip() for l in re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S).split('\n') if l.strip()); assert '{{' not in h
open(os.path.join(BASE, 'html', 'entrega-1.html'), 'w', encoding='utf-8').write(h); print(len(h.encode()), 'bytes')
