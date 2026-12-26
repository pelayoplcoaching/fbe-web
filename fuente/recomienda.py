# ===== «Recomienda FBE Esencial» (25/12/2026; reglas cerradas esa misma noche): recomienda.html =====
# Encargo de Pelayo del 25/12/2026, 17:15: «Un mes gratis para quien traiga a alguien, y una comisión para entrenadores. Decidir las condiciones.
# Preparado en enero; se abre tras los primeros cobros». OCULTA mientras REC_PUBLICA sea False: noindex, sin enlaces, fuera del buscador y del mapa,
# y con el aviso de borrador arriba. No encender sin su OK (FBE_RECOMIENDA=1 solo cuando lo diga).
# Decidido por el (25/12/2026, 23:31, con la tarjeta de preguntas): 20 % de cada cuota sin IVA durante un ano para entrenadores; nada extra para quien
# llega con el codigo; tope de 12 meses gratis al ano; y la comision se paga cada trimestre desde 30 EUR (si no llega, pasa al siguiente).
# Lo que va con _rec_pp() es propuesta mia y le falta su OK: en el borrador sale con «por confirmar». Con FBE_RECOMIENDA=1 el generador se para si no esta confirmado.
# Ojo con la fecha: despues del 10/1/2027 en la web no se puede reservar, asi que el programa solo sirve cuando haya otra tanda de plazas; y quien compra desde
# el iPhone le paga a Apple, y a esa cuota no se le puede poner ni codigo ni mes gratis.
# El codigo en la reserva, la funcion, las cuentas de cada mes y los textos: carpeta recomienda/ (LEEME.md). Estilos al final de equi.css, prefijo rcm-.
RCO_PAG = 'recomienda.html'; REC_PUBLICA = os.environ.get('FBE_RECOMIENDA') == '1'
REC_COMISION, REC_MESES, REC_TOPE, REC_MINIMO = 20, 12, 12, 30   # % de la cuota sin IVA, meses que dura, meses gratis al ano y euros para cobrar en el trimestre
REC_CONFIRMADO = False   # True cuando Pelayo confirme lo que va con _rec_pp()
if REC_PUBLICA and os.environ.get('FBE_REC_PRUEBA') != '1': assert REC_CONFIRMADO, 'recomienda.py: falta el OK de Pelayo a lo marcado con _rec_pp()'
def _rec_pp(t): return t if REC_CONFIRMADO else f'{t} <em class="csn-pp">por confirmar</em>'
def _rc_com(x): return round(x / 1.21 * REC_COMISION / 100 + 1e-9, 2)
def _rc_eur(x): return f'{x:.2f}'.replace('.', ',') + ' €'
_REC_DES = f'Si alguien se suscribe a FBE Esencial con tu código, tu mes siguiente es gratis. Si eres entrenador, cobras el {REC_COMISION} % de cada cuota durante un año.'
_rec_borr = '' if REC_PUBLICA else ('<section class="csn-borr"><div class="in"><div><b>Borrador. Solo la ve quien tiene el enlace.</b>'
    '<p>Antes de abrirla faltan tres cosas: dar el visto bueno a lo marcado como «por confirmar»; que haya plazas a la venta en la web, porque las de fundador se cierran el 10 de enero; y encender el código en la página de reserva.</p></div></div></section>')
_REC_TICKET = ('<div class="rcm-t" role="img" aria-label="Ejemplo de código: ANA7K2. Para ti, un mes gratis. Para quien llega, el mismo precio."><p><small>Tu código, de ejemplo</small><b>ANA7K2</b></p>'
    '<dl><div><dt>Para ti</dt><dd>Un mes gratis</dd></div><div><dt>Para quien llega</dt><dd>El mismo precio</dd></div></dl></div>')
_REC_PASOS = [('Recibes tu código', 'Te llega por correo cuando se abra el programa.'),
              ('Alguien se suscribe con él', 'Lo escribe al reservar, o entra con tu enlace y ya va puesto.'),
              ('Tu mes siguiente es gratis', 'Cuando esa persona pasa su primer cobro y los 14 días de garantía, tu siguiente cuota es de 0 €.')]
