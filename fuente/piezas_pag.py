# ===== piezas.html (22/12/2026, punto 10 de las 150 mejoras de diseno) =====
# Hoja interna con todas las piezas de la web juntas, para ver de un vistazo si algo desentona.
# NO se enlaza desde ninguna pagina, lleva noindex siempre y queda fuera del sitemap, del buscador y de llms.txt.
# Usa las piezas de verdad (las mismas clases y funciones que el resto de la web): si una pieza cambia, aqui cambia sola.
# Los textos son de muestra y no dicen nada de salud; la grafica y los pasos son los que ya estan publicados.
_PZ_COL = ['noche', 'noche-2', 'noche-3', 'marca', 'marca-clara', 'lavanda', 'oro', 'oro-s', 'fondo', 'sup', 'lila', 'linea', 'tinta', 'tinta-2', 'verde', 'ambar', 'rojo']
_PZ_R = [('var(--r-1)', '--r-1', '.2 rem'), ('var(--r-2)', '--r-2', '.4 rem'), ('var(--r-3)', '--r-3', '.7 rem'), ('var(--r-4)', '--r-4', '1 rem'),
         ('var(--r-5)', '--r-5', '1,4 rem'), ('var(--r-6)', '--r-6', '2 rem'), ('99px', 'píldora', '99 px'), ('50%', 'círculo', '50 %')]
def _pz_sec(tit, sub, cuerpo, hoja=False):
    return (f'<section{" class=\"hoja\"" if hoja else ""}><div class="in"><div class="entrada sube"><h2>{tit}</h2>' + (f'<p>{sub}</p>' if sub else '') + f'</div>{cuerpo}</div></section>')
def _pz_res(z, et, chip, li, k):
    return (f'<div class="tool-res {z}"><p class="tool-et">{et}</p><div class="res-grande"><b>00</b><span>unidad</span></div><p class="res-chip">{chip}</p>'
            f'<p class="res-veredicto">Titular del resultado</p><ul class="res-lista"><li class="{k}">{li}</li><li>Punto sin color</li></ul></div>')
