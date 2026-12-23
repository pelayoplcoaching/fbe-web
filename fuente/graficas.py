# Gráficas de los estudios dentro de los artículos (22/12/2026). En el artículo se escribe un bloque {{graf nombre}} y sale la figura.
# Cada cifra está en el resumen del estudio en PubMed (o en el artículo que lo cita). Cada figura lleva su fuente y la tabla con los números.
# Lo ejecuta interior.py antes de articulos.py. Estilos .gf en dic.css. Prueba: graficas.mjs.
def _gf_n(x, d=0): return f'{x:.{d}f}'.replace('.', ',').replace('-', '\u2212')
def _gf(id_, tit, sub, cuerpo, fuente, cab, filas, ojo=''):
    t = ''.join('<tr>' + ''.join(f'<{"th scope=" + chr(34) + "row" + chr(34) if i == 0 else "td"}>{c}</{"th" if i == 0 else "td"}>' for i, c in enumerate(f)) + '</tr>' for f in filas)
    return (f'<figure class="gf" id="graf-{id_}" data-g="{id_}"><figcaption><b>{tit}</b><span>{sub}</span></figcaption>{cuerpo}{f"<p class={chr(34)}gf-o{chr(34)}>{ojo}</p>" if ojo else ""}'
            f'<div class="gf-pie"><p>{fuente}</p><details><summary>Los números</summary><table><thead><tr>{"".join(f"<th scope={chr(34)}col{chr(34)}>{c}</th>" for c in cab)}</tr></thead><tbody>{t}</tbody></table></details></div></figure>')
def _gf_doi(d, q): return f'<a href="https://doi.org/{d}" rel="noopener">{q}</a>'
def _gf_barras(L, mx, un='', d=0, alto=()):  # L: (etiqueta, valor, texto o None)
    return '<ul class="gf-b">' + ''.join(f'<li{" class=" + chr(34) + "alto" + chr(34) if i in alto else ""}><span class="gf-e">{e}</span><span class="gf-v" style="--w:{abs(v) / mx * 100:.1f}%"><i aria-hidden="true"></i><b>{t or _gf_n(v, d) + un}</b></span></li>' for i, (e, v, t) in enumerate(L)) + '</ul>'
GRAF = {}
# 1. Tensión (Edwards 2023): dos medidas, una a la vez
_t = [('Isométrico (pared)', -8.24, -4.00), ('Cardio y fuerza', -6.04, -2.54), ('Fuerza', -4.55, -3.04), ('Cardio', -4.49, -2.53), ('Intervalos (HIIT)', -4.08, -2.50)]
GRAF['tension'] = _gf('tension', 'Cuánto baja la tensión en reposo con cada ejercicio', 'Milímetros de mercurio, de media, frente a no entrenar',
    '<div class="gf-op" role="group" aria-label="Qué cifra"><button type="button" data-m="0" aria-pressed="true">La alta</button><button type="button" data-m="1" aria-pressed="false">La baja</button></div>'
    + '<ul class="gf-b">' + ''.join(f'<li{" class=" + chr(34) + "alto" + chr(34) if i == 0 else ""} data-a="{a}" data-b="{b}"><span class="gf-e">{e}</span><span class="gf-v" style="--w:{abs(a) / 8.24 * 100:.1f}%"><i aria-hidden="true"></i><b>{_gf_n(a, 1)}</b></span></li>' for i, (e, a, b) in enumerate(_t)) + '</ul>',
    '270 ensayos, 15.827 personas. ' + _gf_doi('10.1136/bjsports-2022-106503', 'Edwards y cols., 2023'), ('Ejercicio', 'Alta', 'Baja'), [(e, _gf_n(a, 2), _gf_n(b, 2)) for e, a, b in _t], 'Son medias. Cuanto más alta la tienes, más suele bajar. No sustituye a la medicación.')
