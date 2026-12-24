# ===== baraja.html (24/12/2026): «La baraja FBE» =====
# Encargo de Pelayo (24/12/2026, 10:31), de la propuesta del universo FBE. Una baraja espanola en la que cada palo es un movimiento y el numero, las repeticiones:
# juego en el movil, explicacion de los cuatro palos con tres versiones y hoja para imprimir (pdf/baraja-fbe.pdf).
# Las cartas (baraja/*.webp), la cabecera (web-img/web-baraja.webp) y el PDF los dibuja baraja/haz.mjs, a mano, no generar.sh. Reglas y textos de los ejercicios: baraja/reglas.json (una sola
# copia para la pagina, el juego y el PDF). Imagenes propias, entran solas si existen: baraja/dibujos/*.webp (cartas), web-img/ba-ej-<palo>-suave|fuerte, ba-ej-as-bastos, baraja-familia, baraja-solo, baraja-reyes.
# El juego solo guarda en el dispositivo los nombres y versiones de quien juega (localStorage fbe-baraja; sale y se borra en «Mis datos», como todo lo que empieza por fbe-).
# Lo ejecuta interior.py despues de noticias.py. Estilos al final de equi.css («LA BARAJA»). Prueba: pruebas/baraja.mjs.
BAR = 'baraja.html'; BAR_F = '2026-12-24'
_BA = json.load(open('baraja/reglas.json', encoding='utf-8')); _BAO = ['copas', 'oros', 'espadas', 'bastos']; _BAN = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]
assert all(os.path.exists(f'{SAL}/baraja/{p}-{n:02d}.webp') for p in _BAO for n in _BAN), 'faltan cartas: node fuente/baraja/haz.mjs'
_BA_V = ['Suave', 'Normal', 'Fuerte']; _BA_NOR = {'copas': 'silla', 'oros': 'empuje', 'espadas': 'remo', 'bastos': 'bisagra'}
_BA_ALT = {'copas': ['Un hombre se levanta de una silla empujando con las manos en los reposabrazos', 'Un hombre a medio sentarse en una silla, con los brazos cruzados y los talones en el suelo', 'Un hombre en una sentadilla con una garrafa de agua pegada al pecho'],
  'oros': ['Un hombre hace una flexión de pie, con las manos en la pared', 'Un hombre hace una flexión con las manos en el borde de una mesa', 'Un hombre hace una flexión en el suelo con el cuerpo recto'],
  'espadas': ['Un hombre apoyado en una mesa sube una botella de agua hasta las costillas', 'Un hombre apoyado en una mesa sube una garrafa de agua hasta las costillas', 'Un hombre apoyado en una mesa sube una mochila cargada hasta las costillas'],
  'bastos': ['Un hombre doblado por la cadera con un palo de escoba pegado a la espalda', 'Un hombre doblado por la cadera, con la espalda plana y una garrafa en las manos', 'Un hombre doblado por la cadera, con una garrafa en cada mano']}
def _ba_nom(p, i): return f'f45-{_BA_NOR[p]}' if i == 1 else f'ba-ej-{p}-{"suave" if i == 0 else "fuerte"}'
def _ba_img(p, i, c='ba-ej'):
    h = ilus(_ba_nom(p, i), c); return h.replace('alt=""', f'alt="{_BA_ALT[p][i]}"', 1) if h else f'<span class="{c} ba-sin"><img src="baraja/{p}-01.webp" alt="" width="480" height="720" loading="lazy" decoding="async"></span>'
def _ba_c(p, n, alt='', c='ba-c'): return f'<img class="{c}" src="baraja/{p}-{n:02d}.webp" alt="{alt}" width="480" height="720" loading="lazy" decoding="async">'
def _ba_esc(n, alt): h = ilus(n, 'ba-esc'); return f'<figure class="ba-fig sube">{h.replace(chr(97) + "lt=" + chr(34) * 2, "alt=" + chr(34) + alt + chr(34), 1)}</figure>' if h else ''
_BA_FIG = {1: 'As', 10: 'Sota', 11: 'Caballo', 12: 'Rey'}
def _ba_palo(p):
    x = _BA['palos'][p]
    return (f'<article class="ba-palo ba-{p} sube"><div class="ba-mano">{"".join(_ba_c(p, n, f"{_BA_FIG[n]} de {p}") for n in (1, 10, 11, 12))}</div>'
            f'<div class="ba-pt"><h3>{p.capitalize()}: {x["mov"][0].lower() + x["mov"][1:]}</h3><p>{x["por"]}{" Las repeticiones son con cada brazo." if x.get("lado") else ""}</p>'
            f'<ol class="ba-vs">{"".join(f"<li>{_ba_img(p, i)}<div><small>{_BA_V[i]}</small><b>{v[0]}</b><p>{v[1]}</p></div></li>" for i, v in enumerate(x["v"]))}</ol>'
            f'<p class="ba-as"><b>El as.</b> {x["as"]}</p></div></article>')
