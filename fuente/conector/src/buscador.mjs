// Buscador de la biblioteca de FBE: sin red ni dependencias de Netlify, para poder probarlo solo.
// Puntua cada trozo (BM25 con raices en español), se queda con el mejor de cada documento y dice que palabras no aparecen en nada de lo publicado.
import snowball from 'snowball-stemmers';
const raizEs = snowball.newStemmer('spanish');
const llano = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const VACIAS = new Set(('a al algo algun alguna alguno algunas algunos ante antes aqui asi aun aunque bien cada como con contra cual cuales cualquier cuando cuanta cuantas cuanto cuantos cosa cosas de debe debo deberia del desde donde dos e el ella ellas ellos en entre era eres es esa esas ese eso esos esta estan estar estas este esto estos estoy fue ha hace hacen hacer hago han has hasta hay he hoy la las le les lo los mas me mejor menos mi mis mucha muchas mucho muchos muy nada ni no nos nuestro o otra otro otros para pasa pelayo pero poco por porque pues puede pueden puedo que quien quiero se sea segun ser si sin sirve sobre solo son soy su sus tal tambien tan tanto te tengo ti tiene tienen toda todas todo todos tu tus un una unas uno unos usted va vale vas veces ver vez y ya yo ' +
  'merece merecen pena cuidado problema quiero gustaria ' +
  'opina opinas opinion dice dices piensa piensas habla hablas fbe fuerzabasadaenevidencia medico doctor recomienda recomiendas recomendacion consejo consejos evidencia cientifica cientifico basada basado estudio estudios verdad cierto the of and for in to is what does do can i my with how should about on are it').split(' '));
// lo mismo dicho de otra forma (y lo mas corriente en ingles, por si el asistente traduce la pregunta)
const IGUALES = [['tension', 'hipertension', 'presion', 'hipertenso', 'blood', 'pressure', 'hypertension'], ['cardio', 'aerobico', 'cardiovascular', 'aerobic'], ['azucar', 'glucosa', 'glucemia', 'sugar', 'glucose'], ['adelgazar', 'peso', 'perder', 'weight'],
  ['pesas', 'fuerza', 'strength', 'weights', 'resistance', 'lifting'], ['mayores', 'ancianos', 'abuelos', 'padres', 'older', 'elderly', 'aging'], ['creatina', 'creatine'], ['proteina', 'protein'], ['cafe', 'cafeina', 'coffee', 'caffeine'], ['rinon', 'rinones', 'renal', 'kidney', 'kidneys'],
  ['rodilla', 'rodillas', 'knee', 'artrosis'], ['musculo', 'muscular', 'muscle', 'hipertrofia', 'hypertrophy'], ['sueno', 'dormir', 'descanso', 'durmiendo', 'sleep'], ['caminar', 'andar', 'pasear', 'walking', 'walk'], ['pasos', 'steps'], ['grasa', 'fat'], ['visceral', 'barriga', 'abdominal', 'belly', 'tripa'],
  ['pastillas', 'medicacion', 'farmacos', 'medicamentos', 'medication', 'drugs'], ['semaglutida', 'ozempic', 'tirzepatida', 'mounjaro', 'wegovy', 'glp'], ['alcohol', 'vino', 'cerveza', 'beber', 'wine', 'drinking'], ['agarre', 'prension', 'grip'], ['silla', 'chair', 'sentarse', 'levantarse'], ['analitica', 'analisis', 'sangre', 'bloodwork'],
  ['corazon', 'cardiaco', 'heart'], ['suplementos', 'suplemento', 'supplements', 'supplement'], ['ejercicio', 'exercise', 'training', 'entrenamiento'], ['dolor', 'duele', 'pain'], ['calor', 'heat', 'verano'], ['longevidad', 'longevity', 'vivir'], ['diabetes', 'diabetico', 'diabetic'], ['hospital', 'ingreso', 'ingresado'], ['musica', 'music'], ['depresion', 'depression', 'animo'], ['embarazo', 'embarazada', 'pregnancy'], ['desayuno', 'comida', 'comer', 'cenar', 'eating'], ['menopausia', 'mujeres', 'mujer', 'women'], ['espana', 'espanoles', 'espanol', 'spain'], ['depende', 'dano', 'danar', 'damage']];
