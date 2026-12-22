# Página para la prensa (22/12/2026): presentación en tres largos, temas, foto y logotipo para descargar, y contacto. prensa.html.
# Solo datos que ya están en Quién soy y En los medios. Los archivos para descargar, en fuente/prensa/ (se copian a prensa/).
# Lo ejecuta interior.py después de preguntas.py. Estilos .prn-* en dic.css. Prueba: prensa.mjs.
import shutil as _sh
os.makedirs(f'{SAL}/prensa', exist_ok=True)
for _f in sorted(os.listdir('prensa')): _sh.copyfile(f'prensa/{_f}', f'{SAL}/prensa/{_f}')
PRN_BIO = [('Una línea', 'Pelayo Fernández Cidón, médico internista y entrenador, fundador de Fuerza Basada en Evidencia.'),
  ('Un párrafo', 'Pelayo Fernández Cidón es médico especialista en Medicina Interna en Madrid y entrenador de fuerza. En 2020 creó Fuerza Basada en Evidencia, donde explica con estudios cómo ganar fuerza, comer y envejecer mejor, también cuando ya hay una enfermedad o se toma medicación.'),
  ('Completa', 'Pelayo Fernández Cidón es médico adjunto de Medicina Interna en el Hospital Universitario La Paz-Carlos III-Cantoblanco, en Madrid, donde también hizo la residencia. Es experto universitario en entrenamiento de fuerza y en nutrición clínica, y colaborador docente de la Facultad de Medicina de la Universidad Autónoma de Madrid. En 2020 creó Fuerza Basada en Evidencia, donde explica con estudios cómo entrenar, comer y envejecer con fuerza, sobre todo a partir de los 40 y cuando ya hay una enfermedad. Lleva más de 15 años entrenando fuerza.')]
PRN_T = [('Las pruebas de fuerza que dicen cómo vas a envejecer', 'boletin-cuatro-pruebas-de-fuerza.html'), ('Caídas y fuerza a partir de los 60', 'boletin-la-fuerza-de-tus-padres.html'), ('Pesas y tensión alta', 'video-tension-alta-y-pesas.html'),
  ('Creatina: qué hace y qué no', 'boletin-creatina-y-rinones.html'), ('Adelgazar con fármacos sin perder músculo', 'boletin-anti-miostatina-y-fuerza.html'), ('El alcohol, sin copita saludable', 'boletin-alcohol-la-copita-no-es-medicina.html'),
  ('Cuántos pasos hacen falta', 'boletin-10000-pasos-no-hacen-falta.html'), ('Entrenar con dolor de rodilla', 'boletin-rodilla-que-duele.html')]
_prn_mal = [u for _, u in PRN_T if not os.path.exists(f'{SAL}/{u}')]
if _prn_mal: print('AVISO prensa: no existe', _prn_mal)
PRN_T = [x for x in PRN_T if x[1] not in _prn_mal]
_prn_mail = (MAILTO + '?subject=' + _up.quote('Prensa: ')) if MAILTO else FORM
# (22/12/2026) El retrato principal de la web paso a ser el de pijama negro (web-img/foto-pelayo.webp). La foto de prensa no cambia:
# sigue siendo la de pijama verde, que es la que se descarga (prensa/pelayo-fernandez-cidon.jpg); su miniatura es foto-pelayo-verde.webp.
if os.path.exists('web-img/foto-pelayo-verde.webp'): os.makedirs(f'{SAL}/img', exist_ok=True); shutil.copy('web-img/foto-pelayo-verde.webp', f'{SAL}/img/foto-pelayo-verde.webp')
def _prn_kb(f): return f'{os.path.getsize("prensa/" + f) / 1024:.0f} KB'
def _prn_logo(f, t, osc=''): return f'<li class="prn-d{osc}"><a href="prensa/{f}" download><span class="prn-m"><img src="prensa/{f}" alt="Logotipo de Fuerza Basada en Evidencia, en {t}" width="120" height="120" loading="lazy"></span><b>En {t}</b><small>PNG sin fondo · {_prn_kb(f)}</small></a></li>'
PRN_JS = r"""(function(){[].forEach.call(document.querySelectorAll('.prn-c'),function(b){b.addEventListener('click',function(){var t=b.closest('.prn-b').querySelector('p').textContent,s=b.querySelector('span'),o=s.textContent;function ya(x){s.textContent=x;setTimeout(function(){s.textContent=o},2200)}
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){ya('Copiado')},function(){ya('Selecciónalo y cópialo')});else ya('Selecciónalo y cópialo')})})})();"""
# (67, 22/12/2026) Los medios en los que ha salido, en una fila de nombres y sin logotipos: salen de MEDIOS (secciones.py), solo los de prensa,
# con el nombre corto que ya usa la descripcion de «En los medios». Va aqui y bajo las credenciales de la portada (interior.py).
_prn_nom = []
for _m in MEDIOS:
    _n = _m[0].split(' · ')[0].split(' (')[0]
    if _m[1] == 'Prensa' and _n not in _prn_nom: _prn_nom.append(_n)