# 2. Proteína (Tagawa 2021): 0,39 kg por cada 0,1 g/kg hasta 1,3 y 0,12 después
GRAF['proteina'] = _gf('proteina', 'Cada gramo suma, pero cada vez menos', 'Mueve el punto: masa magra ganada frente a comer 0,8 g por kilo y día, de media en los estudios',
    '<div class="gf-c"><svg viewBox="0 0 320 170" aria-hidden="true"><path class="gf-eje" d="M34 10V138H312"/><g class="gf-ej"><text x="28" y="142">0</text><text x="28" y="104">1 kg</text><text x="28" y="66">2 kg</text><text x="28" y="28">3 kg</text></g><path class="gf-g" d="M34 100H312M34 62H312M34 24H312"/><path class="gf-l" d="M34 138L120.9 63.9L312 13.7"/><path class="gf-g gf-ve" d="M120.9 10V138"/><circle class="gf-pt" cx="173" cy="50.2" r="7"/><g class="gf-ex"><text x="34" y="156">0,8</text><text x="120.9" y="156">1,3</text><text x="208" y="156">1,8</text><text x="300" y="156">2,4 g/kg</text></g></svg></div>'
    '<label class="gf-s"><span>Tu proteína: <output>1,6</output> g por kilo y día</span><input type="range" min="0.8" max="2.4" step="0.1" value="1.6"></label><p class="gf-r" role="status"><b>+2,3 kg</b> de masa magra, de media</p>',
    '105 estudios, 5.402 personas. ' + _gf_doi('10.1093/nutrit/nuaa104', 'Tagawa y cols., 2021'), ('Tramo', 'Por cada 0,1 g/kg más'), [('Hasta 1,3 g/kg', '+0,39 kg'), ('Desde 1,3 g/kg', '+0,12 kg')], 'Es la media de muchos estudios de varios meses, no lo que vas a ganar tú. Con enfermedad del riñón, la cantidad la decide tu consulta.')
# 3. Después de comer (Reynolds 2016)
GRAF['comer'] = _gf('comer', 'Los mismos 30 minutos andando, en otro momento', 'Subida del azúcar después de comer. Pasear 30 minutos seguidos, cuando sea, es el 100 %',
    _gf_barras([('30 minutos seguidos', 100, '100 %'), ('10 minutos tras cada comida', 88, '88 %'), ('Lo mismo, solo en la cena', 78, '78 %')], 100, alto=(1, 2)),
    '41 personas con diabetes tipo 2. ' + _gf_doi('10.1007/s00125-016-4085-2', 'Reynolds y cols., 2016'), ('Cuándo', 'Subida', 'Margen (95 %)'), [('30 minutos seguidos', '100 %', 'referencia'), ('10 minutos tras cada comida', '88 %', '78 a 99 %'), ('Solo en la cena', '78 %', '67 a 91 %')])
# 4. Diez días de cama (Kortebein 2008)
GRAF['cama'] = _gf('cama', 'Lo que quitan diez días en la cama', 'Personas sanas de unos 67 años, antes y después',
    _gf_barras([('Potencia para subir escaleras', -14, '\u221214 %'), ('Fuerza de las piernas', -13.2, '\u221213 %'), ('Capacidad aeróbica', -12, '\u221212 %')], 20, alto=(0, 1, 2)),
    '11 personas. ' + _gf_doi('10.1093/gerona/63.10.1076', 'Kortebein y cols., 2008'), ('Qué', 'Cambio'), [('Potencia para subir escaleras', '\u221214 %'), ('Fuerza de las piernas', '\u221213,2 %'), ('Capacidad aeróbica', '\u221212 %')], 'Son muy pocas personas y estaban sanas. En un ingreso se suma la enfermedad.')
# 5. Agarre (PURE): riesgo por cada 5 kg menos, con su margen
_p = [('Morir por cualquier causa', 1.16, 1.13, 1.20), ('Morir del corazón', 1.17, 1.11, 1.24), ('Ictus', 1.09, 1.05, 1.15), ('Infarto', 1.07, 1.02, 1.11)]
def _gf_px(x): return (x - 1) / .28 * 100
GRAF['agarre'] = _gf('agarre', 'Cada 5 kilos menos de agarre', 'Cuánto más riesgo, de media. La raya es el margen de error',
    '<ul class="gf-i">' + ''.join(f'<li><span class="gf-e">{e}</span><span class="gf-z"><i style="--a:{_gf_px(a):.1f}%;--b:{_gf_px(b):.1f}%"></i><em style="--x:{_gf_px(m):.1f}%"></em></span><b>+{round((m - 1) * 100)} %</b></li>' for e, m, a, b in _p) + '</ul>',
    '139.691 personas de 17 países. ' + _gf_doi('10.1016/S0140-6736(14)62000-6', 'Leong y cols. (PURE), 2015'), ('Qué', 'Más riesgo', 'Margen (95 %)'), [(e, f'+{round((m - 1) * 100)} %', f'+{round((a - 1) * 100)} a +{round((b - 1) * 100)} %') for e, m, a, b in _p], 'Es una asociación: la mano avisa, no es la causa.')
