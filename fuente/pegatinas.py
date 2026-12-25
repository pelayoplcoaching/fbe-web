# ===== pegatinas.html (25/12/2026): «Pegatinas del lobo» =====
# Pedido de Pelayo (25/12/2026, 15:53: «Ponte con 1 y 5»): las 200 pegatinas de la app, para descargar y usar en WhatsApp. Gratis y sin correo.
# Las imagenes (pegatinas-lobo/*.webp de 512 y m/*.webp de 256), el catalogo (pegatinas/catalogo.json) y la cabecera (web-img/web-pegatinas.webp) las pone
# `python3 fuente/pegatinas/coloca.py <carpeta de la app>`, a mano, no generar.sh. Se guardan en PNG (lo hace el navegador) y se comparten en webp.
# Lo ejecuta interior.py despues de padres.py. Estilos al final de equi.css («PEGATINAS DEL LOBO», prefijo pgt-). Prueba: pruebas/pegatinas.mjs.
import html as html_mod
PG = 'pegatinas.html'; PG_F = '2026-12-25'
_PG = json.load(open('pegatinas/catalogo.json', encoding='utf-8')); _PG_G = _PG['grupos']; _PG_P = _PG['pegatinas']; _PG_N = len(_PG_P)
assert all(os.path.exists(f'{SAL}/pegatinas-lobo/lobo-{n}.webp') and os.path.exists(f'{SAL}/pegatinas-lobo/m/lobo-{n}.webp') for n, *_ in _PG_P), 'faltan pegatinas: python3 fuente/pegatinas/coloca.py'
_PG_R = {n: r for n, r, *_ in _PG_P}
def _pg_b(x):
    n, r, g, e = x
    return (f'<li data-g="{g}" data-b="{html_mod.escape(r + " " + e, quote=True)}"{"" if g == _PG_G[0][0] else " hidden"}><button type="button" class="pgt-b" data-n="{n}" aria-pressed="false">'
            f'<img src="pegatinas-lobo/m/lobo-{n}.webp" alt="{html_mod.escape(r, quote=True)}" width="256" height="256" loading="lazy" decoding="async"></button></li>')