_REC_REGLAS = [('Quién puede', 'Cualquier persona con una suscripción activa a FBE Esencial hecha en esta web.'),
    ('Qué cuenta', 'Una persona nueva, que no haya estado suscrita antes, que se suscribe en esta web con tu código y sigue dentro pasados los 14 días de garantía.'),
    ('Qué recibes', 'Un mes gratis por cada persona. En el plan mensual, tu siguiente cuota es de 0 €. En el anual, se te descuenta un mes en la renovación.'),
    ('Cuántos', _rec_pp(f'Hasta {REC_TOPE} al año, de enero a diciembre. Si traes a varias personas, los meses van seguidos.')),
    ('Quien llega', 'Paga lo mismo que cualquiera y tiene la misma garantía.'),
    ('Lo que te cuento', _rec_pp('Que alguien ha usado tu código. No te digo quién.')),
    ('Si pagas por Apple', _rec_pp('Tu cuota la cobra Apple y yo no puedo ponerla a 0 €. El programa es solo para las suscripciones hechas en esta web.')),
    ('Lo que no hay', 'No se cambia por dinero, no se pasa a otra persona y no vale recomendarse a uno mismo.'),
    ('Si cambia', 'Si cambio o cierro el programa, te aviso antes por correo. Los meses que ya hayas ganado se mantienen.')]
_rc_tab = ''.join(f'<tr><th scope="row">{n}<small>{per}</small></th><td>{_es_eur(x)}</td><td><b>{_rc_eur(_rc_com(x))}</b><small>{cada}</small></td></tr>'
    for n, m, a in ((v[1], v[5], v[6]) for v in ESEN_NIV) for per, x, cada in (('Pago mensual', m, 'cada mes'), ('Pago anual', a, 'una vez')))