# 6. Pulso máximo (Tanaka 2001): la fórmula vieja y la nueva con tu edad
GRAF['pulso'] = _gf('pulso', 'La fórmula de siempre y la que tiene datos detrás', 'Mueve tu edad y mira cuánto se separan',
    '<div class="gf-c"><svg viewBox="0 0 320 170" aria-hidden="true"><path class="gf-eje" d="M34 10V138H312"/><path class="gf-g" d="M34 104.9H312M34 62.8H312M34 20.6H312"/><g class="gf-ej"><text x="28" y="108.9">150</text><text x="28" y="66.8">175</text><text x="28" y="24.6">200</text></g>'
    '<path class="gf-l gf-vi" d="M34 20.6L312 138.5"/><path class="gf-l" d="M34 30.8L312 113.3"/><text class="gf-m" x="308" y="84" text-anchor="end">208 \u2212 0,7 \u00d7 edad</text><text class="gf-m gf-vi" x="236" y="128" text-anchor="end">220 \u2212 edad</text><circle class="gf-pt gf-vi" cx="153" cy="71.2" r="6"/><circle class="gf-pt" cx="153" cy="66.1" r="7"/><g class="gf-ex"><text x="34" y="156">20 a\u00f1os</text><text x="173" y="156">55</text><text x="300" y="156">90</text></g></svg></div>'
    '<label class="gf-s"><span>Tu edad: <output>50</output> a\u00f1os</span><input type="range" min="20" max="90" step="1" value="50"></label><p class="gf-r" role="status"><b>173</b> con la de 2001, <b class="gf-vi">170</b> con la vieja</p>',
    'Más de 18.000 personas sanas. ' + _gf_doi('10.1016/S0735-1097(00)01054-8', 'Tanaka y cols., 2001'), ('Edad', '220 \u2212 edad', '208 \u2212 0,7 \u00d7 edad'), [(e, 220 - e, round(208 - .7 * e)) for e in (30, 40, 50, 60, 70, 80)], 'Las dos son medias: en ti puede fallar unos diez latidos arriba o abajo. Con betabloqueantes no sirve ninguna.')
# 7. Forma física (Mandsager 2018): el motor al lado de los factores de riesgo clásicos
_f = [('Forma física por debajo de la media', 1.41, 1.34, 1.49), ('Fumar', 1.41, 1.36, 1.46), ('Tener diabetes', 1.40, 1.34, 1.46), ('Enfermedad coronaria', 1.29, 1.24, 1.35)]
GRAF['forma'] = _gf('forma', 'Estar en mala forma pesa tanto como fumar', 'Cuánto más riesgo de morir durante el seguimiento',
    _gf_barras([(e, (m - 1) * 100, f'+{round((m - 1) * 100)} %') for e, m, _, _ in _f], 50, alto=(0,)),
    '122.007 personas en prueba de esfuerzo. ' + _gf_doi('10.1001/jamanetworkopen.2018.3605', 'Mandsager y cols., 2018'), ('Qué', 'Más riesgo', 'Margen (95 %)'), [(e, f'+{round((m - 1) * 100)} %', f'+{round((a - 1) * 100)} a +{round((b - 1) * 100)} %') for e, m, a, b in _f], 'Es una asociación, y en gente a la que su médico había pedido la prueba.')
