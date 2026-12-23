# ===== fuerza-45.html (23/12/2026): «Fuerza a partir de los 45» =====
# Encargo de Pelayo («De momento empieza por la página de los 45»): una puerta de entrada para quien de verdad le ve (en YouTube, el 85 % tiene 45 años o más).
# No añade contenido de salud nuevo: junta lo que él ya dice en «Volver al gimnasio a los 40», «Las 4 pruebas» y «Cuánta fuerza deberías tener», y en sus dos guías
# (guias-pdf/datos/volver.json y pruebas.json). Lo único nuevo es la gráfica: la mediana de cada edad de la tabla 2 de Tomkinson 2024, el estudio que ya cita.
# Dos fases:
#  - Sin FBE Esencial (F45_ESEN = False): el siguiente paso es la guía de las doce semanas, con el mismo formulario de su página.
#  - Con FBE Esencial (FBE_45_ESENCIAL=1 al generar): delante de la guía sale el bloque de la app. Solo desde el 3/1/2027 y con el visto bueno de Pelayo;
#    pasada la fecha de cierre (ESEN_CIERRE), el bloque dice solo que las plazas están cerradas.
# Lo ejecuta interior.py después de guias_gratis.py. Estilos al final de equi.css («FUERZA A PARTIR DE LOS 45»). Prueba: pruebas/fuerza45.mjs.
F45 = 'fuerza-45.html'
F45_ESEN = os.environ.get('FBE_45_ESENCIAL') == '1'
# --- gráfica: mediana (P50) por franjas de cinco años; se pinta en la mitad de cada franja ---
_4H = [(32, 49.7), (37, 49.5), (42, 48.8), (47, 47.6), (52, 46.2), (57, 44.4), (62, 42.4), (67, 40.1), (72, 37.7), (77, 35.1), (82, 32.3)]
_4M = [(32, 29.7), (37, 29.7), (42, 29.4), (47, 28.9), (52, 28.2), (57, 27.3), (62, 26.2), (67, 25.0), (72, 23.6), (77, 22.1), (82, 20.4)]
def _4x(a): return 12 + (a - 30) / 55 * 292
def _4y(k): return 158 - k / 55 * 142
def _4l(L, et, c=''):
    d = 'M' + ' L'.join(f'{_4x(a):.1f} {_4y(k):.1f}' for a, k in L)
    pt = ''.join(f'<circle class="gf-pt{c}{" f45-ya" if a == 47 else ""}" cx="{_4x(a):.1f}" cy="{_4y(k):.1f}" r="{6 if a == 47 else 3.4}"/>' for a, k in L if a in (32, 47, 62, 82))
    tx = ''.join(f'<text class="gf-m" x="{_4x(a) + (6 if a == 32 else -6 if a == 82 else 0):.1f}" y="{_4y(k) - 10:.1f}" text-anchor="middle">{_gf_n(k, 1)}</text>' for a, k in L if a in (32, 47, 62, 82))
    return f'<path class="gf-l{c}" d="{d}"/>{pt}{tx}<text class="f45-et" x="{_4x(39.5):.1f}" y="{_4y(L[1][1]) + 17:.1f}" text-anchor="middle">{et}</text>'
_4G = _gf('edad45', 'A los 45, casi toda la fuerza sigue ahí', 'Kilos de agarre de la persona media de cada edad',
    '<div class="gf-c f45-g"><svg viewBox="0 0 320 188" aria-hidden="true">'
    f'<path class="gf-g gf-ve" d="M{_4x(65):.1f} 8V158"/><text class="f45-n" x="{_4x(65) + 5:.1f}" y="15">Desde los 65,</text><text class="f45-n" x="{_4x(65) + 5:.1f}" y="26">cae el doble</text>'
    f'<path class="gf-eje" d="M12 158H308"/>{_4l(_4H, "Hombres")}{_4l(_4M, "Mujeres", " gf-vi")}'
    '<g class="gf-ex">' + ''.join(f'<text x="{_4x(a):.1f}" y="174">{a}</text>' for a in (35, 45, 55, 65, 75)) + f'<text x="{_4x(83):.1f}" y="174">años</text></g></svg></div>',
    '100 estudios, 2,4 millones de adultos de 69 países. ' + _gf_doi('10.1016/j.jshs.2024.101014', 'Tomkinson y cols., 2024'), ('Edad', 'Hombres', 'Mujeres'),
    [(f'{a - 2}-{a + 2}', _gf_n(h, 1) + ' kg', _gf_n(m, 1) + ' kg') for (a, h), (_a, m) in zip(_4H, _4M)],
    'Son personas distintas de cada edad, no las mismas a lo largo de los años. Sirve de referencia, no de pronóstico.')
