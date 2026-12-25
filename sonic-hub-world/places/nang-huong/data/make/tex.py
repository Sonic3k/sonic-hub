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
def boards(W=2048, H=1264):
    """ten boards across by two long, each 10 cm by 81 cm as the film of 2/2023 shows them laid flat: every board's end a fifth of its length on from its neighbour's, a stair across the floor; hardly a joint to be seen, the boards much alike, each lying a hair askew (what the floor mirrors breaks at their edges)"""
    q, _, _ = floorboards(); q = np.clip(q, 0, 255).astype(np.uint8); g = q.astype(np.float32).mean(2); k = cv2.dilate(((g - cv2.GaussianBlur(cv2.medianBlur(q, 31).astype(np.float32).mean(2), (0, 0), 6)) > 66).astype(np.uint8), np.ones((7, 7), np.uint8)); q = cv2.inpaint(q, k, 5, cv2.INPAINT_TELEA).astype(np.float32); src = [(320, 460, 2, 1092), (169, 312, 190, 1138), (18, 163, 430, 1138), (478, 602, 4, 850), (763, 878, 414, 1138), (613, 754, 4, 636)]; rs = np.random.default_rng(7); n = 10; e_ = np.linspace(0, H, n + 1).round().astype(int); L = W // 2; out = np.zeros((H, W, 3), np.float32); hm = np.zeros((H, W), np.float32); tl = np.zeros((H, W, 3), np.float32); deck = []; mean = q[:, :750].reshape(-1, 3).mean(0); last = -1
    for j in range(n):
        y0_, y1_ = e_[j], e_[j + 1]; bh = y1_ - y0_
        for b in range(2):
            if not deck: deck = list(rs.permutation(6))
            if deck[0] == last and len(deck) > 1: deck[0], deck[1] = deck[1], deck[0]
            i = last = deck.pop(0); x0, x1, y0, y1 = src[i]; p = q[y0:y1, x0:x1].transpose(1, 0, 2); p = p[::-1] if rs.random() < .5 else p; p = p[:, ::-1] if rs.random() < .5 else p; p = cv2.resize(p.astype(np.float32).copy(), (L, bh), interpolation=cv2.INTER_AREA if p.shape[1] > L else cv2.INTER_CUBIC); lo = cv2.GaussianBlur(p, (0, 0), 16); p = mean + (lo - lo.reshape(-1, 3).mean(0)) * .60 + (p - lo) * .80 + (lo.reshape(-1, 3).mean(0) - mean) * .16; p = p * rs.normal(1, .022)
            X = (np.arange(L) + int(j % 5 * L / 5) + b * L) % W; out[y0_:y1_, X] = p; e = np.ones((bh, L), np.float32); e[:, :2] = 0; e[:, -1:] = 0; hm[y0_:y1_, X] = e; tl[y0_:y1_, X, :2] = rs.integers(-1, 2, 2) * 1.0; out[y0_:y1_, X[:2]] *= .50; out[y0_:y1_, X[-1]] *= .8
        out[y0_:y0_ + 1] *= .62; hm[y0_:y0_ + 2] = 0
    g = out.mean(2); fine = (g - cv2.GaussianBlur(g, (0, 0), 5)) * .035; save('boards', np.clip(out * 1.16, 0, 255), 86); save('boards_n', normal(cv2.GaussianBlur(hm, (0, 0), .9) * 1.4 + fine, .5) + tl, 88); return out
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
    """the striped blinds' cloth: navy, cream, taupe, cream, a quarter each of .262 m, across the picture's u (photographs of 4/7/2014, the film of 12/2/2023)"""
    S = 512; x = (np.arange(S) + .5) / S; cr, nv, tp = (hexc(q) for q in ('ebe4d3', '4d535c', 'a5937f')); c = np.zeros((S, S, 3), np.float32); c[:] = cr
    for a, b, q in ((0, .25, nv), (.5, .75, tp)): k = np.clip((x - a) * S / 2 + .5, 0, 1) * np.clip((b - x) * S / 2 + .5, 0, 1); c = c * (1 - k[None, :, None]) + q * k[None, :, None]
    f = fbm(S, S, 30, 30, 61, 3); w = weave((S, S)); save('stripes', c * (.91 + .09 * w + (f - .5) * .09)[..., None], 88)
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
    """the kitchen's green glazed tile with its lattice of raised lines: diamonds 11 cm across (film of 12/2/2023, photograph of 4/7/2014); picture .44 m"""
    S = 640; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S * 4; a = np.abs(((x + y) % 1) - .5) * 2; b = np.abs(((x - y) % 1) - .5) * 2; l = np.maximum(np.clip((a - .80) * 9, 0, 1), np.clip((b - .80) * 9, 0, 1)); l = l * l * (3 - 2 * l); h = cv2.GaussianBlur(l * 9 + (1 - np.maximum(a, b)) * 3.5, (0, 0), 1.7, borderType=cv2.BORDER_WRAP if False else cv2.BORDER_REFLECT_101)
    j = np.maximum(np.clip(1 - np.abs((x + 1) % 2 - 1) * 90, 0, 1), np.clip(1 - np.abs((y + 1) % 2 - 1) * 90, 0, 1)); f = fbm(S, S, 5, 5, 81, 3); g = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * .5; c = mix(hexc('96af9b'), hexc('acc3b0'), f * .8); c = c * (1 + np.clip(g * .17, -.15, .21))[..., None]; c = mix(c, hexc('6f8c7d'), j * .6); save('greentile', c, 88); save('greentile_n', normal(h - j * 3, .60), 86)
