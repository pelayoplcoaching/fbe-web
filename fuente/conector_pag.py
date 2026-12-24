# ===== chatgpt-y-claude.html y privacidad-conector.html (24/12/2026): la ayuda y la privacidad del conector (conector/) =====
# La ayuda es tambien la «documentation URL» que piden los dos directorios y la nota de privacidad, su «privacy policy URL»: por eso llevan un resumen en ingles. No borrarlas ni cambiarles la direccion.
# Lo ejecuta interior.py despues de baraja.py. La biblioteca que busca el conector la escribe conector.py, al final del todo. Estilos al final de equi.css («EL CONECTOR»), prefijo cg-.
CG = 'chatgpt-y-claude.html'; CGP = 'privacidad-conector.html'; CG_F = '2026-12-24'
CG_URL = os.environ.get('FBE_CONECTOR_URL', 'https://conector.fuerzabasadaenevidencia.com/mcp')
CG_CLAUDE = 'https://claude.ai/customize/connectors?modal=add-custom-connector&amp;connectorName=Fuerza%20Basada%20en%20Evidencia&amp;connectorUrl=' + CG_URL.replace(':', '%3A').replace('/', '%2F')
_cg_p = next(p for p in PREG if p['s'] == 'creatina-con-cafe')
_CG_CHAT = (f'<figure class="cg-chat"><div class="cg-yo">¿Puedo tomar la creatina con el café? Búscalo en Fuerza Basada en Evidencia.</div>'
            f'<div class="cg-ia"><span class="cg-bus"><i></i>Ha buscado en Fuerza Basada en Evidencia</span><p>{_cg_p["c"]}</p><p>Lo único que Pelayo no haría es dejarla preparada desde la noche anterior.</p>'
            f'<a class="cg-fte" href="{_cg_p["arch"]}">{LOBO}<span><b>{_cg_p["p"]}</b><small>fuerzabasadaenevidencia.com</small></span></a></div><figcaption>Ejemplo de respuesta</figcaption></figure>')
_CG_EJ = ['Busca en Fuerza Basada en Evidencia: ¿puedo hacer pesas si tengo la tensión alta?', '¿En qué minuto de sus vídeos explica Fuerza Basada en Evidencia la prueba de la silla?', '¿Qué dice Fuerza Basada en Evidencia del colágeno? Dame el enlace.',
          'Resume lo que ha publicado Fuerza Basada en Evidencia sobre proteína a partir de los 65.', '¿Qué estudios cita Fuerza Basada en Evidencia sobre caminar después de comer?', '¿Cuál es el último vídeo de Fuerza Basada en Evidencia?']
_CG_FAQ = [('Contesta, pero no busca aquí', 'Pídeselo por su nombre: «búscalo en Fuerza Basada en Evidencia». Si tampoco, mira en los ajustes de tu asistente que el conector esté activado para esa conversación.'),
           ('Dice que no puede conectar', f'Comprueba que la dirección está entera y termina en <b>/mcp</b>. Si está bien, espera unos minutos y vuelve a probar. Si sigue igual, <a href="{ESCRIBE}">escríbeme</a>.'),
           ('Me ha dado un dato que no sale en el enlace', f'Fíate del enlace. El asistente redacta con sus palabras y a veces mezcla cosas de otros sitios. Si ves un error, <a href="{ESCRIBE}">cuéntamelo</a>.'),
           ('Quiero quitarlo', 'En Claude, en «Personalizar» y «Conectores». En ChatGPT, en «Plugins». Se quita en el momento y no queda nada guardado.')]
