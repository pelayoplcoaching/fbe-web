# ===== «Recomienda FBE Esencial» (25/12/2026): recomienda.html =====
# Encargo de Pelayo del 25/12/2026, 17:15: «Un mes gratis para quien traiga a alguien, y una comisión para entrenadores. Decidir las condiciones.
# Preparado en enero; se abre tras los primeros cobros». OCULTA mientras REC_PUBLICA sea False: noindex, sin enlaces, fuera del buscador y del mapa,
# y con el aviso de borrador arriba. No encender sin su OK (FBE_RECOMIENDA=1 solo cuando lo diga).
# Las reglas de la pagina son PROPUESTA MIA: las tiene que leer y decidir el. Lo que no esta decidido se queda en None y la pagina dice «Por decidir»:
# no se inventa ninguna cifra. Propuesta entera, decisiones y lo que falta por montar: doc del proyecto «claude/recomienda-esencial-estado.md».
# Todavia NO hay codigos, ni nada en Stripe, ni cambios en la funcion de reservas ni en la app: eso va despues del 11/1/2027 y con su OK.
# Sin estilos nuevos: usa piezas que ya existen (calc, tf-pasos, ay-lista, prosa).
REC = 'recomienda.html'; REC_PUBLICA = os.environ.get('FBE_RECOMIENDA') == '1'
REC_COMISION = None   # comision de entrenadores, en texto («el 20 % de cada cuota durante un año»). La decide Pelayo.
REC_TOPE = None       # tope de meses gratis al año, en numero. Lo decide Pelayo.
REC_PAGO = None       # cada cuanto se paga la comision, en texto («cada trimestre»). Lo decide Pelayo.
_REC_DES = 'Si alguien se suscribe a FBE Esencial con tu código, tu mes siguiente es gratis. Para entrenadores hay una comisión.'
_REC_ND = '<em>Por decidir.</em>'
_rec_borr = '' if REC_PUBLICA else '<section><div class="in"><div class="calc sube"><div><h3>Borrador sin publicar</h3><p>Esta página no está enlazada ni abierta. Las condiciones son una propuesta y pueden cambiar.</p></div></div></div></section>'
_REC_PASOS = [('Recibes tu código', 'Te llega por correo cuando se abra el programa.'),
              ('Alguien se suscribe con él', 'Lo escribe al reservar su plaza en FBE Esencial.'),
              ('Tu mes siguiente es gratis', 'Cuando pasa su primer cobro y los 14 días de garantía, tu siguiente cuota mensual es de 0 €.')]
_REC_REGLAS = [('Quién puede', 'Cualquier persona con una suscripción activa a FBE Esencial.'),
               ('Qué cuenta', 'Una persona nueva, que no haya estado suscrita antes, que se suscribe con tu código y sigue dentro pasados los 14 días de garantía.'),
               ('Qué recibes', 'Un mes gratis por cada persona. En el plan mensual, tu siguiente cuota es de 0 €. En el anual, el mes se descuenta en la renovación.'),
               ('Cuántos', f'Hasta {REC_TOPE} meses gratis al año.' if REC_TOPE else _REC_ND),
               ('Lo que no hay', 'No se cambia por dinero, no se pasa a otra persona y no vale recomendarse a uno mismo.'),
               ('Si cambia', 'Si cambio o cierro el programa, lo aviso antes por correo. Los meses ya ganados se mantienen.')]
_REC_ENT = [('La comisión', REC_COMISION or _REC_ND),
            ('Cómo se paga', (f'Por transferencia y contra factura, {REC_PAGO}.' if REC_PAGO else 'Por transferencia y contra factura. ' + _REC_ND)),
            ('Con tus clientes, claro', 'Les dices que cobras una comisión por recomendarla. Es una condición del programa.'),
            ('Lo que no prometo', 'Ingresos. Depende de cuántos clientes se suscriban y de cuánto tiempo sigan.')]
def _rec_l(xs): return '<ul class="ay-lista sube">' + ''.join(f'<li><b>{a}.</b> {b}</li>' for a, b in xs) + '</ul>'
pagina(REC, 'Recomienda FBE Esencial', _REC_DES, 'Trae a alguien y tu mes siguiente es gratis.', 'Si alguien se suscribe a FBE Esencial con tu código, no pagas el mes siguiente. Y si eres entrenador, hay una comisión.', f'''
{_rec_borr}
<section id="como"><div class="in"><div class="entrada sube"><h2>Cómo funciona</h2></div>
  <ol class="tf-pasos sube">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in _REC_PASOS)}</ol>
</div></section>
<section class="hoja" id="reglas"><div class="in"><div class="entrada sube"><h2>Las reglas, enteras</h2><p>Sin letra pequeña.</p></div>
  {_rec_l(_REC_REGLAS)}
</div></section>
<section id="entrenadores"><div class="in"><div class="entrada sube"><h2>Si eres entrenador</h2><p>Hay clientes que no pueden pagar un seguimiento, o que lo dejan una temporada. FBE Esencial es para ellos: apuntan sus kilos y sus repeticiones, y la app les prepara cada semana la siguiente. Si se suscriben con tu código, cobras una comisión.</p></div>
  {_rec_l(_REC_ENT)}
  <p class="sube" style="margin-top:1.5rem"><a class="btn" href="{ESCRIBE}">Escribirme</a></p>
</div></section>''',
  cta='<div class="cta"><a class="btn claro" href="#como">Cómo funciona</a><a class="enl" href="#entrenadores">Soy entrenador</a></div>',
  cierre_t=('¿Prefieres un plan con seguimiento?', 'Cuéntame tu caso en el formulario y te respondo yo.'), padre=('programas.html', 'Programas'),
  extra='' if REC_PUBLICA else '<meta name="robots" content="noindex">')
print('recomienda:', 'publica' if REC_PUBLICA else 'oculta', '· por decidir:', ', '.join(k for k, v in (('comisión', REC_COMISION), ('tope', REC_TOPE), ('pago', REC_PAGO)) if not v) or 'nada')
