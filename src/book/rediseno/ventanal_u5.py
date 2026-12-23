"""U5, pp. 58-59 (idea de Víctor, 23 dic. 2026): the plain wall behind Leo becomes more of the same window. In: pano-u5-wifi-ancha.jpg"""
import cv2, numpy as np
im = cv2.imread('foto/pano-u5-wifi-ancha.jpg').astype(np.float32)
Y0, Y1, H = 168, 466, 355                      # glass top / bottom, handrail (= horizon)
def pane(x0, x1, w, z, flip):
    """City from another pane, zoomed around the handrail so that the horizon stays in line."""
    s = im[Y0:Y1, x0:x1]
    M = np.float32([[w / (x1 - x0), 0, 0], [0, z, (H - Y0) * (1 - z)]])
    o = cv2.warpAffine(s, M, (w, Y1 - Y0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return o[:, ::-1].copy() if flip else o
ref = cv2.GaussianBlur(im[Y0:Y1, 457:520].mean(1, keepdims=True), (1, 31), 0)
def tone(p, shade):
    low = cv2.GaussianBlur(p, (0, 0), 45)
    row = cv2.GaussianBlur(p.mean(1, keepdims=True), (1, 31), 0)
    n = H - Y0 - 22
    a = np.clip((n - np.arange(p.shape[0])) / 26 + .5, 0, 1)[:, None, None]          # 1 in the sky, 0 in the city
    sky = p - (low - low.mean(1, keepdims=True)) * .75 + (ref - row)
    return (sky * a + p * (1 - a)) * shade
W, T = 443, 128                                # new area, far mullion
out = im.copy()
out[Y0:Y1, T + 14:W] = tone(pane(790, 1052, W - T - 14, 1.15, True), 1)
out[Y0:Y1, 0:T] = tone(pane(654, 742, T, 1.42, True), .99)
out[Y0:Y1, T:T + 14] = im[Y0:Y1, 743:757]
out[H - 2:H + 3, 0:T] = im[H - 2:H + 3, 900:900 + T]; out[H - 2:H + 3, T + 14:W] = im[H - 2:H + 3, 760:760 + W - T - 14]
cv2.imwrite('foto/pano-u5-ventanal.jpg', np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
