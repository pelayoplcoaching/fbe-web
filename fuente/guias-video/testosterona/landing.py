#!/usr/bin/env python3
"""Landing de la guía «La tabla de los botes y la hoja de la analítica» (vídeo del 31/1/2027).
Parte de la landing de las primeras semanas (misma cabecera, estilos y guion) y cambia el contenido.
El formulario es el común de las guías de la web («Guías (web) · todas»): no hay que tocar MailerLite.
Las imágenes son opcionales: si no está la de un hueco, el hueco se cierra.
python3 landing.py -> escribe guia-testosterona/ y pdf/ en el repositorio fbe-web."""
import os, re, shutil, subprocess, sys
import numpy as np
from PIL import Image
R = '/home/claude/fbe-web/'; BASE = R + 'guia-primeras-semanas/'; SAL = R + 'guia-testosterona/'
PDF = '/home/claude/trabajo/salida/guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica.pdf'; ARCH = 'guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica'
O = '/home/claude/trabajo/img31/'
TIT = 'La tabla de los botes y la hoja de la analítica'; NPAG = 11
DESC = 'Guía gratuita en PDF: la tabla de ingredientes en tres columnas, sube, dudoso y humo, qué sube de verdad la testosterona después de los cuarenta y una hoja de la analítica para llevar a tu médico.'
PUNTO = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><circle cx="5" cy="5" r="5" fill="currentColor"/></svg>'
CSS = '''
/* formulario propio (el comun de las guias de la web) y piezas de la guia */
.fbe-lp .cc-form label{display:block;margin:0 0 6px;font-size:14px;line-height:1.3;font-weight:800;color:var(--ink)}
.fbe-lp .cc-form label small{font-weight:500;color:var(--grey)}
.fbe-lp .cc-form input[type=email],.fbe-lp .cc-form input[type=text]{display:block;width:100%;min-height:54px;margin:0 0 16px;padding:0 16px;border:1.5px solid #CDBFE3;border-radius:14px;background:#fff;font:inherit;font-size:17px;color:var(--ink)}
.fbe-lp .cc-form input:focus-visible{outline:3px solid var(--violet);outline-offset:2px}
.fbe-lp .cc-form .fbe-btn{width:100%;border:0;cursor:pointer;font-family:inherit;color:#fff;background:linear-gradient(135deg,#7B2CC2,#4F1583)}
.fbe-lp .cc-form .fbe-btn[disabled]{opacity:.65;cursor:default}
.fbe-lp .cc-web{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.fbe-lp .cc-mal{margin:-6px 0 14px;font-size:14.5px;font-weight:700;color:#B42318}
.fbe-lp .cc-ok{text-align:center;outline:0}
.fbe-lp .cc-ok h2{margin-top:4px}
.fbe-lp .cc-ok p{margin-top:12px;font-size:15.5px;color:#2B2832}
.fbe-lp .cc-ok .fbe-btn{margin-top:16px}
.fbe-lp .cc-ok small{display:block;margin-top:8px;font-size:12.5px;color:var(--grey)}
.fbe-lp .cc-ico{display:block;width:72px;height:72px;border-radius:18px;margin-bottom:14px;box-shadow:0 12px 24px -14px rgba(107,33,168,.8)}
.fbe-lp .cc-hoja{display:block;width:100%;max-width:420px;margin:0 auto;border-radius:14px;border:1px solid #E4DEEE;box-shadow:10px 12px 0 #6B21A8}
.fbe-lp .cc-dib{background:#fff;border:1px solid var(--line);border-radius:24px;padding:18px 18px 10px;box-shadow:0 18px 40px -26px rgba(30,12,56,.4)}
.fbe-lp .cc-dib svg{display:block;width:100%;max-width:340px;height:auto;margin:0 auto}
.fbe-lp .cc-dib text{font-family:inherit;font-size:11px;font-weight:700;fill:#4A4653;text-anchor:middle}
.fbe-lp .cc-dib text.f{font-weight:900;fill:#6B21A8;font-size:12px}
.fbe-lp .cc-dib figcaption{margin-top:6px;text-align:center;font-size:12.5px;color:var(--grey)}
.fbe-lp .fbe-curve svg text{font-family:inherit;font-size:20px;font-weight:700;fill:#EADCF8}
.fbe-lp .fbe-curve svg text.p{font-size:16px;font-weight:500;font-style:italic;fill:#9C97A8}
.fbe-lp .fbe-day.cc-plan li{grid-template-columns:28px 1fr}
.fbe-lp .fbe-day.cc-plan li small,.fbe-lp .fbe-day.cc-pasos li small{display:block;margin-top:2px;font-size:13px;color:var(--grey)}
.fbe-lp .cc-cinco{display:grid;gap:10px;margin-top:16px;counter-reset:cc}
.fbe-lp .cc-cinco li{counter-increment:cc;display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px;font-size:15.5px;line-height:1.3;font-weight:800}
.fbe-lp .cc-cinco li::before{content:counter(cc);flex:0 0 30px;height:30px;border-radius:9px;display:grid;place-items:center;background:#ECE2F9;color:#6B21A8;font-size:14px;font-weight:900}
.fbe-lp .cc-cinco li small{display:block;font-size:13px;font-weight:500;color:var(--grey)}
@media (min-width:760px){.fbe-lp .fbe-curve svg text{font-size:14px}.fbe-lp .fbe-curve svg text.p{font-size:12px}.fbe-lp .fbe-wk.cc6{grid-template-columns:repeat(3,1fr)}.fbe-lp .cc-cinco{grid-template-columns:repeat(5,1fr)}.fbe-lp .cc-cinco li{flex-direction:column;align-items:flex-start}}
'''
GW_JS = r"""(function(){var f=document.getElementById('gw-f');if(!f||!window.fetch||!window.FormData)return;var b=f.querySelector('button'),e=document.getElementById('gw-e'),c=f.elements['fields[email]'],t=b.textContent;
function mal(x){e.textContent=x;e.hidden=false;c.setAttribute('aria-invalid','true');c.focus();b.disabled=false;b.textContent=t}
c.addEventListener('input',function(){e.hidden=true;c.removeAttribute('aria-invalid')});
f.addEventListener('submit',function(ev){ev.preventDefault();if(f.elements.web.value)return;var v=c.value.trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return mal('Revisa el correo: falta algo o sobra un espacio.');
b.disabled=true;b.textContent='Enviando…';var d=new FormData(f);d.delete('web');d.set('fields[email]',v);
fetch(f.action,{method:'POST',body:d,headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(r){if(!r.success)return mal('MailerLite no ha aceptado ese correo. Revísalo o prueba con otro.');
f.hidden=true;var s=document.getElementById('gw-ok');s.hidden=false;s.focus();s.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});if(window.umami)umami.track('Guía gratuita',{guia:f.getAttribute('data-guia')})
}).catch(function(){mal('No he podido enviarlo. Comprueba la conexión y vuelve a probar.')})})})();"""

