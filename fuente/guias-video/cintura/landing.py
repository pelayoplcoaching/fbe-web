#!/usr/bin/env python3
"""Landing de la guía «La cinta y el plan de la semana» (vídeo del 17/1/2027).
Parte de la landing de las primeras semanas (misma cabecera, estilos y guion) y cambia el contenido.
El formulario es el común de las guías de la web («Guías (web) · todas»): no hay que tocar MailerLite.
Las imágenes son opcionales: si no está la de un hueco, el hueco se cierra.
python3 landing.py -> escribe guia-cintura/ y pdf/ en el repositorio fbe-web."""
import os, re, shutil, subprocess, sys
import numpy as np
from PIL import Image
R = '/home/claude/fbe-web/'; BASE = R + 'guia-primeras-semanas/'; SAL = R + 'guia-cintura/'
PDF = '/home/claude/trabajo/salida/guia-la-cinta-y-el-plan-de-la-semana.pdf'; ARCH = 'guia-la-cinta-y-el-plan-de-la-semana'
O = '/home/claude/trabajo/img17/'
TIT = 'La cinta y el plan de la semana'; NPAG = 11
DESC = 'Guía gratuita en PDF: dónde va la cinta métrica, los dos cortes y una casilla para tu cifra de hoy, las cinco casillas para llevar a tu médico y el plan de la semana.'
PUNTO = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><circle cx="5" cy="5" r="5" fill="currentColor"/></svg>'
CSS = '''
/* formulario propio (el comun de las guias de la web) y piezas de la cinta */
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

SEIS = [('ico-cinta', 'Para medirte', 'La cinta métrica.', 'Para la barriga, te dice más que la báscula.', 'Cada <u>4 semanas</u>'),
        ('ico-aerobico', 'Primer punto', 'El ejercicio aeróbico.', 'Andar rápido, bici o correr. Por cada media hora más a la semana, la cintura bajaba medio centímetro.', '<u>150 min</u> a la semana'),
        ('ico-fuerza', 'Segundo punto', 'La fuerza.', 'En adultos sanos redujo la grasa corporal, y también la visceral. Va junto al aeróbico.', 'Las dos <u>juntas</u>'),
        ('ico-comida', 'Tercer punto', 'La comida.', 'Calcular a ojo lo que comemos se nos da mal.', 'Comer <u>algo menos</u>'),
        ('ico-bascula', 'Un dato que engaña', 'La báscula.', 'Puede no moverse y la grasa de dentro estar bajando.', 'Un <u>6 %</u> menos, sin perder peso'),
        ('ico-abdominales', 'Mi criterio', 'Los abdominales.', 'Te dan un abdomen más fuerte. Pero yo no contaría con ellos para bajar la cintura.', 'No están en la <u>lista</u>')]
INDICE = [('01', 'Por qué sale', 'El metabolismo no se te ha parado: de dónde sale la barriga.', 2), ('02', 'Las dos grasas', 'La que se pellizca, la de dentro y por qué importa la cintura.', 3), ('03', 'Tu hoja de la cinta', 'El dibujo de dónde va, los dos cortes y tu cifra de hoy.', 4), ('04', 'La parte de médico', 'Las cinco casillas para llevar a tu médico.', 5), ('05', '¿Y los abdominales?', 'Los ensayos que lo han puesto a prueba, y mi criterio.', 6), ('06', 'Aeróbico y fuerza', 'Los minutos a la semana y por qué van juntos.', 7), ('07', 'La comida, y el dato que engaña', 'Lo que apuntamos, lo que comemos y la báscula que no se mueve.', 8), ('08', 'El plan de la semana', 'Cuatro semanas en una hoja y la cinta cada cuatro.', 9)]
CINCO = [('La cintura', 'la que ya te has medido'), ('La tensión', ''), ('El azúcar en ayunas', ''), ('Los triglicéridos', 'grasas de la sangre'), ('El colesterol HDL', 'es decir, el bueno')]
REFS = [('Pontzer H, Yamada Y, Sagayama H, et al. (2021).', 'Daily energy expenditure through the human life course.', 'Science', '373(6556):808-812.', '10.1126/science.abe5017'),
        ('Jayedi A, Soltani S, Zargar MS, Khan TA, Shab-Bidar S. (2020).', 'Central fatness and risk of all cause mortality: systematic review and dose-response meta-analysis of 72 prospective cohort studies.', 'BMJ', '370:m3324.', '10.1136/bmj.m3324'),
        ('Jayedi A, Soltani S, Emadi A, Zargar MS, Najafi A. (2024).', 'Aerobic Exercise and Weight Loss in Adults: A Systematic Review and Dose-Response Meta-Analysis.', 'JAMA Network Open', '7(12):e2452185.', '10.1001/jamanetworkopen.2024.52185')]
FAQ = [('¿Es gratis?', 'Sí. Dejas tu correo y la abres en PDF al momento.'), ('¿Qué más voy a recibir?', 'Cada domingo, el boletín de Fuerza Basada en Evidencia, con el vídeo nuevo y el estudio que hay detrás. Te das de baja con un clic.'), ('¿Qué necesito?', 'Una cinta métrica. Las otras cuatro casillas de la parte de médico, la tensión y tres datos de una analítica, se las pides a tu médico si pasas de los cortes.'), ('¿Sustituye a una valoración médica?', 'No. Es información general, no una valoración individual. Los cortes sirven de aviso, no de diagnóstico, y tus cifras las valora tu médico.')]
TORSO = '''<svg viewBox="0 0 240 300" role="img" aria-label="Dónde va la cinta: a media altura entre la última costilla y el hueso de la cadera">
<path d="M62 14C62 14 84 26 120 26C156 26 178 14 178 14C196 22 204 44 200 76C196 108 182 132 178 160C176 176 184 204 192 232C198 254 198 276 196 292L44 292C42 276 42 254 48 232C56 204 64 176 62 160C58 132 44 108 40 76C36 44 44 22 62 14Z" fill="#F6F1FC" stroke="#D8C5F1" stroke-width="2"/>
<path d="M66 92C88 120 152 120 174 92" fill="none" stroke="#B57BEA" stroke-width="2" stroke-dasharray="4 4"/>
<line x1="22" y1="124" x2="218" y2="124" stroke="#B57BEA" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="120" y="141">última costilla</text>
<line x1="22" y1="216" x2="218" y2="216" stroke="#B57BEA" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="120" y="233">hueso de la cadera</text>
<rect x="54" y="162" width="132" height="16" rx="4" fill="#6B21A8"/>
<g stroke="#fff" stroke-width="1.4" opacity=".75"><line x1="66" y1="166" x2="66" y2="174"/><line x1="78" y1="166" x2="78" y2="171"/><line x1="90" y1="166" x2="90" y2="174"/><line x1="102" y1="166" x2="102" y2="171"/><line x1="114" y1="166" x2="114" y2="174"/><line x1="126" y1="166" x2="126" y2="171"/><line x1="138" y1="166" x2="138" y2="174"/><line x1="150" y1="166" x2="150" y2="171"/><line x1="162" y1="166" x2="162" y2="174"/><line x1="174" y1="166" x2="174" y2="171"/></g>
<text class="f" x="120" y="198">la cinta, a media altura</text>
<g stroke="#6B21A8" stroke-width="1.6" fill="none"><path d="M228 128V158M224 134l4-6 4 6M224 152l4 6 4-6"/><path d="M228 182V212M224 188l4-6 4 6M224 206l4 6 4-6"/></g>
</svg>'''
# esquema (no una gráfica de datos): el gasto, estable de los 20 a los 60 y bajando después
ESQUEMA = '''<svg viewBox="0 0 520 262" role="img" aria-label="Esquema: el gasto de energía se mantiene estable entre los 20 y los 60 años y empieza a bajar pasados los sesenta">
<line x1="40" y1="216" x2="490" y2="216" stroke="#4A3F5E" stroke-width="2"/>
<path d="M60 96H330C390 96 430 116 480 154" fill="none" stroke="#F2B544" stroke-width="7" stroke-linecap="round"/>
<circle cx="60" cy="96" r="8" fill="#F2B544"/><circle cx="330" cy="96" r="8" fill="#F2B544"/>
<line x1="60" y1="108" x2="60" y2="216" stroke="#4A3F5E" stroke-width="1.5" stroke-dasharray="4 5"/><line x1="330" y1="108" x2="330" y2="216" stroke="#4A3F5E" stroke-width="1.5" stroke-dasharray="4 5"/>
<text x="60" y="246" text-anchor="middle">20 años</text><text x="330" y="246" text-anchor="middle">60 años</text>
<text x="60" y="70">El gasto se mantiene estable</text>
<text x="490" y="196" text-anchor="end">Empieza a bajar</text>
<text class="p" x="60" y="24">Esquema, no una gráfica de datos</text>
</svg>'''

def cuerpo():
    cajon = f'<img class="fbe-tile" src="img/cajon.webp" width="88" height="88" loading="lazy" alt="Un cajón de cocina lleno de trastos">' if orig('cajon') else ''
    plan_pic = '<img class="fbe-pic" src="img/plan-semana.webp" width="1200" height="800" loading="lazy" alt="Una hoja con el plan de la semana">' if orig('plan-semana') else '<img class="cc-hoja" src="img/hoja-plan.webp" width="640" height="905" loading="lazy" alt="La página de la guía con el plan de la semana">'
    final_pic = '<img class="fbe-pic" src="img/portada-cinta.webp" width="720" height="720" loading="lazy" alt="Una cinta métrica enrollada">' if orig('portada-cinta') else ''
    return f'''<body>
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
      <h1>La cinta y <em>el plan de la semana.</em></h1>
      <p class="fbe-hero__sub">Pasas de los cuarenta y un día el pantalón de siempre no abrocha. Por qué te sale barriga, cómo saber en casa si la tuya preocupa a un médico y qué la baja de verdad.</p>
      <ul class="fbe-checks">
        <li>La hoja de la cinta: dónde va, los dos cortes y una casilla para tu cifra de hoy</li>
        <li>Las cinco casillas para llevar a tu médico</li>
        <li>El plan de la semana, en una hoja</li>
      </ul>
      <div class="fbe-hero__cta"><a class="fbe-btn" href="#fbe-guia">Quiero la guía <span aria-hidden="true">↓</span></a><span class="fbe-hero__note">Gratis · PDF · {NPAG} páginas</span></div>
    </div>
    <div class="fbe-shot" aria-hidden="true">
      <img class="fbe-shot__b" src="img/hoja-cinta.webp" width="640" height="905" alt="">
      <img class="fbe-shot__a" src="img/portada-guia.webp" width="640" height="905" alt="">
      <span class="fbe-float fbe-float--b">102 · 88 cm</span>
      <span class="fbe-float fbe-float--a">150 min</span>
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
  <form id="gw-f" action="https://assets.mailerlite.com/jsonp/1626427/forms/207540036333209439/subscribe" method="post" target="_blank" novalidate data-guia="cintura">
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
  {cab('Tres cosas, y ninguna es un secreto', 'Qué la baja, y qué no', 'Los minutos de aeróbico, la fuerza y comer algo menos. Los abdominales no están en la lista.')}
  {ban('cinta-vs-bascula', 'Una cinta métrica y una báscula')}
  <ol class="fbe-wk cc6">{''.join(f'<li>{ico(i)}<div class="fbe-wk__k">{k}<i></i></div><h3>{h}</h3><p>{p}</p><b>{b}</b></li>' for i, k, h, p, b in SEIS)}</ol>
  <p class="fbe-note">Medirte cada cuatro semanas y no contar con los abdominales para bajar la cintura son criterio mío. Los 150 minutos y el medio centímetro salen de 116 ensayos con casi 7.000 adultos con sobrepeso u obesidad. El 6 %, de 117 estudios con pruebas de imagen.</p>