export function raices(texto) {
  const out = [];
  for (const p of texto.toLowerCase().match(/[a-záéíóúüñ]+|\d+(?:[.,]\d+)?/g) || []) {
    const l = llano(p); if (VACIAS.has(l) || (l.length < 2 && !/\d/.test(l))) continue;
    out.push(/\d/.test(p) ? p.replace(',', '.') : llano(raizEs.stem(p)));
  }
  return out;
}
const DE_IGUAL = new Map();
for (const g of IGUALES) { const r = [...new Set(g.flatMap(raices))]; for (const x of r) DE_IGUAL.set(x, new Set([...(DE_IGUAL.get(x) || []), ...r])); }
const PESO = { Pregunta: 1.3, 'Artículo': 1.1, Noticia: 1, 'Página': 1, 'Vídeo': .85, Mito: 1.15, Glosario: .9, Herramienta: .95, Estudio: .85 };
const K1 = 1.2, B = .6;
export const minuto = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
export const enVideo = (v, s) => `https://www.youtube.com/watch?v=${v}${s ? `&t=${s}s` : ''}`;

export function prepara(datos) {
  const docs = datos.d, trozos = [], df = new Map(); let suma = 0;
  docs.forEach((d, n) => {
    const tit = [...new Set([...raices(d.t), ...(/^(estudio|youtube)-/.test(d.i) ? [] : raices(d.i.replace(/^[a-z]+-/, '').replace(/-/g, ' ')))])]; d.tit = new Set(tit); // el titulo y las palabras de su direccion
    d.p.forEach(([h, x, s], m) => {
      const cuerpo = raices(`${h === 'Idea clave' ? '' : h} ${x}`), f = new Map();
      for (const r of cuerpo) f.set(r, (f.get(r) || 0) + 1);
      for (const r of tit) f.set(r, (f.get(r) || 0) + 2.5); // el titulo cuenta mas
      for (const r of f.keys()) df.set(r, (df.get(r) || 0) + 1);
      const largo = cuerpo.length + tit.length; suma += largo;
      trozos.push({ n, m, f, largo, s, clave: h === 'Idea clave' });
    });
  });
  return { docs, trozos, df, medio: suma / trozos.length, porId: new Map(docs.map((d) => [d.i, d])), fecha: datos.f };
}

export function busca(ind, consulta, { tope = 8, tipos = null } = {}) {
  const N = ind.trozos.length, q = [...new Set(raices(consulta))].slice(0, 24);
  const idf = (r) => Math.log(1 + (N - (ind.df.get(r) || 0) + .5) / ((ind.df.get(r) || 0) + .5));
  const grupos = q.map((r) => ({ r, w: idf(r), alt: [...(DE_IGUAL.get(r) || [])].filter((x) => x !== r && ind.df.has(x)) }));
  const total = grupos.reduce((a, g) => a + g.w, 0) || 1, mejor = new Map();
  for (const t of ind.trozos) {
    const d = ind.docs[t.n]; if (tipos && !tipos.includes(d.k)) continue;
    let p = 0, cubre = 0;
    for (const g of grupos) {
      const punt = (r, m) => { const f = t.f.get(r); return f ? m * idf(r) * (f * (K1 + 1)) / (f + K1 * (1 - B + B * t.largo / ind.medio)) : 0; };
      const v = Math.max(punt(g.r, 1), ...g.alt.map((a) => punt(a, .7)));
      if (v) { p += v; cubre += g.w; }
    }
    if (!p) continue;
    const c = cubre / total, ct = grupos.reduce((a, g) => a + (d.tit.has(g.r) || g.alt.some((x) => d.tit.has(x)) ? g.w : 0), 0) / total; p *= (.35 + .65 * c) * (1 + .7 * ct) * (PESO[d.k] || 1) * (t.clave ? 1.15 : 1);
    const a = mejor.get(t.n); if (!a || p > a.p) mejor.set(t.n, { p, c, t, d, otros: a ? [...a.otros, a.t] : [] }); else a.otros.push(t);
  }
  const lista = [...mejor.values()].filter((x) => x.c >= .45).sort((a, b) => b.p - a.p), corte = lista[0] ? lista[0].p * .3 : 0;
  // palabras de la pregunta que no salen en nada de lo publicado (ni ellas ni sus equivalentes)
  const faltan = [...new Set((consulta.match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{3,}/g) || []).filter((p) => { const r = raices(p)[0]; return r && !ind.df.has(r) && !(DE_IGUAL.get(r) && [...DE_IGUAL.get(r)].some((x) => ind.df.has(x))); }))];
  return { lista: lista.filter((x) => x.p >= corte).slice(0, tope), faltan };
}
