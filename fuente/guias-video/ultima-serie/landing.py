#!/usr/bin/env python3
"""Landing de la guía «La última serie y la hoja de doce semanas» (vídeo del 24/1/2027).
Parte de la landing de las primeras semanas (misma cabecera, estilos y guion) y cambia el contenido.
El formulario es el común de las guías de la web («Guías (web) · todas»): no hay que tocar MailerLite.
Las imágenes son opcionales: si no está la de un hueco, el hueco se cierra.
python3 landing.py -> escribe guia-ultima-serie/ y pdf/ en el repositorio fbe-web."""
import os, re, shutil, subprocess, sys
import numpy as np
from PIL import Image
R = '/home/claude/fbe-web/'; BASE = R + 'guia-primeras-semanas/'; SAL = R + 'guia-ultima-serie/'
PDF = '/home/claude/trabajo/salida/guia-la-ultima-serie-y-la-hoja-de-doce-semanas.pdf'; ARCH = 'guia-la-ultima-serie-y-la-hoja-de-doce-semanas'
O = '/home/claude/trabajo/img24/'
TIT = 'La última serie y la hoja de doce semanas'; NPAG = 11
DESC = 'Guía gratuita en PDF: la prueba de la última serie paso a paso, los cuatro pasos para elegir el peso, la tabla de proteína al día y por comida y una hoja de doce semanas.'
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

SEIS = [('ico-peso', 'Uno · El peso', 'Entre seis y doce repeticiones.', 'Elige un peso con el que te salgan. Es el rango que usaba el grupo de cargas altas del estudio danés.', '<u>6 a 12</u> repeticiones'),
        ('ico-esfuerzo', 'Dos · El esfuerzo', 'Una o dos en la recámara.', 'La serie termina cuando podrías hacer como mucho una o dos repeticiones más.', '<u>1 o 2</u> en la recámara'),
        ('ico-series', 'Tres · Las series', 'Dos o tres por ejercicio.', 'Dos o tres días por semana, que es lo que hacían de media esos programas.', '<u>2 o 3</u> series'),
        ('ico-progresar', 'Cuatro · Progresar', 'Sube al llegar a doce.', 'Cuando te salgan doce repeticiones en todas las series. Entonces vuelve a empezar desde seis u ocho.', 'Al llegar a <u>12</u>'),
        ('ico-ultima-serie', 'La prueba', 'La última serie.', 'Sigue hasta que no salga otra repetición con buena técnica y cuenta las que han salido.', '<u>4 o más</u> de más: se queda corto'),
        ('ico-proteina', 'La proteína', 'Suma, pero poco.', 'De media, un tercio de kilo más de masa magra sobre lo que ya daba el entrenamiento.', '<u>⅓ kg</u> más, de media')]
INDICE = [('01', '¿A mi edad todavía se gana músculo?', 'Sí, y está medido: el metaanálisis y su letra pequeña.', 2), ('02', '¿Es verdad que no es el peso?', 'Para la masa muscular, en buena parte sí. Y a qué precio.', 3), ('03', 'Lo que nadie te explica', 'La fuerza, lo que queda con los años y el peso que eliges.', 4), ('04', 'La prueba de la última serie', 'Paso a paso, con su tabla para apuntar.', 5), ('05', 'Los cuatro pasos', 'El peso, el esfuerzo, las series y cuándo subir.', 6), ('06', 'Tu hoja de doce semanas', 'Pesos y repeticiones de cada ejercicio.', 7), ('07', 'La proteína', 'La tabla, al día y por comida, según lo que peses.', 8), ('08', 'La parte de médico', 'Cuándo consultar, y molestia frente a dolor.', 9)]
REFS = [('Peterson MD, Sen A, Gordon PM. (2011).', 'Influence of resistance exercise on lean body mass in aging adults: a meta-analysis.', 'Medicine & Science in Sports & Exercise', '43(2):249-258.', '10.1249/MSS.0b013e3181eb6265'),
        ('Van Roie E, Delecluse C, Coudyzer W, Boonen S, Bautmans I. (2013).', 'Strength training at high versus low external resistance in older adults: effects on muscle volume, muscle strength, and force-velocity characteristics.', 'Experimental Gerontology', '48(11):1351-1361.', '10.1016/j.exger.2013.08.010'),
        ('Bloch-Ibenfeldt M, Theil Gates A, Karlog K, Demnitz N, Kjaer M, Boraxbekk CJ. (2024).', 'Heavy resistance training at retirement age induces 4-year lasting beneficial effects in muscle strength: a long-term follow-up of an RCT.', 'BMJ Open Sport & Exercise Medicine', '10(2):e001899.', '10.1136/bmjsem-2024-001899')]
