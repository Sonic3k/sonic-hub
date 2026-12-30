"""The leaves of the yard's trees: one sheet of eight pictures of twigs' ends (tex/twigs.webp), each leaflet drawn with its two halves, its rib and the shade it throws on what lies under it, and the cards that wear them.
What each is like is read off his photographs: the khayas' feathered leaves in whorls (14/5/2008, 10:20), the grey stem before the window with its fans of five to seven (19/5/2008, 07:44), the big dark leaves of the tree by the front (the class of 2005-2006)"""
import numpy as np, cv2, os, math
S, Q = 512, 3                                                             # a picture's side, and how many times larger it is drawn
CELL = dict(khaya=(0, 0), khayab=(1, 0), khayac=(2, 0), khayad=(3, 0), fan=(0, 1), gum=(1, 1), small=(2, 1), flame=(3, 1))
METRES = dict(khaya=1.0, khayab=1.0, khayac=1.65, khayad=1.0, fan=1.15, gum=.86, small=.85, flame=.76)      # how wide what each shows is
def rgb(h): return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
class Pic:
    def __init__(s, seed): s.n = S * Q; s.c = np.zeros((s.n, s.n, 3), np.float32); s.a = np.zeros((s.n, s.n), np.float32); s.r = np.random.default_rng(seed)
    def poly(s, P, col):
        P = np.asarray(P) * s.n; x0, y0 = np.floor(P.min(0)).astype(int) - 2; x1, y1 = np.ceil(P.max(0)).astype(int) + 3; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(s.n, x1), min(s.n, y1)
        if x1 <= x0 or y1 <= y0: return
        m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.round((P - [x0, y0]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); k = m.astype(np.float32)[..., None] / 255; s.c[y0:y1, x0:x1] = s.c[y0:y1, x0:x1] * (1 - k) + np.float32(col) * k; s.a[y0:y1, x0:x1] = np.maximum(s.a[y0:y1, x0:x1], k[..., 0])
    def line(s, P, w, col):
        P = np.asarray(P, float); w = np.broadcast_to(w, len(P)); d = np.gradient(P, axis=0); d = d / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1) * np.asarray(w)[:, None] / 2; s.poly(np.r_[P + n, (P - n)[::-1]], col)
    def shade(s, polys, off, k=.62, blur=9):
        """what lies under these outlines falls into their shade: darker, a little off to one side, soft"""
        A = np.concatenate(polys) * s.n + np.array(off) * s.n; b = int(3 * blur); x0, y0 = np.floor(A.min(0)).astype(int) - b; x1, y1 = np.ceil(A.max(0)).astype(int) + b; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(s.n, x1), min(s.n, y1)
        if x1 <= x0 or y1 <= y0: return
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        for P in polys: cv2.fillPoly(m, [np.round((np.asarray(P) * s.n + np.array(off) * s.n - [x0, y0]) * 16).astype(np.int32)], 255, cv2.LINE_8, 4)
        m = cv2.GaussianBlur(m, (0, 0), blur).astype(np.float32)[..., None] / 255; s.c[y0:y1, x0:x1] *= 1 - (1 - k) * m
    def leaflet(s, base, ang, L, w, col, fold=.16, tip=.30, rib=1.35, belly=.45, light=0., curl=0.):
        """one leaflet from its base along ang (radians, y down): two halves, one turned a little more to the light than the other, a paler rib. Gives its outline back"""
        t = np.linspace(0, 1, 15); q = np.where(t < belly, np.sin(np.pi / 2 * np.minimum(1, t / belly) ** .75), np.cos(np.pi / 2 * np.clip((t - belly) / (1 - belly), 0, 1) ** (1.15 + tip))); q = q * w * L; ax = np.array([math.cos(ang), math.sin(ang)]); no = np.array([-ax[1], ax[0]]); mid = base + np.outer(t * L, ax) + np.outer(curl * L * t * t, no); up, dn = mid + np.outer(q, no), mid - np.outer(q, no); c = np.asarray(col) * (1 + light)
        return np.r_[up, dn[::-1]], ((np.r_[up, mid[::-1]], c * (1 + fold)), (np.r_[mid, dn[::-1]], c * (1 - fold)), mid, c * rib, w * L)
    def put(s, parts):
        up, dn, mid, rc, w = parts; s.poly(*up); s.poly(*dn); s.line(mid[:-2], np.linspace(.13, .03, len(mid) - 2) * w, rc)
