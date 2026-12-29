# ===== esencial.html (24/11/2026): FBE Esencial, la app sin seguimiento personal =====
# Planes en los docs del proyecto «claude/por-tu-cuenta-plan.md» y «claude/esencial-lanzamiento-enero.md».
# OCULTA hasta el vídeo del 3/1/2027: no se enlaza desde ninguna página de la web (solo desde la guía «Primeras semanas»,
# cuyo bloque se enseña a partir del 3/1), lleva noindex y queda fuera del sitemap, del buscador y de la caché sin conexión.
# Cifras: decisiones de Pelayo del 24/11/2026 (normal 19,99 y 29,99 € al mes, 199 y 299 € al año; fundador 14,99 y 19,99 € al
# mes y 149 y 199 € al año, mientras siga suscrito; 20 plazas; garantía de 14 días). Sin directos (decisión de Pelayo del 26/11/2026). No cambiarlas sin que él lo diga.
# Cobro (opción B, decidida por Pelayo el 24/11/2026): «Reservar plaza» lleva a la función de Netlify
# fuente/formularios/funciones/esencial.mjs, que cuenta las plazas y abre el pago de Stripe: se deja la tarjeta y no se cobra
# nada hasta el lunes 11 de enero; desde ahí se renueva solo, con el precio de fundador. La función devuelve aquí con
# ?esencial=pronto|casi|lleno|lleno-lista|cerrado|error y la página enseña su aviso (vista previa con ese mismo parámetro;
# ?esencial=abierto enseña los botones activos antes de abrir). Antes de ESEN_ABRE los botones salen desactivados; pasada la
# fecha de cierre (o con ESEN_LLENO = True), «plazas cerradas». Tras pagar, Stripe vuelve a esencial-gracias.html (noindex).
# Capturas: las de la app de los atletas (w3/) hasta tener las de la cuenta de demostración: si existen
# web-img/esencial-hoy.webp y web-img/esencial-progreso.webp (702 x 1519), entran solas. Desde el 30/11/2026, las de la demo (fuente/capturas-app/).
# Plan B (si la app no llega al 31/12): ESEN_INICIO = date(2027, 1, 25) y ESEN_CIERRE = date(2027, 1, 24), y cambiar a mano
# las fechas del bloque de la guía (guia-primeras-semanas/index.html, gracias.html y extra.js).
import datetime as _dt, shutil as _sh
from PIL import Image as _Img
ESEN_INICIO = _dt.date(2027, 1, 11)      # lunes de la semana 1: empiezan todos
ESEN_CIERRE = _dt.date(2027, 1, 10)      # domingo: último día para reservar (o antes, si se llenan)
ESEN_ABRE = _dt.date(2026, 12, 11)   # abiertas el 11/12/2026 (Pelayo: abrir antes del 1/1 en cuanto estuvieran las condiciones; seguro en vigor desde el 1/1)
# Decisión de Pelayo (10/12/2026): las reservas solo se abren con las condiciones de contratación publicadas (falta el seguro de RC
# y el visto bueno de su gestor). Con ESEN_ABRE = None la página dice «Las reservas abren muy pronto» y los botones no se activan,
# y en FECHAS de fuente/formularios/funciones/esencial.mjs va abre: Infinity (si no, se podría reservar con el enlace directo de
# la función). Al publicar las condiciones: la fecha nueva aquí (_dt.date(...)) y en la función, las dos juntas.
ESEN_VIDEO = _dt.date(2027, 1, 3)        # domingo del vídeo: abren las 20 plazas del vídeo
ESEN_PLAZAS = 20                         # por ventana: 20 para la lista de espera y 20 para el vídeo (las cuenta la función)
ESEN_SIG = _dt.date(2027, 3, 1)          # siguiente tanda en la web, al precio normal (27/12/2026; Pelayo: «Puedes decidir tu o proponer la fecha»). Se confirma con la revision de la semana 6 (15 al 21/2)
ESEN_LLENO = False                       # True si se llenan antes del cierre
# Si cambian estas fechas, cambiarlas también en FECHAS de fuente/formularios/funciones/esencial.mjs
ESEN_FN = 'https://fbe-formularios.netlify.app/.netlify/functions/esencial'
# Pago en la propia web (11/12/2026): «Reservar plaza» lleva a esencial-reserva.html, que pone la casilla de las condiciones y el
# botón «Reservar con obligación de pago» y usa los Elements de Stripe para la tarjeta (ver datosPagoWeb en la función).
ESEN_PAGO = {(k, p): f'esencial-reserva.html?n={k}&amp;p={p}' for k in ('ent', 'nut') for p in ('m', 'a')}
# Cabecera de las tres paginas de FBE Esencial (25/12/2026): en el ordenador, el boton blanco «Pedir plaza» lleva a la asesoria y se
# confunde con «Reservar plaza». En la de venta lleva a los precios; en la reserva y en gracias no sale.
_ES_BT = f'<a class="btn peq claro" href="{FORM}">Pedir plaza</a>'
assert cabecera().count(_ES_BT) == 1, 'esencial.py: ha cambiado el boton de la cabecera'
_ES_CAB_V = cabecera().replace(_ES_BT, '<a class="btn peq claro" href="#precios">Ver precios</a>')
_ES_CAB_R = cabecera().replace('  ' + _ES_BT + '\n', '')
# Clave PUBLICABLE de Stripe (empieza por pk_live_): es pública por diseño, va en la página para cargar el formulario de la tarjeta.
# Nunca la secreta (sk_) ni la restringida (rk_), que solo están en Netlify. Sin ella, esencial-reserva.html enseña «No se ha podido
# abrir el pago».
ESEN_PK = 'pk_live_51S66PYAf1PxT1FDlBeacP3WpJhwINKqltPvds6L00jRem2Vi30TcqgzoRrnt5gqzL9M73cmAayMjBgzNl0FKBNy500VkDTU4TP'   # la pasó Pelayo el 11/12/2026
ESEN_PORTAL = 'https://billing.stripe.com/p/login/9B6bJ0ccQ4exeMxcsKbV601'   # portal de Stripe de FBE Esencial: baja y tarjeta
_ES_DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
_ES_MES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
def _es_f(d, dia=True): return (f'{_ES_DIAS[d.weekday()]} ' if dia else '') + f'{d.day} de {_ES_MES[d.month - 1]}'
def _es_eur(x): return (f'{x:.2f}'.replace('.', ',') if x != int(x) else str(int(x))) + ' €'
_ES_ABRE = f'{ESEN_INICIO.day} {_ES_MES[ESEN_INICIO.month - 1][:3]}'
# nivel: clave, nombre, para quién, fundador al mes, fundador al año, normal al mes, normal al año, lo que lleva
ESEN_NIV = [
    ('ent', 'Entrenamiento', 'Tu plan de fuerza, que avanza solo semana a semana.', 14.99, 149, 19.99, 199,
     ['Plantilla según tu objetivo, tus días, tu material y tu nivel', 'Cada semana, la siguiente, con mis reglas de progresión y los cuatro frenos',
      'Tu progreso y tus récords, sacados de lo que apuntas', 'Comunidad, guías de Aprende y recetario para consultar', 'Respuestas a las dudas frecuentes, con buscador, en la app']),
    ('nut', 'Entrenamiento y nutrición', 'Lo mismo, con tu plan de nutrición y tu menú en la misma app.', 19.99, 199, 29.99, 299,
     ['Todo lo de Entrenamiento', 'Plan de nutrición con ajuste cada semana', 'Menú semanal con las recetas del recetario']),
]
# Lo que no lleva (pagina y condiciones de contratacion, que lo copian para que el PDF del correo diga lo mismo)
ESEN_NO = [('Chat conmigo', 'No hay mensajes uno a uno.'), ('Revisión semanal', 'Nadie mira tu semana antes de que llegue: la prepara la app.'),
           ('Ajustes a medida', 'No cambio ejercicios ni pautas para tu caso concreto.')]
