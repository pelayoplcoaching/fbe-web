# ===== «Entrena con tus padres» (24/12/2026): entrena-con-tus-padres.html (el hijo lo prepara) y a-moverse/index.html (lo que ve su madre o su padre) =====
# Pieza 2 de «Febrero de 28 días» (claude/propuesta-universo-fbe-navidad-2026.md); encargo de Pelayo del 24/12/2026, 12:33. Vale tambien por separado.
# Ejercicios, variantes y textos: padres/ejercicios.json (del video del 20/12 y su guia; no inventar aqui). La pantalla de la sesion: padres/sesion.js y sesion.css, que van dentro de la pagina.
# a-moverse/ es una carpeta suelta A PROPOSITO: sin menus, sin pestañas, sin ajustes de lectura y SIN contador de visitas. El enlace lleva el nombre detras de «#», que no viaja a ningun servidor.
# Los dibujos entran solos si existen en web-img/ (ep-madre-*, ep-padre-*, ep-cromo-*, ep-prep-*, ep-paso-*, web-entrena-con-tus-padres); mientras, se ven los de la baraja y los 45.
# Lo ejecuta interior.py despues de conector_pag.py. Estilos de la pagina del hijo al final de equi.css («ENTRENA CON TUS PADRES»), prefijo ep-. Prueba: pruebas/padres.mjs.
EP = 'entrena-con-tus-padres.html'; EP_F = '2026-12-24'
_EJ = json.load(open('padres/ejercicios.json', encoding='utf-8')); _EJ.pop('_nota'); _EPO = ['silla', 'empuje', 'remo', 'equilibrio']
def _ep_i(n):  # imagen de web-img: se copia a img/ y devuelve su direccion ('' si aun no esta)
    if not n or not os.path.exists(f'web-img/{n}.webp'): return ''
    ilus(n); return f'img/{n}.webp'
_EP_IMG = {}
for _q in _EPO:
    for _v in _EJ[_q]['v']:
        for _n in [f'ep-{w}-{x}' for w in ('madre', 'padre') for x in _v['f']] + [_v['s']]:
            if _ep_i(_n): _EP_IMG[_n] = _ep_i(_n)
_EP_CR = [next((_ep_i(os.path.basename(f)[:-5]) for f in glob.glob(f'web-img/ep-cromo-{i:02d}-*.webp')), '') for i in range(1, 13)]
def _ep_v(q, i, w='madre'):  # el dibujo de una variante para elegirla: la postura mas reconocible
    v = _EJ[q]['v'][i]; return _EP_IMG.get(f'ep-{w}-{v["f"][-1 if len(v["f"]) > 2 else 0]}') or _EP_IMG.get(v['s'], '')
_EP_AVISOS = ['Caídas, mareos o desmayos en los últimos meses', 'Dolor en el pecho, o le falta el aire con esfuerzos pequeños', 'Una operación o un ingreso reciente', 'Dolor en una articulación que empeora al moverse']
_EP_ANCLA = [('después de desayunar', 'Después de desayunar', 'ep-ancla-desayuno'), ('antes del telediario', 'Antes del telediario', 'ep-ancla-telediario'), ('al volver del paseo', 'Al volver del paseo', 'ep-ancla-paseo'), ('antes de comer', 'Antes de comer', 'ep-ancla-comida')]
def _ep_foto(n, c): h = ilus(n, c); return h or ''
def _ep_var(q):
    e = _EJ[q]; o = ''
    for i, v in enumerate(e['v']):
        s = _ep_v(q, i); et = '<em>Empieza aquí</em>' if v.get('empieza') else '<em class="sv">Más suave</em>' if v.get('suave') else ''
        o += (f'<label class="ep-v"><input type="radio" name="ep-{q}" value="{i}"{" checked" if v.get("empieza") else ""}><span class="ep-vi">{f"<img src={chr(34)}{s}{chr(34)} alt={chr(34)}{chr(34)} width={chr(34)}720{chr(34)} height={chr(34)}720{chr(34)} loading={chr(34)}lazy{chr(34)} decoding={chr(34)}async{chr(34)} data-f={chr(34)}{v["f"][-1 if len(v["f"]) > 2 else 0]}{chr(34)}>" if s else ""}</span><b>{v["n"]}</b>{et}</label>')
    return f'<fieldset class="ep-ej"><legend>{e["t"]}</legend><p>{e["por"]}</p><div class="ep-vs">{o}</div></fieldset>'