</section>

<section class="fbe-sec">
  {cab('Por qué sale', 'El metabolismo no se te ha parado', 'Se ha medido. Cada cifra, con su población y su fuente.')}
  <div class="fbe-grid fbe-grid--3">
    <div class="fbe-stat fbe-stat--o"><div class="fbe-stat__n">6.421</div><div class="fbe-stat__l">personas de 29 países</div><p class="fbe-stat__p">De ocho días a noventa y cinco años. Midieron cuánta energía gastaban en su vida normal.</p><div class="fbe-stat__src">Pontzer · Science · 2021</div></div>
    <div class="fbe-stat fbe-stat--l"><div class="fbe-stat__n">20 a 60</div><div class="fbe-stat__l">años, con el gasto estable</div><p class="fbe-stat__p">A igualdad de peso y de masa magra, que es sobre todo músculo. Empieza a bajar pasados los sesenta.</p><div class="fbe-stat__src">Pontzer · Science · 2021</div></div>
    <div class="fbe-stat fbe-stat--d"><div class="fbe-stat__n">1,5 <small>kg</small></div><div class="fbe-stat__l">más cada cuatro años, de media</div><p class="fbe-stat__p">En más de 120.000 adultos estadounidenses sin obesidad. Se asociaba con cambios pequeños en la comida, el movimiento, el sueño y las horas de tele.</p><div class="fbe-stat__src">Mozaffarian · N Engl J Med · 2011</div></div>
  </div>
  <div class="fbe-curve">
    <div>{cajon}<h3>Es como el cajón de los trastos <em>de la cocina.</em></h3><p>Nadie lo llena en un día, y un día deja de cerrar.</p><small>Y con la edad la grasa se reparte de otra manera: va más al abdomen, y sobre todo a la grasa visceral, la que rodea los órganos por dentro. Eso puede pasar aunque tu peso siga igual.</small></div>
    {ESQUEMA}
  </div>