# 8. Miostatina (EMBRAZE 2026): de lo perdido, cuánto era músculo
GRAF['miostatina'] = _gf('miostatina', 'De cada 10 kilos perdidos, cuántos eran masa magra', 'Tirzepatida con placebo o con el fármaco, 24 semanas',
    '<ul class="gf-10">' + ''.join(f'<li><span class="gf-e">{e}</span><span class="gf-ks" aria-hidden="true">{"".join(f"<i class={chr(34)}{c}{chr(34)}></i>" for c in cs)}</span><b>{t}</b></li>' for e, cs, t in (('Con placebo', ['gf-si'] * 3 + [''] * 7, '3 kilos'), ('Con apitegromab', ['gf-si', 'gf-me'] + [''] * 8, '1,5 kilos'))) + '</ul>',
    '102 personas. ' + _gf_doi('10.1038/s41591-026-04440-4', 'Ensayo EMBRAZE, 2026'), ('Grupo', 'De lo perdido, masa magra'), [('Con placebo', '30 %'), ('Con apitegromab', '15 %')], 'En total fueron 1,9 kilos de diferencia. En fuerza, ninguna.')
# 9. Alcohol (George 2026): personas por cada mil
_a = [('7 a la semana', 1, '1 de cada 1.000'), ('Más de 8,5', 10, '1 de cada 100'), ('14 (hombres)', 40, '1 de cada 25')]
GRAF['alcohol'] = _gf('alcohol', 'De cada 1.000 personas que beben eso toda la vida', 'Cuántas morirían por el alcohol, según el modelo. Elige las bebidas a la semana',
    '<div class="gf-op" role="group" aria-label="Bebidas a la semana">' + ''.join(f'<button type="button" data-n="{n}" aria-pressed="{str(i == 1).lower()}">{e}</button>' for i, (e, n, _) in enumerate(_a)) + '</div>'
    '<div class="gf-mil" aria-hidden="true"><i style="--n:10"></i></div><p class="gf-r" role="status"><b>10 de 1.000</b></p>',
    'Estimación para Estados Unidos. ' + _gf_doi('10.15288/jsad.25-00435', 'George y cols., 2026'), ('Bebidas a la semana', 'Riesgo a lo largo de la vida'), [(e, t) for e, _, t in _a], 'Una bebida son 14 gramos de alcohol: más o menos un tercio de cerveza. Es un modelo con mucho margen de error, no una predicción para ti.')
# 10. Pasos (Paluch 2022): los cuatro grupos
_s = [(3553, 1.0, 'referencia'), (5801, .60, '0,51 a 0,71'), (7842, .55, '0,49 a 0,62'), (10901, .47, '0,39 a 0,57')]
def _gf_sx(p): return 34 + (p - 3000) / 9000 * 278
def _gf_sy(r): return 138 - r * 118
GRAF['pasos'] = _gf('pasos', 'El salto grande está al principio', 'Riesgo de morir durante el seguimiento, según los pasos al día. Toca un punto',
    '<div class="gf-c"><svg viewBox="0 0 320 170" role="group" aria-label="Cuatro grupos según sus pasos"><path class="gf-eje" d="M34 10V138H312"/><path class="gf-g" d="M34 79H312M34 20H312"/><g class="gf-ej" aria-hidden="true"><text x="28" y="83">50 %</text><text x="28" y="24">100 %</text></g>'
    f'<path class="gf-l" d="M{" L".join(f"{_gf_sx(p):.1f} {_gf_sy(r):.1f}" for p, r, _ in _s)}"/>' + ''.join(f'<g class="gf-q" role="button" tabindex="0" data-p="{p}" data-r="{round(r * 100)}" aria-pressed="{str(i == 1).lower()}" aria-label="{p:,} pasos: riesgo del {round(r * 100)} por ciento"><circle class="gf-hit" cx="{_gf_sx(p):.1f}" cy="{_gf_sy(r):.1f}" r="20"/><circle class="gf-pt" cx="{_gf_sx(p):.1f}" cy="{_gf_sy(r):.1f}" r="7"/></g>'.replace(f'{p:,} pasos', f'{p:,}'.replace(',', '.') + ' pasos') for i, (p, r, _) in enumerate(_s))
    + '<g class="gf-ex" aria-hidden="true"><text x="65" y="156">4.000</text><text x="157.6" y="156">7.000</text><text x="250" y="156">10.000 pasos</text></g></svg></div><p class="gf-r" role="status"><b>5.801 pasos</b>: un 40 % menos de riesgo que con 3.553</p>',
    '15 estudios, 47.471 adultos. ' + _gf_doi('10.1016/S2468-2667(21)00302-9', 'Paluch y cols., 2022'), ('Pasos al día', 'Riesgo', 'Margen (95 %)'), [(f'{p:,}'.replace(',', '.'), f'{round(r * 100)} %', m) for p, r, m in _s], 'Es una asociación: quien está enfermo también anda menos.')