FAQ = [('¿Es gratis?', 'Sí. Dejas tu correo y la abres en PDF al momento.'), ('¿Qué más voy a recibir?', 'Cada domingo, el boletín de Fuerza Basada en Evidencia, con el vídeo nuevo y el estudio que hay detrás. Te das de baja con un clic.'), ('¿Qué necesito?', 'Para la prueba de la última serie, un ejercicio de máquina. Si una articulación no te deja, o entrenas en casa, vale un peso más ligero con series largas hasta casi no poder más.'), ('¿Sustituye a una valoración médica?', 'No. Es información general, no una valoración individual. La guía trae cuándo consultar antes de empezar.')]
# esquema (no una gráfica de resultados): las repeticiones por ejercicio de los dos grupos del ensayo
ESQUEMA = """<svg viewBox="0 0 520 262" role="img" aria-label="Esquema: al 80 por ciento del máximo, dos series de diez a quince repeticiones; al 20 por ciento, una sola serie de ochenta a cien">
<text class="p" x="24" y="24">Repeticiones por ejercicio en cada grupo</text>
<text x="24" y="70">Al 80 %: dos series de 10 a 15</text>
<rect x="24" y="84" width="122" height="30" rx="9" fill="#F2B544"/>
<text x="24" y="170">Al 20 %: una serie de 80 a 100</text>
<rect x="24" y="184" width="440" height="30" rx="9" fill="#B57BEA"/>
<text class="p" x="24" y="246">El músculo del muslo creció de forma similar</text>
</svg>"""

def cuerpo():
    sarten = '<img class="fbe-tile" src="img/sarten.webp" width="88" height="88" loading="lazy" alt="Una sartén quemada y un estropajo">' if orig('sarten') else ''
    hoja_pic = '<img class="fbe-pic" src="img/hoja-doce-semanas.webp" width="1200" height="800" loading="lazy" alt="Una hoja con doce filas para apuntar pesos y repeticiones">' if orig('hoja-doce-semanas') else '<img class="cc-hoja" src="img/hoja-doce.webp" width="640" height="905" loading="lazy" alt="La página de la guía con la hoja de doce semanas">'
    final_pic = '<img class="fbe-pic" src="img/portada-musculo.webp" width="720" height="720" loading="lazy" alt="Una mancuerna y un signo de interrogación">' if orig('portada-musculo') else ''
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
      <h1>La última serie y <em>la hoja de doce semanas.</em></h1>
      <p class="fbe-hero__sub">Llevas semanas viendo vídeos que te dicen que, para ganar músculo después de los cincuenta, el secreto no es el peso. Qué hay de cierto, qué es falso y qué peso poner en tus series.</p>
      <ul class="fbe-checks">
        <li>La prueba de la última serie, explicada paso a paso</li>
        <li>La tabla de proteína, al día y por comida</li>
        <li>Una hoja de doce semanas para apuntar pesos y repeticiones</li>
      </ul>
      <div class="fbe-hero__cta"><a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↓</span></a><span class="fbe-hero__note">Gratis · PDF · {NPAG} páginas</span></div>
    </div>
    <div class="fbe-shot" aria-hidden="true">
      <img class="fbe-shot__b" src="img/hoja-doce.webp" width="640" height="905" alt="">
      <img class="fbe-shot__a" src="img/portada-guia.webp" width="640" height="905" alt="">
      <span class="fbe-float fbe-float--b">6 a 12 repeticiones</span>
      <span class="fbe-float fbe-float--a">12 semanas</span>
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
  <form id="gw-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/207540036333209439/subscribe" method="post" target="_blank" novalidate data-guia="ultima-serie">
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
  {cab('¿Y qué peso pongo?', 'Cuatro pasos, una prueba y la proteína', 'El esfuerzo decide cuánto músculo ganas. La carga decide cuánta fuerza.')}
  {ban('cuatro-pasos', 'Cuatro peldaños con una mancuerna, unas fichas, tres montones y un disco')}
  <ol class="fbe-wk cc6">{''.join(f'<li>{ico(i)}<div class="fbe-wk__k">{k}<i></i></div><h3>{h}</h3><p>{p}</p><b>{b}</b></li>' for i, k, h, p, b in SEIS)}</ol>
  <p class="fbe-note">Las una o dos repeticiones en la recámara, subir el peso al llegar a doce y la prueba de la última serie son criterio mío. El tercio de kilo sale de 49 ensayos con más de 1.800 personas, y el efecto bajaba con la edad.</p>
