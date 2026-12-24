"""the pictures the flat wears: what a photograph shows square on is cut from it, the rest is drawn (helpers: van-bao-507/data/make/tex.py)"""
import sys, os, numpy as np, cv2, math
VB = '/home/claude/sonic-hub/sonic-hub-world/places/van-bao-507/data/make'; sys.path.insert(1, VB)
import importlib.util as _u
_s = _u.spec_from_file_location('vtex', VB + '/tex.py'); os.makedirs('/home/claude/vb/make/tex', exist_ok=True); vt = _u.module_from_spec(_s); _s.loader.exec_module(vt); vt.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
from pic import *
hexc, noise, fbm, warp, mix, normal, save, wood, tiles = vt.hexc, vt.noise, vt.fbm, vt.warp, vt.mix, vt.normal, vt.save, vt.wood, vt.tiles
def floorboards():
    """the hall's laminate: boards 11.5 cm by 81 cm along Z. The picture is the floor itself, seen from above in 2023: the ground under a camera tilted 22 degrees, found from where the boards' joints run together"""
    im = photo('floor'); h, w = im.shape[:2]; f = 1270 * w / 1280.; cx, cy = w / 2, h / 2; K = 1280 / 1600.
    up = lambda x, y: np.array([x * K - cx, y * K + 600 - cy, f])
    L = [np.cross(up(790, 55), up(767, 972)), np.cross(up(930, 55), up(942, 972)), np.cross(up(320, 442), up(150, 1383)), np.cross(up(1072, 60), up(1140, 1300))]; V = np.linalg.svd(np.array([l / np.linalg.norm(l) for l in L]))[2][-1]; V = V * np.sign(-V[1])
    J = [np.cross(up(313, 443), up(470, 447)), np.cross(up(938, 690), up(1102, 692)), np.cross(up(567, 1273), up(757, 1277))]; H = np.linalg.svd(np.array([l / np.linalg.norm(l) for l in J]))[2][-1]; H = H * np.sign(H[0]); H = H - (H @ V) * V; H /= np.linalg.norm(H); n = np.cross(V, H); n = n * np.sign(n[2])
    g = lambda d: (lambda p: (p @ H, p @ V))(d / (d @ n)); b0, b1 = g(up(767, 960))[0], g(up(942, 960))[0]; pw = b1 - b0; m = pw / .115; PX = 1264
    # ground picture: x across the boards, y along them, PX a metre
    x0, x1 = g(up(250, 700))[0], g(up(1240, 700))[0]; y0, y1 = g(up(800, 1340))[1], g(up(800, 90))[1]; W, Hh = int((x1 - x0) / m * PX), int((y1 - y0) / m * PX); X, Y = np.meshgrid(x0 + (np.arange(W) + .5) / PX * m, y1 - (np.arange(Hh) + .5) / PX * m); P = X[..., None] * H + Y[..., None] * V + n; u = P[..., 0] / P[..., 2] * f + cx; v = P[..., 1] / P[..., 2] * f + cy
    big = photo('floor', True); s = big.shape[1] / w; q = cv2.remap(big, (u * s).astype(np.float32), (v * s).astype(np.float32), cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); q = even(q, 210, .12); cv2.imwrite(f'{SRC}/sheets/floor_flat.jpg', np.clip(q, 0, 255).astype(np.uint8)[..., ::-1])
    c0 = (b0 - x0) / m * PX; bw = .115 * PX; n0 = int(np.ceil(-c0 / bw)); cols = [c0 + i * bw for i in range(n0, int((W - c0) / bw))]; print('ground', W, Hh, 'boards', len(cols), 'tilt', round(math.degrees(math.acos(abs(n[2]))), 1))
    return q, cols, bw
def boards(W=2048, H=1024):
    """eight boards across by two long: 1.62 m along the picture's u (the boards' length), .92 m across"""
    q, _, _ = floorboards(); src = [(320, 460, 2, 1092), (169, 312, 190, 1138), (18, 163, 430, 1138), (478, 602, 4, 850), (763, 878, 414, 1138), (613, 754, 4, 636)]; rs = np.random.default_rng(7); n = 8; bh = H // n; L = W // 2; out = np.zeros((H, W, 3), np.float32); hm = np.zeros((H, W), np.float32); order = [0, 1, 2, 3, 4, 5]; deck = []; mean = q[:, :750].reshape(-1, 3).mean(0); last = None; offs = [0, .37, .71, .22, .55, .86, .43, .13]
    for j in range(n):
        for b in range(2):
            if not deck: deck = list(rs.permutation(order)); 
            i = deck.pop(0); x0, x1, y0, y1 = src[i]; p = q[y0:y1, x0:x1].transpose(1, 0, 2); p = p[::-1] if rs.random() < .5 else p; p = p[:, ::-1] if rs.random() < .5 else p; p = cv2.resize(p.astype(np.float32).copy(), (L, bh), interpolation=cv2.INTER_AREA if p.shape[1] > L else cv2.INTER_CUBIC); p = p + (mean - p.reshape(-1, 3).mean(0)) * .55; p = p * rs.normal(1, .05)
            X = (np.arange(L) + int(offs[j] * L) + b * L) % W; out[j * bh:(j + 1) * bh, X] = p; e = np.ones((bh, L), np.float32); e[:, :2] = 0; e[:, -1:] = 0; hm[j * bh:(j + 1) * bh, X] = e; out[j * bh:(j + 1) * bh, X[:2]] *= .42; out[j * bh:(j + 1) * bh, X[-1]] *= .7
        out[j * bh:j * bh + 2] *= .5; hm[j * bh:j * bh + 2] = 0
    g = out.mean(2); fine = (g - cv2.GaussianBlur(g, (0, 0), 5)) * .035; save('boards', out, 88); save('boards_n', normal(cv2.GaussianBlur(hm, (0, 0), .9) * 1.6 + fine, .5), 86); return out
# ── stone ──
def ledger(W, H, m, pal, seed, row=(.022, .045), run=(.07, .26), rough=.5, wrap=True, gap=.38):
    """a wall of thin split stones: m its size in metres (across, up); pal: colours; → picture, heights (px)"""
    rs = np.random.default_rng(seed); px = W / m[0]; im = np.zeros((H, W, 3), np.float32); hm = np.zeros((H, W), np.float32); f = fbm(H, W, m[1] * 22, m[0] * 11, seed + 1, 5, .62); g = fbm(H, W, m[1] * 60, m[0] * 14, seed + 2, 3, .6); st = fbm(H, W, m[1] * 5, m[0] * 4, seed + 3, 4, .6); y = 0; P = [hexc(c) for c in pal]
    while y < H:
        h = int(rs.uniform(*row) * px); h = H - y if H - y - h < row[0] * px * .7 else h; x = 0; off = int(rs.integers(W)) if wrap else 0
        while x < W:
            w = int(rs.uniform(*run) * px); w = W - x if W - x - w < run[0] * px * .6 else w; X = (np.arange(x, x + w) + off) % W; c = P[rs.integers(len(P))] * rs.normal(1, .09); z = rs.uniform(0, 1); tilt = rs.normal(0, .5); yy = slice(y, y + h); a = f[yy][:, X]; b = g[yy][:, X]; s_ = st[yy][:, X]; q = c * (1 - rough * .55 + rough * 1.1 * a)[..., None] * (.86 + .28 * b)[..., None]; k = np.clip((s_ - .52) * 3, 0, .55); q = q * (1 - k[..., None] * .35); im[yy][:, X] = 0
            for r_ in range(h): im[y + r_, X] = q[r_]; hm[y + r_, X] = z * 9 + a[r_] * 7 + tilt * (r_ / h - .5) * 6
            e = max(1, int(px * .0022)); im[y:y + e, X] *= gap; hm[y:y + e, X] = -8; im[y:y + h, X[:e]] *= gap + .08; hm[y:y + h, X[:e]] = -8; x += w
        y += h
    return im, hm
