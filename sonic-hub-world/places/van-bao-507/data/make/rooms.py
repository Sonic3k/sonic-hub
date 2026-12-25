"""python3 rooms.py : what a pane of glass lets one see of the room behind it, drawn (no photograph in it): officeroom, the empty glazed ground floor of the office at the corner of lane 260 with its lamps let into the ceiling (as the street pictures of 2018 show it);
litrooms, six rooms of homes for the windows that are lit in the evening (refit.py: evening): a tube on the wall or a bulb, a curtain, a wardrobe, a calendar's shape. Soft, as through dust and gauze."""
import numpy as np, cv2, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); r = np.random.default_rng(5)
def poly(im, p, c): cv2.fillPoly(im, [np.round(np.array(p, float) * 8).astype(np.int32)], c, cv2.LINE_AA, 3)
def shade(im, m): return np.clip(im.astype(np.float32) * m[..., None], 0, 255).astype(np.uint8)
def office(w=1024, h=592):
    im = np.zeros((h, w, 3), np.uint8); im[:] = (176, 184, 186)[::-1]; vx, vy = w * .47, h * .56; f = lambda x, y, t: (vx + (x - vx) * t, vy + (y - vy) * t)      # one point it all runs to; the far wall at .52
    b = .52; C = [f(0, 0, b), f(w, 0, b), f(w, h, b), f(0, h, b)]; poly(im, [(0, 0), (w, 0), C[1], C[0]], (196, 200, 199)); poly(im, [(0, h), C[3], C[2], (w, h)], (132, 128, 120)); poly(im, [(0, 0), C[0], C[3], (0, h)], (168, 172, 171)); poly(im, [(w, 0), (w, h), C[2], C[1]], (158, 163, 163)); poly(im, C, (187, 190, 186))
    for t0, t1 in ((.60, .66), (.74, .82), (.92, 1.02)):          # lamps let into the ceiling, three rows of three
        for x in (.14, .47, .80): poly(im, [f(w * x, 0, t0), f(w * (x + .11), 0, t0), f(w * (x + .11), 0, t1), f(w * x, 0, t1)], (250, 252, 250))
    for x, t in ((.27, .66), (.74, .72)): a, c = f(w * x, 0, t), f(w * x, h, t); poly(im, [a, (a[0] + 34 * t, a[1]), (c[0] + 34 * t, c[1]), c], (205, 206, 200)); poly(im, [(a[0] + 34 * t, a[1]), (a[0] + 46 * t, a[1]), (c[0] + 46 * t, c[1]), (c[0] + 34 * t, c[1])], (150, 152, 149))
    a, c = f(w * .52, h * .22, b), f(w * .62, h, b); poly(im, [a, (c[0], a[1]), c, (a[0], c[1])], (112, 108, 100)); poly(im, [f(w * .02, h * .70, .97), f(w * .20, h * .70, .8), f(w * .20, h * .98, .8), f(w * .02, h * .98, .97)], (122, 104, 82))      # a door at the back, a counter
    im = cv2.GaussianBlur(im, (0, 0), 3.2); y, x = np.mgrid[0:h, 0:w]; m = .80 + .22 * (1 - y / h) + .05 * np.sin(x / w * 9 + 1) ; im = shade(im, m)
    g = np.zeros((h, w), np.float32); [cv2.fillPoly(g, [np.array([(int(w * a), 0), (int(w * (a + d)), 0), (int(w * (a + d - .30)), h), (int(w * (a - .30)), h)], np.int32)], v) for a, d, v in ((.34, .10, .10), (.50, .04, .07), (.98, .16, .10))]; g = cv2.GaussianBlur(g, (0, 0), 14); im = np.clip(im + g[..., None] * np.array([215, 225, 230]), 0, 255)      # the street's light across it
    return im.astype(np.uint8)