</section>

<section class="fbe-sec">
  {cab('La pregunta de fondo', '¿A mi edad todavía se gana músculo?', 'Sí, y está medido. Cada cifra, con su población y su fuente.')}
  {ban('pesado-vs-ligero', 'Una barra cargada con dos montones cortos de fichas y una mancuerna pequeña con un montón muy alto')}
  <div class="fbe-grid fbe-grid--3">
    <div class="fbe-stat fbe-stat--o"><div class="fbe-stat__n">1.328</div><div class="fbe-stat__l">personas de 50 a 83 años</div><p class="fbe-stat__p">Un metaanálisis reunió cuarenta y nueve trabajos con personas que no entrenaban fuerza.</p><div class="fbe-stat__src">Peterson · Med Sci Sports Exerc · 2011</div></div>
    <div class="fbe-stat fbe-stat--l"><div class="fbe-stat__n">1 <small>kg</small></div><div class="fbe-stat__l">de masa magra, y algo más</div><p class="fbe-stat__p">De media, después de unas veinte semanas de pesas. Es el cambio de antes a después, no la diferencia con un grupo que no entrenaba.</p><div class="fbe-stat__src">Peterson · Med Sci Sports Exerc · 2011</div></div>
    <div class="fbe-stat fbe-stat--d"><div class="fbe-stat__n">75 <small>%</small></div><div class="fbe-stat__l">de su máximo, de media</div><p class="fbe-stat__p">Es decir, del peso más alto que cada persona podía levantar una sola vez. Eso no son precisamente mancuernas pequeñas.</p><div class="fbe-stat__src">Peterson · Med Sci Sports Exerc · 2011</div></div>
  </div>
  <div class="fbe-curve">
    <div>{sarten}<h3>Es como fregar <em>una sartén quemada.</em></h3><p>Puedes apretar fuerte diez veces o pasar el estropajo suave cien veces, y la sartén acaba limpia igual. Lo que no funciona es pasarlo suave diez veces.</p><small>En un ensayo con 56 personas mayores, doce semanas de prensa y extensión de pierna, unos al 80 % de su máximo y otros al 20 %.</small></div>
    {ESQUEMA}
  </div>
</section>

<section class="fbe-sec">
  {cab('Dentro de la guía', 'Once páginas, la prueba y tu hoja de doce semanas', 'Qué hay de cierto en que no es el peso, qué es falso y qué peso poner, con el estudio que hay detrás de cada cifra.')}
  <ol class="fbe-index">{''.join(f'<li><b>{a}</b><span>{b}<small>{c}</small></span><i>pág. {d}</i></li>' for a, b, c, d in INDICE)}</ol>
