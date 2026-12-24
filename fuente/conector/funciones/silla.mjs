// La gran prueba de la silla: recibe y suma las respuestas anonimas. La logica esta en src/silla.mjs; aqui solo el almacen y la configuracion que lee Netlify.
import { getStore } from '@netlify/blobs'; import { crea } from '../src/silla.mjs';
export default crea(name => getStore({ name, consistency: 'strong' }));
export const config = { path: '/silla', rateLimit: { windowSize: 60, windowLimit: 20, aggregateBy: ['ip', 'domain'] } };
