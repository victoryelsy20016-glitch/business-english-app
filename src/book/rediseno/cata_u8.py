"""U8, pp. 92-93 (23 dic. 2026; idea de Víctor): mesa más corta y las dos parejas más cerca. Quita una hoja de ventana entera del centro
(la unión queda detrás del marco y, en la mesa, sobre madera lisa) y ensancha un poco los dos bordes (pared y respaldo de las sillas)."""
import cv2, numpy as np
from encuadres_util import ensancha
im = cv2.imread('foto/pano-u8-cata.jpg'); im = cv2.resize(im, (2000, round(im.shape[0] * 2000 / im.shape[1])), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
H, W = im.shape[:2]; D = 366
C, F = 641, 5             # corte en el marco de la ventana
CM, FM = 850, 90          # corte en la mesa y todo lo que hay debajo
x = np.arange(W - D, dtype=np.float32)
A, B = im[:, :W - D], im[:, D:]
def m(c, f): return np.clip((x - c + f) / (2 * f), 0, 1)
a = np.where(np.arange(H)[:, None] < 588, m(C, F)[None], m(CM, FM)[None])[:, :, None]
o = (A * (1 - a) + B * a).clip(0, 255).astype(np.uint8)
n = o.shape[1]
o = ensancha(o, [(0, 80, 100), (n - 60, n, 100)])
cv2.imwrite('foto/pano-u8-cata-cerca.jpg', o, [cv2.IMWRITE_JPEG_QUALITY, 95]); print(o.shape)