_EP_DES = 'Elige los ejercicios, manda un enlace por WhatsApp y tu madre o tu padre los hace con dibujos, letra enorme y una voz que cuenta. Gratis y sin cuentas.'
_EP_FIG = ''.join(f'<label class="ep-q"><input type="radio" name="ep-f" value="{k}"{" checked" if k == "m" else ""}><span>{(f"<img src={chr(34)}{s}{chr(34)} alt={chr(34)}{chr(34)} width={chr(34)}720{chr(34)} height={chr(34)}720{chr(34)}>") if s else ""}</span><b>{t}</b></label>' for k, t, s in (('m', 'Una mujer', _ep_i('ep-madre-silla-b')), ('h', 'Un hombre', _ep_i('ep-padre-silla-b'))))
EP_JS = r'''(function(){var $=function(i){return document.getElementById(i)},F=$('ep-form'),EJ=__EJ__,OR=['silla','empuje','remo','equilibrio'],K='fbe-padres-hijo',W='https://fuerzabasadaenevidencia.com/a-moverse/';
var DN={L:'lunes',M:'martes',X:'miércoles',J:'jueves',V:'viernes',S:'sábado',D:'domingo'};
function r(n){var x=F.querySelector('input[name="'+n+'"]:checked');return x?x.value:''}
function dias(){return [].map.call(F.querySelectorAll('input[name="ep-d"]:checked'),function(x){return x.value}).join('')}
function lee(){var t=$('ep-tel').value.replace(/\D/g,'').replace(/^00/,'');if(t.length===9)t='34'+t;var a=r('ep-a');return{n:$('ep-n').value.trim(),d:$('ep-yo').value.trim(),f:r('ep-f')||'m',e:OR.map(function(q){return r('ep-'+q)||'0'}).join(''),r:r('ep-r'),s:r('ep-s'),x:dias(),a:a==='otra'?$('ep-otra').value.trim():a,h:$('ep-h').value,t:t}}
var AN=__AN__,NO={f:'m',r:'8',s:'2',x:'LXV',a:'0'};
function url(c,b){var z={};for(var k in c)z[k]=c[k];var i=AN.indexOf(c.a);if(i>=0)z.a=String(i);return(b||W)+'#'+['e','n','d','f','r','s','x','a','h','t'].filter(function(k){return z[k]&&z[k]!==NO[k]}).map(function(k){return k+'='+encodeURIComponent(z[k])}).join('&')}
function junta(l){return l.length<2?l.join(''):l.slice(0,-1).join(', ')+' y '+l[l.length-1]}
function minutos(c){var s=40;OR.forEach(function(q,i){var v=EJ[q].v[+c.e[i]],l=(v.lados||EJ[q].lados)?2:1,t=v.t||[2,2];s+=25+c.s*l*(v.aguanta?v.aguanta+4:c.r*(t[0]+t[1]+1))});return Math.round((s+(4*c.s-1)*60)/60)}
function texto(c){var q=c.x.split('').map(function(x){return DN[x]});return (c.n?c.n.charAt(0).toUpperCase()+c.n.slice(1)+', t':'T')+'e mando los ejercicios de los que hablamos. Son cuatro, unos '+minutos(c)+' minutos, los '+junta(q)+(c.a?', '+c.a:'')+'. Toca el enlace, dale a «Empezar» y sigue los dibujos. La primera vez lo hacemos a la vez.\n\n'+url(c)}
function sano(){return r('ep-sano')}
function pinta(){var c=lee(),s=sano(),q=c.x.split('').map(function(x){return DN[x]});$('ep-no').hidden=s!=='no';$('ep-si').hidden=s!=='si';$('ep-falta').hidden=!!s;$('ep-otra-c').hidden=r('ep-a')!=='otra';
 $('ep-res').innerHTML='<b>Unos '+minutos(c)+' minutos</b>, '+(q.length?'los '+junta(q):'<span class="ep-mal">elige al menos un día</span>')+(c.a?', '+c.a.replace(/[<>&]/g,''):'')+'.';
 var ok=s==='si'&&q.length;$('ep-wa').href=ok?'https://wa.me/?text='+encodeURIComponent(texto(c)):'#';$('ep-ver').href=url(c,'a-moverse/')+'&v=1';$('ep-wa').classList.toggle('no',!ok);
 var seg=q.length>1&&/LM|MX|XJ|JV|VS|SD/.test(c.x)||(c.x.indexOf('D')>=0&&c.x.indexOf('L')>=0);$('ep-seg').hidden=!seg;
 F.querySelectorAll('.ep-vi img').forEach(function(i){var n='img/ep-'+(c.f==='h'?'padre':'madre')+'-'+i.dataset.f+'.webp';if(IMG[n]&&i.getAttribute('src')!==n)i.src=n});
 try{localStorage.setItem(K,JSON.stringify(c))}catch(e){}}
var IMG=__IMG__;
function pon(c){if(!c)return;if(c.n)$('ep-n').value=c.n;if(c.d)$('ep-yo').value=c.d;if(c.t)$('ep-tel').value=c.t;if(c.h)$('ep-h').value=c.h;function m(n,v){var x=F.querySelector('input[name="'+n+'"][value="'+v+'"]');if(x)x.checked=true}m('ep-f',c.f);OR.forEach(function(q,i){m('ep-'+q,c.e[i])});m('ep-r',c.r);m('ep-s',c.s);if(c.x)F.querySelectorAll('input[name="ep-d"]').forEach(function(x){x.checked=c.x.indexOf(x.value)>=0});if(c.a){var y=F.querySelector('input[name="ep-a"][value="'+c.a.replace(/"/g,'')+'"]');if(y)y.checked=true;else{m('ep-a','otra');$('ep-otra').value=c.a}}}
var h=location.hash,c0=null;if(/[#&]e=\d{4}/.test(h)){c0={};h.slice(1).split('&').forEach(function(p){var i=p.indexOf('=');try{c0[p.slice(0,i)]=decodeURIComponent(p.slice(i+1))}catch(e){}});for(var kk in NO)if(!c0[kk])c0[kk]=NO[kk];if(/^\d$/.test(c0.a))c0.a=AN[+c0.a]||'';try{history.replaceState(null,'',location.pathname)}catch(e){}}
try{var g=JSON.parse(localStorage.getItem(K)||'null');if(c0){if(g&&g.t&&!c0.t)c0.t=g.t;pon(c0)}else pon(g)}catch(e){pon(c0)}
F.addEventListener('input',pinta);F.addEventListener('change',pinta);F.addEventListener('submit',function(e){e.preventDefault()});
$('ep-wa').addEventListener('click',function(e){if(this.classList.contains('no')){e.preventDefault();var q=sano()?$('ep-dias'):$('ep-salud');q.scrollIntoView({block:'center'});return}try{localStorage.setItem('fbe-padres-mandado','1')}catch(x){}try{umami.track('Padres: mandar por WhatsApp')}catch(x){}});
$('ep-copia').addEventListener('click',function(){var b=this.querySelector('span'),t=texto(lee());function ok(){b.textContent='Copiado';setTimeout(function(){b.textContent='Copiar el mensaje'},1600)}if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,function(){})});
pinta()})();'''
pagina(EP, 'Entrena con tus padres', _EP_DES, 'Entrena con tus padres.', 'Tú eliges los ejercicios y mandas un enlace. Ellos lo abren y siguen los dibujos, con letra enorme y una voz que cuenta.', f'''
<section id="preparar"><div class="in"><form id="ep-form" class="ep-form" autocomplete="off">
  <div class="entrada sube"><h2>Prepáralo en dos minutos</h2><p>Sin cuentas ni contraseñas. Ellos solo tienen que tocar el enlace.</p></div>
  <fieldset class="ep-b" id="ep-salud"><legend>Antes de nada</legend><p>¿Le pasa algo de esto?</p><ul class="marcas">{"".join(f"<li>{x}</li>" for x in _EP_AVISOS)}</ul>
    <div class="ep-dos"><label class="ep-o"><input type="radio" name="ep-sano" value="si"><span>No, nada de esto</span></label><label class="ep-o"><input type="radio" name="ep-sano" value="no"><span>Sí, algo</span></label></div>
    <p class="ep-avi" id="ep-no" hidden><b>Entonces, primero su médico.</b> Enséñale los cuatro ejercicios y pregúntale si puede empezar. La página te espera.</p></fieldset>
  <fieldset class="ep-b"><legend>¿Quién va a entrenar?</legend><div class="ep-cs"><div class="ep-c"><label for="ep-n">¿Cómo le llamas?</label><input type="text" id="ep-n" maxlength="24" placeholder="Mamá, papá, Carmen…"></div><div class="ep-c"><label for="ep-yo">¿Y tú, cómo te llamas?</label><input type="text" id="ep-yo" maxlength="24"></div></div>
    <p class="ep-l">En los dibujos sale</p><div class="ep-qs">{_EP_FIG}</div></fieldset>
  <div class="ep-b ep-ejs"><h3>Los cuatro ejercicios</h3><p>Son los de mi vídeo para mayores de 60. Empieza por lo marcado. Si le cuesta, elige el más suave.</p>{"".join(_ep_var(q) for q in _EPO)}
    <div class="ep-dosis"><div><p class="ep-l">Repeticiones</p><div class="ep-dos">{"".join(f'<label class="ep-o"><input type="radio" name="ep-r" value="{n}"{" checked" if n == 8 else ""}><span>{n}</span></label>' for n in (8, 10, 12))}</div></div><div><p class="ep-l">Series</p><div class="ep-dos">{"".join(f'<label class="ep-o"><input type="radio" name="ep-s" value="{n}"{" checked" if n == 2 else ""}><span>{n}</span></label>' for n in (1, 2))}</div></div></div>
    <p class="ep-n">Las dos últimas tienen que costar. Si hace quince con facilidad, toca la variante siguiente.</p></div>
  <fieldset class="ep-b" id="ep-dias"><legend>¿Qué días?</legend><p>Tres por semana, con uno de descanso entre medias.</p><div class="ep-ds">{"".join(f'<label title="{t}"><input type="checkbox" name="ep-d" value="{l}"{" checked" if l in "LXV" else ""}><span>{l}</span></label>' for _c, l, t in _DIAS)}</div><p class="ep-n" id="ep-seg" hidden>Hay dos días seguidos. Mejor deja uno de descanso.</p>
    <p class="ep-l">¿Junto a qué? Algo que ya haga a una hora fija.</p><div class="ep-as">{"".join(f'<label class="ep-o ep-a"><input type="radio" name="ep-a" value="{v}"{" checked" if i == 0 else ""}><span>{_ep_foto(im, "ep-ai")}{t}</span></label>' for i, (v, t, im) in enumerate(_EP_ANCLA))}<label class="ep-o ep-a"><input type="radio" name="ep-a" value="otra"><span>Otra cosa</span></label></div>
    <div class="ep-c" id="ep-otra-c" hidden><label for="ep-otra">¿Cuál?</label><input type="text" id="ep-otra" maxlength="60" placeholder="después de la partida"></div>
    <div class="ep-cs"><div class="ep-c"><label for="ep-h">Hora del aviso, si la quiere en su móvil</label><input type="time" id="ep-h"></div><div class="ep-c"><label for="ep-tel">Tu móvil, para que el botón de avisarte vaya directo a ti</label><input type="tel" id="ep-tel" inputmode="tel" maxlength="20" placeholder="Opcional"></div></div></fieldset>
  <div class="ep-fin"><p class="ep-res" id="ep-res" aria-live="polite"></p><p class="ep-n" id="ep-falta">Contesta primero a las preguntas de salud.</p><p class="ep-n" id="ep-si" hidden>La primera vez, hazlo con ellos: al lado o por videollamada. Un mensaje reenviado no levanta a nadie de la silla.</p>
    <div class="ep-bt"><a class="btn claro" id="ep-wa" href="#" target="_blank" rel="noopener">Mandar por WhatsApp</a><button type="button" class="copiar-t" id="ep-copia"><span>Copiar el mensaje</span></button><a class="enl" id="ep-ver" href="a-moverse/" target="_blank">Verlo como lo verán</a></div>
    <small>El nombre y tu móvil van dentro del enlace. No llegan a mi web y no los guardo.</small></div>
</form></div></section>
<section class="hoja" id="como"><div class="in"><div class="entrada sube"><h2>Cómo va</h2></div>
  <ol class="ep-como">{"".join(f'<li class="sube">{_ep_foto(im, "ep-ci")}<h3>{a}</h3><p>{b}</p></li>' for a, b, im in [("Tú lo mandas", "Un enlace por WhatsApp, con su nombre y sus ejercicios.", "ep-paso-manda"), ("Lo abre", "Sin instalar nada. Un solo botón en cada pantalla.", "ep-paso-llega"), ("Lo hace", "El dibujo se mueve, la voz cuenta y un reloj marca los descansos.", "ep-paso-hace"), ("Te avisa", "Al acabar te manda un mensaje con lo que le ha costado cada ejercicio.", "ep-paso-avisa")])}</ol>
</div></section>
<section id="seguir"><div class="in"><div class="entrada sube"><h2>Lo difícil es que siga</h2></div>
  <ul class="ep-como ep-siga">{"".join(f'<li class="sube">{_ep_foto(im, "ep-ci")}<h3>{a}</h3><p>{b}</p></li>' for a, b, im in [("Hazlo con ellos la primera vez", "Al lado o por videollamada.", "ep-videollamada"), ("Átalo a algo que ya hagan", "Lo que tiene hora fija se hace.", "ep-tele"), ("Súbelo cuando toque", "Si dos días seguidos le resulta fácil, el mensaje te lo dice.", "ep-dos"), ("Mídelo", '<a href="test-silla.html">La prueba de la silla</a>, hoy y dentro de unas semanas. Ver que el tiempo baja engancha.', "ep-nieta")])}</ul>
  <div class="ep-jun sube">{_ep_foto("ep-juntos", "ep-esc")}<div><div class="prosa"><p>Esto es el arranque. El objetivo es que dentro de unos meses entrenen con cargas de verdad y con alguien que les enseñe.</p></div><p class="sec-enl"><b>También</b><a href="hoja-nevera.html">La hoja para la nevera</a><a href="boletin-la-fuerza-de-tus-padres.html">Por qué estos cuatro</a><a href="baraja.html">La baraja FBE</a></p></div></div>
</div></section>
{_bc_bloque(None)}
<script>{EP_JS.replace("__EJ__", json.dumps({q: {k: v for k, v in e.items() if k in ("v", "lados")} for q, e in _EJ.items()}, ensure_ascii=False, separators=(",", ":"))).replace("__AN__", json.dumps([a for a, _b, _c in _EP_ANCLA], ensure_ascii=False)).replace("__IMG__", json.dumps({v: 1 for v in _EP_IMG.values()}, separators=(",", ":")))}</script>''',
  cta='<div class="cta"><a class="btn claro" href="#preparar">Prepararlo</a><a class="enl" href="#como">Cómo va</a></div>' + datos(('4 ejercicios', 'los de mi vídeo del 20 de diciembre'), ('15 minutos', 'tres días por semana'), ('0 cuentas', 'ni contraseñas')),
  cierre_t=('¿Y si quieren un plan de verdad?', 'Uno a su medida, revisado cada semana. Cuéntame su caso en el formulario y te respondo yo.'), padre=('herramientas.html', 'Herramientas'))