def blackstone():
    """the polished black stone of the counters: hardly a speck to be seen (film of 12/2/2023); half a metre"""
    S = 512; a = fbm(S, S, 60, 60, 91, 3, .6); b = noise(S, S, 210, 210, 92); d = noise(S, S, 150, 150, 93); c = mix(hexc('1f2121'), hexc('2b2d2d'), a); c = c * (1 - .22 * np.clip((d - .62) / .2, 0, 1))[..., None]; c = mix(c, hexc('54585a'), .55 * np.clip((b - .84) / .12, 0, 1)); save('blackstone', c, 84)
def greygranite():
    """the kitchen's floor: grey granite strewn with pale flecks, slabs of 60 cm close together (film of 12/2/2023 laid out flat); picture 1.2 m"""
    S = 1024; a = noise(S, S, 420, 420, 91); b = noise(S, S, 270, 270, 92); c = noise(S, S, 150, 150, 93); d = noise(S, S, 210, 210, 95); w = fbm(S, S, 9, 9, 96, 3); g = 118 + (a - .5) * 46 + (b - .5) * 48 + (w - .5) * 14 - np.clip((c - .64) * 3, 0, 1) * 34 + np.clip((d - .72) * 4, 0, 1) * 62; im = np.stack([g, g, g * 1.005], 2); k, e, r, u, v = tiles(S, S, 2, 2, 2, 94)
    im = im * (.985 + .03 * r[..., :1]) * (.42 + .58 * np.clip(e / 1.4, 0, 1))[..., None]; im = np.clip(im / 255., 0, 1) ** 2.2 * 1.45; im = np.clip(im, 0, 1) ** (1 / 2.2) * 255; save('greygranite', im, 68)
