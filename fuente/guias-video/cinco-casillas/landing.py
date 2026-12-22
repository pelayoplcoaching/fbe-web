#!/usr/bin/env python3
"""Landing de la guía «Las cinco casillas a los 50» (vídeo del 10/1/2027).
Parte de la landing de las primeras semanas (misma cabecera, estilos y guion) y cambia el contenido.
El formulario es el común de las guías de la web («Guías (web) · todas»): no hay que tocar MailerLite.
python3 landing.py -> escribe guia-cinco-casillas/ y pdf/ en el repositorio fbe-web."""
import os, re, shutil, subprocess, sys
import numpy as np
from PIL import Image
R = '/home/claude/fbe-web/'; BASE = R + 'guia-primeras-semanas/'; SAL = R + 'guia-cinco-casillas/'
PDF = '/home/claude/trabajo/salida/guia-las-cinco-casillas-a-los-50.pdf'; ARCH = 'guia-las-cinco-casillas-a-los-50'
TIT = 'Las cinco casillas a los 50'; NPAG = 11
DESC = 'Guía gratuita en PDF: la hoja de las cinco casillas para hoy y para dentro de doce semanas, la tabla para puntuar la prueba del suelo y cuándo consultar.'
PUNTO = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><circle cx="5" cy="5" r="5" fill="currentColor"/></svg>'
CSS = '''
/* formulario propio (el comun de las guias de la web) y cinco casillas */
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
.fbe-lp .cc-cinco{display:flex;gap:10px;margin-top:6px}
.fbe-lp .cc-cinco i{flex:1;aspect-ratio:1;border-radius:16px;background:#ECE2F9;display:grid;place-items:center;font-style:normal;font-size:28px;font-weight:900;color:#6B21A8}
.fbe-lp .cc-cinco i:last-child{background:transparent;border:3px solid #ECE2F9;color:#ECE2F9}
.fbe-lp .cc-ico{display:block;width:72px;height:72px;border-radius:18px;margin-bottom:14px;box-shadow:0 12px 24px -14px rgba(107,33,168,.8)}
.fbe-lp .fbe-day.cc-resta li{grid-template-columns:40px 1fr}
.fbe-lp .fbe-day.cc-resta li::before{content:'\\2212 1';width:40px}
.fbe-lp .fbe-day.cc-resta li:last-child::before{content:'\\2212\\BD'}
.fbe-lp .cc-hoja{display:block;width:100%;max-width:420px;margin:0 auto;border-radius:14px;border:1px solid #E4DEEE;box-shadow:10px 12px 0 #6B21A8}
@media (min-width:1000px){.fbe-lp .fbe-wk.cc5{grid-template-columns:repeat(5,1fr)}.fbe-lp .fbe-wk.cc5 h3{font-size:17.5px}}
@media (min-width:760px) and (max-width:999px){.fbe-lp .fbe-wk.cc5{grid-template-columns:repeat(3,1fr)}}
'''
GW_JS = r"""(function(){var f=document.getElementById('gw-f');if(!f||!window.fetch||!window.FormData)return;var b=f.querySelector('button'),e=document.getElementById('gw-e'),c=f.elements['fields[email]'],t=b.textContent;
function mal(x){e.textContent=x;e.hidden=false;c.setAttribute('aria-invalid','true');c.focus();b.disabled=false;b.textContent=t}
c.addEventListener('input',function(){e.hidden=true;c.removeAttribute('aria-invalid')});
f.addEventListener('submit',function(ev){ev.preventDefault();if(f.elements.web.value)return;var v=c.value.trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return mal('Revisa el correo: falta algo o sobra un espacio.');
b.disabled=true;b.textContent='Enviando…';var d=new FormData(f);d.delete('web');d.set('fields[email]',v);
fetch(f.action,{method:'POST',body:d,headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(r){if(!r.success)return mal('MailerLite no ha aceptado ese correo. Revísalo o prueba con otro.');
f.hidden=true;var s=document.getElementById('gw-ok');s.hidden=false;s.focus();s.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});if(window.umami)umami.track('Guía gratuita',{guia:f.getAttribute('data-guia')})
}).catch(function(){mal('No he podido enviarlo. Comprueba la conexión y vuelve a probar.')})})})();"""

