# Lo que dice Pelayo en los vídeos, por escrito

- `subtitulos.txt`: subtítulos automáticos de YouTube de cada vídeo, sin tocar (`@@<id>` y líneas `m:ss~texto`). Leídos en el Chrome de Pelayo el 21/12/2026 (44 vídeos).
- `arreglos.txt`: correcciones de lo que el subtítulo oye mal (`vídeo o * | patrón | cambio`). Se aplican en orden.
- `../dicho.py`: junta las dos cosas y da `DICHO[id] = [(segundo, frase)...]`. `python3 dicho.py` (desde `fuente/`) dice si alguna corrección no encaja o falta algún vídeo.
- Sale `dicho.json` en la raíz: solo lo piden el buscador (Ctrl+K o la lupa) y la página Vídeos cuando alguien busca. No va en la carga normal.

## Vídeo nuevo (cada domingo)
En su Chrome: abrir el vídeo, «Mostrar transcripción», copiar las líneas como `m:ss~texto` y añadirlas arriba en `subtitulos.txt` con su `@@<id>`. Leerlo entero una vez y apuntar en `arreglos.txt` lo que esté mal (nombres, cifras). Si no se puede, el vídeo sigue funcionando: solo no sale al buscar por frases (el generador avisa).

## Correcciones que tocan una cifra (el subtítulo la oye mal)
| Vídeo | Subtítulo | Queda | Por qué |
|---|---|---|---|
| Padres (20/12) | 145.000 europeos | 45.000 | Su teleprompter y el estudio (SHARE, más de 45.000) |
| Cuatro pruebas | 100.000 bomberos | 1.100 | Yang 2019: 1.104 bomberos |
| 10 píldoras (29/12) | 100.000 bomberos | 1.104 | Lo corrige él en pantalla y en la descripción del vídeo |
| 10 píldoras (29/12) | omega 3, «en nada para prevenir infartos» | se deja y se añade su corrección entre corchetes | Lo corrige él en pantalla: bajaron un 28 %, como resultado secundario |
| Suplementos (2.ª parte) | 100 pacientes | 1.500 | GAIT (Clegg 2006): 1.583 |
| Hospital | 1700 mayores | 1.600 | LIFE (Pahor 2014): 1.635 |
| Proteína | 13 personas | 1.300 | Devries 2018: 1.358 |
| Miostatina | del 13 al 15 % | del 30 al 15 % | Lo dice un minuto antes en el mismo vídeo |
| Alcohol | 1 entre 100.000 | 1 entre 1.000 | Su artículo y el estudio |
| Cafeína | más de 30.000 personas | más de 380.000 | Kim 2021: 386.258 |
| Obesidad | 125 y 400 minutos | 225 y 420 | ACSM: 225-420 min/semana |
| Hospital | personas de 77 años | 67 | Kortebein 2008: 67 de media |
| Diabetes | reduce la sensibilidad a la insulina | mejora | En el resto del vídeo dice que mejora |
