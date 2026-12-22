# Tu año en FBE (22/12/2026): tu-ano.html. Resume lo que la persona ha apuntado este año en la web (Mi semana activa, Mis resultados y logros),
# con una imagen para compartir. Todo se calcula en su navegador; no se envía nada. Siempre noindex. Lo ejecuta interior.py después de cuerpo.py.
ANO_JS = r"""(function(){var D=document,A=D.getElementById('ta');if(!A)return;var CFG=__CFG__,$=function(i){return D.getElementById(i)};
function lee(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v&&typeof v==='object'?v:d}catch(e){return d}}
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nf(x,n){return Number(x).toLocaleString('es-ES',{maximumFractionDigits:n||0,useGrouping:'always'})}
var MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
var S=lee('fbe-semana',{}),R=lee('fbe-resultados',{}),G=lee('fbe-logros',{}),hoy=new Date(),ANO=hoy.getMonth()===0&&hoy.getDate()<16?hoy.getFullYear()-1:hoy.getFullYear();
function hist(u){var e=R[u]||{};return e.h||(e.texto?[{t:e.t,texto:e.texto}]:[])}
function lunes(k){return new Date(k+'T12:00:00')}
function anos(){var y={};Object.keys(S).forEach(function(k){if((S[k]||[]).length)y[lunes(k).getFullYear()]=1});Object.keys(R).forEach(function(u){hist(u).forEach(function(x){if(x.t)y[new Date(x.t).getFullYear()]=1})});y[ANO]=1;return Object.keys(y).map(Number).sort()}
function resume(y){var o={y:y,min:0,fz:0,sem:0,racha:0,res:0,prue:0,cel:[],mes:null,mej:null,log:[]},pm={},r=0,ant=0;
 Object.keys(S).sort().forEach(function(k){var d=lunes(k);if(d.getFullYear()!==y)return;var m=0,v=0,f={};(S[k]||[]).forEach(function(e){if(e.t==='m')m+=+e.n||0;else if(e.t==='v')v+=+e.n||0;else f[e.d]=1});var eq=m+2*v,nf=Object.keys(f).length;if(!eq&&!nf)return;
  o.min+=eq;o.fz+=nf;pm[d.getMonth()]=(pm[d.getMonth()]||0)+eq+nf*30;var ok=eq>=150&&nf>=2;o.cel.push([Math.floor((d-new Date(y,0,1))/6048e5),ok?3:(eq>=150||nf>=2)?2:1]);if(ok){o.sem++;r=ant&&Math.round((d-ant)/864e5)===7?r+1:1;o.racha=Math.max(o.racha,r);ant=d}});
 var bm=Object.keys(pm).sort(function(a,b){return pm[b]-pm[a]})[0];if(bm!=null&&Object.keys(pm).length>1)o.mes=MES[bm];
 Object.keys(R).forEach(function(u){var h=hist(u).filter(function(x){return x.t&&new Date(x.t).getFullYear()===y});if(!h.length)return;o.res+=h.length;o.prue++;var c=CFG[u];if(!c||!c.m)return;var g={};h.forEach(function(x){if(typeof x.v==='number'&&isFinite(x.v)&&x.v>0)(g[x.s||'']=g[x.s||'']||[]).push(x)});
  Object.keys(g).forEach(function(s){var a=g[s].sort(function(p,q){return p.t-q.t});if(a.length<2)return;var p=a[0],q=a[a.length-1],ch=(q.v-p.v)/p.v*c.m;if(ch>.01&&(!o.mej||ch>o.mej.ch))o.mej={ch:ch,u:u,ti:(R[u].titulo||u)+(s?', '+s:''),de:p.vt||nf(p.v,1),a:q.vt||nf(q.v,1),un:q.u||(c.du?c.du[1]:'')}})});
 (window.fbe&&window.fbe.LOGROS||[]).forEach(function(l){if(G[l[0]]&&new Date(G[l[0]]).getFullYear()===y)o.log.push(l[1])});return o}
function quieto(){return matchMedia('(prefers-reduced-motion: reduce)').matches||D.documentElement.classList.contains('quieto')}
function cuenta(el,n){if(quieto()||n<2){el.textContent=nf(n);return}var t0=performance.now();(function f(t){var p=Math.min(1,Math.max(0,(t-t0)/900));p=1-Math.pow(1-p,3);el.textContent=nf(Math.round(n*p));if(p<1)requestAnimationFrame(f)})(t0)}
var O;function pinta(y){O=resume(y);var hay=O.res||O.cel.length;$('ta-y').textContent=y;$('ta-si').hidden=!hay;$('ta-no').hidden=!!hay;$('ta-sh').hidden=!hay;
 [].forEach.call(A.querySelectorAll('.ta-ys button'),function(b){b.setAttribute('aria-pressed',String(+b.dataset.y===y))});if(!hay)return;
 [['ta-min',O.min],['ta-fz',O.fz],['ta-sem',O.sem],['ta-res',O.res]].forEach(function(x){cuenta($(x[0]),x[1])});
 var c='',m={};O.cel.forEach(function(x){m[x[0]]=x[1]});for(var i=0;i<53;i++)c+='<i class="n'+(m[i]||0)+'"></i>';$('ta-cel').innerHTML=c;$('ta-cel').setAttribute('aria-label','Semanas del año: '+O.cel.length+' con algo apuntado, '+O.sem+' completas');
 var f=[];if(O.mej)f.push('<b>Lo que más has mejorado</b><span>'+esc(O.mej.ti)+': de '+esc(O.mej.de)+' a <strong>'+esc(O.mej.a)+(O.mej.un?' '+esc(O.mej.un):'')+'</strong></span>');
 if(O.racha>1)f.push('<b>Tu mejor racha</b><span><strong>'+O.racha+' semanas</strong> completas seguidas</span>');if(O.mes)f.push('<b>Tu mes con más movimiento</b><span><strong>'+O.mes.charAt(0).toUpperCase()+O.mes.slice(1)+'</strong></span>');
 if(O.log.length)f.push('<b>'+(O.log.length===1?'Un logro':O.log.length+' logros')+'</b><span>'+O.log.map(esc).join(' · ')+'</span>');$('ta-f').innerHTML=f.map(function(x){return '<li>'+x+'</li>'}).join('')}
var LOGO=null;(function(){var sv=D.querySelector('.cab .logo svg');if(!sv)return;var c=sv.cloneNode(true);c.setAttribute('xmlns','http://www.w3.org/2000/svg');c.setAttribute('width','128');c.setAttribute('height','147');c.removeAttribute('class');[].forEach.call(c.querySelectorAll('path'),function(p){p.setAttribute('fill','#ffffff')});var im=new Image();im.onload=function(){LOGO=im};im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(c))})();
function dibuja(){var W=1080,H=1350,M=84,cv=D.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d'),F=' Archivo, system-ui, sans-serif';
 var g=c.createLinearGradient(0,0,W,H);g.addColorStop(0,'#140B3A');g.addColorStop(1,'#2f2470');c.fillStyle=g;c.fillRect(0,0,W,H);g=c.createRadialGradient(W*.86,H*.1,0,W*.86,H*.1,W*.8);g.addColorStop(0,'rgba(89,62,222,.6)');g.addColorStop(1,'rgba(89,62,222,0)');c.fillStyle=g;c.fillRect(0,0,W,H);
 if(LOGO)c.drawImage(LOGO,M,M,62,71);c.fillStyle='#fff';c.textBaseline='middle';c.font='700 34px'+F;c.fillText('Fuerza Basada en Evidencia',M+84,M+36);c.textBaseline='alphabetic';
 c.fillStyle='#A49CFF';c.font='700 28px'+F;c.fillText('MI AÑO EN FBE',M,268);c.fillStyle='#fff';c.font='800 250px'+F;c.fillText(String(O.y),M-10,478);
 var L=[[O.min,'minutos de aeróbico'],[O.fz,'días de fuerza'],[O.sem,O.sem===1?'semana completa':'semanas completas'],[O.res,O.res===1?'resultado guardado':'resultados guardados']];
 L.forEach(function(l,i){var x=M+(i%2)*470,y=610+Math.floor(i/2)*170;c.fillStyle=i?'#fff':'#F2C572';c.font='800 92px'+F;c.fillText(nf(l[0]),x,y);c.fillStyle='#D4D0F5';c.font='500 34px'+F;c.fillText(l[1],x,y+48)});
 var m={};O.cel.forEach(function(x){m[x[0]]=x[1]});var a=(W-2*M-26*8)/27;for(var i=0;i<53;i++){c.fillStyle=['rgba(255,255,255,.09)','#5B46C9','#A49CFF','#F2C572'][m[i]||0];c.beginPath();var px=M+(i%27)*(a+8),py=890+Math.floor(i/27)*(a+8);if(c.roundRect)c.roundRect(px,py,a,a,7);else c.rect(px,py,a,a);c.fill()}
 var y=1040;if(O.mej){c.fillStyle='#A49CFF';c.font='700 26px'+F;c.fillText('LO QUE MÁS HE MEJORADO',M,y);c.fillStyle='#fff';var fs=44,t=O.mej.ti+': de '+O.mej.de+' a '+O.mej.a+(O.mej.un?' '+O.mej.un:'');c.font='700 '+fs+'px'+F;while(c.measureText(t).width>W-2*M&&fs>24){fs-=2;c.font='700 '+fs+'px'+F}c.fillText(t,M,y+58)}
 c.strokeStyle='rgba(255,255,255,.2)';c.lineWidth=2;c.beginPath();c.moveTo(M,1170);c.lineTo(W-M,1170);c.stroke();c.fillStyle='#D4D0F5';c.font='500 34px'+F;c.fillText('El tuyo, gratis y sin cuentas:',M,1226);c.fillStyle='#fff';c.font='700 42px'+F;c.fillText('fuerzabasadaenevidencia.com/tu-ano.html',M,1284);return cv}
$('ta-sh').addEventListener('click',function(){var m=$('ta-av');function va(){dibuja().toBlob(function(b){var f=new File([b],'mi-ano-fbe-'+O.y+'.png',{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],title:'Mi año en FBE'}).catch(function(){});else{var a=D.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;D.body.appendChild(a);a.click();a.remove();m.textContent='Imagen descargada'}},'image/png')}if(D.fonts&&D.fonts.load)D.fonts.load('800 74px Archivo').then(va,va);else va()});
window.fbeAno={resume:resume,dibuja:function(){return dibuja()}};
var Y=anos();if(Y.length>1)$('ta-ys').innerHTML=Y.map(function(y){return '<button type="button" data-y="'+y+'">'+y+'</button>'}).join('');$('ta-ys').hidden=Y.length<2;$('ta-ys').addEventListener('click',function(e){var b=e.target.closest('button');if(b)pinta(+b.dataset.y)});
function va(){pinta(ANO)}if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',va);else setTimeout(va,0)})();"""
SEC_SIG['tu-ano.html'] = (('mi-panel.html', 'Mi panel'), ('mis-resultados.html', 'Mis resultados'))
pagina('tu-ano.html', 'Tu año en FBE', 'Lo que has apuntado este año en la web, en una tarjeta para guardar o compartir. Se calcula en tu dispositivo.',
       'Tu año, en una tarjeta.', 'Tus minutos, tus días de fuerza y lo que más has mejorado. Sale de lo que has guardado en este dispositivo y no se envía a ningún sitio.', f'''
<section class="ta-s"><div class="in"><div class="ta" id="ta">
  <div class="ta-ys" id="ta-ys" role="group" aria-label="Año" hidden></div>
  <div class="ta-c sube"><p class="ta-k">Tu año en FBE</p><p class="ta-y" id="ta-y" aria-live="polite"></p>
    <div id="ta-si" hidden><dl class="ta-n"><div class="oro"><dd id="ta-min">0</dd><dt>minutos de aeróbico</dt></div><div><dd id="ta-fz">0</dd><dt>días de fuerza</dt></div><div><dd id="ta-sem">0</dd><dt>semanas completas</dt></div><div><dd id="ta-res">0</dd><dt>resultados guardados</dt></div></dl>
      <div class="ta-cel" id="ta-cel" role="img"></div><p class="ta-ley" aria-hidden="true"><i class="n1"></i>algo<i class="n2"></i>un anillo<i class="n3"></i>los dos</p><ul class="ta-f" id="ta-f"></ul></div>
    <div id="ta-no" class="ta-no" hidden><p>Todavía no hay nada apuntado este año. Con una cosa basta para empezar.</p><p><a class="btn claro" href="semana-activa.html">Apuntar mi semana</a><a class="enl" href="silla-camara.html">Hacer la prueba de la silla</a></p></div>
    <p class="ta-lema">Lo que no puedes sostener en tu día a día no sirve.</p></div>
  <p class="ta-b"><button type="button" class="btn" id="ta-sh" hidden>Guardar o compartir la tarjeta</button><span id="ta-av" role="status"></span></p>
  <p class="me-nota">Los minutos vigorosos cuentan doble, como en las recomendaciones de la OMS. Una semana completa son 150 minutos y dos días de fuerza. Los resultados cuentan los que siguen guardados: de cada prueba, los doce últimos.</p>
</div></div></section>
<script>{ANO_JS.replace("__CFG__", json.dumps(EVO_CFG))}</script>''', extra='<meta name="robots" content="noindex">')
_parchea('mi-panel.html', '<article class="pn-t pn-ult sube" id="pn-ult">', '<article class="pn-t pn-ano sube" id="pn-ano"><h3>Tu año en FBE</h3><p class="pn-nota">Tus minutos, tus días de fuerza y lo que más has mejorado, en una tarjeta.</p><a class="pn-mas" href="tu-ano.html">Ver mi año</a></article>\n    <article class="pn-t pn-ult sube" id="pn-ult">')
