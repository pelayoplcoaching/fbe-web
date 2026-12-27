import re, json, os, shutil
TARIFA = {'performance': 300, 'elite': 600, 'eliteplus': 1000}   # euros por trimestre, IVA incluido (tarifas del 01/09/2026 al 31/08/2027)
DESDE = min(TARIFA.values())
# Formacion y colegiacion (CV de enero de 2026 + diploma de la Universidad Europea del 14/10/2026 + carnet del ICOMEM; 23/11/2026)
COLEGIADO = '282875610'
COLEGIO = 'Ilustre Colegio Oficial de Médicos de Madrid'
FORMACION = ['Especialista en Medicina Interna', 'Experto universitario en entrenamiento de fuerza', 'Máster en nutrición clínica',
             'Experto universitario en nutrición clínica', 'Más de 15 años entrenando fuerza']
FORM_LI = ''.join(f'<li>{x}</li>' for x in FORMACION)
COLEG_T = f'Médico colegiado n.º {COLEGIADO} ({COLEGIO})'
# La rubrica de Pelayo (22/12/2026; puntos 66, 71 y 137 de las 150 mejoras): una marca dibujada que mando el, NO su firma legal.
# El trazo sale de ext/rubrica-pelayo.svg (hay otras dos guardadas: -pelayo-f-cidon y -pfc; se hicieron con ext/rubrica-traza.py).
# RUBRICA_DEF lleva el trazo y va una sola vez por pagina, en el pie (PIE); RUBRICA lo repite con <use> donde haga falta.
# Ojo: RUBRICA solo se ve en paginas que llevan PIE (lo vigila pruebas/piezas.mjs).
_rub = open('ext/rubrica-pelayo.svg', encoding='utf-8').read()
_rub_vb = re.search(r'viewBox="([^"]+)"', _rub).group(1); _rub_d = re.search(r' d="([^"]+)"', _rub).group(1)
RUBRICA_DEF = f'<svg class="rubrica" viewBox="{_rub_vb}" aria-hidden="true" focusable="false"><path id="rub" fill="currentColor" fill-rule="evenodd" d="{_rub_d}"/></svg>'
RUBRICA = f'<svg class="rubrica" viewBox="{_rub_vb}" aria-hidden="true" focusable="false"><use href="#rub"/></svg>'
src = open('landing5.py', encoding='utf-8').read()
src = src[:src.rindex("open('web-fbe-equipo.html'")]
exec(src)
SAL = os.environ.get('FBE_SAL', '..')
FORM = 'pedir-plaza.html'  # antes NoteForms (formulario-inicial-fbe-coaching-online-snl8tn); cambiado el 20/11/2026 tras probar el formulario propio
# Formulario propio «Pedir plaza» (pedir-plaza.html): lo recibe la funcion de Netlify del proyecto fbe-formularios y lo guarda en Notion.
PLAZA_ENVIO = 'https://fbe-formularios.netlify.app/.netlify/functions/plaza'
STRIPE = 'https://buy.stripe.com/9B6bJ0ccQ4exeMxcsKbV601'
CALC = 'https://calculadoradeproteina.fuerzabasadaenevidencia.com/'
PA = 'https://medicacionyejercicio.fuerzabasadaenevidencia.com/'  # Pauta Activa (otro repo: medicacion-y-ejercicio)
# App en el App Store (18/12/2026). Boton oficial de Apple para Espana («Consiguelo en el App Store»), bajado tal cual de
# toolbox.marketingtools.apple.com (ext/app-store-es.svg -> img/app-store-es.svg). Normas de Apple: no se retoca (ni color ni
# proporciones), no baja de 40 px de alto y lleva aire alrededor. Sale en FBE Esencial y en Programas.
# TIENDAS = False hasta el video del 3/1/2027: con False no sale en ninguna pagina. Se enciende con el visto bueno de Pelayo.
# Vista previa sin publicar: FBE_TIENDAS=1 bash fuente/generar.sh (y volver a generar sin ella antes de subir nada).
TIENDAS = os.environ.get('FBE_TIENDAS') == '1'
APP_IOS = 'https://apps.apple.com/es/app/fbe-equipo/id6845258120'  # ficha de FBE Equipo en el App Store de Espana
APP_IOS_ESEN = APP_IOS + '?ppid=bcab1c23-a15a-46e5-9be1-c09d493820bc'  # su pagina de producto «FBE Esencial» (aprobada el 17/12/2026)
def tienda_ap(url, desde):
    return (f'<a class="tienda-ap" href="{url}" target="_blank" rel="noopener" data-umami-event="App Store" data-umami-event-desde="{desde}">'
            '<img src="img/app-store-es.svg" width="120" height="40" alt="Consíguelo en el App Store" loading="lazy" decoding="async"></a>')