_ES_NO_LI = ''.join(f'<li><i>{ico("no")}</i><b>{t}</b><span>{d}</span></li>' for t, d in ESEN_NO)
# Garantia (pagina y gracias): cuenta desde el primer cobro, como dicen las condiciones (C8 A, 8/12/2026; frase cambiada el 10/12/2026)
ESEN_GAR = 'Si en los 14 días siguientes al primer cobro no te convence, te devuelvo el dinero entero.'
# Plan anual (cuarta revisión, 10/12/2026): la misma frase que las condiciones, junto a los precios y en la casilla de pago del anual
ESEN_ANUAL = 'En el plan anual, la baja no devuelve los meses que quedan.'

def _es_cap(slot, w3, alt):
    # Captura de la cuenta de demostración (web-img/<slot>.webp) si existe; si no, la de la app de los atletas (w3/),
    # recortada a la columna de la app (las de w3 son de 702 px de ancho con márgenes a los lados) con forma de móvil.
    # Sale siempre como img/<slot>.webp: la usa también el bloque de la guía «Primeras semanas» (img/esencial-hoy.webp).
    if os.path.exists(f'web-img/{slot}.webp'):
        _sh.copy(f'web-img/{slot}.webp', f'{SAL}/img/{slot}.webp'); w, h = _Img.open(f'web-img/{slot}.webp').size
    else:
        im = _Img.open(f'w3/{w3}.webp').convert('RGB'); x0, x1 = 134, 568; im = im.crop((x0, 0, x1, round((x1 - x0) * 1519 / 702)))
        im.save(f'{SAL}/img/{slot}.webp', 'WEBP', quality=88, method=6); w, h = im.size
    return f'<figure class="pa-tel"><img class="pa-cap" src="img/{slot}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></figure>'
_ES_HOY = _es_cap('esencial-hoy', 'portada', 'La app en el móvil: Hoy, con la sesión que toca y el plan de esta semana')
_ES_PROG = _es_cap('esencial-progreso', 'fuerza', 'La app en el móvil: tu progreso, con lo que ha subido tu fuerza y tus récords')
# Hueco para el video en bucle de FBE Esencial (23/12/2026; Pelayo: «puedes dejarlo anadido para cuando publiquemos el 3 del 1 la pagina»).
# Sale solo si existen web-vid/esencial-bucle.mp4 y .jpg, en el sitio de la primera captura y con su mismo marco; si no, la pagina queda como estaba.
# Tiene que ser el video de FBE Esencial (la cuenta de demostracion de las capturas). El de FBE Equipo (app-bucle) NO vale aqui: ensena «Tu coach» y la
# pestana Mensajes, y esta pagina dice que Esencial no lleva chat ni ajustes a medida. Al llegar el archivo, comprobar que la etiqueta dice lo que se ve.
_ES_VID = VIDEO_BUCLE('esencial-bucle', 'FBE Esencial en marcha: el día, la sesión, apuntar una serie y el progreso', 'tel')

