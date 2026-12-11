import re, json, html, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(BASE, 'textos.md'), encoding='utf-8').read().split('\n')

SECCIONES = {
    'Bienvenida': ('bienvenida', 'Bienvenida'),
    'Guía «Fuerza según nivel»': ('fsn', 'Tu guía / Fuerza según nivel'),
    'Guía «Dos días de gimnasio»': ('dos', 'Tu guía / Dos días de gimnasio'),
    'Guía «Plan de Navidad»': ('navidad', 'Tu guía / Plan de Navidad'),
    'Guía «La fuerza de tus padres»': ('padres', 'Tu guía / La fuerza de tus padres'),
    'Guía «Mes a mes»': ('mes', 'Tu guía / Mes a mes'),
    'Guía «Primeras 4 semanas»': ('semanas', 'Tu guía / Primeras 4 semanas'),
}

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: '<a href="%s" style="color:#593EDE; font-weight:bold;">%s</a>' % (m.group(2).replace('"', '%22'), m.group(1)), t)
    return t

correos = []
sec = None
cur = None
for line in md:
    if line.startswith('## '):
        nombre = line[3:].strip()
        sec = None
        for k, v in SECCIONES.items():
            if nombre.startswith(k):
                sec = v
        cur = None
        continue
    if line.startswith('### '):
        cur = None
        if sec:
            m = re.match(r'### Correo (\d) · (.+?) · «(.+)»\s*$', line)
            if not m:
                sys.exit('cabecera rara: ' + line)
            cur = {'key': sec[0], 'kicker': sec[1], 'n': int(m.group(1)), 'cuando': m.group(2),
                   'asunto': m.group(3), 'pre': None, 'cuerpo': [], 'boton': None, 'cerrado': False}
            correos.append(cur)
        continue
    if not cur or cur['cerrado']:
        continue
    s = line.strip()
    if not s:
        continue
    if s.startswith('**Preencabezado:**'):
        cur['pre'] = s[len('**Preencabezado:**'):].strip()
        continue
    if s.startswith('**Botón:**'):
        resto = s[len('**Botón:**'):].strip()
        m = re.match(r'\[(.+?)\]\((.+?)\)(?:\s*\((.+?)\))?(.*)$', resto)
        if not m:
            sys.exit('botón raro: ' + s)
        sec_links = re.findall(r'\[(.+?)\]\((.+?)\)', m.group(4) or '')
        cur['boton'] = {'txt': m.group(1), 'url': m.group(2), 'nota': m.group(3), 'debajo': sec_links}
        cur['cerrado'] = True
        continue
    cur['cuerpo'].append(s)

def cuerpo_html(lineas):
    out = []
    i = 0
    P = 'margin:0 0 16px;'
    while i < len(lineas):
        l = lineas[i]
        if l.startswith('- '):
            items = []
            while i < len(lineas) and lineas[i].startswith('- '):
                items.append(lineas[i][2:]); i += 1
            out.append('<ul style="margin:0 0 16px; padding-left:22px;">' + ''.join('<li style="margin:0 0 10px;">%s</li>' % inline(x) for x in items) + '</ul>')
            continue
        if re.match(r'\d+\. ', l):
            items = []
            while i < len(lineas) and re.match(r'\d+\. ', lineas[i]):
                items.append(re.sub(r'^\d+\. ', '', lineas[i])); i += 1
            out.append('<ol style="margin:0 0 16px; padding-left:24px;">' + ''.join('<li style="margin:0 0 10px;">%s</li>' % inline(x) for x in items) + '</ol>')
            continue
        out.append('<p style="%s">%s</p>' % (P, inline(l)))
        i += 1
    return '\n      '.join(out)

PIE = {
    'bienvenida': 'Estos correos de bienvenida terminan solos y el boletín te sigue llegando cada domingo. Sin spam, sin ruido. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.',
    'guia': 'Los correos sobre tu guía terminan solos y el boletín te sigue llegando cada domingo. Sin spam, sin ruido. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.',
}

PLANTILLA = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read()

