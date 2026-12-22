# Guías gratuitas de los vídeos anteriores, con el diseño nuevo (22/12/2026): una página por guía con su formulario, y el PDF en pdf/.
# Datos: guias-pdf/guias.json (ficha), guias-pdf/datos/<id>.json (texto) y guias-pdf/paginas.json (páginas y peso, de publica.py). Los PDF y sus
# muestras (pdf/<archivo>.pdf y -0, -1, -2.webp) no salen de aquí: los deja guias-pdf/publica.py. Lo ejecuta interior.py antes de cruces.py.
# Formulario propio que envía a MailerLite («Guías (web) · todas», doble confirmación), con la guía pedida en dos campos ocultos; una sola
# automatización manda el correo con su enlace. Fuera del sitemap. Se llega desde guias-gratis.html (guias_gratis.py), la ficha de cada vídeo y su artículo.
GW_FORM = '207540036333209439'
_GW = json.load(open('guias-pdf/guias.json', encoding='utf-8')); _GWP = json.load(open('guias-pdf/paginas.json', encoding='utf-8'))
import re, html
_gs = {'re': re, 'html': html}; _px = open('guias-pdf/pinta.py', encoding='utf-8').read()
exec(_px[_px.index('NOCHE ='):_px.index('def celda(')], _gs)  # frase, cab y mk: las mismas reglas de mayúsculas que en el PDF
def _gw_ind(d):
    r = []
    for x in d['indice']:
        m = re.match(r'^\*\*(\d+)\*\*(.+)$', x)
        if m: r.append(re.sub(r' \(\d+\)', '', _gs['cab'](m[2].strip())))
    return [x for x in r if not re.match(r'(?i)para llevarte a casa$', x)]
GW_JS = r"""(function(){var f=document.getElementById('gw-f');if(!f||!window.fetch||!window.FormData)return;var b=f.querySelector('button'),e=document.getElementById('gw-e'),c=f.elements['fields[email]'],t=b.textContent;
function mal(x){e.textContent=x;e.hidden=false;c.setAttribute('aria-invalid','true');c.focus();b.disabled=false;b.textContent=t}
c.addEventListener('input',function(){e.hidden=true;c.removeAttribute('aria-invalid')});
f.addEventListener('submit',function(ev){ev.preventDefault();if(f.elements.web.value)return;var v=c.value.trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return mal('Revisa el correo: falta algo o sobra un espacio.');
b.disabled=true;b.textContent='Enviando…';var d=new FormData(f);d.delete('web');d.set('fields[email]',v);
fetch(f.action,{method:'POST',body:d,headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(r){if(!r.success)return mal('MailerLite no ha aceptado ese correo. Revísalo o prueba con otro.');
f.hidden=true;var s=document.getElementById('gw-ok');s.hidden=false;s.focus();s.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});if(window.umami)umami.track('Guía gratuita',{guia:f.getAttribute('data-guia')})
}).catch(function(){mal('No he podido enviarlo. Comprueba la conexión y vuelve a probar.')})})})();"""
_gw_vid = {}
for _v in VIDS:
    _g = _VXJ.get(_v['id'], {}).get('g', '')
    if _g.startswith('guia-') and _g.endswith('.html'): _gw_vid[_g[:-5]] = _v