_CG_DES = 'Un conector gratuito para que ChatGPT o Claude busquen en los vídeos, artículos y respuestas de Fuerza Basada en Evidencia y te contesten con el enlace.'
_cg_n = lambda k: sum(1 for _ in k)
_CG_JS = "document.querySelectorAll('[data-cg]').forEach(function(b){b.addEventListener('click',function(){var t=b.dataset.cg,s=b.querySelector('span')||b,o=s.textContent;function ok(){s.textContent='Copiado';setTimeout(function(){s.textContent=o},1600)}if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,function(){});else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()}})});"
def _cg_cop(t, tx='Copiar'): return f'<button type="button" class="copiar-t" data-cg="{_html.escape(t)}"><span>{tx}</span></button>'
pagina(CG, 'FBE en ChatGPT y Claude', _CG_DES, 'Pregúntale a FBE desde ChatGPT o Claude.', 'Un conector gratuito que busca en mis vídeos, artículos y respuestas. Te contesta tu asistente, con el enlace de dónde lo saca.', f'''
<section id="anadir"><div class="in"><div class="entrada sube"><h2>Se añade una vez</h2><p>No hace falta cuenta en esta web ni contraseña. Usas tu asistente de siempre. Mejor desde el ordenador.</p></div>
  <div class="cg-dos">
    <article class="cg-paso sube" id="claude"><h3>En Claude</h3><ol><li>Pulsa el botón. Se abre Claude con el nombre y la dirección puestos, y te avisa de que vienen de un enlace.</li><li>Pulsa «Continuar» y después «Añadir». No pide contraseña.</li><li>En el chat, escribe tu pregunta y pide que la busque en Fuerza Basada en Evidencia.</li></ol>
      <p><a class="btn" href="{CG_CLAUDE}" target="_blank" rel="noopener" data-umami-event="Conector: Claude">Añadir a Claude</a></p><small>Vale también con la cuenta gratuita, que admite un conector de este tipo.</small></article>
    <article class="cg-paso sube" id="chatgpt"><h3>En ChatGPT</h3><ol><li>Abre <a href="https://chatgpt.com/plugins" target="_blank" rel="noopener" data-umami-event="Conector: ChatGPT">los plugins de ChatGPT</a> y pulsa el botón «+».</li><li>Elige «Add custom MCP server» y pega la dirección de abajo, sin autenticación.</li><li>Acepta el aviso y créalo como plugin.</li></ol>
      <small>Según tu plan, puede que ChatGPT no te enseñe esa opción.</small></article>
  </div>
  <div class="cg-dir sube"><div><small>La dirección del conector</small><code>{CG_URL}</code></div>{_cg_cop(CG_URL, "Copiar la dirección")}</div>
</div></section>
<section class="hoja" id="preguntas"><div class="in"><div class="entrada sube"><h2>Qué puedes preguntarle</h2><p>Copia una y cámbiala a tu gusto.</p></div>
  <ul class="cg-ej">{"".join(f'<li class="sube"><p>{x}</p>{_cg_cop(x)}</li>' for x in _CG_EJ)}</ul>
</div></section>
<section id="limites"><div class="in"><div class="entrada sube"><h2>Qué hace y qué no</h2></div>
  <ul class="ay-lista sube"><li><b>Busca solo en lo que ya he publicado.</b> Si de algo no he hablado, te lo dice.</li>
  <li><b>Redacta tu asistente, no yo.</b> Puede resumir mal. Por eso cada respuesta trae el enlace: ábrelo antes de darla por buena.</li>
  <li><b>No es una consulta.</b> No me llega lo que preguntas y no conozco tu caso. Para lo tuyo, tu médico.</li>
  <li><b>No guarda nada.</b> Ni la pregunta ni quién la hace. Está explicado en la <a href="{CGP}">privacidad del conector</a>.</li></ul>
</div></section>
<section class="hoja" id="problemas"><div class="in"><div class="entrada sube"><h2>Si algo no va</h2></div>
  <div class="faq sube">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in _CG_FAQ)}
  <details lang="en"><summary>In English</summary><p>This is a free, read-only MCP connector for ChatGPT and Claude. It searches the public library of Fuerza Basada en Evidencia, an educational site in Spanish by Pelayo Fernández Cidón, internal medicine physician and strength coach. It needs no account and stores no data. Server URL: <code>{CG_URL}</code></p>
  <p>Four tools: <b>search</b> returns literal passages with their public URL, <b>fetch</b> returns the full text of one item, <b>find_video_moment</b> finds the minute of a YouTube video where a topic is discussed, and <b>list_recent</b> lists the latest videos, articles and news. When a topic has not been published, the tools say so. The content is general education and does not replace medical advice.</p></details></div>
</div></section>
{_bc_bloque(None)}
<script>{_CG_JS}</script>''',
  cta=f'<div class="cta"><a class="btn claro" href="{CG_CLAUDE}" target="_blank" rel="noopener" data-umami-event="Conector: Claude">Añadir a Claude</a><a class="enl" href="#chatgpt">En ChatGPT</a></div>' + datos((str(len(VIDS)), 'vídeos, por minutos'), (str(len(PREG)), 'preguntas contestadas'), (str(len(MAPA)), 'estudios comentados')),
  lado=_CG_CHAT, cierre_t=('¿Lo tuyo no cabe en una pregunta?', 'Cuéntame tu caso en el formulario y te respondo yo.'), padre=('aprende.html', 'Aprende'))
FECHAS[CG] = CG_F
_h = open(f'{SAL}/{CG}', encoding='utf-8').read(); _m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S)
_h = _h[:_m.end()] + firma(CG) + _h[_m.end():]
_h = _h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'FBE en ChatGPT y Claude', 'description': _CG_DES, 'url': WEB + CG, 'image': f'{WEB}og/chatgpt-y-claude.jpg', 'inLanguage': 'es', 'isAccessibleForFree': True, 'datePublished': CG_F, 'dateModified': CG_F, 'author': PERSONA,
    'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}}, ensure_ascii=False) + '</script></head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
