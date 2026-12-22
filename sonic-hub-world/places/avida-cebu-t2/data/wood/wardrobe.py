"""The wood of his wardrobe, out of his own pictures of the first evening (IMG_4521, IMG_4522, IMG_4523, IMG_4526, IMG_4527): each laid back on the wardrobe's front and on
its kitchenette side by its camera, what stands before it left out (the handles, the counter with its hanging leaf, the folded chair), the light taken off it (all that is broad),
the five laid on one another by the lines of the wood (they agree to half a millimetre), the finest lines from IMG_4523, which looks at the doors most squarely. What none
of them shows — the drawers' ends behind the hanging leaf, the side below the counter — is its neighbour turned round (GUESSED), and so are the pores.

    python3 wardrobe.py <folder with the photographs> <cams.json>     → ../../world/wardrobe.webp: the front (from the kitchenette's side to the bed's), then the side
                                                                        (from its back to the front); 1.25 mm a pixel

The photographs are not in the repository. Its colour is what five pictures by day and in the evening agree on once each has its own white balance (EVIDENCE.md)."""
import json, os, sys
import cv2, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf

HERE = os.path.dirname(os.path.abspath(__file__)); Y = np.array([.2, .5, .3]); H, FRONT, SIDE = 1.785, .784, .433; Z1, LEAN = 3.284, .0125          # (metres; how much it leans, sideways, a metre of height: cheap boards)
BLOCKS = [(.587, 1.785), (.353, .587), (.118, .353)]; MEAN = np.array([.0212, .0423, .0648])                        # the doors, the two drawers: each its own board · blue, green, red
row = lambda y: int(round((H - y) * 1000)); lin = lambda v: np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)


def turn(q): x, y, z, s = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * s), 2 * (x * z + y * s)], [2 * (x * y + z * s), 1 - 2 * (x * x + z * z), 2 * (y * z - x * s)], [2 * (x * z - y * s), 2 * (y * z + x * s), 1 - 2 * (x * x + y * y)]])


def take(n, P):
    """picture n at the points P: its light, and where it has any"""
    c = CAMS['IMG_' + n]; im = cv2.imread(os.path.join(PHOTOS, f'IMG_{n}.jpg')); h, w = im.shape[:2]; f = h / 2 / np.tan(np.radians(c['fov'] / 2)); d = (P - c['pos']) @ turn(c['quat']); x, y = d[..., 0] / -d[..., 2], -d[..., 1] / -d[..., 2]; g = 1 + c.get('kd', 0) * (x * x + y * y)
    u, v = (w / 2 + f * x * g - .5).astype(np.float32), (h / 2 + f * y * g - .5).astype(np.float32); return lin(cv2.remap(im, u, v, cv2.INTER_CUBIC).astype(np.float32) / 255), (u > 3) & (v > 3) & (u < w - 4) & (v < h - 4)


def soft(a, w, s, mode='reflect'):
    """smoothed, what is masked left out; and how much there was"""
    d = gf(w.astype(np.float32), s, mode=mode); return np.stack([gf(a[..., c] * w, s, mode=mode) for c in range(a.shape[-1])], -1) / np.maximum(d, 1e-5)[..., None], d


def board(a, w, fine, twin):
    """a board's whole figure from the parts of it that can be seen: smoothed along the grain, what is hidden taken from above and below it, and where a whole strip is hidden from its `twin`"""
    out, d = np.zeros_like(a), np.zeros(a.shape[:2], np.float32)
    for s in (9, 40, 140, 500): q, g = soft(a, w, (s, .6), 'nearest'); t = np.clip(g / .35, 0, 1) * (1 - d); out += q * t[..., None]; d += t
    for x in np.flatnonzero((d < .6).mean(0) > .5): out[:, x], d[:, x] = out[:, twin(x)], d[:, twin(x)]
    out = np.where((d > .05)[..., None], out / np.maximum(d, .05)[..., None], 0) + (0 if fine is None else fine); lo = gf(out, (90, 70, 0), mode='nearest'); out -= lo - lo.mean(0, keepdims=True)          # (what is broad and changes along the grain is light, not wood)
    return out - out.mean((0, 1), keepdims=True)