# 11. Series por semana (Pelland 2026; 23/12/2026, punto 87 de las 150): tablas 3 y 4 del articulo, del PDF que mando Pelayo (no esta en abierto y no se sube).
# Cada escalon es la mejora mas pequena que se puede medir: 2,05 % de tamano muscular y 3,96 % de fuerza. La tabla da las series que hacen falta para
# el primero y cuantas mas para cada uno de los siguientes. En fuerza, desde 5 series, mas series no dan otro escalon de forma consistente.
# Dos escaleras con la misma regla de abajo y no una encima de otra: un escalon de musculo y uno de fuerza no miden lo mismo.
# (series que pide cada escalon, series en las que se llega a el segun la tabla, que mide)
_es = {'Músculo': ([4, 6, 8.5, 10.75, 12.5], [4, 10, 18, 29, 42], 'cada escalón ronda el 2 %'), 'Fuerza': ([1, .75, 2.25], [1, 2, 4], 'cada escalón ronda el 4 %')}
def _gf_ex(s): return 12 + s / 45 * 296
def _gf_escalera(tit, y0, alto):  # y0: suelo del dibujo; alto: lo que sube cada escalon
    pasos, en, sub = _es[tit]; x, y, d, pie, suma = _gf_ex(0), y0, f'M{_gf_ex(0):.1f} {y0}', '', 0
    for i, n in enumerate(pasos):
        suma += n; x2 = _gf_ex(suma); d += f'H{x2:.1f}V{y - alto:.1f}'; y -= alto
        pie += f'<text class="gf-m" x="{x2 + (-3 if en[i] == 1 else 0 if len(pasos) == 3 else 4):.1f}" y="{y + 3 if en[i] == 1 else y - 5:.1f}"{" style=" + chr(34) + "text-anchor:end" + chr(34) if en[i] == 1 else ""}>{en[i]}{" series" if en[i] == 4 and len(pasos) == 3 else ""}</text>'
        if i and len(pasos) > 3: pie += f'<text class="gf-mas" x="{(x + x2) / 2:.1f}" y="{y + alto + 12:.1f}">{_gf_n(n, 0 if n == int(n) else 2 if n == 10.75 else 1)} más</text>'
        x = x2
    fin = _gf_ex(45)
    return (f'<text class="gf-tt" x="12" y="{y0 - alto * 5 - 2:.1f}">{tit}</text><text x="12" y="{y0 - alto * 5 + 11:.1f}">{sub}</text>' if len(pasos) > 3 else f'<text class="gf-tt" x="{fin}" y="{y0 - alto * 3 - 18:.1f}" text-anchor="end">{tit}</text><text x="{fin}" y="{y0 - alto * 3 - 5:.1f}" text-anchor="end">{sub}</text>') \
        + f'<path class="gf-ar" d="{d}H{fin}V{y0}Z"/><path class="gf-l" d="{d}"/><path class="gf-l gf-du" d="M{x:.1f} {y:.1f}H{fin}"/>{pie}'
