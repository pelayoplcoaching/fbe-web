#!/usr/bin/env python3
"""Las diez diapositivas del carrusel «Por qué te sale barriga a partir de los 40» (vídeo del 17/1/2027) (.dc.html del lienzo de Design) y vista previa local.
python3 genera.py          -> escribe las diez de project/*.dc.html, con el objeto de arcilla de cada una (si aún no hay imagen, una cifra grande en su hueco)
python3 genera.py ver      -> además, png/NN.png de las diez con las letras reales y aviso de lo que se sale."""
import asyncio, base64, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = AQUI + '/project/'
LOBO_B = '/_blob/73772083d01634c83da5ff709b740794'; LOBO_M = '/_blob/d1b4c4df92c3a6c79f8d8d92656eef32'
V = '#6B21A8'; V2 = '#3F1070'; LILA = '#E9DDFB'; TINTA = '#131118'
CHECK = lambda px, col: f'<svg aria-hidden="true" width="{px}" height="{px}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5l5 5 10-11"/></svg>'
FLECHA = lambda col: f'<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

def doc(titulo, raiz):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{titulo}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
{raiz}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

# IMG: diapositiva -> /_blob/<id> del objeto recortado (teselas.py + upload_asset). Sin imagen, en su hueco va la cifra de CIFRA.
IMG = {}
if os.path.exists(AQUI + '/blobs.json'): IMG = json.load(open(AQUI + '/blobs.json'))
FONDO = {}
if os.path.exists(AQUI + '/teselas/datos.json'): FONDO = {k: v['fondo'] for k, v in json.load(open(AQUI + '/teselas/datos.json')).items()}
CIFRA = {'01': '40', '02': '6.421', '03': '1,5 kg', '04': '2', '05': '102 · 88', '06': '½', '07': '6 semanas', '08': '150 min', '09': '6 %', '10': 'PDF'}
RAIZ = lambda fondo, color: f'width: 1080px; height: 1350px; box-sizing: border-box; padding: 64px 64px 54px; display: flex; flex-direction: column; background: {fondo}; color: {color}; font-family: Archivo, Arial, sans-serif; white-space: nowrap; position: relative; overflow: hidden'
ANILLO = '<div aria-hidden="true" style="position: absolute; right: -230px; top: -230px; width: 720px; height: 720px; border-radius: 50%; border: 90px solid rgba(255,255,255,0.06)"></div>'

def cabecera(n, oscuro=False):
    a, b, c = (LOBO_B, '#FFFFFF', f'color: {LILA}; background: rgba(255,255,255,0.12)') if oscuro else (LOBO_M, V2, f'color: {V2}; background: rgba(107,33,168,0.12)')
    return f"""<div style="display: flex; align-items: center; justify-content: space-between; position: relative">
<div style="display: flex; align-items: center; gap: 16px; font-size: 26px; font-weight: 700; color: {b}"><img src="{a}" alt="" style="width: 40px; height: 46px">Fuerza Basada en Evidencia</div>
<div style="font-size: 24px; font-weight: 700; {c}; border-radius: 999px; padding: 8px 22px">{n} / 10</div>
</div>"""

def objeto(k, arriba=10, abajo=-16, encaje='center bottom', oscuro=False):
    """El objeto de arcilla ocupa todo el hueco que dejan los textos, a sangre por los lados. Sin imagen todavía, la cifra de la diapositiva."""
    if k in IMG: return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; margin: {arriba}px -64px {abajo}px; position: relative"><img src="{IMG[k]}" alt="" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: contain; object-position: {encaje}"></div>'
    t = CIFRA[k]; px = 300 if len(t) <= 3 else 230 if len(t) <= 6 else 168
    return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; display: flex; align-items: center; justify-content: center; font-size: {px}px; line-height: 1; font-weight: 900; letter-spacing: -0.04em; color: {"rgba(255,255,255,0.14)" if oscuro else "rgba(107,33,168,0.16)"}">{t}</div>'

