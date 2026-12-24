# ===== «La gran prueba de la silla» (24/12/2026): gran-prueba-silla.html =====
# Pieza 1 de «Febrero de 28 días». Pelayo dio el OK a guardar datos anonimos el 24/12/2026, 13:17 («Ok a todo sí»). Estreno previsto: 11/1/2027.
# OCULTA mientras GS_PUBLICA sea False: noindex, sin enlaces, fuera del buscador, del mapa del sitio y de Novedades. No encender sin su OK.
# Los datos: tramo de edad, sexo, provincia y segundos (y el mes, y si conto la camara). Los recibe la funcion conector/funciones/silla.mjs (Netlify, rama «conector»).
# Las imagenes entran solas si estan en web-img/ (web-gran-prueba-silla, gs-*, pv-NN-*). Prefijo gs-, mas las piezas ep- de padres.py. Estilos al final de equi.css. Prueba: pruebas/gran-silla.mjs.
GS = 'gran-prueba-silla.html'; GS_F = '2027-01-11'; GS_PUBLICA = os.environ.get('FBE_GRAN_SILLA') == '1'
_PV = json.load(open('silla/provincias.json', encoding='utf-8')); _gs_i = _ep_i
_GS_ED = [(18, '18 a 29'), (30, '30 a 39'), (40, '40 a 49'), (50, '50 a 59'), (60, '60 a 69'), (70, '70 a 79'), (80, '80 o más')]
_GS_MIN = 10  # con cuantas respuestas enciende su silla una provincia
_GS_GR = re.search(r'var PC=\[.*?\]\]\};', CAM_JS, re.S).group(0)  # percentiles de Grgic 2025, los mismos que usa la silla con la camara
_gs_nom = lambda t: _ud.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
_GS_OP = ''.join(f'<option value="{i}">{_PV[i - 1][1]}</option>' for i in sorted(range(1, 53), key=lambda i: _gs_nom(_PV[i - 1][1])))
_GS_DES = 'Levántate cinco veces de una silla y apunta los segundos: mira dónde quedas entre la gente de tu edad y enciende la silla de tu provincia. Sin nombre y sin correo.'
_GS_PASOS = [('La silla, contra la pared', 'Firme y sin brazos.', 'gs-paso-1'), ('Brazos cruzados', 'Una mano en cada hombro.', 'gs-paso-2'), ('Arriba del todo', 'Con las rodillas estiradas.', 'gs-paso-3'), ('Y siéntate', 'Frenando, sin dejarte caer.', 'gs-paso-4'), ('Alguien al lado', 'Con el cronómetro en la mano.', 'gs-paso-5'), ('Cinco veces', 'Acaba al ponerte de pie la quinta.', 'gs-paso-6')]
_GS_NO = [('Empujar con las manos', 'gs-fallo-manos'), ('Quedarse a medias', 'gs-fallo-medias'), ('Dejarse caer', 'gs-fallo-caer'), ('Los pies en el aire', 'gs-fallo-pies')]
_GS_SI = [('Esta, sí', 'gs-silla-si', 1), ('Con ruedas, no', 'gs-silla-ruedas', 0), ('El sofá, no', 'gs-silla-sofa', 0), ('Un taburete, no', 'gs-silla-taburete', 0), ('Plegable, no', 'gs-silla-plegable', 0)]
_GS_IM = {k: _gs_i(k) for k in ['gs-gracias', 'gs-pocas', 'gs-reto'] + [f'gs-res-{x}' for x in ('cohete', 'muelle', 'firme', 'tranquila', 'brote')] + [f'gs-edad-{e}-{s}' for e, _t in _GS_ED for s in ('mujer', 'hombre')]}
_GS_PI = [_gs_i(n) for n, _t in _PV]
_GS_RT = [('En la sobremesa', 'Después de comer, por turnos.', 'gs-escena-familia', 'Hoy, después de comer, todos a la silla. Cinco veces, brazos cruzados y con cronómetro:'), ('Con las amigas', 'La que tarde más, invita.', 'gs-escena-amigas', 'Chicas, reto: cinco levantadas de la silla con los brazos cruzados. La que tarde más, invita:'), ('En la oficina', 'Vale la de la sala de reuniones, si no tiene ruedas.', 'gs-escena-oficina', 'Reto para el descanso: cinco levantadas de una silla sin ruedas y con los brazos cruzados:'),
          ('En pareja', 'A la vez, frente a frente.', 'gs-escena-pareja', '¿Quién de los dos se levanta antes cinco veces de la silla? Esta noche lo vemos:'), ('En el gimnasio', 'Con los de la sentadilla.', 'gs-escena-gimnasio', 'Mucha sentadilla, pero ¿cuánto tardas en levantarte cinco veces de una silla?'), ('En la consulta', 'Un minuto, sin material.', 'gs-escena-consulta', 'Prueba de cinco levantadas, con cronómetro y valores por edad para enseñárselos al paciente:'), ('En clase', 'Para hacerla, sí. Para sumar el tiempo, hay que tener 18.', 'gs-escena-clase', 'Para clase: cinco levantadas de la silla con cronómetro. Los menores la pueden hacer, sin sumar el resultado:')]