_BA_JUE = [('Una mano', 'Barajas y sacas diez cartas, una detrás de otra. Entre carta y carta descansas lo que necesites. Cuando se quede corto, veinte.'),
           ('La más alta', 'Cada uno saca una carta. Todos hacéis la más alta, cada uno en su versión, y quien la sacó se lleva la mano.'),
           ('Siete y media', 'Haces lo que sacas y decides si pides otra o te plantas. Las figuras valen media y son cinco repeticiones. Quien más se acerca sin pasarse elige la música.')]
_BA_DAT = {'p': {p: {'m': x['mov'], 'v': [[a, b, (f'img/{_ba_nom(p, i)}.webp' if os.path.exists(f'web-img/{_ba_nom(p, i)}.webp') else '')] for i, (a, b) in enumerate(x['v'])], 'as': x['as'], 'l': bool(x.get('lado')), 'ia': 'img/ba-ej-as-bastos.webp' if p == 'bastos' and os.path.exists('web-img/ba-ej-as-bastos.webp') else ''} for p, x in _BA['palos'].items()}}
if _BA_DAT['p']['bastos']['ia']: ilus('ba-ej-as-bastos')
BA_JS = r'''(function(){
var $=function(i){return document.getElementById(i)},D=__D__,V=['Suave','Normal','Fuerte'],N=[1,2,3,4,5,6,7,10,11,12],F={1:'As',10:'Sota',11:'Caballo',12:'Rey'},P=['copas','oros','espadas','bastos'],K='fbe-baraja',mano=[],i=-1,t0=0,cuenta={},tm=0,luz=null,jug=[{n:'',v:1}],ult={};
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function azar(l){l=l.slice();for(var a=l.length-1;a>0;a--){var b=Math.floor(Math.random()*(a+1)),x=l[a];l[a]=l[b];l[b]=x}return l}
function dos(n){return(n<10?'0':'')+n}
/* se reparte por rondas de los cuatro palos, para que el mismo movimiento no salga dos veces seguidas */
function reparte(n,com){var m={},r=[],prev='';P.forEach(function(p){m[p]=azar(N)});var nc=com?(n===10?1:2):0,c=n===40?40:n-nc;
  while(r.length<c){var o=azar(P);if(o[0]===prev){o.push(o.shift())}o.forEach(function(p){if(r.length<c&&m[p].length)r.push([p,m[p].pop()])});prev=r[r.length-1][0]}
  if(nc){var q=azar([1,2]).slice(0,nc),s=Math.floor(r.length/(nc+1));q.forEach(function(x,k){r.splice(s*(k+1)+k,0,['comodin',x])})}return r}
function guarda(){try{localStorage.setItem(K,JSON.stringify({j:jug,m:num(),c:$('ba-com').checked}))}catch(e){}}
function num(){return +document.querySelector('input[name="ba-num"]:checked').value}
function nombre(j,k){return j.n||(jug.length>1?'Jugador '+(k+1):'')}
function filas(){$('ba-jug').innerHTML=jug.map(function(j,k){return '<li><label class="oculto" for="ba-n'+k+'">Nombre '+(k+1)+'</label><input type="text" id="ba-n'+k+'" data-k="'+k+'" maxlength="16" autocomplete="off" placeholder="'+'Nombre'+'" value="'+esc(j.n)+'"><label class="oculto" for="ba-v'+k+'">Versión</label><select id="ba-v'+k+'" data-k="'+k+'">'+V.map(function(v,x){return '<option value="'+x+'"'+(x===j.v?' selected':'')+'>'+v+'</option>'}).join('')+'</select>'+(k?'<button type="button" class="ba-quita" data-quita="'+k+'" aria-label="Quitar a '+esc(nombre(j,k))+'">×</button>':'')+'</li>'}).join('');$('ba-mas').hidden=jug.length>5}
function para(){clearInterval(tm);tm=0}
function reloj(s,et){var b=$('ba-reloj'),q=s;para();b.hidden=false;b.className='btn ba-reloj';b.textContent=et;b.onclick=function(){if(tm)return;q=s;b.classList.add('va');b.textContent=q+' s';tm=setInterval(function(){q--;if(q<=0){para();b.classList.remove('va');b.textContent='Hecho';try{navigator.vibrate&&navigator.vibrate(200)}catch(e){}}else b.textContent=q+' s'},1000)}}
function pon(){para();$('ba-reloj').hidden=true;var c=mano[i],p=c[0],n=c[1],im=$('ba-carta'),g=$('ba-giro');$('ba-cu').textContent='Carta '+(i+1)+' de '+mano.length;$('ba-ba').style.width=((i+1)/mano.length*100)+'%';
  im.src='baraja/'+p+'-'+dos(n)+'.webp';g.classList.remove('sale');void g.offsetWidth;g.classList.add('sale');
  var tit,sub,li='';if(p==='comodin'){im.alt=n===1?'Comodín: descansa':'Comodín: tú eliges';tit=n===1?'Comodín: descansa':'Comodín: tú eliges';sub=n===1?'Un minuto de descanso y un trago de agua.':(jug.length>1?'Elige quién repite su última carta.':'Elige tú el movimiento y haz cinco repeticiones.');if(n===1)reloj(60,'Contar el minuto')}
  else{var d=D.p[p];im.alt=(F[n]||n)+' de '+p;tit=(F[n]||n)+' de '+p;if(n===1){sub=d.as;reloj(d.l||p==='bastos'?10:20,d.l||p==='bastos'?'Contar 10 segundos':'Contar 20 segundos')}else{sub=n+(n===1?' repetición':' repeticiones')+(d.l?' con cada brazo':'');cuenta[p]=(cuenta[p]||0)+n}
    li=n===1&&p==='bastos'?(d.ia?'<li><img src="'+d.ia+'" alt="" width="720" height="720"><div><b>A la pata coja</b><p>Junto a una silla o a la encimera, con la mano cerca.</p></div></li>':''):jug.map(function(j,k){var v=d.v[j.v],q=nombre(j,k);return '<li>'+(v[2]?'<img src="'+v[2]+'" alt="" width="720" height="720">':'')+'<div>'+(q?'<small>'+esc(q)+'</small>':'')+'<b>'+v[0]+'</b><p>'+v[1]+'</p></div></li>'}).join('')}
  $('ba-tit').innerHTML='<b>'+tit+'</b>'+(p==='comodin'?'':'<span>'+D.p[p].m+'</span>');$('ba-sub').textContent=sub;$('ba-qu').innerHTML=li;$('ba-sig').textContent=i+1<mano.length?'Siguiente carta':'Terminar'}
function ver(q){['prep','juego','fin'].forEach(function(x){$('ba-'+x).hidden=x!==q})}
function alto(){var r=$('ba-mesa').getBoundingClientRect();if(r.top<60||r.top>innerHeight*.5)$('ba-mesa').scrollIntoView({block:'start'})}
function empieza(){mano=reparte(num(),$('ba-com').checked);i=0;cuenta={};t0=Date.now();guarda();ver('juego');pon();alto();$('ba-sig').focus({preventScroll:true});try{navigator.wakeLock&&navigator.wakeLock.request('screen').then(function(l){luz=l},function(){})}catch(e){}try{umami.track('Baraja: empezar',{cartas:num(),jugadores:jug.length})}catch(e){}}
function acaba(){para();if(luz){try{luz.release()}catch(e){}luz=null}var s=Math.round((Date.now()-t0)/1000),mi=Math.floor(s/60);ver('fin');var tot=0;$('ba-re').innerHTML=P.filter(function(p){return cuenta[p]}).map(function(p){tot+=cuenta[p];return '<li><img src="baraja/'+p+'-01.webp" alt="" width="480" height="720"><b>'+cuenta[p]+'</b><span>'+D.p[p].m.toLowerCase()+(D.p[p].l?', con cada brazo':'')+'</span></li>'}).join('');
  $('ba-tot').textContent=mano.length+' cartas en '+(mi?mi+' min'+(s%60?' '+s%60+' s':''):s+' s')+'.';$('ba-otra').focus({preventScroll:true});alto();ult={c:mano.length,r:tot,m:Math.max(1,Math.round(s/60))};try{umami.track('Baraja: terminar',{cartas:mano.length})}catch(e){}}
$('ba-jug').addEventListener('input',function(e){var k=e.target.dataset.k;if(k===undefined)return;if(e.target.tagName==='SELECT')jug[k].v=+e.target.value;else jug[k].n=e.target.value.replace(/\s+/g,' ').trim()});
$('ba-jug').addEventListener('click',function(e){var b=e.target.closest('[data-quita]');if(!b)return;jug.splice(+b.dataset.quita,1);filas();$('ba-mas').focus()});
$('ba-mas').addEventListener('click',function(){jug.push({n:'',v:0});filas();$('ba-n'+(jug.length-1)).focus()});
$('ba-va').addEventListener('click',empieza);$('ba-otra').addEventListener('click',empieza);
$('ba-sig').addEventListener('click',function(){if(i+1<mano.length){i++;pon()}else acaba()});$('ba-giro').addEventListener('click',function(){$('ba-sig').click()});
[].forEach.call(document.querySelectorAll('[data-ba-prep]'),function(b){b.addEventListener('click',function(){para();ver('prep')})});
$('ba-com2').addEventListener('click',function(){var t='He jugado una mano a la baraja FBE: '+ult.c+' cartas y '+ult.r+' repeticiones en casa. Cada palo es un movimiento y cada número, las repeticiones.',u='https://fuerzabasadaenevidencia.com/baraja',s=this.querySelector('span');if(navigator.share)navigator.share({text:t,url:u}).catch(function(){});else navigator.clipboard.writeText(t+' '+u).then(function(){s.textContent='Copiado';setTimeout(function(){s.textContent='Compartir'},2000)})});
try{var g=JSON.parse(localStorage.getItem(K)||'null');if(g&&g.j&&g.j.length){jug=g.j.slice(0,6).map(function(j){return{n:String(j.n||'').slice(0,16),v:[0,1,2].indexOf(j.v)<0?1:j.v}});var r=document.querySelector('input[name="ba-num"][value="'+g.m+'"]');if(r)r.checked=true;$('ba-com').checked=g.c!==false}}catch(e){}
filas();P.concat('comodin').forEach(function(p){(p==='comodin'?[1,2]:[]).forEach(function(n){new Image().src='baraja/'+p+'-'+dos(n)+'.webp'})});
})();'''.replace('__D__', json.dumps(_BA_DAT, ensure_ascii=False, separators=(',', ':')))
_BA_JG = f'''<div class="ba-mesa sube" id="ba-mesa">
  <div id="ba-prep"><div class="tool-form ba-form">
    <fieldset class="tool-campo"><legend>¿Quién juega?</legend><ul class="ba-jug" id="ba-jug"></ul><button type="button" class="enl ba-mas" id="ba-mas">Añadir a alguien</button><p class="ayuda-t">Cada uno, con su versión. La buena es la que en el 12 cuesta, pero aún te dejaría hacer dos más.</p></fieldset>
    {seg('ba-num', '¿Cuántas cartas?', [('10', '10'), ('20', '20'), ('40', 'Toda la baraja')], '10')}
    <label class="ba-check"><input type="checkbox" id="ba-com" checked><span>Con los comodines</span></label>
    <button type="button" class="btn ba-va" id="ba-va">Barajar y empezar</button></div>
    <div class="ba-mazo" aria-hidden="true"><img src="baraja/reverso.webp" alt="" width="480" height="720" loading="lazy" decoding="async"><img src="baraja/reverso.webp" alt="" width="480" height="720" loading="lazy" decoding="async"><img src="baraja/reverso.webp" alt="" width="480" height="720" loading="lazy" decoding="async"></div></div>
  <div id="ba-juego" hidden><div class="ba-arr"><span id="ba-cu">Carta 1 de 10</span><i class="ba-bar"><i id="ba-ba"></i></i><button type="button" class="enl" data-ba-prep>Dejarlo</button></div>
    <div class="ba-tab"><div class="ba-giro" id="ba-giro"><img id="ba-carta" src="baraja/reverso.webp" alt="" width="480" height="720"></div>
      <div class="ba-que"><div aria-live="polite"><p class="ba-tit" id="ba-tit"></p><p class="ba-sub" id="ba-sub"></p></div><button type="button" class="btn ba-reloj" id="ba-reloj" hidden></button><ul class="ba-qu" id="ba-qu"></ul><button type="button" class="btn claro ba-sig" id="ba-sig">Siguiente carta</button></div></div></div>
  <div id="ba-fin" hidden><h3>Mano terminada</h3><p id="ba-tot"></p><ul class="ba-re" id="ba-re"></ul><div class="ba-bt"><button type="button" class="btn claro" id="ba-otra">Otra mano</button><button type="button" class="copiar-t" id="ba-com2"><span>Compartir</span></button><button type="button" class="enl" data-ba-prep>Cambiar jugadores</button></div></div></div>'''