# --- las cuatro pruebas y con qué versión se empieza (sección 03 de la guía de las doce semanas) ---
def _4q(n, tit, como, ops, mas=''):
    return (f'<fieldset class="tool-campo seg-t f45-q"><legend>{tit}</legend><p class="f45-como">{como}</p>{mas}<div>'
            + ''.join(f'<label><input type="radio" name="{n}" value="{v}"><span>{t}</span></label>' for v, t in ops) + '</div></fieldset>')
_4FORM = (_4q('f45-s', 'Cinco levantadas de la silla', 'Silla normal contra la pared y brazos cruzados. Te levantas del todo y te sientas cinco veces, lo más rápido que puedas. El reloj se para cuando quedas de pie la quinta.',
              [('a', 'Menos de 10 s'), ('b', 'De 10 a 12 s'), ('c', '12 s o más'), ('n', 'No las completo')], '<p class="f45-cr"><button type="button" class="cronom" id="f45-cr"><i aria-hidden="true"></i><span>Cronometrar</span></button><output id="f45-t" for="f45-cr"></output></p>')
    + _4q('f45-f', 'Flexiones seguidas', 'El pecho baja de verdad y el cuerpo va recto, sin pausas largas.', [('a', '20 o más'), ('b', 'De 10 a 19'), ('c', 'Menos de 10'), ('r', 'Con las rodillas apoyadas')])
    + _4q('f45-e', 'Cuatro pisos de escaleras', 'Unos 60 escalones a buen paso, sin correr y sin pararte.', [('a', 'Menos de 45 s'), ('b', 'De 45 s a 1:30'), ('c', 'Más de 1:30')])
    + _4q('f45-b', 'Colgado de una barra', 'Brazos estirados y pies en el aire. La del parque vale.', [('a', '30 s o más'), ('b', 'De 15 a 29 s'), ('c', 'Menos de 15 s')])
    + seg('f45-p', '¿Llevas más de un año sin entrenar?', [('si', 'Sí'), ('no', 'No')], 'si', 'f45-ano')
    + '<p class="tool-aviso">Si subiendo notas mareo o dolor en el pecho, eso no es una nota baja: es una consulta pendiente. Y si una rodilla, una cadera o un hombro protestan de verdad, esa prueba te la saltas.</p>')
_4MOV = [('ag', 'Agacharte'), ('do', 'Doblarte por la cadera'), ('em', 'Empujar'), ('ti', 'Tirar')]
_4RES = (f'<p class="tool-et">Tu punto de partida</p><div class="res-grande"><b id="f45-nota">–</b><span id="f45-de">de 4 pruebas</span></div><p class="res-veredicto" id="f45-v">Marca la primera prueba.</p>'
    '<dl class="f45-plan">' + ''.join(f'<div><dt>{t}</dt><dd id="f45-{k}"></dd></div>' for k, t in _4MOV) + '<div id="f45-mas" hidden><dt>Además</dt><dd id="f45-mo"></dd></div><div><dt>La primera semana</dt><dd id="f45-se"></dd></div></dl>'
    f'<ul class="res-lista" id="f45-x" hidden></ul>{copiar_b("f45-co", "Copiar mi punto de partida")}<a class="f45-ir" href="#guia">Las doce semanas, por escrito</a>')
