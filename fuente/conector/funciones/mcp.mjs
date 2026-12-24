// La funcion que ejecuta Netlify. El servidor ya empaquetado esta en dist/ (npm run construye); aqui solo va la configuracion, que Netlify lee del texto de este archivo.
import servidor from '../dist/servidor.mjs';
export default servidor;
export const config = { path: '/mcp', rateLimit: { windowSize: 60, windowLimit: 300, aggregateBy: ['ip', 'domain'] } };