def orig(n):
    for e in ('.png', '.jpg', '.jpeg', '.webp'):
        if os.path.exists(O + n + e): return O + n + e
    return ''
def ojo(t): return f'<span class="fbe-eyebrow">{PUNTO} {t}</span>'
def cab(e, h, p=''): return f'<div class="fbe-sec__head">{ojo(e)}<h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def ban(n, alt, estilo=''): return f'<img class="fbe-ban"{estilo} src="img/{n}.webp" width="1200" height="800" loading="lazy" alt="{alt}">' if orig(n) else ''
def ico(n): return f'<img class="cc-ico" src="img/{n}.webp" width="192" height="192" loading="lazy" alt="">' if orig(n) else ''

SEIS = [('ico-goteo', 'Uno · Cuánto baja', 'Un 1,6 % al año, de media.', 'Es como un depósito con un goteo pequeño: de un año para otro no lo notas, y a los veinte años sí.', '<u>1,6 %</u> al año'),
        ('ico-gimnasio', 'Dos · El gimnasio', 'Entrenar no la sube.', 'En once ensayos, el efecto sobre la testosterona en reposo fue cero. Y tampoco lo necesita para darte músculo y fuerza.', '<u>11</u> ensayos: cero'),
        ('ico-bote', 'Tres · El bote', 'Casi todo, humo.', 'De seis de cada diez ingredientes de los potenciadores no había ni un solo estudio en hombres.', '<u>6 de cada 10</u>, sin estudios'),
        ('ico-peso', 'Cuatro · El peso', 'La sube, si te sobra.', 'En hombres con obesidad que perdían peso, la testosterona subió. Cuanto más peso perdían, más subía.', '<u>24</u> estudios'),
        ('ico-sueno', 'Cinco · El sueño', 'Dormir poco te la quita.', 'Una semana durmiendo cinco horas por noche la bajó entre un 10 y un 15 % en diez hombres jóvenes.', '<u>5 horas</u>, una semana'),
        ('ico-analitica', 'Seis · La analítica', 'Dos, y por la mañana.', 'En ayunas, y con síntomas compatibles. Con criterios así de estrictos, los cumplían dos de cada cien.', '<u>2</u> de cada 100')]