def inside(o, m=.016): return o.min() > m and o.max() < 1 - m
def shades(r, cols, spread=.13): c = rgb(cols[int(r.integers(len(cols)))]); return c * r.uniform(1 - spread, 1 + spread) * np.array([1 + r.normal(0, .025), 1, 1 + r.normal(0, .03)])
KH = ('3f5a26', '486629', '52722e', '3a5324', '5f7f34', '6b8a3a')
def pinnate(p, base, ang, L, pairs, l, w, cols, bend=0., droop=0., open_=1., tint=1., end=False, light=0., stalk=.22):
    """a feathered leaf: its stalk from base along ang, bent, leaflets in pairs along it, the longest in the middle. Drawn at once, its shade on what lies under it first"""
    r = p.r; t = np.linspace(0, 1, 9); a = ang + bend * t; d = np.stack([np.cos(a), np.sin(a)], 1) * L / 8; path = base + np.r_[[[0, 0]], np.cumsum(d[:-1], 0)] + np.outer(t * t * droop * L, [0, 1]); out, parts = [], []; col = shades(r, cols) * tint; at = np.linspace(stalk, .97, pairs)
    for i, u in enumerate(at):
        c = np.array([np.interp(u, t, path[:, k]) for k in (0, 1)]); h = ang + bend * u + (math.atan2(droop * 2 * u, 1) if droop else 0) * math.cos(ang); ln = l * (.72 + .36 * math.sin(math.pi * min(1, .18 + .74 * i / max(1, pairs - 1)))) * r.uniform(.92, 1.08)
        for sd in (-1, 1):
            if r.random() < .03: continue
            g = (1.12 - .42 * u) * open_ * r.uniform(.9, 1.1); o, q = p.leaflet(c, h + sd * g, ln, w * r.uniform(.9, 1.1), col * r.uniform(.88, 1.13), fold=r.uniform(.06, .24) * sd, light=light + r.normal(0, .05), curl=r.normal(0, .05))
            if inside(o): out.append(o); parts.append(q)
    if not out: return
    p.shade(out, (r.uniform(.004, .010), r.uniform(.010, .020)), .56, 7 * Q / 3); p.line(path[(path > .012).all(1) & (path < .988).all(1)], np.linspace(.0062, .0028, len(path))[(path > .012).all(1) & (path < .988).all(1)], rgb('6d7340') * tint * .8)
    for q in parts: p.put(q)
def rosette(p, c, R, n, cols, face=None, pairs=(4, 6), l=.30, w=.19, spin=0., spread=2 * math.pi, tint=1., droop=.10):
    """a whorl of feathered leaves at a twig's end, seen from before: the under ones first, darker, the young ones in the middle last and paler"""
    r = p.r; A = [spin + spread * (i / n - .5 * (spread < 6)) + r.normal(0, .16) for i in range(n)]; o = r.permutation(n)
    for j, i in enumerate(o): q = j / max(1, n - 1); ln = R * r.uniform(.82, 1.12) * (1.06 - .22 * q); pinnate(p, np.array(c) + r.normal(0, R * .04, 2), A[i], ln, int(r.integers(pairs[0], pairs[1] + 1)), R * l * r.uniform(.9, 1.1), w, cols, r.normal(0, .30), droop * r.uniform(.2, 1.6), tint=tint * (.66 + .46 * q), light=r.normal(0, .06))
