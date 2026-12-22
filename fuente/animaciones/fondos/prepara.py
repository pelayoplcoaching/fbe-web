# prepara.py <carpeta con anim-<escena>-v.png y -h.png>: deja los fondos de las animaciones listos (1080 x 1920 y 1920 x 1080, WebP).
# El suelo de la imagen se sube hasta quedar justo por debajo de los pies de la figura; lo que falta abajo sale de alargar el suelo liso,
# poco a poco, sin tocar los objetos. Escribe HOR a mano (fila donde empieza el suelo en el PNG) si la medida automatica falla.
import cv2, glob, numpy as np, os, sys
HOR = {}
for f in sorted(glob.glob(sys.argv[1] + '/anim-*-[vh].png')):
    n = os.path.basename(f)[:-4]; v = n.endswith('-v'); im = cv2.imread(f); h, w = im.shape[:2]; g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    W, H, yd, ob = (1080, 1920, 1385, 130) if v else (1920, 1080, 890, 40); s = W / w
    a, b = (.4, .65) if v else (.45, .65); r = cv2.GaussianBlur(g[:, int(w * a):int(w * b)].mean(1).reshape(-1, 1).astype(np.float32), (1, 9), 0).ravel(); k = int(h * .66); yh = HOR.get(n) or k + int(np.argmax(np.diff(r)[k:int(h * .93)]))
    y = np.arange(H, dtype=np.float32); sy = yh + (y - yd) / s; y1 = yd + ob; s0 = yh + ob / s; L = H - y1; A = h - 1.5 - s0; u = (y[y1:] - y1) / L; sy[y1:] = s0 + L / s * u + (A - L / s) * u * u
    my = np.repeat(np.clip(sy, 0, h - 1)[:, None], W, 1).astype(np.float32); mx = np.repeat((np.arange(W, dtype=np.float32) / s)[None], H, 0)
    o = cv2.remap(im, mx, my, cv2.INTER_CUBIC); cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.webp'), o, [cv2.IMWRITE_WEBP_QUALITY, 86]); print(n, yh, bool(np.all(np.diff(sy) > 0)))