# Google Play (27/12/2026): aprobada y en produccion desde el 24/12/2026. Boton oficial en espanol («Descargar en Google Play»), el ultimo
# de Partner Marketing Hub (ext/google-play-es.svg -> img/google-play-es.svg). Normas de Google: no se retoca, 28 px de alto como poco,
# igual de alto o mas que los de otras tiendas, y un cuarto de su alto libre alrededor. En Android la app es solo para usarla: no vende nada.
APP_AND = 'https://play.google.com/store/apps/details?id=com.fuerzabasadaenevidencia.equipo&hl=es'
# TIENDAS_APP: los dos botones donde se habla de la app en general (Programas, La app por dentro y la duda de la portada). Va aparte de
# FBE Esencial para poder encenderlo antes. Encendido el 27/12/2026 con el OK de Pelayo ("Sube y anade si"); FBE Esencial espera al 3/1 (TIENDAS).
TIENDAS_APP = True
def tienda_gp(desde):
    return (f'<a class="tienda-ap tienda-gp" href="{APP_AND.replace("&", "&amp;")}" target="_blank" rel="noopener" data-umami-event="Google Play" data-umami-event-desde="{desde}">'
            '<img src="img/google-play-es.svg" width="135" height="40" alt="Descargar en Google Play" loading="lazy" decoding="async"></a>')
def tiendas(url, desde, si):
    return f'<div class="tiendas">{tienda_ap(url, desde)}{tienda_gp(desde)}</div>' if si else ''
# Correo publico aprobado por Pelayo el 20/11/2026 (buzon de IONOS). Se puede cambiar con la variable FBE_CORREO.
os.environ.setdefault('FBE_CORREO', 'pelayofbe@fuerzabasadaenevidencia.com')
def _ent(t): return ''.join('&#%d;' % ord(ch) if ch in '@.' else ch for ch in t)
PRIV = 'privacidad.html' if os.environ.get('FBE_CORREO') else 'https://fbe-politica_de_privacidad.mailerpage.io'
# Enlace legal del pie (11/12/2026, con el OK de Pelayo): antes iba a un PDF antiguo de MailerLite («Términos y condiciones de uso»:
# su Gmail, pago por transferencia y sin desistimiento). Sin enlace hasta publicar las condiciones; entonces, TERM = 'condiciones.html'.
TERM = 'condiciones.html'   # condiciones de contratación publicadas el 11/12/2026
TERM_PIE = f' · <a href="{TERM}" style="display:inline">Condiciones de contratación</a>' if TERM else ''
# Politica de privacidad de la app de atletas (la misma para FBE Equipo y FBE Esencial, con apartados propios de Esencial; 10/12/2026)
PRIV_APP = 'https://atletas.fuerzabasadaenevidencia.com/privacidad.html'
REDES = [('Instagram', 'https://www.instagram.com/fuerzabasadaenevidencia/'), ('YouTube', 'https://www.youtube.com/@FuerzaBasadaEnEvidencia'), ('X', 'https://x.com/PelayoPLcoach'), ('Threads', 'https://www.threads.com/@fuerzabasadaenevidencia')]
PAGS = [('quien-soy.html', 'Quién soy'), ('programas.html', 'Programas'), ('puesta-a-punto.html', 'Puesta a punto'), ('guias.html', 'Guías'), ('newsletter.html', 'Boletín'), ('herramientas.html', 'Herramientas'), ('dudas.html', 'Dudas')]
def nav_simple(act=''): return ''.join(f'<a href="{u}"{" class=\"aqui\" aria-current=\"page\"" if u == act else ""}>{t}</a>' for u, t in PAGS)
# Menu (21/11/2026, noche): Aprende y Herramientas como desplegables; antes media web solo se encontraba en el pie.
APRENDE = [('empieza-aqui.html', 'Empieza aquí', 'Tu ruta según tu caso'), ('guias.html', 'Guías', 'Para descargar y aplicar'), ('guias-gratis.html', 'Guías gratuitas', 'Una por vídeo, en PDF'),
           ('newsletter.html', 'Boletín', 'Un correo a la semana'), ('boletin.html', 'Archivo del boletín', 'Todos los envíos'),
           ('mitos.html', 'Mitos y evidencia', 'Qué dicen los estudios'), ('glosario.html', 'Glosario', 'Cada término en dos líneas'),
           ('recetas.html', 'Recetas con proteína', 'Diez del recetario de la app'),
           ('videos.html', 'Vídeos', 'El canal de YouTube'), ('profesionales.html', 'Para profesionales', 'Sanitarios y charlas')]