def khaya(p, twigs=((.5, .5),), kind=0):
    r = p.r
    if kind == 0:                                                        # close: one whorl before five that stand behind it and lower
        for j in range(4): u = .3 + 2 * math.pi * (j / 4 + .02 * (-1) ** j); rosette(p, (.5 + .245 * math.cos(u), .5 + .245 * math.sin(u)), .245 + .025 * (j % 2), 7, KH, tint=.60 + .04 * j, spin=r.uniform(0, 6))
        rosette(p, (.50, .52), .40, 11, KH, tint=1.02, spin=r.uniform(0, 6))
    if kind == 1:                                                        # from the side: a twig that comes in from above, its leaves hanging
        tw = np.array([(.44, 0), (.47, .14), (.45, .28), (.50, .40)]); p.line(tw, np.linspace(.013, .008, 4), rgb('5a4c36'))
        for c, R, tt, sp in (((.26, .26), .27, .62, 1.9), ((.74, .28), .28, .66, 1.3), ((.46, .20), .28, .70, 1.6)): rosette(p, c, R, 7, KH, tint=tt, spin=sp, spread=3.6, droop=.35)
        rosette(p, (.50, .40), .46, 11, KH, tint=1.04, spin=1.57, spread=4.6, droop=.40)
    if kind == 2:                                                        # farther off: a branch's end with many whorls, at a smaller scale
        q = [((.5 + R_ * math.cos(2 * math.pi * j / n_ + n_), .5 + R_ * math.sin(2 * math.pi * j / n_ + n_)), r.uniform(.165, .20)) for R_, n_ in ((.32, 7), (.16, 4), (0, 1)) for j in range(n_)]
        for a in range(9): u = 2 * math.pi * a / 9 + r.normal(0, .2); p.line(np.array([(.5, .5), (.5 + .20 * math.cos(u + .2), .5 + .20 * math.sin(u + .2)), (.5 + .38 * math.cos(u), .5 + .38 * math.sin(u))]), [.009, .006, .003], rgb('4c4030'))
        for i, (c, R) in enumerate(q): rosette(p, np.array(c) + r.normal(0, .02, 2), R, 8, KH, tint=.60 + .42 * i / 14 * r.uniform(.8, 1.2), spin=r.uniform(0, 6), pairs=(3, 5), l=.33, w=.20)
    if kind == 3:                                                        # thin: a few leaves with sky between them, young and pale among them
        rosette(p, (.44, .40), .36, 6, KH, tint=.80, spin=r.uniform(0, 6)); rosette(p, (.60, .66), .30, 6, KH[1:] + ('7c8f3e',), tint=1.05, spin=r.uniform(0, 6)); p.line(np.array([(.12, .06), (.30, .22), (.44, .40), (.60, .66)]), [.010, .009, .007, .004], rgb('5a4c36'))
def fan(p):
    """fans of five to seven leaflets on long stalks, round a level twig, seen from below"""
    r = p.r; cols = ('4f7a30', '5d8a38', '6b9a40', '45702c', '7aa548'); tw = np.array([(0, .48), (.22, .50), (.48, .47), (.74, .52), (.90, .50)]); p.line(tw, np.linspace(.020, .008, 5), rgb('6a6250')); L = []
    for i, u in enumerate(np.linspace(.10, .98, 9)):
        c = np.array([np.interp(u * 4, range(5), tw[:, k]) for k in (0, 1)]); a = (-1 if i % 2 else 1) * r.uniform(.9, 1.5) + r.normal(0, .1); L.append((c, a, r.uniform(.13, .24)))
    for j in r.permutation(len(L)):
        c, a, st = L[j]; e = c + np.array([math.cos(a), math.sin(a)]) * st; n = int(r.integers(5, 8)); q0 = r.uniform(.66, 1.08); out, parts = [], []; col = shades(r, cols) * q0; p.line(np.array([c, (c + e) / 2 + r.normal(0, .008, 2), e]), [.007, .006, .005], rgb('8a9a58') * .9)
        for i in range(n): o, q = p.leaflet(e + np.array([math.cos(a + (i - (n - 1) / 2) * .62), math.sin(a + (i - (n - 1) / 2) * .62)]) * .003, a + (i - (n - 1) / 2) * .62 + r.normal(0, .06), .165 * (1.08 - .26 * abs(i - (n - 1) / 2) / (n / 2)) * r.uniform(.92, 1.08), .20, col * r.uniform(.90, 1.12), fold=r.uniform(-.14, .14), tip=.75, belly=.52, curl=r.normal(0, .06)); (out.append(o), parts.append(q)) if inside(o) else None
        if out: p.shade(out, (.006, .014), .62, 8); [p.put(q) for q in parts]