_rc_min = -(-REC_MINIMO // (_rc_com(ESEN_NIV[0][5]) * 3)); assert _rc_min * _rc_com(ESEN_NIV[0][5]) * 3 >= REC_MINIMO > (_rc_min - 1) * _rc_com(ESEN_NIV[0][5]) * 3
_REC_ENT = [('Cuándo cuenta', _rec_pp('Cuando el cliente pasa los 14 días de garantía. Si se da de baja, la comisión acaba ahí. Si se le devuelve una cuota, esa no cuenta.')),
    ('Cuándo cobras', f'Cada trimestre, por transferencia y con tu factura, si llegas a {REC_MINIMO} €. Si no llegas, se suma al siguiente. Con {["", "un", "dos", "tres", "cuatro", "cinco"][int(_rc_min)]} clientes en el plan de {_es_eur(ESEN_NIV[0][5])} al mes ya llegas.'),
    ('Qué te mando', _rec_pp('Un resumen con cuántos clientes siguen y cuánto te corresponde. Sin nombres: sus datos son suyos.')),
    ('Quién entra', _rec_pp('Me escribes y lo vemos. Decido uno a uno.')),
    ('Con pacientes, no', _rec_pp('El código deontológico de los médicos prohíbe cobrar comisiones por indicar un tratamiento. Aquí vale para todos: si eres sanitario, el programa no se usa con tus pacientes.')),
    ('Lo que no prometo', 'Ingresos. Depende de cuántos clientes se suscriban y de cuánto tiempo sigan.')]
_REC_FRASE = 'Te recomiendo FBE Esencial, la app de un médico internista para entrenar fuerza por tu cuenta. Que lo sepas: si te suscribes con mi código, cobro una comisión. A ti te cuesta lo mismo.'
def _rec_dl(xs): return '<dl class="csn-dl sube">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in xs) + '</dl>'
_REC_JS = ("<script>(function(){var b=document.getElementById('rcm-co'),f=document.getElementById('rcm-fr');if(!b||!f)return;b.addEventListener('click',function(){var t=f.textContent,s=b.querySelector('span'),"
    "ok=function(){s.textContent='Copiado';setTimeout(function(){s.textContent='Copiar la frase'},2200)},sel=function(){var r=document.createRange();r.selectNodeContents(f);var g=getSelection();g.removeAllRanges();g.addRange(r)};"
    "if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,sel);else sel()})})();</script>")
TAB_VENTA.add(RCO_PAG)
_REC_FIJO = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="#entrenadores">Soy entrenador</a><a class="btn claro" href="#reglas">Las reglas</a></div>'
pagina(RCO_PAG, 'Recomienda FBE Esencial', _REC_DES, 'Trae a alguien y tu mes siguiente es gratis.', 'Cada persona que se suscribe a FBE Esencial con tu código te da un mes. Y si eres entrenador, cobras una comisión.', f'''
{_rec_borr}
<section id="como"><div class="in"><div class="entrada sube"><h2>Cómo funciona</h2></div>
  <ol class="tf-pasos con-img sube">{"".join(f"<li>{ilus('rcm-paso-' + str(i), 'es-img')}<b>{a}</b><span>{b}</span></li>" for i, (a, b) in enumerate(_REC_PASOS, 1))}</ol>
</div></section>
<section class="hoja" id="reglas"><div class="in"><div class="entrada sube"><h2>Las reglas, enteras</h2><p>Sin letra pequeña.</p></div>
  {_rec_dl(_REC_REGLAS)}
</div></section>
<section id="entrenadores"><div class="in"><div class="csn-ab"><div class="entrada sube"><h2>Si eres entrenador</h2><p>Hay clientes que no pueden pagar un seguimiento, o que lo dejan una temporada. FBE Esencial es para ellos: apuntan sus kilos y sus repeticiones, y la app les prepara cada semana la siguiente.</p></div>{ilus("rcm-entrenador", "csn-esc")}</div>
  <div class="rcm-e"><div class="sube"><h3>El {REC_COMISION} % de cada cuota, durante un año</h3><p>Cuenta desde el primer cobro de cada cliente. Se calcula sobre la cuota sin el IVA.</p>
    <div class="rcm-tb"><table><thead><tr><th scope="col">Plan</th><th scope="col">Cuota, con IVA</th><th scope="col">Tu comisión</th></tr></thead><tbody>{_rc_tab}</tbody></table></div></div>
    <figure class="rcm-f sube">{ilus("rcm-frase", "csn-esc")}<figcaption>Lo que les dices</figcaption><blockquote id="rcm-fr">{_REC_FRASE}</blockquote><button type="button" class="btn peq" id="rcm-co"><span>Copiar la frase</span></button><p>Decir que cobras una comisión es una condición del programa.</p></figure></div>
  {_rec_dl(_REC_ENT)}
  <p class="sube" style="margin-top:1.8rem"><a class="btn" href="{ESCRIBE}">Quiero entrar como entrenador</a></p>
</div></section>
{_REC_JS}''',
  cta='<div class="cta"><a class="btn claro" href="#reglas">Las reglas</a><a class="enl" href="#entrenadores">Soy entrenador</a></div>' + datos(('1 mes', 'por persona'), (str(REC_TOPE), 'al año, como mucho'), (f'{REC_COMISION} %', 'para entrenadores')),
  cierre_t=('¿Todavía no la conoces?', 'FBE Esencial es para entrenar por tu cuenta, con mis reglas de progresión.'), fijo=_REC_FIJO, lado=_REC_TICKET, padre=('programas.html', 'Programas'),
  extra='' if REC_PUBLICA else '<meta name="robots" content="noindex">')
# El boton de arriba y el del cierre llevaban a «Pedir plaza», que es la asesoria: aqui llevan a FBE Esencial
_t = open(f'{SAL}/{RCO_PAG}', encoding='utf-8').read(); _bt = f'<a class="btn peq claro" href="{FORM}">Pedir plaza</a>'; _bc = f'<a class="btn claro" href="{FORM}">Pedir plaza</a></div></section>'
assert _t.count(_bt) == 1 and _t.count(_bc) == 1, 'recomienda.py: ha cambiado el boton de la cabecera o el del cierre'
open(f'{SAL}/{RCO_PAG}', 'w', encoding='utf-8').write(_t.replace(_bt, '<a class="btn peq claro" href="esencial.html">Ver FBE Esencial</a>').replace(_bc, '<a class="btn claro" href="esencial.html">Ver FBE Esencial</a></div></section>'))
if REC_PUBLICA:   # al encenderla entra sola en el mapa, en el buscador y con un enlace en FBE Esencial
    _ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'Recomienda FBE Esencial', 'u': RCO_PAG, 'd': _REC_DES, 'k': 'recomendar codigo amigo mes gratis referido comision entrenador afiliado', 'y': 'Página'})
    open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':'))); SEC_PAGS += [RCO_PAG]
    _parchea('esencial.html', "</section>\n<script>(function(){var D=document,g=D.getElementById('es-per')", f'<div class="in"><p class="sec-enl sube"><b>¿Ya la tienes?</b><a href="{RCO_PAG}">Recomiéndala y gana un mes</a></p></div></section>\n' + "<script>(function(){var D=document,g=D.getElementById('es-per')")
print('recomienda:', 'publica' if REC_PUBLICA else 'oculta', '·', f'{REC_COMISION} % durante {REC_MESES} meses, tope {REC_TOPE}, pago desde {REC_MINIMO} €', '·', 'confirmado' if REC_CONFIRMADO else 'por confirmar')