def _pg_i(n): return f'<img src="pegatinas-lobo/m/lobo-{n}.webp" alt="Pegatina: {html_mod.escape(_PG_R[n], quote=True)}" width="256" height="256" loading="lazy" decoding="async">'
PG_JS = r'''(function(){
var D=document,$=function(i){return D.getElementById(i)},L=[].slice.call(D.querySelectorAll('.pgt-l li')),chips=[].slice.call(D.querySelectorAll('.pgt-g button')),sel=[],mem={},g='reacciones',busca=$('pgt-q'),MAX=30;
var IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||(/Mac/.test(navigator.platform||'')&&navigator.maxTouchPoints>1),TACTIL=matchMedia('(pointer: coarse)').matches;
function llano(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
function mide(n,d){try{umami.track('Pegatinas: '+n,d)}catch(e){}}
function boton(n){return D.querySelector('.pgt-b[data-n="'+n+'"]')}
function nombre(n){return boton(n).firstChild.alt}
function archivo(n,x){return 'lobo-'+llano(nombre(n)).replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'.'+x}
/* al elegir una se baja ya, para que «Compartir» y «Guardar» salgan sin esperar (el iPhone lo exige) */
function trae(n){return mem[n]||(mem[n]=fetch('pegatinas-lobo/lobo-'+n+'.webp').then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){return new Promise(function(ok,mal){var im=new Image();im.onload=function(){var c=D.createElement('canvas');c.width=c.height=512;c.getContext('2d').drawImage(im,0,0,512,512);URL.revokeObjectURL(im.src);c.toBlob(function(p){p?ok({webp:new File([b],archivo(n,'webp'),{type:'image/webp'}),png:new File([p],archivo(n,'png'),{type:'image/png'})}):mal()},'image/png')};im.onerror=mal;im.src=URL.createObjectURL(b)})})["catch"](function(e){delete mem[n];throw e}))}
function dice(t){$('pgt-di').textContent=t}
function pinta(){L.forEach(function(l){var b=l.firstChild,si=sel.indexOf(b.dataset.n)>=0;b.setAttribute('aria-pressed',si)});var k=sel.length;$('pgt-barra').hidden=!k;$('pgt-cu').textContent=k===1?'1 elegida':k+' elegidas';$('pgt-minis').innerHTML=sel.slice(-4).map(function(n){return '<img src="pegatinas-lobo/m/lobo-'+n+'.webp" alt="" width="256" height="256">'}).join('')}
function filtra(){var q=llano(busca.value.trim()),n=0;L.forEach(function(l){var v=q?llano(l.dataset.b).indexOf(q)>=0:(g==='todas'||l.dataset.g===g);l.hidden=!v;if(v)n++});chips.forEach(function(c){c.setAttribute('aria-pressed',!q&&c.dataset.g===g)});$('pgt-nada').hidden=n>0;$('pgt-todo').hidden=!!q||g==='todas'||!n;$('pgt-todo').textContent='Elegir las '+n+' del grupo'}
chips.forEach(function(c){c.addEventListener('click',function(){g=c.dataset.g;busca.value='';filtra();c.scrollIntoView({block:'nearest',inline:'center'})})});
busca.addEventListener('input',filtra);
D.querySelector('.pgt-l').addEventListener('click',function(e){var b=e.target.closest('.pgt-b');if(!b)return;var n=b.dataset.n,i=sel.indexOf(n);dice('');if(i>=0)sel.splice(i,1);else if(sel.length>=MAX){dice('Como mucho '+MAX+' de una vez: es lo que cabe en un paquete de WhatsApp.');return}else{sel.push(n);trae(n)["catch"](function(){})}pinta()});
$('pgt-todo').addEventListener('click',function(){dice('');sel=[];L.forEach(function(l){if(!l.hidden)sel.push(l.firstChild.dataset.n)});sel=sel.slice(0,MAX);sel.forEach(function(n){trae(n)["catch"](function(){})});pinta()});
$('pgt-quita').addEventListener('click',function(){sel=[];dice('');pinta()});
function baja(b,n){var a=D.createElement('a');a.href=URL.createObjectURL(b);a.download=n;D.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)}
var T=null;function crc(b){if(!T){T=[];for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;T[n]=c>>>0}}var r=0xFFFFFFFF;for(var i=0;i<b.length;i++)r=T[(r^b[i])&255]^(r>>>8);return(r^0xFFFFFFFF)>>>0}
/* un zip sin comprimir (los PNG ya lo estan) */
function zip(fs){return Promise.all(fs.map(function(f){return f.arrayBuffer().then(function(a){return{n:new TextEncoder().encode(f.name),b:new Uint8Array(a)}})})).then(function(l){var p=[],c=[],o=0,h=function(s,x,cen){var v=new DataView(new ArrayBuffer(cen?46:30)),q=0,w2=function(n){v.setUint16(q,n,true);q+=2},w4=function(n){v.setUint32(q,n,true);q+=4};w4(s);if(cen)w2(20);w2(20);w2(2048);w2(0);w2(0);w2(33);w4(x.c);w4(x.b.length);w4(x.b.length);w2(x.n.length);w2(0);if(cen){w2(0);w2(0);w2(0);w4(0);w4(x.o)}return v.buffer};
l.forEach(function(x){x.c=crc(x.b);x.o=o;p.push(h(0x04034b50,x),x.n,x.b);o+=30+x.n.length+x.b.length});var ini=o;l.forEach(function(x){c.push(h(0x02014b50,x,true),x.n);o+=46+x.n.length});var f=new DataView(new ArrayBuffer(22));f.setUint32(0,0x06054b50,true);f.setUint16(8,l.length,true);f.setUint16(10,l.length,true);f.setUint32(12,o-ini,true);f.setUint32(16,ini,true);return new Blob(p.concat(c,[f.buffer]),{type:'application/zip'})})}
function lista(x){return Promise.all(sel.map(trae)).then(function(l){return l.map(function(r){return r[x]})})}
function fallo(e){if(e&&e.name==='AbortError')return;dice('No se han podido preparar. Mira tu conexión y vuelve a tocar.')}
function puede(f){try{return !!(navigator.canShare&&navigator.canShare({files:f}))}catch(e){return false}}
$('pgt-guarda').addEventListener('click',function(){var k=sel.length;lista('png').then(function(f){
  if(IOS&&puede(f))return navigator.share({files:f}).then(function(){dice('Hecho. Si has elegido «Guardar», ya están en tus fotos.')});
  if(k===1||TACTIL){f.forEach(function(x,i){setTimeout(function(){baja(x,x.name)},i*350)});dice(k===1?'Guardada en tus descargas.':'Guardadas en tus descargas.');return}
  return zip(f).then(function(z){baja(z,'pegatinas-del-lobo.zip');dice('Guardadas en un zip, en tus descargas.')})}).then(function(){mide('guardar',{cuantas:k})})["catch"](fallo)});
$('pgt-manda').addEventListener('click',function(){var k=sel.length;lista('webp').then(function(f){if(puede(f))return navigator.share({files:f});return lista('png').then(function(p){if(puede(p))return navigator.share({files:p});throw 0})}).then(function(){mide('compartir',{cuantas:k})})["catch"](fallo)});
try{if(!TACTIL||!puede([new File(['x'],'x.png',{type:'image/png'})]))$('pgt-manda').hidden=true}catch(e){$('pgt-manda').hidden=true}
var h=new Date(),md=(h.getMonth()+1)*100+h.getDate();if(md>=1220||md<=106)g='fechas';filtra();pinta();
})();'''
_PG_DES = f'{_PG_N} pegatinas del lobo FBE para tus chats de entreno: día de pierna, agujetas, «¿Fuente?»… Gratis, sin correo y listas para WhatsApp.'
pagina(PG, 'Pegatinas del lobo', _PG_DES, 'Pegatinas del lobo.', f'{_PG_N} pegatinas de entreno para tus chats. Elige las que quieras y llévatelas gratis, sin dejar el correo.', f'''
<section id="elige"><div class="in"><div class="entrada sube"><h2>Elige las tuyas</h2><p>Toca las que te gusten. Abajo te sale cómo guardarlas o mandarlas.</p></div>
  <div class="pgt"><div class="pgt-f"><label class="oculto" for="pgt-q">Buscar una pegatina</label><input type="search" id="pgt-q" placeholder="Buscar: pierna, agujetas, gracias…" autocomplete="off">
    <div class="pgt-g" role="group" aria-label="Grupos">{"".join(f'<button type="button" data-g="{g}" aria-pressed="{"true" if i == 0 else "false"}">{r}</button>' for i, (g, r) in enumerate(_PG_G))}<button type="button" data-g="todas" aria-pressed="false">Todas</button></div></div>
  <ul class="pgt-l">{"".join(map(_pg_b, _PG_P))}</ul>
  <p class="pgt-nada" id="pgt-nada" hidden>No hay ninguna con esa palabra. Prueba con otra o mira los grupos.</p>
  <p class="pgt-pie"><button type="button" class="enl" id="pgt-todo">Elegir las 20 del grupo</button></p>
  <div class="pgt-barra" id="pgt-barra" role="region" aria-label="Pegatinas elegidas" hidden><span class="pgt-minis" id="pgt-minis" aria-hidden="true"></span><b id="pgt-cu" aria-live="polite"></b><button type="button" class="btn" id="pgt-guarda">Guardar</button><button type="button" class="btn claro" id="pgt-manda">Compartir</button><button type="button" class="enl" id="pgt-quita">Quitar</button></div>
  <p class="pgt-di" id="pgt-di" role="status"></p></div>
</div></section>
<section class="hoja" id="whatsapp"><div class="in dos"><div class="sube"><div class="entrada"><h2>Cómo ponerlas en WhatsApp</h2></div>
    <ol class="pasitos pgt-pa"><li><b>Guárdalas en el móvil.</b> Elige una o varias y toca «Guardar». En el iPhone, después, «Guardar imagen».</li><li><b>Abre un chat y toca el icono de los stickers.</b> Está junto a los emojis. Ahí, toca «Crear».</li><li><b>Elige la pegatina entre tus fotos y envíala.</b> Se queda guardada con tus stickers.</li><li><b>Haz tu paquete.</b> Mantén pulsada la pegatina y toca «Añadir a paquete de stickers». Caben hasta 30, y el paquete entero se puede mandar a un grupo.</li></ol>
    <p class="pgt-no">Los nombres pueden cambiar un poco según tu versión: están en la <a href="https://faq.whatsapp.com/1056840314992666/" rel="noopener">ayuda de WhatsApp</a>. Con «Compartir» la mandas directamente a un chat; según el móvil, llega como pegatina o como imagen.</p></div>
  <div class="pgt-chat sube" role="img" aria-label="Un chat de ejemplo. Te preguntan qué tal la pierna de ayer y contestas con la pegatina «Agujetas». Te dicen que han leído que con sudar mucho basta y contestas con la pegatina «¿Fuente?»."><div aria-hidden="true"><p>¿Qué tal la pierna de ayer?</p>{_pg_i("022")}<p>He leído que con sudar mucho ya vale</p>{_pg_i("071")}</div></div>
</div></section>
{_bc_bloque(None)}
<script>{PG_JS}</script>''',
  cta='<div class="cta"><a class="btn claro" href="#elige">Elegir</a><a class="enl" href="#whatsapp">Cómo ponerlas en WhatsApp</a></div>' + datos((f'{_PG_N}', f'pegatinas, en {len(_PG_G)} grupos'), ('Gratis', 'sin correo'), ('512 px', 'el tamaño de WhatsApp')),
  cierre_t=('¿Y si entrenamos juntos?', 'Plan a tu medida, revisado cada semana. Cuéntame tu caso en el formulario y te respondo yo.'), padre=('aprende.html', 'Aprende'))