def front():
    nu, ny = 784, 1785; u, yy = (np.arange(nu) + .5) / 1000, (ny - .5 - np.arange(ny)) / 1000; YY = np.repeat(yy[:, None], nu, 1); Z = Z1 - u[None] - LEAN * (YY - .9); P = np.stack([.5925 + .0135 * (3.25 - Z) + .01 * (YY - 1.2), YY, Z], -1); L, M = {}, {}
    for n in ('4527', '4523', '4521', '4522', '4526'):
        I, ok = take(n, P); m = ok.copy()
        def off(a, b, ya, yb): m[max(0, row(yb)):row(ya), a:b] = False
        if n == '4523':          # (the chair before the drawers, the counter's shade; the black wedge between the doors; the bows)
            off(0, nu, 0, .72); off(0, 14, 0, H); off(0, 75, 0, 1.); off(742, nu, 0, H); m[:row(1.775)] = False; off(332, 472, 1.33, 1.5)
            for y in range(ny): m[y, 386:400 + int(max(0, (yy[y] - .6) / 1.18) * 30)] = False
        else:
            off(0, 262 if n == '4521' else 226, 0, .93); off(0, 20, 0, H); off(742, nu, 0, 1.06); off(770, nu, 0, H); off(0, nu, 0, .135); m[:row(1.768)] = False; off(338, 440, 1.34, 1.49); m[row(1.78):row(.58), 388:398] = False
            for y in (.47, .24): off(262, 446, y - .06, y + .026)
            for y, k in ((.587, .012), (.353, .009)): off(0, nu, y - k, y + k)
            if n == '4526': m &= cv2.erode(ok.astype(np.uint8), np.ones((1, 41), np.uint8)).astype(bool)
        l = np.log(np.maximum(I, 2e-4)); out = np.zeros_like(l)
        for ya, yb in BLOCKS:
            s = slice(row(yb), row(ya))
            if m[s].sum() > 500: out[s] = l[s] - soft(l[s], m[s], (160, 110))[0]
        L[n], M[n] = out, m
    # all of them on the first, by their lines: how far each is off, smooth over the front
    lines = lambda n: (lambda a, w: gf(a * w, (18, 1.3)) / np.maximum(gf(w, (18, 1.3)), 1e-3) - gf(a * w, (18, 9)) / np.maximum(gf(w, (18, 9)), 1e-3))(L[n] @ Y, M[n].astype(np.float32)); base = lines('4527'); W = {'4527': (L['4527'], M['4527'])}; yg, ug = np.mgrid[0:ny, 0:nu].astype(np.float32)
    for n in L:
        if n == '4527': continue
        q, pts = lines(n), []
        for ya, yb in BLOCKS:
            for r in range(row(yb), row(ya), 70):
                s = slice(r, min(r + 70, row(ya)))
                for a, b in ((14, 215), (120, 390), (400, 600), (560, 770)):
                    if (M[n][s, a:b] & M['4527'][s, a:b]).mean() < .55: continue
                    best = []
                    for d in range(-16, 17): lo, hi = max(0, a + d), min(nu, b + d); w = (M[n][s, lo:hi] & M['4527'][s, lo - d:hi - d]).astype(np.float32); x, y = q[s, lo:hi], base[s, lo - d:hi - d]; best.append(((x * y * w).sum() / np.sqrt((x * x * w).sum() * (y * y * w).sum() + 1e-9), d))
                    c, d = max(best)
                    if c > .5: pts.append((r + 35, (a + b) / 2, d, c))
        p = np.array(pts); form = lambda y, u: np.stack([np.ones_like(y), u, y, u * y, u * u, y * y], -1); A = form((p[:, 0] - 900) / 900, (p[:, 1] - 392) / 392); w = p[:, 3].copy()
        for _ in range(15): x = np.linalg.lstsq(A * w[:, None], p[:, 2] * w, rcond=None)[0]; e = np.abs(A @ x - p[:, 2]); w = p[:, 3] / np.sqrt(1 + (e / 1.5) ** 2)
        s = (form((yg - 900) / 900, (ug - 392) / 392) @ x).astype(np.float32); lay = lambda a, how: cv2.remap(a.astype(np.float32), ug + s, yg, how, borderMode=cv2.BORDER_REPLICATE); W[n] = lay(L[n], cv2.INTER_CUBIC), lay(M[n], cv2.INTER_LINEAR) > .98; print(n, len(p), 'places, left over %.2f mm' % np.median(e))
    num = den = 0; edge = lambda m: np.clip((gf(m.astype(np.float32), 8) - .5) * 2, 0, 1) * m
    for n, k in (('4527', 1.), ('4521', .8), ('4522', .8), ('4526', .9)): f = edge(W[n][1]) * k; num, den = num + W[n][0] * f[..., None], den + f
    broad, seen = num / np.maximum(den, 1e-4)[..., None], den > .15; a, m = W['4523']; fine = gf(np.where(m[..., None], a - soft(a, m, (10, 5))[0], 0), (14, .6, 0)) * (edge(m) * .9)[..., None]; out = np.zeros((ny, nu, 3), np.float32)
    for ya, yb in BLOCKS:
        s = slice(row(yb), row(ya))
        if ya > .5:
            for a0, b0 in ((0, 392), (392, nu)): c = slice(a0, b0); out[s, c] = board(broad[s, c], seen[s, c], fine[s, c], lambda x, w=b0 - a0: max(0, min(w - 1, 60 - x if x < 30 else 2 * (w - 34) - x)))
        else: out[s] = board(broad[s], seen[s], None, lambda x: max(0, min(nu - 1, 500 - x if x < 250 else 1480 - x)))
    return out


