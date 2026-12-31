"""The trees and palms that stand along his streets, as shapes: each kind grown once (its limbs reach for the air they can have: places/getty-villa/data/trees.py, grow), its leaves carried by boughs' ends painted leaf by leaf, each as light as
the sky over it lets it be. python3 woods.py <folder>: woods.webp (the boughs, 4 by 3 pictures, and their smaller copies), woods.bin (the shapes: engine/world/woods.js reads them).
One unit is the crown's radius, as the tiles give it (engine/plants.js TREE_KINDS, the same order and the same heights: a tree of a square stands where and as high as it did)."""
import os, sys, math, json, gzip, importlib.util, numpy as np, cv2
from scipy.spatial import cKDTree; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('grown', os.path.join(HERE, '../../getty-villa/data/trees.py')); TR = importlib.util.module_from_spec(_s); _s.loader.exec_module(TR)
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9); G = 2.39996
KINDS = ('fig', 'round', 'gum', 'upright', 'cypress', 'flowering', 'pine', 'umbrella', 'lollipop', 'glossy', 'weeping', 'pollard', 'shrub'); PALMS = ('fan', 'queen')
CELL = 512; CELLS = ('small', 'broad', 'glossy', 'gum', 'needle', 'scale', 'feather', 'plum', 'fan', 'plume', 'dead', 'bark'); COLS = 4

# ---- the boughs' ends: a metre or two of a limb with all its twigs, its foot at the picture's foot
def bough(seed, side, sub, leaf, c, kind='bay', gap=.030, spread=.75, wide=.42, droop=.12, stem='#5a4c38', hang=0., gloss=0, thin=1., fold=.30, tip=.93, nod=.0):
    """a limb with twigs to both sides (side of them, sub on each), a leaf every `gap` along them, two and two"""
    r = np.random.default_rng(seed); S, L = [], []; t = np.linspace(0, 1, 14); b = r.normal(0, .035); M = np.stack([b * np.sin(t * 2.6) + .02 * np.sin(t * 7 + r.random() * 6), .01 + (tip - .01) * t, .02 * np.sin(t * 5)], 1); S.append((M, .011, stem)); T = [M]
    for i in range(side):
        f = (i + .6) / side; k = int(np.clip(f * 13 * .93, 0, 12)); p = M[k] + (M[k + 1] - M[k]) * r.random(); s = 1 if i % 2 else -1; a = (.62 + .30 * r.random()) * (1.12 - .55 * f); K = wide * (1.10 - .66 * f ** 1.6) * (.52 + .62 * r.random()) / max(.35, math.sin(a)) * .92; z = r.normal(0, .30); d = np.array([s * math.sin(a), math.cos(a), z]); q = np.linspace(0, 1, 9); P = p + d[None] * K * q[:, None] - np.array([[0, 1, 0]]) * (nod * K * q ** 2)[:, None]; P = P[(np.abs(P[:, 0]) < .47) & (P[:, 1] < .965) & (P[:, 1] > .015)]
        if len(P) < 3: continue
        S.append((P, .0065, stem)); T.append(P)
        for j in range(sub):
            g = (j + .8) / (sub + .5); m = int(np.clip(g * (len(P) - 1), 0, len(P) - 2)); u = P[m]; e = unit(P[m + 1] - P[m]); w = (1 if j % 2 else -1); v = unit(e * .72 + np.cross(e, (0, 0, 1)) * w * .70 + r.normal(0, .16, 3)); K2 = K * (.48 - .24 * g) * (.8 + .4 * r.random()); Q = u + v[None] * K2 * np.linspace(0, 1, 6)[:, None] - np.array([[0, 1, 0]]) * (nod * K2 * np.linspace(0, 1, 6) ** 2)[:, None]; Q = Q[(np.abs(Q[:, 0]) < .475) & (Q[:, 1] < .97) & (Q[:, 1] > .012)]
            if len(Q) > 2: S.append((Q, .0038, stem)); T.append(Q)
    for n, P in enumerate(T):
        long = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); m = max(3, int(long / gap * (thin if n else .55)))
        for p, d, i in TR.along(P, m, .30 if n == 0 else .10):
            for z in (-1, 1):
                s_ = unit(np.cross(d, (0, 0, 1)) + r.normal(0, .55, 3)); e = unit(d * (1 - spread) + s_ * z * spread + r.normal(0, .20, 3) + [0, .06 - hang, 0]); l_ = leaf * (.68 + .50 * r.random()); nn = unit(np.array([0, .72, .60]) + r.normal(0, .46, 3))
                if abs(p[0] + e[0] * l_) < .488 and .008 < p[1] + e[1] * l_ < .988: L.append(dict(p=p + e * .006, d=e, n=nn, l=l_, kind=kind, c=c if not isinstance(c[0], tuple) else c[int(r.random() * len(c))], gloss=gloss, droop=droop + .2 * r.random(), fold=fold + .25 * r.random(), rib=.0022 if leaf > .10 else 0))
    return TR.twigs(CELL, CELL, 2, S, L, seed)
def needles(seed, c=('#171f12', '#3b522b', '#86a05e'), bark='#5a4636'):
    """a pine's bough: twigs to both sides that turn up at their ends, each a brush of long needles leaning the way it grows"""
    r = np.random.default_rng(seed); k = 2; H = CELL * k; im = np.zeros((H, H, 4), np.uint8); C = [TR.C3(q) for q in c]; X = lambda p: (int((H / 2 + p[0] * H) * 16), int((H - 4 - p[1] * (H - 8)) * 16)); wood = lambda P, w, g: cv2.polylines(im, [np.array([X(p) for p in P], np.int32)], False, (*[int(v) for v in TR.C3(bark) * g], 255), w, cv2.LINE_AA, 4)
    t = np.linspace(0, 1, 12); on = lambda f: np.array([.035 * math.sin(f * 3.1), .01 + .76 * f]); stem = np.array([on(f) for f in t]); wood(stem, 13, .8); B = [(stem[5:], .55)]
    for i in range(21):
        f = (i + .5) / 21; s = 1 if i % 2 else -1; p = on(f ** .92); a = s * (1.16 - .66 * f + r.normal(0, .10)); L = .41 * (1 - .70 * f ** 1.6) * (.70 + .5 * r.random()); q = np.linspace(0, 1, 8); u = a * (1 - .45 * q); P = p + np.concatenate([[[0, 0]], np.cumsum(np.stack([np.sin(u), np.cos(u)], 1)[1:] * L / 7, 0)]); wood(P, 7, .55 + .3 * r.random()); B.append((P, .30 + .70 * r.random()))
        if L > .22: b = u[4] + s * (-.75 if i % 4 < 2 else .60); Q = P[4] + np.array([[math.sin(b), math.cos(b)]]) * (L * .46 * np.linspace(0, 1, 5))[:, None]; wood(Q, 5, .6); B.append((Q, .30 + .70 * r.random()))
    J = []
    for P, z in B:
        d = np.diff(P, axis=0); n = max(26, int(np.linalg.norm(d, axis=1).sum() / .0036))
        for g in np.linspace(.12, 1.0, n) ** .85:
            m = min(len(d) - 1, int(g * len(d))); o = P[m] + d[m] * (g * len(d) - m); e = d[m] / np.linalg.norm(d[m])
            for s in (-1, 1): a = s * abs(r.normal(.52, .24)); l_ = .078 * (.75 + .5 * r.random()) * (1.15 if g > .9 else 1.); J.append((z + .12 * r.random(), o, o + l_ * np.array([e[0] * math.cos(a) - e[1] * math.sin(a), e[0] * math.sin(a) + e[1] * math.cos(a)]) + [0, .006], z))
    for y, a, b, z in sorted(J, key=lambda q: q[0]):
        g = (.20 + .52 * z) * (.70 + .60 * r.random()) + .14 * max(0, (b - a)[1] / .08); g = min(1., g); q = C[0] + (C[1] - C[0]) * min(1, g * 2) if g < .5 else C[1] + (C[2] - C[1]) * min(1, g * 2 - 1); cv2.line(im, X(np.clip(a, [-.488, .006], [.488, .988])), X(np.clip(b, [-.488, .006], [.488, .988])), (*[int(v) for v in q], 255), 2, cv2.LINE_AA, 4)
    return down(im, k, 26, 1.9)