HERR_MENU = [('Evalúa tu forma física', [('silla-camara.html', 'La silla, con la cámara'), ('test-silla.html', 'Test de la silla'), ('test-sppb.html', 'Test SPPB'), ('prension.html', 'Fuerza de prensión'), ('equilibrio.html', 'Equilibrio a una pierna'), ('cintura-altura.html', 'Cintura y altura')]),
             ('Planifica tu entrenamiento', [('calculadora-1rm.html', 'Calculadora de 1RM'), ('volumen-semanal.html', 'Volumen semanal'), ('temporizador.html', 'Temporizador'), ('zonas-pulso.html', 'Zonas de pulso'), ('actividad-oms.html', '¿Llegas a la OMS?'), ('semana-activa.html', 'Mi semana activa'), ('hoja-nevera.html', 'Hoja para la nevera'), ('pasos.html', 'Pasos al día'), ('paron.html', '¿Cuánto pierdo si paro?')]),
             ('Come y suplementa', [('calorias.html', 'Calorías de mantenimiento'), (CALC, 'Calculadora de proteína'), ('cafeina.html', 'Cafeína y sueño'), ('suplementos.html', 'Suplementos con evidencia')]),
             ('Entrena seguro', [('revision-medica.html', '¿Necesito revisión médica?'), ('semaforo-dolor.html', 'Semáforo del dolor'), ('tension.html', 'Tensión en casa'), ('pauta-activa.html', 'Pauta Activa: medicación')])]
_FLECHA = '<svg class="nav-fl" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def _cur(u, act): return ' class="aqui" aria-current="page"' if u == act else ''
TEMAS_MENU = [('tema-envejecer.html', 'Envejecer con fuerza'), ('tema-medicacion.html', 'Medicación y enfermedad'), ('tema-dolor.html', 'Dolor y molestias'), ('tema-nutricion.html', 'Nutrición y suplementos'), ('tema-poco-tiempo.html', 'Poco tiempo')]  # páginas de tema (temas.py)
def _desp(i, t, cuerpo): return f'<div class="nav-g"><button type="button" class="nav-b" aria-expanded="false" aria-controls="nm-{i}">{t}{_FLECHA}</button><div class="nav-m nm-{i}" id="nm-{i}" hidden>{cuerpo}</div></div>'
def nav(act=''):
    ap = ''.join(f'<a class="nm-it" href="{u}"{_cur(u, act)}><b>{t}</b><small>{d}</small></a>' for u, t, d in APRENDE)
    he = ''.join(f'<div class="nm-col"><p class="nm-h">{g}</p>' + ''.join(f'<a href="{u}"{_cur(u, act)}{" rel=\"noopener\"" if u.startswith("http") else ""}>{t}</a>' for u, t in L) + '</div>' for g, L in HERR_MENU)
    he += f'<div class="nm-pie"><a class="nm-chq" href="chequeo.html"{_cur("chequeo.html", act)}>Chequeo de 10 minutos</a><a href="herramientas.html"{_cur("herramientas.html", act)}>Ver todas las herramientas</a><a href="mis-resultados.html">Mis resultados</a><a href="mi-panel.html"{_cur("mi-panel.html", act)}>Mi panel</a></div>'
    return (''.join(f'<a href="{u}"{_cur(u, act)}>{t}</a>' for u, t in PAGS[:3]) + _desp('aprende', 'Aprende', f'<div class="nm-rej">{ap}</div><div class="nm-temas"><p class="nm-h">Por tema</p>' + ''.join(f'<a href="{u}"{_cur(u, act)}>{t}</a>' for u, t in TEMAS_MENU) + f'</div><div class="nm-pie"><a href="aprende.html"{_cur("aprende.html", act)}>Todo lo de aprender</a><a href="novedades.html"{_cur("novedades.html", act)}>Novedades</a><a href="fuentes.html"{_cur("fuentes.html", act)}>Fuentes: de dónde sale cada número</a></div>')
            + _desp('herr', 'Herramientas', f'<div class="nm-cols">{he}</div>') + f'<a href="dudas.html"{_cur("dudas.html", act)}>Dudas</a>')