def ojo(t): return f'<span class="fbe-eyebrow">{PUNTO} {t}</span>'
def cab(e, h, p=''): return f'<div class="fbe-sec__head">{ojo(e)}<h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'

CASILLAS = [('Casilla 1', 'Diez segundos a una pierna.', 'Descalzo y cerca de una pared, sin agarrarte y sin volver a apoyar el pie.', 'Aguantas <u>10 s</u>'),
            ('Casilla 2', 'La silla, cinco veces.', 'Sin manos, con los brazos cruzados sobre el pecho.', 'En menos de <u>15 s</u>'),
            ('Casilla 3', 'Al suelo y de pie.', 'Empiezas con diez puntos. Cada mano o rodilla que apoyas resta uno.', 'Con <u>8</u> o más'),
            ('Casilla 4', 'Diez minutos a paso ligero.', 'El de quien ve que se le escapa el autobús.', '<u>10 min</u> seguidos'),
            ('Casilla 5', 'La fuerza de la mano.', 'Con dinamómetro. Sin aparato, la casilla se queda en blanco.', '<u>27</u> o <u>16 kg</u>')]
INDICE = [('01', 'Por qué estas cinco', 'El estudio de los británicos de 53 años y la ITV del coche.', 2), ('02', 'Tu hoja de las cinco casillas', 'Para hoy y para dentro de doce semanas.', 3), ('03', 'Diez segundos a una pierna', 'Cómo se hace, el estudio y su letra pequeña.', 4), ('04', 'La silla', 'Cinco veces, sin manos, en menos de quince segundos.', 5), ('05', 'El suelo', 'La tabla para puntuarla: cada apoyo y lo que resta.', 6), ('06', 'El paso y la mano', 'Diez minutos a paso ligero y los kilos del dinamómetro.', 7), ('07', 'Si te falta alguna', 'Lo que dicen los ensayos y por dónde empezar.', 8), ('08', 'La parte de médico', 'Cuándo no hacerlas y cuándo consultar.', 9)]
RESTA = ['Una mano', 'Un antebrazo', 'Una rodilla', 'El lado de la pierna', 'Una mano sobre tu propia rodilla']
REFS = [('Cooper R, Strand BH, Hardy R, Patel KV, Kuh D. (2014).', 'Physical capability in mid-life and survival over 13 years of follow-up: British birth cohort study.', 'BMJ', '348:g2219.', '10.1136/bmj.g2219'),
        ('Araujo CG, de Souza e Silva CG, Laukkanen JA, et al. (2022).', 'Successful 10-second one-legged stance performance predicts survival in middle-aged and older individuals.', 'British Journal of Sports Medicine', '56(17):975-980.', '10.1136/bjsports-2021-105360'),
        ('Araújo CGS, de Souza e Silva CG, Myers J, et al. (2026).', 'Sitting-rising test scores predict natural and cardiovascular causes of deaths in middle-aged and older men and women.', 'European Journal of Preventive Cardiology', '33(12):2170-2178.', '10.1093/eurjpc/zwaf325')]