def down(im, k, cut=26, gain=1.45):
    a = cv2.resize(im, (im.shape[1] // k, im.shape[0] // k), interpolation=cv2.INTER_AREA).astype(np.float32); A = a[..., 3:]; a[..., :3] = np.where(A > 1, a[..., :3] * 255 / np.maximum(A, 1), 0); a[..., 3] = np.clip((a[..., 3] - cut) * gain, 0, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def scales(seed, c=('#101b10', '#2c4327', '#64804f')):
    """a cypress's spray: small upright flames of scale leaves, one before the other"""
    r = np.random.default_rng(seed); k = 2; H = CELL * k; im = np.zeros((H, H, 4), np.uint8); C = [TR.C3(q) for q in c]; X = lambda x: H / 2 + x * H; Y = lambda y: H - 4 - y * (H - 8); D = []
    for i in range(210): f = r.random() ** .8; y = .04 + .80 * f; w = .40 * math.sin(math.pi * min(1, .30 + .68 * f)) ** .7; D.append((r.random(), (r.random() * 2 - 1) * w, y, .15 * (.7 + .5 * r.random())))
    for z, x, y, s in sorted(D):
        for j in range(46):
            t = r.random(); a = math.pi / 2 - x * .9 + r.normal(0, .16); px, py = x + s * t * math.cos(a) + r.normal(0, .017) * (1 - t * .6), y + s * t * math.sin(a); g = (.25 + .75 * z) * (.45 + .55 * t) * (.8 + .4 * r.random()); q = C[0] + (C[1] - C[0]) * min(1, g * 2) if g < .5 else C[1] + (C[2] - C[1]) * min(1, g * 2 - 1); l_ = .020 * (.7 + .6 * r.random()); b = a + r.normal(0, .5); py2 = min(.985, py + l_ * math.sin(b)); cv2.line(im, (int(X(np.clip(px, -.488, .488))), int(Y(min(py, .985)))), (int(X(np.clip(px + l_ * math.cos(b), -.488, .488))), int(Y(py2))), (*[int(v) for v in q], 255), 5, cv2.LINE_AA)
    return down(im, k)
def fanleaf(seed, c, dead=False):
    """a fan palm's leaf from above: its stalk, from the stalk's end some fifty blades, joined for a third of their length, their ends split and hanging"""
    r = np.random.default_rng(seed); k = 2; H = CELL * k; im = np.zeros((H, H, 4), np.uint8); C = [TR.C3(q) for q in c]; o = np.array([0., .40]); X = lambda p: (int((H / 2 + p[0] * H) * 16), int((H - 4 - p[1] * (H - 8)) * 16)); st = TR.C3('#8d8a4e' if not dead else '#8a744f')
    cv2.fillPoly(im, [np.array([X((-.012, .005)), X((.012, .005)), X((.008, .41)), X((-.008, .41))], np.int32)], (*[int(v) for v in st], 255), cv2.LINE_AA, 4); n = 46; span = 2.55 if not dead else 1.55
    for i in range(n):
        f = (i + .5) / n * 2 - 1; a = math.pi / 2 - f * span; l_ = (.50 if not dead else .54) * (1 - .30 * abs(f) ** 2.2) * (.93 + .12 * r.random()); w = l_ * .040 * (1.35 if not dead else .9); d = np.array([math.cos(a), math.sin(a)]); m = np.array([-d[1], d[0]]); bend = r.normal(0, .05) + (-.05 if not dead else -.12) * np.sign(math.cos(a)) * abs(math.cos(a)); T = np.linspace(0, 1, 9); mid = o + d[None] * (T * l_)[:, None] + np.array([[0, -1]]) * (l_ * (.10 if not dead else .16) * T ** 3 * (1 + r.random()))[:, None] + m[None] * (bend * l_ * T ** 2)[:, None]; wd = w * np.where(T < .40, T / .40 * 1.12 + .10, np.maximum(0, 1 - (T - .40) / .60) ** .75 * 1.12); lum = .50 + .24 * r.random() + .20 * max(0, math.sin(a)); lum *= (.9 if not dead else .8)
        for s, g in ((-1, 1.13), (1, .78)):
            Q = np.concatenate([mid, (mid + m[None] * (s * wd)[:, None])[::-1]]); g_ = lum * g; q = C[0] + (C[1] - C[0]) * min(1, g_ * 2) if g_ < .5 else C[1] + (C[2] - C[1]) * min(1, g_ * 2 - 1); cv2.fillPoly(im, [np.array([X(np.clip(p, [-.49, .005], [.49, .99])) for p in Q], np.int32)], (*[int(v) for v in q], 255), cv2.LINE_AA, 4)
    a = np.asarray(down(im, k)).astype(np.float32); y, x = np.mgrid[0:CELL, 0:CELL] / CELL; d = np.hypot(x - .5, (1 - y) - .40); a[..., :3] *= (.62 + .42 * np.clip(d / .34, 0, 1))[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def plume(seed, c):
    """a feather palm's frond, its whole length up the picture: leaflets in two planes along the rib, long in the middle, hanging at their ends"""
    r = np.random.default_rng(seed); k = 2; H = CELL * k; im = np.zeros((H, H, 4), np.uint8); C = [TR.C3(q) for q in c]; X = lambda p: (int((H / 2 + p[0] * H) * 16), int((H - 4 - p[1] * (H - 8)) * 16)); J = []
    for i in range(108):
        for s in (-1, 1): f = (i + r.random()) / 108; J.append((r.random(), f, s))
    for z, f, s in sorted(J):
        y = .06 + .90 * f; l_ = .43 * math.sin(math.pi * min(1, .16 + .80 * f)) ** .62 * (.85 + .25 * r.random()); a = .95 - .62 * f + r.normal(0, .10); d = np.array([s * math.sin(a), math.cos(a)]); T = np.linspace(0, 1, 8); mid = np.array([0, y]) + d[None] * (T * l_)[:, None] - np.array([[0, 1]]) * (l_ * .42 * T ** 2.2 * (.7 + .6 * r.random()))[:, None]; w = .0085 * np.minimum(1, T * 6) * np.sqrt(np.maximum(0, 1 - T)); m = np.array([-d[1], d[0]]); g = .30 + .55 * z + .12 * f
        for e, h in ((-1, 1.12), (1, .82)): Q = np.concatenate([mid, (mid + m[None] * (e * w)[:, None])[::-1]]); g_ = g * h; q = C[0] + (C[1] - C[0]) * min(1, g_ * 2) if g_ < .5 else C[1] + (C[2] - C[1]) * min(1, g_ * 2 - 1); cv2.fillPoly(im, [np.array([X(np.clip(p, [-.49, .005], [.49, .99])) for p in Q], np.int32)], (*[int(v) for v in q], 255), cv2.LINE_AA, 4)
    cv2.line(im, tuple(v >> 4 for v in X((0, .0))), tuple(v >> 4 for v in X((0, .95))), (*[int(v) for v in TR.C3('#a8a468')], 255), 9, cv2.LINE_AA); return down(im, k)
def bark(seed):
    """two barks side by side: smooth and grey with old scars (figs, gums, magnolias), and rough and brown in plates (pines, palms' rings)"""
    r = np.random.default_rng(seed); H, W = CELL, CELL // 2; n = lambda sx, sy, s: (lambda a: (a - a.min()) / np.ptp(a))(cv2.GaussianBlur(np.random.default_rng(s).random((H, W)).astype(np.float32), (0, 0), sigmaX=sx, sigmaY=sy)); a = .80 + .16 * n(22, 60, 1) + .10 * n(4, 26, 2) - .10 * np.clip(n(60, 3.2, 3) - .62, 0, 1) * 2; b = .52 + .44 * n(7, 34, 4) + .22 * n(2.2, 9, 5) - .55 * np.clip(.42 - n(4.5, 40, 6), 0, 1)
    return Image.fromarray(np.dstack([np.repeat(np.hstack([a, b]).clip(0, 1)[..., None], 3, 2) * 255, np.full((H, 2 * W), 255.)]).astype(np.uint8), 'RGBA')
FIG = ('#16270f', '#3a5a26', '#86a558'); BOX = ('#22381a', '#527636', '#a5c069'); MAG = (('#14240f', '#33521f', '#7f9c56'),) * 7 + (('#33280f', '#66552c', '#9a8450'),); GUM = (('#27331f', '#62734a', '#a9b489'), ('#27331f', '#62734a', '#a9b489'), ('#3f3a24', '#7d7350', '#b9ad82')); PEP = ('#26391a', '#5f7f38', '#b3cb78'); PLUM = ('#1c0d12', '#4c1f2a', '#8d4a55')
PICTURES = dict(small=lambda: bough(11, 17, 5, .046, FIG, gap=.0155, wide=.43, gloss=8), broad=lambda: bough(12, 16, 4, .060, BOX, kind='rose', gap=.0205, wide=.43), glossy=lambda: bough(13, 14, 3, .112, MAG, gap=.037, wide=.43, gloss=14, stem='#6a5a44'), gum=lambda: bough(14, 14, 4, .118, GUM, kind='lance', gap=.026, wide=.43, hang=.95, spread=.50, nod=.55, stem='#8a7f6e'),
                needle=lambda: needles(15), scale=lambda: scales(16), feather=lambda: bough(17, 14, 5, .040, PEP, kind='bay', gap=.0125, wide=.43, hang=.75, nod=.75, stem='#6d6246'), plum=lambda: bough(18, 15, 4, .054, PLUM, kind='rose', gap=.0195, wide=.43, stem='#33262a'),
                fan=lambda: fanleaf(19, ('#26371a', '#62803c', '#b2c47a')), plume=lambda: plume(20, ('#22361a', '#5c8038', '#b0c87c')), dead=lambda: fanleaf(21, ('#4a3822', '#8f7650', '#c4ab7e'), True), bark=lambda: bark(22))
CUT = .5                                                 # (the pages' alphaTest)
def chained(a, cell, cols, solid=(), least=8):
    """a sheet with its smaller copies beside it (half of it at its right, a quarter under that, and so on, till a picture is `least` dots wide): as engine/plants.js mipChain makes them — colours weighed by how much leaf each dot is, then in every
    picture that has air in it the alpha scaled till as much of it passes the cut as in the whole one: from far a crown neither thins out nor fills up. The whole lies upside down, as a texture is read: the page need not turn it"""
    H, W = a.shape[:2]; n = H // cell * cols; O = np.zeros((H, W + W // 2, 4), np.uint8); O[:, :W] = a; own = lambda b, k, c: b[(k // cols) * c:(k // cols) * c + c, (k % cols) * c:(k % cols) * c + c]; want = [float((own(a, k, cell)[..., 3] >= CUT * 255).mean()) for k in range(n)]; b = a.astype(np.float32); c = cell; y = 0
    while c // 2 >= least:
        w = b[..., 3:] + 1; s = lambda q: q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2]; b = np.concatenate([s(b[..., :3] * w) / s(w), s(b[..., 3:]) / 4], -1); c //= 2
        for k in range(n):
            if k in solid or want[k] <= 0: continue
            q = own(b, k, c); v = np.sort(q[..., 3].reshape(-1))[::-1]; m = max(1, int(round(want[k] * v.size))); at = max(1., (v[m - 1] + (v[m] if m < v.size else 0)) / 2); q[..., 3] = np.minimum(255, q[..., 3] * float(np.clip(CUT * 255 / at, .4, 8)))
        O[y:y + b.shape[0], W:W + b.shape[1]] = b.round().clip(0, 255).astype(np.uint8); y += b.shape[0]
    return O[::-1]
def first(p):
    """the whole sheet out of a chained one, upright"""
    a = np.asarray(Image.open(p).convert('RGBA')); return a[::-1][:, :a.shape[1] * 2 // 3]
KEPT = dict(plum=.85, dead=.85, bark=1.); DIM = dict(gum=.70, fan=.52, plume=.46, dead=.75)
def toned(p, n):
    """a painted bough as grey as leaves are in his own pictures by day (IMG_0918 in the sun: red, green and blue 1 : 1.13 : .87; IMG_7080 under cloud: 1 : 1.5 : 1.2, with the sky's light on the leaves), a palm's as dark as a tree's beside the same road"""
    a = np.asarray(p).astype(np.float32); c = a[..., :3] / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); L = (c @ np.array([.2126, .7152, .0722], np.float32))[..., None]; c = (L + (c - L) * KEPT.get(n, .54)).clip(0, 1) * DIM.get(n, 1.); a[..., :3] = np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055) * 255; return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def atlas(out):
    rows = (len(CELLS) + COLS - 1) // COLS; A = Image.new('RGBA', (COLS * CELL, rows * CELL))
    for i, n in enumerate(CELLS): p = toned(PICTURES[n](), n); A.paste(p, ((i % COLS) * CELL, (i // COLS) * CELL)); print(n, 'cover %.2f' % (np.asarray(p)[..., 3] > 127).mean(), flush=True)
    a = np.asarray(A).copy(); fill = a[..., 3] < 10          # (what is air takes the colour of the leaves beside it: no dark rim round them)
    for i in range(len(CELLS) - 1):
        y, x = (i // COLS) * CELL, (i % COLS) * CELL; c = a[y:y + CELL, x:x + CELL]; k = c[..., 3] > 60; rgb = c[..., :3].astype(np.float32) * k[..., None]; w = k.astype(np.float32); acc, wa = rgb.copy(), w.copy()
        for s in (2, 5, 12, 30, 80): g, h = cv2.GaussianBlur(rgb, (0, 0), s), cv2.GaussianBlur(w, (0, 0), s); m = wa < .5; acc[m] = (g / np.maximum(h, 1e-6)[..., None])[m]; wa[m & (h > 1e-4)] = 1
        c[..., :3] = np.where(k[..., None], c[..., :3], acc.clip(0, 255)).astype(np.uint8)
    Image.fromarray(chained(a, CELL, COLS, (len(CELLS) - 1,)), 'RGBA').save(out + '/woods.webp', quality=78, method=6, exact=True, alpha_quality=60); print('woods.webp', os.path.getsize(out + '/woods.webp') // 1024, 'kB')
# ---- the shapes
class Mesh:
    def __init__(m): m.P, m.N, m.U, m.C, m.S, m.T = [], [], [], [], [], []
    def add(m, P, N, U, C, S, T): k = sum(len(p) for p in m.P); m.P.append(np.asarray(P, float)); m.N.append(unit(np.asarray(N, float))); m.U.append(np.asarray(U, float)); m.C.append(np.asarray(C, float)); m.S.append(np.asarray(S, float)); m.T.append(np.asarray(T, int) + k)
    def done(m): return [np.concatenate(q) for q in (m.P, m.N, m.U, m.C, m.S, m.T)]
def uv(cell, u, v, pad=3 / CELL):
    """where (u, v) of a picture lies on the sheet, v up from the picture's foot (the sheet is laid on as it is, its first row on top)"""
    i = CELLS.index(cell); rows = (len(CELLS) + COLS - 1) // COLS; return np.stack([((i % COLS) + pad + np.asarray(u) * (1 - 2 * pad)) / COLS, 1 - ((i // COLS) + pad + (1 - np.asarray(v)) * (1 - 2 * pad)) / rows], -1)
def limbs(m, P, par, rad, least, C, rough, light, sway, sides=(8, 5, 3)):
    """the wood: from the foot the thickest limb all the way, then each that leaves it, as bent pipes; what is thinner than `least` is the leaves' own twigs"""
    n = len(P); kids = [[] for _ in range(n)]; [kids[p].append(i) for i, p in enumerate(par) if p >= 0]; todo = [(0, -1)]
    while todo:
        i, frm = todo.pop(); L = [frm] if frm >= 0 else []; L.append(i)
        while kids[L[-1]]:
            K = sorted(kids[L[-1]], key=lambda k: -rad[k]); todo += [(k, L[-1]) for k in K[1:] if rad[k] >= least]
            if rad[K[0]] < least * .55: break
            L.append(K[0])
        if len(L) < 3: continue
        Q = P[L]; R = rad[L].copy(); R[0] = min(R[0], R[1] * 1.25) if frm >= 0 else R[0]; keep = [0]          # (no more points than the bend needs)
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); w = max(3, min(8, int(s[-1] / .34) + 2)) if frm >= 0 else max(5, min(10, int(s[-1] / .22) + 2)); keep = np.unique(np.searchsorted(s, np.linspace(0, s[-1], w)).clip(0, len(Q) - 1)); Q, R, s = Q[keep], R[keep], s[keep]
        if len(Q) < 2: continue
        k = sides[0] if R[0] > .05 else sides[1] if R[0] > .022 else sides[2]; D = unit(np.gradient(Q, axis=0)); u = unit(np.cross(D[0], [1., 0, .1] if abs(D[0][1]) > .8 else [0, 1., 0])); V, N, U, Cc, S = [], [], [], [], []; b = 0. if not rough else .5
        for j in range(len(Q)):
            u = unit(u - D[j] * (u @ D[j])); q = np.cross(D[j], u); a = np.arange(k + 1) / k * 2 * math.pi; e = np.cos(a)[:, None] * u + np.sin(a)[:, None] * q; f = 1.35 if frm < 0 and j == 0 else 1.; V.append(Q[j] + e * R[j] * f); N.append(e); U.append(uv('bark', b + .02 + .46 * np.arange(k + 1) / k, np.full(k + 1, .06 + .88 * (j % 2)))); li = light(Q[j]); Cc.append(np.tile(np.array(C) * li, (k + 1, 1))); S.append(np.full(k + 1, sway(Q[j])))
        T = [t for j in range(len(Q) - 1) for i in range(k) for t in ([j * (k + 1) + i, j * (k + 1) + i + 1, (j + 1) * (k + 1) + i + 1], [j * (k + 1) + i, (j + 1) * (k + 1) + i + 1, (j + 1) * (k + 1) + i])]; T = np.array(T); V = np.concatenate(V); N = np.concatenate(N); x = np.cross(V[T[0][1]] - V[T[0][0]], V[T[0][2]] - V[T[0][0]]) @ N[T[0][0]]; m.add(V, N, np.concatenate(U), np.concatenate(Cc), np.concatenate(S), T if x > 0 else T[:, ::-1])
def bole(r, top, bend, lean=.0):
    """a trunk's middle: it leans a little and bends once or twice, no more"""
    n = max(7, int(top / .07)); y = np.linspace(0, top, n); a, b, c = r.random(3) * 6.3; t = y / top; w = bend * top; return np.stack([w * (np.sin(a + 2.6 * t) - math.sin(a)) + lean * top * t * math.cos(c), y, w * (np.sin(b + 2.9 * t) - math.sin(b)) + lean * top * t * math.sin(c)], 1)
def dome(r, n, C, R, size, lo=-.8, inner=.18, flat=.78):
    """heads of leaves over a crown (centre C, half-sizes R), from its top down to `lo`; some of them further in"""
    O = []; u = TR.uneven(r, .10)
    for i in range(n): y = 1 - (i + .5) / n * (1 - lo); q = math.sqrt(max(0, 1 - y * y)); a = i * G + r.normal(0, .25); s = size * (.72 + .56 * r.random()); k = (.80 + .10 * r.random()) * u(a, y) if r.random() > inner else .38 + .2 * r.random(); O.append(((C[0] + math.cos(a) * q * (R[0] - s) * k / .82, C[1] + y * (R[1] - s * flat) * min(1, k + .12), C[2] + math.sin(a) * q * (R[2] - s) * k / .82), (s, s * flat, s)))
    return O
def tree(o, plain=False):
    """o: h its top, r its reach, O(r) its heads, th the trunk's height, tr its radius at the foot, n boughs, half a bough's half-size, cell, bark (colour, rough), up / hang how the boughs stand, dim how close its leaves are"""
    r = np.random.default_rng(o['seed']); m = Mesh(); O = o['O'](r); C = np.array(o['C'], float); R = np.array(o['R'], float); K = o.get('sway', 1.); A = np.concatenate([TR.egg(r, max(14, int(o.get('fill', 46) * (q[0] / .26) ** 2)), c, q, top=o.get('top', .25)) for c, q in O]); A = A[(A[:, 1] < o['h'] - .02) & (A[:, 1] > o.get('low', .1))]
    T0 = bole(r, o['th'], o.get('bend', .030), o.get('lean', .02)); P, par = TR.grow(r, T0, A[r.random(len(A)) < .5], o.get('step', .07), 9., .10, up=o.get('up', .05), wob=.12, most=140); rad = TR.thick(P, par, o['tr'], .004, o.get('e', 2.3))
    L = np.concatenate([A + r.normal(0, .035, A.shape) for _ in range(6)]); sky = TR.open_sky(L, o.get('dim', .020), .085); sky = np.clip((sky - np.quantile(sky, .03)) / (np.quantile(sky, .97) - np.quantile(sky, .03)), 0, 1); tree_ = cKDTree(L); shade = lambda q: (lambda d, i: sky[i].mean(-1))(*tree_.query(q, k=8))
    # the boughs: so many middles, evenly among the leaves
    n = o['n'] if not plain else max(26, int(o['n'] * .30)); M = A[r.permutation(len(A))[:n]].copy()
    for _ in range(6):
        i = cKDTree(M).query(A)[1]; c = np.zeros_like(M); w = np.zeros(len(M)); np.add.at(c, i, A); np.add.at(w, i, 1); k = w > 0; M[k] = c[k] / w[k][:, None]
    wood = cKDTree(P); Oc = np.array([c for c, _ in O]); Or = np.array([q for _, q in O]); near = cKDTree(Oc)
    d, i = wood.query(M); toward = unit(M - P[i] + 1e-6); out = unit((M - C) / R ** 2); hw = o['half'] * (1 if not plain else 1.62) * (.82 + .40 * r.random(len(M)))
    ey = unit(toward * o.get('along', .55) + out * o.get('out', .55) + np.array([0, o.get('lift', .20), 0]) + r.normal(0, o.get('loose', .28), M.shape)); face = unit(out + r.normal(0, .62, M.shape) + [0, .25, 0]); ex = unit(np.cross(ey, face)); nn = np.cross(ex, ey); tint = np.array(o.get('tint', (1., 1., 1.))); own = (.96 + .09 * r.random(len(M)))[:, None] * (1 + r.normal(0, .022, (len(M), 3))) * tint; flip = r.random(len(M)) < .5
    B = M + r.normal(0, .02, M.shape); V = []; Uu = []; H = o.get('tall', 1.)
    for u, v in ((-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)): V.append(B + ex * (u * hw)[:, None] + ey * (v * hw * H)[:, None] - nn * (abs(u) * hw * o.get('fold', .26))[:, None] - np.array([0, 1, 0]) * ((v > 0) * hw * H * o.get('sag', .06))[:, None]); Uu.append(uv(o['cell'], np.where(flip, .5 - u / 2, .5 + u / 2), np.full(len(M), .5 + v / 2)))
    V = np.stack(V, 1); Uu = np.stack(Uu, 1); q = V.reshape(-1, 3); j = near.query(q)[1]; nc = unit((q - Oc[j]) / Or[j]); ncr = unit((q - C) / R ** 1.5); N = unit(nc * .52 + ncr * .50 + [0, .24, 0]); li = shade(q); col = np.repeat(own, 6, 0) * (o.get('dark', .34) + (1.06 - o.get('dark', .34)) * li[:, None] ** .85); e = np.clip(np.linalg.norm((q - C) / R, axis=1), 0, 1.2); S = K * (.25 + .75 * e); T = (np.arange(len(M))[:, None, None] * 6 + np.array([[0, 1, 4], [0, 4, 3], [1, 2, 5], [1, 5, 4]])[None]).reshape(-1, 3)
    bc, rough = o['bark']; limbs(m, P, par, rad, o.get('least', .016) if not plain else o['tr'] * .62, bc, rough, lambda p: .42 + .58 * float(shade(p[None])[0]) if p[1] > o['th'] * .8 else .92, lambda p: K * .30 * min(1., p[1] / o['h']) ** 1.5, (8, 5, 3) if not plain else (5, 4, 3)); m.add(q, N, Uu.reshape(-1, 2), col, S, T); j = int(np.argmin(np.abs(P[:len(T0), 1] - min(.32, o['th'] * .8)))); out_ = m.done(); kx = o['r'] / float(np.percentile(np.hypot(q[:, 0], q[:, 2]), 95)); ky = o['h'] / float(np.percentile(q[:, 1], 99.3)); out_[0] = out_[0] * [kx, ky, kx]; STEM[:] = [round(float(v), 4) for v in (P[0, 0] * kx, P[0, 1] * ky, P[0, 2] * kx, rad[0] * 1.35 * kx, P[j, 0] * kx, P[j, 1] * ky, P[j, 2] * kx, rad[j] * kx)]; return out_          # (as high and as wide as the tiles reckon it)
GREY, BROWN, PALE, RED = (.40, .37, .33), (.30, .22, .16), (.62, .57, .50), (.42, .27, .19)
def heads(*q, **k): return lambda r: dome(r, *q, **k)
def tiers(r, h, y0, reach, n, size, flat=.55, turn=.15):
    """a tall pine: heads at the ends of its limbs, one over another round one straight trunk, wide low down"""
    O = []; u = TR.uneven(r, .16)
    for i in range(n): f = (i + .5) / n; y = y0 + (h - y0 - size * flat) * f; w = reach * (1 - f ** 1.5) ** .75 * min(1, .72 + 1.8 * f); a = i * G + r.normal(0, .3); s = size * (.70 + .50 * r.random()) * (1.12 - .45 * f); O.append((((w - s * .6) * (.62 + .42 * r.random()) * u(a, f) * math.cos(a), y, (w - s * .6) * (.62 + .42 * r.random()) * u(a, f) * math.sin(a)), (s, s * flat, s)))
    return O
def clumps(r, h, y0, reach, n, size, tall=1.15):
    """a gum: heads high at the ends of long limbs, air between them"""
    O = []
    for i in range(n): f = (i + .5) / n; a = i * G + r.normal(0, .5); s = size * (.70 + .60 * r.random()); w = (reach - s * .7) * math.sin(math.pi * (.20 + .66 * f)) ** .8 * (.40 + .68 * r.random()); O.append(((w * math.cos(a), y0 + (h - y0 - s * tall) * f, w * math.sin(a)), (s, s * tall, s)))
    return O
STEM = []                                                # the last tree's trunk: x, y, z and radius at its foot, the same at a waist's height
SPEC = dict(
 fig=[dict(seed=s, h=2.14, th=.62, tr=.095, O=heads(46, (0, 1.36, 0), (1, .78, 1), .27, lo=-.42), C=(0, 1.30, 0), R=(1, .80, 1), low=.86, n=230, half=.205, cell='small', bark=(GREY, 0), top=.35, up=.03) for s in (1, 2)],
 round=[dict(seed=s, h=2.9, th=.95, tr=.060, O=heads(40, (0, 1.95, 0), (.86, .95, .86), .25, lo=-.86), C=(0, 1.90, 0), R=(.86, .98, .86), low=.86, n=215, half=.180, cell='broad', bark=(BROWN, 0), up=.06) for s in (3, 4)],
 gum=[dict(seed=s, h=5.1, th=1.9, tr=.085, O=lambda r: clumps(r, 5.1, 1.95, .84, 17, .30, 1.0), C=(0, 3.5, 0), R=(.84, 1.65, .84), low=1.5, n=170, half=.190, tall=1.1, cell='gum', bark=(PALE, 0), up=.10, lift=.95, along=.2, out=.30, loose=.18, sag=0, fold=.22, dim=.012, dark=.46, step=.10, least=.015) for s in (5, 6)],
 upright=[dict(seed=s, h=3.4, th=.95, tr=.050, O=heads(34, (0, 2.12, 0), (.55, 1.28, .55), .20, lo=-.92, flat=1.0), C=(0, 2.05, 0), R=(.55, 1.35, .55), low=.80, n=190, half=.158, cell='broad', bark=(BROWN, 0), up=.16, lift=.45, tint=(.92, .96, .90)) for s in (7,)],
 cypress=[dict(seed=s, h=4.4, th=.5, tr=.040, O=heads(46, (0, 2.20, 0), (.34, 2.18, .34), .15, lo=-.97, flat=1.7, inner=.1), C=(0, 2.1, 0), R=(.34, 2.2, .34), low=.06, n=130, half=.165, tall=1.5, cell='scale', bark=(BROWN, 1), up=.3, lift=1.3, along=.05, out=.22, loose=.08, sway=.4, least=.03) for s in (8,)],
 flowering=[dict(seed=s, h=1.9, th=.55, tr=.050, O=heads(36, (0, 1.27, 0), (.95, .62, .95), .25, lo=-.45), C=(0, 1.2, 0), R=(.95, .66, .95), low=.70, n=190, half=.185, cell='plum', bark=(BROWN, 0), up=.05) for s in (9,)],
 pine=[dict(seed=s, h=5.0, th=4.6, tr=.075, O=lambda r: tiers(r, 5.0, .95, 1.0, 44, .30), C=(0, 2.4, 0), R=(1, 2.6, 1), low=.8, n=380, half=.198, cell='needle', bark=(RED, 1), up=.02, lift=.40, top=.4, dim=.013, sway=.5, bend=.02, step=.08, dark=.36) for s in (10, 11)],
 umbrella=[dict(seed=s, h=2.2, th=1.0, tr=.070, O=lambda r: [((.76 * math.sqrt((i + .5) / 34) * math.cos(i * G), 1.93 - .30 * ((i + .5) / 34) ** 2 + r.normal(0, .02), .76 * math.sqrt((i + .5) / 34) * math.sin(i * G)), (.24, .15, .24)) for i in range(34)], C=(0, 1.55, 0), R=(1, .62, 1), low=1.35, n=250, half=.182, cell='needle', bark=(RED, 1), up=.02, lift=.55, top=.5, sway=.6, dark=.36) for s in (12,)],
 lollipop=[dict(seed=s, h=3.33, th=1.7, tr=.055, O=heads(54, (0, 2.33, 0), (1, 1, 1), .22, lo=-.98, inner=.05, flat=1.), C=(0, 2.33, 0), R=(1, 1, 1), low=1.25, n=230, half=.175, cell='small', bark=(BROWN, 0), out=.9, along=.1, loose=.35, sway=.2, tint=(1.05, 1.08, .95)) for s in (13,)],
 glossy=[dict(seed=s, h=2.4, th=.60, tr=.055, O=heads(46, (0, 1.42, 0), (1, .96, 1), .27, lo=-.80), C=(0, 1.35, 0), R=(1, 1, 1), low=.42, n=240, half=.205, cell='glossy', bark=(GREY, 0), up=.06, dark=.30) for s in (14, 15)],
 weeping=[dict(seed=s, h=2.6, th=.80, tr=.075, O=heads(38, (0, 1.55, 0), (1, 1.0, 1), .28, lo=-.62), C=(0, 1.5, 0), R=(1, 1.05, 1), low=.45, n=200, half=.225, tall=1.15, cell='feather', bark=(BROWN, 1), up=.05, lift=.95, along=.2, out=.35, loose=.18, sag=0, sway=1.2, dark=.40) for s in (16,)],
 pollard=[dict(seed=s, h=2.0, th=.85, tr=.110, O=lambda r: [((.50 * math.cos(i * G), 1.52 + .12 * math.sin(i * 2.1), .50 * math.sin(i * G)), (.34, .30, .34)) for i in range(7)] + [((0, 1.62, 0), (.30, .30, .30))], C=(0, 1.45, 0), R=(.95, .62, .95), low=1.10, n=110, half=.155, cell='broad', bark=(GREY, 0), up=.05, e=1.7, least=.02) for s in (17,)],
 shrub=[dict(seed=s, h=1.86, th=.25, tr=.030, O=lambda r: dome(r, 34, (0, .86, 0), (.96, .98, .96), .25, lo=-.35, inner=.06) + [((.74 * math.cos(i * .571), .36 + .10 * r.random(), .74 * math.sin(i * .571)), (.27, .30, .27)) for i in range(11)] + [((.40 * math.cos(i * 1.25), .34, .40 * math.sin(i * 1.25)), (.27, .28, .27)) for i in range(5)], C=(0, .70, 0), R=(1, 1.1, 1), low=.04, n=200, half=.195, cell='small', bark=(BROWN, 0), out=.8, along=.1, loose=.4, sway=.15, tint=(1.05, 1.05, .95), least=.05) for s in (18,)],
)
for _k, _r in dict(fig=1., round=.88, gum=.82, upright=.57, cypress=.36, flowering=.96, pine=1., umbrella=1., lollipop=1., glossy=1., weeping=1.02, pollard=.95, shrub=1.).items(): [o.setdefault('r', _r) for o in SPEC[_k]]
REACH = dict(fan=2.5, queen=3.2)                        # how far a head's leaves reach (tiles.js reckons the measured breadth against it)
def palm(kind, seed, plain=False):
    """a palm's head, in metres, the trunk's top at the origin; plain: fewer leaves, broader"""
    r = np.random.default_rng(seed); m = Mesh(); S0 = lambda p: .15 + .85 * np.clip(np.linalg.norm(p, axis=1) / 2.6, 0, 1)
    def leaf(el, az, L, hw, cell, bend, light, rows, base, cup, dead=0.):
        d = np.array([math.cos(az), 0, math.sin(az)]); s = np.array([-math.sin(az), 0, math.cos(az)]); t = np.linspace(0, 1, rows); e = el - bend * t ** 1.4; q = np.stack([np.concatenate([[0], np.cumsum(np.cos((e[1:] + e[:-1]) / 2) * np.diff(t))]), np.concatenate([[0], np.cumsum(np.sin((e[1:] + e[:-1]) / 2) * np.diff(t))])], 1) * L; roll = r.normal(0, .35); P, N, U = [], [], []
        for k in range(rows):
            c = np.array(base) + d * q[k, 0] + [0, q[k, 1], 0]; up = np.array([-d[0] * math.sin(e[k]), math.cos(e[k]), -d[2] * math.sin(e[k])]); a, b = s * math.cos(roll) + up * math.sin(roll), up * math.cos(roll) - s * math.sin(roll)
            for u in (-1, 0, 1): P.append(c + a * u * hw - b * abs(u) * hw * cup); N.append(b * .8 + [0, .5, 0] + d * .25); U.append((.5 + u / 2, t[k]))
        U = np.array(U); P = np.array(P); T = [t_ for k in range(rows - 1) for u in range(2) for t_ in ([k * 3 + u, k * 3 + u + 1, k * 3 + u + 4], [k * 3 + u, k * 3 + u + 4, k * 3 + u + 3])]; li = light * (.62 + .38 * np.clip(U[:, 1] * 1.6, 0, 1)); m.add(P, N, uv(cell, U[:, 0], U[:, 1]), li[:, None] * np.array([1., 1., 1.]) * (1 + r.normal(0, .04, 3)), S0(P), T)
    if kind == 'fan' and plain:
        n = 17
        for i in range(n): f = i / (n - 1); el = 1.40 - 2.25 * f ** .92; leaf(el, i * G + r.normal(0, .15), 2.35 * (.90 + .18 * r.random()), 1.38, 'fan', .55 + .35 * r.random() + max(0, -el) * .2, .62 + .42 * (1 - f) + .06 * r.random(), 3, (0, .10 - .12 * f, 0), .30)
        for i in range(8): leaf(-1.05 - .35 * r.random(), i * G + r.normal(0, .3), 1.85 * (.8 + .4 * r.random()), 1.05, 'dead', .25, .55 + .35 * r.random(), 2, (0, -.10 - .85 * r.random(), 0), .55)
    elif plain:
        n = 13
        for i in range(n): f = i / (n - 1); el = 1.30 - 1.55 * f ** .9; leaf(el, i * G + r.normal(0, .12), 3.55 * (.88 + .2 * r.random()) * (1 - .12 * (f > .85)), 1.10, 'plume', 1.25 + .30 * r.random(), .66 + .38 * (1 - f) + .06 * r.random(), 5, (0, .06 - .08 * f, 0), .50)
    elif kind == 'fan':
        n = 38
        for i in range(n): f = i / (n - 1); el = 1.42 - 2.25 * f ** .92; leaf(el, i * G + r.normal(0, .15), 2.35 * (.88 + .22 * r.random()), 1.12 * (.9 + .2 * r.random()), 'fan', .55 + .35 * r.random() + max(0, -el) * .2, .62 + .42 * (1 - f) + .06 * r.random(), 5, (0, .10 - .12 * f, 0), .30)
        for i in range(20): leaf(-1.05 - .35 * r.random(), i * G + r.normal(0, .3), 1.75 * (.8 + .4 * r.random()), .72, 'dead', .25, .55 + .35 * r.random(), 3, (0, -.10 - .85 * r.random(), 0), .55)
    else:
        n = 21
        for i in range(n): f = i / (n - 1); el = 1.30 - 1.55 * f ** .9; leaf(el, i * G + r.normal(0, .12), 3.55 * (.88 + .2 * r.random()) * (1 - .12 * (f > .85)), .92, 'plume', 1.25 + .30 * r.random(), .66 + .38 * (1 - f) + .06 * r.random(), 8, (0, .06 - .08 * f, 0), .50)
    a = np.arange(9) / 8 * 2 * math.pi; w = .20 if kind == 'fan' else .17; V = np.concatenate([np.stack([np.cos(a) * w * k, np.full(9, y), np.sin(a) * w * k], 1) for y, k in ((-.55, 1.0), (-.10, 1.45), (.30, .55))]); N = np.concatenate([np.stack([np.cos(a), np.full(9, .1), np.sin(a)], 1)] * 3); T = [t for j in range(2) for i in range(8) for t in ([j * 9 + i, (j + 1) * 9 + i + 1, j * 9 + i + 1], [j * 9 + i, (j + 1) * 9 + i, (j + 1) * 9 + i + 1])]; m.add(V, N, uv('bark', .52 + .46 * np.tile(np.arange(9) / 8, 3), np.repeat([.1, .5, .9], 9)), np.tile([.30, .25, .17], (27, 1)) if kind == 'fan' else np.tile([.30, .33, .18], (27, 1)), np.zeros(27), T); P, N, U, C, S, T = m.done(); k = REACH[kind] / float(np.percentile(np.hypot(P[:, 0], P[:, 2]), 97)); return P * k, N, U, C, S * 2, T
def bole_of_palm(rough=.55):
    """a palm's trunk one unit high, for the near ones: wide at its foot, a ring at every old leaf"""
    m = Mesh(); k = 9; Y = [0, .015, .05, .12, .25, .45, .7, .985]; W = [.33, .285, .235, .205, .19, .18, .172, .175]; a = np.arange(k + 1) / k * 2 * math.pi; e = np.stack([np.cos(a), np.zeros(k + 1), np.sin(a)], 1); V = np.concatenate([e * w + [0, y, 0] for y, w in zip(Y, W)]); T = [t for j in range(len(Y) - 1) for i in range(k) for t in ([j * (k + 1) + i, (j + 1) * (k + 1) + i, j * (k + 1) + i + 1], [j * (k + 1) + i + 1, (j + 1) * (k + 1) + i, (j + 1) * (k + 1) + i + 1])]; c = np.array([.40, .345, .28])
    m.add(V, np.tile(e, (len(Y), 1)), uv('bark', .02 + .46 * np.tile(np.arange(k + 1) / k, len(Y)), np.repeat([.02, .10, .30, .60, .95, .30, .70, .20], k + 1)), np.repeat([.80, .88, .95, 1., 1., 1., .95, .62], k + 1)[:, None] * c, np.zeros(len(V)), T); return m.done()
def box_of(P):
    """what of a shape the picture from far shows: half its breadth, its foot, its height"""
    lo = min(0., float(P[:, 1].min())) * 1.02; return [round(v, 4) for v in (float(np.abs(P[:, [0, 2]]).max()) * 1.03, lo, (float(P[:, 1].max()) - lo) * 1.02)]
def pack(out):
    """woods.bin: gzip of the length of a head, the head, the numbers: places (int16, by each shape's own scale), normals (int8), where on the sheet (uint16), colours and sway (uint8), corners (uint16).
    l: 0 whole, 1 plain; w: its trunk; far: the box each kind's picture shows"""
    H, A, B_ = [], [[] for _ in range(5)], []
    def put(name, v, l, q, w=None):
        P, N, U, C, S, T = q; k = float(np.abs(P).max()); assert len(P) < 65536; q = [np.round(P / k * 32767).astype('<i2'), np.round(N * 127).astype('i1'), np.round(np.clip(U, 0, 1) * 65535).astype('<u2'), np.round(np.concatenate([np.clip(C, 0, 1.275) / 1.275, np.clip(S, 0, 2.5)[:, None] / 2.5], 1) * 255).astype('u1'), T.astype('<u2')]
        H.append(dict(n=name, v=v, l=l, nv=len(P), nt=len(T), k=round(k, 5), **(dict(w=w) if w else {}))); [a.append(x.reshape(-1)) for a, x in zip(A, q)]; print(name, v, 'plain' if l else 'whole', len(P), 'corners', len(T), 'triangles', 'top %.2f' % P[:, 1].max(), 'reach %.2f' % np.hypot(P[:, 0], P[:, 2]).max(), flush=True)
    for name in KINDS:
        for v, o in enumerate(SPEC[name]): q = tree(o); put(name, v, 0, q, list(STEM)); v or B_.append(box_of(q[0])); v or put(name, v, 1, tree(o, True), list(STEM))
    for name in PALMS: q = palm(name, 5 + PALMS.index(name)); put(name, 0, 0, q); B_.append(box_of(q[0])); put(name, 0, 1, palm(name, 5 + PALMS.index(name), True))
    put('bole', 0, 0, bole_of_palm()); h = json.dumps(dict(units=H, far=B_), separators=(',', ':')).encode(); h += b' ' * (-(4 + len(h)) % 4); B = len(h).to_bytes(4, 'little') + h
    for a in A: b = np.concatenate(a).tobytes(); B += b + b'\0' * (-len(b) % 4)
    with gzip.GzipFile(out + '/woods.bin', 'wb', mtime=0) as f: f.write(B)
    print('woods.bin', os.path.getsize(out + '/woods.bin') // 1024, 'kB')
# ---- from far: each kind as one picture turned to the eye (its colours, and which way each dot of it looks), taken from the shape itself
FAR = 256; FARS = 4                                       # a picture's dots; pictures in a row
def lin(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def enc(c): return np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def portrait(shape, sheet, box, az, k=4):
    """the shape seen level from `az`: box (half its breadth, its foot, its height) fills the picture → colours, normals, how much of each dot is tree"""
    P, N, U, C, S, T = shape; W = FAR * k; g = math.radians(az); R = np.array([[math.cos(g), 0, math.sin(g)], [0, 1, 0], [-math.sin(g), 0, math.cos(g)]]); q, n = P @ R.T, N @ R.T; X = (q[:, 0] / box[0] * .5 + .5) * W; Y = (1 - (q[:, 1] - box[1]) / box[2]) * W; Z = q[:, 2]; col = np.zeros((W, W, 3), np.float32); nor = np.zeros((W, W, 3), np.float32); zb = np.full((W, W), -1e9); M = [sheet]
    while M[-1].shape[0] > 48: a = M[-1]; M.append((a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4)
    for a, b, c in T:
        xa, ya, xb, yb, xc, yc = X[a], Y[a], X[b], Y[b], X[c], Y[c]; ar = (xb - xa) * (yc - ya) - (xc - xa) * (yb - ya)
        if abs(ar) < 1e-6: continue
        x0, x1, y0, y1 = max(0, int(min(xa, xb, xc))), min(W, int(max(xa, xb, xc)) + 2), max(0, int(min(ya, yb, yc))), min(W, int(max(ya, yb, yc)) + 2)
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1] + .5; w1 = ((xx - xa) * (yc - ya) - (xc - xa) * (yy - ya)) / ar; w2 = ((xb - xa) * (yy - ya) - (xx - xa) * (yb - ya)) / ar; w0 = 1 - w1 - w2; z = w0 * Z[a] + w1 * Z[b] + w2 * Z[c]; I = np.nonzero((w0 >= 0) & (w1 >= 0) & (w2 >= 0) & (z > zb[y0:y1, x0:x1]))
        if not len(I[0]): continue
        w0, w1, w2, z = w0[I], w1[I], w2[I], z[I]; t = U[a] * w0[:, None] + U[b] * w1[:, None] + U[c] * w2[:, None]; H0, W0 = sheet.shape[:2]; d = abs((U[b] - U[a])[0] * (U[c] - U[a])[1] - (U[c] - U[a])[0] * (U[b] - U[a])[1]) * W0 * H0; m = M[int(np.clip(round(.5 * math.log2(max(1, d / abs(ar)))), 0, len(M) - 1))]; s = m[np.clip(((1 - t[:, 1]) * m.shape[0]).astype(int), 0, m.shape[0] - 1), np.clip((t[:, 0] * m.shape[1]).astype(int), 0, m.shape[1] - 1)]; ok = s[:, 3] > .42
        if not ok.any(): continue
        I = (I[0][ok] + y0, I[1][ok] + x0); w = np.stack([w0, w1, w2], 1)[ok]; col[I] = lin(s[ok, :3]) * (C[[a, b, c]].T @ w.T).T.clip(0, 1.2); v = (n[[a, b, c]].T @ w.T).T; nor[I] = v / np.maximum(np.linalg.norm(v, axis=1), 1e-6)[:, None]; zb[I] = z[ok]
    on = (zb > -1e8).astype(np.float32)[..., None]; f = lambda a: a.reshape(FAR, k, FAR, k, -1).mean((1, 3)); A = f(on); return f(col * on) / np.maximum(A, 1e-4), f(nor * on) / np.maximum(A, 1e-4), A[..., 0]
def spread(a, A, r=(1.5, 4, 10, 30)):
    """what is air takes on what stands beside it"""
    o = a.copy(); done = A > .30
    for s in r: g, h = cv2.GaussianBlur(a * (A > .30)[..., None], (0, 0), s), cv2.GaussianBlur((A > .30).astype(np.float32), (0, 0), s); k = ~done & (h > 1e-3); o[k] = (g / np.maximum(h, 1e-6)[..., None])[k]; done |= k
    return o
def far(out):
    """fars.webp (colours, how much is tree), farn.webp (normals), and the boxes: one picture for each kind of tree, one for each palm's head"""
    sheet = first(out + '/woods.webp').astype(np.float32) / 255; names = KINDS + PALMS; rows = (len(names) + FARS - 1) // FARS; W, H = FARS * FAR, rows * FAR; Cs = np.zeros((H, W, 4), np.float32); Ns = np.zeros((H, W, 3), np.float32) + .5
    for i, n in enumerate(names):
        q = tree(SPEC[n][0]) if n in SPEC else palm(n, 5 + PALMS.index(n)); box = box_of(q[0]); c, m, A = portrait(q, sheet, box, 35.); y, x = (i // FARS) * FAR, (i % FARS) * FAR; Cs[y:y + FAR, x:x + FAR, :3] = enc(spread(c, A)); Cs[y:y + FAR, x:x + FAR, 3] = A; m = spread(m, A); Ns[y:y + FAR, x:x + FAR] = m / np.maximum(np.linalg.norm(m, axis=-1, keepdims=True), 1e-6) * .5 + .5; print('far', n, 'cover %.2f' % (A > .5).mean(), 'box', box, flush=True)
    Image.fromarray(chained((Cs * 255).round().clip(0, 255).astype(np.uint8), FAR, FARS), 'RGBA').save(out + '/fars.webp', quality=82, method=6, exact=True, alpha_quality=60); Image.fromarray(cv2.resize((Ns * 255).round().clip(0, 255).astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_AREA)).save(out + '/farn.webp', quality=88, method=6); print('fars', os.path.getsize(out + '/fars.webp') // 1024, 'farn', os.path.getsize(out + '/farn.webp') // 1024, 'kB')
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) < 3 or 'atlas' in sys.argv[2]: atlas(out)
    if len(sys.argv) < 3 or 'shapes' in sys.argv[2]: pack(out)
    if len(sys.argv) < 3 or 'far' in sys.argv[2]: far(out)