def room(i, n=256):
    warm = i % 3 == 2; wall = [(222, 218, 196), (206, 216, 206), (224, 196, 150), (214, 208, 214), (196, 212, 220), (228, 204, 160)][i]; im = np.zeros((n, n, 3), np.uint8); im[:] = wall; poly(im, [(0, 0), (n, 0), (n * .86, n * .24), (n * .14, n * .24)], tuple(min(255, int(v * 1.1)) for v in wall)); y, x = np.mgrid[0:n, 0:n] / n
    if i in (0, 4): poly(im, [(n * .60, n * .42), (n * .90, n * .42), (n * .90, n), (n * .60, n)], (92, 62, 44)); poly(im, [(n * .745, n * .44), (n * .755, n * .44), (n * .755, n), (n * .745, n)], (56, 38, 28))
    if i in (1, 5): poly(im, [(n * .16, n * .40), (n * .34, n * .40), (n * .34, n * .70), (n * .16, n * .70)], (188, 92, 74)); poly(im, [(n * .5, n * .78), (n, n * .74), (n, n), (n * .5, n)], (96, 78, 70))
    if i == 3: [poly(im, [(n * .1, n * (.45 + q * .16)), (n * .55, n * (.45 + q * .16)), (n * .55, n * (.47 + q * .16)), (n * .1, n * (.47 + q * .16))], (110, 92, 78)) for q in range(3)]; [poly(im, [(n * (.13 + q * .07), n * (.45 + (q % 3) * .16)), (n * (.17 + q * .07), n * (.45 + (q % 3) * .16)), (n * (.17 + q * .07), n * (.36 + (q % 3) * .16)), (n * (.13 + q * .07), n * (.36 + (q % 3) * .16))], tuple(int(v) for v in r.integers(60, 200, 3))) for q in range(6)]
    lx, ly = ((.36, .28), (.62, .27), (.5, .20), (.55, .27), (.40, .28), (.48, .18))[i]; m = .34 + .80 * np.exp(-((x - lx) ** 2 * 1.6 + (y - ly) ** 2 * 2.2) / .10) + .12 * (1 - y); im = shade(im, m)
    if warm: cv2.circle(im, (int(n * lx), int(n * ly)), 9, (255, 244, 214), -1, cv2.LINE_AA)
    else: poly(im, [(n * (lx - .17), n * (ly - .012)), (n * (lx + .17), n * (ly - .012)), (n * (lx + .17), n * (ly + .014)), (n * (lx - .17), n * (ly + .014))], (252, 255, 255))
    im = cv2.GaussianBlur(im, (0, 0), 3.0).astype(np.float32); c = np.array([(214, 196, 160), (190, 200, 210), (206, 160, 120), (170, 190, 170), (220, 214, 200), (200, 170, 170)][i], np.float32)
    for a, b in (((0, .20), (.86, 1)), ((0, .46), None), ((.0, .14), (.80, 1)), (None, (.55, 1)), ((0, .10), (.90, 1)), ((0, .30), (.72, 1)))[i:i + 1][0:1] and [q for q in (((0, .20), (.86, 1)), ((0, .46), None), ((.0, .14), (.80, 1)), (None, (.55, 1)), ((0, .10), (.90, 1)), ((0, .30), (.72, 1)))[i] if q]:      # drawn curtains, their folds lit through
        k = (x >= a) & (x <= b); fold = .62 + .16 * np.sin(x * 95 + i) + .08 * np.sin(x * 41 + 2 * i); im[k] = (c * (fold * (.55 + .5 * np.exp(-((x - lx) ** 2 + (y - ly) ** 2) / .25)))[..., None])[k]
    return np.clip(cv2.GaussianBlur(im, (0, 0), 1.6), 0, 255).astype(np.uint8)
if __name__ == '__main__':
    o = office(); cv2.imwrite(T + '/officeroom.webp', cv2.resize(o, (512, 296), interpolation=cv2.INTER_AREA)[:, :, ::-1], [cv2.IMWRITE_WEBP_QUALITY, 90]); a = np.vstack([np.hstack([room(i) for i in range(3)]), np.hstack([room(i) for i in range(3, 6)])]); cv2.imwrite(T + '/litrooms.webp', cv2.resize(a, (576, 384), interpolation=cv2.INTER_AREA)[:, :, ::-1], [cv2.IMWRITE_WEBP_QUALITY, 90]); cv2.imwrite('/tmp/rooms.jpg', np.vstack([cv2.resize(o, (768, 444))[:, :, ::-1], a[:, :, ::-1]]))
