# Correos del lanzamiento de FBE Esencial (6, 8 y 10 de enero de 2027), con la plantilla de la casa (plantilla.html) y las
# cabeceras de la tanda 1 de imágenes (correo/cabeceras/esencial-1..3.jpg). Textos del doc «FBE Esencial: correos del
# lanzamiento» (https://claude.ai/artifact/QXYnQueUNr9bTg4XpminoR), aprobados por Pelayo el 11/12/2026, a todos los activos
# del boletín con el P. D. para quien ya haya reservado. Cifras y fechas de esencial.py: si cambian (plan B, plazas llenas),
# se cambian aquí y en MailerLite. Escribe html/esencial-1.html, -2 y -3. En MailerLite van como campañas en borrador
# (remitente pelayofbe@fuerzabasadaenevidencia.com desde el 18/12/2026, respuesta a pelayofbe@fuerzabasadaenevidencia.com) y solo se programan
# cuando estén abiertas las reservas (depende del seguro y del visto bueno del gestor).
# La invitación personal a la lista de espera no está aquí: la manda Pelayo desde su Gmail.
import html, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
PLANTILLA = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read()
RELLENO = '&#847;&zwnj;&nbsp;' * 40
WEB = 'https://fuerzabasadaenevidencia.com/'
PIE = 'Recibes este correo porque estás suscrito al boletín de Fuerza Basada en Evidencia. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'
def url(n): return WEB + 'esencial?utm_source=boletin&utm_medium=email&utm_campaign=esencial-%d' % n

CORREOS = [
    {'n': 1, 'asunto': 'Desde la semana 5, la app te prepara cada semana',
     'pre': 'Empezamos todos el lunes 11. Hoy no pagas nada.',
     'cuerpo': [
         'El domingo te conté cómo empezar a entrenar fuerza en cuatro semanas. Hoy te cuento cómo seguir desde la quinta.',
         'He abierto FBE Esencial: la app con la que trabajo con mis atletas, pero sin seguimiento personal. Así funciona:',
         '- Contestas unas preguntas sobre tu objetivo, tus días, tu material y tu salud.',
         '- Si empiezas de cero, las cuatro primeras semanas son las de la guía. Si ya entrenas, empiezas con la plantilla de tu nivel.',
         '- Apuntas tus kilos y tus repeticiones en cada sesión.',
         '- Desde la quinta semana, la app te prepara cada semana la siguiente, con mis reglas de progresión y cuatro frenos para que suba con prudencia cuando nadie la mira.',
         'Hay dos modalidades. **Entrenamiento**, por 14,99 € al mes o 149 € al año. **Entrenamiento y nutrición**, por 19,99 € al mes o 199 € al año: añade un plan de nutrición que se ajusta cada semana y un menú con las recetas del recetario. Es el precio de fundador y lo mantienes mientras sigas suscrito; después será de 19,99 € y 29,99 € al mes.',
         'Empezamos todos juntos el lunes 11 de enero. Hay 20 plazas y las reservas cierran el domingo 10 a las 23:59, o antes si se llenan. Hoy no pagas nada: el primer cobro es el día 11.'],
     'boton': 'Ver FBE Esencial',
     'pd': 'si ya has reservado, activa tu cuenta con el código que te llegó por correo. Si no lo encuentras, contéstame.'},
    {'n': 2, 'asunto': 'Seis preguntas antes de reservar FBE Esencial',
     'pre': 'Qué incluye, qué no, cuándo pagas y qué pasa si no te convence.',
     'cuerpo': [
         'Antes de reservar una plaza conviene tener claras unas cuantas cosas. Te las dejo aquí.',
         '**¿Necesito experiencia?** No. Si empiezas de cero o vuelves tras mucho tiempo, las cuatro primeras semanas son las de la guía «Cómo empezar». Si ya entrenas, empiezas con la plantilla de tu nivel.',
         '**¿Cuántos días a la semana?** Si empiezas de cero, dos. Si ya entrenas, los que pongas en el cuestionario.',
         '**¿Hablo contigo?** No hay chat conmigo ni reviso tu semana: eso lo llevan los programas con seguimiento. Para las dudas, la app trae respuestas a las más frecuentes, con buscador, y la comunidad.',
         '**¿Y si tengo una enfermedad o tomo medicación?** Antes de empezar contestas unas preguntas de salud. Si sale que conviene consultar, no empiezas sin el visto bueno de tu médico o una Puesta a punto conmigo. Y si por eso no puedes empezar, te devuelvo lo pagado.',
         '**¿Cuándo se me cobra?** Al reservar dejas tu tarjeta, pero no se cobra nada. La primera cuota se cobra el lunes 11 de enero y, desde ahí, cada mes o cada año, con el mismo precio de fundador.',
         '**¿Y si no me convence?** Si en los 14 días siguientes al primer cobro no te convence, te devuelvo el dinero entero. Y puedes darte de baja cuando quieras: sigues dentro hasta el final del periodo pagado.',
         'Quedan dos días: las reservas cierran el domingo 10 a las 23:59.'],
     'boton': 'Reservar mi plaza',
     'pd': 'si ya has reservado, activa tu cuenta con el código que te llegó por correo. Si no lo encuentras, contéstame.'},
    {'n': 3, 'asunto': 'Hoy a las 23:59 cierran las plazas de FBE Esencial',
     'pre': 'Mañana empezamos todos. El precio de fundador se queda mientras sigas.',
     'cuerpo': [
         'Te escribo una última vez: esta noche, a las 23:59, cierran las reservas de FBE Esencial.',
         'Mañana, lunes 11 de enero, empezamos todos juntos la semana 1. Ese día se cobra la primera cuota, y no antes.',
         'Lo que te llevas si entras ahora:',
         '- El precio de fundador: 14,99 € al mes o 149 € al año con Entrenamiento, y 19,99 € al mes o 199 € al año con Entrenamiento y nutrición. Lo mantienes mientras sigas suscrito, también en cada renovación.',
         '- Las cuatro primeras semanas de la guía, ya en la app, o la plantilla de tu nivel si ya entrenas.',
         '- Desde la quinta semana, cada semana la siguiente, preparada a partir de lo que apuntas.',
         '- 14 días de garantía desde el primer cobro: si no te convence, te devuelvo el dinero entero.',
         'Quien entre más adelante pagará el precio normal: 19,99 € o 29,99 € al mes.'],
     'boton': 'Reservar antes de las 23:59',
     'pd': 'si ya has reservado, gracias. Te veo mañana en la semana 1.'},
]

