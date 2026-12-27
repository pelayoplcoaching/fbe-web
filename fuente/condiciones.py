# ===== condiciones.html: condiciones de contratacion (8/12/2026) =====
# Texto de la revision «Condiciones de contratación FBE · revisión y texto propuesto» (doc de Claude del 8/12/2026, parte B),
# con las cinco decisiones urgentes de FBE Esencial que Pelayo eligio ese dia (las recomendadas: C8 A, C9 A, C10 B+C, C11 A, C13 A)
# y los datos que ya estaban en la web (tarifas, modalidades de Esencial, enlaces).
# COND_BORRADOR = True: pagina lista pero OCULTA hasta que su gestor de el visto bueno: noindex, sin enlazar desde ninguna pagina,
# fuera del sitemap, del buscador y de la cache sin conexion, con aviso de borrador y lo pendiente marcado en amarillo.
# Al publicarla (solo con su OK): resolver todos los pendientes (el generador se para si queda alguno), COND_BORRADOR = False,
# fecha de la version en COND_VERSION, y despues: enlace en el pie, en Stripe (con su OK) y junto a cada boton de pago,
# y la casilla de la reserva de FBE Esencial (CONDICIONES en fuente/formularios/funciones/esencial.mjs).
# No inventar datos: lo que falta va como pendiente.
COND_BORRADOR = False   # publicadas el 11/12/2026 con el OK de Pelayo (seguro aceptado, plan anual confirmado por un profesional, sin pendientes)
COND_VERSION = 'Versión del 27 de diciembre de 2026'
# 27/12/2026 (OK de Pelayo, 11:14): «Donde funciona» nombra tambien la app de Google Play (en produccion desde el 24/12). Solo cambia esa frase.
# 18/12/2026 (OK de Pelayo a sacar una version nueva): «Donde funciona» ya no dice «sin instalar nada de ninguna tienda» (la app
# FBE Equipo esta en el App Store y quien reserva en la web entra en ella con su cuenta) y punto nuevo «Si te suscribes desde la app
# de iPhone» con lo que decidio el 15/12/2026: desde el 3/1, precio normal, cobra Apple, sin la garantia de 14 dias. Nadie habia
# reservado todavia (Stripe, 18/12), asi que no hubo que avisar a nadie con 30 dias.
# 10/12/2026: cambios de la tercera revisión (la que Pelayo pegó en la conversación ese día): qué incluye y qué no cada modalidad
# dentro del texto (art. 98.7: el PDF del correo es la prueba de lo contratado), dispositivos y cuestionario de salud como
# pendientes, plazo de desistimiento con la fórmula del modelo oficial, «cualquier otro medio», baja de la suscripción con la
# garantía, aviso por correo si falla un cobro, primer párrafo según los servicios incluidos y la baja del anual «a confirmar».
# Cuestionario de salud decidido por Pelayo ese mismo día: si no puede empezar porque el médico no da el visto bueno, se devuelve
# lo pagado y se da de baja, aunque hayan pasado los 14 días de la garantía.
COND_FECHA = '2026-12-27'   # fecha de la version publicada, 'AAAA-MM-DD' (C14: condiciones-pdf.mjs guarda condiciones-<fecha>.pdf y no la borra nunca)
COND_TEL = '623 762 105'   # C1: linea de Pepephone en eSIM en su movil (la contrato Pelayo el 9/12/2026; solo para FBE)
COND_HORARIO = 'de lunes a viernes, de 17:00 a 19:00, hora de Madrid'   # el que dio Pelayo el 9/12/2026
_C_TEL = f'<a href="tel:+34{COND_TEL.replace(" ", "")}">{COND_TEL}</a> ({COND_HORARIO})' if COND_TEL else None
# Servicios que entran en la version publicada. Revision del 8/12 (respuesta a la nota del borrador): la primera version
# puede salir solo con la parte comun y FBE Esencial; programas, Puesta a punto, guias y Revision entran cuando Pelayo
# decida sus puntos (C2-C7, C12, C15, C17). En el borrador salen plegados al final, con sus pendientes aparte.
# 11/12/2026: Pelayo marco esas decisiones en el doc «Condiciones: las decisiones que faltan»: C2, C3, C4, C7, C12 y C15, las
# recomendadas; C6 de programas, por semanas completas (escrito como semanas ya hechas: la semana en curso no se cobra, para que
# sea proporcional); C17, desde la videollamada (como ya dice la web); C5, valorar la devolucion caso a caso segun el motivo;
# C6 de la Puesta a punto, se paga todo al reservar y el gestiona la devolucion si desiste.
# Revision del 11/12 (la que Pelayo paso como «el gestor»): C5 con un minimo objetivo (semanas hechas a la tarifa trimestral,
# el resto se devuelve; segun el motivo, mas); C6 de la Puesta a punto por fases con porcentajes (pendiente de Pelayo); plazo de
# desistimiento de programas y Puesta a punto con la formula del modelo oficial; C15 choca con los 5 anos de la ley de
# autonomia del paciente de la privacidad y de Tally (lo decide el profesional).
# 11/12/2026: Pelayo dice que un profesional confirmo el plan anual (fuera el «A confirmar») y fijo las fases de la Puesta a punto:
# lectura de analitica e historial 50 %, videollamada 40 %, plan (con la ronda de dudas) 10 %.
COND_SERV = ['esencial']
_C_NOM = {'programas': 'programas Performance, Elite y Elite Plus', 'puesta': 'Puesta a punto', 'guias': 'guías en PDF', 'esencial': 'FBE Esencial', 'revision': 'Revisión de evidencia'}
def _hay(*ss): return any(x in COND_SERV for x in ss)
def _lista(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' y ' + xs[-1]
_C_QUE = 'los servicios de pago de fuerzabasadaenevidencia.com' if len(COND_SERV) == 5 else _lista(_C_NOM[x] for x in COND_SERV)
def _c_min(x): return x[0].lower() + x[1:]
def _c_items(xs): xs = [_c_min(x) for x in xs]; return xs[0] if len(xs) == 1 else '; '.join(xs[:-1]) + '; y ' + xs[-1]

_cond_p, _cond_p_mas = [], []   # pendientes de lo que se publica / de los servicios que aun no entran
_cond_dest = _cond_p
def _pend(cod, txt, tipo='Pendiente'):
    i = f'pend-{len(_cond_p) + len(_cond_p_mas) + 1}'; _cond_dest.append((cod, i, tipo))
    return f'<span class="pend" id="{i}"><b>{tipo} · {cod}</b> {txt}</span>'
def _conf(cod, txt): return _pend(cod, txt, 'A confirmar')

_C_PORTAL = f'<a href="{ESEN_PORTAL}" rel="noopener">portal de clientes</a>'
_C_ESEN = 'esencial.html'
_C_PRIMER = _es_f(ESEN_INICIO)                           # lunes 11 de enero
_C_PRIMER_A = f'{_C_PRIMER} de {ESEN_INICIO.year}'
def _c_tabla(cab, filas, nombre):
    return (f'<div class="cond-tm" tabindex="0" role="region" aria-label="{nombre}"><table class="cond-t"><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in cab) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if j == 0 else f'<td>{c}</td>') for j, c in enumerate(f)) + '</tr>' for f in filas) + '</tbody></table></div>')
def _c_dl(filas): return '<dl class="cond-dl">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in filas) + '</dl>'
_C_DATOS = _c_dl([
    ('Titular', 'Pelayo Fernández Cidón, médico especialista en Medicina Interna'),
    ('NIF', '71777712W'),
    ('Domicilio', 'Fernández de los Ríos 63, 28015 Madrid'),
    ('Correo', CM),
    ('Teléfono', _C_TEL or _pend('C1', 'Número de teléfono virtual que desvía a tu móvil, sin tarificación adicional, con horario de atención.')),
    ('Colegio profesional', f'{COLEGIO}, colegiado n.º {COLEGIADO}'),
    # Título de Medicina: de la foto del título que mandó Pelayo el 8/12/2026 (Universidad de Oviedo, 21/7/2016). Solo título, universidad,
    # año y país: nunca la fecha ni el lugar de nacimiento ni los números de registro que salen en el título. Especialista en
    # Medicina Interna: título expedido en España en 2022 (lo dijo Pelayo el 8/12/2026).
    ('Títulos y Estado donde se expidieron', 'Graduado en Medicina por la Universidad de Oviedo (2016) y especialista en Medicina Interna (2022); los dos títulos, expedidos en España.'),
    # Normas: el Código de Deontología Médica de 2022 en la web del Consejo General (cgcom.es) y los Estatutos del Colegio, en el BOCM
    # núm. 39 de 15/2/2024 (Resolución de 1/2/2024, texto íntegro; lo pasó Pelayo el 8/12/2026 y se comprobó que el enlace abre).
    ('Normas profesionales', '<a href="https://www.cgcom.es/sites/main/files/files/2022-03/codigo_deontologia_medica.pdf" rel="noopener">Código de Deontología Médica (2022)</a> del Consejo General de Colegios Oficiales de Médicos y <a href="https://www.bocm.es/boletin/CM_Orden_BOCM/2024/02/15/BOCM-20240215-36.PDF" rel="noopener">Estatutos del Ilustre Colegio Oficial de Médicos de Madrid</a> (BOCM núm. 39, de 15 de febrero de 2024).'),
    # Seguro (11/12/2026): solicitud de adhesión a la póliza colectiva de RC profesional sanitaria de Uniteco con W.R. Berkley Europe AG,
    # Sucursal en España, que pasó Pelayo, con efecto el 1/1/2027. Solo aseguradora, tipo y fecha: nunca el número de póliza ni los
    # datos personales del documento. Ámbito: Pelayo confirmó el 11/12/2026 que cubre lo online y a clientes de dentro y fuera de la UE.
    ('Seguro de responsabilidad civil', 'Seguro de responsabilidad civil profesional sanitaria con W.R. Berkley Europe AG, Sucursal en España, contratado a través de Uniteco Profesional Correduría de Seguros, en vigor desde el 1 de enero de 2027. Cubre la actividad online y a clientes de otros países, dentro y fuera de la Unión Europea.'
     + (' ' + _pend('Dato', 'confirmar que cubre también la Puesta a punto.') if _hay('puesta') else '')),
])
_C_PROG = _c_tabla(('Programa', 'Trimestral', 'Semestral (10 % menos)', 'Anual (20 % menos)'),
                   [(p[2], *[_eur(_tf_precio(p[0], per)[0]) for per in TF_PER]) for p in P], 'Precios de los programas')
_C_ESEN_T = _c_tabla(('Tarifa', 'Mensual', 'Anual'),
                     [(f'Fundador, {n[1]}', _es_eur(n[3]), _es_eur(n[4])) for n in ESEN_NIV] + [(f'Normal, {n[1]}', _es_eur(n[5]), _es_eur(n[6])) for n in ESEN_NIV], 'Precios de FBE Esencial')

_C_PAGO_ST = [x for x in ('puesta', 'esencial') if _hay(x)]
_C_PAGO_ML = [x for x in ('guias', 'revision') if _hay(x)]
_C_PASO3 = ('Confirmas el pedido en ' + ' o en '.join(([f'la página de pago de Stripe ({_lista(_C_NOM[x] for x in _C_PAGO_ST)})'] if _C_PAGO_ST else [])
            + ([f'la de MailerLite, que también usa Stripe ({_lista(_C_NOM[x] for x in _C_PAGO_ML)})'] if _C_PAGO_ML else [])) + '.'
            + (' En los programas pagas de una vez, por adelantado, el periodo que elijas.' if _hay('programas') else ''))
_C_GAR = [t for k, t in (('guias', 'las guías'), ('esencial', 'la app de FBE Esencial'), ('revision', 'la Revisión de evidencia')) if _hay(k)]
_C_SUS = [t for k, t in (('esencial', 'FBE Esencial'), ('revision', 'la Revisión de evidencia')) if _hay(k)]
_C_PROV = (['Stripe gestiona los pagos', 'Resend envía los correos de confirmación'] + (['MailerLite envía los correos de las guías y de la Revisión de evidencia'] if _hay('guias', 'revision') else [])
           + (['Supabase guarda los datos de la app en servidores de Fráncfort (Unión Europea)'] if _hay('esencial') else []))
# Política de privacidad de la app: PRIV_APP (sitio-cab.py)
_C_PRIV_APP = f' y, para lo que guardas en la app, en la <a href="{PRIV_APP}" rel="noopener">política de privacidad de la app</a>' if _hay('esencial') else ''
_COND_TXT = f"""<section class="cond"><div class="in"><div class="prosa">
<p class="act"><small>{COND_VERSION}</small></p>
<p>Estas condiciones explican cómo contratas {_C_QUE}, qué pagas, qué recibes y qué derechos tienes. Se aplican junto con la descripción de cada servicio en su página. Nada de lo que aquí se dice limita los derechos que te da la ley como consumidor.</p>
<h2>Quién presta el servicio</h2>
{_C_DATOS}
<h2>A quién se aplican</h2>
<ul class="marcas"><li>{"A los cinco servicios de pago: " + _lista(_C_NOM[x] for x in ('programas', 'puesta', 'guias', 'esencial', 'revision')) + "." if len(COND_SERV) == 5 else "Por ahora, a " + _lista(_C_NOM[x] for x in COND_SERV) + ". Cuando se apliquen también a otros servicios de pago, lo dirá este apartado."} Las guías gratuitas, el boletín y las herramientas no se rigen por estas condiciones.</li>
<li>{"Los servicios de pago son" if len(COND_SERV) > 1 else "FBE Esencial es"} solo para mayores de 18 años que residan en España o en la Unión Europea.</li>
<li>El contrato se celebra en español.</li></ul>
<h2>Cómo se contrata</h2>
<ol><li>Eliges el servicio y lees su página: qué incluye, precio total, duración y, si la hay, renovación.</li>
<li>Marcas la casilla de aceptación de estas condiciones{" y, cuando corresponda, la de inicio inmediato o descarga" if _hay("programas", "puesta", "guias") else ""}.</li>
<li>{_C_PASO3}</li>
<li>Antes de pagar puedes revisar y corregir tus datos en la propia página de pago. Si ves un error después, escríbenos y lo corregimos.</li>
<li>En las 24 horas siguientes recibes un correo de confirmación con el resumen de tu compra y estas condiciones en PDF.</li></ol>
<p>Se aplica la versión de estas condiciones vigente el día en que contratas. Guardamos una copia fechada de cada versión. Te enviamos estas condiciones en PDF con el correo de confirmación y, si nos la pides, te mandamos una copia de la versión que aceptaste.</p>
<h2>Precios e impuestos</h2>
<p>Los precios están en euros e incluyen el IVA.{" " + _conf("C15", "IVA de la Puesta a punto: incluido, porque no es asistencia sanitaria (decisión de Pelayo del 11/12/2026; lo confirma su gestor).") if _hay("puesta") else ""} Ves el precio total antes de pagar y no hay gastos añadidos. Los precios de cada servicio están en su apartado. Un cambio de precio nunca afecta a lo que ya has pagado.</p>
<h2>Pago</h2>
<p>Los pagos los procesa Stripe{", también los que haces desde páginas de MailerLite" if _C_PAGO_ML else ""}. En las suscripciones, el cobro se hace en la tarjeta que dejas al contratar, al empezar cada periodo. Recibes el justificante de cada cobro por correo.</p>
<h2>Derecho de desistimiento</h2>
<p>Tienes derecho a desistir en un plazo de 14 días naturales sin dar explicaciones{", salvo en los casos que se indican en cada servicio" if _hay("programas", "puesta", "guias") else ""}. El plazo vence a los 14 días naturales del día en que {"reservas o te suscribes" if COND_SERV == ["esencial"] else "contratas (en FBE Esencial, del día en que reservas o te suscribes)" if _hay("esencial") else "contratas"}.</p>
<ul class="marcas"><li><strong>Cómo hacerlo.</strong> Escribe a {CM} diciendo que desistes, con o sin el formulario modelo del final, o avísanos por cualquier otro medio que deje clara tu decisión. Basta con que lo envíes antes de que acabe el plazo. Te confirmaremos la recepción por correo.</li>
<li><strong>Devolución.</strong> Te devolvemos todo lo pagado en un máximo de 14 días naturales desde que recibimos tu decisión, por el mismo medio de pago y sin coste para ti.</li>
{"<li><strong>Si pediste empezar antes.</strong> Si nos pediste expresamente que el servicio empezara dentro de esos 14 días y luego desistes, pagas solo la parte ya prestada hasta ese momento.</li>" if _hay("programas", "puesta") else ""}
{"<li><strong>Cuándo no hay desistimiento.</strong> No lo hay en el contenido digital que descargas tras pedirlo y aceptar que pierdes este derecho, ni en un servicio que ya se ha completado a petición tuya. Cada servicio indica si le afecta.</li>" if _hay("puesta", "guias") else ""}</ul>
<h2>Garantías</h2>
<p>{_lista(_C_GAR)[0].upper() + _lista(_C_GAR)[1:]} {"deben" if len(_C_GAR) > 1 else "debe"} coincidir con lo que describe su página y funcionar bien. Si no es así, tienes derecho a que lo corrijamos y, si no es posible, a una rebaja del precio o a la devolución. {"Respondemos de los fallos de una guía durante dos años desde que la recibes" + (", y de los de " if _hay("esencial", "revision") else ".") if _hay("guias") else "Respondemos de los fallos de "}{_lista(t for k, t in (("esencial", "la app"), ("revision", "la Revisión")) if _hay(k)) + " durante todo el tiempo que estés suscrito." if _hay("esencial", "revision") else ""}</p>
{"<p>La garantía de 14 días de FBE Esencial es un compromiso adicional y no sustituye a estos derechos.</p>" if _hay("esencial") else ""}
<h2>Duración, renovaciones y bajas</h2>
<ul class="marcas"><li>{_lista(_C_SUS)} se {"renuevan solas" if len(_C_SUS) > 1 else "renueva sola"} por el mismo periodo hasta que te des de baja.</li>
<li>Te avisamos por correo al menos 15 días antes de cada renovación, mensual o anual, con la fecha, el importe y cómo darte de baja.</li>
<li>Puedes darte de baja cuando quieras, de la misma forma en que contrataste y sin coste. La baja de FBE Esencial se hace desde el {_C_PORTAL} de Stripe y vale hasta el final del periodo pagado.{" La de la Revisión de evidencia, desde el portal de clientes de Stripe o desde el enlace que va en cada número, y vale hasta el final del mes pagado." if _hay("revision") else ""}</li>
{"<li>Los programas no se renuevan solos: antes de que acabe el periodo te ofrezco renovar y solo pagas si aceptas.</li>" if _hay("programas") else ""}</ul>
<h2>Alcance del servicio y responsabilidad</h2>
<ul class="marcas"><li>Presto estos servicios como médico especialista en Medicina Interna colegiado en Madrid, sujeto al Código de Deontología Médica.{" La Puesta a punto es asesoramiento de entrenamiento y nutrición: no es un diagnóstico ni un tratamiento médico. " + _conf("C15", "que no es asistencia sanitaria (decisión de Pelayo del 11/12/2026; lo confirma su gestor).") if _hay("puesta") else ""}</li>
<li>Los servicios no sustituyen la consulta con tu médico ni la atención urgente. Si notas síntomas durante el ejercicio, para y consulta a tu médico; en una urgencia, llama al 112.</li>
<li>Te comprometes a informar con veracidad de tu estado de salud, lesiones y medicación, y de cualquier cambio. Los planes se basan en lo que nos cuentas.</li>
<li>Los resultados dependen de muchos factores y no se pueden garantizar.</li>
<li>Respondo de los daños que cause mi actuación según la ley. Ninguna cláusula de estas condiciones excluye esa responsabilidad.</li></ul>
<h2>Datos personales</h2>
<p>Tratamos tus datos para prestar el servicio que contratas. Los datos de salud solo se tratan con tu consentimiento explícito, que das en una casilla aparte y puedes retirar. {_lista(_C_PROV)}. Tienes todos los detalles en la <a href="privacidad.html">política de privacidad</a>{_C_PRIV_APP}. Solo te enviaremos comunicaciones comerciales si lo aceptas o si son sobre servicios parecidos a los que contrataste, y podrás darte de baja en cada correo.</p>
<h2>Atención al cliente y reclamaciones</h2>
<ul class="marcas"><li>Escríbenos a {CM}{f' o llámanos al {_C_TEL}' if _C_TEL else ' o llámanos ' + _pend('C1', 'al teléfono de contacto.')}. Te daremos un número de referencia y te responderemos en un máximo de 15 días.</li>
<li>Tenemos hojas de reclamaciones oficiales de la Comunidad de Madrid a tu disposición: pídelas en {CM} y te enviamos el impreso por correo.</li>
<li>También puedes acudir a la oficina municipal de información al consumidor (OMIC) o a los servicios de consumo de tu comunidad autónoma.</li>
<li>No estamos adheridos a ningún sistema de arbitraje de consumo.</li></ul>
<h2>Ley aplicable y tribunales</h2>
<p>Estas condiciones se rigen por la ley española. Si vives en otro país de la Unión Europea, conservas la protección que te dan las leyes obligatorias de tu país. Puedes reclamar ante los tribunales de tu domicilio.</p>
<h2>Cambios en estas condiciones</h2>
<p>Una nueva versión se aplica a los contratos que se hagan después de publicarla. Si tienes una suscripción activa, te avisaremos por correo con 30 días de antelación y podrás darte de baja sin coste antes de que se aplique. El precio de fundador de FBE Esencial no cambia mientras sigas suscrito.</p>
"""

# Dónde funciona la app (dato de la conversación de la app, sacado de su código y de Supabase; lo pasó Pelayo el 10/12/2026)
_C_DISP = ('FBE Esencial funciona como app web: se abre en el navegador y se puede añadir a la pantalla de inicio. '
           'Funciona en iPhone y iPad con iOS 15 o posterior, en Safari; en Android, con Chrome u otro navegador actualizado; y en el ordenador, '
           'con Chrome, Edge, Firefox o Safari actualizados. En iPhone y iPad, los avisos al móvil necesitan iOS 16.4 o posterior y la app añadida a la pantalla de inicio. '
           'En iPhone y en Android también puedes usarla con la app FBE Equipo, del App Store o de Google Play, entrando con tu misma cuenta.')
# Lo que no incluye FBE Esencial: lo mismo que «Lo que no lleva» de su página (ESEN_NO, esencial.py)
_C_ESEN_NO = _c_items(f'{t} ({_c_min(d).rstrip(".")})' for t, d in ESEN_NO)
# Apartado de cada servicio. Los que no entran en COND_SERV no se publican; en el borrador salen plegados al final.
_C_SERV_F = {
    'programas': lambda: f"""<h2 id="programas">Programas Performance, Elite y Elite Plus</h2>
<ul class="marcas"><li><strong>Qué incluyen.</strong> Plan a medida en la app y revisión semanal. Elite añade nutrición. Elite Plus añade una videollamada semanal de 20 minutos. El detalle está en la página de <a href="programas.html">Programas</a>.</li>
<li><strong>Precio.</strong> Tarifas válidas {TF_VIG}, IVA incluido:</li></ul>
{_C_PROG}
<ul class="marcas"><li><strong>Cómo y cuándo se paga.</strong> De una vez y por adelantado, el periodo que elijas: trimestre, semestre o año.</li>
<li><strong>Renovación.</strong> No se renuevan solos. Antes de que acabe el periodo te ofrezco renovar y solo pagas si aceptas.</li>
<li><strong>Desistimiento.</strong> Puedes desistir sin dar explicaciones. El plazo vence a los 14 días naturales del día en que contratas. Si quieres empezar dentro de ese plazo, te pediremos que lo solicites expresamente; si luego desistes, pagas solo la parte ya prestada: las semanas completas ya hechas, en proporción al precio del periodo. La semana en curso no se cobra.</li>
<li><strong>Si dejas el programa antes de que acabe el periodo.</strong> Te devolvemos la parte no usada: las semanas hechas se cobran a la tarifa trimestral, sin el descuento del semestre o del año, y te devolvemos el resto. Según el motivo, podemos devolverte más.</li></ul>""",
    'puesta': lambda: f"""<h2 id="puesta-a-punto">Puesta a punto</h2>
<ul class="marcas"><li><strong>Qué incluye.</strong> Lectura de tu analítica e historial, una videollamada de 30 minutos, tu plan en menos de 7 días desde la videollamada y una ronda de dudas por correo en los 7 días siguientes.</li>
<li><strong>Precio.</strong> {TF_PP} €, pago único mediante enlace de pago de Stripe.</li>
<li><strong>Tus datos de salud.</strong> Antes de enviarnos tu analítica e historial te pediremos tu consentimiento explícito en una casilla aparte.</li>
<li><strong>Desistimiento.</strong> Puedes desistir sin dar explicaciones. El plazo vence a los 14 días naturales del día en que pagas. Pagas el precio entero al reservar. Como el servicio se presta en pocos días, para empezar dentro de ese plazo necesitamos que lo pidas expresamente. Si desistes y aún no hemos empezado, te devolvemos todo; si ya hemos empezado, te devolvemos la parte del precio de las fases que aún no te hemos prestado. Cada fase supone esta parte del precio: la lectura de tu analítica e historial, el 50 %; la videollamada, el 40 %; y el plan con la ronda de dudas, el 10 %. Cuando el servicio está completo, tras la ronda de dudas, ya no puedes desistir.</li>
<li><strong>Qué no es.</strong> Asesoramiento de entrenamiento y nutrición: no es un diagnóstico ni un tratamiento médico, y no sustituye a tu médico habitual. {_conf('C15', 'que no es asistencia sanitaria; si lo fuera, este apartado y el IVA cambian. Ojo: la privacidad y el cuestionario de Tally guardan los datos 5 años «por la ley de autonomía del paciente», que es la de la historia clínica; las dos cosas tienen que encajar.')}</li></ul>""",
    'guias': lambda: f"""<h2 id="guias">Guías en PDF</h2>
<ul class="marcas"><li><strong>Precio.</strong> El que indica cada guía en su página (5,99 € la mayoría), IVA incluido. Se paga en la página de pago de MailerLite.</li>
<li><strong>Entrega.</strong> Descarga del PDF al completar el pago.</li>
<li><strong>Desistimiento.</strong> Antes de pagar marcas una casilla en la que pides recibir la guía al momento y aceptas que, al descargarla, pierdes el derecho a desistir. Te lo confirmamos en el correo de compra. {_pend('Dato', 'comprobar que la página de pago de MailerLite deja poner esta casilla y que el correo de compra la confirma. Si no se puede, este punto pasa a: «Tienes 14 días naturales para desistir y te devolvemos el dinero».')}</li>
<li><strong>Si el archivo falla.</strong> Si no se abre o no coincide con la descripción, escríbenos y te lo arreglamos o te devolvemos el dinero.</li></ul>""",
    'esencial': lambda: f"""<h2 id="esencial">FBE Esencial</h2>
<ul class="marcas"><li><strong>Qué es.</strong> Una app sin seguimiento personal, en dos modalidades: {ESEN_NIV[0][1]} y {ESEN_NIV[1][1]}. Lo mismo se explica en la <a href="{_C_ESEN}">página de FBE Esencial</a>.</li>
<li><strong>Qué incluye {ESEN_NIV[0][1]}:</strong> {_c_items(ESEN_NIV[0][7])}.</li>
<li><strong>Qué incluye {ESEN_NIV[1][1]}:</strong> {_c_items(ESEN_NIV[1][7])}.</li>
<li><strong>Qué no incluye:</strong> {_C_ESEN_NO}.</li>
<li><strong>Dónde funciona.</strong> {_C_DISP}</li>
<li><strong>Cuestionario de salud.</strong> Antes de empezar contestas unas preguntas de salud. Si sale que conviene consultar, no empiezas sin el visto bueno de tu médico o una <a href="puesta-a-punto.html">Puesta a punto</a> conmigo. Si por ese motivo no puedes empezar, te devolvemos lo pagado y damos de baja tu suscripción, aunque hayan pasado los 14 días de la garantía.</li>
<li><strong>Para quién.</strong> Mayores de 18 años que residan en España o en la Unión Europea.</li>
<li><strong>Precio.</strong> IVA incluido:</li></ul>
{_C_ESEN_T}
<ul class="marcas"><li><strong>Reserva y primer cobro.</strong> Al reservar dejas tu tarjeta y no pagas nada, pero la reserva ya es el contrato. El primer cobro se hace el {_C_PRIMER_A}, el día en que empiezas a usar la app, y después la suscripción se renueva sola cada mes o cada año. Hasta el primer cobro puedes cancelar sin ningún coste desde el {_C_PORTAL} o escribiéndonos.</li>
<li><strong>Precio de fundador.</strong> Lo mantienes mientras sigas suscrito, también en cada renovación. Lo pierdes si te das de baja o si un cobro falla y no se resuelve tras los reintentos; si un cobro falla, te avisamos por correo para que puedas resolverlo. Lo conservas si cambias entre mensual y anual o de modalidad: escríbenos y lo cambiamos. Si vuelves después de darte de baja, pagas la tarifa normal.</li>
<li><strong>Garantía de 14 días.</strong> Cuenta desde el primer cobro (el {_C_PRIMER_A} si reservas en esta tanda). Si en esos 14 días decides que no es para ti, te devolvemos el primer cobro entero, sea mensual o anual, y damos de baja tu suscripción. Pídelo por correo a {CM}; te lo devolvemos en un máximo de 14 días naturales, por el mismo medio de pago.</li>
<li><strong>Baja.</strong> Desde el {_C_PORTAL} de Stripe, cuando quieras. Vale hasta el final del periodo pagado y hasta entonces mantienes el acceso. {ESEN_ANUAL}</li>
<li><strong>Aviso de renovación.</strong> Te avisamos por correo al menos 15 días antes de cada renovación, mensual o anual.</li>
<li><strong>Desistimiento.</strong> Puedes desistir sin dar explicaciones. El plazo vence a los 14 días naturales del día en que reservas o, si te suscribes después del lanzamiento, del día en que te suscribes. Si desistes, te devolvemos todo lo pagado.</li>
<li><strong>Si te suscribes desde la app de iPhone.</strong> Desde el 3 de enero de 2027 también puedes suscribirte dentro de la app FBE Equipo del App Store, al precio normal que marca la tienda. Empiezas el lunes siguiente a la compra. Ese pago lo cobra Apple: la renovación, la baja y las devoluciones, también si desistes, van por tu cuenta de Apple y se rigen por sus condiciones. Puedes cancelarla en los ajustes de tu cuenta de Apple, al menos 24 horas antes de que se renueve, y sigues dentro hasta el final del periodo pagado. No lleva la garantía de 14 días ni el aviso de renovación por correo de esta web. Lo demás de este apartado se aplica igual.</li></ul>""",
    'revision': lambda: f"""<h2 id="revision">Revisión de evidencia</h2>
<ul class="marcas"><li><strong>Qué incluye.</strong> Un número al mes por correo.</li>
<li><strong>Precio.</strong> 0,99 € al mes, IVA incluido, a partir del número 2, que sale el 29 de enero de 2027. Se paga con Stripe en la página de MailerLite.</li>
<li><strong>Renovación y aviso.</strong> Se renueva sola cada mes. Te avisamos por correo al menos 15 días antes de cada renovación.</li>
<li><strong>Baja.</strong> Desde el portal de clientes de Stripe o desde el enlace que va en cada número, cuando quieras. Vale hasta el final del mes pagado.</li>
<li><strong>Desistimiento.</strong> Si desistes en los 14 días naturales siguientes a suscribirte, te devolvemos los 0,99 €.</li></ul>""",
}
_C_INC = ''.join(_C_SERV_F[k]() for k in ('programas', 'puesta', 'guias', 'esencial', 'revision') if k in COND_SERV)
_C_FUERA = [k for k in ('programas', 'puesta', 'guias', 'esencial', 'revision') if k not in COND_SERV]
_cond_dest = _cond_p_mas
_C_MAS = ''.join(_C_SERV_F[k]() for k in _C_FUERA) if COND_BORRADOR else ''
_cond_dest = _cond_p
if _C_MAS:   # en el borrador: lo que aun no entra, plegado y sin numerar en el indice
    _C_MAS = _rp.sub(r'<h2 id="([^"]+)">', r'<h3 id="\1">', _C_MAS).replace('</h2>', '</h3>')
    _C_MAS = (f'<details class="cond-mas"><summary>Para más adelante: {_lista(_C_NOM[k] for k in _C_FUERA)} ({len(_cond_p_mas)} pendientes). No entran en la primera versión publicada.</summary>{_C_MAS}</details>')
_COND_TXT += _C_INC + _C_MAS + f"""<h2 id="formulario">Formulario modelo de desistimiento</h2>
<div class="cond-form"><p>Solo tienes que rellenar y enviar este formulario si quieres desistir del contrato.</p>
<p>A la atención de Pelayo Fernández Cidón, Fernández de los Ríos 63, 28015 Madrid, {CM}:</p>
<p>Por la presente le comunico/comunicamos (*) que desisto de mi/desistimos de nuestro (*) contrato de prestación del siguiente servicio (*):</p>
<ul><li>Pedido el/recibido el (*):</li><li>Nombre del consumidor o de los consumidores:</li><li>Domicilio del consumidor o de los consumidores:</li><li>Firma del consumidor o de los consumidores (solo si el formulario se presenta en papel):</li><li>Fecha:</li></ul>
<p>(*) Táchese lo que no proceda.</p>
<p><button type="button" class="copiar-c" data-l="Copiar el formulario" data-c="">Copiar el formulario</button></p></div>
</div></div></section>"""


# Indice y anclas como en la politica de privacidad (mismo estilo y mismo guion, _JS_PRIV)
_tits_c = _rp.findall(r'<h2(?: id="([^"]+)")?>([^<]+)</h2>', _COND_TXT)
for _i, _t in _tits_c:
    _s = _i or _slug(_t)
    _ab = f'<h2 id="{_i}">' if _i else '<h2>'
    _COND_TXT = _COND_TXT.replace(f'{_ab}{_t}</h2>', f'<h2 id="{_s}">{_t}<a class="ancla" href="#{_s}" aria-label="Enlace a este apartado">#</a></h2>', 1)
_IND_C = '<nav class="indice-p" aria-label="En esta página"><p>En esta página</p><ol>' + ''.join(f'<li><a href="#{_i or _slug(_t)}">{_t}</a></li>' for _i, _t in _tits_c) + '</ol></nav>'
_COND_TXT = _COND_TXT.replace('<section class="cond"><div class="in"><div class="prosa">', '<section class="cond"><div class="in priv-rejilla">' + _IND_C + '<div class="prosa prosa-priv">', 1)
# Texto del formulario para el boton de copiar (sin etiquetas)
_cf = _rp.search(r'<div class="cond-form">(.*?)<p><button', _COND_TXT, _rp.S).group(1)
_cf_txt = _ht.unescape(_rp.sub(r'<[^>]+>', '', _rp.sub(r'</(p|li)>', '\n', _cf.replace('<li>', '- ')))).strip()
_cf_txt = _rp.sub(r'\n{2,}', '\n\n', _cf_txt).replace('"', '&quot;')
_COND_TXT = _COND_TXT.replace('data-c="">Copiar el formulario', f'data-c="{_cf_txt}">Copiar el formulario', 1)

# Resumen de lo pendiente (solo en el borrador)
_cod_vistos = {}
for _c, _i, _tp in _cond_p: _cod_vistos.setdefault(_c, (_i, _tp))
_COND_AVISO = ''
if COND_BORRADOR:
    _COND_AVISO = (f'<section class="cond-aviso-s"><div class="in"><div class="cond-aviso" role="note"><p><b>Borrador para revisión profesional.</b> Esta página no está enlazada desde la web ni es todavía la versión vigente. '
                   f'Lo marcado en amarillo está pendiente de decidir o de confirmar antes de publicar: {len(_cond_p)} marca{"s" if len(_cond_p) != 1 else ""} en {len(_cod_vistos)} punto{"s" if len(_cod_vistos) != 1 else ""}.'
                   + (f' Al final, plegado, lo que todavía no entra ({len(_cond_p_mas)} pendientes más).' if _cond_p_mas else '') + '</p>'
                   '<ul>' + ''.join(f'<li><a class="cond-p" href="#{_i}">{_tp} · {_c}</a></li>' for _c, (_i, _tp) in _cod_vistos.items()) + '</ul></div></div></section>')
elif not COND_FECHA:
    raise SystemExit('condiciones.py: falta COND_FECHA (fecha de la versión publicada) para guardar su copia fechada')
elif _cond_p:
    raise SystemExit(f'condiciones.py: quedan {len(_cond_p)} pendientes y COND_BORRADOR es False: no se puede publicar así ({", ".join(_cod_vistos)})')

open(f'{SAL}/condiciones.html', 'w', encoding='utf-8').write(f"""{cabeza('condiciones.html', 'Condiciones de contratación', 'Cómo se contratan los servicios de pago de Fuerza Basada en Evidencia, qué pagas, qué recibes y qué derechos tienes.', ('<meta name="robots" content="noindex">' if COND_BORRADOR else '') + f'<meta name="fbe-cond" content="{"borrador" if COND_BORRADOR else COND_FECHA}">')}
{cabecera()}
<header class="hero mini t-condiciones" id="inicio">{ANILLOS}{ilus("web-condiciones") or AGUA}<div class="in"><div class="txt"><span class="miga"><a href="index.html">Inicio</a> / Condiciones de contratación</span><h1>Condiciones de contratación</h1><p class="sub">Cómo contratas, qué pagas, qué recibes y qué derechos tienes en cada servicio de pago.</p></div></div></header>
<main id="contenido">{_COND_AVISO}{_COND_TXT}</main>
{PIE}
<script src="fbe.js"></script>{_JS_PRIV.replace("b.textContent = 'Copiar'", "b.textContent = b.getAttribute('data-l')")}</body></html>""")