F45_JS = r'''(function(){
var $=function(i){return document.getElementById(i)},copia='',ult='',t0=0,tm=0;
var AG={a:'Sentadilla con una mancuerna pegada al pecho',b:'Siéntate y levántate de una silla normal con una mochila ligera',c:'Siéntate y levántate de una silla alta, sin carga. Media sentadilla si la rodilla protesta'};AG.n=AG.c;
var EM={a:'Flexiones en el suelo, o press con mancuernas en el gimnasio',b:'Flexiones con las manos en una silla',c:'Flexiones con las manos en una mesa'};EM.r=EM.c;
var TI={a:'Remo con mancuerna o jalón',b:'Remo con una mancuerna ligera y colgarte en tandas de 15 segundos',c:'Remo con una garrafa y colgarte en tandas de 10 segundos'};
var NOM={s:'la silla',f:'las flexiones',e:'las escaleras',b:'la barra'};
function v(n){var r=document.querySelector('input[name="f45-'+n+'"]:checked');return r?r.value:''}
function pon(id,t,falta){var e=$(id);e.textContent=t||falta;e.classList.toggle('f45-falta',!t)}
function lista(a){return a.length>1?a.slice(0,-1).join(', ')+' y '+a[a.length-1]:a[0]}
function pinta(){
  var r={s:v('s'),f:v('f'),e:v('e'),b:v('b')},K=['s','f','e','b'],hechas=K.filter(function(k){return r[k]}),cuentan=hechas.filter(function(k){return r[k]!=='r'}),bien=cuentan.filter(function(k){return r[k]==='a'}),mal=cuentan.filter(function(k){return r[k]!=='a'}),faltan=K.filter(function(k){return !r[k]}),parado=v('p')==='si';
  var n=cuentan.length?String(bien.length):'–';$('f45-nota').textContent=n;if(n!==ult&&ult){destella($('f45-nota'))}ult=n;
  $('f45-de').textContent=!cuentan.length?'de 4 pruebas':cuentan.length===1?'de 1 prueba hecha':'de '+cuentan.length+' pruebas hechas';
  $('f45-v').textContent=!hechas.length?'Marca la primera prueba.':mal.indexOf('s')>=0&&mal.indexOf('e')>=0?'Empieza por la silla y por el motor: piernas y caminar rápido con cuestas.':mal.length?'Empieza por '+(mal.indexOf('s')>=0?NOM.s:mal.indexOf('e')>=0?'el motor: caminar rápido con cuestas':lista(mal.map(function(k){return NOM[k]})))+'.':!cuentan.length?'Apúntala y compárate contigo.':faltan.length?'Bien. Sigue con '+NOM[faltan[0]]+'.':'Pasadas. Repítelas dentro de doce semanas.';
  pon('f45-ag',AG[r.s],'Haz la silla y te lo digo');pon('f45-do','El gesto con una garrafa de agua. En el gimnasio, con mancuernas');pon('f45-em',EM[r.f],'Haz las flexiones y te lo digo');pon('f45-ti',TI[r.b],'Cuélgate y te lo digo');
  var mo=r.e==='b'||r.e==='c'?'Caminar rápido con cuestas, de 3 a 5 días por semana: el motor no se arregla solo con fuerza':'';$('f45-mas').hidden=!mo;$('f45-mo').textContent=mo;
  var se=(parado?'Una serie':'Dos series')+' de 8 repeticiones de cada movimiento, dos días no seguidos, con un peso cómodo';$('f45-se').textContent=se;
  var x=[];if(r.s==='n')x.push('!No completar las cinco levantadas es información importante: coméntalo con tu médico.');if(r.e==='c')x.push('!Más de minuto y medio en las escaleras es un motivo razonable para comentarlo con tu médico.');
  if(cuentan.length>2&&bien.length<2)x.push('No acabas de suspender: acabas de encontrar por dónde empezar.');
  if(r.f==='r')x.push('Las flexiones con rodillas se apuntan aparte y no suman en la nota. En mujeres, el nivel bueno empieza en 11 a los 40 años y en 7 a los 50.');
  if(hechas.length&&faltan.length)x.push('Te '+(faltan.length>1?'faltan ':'falta ')+(faltan.length===1?NOM[faltan[0]]:lista(faltan.map(function(k){return NOM[k]})))+'. '+(faltan.length>1||/s$/.test(faltan[0]&&NOM[faltan[0]])?'Cuentan':'Cuenta')+' cuando '+(faltan.length>1||/s$/.test(NOM[faltan[0]])?'las':'la')+' hagas: el examen no caduca.');
  $('f45-x').hidden=!x.length;$('f45-x').innerHTML='';x.forEach(function(y){var l=document.createElement('li');if(y[0]==='!'){l.className='at';y=y.slice(1)}l.textContent=y;$('f45-x').appendChild(l)});$('f45-co').hidden=!hechas.length;
  copia='Mi punto de partida (FBE)\n'+[['Agacharme',AG[r.s]],['Doblarme por la cadera','Con una garrafa de agua o mancuernas'],['Empujar',EM[r.f]],['Tirar',TI[r.b]],['Además',mo],['Primera semana',se]].filter(function(y){return y[1]}).map(function(y){return y[0]+': '+y[1]}).join('\n')+'\nRepetir las cuatro pruebas dentro de doce semanas.\nfuerzabasadaenevidencia.com/fuerza-45';
}
$('f45-co').addEventListener('click',function(){copiar(this,copia)});
$('f45-cr').addEventListener('click',function(){var b=this,s=b.querySelector('span');if(tm){clearInterval(tm);tm=0;var t=(performance.now()-t0)/1000;b.classList.remove('va');s.textContent='Cronometrar otra vez';$('f45-t').textContent=fmt(t,1)+' segundos';document.querySelector('input[name="f45-s"][value="'+(t<10?'a':t<12?'b':'c')+'"]').checked=true;pinta();return}
t0=performance.now();b.classList.add('va');$('f45-t').textContent='';tm=setInterval(function(){s.textContent=fmt((performance.now()-t0)/1000,1)+' s · ya estoy de pie'},100)});
document.querySelector('.f45-tool .tool-form').addEventListener('change',function(e){if(e.target.name==='f45-s')$('f45-t').textContent='';pinta()});pinta();
})();'''
# --- los cuatro movimientos: gimnasio, casa y prueba que mejora cada uno (sección 02 de la guía) ---
_4SVG = dict(HN_SVG, bisagra='<circle cx="78" cy="23" r="7"/><path d="M71 28L40 38M40 38l7 20-5 20M42 78h8M68 29l-3 25"/><path class="b" d="M58 54h13v13H58z"/><path class="f" d="M30 38H12M19 31l-7 7 7 7"/>')
_4M4 = [('silla', 'Agacharte', 'Sentadilla con una mancuerna pegada al pecho.', 'Sentarte y levantarte de una silla. Cuando salga fácil, con una mochila cargada.', 'la silla'),
        ('bisagra', 'Doblarte por la cadera', 'Peso muerto con mancuernas.', 'El mismo gesto con una garrafa de agua: espalda recta, cadera atrás y vuelves apretando el glúteo.', 'las escaleras'),
        ('empuje', 'Empujar', 'Press con mancuernas, tumbado.', 'Flexiones con las manos en una mesa, luego en una silla y luego en el suelo.', 'las flexiones'),
        ('remo', 'Tirar', 'Remo con mancuerna, o jalón.', 'Remo con la garrafa, o colgarte de la barra del parque y aguantar.', 'la barra')]
