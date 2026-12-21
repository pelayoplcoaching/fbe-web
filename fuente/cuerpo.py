# Tu cuerpo, por partes (21/12/2026): cuerpo.html. Una figura con doce zonas; al tocar una, qué le hace el ejercicio (con palabras de
# Pelayo, sacadas de sus vídeos), el minuto en que lo dice, sus artículos y sus herramientas. El dibujo sale de ext/cuerpo-dibuja.py
# (cuerpo.json). Lo ejecuta interior.py después de mapa.py: usa ART, EN_MIN, VIDS y HM.
# Zona: (id, nombre, frase, [(vídeo, segundo de EN_MIN)], [artículos por slug], [herramientas o páginas])
CU_Z = [
 ('cerebro', 'Cerebro', 'El ejercicio lo protege. No por una molécula milagrosa: por muchas cosas a la vez.', [('KyIo6GbctGM', 1), ('t2rx-YiSJHE', None)], ['mioquinas-y-cerebro', 'como-tomar-creatina', 'soy-medico-y-abuso-de-la-cafeina'], ['cafeina.html']),
 ('hombros', 'Hombros y espalda', 'Por cada empuje, un tirón. Tirar es el movimiento que todo el mundo se salta porque no se ve en el espejo.', [('V_F0dKynTys', None)], ['volver-al-gimnasio-a-los-40', 'como-se-receta-la-fuerza'], ['calculadora-1rm.html', 'volumen-semanal.html']),
 ('pulmones', 'Tu motor', 'Es lo que te deja subir cuatro pisos sin ahogarte. Los médicos lo medimos con el VO2 max, y es lo que más predice.', [('1ah9vpIhEic', None), ('O8E-sm07riQ', None)], ['cinco-numeros-de-longevidad', 'cuatro-pruebas-de-fuerza'], ['zonas-pulso.html', 'actividad-oms.html']),
 ('corazon', 'Corazón', 'Con el entreno late más despacio en reposo y la tensión baja, también con las pesas.', [('9Dy_ncFGwK8', None), ('ZyGOIeDkmpE', None)], ['tension-alta-y-pesas', '220-menos-tu-edad'], ['tension.html', 'zonas-pulso.html']),
 ('higado', 'Hígado', 'Su grasa baja con ejercicio aeróbico, incluso cuando la báscula no se mueve.', [('lupvpmTEgWE', None), ('dK5Ys4KgQVM', None)], ['grasa-visceral-sin-escaner', 'tu-analitica-si-entrenas-fuerte'], ['cintura-altura.html']),
 ('rinones', 'Riñones', 'Si están sanos, ni la proteína ni la creatina los estropean. La creatinina sube porque hay más que filtrar.', [('QXWCjuXYvIg', None), ('mM7urfzBtO4', None)], ['creatina-y-rinones', 'cuanta-proteina-necesitas'], ['mitos.html#proteina-rinon']),
 ('barriga', 'Grasa de dentro', 'La que más daño hace no es la que pellizcas: es la que no ves. Se mide con una cinta.', [('lupvpmTEgWE', None), ('mu9V_Dqa-QA', None)], ['grasa-visceral-sin-escaner', 'imc-y-grasa-corporal'], ['cintura-altura.html']),
 ('sangre', 'Azúcar en sangre', 'Tu sangre es una bañera y tus músculos, el desagüe. Al moverte, se abre.', [('DY3y0rTOQqc', None), ('2-2uJmOwLdg', None)], ['diez-minutos-despues-de-comer', 'ejercicio-y-azucar', 'lipoproteina-a-analitica'], ['pasos.html']),
 ('muslos', 'Músculo', 'Desde los 35 se pierde en silencio, y la fuerza se va antes que el tamaño. Se frena con pesas y proteína.', [('MMxYuCIf630', None), ('x-Jve7a5kH8', None)], ['a-partir-de-los-35-pierdes-musculo', 'sarcopenia-farmacos-y-musculo', 'salir-andando-del-hospital'], ['silla-camara.html', 'volumen-semanal.html']),
 ('manos', 'Agarre', 'La fuerza con la que aprietas la mano predice el riesgo de morir mejor que la tensión arterial.', [('JCMV2c1fI_Y', None)], ['fuerza-de-prension', 'fuerza-por-edad'], ['prension.html']),
 ('rodillas', 'Rodillas', 'El cartílago es una esponja: se alimenta cuando lo aprietas y lo sueltas. Parar por si acaso le sienta mal.', [('5_EvJpdr0LQ', None), ('_MJvHGn3ZXM', None)], ['rodilla-que-duele', 'caminar-el-ejercicio-que-despreciamos', 'seis-suplementos-que-ya-no-compro'], ['semaforo-dolor.html']),
 ('pies', 'Equilibrio', 'Lo que evita caídas es el equilibrio y los gestos del día a día. Se entrena junto a la encimera.', [('EmNY6KhbAUg', None)], ['la-fuerza-de-tus-padres'], ['equilibrio.html', 'hoja-nevera.html'])]