def side():
    nu, ny = 442, 1000; YY = np.repeat((H - (np.arange(ny) + .5) / 1000)[:, None], nu, 1); P = np.stack([.15 + np.repeat(((np.arange(nu) + .5) / 1000)[None], ny, 0), YY, Z1 - LEAN * (YY - .9)], -1); (a, _), (b, okb) = take('4527', P), take('4521', P); wa = np.ones((ny, nu), bool); wa[:, :26] = wa[800:] = wa[575:625, :42] = False
    wb = okb & cv2.erode(okb.astype(np.uint8), np.ones((1, 31), np.uint8)).astype(bool); wb[800:] = False; flat = lambda I, w: (lambda l: l - soft(l, w, (150, 90))[0])(np.log(np.maximum(I, 2e-4))); q, q2 = flat(a, wa), flat(b, wb)
    s = board(np.where(wb[..., None], (q + q2 * .8) / 1.8, q), wa, None, lambda x: min(nu - 1, 54 - x if x < 27 else x))[:800, 9:442]; return np.concatenate([s, s[::-1], s])[:1785]


if __name__ == '__main__':
    PHOTOS, CAMS = sys.argv[1], json.load(open(sys.argv[2])); c = np.exp(np.hstack([front(), side()])); L = cv2.resize(c / c.mean((0, 1), keepdims=True) * MEAN, (974, 1428), interpolation=cv2.INTER_AREA)
    R = np.random.default_rng(5); n1, n2 = [(lambda n: n / n.std())(gf(R.standard_normal(L.shape[:2]), s)) for s in ((22, .35), (9, .3))]; L = L * np.exp(.045 * n1 - .16 * np.clip(n2 - 1.7, 0, 1.2) + .02 * n2)[..., None]          # its pores
    s = np.where(L <= .0031308, L * 12.92, 1.055 * np.maximum(L, 1e-6) ** (1 / 2.4) - .055); f = os.path.join(HERE, '..', '..', 'world', 'wardrobe.webp'); Image.fromarray(np.clip(s * 255 + .5, 0, 255).astype(np.uint8)[..., ::-1]).save(f, quality=84, method=6); print(os.path.getsize(f) // 1024, 'KB')
