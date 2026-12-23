"""U9, pp. 102-103: one more window pane in the middle of pano-u9-viral.jpg, so that people, laptop and boxes fit in the strip."""
import cv2, numpy as np
im = cv2.imread('foto/pano-u9-viral.jpg').astype(np.float32); h = im.shape[0]
L, R = 757, 1008                                             # glass of the centre pane
base = im[:, L:R].copy()
d = cv2.resize(im[:, 1036:1282], (R - L, h), interpolation=cv2.INTER_CUBIC)[:, ::-1]
a = np.clip((372 - np.arange(h)) / 30 + .5, 0, 1)[:, None, None]
x = d * a + base * (1 - a)
out = np.hstack([im[:, :L], x, im[:, 737:L], im[:, L:]])
cv2.imwrite('foto/pano-u9-viral-ancha.jpg', out.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95]); print(out.shape)
