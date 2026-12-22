import numpy as np
from PIL import Image
def recorte(ruta, rel=1, llena=0.80):
    """Recorte alrededor del objeto (igual que prepara.py de las guias). rel = ancho/alto."""
    im = Image.open(ruta).convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:40].reshape(-1, 3), a[:, :40].reshape(-1, 3), a[:, -40:].reshape(-1, 3)]), axis=0)
    m = np.abs(a - bg).max(axis=2) > 16
    ys = np.where(m.sum(axis=1) > 6)[0]; xs = np.where(m.sum(axis=0) > 6)[0]
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + (y1 - y0) * 0.02
    w = max((x1 - x0) / llena, (y1 - y0) / llena * rel); h = w / rel
    w = min(w, max(W, H * rel)); h = w / rel
    caja = [int(round(cx - w / 2)), int(round(cy - h / 2)), int(round(cx + w / 2)), int(round(cy + h / 2))]
    lienzo = Image.new('RGB', (caja[2] - caja[0], caja[3] - caja[1]), tuple(int(round(v)) for v in bg))
    ox, oy = max(0, caja[0]), max(0, caja[1]); trozo = im.crop((ox, oy, min(W, caja[2]), min(H, caja[3])))
    lienzo.paste(trozo, (ox - caja[0], oy - caja[1])); return lienzo, tuple(int(round(v)) for v in bg)