def rug(X0=.60, X1=3.53, Z0=5.07, Z1=7.07):
    """the taupe rug with its big leaves, orange, yellow and white: their outlines followed on a photograph of 2/2/2014 laid out flat (each in thousandths of a metre from a corner of its own); what low table and stools hid is drawn after the rest"""
    K = 524 * 2; W, H = int((X1 - X0) * K), int((Z1 - Z0) * K); f = fbm(H // 4, W // 4, 30, 46, 211, 4); g = fbm(H // 4, W // 4, 5, 7, 214, 3); im = np.full((H // 4, W // 4, 3), hexc('b5aa9c')) * (.975 + .035 * f + .030 * (g - .5))[..., None]; im = cv2.resize(im.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    n1 = cv2.resize(noise(H // 3, W // 3, 300, 420, 215).astype(np.float32), (W, H)); n2 = cv2.resize((.62 * noise(H // 2, W // 2, 330, 480, 216) + .38 * noise(H // 2, W // 2, 60, 88, 218)).astype(np.float32), (W, H)); n3 = cv2.resize(fbm(H // 4, W // 4, 9, 13, 217, 3).astype(np.float32), (W, H)); hx = lambda c: np.array(hexc(c), np.float32)
    def way(P, closed=True):
        """a smooth line through points; a point with a third number is a corner"""
        P = [tuple(p) for p in P]; n = len(P); out = []; q = lambda i: np.array(P[i % n if closed else min(max(i, 0), n - 1)][:2], float); c = lambda i: len(P[i % n if closed else min(max(i, 0), n - 1)]) > 2
        for i in range(n if closed else n - 1):
            a, b = q(i), q(i + 1); ta = (b - a) if c(i) else (b - q(i - 1)) / 2; tb = (b - a) if c(i + 1) else (q(i + 2) - a) / 2; t = np.linspace(0, 1, 10, endpoint=False)[:, None]; out.append((2 * t ** 3 - 3 * t ** 2 + 1) * a + (t ** 3 - 2 * t ** 2 + t) * ta + (-2 * t ** 3 + 3 * t ** 2) * b + (t ** 3 - t ** 2) * tb)
        return np.vstack(out + ([] if closed else [q(n - 1)[None]]))
    def put(o, s): return lambda P, closed=True: (way(P, closed) / s + np.array(o) - (X0, Z0)) * K
    def mask(Q):
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q * 16).astype(np.int32) for q in Q], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
    def lay(m, c): im[:] = im * (1 - m[..., None]) + c * m[..., None]
    def orange(at, out, gaps, veins, dark=()):
        m = mask([at(out)]); lit = .97 + .16 * (n3 - .5) + .07 * (n1 - .5); c = hx('bf7252') * lit[..., None]; d = cv2.GaussianBlur(mask([at(q) for q in dark]), (0, 0), K * .045) if dark else 0 * m; c = c * (1 - .20 * d)[..., None]
        for q in gaps: m = m * (1 - mask([at(q)]))
        v = np.zeros((H, W), np.uint8)
        for q in veins:
            p = at(q, False)
            for i in range(len(p) - 1): cv2.line(v, *[tuple(int(e * 16) for e in p[j]) for j in (i, i + 1)], 255, max(1, int(K * .019 * (1 - .74 * i / len(p)))), cv2.LINE_AA, 4)
        v = cv2.GaussianBlur(v, (0, 0), K * .0024).astype(np.float32) / 255; c = mix(c, hx('98764b'), v * .80); lay(m, c)
    def pale(at, out, veins, yellow=(), speck=(), gaps=()):
        """white in its middle, yellow toward some of its lobes, others strewn with dark flecks; a dark vein with a white lip"""
        m = mask([at(out)]); y = cv2.GaussianBlur(mask([at(q) for q in yellow]), (0, 0), K * .020) if yellow else 0 * m; c = mix(np.broadcast_to(hx('e9e4d3'), im.shape), hx('dfbe74'), np.clip(y * 1.25, 0, 1)) * (.97 + .07 * (n1 - .5) + .06 * (n3 - .5))[..., None]
        if speck: p = cv2.GaussianBlur(mask([at(q) for q in speck]), (0, 0), K * .018); c = mix(c, hx('8f8571'), np.clip((n2 - .565) * 14, 0, 1) * np.clip(p * 1.3, 0, 1) * .78)
        for q in gaps: m = m * (1 - mask([at(q)]))
        v = np.zeros((H, W), np.uint8); w = v.copy()
        for q in veins:
            p = at(q, False); d = np.gradient(p, axis=0); d = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); e_ = p + np.c_[-d[:, 1], d[:, 0]] * K * .006
            for i in range(len(p) - 1):
                k = max(1, int(K * .0145 * (1 - .75 * i / len(p)))); cv2.line(w, *[tuple(int(e * 16) for e in e_[j]) for j in (i, i + 1)], 255, k, cv2.LINE_AA, 4); cv2.line(v, *[tuple(int(e * 16) for e in p[j]) for j in (i, i + 1)], 255, k, cv2.LINE_AA, 4)
        c = mix(c, hx('f1ede2'), cv2.GaussianBlur(w, (0, 0), 1.5).astype(np.float32) / 255 * .85); c = mix(c, hx('8d7c5d'), cv2.GaussianBlur(v, (0, 0), 1.6).astype(np.float32) / 255 * .92); lay(m, c)
    A, B, C = put((2.35, 5.05), 1250.), put((2.50, 5.90), 1428.6), put((.55, 5.05), 1034.5)
    # the white tip behind the second orange leaf, then the two orange ones
    pale(B, [(975, 850), (1000, 805), (1034, 780, 1), (1042, 860), (1036, 940), (1000, 900)], [])
    orange(B, [(690, 88, 1), (682, 150), (680, 250), (665, 312), (640, 346, 1), (720, 314), (790, 307), (860, 314), (930, 335), (985, 364), (1030, 370), (1086, 346, 1), (1056, 385), (1000, 425), (950, 480), (900, 535), (850, 574), (806, 584, 1), (880, 620), (925, 670), (955, 735), (975, 800), (1000, 870), (1030, 930), (1043, 984, 1), (990, 945), (930, 915), (870, 905), (800, 911), (740, 900), (690, 872), (650, 835), (606, 780), (565, 725), (525, 680), (500, 640), (482, 640), (490, 672), (520, 725), (560, 775), (603, 820), (632, 872), (649, 940), (641, 1010), (620, 1080), (580, 1130), (540, 1180), (522, 1225), (530, 1288, 1), (493, 1250), (494, 1200), (470, 1150), (430, 1082), (396, 1012), (378, 940), (381, 870), (396, 810), (407, 765), (390, 722), (362, 722), (350, 760), (354, 815), (342, 875), (305, 925), (240, 965), (165, 985), (70, 1010, 1), (112, 930), (128, 850), (165, 770), (215, 700), (262, 640), (290, 603), (250, 608), (190, 640), (110, 660), (30, 640), (-40, 600), (-120, 590, 1), (-60, 550), (0, 490), (70, 440), (150, 425), (230, 450), (285, 490), (302, 492), (250, 440), (190, 380), (160, 310), (150, 230), (120, 150, 1), (200, 175), (270, 205), (322, 214), (372, 250), (405, 285), (432, 322, 1), (470, 262), (510, 212), (545, 166), (580, 142), (640, 120)],
        [[(492, 412), (520, 395), (565, 402), (600, 388), (560, 415), (520, 431), (497, 428)], [(574, 556), (600, 552), (640, 570), (672, 580), (630, 587), (594, 578)]],
        [[(385, 500), (470, 400), (550, 310), (605, 225)], [(385, 500), (560, 500), (700, 485), (820, 455), (905, 428)], [(385, 500), (500, 575), (620, 660), (740, 740), (850, 822)], [(385, 500), (440, 620), (490, 760), (525, 900), (540, 975)], [(385, 500), (300, 640), (220, 790), (150, 900)], [(385, 500), (230, 530), (90, 550), (0, 575)], [(385, 500), (320, 390), (240, 280)]])
    orange(A, [(247, 36, 1), (300, 68), (370, 85), (440, 98), (500, 118), (560, 150), (602, 190), (630, 235), (655, 280), (685, 315), (715, 336), (742, 341), (750, 328), (715, 296), (685, 255), (662, 215), (655, 170), (662, 120), (678, 70), (706, 10, 1), (930, 10, 1), (1060, 90), (1075, 165), (1105, 190), (1128, 235), (1130, 270), (1118, 310), (1090, 355), (1050, 397), (1005, 409), (960, 408), (940, 418), (950, 436), (975, 440), (1012, 420), (1060, 412), (1110, 420), (1145, 445), (1175, 477), (1206, 491, 1), (1165, 510), (1140, 532), (1110, 565), (1060, 584), (1010, 588), (965, 578), (936, 562, 1), (960, 600), (973, 640), (965, 690), (935, 745), (895, 790), (865, 825), (843, 853, 1), (825, 820), (790, 780), (762, 730), (755, 685), (762, 640), (790, 612), (816, 592), (816, 577), (796, 584), (776, 612), (765, 650), (745, 700), (715, 740), (670, 772), (620, 787), (575, 792), (528, 800, 1), (528, 740), (530, 680), (535, 632, 1), (490, 655), (440, 665), (390, 665), (340, 655), (290, 640), (240, 628), (190, 622), (140, 615, 1), (170, 598), (210, 565), (255, 525), (300, 485), (345, 448), (390, 425), (440, 418), (500, 422), (470, 402), (430, 377), (390, 340), (345, 290), (310, 235), (285, 180), (265, 110)],
        [[(520, 424), (590, 419), (640, 422), (668, 443), (655, 464), (625, 458), (592, 440), (555, 431)], [(620, 562), (648, 536), (684, 533), (698, 550), (672, 570), (640, 572)]],
        [[(862, 495), (760, 440), (650, 375), (560, 300), (452, 232)], [(862, 495), (825, 410), (795, 320), (770, 220), (762, 118)], [(862, 495), (890, 430), (940, 370), (1000, 320), (1057, 252)], [(862, 495), (920, 488), (980, 485), (1045, 493)], [(862, 495), (868, 560), (858, 655)], [(862, 495), (790, 545), (700, 590), (640, 640), (608, 692)], [(862, 495), (760, 492), (650, 505), (560, 515), (480, 535), (403, 551)]],
        [[(655, 60), (900, 40), (880, 290), (760, 330), (680, 250)], [(535, 640), (750, 600), (740, 720), (600, 790), (530, 790)], [(300, 90), (560, 170), (620, 260), (450, 220)]])
    # the white one over the first, and the two of white and yellow
    pale(A, [(905, 5, 1), (872, 60), (854, 130), (851, 200), (857, 250), (868, 293, 1), (930, 256), (985, 238), (1025, 197), (1052, 130), (1085, 60), (1105, 5, 1)], [[(1010, 20), (960, 92), (930, 142), (899, 208)]], [[(880, 20), (1000, 20), (940, 130), (870, 150)]])
    pale(A, [(535, 630, 1), (480, 650), (430, 675), (395, 710), (375, 755), (369, 805), (368, 846, 1), (345, 792), (310, 755), (260, 734), (200, 728), (152, 742), (122, 772, 1), (60, 745), (0, 755), (-60, 790), (-105, 850, 1), (-50, 905), (10, 950), (80, 990), (150, 1010), (225, 1025, 1), (190, 1080), (180, 1150), (200, 1230), (240, 1300, 1), (310, 1265), (370, 1210), (425, 1165), (452, 1160, 1), (490, 1220), (530, 1285), (570, 1350), (603, 1424, 1), (630, 1370), (660, 1300), (685, 1240), (694, 1180), (680, 1130), (640, 1096, 1), (690, 1081), (740, 1052), (779, 1020, 1), (760, 995), (745, 962), (710, 918), (670, 884), (625, 860), (584, 850, 1), (592, 820), (596, 789, 1), (560, 794), (528, 800, 1), (531, 740), (531, 680)],
        [[(505, 925), (482, 870), (471, 800), (476, 738)], [(505, 925), (440, 930), (360, 915), (280, 885), (205, 848)], [(505, 925), (550, 962), (600, 990), (692, 1010)], [(505, 925), (499, 1000), (512, 1080), (540, 1170), (585, 1290)], [(505, 925), (450, 962), (395, 1002), (325, 1062), (260, 1160)]],
        [[(515, 800), (600, 780), (800, 1010), (700, 1200), (610, 1440), (470, 1180), (480, 960)], [(250, 1080), (450, 1000), (450, 1170), (240, 1310)]], [[(400, 680), (530, 640), (520, 800), (420, 880)], [(150, 780), (420, 880), (440, 1000), (200, 1050), (60, 900)]])
    pale(B, [(1030, 984, 1), (980, 938), (925, 912), (872, 906), (820, 935), (786, 984), (771, 1046, 1), (720, 1033), (672, 1022), (640, 1036), (630, 1082), (600, 1130), (566, 1163, 1), (576, 1212), (600, 1260), (630, 1288), (680, 1300, 1), (650, 1340), (635, 1382), (640, 1450), (650, 1532), (626, 1625), (600, 1700, 1), (740, 1700, 1), (775, 1600), (820, 1545, 1), (845, 1590), (890, 1650), (950, 1700, 1), (1130, 1700, 1), (1104, 1610), (1095, 1540), (1070, 1480), (1040, 1440, 1), (1100, 1420), (1160, 1385), (1200, 1342), (1240, 1302), (1290, 1275), (1347, 1240, 1), (1290, 1234), (1250, 1200), (1200, 1145), (1150, 1102), (1090, 1080), (1040, 1080), (1000, 1100, 1), (985, 1062), (1010, 1012)],
        [[(818, 1310), (770, 1232), (700, 1176), (628, 1144)], [(818, 1310), (862, 1230), (910, 1130), (941, 990)], [(818, 1310), (900, 1290), (1040, 1280), (1200, 1276)], [(818, 1310), (880, 1372), (940, 1462), (980, 1585)], [(818, 1310), (800, 1400), (770, 1470), (715, 1532)]],
        [[(1040, 1080), (1180, 1090), (1360, 1240), (1200, 1400), (1130, 1300)], [(1000, 1440), (1100, 1420), (1140, 1700), (860, 1700), (860, 1560)], [(640, 1320), (700, 1320), (760, 1560), (720, 1700), (600, 1700)]], [[(640, 1040), (760, 1060), (760, 1130), (650, 1150)], [(580, 1160), (660, 1160), (660, 1270), (600, 1250)], [(790, 960), (880, 920), (860, 1050), (760, 1130)], [(960, 930), (1040, 960), (1000, 1080), (950, 1040)]])
    # toward the window: two more of white and yellow, of which stools and table left a part to be seen, and an orange one under the table
    pale(C, [(805, 52, 1), (860, 82), (910, 126), (940, 180), (946, 214, 1), (985, 140), (1022, 78), (1072, 28), (1112, 12, 1), (1142, 92), (1152, 180), (1130, 250), (1085, 300, 1), (1150, 310), (1225, 345), (1290, 400, 1), (1215, 430), (1140, 440), (1070, 420, 1), (1075, 490), (1050, 560), (1000, 625, 1), (960, 560), (930, 480), (915, 425, 1), (850, 450), (770, 450), (690, 415, 1), (750, 370), (820, 335), (870, 320, 1), (800, 290), (766, 240), (786, 160)],
        [[(960, 350), (905, 270), (870, 200), (828, 128)], [(960, 350), (1010, 260), (1060, 160), (1095, 80)], [(960, 350), (1060, 360), (1200, 390)], [(960, 350), (985, 440), (1000, 560)], [(960, 350), (870, 385), (760, 410)]], [[(930, 440), (1080, 440), (1040, 640), (960, 640)]], [[(800, 60), (930, 160), (900, 260), (780, 240)], [(1020, 60), (1130, 40), (1140, 230), (1000, 230)]])
    pale(C, [(408, 942, 1), (470, 892), (540, 832), (600, 812), (640, 800, 1), (600, 740), (590, 660), (610, 575, 1), (680, 620), (735, 680), (765, 740, 1), (810, 690), (880, 650), (960, 640), (1050, 690), (1122, 730, 1), (1092, 836), (1010, 800), (965, 800), (930, 850, 1), (980, 900), (1010, 970), (1010, 1060, 1), (930, 1030), (850, 990), (800, 930, 1), (780, 1000), (730, 1070), (650, 1130, 1), (625, 1050), (630, 980), (655, 930, 1), (590, 960), (500, 965)],
        [[(735, 845), (690, 740), (640, 640)], [(735, 845), (790, 780), (850, 760), (940, 745), (1040, 760)], [(735, 845), (640, 880), (520, 920)], [(735, 845), (820, 900), (930, 980)], [(735, 845), (710, 950), (670, 1060)]], [[(930, 630), (1130, 730), (1090, 850), (960, 780)], [(820, 920), (1010, 960), (1010, 1070), (850, 1000)]], [[(420, 940), (620, 820), (640, 920), (480, 970)]])
    orange(C, [(1000, 1130, 1), (1050, 1190), (1080, 1270), (1060, 1350), (1010, 1410, 1), (1110, 1400), (1210, 1430), (1290, 1500), (1370, 1530, 1), (1270, 1580), (1160, 1590), (1060, 1560), (990, 1515, 1), (1020, 1610), (1010, 1710), (950, 1800), (925, 1900, 1), (870, 1800), (830, 1700), (840, 1600), (870, 1520, 1), (790, 1600), (690, 1640), (590, 1630), (490, 1650, 1), (560, 1570), (650, 1500), (750, 1460), (830, 1450, 1), (740, 1420), (660, 1360), (620, 1270), (560, 1190, 1), (680, 1200), (790, 1240), (870, 1310), (910, 1380, 1), (900, 1290), (930, 1200)],
        [], [[(920, 1450), (980, 1330), (1000, 1200)], [(920, 1450), (1080, 1480), (1280, 1525)], [(920, 1450), (930, 1620), (930, 1800)], [(920, 1450), (760, 1540), (570, 1620)], [(920, 1450), (800, 1350), (640, 1240)]])
    b = int(.011 * K); e = hx('6b5f50'); im[:b] = im[-b:] = e; im[:, :b] = im[:, -b:] = e; o = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA); h, w = o.shape[:2]; save('rug', (o * (.94 + .10 * noise(h, w, 400, 560, 213))[..., None]).clip(0, 255), 86)
