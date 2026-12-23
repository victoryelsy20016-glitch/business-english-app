import cv2, numpy as np
def ensancha(im, zonas):
    """Ensancha zonas vacías de una foto: (a, b, px que se añaden)."""
    H, W = im.shape[:2]; f = np.ones(W)
    for a, b, add in zonas:
        t = np.sin(np.linspace(0, np.pi, b - a)) ** .5; f[a:b] += t * add / t.sum()
    X = np.concatenate([[0], np.cumsum(f)]); n = int(round(X[-1]))
    mx = np.interp(np.arange(n), X, np.arange(W + 1)).astype(np.float32)
    return cv2.remap(im, np.tile(mx, (H, 1)), np.tile(np.arange(H, dtype=np.float32)[:, None], (1, n)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