FAQ = [('¿Es gratis?', 'Sí. Dejas tu correo y la abres en PDF al momento.'), ('¿Qué más voy a recibir?', 'Cada domingo, el boletín de Fuerza Basada en Evidencia, con el vídeo nuevo y el estudio que hay detrás. Te das de baja con un clic.'), ('¿Qué necesito para hacer las pruebas?', 'Para cuatro de las cinco, una silla sin brazos, una pared y el cronómetro del móvil. La quinta, la de la mano, necesita un dinamómetro: si no tienes uno a mano, esa casilla se queda en blanco.'), ('¿Sustituye a una valoración médica?', 'No. Es información general, no una valoración individual. La guía trae cuándo no hacer las pruebas y cuándo consultar.')]
CINCO_SVG = '<svg viewBox="0 0 520 150" role="img" aria-label="Cinco casillas: cuatro marcadas y una en blanco">' + ''.join(f'<rect x="{10 + k * 102}" y="26" width="92" height="92" rx="20" fill="{"#ECE2F9" if k < 4 else "none"}" stroke="#ECE2F9" stroke-width="{0 if k < 4 else 5}"/>' + (f'<path d="M{34 + k * 102} 74l16 16 30-34" fill="none" stroke="#6B21A8" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' if k < 4 else f'<text x="{56 + k * 102}" y="92" text-anchor="middle" font-size="56" font-weight="900" fill="#ECE2F9" font-family="Archivo,Arial,sans-serif">?</text>') for k in range(5)) + '</svg>'