# Hueco para sus ilustraciones (prompts en el doc «claude/fuerza-45-imagenes-prompts.md»): entran solas cuando estén las cuatro en web-img/ (f45-silla, f45-bisagra, f45-empuje, f45-remo).
_4IMG = _todas(*[f'f45-{x[0]}' for x in _4M4])
_4ALT = {'silla': 'Un hombre a medio sentarse en una silla, con los brazos cruzados, la espalda recta y los talones en el suelo', 'bisagra': 'El mismo hombre inclinado desde la cadera, con la espalda plana, las rodillas casi rectas y una garrafa de agua en las manos',
         'empuje': 'El mismo hombre haciendo una flexión con las manos en el borde de una mesa y el cuerpo en línea recta', 'remo': 'El mismo hombre apoyado con una mano en la mesa mientras sube una garrafa de agua hasta las costillas con la otra'}
def _4dib(k): return ilus(f'f45-{k}', 'f45-dib').replace('alt=""', f'alt="{_4ALT[k]}"', 1) if _4IMG else f'<svg class="hn-svg f45-svg" viewBox="0 0 100 84" aria-hidden="true">{_4SVG[k]}</svg>'
_4MOVS = ''.join(f'<li>{_4dib(k)}<h3>{t}</h3><dl><div><dt>Gimnasio</dt><dd>{g}</dd></div><div><dt>Casa</dt><dd>{c}</dd></div></dl><p>La prueba que mejora: {p}</p></li>' for k, t, g, c, p in _4M4)
_4DOS = [('2 × 8-12', 'Dos series de 8 a 12 repeticiones de cada movimiento.'), ('2 en la recámara', 'Paras cuando aún podrías hacer dos repeticiones más.'),
         ('1-2 min', 'De descanso entre series. Con eso salen los cuarenta minutos.'), ('Al llegar a 12', 'El día que hagas 12 en las dos series, el siguiente subes un poco el peso y vuelves a 8.')]