open(f'{SAL}/{CG}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/chatgpt-y-claude.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/chatgpt-y-claude.jpg'] + [{'f': 'og/chatgpt-y-claude.jpg', 't': 'Pregúntale a FBE desde ChatGPT o Claude', 's': 'Busca en mis vídeos, artículos y respuestas, y te da el enlace.', 'e': 'Conector gratuito', 'i': 'web-chatgpt-y-claude'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'FBE en ChatGPT y Claude', 'u': CG, 'd': _CG_DES, 'k': 'chatgpt claude ia inteligencia artificial asistente conector plugin mcp preguntar', 'y': 'Página'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [CG]
_parchea('aprende.html', '<a href="novedades.html">Novedades</a>', f'<a href="{CG}">FBE en ChatGPT y Claude</a><a href="novedades.html">Novedades</a>')
_parchea('preguntas.html', '</main>', f'<section class="cg-pie-s"><div class="in"><p class="sec-enl sube"><b>¿Usas ChatGPT o Claude?</b><a href="{CG}">Pregúntale a FBE desde ahí</a></p></div></section></main>')

# la nota de privacidad del conector: aparte de la general, porque el conector no recoge nada de lo que cuenta aquella
pagina(CGP, 'Privacidad del conector', 'Qué recibe y qué no guarda el conector de Fuerza Basada en Evidencia para ChatGPT y Claude.', 'Privacidad del conector.', 'El conector para ChatGPT y Claude no guarda nada. Aquí está el detalle.', f'''
<section><div class="in"><div class="prosa">
<p><strong>Responsable:</strong> Pelayo Fernández Cidón. Contacto: {CM}. Mis datos completos y la privacidad del resto de la web están en la <a href="privacidad.html">política general</a>.</p>
<h2>Qué recibe</h2>
<p>Las palabras de búsqueda que le manda tu asistente, o el nombre de la pieza que quiere leer. Con eso busca en lo que he publicado y devuelve los textos con su enlace. Si el asistente añade datos técnicos, como el idioma o la zona aproximada, el conector no los lee.</p>
<h2>Qué no recibe ni pide</h2>
<p>Tu nombre, tu correo, tu cuenta, tu conversación ni tus datos de salud. No los escribas en la pregunta: para buscar no hacen falta.</p>
<h2>Para qué se usa y cuánto se guarda</h2>
<p>Se usa solo para contestar a esa búsqueda, en ese momento. No se guarda, no se hacen perfiles, no hay publicidad y no se entrena ninguna inteligencia artificial con ello.</p>
<h2>Quién más interviene</h2>
<ul class="marcas"><li><strong>Netlify</strong> aloja el conector. Para que funcione y por seguridad, puede registrar datos técnicos de la conexión, como la hora y la dirección IP de quien llama, que suele ser la del asistente y no la tuya. Los conserva según su propia política.</li><li><strong>Tu asistente</strong> (OpenAI en ChatGPT, Anthropic en Claude) trata tu conversación según la suya. Yo no la veo.</li></ul>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {CM}, y reclamar ante la <a href="https://www.aepd.es" rel="noopener">Agencia Española de Protección de Datos</a>. Como el conector no guarda nada tuyo, normalmente no habrá nada que borrar.</p>
<div lang="en"><h2>In English</h2>
<p><strong>Controller:</strong> Pelayo Fernández Cidón. Contact: {CM}.</p>
<p><strong>Data received:</strong> only the search words, or the id of the item to read, sent by your assistant. If the assistant adds technical hints, such as language or approximate location, the connector does not read them. It does not ask for or receive your name, email, account, conversation or health data.</p>
<p><strong>Purpose and retention:</strong> the words are used to answer that search and are not stored. There are no profiles, no advertising and no AI training.</p>
<p><strong>Recipients:</strong> Netlify hosts the connector and may log technical connection data, such as time and the calling IP address, under its own policy. Your assistant (OpenAI or Anthropic) handles your conversation under its own policy.</p>
<p><strong>Your controls:</strong> remove the connector at any time in your assistant’s settings, or write to {CM} to exercise your data protection rights.</p></div>
<p><small>Última actualización: 24 de diciembre de 2026.</small></p>
</div></div></section>''', extra='<meta name="robots" content="noindex">', padre=(CG, 'FBE en ChatGPT y Claude'))
print('conector: página de ayuda y privacidad ·', CG_URL)
