"""Encuadre de las panorámicas nuevas (23 dic. 2026): el grupo entero en la página izquierda, ensanchando solo la zona sin personas de la derecha.
También une los dos teléfonos y las dos maletas de la p. 88 en una sola franja."""
import cv2, numpy as np
def warp(src, out, crop_l, a, b, s, wall=0):
    """crop_l px fuera por la izquierda; la zona a-b se ensancha s veces (transición suave); wall px de pared lisa a la derecha."""
    im = cv2.imread(f'foto/{src}.jpg'); H, W = im.shape[:2]
    x = np.arange(W + 1, dtype=float); r = 40.
    f = 1 + (s - 1) * np.clip(np.minimum((x - a) / r, (b - x) / r if b < W else 1), 0, 1)
    X = np.concatenate([[0], np.cumsum(f[:-1])]); n = int(X[-1])
    mx = np.interp(np.arange(n), X, x).astype(np.float32)
    o = cv2.remap(im, np.tile(mx, (H, 1)), np.tile(np.arange(H, dtype=np.float32)[:, None], (1, n)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)[:, crop_l:]
    if wall:
        c = cv2.GaussianBlur(o[:, -10:-3].mean(axis=1, keepdims=True).astype(np.float32), (1, 41), 0)
        g = np.linspace(1, .97, wall, dtype=np.float32)[None, :, None]
        w = c * g + np.random.default_rng(1).normal(0, 1.2, (H, wall, 1)).astype(np.float32)
        o = np.concatenate([o, w.clip(0, 255).astype(np.uint8)], axis=1)
    cv2.imwrite(f'foto/{out}.jpg', o, [cv2.IMWRITE_JPEG_QUALITY, 95]); print(out, o.shape)
warp('pano-u10-cara', 'pano-u10-cara-ancha', 72, 830, 1494, 1.112)
warp('pano-u4-equipo', 'pano-u4-equipo-ancha', 0, 830, 1494, 1.28)
warp('pano-u9-oficina', 'pano-u9-oficina-ancha', 0, 715, 1085, 1.27, 200)
def cut(n, x, y, w, h): return cv2.resize(cv2.imread(f'foto/{n}.jpg')[y:y + h, x:x + w], (1251, 624), interpolation=cv2.INTER_CUBIC)
cv2.imwrite('foto/u8-comparar.jpg', np.concatenate([cut('u8-telefonos', 350, 200, 690, 344), np.full((624, 18, 3), 255, np.uint8), cut('u8-maletas', 330, 170, 840, 419)], axis=1), [cv2.IMWRITE_JPEG_QUALITY, 95])
