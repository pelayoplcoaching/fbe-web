# Correos de «Febrero de 28 dias» (reto del 1 al 28 de febrero de 2027), para quien se apunta en febrero-28-dias.html (grupo de MailerLite «Reto · Febrero de 28 dias (2027)»).
# Pelayo aprobo el 24/12/2026 que haya correos, dos o tres por semana; los once TEXTOS, aprobados el 24/12/2026 (16:42): no cambiarlos sin su OK. En MailerLite, los diez programados el 24/12/2026 y la bienvenida apagada hasta el 18/1 (identificadores en fuente/notas/herramientas.md). reto-0 es automatico (al apuntarse); del 1 al 10, campanas con fecha.
# Cabeceras: correo/febrero/reto-N.jpg (1200 x 600). Escribe html/reto-0.html … reto-10.html. Uso: python3 reto.py  (con «texto» imprime el texto para leerlo)
import html, os, re, sys, importlib.util, io, contextlib
BASE = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(BASE)); WEB = 'https://fuerzabasadaenevidencia.com/'
F = 'febrero-28-dias'
PIE = 'Recibes este correo porque te apuntaste a Febrero de 28 días. Los del reto terminan solos el 1 de marzo y el boletín te sigue llegando cada domingo. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'
C = [
 {'cuando': 'Al apuntarse', 'im': 'mide', 'asunto': 'Estás dentro. Dos cosas antes de empezar', 'pre': 'Medirte con la silla y elegir tus días.', 'cuerpo': [
  'Febrero tiene cuatro semanas justas, de lunes a domingo. Vamos a hacerlas enteras.',
  'Las dos cosas:',
  '- **Mídete con la silla.** Cinco levantadas seguidas, con los brazos cruzados y alguien al lado con el cronómetro. Apunta los segundos: al acabar vas a querer compararlos.',
  '- **Elige tus días.** Dos o tres por semana. Desde la página los pasas al calendario del móvil.',
  'Te escribiré los lunes y los jueves. Si algún correo se te pasa, no importa: la página te dice cada día lo que toca.',
  '**Consulta primero con tu médico** si en los últimos meses has tenido caídas, mareos o desmayos, si te duele el pecho o te falta el aire con esfuerzos pequeños, si te han operado o ingresado hace poco, o si tienes una articulación que te duele más al moverte.'],
  'boton': ('Preparar mi febrero', F, 'preparar')},
 {'cuando': 'Viernes 29 de enero, 10:00', 'im': 'gente', 'asunto': 'El lunes empezamos: diez minutos', 'pre': 'Una silla, una encimera, una garrafa y unas zapatillas.', 'cuerpo': [
  'El lunes es el día 1. La primera sesión dura unos diez minutos.',
  'Lo que necesitas ya está en tu casa: una silla firme contra la pared, la encimera de la cocina, una garrafa y unas zapatillas.',
  'Si todavía no te has medido, hazlo este fin de semana. Son cinco levantadas de la silla y un cronómetro.',
  'Y el domingo por la noche, deja la silla y las zapatillas a la vista. Lo que está a la vista se hace.'],
  'boton': ('Medirme con la silla', 'gran-prueba-silla', 'prueba')},
 {'cuando': 'Lunes 1 de febrero, 7:30', 'im': 'semana-1', 'asunto': 'Día 1: una serie de cada ejercicio', 'pre': 'Que te sobren cuatro o cinco repeticiones.', 'cuerpo': [
  'Empezamos. Cuatro ejercicios y una serie de cada uno: diez repeticiones, y que al acabar te sobren cuatro o cinco.',
  'Te va a parecer poco. Está hecho a propósito: esta semana es para aprender el gesto.',
  'La página te enseña cada ejercicio con dibujos, cuenta en voz alta y te avisa de los descansos. Cuando termines, el día queda marcado y se abre la primera flor del almendro.',
  'Si tus días no empiezan hoy, marca igual el gesto pequeño del día 1.'],
  'boton': ('Hacer la sesión', F, 'hoy')},
 {'cuando': 'Jueves 4 de febrero, 10:00', 'im': 'dolor', 'asunto': 'Si hoy tienes agujetas', 'pre': 'Son normales estas dos primeras semanas.', 'cuerpo': [
  'Las agujetas son normales, sobre todo las dos primeras semanas. No dicen si entrenaste bien o mal.',
  'Un dolor punzante es otra cosa. Si aparece durante el ejercicio o se queda en una articulación, para.',
  'Para salir de dudas tienes el semáforo: apuntas cómo es el dolor durante la sesión, después y a la mañana siguiente, y te dice qué hacer.'],
  'boton': ('¿Puedo entrenar con este dolor?', 'semaforo-dolor', '')},
 {'cuando': 'Lunes 8 de febrero, 7:30', 'im': 'semana-2', 'asunto': 'Semana 2: lo mismo, dos veces', 'pre': 'Dos series, y que te sobren tres repeticiones.', 'cuerpo': [
  'Los mismos cuatro ejercicios y una serie más de cada uno. Son unos 18 minutos.',
  'Aprieta un poco más que la semana pasada: que al acabar cada serie te sobren tres repeticiones.',
  'Si la primera semana se te quedó a medias, empieza esta igual. No se recupera doblando.'],
  'boton': ('Hacer la sesión', F, 'hoy')},
 {'cuando': 'Jueves 11 de febrero, 10:00', 'im': 'salto', 'asunto': '¿Se te ha escapado un día?', 'pre': 'Sigue donde toca, desde hoy.', 'cuerpo': [
  'Si se te ha escapado un día, o tres, sigue donde toca. Desde hoy.',
  'Ayuda mucho pegar la sesión a algo que ya haces a la misma hora: el café de después de comer, el telediario, la ducha de la mañana.',
  'Una de las diez insignias es para quien falla y vuelve. Te la da la próxima sesión que hagas.'],
  'boton': ('Ver lo que toca hoy', F, 'hoy')},
 {'cuando': 'Lunes 15 de febrero, 7:30', 'im': 'mitad', 'asunto': 'Vas por la mitad. Esta semana cuesta más', 'pre': 'Dos series, con una variante más difícil.', 'cuerpo': [
  'Has pasado la mitad. Esta semana son otra vez dos series, y lo que cambia es la dificultad.',
  'Donde te sobren muchas repeticiones, pasa a la variante siguiente: de la encimera a la mesa, de la silla normal a una más baja, de la garrafa a la mochila con libros.',
  'Que al acabar cada serie te sobren dos. Si con la variante nueva no llegas a diez repeticiones, quédate en la anterior.'],
  'boton': ('Cambiar mis variantes', F, 'preparar')},
 {'cuando': 'Jueves 18 de febrero, 10:00', 'im': 'lluvia', 'asunto': 'Para el día que no te apetece', 'pre': 'Una serie de cada ejercicio, y a otra cosa.', 'cuerpo': [
  'Hay días malos: has dormido poco, llueve, has salido tarde de trabajar.',
  'Para esos días hay un plan más corto. Una serie de cada ejercicio, unos diez minutos, y a otra cosa. Cuenta como sesión hecha.',
  'Así no pierdes la costumbre.'],
  'boton': ('Ir a mi calendario', F, 'hoy')},
 {'cuando': 'Lunes 22 de febrero, 7:30', 'im': 'pareja', 'asunto': 'Semana 4: tu mejor semana', 'pre': 'Y una llamada pendiente.', 'cuerpo': [
  'Última semana. Tres series en los dos primeros ejercicios y dos en los otros. Unos 21 minutos, y que te sobren dos repeticiones.',
  'El calendario te pide hoy algo más: llama a tus padres.',
  'Les puedes mandar los mismos cuatro ejercicios al móvil, con los dibujos grandes y una voz que cuenta. Lo preparas tú en dos minutos: [Entrena con tus padres](https://fuerzabasadaenevidencia.com/entrena-con-tus-padres?utm_source=reto-febrero&utm_medium=email&utm_campaign=febrero-8).'],
  'boton': ('Hacer la sesión', F, 'hoy')},
 {'cuando': 'Jueves 25 de febrero, 10:00', 'im': 'ultimo', 'asunto': 'Quedan tres días', 'pre': 'Y el domingo, la silla otra vez.', 'cuerpo': [
  'Quedan tres días y, como mucho, una sesión o dos.',
  'El domingo vuelve a medirte: la misma silla, los brazos cruzados y la misma persona con el cronómetro, si puede ser. Así la comparación vale.',
  'Si te sale peor que el primer día, repítela otro día. Un mal día también pasa.'],
  'boton': ('Ver mi calendario', F, 'hoy')},
 {'cuando': 'Lunes 1 de marzo, 10:00', 'im': 'cierre', 'asunto': '¿Cuántos segundos has bajado?', 'pre': 'Tu diploma está en la página.', 'cuerpo': [
  'Se acabó febrero. Apunta tus segundos en la página y descárgate el diploma: pone tu nombre, tus días y lo que has bajado.',
  'Estas cuatro semanas son el arranque. Desde ahí toca meter peso de verdad, y que alguien o algo te lo vaya subiendo. Tienes tres caminos:',
  '- **Por tu cuenta:** la guía gratuita de [dos días de gimnasio](https://fuerzabasadaenevidencia.com/guia-dos-dias/?utm_source=reto-febrero&utm_medium=email&utm_campaign=febrero-10).',
  '- **Con mi app:** [FBE Esencial](https://fuerzabasadaenevidencia.com/esencial?utm_source=reto-febrero&utm_medium=email&utm_campaign=febrero-10) te prepara cada semana la siguiente.',
  '- **Conmigo:** [los programas](https://fuerzabasadaenevidencia.com/programas?utm_source=reto-febrero&utm_medium=email&utm_campaign=febrero-10), con tu plan revisado cada semana.'],
  'boton': ('Apuntar mis segundos', F, 'hoy'), 'pd': 'contéstame a este correo con tus segundos, los de antes y los de después.'},
]
if __name__ == '__main__':
    if 'texto' in sys.argv:
        for n, c in enumerate(C): print(f'\n## {n}. {c["cuando"]}\n\n**Asunto:** {c["asunto"]}\n**Entradilla:** {c["pre"]}\n\n' + '\n\n'.join(c['cuerpo']) + f'\n\n**Botón:** {c["boton"][0]}' + (f'\n\nP. D.: {c["pd"]}' if c.get('pd') else ''))
        sys.exit()
    PL = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read(); RELLENO = '&#847;&zwnj;&nbsp;' * 8
    def inline(t):
        t = html.escape(t, quote=False); t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
        return re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: f'<a href="{m.group(2)}" style="color:#593EDE; font-weight:bold;">{m.group(1)}</a>', t)
    def cuerpo(L):
        o, i = [], 0
        while i < len(L):
            if L[i].startswith('- '):
                it = []
                while i < len(L) and L[i].startswith('- '): it.append(L[i][2:]); i += 1
                o.append('<ul style="margin:0 0 16px; padding-left:22px;">' + ''.join(f'<li style="margin:0 0 10px;">{inline(x)}</li>' for x in it) + '</ul>'); continue
            o.append(f'<p style="margin:0 0 16px;">{inline(L[i])}</p>'); i += 1
        return '\n'.join(o)
    for n, c in enumerate(C):
        assert os.path.exists(f'{RAIZ}/correo/febrero/reto-{n}.jpg'), f'falta correo/febrero/reto-{n}.jpg'
        t, u, h = c['boton']; assert os.path.exists(f'{RAIZ}/{u}.html'), u
        if h: assert f'id="{h}"' in open(f'{RAIZ}/{u}.html', encoding='utf-8').read(), (u, h)
        url = f'{WEB}{u}?utm_source=reto-febrero&utm_medium=email&utm_campaign=febrero-{n}' + (f'#{h}' if h else '')
        img = f'<tr><td bgcolor="#140B3A" style="background:#140B3A; padding:0; font-size:0; line-height:0;"><img src="{WEB}correo/febrero/reto-{n}.jpg" width="600" height="300" alt="" style="display:block; width:100%; max-width:600px; height:auto; border:0;"></td></tr>'
        pd = f'<p style="margin:22px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:15px; line-height:1.6; color:#55546A;"><strong style="color:#151423;">P. D.:</strong> {inline(c["pd"])}</p>' if c.get('pd') else ''
        a, _, b = html.escape(c['asunto'], quote=False).rpartition(' '); h1 = a + '&nbsp;' + b if a and len(b) <= 3 else a + ' ' + b if a else b
        x = PL
        for k, v in {'TITULO': html.escape(c['asunto'], quote=False), 'PRE': html.escape(c['pre'], quote=False) + RELLENO, 'KICKER': 'Febrero de 28 días', 'H1': h1, 'IMAGEN': img, 'CUERPO': cuerpo(c['cuerpo']), 'BOTON_URL': html.escape(url), 'BOTON_TXT': html.escape(t, quote=False), 'EXTRA': pd, 'PIE': PIE}.items(): x = x.replace('{{' + k + '}}', v)
        assert '{{' not in x; x = re.sub(r'<!--(?!\[if).*?-->', '', x, flags=re.S); x = '\n'.join(l.strip() for l in x.split('\n') if l.strip()); open(f'{BASE}/html/reto-{n}.html', 'w', encoding='utf-8').write(x); print(n, len(x.encode()), c['cuando'], '|', c['asunto'])