_BA_DES = 'Una baraja española para moverse en casa: cada palo es un movimiento y cada número, las repeticiones. Juégala en el móvil o imprímela.'
pagina(BAR, 'La baraja FBE', _BA_DES, 'La baraja FBE.', 'Cada palo es un movimiento y cada número, las repeticiones. Para jugar en casa, solo o con los tuyos.', f'''
<section id="jugar"><div class="in"><div class="entrada sube"><h2>Reparte y a moverse</h2><p>Necesitas una silla, una mesa firme y una garrafa de agua. Todos hacéis la misma carta, cada uno en su versión.</p></div>{_BA_JG}
  <p class="tool-aviso sube"><b>Antes, habla con tu médico</b> si has tenido caídas o mareos, dolor en el pecho, falta de aire con esfuerzos pequeños, una operación o un ingreso reciente, o dolor en una articulación que empeora al moverte. Si jugando notas algo de eso, paras y consultas.</p>
</div></section>
<section class="hoja" id="palos"><div class="in"><div class="entrada sube"><h2>Cuatro palos, cuatro movimientos</h2><p>Del 2 al 7, esas repeticiones. La sota vale 10; el caballo, 11, y el rey, 12. El as no se cuenta: se aguanta.</p></div>
  <div class="ba-palos">{"".join(_ba_palo(p) for p in _BAO)}</div>
  <div class="ba-com-s sube">{_ba_c("comodin", 1, "Comodín: descansa")}{_ba_c("comodin", 2, "Comodín: tú eliges")}<div><h3>Y dos comodines</h3><p><b>Descansa.</b> {_BA["comodines"][0]["texto"]}</p><p><b>Tú eliges.</b> {_BA["comodines"][1]["texto"]} Si juegas solo, eliges el movimiento y haces cinco.</p></div></div>
</div></section>
<section id="juegos"><div class="in"><div class="entrada sube"><h2>Tres maneras de jugar</h2><p>Sirve la baraja que tengas en casa. Si trae ochos y nueves, se quedan en la caja.</p></div>{_ba_esc("baraja-familia", "Una abuela saca una carta mientras su hija y su nieto hacen la sentadilla delante de una silla")}
  <ol class="ba-jue sube">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in _BA_JUE)}</ol>
</div></section>
<section class="hoja" id="imprimir"><div class="in dos ba-imp"><div class="sube"><div class="entrada"><h2>Imprímela y regálala</h2><p>Las 40 cartas, los dos comodines y tres cartas con las reglas, en cinco hojas. Lleva también el reverso y una faja para ponerle el nombre.</p></div>
    <ul class="marcas"><li>Mejor en cartulina de 160 a 200 gramos, al 100 % de tamaño</li><li>Se recorta por las líneas, con regla y cúter</li><li>Los ejercicios van escritos en las cartas: no hace falta el móvil</li></ul>
    <p class="ba-desc"><a class="btn claro" href="pdf/baraja-fbe.pdf" download data-umami-event="Descargar la baraja">Descargar para imprimir</a><small>PDF gratis, sin correo</small></p></div>
  <div class="sube">{_ba_esc("baraja-reyes", "Tres pares de zapatos en una ventana la noche de Reyes y, apoyada en uno, una baraja con un lazo dorado").replace(" sube", "") or '<div class="ba-abanico">' + "".join(_ba_c(p, n) for p, n in (("bastos", 11), ("oros", 1), ("copas", 10), ("espadas", 12))) + "</div>"}</div>
</div></section>
<section id="vale"><div class="in dos"><div class="sube"><div class="entrada"><h2>¿Esto vale como entrenamiento?</h2></div>{_ba_esc("baraja-solo", "Un hombre aguanta la posición alta de la flexión en su salón, con la baraja boca abajo delante de las manos").replace(" sube", "")}<div class="prosa ba-prosa">
    <p>Vale para empezar y para moverse juntos. Están los cuatro movimientos que más importan y se hace en el salón.</p>
    <p>Un plan necesita algo que una baraja no tiene: saber con qué peso hiciste la última vez y subirlo. Si con tu versión el 12 ya te sale hablando, pasa a la siguiente. Cuando la fuerte se quede corta, toca entrenar con cargas de verdad.</p></div>
    <p class="sec-enl"><b>El paso siguiente</b><a href="fuerza-45.html">Fuerza a partir de los 45</a><a href="hoja-nevera.html">Cuatro ejercicios, para la nevera</a><a href="test-silla.html">La prueba de la silla</a></p></div>
  <aside class="pegada ba-pinta sube"><h3>¿Te has fijado en el marco?</h3><p>Las líneas de arriba y de abajo tienen cortes: ninguno en oros, uno en copas, dos en espadas y tres en bastos. Se llama la pinta y está en las barajas españolas desde el siglo XVII. Sirve para saber el palo sin enseñar la carta. De ahí viene «conocer a alguien por la pinta».</p></aside>
</div></section>
{_bc_bloque(None)}
<script>{BA_JS}</script>''',
  cta='<div class="cta"><a class="btn claro" href="#jugar">Jugar</a><a class="enl" href="#imprimir">Imprimirla</a></div>' + datos(('40 cartas', 'y dos comodines'), ('4 palos', 'cuatro movimientos'), ('3 niveles', 'suave, normal y fuerte')),
  cierre_t=('¿Y si quieres un plan de verdad?', 'Uno a tu medida, revisado cada semana. Cuéntame tu caso en el formulario y te respondo yo.'), padre=('herramientas.html', 'Herramientas'))
