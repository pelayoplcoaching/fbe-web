# El conector de FBE para ChatGPT y Claude

Un servidor MCP de solo lectura. La persona pregunta en su asistente, el conector busca en lo que Pelayo ha publicado y devuelve trozos literales con su enlace; la respuesta la redacta la IA de quien pregunta (y la paga quien pregunta). Encargo del 24/12/2026.

- **Biblioteca:** `conector-indice.json`, en la raíz de la web. La escribe `fuente/conector.py` cada vez que se genera la web: preguntas, artículos, vídeos por minutos, estudios, mitos, noticias, glosario, herramientas y cuatro páginas. **No entra nada comercial** (asesoría, precios, FBE Esencial, Pauta Activa): los directorios no admiten complementos publicitarios.
- **Servidor:** `src/mcp.mjs` (cuatro herramientas) y `src/buscador.mjs` (busca). Lee la biblioteca de la web cada media hora, así que **publicar un vídeo o un artículo no obliga a tocar el conector**. Si la web no contesta, usa la copia que lleva dentro.
- **Herramientas:** `search` y `fetch` (con el formato exacto que pide ChatGPT), `find_video_moment` y `list_recent`.
- **No guarda nada.** No añadir registros con la pregunta: la nota de privacidad (`privacidad-conector.html`) dice que no se guarda, y los dos directorios lo comprueban.
- **Dónde vive:** proyecto propio de Netlify, `fbe-conector` (id 57d5ca63-b119-46eb-9323-0eb31343b174), carpeta base `fuente/conector`, en https://conector.fuerzabasadaenevidencia.com/mcp (CNAME `conector` en IONOS → fbe-conector.netlify.app).
- **Se publica solo desde la rama `conector`** del repositorio, no desde `main`: así los cambios de la web no gastan créditos de Netlify (15 por publicación). Versión nueva del servidor: `git push origin main:conector`. **Esa rama no se borra** ni se empuja sin necesidad.

## Órdenes
```
npm install
npm run construye          # dist/servidor.mjs (no se guarda en el repositorio; lo usa funciones/mcp.mjs)
npm run prueba             # 53 preguntas y el protocolo entero
node pruebas/protocolo.mjs https://…/mcp   # lo mismo contra el que está publicado
```
Si se cambia el nombre o la descripción de una herramienta, los directorios lo revisan otra vez: solo si hace falta.

## La gran prueba de la silla
Este proyecto lleva también la función `/silla` (24/12/2026), que recibe y suma las respuestas anónimas de la página. No es parte del conector: comparte proyecto para no gastar otro. Detalle en `fuente/notas/herramientas.md`. Prueba sin red: `node pruebas/silla.mjs`.