_CU = json.load(open('cuerpo.json', encoding='utf-8'))
_CU_A = {a['slug']: a for a in ART}
_CU_V = {v['id']: v for v in VIDS}
_CU_MIN = {  # la idea de EN_MIN que mejor encaja con la zona, por el principio del texto
 'cerebro': ['El ejercicio sí', 'No es magia'], 'hombros': ['Cuatro patrones'], 'pulmones': ['VO2 max', 'Cuatro pisos'], 'corazon': ['En la revisión', 'El pulso'], 'higado': ['La sangre', 'Una ALT'],
 'rinones': ['La creatinina', 'Con riñones'], 'barriga': ['Tu cintura', 'Se puede'], 'sangre': ['Tu sangre', 'Cuando te'], 'muslos': ['La fuerza se', 'Diez días'], 'manos': ['Un aparato'], 'rodillas': ['El cartílago', 'El paseo'], 'pies': ['Los programas']}
def _cu_min(z, i, n):
    l = [m for m in EN_MIN[i] if m[2].startswith(_CU_MIN[z][n])]
    assert l, f'cuerpo: no encuentro «{_CU_MIN[z][n]}» en en-un-minuto.txt ({i})'
    return l[0]
def _cu_panel(z):
    id_, nom, fr, vs, arts, hs = z
    for s in arts: assert s in _CU_A, f'cuerpo: no existe el artículo {s}'
    vh = ''.join(f'<li><a href="videos.html#v-{i}&amp;t={m[0]}"><time>{m[1]}</time><span>{_html.escape(m[2])}<small>{_html.escape(_CU_V[i]["t"])}</small></span></a></li>' for n, (i, _) in enumerate(vs) for m in [_cu_min(id_, i, n)])
    ah = ''.join(f'<li><a href="{_CU_A[s]["arch"]}">{_html.escape(_CU_A[s].get("corto") or _CU_A[s]["titulo"])}</a></li>' for s in arts)
    hh = ''.join(f'<a class="cu-h" href="{u}">{_html.escape(_art_rel(u)[0])}</a>' for u in hs)
    return (f'<article class="cu-p" id="z-{id_}" data-z="{id_}"><h2>{nom}</h2><p class="cu-f">{fr}</p><h3>Escúchalo</h3><ul class="cu-v">{vh}</ul><h3>Léelo</h3><ul class="cu-a">{ah}</ul><h3>Mídelo</h3><p class="cu-hs">{hh}</p></article>')
def _cu_g(z):
    id_, nom = z[:2]; p = _CU['z'][id_]
    if id_ == 'sangre': return f'<g class="cu-z cu-sangre" data-z="{id_}" role="button" tabindex="0" aria-label="{nom}"><path class="cu-hit" d="{p}"/><path class="cu-o" d="{p}"/><path class="cu-fl" pathLength="100" d="{p}"/></g>'
    return f'<g class="cu-z cu-{id_}" data-z="{id_}" role="button" tabindex="0" aria-label="{nom}"><path class="cu-o" d="{p}"/></g>'
_ordz = {z[0]: z for z in CU_Z}
CU_SVG = (f'<svg class="cu-svg" viewBox="40 0 320 860" role="group" aria-label="Figura de un cuerpo con doce zonas"><defs><linearGradient id="cu-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="g1"/><stop offset="1" class="g2"/></linearGradient>'
          f'<radialGradient id="cu-r"><stop offset="0" class="r1"/><stop offset="1" class="r2"/></radialGradient></defs><ellipse class="cu-luz" cx="200" cy="420" rx="200" ry="420" fill="url(#cu-r)"/>'
          f'<ellipse class="cu-suelo" cx="200" cy="836" rx="112" ry="13"/><ellipse class="cu-suelo b" cx="200" cy="836" rx="140" ry="18"/><path class="cu-sil" d="{_CU["sil"]}"/>'
          + ''.join(_cu_g(_ordz[k]) for k in ('sangre', 'pulmones', 'corazon', 'higado', 'barriga', 'rinones', 'cerebro', 'hombros', 'manos', 'muslos', 'rodillas', 'pies')) + '</svg>')