def sheets():
    """the pale quilt of yellow and orange checks (the other linen: texcloth.py)"""
    S = 512; c = np.full((S, S, 3), hexc('dcd3bd'))
    for a, b, col, o in ((40, 78, 'd8c25a', .8), (96, 104, 'a8703a', .6), (200, 260, 'c9c2ae', .7), (300, 312, 'd8824a', .8), (330, 338, '8a6a4a', .6), (420, 470, 'd9c978', .7)): c[a:b] = c[a:b] * (1 - o * .6) + hexc(col) * o * .6; c[:, a:b] = c[:, a:b] * (1 - o * .6) + hexc(col) * o * .6
    save('checkquilt', c * (.92 + .08 * weave((S, S)))[..., None], 84)
def pianocloth():
    """the piano's cover: a ribbed cloth of dark red with black bands that wave along it, swelling and thinning (19/7/2014)"""
    S = 768; y, x = np.mgrid[0:S, 0:S].astype(np.float32) / S; t = 2 * np.pi; w = y * 5 + .20 * np.sin(t * x * 2 + .5) + .07 * np.sin(t * (x * 3 + y * 1)); a = np.sin(t * w) + .55 * np.sin(t * (x * 2 - y * 1) + 1.1) - .10; k = np.clip(a * 5, 0, 1); f = fbm(S, S, 60, 60, 231, 3); c = mix(hexc('7a1a21'), hexc('17161c'), k); save('pianocloth', c * (.74 + .42 * f + .10 * np.sin(y * t * 110))[..., None], 84)