def gum(p):
    """large stiff leaves, dark and shining, in whorls that look up at the twigs' ends, most of them seen from the side (12/5/2008, 09:10, low on the left out of the corridor's window)"""
    r = p.r; cols = ('24361f', '2c4224', '354d29', '3f5a2e', '2c4224', '354d29', '456233', '30482a', '4a3a28')
    for c, n, R, tt, sq, up in (((.24, .30), 7, .23, .62, .55, .50), ((.76, .26), 7, .23, .70, .45, .60), ((.50, .22), 6, .20, .58, .7, .3), ((.22, .74), 7, .24, .80, .60, .45), ((.78, .72), 7, .24, .84, .50, .55), ((.50, .84), 6, .22, .76, .5, .6), ((.50, .54), 9, .30, 1.05, .80, .22)):
        s0 = r.uniform(0, 6); A = [s0 + 2 * math.pi * i / n + r.normal(0, .14) for i in range(n)]
        for a in sorted(A, key=lambda q: math.sin(q)):                   # those behind first: sin < 0 is away from us and stands up higher
            d = np.array([math.cos(a), math.sin(a) * sq - up]); ln = float(np.linalg.norm(d)); o, q = p.leaflet(np.array(c) + d / ln * .015, math.atan2(d[1], d[0]), R * ln * r.uniform(.85, 1.1), .20 / max(.62, ln), shades(r, cols, .18) * tt * (1.12 if math.sin(a) > 0 else .84), fold=r.uniform(-.30, .30), tip=.05, belly=.60, rib=1.7, light=r.normal(0, .10)); (p.shade([o], (.006, .012), .55, 8), p.put(q)) if inside(o) else None
        t = np.linspace(0, 2 * np.pi, 14); p.poly(np.array(c) + np.stack([np.cos(t), np.sin(t)], 1) * .014, rgb('3a4a26') * tt)
def small(p):
    """an airy twig with small oval leaves, yellow in their green"""
    r = p.r; cols = ('6f8a34', '7f9a3c', '8fa845', '5f7a2e', '9aaa4c'); tips = []
    def twig(o, u, L, w, n, deep):
        t = np.linspace(0, 1, 8); b = r.normal(0, .5); P = np.array(o) + np.stack([np.cos(u + b * t), np.sin(u + b * t)], 1) * (t * L)[:, None]; p.line(P, np.linspace(w, w * .4, 8), rgb('6a5a40')); at = lambda q: np.array([np.interp(q * 7, range(8), P[:, k]) for k in (0, 1)])
        for q in np.sort(r.uniform(.15 if not deep else .1, 1, n)): tips.append((at(q), u + b * q))
        if not deep: [twig(at(q), u + b * q + sd * r.uniform(.5, 1.0), L * r.uniform(.42, .60), w * .6, 9, 1) for q, sd in ((.35, 1), (.52, -1), (.70, 1), (.84, -1))]
    for a in range(8): twig((.5, .5), 2 * math.pi * a / 8 + r.normal(0, .2), r.uniform(.30, .44), .008, 12, 0)
    o = r.permutation(len(tips))
    for j, i in enumerate(o):
        c, h = tips[i]; q_, q = p.leaflet(c, h + r.choice((-1, 1)) * r.uniform(.3, 1.3), r.uniform(.048, .078), .29, shades(r, cols, .22) * (.70 + .42 * j / len(o)) * r.uniform(.9, 1.1), fold=r.uniform(-.14, .14), tip=.2, belly=.5)
        if inside(q_): p.shade([q_], (.004, .008), .7, 5); p.put(q)
