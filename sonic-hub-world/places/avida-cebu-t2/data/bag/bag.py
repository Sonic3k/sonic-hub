"""The carrier bag on his desk, out of IMG_4538: laid flat on the upright plane through the bag's middle. Its outline, the hole of its handles and the edge of its mouth are read off
the picture; what is broad in it (the things in the bag, behind it, its own shade) is taken off, what is left is the film's creases: where it is folded it is denser and white, where it
is smooth one sees through it. How dense the smooth film is: from its two sides, which stand before the black of the stand and before the curtain.

    python3 bag.py <folder with the photographs> <cams.json>     → ../../world/bag.webp, 250 × 345 mm, a millimetre a pixel, its opacity the film's (life.js lays it by the same lines of sight)

The photographs are not in the repository."""
import json, os, sys
import cv2, numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); X0, Y0, Z, W, H = 2.745, 0.563, 1.50, 250, 345                 # (the plane: its left edge, its foot, how far from the window; millimetres)
OUTLINE = [(60, 826), (18, 800), (10, 720), (12, 560), (30, 400), (58, 280), (84, 130), (108, 50), (138, 20), (190, 17), (252, 42), (302, 88), (338, 150), (372, 213), (424, 310), (474, 400), (514, 470), (543, 560), (571, 650), (582, 720), (580, 800), (540, 826)]
HOLE = [(172, 47), (152, 100), (142, 150), (156, 190), (180, 205), (225, 189), (254, 186), (268, 150), (264, 124), (224, 84)]; MOUTH = [(150, 212), (245, 196), (352, 230), (412, 470), (330, 525), (118, 500), (112, 360)]; HEAP = [(118, 500), (330, 525), (412, 470), (540, 560), (570, 690), (430, 660), (180, 665), (14, 690), (14, 560)]; BOX = [(180, 665), (512, 655), (512, 800), (180, 800)]          # (HEAP: where it lies crumpled in several layers; BOX: where it is drawn tight over the box)
turn = lambda q: (lambda x, y, z, s: np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * s), 2 * (x * z + y * s)], [2 * (x * y + z * s), 1 - 2 * (x * x + z * z), 2 * (y * z - x * s)], [2 * (x * z - y * s), 2 * (y * z + x * s), 1 - 2 * (x * x + y * y)]]))(*q)

if __name__ == '__main__':
    c = json.load(open(sys.argv[2]))['IMG_4538']; im = cv2.imread(os.path.join(sys.argv[1], 'IMG_4538.jpg')); h, w = im.shape[:2]; f = h / 2 / np.tan(np.radians(c['fov'] / 2)); print('the camera stood at', [round(v, 3) for v in c['pos']])
    X, Y = np.meshgrid(X0 + (np.arange(W) + .5) / 1000, Y0 + (H - np.arange(H) - .5) / 1000); d = (np.stack([X, Y, np.full_like(X, Z)], -1) - c['pos']) @ turn(c['quat']); x, y = d[..., 0] / -d[..., 2], -d[..., 1] / -d[..., 2]; g = 1 + c.get('kd', 0) * (x * x + y * y)
    q = cv2.remap(im, (w / 2 + f * x * g - .5).astype(np.float32), (h / 2 + f * y * g - .5).astype(np.float32), cv2.INTER_LANCZOS4).astype(np.float32) / 255; L = q @ np.array([.2, .5, .3], np.float32)
    broad = cv2.bilateralFilter(cv2.GaussianBlur(L, (0, 0), 3), -1, .25, 9); fine = L - .5 * broad - .5 * cv2.GaussianBlur(L, (0, 0), 9); fine = np.where(fine > 0, fine, fine * .45)
    # (letters and leads seen through it are not its creases: less of what is there; a soft end all round)
    keep = np.ones_like(L); mm = lambda x0, x1, y0, y1: np.s_[int(H - (y1 - Y0) * 1000):int(H - (y0 - Y0) * 1000), int((x0 - X0) * 1000):int((x1 - X0) * 1000)]; keep[mm(2.81, 2.975, .565, .634)] = .15; keep[mm(2.79, 2.905, .682, .724)] = .4; keep = cv2.GaussianBlur(keep, (0, 0), 4); fine = cv2.GaussianBlur(fine, (0, 0), .7) * keep
    area = lambda pts, blur=.8: cv2.GaussianBlur(cv2.resize(cv2.fillPoly(np.zeros((H * 4, W * 4), np.uint8), [np.round(np.array(pts) / 2.4 * 4).astype(int)], 255, cv2.LINE_AA), (W, H), interpolation=cv2.INTER_AREA), (0, 0), blur) / 255.   # (points as read off the plane drawn 2.4 times as large)
    whole, hole, mouth, heap, box = area(OUTLINE), area(HOLE), area(MOUTH, 3), area(HEAP, 5), area(BOX, 5)
    a = np.clip(.5 - .2 * mouth + .14 * heap - .26 * box + 3 * np.maximum(fine, 0) + 1.0 * np.maximum(-fine, 0), .2, .95) * whole * (1 - hole); v = np.clip(.84 + 2 * fine, .5, 1); print('opacity', a[whole > .9].mean().round(3), np.percentile(a[whole > .9], [5, 50, 95, 99]).round(2))
    out = np.dstack([v * .985, v * .99, v, a]); Image.fromarray(np.round(out * 255).astype(np.uint8), 'RGBA').save(os.path.join(HERE, '..', '..', 'world', 'bag.webp'), quality=84, alpha_quality=84, method=6, exact=False)
    if len(sys.argv) > 3: cv2.imwrite(sys.argv[3], cv2.resize(np.hstack([np.round(L * 255).astype(np.uint8), np.round(a * 255).astype(np.uint8)]), None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC))
