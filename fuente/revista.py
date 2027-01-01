# Archivo de la Revisión de evidencia (22/12/2026). El número 0, abierto, sale entero en revision-numero-0.html; revision-archivo.html
# busca en todos los estudios. Los números de pago van cifrados (revision-numeros/<n>.cif, los escribe revision-numeros/cifrar.py): su texto y
# sus claves NO están en este repositorio, que es público. La clave llega en el enlace del correo de cada mes (…/revision-archivo.html#clave=N.XXXX)
# y abre ese número y todos los anteriores. Estilos .rv-* en dic.css. Prueba: revista.mjs. Lo ejecuta interior.py después de prensa.py.
import glob as _rg, shutil as _rs
exec(open('revision-numeros/ficha.py', encoding='utf-8').read())
_RV0 = json.load(open('revision-numeros/0.json', encoding='utf-8'))
_RVC = sorted((json.load(open(p, encoding='utf-8')) for p in _rg.glob('revision-numeros/*.pub.json')), key=lambda d: -d['n'])
os.makedirs(f'{SAL}/revision-numeros', exist_ok=True)
for _d in _RVC: _rs.copyfile(f'revision-numeros/{_d["n"]}.cif', f'{SAL}/revision-numeros/{_d["n"]}.cif')
_RV_AP = f'<div class="calc sube medios-calc">{sec_ic("libro")}<div><h3>Seis estudios nuevos cada mes</h3><p>La Revisión sale el último viernes de cada mes, en tu correo.</p></div><div><a class="btn claro" href="revision/">Ver la Revisión</a></div></div>'
_rv_ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'PublicationIssue', 'issueNumber': '0', 'name': 'Revisión de evidencia FBE, número 0', 'datePublished': _RV0['fecha'], 'inLanguage': 'es', 'isAccessibleForFree': True, 'url': WEB + 'revision-numero-0.html',
    'isPartOf': {'@type': 'Periodical', 'name': 'Revisión de evidencia FBE'}, 'author': {'@type': 'Person', 'name': 'Pelayo Fernández Cidón', 'url': WEB + 'quien-soy.html'}, 'about': [f['tema'] for f in _RV0['fichas']]}, ensure_ascii=False) + '</script>'
pagina('revision-numero-0.html', 'Revisión de evidencia, número 0', 'Seis estudios de noviembre de 2026 en fichas de un minuto: qué hicieron, qué encontraron, cuánto fiarse y qué cambia en consulta y en el gimnasio.',
  'Seis estudios del mes y qué cambian.', 'El número 0 de la Revisión de evidencia, abierto y entero: seis fichas de un minuto.', f'''
<section><div class="in rv-an"><p class="rv-fi sube">27 de noviembre de 2026 · <a href="quien-soy.html">Pelayo Fernández Cidón</a>, médico internista</p>
<div class="rv-mi sube"><h2>En un minuto</h2><ol>{"".join(f'<li><a href="#n0-f{i}"><b>{f["frase"][0]}</b>: {rv_in(f["frase"][1])}</a>{rv_cert(f["nivel"])}</li>' for i, f in enumerate(_RV0["fichas"], 1))}</ol></div>
<details class="rv-gl rv-le"><summary>Cómo leer las fichas</summary><p>Cada ficha dice qué hicieron, qué encontraron, cuánto fiarse y qué cambia: lo que haría distinto mañana, o «nada todavía» si es el caso.</p>
<dl><dt>{rv_cert("ALTA")}</dt><dd>Metaanálisis de ensayos o ensayo grande y bien hecho. Difícil que cambie.</dd><dt>{rv_cert("MODERADA")}</dt><dd>Ensayo pequeño o con limitaciones, o cohortes grandes y coherentes. Puede matizarse.</dd><dt>{rv_cert("BAJA")}</dt><dd>Piloto, observacional pequeño o resultados indirectos. Sirve para pensar, no para recomendar.</dd></dl></details>
{rv_numero(_RV0)}
<p class="rv-av">Resume estudios publicados con fines divulgativos: no sustituye a la valoración de un médico, al juicio clínico ni a un plan de ejercicio individual.</p></div></section>
<section class="hoja"><div class="in">{_RV_AP}
<p class="sec-enl sube"><b>Sigue por aquí</b><a href="revision-archivo.html">Buscar en todos los estudios</a><a href="mapa-evidencia.html">Mapa de la evidencia</a><a href="evidencia.html">Cómo trabajo la evidencia</a></p></div></section>''',
  cta='<div class="cta"><a class="btn claro" href="#n0-f1">Leer las fichas</a><a class="enl" href="revision-archivo.html">Buscar un estudio</a></div>', extra=_rv_ld, padre=('revision-archivo.html', 'Archivo de la Revisión'))