def flame(p):
    """a flame tree's leaves: twice feathered, so fine that a leaf looks like a feather"""
    r = p.r; cols = ('6f9436', '7fa53e', '92b84a', '5f8430', 'a4c65a')
    A = [(.5 + r.normal(0, .03), .5 + r.normal(0, .03), 2 * math.pi * i / 8 + r.normal(0, .14)) for i in range(8)]
    for j in r.permutation(len(A)):
        x, y, a = A[j]; L = r.uniform(.36, .47); n = 12; b = r.normal(0, .25); t = np.linspace(0, 1, 12); H = a + b * t; path = np.array([x, y]) + np.r_[[[0, 0]], np.cumsum(np.stack([np.cos(H), np.sin(H)], 1)[:-1] * L / 11, 0)]; col = shades(r, cols, .12) * r.uniform(.66, 1.08); out, bits = [], []
        for u in np.linspace(.14, .99, n):
            c = np.array([np.interp(u, t, path[:, k]) for k in (0, 1)]); h = a + b * u; ln = .100 * math.sin(math.pi * (.12 + .87 * u)) ** .75 + .004
            for sd in (-1, 1):
                g = h + sd * (1.18 - .38 * u); e = c + np.array([math.cos(g), math.sin(g)]) * ln; no = np.array([-math.sin(g), math.cos(g)]) * .0074; out.append(np.array([c + no * .6, (c + e) / 2 + no, e + no * .3, e - no * .3, (c + e) / 2 - no, c - no * .6])); m = max(3, int(9 * ln / .108))
                for v in np.linspace(.12, .98, m):
                    q = c + (e - c) * v
                    for s2 in (-1, 1): k = g + s2 * 1.05; d = np.array([math.cos(k), math.sin(k)]); f = np.array([-d[1], d[0]]); l = .0106 * (1.1 - .35 * v); bits.append((np.array([q, q + d * l * .5 + f * l * .32, q + d * l, q + d * l * .5 - f * l * .32]), col * r.uniform(.84, 1.16) * (1 + .10 * s2)))
        p.shade(out, (.005, .012), .68, 6); [p.poly(o_, col * .80) for o_ in out]; p.line(path, np.linspace(.0055, .002, 12), rgb('7a8a40'))
        for P_, c_ in bits: p.poly(P_, c_)