YEL = ('c6a45c', 'b8934c', 'd3b66f', 'c9ad70', 'ad8a4c', 'cfa858', 'bf9f66', 'd9c388', 'a98148'); SLATE = ('54585c', '484c50', '5e6266', '3f4346', '666a6c'); ORANGE = ('a8643a', 'b06f42', '9c5832', 'b87a4c', 'a45f3e'); DARK = ('4a4038', '3a3430', '5a4a3e', '463a34', '302c2a'); BUFF = ('c8bfa6', 'd2cab4', 'bdb296', 'c4b794')
def shape(S, poly, m, fine=8):
    """an outline in metres (x to the right, y up) → 0…1 over the picture"""
    W, H = S; p = np.array(poly, float); q = np.stack([p[:, 0] / m[0] * W, H - p[:, 1] / m[1] * H], 1); k = np.zeros((H, W), np.uint8); cv2.fillPoly(k, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return k.astype(np.float32) / 255
def arcs(c, r0, r1, a0, a1, n=24):
    """a band of a ring from angle a0 to a1 (degrees, anticlockwise from the right)"""
    a = np.radians(np.linspace(a0, a1, n)); return [(c[0] + r1 * math.cos(t), c[1] + r1 * math.sin(t)) for t in a] + [(c[0] + r0 * math.cos(t), c[1] + r0 * math.sin(t)) for t in a[::-1]]
def lay_(im, hm, k, src, lift=0):
    q, z = src; h, w = im.shape[:2]; return im * (1 - k[..., None]) + q[:h, :w] * k[..., None], hm * (1 - k) + (z[:h, :w] + lift) * k
def rim(im, k, w=2, d=.45): e = np.abs(k - cv2.GaussianBlur(k, (0, 0), w)); return im * (1 - np.clip(e * 2.2, 0, 1) * (1 - d))[..., None]
def sandstone(W, H, m, seed, brick=(.2, .1), pal=ORANGE, shift=.5, wavy=1.):
    """sawn sandstone in courses, with its flowing veins"""
    nx, ny = max(1, round(m[0] / brick[0])), max(1, round(m[1] / brick[1])); k, e, r, u, v = tiles(H, W, nx, ny, 3, seed, shift); f = fbm(H, W, m[1] * 5, m[0] * 3, seed + 1, 4, .55); vein = np.sin((f * 9 + v * .8 + r[..., 1] * 6) * 2 * np.pi * wavy) * .5 + .5; P = np.array([hexc(c) for c in pal]); c = P[(r[..., 0] * len(pal)).astype(int) % len(pal)]; g = fbm(H, W, m[1] * 40, m[0] * 40, seed + 5, 3); q = c * (.80 + .22 * vein + .2 * (g - .5))[..., None]; j = np.clip(e / 1.5, 0, 1); return q * (.35 + .65 * j[..., None]), np.clip(e, 0, 4) * 1.6 + vein * 2.5 + f * 6
def pebbles(W, H, m, seed, size, pal):
    """round stones pressed close"""
    rs = np.random.default_rng(seed); px = W / m[0]; n = int(m[0] * m[1] / size ** 2 * 1.5); P = rs.random((n, 2)) * [W, H]; y, x = np.mgrid[0:H, 0:W]; from scipy.spatial import cKDTree
    d, i = cKDTree(P).query(np.stack([x, y], -1).reshape(-1, 2), k=2); b = (d[:, 1] - d[:, 0]).reshape(H, W) / (size * px); i = i[:, 0].reshape(H, W); C = np.array([hexc(c) for c in pal]); c = C[rs.integers(0, len(C), n)][i] * rs.normal(1, .12, n)[i][..., None]; h = np.clip(b * 2.4, 0, 1) ** .6; return c * (.3 + .75 * h)[..., None], h * 14
def mural():
    """the two notes in stone at the balcony's south-west end (photographs of 1/2014 and 7/2014): 1.30 by 2.16 m; x runs from the room's side outwards, as seen from the balcony. Its foot, behind the plants in every photograph, is carried on as it starts"""
    m = (1.30, 2.16); W, H = 1024, 1700; S = (W, H); im, hm = ledger(W, H, m, YEL, 21, (.03, .05), (.08, .27), wrap=False); sl = ledger(W, H, m, SLATE, 22, (.035, .05), (.08, .2), .42, False, .6); br = sandstone(W, H, m, 23, (.075, .19)); dk = ledger(W, H, m, DARK + ('6a4a34',), 24, (.022, .04), (.06, .2), .7, False, .3); og = ledger(W, H, m, ORANGE, 25, (.05, .07), (.12, .2), .5, False)
    low = [(0, 0), (0, .46), (.2, .47), (.30, .44), (.40, .33), (.5, .25), (.62, .24)] + [(.62 + .47 * math.sin(a), .74 - .50 * math.cos(a)) for a in np.linspace(.1, 1.45, 14)] + [(1.13, .98), (1.30, 1.02), (1.30, 0)]; k = shape(S, low, m); im, hm = lay_(im, hm, k, dk, -3); im = rim(im, k); k = shape(S, [(0, .13), (0, .25), (.24, .25), (.24, .20), (.42, .20), (.42, .13)], m); im, hm = lay_(im, hm, k, og, -2)
    J = [(.85, 2.16), (.96, 2.16), (.96, .92)] + [(.69 + .27 * math.cos(a), .88 - .33 * math.sin(a)) for a in np.linspace(0, 2.35, 22)] + [(.42, .62), (.42, .86)] + [(.60, .84)] + [(.69 + .16 * math.cos(a), .90 - .10 * math.sin(a)) for a in np.linspace(1.6, 0, 9)] + [(.85, .96)]
    for q in ([(.04, 1.54), (.41, 1.54), (.41, 1.93), (0, 1.93), (0, 1.865), (.04, 1.865)], [(.41, 1.785), (1.18, 1.785), (1.18, 1.84), (.41, 1.84)], [(.41, 1.61), (1.27, 1.61), (1.27, 1.665), (.41, 1.665)], J): k = shape(S, q, m); im, hm = lay_(im, hm, k, sl, 2); im = rim(im, k, 1.6, .5)
    B = [(.555, 1.885), (.632, 1.885), (.632, 1.02)] + [(.405 + .227 * math.cos(a), 1.03 - .215 * math.sin(a)) for a in np.linspace(0, 2.6, 22)] + [(.20, .965), (.20, 1.075), (.27, 1.05)] + [(.40 + .155 * math.cos(a), 1.08 - .09 * math.sin(a)) for a in np.linspace(2.3, 0, 12)] + [(.555, 1.12)]
    k = shape(S, B, m); im, hm = lay_(im, hm, k, br, 6); im = rim(im, k, 1.6, .4)
    c = (.325, 1.29); k = shape(S, arcs(c, 0, .152, 0, 360, 60), m); im, hm = lay_(im, hm, k, pebbles(W, H, m, 26, .021, ('4a4c4c', '5c5e5c', '707270', '3a3c3c', '8a8c88')), 8); k = shape(S, arcs((c[0] + .012, c[1] - .004), 0, .078, 0, 360, 40), m); im, hm = lay_(im, hm, k, pebbles(W, H, m, 27, .020, ('d8d6cc', 'c8c6bc', 'e4e2d8')), 9)
    save('mural', im, 86); save('mural_n', normal(cv2.GaussianBlur(hm, (0, 0), 1.1), .42), 82)
def muralside():
    """the same wall's two flanks: the outer post's inner face (yellow stone, a band of orange, small slates, a brown half disc) on the picture's left half, and on its right the strip beside the glass (brown splits, buff stone with a grey round and a brown one)"""
    m = (1.0, 2.16); W, H = 800, 1700; S = (W, H); im, hm = ledger(W, H, m, YEL, 31, (.03, .05), (.08, .2), wrap=False); og = sandstone(W, H, m, 32, (.13, .085)); sl = ledger(W, H, m, SLATE, 33, (.04, .06), (.1, .2), .4, False); dk = ledger(W, H, m, DARK + ('7a5236', '8a6038'), 34, (.018, .035), (.05, .16), .8, False, .3); bf = ledger(W, H, m, BUFF, 35, (.012, .024), (.04, .1), .4, False, .6); br = sandstone(W, H, m, 36, (.3, .3), ('5a3422', '64392a'))
    for q, s_, z in (([(.31, 0), (.5, 0), (.5, 2.16), (.31, 2.16)], og, 0), ([(0, 0), (.5, 0), (.5, .75), (.3, .9), (.12, .86), (0, .92)], dk, -2), ([(.20, 1.90), (.36, 1.90), (.36, 1.945), (.20, 1.945)], sl, 3), ([(.23, 1.70), (.38, 1.70), (.38, 1.745), (.23, 1.745)], sl, 3), ([(.02, 1.12)] + [(.02 + .10 * math.sin(a), 1.36 - .24 * math.cos(a)) for a in np.linspace(0, math.pi, 20)] + [(.02, 1.60)], br, 5), ([(.5, 0), (1, 0), (1, 2.16), (.5, 2.16)], dk, 0), ([(.62, .20), (.98, .20), (.98, 1.42), (.86, 1.55), (.72, 1.55), (.62, 1.40)], bf, 6), ([(.8 + .13 * math.cos(a), 1.12 + .26 * math.sin(a)) for a in np.linspace(0, 6.28, 30)], sl, 8), ([(.68, .55), (.93, .50), (.95, .84), (.80, .92), (.66, .80)], og, 8)): k = shape(S, q, m); im, hm = lay_(im, hm, k, s_, z); im = rim(im, k, 1.6, .5)
    save('muralside', im, 84); save('muralside_n', normal(cv2.GaussianBlur(hm, (0, 0), 1.1), .42), 80)
def parapet():
    """the parapet's inner face, 4.1 m from the south-west end to the pier, .74 high: slate rising into orange sandstone with a bass clef, a black line, then buff stone with slanting slates like a keyboard, orange again (photographs of 13/7/2014, 25/9/2016, 9/1/2017)"""
    m = (4.12, .74); W, H = 2048, 368; S = (W, H); im, hm = sandstone(W, H, m, 41, (.21, .10)); sl = ledger(W, H, m, SLATE, 42, (.03, .05), (.1, .25), .4, False, .6); dk = ledger(W, H, m, DARK, 43, (.02, .04), (.08, .2), .6, False, .4); bf = ledger(W, H, m, YEL + BUFF, 44, (.02, .03), (.08, .2), .45, False, .7); bk = (np.full((H, W, 3), 34, np.float32), np.zeros((H, W), np.float32))
    band = lambda P, w: (lambda q, n: [tuple(v) for v in q + n * w / 2] + [tuple(v) for v in (q - n * w / 2)[::-1]])(np.array(P, float), (lambda t: np.stack([-t[:, 1], t[:, 0]], 1) / np.linalg.norm(t, axis=1, keepdims=True))(np.gradient(np.array(P, float), axis=0)))
    L = [([(0, 0), (0, .74), (.35, .74), (.75, .45), (1.05, .25), (1.6, .10), (1.8, 0)], dk, -2), ([(0, 0), (0, .74), (.16, .74), (.40, .40), (.7, .12), (.8, 0)], sl, 0), ([(2.05, 0), (2.25, .74), (3.35, .74), (3.25, 0)], bf, 0)]
    t = np.linspace(0, 1, 30); L.append((band([(1.55 + .75 * q, .02 + .72 * q ** 2.1) for q in t], .035), bk, 2))
    for i in range(5): x = 2.36 + i * .19; L.append(([(x, .42 - i * .02), (x + .15, .30 - i * .02), (x + .17, .37 - i * .02), (x + .02, .49 - i * .02)], sl, 4))
    clef = [(1.02, .37), (1.045, .40), (1.09, .415), (1.14, .40), (1.175, .355), (1.17, .29), (1.12, .22), (1.04, .165), (1.10, .235), (1.135, .30), (1.13, .355), (1.09, .385), (1.05, .375)]; L += [(clef, bk, 5), ([(1.055 + .03 * math.cos(a), .36 + .03 * math.sin(a)) for a in t * 6.28], bk, 5), ([(1.225 + .018 * math.cos(a), .355 + .018 * math.sin(a)) for a in t * 6.28], bk, 5), ([(1.225 + .018 * math.cos(a), .285 + .018 * math.sin(a)) for a in t * 6.28], bk, 5)]
    L.append(([(3.45, .74), (3.62, .74), (4.12, .20), (4.12, 0), (3.95, 0)], sl, 0))
    for q, s_, z in L: k = shape(S, q, m); im, hm = lay_(im, hm, k, s_, z); im = rim(im, k, 1.2, .5)
    save('parapet', im, 86); save('parapet_n', normal(cv2.GaussianBlur(hm, (0, 0), .9), .4), 82)
def oldslate():
    """the split brown and grey stone the balcony's end wore before (photograph of 20/8/2013), as a picture that repeats: 1.3 by 1.3 m"""
    im, hm = ledger(1024, 1024, (1.3, 1.3), ('6b5a4a', '7d6650', '5a5048', '8a6e50', '4e4a46', '66605a', '946a44', '706a62', '5e4a3a', '857a6a'), 51, (.014, .034), (.06, .28), .75, True, .28); save('oldslate', im, 84); save('oldslate_n', normal(cv2.GaussianBlur(hm, (0, 0), 1.), .5), 82)
# ── cloth, paper, tiles, wood ──
def weave(S, w=1.): y, x = np.mgrid[0:S[0], 0:S[1]].astype(np.float32); return (np.sin(x * np.pi / 2 * w) * .5 + .5) * (np.sin(y * np.pi / 2 * w) * .5 + .5)
def stripes():
    """the striped blinds' cloth: navy, cream, taupe, cream (photographs of 4/7/2014): .38 m across the picture's u"""
    S = 512; x = (np.arange(S) + .5) / S; c = np.zeros((S, S, 3), np.float32); cr, nv, tp, lt = (hexc(q) for q in ('ece6d6', '34363f', '9d8c78', 'd8cfbc')); c[:] = cr
    for a, b, q in ((.02, .17, nv), (.35, .52, tp), (.60, .62, lt), (.86, .88, lt)): k = np.clip((x - a) * S, 0, 1) * np.clip((b - x) * S, 0, 1); c = c * (1 - k[None, :, None]) + q * k[None, :, None]
    f = fbm(S, S, 30, 30, 61, 3); w = weave((S, S)); save('stripes', c * (.90 + .1 * w + (f - .5) * .1)[..., None], 88)
def oldcurtain():
    """the seller's curtains: thin cream cloth with stitched rings, .7 m"""
    S = 768; c = np.full((S, S, 3), hexc('ece5d2')); f = fbm(S, S, 9, 40, 63, 3); c *= (.93 + .1 * f)[..., None]; im = c.astype(np.uint8).copy(); rs = np.random.default_rng(5)
    for _ in range(9):
        x, y = rs.integers(60, S - 60, 2); r = int(rs.integers(36, 62))
        for q in range(4): cv2.ellipse(im, (int(x + rs.normal(0, 4)), int(y + rs.normal(0, 4))), (r - q * 5, int((r - q * 5) * rs.uniform(.9, 1))), float(rs.uniform(0, 180)), 0, 360, (176, 160, 128), 1, cv2.LINE_AA)
    save('oldcurtain', im, 84)
def skypaper():
    """blue sky with small clouds, the paper in the ceiling's recess: 1.1 m"""
    S = 1024; y, x = np.mgrid[0:S, 0:S].astype(np.float32); b = fbm(S, S, 7, 5, 71, 4, .55); a = fbm(S, S, 26, 13, 73, 4, .6); k = np.clip((b * .55 + a * .62 - .585) * 9, 0, 1); d = np.clip((np.roll(k, 9, 0) - k) * .8, 0, .5); c = mix(hexc('2f8fb4'), hexc('4aa3c4'), fbm(S, S, 3, 3, 75, 3)); c = mix(c, hexc('eef3f4'), k * .96); c = c * (1 - .28 * d)[..., None]; save('skypaper', c, 84)
def kitchentiles():
    """the pale green glass-like tile with its lattice of raised lines: a diamond 10 by 10 cm; picture .4 m"""
    S = 512; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S * 4; a = np.abs(((x + y) % 1) - .5) * 2; b = np.abs(((x - y) % 1) - .5) * 2; l = np.maximum(np.clip((a - .86) * 10, 0, 1), np.clip((b - .86) * 10, 0, 1)); f = fbm(S, S, 5, 5, 81, 3); t = np.maximum(np.clip(1 - np.abs((x % 2) - 0) * 60, 0, 1), np.clip(1 - np.abs((y % 4)) * 60, 0, 1)); c = mix(hexc('8fb7a3'), hexc('a9cbb9'), f * .7 + l * .45); c = mix(c, hexc('7f9c8d'), t * .6); save('greentile', c, 86); save('greentile_n', normal(cv2.GaussianBlur(l * 7 + (1 - np.maximum(a, b)) * 3, (0, 0), 1.6) - t * 2, .55), 84)
def bathtiles():
    S = 512; f = fbm(S, S, 6, 6, 83, 4); k, e, r, u, v = tiles(S, S, 2, 1, 3, 84); y, x = np.mgrid[0:S, 0:S].astype(np.float32); em = (np.sin(x * .39) * np.sin(y * .39) > .2).astype(np.float32); j = np.clip(e / 1.4, 0, 1)[..., None]; save('walltop', (mix(hexc('dcd9dc'), hexc('eceaec'), f) * (.62 + .38 * j)), 84); save('walltop_n', normal(np.clip(e, 0, 4) + cv2.GaussianBlur(em, (0, 0), 1.2) * .8, .4), 80); save('wallfoot', mix(hexc('cbb6a0'), hexc('dcc9b4'), f) * (.65 + .35 * j), 84)
    k, e, r, u, v = tiles(S, S, 2, 2, 5, 86); save('bathfloor', mix(hexc('7d6a58'), mix(hexc('b89468'), hexc('cdae84'), f * .8 + r[..., 0] * .3), np.clip(e / 1.4, 0, 1)), 84)
    im = np.full((128, 512, 3), hexc('d9c08a')); d = (np.arange(512) // 64) % 4; im[:, d == 0] = hexc('2f2a26'); im[:, d == 1] = hexc('e6d9b4'); im = im.astype(np.uint8).copy(); [cv2.rectangle(im, (x + 14, 34), (x + 50, 94), (196, 158, 96), 3) for x in range(0, 512, 64)]; im[:8] = im[-8:] = hexc('5a4634'); save('bathband', im, 84)
def greygranite():
    """the kitchen's floor: grey granite, slabs 40 cm; picture .8 m (photograph of 10/3/2015)"""
    S = 1024; a = noise(S, S, 330, 330, 91); b = noise(S, S, 190, 190, 92); c = noise(S, S, 95, 95, 93); g = 128 + (a - .5) * 90 + (b - .5) * 80 - np.clip((c - .62) * 3, 0, 1) * 62; im = np.stack([g, g * 1.0, g * 1.01], 2); k, e, r, u, v = tiles(S, S, 2, 2, 3, 94); im = im * (.94 + .1 * r[..., :1]) * (.5 + .5 * np.clip(e / 1.5, 0, 1))[..., None]; save('greygranite', im, 80)
def woods():
    W_ = lambda n, b, d, l, s, m=(1.2, .6), rings=9, wild=.4, pores=.7, fig=.35: save(n, wood(512, 1024, b, d, l, s, m, rings, wild, pores, fig), 84)
    W_('joinery', '#74432d', '#593120', '#8d5a3f', 201, (1.6, .6), 11, .35, .8, .28); W_('cabinet', '#93482a', '#743418', '#ae5f3a', 202, (1.0, .5), 7, .6, .6, .28); W_('walnut', '#8d6a4b', '#6a4c34', '#a8855f', 203, (1.4, .5), 16, .3, .7, .5); W_('altarwood', '#ac7c30', '#8c6120', '#c4954a', 204, (1.0, .5), 8, .5, .5, .2); W_('diningwood', '#b5834f', '#9d6d3a', '#c99a66', 205, (1.0, .5), 9, .4, .6, .16); W_('yellowboard', '#b99a4c', '#95782f', '#d2b76c', 206, (1.6, .8), 7, .5, .8); W_('bookcase', '#96622f', '#7f5024', '#ad7a44', 207, (1.0, .5), 8, .5, .6, .16); W_('bedwood', '#7e3a1c', '#5e2712', '#9a5230', 208, (1.4, .5), 8, .5, .5)
def rug(X0=.55, X1=3.82, Z0=5.15, Z1=7.12):
    """the taupe rug with its big leaves, orange and yellow and white, each laid where a photograph of 2/2/2014 has it (worked out from the low table's corners); drawn anew. Its far end lies under chaise and table"""
    K = 470 * 2; W, H = int((X1 - X0) * K), int((Z1 - Z0) * K); f = fbm(H // 4, W // 4, 34, 56, 211, 4); im = np.full((H // 4, W // 4, 3), hexc('b9ab99')) * (.93 + .13 * f)[..., None]; im = cv2.resize(im.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); rs = np.random.default_rng(9); at = lambda x, z: np.array([(x - X0) * K, (z - Z0) * K])
    O, Y, C = np.array(hexc('b75a2d')), np.array(hexc('d8ab55')), np.array(hexc('e8e2d4')); VO, VC = np.array(hexc('8a5a30')), np.array(hexc('7c6a4a'))
    def lobe(c, tip, w, col, bend=.0, speck=False):
        c, tip = np.array(c), np.array(tip); d = tip - c; l = np.hypot(*d); a = d / l; n = np.array([-a[1], a[0]]); t = np.linspace(0, 1, 40); pr = w * np.sin(np.pi * t ** .92) ** 1.12 * (1 - .10 * t); mid = c + np.outer(t, d) + np.outer(np.sin(np.pi * t) * bend, n); q = np.concatenate([mid + pr[:, None] * n, (mid - pr[:, None] * n)[::-1]])
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(at(q[:, 0], q[:, 1]).T * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; y0, y1 = np.flatnonzero(m.max(1))[[0, -1]]; x0, x1 = np.flatnonzero(m.max(0))[[0, -1]]; r = np.s_[y0:y1 + 1, x0:x1 + 1]; yy, xx = np.mgrid[y0:y1 + 1, x0:x1 + 1]; u = ((np.stack([xx, yy], -1) - at(*c)) @ a) / (l * K); g = cv2.resize(rs.normal(0, 1, ((y1 - y0) // 6 + 2, (x1 - x0) // 6 + 2)).astype(np.float32), (x1 - x0 + 1, y1 - y0 + 1), interpolation=cv2.INTER_CUBIC); cc = col * (1.03 - .13 * u + .035 * g)[..., None]
        if speck: s_ = (cv2.GaussianBlur(rs.normal(0, 1, u.shape).astype(np.float32), (0, 0), 2.2) * 5 > 1.0) & (u > .38) & (np.abs(np.sin(u * 60 + g)) > .35); cc = np.where(s_[..., None], np.array(hexc('8f7f66')), cc)
        im[r] = im[r] * (1 - m[r][..., None]) + cc * m[r][..., None]; return mid
    def leaf(c, L, vein):
        """L: [(the lobe's tip, how wide, colour, how much it bends, speckled)]"""
        M = [lobe(c, *q) for q in L]
        for m in M:
            for i in range(30): a, b = at(*m[i]), at(*m[i + 1]); cv2.line(im, tuple(int(v * 16) for v in a), tuple(int(v * 16) for v in b), tuple(float(v) for v in vein), max(1, int(K * .013 * (1 - i / 34))), cv2.LINE_AA, 4)
    # the two orange ones, the white and yellow ones round them
    leaf((3.45, 5.24), [((3.36, 5.44), .060, C, .01, True), ((3.70, 5.17), .055, C, .0, True)], VC)
    leaf((3.30, 5.58), [((3.27, 5.87), .085, O, .01), ((3.03, 5.82), .085, O, -.02), ((2.62, 5.68), .080, O, .03), ((2.73, 5.17), .105, O, .05), ((3.15, 5.16), .085, O, .0), ((3.55, 5.25), .095, O, -.04), ((3.63, 5.57), .070, O, .01)], VO)
    leaf((3.02, 6.42), [((3.06, 6.92), .095, O, .02), ((3.48, 6.72), .095, O, -.03), ((3.54, 6.30), .075, O, .02), ((3.22, 6.09), .085, O, -.02), ((2.86, 6.10), .085, O, .0), ((2.62, 6.36), .080, O, .02), ((2.72, 6.76), .090, O, -.02)], VO)
    leaf((3.31, 6.93), [((3.15, 7.11), .070, Y, .0), ((3.43, 7.12), .075, Y, .0), ((3.71, 6.89), .075, Y, .02), ((3.48, 6.59), .080, C, .0, True), ((3.18, 6.70), .065, C, .0, True), ((3.10, 6.88), .055, C, .0, True)], VC)
    leaf((2.96, 5.93), [((3.00, 6.26), .075, Y, .01), ((3.22, 6.02), .070, Y, .0), ((3.12, 5.81), .060, Y, .0), ((2.98, 5.66), .060, C, .0, True), ((2.49, 5.77), .085, C, .02, True), ((2.62, 6.08), .070, C, .0, True)], VC)
    leaf((1.22, 5.95), [((1.66, 5.97), .070, Y, .0), ((1.45, 6.22), .070, Y, .0), ((1.02, 6.20), .070, C, .0, True), ((.86, 5.98), .065, C, .0, True), ((1.05, 5.72), .065, C, .0, True), ((1.42, 5.74), .060, Y, .0)], VC)
    leaf((1.42, 5.36), [((1.27, 5.17), .060, C, .0, True), ((1.58, 5.17), .060, C, .0, True), ((1.74, 5.42), .060, C, .0, True), ((1.52, 5.60), .055, Y, .0), ((1.18, 5.50), .055, Y, .0)], VC)
    leaf((.95, 6.66), [((.62, 6.55), .080, O, .0), ((.72, 7.02), .085, O, .0), ((1.12, 7.06), .085, O, .0), ((1.45, 6.80), .080, O, .0), ((1.36, 6.42), .075, O, .0), ((.92, 6.28), .080, O, .0)], VO)
    leaf((2.05, 6.62), [((1.72, 6.52), .070, Y, .0), ((1.88, 6.95), .075, C, .0, True), ((2.25, 7.00), .075, C, .0, True), ((2.42, 6.66), .070, Y, .0), ((2.12, 6.26), .070, Y, .0)], VC)
    b = int(.012 * K); e = np.array(hexc('6b5f50')); im[:b] = im[-b:] = e; im[:, :b] = im[:, -b:] = e; im = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA); h, w = im.shape[:2]; save('rug', (im * (.92 + .13 * noise(h, w, 400, 560, 213))[..., None]).clip(0, 255), 86)
def sheets():
    """bed linen: white with small dark flowers between two purple bands; blue-grey with a white grid; the pale quilt of yellow and orange checks"""
    W, H = 1024, 1024; f = fbm(H, W, 20, 20, 221, 3); w = weave((H, W)); im = np.full((H, W, 3), hexc('efeaf0')).astype(np.uint8).copy(); y = np.arange(H) / H
    for a, b in ((.08, .27), (.73, .92)): im[int(a * H):int(b * H)] = hexc('74357c'); [im.__setitem__(slice(int(c * H) - 2, int(c * H) + 2), hexc('cbb0d4')) for c in (a + .012, b - .012, a + .03, b - .03)]
    rs = np.random.default_rng(4); P = [(int((i + .5 * (j % 2)) * 64 + 20), int(j * 46 + 20)) for j in range(23) for i in range(17)]
    for x, yy in P:
        v = yy / H; band = .08 < v < .27 or .73 < v < .92; c = (206, 176, 214) if band else (70, 48, 78); r = 13 if band else 7
        if band and (x // 64) % 2: continue
        for q in range(5): a = q * 1.2566 + .3; cv2.ellipse(im, (int(x + math.cos(a) * r * .6), int(yy + math.sin(a) * r * .6)), (max(2, int(r * .5)), max(1, int(r * .3))), math.degrees(a), 0, 360, c, -1, cv2.LINE_AA)
    save('purplesheet', im * (.90 + .08 * w + (f - .5) * .08)[..., None], 84)
    S = 512; c = np.full((S, S, 3), hexc('8d9a9c')); y, x = np.mgrid[0:S, 0:S]; k = ((x % 128) < 5) | ((y % 128) < 5); k2 = ((x % 128) > 60) & ((x % 128) < 63) | ((y % 128) > 60) & ((y % 128) < 63); c[k] = hexc('dfe4e4'); c[k2] = hexc('a9b4b5'); save('gridsheet', c * (.92 + .08 * weave((S, S)))[..., None], 84)
    c = np.full((S, S, 3), hexc('dcd3bd')); q = c.copy()
    for a, b, col, o in ((40, 78, 'd8c25a', .8), (96, 104, 'a8703a', .6), (200, 260, 'c9c2ae', .7), (300, 312, 'd8824a', .8), (330, 338, '8a6a4a', .6), (420, 470, 'd9c978', .7)): c[a:b] = c[a:b] * (1 - o * .6) + hexc(col) * o * .6; c[:, a:b] = c[:, a:b] * (1 - o * .6) + hexc(col) * o * .6
    save('checkquilt', c * (.92 + .08 * weave((S, S)))[..., None], 84)
def pianocloth():
    """the cover on the piano: dark red with black waves"""
    S = 768; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; t = 2 * np.pi; a = np.sin(t * (y * 5 + .35 * np.sin(t * x * 2) + .12 * np.sin(t * x * 5 + 1))); k = np.clip((a - .18) * 6, 0, 1); f = fbm(S, S, 60, 60, 231, 3); c = mix(hexc('7c1c22'), hexc('1c1a22'), k); save('pianocloth', c * (.72 + .5 * f)[..., None], 84)
# ── pictures, painted anew: a lake between hills with peach blossom, a lotus pond, a stage on the television, a calendar ──
def dab(im, x, y, r, c, a=0., e=1., rs=None):
    cv2.ellipse(im, (int(x * 8), int(y * 8)), (max(4, int(r * 8)), max(3, int(r * e * 8))), a, 0, 360, tuple(int(np.clip(v, 0, 255)) for v in c), -1, cv2.LINE_AA, 3)
def oil(im, seed, n=26000, size=(3, 9)):
    """brush marks: the picture gone over in short strokes of its own colours"""
    rs = np.random.default_rng(seed); h, w = im.shape[:2]; src = cv2.GaussianBlur(im, (0, 0), 2.0); g = cv2.cvtColor(src, cv2.COLOR_RGB2GRAY).astype(np.float32); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=5); out = im.copy()
    for x, y in zip(rs.integers(0, w, n), rs.integers(0, h, n)): r = rs.uniform(*size); dab(out, x, y, r, src[y, x].astype(float) * rs.normal(1, .05) + rs.normal(0, 4, 3), math.degrees(math.atan2(gy[y, x], gx[y, x])) + 90 + rs.normal(0, 14), .34)
    return out
def lakepic():
    """the big landscape over the sofa (from 2017): a mountain lake, terraces, a plum tree in blossom; painted anew in the manner of such pictures, a gilt rim inside its dark frame"""
    W, H = 1360, 850; rs = np.random.default_rng(301); y, x = np.mgrid[0:H, 0:W].astype(np.float32); f = fbm(H, W, 5, 4, 302, 5, .55); t = np.clip(y / (H * .40), 0, 1); im = mix(hexc('4f86bb'), hexc('d9e2dc'), t); im = mix(im, hexc('f3efe6'), np.clip((f - .47) * 5, 0, .9) * (1 - t * .3)); im = im.astype(np.float32)
    def hill(base, h, seed, dark, mid, lit, pk, jag=.10, x0=0, x1=W):
        X = np.arange(W, dtype=np.float32); e = np.zeros(W, np.float32)
        for cx, w, a in pk: e = np.maximum(e, a * np.maximum(0, 1 - np.abs(X - cx) / w) ** 1.15)
        n1 = noise(1, W, 1, 26, seed)[0] + .5 * noise(1, W, 1, 70, seed + 1)[0]; top = base - h * np.clip(e + jag * (n1 - .75) * (e > .02), 0, None); rel = fbm(H, W, 16, 26, seed + 2, 5, .62); gx = cv2.Sobel(cv2.GaussianBlur(rel, (0, 0), 2.2), cv2.CV_32F, 1, 0, ksize=5); sh = np.clip(.5 + gx * 1.5 + (rel - .5) * .5, 0, 1); d = np.clip((y - top[None]) / h, 0, 1); q = np.where((sh < .5)[..., None], mix(hexc(dark), hexc(mid), sh * 2), mix(hexc(mid), hexc(lit), sh * 2 - 1)); q = mix(q, hexc('c9d6cf'), .22 * d); k = np.clip(y - top[None], 0, 1) * (y <= base) * (x >= x0) * (x <= x1); im[:] = im * (1 - k[..., None]) + q * k[..., None]
    L = .455 * H
    hill(L, 210, 311, '6f8fa6', '8faab6', 'c3d0d0', ((230, 230, .62), (520, 260, .78), (1080, 240, .80), (1300, 200, .7)))
    hill(L, 270, 317, '2f4f4a', '5b7f5c', 'b2bd72', ((860, 170, 1.), (760, 150, .66), (985, 160, .74)), .13)
    hill(L + 8, 250, 323, '1f3d26', '4b7631', 'b5bd4c', ((1180, 230, .78), (1360, 260, 1.)), .12)
    hill(L + 14, 230, 331, '24452a', '5a8232', 'c4c257', ((60, 270, 1.), (300, 230, .62)), .12, 0, 560)
    # the lake, the hills upside down in it
    w = fbm(H, W, 90, 7, 341, 4, .5); src = np.clip((2 * L - np.arange(H)).astype(int), 0, H - 1); r = cv2.GaussianBlur(im[src], (0, 0), sigmaX=2.5, sigmaY=5); d = np.clip((y - L) / (H - L), 0, 1); q = r * (.62 - .30 * d)[..., None] + mix(hexc('8fb6b8'), hexc('1f5a74'), d ** .7) * (.38 + .30 * d)[..., None]; q = mix(q, hexc('e6efe8'), np.clip((w - .60) * 4, 0, .55) * (1 - d * .5)); k = y > L; im[k] = q[k]
    # terraces that step down to the water at the left
    for i in range(9):
        a, b = L + 6 + i * 27, L + 40 + i * 30; e = 470 - i * 34; P = np.array([[0, a], [e * .55, a + 10], [e, a + 24 + 6 * math.sin(i)], [e * .82, b + 14], [e * .4, b + 18], [0, b + 8]]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P.astype(np.int32)], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32) / 255; g = fbm(H, W, 40, 60, 350 + i, 3); c = mix(hexc(('8f9a34', '5f7d2c', 'b5ad4a', '4f7029', '9aa23c', '6c8a32', 'bdb552', '476a28', '86963a')[i]), hexc('dccf74'), np.clip(g * 1.4 - .55, 0, .7)); im[:] = im * (1 - m[..., None]) + c * m[..., None]; cv2.polylines(im, [P[2:].astype(np.int32)], False, tuple(float(v) for v in hexc('3a4a22')), 2, cv2.LINE_AA)
    P = np.array([[0, 700], [130, 680], [300, 716], [470, 780], [560, 850], [0, 850]]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P.astype(np.int32)], 255, cv2.LINE_AA); g = fbm(H, W, 50, 60, 361, 4); im = np.where((m > 127)[..., None], mix(hexc('20331b'), hexc('6d7f35'), np.clip(g * 1.5 - .3, 0, 1)), im)
    im = oil(im.clip(0, 255).astype(np.uint8), 371, 46000, (3, 8))
    B = []
    def branch(p, a, l, w_, d_):
        if d_ == 0: return
        q_ = p
        for i in range(9): n_ = q_ + np.array([math.cos(a), math.sin(a)]) * l / 9; cv2.line(im, tuple(int(v) for v in q_), tuple(int(v) for v in n_), (52, 34, 30), max(1, int(w_ * (1 - i / 13))), cv2.LINE_AA); q_ = n_; a += rs.normal(0, .16); B.append(q_.copy())
        for s_ in (-1, 1): branch(q_ - (q_ - p) * rs.uniform(0, .5), a + s_ * rs.uniform(.3, .75), l * rs.uniform(.55, .78), w_ * .62, d_ - 1)
    branch(np.array([250., 800.]), -.72, 290, 17, 5); branch(np.array([330., 812.]), -.36, 230, 11, 4)
    for q_ in B:
        for _ in range(4): x0, y0 = q_ + rs.normal(0, 11, 2); c = hexc(('e0708c', 'eda0b2', 'c9466a', 'f7d6da', 'd85a78')[rs.integers(5)]); r_ = rs.uniform(2.6, 4.2); [dab(im, x0 + r_ * math.cos(b), y0 + r_ * math.sin(b), r_ * .8, c, 0, .85) for b in np.arange(5) * 1.2566 + rs.uniform(0, 1)]; dab(im, x0, y0, 1.2, hexc('8f2038'))
    for _ in range(150):                                                             # reeds and small flowers by the near shore
        x0 = rs.uniform(760, 1330); y0 = rs.uniform(720, 846); c = hexc(('1f4030', '37603a', '6d8a3c')[rs.integers(3)]); a = rs.normal(0, .22); [cv2.line(im, (int(x0 + 60 * u * math.sin(a) * u), int(y0 - 60 * u)), (int(x0 + 60 * (u + .25) * math.sin(a) * (u + .25)), int(y0 - 60 * (u + .25))), tuple(int(v) for v in c), 2, cv2.LINE_AA) for u in (0, .25, .5, .75)]; rs.random() < .35 and dab(im, x0 + 60 * math.sin(a), y0 - 62, 4, hexc(('e8b8c6', 'f1ead6', 'd96a86')[rs.integers(3)]))
    im = im.astype(np.float32); e = 22; g = np.minimum(np.minimum(x, W - 1 - x), np.minimum(y, H - 1 - y)); rim = mix(hexc('6e5324'), hexc('e2c877'), np.clip(.5 + .5 * np.sin(g / e * math.pi * 1.6 + .4), 0, 1)) * (.86 + .28 * fbm(H, W, 80, 120, 381, 3))[..., None]; im = np.where((g < e)[..., None], rim, im * np.clip((g - e) / 14, .55, 1)[..., None]); save('lakepic', im.clip(0, 255), 86)
def lotuspic():
    W, H = 800, 640; rs = np.random.default_rng(351); f = fbm(H, W, 6, 6, 352, 5, .6); im = mix(hexc('1f4038'), hexc('6f9488'), f).astype(np.uint8).copy(); im = oil(im, 353, 9000)
    def pad(x, y, r, e, c, a=0): dab(im, x, y, r, hexc(c), a, e); [cv2.line(im, (int(x), int(y)), (int(x + r * .92 * math.cos(b)), int(y + r * e * .92 * math.sin(b))), tuple(int(v) for v in hexc(c) * 1.25), 1, cv2.LINE_AA) for b in np.arange(11) * .571]; dab(im, x, y, r * .1, hexc(c) * 1.4)
    for _ in range(46): x, y = rs.uniform(0, W), rs.uniform(230, H); s = .5 + (y - 200) / 480; pad(x, y, rs.uniform(38, 70) * s, rs.uniform(.38, .6), ('2f6a48', '3f8058', '5a9a5c', '7ab06a', '2a5a52', '4a7fa0')[rs.integers(6)], rs.uniform(-12, 12))
    def flower(x, y, r, c0, c1):
        for ring, n, l in ((1., 9, 1.), (.72, 7, .85), (.45, 5, .7)):
            for i in range(n): b = -math.pi / 2 + (i - (n - 1) / 2) * 2.5 / n * ring + rs.normal(0, .05); px, py = x + math.cos(b) * r * .55 * l, y + math.sin(b) * r * .62 * l; dab(im, px, py, r * .5 * l, hexc(c0) * (.8 + .25 * ring) + (hexc(c1) - hexc(c0)) * (1 - ring), math.degrees(b), .36)
        dab(im, x, y - r * .1, r * .16, hexc('e8c85a'))
    for x, y, r in ((210, 170, 58), (330, 110, 44), (440, 190, 62), (560, 130, 50), (650, 230, 46), (300, 260, 40), (120, 90, 34), (520, 270, 38)): cv2.line(im, (int(x), int(y)), (int(x + rs.normal(0, 24)), int(y + 200)), (62, 104, 60), 4, cv2.LINE_AA); flower(x, y, r, 'e6b4c4', 'fbf0f2')
    save('lotuspic', oil(im, 355, 9000, (2, 5)), 84)
def tvshow():
    """a concert, far off: beams of coloured light over a dark crowd"""
    W, H = 768, 432; rs = np.random.default_rng(361); y, x = np.mgrid[0:H, 0:W].astype(np.float32); im = np.zeros((H, W, 3), np.float32); im += hexc('1a1440') * (1 - y / H)[..., None]
    for cx, a, c in ((90, .35, '5a3aff'), (210, .1, 'b43aff'), (330, -.08, '3a6aff'), (430, .06, 'ff4a9a'), (560, -.2, '7a4aff'), (690, -.4, '3a9aff')): d = np.abs((x - cx) - np.tan(a) * (y + 10)); im += (np.exp(-(d / (14 + y * .09)) ** 2) * (1 - y / H * .9) * .85)[..., None] * hexc(c)
    im += np.exp(-((x - 384) / 260) ** 2 - ((y - 262) / 40) ** 2)[..., None] * hexc('ffb070') * .8; k = (np.abs(y - 292) < 9); im[k] = im[k] * .3 + hexc('e8963a') * .7; im = np.clip(im, 0, 255).astype(np.uint8).copy(); cv2.ellipse(im, (470, 252), (6, 20), 0, 0, 360, (210, 40, 60), -1, cv2.LINE_AA); cv2.circle(im, (470, 226), 6, (238, 190, 150), -1, cv2.LINE_AA)
    for _ in range(2600): a, b = rs.uniform(0, W), 300 + rs.beta(1.2, 1) * 140; r = 3 + (b - 300) / 16; c = np.array([40, 26, 70]) * rs.uniform(.4, 1.6) + (rs.random() < .12) * np.array([90, 50, 130]); dab(im, a, b, r, c, 0, 1.2)
    save('tvshow', im, 84)
def calend():
    """the wall calendar: a vase of flowers and columns of days, nothing to read"""
    W, H = 360, 700; im = np.full((H, W, 3), 246, np.uint8); rs = np.random.default_rng(371); im[:380] = (236, 240, 238); cv2.ellipse(im, (150, 300), (34, 52), 0, 0, 360, (90, 120, 100), -1, cv2.LINE_AA)
    for _ in range(170): a, r = rs.uniform(0, 6.28), rs.uniform(0, 90) ** 1.0; x, y = 150 + math.cos(a) * r, 180 + math.sin(a) * r * .8; dab(im, x, y, rs.uniform(5, 13), hexc(('e8c84a', 'f0dc8a', '5a8a4a', 'f4f0e4', '7a5aa0')[rs.integers(5)]), rs.uniform(0, 180), .7)
    for i in range(7):
        for j in range(5): cv2.rectangle(im, (30 + i * 44, 440 + j * 34), (52 + i * 44, 456 + j * 34), (196, 60, 50) if i == 6 else (60, 66, 80), -1)
    cv2.rectangle(im, (30, 400), (190, 420), (90, 110, 140), -1); cv2.rectangle(im, (30, 640), (330, 652), (196, 60, 50), -1); save('calend', im, 82)
def leafcloth():
    """the oilcloth of 25/9/2016: white, with green and grey leaves"""
    S = 1024; im = np.full((S, S, 3), 238, np.uint8); rs = np.random.default_rng(421)
    def split(x, y, r, a, c, holes):
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                if not (-r * 1.3 < x + dx < S + r * 1.3 and -r * 1.3 < y + dy < S + r * 1.3): continue
                o = np.array([x + dx, y + dy]); u = np.array([math.cos(a), math.sin(a)]); n = np.array([-u[1], u[0]]); t = np.linspace(0, 1, 40); w = r * .82 * np.sin(np.pi * t ** .62) ** .8; w2 = w * (1 - .42 * (np.sin(t * 26) > .55)) if holes else w; P = [o + u * r * (2 * q - .8) + n * p for q, p in zip(t, w2)] + [o + u * r * (2 * q - .8) - n * p for q, p in zip(t[::-1], w2[::-1])]; cv2.fillPoly(im, [np.round(np.array(P) * 16).astype(np.int32)], c, cv2.LINE_AA, 4); a_, b_ = o - u * r * .9, o + u * r * 1.1; cv2.line(im, tuple(int(v) for v in a_), tuple(int(v) for v in b_), (238, 238, 238), 3, cv2.LINE_AA)
    C = ((62, 128, 92), (92, 150, 118), (168, 188, 176), (136, 130, 118), (120, 166, 140))
    for i in range(46): x, y = (i * 0.618 % 1) * S + rs.normal(0, 30), (i / 46) * S + rs.normal(0, 16); split(x % S, y % S, rs.uniform(38, 74), rs.uniform(0, 6.28), C[rs.integers(5)], i % 3 != 1)
    save('leafcloth', im * (.95 + .05 * weave((S, S)))[..., None], 84)
def lotuscut():
    """the openwork board of 2017: leaves, a flower, a bud and pods cut out of the wood; what is cut away is clear"""
    W, H = 448, 1536; g = wood(W, H, '#74432d', '#593120', '#8d5a3f', 401, (1.7, .5), 9, .3, .7, .25).transpose(1, 0, 2); cut = np.zeros((H, W), np.uint8); keep = np.zeros((H, W), np.uint8); P = lambda im, pts, v=255: cv2.fillPoly(im, [np.round(np.array(pts) * 16).astype(np.int32)], v, cv2.LINE_AA, 4)
    def petal(im, x, y, a, L, w, v=255): t = np.linspace(0, 1, 18); pr = np.sin(np.pi * t ** .8) * w; ax = np.array([math.cos(a), math.sin(a)]); n = np.array([-ax[1], ax[0]]); o = np.array([x, y]); P(im, [o + ax * L * q + n * p for q, p in zip(t, pr)] + [o + ax * L * q - n * p for q, p in zip(t[::-1], pr[::-1])], v)
    [petal(cut, 215, 215, math.radians(a), L, w) for a, L, w in ((-90, 150, 34), (-45, 135, 34), (-135, 135, 34), (-8, 130, 32), (188, 130, 32), (35, 95, 26), (145, 95, 26))]; petal(cut, 372, 250, math.radians(-105), 120, 34); cv2.line(cut, (205, 230), (150, 420), 255, 13, cv2.LINE_AA); cv2.line(cut, (378, 250), (372, 330), 255, 10, cv2.LINE_AA)
    def leafy(cx, cy, r, n, a0, a1, hub=.16, spoke=11):                                   # a leaf seen from above: clear between its veins
        t = np.radians(np.linspace(a0, a1, 60)); R_ = r * (1 + .07 * np.sin(t * 7)); P(cut, [(cx + q * math.cos(b), cy + q * .92 * math.sin(b)) for q, b in zip(R_, t)] + [(cx, cy)])
        for b in np.radians(np.linspace(a0, a1, n)): cv2.line(cut, (int(cx), int(cy)), (int(cx + r * 1.15 * math.cos(b)), int(cy + r * 1.06 * math.sin(b))), 0, spoke, cv2.LINE_AA)
        cv2.circle(cut, (int(cx), int(cy)), int(r * hub), 0, -1, cv2.LINE_AA)
    leafy(110, 520, 170, 11, 60, 320); leafy(390, 470, 150, 10, 40, 330); leafy(240, 690, 120, 1, 0, 0)
    P(keep, [(130, 600), (190, 540), (270, 530), (330, 590), (345, 670), (300, 760), (230, 790), (160, 750), (120, 680)]); cut[keep > 0] = 0; P(cut, [(0, 800), (70, 770), (140, 800), (120, 860), (40, 880), (0, 860)]); leafy(300, 1130, 230, 15, -10, 250, .13); [petal(cut, x, y, math.radians(a), L, w) for x, y, a, L, w in ((52, 1010, -80, 110, 30), (60, 1240, -95, 90, 20))]; cv2.line(cut, (60, 1040), (96, 1380), 255, 11, cv2.LINE_AA); P(cut, [(150, 1330), (240, 1300), (360, 1320), (420, 1370), (330, 1400), (200, 1395)])
    b = 26; cut[:b] = cut[-b:] = 0; cut[:, :b] = cut[:, -b:] = 0; a = 255 - cut; e = cv2.GaussianBlur(cut.astype(np.float32) / 255, (0, 0), 3); g = g * (1 - .45 * np.clip(e * 2, 0, 1))[..., None]; save('lotuscut', np.dstack([g, a.astype(np.float32)]), 86)
if __name__ == '__main__':
    for f in sys.argv[1:]: globals()[f]()