EN_MEDIOS = ('<a class="en-medios" href="medios.html"><span>En los medios</span>' + ''.join(f'<b>{n}</b>' for n in _prn_nom) + '</a>') if len(MEDIOS) >= 2 and len(_prn_nom) >= 2 else ''
pagina('prensa.html', 'Para la prensa', 'Presentación de Pelayo Fernández Cidón en tres largos, temas de los que habla, foto y logotipo para descargar, y contacto directo.',
       'Para la prensa.', 'Mi presentación lista para copiar, de qué puedo hablar, foto y logotipo, y cómo localizarme.', f'''
<section><div class="in">{EN_MEDIOS}<div class="entrada sube"><h2>Cómo presentarme</h2></div>
<div class="prn-bs">{"".join(f'<div class="prn-b sube"><h3>{t}</h3><p>{x}</p><button type="button" class="btn hueco prn-c"><span aria-live="polite">Copiar</span></button></div>' for t, x in PRN_BIO)}</div></div></section>
<section class="hoja" id="temas"><div class="in"><div class="entrada sube"><h2>De qué puedo hablar</h2><p>Cada tema lleva a un artículo con sus estudios, por si te sirve para preparar la entrevista.</p></div>
<ul class="prn-t sube">{"".join(f'<li><a href="{u}">{t}</a></li>' for t, u in PRN_T)}</ul>
<p class="sec-enl sube"><b>Para comprobar una cifra</b><a href="mapa-evidencia.html">Mapa de la evidencia</a><a href="fuentes.html">Fuentes</a><a href="evidencia.html">Cómo trabajo la evidencia</a></p></div></section>
<section id="descargas"><div class="in"><div class="entrada sube"><h2>Foto y logotipo</h2><p>Para ilustrar la entrevista o la noticia. Si necesitas la foto en más tamaño, pídemela.</p></div>
<ul class="prn-ds sube"><li class="prn-d prn-f"><a href="prensa/pelayo-fernandez-cidon.jpg" download><span class="prn-m"><img src="img/foto-pelayo-verde.webp" alt="Pelayo Fernández Cidón, con pijama de hospital y fonendoscopio" width="240" height="300" loading="lazy"></span><b>Retrato</b><small>JPG, 720 × 900 · {_prn_kb("pelayo-fernandez-cidon.jpg")}</small></a></li>
{_prn_logo("logotipo-fbe-morado.png", "morado")}{_prn_logo("logotipo-fbe-negro.png", "negro")}{_prn_logo("logotipo-fbe-blanco.png", "blanco", " prn-osc")}</ul></div></section>
<section class="hoja"><div class="in"><div class="calc sube medios-calc">{sec_ic("micro")}<div><h3>¿Me escribes?</h3><p>Dime el medio, el tema, el formato y para cuándo lo necesitas.</p></div><div><a class="btn claro" href="{_prn_mail}">Escribirme</a></div></div>
<p class="sec-enl sube"><b>Sigue por aquí</b><a href="medios.html">En los medios</a><a href="quien-soy.html#formacion">Trayectoria y formación</a><a href="profesionales.html#charlas">Charlas y formación</a></p></div></section>
<script>{PRN_JS}</script>''', cta=f'<div class="cta"><a class="btn claro" href="{_prn_mail}">Escribirme</a><a class="enl" href="#descargas">Foto y logotipo</a></div>', cierre_t=('¿Y si lo aplicamos a tu caso?', 'Cuéntame tu caso en el formulario. Te respondo yo.'), padre=('medios.html', 'En los medios'))
for _f, _a, _b in (('medios.html', '<h3>¿Quieres entrevistarme o que dé una charla?</h3><p>Escríbeme con el medio, el tema y la fecha.', '<h3>¿Quieres entrevistarme o que dé una charla?</h3><p>En <a href="prensa.html">Para la prensa</a> tienes mi presentación, los temas y fotos. O escríbeme con el medio, el tema y la fecha.'),):
    _h = open(f'{SAL}/{_f}', encoding='utf-8').read(); assert _h.count(_a) == 1, _f; open(f'{SAL}/{_f}', 'w', encoding='utf-8').write(_h.replace(_a, _b))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'Para la prensa', 'u': 'prensa.html', 'd': 'Presentación, temas, foto y logotipo para medios.', 'k': 'prensa periodista entrevista biografía foto logotipo media kit', 'y': 'Página'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['prensa.html']
print('prensa: lista')