</section>

<section class="fbe-sec">
  {cab('Dentro de la guía', 'Once páginas, tu hoja de la cinta y tu plan de la semana', 'Por qué sale, cuál preocupa, cómo se mide y qué la baja, con el estudio que hay detrás de cada cifra.')}
  <ol class="fbe-index">{''.join(f'<li><b>{a}</b><span>{b}<small>{c}</small></span><i>pág. {d}</i></li>' for a, b, c, d in INDICE)}</ol>
</section>

<section class="fbe-sec">
  {cab('La hoja de la cinta', 'En casa no tienes escáner, pero tienes una cinta métrica', 'La grasa de dentro no se pellizca. Lo que sí puedes hacer es medirte la cintura, siempre igual.')}
  {ban('cinta-maniqui', 'Una cinta métrica alrededor de un maniquí, a media altura')}
  <div class="fbe-grid fbe-grid--2" style="align-items:center"><div class="fbe-day fbe-day--b cc-plan cc-pasos"><div class="fbe-day__h">Se mide así <span>siempre igual</span></div><ul><li><span>De pie.</span></li><li><span>La cinta, a media altura<small>entre la última costilla y el hueso de la cadera</small></span></li><li><span>La cinta recta<small>sin apretar y sin meter barriga</small></span></li><li><span>Y siempre en el mismo sitio.</span></li></ul></div>
  <figure class="cc-dib">{TORSO}<figcaption>El dibujo de la página 4 de la guía</figcaption></figure></div>
  <div class="fbe-specs"><span><b>102 cm</b> en hombres</span><span><b>88 cm</b> en mujeres</span><span>O menos de <b>la mitad</b> de tu altura</span></div>
  <p class="fbe-note">Con su letra pequeña: esos cortes salen de población blanca, y sirven de aviso, no de diagnóstico. La regla de la mitad de la altura sale de una revisión de 78 estudios en 14 países.</p>