def clara(n, etiqueta, h1, cuerpo, rotulo, regla, estudio, cita, icono='check', nota=''):
    k = f'{n:02d}'
    ic = f'<div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; display: flex; align-items: center; justify-content: center">{CHECK(42, "#FFFFFF")}</div>' if icono == 'check' else f'<div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 900">{icono}</div>'
    izq = f'<span style="font-size: 22px; font-weight: 700; color: #5B4B6E">{cita}</span>'
    nt = f'<div style="margin-top: 12px; font-size: 24px; line-height: 1.3; font-weight: 700; color: {V2}">{nota}</div>' if nota else ''
    return f"""<div style="{RAIZ(FONDO.get(k, LILA), TINTA)}">
{cabecera(n)}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: #FFFFFF; background: {V}; border-radius: 999px; padding: 10px 24px; position: relative">{etiqueta}</div>
<h1 style="margin: 26px 0 0; font-size: 96px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">{h1}</h1>
<p style="margin: 26px 0 0; font-size: 36px; line-height: 1.3; font-weight: 500; color: #2B2540; position: relative">{cuerpo}</p>
{objeto(k)}
<div style="background: #FFFFFF; border-radius: 36px; padding: 28px 34px 26px; display: flex; flex-direction: column; box-shadow: 0 24px 50px -30px rgba(63,16,112,0.55); position: relative">
<div style="display: flex; align-items: center; gap: 24px">{ic}
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {V}">{rotulo}</div><div style="font-size: 42px; line-height: 1.1; font-weight: 800; letter-spacing: -0.015em">{regla}</div></div>
</div>
<p style="margin: 16px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">{estudio}</p>{nt}
</div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-top: 18px; font-size: 26px; font-weight: 700; color: {V2}; position: relative">{izq}<span style="display: flex; align-items: center; gap: 12px">Desliza{FLECHA(V2)}</span></div>
</div>"""