_rv_n = len(_RV0['fichas'])
_rv_cerr = ''.join(f'''<div class="rv-ce1 sube" data-n="{d["n"]}"><h3>Número {d["n"]} <small>{d["mes"]}</small></h3><ul>{"".join(f"<li><b>{_html.escape(t)}</b> <span>{_html.escape(r)}</span></li>" for t, r in d["temas"])}</ul></div>''' for d in _RVC)
RV_JS = r"""(function(){var D=document,q=D.getElementById('rv-q'),L=D.getElementById('rv-lista'),R=D.getElementById('rv-r'),V=D.getElementById('rv-num'),c='',LS='fbe-rev-clave';if(!q)return;
function N(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
function filtra(){var w=N(q.value).match(/[a-z0-9]{2,}/g)||[],n=0,li=L.children,i;for(i=0;i<li.length;i++){var b=' '+li[i].getAttribute('data-b'),ok=(!c||li[i].getAttribute('data-c')===c)&&w.every(function(x){return b.indexOf(' '+(x.length>5?x.replace(/(es|s)$/,''):x))>=0});li[i].hidden=!ok;if(ok)n++}
R.textContent=(w.length||c)?(n?(n===1?'1 estudio':n+' estudios'):'Nada con esas palabras. Prueba con otra: «tensión», «proteína», «ingreso».'):li.length+' estudios'}
q.addEventListener('input',filtra);[].forEach.call(D.querySelectorAll('.rv-op button'),function(b){b.addEventListener('click',function(){c=b.getAttribute('aria-pressed')==='true'?'':b.getAttribute('data-c');[].forEach.call(D.querySelectorAll('.rv-op button'),function(x){x.setAttribute('aria-pressed',String(!!c&&x.getAttribute('data-c')===c))});filtra()})});
/* numeros de pago: la clave viene en el enlace del correo y no sale del dispositivo */
var A=D.getElementById('rv-abre');function lee(t){var m=/clave=(\d+)\.([\w-]{22})/.exec(t||'')||/^\s*(\d+)\.([\w-]{22})\s*$/.exec(t||'');return m?{n:+m[1],k:m[2]}:null}
function b64(s){s=atob(s.replace(/-/g,'+').replace(/_/g,'/'));var u=new Uint8Array(s.length),i;for(i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u}
function dice(t){var p=D.getElementById('rv-est');if(p)p.textContent=t}
function abre(k){return fetch('revision-numeros/'+k.n+'.cif').then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return crypto.subtle.importKey('raw',b64(k.k),'AES-GCM',false,['decrypt']).then(function(c){return crypto.subtle.decrypt({name:'AES-GCM',iv:new Uint8Array(b,0,12)},c,new Uint8Array(b,12))})}).then(function(b){var d=JSON.parse(new TextDecoder().decode(b)),z=D.querySelector('.rv-ce1[data-n="'+d.n+'"]'),s=D.createElement('section');if(z)z.hidden=true;
s.className='rv-an rv-ab';s.id='n'+d.n;s.hidden=true;s.innerHTML='<h2 tabindex="-1">Número '+d.n+' <small>'+d.mes+'</small></h2>'+d.fichas;V.appendChild(s);var t=D.createElement('ul');t.innerHTML=d.tarjetas;[].slice.call(t.children).reverse().forEach(function(x){var r=null;[].some.call(L.children,function(y){if(+y.getAttribute('data-n')<d.n){r=y;return true}});x.setAttribute('data-n',d.n);L.insertBefore(x,r)});filtra();return d.k?abre({n:d.n-1,k:d.k}):1})}
function ve(){var m=/^#n(\d+)(-f\d+)?$/.exec(location.hash);if(!m)return;var s=D.getElementById('n'+m[1]);if(!s||!s.classList.contains('rv-ab'))return;[].forEach.call(V.children,function(x){x.hidden=x!==s});var e=m[2]?D.getElementById(location.hash.slice(1)):s;if(e)e.scrollIntoView()}
addEventListener('hashchange',ve);
if(A&&window.crypto&&crypto.subtle){var k=lee(location.hash),g;try{g=JSON.parse(localStorage.getItem(LS)||'null')}catch(e){}
if(k)history.replaceState(null,'',location.pathname);if(g&&k&&g.n>k.n)k=g;k=k||g;
var prueba=function(x,aviso){return abre(x).then(function(){try{localStorage.setItem(LS,JSON.stringify(x))}catch(e){}A.classList.add('rv-hecho');dice('Abierto hasta el número '+x.n+' en este dispositivo.');ve()},function(){dice(aviso)})};
if(k)prueba(k,'Ese enlace no ha abierto nada. Usa el del último número que te llegó.');
A.addEventListener('submit',function(e){e.preventDefault();var x=lee(A.querySelector('input').value);if(!x){dice('Pega el enlace entero, tal como viene en el correo.');return}prueba(x,'Ese enlace no abre ningún número. Usa el del último que te llegó.')})}
filtra()})();"""
# las clases de las fichas cerradas, a la vista de estilos.mjs (el CSS por página quita las que no encuentra)
_rv_cl = '<!-- fichas cerradas: ' + ' '.join(sorted({c for x in re.findall(r'class="([^"{]+)"', open(f'{SAL}/revision-numero-0.html', encoding='utf-8').read().partition('<main')[2].partition('</main>')[0]) for c in x.split()} | {'rv-ma', 'rv-ap', 'rv-igual', 'rv-otra', 'rv-ns'})) + ' dl dt dd article strong em blockquote summary details h2 h3 h4 ul ol li p i u s b small span div img -->'
_rv_suscr = f'''<section class="hoja" id="numeros"><div class="in"><div class="entrada sube"><h2>Para suscriptores</h2><p>Desde el número 2, el correo de cada mes lleva un enlace que abre ese número y todos los anteriores.</p></div>
<form class="rv-abre sube" id="rv-abre"><label for="rv-k">¿Lo abres en otro dispositivo? Pega aquí el enlace del último número</label><div><input id="rv-k" type="text" autocomplete="off" autocapitalize="off" spellcheck="false"><button class="btn" type="submit">Abrir</button></div><p id="rv-est" role="status"></p></form>
<div class="rv-ces">{_rv_cerr}</div></div></section>''' if _RVC else ''
pagina('revision-archivo.html', 'Archivo de la Revisión de evidencia', 'Busca en los estudios de la Revisión de evidencia FBE: qué hicieron, qué encontraron, cuánto fiarse y qué cambia en consulta y en el gimnasio.',
  'Todos los estudios de la Revisión.', 'Busca un tema, un fármaco o un ejercicio y ve directo a su ficha.', f'''
<section><div class="in"><h2 class="oculto">Buscar un estudio</h2><div class="rv-bu sube"><label for="rv-q">Qué buscas</label><input id="rv-q" type="search" placeholder="tensión, proteína, hospital…" autocomplete="off"><div class="rv-op" role="group" aria-label="Cuánto fiarse">{"".join(f'<button type="button" data-c="{RV_N[k][0]}" aria-pressed="false">{RV_N[k][1]}</button>' for k in RV_N)}</div><p id="rv-r" role="status">{_rv_n} estudios</p></div>
<ul class="rv-li" id="rv-lista">{"".join(rv_tarjeta(0, i, f, f"revision-numero-0.html#n0-f{i}").replace("<li ", '<li data-n="0" ', 1) for i, f in enumerate(_RV0["fichas"], 1))}</ul>
<div id="rv-num"></div></div></section>{_rv_suscr}
<section{"" if _RVC else ' class="hoja"'}><div class="in">{_RV_AP}
<p class="sec-enl sube"><b>Sigue por aquí</b><a href="revision-numero-0.html">Leer el número 0 entero</a><a href="mapa-evidencia.html">Mapa de la evidencia</a><a href="glosario.html">Glosario</a></p></div></section>
{_rv_cl}<script>{RV_JS}</script>''', cta='<div class="cta"><a class="btn claro" href="#rv-q">Buscar</a><a class="enl" href="revision-numero-0.html">Leer el número 0</a></div>', padre=('profesionales.html', 'Profesionales'))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Archivo de la Revisión de evidencia', 'u': 'revision-archivo.html', 'd': 'Busca en los estudios de la Revisión.', 'k': 'revisión evidencia estudios número archivo suscriptores', 'y': 'Página'})
for _i, _f in enumerate(_RV0['fichas'], 1): _ix.append({'t': _f['titulo'], 'u': f'revision-numero-0.html#n0-f{_i}', 'd': _f['frase'][1][0].upper() + _f['frase'][1][1:], 'k': _f['tema'] + ' ' + _f['fuente'].split(' · ')[0] + ' revisión de evidencia', 'y': 'Estudio'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['revision-archivo.html', 'revision-numero-0.html']
print('revista: número 0 y archivo,', len(_RVC), 'números cerrados')
# enlaces desde las páginas hermanas
for _f, _a, _b in (('profesionales.html', '<b>Todas juntas</b>', '<b>Todas juntas</b><a href="revision-archivo.html">Archivo de la Revisión de evidencia</a>'),
                   ('mapa-evidencia.html', '<b>Más</b>', '<b>Más</b><a href="revision-archivo.html">Archivo de la Revisión de evidencia</a>'),
                   ('evidencia.html', '<b>Compruébalo tú</b>', '<b>Compruébalo tú</b><a href="revision-archivo.html">Archivo de la Revisión de evidencia</a>')):
    _h = open(f'{SAL}/{_f}', encoding='utf-8').read(); assert _h.count(_a) == 1, _f; open(f'{SAL}/{_f}', 'w', encoding='utf-8').write(_h.replace(_a, _b))