INDICE = [('01', '¿Cuánto baja de verdad con los años?', 'Bastante menos de lo que sugiere el anuncio.', 2), ('02', '¿Y entrenar la sube?', 'Once ensayos, y para qué entrenas entonces.', 3), ('03', '¿Qué llevan esos potenciadores?', 'Cincuenta productos, la vitamina D y el tongkat ali.', 4), ('04', 'La tabla: sube, dudoso y humo', 'Ingrediente por ingrediente, y en quién se ha medido.', 5), ('05', '¿Qué la sube entonces?', 'El peso y el sueño, con su letra pequeña.', 6), ('06', '¿Cuándo tiene sentido pedir la analítica?', 'Los tres síntomas y las dos cosas que pide el diagnóstico.', 7), ('07', 'La hoja de la analítica', 'Qué se mira y entre qué valores se considera normal.', 8), ('08', 'Si hay diagnóstico: el tratamiento', 'Lo que mejora, lo que no y la seguridad.', 9)]
REFS = [('Potter NJ, Tomkinson GR, Dufner TJ, Walch TJ, Roemmich JN, Wilson PB, Fitzgerald JS. (2021).', 'Effects of exercise training on resting testosterone concentrations in insufficiently active men: a systematic review and meta-analysis.', 'Journal of Strength and Conditioning Research', '35(12):3521-3528.', '10.1519/JSC.0000000000004146'),
        ('Clemesha CG, Thaker H, Samplaski MK. (2020).', "'Testosterone boosting' supplements composition and claims are not supported by the academic literature.", "The World Journal of Men's Health", '38(1):115-122.', '10.5534/wjmh.190043'),
        ('Leproult R, Van Cauter E. (2011).', 'Effect of 1 week of sleep restriction on testosterone levels in young healthy men.', 'JAMA', '305(21):2173-2174.', '10.1001/jama.2011.710')]
FAQ = [('¿Es gratis?', 'Sí. Dejas tu correo y la abres en PDF al momento.'), ('¿Qué más voy a recibir?', 'Cada domingo, el boletín de Fuerza Basada en Evidencia, con el vídeo nuevo y el estudio que hay detrás. Te das de baja con un clic.'), ('¿Sirve para saber si tengo la testosterona baja?', 'No. La hoja ordena tus síntomas y tus analíticas antes de la consulta. El diagnóstico pide síntomas compatibles y una testosterona baja de forma clara y repetida, y lo hace tu médico.'), ('¿Sustituye a una valoración médica?', 'No. Es información general, no una valoración individual.')]
# esquema (no una gráfica de resultados): las tres columnas de la tabla
def _col(x, color, tinta, titulo, cosas):
    t = f'<rect x="{x}" y="46" width="150" height="34" rx="10" fill="{color}"/><text x="{x + 75}" y="69" text-anchor="middle" style="fill:{tinta};font-weight:900">{titulo}</text>'
    return t + ''.join(f'<text x="{x + 75}" y="{112 + 30 * k}" text-anchor="middle">{c}</text>' for k, c in enumerate(cosas))