S = {}
S['Main'] = ('Portada: barriga a partir de los 40', f"""<div style="{RAIZ(FONDO.get('01', V), '#FFFFFF')}">
{ANILLO}
{cabecera(1, True)}
<div style="margin-top: 56px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">POR QUÉ SALE Y CÓMO BAJARLA</div>
<h1 style="margin: 30px 0 0; font-size: 116px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">Barriga a partir<br>de los 40.</h1>
<div style="margin-top: 26px; align-self: flex-start; font-size: 76px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; color: {V2}; background: {LILA}; border-radius: 28px; padding: 14px 30px 20px; box-shadow: 10px 12px 0 {V2}; position: relative">No es el metabolismo.</div>
<p style="margin: 44px 0 0; font-size: 38px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">Tres cosas la bajan.<br>Los abdominales no están en la lista.</p>
{objeto('01', 0, -8, oscuro=True)}
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span>La cinta · El aeróbico · La fuerza · La comida</span><span style="display: flex; align-items: center; gap: 12px">Desliza{FLECHA(LILA)}</span></div>
</div>""")
S['02-metabolismo'] = ('Por qué sale: el metabolismo no se te ha parado', clara(2, 'POR QUÉ SALE', 'El metabolismo<br>no se te ha parado', 'Midieron cuánta energía gastaban en su vida normal<br>6.421 personas de 29 países, de 8 días a 95 años.', 'ENTRE LOS 20 Y LOS 60 AÑOS', 'El gasto se mantiene<br>estable.', 'A igualdad de peso y de masa magra, que es sobre todo músculo.<br>Empieza a bajar pasados los sesenta.', 'Pontzer y cols. · Science · 2021', icono='='))
S['03-cajon'] = ('De dónde sale: los kilos llegan despacio', clara(3, 'DE DÓNDE SALE', 'Los kilos<br>llegan despacio', 'Es como el cajón de los trastos de la cocina.<br>Nadie lo llena en un día, y un día deja de cerrar.', 'DE MEDIA, EN ADULTOS SIN OBESIDAD', 'Kilo y medio más<br>cada cuatro años.', 'En más de 120.000 adultos estadounidenses. Se asociaba con cambios<br>pequeños en la comida, el movimiento, el sueño y las horas de tele.', 'Mozaffarian y cols. · N Engl J Med · 2011', icono='+'))
S['04-grasas'] = ('Cuál preocupa: hay dos grasas distintas', clara(4, 'CUÁL PREOCUPA', 'Hay dos grasas<br>distintas', 'La subcutánea, debajo de la piel, la puedes pellizcar.<br>La visceral es la de dentro, y esa no se pellizca.', 'CON LA EDAD', 'La grasa va más al abdomen,<br>y sobre todo a la visceral.', 'Puede pasar aunque tu peso siga igual. En 3.001 personas de unos<br>50 años, las dos se asociaban con peor tensión, azúcar<br>y triglicéridos, pero la visceral con más fuerza.', 'Kuk y cols. 2009 · Fox y cols. 2007', icono='2'))
S['05-cinta'] = ('Cómo se mide: la cinta, a media altura', clara(5, 'CÓMO SE MIDE', 'La cinta,<br>a media altura', 'De pie, entre la última costilla y el hueso de la cadera.<br>Recta, sin apretar y sin meter barriga.', 'LOS CORTES DE LAS GUÍAS', '102 cm en hombres<br>y 88 cm en mujeres.', 'Esos cortes salen de población blanca,<br>y sirven de aviso, no de diagnóstico.', 'Ross y cols. · Nat Rev Endocrinol · 2020', nota='Y siempre en el mismo sitio.'))
S['06-mitad'] = ('Una regla más fácil: la mitad de tu altura', clara(6, 'UNA REGLA MÁS FÁCIL', 'La mitad<br>de tu altura', 'Que tu cintura mida menos<br>de la mitad de tu altura.', 'POR CADA 10 CM MÁS DE CINTURA', 'Un 11 % más de riesgo<br>de muerte.', 'Se asociaban en 72 estudios, con dos millones y medio<br>de personas. Y eso pesaras lo que pesaras.', 'Browning y cols. 2010 · Jayedi y cols. · BMJ · 2020', icono='!', nota='Si pasas de los cortes, pide que te miren la tensión,<br>el azúcar en ayunas, los triglicéridos y el colesterol HDL.'))
S['07-abdominales'] = ('¿Y los abdominales? No están en la lista', clara(7, '¿Y LOS ABDOMINALES?', 'No están<br>en la lista', '24 adultos sedentarios hicieron siete ejercicios<br>de abdominales, cinco días por semana, seis semanas.', 'RESULTADO', 'La grasa del abdomen<br>y la cintura no cambiaron.', 'Tenían unos abdominales más resistentes debajo de la misma grasa.<br>Mi criterio: te dan un abdomen más fuerte, pero yo no contaría<br>con ellos para bajar la cintura.', 'Vispute y cols. · J Strength Cond Res · 2011', icono='='))
S['08-baja'] = ('Qué la baja: aeróbico, fuerza y comer algo menos', clara(8, 'QUÉ LA BAJA', 'Aeróbico, fuerza<br>y comer algo menos', 'Andar rápido, bici o correr: por cada media hora más<br>a la semana, medio centímetro menos de cintura.', 'CON 150 MINUTOS A LA SEMANA', 'La bajada ya era relevante<br>para la salud.', '116 ensayos, casi 7.000 adultos con sobrepeso u obesidad. La fuerza<br>redujo la grasa corporal, y también la visceral, en adultos sanos.', 'Jayedi y cols. 2024 · Wewege y cols. 2022', nota='Y la comida: calcular a ojo lo que comemos se nos da mal.'))
S['09-bascula'] = ('Un dato que engaña: la báscula puede no moverse', clara(9, 'UN DATO QUE ENGAÑA', 'La báscula puede<br>no moverse', 'Y la grasa de dentro estar bajando. Para la barriga,<br>la cinta métrica te dice más que la báscula.', 'EL EJERCICIO, INCLUSO SIN PERDER PESO', 'Bajó la grasa visceral<br>un 6 %.', 'En 117 estudios con pruebas de imagen, en personas con sobrepeso<br>u obesidad. La dieta movió más la báscula.', 'Verheggen y cols. · Obes Rev · 2016', icono='!', nota='Una barriga que crece en pocas semanas, que duele o que viene<br>con pérdida de peso es otra cosa, y se consulta.'))
S['10-guia'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', f"""<div style="{RAIZ(FONDO.get('10', V), '#FFFFFF')}">
{ANILLO}
{cabecera(10, True)}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">NUEVO VÍDEO · YOUTUBE</div>
<h1 style="margin: 26px 0 0; font-size: 88px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">El domingo<br>a las 17:00,<br>el vídeo completo</h1>
<p style="margin: 26px 0 0; font-size: 34px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">«Por qué te sale barriga a partir<br>de los 40 y cómo bajarla».<br>Domingo 17 de enero, en YouTube.</p>
{objeto('10', 6, -10, oscuro=True)}
<div style="background: #FFFFFF; color: {TINTA}; border-radius: 36px; padding: 30px 34px 28px; display: flex; flex-direction: column; box-shadow: 10px 12px 0 {V2}; position: relative">
<div style="display: flex; align-items: center; gap: 24px"><div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; display: flex; align-items: center; justify-content: center"><svg width="40" height="40" viewBox="0 0 24 24" fill="#FFFFFF"><path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.4-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z"/></svg></div>
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {V}">PARA VERLO</div><div style="font-size: 50px; line-height: 1.08; font-weight: 800; letter-spacing: -0.015em">El enlace está en mi perfil.</div></div>
</div>
<p style="margin: 16px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">La guía gratuita está en la descripción del vídeo.</p>
</div>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 30px; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span>#FuerzaBasadaEnEvidencia</span><span>YouTube · @FuerzaBasadaEnEvidencia</span></div>
</div>""")

def escribe():
    for k, (t, raiz) in S.items(): open(P + k + '.dc.html', 'w', encoding='utf-8').write(doc(t, raiz))
    print('escritas', len(S))

async def ver():
    from playwright.async_api import async_playwright
    f = base64.b64encode(open('/home/claude/fbe-web/img/archivo.woff2', 'rb').read()).decode(); os.makedirs(AQUI + '/png', exist_ok=True)
    nombres = list(S)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, k in enumerate(nombres, 1):
            h = open(P + k + '.dc.html', encoding='utf-8').read(); raiz = re.search(r'</helmet>\n(.*)\n</x-dc>', h, re.S).group(1)
            raiz = raiz.replace(LOBO_B, 'file://' + AQUI + '/assets/lobo-blanco.svg').replace(LOBO_M, 'file://' + AQUI + '/assets/lobo-morado.svg')
            for kk, u in IMG.items(): raiz = raiz.replace(u, 'file://' + AQUI + f'/teselas/car-{kk}.webp')
            tmp = f'{AQUI}/png/{i:02d}.html'; open(tmp, 'w', encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:Archivo;src:url(data:font/woff2;base64,{f}) format("woff2");font-weight:100 900}}body{{margin:0}}</style>{raiz}')
            await pg.goto('file://' + tmp); await pg.evaluate('document.fonts.ready')
            av = await pg.evaluate('''() => { const R = document.body.firstElementChild, r = R.getBoundingClientRect(), o = []; for (const e of R.querySelectorAll('h1,p,div,span')) { if (!e.textContent.trim() || e.getAttribute('aria-hidden')) continue; const b = e.getBoundingClientRect(); if (!b.width) continue; if (b.right > r.right - 60 + .5 && e.children.length < 3 && getComputedStyle(e).position !== 'absolute') o.push('ancho ' + Math.round(b.right) + ': ' + e.textContent.trim().slice(0, 40)); if (b.bottom > r.bottom - 50) o.push('alto ' + Math.round(b.bottom) + ': ' + e.textContent.trim().slice(0, 40)); }
              const c = R.querySelector('[style*="border-radius: 36px"]'); if (c) { const cb = c.getBoundingClientRect(); for (const e of c.querySelectorAll('p,div')) { const b = e.getBoundingClientRect(); if (b.right > cb.right - 30) o.push('tarjeta ' + Math.round(b.right - cb.right + 34) + ': ' + e.textContent.trim().slice(0, 40)); } }
              const im = R.querySelector('img[style*="object-fit"]'); if (im) { const b = im.getBoundingClientRect(); o.push('objeto ' + Math.round(b.width) + 'x' + Math.round(b.height)); } return [...new Set(o)]; }''')
            print(f'{i:02d} {k}:', ' | '.join(av))
            await pg.screenshot(path=f'{AQUI}/png/{i:02d}.png'); os.remove(tmp)
        await b.close()

if __name__ == '__main__':
    escribe()
    if len(sys.argv) > 1: asyncio.run(ver())
