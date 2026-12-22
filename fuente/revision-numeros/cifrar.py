#!/usr/bin/env python3
"""Cierra un número de la Revisión para el archivo de suscriptores.
  python3 fuente/revision-numeros/cifrar.py <privado.json> <claves.json>
El JSON del número (mismo formato que 0.json) y las claves se guardan FUERA de este repositorio, que es público: están en el proyecto de Claude
(«claude/revision-archivo-privado.md»). Escribe aquí <n>.cif (cifrado, AES-GCM) y <n>.pub.json (solo mes, temas y revistas), y el enlace para el correo.
La clave de cada número abre ese y todos los anteriores. El generador copia los .cif; no hace falta nada más."""
import base64, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(AQUI, 'ficha.py'), encoding='utf-8').read())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
def b(x): return base64.urlsafe_b64encode(x).decode().rstrip('=')
d = json.load(open(sys.argv[1], encoding='utf-8')); n = d['n']; assert n >= 1, 'el número 0 es abierto'
K = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
assert n == 1 or str(n - 1) in K, f'falta la clave del número {n - 1}'
if str(n) not in K: K[str(n)] = b(os.urandom(16)); json.dump(K, open(sys.argv[2], 'w'), indent=1)
carga = {'n': n, 'mes': d['mes'], 'k': K.get(str(n - 1)), 'fichas': rv_numero(d), 'tarjetas': ''.join(rv_tarjeta(n, i, f, f'#n{n}-f{i}') for i, f in enumerate(d['fichas'], 1))}
iv = os.urandom(12); c = AESGCM(base64.urlsafe_b64decode(K[str(n)] + '==')).encrypt(iv, json.dumps(carga, ensure_ascii=False).encode(), None)
open(os.path.join(AQUI, f'{n}.cif'), 'wb').write(iv + c)
json.dump({'n': n, 'mes': d['mes'], 'fecha': d['fecha'], 'temas': [[f['tema'], f['fuente'].split(' · ')[0]] for f in d['fichas']]}, open(os.path.join(AQUI, f'{n}.pub.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'número {n}: {len(c) // 1024} KB cifrados. Enlace para el correo:'); print(f'https://fuerzabasadaenevidencia.com/revision-archivo.html#clave={n}.{K[str(n)]}')
