"""Encuadre de las panorámicas nuevas (23 dic. 2026): el grupo entero en la página izquierda, ensanchando solo la zona sin personas de la derecha.
También la foto de los teléfonos y las maletas (pp. 88-89)."""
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
def warpz(src, out, zonas):
    """Ensancha varias zonas vacías: (a, b, px que se añaden)."""
    im = cv2.imread(f'foto/{src}.jpg'); H, W = im.shape[:2]; f = np.ones(W)
    for a, b, add in zonas:
        t = np.sin(np.linspace(0, np.pi, b - a)) ** .5; f[a:b] += t * add / t.sum()
    X = np.concatenate([[0], np.cumsum(f)]); n = int(round(X[-1]))
    mx = np.interp(np.arange(n), X, np.arange(W + 1)).astype(np.float32)
    o = cv2.remap(im, np.tile(mx, (H, 1)), np.tile(np.arange(H, dtype=np.float32)[:, None], (1, n)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    cv2.imwrite(f'foto/{out}.jpg', o, [cv2.IMWRITE_JPEG_QUALITY, 95]); print(out, o.shape)
warpz('pano-u8-banco', 'pano-u8-banco-ancha', [(45, 138, 262), (505, 945, 345), (1385, 1470, 240)])   # pp. 88-89
warpz('pano-u12-brindis', 'pano-u12-brindis-ancha', [(1050, 1180, 120), (1285, 1400, 70), (1510, 1650, 100)])   # pp. 136-137