# la sesion: una pagina sola, con todo dentro
_ep_js = open('padres/sesion.js', encoding='utf-8').read().replace('__EJ__', json.dumps(_EJ, ensure_ascii=False, separators=(',', ':'))).replace('__IMG__', json.dumps(_EP_IMG, separators=(',', ':'))).replace('__CR__', json.dumps(_EP_CR)).replace('__AN__', json.dumps([a for a, _b, _c in _EP_ANCLA], ensure_ascii=False)).replace('__PR__', json.dumps([_ep_i(f'ep-prep-{x}') for x in ('silla', 'calzado', 'suelo', 'movil', 'volumen', 'agua')])).replace('__ES__', json.dumps({k: _ep_i(v) for k, v in (('hola', 'ep-dos'), ('vuelve', 'ep-vuelve'), ('fin', 'ep-final'))}))
os.makedirs(f'{SAL}/a-moverse', exist_ok=True)
open(f'{SAL}/a-moverse/index.html', 'w', encoding='utf-8').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Tus ejercicios de hoy</title><meta name="description" content="Cuatro ejercicios, con dibujos y una voz que cuenta."><meta name="robots" content="noindex"><meta name="theme-color" content="#140B3A"><meta name="referrer" content="no-referrer"><link rel="canonical" href="{WEB}a-moverse/"><link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../icono-180.png"><meta name="apple-mobile-web-app-title" content="Mis ejercicios"><meta property="og:title" content="Tus ejercicios de hoy"><meta property="og:description" content="Cuatro ejercicios, con dibujos y una voz que cuenta."><meta property="og:image" content="{WEB}og/a-moverse.jpg"><meta property="og:type" content="website"><style>@font-face{{font-family:Archivo;src:url(../img/archivo.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%;font-display:swap}}{open('padres/sesion.css', encoding='utf-8').read()}</style></head>
<body><div class="todo"><header class="cab"><span>{LOBO}Fuerza Basada en Evidencia</span><button type="button" id="voz" aria-pressed="true">Voz: sí</button></header><main id="m" tabindex="-1"><noscript><h1>Esta página necesita JavaScript</h1></noscript></main><footer class="pie"><button type="button" id="mal" hidden>No me encuentro bien</button></footer></div><script>{_ep_js}</script></body></html>''')
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] not in ('og/entrena-con-tus-padres.jpg', 'og/a-moverse.jpg')] + [{'f': 'og/entrena-con-tus-padres.jpg', 't': 'Entrena con tus padres', 's': 'Tú eliges los ejercicios y mandas un enlace. Ellos siguen los dibujos.', 'e': 'Gratis y sin cuentas', 'i': 'web-entrena-con-tus-padres'}, {'f': 'og/a-moverse.jpg', 't': 'Tus ejercicios de hoy', 's': 'Cuatro, con dibujos y una voz que cuenta. Toca para empezar.', 'e': 'Un cuarto de hora', 'i': 'web-entrena-con-tus-padres'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
# firma, datos para buscadores, imagen para compartir, buscador, mapa del sitio y desde donde se llega (publica desde el 24/12/2026, con el OK de Pelayo; a-moverse/ sigue con noindex)
FECHAS[EP] = EP_F
_h = open(f'{SAL}/{EP}', encoding='utf-8').read(); _m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S)
_h = _h[:_m.end()] + firma(EP) + _h[_m.end():]
_h = _h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Entrena con tus padres', 'description': _EP_DES, 'url': WEB + EP, 'image': f'{WEB}og/entrena-con-tus-padres.jpg', 'inLanguage': 'es', 'isAccessibleForFree': True, 'datePublished': EP_F, 'dateModified': EP_F, 'author': PERSONA,
    'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}}, ensure_ascii=False) + '</script></head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
_h, _k = re.subn(r'(<nav class="sigue".*?<a class="der" href=")[^"]*("><small>Siguiente</small><b>)[^<]*', r'\g<1>baraja.html\g<2>La baraja FBE', _h, count=1, flags=re.S); assert _k == 1
open(f'{SAL}/{EP}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/entrena-con-tus-padres.jpg">'))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Entrena con tus padres', 'u': EP, 'd': _EP_DES, 'k': 'padres madre padre mayores abuelos abuela casa whatsapp enlace mandar ejercicios silla encimera garrafa equilibrio 60 70 80 años envejecer caidas', 'y': 'Herramienta'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [EP]
_parchea('aprende.html', '<a href="baraja.html">La baraja FBE</a>', f'<a href="{EP}">Entrena con tus padres</a><a href="baraja.html">La baraja FBE</a>')
_parchea('herramientas.html', '<div class="herr-mas sube"><h2 class="herr-mas-t">', f'<p class="sec-enl sube"><b>Para tus padres</b><a href="{EP}">Entrena con tus padres</a><a href="hoja-nevera.html">Hoja para la nevera</a><a href="baraja.html">La baraja FBE</a></p><div class="herr-mas sube"><h2 class="herr-mas-t">')
_parchea('baraja.html', '<a href="hoja-nevera.html">Cuatro ejercicios, para la nevera</a>', f'<a href="{EP}">Entrena con tus padres</a><a href="hoja-nevera.html">Cuatro ejercicios, para la nevera</a>')
_parchea('boletin-la-fuerza-de-tus-padres.html', '<p class="art-orig">', f'<p class="sec-enl"><b>Para hacerlo con ellos</b><a href="{EP}">Mándales los ejercicios al móvil</a><a href="hoja-nevera.html">La hoja para la nevera</a></p><p class="art-orig">')
print('padres: dibujos de los ejercicios', sum(k.startswith('ep-') for k in _EP_IMG), 'de 62 · cromos', sum(bool(x) for x in _EP_CR), 'de 12')