def nav_movil(act=''):
    g = lambda t, L: f'<p class="mm-h">{t}</p>' + ''.join(f'<a href="{u}"{_cur(u, act)}>{n}</a>' for u, n in L)
    return ('<a href="index.html">Inicio</a><a href="mi-panel.html">Mi panel</a>' + g('Asesoría', PAGS[:3]) + g('Aprende', [('aprende.html', 'Todo lo de aprender')] + [(u, t) for u, t, _ in APRENDE if u != 'profesionales.html'] + [('novedades.html', 'Novedades')])
            + g('Herramientas', [('herramientas.html', 'Todas las herramientas'), ('chequeo.html', 'Chequeo de 10 minutos'), ('pauta-activa.html', 'Pauta Activa'), ('calculadora-1rm.html', 'Calculadora de 1RM'), ('test-silla.html', 'Test de la silla'), ('zonas-pulso.html', 'Zonas de pulso'), ('temporizador.html', 'Temporizador'), ('semana-activa.html', 'Mi semana activa'), ('mis-resultados.html', 'Mis resultados')])
            + g('Por tema', TEMAS_MENU) + g('Ayuda', [('dudas.html', 'Dudas'), ('ayuda.html', 'Cómo usar la app'), ('profesionales.html', 'Para profesionales'), ('fuentes.html', 'Fuentes')]))
def cabecera(act=''):
    return f'''<a class="salto" href="#contenido">Saltar al contenido</a>
<div class="avance" aria-hidden="true"><i id="avance"></i></div>
<div class="cab"><div class="in">
  <a class="logo" href="index.html"><i>{LOBO}</i><span>Fuerza Basada en Evidencia</span></a>
  <nav aria-label="Páginas" id="nav">{nav(act)}</nav>
  <button class="tema" id="tema" type="button" aria-label="Cambiar entre tema claro y oscuro"><span class="sol">{ico("sol")}</span><span class="luna">{ico("luna")}</span></button>
  <a class="btn peq claro" href="{FORM}">Pedir plaza</a>
  <details class="menu"><summary aria-label="Abrir el menú"><span></span></summary><div class="mm">{nav_movil(act)}<a class="app" href="{APP}">Ya soy atleta: entrar</a></div></details>
</div></div>'''
ESCRIBE = ('mailto:' + _ent(os.environ['FBE_CORREO'])) if os.environ.get('FBE_CORREO') else FORM
PIE = f'''<footer><div class="in">
  <div><div class="marca"><i>{LOBO}</i>Fuerza Basada en Evidencia</div><p>Asesoría online de fuerza y nutrición, por Pelayo Fernández Cidón, médico colegiado n.º {COLEGIADO} en Madrid. La asesoría no sustituye a tu médico ni a un tratamiento.</p>{RUBRICA_DEF}<div class="redes">{''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in REDES)}</div></div>
  <div><b>El sitio</b><a href="index.html">Inicio</a><a href="empieza-aqui.html">Empieza aquí</a><a href="aprende.html">Aprende</a>{''.join(f'<a href="{u}">{t}</a>' for u, t in PAGS[:3])}<a href="profesionales.html">Profesionales sanitarios</a><a href="medios.html">En los medios</a><a href="evidencia.html">Cómo trabajo la evidencia</a></div>
  <div><b>Recursos</b><a href="guias.html">Guías</a><a href="guias-gratis.html">Guías gratuitas</a><a href="newsletter.html">Boletín</a><a href="herramientas.html">Herramientas</a><a href="videos.html">Vídeos</a><a href="mitos.html">Mitos y evidencia</a><a href="fuentes.html">Fuentes</a><a href="glosario.html">Glosario</a><a href="recetas.html">Recetas</a><a href="mis-resultados.html">Mis resultados</a><a href="mi-panel.html">Mi panel</a><a href="novedades.html">Novedades</a><a href="ayuda.html">Cómo usar la app</a><a href="dudas.html">Dudas</a></div>
  <div><b>¿Ya eres atleta?</b><a href="{APP}">Entrar en la app</a><a href="{FORM}">Pedir plaza</a><a href="{ESCRIBE}">Escribirme</a></div>
  <div class="legal"><span>© 2026 Fuerza Basada en Evidencia, por Pelayo Fernández Cidón</span><span><a href="{PRIV}" style="display:inline">Privacidad</a>{TERM_PIE}</span></div>
</div></footer>'''
def cierre(t='¿Hablamos?', s='Cuéntame tu caso en el formulario. Te respondo yo.'): return f'<section class="cierre">{ANILLOS}<div class="marca-agua">{LOBO}</div><div class="in sube"><h2>{t}</h2><p>{s}</p><a class="btn claro" href="{FORM}">Pedir plaza</a></div></section>'
FIJO = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="programas.html">Programas</a><a class="btn claro" href="{FORM}">Pedir plaza</a></div>'