def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)

def cuerpo_html(lineas):
    out, i = [], 0
    while i < len(lineas):
        if lineas[i].startswith('- '):
            items = []
            while i < len(lineas) and lineas[i].startswith('- '):
                items.append(lineas[i][2:]); i += 1
            out.append('<ul style="margin:0 0 16px; padding-left:22px;">' + ''.join('<li style="margin:0 0 10px;">%s</li>' % inline(x) for x in items) + '</ul>')
            continue
        out.append('<p style="margin:0 0 16px;">%s</p>' % inline(lineas[i])); i += 1
    return '\n'.join(out)

def h1(t):
    t = html.escape(t, quote=False)
    a, _, b = t.rpartition(' ')
    return a + '&nbsp;' + b if a and len(b) <= 3 else t

def mini(h):
    h = re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S)
    return '\n'.join(l.strip() for l in h.split('\n') if l.strip())

def imagen(nombre):
    return ('<tr><td bgcolor="#140B3A" style="background:#140B3A; padding:0; font-size:0; line-height:0;">'
            '<img src="https://fuerzabasadaenevidencia.com/correo/cabeceras/%s.jpg" width="600" height="300" alt="" '
            'style="display:block; width:100%%; max-width:600px; height:auto; border:0;"></td></tr>' % nombre)

os.makedirs(os.path.join(BASE, 'html'), exist_ok=True)
for c in CORREOS:
    cab = 'esencial-%d' % c['n']
    if not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(BASE)), 'correo', 'cabeceras', cab + '.jpg')):
        raise SystemExit('falta la cabecera ' + cab)
    pd = ('<p style="margin:22px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:15px; line-height:1.6; color:#55546A;">'
          '<strong style="color:#151423;">P. D.:</strong> %s</p>' % inline(c['pd']))
    h = (PLANTILLA
         .replace('{{TITULO}}', html.escape(c['asunto'], quote=False))
         .replace('{{PRE}}', html.escape(c['pre'], quote=False) + RELLENO)
         .replace('{{KICKER}}', 'FBE Esencial')
         .replace('{{H1}}', h1(c['asunto']))
         .replace('{{IMAGEN}}', imagen(cab))
         .replace('{{CUERPO}}', cuerpo_html(c['cuerpo']))
         .replace('{{BOTON_URL}}', html.escape(url(c['n'])))
         .replace('{{BOTON_TXT}}', html.escape(c['boton'], quote=False))
         .replace('{{EXTRA}}', pd)
         .replace('{{PIE}}', PIE))
    h = mini(h)
    if '{{' in h:
        raise SystemExit('hueco sin rellenar en ' + cab)
    open(os.path.join(BASE, 'html', cab + '.html'), 'w', encoding='utf-8').write(h)
    print(cab, len(h.encode('utf-8')), 'bytes |', c['asunto'], '|', c['pre'])