CU_JS = r"""(function(){var C=document.getElementById('cu');if(!C)return;var Q=function(q){return [].slice.call(C.querySelectorAll(q))},P=document.getElementById('cu-pan');C.classList.add('vivo');
function quieto(){return matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.classList.contains('quieto')}
function elige(z,ir){Q('.cu-z,.cu-c').forEach(function(g){var si=g.dataset.z===z;g.classList.toggle('si',si);g.setAttribute('aria-pressed',String(si))});Q('.cu-p').forEach(function(p){p.hidden=p.dataset.z!==z});
 var c=C.querySelector('.cu-c.si');if(c&&c.parentNode.scrollWidth>c.parentNode.clientWidth)c.parentNode.scrollTo({left:c.offsetLeft-c.parentNode.clientWidth/2+c.offsetWidth/2,behavior:quieto()?'auto':'smooth'});
 if(ir){try{history.replaceState(null,'','#z-'+z)}catch(e){}var r=P.getBoundingClientRect();if(r.top>innerHeight*.72)P.scrollIntoView({block:'start',behavior:quieto()?'auto':'smooth'})}}
Q('.cu-z,.cu-c').forEach(function(g){g.addEventListener('click',function(){elige(g.dataset.z,true)});if(g.tagName!=='BUTTON')g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();elige(g.dataset.z,true)}})});
function hash(){var m=location.hash.match(/^#z-([a-z]+)$/);return m&&C.querySelector('.cu-p[data-z="'+m[1]+'"]')?m[1]:''}
elige(hash()||'corazon',false);addEventListener('hashchange',function(){var z=hash();if(z)elige(z,false)})})();"""
SEC_SIG['cuerpo.html'] = (('aprende.html', 'Aprende'), ('mapa-evidencia.html', 'Mapa de la evidencia'))
pagina('cuerpo.html', 'Tu cuerpo, por partes', 'Toca una parte del cuerpo y mira qué le hace el ejercicio: qué digo en los vídeos, con su minuto, qué leer y cómo medirlo.',
       'Toca una parte. Te cuento qué le hace el ejercicio.', 'Doce zonas. En cada una, lo que digo en los vídeos con su minuto, qué leer y cómo medirlo en casa.', f'''
<section class="cu-s"><div class="in"><div class="cu" id="cu">
  <div class="cu-fig sube">{CU_SVG}<div class="cu-cs" role="group" aria-label="Partes del cuerpo">{"".join(f'<button type="button" class="cu-c" data-z="{z[0]}" aria-pressed="false">{z[1]}</button>' for z in CU_Z)}</div></div>
  <div class="cu-pan" id="cu-pan" aria-live="polite">{"".join(_cu_panel(z) for z in CU_Z)}</div>
</div></div></section>
<section class="hoja"><div class="in"><p class="sec-enl sube"><b>Más</b><a href="mapa-evidencia.html">Mapa de la evidencia</a><a href="chequeo.html">Chequeo de 10 minutos</a><a href="videos.html">Todos los vídeos</a></p><p class="me-nota">El dibujo es orientativo. Esto es información general: no sustituye a tu consulta.</p></div></section>
<script>{CU_JS}</script>''')
_h = open(f'{SAL}/cuerpo.html', encoding='utf-8').read(); _h = _h.replace(f'<meta property="og:image" content="{WEB}og.png">', f'<meta property="og:image" content="{WEB}og/cuerpo.jpg">', 1); open(f'{SAL}/cuerpo.html', 'w', encoding='utf-8').write(_h)
_ol = json.load(open(_olf, encoding='utf-8')); _ol = [x for x in _ol if x['f'] != 'og/cuerpo.jpg'] + [{'f': 'og/cuerpo.jpg', 't': 'Tu cuerpo, por partes', 's': 'Toca una zona y mira qué le hace el ejercicio, con el minuto del vídeo en que lo cuento.', 'e': 'Aprende'}]; open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Tu cuerpo, por partes', 'u': 'cuerpo.html', 'd': 'Doce zonas del cuerpo y qué les hace el ejercicio.', 'k': 'cuerpo anatomia organos ' + ' '.join(z[1] for z in CU_Z), 'y': 'Página'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['cuerpo.html']
print('cuerpo:', len(CU_Z), 'zonas')