</section>

<section class="fbe-sec">
  {cab('La prueba de la última serie', '¿Te sobran repeticiones?', 'Llegan con las mismas tres series de quince y el mismo peso desde hace meses, y cuando grabamos la última serie les sobran muchas repeticiones.')}
  {ban('ultima-serie', 'Una máquina de gimnasio, una fila de fichas con cuatro de más y una libreta')}
  <div class="fbe-grid fbe-grid--2" style="align-items:center"><div class="fbe-day fbe-day--b cc-plan cc-pasos"><div class="fbe-day__h">Cómo se hace <span>mi criterio</span></div><ul><li><span>Elige un ejercicio de máquina<small>y pon tu peso habitual</small></span></li><li><span>Haz tus series como siempre.</span></li><li><span>En la última serie, sigue<small>hasta que no salga otra repetición con buena técnica</small></span></li><li><span>Cuenta las que han salido<small>y compáralas con tu número habitual</small></span></li></ul></div>
  <div><img class="cc-hoja" src="img/hoja-prueba.webp" width="640" height="905" loading="lazy" alt="La página de la guía con la prueba de la última serie"></div></div>
  <div class="fbe-specs"><span><b>4 o más</b> por encima de tu número habitual</span><span>Ese peso <b>se queda corto</b></span></div>
  <p class="fbe-note">En una revisión con 414 personas, la gente se quedaba corta al calcular cuántas repeticiones le faltaban para el fallo: casi una, de media. El error crece en las series de más de doce.</p>
</section>

<section class="fbe-sec">
  {cab('Cómo se usa', 'Doce semanas, en una hoja')}
  <div class="fbe-use">{hoja_pic}
  <ol class="fbe-steps"><li><b>1</b><span><strong>Haz la prueba de la última serie</strong> en un ejercicio de máquina.</span></li><li><b>2</b><span><strong>Elige un peso</strong> con el que te salgan entre seis y doce repeticiones.</span></li><li><b>3</b><span><strong>Apunta pesos y repeticiones.</strong> Cuando te salgan doce en todas las series, sube el peso.</span></li></ol></div>
</section>

<section class="fbe-sec">
  {cab('La proteína', 'Suma, pero poco', '¿Cuánta te corresponde? Lo tienes en una tabla, al día y por comida.')}
  {ban('proteina-comidas', 'Tres platos con yogur, pollo y pescado, y una báscula de cocina')}
  <div class="fbe-specs"><span><b>1,2 a 1,6 g</b> por kilo, al día</span><span><b>0,40 g</b> por kilo, por comida</span></div>
  <p class="fbe-note">En 49 ensayos con más de 1.800 personas, añadir proteína dio de media un tercio de kilo más de masa magra sobre lo que ya daba el entrenamiento. En la página 8 tienes la tabla según lo que peses, con la letra pequeña de cada cifra. Si tienes una enfermedad del riñón, cuánta proteína tomar lo decide tu médico.</p>
</section>

<section class="fbe-sec">
  {cab('Para quién es', 'Para quién es, y lo que no es')}
  <div class="fbe-grid fbe-grid--2">
    <div class="fbe-fit fbe-fit--yes"><h3>Es para ti si…</h3><ul><li>Empiezas o vuelves a las pesas pasados los cincuenta.</li><li>Ya no sabes si cargar la barra o quedarte con las mancuernas pequeñas.</li><li>Llevas meses con las mismas series y el mismo peso.</li></ul></div>
    <div class="fbe-fit fbe-fit--no"><h3>Lo que no es</h3><ul><li>Una promesa: el kilo de masa magra es la media de más de mil trescientas personas.</li><li>Un sustituto de tu médico: la guía te dice cuándo consultar antes de empezar.</li></ul></div>
  </div>
  <p class="fbe-warn"><strong>La parte de médico.</strong> Entrenar fuerza es seguro para la mayoría. Pero consulta antes de empezar si tienes una enfermedad del corazón, del riñón o diabetes. Y mi criterio de médico: también si notas dolor en el pecho, mareo o falta de aire con esfuerzos pequeños.</p>