# ---------- inicio ----------
h = html.replace('#contacto-pendiente', FORM)
def cam(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b)
i0 = h.index('<a class="salto"'); i1 = h.index('<header class="hero"')
h = h[:i0] + cabecera().replace('href="#contenido"', 'href="#semana"') + '\n\n' + h[i1:]
i0 = h.index('<footer>'); i1 = h.index('</footer>') + 9
h = h[:i0] + PIE + h[i1:]
cam('Sin compromiso: primero hablamos y vemos si encaja.', 'Trabajo con un grupo pequeño: si no hay plaza, entras en la lista de espera. Sin compromiso.')
i0 = h.index('<ol>\n    <li class="sube"><h3>Me escribes</h3>'); i1 = h.index('</ol>', i0) + 5
h = h[:i0] + '''<ol class="cuatro">
    <li class="sube"><h3>Rellenas el formulario</h3><p>Qué buscas, cómo entrenas ahora y de cuánto tiempo dispones.</p></li>
    <li class="sube"><h3>Videollamada gratuita</h3><p>Veinte minutos para ver tu punto de partida, tu historial y si te puedo ayudar.</p></li>
    <li class="sube"><h3>Tu plan, a medida</h3><p>Entrenamiento y nutrición pensados para tu horario, tu material y tu salud.</p></li>
    <li class="sube"><h3>Empiezas, y yo sigo ahí</h3><p>Activas la app y ya tienes tu primera semana. Seguimiento, respuesta y ajustes.</p></li>
  </ol>''' + h[i1:]