</section>

<section class="fbe-sec">
  {cab('Cómo se usa', 'El plan de la semana cabe en una hoja')}
  <div class="fbe-use">{plan_pic}
  <ol class="fbe-steps"><li><b>1</b><span><strong>Mídete hoy la cintura</strong> y apunta tu cifra en la hoja.</span></li><li><b>2</b><span><strong>Apunta cada día</strong> tus minutos de aeróbico y marca los días de fuerza.</span></li><li><b>3</b><span><strong>Cada cuatro semanas, vuelve a medirte.</strong> Siempre en el mismo sitio.</span></li></ol></div>
  {ban('cuatro-semanas', 'Un calendario de cuatro semanas con una cinta métrica', ' style="aspect-ratio:3/2;max-width:620px;margin-top:22px"')}
</section>

<section class="fbe-sec">
  {cab('La parte de médico', 'Si pasas de los cortes: cinco casillas', 'Si pasas de esos cortes, pide que te miren cuatro cosas más.')}
  {ban('cinco-metabolico', 'Cinco casillas: una cinta métrica, un tensiómetro y tres tubos de analítica')}
  <ol class="cc-cinco">{''.join(f'<li><span>{a}{f"<small>{b}</small>" if b else ""}</span></li>' for a, b in CINCO)}</ol>
  <p class="fbe-note">Con tres alteradas de las cinco hablamos de síndrome metabólico, un conjunto de factores que suben el riesgo de infarto y de diabetes. En la página 5 tienes cada casilla con su corte y un hueco para tu cifra, para llevársela a tu médico.</p>
</section>

<section class="fbe-sec">
  {cab('Para quién es', 'Para quién es, y lo que no es')}
  <div class="fbe-grid fbe-grid--2">
    <div class="fbe-fit fbe-fit--yes"><h3>Es para ti si…</h3><ul><li>Has pasado de los cuarenta y el pantalón de siempre ya no abrocha.</li><li>Quieres saber en casa, con una cinta métrica, si tu barriga preocupa a un médico.</li><li>Quieres un plan de la semana que quepa en una hoja.</li></ul></div>
    <div class="fbe-fit fbe-fit--no"><h3>Lo que no es</h3><ul><li>Una promesa de vientre plano: lo esperable, si lo mantienes unos meses, es una cintura con algún centímetro menos.</li><li>Un diagnóstico: los cortes sirven de aviso, y tus cifras las valora tu médico.</li></ul></div>
  </div>
  <p class="fbe-warn"><strong>Un aviso de médico.</strong> Una barriga que crece en pocas semanas, que duele o que viene con pérdida de peso es otra cosa, y se consulta.</p>
