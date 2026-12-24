# Quinta tanda de herramientas (21/12/2026): la prueba de la silla con la cámara. La ejecuta herramientas.py después de herramientas4.py.
# 20. Cinco levantadas de la silla, contadas por la cámara. El detector de postura (MediaPipe Pose, licencia Apache 2.0) está en
# /postura y se carga de la propia web solo al pulsar «Abrir la cámara»: el vídeo no se guarda ni sale del móvil.
# Tiempo: del pitido a quedar de pie la quinta vez, como en el test SPPB. Cortes: 12 s (guía EFIM 2026) y más de 15 s (EWGSOP2, 2019).
# Cómo cuenta: r = (altura de la rodilla - altura de la cadera) / largo del tronco. Sentado está cerca de 0 y de pie, de 0,8. Se calibra
# con cada persona durante la cuenta atrás. Sirve de lado y de frente. La lógica está en window.fbeSilla y la prueba la usa sin cámara.
I.update({
    'camara': '<rect x="3" y="6.5" width="13" height="11" rx="2.5"/><path d="M16 10.5l5-3v9l-5-3z"/><circle cx="9.5" cy="12" r="2.2"/>',
})
CAM_FORM = f'''
<details class="tool-como" open><summary>Cómo se hace</summary><ol>
  <li>Una silla sin brazos, pegada a la pared.</li>
  <li>El móvil en vertical, apoyado a la altura de la silla y a unos dos o tres metros. Mejor de lado, y que se te vea entero.</li>
  <li>Siéntate con los brazos cruzados sobre el pecho. Cuando te vea quieto, cuenta tres y pita.</li>
  <li>Levántate del todo y siéntate, cinco veces, lo más rápido que puedas con seguridad. El tiempo se para al quedar de pie la quinta vez.</li>
</ol><p class="tool-aviso">No la hagas con mareo, con dolor o después de una caída reciente. Mejor con alguien al lado.</p></details>
<div class="cam" id="k5-cam" data-e="cerrada">
  <video id="k5-v" playsinline muted hidden></video><canvas id="k5-c" aria-hidden="true" hidden></canvas>
  <div class="cam-ini" id="k5-ini"><i class="ic">{ico("camara")}</i><p>La cámara cuenta por ti. El vídeo se analiza aquí, en tu móvil: ni se guarda ni se envía.</p>
    <button type="button" class="btn" id="k5-abre">Abrir la cámara</button><small>La primera vez descarga unos 8 MB.</small></div>
  <div class="cam-hud" id="k5-hud" hidden><b id="k5-n">0</b><span id="k5-t">0,0 s</span></div>
  <p class="cam-msg" id="k5-msg" aria-live="polite" hidden></p>
</div>
<div class="cam-bots" id="k5-bots" hidden><button type="button" class="crono-mas" id="k5-gira">Cambiar de cámara</button><button type="button" class="crono-mas" id="k5-otra" hidden>Repetir</button><button type="button" class="crono-mas" id="k5-cierra">Cerrar la cámara</button></div>
<div class="tool-fila">{campo_num("k5-edad", "Edad", 60, 18, 105, 1, ud="años")}{seg("k5-sexo", "Sexo", [("m", "Mujer"), ("h", "Hombre")], "m")}</div>
<label class="cam-voz"><input type="checkbox" id="k5-voz" checked> Que me lo diga en voz alta</label>
<details class="tool-como"><summary>Sin cámara: cronómetro a mano</summary><p>Pulsa al empezar y otra vez al quedar de pie la quinta.</p><div class="crono-bots"><button type="button" class="btn" id="k5-man">Empezar</button></div>
{campo_num("k5-s", "O escribe el tiempo", "", 1, 120, 0.1, "Del «ya» hasta quedar de pie la quinta vez.", ud="s")}</details>'''
CAM_RES = f'''<p class="tool-et">Cinco levantadas</p>
<div class="res-grande"><b id="k5-r">–</b><span>segundos</span></div>
<p class="res-veredicto" id="k5-tit">Abre la cámara o usa el cronómetro.</p>
<p class="res-chip" id="k5-chip" hidden></p>
<div class="k5-esc" id="k5-esc" aria-hidden="true"><div class="k5-pista"><i class="k5-a" style="left:48%"></i><i class="k5-b" style="left:60%"></i><i class="k5-yo" id="k5-yo" hidden></i></div><div class="k5-num"><span style="left:0">0</span><span style="left:48%">12</span><span style="left:60%">15</span><span style="left:100%">25</span></div></div>
<div class="cur" id="k5-cur" hidden></div>
<ol class="k5-reps" id="k5-reps" hidden></ol>
<p class="res-texto" id="k5-txt"></p>
{copiar_b("k5-copiar", "Copiar resultado")}<a class="btn" id="k5-gran" href="gran-prueba-silla.html" hidden>Llevarlo a la gran prueba</a>'''
CAM_JS = r'''(function(){
var $=function(i){return document.getElementById(i)},res=document.querySelector('.tool-res'),copia='';
/* ---- La cuenta (sin camara ni pantalla: la prueba silla-camara.mjs la usa con posturas inventadas) ---- */
function mide(lm,w,h){
  if(!lm||lm.length<29)return null;
  function lado(o){var s=lm[11+o],c=lm[23+o],k=lm[25+o],v=Math.min(s.visibility==null?1:s.visibility,c.visibility==null?1:c.visibility,k.visibility==null?1:k.visibility);return{v:v,s:s,c:c,k:k}}
  var a=lado(0),b=lado(1),m=a.v>=b.v?a:b;if(m.v<.5)return null;
  var tr=Math.hypot((m.s.x-m.c.x)*w,(m.s.y-m.c.y)*h);if(tr<h*.08)return null;
  return (m.k.y-m.c.y)*h/tr}
function nueva(){return{f:'busca',r:null,q:[],r0:0,rs:.84,t0:0,n:0,arriba:false,rep:[],vis:0}}
/* paso(E, r, t): r es la medida (o null si no se ve), t en milisegundos. Devuelve lo que acaba de pasar o ''. */
function paso(E,r,t){
  if(r==null){if(E.vis&&t-E.vis>1500){if(E.f==='quieto'||E.f==='cuenta'){E.f='busca';E.q=[];E.vis=0;return 'perdido'}if(E.f==='corre'&&!E.av){E.av=1;return 'perdido'}}return ''}
  E.vis=t;E.av=0;E.r=E.r==null?r:E.r+(r-E.r)*.55;
  if(E.f==='busca'){if(E.r<.5){E.f='quieto';E.d=t;E.q=[E.r];return 'sentado'}if(!E.dp||t-E.dp>4000){E.dp=t;return 'de-pie'}return ''}
  if(E.f==='quieto'){if(E.r>=.55){E.f='busca';return ''}E.q.push(E.r);if(t-E.d>1500){E.f='cuenta';E.d=t;return 'cuenta'}return ''}
  if(E.f==='cuenta'){E.q.push(E.r);var med=E.q.slice().sort(function(a,b){return a-b})[E.q.length>>1];if(E.r>med+.25){E.f='busca';E.q=[];return 'antes'}if(t-E.d>=3000){E.r0=Math.min(.45,med);E.f='corre';E.t0=t;E.u=t;return 'ya'}return ''}
  if(E.f==='corre'){var d=E.rs-E.r0,sube=E.r0+d*(E.n?.88:.78),baja=E.r0+d*.35;if(E.arriba&&E.r>E.pk)E.pk=E.r;
    if(!E.arriba&&E.r>sube){E.arriba=true;E.n++;E.rep.push(t-E.u);E.u=t;E.pk=E.r;if(E.n>=5){E.f='fin';E.total=t-E.t0;return 'fin'}return 'rep'}
    if(E.arriba&&E.r<baja){E.arriba=false;if(E.n===1)E.rs=Math.max(.6,Math.min(1.15,E.pk))}
    if(t-E.t0>60000){E.f='fin';E.total=0;return 'tarde'}}
  return ''}
window.fbeSilla={mide:mide,nueva:nueva,paso:paso};
/* ---- Resultado ---- */
/* Percentiles de Grgic 2025 (45.470 europeos): segundos en los percentiles 5, 10, 20... 90 y 95; el tiempo se para de pie, como aqui */
var PC=[5,10,20,30,40,50,60,70,80,90,95],ED=[50,55,60,65,70,75,80,85,90],GR={m:[[18,15,12,11,10,10,9,8,7,6,6],[20,16,13,12,11,10,9,9,8,7,6],[20,17,14,12,11,10,10,9,8,7,6],[22,18,15,13,12,11,10,9,9,8,7],[20,18,15,14,13,12,11,10,9,8,7],[23,20,17,15,14,12,12,10,9,8,7],[25,21,18,16,15,13,13,12,11,9,8],[28,24,20,18,17,15,14,13,12,10,9],[28,25,21,20,17,15,13,12,12,9,7]],
h:[[19,15,12,11,10,9,9,8,7,6,5],[18,15,12,11,10,9,9,8,7,6,5],[18,15,13,12,11,10,9,8,8,6,6],[20,16,14,12,11,10,9,9,8,7,6],[20,17,15,13,12,11,10,9,8,7,6],[22,18,15,14,12,12,10,10,9,8,7],[23,20,17,15,14,13,12,11,10,8,8],[25,23,18,15,14,13,12,10,10,8,7],[26,20,18,17,16,15,14,13,11,10,9]]};
var ultRep=null;
function quien(){var e=parseInt($('k5-edad').value,10),x=(document.querySelector('input[name="k5-sexo"]:checked')||{}).value||'m';if(!(e>=50))return null;var i=0;ED.forEach(function(a,j){if(e>=a)i=j});return{e:e,x:x,i:i,t:(x==='m'?'mujeres':'hombres')+' de '+(ED[i]===90?'90 años o más':ED[i]+' a '+(ED[i]+4)+' años')}}
function pinta(s,rep){
  ultRep=rep||null;var Q=quien();
  var yo=$('k5-yo');res.classList.remove('z-alto','z-medio','z-bajo');
  if(!(s>0)){$('k5-r').textContent='–';$('k5-tit').textContent='Abre la cámara o usa el cronómetro.';$('k5-txt').textContent='';$('k5-chip').hidden=true;yo.hidden=true;$('k5-reps').hidden=true;$('k5-cur').hidden=true;$('k5-copiar').hidden=true;copia='';return}
  var t=fmt(s,1),tit,txt,chip;
  $('k5-r').textContent=t;destella($('k5-r'));yo.hidden=false;yo.style.left=Math.min(100,s/25*100)+'%';
  if(s<12){res.classList.add('z-alto');chip='Por debajo de las dos alarmas';tit='Tus piernas responden';txt='Repítela dentro de tres meses: la comparación que más importa es contigo.'}
  else if(s<=15){res.classList.add('z-medio');chip='Entre las dos alarmas';tit='Una señal para ponerse con la fuerza';txt='La guía europea de medicina interna de 2026 pone la sospecha en 12 segundos; el consenso europeo de sarcopenia, en más de 15. Estás en medio: no es un diagnóstico, es un buen momento para empezar con la fuerza de piernas.'}
  else{res.classList.add('z-bajo');chip='Por encima de las dos alarmas';tit='Fuerza baja, según los dos cortes';txt='Pasar de 15 segundos es la señal de fuerza baja del consenso europeo de sarcopenia. Es una prueba de cribado, no un diagnóstico: coméntalo en tu próxima consulta. La fuerza de las piernas se entrena a cualquier edad.'}
  var pc=0;if(Q){var fila=GR[Q.x][Q.i];PC.forEach(function(p,j){if(s<=fila[j])pc=p});
    var cmp=pc>=95?'Entre el 5 % más rápido de las '+Q.t:pc>=5?'Igual o más rápido que el '+pc+' % de las '+Q.t:'Entre el 5 % más lento de las '+Q.t;if(Q.x==='h')cmp=cmp.replace('de las','de los');txt=cmp+'. La mitad de su grupo baja de '+fila[5]+' segundos. '+txt;
    window.fbeCurva($('k5-cur'),{x:ED.map(function(a){return a+2}),lo:GR[Q.x].map(function(f){return f[8]}),me:GR[Q.x].map(function(f){return f[5]}),al:GR[Q.x].map(function(f){return f[2]}),px:Q.e,py:s,min:4,max:Math.max(22,s+1),ud:'s',cortes:[[12,'12 s'],[15,'15 s']],et:'Tu tiempo frente a '+Q.t+': '+t+' segundos',pie:'Más abajo, más rápido. La banda recoge al 60 % central de cada edad.'});$('k5-cur').hidden=false}else $('k5-cur').hidden=true;
  $('k5-tit').textContent=tit;$('k5-txt').textContent=txt;$('k5-chip').textContent=chip;$('k5-chip').hidden=false;
  var L=$('k5-reps');if(rep&&rep.length===5){var mx=Math.max.apply(null,rep);L.innerHTML=rep.map(function(x,i){return '<li><i style="height:'+Math.round(x/mx*100)+'%"></i><b>'+fmt(x/1000,1)+'</b><span>'+(i+1)+'.ª</span></li>'}).join('');L.hidden=false}else L.hidden=true;
  copia='Cinco levantadas de la silla (FBE): '+t+' segundos. '+chip+' (12 s, guía EFIM 2026; más de 15 s, consenso europeo EWGSOP2).';$('k5-copiar').hidden=false;var gr=$('k5-gran');if(gr){gr.href='gran-prueba-silla.html#t='+(Math.round(s*10)/10);gr.hidden=location.hash!=='#k5-gran'}}
$('k5-copiar').addEventListener('click',function(){copiar(this,copia)});window.fbeCopia=function(){return copia};
function lee(){return parseFloat(String($('k5-s').value).replace(',','.'))}
$('k5-s').addEventListener('input',function(){pinta(lee())});$('k5-edad').addEventListener('input',function(){pinta(lee(),ultRep)});[].forEach.call(document.querySelectorAll('input[name="k5-sexo"]'),function(x){x.addEventListener('change',function(){pinta(lee(),ultRep)})});
/* ---- Cronometro a mano ---- */
var man=0;$('k5-man').addEventListener('click',function(){if(!man){man=performance.now();this.textContent='¡De pie la quinta!';pita(1100,.2)}else{var s=Math.round((performance.now()-man)/100)/10;man=0;this.textContent='Repetir';$('k5-s').value=s;pinta(s);pita(1320,.4)}});
/* ---- Sonido y voz ---- */
var ac=null;function pita(f,d){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();var o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime;o.frequency.value=f;o.connect(g);g.connect(ac.destination);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.4,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.start(t);o.stop(t+d+.03)}catch(e){}}
function di(x){if(!$('k5-voz').checked||!window.speechSynthesis)return;try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(x);u.lang='es-ES';u.rate=1.1;speechSynthesis.speak(u)}catch(e){}}
/* ---- Camara ---- */
var cam=$('k5-cam'),v=$('k5-v'),c=$('k5-c'),g=c.getContext('2d'),pose=null,flujo=null,cara='environment',vivo=false,ocupado=false,E=null,despierta=null,cnt=0;
var HUESOS=[[11,12],[11,23],[12,24],[23,24],[23,25],[25,27],[24,26],[26,28],[11,13],[13,15],[12,14],[14,16]];
function msg(x,k){var m=$('k5-msg');m.hidden=!x;m.textContent=x||'';m.dataset.k=k||''}
function carga(){return window.Pose?Promise.resolve():new Promise(function(ok,no){var s=document.createElement('script');s.src='postura/pose.js';s.onload=ok;s.onerror=function(){no(new Error('red'))};document.head.appendChild(s)})}
function prepara(){if(pose)return Promise.resolve();return carga().then(function(){pose=new window.Pose({locateFile:function(f){return 'postura/'+f}});pose.setOptions({modelComplexity:0,smoothLandmarks:true,enableSegmentation:false,minDetectionConfidence:.5,minTrackingConfidence:.5});pose.onResults(ve);return pose.initialize()})}
function abre(){msg('Preparando la cámara…');$('k5-ini').hidden=true;cam.dataset.e='cargando';
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){falla('sin');return}
  pita(660,.05);
  navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:cara,width:{ideal:640},height:{ideal:480}}}).then(function(f){flujo=f;v.srcObject=f;return v.play()}).then(function(){v.hidden=false;c.hidden=false;cam.dataset.e='abierta';cam.classList.toggle('espejo',cara==='user');$('k5-bots').hidden=false;msg('Cargando el detector. La primera vez tarda un poco…');return prepara()}).then(function(){vivo=true;otra();bucle();
    if(navigator.wakeLock)navigator.wakeLock.request('screen').then(function(w){despierta=w}).catch(function(){})}).catch(function(e){falla(e&&(e.name==='NotAllowedError'||e.name==='SecurityError')?'permiso':e&&e.name==='NotFoundError'?'sin':'carga')})}
function falla(k){cierra();msg({permiso:'No me has dado permiso para usar la cámara. Puedes activarlo en los ajustes del navegador o usar el cronómetro a mano, aquí debajo.',sin:'No encuentro ninguna cámara. Usa el cronómetro a mano, aquí debajo.',carga:'No he podido cargar el detector. Comprueba la conexión y vuelve a probar, o usa el cronómetro a mano.'}[k],'mal')}
function cierra(){vivo=false;if(flujo)flujo.getTracks().forEach(function(t){t.stop()});flujo=null;v.srcObject=null;v.hidden=true;c.hidden=true;$('k5-hud').hidden=true;$('k5-bots').hidden=true;$('k5-ini').hidden=false;cam.dataset.e='cerrada';msg('');if(despierta){despierta.release().catch(function(){});despierta=null}if(window.speechSynthesis)speechSynthesis.cancel()}
function otra(){E=nueva();$('k5-otra').hidden=true;$('k5-hud').hidden=true;$('k5-n').textContent='0';msg('Colócate donde se te vea entero y siéntate.');di('Colócate donde se te vea entero, y siéntate')}
function bucle(){if(!vivo)return;if(!ocupado&&v.readyState>=2&&!v.paused){ocupado=true;var t=performance.now();pose.send({image:v}).then(function(){ocupado=false},function(){ocupado=false});ultimo=t}requestAnimationFrame(bucle)}
var ultimo=0;
function ve(r){if(!vivo)return;var w=v.videoWidth,h=v.videoHeight;if(c.width!==w){c.width=w;c.height=h}
  g.clearRect(0,0,w,h);var lm=r.poseLandmarks,m=mide(lm,w,h);
  if(lm){g.lineWidth=Math.max(3,w/130);g.lineCap='round';g.strokeStyle=m==null?'rgba(255,255,255,.35)':'#A49CFF';HUESOS.forEach(function(p){var a=lm[p[0]],b=lm[p[1]];if(Math.min(a.visibility,b.visibility)<.4)return;g.beginPath();g.moveTo(a.x*w,a.y*h);g.lineTo(b.x*w,b.y*h);g.stroke()});g.fillStyle='#F0C674';[11,12,23,24,25,26,27,28].forEach(function(i){var a=lm[i];if(a.visibility<.4)return;g.beginPath();g.arc(a.x*w,a.y*h,Math.max(4,w/90),0,7);g.fill()})}
  var q=paso(E,m,ultimo||performance.now());
  if(E.f==='cuenta'){var s=3-Math.floor((ultimo-E.d)/1000);if(s!==cnt&&s>0){cnt=s;msg('Preparado… '+s);pita(660,.12)}}
  if(E.f==='corre')$('k5-t').textContent=fmt((performance.now()-E.t0)/1000,1)+' s';
  if(!q)return;cam.dataset.q=q;
  if(q==='sentado'){msg('Te veo. Quédate quieto, con los brazos cruzados.')}
  else if(q==='de-pie'){msg('Te veo de pie. Siéntate para empezar.')}
  else if(q==='perdido'){msg('No te veo entero. Aleja un poco el móvil o pon más luz.','mal')}
  else if(q==='antes'){cnt=0;msg('Espera al pitido. Vuelve a sentarte.','mal');di('Espera al pitido')}
  else if(q==='cuenta'){cnt=0;di('Preparado')}
  else if(q==='ya'){msg('');$('k5-hud').hidden=false;pita(1100,.45);if(navigator.vibrate)try{navigator.vibrate(200)}catch(e){}}
  else if(q==='rep'){msg('');$('k5-n').textContent=E.n;destella($('k5-n'));pita(880,.1)}
  else if(q==='fin'){$('k5-n').textContent=5;var s2=Math.round(E.total/100)/10;$('k5-t').textContent=fmt(s2,1)+' s';$('k5-s').value=s2;pinta(s2,E.rep);pita(1320,.6);msg('Hecho: '+fmt(s2,1)+' segundos');di('Hecho. '+fmt(s2,1)+' segundos');$('k5-otra').hidden=false}
  else if(q==='tarde'){msg('Ha pasado un minuto. Descansa y, si quieres, repite.','mal');$('k5-otra').hidden=false}}
$('k5-abre').addEventListener('click',abre);$('k5-cierra').addEventListener('click',cierra);$('k5-otra').addEventListener('click',otra);
$('k5-gira').addEventListener('click',function(){cara=cara==='user'?'environment':'user';vivo=false;if(flujo)flujo.getTracks().forEach(function(t){t.stop()});abre()});
document.addEventListener('visibilitychange',function(){if(document.hidden&&vivo)cierra()});
pinta(0);
})();'''
tool_pagina('silla-camara.html', 'La silla, con la cámara',
    'Cinco levantadas de la silla, contadas por la cámara de tu móvil: tu tiempo y lo que significa. El vídeo no sale de tu móvil.',
    'Cinco levantadas. La cámara cuenta.',
    'Apoya el móvil, siéntate y levántate cinco veces. La cámara cuenta, cronometra y te dice cómo están tus piernas. El vídeo no sale de tu móvil.',
    CAM_FORM, CAM_RES,
    '''<p>El tiempo va <b>del pitido a quedar de pie la quinta vez</b>, igual que en el <a href="test-sppb.html">test SPPB</a>. La cámara mira a qué altura está tu cadera respecto a la rodilla: con eso sabe si estás sentado o de pie del todo.</p>
<p>Verás dos marcas porque hay dos cortes. El <b>consenso europeo de sarcopenia</b> habla de fuerza baja por encima de 15 segundos. La <b>guía europea de medicina interna de 2026</b>, más prudente, pone la sospecha en 12. Ninguno de los dos es un diagnóstico.</p>
<p>La comparación por edad sale de <b>45.470 europeos de 50 años o más</b>, España incluida, medidos igual que aquí. Por debajo de esa edad no hay una referencia parecida: úsala para compararte contigo.</p>
<p>La cámara puede equivocarse con poca luz, ropa muy ancha o si algo te tapa las piernas. Si la cuenta no te cuadra, repite o usa el cronómetro a mano.</p>''',
    ['Cruz-Jentoft AJ y cols. Sarcopenia: revised European consensus on definition and diagnosis (EWGSOP2). Age Ageing. 2019;48(1):16-31 (más de 15 segundos).',
     'Bernabeu-Wittel M y cols. Identification and management of sarcopenia in patients with multimorbidity: an EFIM critically appraised and adapted guideline. Eur J Intern Med. 2026 (12 segundos o más).',
     'Grgic J y cols. Reference values for the five-times-sit-to-stand test: a pooled analysis including 45,470 participants from 14 countries. GeroScience. 2025 (tiempos por edad y sexo).'],
    CURVA_JS + CAM_JS, slug='silla', tira=('Sentado, con los brazos cruzados', 'De pie del todo', 'Cinco veces, lo más rápido que puedas'))
HERR_MAS.insert(1, ('silla-camara.html', 'silla', 'camara', 'La silla, con la cámara', 'Cinco levantadas contadas por la cámara de tu móvil. El vídeo no sale de él.'))