_PZ = (
    _pz_sec('Colores', 'Las fichas de color. Cambian solas con el tema claro u oscuro.',
        '<ul class="pz-cols sube">' + ''.join(f'<li><i style="--c:var(--{c})"></i>--{c}</li>' for c in _PZ_COL) + '</ul>')
    + _pz_sec('Esquinas', 'Los seis redondeos, la píldora y el círculo. No hay más.',
        '<ul class="pz-radios sube">' + ''.join(f'<li style="border-radius:{v}"><b>{n}</b>{t}</li>' for v, n, t in _PZ_R) + '</ul>', True)
    + _pz_sec('Letra', '',
        '<div class="pz-letra sube"><h2>Titular de sección</h2><h3>Titular pequeño</h3><p>Párrafo de texto corrido, con <b>negrita</b>, con un <a href="glosario.html">enlace de la web</a>, '
        'con un <a href="https://www.youtube.com/@FuerzaBasadaEnEvidencia" rel="noopener">enlace que sale de la web</a> y con un <a href="condiciones.pdf">enlace a un PDF</a>.</p>'
        '<p><small>Texto pequeño, para notas y pies.</small></p><p class="pz-mono">Etiqueta en letra de máquina</p></div>')
    + _pz_sec('Botones', '',
        f'<div class="pz-fila sube"><a class="btn" href="pedir-plaza.html">Botón principal</a><a class="btn peq" href="programas.html">Botón pequeño</a>{copiar_b("pz-copiar", "Copiar resultado", False)}</div>'
        '<div class="pz-fila pz-noche sube"><a class="btn claro" href="pedir-plaza.html">Botón claro</a><a class="enl" href="programas.html">Enlace sobre fondo oscuro</a></div>', True)
    + _pz_sec('Herramienta', 'El formulario, el panel antes de rellenar y los tres estados: círculo, rombo y cuadrado.',
        '<div class="tool sube"><form class="tool-form" onsubmit="return false" novalidate>'
        f'<div class="tool-fila">{campo_num("pz-a", "Campo de número", 70, 0, 200, 1, ud="kg")}{campo_num("pz-b", "Otro campo", 170, 0, 250, 1, "Ayuda breve bajo el campo.", ud="cm")}</div>'
        + seg('pz-dos', 'Dos opciones', [('a', 'Una'), ('b', 'Otra')], 'a') + seg('pz-tres', 'Tres opciones', [('a', 'Poco'), ('b', 'Medio'), ('c', 'Mucho')], 'b')
        + '<p class="tool-nota">Nota de la herramienta: para quién sirve y para quién no.</p><p class="tool-aviso">Aviso de seguridad: lo que conviene consultar antes.</p></form>'
        '<div class="tool-res"><p class="tool-et">Panel sin datos</p><div class="res-grande"><b>–</b></div><p class="res-texto">Así se ve antes de rellenar nada.</p></div></div>'
        '<div class="pz-res sube">' + _pz_res('z-alto', 'Estado bueno', 'Círculo', 'Punto a favor', 'ok') + _pz_res('z-medio', 'Estado de atención', 'Rombo', 'Punto a vigilar', 'at')
        + _pz_res('z-bajo', 'Estado bajo o alto', 'Cuadrado', 'Punto en contra', 'mal') + '</div>')
    + _pz_sec('Tabla', '',
        '<div class="tabla-t-caja sube"><table class="tabla-t"><thead><tr><th scope="col">Columna</th><th scope="col">Dato<small>detalle</small></th><th scope="col">Dato<small>detalle</small></th></tr></thead>'
        '<tbody>' + ''.join(f'<tr><td>Fila {i}</td><td>00</td><td>00</td></tr>' for i in (1, 2, 3)) + '</tbody></table></div>', True)
    + _pz_sec('Tarjetas', 'La de pasos con su foto, el enlace grande y la fila de medios.',
        f'<div class="caja-s sube"><p class="gr-yo">{ilus("foto-pelayo", "gr-foto")}<span><b>Pelayo Fernández Cidón</b>Médico internista</span></p>{PASITOS_G.format(x="")}</div>'
        '<div class="pz-aire sube"><a class="mas-app-a" href="la-app-por-dentro.html"><span><b>La app, por dentro</b><small>Tarjeta de enlace grande</small></span></a></div>'
        + (f'<div class="pz-aire sube">{EN_MEDIOS}</div>' if EN_MEDIOS else ''))
    + _pz_sec('Gráfica', 'Una de las publicadas, con su tabla y su fuente.', GRAF['pasos'], True)
    + _pz_sec('Fotos y rúbrica', 'Las dos escenas de manos generadas llevan siempre su etiqueta.',
        '<div class="pf-tres">' + PF('foto-pelayo-consulta', 'Pelayo Fernández Cidón con pijama sanitario negro y fonendo, sonriendo con los brazos cruzados; al fondo, una camilla, un ordenador y un rack de pesas', '<b>Foto real</b>Sin etiqueta.', 'pf-g')
        + PF('foto-ia-teclado', 'Manos de un médico con pijama verde y fonendo, escribiendo en un portátil', '<b>Escena generada</b>Con su etiqueta a la vista.') + '</div>'
        f'<div class="pz-aire sube">{RUBRICA}</div>')
)
SEC_SIG['piezas.html'] = (('index.html', 'Inicio'), ('herramientas.html', 'Herramientas'))
pagina('piezas.html', 'Piezas de la web', 'Hoja interna: todas las piezas de la web juntas.', 'Las piezas, juntas.',
       'Hoja interna para ver de un vistazo si algo desentona. No está enlazada ni sale en buscadores.',
       _PZ + f'<script>{STEP_JS}</script>', extra='<meta name="robots" content="noindex">')