# firma, datos para buscadores, imagen para compartir, buscador, mapa del sitio
FECHAS[BAR] = BAR_F
_h = open(f'{SAL}/{BAR}', encoding='utf-8').read(); _m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S)
_h = _h[:_m.end()] + firma(BAR) + _h[_m.end():]
_h = _h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'La baraja FBE', 'description': _BA_DES, 'url': WEB + BAR, 'image': f'{WEB}og/baraja.jpg', 'inLanguage': 'es', 'isAccessibleForFree': True, 'datePublished': BAR_F, 'dateModified': BAR_F, 'author': PERSONA,
    'mainEntity': {'@type': 'Game', 'name': 'La baraja FBE', 'description': _BA_DES, 'url': WEB + BAR, 'author': PERSONA},
    'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}}, ensure_ascii=False) + '</script></head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
_h, _k = re.subn(r'(<nav class="sigue".*?<a class="der" href=")[^"]*("><small>Siguiente</small><b>)[^<]*', r'\g<1>hoja-nevera.html\g<2>Hoja para la nevera', _h, count=1, flags=re.S); assert _k == 1
open(f'{SAL}/{BAR}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/baraja.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/baraja.jpg'] + [{'f': 'og/baraja.jpg', 't': 'La baraja FBE', 's': 'Cada palo, un movimiento. Cada número, las repeticiones. Para jugar en casa.', 'e': 'Gratis, para imprimir', 'i': 'web-baraja'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'La baraja FBE', 'u': BAR, 'd': _BA_DES, 'k': 'baraja cartas española juego jugar familia padres niños casa reyes regalo imprimir oros copas espadas bastos sota caballo rey siete y media', 'y': 'Herramienta'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [BAR]
# desde donde se llega
_parchea('aprende.html', '<a href="novedades.html">Novedades</a>', f'<a href="{BAR}">La baraja FBE</a><a href="novedades.html">Novedades</a>')
print('baraja: dibujos', len(os.listdir('baraja/dibujos')) if os.path.isdir('baraja/dibujos') else 0, 'de 22 · ejercicios', sum(os.path.exists(f'web-img/{_ba_nom(p, i)}.webp') for p in _BAO for i in range(3)), 'de 12')