# --- las pegas, con su estudio (secciones 01 y 06) ---
_4PEG = [('A mi edad ya es tarde', 'En 47 estudios con mayores de 50 que empezaron de cero, la fuerza subió un 29 % en prensa de pierna y un 24 % en press de pecho.', '10.1016/j.arr.2010.03.004', 'Peterson y cols., 2010'),
         ('Con el parón lo perdí todo', 'Treinta hombres mayores pararon 12 semanas y perdieron entre un 5 y un 15 % de fuerza. Al volver, la recuperaron en menos de ocho.', '10.1016/j.exger.2020.110860', 'Blocquiaux y cols., 2020'),
         ('Me duele la rodilla', 'En 139 ensayos con artrosis de rodilla, el ejercicio reduce algo el dolor y mejora algo la función. El efecto es modesto. <a href="semaforo-dolor.html">Hasta dónde seguir, con el semáforo del dolor</a>.', '10.1002/14651858.CD004376.pub4', 'Lawford y cols., Cochrane 2024'),
         ('Me voy a lesionar', 'En los deportes de fuerza hay entre una y cuatro lesiones por cada mil horas. A dos días por semana, mil horas son diez años. Lo que lesiona a los cuarenta y cinco es entrenar como a los veinticinco.', '10.1007/s40279-016-0575-0', 'Keogh y Winwood, 2017')]
_4PEGS = ''.join(f'<li><h3>«{t}»</h3><p>{x}</p><p class="f45-f">{_gf_doi(d, q)}</p></li>' for t, x, d, q in _4PEG)
# --- la guía: el mismo formulario de su página (guias_web.py), para no tener dos ---
_4gu = open(f'{SAL}/guia-volver-al-gimnasio-12-semanas.html', encoding='utf-8').read()
_4gf = re.search(r'<div class="gw-caja sube" id="guia">(.*?</form>.*?</div>)\s*</div>', _4gu, re.S).group(1); assert _4gf.count('<form') == 1 and 'gw-ok' in _4gf
_4gn = _GWP['volver']
_4GUIA = f'''<section id="guia"><div class="in dos gw f45-gw">
  <div class="sube"><div class="entrada"><h2>Las doce semanas, por escrito</h2><p>Es mi guía «Volver al gimnasio a los 40»: gratis, en PDF y con {_4gn["n"]} páginas para imprimir y seguir.</p></div>
    <div class="f45-tap"><img src="pdf/guia-volver-al-gimnasio-12-semanas-0.webp" alt="Portada de la guía" width="640" height="{_4gn["alto"]}" loading="lazy" decoding="async"><ol class="gw-i"><li>Las doce semanas, una por una</li><li>Con qué peso y qué versión empiezas</li><li>Cuándo subir y cuándo cambiar de ejercicio</li><li>La rodilla y la lesión, con su estudio</li></ol></div></div>
  <div class="gw-caja sube">{_4gf}</div></div></section>'''