FECHAS[PG] = PG_F
_h = open(f'{SAL}/{PG}', encoding='utf-8').read()
_h = _h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Pegatinas del lobo', 'description': _PG_DES, 'url': WEB + PG, 'image': f'{WEB}og/pegatinas.jpg', 'inLanguage': 'es', 'isAccessibleForFree': True, 'datePublished': PG_F, 'dateModified': PG_F, 'author': PERSONA,
    'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}}, ensure_ascii=False) + '</script></head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
_h, _k = re.subn(r'(<nav class="sigue".*?<a class="der" href=")[^"]*("><small>Siguiente</small><b>)[^<]*', r'\g<1>baraja.html\g<2>La baraja FBE', _h, count=1, flags=re.S); assert _k == 1
open(f'{SAL}/{PG}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/pegatinas.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/pegatinas.jpg'] + [{'f': 'og/pegatinas.jpg', 't': 'Pegatinas del lobo', 's': f'{_PG_N} para tus chats de entreno, listas para WhatsApp.', 'e': 'Gratis, sin correo', 'i': 'web-pegatinas'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Pegatinas del lobo', 'u': PG, 'd': _PG_DES, 'k': 'pegatinas stickers whatsapp telegram lobo chat emojis descargar gratis agujetas pierna humor memes gimnasio navidad', 'y': 'Descarga'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [PG]
_parchea('aprende.html', '<a href="baraja.html">La baraja FBE</a>', f'<a href="baraja.html">La baraja FBE</a><a href="{PG}">Pegatinas del lobo</a>')
print('pegatinas:', _PG_N)
