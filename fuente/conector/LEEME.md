# El conector de FBE para ChatGPT y Claude

Un servidor MCP de solo lectura. La persona pregunta en su asistente, el conector busca en lo que Pelayo ha publicado y devuelve trozos literales con su enlace; la respuesta la redacta la IA de quien pregunta (y la paga quien pregunta). Encargo del 24/12/2026.

- **Biblioteca:** `conector-indice.json`, en la raíz de la web. La escribe `fuente/conector.py` cada vez que se genera la web: preguntas, artículos, vídeos por minutos, estudios, mitos, noticias, glosario, herramientas y cuatro páginas. **No entra nada comercial** (asesoría, precios, FBE Esencial, Pauta Activa): los directorios no admiten complementos publicitarios.
- **Servidor:** `src/mcp.mjs` (cuatro herramientas) y `src/buscador.mjs` (busca). Lee la biblioteca de la web cada media hora, así que **publicar un vídeo o un artículo no obliga a tocar el conector**. Si la web no contesta, usa la copia que lleva dentro.
- **Herramientas:** `search` y `fetch` (con el formato exacto que pide ChatGPT), `find_video_moment` y `list_recent`.
- **No guarda nada.** No añadir registros con la pregunta: la nota de privacidad (`privacidad-conector.html`) dice que no se guarda, y los dos directorios lo comprueban.
- **Dónde vive:** proyecto propio de Netlify (no en el de los formularios). Publicar de verdad gasta 15 créditos; las pruebas, ninguno.

## Órdenes
```
npm install
npm run construye          # dist/servidor.mjs (no se guarda en el repositorio; lo usa funciones/mcp.mjs)
npm run prueba             # 53 preguntas y el protocolo entero
node pruebas/protocolo.mjs https://…/mcp   # lo mismo contra el que está publicado
```
Si se cambia el nombre o la descripción de una herramienta, los directorios lo revisan otra vez: solo si hace falta.
