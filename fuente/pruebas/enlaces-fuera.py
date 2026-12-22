#!/usr/bin/env python3
"""Enlaces a otras webs que ya no existen. Lo ejecuta GitHub los lunes (.github/workflows/vigilar.yml); desde el entorno de Claude no hay salida.
Solo cuenta como roto lo que es seguro: 404 o 410, o que el dominio no exista. Un 403, un 429 o un tiempo agotado suelen ser la puerta cerrada a los robots.
Los DOI se preguntan a la API de doi.org, que responde siempre a los robots. Escribe una linea por enlace roto; nada si todo va bien."""
import collections, concurrent.futures as cf, glob, html, json, os, re, socket, sys, time, urllib.error, urllib.parse, urllib.request
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
FUERA = ('fuerzabasadaenevidencia.com', 'localhost', 'pelayoplcoaching.github.io', 'wa.me', 'api.whatsapp.com', 'x.com', 'twitter.com', 'facebook.com', 'linkedin.com', 'billing.stripe.com', 'buy.stripe.com', 'groot.mailerlite.com')
donde = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(RAIZ, '*.html')) + glob.glob(os.path.join(RAIZ, '*', 'index.html'))):
    for u in re.findall(r'<a\b[^>]*\bhref="(https?://[^"#]+)', open(f, encoding='utf-8').read()):
        u = html.unescape(u); h = urllib.parse.urlsplit(u).hostname or ''
        if not any(h == x or h.endswith('.' + x) for x in FUERA): donde[u].append(os.path.relpath(f, RAIZ))
def pide(u, m='GET'):
    q = urllib.request.Request(u, method=m, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36', 'Accept': '*/*', 'Accept-Language': 'es'})
    with urllib.request.urlopen(q, timeout=25) as r: return r.status, r.read(200000)
def mira(u):
    for i in range(2):
        try:
            m = re.match(r'https?://(?:dx\.)?doi\.org/(.+)', u)
            if m:
                _, t = pide('https://doi.org/api/handles/' + urllib.parse.quote(urllib.parse.unquote(m.group(1)), safe='/:;()._-')); return None if json.loads(t).get('responseCode') == 1 else 'ese DOI no existe'
            m = re.match(r'https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})', u)
            if m: pide('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=' + m.group(1)); return None
            pide(u); return None
        except urllib.error.HTTPError as e:
            if e.code in (404, 410) or (e.code == 400 and 'youtu' in u): r = f'{e.code}'
            else: return None
        except urllib.error.URLError as e:
            r = 'el dominio no existe' if isinstance(e.reason, socket.gaierror) else None
        except Exception: r = None
        if r is None: return None
        time.sleep(4)
    return r
with cf.ThreadPoolExecutor(8) as ex:
    for u, r in zip(donde, ex.map(mira, donde)):
        if r: print(f'- {u} ({r}), en {", ".join(sorted(set(donde[u]))[:4])}')
print(len(donde), 'enlaces mirados', file=sys.stderr)