# Imagen de cabecera (tanda 1 de imágenes, 11/12/2026): correo/cabeceras/<serie>-<n>.jpg (1200 x 600, JPG), alojada en la web,
# debajo del título y dentro de la franja morada. APAGADA hasta que Pelayo dé el visto bueno para cambiar los correos en
# MailerLite, porque html/ tiene que ser igual que lo que hay allí. Vista previa sin tocar html/:
#   FBE_IMG=1 FBE_SALIDA=/otra/carpeta python3 hacer.py
# Al encenderla: CON_IMAGEN = True, python3 hacer.py y subir cada correo (ver LEEME.md).
CON_IMAGEN = os.environ.get('FBE_IMG') == '1'
SALIDA = os.environ.get('FBE_SALIDA') or os.path.join(BASE, 'html')
RAIZ = os.path.dirname(os.path.dirname(BASE))
def imagen(key, n):
    nombre = '%s-%d.jpg' % (key, n)
    if not CON_IMAGEN or not os.path.exists(os.path.join(RAIZ, 'correo', 'cabeceras', nombre)):
        return ''
    return ('<tr><td bgcolor="#140B3A" style="background:#140B3A; padding:0; font-size:0; line-height:0;">'
            '<img src="https://fuerzabasadaenevidencia.com/correo/cabeceras/%s" width="600" height="300" alt="" '
            'style="display:block; width:100%%; max-width:600px; height:auto; border:0;"></td></tr>' % nombre)
RELLENO = '&#847;&zwnj;&nbsp;' * 40

def nota(t):
    t = t.strip()
    t = t[0].upper() + t[1:]
    if not t.endswith('.'):
        t += '.'
    return html.escape(t, quote=False)

def h1(t):
    t = html.escape(t, quote=False)
    a, _, b = t.rpartition(' ')
    return a + '&nbsp;' + b if a and len(b) <= 3 else t

def mini(h):
    h = re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S)
    h = '\n'.join(l.strip() for l in h.split('\n') if l.strip())
    return h

os.makedirs(SALIDA, exist_ok=True)
manifiesto = []
for c in correos:
    b = c['boton']
    if not (c['pre'] and b and c['cuerpo']):
        sys.exit('incompleto: %s %s' % (c['key'], c['n']))
    extra = ''
    if b['nota']:
        extra += '<p style="margin:10px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:14px; line-height:1.5; color:#55546A;">%s</p>' % nota(b['nota'])
    if b['debajo']:
        extra += '<p style="margin:14px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:15px; line-height:1.6;">' + ' &nbsp;·&nbsp; '.join('<a href="%s" style="color:#593EDE; font-weight:bold;">%s</a>' % (html.escape(u), html.escape(t, quote=False)) for t, u in b['debajo']) + '</p>'
    h = (PLANTILLA
         .replace('{{TITULO}}', html.escape(c['asunto'], quote=False))
         .replace('{{PRE}}', html.escape(c['pre'], quote=False) + RELLENO)
         .replace('{{KICKER}}', html.escape(c['kicker'], quote=False))
         .replace('{{H1}}', h1(c['asunto']))
         .replace('{{IMAGEN}}', imagen(c['key'], c['n']))
         .replace('{{CUERPO}}', cuerpo_html(c['cuerpo']))
         .replace('{{BOTON_URL}}', html.escape(b['url']))
         .replace('{{BOTON_TXT}}', html.escape(b['txt'], quote=False))
         .replace('{{EXTRA}}', extra)
         .replace('{{PIE}}', PIE['bienvenida' if c['key'] == 'bienvenida' else 'guia']))
    h = mini(h)
    if '{{' in h:
        sys.exit('hueco sin rellenar en %s %s' % (c['key'], c['n']))
    nombre = '%s-%d.html' % (c['key'], c['n'])
    open(os.path.join(SALIDA, nombre), 'w', encoding='utf-8').write(h)
    manifiesto.append({'archivo': nombre, 'key': c['key'], 'n': c['n'], 'cuando': c['cuando'], 'asunto': c['asunto'], 'pre': c['pre'], 'bytes': len(h.encode('utf-8'))})

json.dump(manifiesto, open(os.path.join(SALIDA, 'manifiesto.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for m in manifiesto:
    print(m['archivo'], m['bytes'], '|', m['cuando'], '|', m['asunto'])
print(len(manifiesto), 'correos')
