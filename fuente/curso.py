# ===== Curso para sanitarios (25/12/2026): curso-sanitarios.html =====
# Encargo de Pelayo del 25/12/2026, 17:15: «Curso para sanitarios. Fuerza en el paciente crónico y polimedicado: temario y página de preventa,
# sin grabar hasta tener alumnos». OCULTA mientras CUR_PUBLICA sea False: noindex, sin enlaces, fuera del buscador y del mapa, con el aviso de borrador.
# No encender sin su OK (FBE_CURSO=1 solo cuando lo diga).
# El temario sale de los ocho bloques de «El maletín del ponente» (sus 100 diapositivas, doc «claude/maletin-ponente-estado.md») y es PROPUESTA MIA:
# lo tiene que leer el. Precio, minimo de alumnos, fechas y horas NO estan decididos: se quedan en None y la pagina dice «Por decidir». No se inventan.
# Todavia NO hay producto en Stripe ni formulario en MailerLite: el boton lleva al boletin. Propuesta y decisiones: «claude/curso-sanitarios-estado.md».
# Sin estilos nuevos: usa piezas que ya existen (calc, tf-pasos, ay-lista, prosa, datos).
CUR = 'curso-sanitarios.html'; CUR_PUBLICA = os.environ.get('FBE_CURSO') == '1'
CUR_PRECIO = None    # precio de preventa, en texto («149 €, IVA incluido»). Lo decide Pelayo.
CUR_MINIMO = None    # alumnos minimos para grabarlo, en numero. Lo decide Pelayo.
CUR_LIMITE = None    # fecha tope de la preventa, en texto («el 31 de marzo de 2027»). La decide Pelayo.
CUR_HORAS = None     # duracion prevista, en texto («unas 6 horas»). La decide Pelayo.
_CUR_DES = 'Curso en línea para sanitarios: cómo indicar entrenamiento de fuerza a quien tiene varias enfermedades y toma varios fármacos. En preventa.'
_CUR_ND = '<em>Por decidir.</em>'
_cur_borr = '' if CUR_PUBLICA else '<section><div class="in"><div class="calc sube"><div><h3>Borrador sin publicar</h3><p>Esta página no está enlazada ni abierta. El temario es una propuesta, y el precio y las fechas están por decidir.</p></div></div></div></section>'
_CUR_MOD = [('Si fuera un fármaco', 'Qué resultados cambia el ejercicio y cuánto, con sus cifras y sus límites: mortalidad, ingresos, caídas y función.'),
            ('La dosis', 'Frecuencia, series, intensidad y progresión. Cuánto es poco, cuánto basta y cómo se escribe en una hoja para el paciente.'),
            ('Fármacos y ejercicio', 'Betabloqueantes, insulina y sulfonilureas, anticoagulantes, diuréticos, estatinas y quinolonas: qué vigilar y qué ajustar.'),
            ('El hospital y la cama', 'Lo que quita un ingreso y cómo se evita: levantar, sentar, caminar y un alta con plan.'),
            ('Mayores', 'Fragilidad, sarcopenia y caídas. Cómo medir con una silla y un cronómetro, y por dónde empezar.'),
            ('Dolor, miedo y reposo', 'Cuándo parar y cuándo no: semáforo del dolor, señales de alarma y lo que el reposo no arregla.'),
            ('Quitar también es recetar', 'Revisar la lista de fármacos: cascadas de prescripción, fármacos que favorecen las caídas y cómo retirar.'),
            ('Siete casos', 'Siete pacientes inventados, de la consulta a la planta, resueltos paso a paso.')]
_CUR_PASOS = [('Reservas tu plaza', 'Precio de preventa: ' + (CUR_PRECIO + '.' if CUR_PRECIO else _CUR_ND)),
              ('Si hay alumnos, lo grabo', (f'Hacen falta {CUR_MINIMO} alumnos' + (f' antes del {CUR_LIMITE}' if CUR_LIMITE else '') + '. ' if CUR_MINIMO else 'Mínimo de alumnos y fecha tope: ' + _CUR_ND + ' ') + 'Si no se llega, te devuelvo el dinero entero.'),
              ('Recibes las lecciones', 'Según se publican, con las diapositivas y los casos. Duración prevista: ' + (CUR_HORAS + '.' if CUR_HORAS else _CUR_ND))]
pagina(CUR, 'Curso para sanitarios', _CUR_DES, 'Fuerza en el paciente crónico y polimedicado.', 'Curso en línea para sanitarios: cómo indicar entrenamiento de fuerza a quien tiene varias enfermedades y toma varios fármacos. En preventa: se graba cuando haya alumnos.', f'''
{_cur_borr}
<section id="para-quien"><div class="in dos"><div class="sube"><div class="entrada"><h2>Para quién</h2></div>
  <div class="prosa"><p>Para médicos, residentes, enfermeras, fisioterapeutas y farmacéuticos que ven cada día a pacientes con varias enfermedades y una lista larga de fármacos, y quieren indicar fuerza con el mismo cuidado con el que indican un fármaco.</p></div></div>
  <div class="sube"><div class="entrada"><h2>Lo que no es</h2></div>
  <div class="prosa"><p>No es un curso para entrenar tú. Tampoco sustituye a la valoración de cada paciente: da criterios, cifras y casos para decidir mejor.</p></div></div>
</div></section>
<section class="hoja" id="temario"><div class="in"><div class="entrada sube"><h2>Temario</h2><p>Ocho módulos. Cada estudio, con su cita.</p></div>
  <ol class="ay-lista sube">{"".join(f"<li><b>{i}. {a}.</b> {b}</li>" for i, (a, b) in enumerate(_CUR_MOD, 1))}</ol>
</div></section>
<section id="preventa"><div class="in"><div class="entrada sube"><h2>Cómo funciona la preventa</h2><p>No está grabado. Lo grabo cuando haya alumnos.</p></div>
  <ol class="tf-pasos sube">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in _CUR_PASOS)}</ol>
  <p class="sube" style="margin-top:1.5rem"><a class="btn" href="newsletter.html#alta">Avisarme cuando abra</a></p>
  <p class="tf-nota sube">El aviso llega por el boletín. ¿Es para un servicio o una unidad docente? <a href="{ESCRIBE}">Escríbeme</a>.</p>
</div></section>
<section class="hoja" id="quien"><div class="in"><div class="entrada sube"><h2>Quién lo da</h2></div>
  <div class="prosa sube"><p>Pelayo Fernández Cidón, médico especialista en Medicina Interna. Experto Universitario en bases, metodología y prescripción en entrenamiento de fuerza. Máster en Nutrición clínica. <a href="quien-soy.html">Quién soy</a>.</p><p>Formación para profesionales sanitarios. No es consejo médico para pacientes.</p></div>
</div></section>''',
  cta='<div class="cta"><a class="btn claro" href="#temario">Ver el temario</a><a class="enl" href="#preventa">Cómo funciona la preventa</a></div>' + datos(('8', 'módulos'), ('7', 'casos'), ('En línea', 'a tu ritmo')),
  cierre_t=('¿Buscas un plan para ti?', 'Cuéntame tu caso en el formulario y te respondo yo.'), padre=('profesionales.html', 'Profesionales'),
  extra='' if CUR_PUBLICA else '<meta name="robots" content="noindex">')
print('curso:', 'publico' if CUR_PUBLICA else 'oculto', '· por decidir:', ', '.join(k for k, v in (('precio', CUR_PRECIO), ('mínimo', CUR_MINIMO), ('fecha', CUR_LIMITE), ('horas', CUR_HORAS)) if not v) or 'nada')