# --- FBE Esencial (solo con F45_ESEN) ---
_4APP = f'''<section class="hoja pa-movil-s es-app f45-app" id="app" data-cierra="{_es_cierra}"><div class="in">
  <div class="sube"><div class="entrada" style="text-align:left;margin-inline:0"><h2>¿Y qué toca la semana que viene?</h2><p>El plan cabe en una hoja. Saber cuánto peso toca cada semana, no. En FBE Esencial, mi app, apuntas kilos y repeticiones y cada semana te prepara la siguiente, con mis reglas de progresión.</p></div>
    <ul class="marcas"><li>Si empiezas de cero, dos días a la semana</li><li>Antes de empezar, unas preguntas de salud: si sale que conviene consultar, no empiezas sin el visto bueno de tu médico o una <a href="puesta-a-punto.html">Puesta a punto</a> conmigo</li><li>Sin seguimiento personal: ni chat conmigo ni revisión de tu semana</li></ul>
    <div class="f45-pre" data-abierto><p><b>{_es_eur(ESEN_NIV[0][3])}</b> al mes, precio de fundador. Empezamos todos el {_es_f(ESEN_INICIO)}.</p><a class="btn" href="esencial.html" data-umami-event="Ir a FBE Esencial" data-umami-event-desde="fuerza-45">Ver FBE Esencial</a></div>
    <div class="f45-pre" data-cerrado hidden><p><b>Las plazas de esta tanda están cerradas.</b> Aviso en el boletín cuando abra la siguiente.</p><a class="btn" href="newsletter.html#alta">Apuntarme al boletín</a></div>
    <p class="es-nota">Capturas de FBE Esencial, de una cuenta de demostración.</p></div>
  <div class="pa-moviles sube">{_ES_HOY}{_ES_PROG}</div></div>
<script>(function(){{var a=document.getElementById('app');if(Date.now()>new Date(a.dataset.cierra).getTime()){{a.querySelector('[data-abierto]').hidden=true;a.querySelector('[data-cerrado]').hidden=false}}}})()</script></section>''' if F45_ESEN else ''
# --- vídeos, preguntas y fuentes ---
_4V = {v['id']: v for v in VIDS}
_4VID = ''.join(vid_card(_4V[i], href=f'videos.html#v-{i}', ancla=False) for i in ('V_F0dKynTys', 'O8E-sm07riQ', 'z-YvhaX1JMs', 'HsOL8cev4d4'))
_4FU = ['Tomkinson GR y cols. International norms for adult handgrip strength: a systematic review of data on 2.4 million adults aged 20 to 100+ years from 69 countries and regions. J Sport Health Sci. 2024. |10.1016/j.jshs.2024.101014',
  'Iversen VM y cols. No time to lift? Designing time-efficient training programs for strength and hypertrophy: a narrative review. Sports Med. 2021;51(10):2079-95. De aquí sale la dosis: cuatro series a la semana por grupo muscular. |10.1007/s40279-021-01490-1',
  'Núñez-Cortés R y cols. Five-repetition chair-stand test vs. handgrip strength: which better predicts mortality risk? A follow-up study in 43,605 middle-aged and older adults. Braz J Phys Ther. 2025;29(6):101529. |10.1016/j.bjpt.2025.101529',
  'Bernabeu-Wittel M y cols. Identification and management of sarcopenia in patients with multimorbidity: an EFIM guideline. Eur J Intern Med. 2026. El corte de 12 segundos en la silla. |10.1016/j.ejim.2026.107121',
  'Yang J y cols. Association between push-up exercise capacity and future cardiovascular events among active adult men. JAMA Netw Open. 2019;2(2):e188341. Solo hombres. |10.1001/jamanetworkopen.2018.8341',
  'Peteiro J, Bouzas-Mosquera A. Time to climb 4 flights of stairs provides relevant information on exercise testing performance and results. Rev Esp Cardiol. 2021;74(4):354-5. En pacientes con síntomas. |10.1016/j.recesp.2020.09.028',
  'Peterson MD y cols. Resistance exercise for muscular strength in older adults: a meta-analysis. Ageing Res Rev. 2010;9(3):226-37. |10.1016/j.arr.2010.03.004',
  'Blocquiaux S y cols. The effect of resistance training, detraining and retraining on muscle strength and power, myofibre size, satellite cells and myonuclei in older men. Exp Gerontol. 2020;133:110860. |10.1016/j.exger.2020.110860',
  'Lawford BJ y cols. Exercise for osteoarthritis of the knee. Cochrane Database Syst Rev. 2024;12:CD004376. |10.1002/14651858.CD004376.pub4',
  'Keogh JWL, Winwood PW. The epidemiology of injuries across the weight-training sports. Sports Med. 2017;47(3):479-501. |10.1007/s40279-016-0575-0']