GRAF['series'] = _gf('series', 'Cada serie suma, pero cada vez menos', 'Cada escalón es una mejora que ya se puede medir. Cuanto más largo, más series pide el siguiente',
    '<div class="gf-c gf-escs"><svg viewBox="0 0 320 268" aria-hidden="true">' + ''.join(f'<path class="gf-g" d="M{_gf_ex(n):.1f} 10V238"/>' for n in (10, 20, 30, 40)) + _gf_escalera('Músculo', 140, 23) + '<path class="gf-eje" d="M12 140H308"/>'
    + _gf_escalera('Fuerza', 238, 17) + '<path class="gf-eje" d="M12 238H308"/><text class="gf-mas" x="190" y="215">desde 5, más series no suman de forma clara</text>'
    + '<g class="gf-ex">' + ''.join(f'<text x="{_gf_ex(n):.1f}" y="253">{n}</text>' for n in (10, 20, 30, 40)) + '<text x="160" y="266">series a la semana</text></g></svg></div>',
    '67 estudios, 2.058 personas. ' + _gf_doi('10.1007/s40279-025-02344-w', 'Pelland y cols., 2026'), ('Mejora', 'Músculo', 'Fuerza'),
    [('Primera', '4 series', '1 serie'), ('Segunda', '6 más', '0,75 más'), ('Tercera', '8,5 más', '2,25 más'), ('Cuarta', '10,75 más', 'sin mejora clara'), ('Quinta', '12,5 más', 'sin mejora clara')],
    'Las series que trabajan un músculo de paso, como el bíceps en un remo, cuentan la mitad. Son medias de gente de unos 25 años en unas diez semanas, y por encima de 25 series hay pocos estudios. En fuerza, parte de la primera mejora puede ser aprender el gesto.')
GRAF_JS = r"""<script>(function(){var c=function(x,d){return x.toFixed(d).replace('.',',').replace('-','\u2212')};[].forEach.call(document.querySelectorAll('.gf'),function(f){var g=f.dataset.g,q=function(s){return f.querySelector(s)},qa=function(s){return [].slice.call(f.querySelectorAll(s))};
function pulsa(bs,b){bs.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))})}
if(g==='tension'){var B=qa('.gf-op button');B.forEach(function(b){b.addEventListener('click',function(){pulsa(B,b);var k=b.dataset.m==='1'?'b':'a';qa('.gf-b li').forEach(function(l){var v=+l.dataset[k];l.querySelector('.gf-v').style.setProperty('--w',Math.abs(v)/8.24*100+'%');l.querySelector('b').textContent=c(v,1)})})})}
if(g==='alcohol'){var A=qa('.gf-op button');A.forEach(function(b){b.addEventListener('click',function(){pulsa(A,b);q('.gf-mil i').style.setProperty('--n',b.dataset.n);q('.gf-r b').textContent=b.dataset.n+' de 1.000'})})}
if(g==='proteina'){var s=q('input');s.addEventListener('input',function(){var p=+s.value,k=p<=1.3?(p-.8)*3.9:1.95+(p-1.3)*1.2;q('output').textContent=c(p,1);q('.gf-pt').setAttribute('cx',34+(p-.8)/1.6*278);q('.gf-pt').setAttribute('cy',138-k*38);q('.gf-r b').textContent='+'+c(k,1)+' kg'})}
if(g==='pulso'){var e=q('input');e.addEventListener('input',function(){var a=+e.value,n=208-.7*a,v=220-a,x=34+(a-20)/70*278,y=function(h){return 138.5-(h-130)*1.6843};q('output').textContent=a;var P=qa('.gf-pt');P[0].setAttribute('cx',x);P[0].setAttribute('cy',y(v));P[1].setAttribute('cx',x);P[1].setAttribute('cy',y(n));var b=qa('.gf-r b');b[0].textContent=Math.round(n);b[1].textContent=v})}
if(g==='pasos'){var Q=qa('.gf-q');Q.forEach(function(b){function va(){pulsa(Q,b);var r=+b.dataset.r;q('.gf-r').innerHTML='<b>'+(+b.dataset.p).toLocaleString('es-ES',{useGrouping:'always'})+' pasos</b>'+(r===100?': el grupo con el que se compara':': un '+(100-r)+' % menos de riesgo que con 3.553')}b.addEventListener('click',va);b.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();va()}})})}
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&!document.documentElement.classList.contains('quieto')){f.classList.add('gf-esp');var io=new IntersectionObserver(function(z){if(z[0].isIntersecting){f.classList.remove('gf-esp');io.disconnect()}},{threshold:.25});io.observe(f)}
})})();</script>"""