def _gs_rt(t, d, im, m): h = _ep_foto(im, 'ep-ci'); u = _uq('https://wa.me/?text=', m + ' ' + WEB + GS[:-5]); return f'<li>{h}<h3>{t}</h3><p>{d}</p><a class="enl" href="{u}" target="_blank" rel="noopener">Mandar el reto<span class="oculto">: {t.lower()}</span></a></li>'
def _uq(a, b): from urllib.parse import quote; return a + quote(b, safe='')
def _gs_pie(t, im, c=''): h = ilus(im, 'gs-im'); return f'<li class="{c}">{h}<b>{t}</b></li>' if h else f'<li class="{c} sin"><b>{t}</b></li>'
GS_JS = r'''(function(){var $=function(i){return document.getElementById(i)},API='https://conector.fuerzabasadaenevidencia.com/silla',K='fbe-gran-silla',W='https://fuerzabasadaenevidencia.com/gran-prueba-silla',MIN=__MIN__,PV=__PV__,PI=__PI__,IM=__IM__,TR=__TR__,F=$('gs-form'),cam=0,datos=null,ultimo=null,copia='';
__GR__
function f1(x){return fmt(x,x%1?1:0)}
function edad(){var e=parseInt($('gs-edad').value,10);return e>=18&&e<=110?e:0}
function tramo(e){var k=0;TR.forEach(function(t,i){if(e>=t[0])k=i});return k}
function sexo(){return(F.querySelector('input[name="gs-x"]:checked')||{}).value}
function seg(){var s=parseFloat(String($('gs-s').value).replace(',','.'));return s>=3&&s<=90?Math.round(s*10)/10:0}
function img(k){return IM[k]?'<img src="'+IM[k]+'" alt="" decoding="async">':''}
function guardado(){try{return JSON.parse(localStorage.getItem(K)||'null')}catch(e){return null}}
/* ---- cronometro ---- */
var ac=null,t0=0,reloj=0,cu=0;function pita(f,d){try{ac=ac||new(window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();var o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime;o.frequency.value=f;o.connect(g);g.connect(ac.destination);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.4,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.start(t);o.stop(t+d+.03)}catch(e){}}
var B=$('gs-b'),N=$('gs-n'),H=$('gs-h');
function para(){clearInterval(reloj);clearTimeout(cu);reloj=cu=t0=0}
B.addEventListener('click',function(){
  if(cu){para();N.textContent='0,0';B.textContent='Empezar';H.textContent='Parado. Cuando queráis.';return}
  if(t0){var s=Math.round((performance.now()-t0)/100)/10;para();pita(1320,.5);N.textContent=fmt(s,1);B.textContent='Repetir';if(s<3){H.textContent='Eso es demasiado rápido: son cinco veces, de pie del todo. Prueba otra vez.';return}cam=0;$('gs-s').value=s;H.textContent='Hecho. Ahora, tu edad y tu provincia.';pinta();return}
  var c=3;H.textContent='Preparado. Al pitido largo, arriba.';B.textContent='Parar';N.textContent=c;pita(660,.12);(function va(){cu=setTimeout(function(){c--;if(c){N.textContent=c;pita(660,.12);va()}else{cu=0;t0=performance.now();pita(1100,.45);B.textContent='¡De pie la quinta!';H.textContent='Púlsalo al quedar de pie la quinta vez.';reloj=setInterval(function(){var s=(performance.now()-t0)/1000;N.textContent=fmt(s,1);if(s>90){para();B.textContent='Empezar';H.textContent='Ha pasado minuto y medio. Descansa y, si quieres, repite.'}},100)}},1000)})()});
/* ---- resultado: se calcula aqui, sin mandar nada ---- */
function pinta(){var s=seg(),e=edad(),x=sexo(),R=$('gs-res'),listo=s&&e&&x!=null;$('gs-falta').hidden=!!listo;$('gs-manda').hidden=!listo;R.hidden=!(s&&e);if(!s||!e){$('gs-falta').textContent=!s?'Falta el tiempo: haz la prueba o escríbelo.':'Falta tu edad.';copia='';return}
  if(!listo)$('gs-falta').textContent='Falta el sexo. Puedes decir que prefieres no contestar.';
  var im,tit,tx,q='',cur=$('gs-cur');cur.hidden=true;R.classList.remove('z-alto','z-medio','z-bajo');
  if(e>=50&&x){var i=0;ED.forEach(function(a,j){if(e>=a)i=j});var fila=GR[x][i],pc=0,g=(x==='m'?'las mujeres':'los hombres')+' de '+(ED[i]===90?'90 años o más':ED[i]+' a '+(ED[i]+4)+' años');PC.forEach(function(p,j){if(s<=fila[j])pc=p});
    q=(pc>=95?'Estás entre el 5 % más rápido de ':pc>=5?'Eres igual o más rápido que el '+pc+' % de ':'Estás entre el 5 % más lento de ')+g+'. La mitad de su grupo baja de '+fila[5]+' segundos.';
    if(pc>=80){im='cohete';tit='Silla cohete'}else if(pc>=60){im='muelle';tit='Silla muelle'}else if(pc>=40){im='firme';tit='Silla firme'}else{im='tranquila';tit='Silla tranquila'}
    window.fbeCurva(cur,{x:ED.map(function(a){return a+2}),lo:GR[x].map(function(f){return f[8]}),me:GR[x].map(function(f){return f[5]}),al:GR[x].map(function(f){return f[2]}),px:e,py:s,min:4,max:Math.max(22,s+1),ud:'s',cortes:[[12,'12 s'],[15,'15 s']],et:'Tu tiempo frente a '+g,pie:'Más abajo, más rápido.'});cur.hidden=false}
  else if(e<50){tit=f1(s)+' segundos';q='Por debajo de los 50 no hay una referencia parecida con la que compararte. Por eso hace falta tu tiempo: la tabla la hacemos entre todos.'}
  else{tit=f1(s)+' segundos';q='Si me dices el sexo, te comparo con la gente de tu edad.'}
  if(s>15){R.classList.add('z-bajo');im='brote';tit='Silla que rebrota';tx=q+' Pasar de 15 segundos es la señal de fuerza baja del consenso europeo de sarcopenia. Es una prueba de cribado, no un diagnóstico: coméntalo en tu próxima consulta. Las piernas ganan fuerza a cualquier edad.'}
  else if(s>=12){R.classList.add('z-medio');tx=q+' La guía europea de medicina interna de 2026 pone la sospecha en 12 segundos. No es un diagnóstico: es un buen momento para ponerse con la fuerza de piernas.'}
  else{R.classList.add('z-alto');tx=q}
  var k=im?'gs-res-'+im:'gs-edad-'+TR[tramo(e)][0]+'-'+(x==='h'?'hombre':'mujer');$('gs-ri').innerHTML=img(k)||img('gs-res-firme');$('gs-rn').textContent=fmt(s,1);$('gs-rt').textContent=tit;$('gs-rx').textContent=tx;
  copia='He tardado '+f1(s)+' segundos en levantarme cinco veces de una silla, con los brazos cruzados. ¿Y tú? Es un minuto: '+W;
  $('gs-wa').href='https://wa.me/?text='+encodeURIComponent(copia);$('gs-pa').href='https://wa.me/?text='+encodeURIComponent('¿Cuánto tardáis en levantaros cinco veces de una silla, con los brazos cruzados? Yo, '+f1(s)+' segundos. Hacedla con alguien al lado: '+W);}
['input','change'].forEach(function(v){F.addEventListener(v,function(ev){if(ev.target.id==='gs-s')cam=0;pinta()})});F.addEventListener('submit',function(e){e.preventDefault()});
$('gs-co').addEventListener('click',function(){copiar(this,copia)});
/* ---- mandar: solo al pulsar el boton ---- */
$('gs-ok').addEventListener('click',function(){var s=seg(),e=edad(),x=sexo(),b=this;if(!s||!e||x==null||b.disabled)return;var p=+$('gs-p').value||0,g=guardado(),c={e:tramo(e),x:x,p:p,s:s,c:cam};if($('gs-web').value)c.web=$('gs-web').value;
  if(g&&g.e===c.e&&g.x===x&&g.f){var d=Math.round((Date.now()-g.f)/864e5);if(d>=21&&d<=400)c.a={s:g.s,d:d}}
  b.disabled=true;b.textContent='Sumando…';$('gs-mal').hidden=true;
  fetch(API,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(c)}).then(function(r){if(!r.ok)throw r.status;return r.json()}).then(function(j){if(!g||c.a||g.e!==c.e||g.x!==x){try{localStorage.setItem(K,JSON.stringify({s:s,e:c.e,x:x,p:p,f:Date.now()}))}catch(z){}}ultimo=p;gracias(j,p,c.a);album(j);try{umami.track('Gran silla: sumar')}catch(z){}}).catch(function(r){b.disabled=false;b.textContent='Sumar mi resultado';$('gs-mal').hidden=false;$('gs-mal').textContent=r===429?'Muchas respuestas seguidas desde el mismo sitio. Espera un minuto y vuelve a pulsar.':'No se ha podido mandar. Mira la conexión y vuelve a pulsar: tu resultado sigue aquí.'})});
function gracias(j,p,a){var n=p?j.p[p]:0,t='';if(p)t=n<MIN?'Ya sois '+n+' en '+PV[p-1]+'. '+(MIN-n===1?'Falta una':'Faltan '+(MIN-n))+' para encender su silla.':n===MIN?'Con la tuya se enciende la silla de '+PV[p-1]+'.':'Ya sois '+n+' en '+PV[p-1]+'.';if(a)t=(seg()<a.s?'Hace '+a.d+' días tardaste '+f1(a.s)+' segundos: '+f1(Math.round((a.s-seg())*10)/10)+' menos. ':'La otra vez, hace '+a.d+' días, tardaste '+f1(a.s)+' segundos. ')+t;
  $('gs-gi').innerHTML=img('gs-gracias');$('gs-gt').textContent=t||'Tu tiempo ya cuenta.';$('gs-manda').hidden=true;$('gs-gr').hidden=false;$('gs-gr').focus({preventScroll:true});$('gs-gr').scrollIntoView({block:'nearest'})}
$('gs-otra').addEventListener('click',function(){cam=0;$('gs-s').value='';$('gs-edad').value='';[].forEach.call(F.querySelectorAll('input[name="gs-x"]'),function(i){i.checked=false});$('gs-gr').hidden=true;$('gs-ok').disabled=false;$('gs-ok').textContent='Sumar mi resultado';N.textContent='0,0';B.textContent='Empezar';H.textContent='Con alguien al lado. Y que el botón lo pulse esa persona.';pinta();$('gs-crono').scrollIntoView({block:'center'})});
/* ---- el album de las 52 sillas ---- */
function album(j){datos=j;var L=$('gs-al').children,enc=0;[].forEach.call(L,function(li){var i=+li.dataset.p,n=j.p[i]||0,y=n>=MIN;li.classList.toggle('si',y);li.classList.toggle('tuya',ultimo===i);if(y)enc++;li.querySelector('small').textContent=y?fmt(n):n?(MIN-n===1?'falta 1':'faltan '+(MIN-n)):'faltan '+MIN});
  $('gs-cu').textContent=j.n>=100?fmt(j.n)+' personas ya se han levantado. '+(enc===52?'Las 52 sillas están encendidas.':enc===1?'Hay una silla encendida.':'Hay '+enc+' sillas encendidas de 52.'):enc?'Hay '+(enc===1?'una silla encendida':enc+' sillas encendidas')+' de 52. Acabamos de empezar.':'Acabamos de empezar. Enciende la de tu provincia.';
  $('gs-poc').hidden=enc>0;var G=[],t='';['m','h'].forEach(function(x){TR.forEach(function(r,i){var g=j.g[i+x];if(g)G.push([x,r[1],g])})});$('gs-med').hidden=!G.length;if(G.length){var mx=Math.max.apply(null,G.map(function(g){return g[2].m}).concat(15));G.forEach(function(g){t+='<li><span>'+(g[0]==='m'?'Mujeres':'Hombres')+', '+g[1]+'</span><i style="--w:'+Math.round(g[2].m/mx*100)+'%"></i><b>'+fmt(g[2].m,1)+' s</b><small>'+fmt(g[2].n)+' respuestas</small></li>'});$('gs-ml').innerHTML=t}}
$('gs-al').addEventListener('click',function(e){var li=e.target.closest('li');if(!li)return;$('gs-p').value=li.dataset.p;$('prueba').scrollIntoView();pinta()});
fetch(API).then(function(r){if(!r.ok)throw 0;return r.json()}).then(album).catch(function(){$('gs-cu').textContent='Ahora mismo no puedo leer el recuento. La prueba funciona igual.'});
/* ---- si viene de la camara, trae el tiempo ---- */
var h=location.hash.match(/[#&]t=(\d+(?:\.\d)?)/);if(h){cam=1;$('gs-s').value=h[1];N.textContent=fmt(+h[1],1);H.textContent='Contado por la cámara. Ahora, tu edad y tu provincia.';try{history.replaceState(null,'',location.pathname)}catch(e){}setTimeout(function(){$('gs-datos').scrollIntoView({block:'center'})},300)}
var g0=guardado();if(g0){var d0=Math.round((Date.now()-g0.f)/864e5);$('gs-ya').hidden=false;$('gs-ya').textContent=d0>=21?'La última vez, hace '+d0+' días, tardaste '+f1(g0.s)+' segundos. A ver hoy.':'Ya sumaste tu tiempo ('+f1(g0.s)+' segundos). Ahora le toca a otra persona.'}
pinta()})();'''
pagina(GS, 'La gran prueba de la silla', _GS_DES, 'La gran prueba de la silla.', 'Cinco veces, arriba y abajo. Mira dónde quedas entre la gente de tu edad y enciende la silla de tu provincia.', f'''
<section id="prueba"><div class="in"><div class="entrada sube"><h2>Hazla ahora</h2><p>Un minuto, una silla y alguien al lado.</p></div>
  <ol class="ep-como gs-pasos">{"".join(f'<li class="sube">{_ep_foto(im, "ep-ci")}<h3>{a}</h3><p>{b}</p></li>' for a, b, im in _GS_PASOS)}</ol>
  <p class="ep-avi gs-seg"><b>No la hagas</b> con mareo, con dolor o después de una caída reciente. Si no puedes levantarte sin las manos, no insistas: coméntalo con tu médico.</p>
  <form id="gs-form" class="ep-form gs-form" autocomplete="off">
    <p class="ep-n" id="gs-ya" hidden></p>
    <div class="ep-b gs-cr" id="gs-crono"><h3>El tiempo</h3><p class="gs-num"><b id="gs-n" role="timer">0,0</b><span>segundos</span></p><button type="button" class="btn" id="gs-b">Empezar</button><p class="ep-n" id="gs-h" role="status">Con alguien al lado. Y que el botón lo pulse esa persona.</p>
      <div class="gs-op"><a class="enl" href="silla-camara.html#k5-gran">Prefiero que la cuente la cámara</a><div class="ep-c"><label for="gs-s">O escribe el tiempo, en segundos</label><input type="text" inputmode="decimal" id="gs-s" maxlength="5" placeholder="9,4"></div></div></div>
    <div class="ep-b" id="gs-datos"><h3>De quién es</h3><div class="ep-cs"><div class="ep-c"><label for="gs-edad">Edad</label><input type="text" inputmode="numeric" id="gs-edad" maxlength="3"></div><div class="ep-c"><label for="gs-p">Provincia donde vive</label><select id="gs-p"><option value="0">Prefiero no decirlo, o fuera de España</option>{_GS_OP}</select></div></div>
      <p class="ep-l">Sexo</p><div class="ep-dos">{"".join(f'<label class="ep-o"><input type="radio" name="gs-x" value="{v}"><span>{t}</span></label>' for v, t in (("m", "Mujer"), ("h", "Hombre"), ("", "Prefiero no decirlo")))}</div>
      <input type="text" id="gs-web" class="gs-web" tabindex="-1" autocomplete="off" aria-hidden="true"></div>
    <div class="ep-b gs-res" id="gs-res" aria-live="polite" hidden><div class="gs-ri" id="gs-ri"></div><div><p class="gs-num"><b id="gs-rn"></b><span>segundos</span></p><h3 id="gs-rt"></h3><p id="gs-rx"></p><div class="cur" id="gs-cur" hidden></div>
      <div class="gs-comp"><a class="btn" id="gs-wa" href="#" target="_blank" rel="noopener">Retar a alguien</a><a class="enl" id="gs-pa" href="#" target="_blank" rel="noopener">Retar a mis padres</a><button type="button" class="copiar-t" id="gs-co"><span>Copiar</span></button></div></div></div>
    <p class="ep-n" id="gs-falta"></p>
    <div class="ep-fin" id="gs-manda" hidden><p class="ep-res"><b>¿Lo sumamos?</b></p><p>Guardo cuatro datos: el tramo de edad, el sexo, la provincia y los segundos. Ni nombre, ni correo, ni vídeo.</p><div class="ep-bt"><button type="button" class="btn claro" id="gs-ok">Sumar mi resultado</button></div><p class="ep-mal" id="gs-mal" role="alert" hidden></p><small>No puedo saber de quién es cada respuesta. Por eso, una vez sumada, tampoco puedo encontrarla para borrarla.</small></div>
    <div class="ep-fin gs-gr" id="gs-gr" tabindex="-1" hidden><div id="gs-gi"></div><p class="ep-res"><b>Sumado. Gracias.</b></p><p id="gs-gt"></p><div class="ep-bt"><button type="button" class="btn claro" id="gs-otra">Ahora, otra persona</button><a class="enl" href="#sillas">Ver las 52 sillas</a></div></div>
  </form>
</div></section>
<section class="hoja" id="sillas"><div class="in"><div class="gs-rcab sube"><div class="entrada"><h2>Las 52 sillas</h2><p>Cada provincia enciende la suya con {_GS_MIN} respuestas.</p></div>{_ep_foto("pv-todas", "ep-esc")}</div>
  <div class="gs-cl">{(lambda x: f'<img class="f28-lb" src="{x}" alt="" width="512" height="512" loading="lazy" decoding="async">' if x else "")(_ep_i("lobo-28-viaje"))}<p class="gs-cu" id="gs-cu" role="status">Leyendo el recuento…</p></div><div class="gs-poc" id="gs-poc" hidden>{_ep_foto("gs-pocas", "ep-esc")}</div>
  <ul class="gs-al" id="gs-al">{"".join(f'<li data-p="{i}">{(f"<img src={chr(34)}{_GS_PI[i - 1]}{chr(34)} alt={chr(34)}{chr(34)} width={chr(34)}480{chr(34)} height={chr(34)}600{chr(34)} loading={chr(34)}lazy{chr(34)} decoding={chr(34)}async{chr(34)}>") if _GS_PI[i - 1] else f"<i>{ico(chr(114)+chr(101)+chr(108)+chr(111)+chr(106))}</i>"}<b>{_PV[i - 1][1]}</b><small></small></li>' for i in sorted(range(1, 53), key=lambda i: _gs_nom(_PV[i - 1][1])))}</ul>
  <div class="gs-med" id="gs-med" hidden><h3>Lo que va saliendo</h3><p>El tiempo del medio de cada grupo, cuando pasa de 30 respuestas.</p><ul id="gs-ml"></ul></div>
</div></section>
<section id="reto"><div class="in"><div class="gs-rcab sube"><div class="entrada"><h2>¿A quién retas?</h2><p>Se manda por WhatsApp, con el mensaje ya escrito.</p></div>{_ep_foto("gs-reto", "ep-esc")}</div>
  <ul class="gs-ret" tabindex="0" aria-label="Retos para mandar">{"".join(_gs_rt(*x) for x in _GS_RT)}</ul>
</div></section>
<section class="hoja" id="vale"><div class="in"><div class="entrada sube"><h2>Para que valga</h2></div>
  <div class="gs-dos"><div class="sube"><h3>Así no cuenta</h3><ul class="gs-no">{"".join(_gs_pie(t, im) for t, im in _GS_NO)}</ul></div><div class="sube"><h3>Qué silla</h3><ul class="gs-no">{"".join(_gs_pie(t, im, "ok" if v else "") for t, im, v in _GS_SI)}</ul></div></div>
</div></section>
<section id="cuentas"><div class="in dos"><div class="sube"><div class="entrada"><h2>Lo que es, y lo que no</h2></div>
  <ul class="ay-lista"><li><b>No es una encuesta de España.</b> Participa quien quiere, y quien quiere suele estar más en forma. Los datos sirven para mirar, no para decir «los españoles tardan tanto».</li><li><b>No es un diagnóstico.</b> El consenso europeo de sarcopenia habla de fuerza baja por encima de 15 segundos. La guía europea de medicina interna de 2026 sospecha desde 12.</li><li><b>Cada uno se cronometra en su casa.</b> Ya se ha hecho antes: en un estudio de la Sociedad Americana contra el Cáncer se midieron así 1.851 personas, con otra prueba de silla.</li><li><b>Las respuestas imposibles se descartan.</b> Y no enseño el tiempo de un grupo hasta que pasa de 30.</li></ul></div>
  <div class="sube"><div class="prosa"><h3>Con quién te comparo</h3><p>A partir de los 50, con 45.470 europeos, España incluida, medidos igual que aquí. Por debajo de esa edad no hay nada parecido.</p></div>{_ep_foto("gs-informe", "ep-esc gs-inf")}<div class="prosa"><h3>Qué hago con esto</h3><p>Contarlo aquí, cuando haya bastantes respuestas. Y si las tuyas bajan de una vez a otra, mejor.</p></div>
  <p class="sec-enl"><b>Para que baje el tiempo</b><a href="entrena-con-tus-padres.html">Entrena con tus padres</a><a href="fuerza-45.html">Fuerza a partir de los 45</a><a href="guia-fuerza-segun-nivel/">Fuerza según tu nivel</a></p>
  <details class="fuentes-d"><summary>Fuentes</summary><ul class="refs"><li>Grgic J y cols. Reference values for the five-times-sit-to-stand test: a pooled analysis including 45,470 participants from 14 countries. GeroScience. 2025.</li><li>Cruz-Jentoft AJ y cols. EWGSOP2. <a href="https://doi.org/10.1093/ageing/afy169" rel="noopener">Age Ageing. 2019;48(1):16-31</a>.</li><li>Bernabeu-Wittel M y cols. Guía EFIM de sarcopenia. <a href="https://doi.org/10.1016/j.ejim.2026.107121" rel="noopener">Eur J Intern Med. 2026</a>.</li><li>Prueba de la silla hecha en casa, 1.851 personas. <a href="https://doi.org/10.1371/journal.pone.0260332" rel="noopener">PLoS One. 2021</a>.</li></ul></details></div>
</div></section>
{_bc_bloque(None)}
<script>{STEP_JS}{CURVA_JS}</script><script>{GS_JS.replace("__MIN__", str(_GS_MIN)).replace("__PV__", json.dumps([t for _n, t in _PV], ensure_ascii=False)).replace("__PI__", "0").replace("__IM__", json.dumps({k: v for k, v in _GS_IM.items() if v}, separators=(",", ":"))).replace("__TR__", json.dumps([[a, b] for a, b in _GS_ED])).replace("__GR__", _GS_GR)}</script>''',
  cta='<div class="cta"><a class="btn claro" href="#prueba">Hacer la prueba</a><a class="enl" href="#sillas">Las 52 sillas</a></div>' + datos(('5 veces', 'levantarse y sentarse'), ('1 minuto', 'y una silla'), ('4 datos', 'sin nombre ni correo')),
  cierre_t=('¿Y si quieres que el tiempo baje?', 'Con un plan a tu medida, revisado cada semana. Cuéntame tu caso en el formulario y te respondo yo.'), padre=('herramientas.html', 'Herramientas'), extra='' if GS_PUBLICA else '<meta name="robots" content="noindex">')
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/gran-prueba-silla.jpg'] + [{'f': 'og/gran-prueba-silla.jpg', 't': 'La gran prueba de la silla', 's': '¿Cuánto tardas en levantarte cinco veces? Enciende la silla de tu provincia.', 'e': 'Un minuto', 'i': 'gs-cab-monumento'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_h = open(f'{SAL}/{GS}', encoding='utf-8').read(); _a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
_h = _h.replace(_a, f'<meta property="og:image" content="{WEB}og/gran-prueba-silla.jpg">')
if GS_PUBLICA:
    FECHAS[GS] = GS_F; _m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S); _h = _h[:_m.end()] + firma(GS) + _h[_m.end():]
    _ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'La gran prueba de la silla', 'u': GS, 'd': _GS_DES, 'k': 'silla cinco levantadas segundos provincia españa reto padres piernas sarcopenia mapa', 'y': 'Herramienta'}); open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
    _parchea('privacidad.html', '<h2>Entrena con tus padres</h2>', '<h2>La gran prueba de la silla</h2>\n<p>Si sumas tu resultado, guardo cuatro datos: tramo de edad, sexo, provincia y segundos. También el mes y si lo contó la cámara. Ni nombre, ni correo, ni vídeo, ni la dirección de tu conexión. No puedo saber de quién es cada respuesta, y por eso tampoco puedo buscarla para borrarla. Los recibe Netlify, donde está alojado el recuento.</p>\n<h2>Entrena con tus padres</h2>')
    SEC_PAGS += [GS]; _parchea('herramientas.html', '<div class="herr-mas sube"><h2 class="herr-mas-t">', f'<p class="sec-enl sube"><b>Entre todos</b><a href="{GS}">La gran prueba de la silla</a></p><div class="herr-mas sube"><h2 class="herr-mas-t">')
    _parchea('aprende.html', '<a href="entrena-con-tus-padres.html">', f'<a href="{GS}">La gran prueba de la silla</a><a href="entrena-con-tus-padres.html">')
open(f'{SAL}/{GS}', 'w', encoding='utf-8').write(_h)
print('gran silla:', 'publica' if GS_PUBLICA else 'oculta', '· escenas', sum(bool(v) for v in _GS_IM.values()), 'de', len(_GS_IM), '· provincias', sum(bool(x) for x in _GS_PI), 'de 52')