</section>

<div class="fbe-quote"><span aria-hidden="true">“</span><p>El esfuerzo decide cuánto músculo ganas. La carga decide cuánta fuerza.</p><footer>Pelayo · médico internista</footer></div>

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
  <p class="fbe-note">Las dieciocho referencias, con su DOI, están en la página 10 de la guía.</p>
</section>

<section class="fbe-sec">
  {cab('Preguntas', 'Antes de descargarla')}
  <div class="fbe-faq">{''.join(f'<details name="fbe-faq"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(FAQ))}</div>
</section>

<div class="fbe-final">
  {final_pic}
  <div class="fbe-final__txt">
    <h2>Un kilo de masa magra en veinte semanas.</h2>
    <p>Es la media de más de mil trescientas personas, no una promesa para ti.</p>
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
    os.makedirs(SAL + 'img', exist_ok=True); os.makedirs(R + 'pdf', exist_ok=True)
    for f in ('extra.css', 'extra.js'): shutil.copy(BASE + f, SAL + f)
    h = open(BASE + 'index.html', encoding='utf-8').read(); cabeza = h[:h.index('<body')]
    cabeza = cabeza.replace('Cómo empezar: las primeras 4 semanas · Guía gratuita', f'{TIT} · Guía gratuita')
    cabeza = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + DESC, cabeza)
    cabeza = cabeza.replace('img/portapapeles.webp', 'img/cuatro-pasos.webp' if orig('cuatro-pasos') else 'img/portada-guia.webp')
    assert cabeza.count(TIT) == 2 and cabeza.count(DESC) == 2
    cabeza = cabeza.replace('</style>\n<link rel="stylesheet" href="extra.css">', CSS + '</style>\n<link rel="stylesheet" href="extra.css">'); assert CSS in cabeza
    open(SAL + 'index.html', 'w', encoding='utf-8').write(cabeza + cuerpo())
    shutil.copy(PDF, R + f'pdf/{ARCH}.pdf'); shutil.copy(PDF, SAL + f'{ARCH}.pdf')
    subprocess.run(['pdftoppm', '-r', '110', '-png', PDF, '/tmp/ver/lp24'], check=True)
    for pag, nombre in ((1, 'portada-guia'), (5, 'hoja-prueba'), (7, 'hoja-doce')):
        im = Image.open(f'/tmp/ver/lp24-{pag:02d}.png').convert('RGB').resize((640, 905), Image.LANCZOS); im.save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    for nombre in ('cuatro-pasos', 'pesado-vs-ligero', 'ultima-serie', 'hoja-doce-semanas', 'proteina-comidas'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((1200, 800), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=80, method=6)
    for nombre in ('ico-peso', 'ico-esfuerzo', 'ico-series', 'ico-progresar', 'ico-ultima-serie', 'ico-proteina'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((192, 192), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    if orig('sarten'):
        im = Image.open(orig('sarten')).convert('RGB'); w, hh = im.size; im.crop(((w - hh) // 2, 0, (w - hh) // 2 + hh, hh)).resize((176, 176), Image.LANCZOS).save(SAL + 'img/sarten.webp', quality=84, method=6)
    if orig('portada-musculo'): cuadrado_centrado(orig('portada-musculo'), 720).save(SAL + 'img/portada-musculo.webp', quality=82, method=6)
    # capa «vanguardia» (22/12/2026): 100 mejoras de aspecto, sin tocar el texto. Ver ../vanguardia/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vanguardia')); import vanguardia; vanguardia.pon(SAL)
    print('landing:', os.path.getsize(SAL + 'index.html'), 'bytes ·', sorted(os.listdir(SAL + 'img')))

if __name__ == '__main__': main()