cam('<section class="pasos" id="como">', '''<section class="sin-arriba"><div class="in"><div class="entrada sube"><h2>Historias reales de profesionales con poco tiempo y muchos turnos</h2></div><div class="testi"><figure class="voz sube" style="margin:0"><blockquote>Todo está explicado con claridad. Sabes qué hacer y por qué hacerlo, eso motiva.</blockquote><figcaption class="quien"><span class="cara">JF<img loading="lazy" src="https://storage.mlcdn.com/account_image/1626427/3je0AlzZzJLdHR2hPlfUXueSQEJEHFpvY5eFyeAt.png" alt="" onerror="this.remove()"></span><span><b>Javier Fernández</b><span>Doctor en Química Inorgánica. Profesor en la Universidad de Oviedo.</span></span></figcaption></figure><figure class="voz sube" style="margin:0"><blockquote>Mi composición corporal ha mejorado y me siento más fuerte en el día a día.</blockquote><figcaption class="quien"><span class="cara">CO<img loading="lazy" src="https://storage.mlcdn.com/account_image/1626427/ajzi9PZ5DTcNkLwOoU3EKzZOxN2VHYzvYVbqc9ec.png" alt="" onerror="this.remove()"></span><span><b>Carlos Oñoro</b><span>Facultativo especialista adjunto en Medicina Interna, Hospital Universitario La Paz.</span></span></figcaption></figure><figure class="voz sube" style="margin:0"><blockquote>Llevaba años en el gimnasio sin rumbo. Por fin tengo una estructura que se adapta a mí.</blockquote><figcaption class="quien"><span class="cara">AD<img loading="lazy" src="https://storage.mlcdn.com/account_image/1626427/LuzGk6tGMePRMD6ztBbq2imqMxj9EZ7Fbl0TiHKN.jpg" alt="" onerror="this.remove()"></span><span><b>Adrián De Vera</b><span>Gestor de la Administración Civil del Estado. Periodista.</span></span></figcaption></figure><figure class="voz sube" style="margin:0"><blockquote>Por fin un enfoque realista para los que trabajamos a turnos.</blockquote><figcaption class="quien"><span class="cara">GB<img loading="lazy" src="https://storage.mlcdn.com/account_image/1626427/wSMCiT5opec4pxkPz5J4STaO49qJP0MM5l9BUprp.jpg" alt="" onerror="this.remove()"></span><span><b>Guillermo Bazarra</b><span>Residente de Neurocirugía, Hospital Universitario La Princesa.</span></span></figcaption></figure></div></div></section>

''' + '<section class="pasos" id="como">')
cam('De escribirme a tu primera sesión, tres pasos.', 'De escribirme a tu primera sesión, cuatro pasos.')
viejo = 'Sí. Hay atletas que solo llevan entrenamiento, otros solo nutrición y otros las dos cosas. La app enseña únicamente lo que tengas contratado.'
assert h.count(viejo) == 2
h = h.replace(viejo, 'El entrenamiento se puede contratar solo. La nutrición por separado es poco habitual: casi siempre va junto al entrenamiento, que es donde más rinde. Puedes consultarlo e individualizamos según tu caso.')
cam('Llevo más de quince años entrenando fuerza y desde 2020 dirijo FBE, Fuerza Basada en Evidencia.</p>', 'Tengo un experto universitario en entrenamiento de fuerza y, en nutrición clínica, un máster y un experto universitario. Llevo más de quince años entrenando y desde 2020 dirijo FBE, Fuerza Basada en Evidencia.</p>\n      <p><a href="quien-soy.html">Mi historia, entera</a></p>')
cam('<li><b>Te escribo yo</b>Con lo que te propondría y lo que cuesta.</li>', '<li><b>Hacemos una videollamada</b>Veinte minutos, gratis, para ver tu caso.</li>')
cam('<small>Orientativo, para adultos sanos que entrenan fuerza. Si tienes enfermedad renal u otra patología, consulta antes con tu médico.</small></div>', f'<small>Orientativo y para riñones sanos. Con enfermedad renal, diabetes de años o dudas, consúltalo antes con tu médico, con una analítica. <a href="{CALC}">Abre la calculadora completa</a>, con edad y reparto por comidas.</small></div>')
cam('<p>Mueve el peso y mira el rango que se usa como referencia al entrenar fuerza: de 1,6 a 2,2 g por kilo y día.</p>', '<p>Elige tu fase, mueve el peso y mira tu rango diario.</p>')
cam('<div><label for="peso">', '<div><div class="fases" role="group" aria-label="Fase"><button type="button" data-a="1.4" data-b="1.6" aria-pressed="false">Mantenimiento</button><button type="button" data-a="1.6" data-b="2.2" aria-pressed="true">Volumen</button><button type="button" data-a="1.8" data-b="2.4" aria-pressed="false">Definición</button></div><label for="peso">')
h += '''<script>(function(){var D=document,p=D.getElementById('peso'),A=1.6,B=2.2;if(!p)return;function r(v){return Math.round(v/5)*5}function pinta(){var k=+p.value,a=r(k*A),b=r(k*B);D.getElementById('peso-o').textContent=k+' kg';D.getElementById('prot').textContent=a+'–'+b+' g';D.getElementById('toma').textContent=r(a/4)+'–'+r(b/4)+' g'}
[].forEach.call(D.querySelectorAll('.fases button'),function(b){b.addEventListener('click',function(){[].forEach.call(D.querySelectorAll('.fases button'),function(x){x.setAttribute('aria-pressed',x===b)});A=+b.dataset.a;B=+b.dataset.b;pinta()})});p.addEventListener('input',pinta);pinta()})();</script>'''
cam('<div class="retrato" aria-hidden="true">PF</div>', '<div class="retrato">PF<img loading="lazy" src="' + ('img/foto-pelayo.webp' if os.path.exists('web-img/foto-pelayo.webp') else 'https://storage.mlcdn.com/account_image/1626427/9IMbm5EtFHhfSdYJ65FBb9koyf2wl2C5kufOmYtZ.png') + '" alt="Pelayo Fernández Cidón" onerror="this.remove()"></div>')
# Bloque W7 de imagenes en la portada (solo si estan todas las del grupo): «Basada en evidencia» y «Qué puedes esperar»
def _img_w(n, clase, alt=''):
    import shutil
    from PIL import Image as _I
    f = f'web-img/{n}.webp'; os.makedirs(f'{SAL}/img', exist_ok=True); shutil.copy(f, f'{SAL}/img/{n}.webp'); _w, _h = _I.open(f).size
    return f'<img class="{clase}" src="img/{n}.webp" alt="{alt}" width="{_w}" height="{_h}" loading="lazy" decoding="async">'