_4FUH = '<ol class="f45-fl">' + ''.join(f'<li>{t.split("|")[0].strip()} {_gf_doi(t.split("|")[1], "doi:" + t.split("|")[1])}</li>' for t in _4FU) + '<li>Criterios prácticos míos, sin tabla detrás: 10 segundos en la silla, 20 flexiones y medio minuto en la barra como prueba pasada.</li></ol>'
SEC_SIG[F45] = (('empieza-aqui.html', 'Empieza aquí'), ('tema-envejecer.html', 'Envejecer con fuerza'))
TAB_VENTA.add(F45)
_4fijo = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="#pruebas">Las pruebas</a><a class="btn claro" href="{"#app" if F45_ESEN else "#guia"}">{"Ver la app" if F45_ESEN else "Quiero la guía"}</a></div>'
pagina(F45, 'Fuerza a partir de los 45', 'Cuatro pruebas para saber cómo estás de fuerza a partir de los 45 y dos días a la semana para mejorar, en el gimnasio o en casa. Por un médico internista.',
  'Fuerza a partir de los 45.', 'Cuatro pruebas para saber cómo estás y dos días a la semana para mejorarlo. En el gimnasio o en casa.', f'''
<section id="por-que"><div class="in dos f45-pq">
  <div class="sube"><div class="entrada"><h2>Lo que no sale en la analítica</h2></div>
    <figure class="f45-yo">{ilus("foto-pelayo-consulta", "f45-foto").replace('alt=""', 'alt="Pelayo Fernández Cidón, en la consulta"', 1)}<blockquote>Lo veo en consulta cada semana: gente de cuarenta y muchos con una analítica limpia que tarda doce segundos en levantarse cinco veces de una silla.</blockquote><figcaption><b>Pelayo Fernández Cidón</b> Médico internista. Más de 15 años entrenando fuerza.</figcaption></figure>
    <p>El máximo llega entre los 30 y los 39. De los 40 a los 64 se pierden de media unos tres kilos de agarre por década en hombres y kilo y medio en mujeres. A partir de los 65, el doble.</p>
    <p class="f45-fr">A partir de cierta edad, mantener ya es ganar.</p></div>
  <div class="sube">{_4G}</div>
</div></section>
<section class="hoja tool-s f45-tool" id="pruebas"><div class="in"><div class="entrada sube"><h2>¿Por dónde empiezas tú?</h2><p>Marca cómo te sale cada prueba y te digo con qué versión de cada ejercicio empiezas. La que no hayas hecho, déjala en blanco.</p></div>
  <div class="tool sube"><form class="tool-form" onsubmit="return false" novalidate>{_4FORM}</form><div class="tool-res" aria-live="polite">{_4RES}</div></div>
</div></section>
<section id="dos-dias"><div class="in"><div class="entrada sube"><h2>Dos días, cuatro movimientos</h2><p>Los dos días haces lo mismo: los cuatro, uno detrás de otro. Que no sean días seguidos.</p></div>
  <ul class="f45-movs{" con-dib" if _4IMG else ""} sube">{_4MOVS}</ul>
  <ul class="f45-dosis sube">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in _4DOS)}</ul>
  <p class="f45-nota sube">Por cada empuje, un tirón. Si solo tienes tiempo para uno, tira.</p>
  <p class="tool-aviso sube">Con una enfermedad del corazón, una prótesis o una operación reciente, esto se adapta con quien te lleva. Si entrenando notas dolor en el pecho, mareo o una falta de aire que no cuadra, paras y consultas. <a href="revision-medica.html">¿Necesito revisión médica antes?</a></p>
</div></section>
<section class="hoja" id="pegas"><div class="in"><div class="entrada sube"><h2>Cuatro pegas, con su estudio</h2></div><ul class="f45-pegas sube">{_4PEGS}</ul></div></section>
{_4APP}{_4GUIA}
<section class="hoja tm-vid" id="videos-45"><div class="in"><div class="entrada sube"><h2>Lo mismo, en vídeo</h2></div><ul class="vid-rej tm-vids sube">{_4VID}</ul>
  <p class="sec-enl sube"><b>Me lo habéis preguntado</b><a href="pregunta-ejercicios-en-casa-a-los-50.html">¿Me sirven los ejercicios en casa a los 50?</a><a href="pregunta-sesenta-minutos-es-poco.html">¿60 minutos a la semana no es poco?</a><a href="pregunta-ninguna-flexion.html">No me sale ni una flexión</a><a href="pregunta-pruebas-en-mujeres.html">¿Valen también para mujeres?</a></p>
  <p class="sec-enl sube"><b>Si tomas medicación</b><a href="pauta-activa.html">Pauta Activa</a><a href="guia-tension-alta-y-pesas.html">Tensión alta y pesas</a></p>
  <details class="f45-fu sube" id="fuentes"><summary>Los estudios de esta página</summary>{_4FUH}</details></div></section>
<script>{STEP_JS}{F45_JS}{GW_JS}</script>{GRAF_JS}''',
  cta='<div class="cta"><a class="btn claro" href="#pruebas">Hacer las cuatro pruebas</a><a class="enl" href="#dos-dias">Ver los dos días</a></div>' + datos(('2 días', 'a la semana'), ('40 min', 'cada día'), ('12 semanas', 'y repites las pruebas')),
  cierre_t=('¿Prefieres que lo lleve yo?', 'Un plan a tu medida, revisado cada semana. Cuéntame tu caso en el formulario y te respondo yo.'), fijo=_4fijo)