ESQUEMA = f"""<svg viewBox="0 0 520 262" role="img" aria-label="Esquema de la tabla en tres columnas. Sube: el peso y el sueño. Dudoso: tongkat ali, ashwagandha y fenogreco. Humo: vitamina D, zinc y mezclas">
<text class="p" x="24" y="24">La tabla de la guía, en tres columnas</text>
{_col(20, '#F2B544', '#1E1248', 'Sube', ('El peso', 'El sueño'))}{_col(185, '#B57BEA', '#1E1248', 'Dudoso', ('Tongkat ali', 'Ashwagandha', 'Fenogreco'))}{_col(350, '#4A4460', '#EADCF8', 'Humo', ('Vitamina D', 'Zinc', 'Mezclas'))}
<text class="p" x="24" y="246">Con la letra pequeña de cada uno, en la página 5</text>
</svg>"""

def cuerpo():
    tile = '<img class="fbe-tile" src="img/ico-goteo.webp" width="88" height="88" loading="lazy" alt="Un depósito con un goteo pequeño">' if orig('ico-goteo') else ''
    hoja_pic = '<img class="fbe-pic" src="img/hoja-analitica.webp" width="1200" height="800" loading="lazy" alt="Un portapapeles con una tabla, dos tubos de analítica y un lápiz">' if orig('hoja-analitica') else '<img class="cc-hoja" src="img/hoja-analitica-pag.webp" width="640" height="905" loading="lazy" alt="La página de la guía con la hoja de la analítica">'
    final_pic = '<img class="fbe-pic" src="img/portada-testosterona.webp" width="720" height="720" loading="lazy" alt="Una flecha hacia arriba y un bote abierto del que sale humo">' if orig('portada-testosterona') else ''
    return f"""<body>
<div class="fx-prog" aria-hidden="true"><i></i></div>
<div class="fx-top"><div><span><b>{TIT}</b> <span>· guía gratuita en PDF</span></span><a class="fx-cta" href="#fbe-guia">Quiero la guía</a></div></div>
<div class="fx-bot"><a class="fx-cta" href="#fbe-guia">Quiero la guía gratis</a></div>
<div class="fbe-lp">
<section class="fbe-hero">
  <div class="fbe-hero__top">
    <a class="fbe-brand" href="https://www.youtube.com/@fuerzabasadaenevidencia"><img src="https://storage.mlcdn.com/account_image/1626427/EfRLoKEfF7WUfIauub3llgbDjDSV13v1G66nO0ll.png" width="44" height="44" alt=""><span>Fuerza Basada en Evidencia</span></a>
    <span class="fbe-pill">Guía gratuita</span>
  </div>
  <div class="fbe-hero__grid">
    <div>
      <p class="fbe-eyebrow">{PUNTO} Guía del vídeo · PDF de {NPAG} páginas</p>
      <h1>La tabla de los botes y <em>la hoja de la analítica.</em></h1>
      <p class="fbe-hero__sub">Pasas de los cuarenta y todo lo que ves te dice que es la testosterona, y que hay un bote o un ejercicio que la sube. Qué es humo, qué la sube de verdad y cuándo tiene sentido pedir la analítica.</p>
      <ul class="fbe-checks">
        <li>La lista completa, ingrediente por ingrediente: sube, dudoso y humo</li>
        <li>Las dos cosas que la suben, con su letra pequeña</li>
        <li>Una hoja de la analítica, pensada para llevarla a tu médico</li>
      </ul>
      <div class="fbe-hero__cta"><a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↓</span></a><span class="fbe-hero__note">Gratis · PDF · {NPAG} páginas</span></div>
    </div>
    <div class="fbe-shot" aria-hidden="true">
      <img class="fbe-shot__b" src="img/hoja-tabla.webp" width="640" height="905" alt="">
      <img class="fbe-shot__a" src="img/portada-guia.webp" width="640" height="905" alt="">
      <span class="fbe-float fbe-float--b">Sube, dudoso y humo</span>
      <span class="fbe-float fbe-float--a">2 analíticas</span>
    </div>
  </div>
</section>
<div class="fbe-formintro" id="fbe-guia">
  {ojo('Descarga gratuita')}
  <h2>Déjame tu correo y la guía es tuya</h2>
  <span class="fbe-arrow" aria-hidden="true">↓</span>
</div>
<!-- FORMULARIO: el común de las guías de la web, «Guías (web) · todas» (MailerLite 207540036333209439). Manda «Guía pedida» = {ARCH}; la automatización «Guías de la web · entrega» envía pdf/{ARCH}.pdf. No hay que tocar MailerLite. -->
<div class="fbe-form cc-form">
  <form id="gw-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/207540036333209439/subscribe" method="post" target="_blank" novalidate data-guia="testosterona">
    <label for="gw-m">Tu correo</label><input id="gw-m" type="email" name="fields[email]" autocomplete="email" inputmode="email" required aria-describedby="gw-e" placeholder="nombre@correo.com">
    <label for="gw-o">Tu nombre <small>(si quieres)</small></label><input id="gw-o" type="text" name="fields[name]" autocomplete="given-name">
    <p class="cc-web" aria-hidden="true"><label>No rellenes esto<input type="text" name="web" tabindex="-1" autocomplete="off"></label></p>
    <input type="hidden" name="fields[guia_pedida]" value="{ARCH}"><input type="hidden" name="fields[titulo_guia_pedida]" value="{TIT}"><input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
    <p class="cc-mal" id="gw-e" role="alert" hidden></p>
    <button class="fbe-btn" type="submit">Quiero la guía</button>
  </form>
  <div id="gw-ok" class="cc-ok" tabindex="-1" hidden>
    {ojo('Listo')}
    <h2>Aquí la tienes</h2>
    <a class="fbe-btn" href="../pdf/{ARCH}.pdf">Abrir la guía <span aria-hidden="true">↓</span></a><small>PDF · {NPAG} páginas</small>
    <p><strong>Mira tu correo.</strong> Si es la primera vez que te apuntas, te pido un clic para confirmar que eres tú; sin él no te puedo escribir. Si no lo ves, busca en Spam o en Promociones.</p>
  </div>
</div>
<ul class="fbe-trust"><li>Gratis</li><li>PDF de {NPAG} páginas</li><li>Baja cuando quieras</li></ul>
<p class="fbe-legal">Te llega la guía y, cada domingo, el boletín de Fuerza Basada en Evidencia. Puedes darte de baja cuando quieras. <a href="../privacidad.html" style="color:inherit">Privacidad</a>.</p>
</div>
<div class="fbe-lp" style="padding-top:0">
<section class="fbe-sec">
  {cab('Lo que se ha medido', 'Qué es humo, qué la sube y cuándo pedir la analítica', 'Lo que más mueve tu testosterona no viene en un bote.')}
  {ban('peso-sueno-fuerza', 'Una almohada con una luna, una báscula con una cinta métrica y dos mancuernas')}
  <ol class="fbe-wk cc6">{''.join(f'<li>{ico(i)}<div class="fbe-wk__k">{k}<i></i></div><h3>{h}</h3><p>{p}</p><b>{b}</b></li>' for i, k, h, p, b in SEIS)}</ol>
  <p class="fbe-note">El 1,6 % es una media: los que seguían sanos y sin obesidad tenían varias de estas hormonas entre un 10 y un 15 % más altas. Los once ensayos eran en hombres con la testosterona normal. Y lo del peso se midió en hombres con obesidad: si estás en tu peso, no va contigo.</p>
</section>

<section class="fbe-sec">
  {cab('Humo', '¿Qué llevan esos potenciadores?', 'Unos investigadores escribieron «potenciador de testosterona» en Google y analizaron los cincuenta primeros productos que les salieron.')}
  {ban('cincuenta-botes', 'Una estantería llena de botes y una lupa')}
  <div class="fbe-grid fbe-grid--3">
    <div class="fbe-stat fbe-stat--o"><div class="fbe-stat__n">9 <small>de 10</small></div><div class="fbe-stat__l">prometían subir la testosterona</div><p class="fbe-stat__p">Llevaban, de media, ocho ingredientes cada uno. Y de cada ingrediente buscaron estudios en hombres.</p><div class="fbe-stat__src">Clemesha · World J Mens Health · 2020</div></div>
    <div class="fbe-stat fbe-stat--l"><div class="fbe-stat__n">6 <small>de 10</small></div><div class="fbe-stat__l">ingredientes, sin un solo estudio</div><p class="fbe-stat__p">Uno de cada cuatro tenía algún dato a favor, y más de la mitad de esos tenía también datos en contra.</p><div class="fbe-stat__src">Clemesha · World J Mens Health · 2020</div></div>
    <div class="fbe-stat fbe-stat--d"><div class="fbe-stat__n">1 <small>de 10</small></div><div class="fbe-stat__l">con datos de que la bajaba</div><p class="fbe-stat__p">Mi criterio: con estos datos, yo no me gastaría el dinero en ninguno.</p><div class="fbe-stat__src">Clemesha · World J Mens Health · 2020</div></div>
  </div>
  <div class="fbe-curve">
    <div>{tile}<h3>Es como un depósito <em>con un goteo pequeño.</em></h3><p>De un año para otro no lo notas, y a los veinte años sí.</p><small>En más de mil cien hombres de cuarenta a setenta años, seguidos durante siete a diez años, la testosterona total bajó de media un 1,6 % al año.</small></div>
    {ESQUEMA}
  </div>
</section>

<section class="fbe-sec">
  {cab('Dentro de la guía', 'Once páginas, la tabla y la hoja de la analítica', 'Qué es humo, qué la sube de verdad y cuándo tiene sentido pedir la analítica, con el estudio que hay detrás de cada cifra.')}
  <ol class="fbe-index">{''.join(f'<li><b>{a}</b><span>{b}<small>{c}</small></span><i>pág. {d}</i></li>' for a, b, c, d in INDICE)}</ol>
</section>

<section class="fbe-sec">
  {cab('La tabla', 'Sube, dudoso y humo', 'La lista completa, ingrediente por ingrediente y en tres columnas.')}
  {ban('tres-columnas', 'Tres bandejas: una con una cinta métrica y una almohada, otra con una raíz y un bote, y otra con botes de los que sale humo')}
  <div class="fbe-grid fbe-grid--2" style="align-items:center"><div class="fbe-day fbe-day--b cc-plan cc-pasos"><div class="fbe-day__h">Qué hay en cada columna <span>página 5</span></div><ul><li><span>Sube<small>Perder peso si te sobra y dormir lo suficiente. Y, con diagnóstico, el tratamiento médico</small></span></li><li><span>Dudoso<small>Tongkat ali, ashwagandha y fenogreco</small></span></li><li><span>Humo<small>Vitamina D si tu testosterona es normal, zinc salvo que te falte zinc y los potenciadores de mezcla</small></span></li><li><span>No la sube, y no es humo<small>Entrenar</small></span></li></ul></div>
  <div><img class="cc-hoja" src="img/hoja-tabla.webp" width="640" height="905" loading="lazy" alt="La página de la guía con la tabla de ingredientes"></div></div>
  <div class="fbe-specs"><span><b>3</b> columnas</span><span>En cada fila, <b>en quién se ha medido</b></span></div>
  <p class="fbe-note">Ojo con las dosis: trece de los cincuenta productos superaban el máximo tolerable de zinc, de vitamina B3 o de magnesio. La tabla solo mira la testosterona: que algo no la suba no dice nada de sus otros usos.</p>
</section>

<section class="fbe-sec">
  {cab('La hoja de la analítica', 'Pensada para llevarla a tu médico', 'Qué se mira en la analítica y entre qué valores se considera normal.')}
  {ban('dos-analiticas', 'Un plato vacío con sus cubiertos, un sol que sale, dos tubos de analítica y dos calendarios')}
  <div class="fbe-use">{hoja_pic}
  <ol class="fbe-steps"><li><b>1</b><span><strong>Marca tus síntomas.</strong> Los únicos que formaban un cuadro propio eran tres, y los tres sexuales.</span></li><li><b>2</b><span><strong>Apunta las dos analíticas,</strong> con su fecha, su hora y si ibas en ayunas.</span></li><li><b>3</b><span><strong>Llévala a la consulta.</strong> El diagnóstico y el tratamiento son cosa de tu médico.</span></li></ol></div>
  <div class="fbe-specs"><span><b>Por la mañana</b> y en ayunas</span><span>Si sale baja, <b>se repite otro día</b></span></div>
  <p class="fbe-note">Estar cansado, por sí solo, no señala a la testosterona. El diagnóstico pide dos cosas a la vez: síntomas compatibles y una testosterona baja de forma clara y repetida. Con criterios así de estrictos, en casi tres mil hombres europeos los cumplían dos de cada cien.</p>
</section>

<section class="fbe-sec">
  {cab('Para quién es', 'Para quién es, y lo que no es')}
  <div class="fbe-grid fbe-grid--2">
    <div class="fbe-fit fbe-fit--yes"><h3>Es para ti si…</h3><ul><li>Pasas de los cuarenta y te notas con menos fuerza, menos ganas y más barriga.</li><li>Te preguntas si un potenciador de testosterona sirve para algo.</li><li>Quieres saber cuándo tiene sentido pedir la analítica.</li></ul></div>
    <div class="fbe-fit fbe-fit--no"><h3>Lo que no es</h3><ul><li>Una promesa: perder peso y dormir mejor no te garantizan una cifra en la analítica.</li><li>Un diagnóstico: eso es cosa de tu médico.</li></ul></div>
  </div>
  <p class="fbe-warn"><strong>Un aviso de médico.</strong> Si hay diagnóstico, hay tratamiento con testosterona, y lo pauta y lo vigila tu médico. La testosterona que se compra por internet o se consigue en un gimnasio no es ese tratamiento. No lleva diagnóstico ni seguimiento.</p>
</section>

<div class="fbe-quote"><span aria-hidden="true">“</span><p>Lo que más mueve tu testosterona no viene en un bote.</p><footer>Pelayo · médico internista</footer></div>

<section class="fbe-sec">
  <div class="fbe-card fbe-author">
    <img src="../img/foto-pelayo.webp" width="124" height="124" loading="lazy" alt="Pelayo Fernández Cidón">
    <div><h3>Pelayo Fernández Cidón</h3><div class="fbe-role">Médico internista · prescriptor de ejercicio físico</div><p>En Fuerza Basada en Evidencia cuento qué dice la ciencia sobre entrenar, con su letra pequeña. La evidencia de esta guía está comprobada en PubMed (diciembre de 2026).</p><a class="fbe-link" href="https://www.youtube.com/@fuerzabasadaenevidencia">Ver el canal de YouTube →</a></div>
  </div>
</section>

<section class="fbe-sec">
  {cab('La evidencia', 'Cada cifra, con su fuente')}
  <ol class="fbe-refs">
    {''.join(f'<li><strong>{a}</strong> {t} <em>{j}</em>, {v}<br><a href="https://doi.org/{d}">doi.org/{d}</a></li>' for a, t, j, v, d in REFS)}
  </ol>
  <p class="fbe-note">Las diecinueve referencias, con su DOI, están en la página 10 de la guía.</p>
</section>

<section class="fbe-sec">
  {cab('Preguntas', 'Antes de descargarla')}
  <div class="fbe-faq">{''.join(f'<details name="fbe-faq"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(FAQ))}</div>
</section>

<div class="fbe-final">
  {final_pic}
  <div class="fbe-final__txt">
    <h2>Dos cosas que la suben, el peso y el sueño. Un bote que no.</h2>
    <p>Perder peso y dormir mejor no te garantizan una cifra en la analítica, y no te la voy a prometer.</p>
    <a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↑</span></a>
  </div>
</div>
<p class="fbe-foot">© 2027 Fuerza Basada en Evidencia · <a href="https://www.youtube.com/@fuerzabasadaenevidencia">YouTube</a><br>Contenido divulgativo: no sustituye una valoración médica individual.</p>
</div>
<script src="extra.js" defer></script>
<script>{GW_JS}</script>
</body>
</html>
"""