CUERPO = f'''<body>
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
      <h1>Las cinco casillas <em>a los 50.</em></h1>
      <p class="fbe-hero__sub">Cumples cincuenta, las analíticas salen bien y aun así no sabes si vas bien o si ya vas tarde. Cinco pruebas, cuatro en casa y una con aparato, para saber por dónde empezar.</p>
      <ul class="fbe-checks">
        <li>La hoja de las cinco casillas, para hoy y para dentro de doce semanas</li>
        <li>La tabla para puntuar la prueba del suelo</li>
        <li>La lista de cuándo consultar con tu médico</li>
      </ul>
      <div class="fbe-hero__cta"><a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↓</span></a><span class="fbe-hero__note">Gratis · PDF · {NPAG} páginas</span></div>
    </div>
    <div class="fbe-shot" aria-hidden="true">
      <img class="fbe-shot__b" src="img/hoja-casillas.webp" width="640" height="905" alt="">
      <img class="fbe-shot__a" src="img/portada-guia.webp" width="640" height="905" alt="">
      <span class="fbe-float fbe-float--b">4 en casa</span>
      <span class="fbe-float fbe-float--a">1 con aparato</span>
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
  <form id="gw-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/207540036333209439/subscribe" method="post" target="_blank" novalidate data-guia="cinco-casillas">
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
  {cab('Cuatro en casa y una con aparato', 'Las cinco casillas', 'Una pierna, una silla, el suelo, el paso y la mano. Cada una, con cuándo se marca.')}
  <img class="fbe-ban" src="img/cuatro-en-casa.webp" width="1200" height="800" loading="lazy" alt="Una casa con cuatro habitaciones, una por prueba, y un dinamómetro fuera">
  <ol class="fbe-wk cc5">{''.join(f'<li><img class="cc-ico" src="img/casilla-{n}.webp" width="192" height="192" loading="lazy" alt=""><div class="fbe-wk__k">{k}<i></i></div><h3>{h}</h3><p>{p}</p><b>{b}</b></li>' for n, (k, h, p, b) in enumerate(CASILLAS, 1))}</ol>
  <p class="fbe-note">Los ocho puntos del suelo y los diez minutos a paso ligero son criterio mío. Los cortes de la silla y de la mano son del consenso europeo de sarcopenia, pensados para personas mayores: a los cincuenta son un mínimo.</p>
</section>

<section class="fbe-sec">
  {cab('El estudio de los cincuenta y tres', 'Tres gestos de andar por casa, y trece años después', 'Cada cifra, con su población y su fuente.')}
  <img class="fbe-ban" src="img/tres-gestos.webp" width="1200" height="800" loading="lazy" alt="Una casa, un maletín de enfermera, una silla, un dinamómetro y un cronómetro">
  <div class="fbe-grid fbe-grid--3">
    <div class="fbe-stat fbe-stat--o"><div class="fbe-stat__n">2.766</div><div class="fbe-stat__l">británicos de 53 años</div><p class="fbe-stat__p">Nacidos la misma semana de marzo de 1946. Una enfermera fue a su casa y les midió tres cosas.</p><div class="fbe-stat__src">Cooper · BMJ · 2014</div></div>
    <div class="fbe-stat fbe-stat--l"><div class="fbe-stat__n">3</div><div class="fbe-stat__l">gestos de andar por casa</div><p class="fbe-stat__p">La fuerza de la mano, levantarse de una silla y aguantar a una pierna.</p><div class="fbe-stat__src">Cooper · BMJ · 2014</div></div>
    <div class="fbe-stat fbe-stat--d"><div class="fbe-stat__n">13 <small>años</small></div><div class="fbe-stat__l">de seguimiento</div><p class="fbe-stat__p">La quinta parte con peores resultados tenía entre tres y cuatro veces más riesgo de haber muerto que la quinta parte con mejores.</p><div class="fbe-stat__src">Cooper · BMJ · 2014</div></div>
  </div>
  <div class="fbe-curve">
    <div><img class="fbe-tile" src="img/itv.webp" width="88" height="88" loading="lazy" alt="Un coche en el elevador de la ITV"><h3>Es como la ITV <em>del coche.</em></h3><p>La ITV no te dice cuántos kilómetros le quedan al motor. Te dice qué conviene revisar antes de que te deje tirado en la autovía.</p><small>Ojo al verbo: se asocia. Garantía no hay, y no te la voy a prometer.</small></div>
    {CINCO_SVG}
  </div>
</section>

<section class="fbe-sec">
  {cab('Dentro de la guía', 'Once páginas y tu hoja de las cinco casillas', 'Cómo se hace cada prueba, cuándo se marca, qué estudio hay detrás y qué hacer si te falta alguna.')}
  <ol class="fbe-index">{''.join(f'<li><b>{a}</b><span>{b}<small>{c}</small></span><i>pág. {d}</i></li>' for a, b, c, d in INDICE)}</ol>
</section>

<section class="fbe-sec">
  {cab('La casilla tres', 'La tabla para puntuar el suelo', 'Siéntate en el suelo y vuelve a ponerte de pie, sin prisa y con los menos apoyos que puedas.')}
  <div class="fbe-grid fbe-grid--2" style="align-items:start"><div class="fbe-day fbe-day--b cc-resta"><div class="fbe-day__h">Empiezas con diez puntos <span>y cada apoyo resta</span></div><ul>{''.join(f'<li><span>{x}<small>resta un punto</small></span></li>' for x in RESTA)}<li><span>Si te tambaleas<small>resta medio punto</small></span></li></ul></div>
  <div><img class="cc-hoja" src="img/tabla-suelo.webp" width="640" height="905" loading="lazy" alt="La página de la guía con la tabla para puntuar la prueba del suelo"></div></div>
  <div class="fbe-specs"><span><b>5</b> puntos para sentarte</span><span><b>5</b> para levantarte</span><span><b>8</b> o más: casilla marcada</span></div>
  <p class="fbe-note">«Ya, Pelayo, pero yo con mi rodilla eso no lo hago.» Pues no lo hagas. Con una prótesis o con una rodilla que duele, esa casilla se queda en blanco y no significa nada.</p>
</section>

<section class="fbe-sec">
  {cab('Cómo se usa', 'Tres pasos para hoy')}
  <div class="fbe-use"><img class="fbe-pic" src="img/hoja-cinco.webp" width="1200" height="800" loading="lazy" alt="Un portapapeles con cuatro casillas marcadas y una en blanco">
  <ol class="fbe-steps"><li><b>1</b><span><strong>Haz hoy las cuatro de casa</strong> y apunta el resultado con la fecha.</span></li><li><b>2</b><span><strong>Puntúa el suelo</strong> con la tabla: diez puntos menos los apoyos.</span></li><li><b>3</b><span><strong>Pon en el calendario la fecha de dentro de doce semanas.</strong> Ese día repites las pruebas.</span></li></ol></div>
</section>

<section class="fbe-sec">
  {cab('Si te falta alguna', 'No vas tarde', 'Aquí pasamos de asociaciones a ensayos, es decir, estudios donde un grupo entrena y otro no.')}
  <img class="fbe-ban" style="aspect-ratio:3/2;max-width:620px" src="img/doce-semanas.webp" width="1200" height="800" loading="lazy" alt="Un calendario con doce semanas y una banderita al final">
  <ol class="fbe-steps fbe-steps--3"><li><b>1</b><span><strong>La silla mejora con fuerza</strong>Una revisión juntó 121 ensayos y casi 7.000 personas mayores. Entrenar fuerza mejoró de forma clara el gesto de levantarse de una silla.</span></li><li><b>2</b><span><strong>El equilibrio se entrena</strong>En 23 ensayos con mayores de 65, lo que mejor funcionó fueron tres sesiones semanales durante unas doce semanas.</span></li><li><b>3</b><span><strong>Levantarse del suelo se aprende practicándolo</strong>En un ensayo pequeño, también con mayores, tres de cada cuatro ya se levantaban solos desde tumbados, con una silla al lado. Tras cinco sesiones de práctica se levantaban todos. De los que solo vieron un vídeo, los mismos dos de cada tres que al empezar.</span></li></ol>
  <p class="fbe-note">Con una letra pequeña importante: casi todos estos ensayos son en mayores de sesenta. El dato para los cincuenta no lo tengo, y prefiero decírtelo. Y nadie ha demostrado que marcar una casilla que hoy no marcas te alargue la vida.</p>
</section>

<section class="fbe-sec">
  {cab('Para quién es', 'Para quién es, y lo que no es')}
  <div class="fbe-grid fbe-grid--2">
    <div class="fbe-fit fbe-fit--yes"><h3>Es para ti si…</h3><ul><li>Tienes cincuenta, o andas cerca, y quieres saber por dónde empezar.</li><li>Las analíticas te salen bien y aun así no sabes si vas bien.</li><li>Quieres medirte hoy y volver a medirte dentro de doce semanas.</li></ul></div>
    <div class="fbe-fit fbe-fit--no"><h3>Lo que no es</h3><ul><li>Un pronóstico: son asociaciones, y garantía no hay.</li><li>Un sustituto de tu médico: la guía te dice cuándo consultar.</li></ul></div>
  </div>
  <p class="fbe-warn"><strong>Un aviso de médico.</strong> Estas pruebas no se hacen con mareo, con dolor o después de una caída reciente. Y hay tres cosas que se consultan antes de entrenar por tu cuenta: perder fuerza de forma rápida, en pocas semanas; caerte sin un motivo claro; y dejar de poder hacer algo que hace seis meses hacías sin pensar. Está en la página 9.</p>
</section>

<div class="fbe-quote"><span aria-hidden="true">“</span><p>Una casilla en blanco es lo primero que te toca entrenar.</p><footer>Pelayo · médico internista</footer></div>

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
  <p class="fbe-note">Las once referencias, con su DOI, están en la página 10 de la guía.</p>
</section>

<section class="fbe-sec">
  {cab('Preguntas', 'Antes de descargarla')}
  <div class="fbe-faq">{''.join(f'<details name="fbe-faq"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(FAQ))}</div>
</section>

<div class="fbe-final">
  <img class="fbe-pic" src="img/portada-cinco.webp" width="720" height="720" loading="lazy" alt="Una zapatilla, una silla, una esterilla, otro par de zapatillas y un dinamómetro">
  <div class="fbe-final__txt">
    <h2>Si te falta alguna, ya sabes por dónde empezar.</h2>
    <p>Cinco casillas, cuatro en casa y una con aparato.</p>
    <a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↑</span></a>
  </div>
</div>
<p class="fbe-foot">© 2027 Fuerza Basada en Evidencia · <a href="https://www.youtube.com/@fuerzabasadaenevidencia">YouTube</a><br>Contenido divulgativo: no sustituye una valoración médica individual.</p>
</div>
<script src="extra.js" defer></script>
<script>{GW_JS}</script>
</body>
</html>
'''