def _es_plan(n):
    k, nom, para, fm, fa, nm, na, items = n
    hm, ha = ESEN_PAGO[(k, 'm')], ESEN_PAGO[(k, 'a')]
    b = (f'<a class="btn peq es-b" href="{hm}" data-umami-event="Reservar FBE Esencial" data-umami-event-nivel="{k}" data-umami-event-pago="mensual">Reservar plaza</a>'
         if hm else '<a class="btn peq es-b" role="link" aria-disabled="true">Muy pronto</a>')
    return (f'<article class="plan tf es-plan n{1 if k == "ent" else 2} sube" id="{"entrenamiento" if k == "ent" else "nutricion"}" data-nivel="{k}" data-m="{_es_eur(fm)}" data-a="{_es_eur(fa)}" '
            f'data-mn="{_es_eur(nm)}" data-an="{_es_eur(na)}" data-hm="{hm}" data-ha="{ha}"><h3>{nom}</h3><p class="tf-para">{para}</p>'
            f'<p class="tf-eur es-ab"><b class="es-v">{_es_eur(fm)}</b><small class="es-u">al mes</small></p>'
            f'<p class="tf-mas es-ab"><span>Precio normal: <span class="es-n">{_es_eur(nm)} al mes</span></span><span>IVA incluido</span></p>'
            f'<p class="tf-eur es-ce"><b>{_es_eur(nm)}</b><small>al mes</small></p><p class="tf-mas es-ce"><span>O {_es_eur(na)} al año. IVA incluido</span></p>'
            f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>{b}</article>')

# Código de «Recomienda FBE Esencial» (25/12/2026): APAGADO. Con FBE_RECOMIENDA=1 la reserva enseña un campo para ponerlo (recomienda/campo.py). Apagado, no cambia ni una letra.
if os.environ.get('FBE_RECOMIENDA') == '1': exec(open('recomienda/campo.py', encoding='utf-8').read())
else:
    _DE_GUARDA = _DE_CAMPO = _DE_JS = ''
    def _de_fn(js): return js
ES_JS = '''<script>(function(){var D=document,g=D.getElementById('es-per'),s=D.getElementById('precios');if(!g||!s)return;
var T=Date.now(),A=new Date(s.getAttribute('data-abre')).getTime(),C=new Date(s.getAttribute('data-cierra')).getTime(),
q=(location.search.match(/[?&]esencial=([a-z-]+)/)||[])[1]||'',
est=/^(pronto|casi|lleno|lleno-lista|cerrado|error)$/.test(q)?q:q==='abierto'?'':(s.getAttribute('data-lleno')==='1'||T>C)?'cerrado':T<A?'pronto':'',ap=q==='apuntado',L=D.getElementById('avisame');
if(est){s.setAttribute('data-estado',est);var av=s.querySelector('[data-aviso="'+est+'"]');if(av&&!(ap&&est==='cerrado'))av.hidden=false}
if(ap)s.querySelector('[data-aviso="apuntado"]').hidden=false;
if(est==='cerrado'){D.documentElement.setAttribute('data-esen','cerrado');D.addEventListener('DOMContentLoaded',function(){[].forEach.call(D.querySelectorAll('a[href="#precios"]'),function(a){a.setAttribute('href','#avisame');a.textContent='Avísame'})})}
if(L&&!ap&&(est==='cerrado'||est==='lleno')){L.hidden=false;if(location.hash==='#avisame')L.scrollIntoView()}
function pinta(p){[].forEach.call(g.querySelectorAll('button'),function(b){b.setAttribute('aria-pressed',b.getAttribute('data-p')===p?'true':'false')});
[].forEach.call(s.querySelectorAll('.es-plan'),function(c){var d=c.dataset,b=c.querySelector('.es-b'),h=d['h'+p],u=p==='m'?'al mes':'al año';
c.querySelector('.es-v').textContent=d[p];c.querySelector('.es-u').textContent=u;c.querySelector('.es-n').textContent=d[p+'n']+' '+u;
if(h&&est!=='pronto'){b.setAttribute('href',h);b.removeAttribute('aria-disabled');b.removeAttribute('role');b.textContent='Reservar plaza';b.setAttribute('data-umami-event','Reservar FBE Esencial');b.setAttribute('data-umami-event-nivel',d.nivel);b.setAttribute('data-umami-event-pago',p==='m'?'mensual':'anual')}
else{b.removeAttribute('href');b.setAttribute('role','link');b.setAttribute('aria-disabled','true');b.textContent=h?s.getAttribute('data-pronto'):'Muy pronto';b.removeAttribute('data-umami-event')}})}
g.addEventListener('click',function(ev){var b=ev.target.closest('button');if(b)pinta(b.getAttribute('data-p'))});
pinta('m')})();</script>'''
# ---- Lista de espera (27/12/2026; Pelayo: «Haz los 4»). Con las plazas cerradas o llenas, la pagina ensena un formulario propio que envia al
# de MailerLite «FBE Esencial · Avísame cuando abra (web)» (208017601319667149, copia del de febrero, doble confirmacion) y mete en el
# grupo del mismo nombre (208017320874870222). No entra en «Atletas PL coaching», para que no salte la bienvenida. Al confirmar se vuelve a
# esencial?esencial=apuntado#precios. Vista previa: ?esencial=cerrado, ?esencial=lleno y ?esencial=apuntado.
ESEN_LISTA = '208017601319667149'
_ES_LISTA = f'''<div class="gw-caja es-lista" id="avisame" hidden><form id="es-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/{ESEN_LISTA}/subscribe" method="post" target="_blank" novalidate>
    <div><h3>Déjame tu correo</h3><p>Te escribo el día que se abran las reservas, y así no tienes que estar pendiente.</p></div>
    <div><label for="es-m">Tu correo</label><input id="es-m" type="email" name="fields[email]" autocomplete="email" inputmode="email" required aria-describedby="es-e es-nl" placeholder="nombre@correo.com">
    <p class="gw-web" aria-hidden="true"><label>No rellenes esto<input type="text" name="web" tabindex="-1" autocomplete="off"></label></p><input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
    <p class="gw-mal" id="es-e" role="alert" hidden></p><button class="btn" type="submit">Avísame cuando abra</button>
    <p class="gw-n" id="es-nl">También te llega el boletín de los domingos. Te das de baja cuando quieras. <a href="{PRIV}">Privacidad</a>.</p></div></form>
  <div id="es-ok" class="gw-ok" tabindex="-1" hidden><h3>Mira tu correo</h3><p>Si es la primera vez que te apuntas, te pido un clic para confirmar que eres tú; sin él no te puedo escribir. Si no lo ves, busca en Spam o en Promociones.</p></div></div>'''
ES_LJS = '''<script>(function(){var D=document,f=D.getElementById('es-f');if(!f||!window.fetch||!window.FormData)return;var b=f.querySelector('button'),e=D.getElementById('es-e'),c=f.elements['fields[email]'],t=b.textContent;
function mal(x){e.textContent=x;e.hidden=false;c.setAttribute('aria-invalid','true');c.focus();b.disabled=false;b.textContent=t}
c.addEventListener('input',function(){e.hidden=true;c.removeAttribute('aria-invalid')});
f.addEventListener('submit',function(ev){ev.preventDefault();if(f.elements.web.value)return;var v=c.value.trim();if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(v))return mal('Revisa el correo: falta algo o sobra un espacio.');
b.disabled=true;b.textContent='Enviando…';var d=new FormData(f);d.delete('web');d.set('fields[email]',v);
fetch(f.action,{method:'POST',body:d,headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(r){if(!r.success)return mal('MailerLite no ha aceptado ese correo. Revísalo o prueba con otro.');
f.hidden=true;var s=D.getElementById('es-ok');s.hidden=false;s.focus();if(window.umami)umami.track('FBE Esencial: avísame')
}).catch(function(){mal('No he podido enviarlo. Comprueba la conexión y vuelve a probar.')})})})();</script>'''

_es_cierra = f'{ESEN_CIERRE.isoformat()}T23:59:59+01:00'
# Avisos de #precios: los enseña ES_JS según el estado (data-aviso). Ver la cabecera de este archivo.
def _es_aviso(k, t, u, boton=''):
    return f'<div class="es-cerrado es-aviso sube" data-aviso="{k}"{" id=" + chr(34) + "es-cerrado" + chr(34) if k == "cerrado" else ""} hidden><b>{t}</b><span>{u}</span>{boton}</div>'
_ES_BOL = '<a class="btn peq" href="newsletter.html#alta">Apuntarme al boletín</a>'
_ES_ABRE_ISO = f'{ESEN_ABRE.isoformat()}T00:00:00+01:00' if ESEN_ABRE else '9999-12-31T00:00:00+01:00'   # sin fecha: nunca se activan los botones
_ES_PRONTO = f'Desde el {_es_f(ESEN_ABRE, False)}' if ESEN_ABRE else 'Muy pronto'
def _es_avisos(lista): return ''.join([   # lista: el boton de «cerrado» y «lleno» (en esencial.html va el formulario debajo; en la reserva, un enlace a el)
    _es_aviso('cerrado', 'Las plazas de esta tanda están cerradas.', f'La siguiente está prevista para el {_es_f(ESEN_SIG)}. Te aviso por correo cuando se abran las reservas.', lista('cerrado')),
    _es_aviso('pronto', f'Las reservas abren el {_es_f(ESEN_ABRE)}.' if ESEN_ABRE else 'Las reservas abren muy pronto.',
              f'Ese día ya puedes reservar tu plaza. Empezamos todos el {_es_f(ESEN_INICIO)}.' if ESEN_ABRE else f'Cuando abran, podrás reservar tu plaza en esta misma página. Empezamos todos el {_es_f(ESEN_INICIO)}.'),
    _es_aviso('casi', 'Ahora mismo no quedan plazas libres.', 'Hay reservas a medias: si alguna no se termina, su plaza vuelve a quedar libre en media hora.', '<a class="btn peq" href="esencial.html#precios">Volver a probar</a>'),
    _es_aviso('lleno', f'Las {ESEN_PLAZAS} plazas ya están reservadas.', f'La siguiente tanda está prevista para el {_es_f(ESEN_SIG)}. Te aviso por correo cuando se abran las reservas.', lista('lleno')),
    _es_aviso('lleno-lista', f'Las {ESEN_PLAZAS} plazas de la lista de espera ya están reservadas.', f'El {_es_f(ESEN_VIDEO)}, con el vídeo, se abren {ESEN_PLAZAS} plazas más para empezar el mismo día. Lo aviso en el boletín.', _ES_BOL),
    _es_aviso('error', 'No se ha podido abrir el pago.', f'Vuelve a probar en unos minutos. Si sigue sin ir, escríbeme a {_CCM}.'),
])
_ES_AVISOS = _es_avisos(lambda k: '') + _es_aviso('apuntado', 'Ya estás en la lista.', f'Te escribo cuando se abran las reservas de la siguiente tanda, prevista para el {_es_f(ESEN_SIG)}.')
# Imágenes de la tanda 1 (11/12/2026): encima de cada paso y de cada freno, y junto a cada fecha. Cada grupo solo sale si están
# todas sus imágenes en web-img/ (es-paso-1..4, es-freno-1..4, es-fecha-1..3, 720 x 720); si falta una, ese grupo queda como antes.
_ES4 = T4('es-no-lleva', 'es-para-ti', 'es-no-para-ti')  # tanda 4 de imagenes
_ES_GR = {'paso': _todas(*[f'es-paso-{i}' for i in range(1, 5)]), 'freno': _todas(*[f'es-freno-{i}' for i in range(1, 5)]),
          'fecha': _todas(*[f'es-fecha-{i}' for i in range(1, 4)])}
_ES_PASO_C, _ES_FRENO_C, _ES_FECHA_C = (' con-img' if _ES_GR[g] else '' for g in ('paso', 'freno', 'fecha'))
def _ES_IMG(n, clase='es-img'): return ilus(n, clase) if _ES_GR[n.split('-')[1]] else ''
# Boton del App Store bajo las capturas (18/12/2026; apagado hasta el 3/1 con TIENDAS de sitio-cab.py). Lleva a la pagina de
# producto «FBE Esencial». En la app de iPhone se compra al precio normal (decision de Pelayo del 15/12/2026), de ahi la ultima frase.
_ES_TIENDA = (f'\n  <div class="tienda-fila sube">{tiendas(APP_IOS_ESEN, "esencial", True)}<p>La app se llama FBE Equipo y está en el App Store y en Google Play. '
              '<span class="es-ab">Si reservas aquí, entras en ella con tu misma cuenta. El precio de fundador solo está en esta página.</span>'
              '<span class="es-ce">En el iPhone no hace falta esperar a la siguiente tanda: puedes suscribirte dentro de la app y empiezas el lunes siguiente.</span></p></div>') if TIENDAS else ''
_es_cuerpo = f'''
<section id="como"><div class="in"><div class="entrada sube"><h2>Cómo funciona</h2><p>Cuatro pasos. Desde ahí, cada semana la prepara la app.</p></div>
  <ol class="tf-pasos sube{_ES_PASO_C}"><li>{_ES_IMG("es-paso-1")}<b>Reservas tu plaza</b><span>Eliges nivel y si pagas al mes o al año, y dejas tu tarjeta.<span class="es-ab"> No se cobra nada hasta el {_es_f(ESEN_INICIO)}, cuando empezamos todos.</span></span></li><li>{_ES_IMG("es-paso-2")}<b>Rellenas el cuestionario</b><span>Tu objetivo, tus días, tu material y unas preguntas de salud. Si en ellas sale que conviene consultar, no empiezas sin el visto bueno de tu médico o una <a href="puesta-a-punto.html">Puesta a punto</a> conmigo.</span></li><li>{_ES_IMG("es-paso-3")}<b>Empiezas<span class="es-ab"> el {_es_f(ESEN_INICIO)}</span></b><span>Si no entrenas, con las cuatro semanas de la guía <a href="guia-primeras-semanas/">«Cómo empezar»</a>. Si ya entrenas, con la plantilla de tu nivel.</span></li><li>{_ES_IMG("es-paso-4")}<b>Cada semana, la siguiente</b><span>Apuntas kilos y repeticiones y, con eso, la app te prepara la semana siguiente con mis reglas de progresión.</span></li></ol>
</div></section>
<section class="hoja pa-movil-s es-app"><div class="in">
  <div class="sube"><div class="entrada" style="text-align:left;margin-inline:0"><h2>Lo que ves en la app</h2><p>Qué toca hoy, con cada ejercicio, y al acabar, tu progreso: sale solo de lo que apuntas en cada sesión, sin rellenar nada aparte.</p></div>
    <p class="es-nota">Capturas de FBE Esencial, de una cuenta de demostración.</p>{_ES_TIENDA}</div>
  <div class="pa-moviles sube">{_ES_VID or _ES_HOY}{_ES_PROG}</div>
</div></section>
<section id="frenos"><div class="in"><div class="entrada sube"><h2>Como no reviso yo tu semana, la app lleva cuatro frenos</h2><p>Son reglas solo para FBE Esencial, para que la progresión sea prudente cuando nadie la mira.</p></div>
  <ol class="es-frenos sube{_ES_FRENO_C}"><li>{_ES_IMG("es-freno-1")}<b>Parte de lo que hiciste</b><span>Si un día mueves menos peso del previsto, la semana siguiente parte de lo que hiciste, no de lo previsto.</span></li><li>{_ES_IMG("es-freno-2")}<b>Pregunta si ve una errata</b><span>Si un dato parece mal apuntado, te pregunta antes de preparar la semana. Si lo confirmas, se usa.</span></li><li>{_ES_IMG("es-freno-3")}<b>No sube a costa de repeticiones</b><span>Si al subir el peso fueras a quedarte por debajo de tu mínimo de repeticiones, no lo sube: antes suma repeticiones.</span></li><li>{_ES_IMG("es-freno-4")}<b>Baja si te atascas</b><span>Si dos semanas seguidas te quedas por debajo de tu rango, baja un escalón el peso para volver a él.</span></li></ol>
</div></section>
<section class="hoja" id="precios" data-abre="{_ES_ABRE_ISO}" data-cierra="{_es_cierra}" data-pronto="{_ES_PRONTO}"{' data-lleno="1"' if ESEN_LLENO else ''}><div class="in">
  <div class="tf-barra sube"><div><h2><span class="es-ab">Precio de fundador</span><span class="es-ce">Los dos niveles</span></h2><p class="es-ab">Lo mantienes mientras sigas suscrito. Si te das de baja y vuelves, pagas el normal.</p></div>
    <div class="tf-per" id="es-per" role="group" aria-label="Forma de pago"><button type="button" data-p="m" aria-pressed="true">Mensual</button><button type="button" data-p="a" aria-pressed="false">Anual<small>2 meses gratis</small></button></div></div>
  {_ES_AVISOS}
  {_ES_LISTA}
  <div class="planes es-planes">{"".join(_es_plan(n) for n in ESEN_NIV)}</div>
  <div class="es-seguros sube"><div class="es-garantia es-hoy es-ab"><i>{ico("candado")}</i><div><b>Hoy no pagas nada</b><span>Reservas con tu tarjeta y el primer cobro es el {_es_f(ESEN_INICIO)}. Si te das de baja antes, no se cobra nada.</span></div></div>
    <div class="es-garantia"><i>{ico("medalla")}</i><div><b>Garantía de 14 días</b><span>{ESEN_GAR}</span></div></div></div>
  <p class="tf-nota sube es-ab" style="text-align:center">Todos los precios llevan el IVA incluido. {ESEN_ANUAL} {ESEN_PLAZAS} plazas, hasta el {_es_f(ESEN_CIERRE)} o hasta que se llenen. Para mayores de 18 años que vivan en España o en otro país de la UE.</p>
</div></section>
<section id="no-lleva"><div class="in"><div class="entrada sube">{ENT_IMG("es-no-lleva", _ES4)}<h2>Lo que no lleva</h2><p>Para que sepas desde el principio qué es y qué no es.</p></div>
  <ul class="es-no sube">{_ES_NO_LI}</ul>
  <div class="calc sube" style="margin-top:2rem"><div><h3>¿Prefieres que lo revise yo cada semana?</h3><p>Eso son los programas con seguimiento: plan a medida, revisión semanal y contacto conmigo por la app. <b>Desde {DESDE} € al trimestre.</b></p></div><div><a class="btn claro" href="programas.html">Ver los programas</a></div></div>
</div></section>
<section class="hoja es-ab" id="fechas"><div class="in dos">
  <div class="entrada sube" style="text-align:left;margin-inline:0"><h2>Las fechas</h2><p>Empezamos todos a la vez: en la comunidad vais por la misma semana.</p></div>
  <ol class="es-fechas sube{_ES_FECHA_C}"><li>{_ES_IMG("es-fecha-1", "es-mini")}<span class="es-cuando">Hasta el {_es_f(ESEN_CIERRE)}</span><b>Reservas</b><span>O hasta que se llenen las {ESEN_PLAZAS} plazas.</span></li><li>{_ES_IMG("es-fecha-2", "es-mini")}<span class="es-cuando">{_es_f(ESEN_INICIO).capitalize()}</span><b>Semana 1</b><span>Todos empezamos el mismo día. Ese día se cobra la primera cuota.</span></li><li>{_ES_IMG("es-fecha-3", "es-mini")}<span class="es-cuando">Cada semana</span><b>Tu semana siguiente</b><span>La prepara la app con lo que apuntas, con mis reglas de progresión y los cuatro frenos.</span></li></ol>
</div></section>
<section><div class="in"><div class="encaje sube" style="margin:0">
  <div>{ilus("es-para-ti", "encaje-img") if _ES4 else ""}<h3>Es para ti si…</h3><ul><li>Empiezas de cero o vuelves tras mucho tiempo: las cuatro primeras semanas son las de la guía</li><li>Ya entrenas y quieres que tu plan avance sin pensarlo cada semana</li><li>Tienes 18 años o más y vives en España o en otro país de la UE</li></ul></div>
  <div class="no">{ilus("es-no-para-ti", "encaje-img") if _ES4 else ""}<h3>No es para ti si…</h3><ul><li>Quieres que alguien revise tu técnica o tu semana: para eso están los <a href="programas.html">programas</a></li><li>Necesitas que alguien supervise tus sesiones por una enfermedad o una lesión</li><li>Ya entrenas conmigo: ya tienes la app y mi seguimiento</li></ul></div>
</div></div></section>
<section class="hoja" id="preguntas"><div class="in"><div class="entrada sube"><h2>Preguntas</h2></div>
  <div class="faq sube"><details><summary>¿Necesito experiencia?</summary><p>No. Si empiezas de cero o vuelves tras mucho tiempo, las cuatro primeras semanas son las de la guía «Cómo empezar», en la app. Si ya entrenas, empiezas con la plantilla de tu nivel.</p></details><details><summary>¿Cuántos días a la semana?</summary><p>Si empiezas de cero, dos: las cuatro semanas de la guía y, desde la quinta, una plantilla de dos días. Si ya entrenas, los que pongas en el cuestionario.</p></details><details><summary>¿Qué material necesito?</summary><p>La plantilla se elige con el material que pongas en el cuestionario. Las cuatro semanas de la guía son de gimnasio, y cada ejercicio trae su alternativa. Si entrenas en casa, la app te da su versión para casa.</p></details><details><summary>¿Hablo contigo?</summary><p>No hay chat conmigo ni reviso tu semana: eso lo llevan los <a href="programas.html">programas con seguimiento</a>. Para las dudas, la app trae respuestas a las más frecuentes, con buscador, y la comunidad.</p></details><details><summary>¿Y si tengo una enfermedad o tomo medicación?</summary><p>Antes de empezar contestas unas preguntas de salud. Si sale que conviene consultar, no empiezas sin el visto bueno de tu médico o una <a href="puesta-a-punto.html">Puesta a punto</a> conmigo. Si quieres saberlo ya, tienes la herramienta <a href="revision-medica.html">¿Necesito revisión médica antes de entrenar?</a></p></details><details><summary>¿Y si me duele algo?</summary><p>La app no valora el dolor. Si con el esfuerzo notas dolor u opresión en el pecho, falta de aire que no cuadra con lo que estás haciendo, mareos o palpitaciones, para y habla con tu médico. Para las molestias al entrenar tienes el <a href="semaforo-dolor.html">semáforo del dolor</a>.</p></details><details><summary>¿Es lo mismo que la guía gratis?</summary><p>La guía son las cuatro semanas en papel. En la app, además, apuntas kilos y repeticiones, guarda tus marcas en la cuarta semana y, desde la quinta, te prepara cada semana la siguiente.</p></details><details class="es-ab"><summary>¿Cuándo se me cobra?</summary><p>Al reservar dejas tu tarjeta, pero no se cobra nada. La primera cuota se cobra el {_es_f(ESEN_INICIO)} y, desde ahí, cada mes o cada año, según lo que elijas, con el mismo precio de fundador.</p></details><details><summary>¿Puedo darme de baja?</summary><p>Sí, cuando quieras, desde <a href="{ESEN_PORTAL}" rel="noopener">tu suscripción</a>, con el correo con el que reservaste. Sigues dentro hasta el final del periodo que hayas pagado<span class="es-ab">, y si te das de baja antes del {_es_f(ESEN_INICIO, False)}, no se cobra nada</span>. Si vuelves más adelante, pagas el precio normal.</p></details><details><summary>¿Y si se llenan las plazas?</summary><p>Aviso en el <a href="newsletter.html#alta">boletín</a> cuando abra la siguiente tanda.</p></details></div>
</div></section>
{ES_JS}{ES_LJS}{_DE_GUARDA}'''
_es_cta = (f'<div class="cta"><a class="btn claro" href="#precios">Ver precios</a><a class="enl" href="#como">Cómo funciona</a></div>'
           + datos((_es_eur(ESEN_NIV[0][3]), 'al mes, precio de fundador'), (str(ESEN_PLAZAS), 'plazas'), (_ES_ABRE, 'empezamos todos')))
FIJO_ES = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="#como">Cómo funciona</a><a class="btn claro" href="#precios">Ver precios</a></div>'
open(f'{SAL}/esencial.html', 'w', encoding='utf-8').write(f'''{cabeza('esencial.html', 'FBE Esencial', 'La app de Fuerza Basada en Evidencia sin seguimiento personal: tu plan de fuerza, preparado cada semana con las reglas de progresión de Pelayo. Plazas de fundador.', '<meta name="robots" content="noindex">')}
{_ES_CAB_V}
<header class="hero mini t-esencial foto" id="inicio">{ANILLOS}<div class="in"><div class="txt"><span class="miga"><a href="index.html">Inicio</a> / FBE Esencial</span><h1>Entrena por tu cuenta, con mis reglas de progresión.</h1><p class="sub">FBE Esencial es la app con la que trabajo con mis atletas, sin seguimiento personal: te dice qué toca cada día, apuntas lo que haces y cada semana te prepara la siguiente.<span class="es-ab"> Plazas de fundador para empezar todos el {_es_f(ESEN_INICIO)}.</span></p>{_es_cta}</div><div class="pa-hero">{_ES_HOY.replace(' loading="lazy"', ' fetchpriority="high"')}</div></div></header>
<main id="contenido">{_es_cuerpo}</main>
<section class="cierre">{ANILLOS}<div class="marca-agua">{LOBO}</div><div class="in sube"><div class="es-ab"><h2>¿Empezamos el {_es_f(ESEN_INICIO, False)}?</h2><p>Plazas de fundador hasta el {_es_f(ESEN_CIERRE)}, o hasta que se llenen.</p><a class="btn claro" href="#precios">Ver precios</a></div><div class="es-ce"><h2>¿Te aviso de la siguiente tanda?</h2><p>Está prevista para el {_es_f(ESEN_SIG)}. Déjame tu correo y te escribo cuando se abran las reservas.</p><a class="btn claro" href="#avisame">Avísame cuando abra</a></div></div></section>
{PIE}
{FIJO_ES}
<script src="fbe.js"></script></body></html>''')

# ===== esencial-reserva.html (11/12/2026): el último paso de la reserva, en la propia web =====
# noindex, fuera del sitemap, del buscador y de la caché sin conexión, en TAB_VENTA y sin «Guardar». Lee ?n=ent|nut&p=m|a, pide a
# la función una sesión de pago (?sesion=1; con ?prueba=1, una de prueba que no cuenta como plaza) y monta el formulario de la
# tarjeta de Stripe con Stripe.js «dahlia» (js.stripe.com/dahlia/stripe.js, la misma versión que la API de la sesión: la v3 de siempre
# es la antigua y no trae initCheckoutElementsSdk; así falló la primera prueba de Pelayo, el 11/12/2026). La casilla y el botón son de la página: Stripe no deja poner «Reservar con obligación de pago» en el suyo.
# Si la función dice que no hay plaza o que no está abierto, enseña el mismo aviso que esencial.html.
_RES_PRIMER = f'{_es_f(ESEN_INICIO)} de {ESEN_INICIO.year}'
_RES_DATOS = json.dumps({'fn': ESEN_FN, 'pk': ESEN_PK, 'anual': ESEN_ANUAL,
                         'niv': {n[0]: {'nom': n[1], 'm': _es_eur(n[3]), 'a': _es_eur(n[4])} for n in ESEN_NIV}}, ensure_ascii=False)
_RES_AVISOS = _es_avisos(lambda k: f'<a class="btn peq" href="esencial.html?esencial={k}#avisame">Avísame cuando abra</a>') + _es_aviso('elige', 'Elige primero tu plaza.', 'Escoge el nivel y la forma de pago en la página de FBE Esencial.', '<a class="btn peq" href="esencial.html#precios">Ver precios</a>')
RES_JS = """<script>(function(){var D=document,f=D.getElementById('r-form'),R=D.getElementById('reserva');if(!f||!R)return;
var X=JSON.parse(D.getElementById('r-datos').textContent),q=new URLSearchParams(location.search),n=q.get('n'),p=q.get('p'),prueba=q.get('prueba')==='1',CO=null,listo=false;
function aviso(k){R.setAttribute('data-estado',k);var a=R.querySelector('[data-aviso="'+k+'"]')||R.querySelector('[data-aviso="error"]');if(a){a.hidden=false;a.classList.add('ya')}f.hidden=true;var r=D.getElementById('r-resumen');if(r)r.hidden=true}
function err(t){var e=D.getElementById('r-error');e.textContent=t;e.hidden=!t}
function ocupado(o){var b=D.getElementById('r-boton');f.setAttribute('aria-busy',o?'true':'false');b.disabled=o||!listo;b.textContent=o?'Reservando…':'Reservar con obligación de pago'}
if(!X.niv[n]||!/^(m|a)$/.test(p)){aviso('elige');return}
var v=X.niv[n],imp=v[p],cada=p==='m'?'mes':'año';
[].forEach.call(D.querySelectorAll('.r-nom'),function(x){x.textContent=v.nom});
[].forEach.call(D.querySelectorAll('.r-imp'),function(x){x.textContent=imp});
[].forEach.call(D.querySelectorAll('.r-cada'),function(x){x.textContent=cada});
[].forEach.call(D.querySelectorAll('.r-pago'),function(x){x.textContent=p==='m'?'mensual':'anual'});
[].forEach.call(D.querySelectorAll('.r-anual'),function(x){x.hidden=p!=='a'});
D.getElementById('r-boton').setAttribute('data-umami-event-nivel',n);D.getElementById('r-boton').setAttribute('data-umami-event-pago',p==='m'?'mensual':'anual');
if(prueba){var pr=D.getElementById('r-prueba');if(pr)pr.hidden=false}
if(!X.pk){aviso('error');return}
function carga(us,ok,mal){if(window.Stripe)return ok();var u=us.shift();if(!u)return mal({message:'no carga Stripe.js'});var s=D.createElement('script');s.src=u;s.onload=ok;s.onerror=function(){carga(us,ok,mal)};D.head.appendChild(s)}
function fallo(e){try{console.error('Reserva FBE Esencial:',e)}catch(x){}var d=D.getElementById('r-prueba-d');if(prueba&&d){d.textContent='Detalle técnico: '+((e&&e.message)||e||'desconocido');d.hidden=false}aviso('error')}
function arranca(cs){try{var st=window.Stripe(X.pk,{locale:'es'}),osc=D.documentElement.getAttribute('data-theme')==='dark'||(!D.documentElement.getAttribute('data-theme')&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches),
ap={theme:osc?'night':'stripe',variables:{colorPrimary:osc?'#A49CFF':'#593EDE',borderRadius:'12px',fontFamily:'system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif'}},
o={clientSecret:cs,elementsOptions:{appearance:ap}};if(!st.initCheckoutElementsSdk&&!st.initCheckout)throw new Error('esta versión de Stripe.js no trae el formulario de Checkout');var c=st.initCheckoutElementsSdk?st.initCheckoutElementsSdk(o):st.initCheckout(o);
Promise.resolve(c).then(function(c){CO=c;var op={fields:{billingDetails:{name:'always'}},wallets:{link:'never'}},pe=c.createPaymentElement?c.createPaymentElement(op):c.createElement('payment',op);pe.mount('#r-pago-el');
var ya=function(){listo=true;D.getElementById('r-carga').hidden=true;ocupado(false)};if(pe.on){pe.on('ready',ya);pe.on('loaderror',function(ev){fallo((ev&&ev.error)||ev)})}else ya()})["catch"](fallo)}catch(e){fallo(e)}}
fetch(X.fn+'?sesion=1&n='+n+'&p='+p+(prueba?'&prueba=1':''),{credentials:'omit'}).then(function(r){return r.json()}).then(function(j){
if(!j||!j.ok)return aviso((j&&j.estado)||'error');carga(['https://js.stripe.com/dahlia/stripe.js','https://js.stripe.com/v3/'],function(){arranca(j.cs)},fallo)})["catch"](fallo);
function acciones(){if(CO.loadActions)return CO.loadActions().then(function(r){if(!r||r.type!=='success')throw (r&&r.error)||{};return r.actions});return Promise.resolve(CO)}
f.addEventListener('submit',function(ev){ev.preventDefault();err('');if(!CO||!listo)return;
var em=D.getElementById('r-correo'),c=em.value.trim();if(!c||!em.checkValidity()){err('Escribe un correo válido: ahí te llega la confirmación.');em.focus();return}
var ac=D.getElementById('r-acepto');if(!ac.checked){err('Para reservar tienes que aceptar las condiciones de contratación.');ac.focus();return}
ocupado(true);acciones().then(function(a){return Promise.resolve(a.updateEmail?a.updateEmail(c):null).then(function(r){if(r&&r.type==='error')throw r.error;return a.confirm()})})
.then(function(r){if(r&&r.type==='error')throw r.error})["catch"](function(e){ocupado(false);err((e&&e.message)||'No se ha podido completar la reserva. Revisa los datos de la tarjeta y vuelve a probar.')})});
})();</script>"""
open(f'{SAL}/esencial-reserva.html', 'w', encoding='utf-8').write(f'''{cabeza('esencial-reserva.html', 'Reservar plaza', 'Reserva tu plaza de FBE Esencial: hoy no pagas nada.', '<meta name="robots" content="noindex">')}
{_ES_CAB_R}
<header class="hero mini t-esencial" id="inicio">{ANILLOS}{AGUA}<div class="in"><div class="txt"><span class="miga"><a href="index.html">Inicio</a> / <a href="esencial.html">FBE Esencial</a> / Reservar plaza</span><h1>Reserva tu plaza.</h1><p class="sub">Hoy no pagas nada: dejas tu tarjeta y el primer cobro es el {_es_f(ESEN_INICIO)}, el día que empezamos todos.</p></div></div></header>
<main id="contenido">
<section class="hoja" id="reserva"><div class="in">
  <p class="res-prueba" id="r-prueba" hidden><b>Vista de prueba.</b> Sirve para ver el formulario: no termines la reserva.<span class="res-prueba-d" id="r-prueba-d" hidden></span></p>
  {_RES_AVISOS}
  <div class="res-grid">
  <aside class="res-resumen" id="r-resumen" aria-labelledby="r-tit"><p class="res-et">Tu reserva</p><h2 id="r-tit">FBE Esencial&nbsp;· <span class="r-nom">Entrenamiento</span></h2><p class="res-pago">Pago <span class="r-pago">mensual</span>, con el precio de fundador</p>
    <dl class="res-dl"><div><dt>Hoy</dt><dd>0 €</dd></div><div><dt>Primer cobro</dt><dd>{_RES_PRIMER}: <b class="r-imp">14,99 €</b></dd></div><div><dt>Después</dt><dd><span class="r-imp">14,99 €</span> cada <span class="r-cada">mes</span>, hasta que te des de baja</dd></div></dl>
    <ul class="res-li"><li>Mantienes el precio de fundador mientras sigas suscrito.</li><li>Puedes cancelar sin coste antes del primer cobro.</li><li>{ESEN_GAR}</li><li class="r-anual" hidden>{ESEN_ANUAL}</li></ul>
    <a class="res-cambia" href="esencial.html#precios">Cambiar el nivel o la forma de pago</a></aside>
  <form class="res-form" id="r-form" novalidate aria-busy="false">
    {_DE_CAMPO}<div class="res-campo"><label for="r-correo">Tu correo</label><input id="r-correo" name="correo" type="email" autocomplete="email" inputmode="email" required aria-describedby="r-correo-a"><p class="res-ayuda" id="r-correo-a">Ahí te llegan la confirmación de la reserva y tu código para entrar en la app.</p></div>
    <div class="res-campo"><p class="res-lab" id="r-pago-t">Tu tarjeta</p><div class="res-pago-el" id="r-pago-el" aria-labelledby="r-pago-t"></div><p class="res-carga" id="r-carga">Cargando el formulario de pago…</p></div>
    <label class="res-casilla"><input type="checkbox" id="r-acepto" name="acepto" required><span>He leído y acepto las <a href="condiciones.html" target="_blank" rel="noopener">condiciones de contratación</a>. Entiendo que hoy no pago nada, que el {_RES_PRIMER} se me cobrarán <b class="r-imp">14,99 €</b> y que la suscripción se renovará sola cada <span class="r-cada">mes</span> hasta que me dé de baja.<span class="r-anual" hidden> En el plan anual, si me doy de baja no se devuelven los meses que quedan.</span></span></label>
    <p class="res-error" id="r-error" role="alert" hidden></p>
    <button class="btn res-boton" type="submit" id="r-boton" disabled data-umami-event="Reservar FBE Esencial (pago)">Reservar con obligación de pago</button>
    <p class="res-bajo">Hoy no pagas nada. El {_RES_PRIMER} te cobraremos <b class="r-imp">14,99 €</b> y después <span class="r-imp">14,99 €</span> cada <span class="r-cada">mes</span> hasta que te des de baja. Puedes cancelar sin coste antes del primer cobro.</p>
    <p class="res-seg"><i>{ico("candado")}</i><span>El pago lo procesa Stripe: los datos de tu tarjeta van directos a Stripe y no pasan por esta web.</span></p>
    <p class="res-priv">Responsable: Pelayo Fernández Cidón. Uso tus datos para gestionar tu reserva y tu suscripción y para enviarte los correos del servicio. Más información y tus derechos en la <a href="privacidad.html">política de privacidad</a>.</p>
  </form>
  </div>
</div></section>
</main>
{PIE}
<script type="application/json" id="r-datos">{_RES_DATOS}</script>
<script src="fbe.js"></script>{_DE_JS}{_de_fn(RES_JS)}</body></html>''')

# ===== esencial-gracias.html: aquí vuelve Stripe tras reservar. noindex, fuera del sitemap, del buscador y de la caché. =====
# Correo de confirmación (8/12/2026): con las condiciones activas (CONDICIONES en esencial.mjs), Stripe vuelve con ?s=<id de la
# sesión>; la página pide a la función que mande el correo (ella comprueba la sesión en Stripe) y quita el id de la dirección.
_ES_CONF_JS = ("<script>(function(){var m=location.search.match(/[?&]s=(cs_(?:test|live)_[A-Za-z0-9]+)/);if(!m)return;"
               f"try{{fetch('{ESEN_FN}?confirmar='+m[1],{{mode:'no-cors',keepalive:true}})}}catch(e){{}}"
               "try{history.replaceState(null,'',location.pathname+location.hash)}catch(e){}})();</script>")
open(f'{SAL}/esencial-gracias.html', 'w', encoding='utf-8').write(f'''{cabeza('esencial-gracias.html', 'Plaza reservada', 'Tu plaza de FBE Esencial está reservada.', '<meta name="robots" content="noindex">')}
{_ES_CAB_R}
<header class="hero mini t-esencial" id="inicio">{ANILLOS}{ilus("web-esencial-gracias") or AGUA}<div class="in"><div class="txt"><span class="miga"><a href="index.html">Inicio</a> / <a href="esencial.html">FBE Esencial</a> / Plaza reservada</span>{SELLO}<h1>Plaza reservada.</h1><p class="sub">Gracias por apuntarte a FBE Esencial. Hoy no se te ha cobrado nada: el primer cobro es el {_es_f(ESEN_INICIO)}, el día que empezamos todos.</p></div></div></header>
<main id="contenido">
<section><div class="in"><div class="entrada sube"><h2>Cómo sigue</h2></div><div class="caja-s sube"><ol class="pasitos hecho1"><li>Has reservado tu plaza con tu tarjeta. Hoy no se ha cobrado nada.</li><li>En unos minutos te llegan dos correos: la confirmación, con las condiciones en PDF, y tu código para entrar en la app. Si no los ves, mira en el correo no deseado; si tampoco están, escríbeme a {_CCM}.</li><li>Con el código activas tu cuenta y rellenas el cuestionario: tu objetivo, tus días, tu material y unas preguntas de salud.</li><li>El {_es_f(ESEN_INICIO)} se cobra la primera cuota y empiezas la semana 1.</li></ol></div></div></section>
<section class="hoja"><div class="in">
  <div class="calc sube"><div><h3>¿Te has equivocado o quieres darte de baja?</h3><p>Desde tu suscripción, con el correo con el que reservaste, puedes darte de baja o cambiar la tarjeta. Si te das de baja antes del {_es_f(ESEN_INICIO, False)}, no se cobra nada. Para cambiar de nivel o de forma de pago, escríbeme a {_CCM}.</p></div><div><a class="btn claro" href="{ESEN_PORTAL}" rel="noopener">Ir a mi suscripción</a></div></div>
  <div class="es-garantia sube"><i>{ico("medalla")}</i><div><b>Garantía de 14 días</b><span>{ESEN_GAR}</span></div></div>
</div></section>
<section><div class="in"><div class="entrada sube"><h2>Mientras tanto</h2></div>
  <div class="tarj-g sube">{tarj_sigue("revision-medica.html", "herr-revision", "¿Necesito revisión médica antes de entrenar?")}{tarj_sigue("guia-primeras-semanas/", "web-guias", "La guía «Cómo empezar»")}{tarj_sigue("videos.html", "web-videos", "Mis vídeos")}</div>
</div></section>
</main>
{PIE}
<script src="fbe.js"></script>{_ES_CONF_JS}</body></html>''')