def cuadrado_centrado(ruta, lado):
    """Para lo que va recortado en círculo: centra el objeto en un cuadrado donde cabe entero dentro del círculo."""
    im = Image.open(ruta).convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:60].reshape(-1, 3), a[:, :30].reshape(-1, 3)]), axis=0); m = np.abs(a - bg).max(axis=2) > 30
    ys = np.where(m.sum(axis=1) > 8)[0]; xs = np.where(m.sum(axis=0) > 8)[0]; x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    S = int(np.hypot(x1 - x0, y1 - y0) * 1.07); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; F = 50
    ex = np.minimum(np.arange(W), np.arange(W)[::-1]).clip(0, F) / F; ey = np.minimum(np.arange(H), np.arange(H)[::-1]).clip(0, F) / F; mk = np.outer(ey, ex) ** 0.5; mk = mk * mk * (3 - 2 * mk)
    lienzo = Image.new('RGB', (S, S), tuple(int(round(v)) for v in bg)); lienzo.paste(im, (S // 2 - cx, S // 2 - cy), Image.fromarray((mk * 255).astype(np.uint8), 'L'))
    return lienzo.resize((lado, lado), Image.LANCZOS)

def main():
    os.makedirs(SAL + 'img', exist_ok=True); os.makedirs(R + 'pdf', exist_ok=True); os.makedirs('/tmp/ver', exist_ok=True)
    for f in ('extra.css', 'extra.js'): shutil.copy(BASE + f, SAL + f)
    h = open(BASE + 'index.html', encoding='utf-8').read(); cabeza = h[:h.index('<body')]
    cabeza = cabeza.replace('Cómo empezar: las primeras 4 semanas · Guía gratuita', f'{TIT} · Guía gratuita')
    cabeza = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + DESC, cabeza)
    cabeza = cabeza.replace('img/portapapeles.webp', 'img/tres-columnas.webp' if orig('tres-columnas') else 'img/portada-guia.webp')
    assert cabeza.count(TIT) == 2 and cabeza.count(DESC) == 2
    cabeza = cabeza.replace('</style>\n<link rel="stylesheet" href="extra.css">', CSS + '</style>\n<link rel="stylesheet" href="extra.css">'); assert CSS in cabeza
    open(SAL + 'index.html', 'w', encoding='utf-8').write(cabeza + cuerpo())
    shutil.copy(PDF, R + f'pdf/{ARCH}.pdf'); shutil.copy(PDF, SAL + f'{ARCH}.pdf')
    subprocess.run(['pdftoppm', '-r', '110', '-png', PDF, '/tmp/ver/lp31'], check=True)
    for pag, nombre in ((1, 'portada-guia'), (5, 'hoja-tabla'), (8, 'hoja-analitica-pag')):
        im = Image.open(f'/tmp/ver/lp31-{pag:02d}.png').convert('RGB').resize((640, 905), Image.LANCZOS); im.save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    for nombre in ('peso-sueno-fuerza', 'cincuenta-botes', 'tres-columnas', 'dos-analiticas', 'hoja-analitica'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((1200, 800), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=80, method=6)
    for nombre in ('ico-goteo', 'ico-gimnasio', 'ico-bote', 'ico-peso', 'ico-sueno', 'ico-analitica'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((192, 192), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    if orig('portada-testosterona'): cuadrado_centrado(orig('portada-testosterona'), 720).save(SAL + 'img/portada-testosterona.webp', quality=82, method=6)
    # capa «vanguardia» (22/12/2026): 100 mejoras de aspecto, sin tocar el texto. Ver ../vanguardia/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vanguardia')); import vanguardia; vanguardia.pon(SAL)
    print('landing:', os.path.getsize(SAL + 'index.html'), 'bytes ·', sorted(os.listdir(SAL + 'img')))

if __name__ == '__main__': main()