# firma, imagen para compartir, buscador y mapa del sitio
FECHAS[F45] = '2026-12-23'
_h = open(f'{SAL}/{F45}', encoding='utf-8').read(); _m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S)
_h = _h[:_m.end()] + firma(F45, '#fuentes') + _h[_m.end():]
_h = _h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Fuerza a partir de los 45', 'url': WEB + F45, 'inLanguage': 'es', 'dateModified': FECHAS[F45], 'author': PERSONA,
    'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}}, ensure_ascii=False) + '</script></head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
open(f'{SAL}/{F45}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/fuerza-45.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/fuerza-45.jpg'] + [{'f': 'og/fuerza-45.jpg', 't': 'Fuerza a partir de los 45', 's': 'Cuatro pruebas para saber cómo estás y dos días a la semana para mejorarlo.', 'e': ''}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Fuerza a partir de los 45', 'u': F45, 'd': 'Cuatro pruebas para saber cómo estás y dos días a la semana para mejorar, en el gimnasio o en casa.', 'k': '45 50 años edad volver empezar mayores dos días casa pruebas silla flexiones barra', 'y': 'Página'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [F45]
print('fuerza-45:', 'con' if F45_ESEN else 'sin', 'FBE Esencial')
# --- desde dónde se llega: Empieza aquí, el tema «Envejecer con fuerza» y los tres artículos de los que sale la página ---
_4en = f'<a href="{F45}">Fuerza a partir de los 45</a>'
_h = open(f'{SAL}/empieza-aqui.html', encoding='utf-8').read(); _h2 = re.sub(r'(</div></section>\s*<section class="hoja" id="ea-todo">)', lambda m: f'<p class="sec-enl sube"><b>¿Tienes 45 o más?</b>{_4en}</p>' + m[1], _h, count=1); assert _h2 != _h
open(f'{SAL}/empieza-aqui.html', 'w', encoding='utf-8').write(_h2)
_parchea('tema-envejecer.html', '<a href="empieza-aqui.html#mayores">Tu ruta en Empieza aquí</a></p>', f'<a href="empieza-aqui.html#mayores">Tu ruta en Empieza aquí</a><b>Si aún no llegas a los 60</b>{_4en}</p>')
for _a in ('boletin-volver-al-gimnasio-a-los-40.html', 'boletin-cuatro-pruebas-de-fuerza.html', 'boletin-fuerza-por-edad.html'):
    _parchea(_a, '<p class="art-rel-t">Pruébalo tú</p><ul>', f'<p class="art-rel-t">Pruébalo tú</p><ul><li>{_4en}</li>')