GW_PAGS, GW_OG = [], []
for _i, _f in _GW.items():
    if _i[0] == '_': continue
    _d = json.load(open(f'guias-pdf/datos/{_i}.json', encoding='utf-8')); _a = _f['archivo']; _p = _GWP[_i]; _arch = _a + '.html'
    for _s in ('.pdf', '-0.webp', '-1.webp', '-2.webp'):
        if not os.path.exists(f'{SAL}/pdf/{_a}{_s}'): print('AVISO guías: falta', f'pdf/{_a}{_s}')
    _t = _gs['frase'](_d['titulo']); _sub = _f.get('sub') or re.sub(r'^\((.*)\)$', r'\1', _d['sub']); _sub = _sub[:1].upper() + _sub[1:] + ('' if _sub.endswith('.') else '.')
    if len(_sub) < 45: _sub = _f['sub_web']
    _vi = _gw_vid.get(_a)
    if not _vi: print('AVISO guías: ningún vídeo enlaza', _arch)
    for _x, _u in _f['sigue']:
        if not os.path.exists(f'{SAL}/{_u.split("#")[0]}'): print('AVISO guías: no existe', _u, 'en', _i)
    _ar = VID_ART.get(_vi['id']) if _vi else None
    _ver = (f'<li><a href="videos.html#v-{_vi["id"]}"><b>El vídeo</b><span>{_html.escape(_vi["t"])}</span></a></li>' if _vi else '') + (f'<li><a href="{_ar}"><b>El artículo</b><span>Lo mismo, para leer en unos minutos</span></a></li>' if _ar and os.path.exists(f'{SAL}/{_ar}') else '') + ''.join(f'<li><a href="{u}"><b>Para seguir</b><span>{x}</span></a></li>' for x, u in _f['sigue'][:1])
    _cam = f'<details class="gw-c sube"><summary>Qué ha cambiado en esta edición</summary><ul class="marcas">{"".join(f"<li>{_gs["mk"](c)}</li>" for c in _f["cambios"])}</ul></details>' if _f.get('cambios') else ''
    pagina(_arch, _t, f'Guía gratuita en PDF, {_p["n"]} páginas. {_sub}'[:300], _t if _t[-1] in '.?!' else _t + '.', _sub, f'''
<section><div class="in dos gw">
  <div class="sube"><div class="entrada"><h2>Qué hay dentro</h2><p>{_p["n"]} páginas en PDF, revisadas en diciembre de 2026, con todos sus estudios al final.</p></div>
    <ol class="gw-i">{"".join(f"<li>{x}</li>" for x in (_html.escape(y, quote=False) for y in _gw_ind(_d)))}</ol>{_cam}</div>
  <div class="gw-caja sube" id="guia">
    <form id="gw-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/{GW_FORM}/subscribe" method="post" target="_blank" novalidate data-guia="{_i}">
      <h2>Te la mando</h2>
      <label for="gw-m">Tu correo</label><input id="gw-m" type="email" name="fields[email]" autocomplete="email" inputmode="email" required aria-describedby="gw-e gw-n" placeholder="nombre@correo.com">
      <label for="gw-o">Tu nombre <small>(si quieres)</small></label><input id="gw-o" type="text" name="fields[name]" autocomplete="given-name">
      <p class="gw-web" aria-hidden="true"><label>No rellenes esto<input type="text" name="web" tabindex="-1" autocomplete="off"></label></p>
      <input type="hidden" name="fields[guia_pedida]" value="{_a}"><input type="hidden" name="fields[titulo_guia_pedida]" value="{_html.escape(_t)}"><input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
      <p class="gw-mal" id="gw-e" role="alert" hidden></p>
      <button class="btn" type="submit">Quiero la guía</button>
      <p class="gw-n" id="gw-n">Te llega la guía y, cada domingo, el boletín. Te das de baja cuando quieras. <a href="{PRIV}">Privacidad</a>.</p>
    </form>
    <div id="gw-ok" class="gw-ok" tabindex="-1" hidden><h2>Aquí la tienes</h2><p><a class="btn" href="pdf/{_a}.pdf">Abrir la guía</a><small>PDF · {_p["kb"]} KB</small></p>
      <p><b>Mira tu correo.</b> Si es la primera vez que te apuntas, te pido un clic para confirmar que eres tú; sin él no te puedo escribir. Si no lo ves, busca en Spam o en Promociones.</p></div>
  </div>
</div></section>
<section class="hoja"><div class="in"><div class="entrada sube"><h2>Dos páginas de muestra</h2></div>
<div class="gw-m sube" role="group" aria-label="Páginas de muestra">{"".join(f'<img src="pdf/{_a}-{k}.webp" alt="Una página de la guía" width="640" height="{_p["alto"]}" loading="lazy">' for k in (1, 2))}</div></div></section>
<section><div class="in"><div class="entrada sube"><h2>Del mismo tema</h2></div><ul class="gw-v sube">{_ver}<li><a href="guias-gratis.html"><b>Todas las guías gratuitas</b><span>Una por vídeo, juntas en una página</span></a></li></ul>
<p class="gw-n sube">Es información general, no una prescripción para tu caso. Si tienes una enfermedad o tomas medicación, coméntalo con tu médico.</p></div></section>
<script>{GW_JS}</script>''', cta='<div class="cta"><a class="btn claro" href="#guia">Quiero la guía</a></div>', cierre_t=('¿Y si lo aplicamos a tu caso?', 'Cuéntame tu caso en el formulario. Te respondo yo.'),
      lado=f'<div class="gw-p"><img src="pdf/{_a}-0.webp" alt="Portada de la guía «{_html.escape(_t)}»" width="640" height="{_p["alto"]}" fetchpriority="high"></div>', padre=('guias-gratis.html', 'Guías gratuitas'))
    _h = open(f'{SAL}/{_arch}', encoding='utf-8').read(); _m = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_m) == 1
    open(f'{SAL}/{_arch}', 'w', encoding='utf-8').write(_h.replace(_m, f'<meta property="og:image" content="{WEB}og/{_a}.jpg">'))
    GW_OG.append({'f': f'og/{_a}.jpg', 't': _t if len(_t) < 47 else _f['corto'], 's': f'Guía gratuita en PDF, {_p["n"]} páginas.', 'e': 'Guía gratuita', 'i': _f['img']}); GW_PAGS.append(_arch)
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] not in {y['f'] for y in GW_OG}] + GW_OG; open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
print(f'guías gratuitas: {len(GW_PAGS)} páginas')