_EV = ['ev-volumen', 'ev-fallo', 'ev-proteina']
if all(os.path.exists(f'web-img/{n}.webp') for n in _EV):
    for k, n in enumerate(_EV):
        cam(f'<article class="idea sube"><span class="n">0{k + 1}</span>', f'<article class="idea sube con-img"><div class="ev-img">{_img_w(n, "ev-ilus")}</div><span class="n">0{k + 1}</span>')
_ES = [('esperar-semana1', 'la técnica por delante.</p></li>'), ('esperar-mes1', 'los check-ins con datos para ajustar.</p></li>'), ('esperar-mes3', 'y decidimos juntos el siguiente.</p></li>')]
if all(os.path.exists(f'web-img/{n}.webp') for n, _ in _ES):
    for n, fin in _ES:
        cam(fin, fin.replace('</p></li>', '</p>' + _img_w(n, 'espera-img') + '</li>'))
# Bloque W14 (24/11/2026): imagen de cada receta del carrusel «Del recetario, a tu día» (solo si están las diez)
_RC = json.load(open('ext/recetas.json', encoding='utf-8'))
if all(os.path.exists(f"web-img/receta-{r['libro']['codigo'].replace('.', '-')}.webp") for r in _RC):
    for r in _RC:
        cam(f'<article class="rc" data-p="{r["proteina_g"]}" data-k="{r["kcal"]}"><small>', f'<article class="rc con-img" data-p="{r["proteina_g"]}" data-k="{r["kcal"]}">' + _img_w(f"receta-{r['libro']['codigo'].replace('.', '-')}", 'rc-img', r['nombre']) + '<small>')
cam('<title>Web FBE Equipo</title>', '<title>Sitio FBE</title>')
h += '<script>' + open('luz.js', encoding='utf-8').read() + '\n' + open('app.js', encoding='utf-8').read() + '</script>'
cam('</style>\n<script>document.documentElement', open('sitio.css', encoding='utf-8').read() + open('futuro.css', encoding='utf-8').read() + open('app.css', encoding='utf-8').read() + open('bella.css', encoding='utf-8').read() + open('dic.css', encoding='utf-8').read() + open('equi.css', encoding='utf-8').read() + '</style>\n<script>document.documentElement')
open('sitio-inicio.html', 'w', encoding='utf-8').write(h)
CSS = css + open('sitio.css', encoding='utf-8').read() + open('futuro.css', encoding='utf-8').read() + open('app.css', encoding='utf-8').read() + open('bella.css', encoding='utf-8').read() + open('dic.css', encoding='utf-8').read() + open('equi.css', encoding='utf-8').read()
os.makedirs(SAL, exist_ok=True)
open(f'{SAL}/fbe.css', 'w', encoding='utf-8').write(CSS); open(f'{SAL}/fbe.js', 'w', encoding='utf-8').write(open('mini.js', encoding='utf-8').read() + '\n' + open('luz.js', encoding='utf-8').read() + '\n' + open('app.js', encoding='utf-8').read())
open(f'{SAL}/index.html', 'w', encoding='utf-8').write('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' + h.replace('<title>Sitio FBE</title>', '<title>FBE · Tu plan, tu comida, tu coach</title>').replace('<style>', '</head><body style="margin:0"><style>', 1) + '</body></html>')