DRAW = dict(khaya=lambda p: khaya(p, kind=0), khayab=lambda p: khaya(p, kind=1), khayac=lambda p: khaya(p, kind=2), khayad=lambda p: khaya(p, kind=3), fan=fan, gum=gum, small=small, flame=flame)
def draw(only=None):
    A = np.zeros((2 * S, 4 * S, 4), np.uint8)
    for i, (n, (u, v)) in enumerate(CELL.items()):
        p = Pic(40 + i); DRAW[n](p); e = S * Q; b = 6 * Q; m = np.zeros((e, e), np.float32); m[b:-b, b:-b] = 1; p.a *= m        # (nothing reaches the picture's edge)
        a = cv2.resize(p.a, (S, S), interpolation=cv2.INTER_AREA); c = cv2.resize(p.c * p.a[..., None], (S, S), interpolation=cv2.INTER_AREA) / np.maximum(a, 1e-4)[..., None]
        k = (a > .35).astype(np.float32); f = c * k[..., None]; w = k.copy()                                                     # beyond the edges the leaves' own colour goes on, so that no dark rim shows in the smaller sizes
        for z in (3, 9, 31, 101): g = cv2.blur(f, (z, z)) / np.maximum(cv2.blur(w, (z, z)), 1e-4)[..., None]; h = (w == 0) & (cv2.blur(w, (z, z)) > 1e-3); f[h] = g[h]; w[h] = 1
        c = np.where(k[..., None] > 0, c, f); A[v * S:(v + 1) * S, u * S:(u + 1) * S] = np.dstack([np.clip(c, 0, 255), a * 255]).round().astype(np.uint8); print(n, 'covers', round(float((a > .5).mean()), 2), flush=True)
    cv2.imwrite('/home/claude/sch/tex/twigs.webp', A[..., [2, 1, 0, 3]], [cv2.IMWRITE_WEBP_QUALITY, 88]); print('twigs.webp', os.path.getsize('/home/claude/sch/tex/twigs.webp') // 1000, 'kB'); return A
# ── the cards that wear them ──
nrm = lambda v: v / max(1e-9, float(np.linalg.norm(v)))
class Leaves:
    """sprays of leaves, each a square of four corners bent a little along one diagonal; put() hands them to the kit in one lot"""
    def __init__(s, r): s.r = r; s.P, s.N, s.U, s.K = [], [], [], []
    def card(s, c, n, up, size, cell, tint, bend=.10):
        n = nrm(np.asarray(n, float)); b = np.asarray(up, float); b = b - n * (b @ n); b = nrm(b) if np.linalg.norm(b) > 1e-3 else nrm(np.cross(n, [1., .2, .1])); a = np.cross(b, n); u0, v0 = CELL[cell]; fl = s.r.random() < .5; e = (.008, .992)
        for j, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): s.P.append(np.asarray(c) + (a * x + b * y) * size / 2 - n * (bend * size if j % 2 else 0)); s.N.append(nrm(n + (a * x + b * y) * .22)); fx = e[(x > 0) != fl]; s.U.append(((u0 + fx) / 4, 1 - (v0 + e[y < 0]) / 2))
        s.K += [tint] * 4
    def put(s, k, mat='twigs', less=0):
        """less: every so-manieth spray is left out"""
        if not s.P: return
        if less: q = np.repeat(np.arange(len(s.P) // 4) % less != less - 1, 4); s.P, s.N, s.U, s.K = ([v for v, o in zip(w, q) if o] for w in (s.P, s.N, s.U, s.K))
        n = len(s.P) // 4; T = (np.arange(n)[:, None, None] * 4 + np.array([[0, 1, 2], [0, 2, 3]])).reshape(-1, 3); k.add(np.array(s.P), np.array(s.N), np.array(s.U), T, mat); k.K[-1] = np.clip(k.K[-1] * np.array(s.K, float), 0, 1.6)
def green(r, base=(1., 1., 1.), spread=.11): l = r.uniform(1 - spread, 1 + spread); h = r.normal(0, .05); return np.array(base) * [l * (1 + 1.2 * h), l * (1 + .3 * h), l * (1 - .8 * h)]
def tuft(L, c, d, rr, n, far=False, tint=(1., 1., 1.), hang=.38, kinds=('khaya', 'khayab', 'khayad'), frm=None, aside=False):
    """a khaya's twig ends: whorls that look up and out, others that hang under them. c: where, d: which way the twig goes; aside: a tree nobody ever stands under, seen from the side over a roof: its sprays turn their faces outward, for those that lay flat showed as splinters"""
    r = L.r; c = np.asarray(c, float); frm = c if frm is None else np.asarray(frm, float)
    for i in range(n):                                                    # (thickest at the twig's end, some of them back along it)
        q = 1.12 - r.random() ** 1.6 * .85; o = r.normal(0, 1, 3); o = nrm(o) * r.uniform(.2, 1.) ** .6 * rr * np.array([1, .62, 1]) * (.6 + .4 * q); p = frm + (c - frm) * q + o; out = nrm(o * [1, .6, 1] + np.asarray(d) * .5 * rr)
        if far: L.card(p, (out * [1, .45, 1] + [0, .10, 0] if aside else out * .7 + [0, .45, 0]) + r.normal(0, .35, 3), r.normal(0, 1, 3), METRES['khayac'] * r.uniform(.85, 1.15), 'khayac', green(r, tint), .12)
        elif r.random() < hang: L.card(p - [0, .18, 0], np.array([out[0], r.uniform(-.25, .35), out[2]]) + r.normal(0, .25, 3), np.array([0, 1., 0]) + r.normal(0, .22, 3), METRES['khayab'] * r.uniform(.8, 1.1), kinds[1], green(r, tint), .10)
        else: q = kinds[2] if r.random() < .22 else kinds[0]; L.card(p, out * .75 + [0, .55, 0] + r.normal(0, .30, 3), r.normal(0, 1, 3), METRES['khaya'] * r.uniform(.8, 1.12), q, green(r, tint), .12)
if __name__ == '__main__':
    A = draw().astype(np.float32); k = A[..., 3:] / 255; cv2.imwrite('/home/claude/sch/p2/twigs.png', (A[..., :3] * k + np.array([214, 226, 236]) * (1 - k))[..., ::-1])
