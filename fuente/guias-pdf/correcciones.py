#!/usr/bin/env python3
"""Lo que cambia de la guía antigua a la edición de diciembre de 2026, frase a frase. Se pasa UNA vez, después de lee.py:
python3 correcciones.py. Cada pareja (viejo, nuevo) tiene que aparecer; si no, se para. Desde entonces el texto vive en datos/*.json."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/datos/'
SILLA = 'cronómetro desde el primer impulso hasta que quedas de pie la quinta vez'
COCH = ('**Fransen M, McConnell S, Harmer AR, et al.** Exercise for osteoarthritis of the knee. *Cochrane Database Syst Rev.* 2015;(1):CD004376. doi: 10.1002/14651858.CD004376.pub3',
        '**Lawford BJ, Hall M, Hinman RS, et al.** Exercise for osteoarthritis of the knee. *Cochrane Database Syst Rev.* 2024;12:CD004376. doi: 10.1002/14651858.CD004376.pub4')
C = {
 'volver': [
  ('Un metaanálisis de **16 cohortes** midió cuántos minutos de fuerza a la semana hacía la gente y quién seguía vivo años después. El mayor beneficio —entre un **10 y un 20 % menos de mortalidad** total, cardiovascular y por cáncer— aparecía', 'Un metaanálisis de **16 cohortes** midió cuántos minutos de fuerza a la semana hacía la gente y qué le pasaba en los años siguientes. El mayor beneficio —entre un **10 y un 20 % menos de riesgo** de morir por cualquier causa y de tener enfermedad cardiovascular o cáncer— aparecía'),
  ('reducción máxima (~10-20 %) a 30-60 min/semana para mortalidad total, cardiovascular y cáncer;', 'reducción máxima (~10-20 %) a 30-60 min/semana para mortalidad total, enfermedad cardiovascular y cáncer;'),
  ('“ME DUELE LA RODILLA, ¿NO LO EMPEORO?” — Cochrane, Fransen 2015', '“ME DUELE LA RODILLA, ¿NO LO EMPEORO?” — Cochrane, Lawford 2024'),
  ('Una revisión Cochrane de **54 ensayos** en personas con artrosis de rodilla encontró lo contrario: el ejercicio reduce el dolor y mejora la función, con efecto moderado y mantenido de dos a seis meses.', 'La revisión Cochrane de 2024, con **139 ensayos** en personas con artrosis de rodilla, encontró lo contrario: el ejercicio reduce algo el dolor y mejora algo la función. El efecto es modesto, y la certeza, de baja a moderada.'),
  ('Cochrane (54 ensayos): el ejercicio reduce el dolor en artrosis.', 'Cochrane 2024 (139 ensayos): el ejercicio reduce algo el dolor en artrosis.'), COCH,
  ('54 ensayos: el ejercicio terrestre reduce el dolor y mejora la función en artrosis de rodilla (efecto moderado), con beneficio mantenido 2-6 meses.', '139 ensayos y 12.468 personas: el ejercicio reduce algo el dolor y mejora algo la función en artrosis de rodilla. Certeza de baja a moderada.')],
 'rodilla': [
  ('tiene cincuenta y cuatro', 'tiene ciento treinta y nueve'),
  ('**Fransen 2015, revisión Cochrane**', '**Lawford 2024, revisión Cochrane**'), ('54 ensayos en personas con artrosis de rodilla, la rodilla ya desgastada', '139 ensayos y 12.468 personas con artrosis de rodilla, la rodilla ya desgastada'),
  ('El ejercicio en tierra, fuerza incluida, reduce el dolor y mejora la función; el efecto se mantiene de dos a seis meses después de terminar', 'En una escala de 0 a 100, el ejercicio redujo el dolor 13 puntos frente a no tratar y unos 9 frente a un placebo o a recibir solo atención. La función mejoró entre 11 y 13 puntos'),
  ('Evidencia de alta calidad para el dolor; los únicos efectos adversos descritos fueron más dolor, ninguno grave', 'Certeza de baja a moderada y efecto modesto: los propios autores dudan de que se note siempre en la vida diaria. Puede haber alguna molestia más al principio'),
  ('54 ensayos en artrosis de rodilla (Cochrane 2015): el ejercicio reduce el dolor y mejora la función.', '139 ensayos en artrosis de rodilla (Cochrane 2024): el ejercicio reduce algo el dolor y mejora algo la función.'), COCH,
  ('54 ensayos en artrosis de rodilla. Dolor: SMD -0,49 (evidencia alta); función: SMD -0,52. Sin efectos adversos graves.', '139 ensayos, 12.468 personas con artrosis de rodilla. Dolor: 13 puntos menos (de 100) que sin tratar; función: 11-13 puntos mejor. Certeza de baja a moderada.')],
 'miostatina': [
  ('cronómetro desde el primer impulso hasta que te sientas la quinta vez', SILLA),
  ('Zona de alarma: silla en 12 s o más;', 'Zona de alarma: silla en 12 s o más según la guía europea de medicina interna de 2026 (el consenso europeo de sarcopenia la pone en más de 15);'),
  ('En revisión por la Agencia Europea del Medicamento desde 2025. El comité europeo retrasó su opinión a la espera de una inspección de fábrica en EE. UU.; la empresa la espera antes de que acabe 2026.', 'Todavía no está aprobado. La empresa retiró su solicitud en agosto de 2026 por un problema en la fábrica que envasaba el fármaco y la volvió a presentar en octubre, con otra fábrica. Espera la opinión del comité europeo en la primera mitad de 2027.'),
  ('Revisión europea abierta: opinión del CHMP esperada antes de final de 2026.', 'Europa: solicitud retirada en agosto de 2026 y presentada otra vez en octubre; opinión del CHMP esperada en la primera mitad de 2027 (nota de prensa de Scholar Rock, 8-10-2026).')],
 'pruebas': [
  ('cronómetro del móvil desde el primer impulso hasta que te sientas la quinta vez', 'cronómetro del móvil desde el primer impulso hasta que quedas de pie la quinta vez'),
  ('EFIM 2026 (5STS ≥12 s, recomendación fuerte)', 'EFIM 2026 (5STS ≥12 s, recomendación fuerte). El consenso europeo de sarcopenia (EWGSOP2) es menos estricto: más de 15 s')],
 'hospital': [('EFIM 2026 (5STS ≥12 s)', 'EFIM 2026 (5STS ≥12 s). El consenso EWGSOP2 pone la alarma en más de 15 s'), ('Seman as', 'Semanas'), ('experim ento', 'experimento'), ('sustit uto', 'sustituto'), ('entr enamiento', 'entrenamiento'), ('resul tados', 'resultados')],
 'grasa-visceral': [('Triglicérid os', 'Triglicéridos'), ('sínt esis', 'síntesis'), ('["p", "yy"],', None), ('**índice = 100 × e / (1 + e)**', '**índice = 100 × e^{y} / (1 + e^{y})**')],
 'sarcopenia': [('Consider ación', 'Consideración'), ('cronometradas. Doce segundos o más: sospecha.', 'cronometradas hasta que quedas de pie la quinta vez. Doce segundos o más: sospecha. El consenso europeo de sarcopenia (EWGSOP2) pone la alarma en más de quince; esta guía, más prudente, en doce.')],
 'suplementos-2': [
  ('**nada en masa muscular, nada en grasa, nada en fuerza**.', '**nada en masa muscular, nada en grasa, nada en fuerza**. Otro de 2025 (Nutrients: 10 ensayos, 596 personas) tampoco vio más músculo, aunque sí algo de mejora en la función física; la mitad de sus ensayos tenía alto riesgo de sesgo.'),
  ('El HMB en mayores: 13 ensayos, 561 personas; nada en masa, grasa ni fuerza.', 'El HMB en mayores: 13 ensayos, 561 personas; nada en masa, grasa ni fuerza. · García-Alonso y cols., Nutrients 2025;17(22):3624, doi: 10.3390/nu17223624: 10 ensayos, 596 personas; sin efecto en el músculo, algo mejor en función física.')],
 'analitica': [
  ('LO QUE SE ESTÁ ESCRIBIENDO AHORA — pelacarsen y el ensayo Lp(a)HORIZON', 'LO ÚLTIMO — pelacarsen y el ensayo Lp(a)HORIZON, noviembre de 2026'),
  ('Pero el 4 de septiembre de 2026 supimos que su gran ensayo de resultados, Lp(a)HORIZON (más de 8.300 personas con enfermedad cardiovascular establecida y Lp(a) elevada), no consiguió reducir significativamente los eventos cardiovasculares en su objetivo principal. El detalle todavía no lo conocemos: los resultados completos se presentan el 7 de noviembre de 2026 en el congreso de la American Heart Association, en Chicago.', 'Pero su gran ensayo de resultados, Lp(a)HORIZON, publicado en el New England el 7 de noviembre de 2026, no redujo los eventos cardiovasculares. Fueron 8.322 personas con enfermedad cardiovascular y Lp(a) alta, seguidas una mediana de 4,7 años: la Lp(a) bajó de 236 a 64 nmol/L, y los eventos fueron los mismos, un 12,3 % con el fármaco y un 12,1 % con placebo (HR 1,02; IC 95 % 0,90-1,15).'),
  ('**Novartis (nota de prensa, 4-9-2026).** Novartis provides update on Phase III Lp(a)HORIZON trial of pelacarsen. · Resultados completos: AHA Scientific Sessions 2026, Chicago, sesión de últimos ensayos del 7-11-2026.', '**Cho L, Nicholls SJ, Frndak S, et al.** Pelacarsen and cardiovascular outcomes in patients with high lipoprotein(a). *N Engl J Med.* 2026. doi: 10.1056/NEJMoa2610159'),
  ('Más de 8.300 personas con enfermedad cardiovascular y Lp(a) elevada: pelacarsen bajó la Lp(a) pero no redujo significativamente el objetivo principal de eventos cardiovasculares.', '8.322 personas con enfermedad cardiovascular y Lp(a) de 70 mg/dL o más, 4,7 años: pelacarsen bajó la Lp(a), pero no los eventos cardiovasculares (12,3 % frente a 12,1 %; HR 1,02).')],
 'tension': [('**Betabloqueante bisoprolol, atenolol, metoprolol, carvedilol, nebivolol**', '**Betabloqueante** bisoprolol, atenolol, metoprolol, carvedilol, nebivolol'), ('**Diurético hidroclorotiazida, clortalidona, indapamida, furosemida, torasemida**', '**Diurético** hidroclorotiazida, clortalidona, indapamida, furosemida, torasemida'),
  ('**IECA / ARA-II enalapril, ramipril, lisinopril / losartán, valsartán, candesartán, olmesartán, telmisartán**', '**IECA / ARA-II** enalapril, ramipril, lisinopril / losartán, valsartán, candesartán, olmesartán, telmisartán'), ('**Calcioantagonista amlodipino, nifedipino, lercanidipino; diltiazem, verapamilo**', '**Calcioantagonista** amlodipino, nifedipino, lercanidipino; diltiazem, verapamilo'), ('**Alfabloqueante doxazosina**', '**Alfabloqueante** doxazosina')],
}
if __name__ == '__main__':
    for i, L in C.items():
        s = open(D + i + '.json', encoding='utf-8').read()
        for a, b in L:
            if b is None: s = json.dumps(json.loads(s), ensure_ascii=False); assert s.count(a) == 1, a; s = s.replace(a, ''); continue  # un trozo que sobra
            q = json.dumps(a, ensure_ascii=False)[1:-1]; n = s.count(q)
            if not n: sys.exit(f'{i}: no está «{a[:80]}»')
            s = s.replace(q, json.dumps(b, ensure_ascii=False)[1:-1])
        open(D + i + '.json', 'w', encoding='utf-8').write(json.dumps(json.loads(s), ensure_ascii=False, indent=1)); print(i, len(L), 'cambios')