def main():
    os.makedirs(SAL + 'img', exist_ok=True); os.makedirs(R + 'pdf', exist_ok=True)
    for f in ('extra.css', 'extra.js'): shutil.copy(BASE + f, SAL + f)
    h = open(BASE + 'index.html', encoding='utf-8').read(); cabeza = h[:h.index('<body')]
    cabeza = cabeza.replace('Cómo empezar: las primeras 4 semanas · Guía gratuita', f'{TIT} · Guía gratuita')
    cabeza = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + DESC, cabeza)
    cabeza = cabeza.replace('img/portapapeles.webp', 'img/cuatro-en-casa.webp')
    assert cabeza.count(TIT) == 2 and cabeza.count(DESC) == 2
    cabeza = cabeza.replace('</style>\n<link rel="stylesheet" href="extra.css">', CSS + '</style>\n<link rel="stylesheet" href="extra.css">'); assert CSS in cabeza
    open(SAL + 'index.html', 'w', encoding='utf-8').write(cabeza + CUERPO)
    shutil.copy(PDF, R + f'pdf/{ARCH}.pdf'); shutil.copy(PDF, SAL + f'{ARCH}.pdf')
    subprocess.run(['pdftoppm', '-r', '110', '-png', PDF, '/tmp/ver/lp'], check=True)
    for pag, nombre in ((1, 'portada-guia'), (3, 'hoja-casillas'), (6, 'tabla-suelo')):
        im = Image.open(f'/tmp/ver/lp-{pag:02d}.png').convert('RGB').resize((640, 905), Image.LANCZOS); im.save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    O = '/home/claude/trabajo/img-orig/'
    for nombre, lado in (('cuatro-en-casa', (1200, 800)), ('tres-gestos', (1200, 800)), ('hoja-cinco', (1200, 800)), ('doce-semanas', (1200, 800))):
        Image.open(O + nombre + '.png').convert('RGB').resize(lado, Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=80, method=6)
    for n, nombre in enumerate(('casilla-1-pierna', 'casilla-2-silla', 'casilla-3-suelo', 'casilla-4-paso', 'casilla-5-mano'), 1):
        Image.open(O + nombre + '.png').convert('RGB').resize((192, 192), Image.LANCZOS).save(SAL + f'img/casilla-{n}.webp', quality=82, method=6)
    # el cierre va recortado en círculo: las cinco pruebas se encogen sobre su mismo fondo para que no se corten
    im = Image.open(O + 'portada-cinco.png').convert('RGB'); a = np.asarray(im).astype(np.int16); bg = np.median(a[:200].reshape(-1, 3), axis=0); L = 1254; k = int(L * 0.80)
    peq = im.resize((k, k), Image.LANCZOS); F = 60; e = np.minimum(np.arange(k), np.arange(k)[::-1]).clip(0, F) / F; m = np.outer(e, e) ** 0.5; m = m * m * (3 - 2 * m)
    lienzo = Image.new('RGB', (L, L), tuple(int(round(v)) for v in bg)); lienzo.paste(peq, ((L - k) // 2, (L - k) // 2 + 30), Image.fromarray((m * 255).astype(np.uint8), 'L'))
    lienzo.resize((720, 720), Image.LANCZOS).save(SAL + 'img/portada-cinco.webp', quality=82, method=6)
    im = Image.open(O + 'itv.png').convert('RGB'); w, h = im.size; im.crop(((w - h) // 2 + 20, 0, (w - h) // 2 + 20 + h, h)).resize((176, 176), Image.LANCZOS).save(SAL + 'img/itv.webp', quality=84, method=6)
    # capa «vanguardia» (22/12/2026): 100 mejoras de aspecto, sin tocar el texto. Ver ../vanguardia/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vanguardia')); import vanguardia; vanguardia.pon(SAL)
    print('landing:', os.path.getsize(SAL + 'index.html'), 'bytes ·', sorted(os.listdir(SAL + 'img')))

if __name__ == '__main__': main()