def dab(im, x, y, r, c, a=0., e=1., rs=None):
    cv2.ellipse(im, (int(x * 8), int(y * 8)), (max(4, int(r * 8)), max(3, int(r * e * 8))), a, 0, 360, tuple(int(np.clip(v, 0, 255)) for v in c), -1, cv2.LINE_AA, 3)
def oil(im, seed, n=26000, size=(3, 9)):
    """brush marks: the picture gone over in short strokes of its own colours"""
    rs = np.random.default_rng(seed); h, w = im.shape[:2]; src = cv2.GaussianBlur(im, (0, 0), 2.0); g = cv2.cvtColor(src, cv2.COLOR_RGB2GRAY).astype(np.float32); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=5); out = im.copy()
    for x, y in zip(rs.integers(0, w, n), rs.integers(0, h, n)): r = rs.uniform(*size); dab(out, x, y, r, src[y, x].astype(float) * rs.normal(1, .05) + rs.normal(0, 4, 3), math.degrees(math.atan2(gy[y, x], gx[y, x])) + 90 + rs.normal(0, 14), .34)
    return out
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
    """the oilcloth of 25/9/2016: white, strewn thick with split leaves in deep, pale and brown, big leaves drawn in line only, ferns, sprigs and small star-shaped leaves (drawn anew in its manner); picture as wide as its material says"""
    S = 1024; im = np.full((S, S, 3), (240, 241, 243), np.float32); rs = np.random.default_rng(424); X4 = lambda P: np.round(np.array(P, float) * 16).astype(np.int32)
    def put(f, r, a, c, x, y, k=1.):                                          # one motif: drawn on a little sheet of its own, turned, and laid down across the picture's edges
        n = int(r * 1.35) + 3; m = np.zeros((2 * n, 2 * n), np.uint8); ca, sa = math.cos(a), math.sin(a); T = lambda P: [(n + r * (p * ca - q * sa), n + r * (p * sa + q * ca)) for p, q in P]
        f(m, T, r); g = (m.astype(np.float32) / 255 * k)[..., None]; iy = np.arange(int(y) - n, int(y) + n) % S; ix = np.arange(int(x) - n, int(x) + n) % S; w = np.ix_(iy, ix); im[w] = im[w] * (1 - g) + np.array(c, np.float32) * g
    fill = lambda m, P, v=255: cv2.fillPoly(m, [X4(P)], v, cv2.LINE_AA, 4); line = lambda m, P, w, v=255: cv2.polylines(m, [X4(P)], False, v, w, cv2.LINE_AA, 4)
    def split(m, T, r):                                                       # heart-shaped, slit between its side veins, a pale rib
        t = np.linspace(-1, 1, 40); w = .82 * np.sqrt(np.clip(np.sin(np.pi * ((t + 1) / 2) ** .74), 0, 1)); w[-6:] *= np.linspace(1, .72, 6); fill(m, T([(p - .16 * (1 - p) * (1 - q / .82) * 0, q) for p, q in zip(t * .96, w)] + [(p, -q) for p, q in zip(t[::-1] * .96, w[::-1])]))
        for s in (-1, 1):
            for p in (-.52, -.22, .08, .36, .62): q = .86 * math.sqrt(max(0, math.sin(math.pi * ((p + .16 + 1) / 2) ** .74))); fill(m, T([(p - .10, s * q * .34), (p + .20, s * q * 1.10), (p + .28, s * q * 1.10)]), 0)
            for p in (-.36, -.04, .24): fill(m, T([(p - .02, s * .12), (p + .05, s * .20), (p + .03, s * .23), (p - .04, s * .15)]), 0)
        fill(m, T([(-1.02, .10), (-.72, .0), (-1.02, -.10)]), 0); line(m, T([(-.80, 0), (.1, .012), (.92, 0)]), 2, 0); line(m, T([(-1.20, .05), (-1.0, .02), (-.80, 0)]), 2)
    def drawn(m, T, r):                                                       # in line only: the edge, the rib, bent side veins in pairs
        t = np.linspace(-1, 1, 34); w = .56 * np.sin(np.pi * ((t + 1) / 2) ** .80) ** .8; w2 = 1; [line(m, T([(p, s * (q + .018 * math.sin(p * 21))) for p, q in zip(t, w)]), w2) for s in (-1, 1)]; line(m, T([(-1.28, .07), (-1, 0), (0, .02), (1, 0)]), w2 + 1)
        for s in (-1, 1):
            for p in np.arange(-.80, .84, .125): q = .56 * math.sin(math.pi * ((min(.98, p + .22) + 1) / 2) ** .80) ** .8; [line(m, T([(p + d, 0), (p + d + .09, s * q * .5), (p + d + .23, s * q * .97)]), w2) for d in (0, .036)]
    def fern(m, T, r):
        line(m, T([(-1.1, .05), (-.3, .02), (1, 0)]), 2)
        for i in range(13):
            p = -.72 + i * .135; L = .50 * math.sin(math.pi * (i + 1.6) / 15.2) ** .7
            for s in (-1, 1): a = np.array([p, 0]); d = np.array([.58, s * .81]); e = np.array([-d[1], d[0]]); fill(m, T([a, a + d * L * .4 + e * .036, a + d * L, a + d * L * .5 - e * .036]))
    def sprig(m, T, r):
        line(m, T([(-1.1, .10), (-.4, .02), (.62, 0)]), 2)
        for p, s, L in ((-.62, 1, .50), (-.48, -1, .54), (-.16, 1, .58), (.0, -1, .56), (.30, 1, .50), (.42, -1, .46), (.60, 0, .46)):
            a = np.array([p, 0]); d = np.array([1., 0]) if s == 0 else np.array([.66, s * .75]); e = np.array([-d[1], d[0]]); t = np.linspace(0, 1, 9); h = .115 * np.sin(np.pi * t ** .8); fill(m, T([a + d * L * u + e * v for u, v in zip(t, h)] + [a + d * L * u - e * v for u, v in zip(t[::-1], h[::-1])]))
    def star(m, T, r):
        P = []
        for i in range(7): b = (i - 3) * .62; L = (1, .92, .72, .5)[abs(i - 3)]; P += [(math.cos(b - .16) * L * .55, math.sin(b - .16) * L * .55), (math.cos(b) * L, math.sin(b) * L), (math.cos(b + .16) * L * .55, math.sin(b + .16) * L * .55), (math.cos(b + .31) * .22, math.sin(b + .31) * .22)]
        fill(m, T(P[:-1] + [(-.12, 0)])); line(m, T([(-.85, .06), (-.3, 0), (0, 0)]), 2)
    deep, deeper, pale, pale2, olive, brown, ink, ghost = (74, 142, 104), (62, 126, 92), (190, 211, 202), (180, 204, 192), (184, 203, 172), (146, 138, 133), (78, 116, 108), (220, 224, 226); at = []
    def place(r):                                                             # where it has most room of a handful of throws
        best = None
        for _ in range(60):
            x, y = rs.uniform(0, S, 2); d = min([math.hypot(min(abs(x - a), S - abs(x - a)), min(abs(y - b), S - abs(y - b))) - (r + c) * .80 for a, b, c in at] or [9e9]); best = max(best or (-9e9,), (d, x, y))
        at.append((best[1], best[2], r)); return best[1:]
    L = [(drawn, 78, 92, ghost, 1.)] * 7 + [(drawn, 74, 92, ink, .9)] * 10 + [(split, 64, 76, pale, 1.)] * 7 + [(split, 62, 72, pale2, 1.)] * 6 + [(split, 52, 58, deep, 1.)] * 7 + [(split, 50, 56, deeper, 1.)] * 5 + [(split, 48, 54, brown, .95)] * 5 + [(fern, 52, 64, olive, 1.)] * 8 + [(fern, 50, 60, pale2, 1.)] * 7 + [(fern, 40, 48, deep, 1.)] * 5 + [(sprig, 46, 54, brown, .95)] * 8 + [(sprig, 46, 54, deeper, 1.)] * 6 + [(sprig, 46, 54, olive, 1.)] * 6 + [(star, 34, 40, brown, .95)] * 6 + [(star, 34, 40, deep, 1.)] * 6 + [(star, 32, 38, pale2, 1.)] * 5
    for f, a, b, c, k in L: r = rs.uniform(a, b); x, y = place(r * (.74 if f in (drawn, fern) else .9)); put(f, r, rs.uniform(0, 6.283), c, x, y, k)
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
def lotusdark():
    """the same lotuses as the dark picture over the altar has them (film of 2/2023): a relief of tarnished gold on black lacquer"""
    im = cv2.imread(f'{vt.OUT}/lotuspic.webp').astype(np.float32); g = im.max(2); l = cv2.GaussianBlur(g, (0, 0), 1.2); e = np.hypot(cv2.Sobel(l, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(l, cv2.CV_32F, 0, 1, ksize=3)); pk = np.clip((im[..., 2] - im[..., 1] + 12) / 70, 0, 1); gr = np.clip((im[..., 1] - 90) / 130, 0, 1)
    v = np.clip(.10 + .55 * np.clip(e / 170, 0, 1) + .35 * pk * (g / 255) + .28 * gr, 0, 1)[..., None]; save('lotusdark', ((1 - v) * hexc('141010') + v * hexc('ac8a5c')) * 1.18, 84)
def jacquard():
    """the ticking of the bare mattress: the older flat's own"""
    import shutil; shutil.copy(VB + '/../../world/jacquard.webp', vt.OUT)
ALL = ('boards', 'mural', 'muralside', 'parapet', 'oldslate', 'stripes', 'oldcurtain', 'skypaper', 'kitchentiles', 'blackstone', 'greygranite', 'rug', 'sheets', 'pianocloth', 'lotuspic', 'lotusdark', 'tvshow', 'calend', 'leafcloth', 'lotuscut', 'jacquard')
if __name__ == '__main__':
    for f in sys.argv[1:] or ALL: globals()[f]()