</section>

<div class="fbe-quote"><span aria-hidden="true">“</span><p>Para la barriga, la cinta métrica te dice más que la báscula.</p><footer>Pelayo · médico internista</footer></div>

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
  <p class="fbe-note">Las veinte referencias, con su DOI, están en la página 10 de la guía.</p>
</section>

<section class="fbe-sec">
  {cab('Preguntas', 'Antes de descargarla')}
  <div class="fbe-faq">{''.join(f'<details name="fbe-faq"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(FAQ))}</div>
</section>

<div class="fbe-final">
  {final_pic}
  <div class="fbe-final__txt">
    <h2>Una cinta métrica, la mitad de tu altura y 150 minutos a la semana.</h2>
    <p>No te voy a prometer un vientre plano, y menos en enero.</p>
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
    cabeza = cabeza.replace('img/portapapeles.webp', 'img/cinta-vs-bascula.webp' if orig('cinta-vs-bascula') else 'img/portada-guia.webp')
    assert cabeza.count(TIT) == 2 and cabeza.count(DESC) == 2
    cabeza = cabeza.replace('</style>\n<link rel="stylesheet" href="extra.css">', CSS + '</style>\n<link rel="stylesheet" href="extra.css">'); assert CSS in cabeza
    open(SAL + 'index.html', 'w', encoding='utf-8').write(cabeza + cuerpo())
    shutil.copy(PDF, R + f'pdf/{ARCH}.pdf'); shutil.copy(PDF, SAL + f'{ARCH}.pdf')
    subprocess.run(['pdftoppm', '-r', '110', '-png', PDF, '/tmp/ver/lp17'], check=True)
    for pag, nombre in ((1, 'portada-guia'), (4, 'hoja-cinta'), (9, 'hoja-plan')):
        im = Image.open(f'/tmp/ver/lp17-{pag:02d}.png').convert('RGB').resize((640, 905), Image.LANCZOS); im.save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    for nombre in ('cinta-vs-bascula', 'cinta-maniqui', 'cinco-metabolico', 'plan-semana', 'cuatro-semanas'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((1200, 800), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=80, method=6)
    for nombre in ('ico-cinta', 'ico-aerobico', 'ico-fuerza', 'ico-comida', 'ico-bascula', 'ico-abdominales'):
        if orig(nombre): Image.open(orig(nombre)).convert('RGB').resize((192, 192), Image.LANCZOS).save(SAL + f'img/{nombre}.webp', quality=82, method=6)
    if orig('cajon'):
        im = Image.open(orig('cajon')).convert('RGB'); w, hh = im.size; im.crop(((w - hh) // 2, 0, (w - hh) // 2 + hh, hh)).resize((176, 176), Image.LANCZOS).save(SAL + 'img/cajon.webp', quality=84, method=6)
    if orig('portada-cinta'):
        # el cierre va recortado en círculo: se centra el objeto en un cuadrado donde cabe entero dentro del círculo
        im = Image.open(orig('portada-cinta')).convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
        bg = np.median(np.concatenate([a[:60].reshape(-1, 3), a[:, :30].reshape(-1, 3)]), axis=0); m = np.abs(a - bg).max(axis=2) > 30
        ys = np.where(m.sum(axis=1) > 8)[0]; xs = np.where(m.sum(axis=0) > 8)[0]; x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        S = int(np.hypot(x1 - x0, y1 - y0) * 1.07); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; F = 50
        ex = np.minimum(np.arange(W), np.arange(W)[::-1]).clip(0, F) / F; ey = np.minimum(np.arange(H), np.arange(H)[::-1]).clip(0, F) / F; mk = np.outer(ey, ex) ** 0.5; mk = mk * mk * (3 - 2 * mk)
        lienzo = Image.new('RGB', (S, S), tuple(int(round(v)) for v in bg)); lienzo.paste(im, (S // 2 - cx, S // 2 - cy), Image.fromarray((mk * 255).astype(np.uint8), 'L'))
        lienzo.resize((720, 720), Image.LANCZOS).save(SAL + 'img/portada-cinta.webp', quality=82, method=6)
    # capa «vanguardia» (22/12/2026): 100 mejoras de aspecto, sin tocar el texto. Ver ../vanguardia/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vanguardia')); import vanguardia; vanguardia.pon(SAL)
    print('landing:', os.path.getsize(SAL + 'index.html'), 'bytes ·', sorted(os.listdir(SAL + 'img')))

if __name__ == '__main__': main()
