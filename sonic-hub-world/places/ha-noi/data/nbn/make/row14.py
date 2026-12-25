"""ngõ 294, the last stretch before the school's gate, house by house on both sides, as his six pictures of 1/3/2014 show it: their cameras were solved together with every corner that two or more of them share,
so each front, canopy and balcony stands where it was measured (0.02 to 0.05 m near the gate, some 0.3 m toward the bend). In the school's own metres: x along the lane, z south, y over the lane's floor.
face(k, a, b): on a front between two corners (x, z), a the left one for who looks at it: x along it, y up, z out of it. What hangs over the lane is laid out in the school's metres, not the front's"""
from houses import *
import functools, common as _c
leaf = functools.partial(_c.leaf, lean=True)                                    # (doors without the faces of their beads that nobody sees)
M.update(batsoc=dict(map='batsoc', color='#ffffff', tile=[.36, .20], rough=.7, two=True, thin=.35), xanhsoc=dict(map='xanhsoc', color='#ffffff', tile=[.30, .16], rough=.8, two=True, thin=.35), socnau=dict(map='socnau', color='#ffffff', tile=[.64, .16], rough=.9, two=True), tuongcu=dict(map='tuongcu', color='#ffffff', tile=[4., 4.], rough=.93), cocngo=dict(map='cocngo', color='#ffffff', tile=[1, 1], rough=.92)); M.update(sancu=dict(map='sancu', color='#ffffff', tile=[6.4, 6.4], rough=.92), nenngo=dict(map='nenngo', color='#cfc7bb', tile=[20.48, 5.76], rough=.78), lanecem=dict(map='conc2', color='#9d958a', tile=[3., 3.], rough=.85), cuaxanh=dict(map='cuaxanh', nmap='cuaxanh_n', color='#ebc0bd', tile=[1, 1], clamp=True, rough=.5, nk=.6), dado=dict(map='dado', color='#fff6f0', tile=[.5, .8], rough=.25))      # (rowpics.py)
def face(k, a, b): d = np.subtract(b, a); return k.at(a[0], 0, a[1], ry=-math.degrees(math.atan2(d[1], d[0])))
def _ear(ring, holes=()):
    import mapbox_earcut as E
    R = [np.asarray(ring, float), *[np.asarray(h, float) for h in holes]]; p = np.concatenate(R); return p, E.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3).astype(int)
def vflat(k, ring, z, mat, lm=12, holes=()):
    """an upright surface of any outline (x, y) at z, with holes, seen from +z"""
    p, T = _ear(ring, holes); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; k.add(np.stack([p[:, 0], p[:, 1], np.full(len(p), z)], 1), np.tile([0, 0, 1.], (len(p), 1)), p, T, mat, p, lm)
def reveal(k, ring, z, d, mat, lm=0):
    """the edges of an opening of any outline, d deep"""
    c = np.mean(ring, 0)
    for a, b in zip(ring, [*ring[1:], ring[0]]): skin(k, [(*a, z), (*b, z), (*b, z - d), (*a, z - d)], None, (*c, z - d / 2), mat, lm)
def plank(k, ring, d, mat):
    """a board of any outline, d thick, standing upright"""
    vflat(k, ring, d / 2, mat, 8);
    with k.at(ry=180): vflat(k, [(-x, y) for x, y in ring], d / 2, mat, 0)
    for a, b in zip(ring, [*ring[1:], ring[0]]): m = np.add(a, b) / 2; n = np.array([b[1] - a[1], a[0] - b[0]]); skin(k, [(*a, d / 2), (*b, d / 2), (*b, -d / 2), (*a, -d / 2)], None, (*(m + n * 9), 0), mat, 0)
def slab(k, P, y0, y1, side, under=None, top=None, lm=12, ulm=12, skip=()):
    """a plate of any outline (x, z): its rim, its underside, its top; skip: sides (counted from 0) that lie against a wall"""
    P = [tuple(map(float, p)) for p in P]; A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); L = 0
    for i, (a, b) in enumerate(zip(P, P[1:] + P[:1])):
        d = np.subtract(b, a); n = np.array([d[1], -d[0]]) * np.sign(A); w = float(np.hypot(*d)); m = (np.add(a, b) / 2)
        if i not in skip: skin(k, [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], [[L, 0], [L + w, 0], [L + w, y1 - y0], [L, y1 - y0]], (m[0] + n[0] * 9, y0, m[1] + n[1] * 9), side, lm)
        L += w
    if top: flat(k, P, y1, top, lm=6)
    if under:
        p, T = _ear(P); a, b, c = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; s = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[s < 0] = T[s < 0][:, ::-1]; k.add(np.stack([p[:, 0], np.full(len(p), y0), p[:, 1]], 1), np.tile([0, -1., 0], (len(p), 1)), p, T, under, p, ulm)
def grow(P, d, keep=0.):
    """an outline pushed out by d along its lane side; the corners against the wall (the first and the last) stay in the wall's line"""
    P = np.array(P, float); A = np.sign(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, np.roll(P, -1, 0)))); N = []
    for i in range(len(P)):
        n = np.zeros(2)
        for a, b in ((P[i - 1], P[i]), (P[i], P[(i + 1) % len(P)])):
            if (i == 0 and a is not P[i] and np.allclose(a, P[-1])) or (i == len(P) - 1 and np.allclose(b, P[0])): continue
            e = b - a; n += np.array([e[1], -e[0]]) * A / (np.hypot(*e) + 1e-9)
        N.append(P[i] + n / max(.6, np.hypot(*n)) * d)
    return [tuple(p) for p in N]
def railing(k, P, y0, y1, mat, step=.13, r=.008, top=.02, belly=0., level=0):
    """an iron railing along a line of corners (x, z): uprights that may swell out (belly), or `level` rails one over another"""
    P = [np.array(p, float) for p in P]; k.tube([(p[0], y1, p[1]) for p in P], top, mat, n=6); k.tube([(p[0], y0 + .05, p[1]) for p in P], top * .7, mat, n=5)
    for i in range(level): y = y0 + (y1 - y0) * (i + 1) / (level + 1); k.tube([(p[0], y, p[1]) for p in P], r, mat, n=4)
    for a, b in zip(P, P[1:]):
        e = b - a; w = float(np.hypot(*e)); n = np.array([-e[1], e[0]]) / w; m = max(1, int(round(w / (step if not level else .7)))); n = n if n[1] > -.2 else -n
        for i in range(m + 1):
            p = a + e * i / m
            if belly: t = np.linspace(0, 1, 6); k.tube([(p[0] + n[0] * belly * np.sin(np.pi * min(1, q * 1.25)) ** 1.0 * (1 - .15 * q), y0 + (y1 - y0) * q, p[1] + n[1] * belly * np.sin(np.pi * min(1, q * 1.25)) * (1 - .15 * q)) for q in t], r, mat, n=4, caps=False)
            else: k.cyl((p[0], y0, p[1]), (p[0], y1, p[1]), r * (1.6 if level else 1), mat, n=4, caps=False)
def cloth_on(k, P, y0, y1, mat, off=0., lm=8):
    """a net or a cloth hung along a line of corners"""
    L = 0
    for a, b in zip(P, P[1:]):
        w = math.hypot(b[0] - a[0], b[1] - a[1]); f = lambda u, v, a=a, b=b: np.array([a[0] + (b[0] - a[0]) * u, y0 + (y1 - y0) * v, a[1] + (b[1] - a[1]) * u + off + .015 * np.sin(u * w * 7 + L)]); k.sheet(f, max(2, int(w / .3)), 2, mat, lm=lm); L += w
def bead(k, P, r, mat, n=5, step=.35):
    """a round moulding or a pipe, with a ring of corners every `step` metres, so that light and shade fall along it"""
    Q = [np.array(P[0], float)]
    for a, b in zip(P, P[1:]): a, b = np.array(a, float), np.array(b, float); m = max(1, int(round(np.linalg.norm(b - a) / step))); Q += [a + (b - a) * i / m for i in range(1, m + 1)]
    k.tube([tuple(q) for q in Q], r, mat, n=n)
def chainwheel(k, r=.185):
    """the wheel a shutter is wound with: a grey rim on four spokes, the chain lying in its scalloped edge"""
    a = np.linspace(0, 2 * np.pi, 65)[:-1]; o = [((r + .013 * abs(np.sin(q * 8)) ** .6) * np.cos(q), (r + .013 * abs(np.sin(q * 8)) ** .6) * np.sin(q)) for q in a]; H = []
    for i in range(4): b = np.linspace(i * np.pi / 2 + .20, (i + 1) * np.pi / 2 - .20, 7); H.append([(r * .74 * np.cos(q), r * .74 * np.sin(q)) for q in b] + [(r * .27 * np.cos(q), r * .27 * np.sin(q)) for q in b[::-1]])
    vflat(k, [(r * .90 * np.cos(q), r * .90 * np.sin(q)) for q in a[::2]], .012, 'mt#8a9296', 0, H)
    with k.at(ry=180): vflat(k, [(r * .90 * np.cos(q), r * .90 * np.sin(q)) for q in a[::2]], .012, 'mt#747c80', 0, H)
    I = [(r * .90 * np.cos(q), r * .90 * np.sin(q)) for q in a]
    for s in (1, -1):
        with k.at(ry=0 if s > 0 else 180): vflat(k, o, .034, 'mt#33363a', 0, [I])
    [skin(k, [(*p, .034), (*q, .034), (*q, -.034), (*p, -.034)], None, (p[0] * 9, p[1] * 9, 0), 'mt#2b2d31', 0) for p, q in zip(o, o[1:] + o[:1])]; [skin(k, [(*p, .034), (*q, .034), (*q, -.034), (*p, -.034)], None, (0, 0, 0), 'mt#4a4f54', 0) for p, q in zip(I[::2], I[2::2] + I[:1])]; k.cyl((0, 0, -.05), (0, 0, .05), .022, 'mt#3a3d40', n=8)
def dome(k, x, y, z, r=.13): ell(k, (x, y, z), (r, .05, r), 'pl#d2d4cf', 12, 5)
def body(k, W, H, col, D=9, par=.8, west=True, east=True):
    """what stands behind a front: its sides, its flat roof, the low wall on it"""
    [(skin(k, [(x, 0, 0), (x, 0, -.8), (x, 4.6, -.8), (x, 4.6, 0)], None, (x + s * 9, 3, -.4), col, 14), skin(k, [(x, 4.6, 0), (x, 4.6, -.8), (x, H, -.8), (x, H, 0)], None, (x + s * 9, 6, -.4), col, 8), skin(k, [(x, 0, -.8), (x, 0, -D), (x, H, -D), (x, H, -.8)], None, (x + s * 9, 3, -3), col, 4)) for x, s, q in ((0, -1, west), (W, 1, east)) if q]; k.quad((0, H, 0), (W, H, 0), (W, H, -D), (0, H, -D), 'concrete#a8a49a', lm=3); k.box(0, H, -.12, W, H + par, 0, col, lm=5, skip='y'); [k.box(x, H, -D, x + .1, H + par, -.12, col, lm=0, skip='y') for x in (0, W - .1)]
def flowers(k, x0, x1, y, z, g, col='d2622a', n=26): [pot_plant(k, x, y, z, g) for x in np.arange(x0, x1, .42)]; [ell(k, (g.uniform(x0, x1), y + .42 + g.uniform(0, .22), z + g.uniform(-.12, .15)), (.028, .028, .028), 'mt#' + col, 6, 4) for _ in range(n)]
# ── the north side, from the gate east ──
def house_w(k, SG):
    """no. 14, white: a dark folding grille beside a broad white pillar with the number on it, a dark wooden light over a low lintel with a rosette; its canopy runs with the lane, not with its front"""
    A, B = (24.12, -.82), (27.05, -.31); L = 2.974; w = 'stucco#f1f0ec'
    with face(k, A, B):
        wall(k, L, 3.52, w, [(.50, .04, L - .03, 2.40), (.62, 2.64, L - .03, 3.03)], lm=14, depth=.12); xepgate(k, .50, .04, L - .03, 2.40, -.10, col='#8c848a'); k.box(2.40, .04, -.09, 2.47, 2.40, -.05, 'mt#4c5668', lm=6); k.box(2.405, 1.92, -.05, 2.465, 2.02, -.02, 'me#8f96a2', lm=0)
        window(k, .62, 2.64, L - .03, 3.03, z=-.07, n=3, mat='mt#4b3a33', glass='gl#4a4a47', w=.04); k.box(.58, 2.60, 0, L - .02, 2.645, .03, 'mt#4b3a33', lm=0); k.box(.48, 0, 0, L - .02, .05, .16, 'granite#4a4644', lm=8)
        ell(k, (2.31, 2.49, .012), (.042, .062, .014), 'mt#8b8580', 12, 5); ell(k, (2.31, 2.49, .024), (.018, .026, .010), 'mt#4a4644', 8, 4)
        with k.at(.26, 2.06, .006): SG.put(k, 'n14', 0, 0, 0, lm=0, thick=.006)
        for i, sp in enumerate((dict(k='win', w=1.3, fr='pl#dcdeda'), dict(k='win', w=1.3, fr='pl#dcdeda'))): floor_(k, L, 3.52 + i * 3.1, 3.1, sp, np.random.default_rng(2 + i), 'stucco#e4e3dd', 'stucco#f0efe9')
        body(k, L, 9.72, 'stucco#dcdad2', 8)
    slab(k, [(24.13, -.80), (27.05, -.31), (27.05, .45), (24.2, .37)], 3.50, 3.73, 'stucco#dedbd2', 'stucco#d9d6ce', 'concrete#a8a096', skip=(0,)); k.box(25.5, 3.488, -.12, 25.95, 3.5, .10, 'pl#eceeee', lm=0)
    with k.at(24.06, 2.32, -1.05, ry=-90): acbox(k)
    k.tube([(24.1, 2.35, -.90), (23.9, 2.33, -.86), (23.9, 2.08, -.86), (24.1, 2.06, -.86)], .035, 'pl#e6e8e6', n=7)
BAY = [(27.42, -.27), (27.42, .60), (27.74, 1.0), (29.40, 1.0), (29.73, .62), (29.73, -.27)]
def bay(k, y, cloth):
    """the many-sided bay over the green door, its stepped mouldings, its low iron rail, the green cloth drawn round it"""
    slab(k, BAY, y, y + .23, 'stucco#ded6c4', 'stucco#d6d2c8', None, skip=(5,)); slab(k, grow(BAY, .035), y + .23, y + .29, 'stucco#cbbfa6', 'stucco#cbbfa6', lm=8, skip=(5,)); slab(k, grow(BAY, .015), y + .29, y + .36, 'stucco#d8ceb8', None, lm=8, skip=(5,)); slab(k, grow(BAY, .085), y + .36, y + .45, 'stucco#c9bda4', 'stucco#c9bda4', 'concrete#a0988a', lm=8, skip=(5,))
    R = BAY[1:5]; railing(k, R, y + .47, y + 1.18, 'mt#23463e', level=5, r=.011, top=.02); I = [(27.50, -.2), (27.50, .55), (27.80, .90), (29.34, .90), (29.63, .56), (29.63, -.2)]; cloth_on(k, I, y + .50, y + 2.92, 'bamboo#2f6f5e'); dome(k, 28.95, y - .02, .50)
def house_12(k):
    """the green steel door between red granite, a low arched light over it, a bay over that"""
    A, B, L = (27.05, -.32), (29.76, -.24), 2.711; c = 'stucco#e2d3b2'; a = np.linspace(0, np.pi, 17); arc = [(1.33 + 1.11 * np.cos(t), 2.94 + .49 * np.sin(t) ** .85) for t in a]
    with face(k, A, B):
        vflat(k, [(0, 0), (.24, 0), (.24, 2.69), (2.46, 2.69), (2.46, 0), (L, 0), (L, 3.80), (0, 3.80)], 0, c, 14, [arc]); reveal(k, arc, 0, .16, 'stucco#c9bb9c'); vflat(k, arc, -.15, 'gl#5a605f', 8); k.tube([(1.33 + 1.18 * np.cos(t), 2.93 + .56 * np.sin(t) ** .85, .035) for t in a], .055, 'stucco#e6dab8', n=6); k.tube([(1.33 + 1.115 * np.cos(t), 2.93 + .50 * np.sin(t) ** .85, .05) for t in a], .022, 'stucco#d8c8a2', n=5); [k.box(x, 2.83, 0, x + .13, 2.95, .10, 'stucco#ece6d8', lm=0) for x in (.05, 2.48)]
        [k.box(*q, 'dado', lm=12, skip='z') for q in ((0, 0, 0, .24, 2.69, .05), (2.46, 0, 0, 2.70, 2.69, .05), (0, 2.69, 0, 2.70, 2.83, .055))]; [skin(k, [(x, 0, .05), (x, 0, -.18), (x, 2.69, -.18), (x, 2.69, .05)], None, (x + s * 9, 1, 0), 'dado', 14) for x, s in ((.24, 1), (2.46, -1))]; skin(k, [(.24, 2.69, .05), (2.46, 2.69, .05), (2.46, 2.69, -.18), (.24, 2.69, -.18)], None, (1, -9, 0), 'dado', 12)
        ell(k, (1.33, 2.76, .06), (.075, .085, .035), 'stucco#d6c4a4', 12, 7); ell(k, (1.33, 2.76, .095), (.04, .045, .02), 'stucco#b8a486', 9, 5); k.box(.24, 0, -.18, 2.46, .06, .03, 'granite#c8c4be', lm=8)
        for i in range(4): x = .24 + i * .555; u = (0, 1) if i % 2 == 0 else (1, 0); k.quad((x, .06, -.17), (x + .555, .06, -.17), (x + .555, 2.69, -.17), (x, 2.69, -.17), 'cuaxanh', [[u[0], 0], [u[1], 0], [u[1], 1], [u[0], 1]], lm=14)
        k.tube([(1.31, 1.02, -.165), (1.30, 1.04, -.11), (1.29, 1.22, -.10), (1.30, 1.42, -.11), (1.31, 1.44, -.165)], .012, 'mt#17302b', n=6); k.tube([(1.39, 1.02, -.165), (1.39, 1.04, -.12), (1.39, 1.42, -.12), (1.39, 1.44, -.165)], .012, 'mt#17302b', n=6)
        for i, sp in enumerate((dict(k='balc', out=0, dc='mt#3a5a50'), dict(k='balc', out=0, dc='mt#3a5a50'), dict(k='win'))): floor_(k, L, 3.80 + i * 2.95, 2.95, sp, np.random.default_rng(5 + i), 'stucco#ddd2ba', 'stucco#e8e0cc')
        body(k, L, 12.65, 'stucco#d5ccb8', 10)
    bay(k, 3.75, 1); bay(k, 6.70, 1); cloth_on(k, [(27.38, -.25), (27.38, .58)], 4.15, 9.4, 'awn#dfe6e6', lm=10); cloth_on(k, [(27.38, .58), (27.68, 1.05), (28.0, 1.08)], 4.15, 9.4, 'awn#dfe6e6', lm=10)
RND = [(29.86, -.02), (29.86, .79), (30.27, .82), *[(31.19 - .92 * math.cos(t), .82 + .30 * math.sin(t)) for t in np.linspace(.25, math.pi - .25, 13)], (32.11, .82), (32.50, .79), (32.50, -.02)]
def house_10(k, SG):
    """no. 10: a white frame, the sweet shop a high step up, a canopy that dips toward a disc in its middle, a round balcony with a swelling white rail"""
    w, v = 'stucco#e6e2d6', 'stucco#d9cdb8'; L = 2.80
    with face(k, (29.75, 0), (32.55, 0)):
        wall(k, L, 4.16, v, [(.37, .60, 2.45, 2.76), (.91, 3.34, 2.45, 3.80)], lm=16, depth=.10); k.box(0, 0, 0, .28, 3.02, .05, w, lm=14, skip='zy'); k.box(2.45, 0, 0, L, 3.02, .04, w, lm=14, skip='zy')
        k.box(.36, 0, 0, 2.62, .27, .16, 'concrete#c9c8c2', lm=14, skip='yz'); [k.box(x, .0, .158, x + .008, .27, .163, 'mt#8a8880', lm=0) for x in (.82, 1.28, 1.74, 2.2)]; k.box(.37, .27, -.02, 2.45, .60, .02, 'stucco#b5a48a', lm=10, skip='z'); k.box(.33, .56, -.12, 2.47, .61, .05, 'mt#7a6450', lm=8)
        with k.at(0, .44, -.10): inside(k, .37, 2.45, 2.32, 3.2, np.random.default_rng(4), 'stucco#d0e58c', 'whitetile#c9c4b6', 'goods')
        [k.box(.40 + j * .045, .61, -.09, .426 + j * .045, 2.74, .02, 'mt#7c6252', lm=0) for j in range(4)]; k.box(2.37, .61, -.09, 2.45, 2.74, .03, 'mt#7c6252', lm=6); k.box(.37, 2.68, -.09, 2.45, 2.76, .03, 'mt#54382a', lm=6)
        for q, an, z in ((.64, 78, -.18), (1.28, 12, -1.15), (2.02, 12, -1.0)):
            with k.at(q, .62, z, ry=an): leaf(k, .70, 2.02, 'mt#46261a', panels=3, glass=1, gmat='gl#4a6a56', lm=10)
        snacks_(k, 1.08, 2.05, 1.52, 2.30, -.30, 8); snacks_(k, 1.20, 1.95, 1.20, 1.70, -.24, 9); k.box(.74, .92, -.50, 1.80, .96, -.12, 'mt#6e4c36', lm=8); [k.box(x, .61, -.46, x + .05, .92, -.16, 'mt#5a3c2a', lm=0) for x in (.78, 1.70)]; g = np.random.default_rng(6); [k.box(x, .96, -.42, x + .10, .96 + g.uniform(.05, .16), -.20, 'pl#' + str(g.choice(['d23a2a', 'e8c23a', '3a8ac0', 'e87a2a', '6aa84a', 'd8d4c8'])), r=.01, lm=0) for x in np.arange(.80, 1.72, .12)]
        window(k, .91, 3.34, 2.45, 3.80, z=-.08, n=2, mat='mt#6a5444', glass='gl#a9c9b6', grille='mt#7a8a7c')
        with k.at(2.50, 2.28, .045): SG.put(k, 'n10', 0, 0, 0, lm=0, thick=.006)
        # the canopy: high at both ends, falling to a round disc
        c, t = 1.45, np.linspace(.20, np.pi - .20, 11); disc = [(c + .17 * np.cos(a), 3.10 + .17 * np.sin(a)) for a in t]; top = [(2.75, 3.37), (c + .19, 3.145), *disc, (c - .19, 3.13), (.13, 3.35)]
        vflat(k, [(.13, 3.03), (2.75, 3.03), *top], .69, w, 16); [skin(k, [(*a, .69), (*b, .69), (*b, .61), (*a, .61)], None, (a[0], 99, .6), w, 0) for a, b in zip(top, top[1:])]; [skin(k, [(b[0], 3.12, .61), (a[0], 3.12, .61), (*a, .61), (*b, .61)], None, (1, 3, -99), 'concrete#b8ae9e', 6) for a, b in zip(top, top[1:])]
        bead(k, [(2.76, 3.375, .70), (c + .20, 3.155, .70)], .018, w); bead(k, [(c - .20, 3.14, .70), (.12, 3.355, .70)], .018, w); k.tube([(c + .175 * np.cos(a), 3.10 + .175 * np.sin(a), .705) for a in np.linspace(-.1, np.pi + .1, 13)], .018, w, n=5)
        skin(k, [(.13, 3.03, 0), (2.75, 3.03, 0), (2.75, 3.03, .69), (.13, 3.03, .69)], None, (1, -99, 0), 'stucco#d5d1c8', 14); [skin(k, [(x, 3.03, 0), (x, 3.03, .69), (x, y, .69), (x, y, 0)], None, (x + s * 99, 3, 0), m, 10) for x, s, y, m in ((.13, -1, 3.35, w), (2.75, 1, 3.37, 'concrete#8c8276'))]; k.quad((.13, 3.12, .61), (2.75, 3.12, .61), (2.75, 3.12, 0), (.13, 3.12, 0), 'concrete#a89e90', lm=6)
        for i, sp in enumerate((dict(k='balc', out=0, dc='mt#6a4a3a'), dict(k='win'))): floor_(k, L, 4.16 + i * 3.35, 3.35, sp, np.random.default_rng(9 + i), v, 'stucco#ece8dc')
        body(k, L, 10.86, 'greywash#d8d0c0', 10); bead(k, [(.05, 0, .10), (.05, 4.1, .10)], .04, 'pl#d2d2cc', 7)
    slab(k, RND, 4.15, 4.35, 'stucco#d4cfc4', 'stucco#cfcac2', None, skip=(len(RND) - 1,)); slab(k, grow(RND, .04), 4.35, 4.42, 'stucco#b9b2a4', 'stucco#b9b2a4', lm=8, skip=(len(RND) - 1,)); slab(k, grow(RND, .07), 4.42, 4.50, 'stucco#a8a094', 'stucco#a8a094', 'concrete#9a9286', lm=8, skip=(len(RND) - 1,)); railing(k, RND[1:-1], 4.50, 5.16, 'mt#e2dfd6', step=.12, r=.009, belly=.17); [pot_plant(k, x, 4.51, .74, np.random.default_rng(int(x * 9))) for x in (30.6, 31.9)]
    with k.at(32.02, 0, .40, rz=-9.5, rx=-8.5): k.box(0, 0, -.02, .30, 1.92, .02, 'mt#756a5e', lm=14); k.box(-.03, 1.60, -.05, .46, 1.64, .12, 'mt#6c6156', lm=0); k.box(.12, 1.22, .02, .19, 1.60, .05, 'mt#7a6f62', lm=0)                                   # the long board that leans there
    with k.at(32.44, 0, .16, ry=20): k.box(-.11, 0, -.08, .11, .30, .08, 'cl#e2622a', r=.05, lm=0)
def snacks_(k, x0, x1, y0, y1, z, seed): snackwall(k, x0, x1, y0, y1, z, np.random.default_rng(seed), max(1, int((x1 - x0) / .32)))
B8 = [(32.50, -.22), (32.48, .88), (32.78, .91), (32.95, 1.17), (34.66, 1.17), (34.84, .97), (35.16, .97), (35.16, -.04)]
def house_8(k, SG):
    """no. 8: a wide opening between maroon folding shutters, a light with cut corners over it, a deep balcony of weathered cement"""
    A, B, L = (32.55, -.24), (35.40, -.02), 2.858; w = 'stucco#ddd8ca'; light = [(.27, 2.85), (2.22, 2.85), (2.22, 3.02), (2.05, 3.24), (.44, 3.24), (.27, 3.07)]
    with face(k, A, B):
        vflat(k, [(0, 0), (.14, 0), (.14, 2.68), (2.31, 2.68), (2.31, 0), (L, 0), (L, 3.56), (0, 3.56)], 0, w, 16, [light]); reveal(k, light, 0, .12, 'stucco#cfc9ba'); vflat(k, light, -.10, 'gl#39463f', 8); [k.box(x, 2.85, -.095, x + .02, 3.24, -.06, 'mt#5a3a2c', lm=0) for x in (.75, 1.24, 1.73)]; [k.box(.29 + e, y, -.09, 2.20 - e, y + .012, -.065, 'mt#5a3a2c', lm=0) for y, e in ((2.94, 0), (3.03, 0), (3.12, .06), (3.19, .12))]
        o = [(.20, 2.80), (2.29, 2.80), (2.29, 3.04), (2.08, 3.31), (.41, 3.31), (.20, 3.09)]; bead(k, [(*a, .02) for a in o + o[:1]], .035, 'stucco#e6e2d6'); k.box(.05, 2.68, 0, L - .06, 2.79, .05, 'stucco#e6e2d6', lm=10)
        [skin(k, [(x, 0, 0), (x, 0, -.14), (x, 2.70, -.14), (x, 2.70, 0)], None, (x + s * 9, 1, 0), w, 14) for x, s in ((.14, 1), (2.31, -1))]; skin(k, [(.14, 2.68, 0), (2.31, 2.68, 0), (2.31, 2.68, -.30), (.14, 2.68, -.30)], None, (1, -9, 0), w, 14); k.box(-.02, 0, 0, L, .10, .24, 'concrete#a39b8f', lm=12, skip='yz'); k.box(.14, .10, -.12, 2.31, .28, .06, 'concrete#9a9388', lm=10, skip='yz')
        with k.at(0, .12, -.12): inside(k, .14, 2.31, 2.56, 3.6, np.random.default_rng(6), 'stucco#cfe0cf', 'whitetile#b8b8b0', 'none')
        for x in (.15, 2.03): [k.box(x + j * .055, .28, -.10, x + j * .055 + .034, 2.66, .0, 'mt#6e2a30', lm=6) for j in range(5)]
        with k.at(1.45, .28, -.45): table_goods_(k, 1.15, 3)
        with k.at(1.15, .28, -1.75, ry=8): k.box(-.5, 0, -.35, .5, .85, .35, 'pl#e8eaea', lm=8); k.box(-.52, .85, -.4, .52, .90, .3, 'pl#dfe4e6', lm=0, r=.01); k.quad((-.44, .92, .10), (.44, .92, .10), (.44, 1.42, -.30), (-.44, 1.42, -.30), 'gl#c8d2d2', lm=6)
        goods(k, 1.2, .55, 2.25, 1.95, -3.58, np.random.default_rng(12)); snacks_(k, .4, 1.2, 1.35, 1.8, -3.5, 14)
        with k.at(.13, 1.36, .02): SG.put(k, 'kem', .0, 0, 0, w=.27, h=.40, lm=0, thick=.006)
        with k.at(2.55, 2.59, .012): SG.put(k, 'n8', 0, 0, 0, lm=0, thick=.006)
        for i, sp in enumerate((dict(k='balc', out=0, dc='mt#7a8a86', wash=0), dict(k='win'))): floor_(k, L, 3.56 + i * 3.3, 3.3, sp, np.random.default_rng(15 + i), 'stucco#d8cfbc', 'stucco#e0d8c6')
        body(k, L, 10.16, 'greywash#d0c6b4', 10)
    slab(k, B8, 3.54, 3.72, 'concrete#a59d92', 'stucco#d3cfc6', None, lm=14, skip=(7,)); slab(k, grow(B8, .03), 3.72, 3.80, 'concrete#7d746a', 'concrete#7d746a', lm=10, skip=(7,)); slab(k, grow(B8, .07), 3.80, 3.90, 'concrete#6c645b', 'concrete#6c645b', 'concrete#857d72', lm=10, skip=(7,)); railing(k, B8[1:-1], 3.90, 4.56, 'mt#5c4a42', step=.13, r=.010, top=.026)
    g = np.random.default_rng(15); [pot_plant(k, x, 3.91, .98, g) for x in (33.1, 33.55, 34.0, 34.4)]; k.cyl((32.6, 5.75, .55), (35.1, 5.75, .55), .008, 'mt#4a4a48', n=4); [k.box(x, 5.75 - h_, .54, x + b, 5.73, .56, 'cl#' + q, lm=0) for x, b, h_, q in ((32.8, .42, .8, 'e4e2dc'), (33.35, .36, .75, 'c23a44'), (33.8, .45, .85, 'e8e6e0'), (34.35, .38, .7, 'c9404a'))]
BS = [(35.40, -.12), (35.40, .72), (35.62, .95), (35.85, 1.15), (38.60, 1.15), (38.82, .95), (39.05, .72), (39.05, -.12)]
def house_salmon(k):
    """salmon posts and beam, a grey folding gate, four dark panes over it"""
    L = 3.80; p, w = 'stucco#d08c7c', 'stucco#d9cfc2'
    with face(k, (35.40, -.12), (39.20, -.12)):
        wall(k, L, 3.66, w, [(.36, .08, 3.30, 2.77), (.22, 3.02, 2.78, 3.45)], lm=13, depth=.12); [k.box(a, 0, 0, b, 3.66, .06, p, lm=12, skip='yz') for a, b in ((.05, .36), (3.30, 3.76))]; k.box(.36, 2.77, 0, 3.30, 3.02, .055, p, lm=12, skip='z'); k.box(.05, 3.56, 0, 3.76, 3.63, .075, 'mt#8c4c3e', lm=0); xepgate(k, .36, .08, 3.30, 2.77, -.10, col='#a2a6ac'); window(k, .22, 3.02, 2.78, 3.45, z=-.08, n=4, mat='mt#33291f', glass='gl#8a928e', w=.05); k.box(-.02, 0, 0, L, .09, .28, 'concrete#a29a8e', lm=10, skip='yz')
        for i, sp in enumerate((dict(k='balc', out=0, dc='mt#6a5a4a'), dict(k='win'))): floor_(k, L, 3.66 + i * 3.3, 3.3, sp, np.random.default_rng(25 + i), 'stucco#e2d6c6', 'stucco#dcae9c')
        body(k, L, 10.26, 'greywash#d8d0c0', 10)
    slab(k, BS, 3.68, 3.88, 'stucco#e2b6a8', 'stucco#d6cdc6', None, lm=12, skip=(7,)); slab(k, grow(BS, .05), 3.88, 3.99, 'stucco#a5665a', 'stucco#a5665a', 'concrete#a8988c', lm=8, skip=(7,)); dome(k, 37.4, 3.665, .55, .15); k.box(35.75, 3.672, .86, 38.7, 3.681, 1.0, 'mt#96604f', lm=0)
    g = np.random.default_rng(26); railing(k, BS[1:-1], 3.99, 4.75, 'mt#4a5a54', step=.14); [pot_plant(k, x, 4.0, .92, g) for x in (36.0, 36.5, 37.6, 38.1, 38.5)]; cloth_on(k, [(36.9, 1.18), (38.62, 1.18), (38.86, .96), (39.1, .72), (39.1, -.1)], 4.05, 6.9, 'bamboo#3a6f5e'); hang(k, (38.4, 1.24), (39.1, .95), 4.2, 9.2, 110, (0, 1), 'vine', .40, 8)
    skin(k, [(39.2, 0, -.12), (39.2, 0, -.82), (39.2, 10.2, -.82), (39.2, 10.2, -.12)], None, (99, 1, 0), 'stucco#ddd9cc', 12)
def house_green(k):
    """set back between its neighbours: a front all of green steel, a lattice over it, floors behind green nets"""
    A, B, L = (39.20, -.80), (43.20, -1.12), 4.013; d, e = 'mt#1f4a42', 'mt#2c6a5e'
    with face(k, A, B):
        wall(k, L, 3.62, 'stucco#d9d5c8', [(.06, .06, L - .08, 3.0), (.35, 3.10, 3.6, 3.52)], lm=10, depth=.10); k.quad((.06, .06, -.09), (L - .08, .06, -.09), (L - .08, 3.0, -.09), (.06, 3.0, -.09), 'mt#12241f', lm=0)
        for i in range(5):
            with k.at(.07 + i * .772, .07, -.05): leaf(k, .762, 2.40, d, panels=3, lm=10); [k.box(.10 + j * .062, .12, .018, .115 + j * .062, 2.30, .028, e, lm=0, skip='y') for j in range(10)]
        k.box(.06, 2.49, -.08, L - .08, 2.56, -.01, e, lm=8); [k.tube([(.10 + i * .19 + s * 0, 2.57 if s > 0 else 2.99, -.05), (.10 + (i + 1) * .19, 2.99 if s > 0 else 2.57, -.05)], .009, e, n=4, caps=False) for i in range(20) for s in (1, -1)]; k.quad((.35, 3.10, -.07), (3.6, 3.10, -.07), (3.6, 3.52, -.07), (.35, 3.52, -.07), 'gl#1e2624', lm=0); [k.cyl((x, 3.10, -.03), (x, 3.52, -.03), .008, 'mt#2a2a26', n=4, caps=False) for x in np.arange(.45, 3.6, .15)]
        bead(k, [(2.05, 0, .09), (2.05, 12.5, .09)], .055, 'pl#8792a0', 8, .6)
        for i in range(3): floor_(k, L, 3.62 + i * 3.15, 3.15, dict(k='net', nc=('#35604f', '#3f7a62', '#4a8a70')[i], out=1.0 - .1 * i, slab='stucco#d8c4b6', x0=.05, x1=L - .5, pots=i == 1), np.random.default_rng(35 + i), 'stucco#ded8c8', 'stucco#e4dccb')
        body(k, L, 13.07, 'greywash#d8d0c0', 9)
def north_side(k, SG): house_w(k, SG); house_12(k); house_10(k, SG); house_8(k, SG); house_salmon(k); house_green(k)
# ── the south side, from the gate east ──
ZS = 4.26
def table_goods_(k, w, seed): from lane import table_goods; table_goods(k, w, seed)
def house_s1(k, SG):
    """two shops side by side under one long plain overhang: a cooked-food shop with a barred light, one with its roller half down; the wall with the meters runs on to the gate's post"""
    X, L = 35.62, 7.42; c, fr = 'stucco#d8d4c4', 'mt#6e4038'
    with face(k, (X, ZS), (X - L, ZS)):
        wall(k, L, 3.52, c, [(.36, .10, 3.72, 2.50), (.46, 2.58, 3.56, 3.38), (3.90, .05, 7.18, 2.95)], lm=14, depth=.12)
        with k.at(0, 0, -.12): inside(k, .36, 3.72, 2.50, 3.4, np.random.default_rng(81), 'stucco#d9de98', 'whitetile#cfd0b8', 'none'); inside(k, 3.90, 7.18, 2.95, 2.9, np.random.default_rng(82), 'stucco#dcc48e', 'oldcement#c4b69e', 'none'); goods(k, .7, .5, 1.9, 1.9, -3.38, np.random.default_rng(83), rows=3); k.box(4.4, .16, -2.75, 5.9, .92, -2.1, 'mt#6a5038', lm=6); k.box(6.3, .16, -2.8, 7.0, 1.7, -2.4, 'pl#c9ccca', lm=6)
        k.quad((.46, 2.58, -.09), (3.56, 2.58, -.09), (3.56, 3.38, -.09), (.46, 3.38, -.09), 'gl#d4d98a', lm=8); [k.cyl((x, 2.58, -.03), (x, 3.38, -.03), .011, 'mt#3c3a28', n=4, caps=False) for x in np.linspace(.56, 3.46, 19)]; [k.box(.46, y, -.05, 3.56, y + .022, -.015, 'mt#3c3a28', lm=0) for y in (2.60, 2.79, 2.98, 3.17, 3.34)]; k.box(.40, 2.50, -.06, 3.62, 2.58, .03, fr, lm=6)
        for x, n in ((.37, 4), (3.00, 9)): [k.box(x + j * .052, .12, -.10, x + j * .052 + .032, 2.48, .0, fr, lm=6) for j in range(n)]
        k.box(3.50, .10, -.10, 3.72, 2.50, .02, 'mt#8a5a48', lm=8); k.box(3.74, .05, 0, 3.90, 2.95, .03, 'mt#3a3230', lm=6)
        k.quad((3.92, 2.06, .02), (7.16, 2.06, .02), (7.16, 2.95, .02), (3.92, 2.95, .02), 'roller#d8dad6', lm=12); k.box(3.92, 2.02, .0, 7.16, 2.07, .05, 'pl#c2c4c0', lm=0)
        h = [(.06, 2.44), (.40, 2.44), (.50, 2.56), (.50, 2.80), (.40, 2.94), (.06, 2.94)]; x0, x1 = 3.42, 7.28; [k.quad((x0, a[1], a[0]), (x1, a[1], a[0]), (x1, b[1], b[0]), (x0, b[1], b[0]), 'pl#cfcfc9', lm=10) for a, b in zip(h, h[1:])]; [skin(k, [(x, y, z) for z, y in h], None, (x + s * 9, 2.7, .2), 'pl#b8b8b2', 8) for x, s in ((x0, -1), (x1, 1))]
        with k.at(3.24, 2.72, .32, ry=-90): chainwheel(k)
        k.box(3.17, 2.69, .02, 3.21, 2.745, .34, 'mt#6a6a66', lm=0)
        for i, sp in enumerate((dict(k='balc', out=0, dc='mt#6a5a48'), dict(k='win', n=3, w=1.2, fr='pl#e8eae6'))): floor_(k, L, 3.70 + i * 3.6, 3.6, sp, np.random.default_rng(83 + i), 'stucco#ddd0b2', 'stucco#eae4d4')
        body(k, L, 10.90, 'greywash#d8d0b8', 9)
    P = [(X, ZS), (28.08, ZS), (28.08, 3.45), (28.2, 3.38), (X, 3.38)]; slab(k, P, 3.50, 3.70, 'stucco#dedace', 'stucco#d7d3ca', 'concrete#a8a49a', lm=12, skip=(0,)); [k.box(x, 3.494, 3.40, x + .010, 3.5, ZS, 'mt#a29c92', lm=0) for x in np.arange(32.9, 35.6, .20)]; [dome(k, x, 3.48, 3.80, .15) for x in (30.76, 34.04)]; railing(k, [(X - .03, ZS), (X - .03, 3.42), (28.2, 3.42), (28.12, 3.5), (28.12, ZS)], 3.70, 4.55, 'mt#2e2c2a', step=.13)
    slab(k, [(X, ZS), (28.0, ZS), (28.0, 3.3), (X, 3.3)], 7.12, 7.32, 'stucco#d8d2c4', 'stucco#cfcac0', 'concrete#a8a49a', lm=6, skip=(0,)); balus(k, (28.05, 3.36), (X, 3.36), 7.32, .8, 'mt#e6e0d2', step=.30, n_=6); slope(k, [(27.9, 10.3, 3.0), (X, 10.3, 3.0), (X, 10.9, 4.4), (27.9, 10.9, 4.4)], 'tin#7a8488', 5)
    g = np.random.default_rng(84); k.cyl((28.6, 5.6, 3.75), (35.2, 5.6, 3.75), .008, 'mt#4a4a48', n=4); [k.box(x, 5.6 - g.uniform(.5, .85), 3.74, x + g.uniform(.3, .5), 5.58, 3.76, 'cl#' + str(g.choice(['c9403a', 'e8e6e0', '3a4a6a', '2f3a4a', '8a9ab0', 'd8c8b0'])), lm=0) for x in (29.0, 29.7, 30.2, 31.6, 32.1, 33.4, 34.2)]
    [bead(k, [(x, 0, z), (x, 7.0, z)], .055, 'pl#b9bbb6', 9) for x, z in ((X - .22, 4.17), (X + .20, 4.18))]
    # the wall on to the gate's post, the meters on it
    y = 'ochrewall#ffe6a6'; k.panel((28.2, 0, 4.23), (-1, 0, 0), (0, 1, 0), 2.35, 2.95, y, lm=14); k.box(25.85, 2.95, 4.18, 28.2, 3.02, 4.45, 'mt#b8a478', lm=0); skin(k, [(28.2, 0, 4.23), (28.2, 0, 4.4), (28.2, 3.5, 4.4), (28.2, 3.5, 4.23)], None, (99, 1, 0), y, 6)
    for x, a, b, q in ((28.02, 1.98, 2.36, 'd6cba6'), (27.98, 2.38, 2.74, 'e2dccb'), (27.40, 1.98, 2.50, 'e6e4dc')): k.box(x - .36, a, 3.97, x, b, 4.23, 'pl#' + q, r=.012, lm=12); k.box(x - .30, a + .12, 3.962, x - .08, a + .26, 3.97, 'gl#4a5558', lm=0); k.box(x, a + .10, 4.02, x + .006, a + .24, 4.16, 'gl#4a5558', lm=0)
    [k.tube([(28.0 - i * .12, 2.74, 4.12), (28.0 - i * .1, 3.2, 4.0), (28.3 + i * .1, 3.45, 3.6)], .008, 'mt#17181a', n=4) for i in range(5)]
def house_s2(k):
    """pale, a grey folding gate on a kerb, a long slot of lattice; over it a balcony shut in with steel bars"""
    X, L = 40.50, 4.88; c = 'stucco#d3d6d4'
    with face(k, (X, ZS), (X - L, ZS)):
        wall(k, L, 3.45, c, [(.20, .16, 2.65, 2.54), (3.23, 2.20, 4.40, 2.43)], lm=14, depth=.16); xepgate(k, .20, .16, 2.65, 2.54, -.10, col='#a4a6a2'); [k.quad((3.23 + i * .234, 2.20, -.11), (3.23 + (i + 1) * .234, 2.20, -.11), (3.23 + (i + 1) * .234, 2.43, -.11), (3.23 + i * .234, 2.43, -.11), 'hoathong#c9cac4', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=14) for i in range(5)]
        k.box(0, 0, 0, L, .16, .34, 'concrete#aaa69c', lm=12, skip='yz'); bead(k, [(.05, 0, .07), (.05, 7, .07)], .05, 'pl#b9bbb6', 8); [k.box(4.55, y, .02, 4.75, y + .26, .026, 'pl#' + q, lm=0) for y, q in ((1.05, 'e2e4e4'), (1.45, 'dfe4ea'))]
        for i, sp in enumerate((dict(k='cage', out=1.05, x0=.30, x1=4.40, rm='mt#98a09c', wash=1, pots=1), dict(k='win', w=1.2))): floor_(k, L, 3.45 + i * 3.2, 3.2, sp, np.random.default_rng(87 + i), 'stucco#c8d2ce', 'stucco#dce0dc')
        body(k, L, 9.85, 'greywash#cfd0c8', 9)
def garment(k, x, y, z, col, kind, yaw=0.):
    """a jacket (j), a shirt (t) or trousers (p) on a hanger, its front to the lane"""
    J = [(-.21, 0), (.21, 0), (.22, .40), (.27, .06), (.37, .09), (.30, .58), (.09, .69), (-.09, .69), (-.30, .58), (-.37, .09), (-.27, .06), (-.22, .40)]; S = [(-.20, 0), (.20, 0), (.20, .42), (.27, .34), (.36, .43), (.22, .64), (.08, .68), (-.08, .68), (-.22, .64), (-.36, .43), (-.27, .34), (-.20, .42)]; T = [(-.19, 0), (-.04, 0), (.0, .62), (.04, 0), (.19, 0), (.20, .90), (-.20, .90)]
    R, h = dict(j=(J, .69), t=(S, .68), p=(T, .90))[kind]
    with k.at(x, y - .10 - h, z, ry=yaw): plank(k, R, .05 if kind != 'j' else .08, 'cloth2#' + col); k.tube([(-.17, h - .06, 0), (0, h + .02, 0), (0, h + .09, 0)], .006, 'me#a0a2a4', n=4); kind == 'j' and k.box(-.006, .02, .041, .006, h - .06, .046, 'mt#d8d8d8', lm=0)
def house_s3(k):
    """low and old, open to the lane: jackets on a rail, a tiled lip with flower pots, green tin over it; a blue sheet with an orange hem stretched from it to the next house"""
    X, L = 44.0, 3.50; z = 4.30; c = 'ochrewall#e0c8a8'
    with face(k, (X, z), (X - L, z)):
        wall(k, L, 2.95, c, [(.30, 0, 3.25, 2.40)], lm=12, depth=.10)
        with k.at(0, 0, -.1): inside(k, .30, 3.25, 2.40, 1.35, np.random.default_rng(91), 'greywash#ede4d2', 'oldcement#b8b0a4', 'none')
        g = np.random.default_rng(92); k.cyl((.4, 2.18, .28), (2.6, 2.18, .28), .014, 'me#a0a2a4', n=5); [garment(k, .62 + j * .235, 2.15, .28 + .05 * (j % 2), q, w_, g.uniform(-16, 16)) for j, (q, w_) in enumerate((('50525e', 't'), ('5e6076', 'j'), ('8a8c98', 'p'), ('4a5874', 'j'), ('8a5a58', 't'), ('74748a', 'p'), ('5c7690', 'j'), ('46464f', 't'), ('9a9aa4', 'p')))]
        with k.at(2.70, .02, -.04): leaf(k, .50, 2.05, 'mt#5a3a2c', panels=2, glass=0, lm=8); k.quad((.10, 1.20, .024), (.42, 1.20, .024), (.42, 1.85, .024), (.10, 1.85, .024), 'pl#dfe6e0', lm=0); [k.box(.10 + i * .08, 1.20, .025, .11 + i * .08, 1.85, .03, 'mt#8a8a84', lm=0) for i in range(5)]
        k.box(-.05, 2.90, 0, L + .05, 3.02, .85, 'concrete#a89c8c', lm=8, skip='z'); slope(k, [(-.05, 2.86, 1.02), (L + .05, 2.86, 1.02), (L + .05, 3.14, .60), (-.05, 3.14, .60)], 'scales#d88a72', 10); flowers(k, .3, L - .2, 3.03, .45, g)
        with k.at(.45, 0, .62): table(k, .9, .5, .72, 'mt#6a3a2c', 'mt#5a3a2c')
        with k.at(1.9, 0, .55): k.box(-.3, 0, -.25, .3, .8, .25, 'mt#2a3f34', lm=8)
        k.box(0, 2.95, -.62, L, 5.9, -.5, 'tin#5b9c92', lm=6); k.box(0, 2.95, -7, L, 5.9, -.62, 'greywash#cfc6b4', lm=4, skip='y'); [skin(k, [(x, 0, 0), (x, 0, -7), (x, 2.95, -7), (x, 2.95, 0)], None, (x + s * 9, 1, -3), 'ochrewall#e0ccb0', 5) for x, s in ((0, -1), (L, 1))]; slope(k, [(-.1, 5.7, .1), (L + .1, 5.7, .1), (L + .1, 6.6, -7), (-.1, 6.6, -7)], 'tin#5a948a', 5)
    f = lambda u, v: np.array([44.3 - 5.9 * u, 2.84 - .20 * u - .30 * v * (1 - .3 * u) - .16 * np.sin(np.pi * u) * v, 3.34 + .30 * u - (1.45 - .75 * u) * v]); k.sheet(f, 12, 4, 'cloth2#6f80c8', lm=8); k.tube([tuple(f(u, 1.0) + [0, .012, 0]) for u in np.linspace(0, 1, 9)], .022, 'cl#d8683a', n=5); k.box(43.45, 3.95, 4.05, 43.50, 4.52, 4.62, 'cloth2#4aa6d8', lm=10)
def house_s4(k, SG):
    """the pink house at the bend: granite posts, a glazed shop under a rounded lip"""
    X, L, z = 47.6, 3.60, 4.20; p, t, gr = 'stucco#e2a596', 'stucco#c97f68', 'concrete#b98070'
    with face(k, (X, z), (X - L, z)):
        wall(k, L, 3.5, 'stucco#cfcfc6', [(.50, 0, L - .50, 2.55)], lm=12, depth=.05); from lane import ground_glass; ground_glass(k, .50, L - .50, 2.55); [k.box(a, 0, 0, a + .46, 2.9, .10, gr, lm=12, skip='z') for a in (.02, L - .48)]
        a = np.linspace(0, np.pi / 2, 7); k.net(np.array([[(x, 2.84 + .68 * np.sin(q), .04 + .30 * (1 - np.cos(q))) for x in np.linspace(0, L, 7)] for q in a]), 'stucco#cfcdc4', lm=8); [skin(k, [(x, 2.84, 0), *[(x, 2.84 + .68 * np.sin(q), .04 + .30 * (1 - np.cos(q))) for q in a], (x, 3.52, 0)], None, (x + s * 9, 3, 0), t, 6) for x, s in ((0, -1), (L, 1))]
        for y, d in ((3.52, .40), (3.60, .44), (3.68, .40)): k.box(-.05, y, 0, L + .05, y + .075, d, t, lm=6, skip='z')
        for i in range(3):
            y = 4.26 + i * 3.2; k.box(-.05, y, -.0, L + .05, y + 1.0, .60, p, lm=8, skip='z', mats={'Y': 'concrete'}); [k.box(-.05, y + .2 + j * .22, .60, L + .05, y + .22 + j * .22, .615, t, lm=0) for j in range(3)]; floor_(k, L, y, 3.2, dict(k='balc', out=0, dc='mt#7a4a34'), np.random.default_rng(95 + i), p, 'stucco#efd4c8')
        k.panel((0, 3.5, 0), (1, 0, 0), (0, 1, 0), L, .77, p, lm=8)
        body(k, L, 13.86, p, 9, par=.65)
        with k.at(.05, 1.95, .11): SG.put(k, 'ngach', 0, 0, 0, w=.4, lm=0, thick=.006)
def food(k):
    """the skewers on an orange table before the half-drawn roller, the bottle of sauce, the oil drum with its pot"""
    with k.at(31.70, 0, 3.86, ry=-8): table(k, .82, .46, .69, 'pl#c06a3c', 'mt#5a3a30'); k.box(-.18, .69, -.17, .30, .712, .13, 'steelm', lm=0); g = np.random.default_rng(3); [ell(k, (g.uniform(-.14, .26), .735, g.uniform(-.13, .10)), (.055, .018, .013), 'mt#6a3220', 6, 4) for _ in range(26)]; k.cyl((-.30, .69, -.10), (-.30, .87, -.10), .035, 'gl#d2501e', n=9); k.cyl((-.30, .87, -.10), (-.30, .93, -.10), .014, 'gl#c8321e', n=7); k.box(.14, .69, .02, .36, .78, .18, 'pl#eef0f0', lm=0)
    with k.at(32.52, 0, 3.97): k.lathe([(1e-3, 0), (.28, 0), (.28, .03), (.28, .10), (.285, .20), (.28, .22), (.28, .32), (.285, .42), (.28, .44), (.28, .54), (.285, .60), (.26, .615), (1e-3, .60)], 'mt#2c4438', 20); k.lathe([(1e-3, .615), (.20, .615), (.204, .64), (.208, .68), (.215, .72), (.20, .72), (.19, .68), (.18, .64), (1e-3, .64)], 'steelm', 18)
    with k.at(31.15, 0, 4.02): k.lathe([(1e-3, 0), (.20, 0), (.24, .30), (.22, .30), (.17, .10), (1e-3, .10)], 'mt#8a5a30', 16); ell(k, (0, .22, 0), (.17, .04, .17), 'mt#3a1c14', 12, 5)
    with k.at(33.25, .12, 4.52): stool(k, '#2a62b8', .30)
def south_side(k, SG): house_s1(k, SG); house_s2(k); house_s3(k); house_s4(k, SG); food(k)
def house_far(k, SG):
    """where the lane ends at the bend: a shop under a long striped cloth, a balcony let into the front behind stout white balusters, over it a beige wall with a long louvred slot, on that a second balcony
    under a striped sheet; creeper hangs down over all of it. Its heights were taken from the picture that looks this way: 3.7 the first slab, 7.3 the second"""
    X, A, B = 52.36, -4.41, 3.39; W = B - A; c, tr = 'stucco#dcc8b4', 'stucco#efe9dc'; g = np.random.default_rng(131); q = 1.25
    with face(k, (X, A), (X, B)):
        ground(k, W, 3.70, 'goods', np.random.default_rng(11 * 7919 + 13), 'stucco#e0c89a', 'stucco#ece6d8', x0=.6, x1=6.25, in_='stucco#c6ecd0'); awning(k, .1, 5.95, 2.95, 2.2, .90, 'awn#e6e0da', z=.03, hem=.27)
        for y, t_ in ((3.70, .21), (7.26, .16)): k.box(-.02, y, 0, W, y + t_, q, tr, lm=10, skip='z'); k.box(-.05, y + t_ - .05, 0, W + .03, y + t_, q + .05, 'stucco#d8cfbe', lm=0, skip='z')
        # the first floor, let in: a door, a barred window; its balusters
        k.panel((0, 3.91, 0), (1, 0, 0), (0, 1, 0), W, 3.35, 'stucco#cbb8a2', [(2.5, 0, 3.6, 2.2), (4.6, .75, 6.2, 2.1)], lm=10); k.quad((2.5, 3.91, -.10), (3.6, 3.91, -.10), (3.6, 6.11, -.10), (2.5, 6.11, -.10), 'mt#2a201a', lm=0); window(k, 4.6, 4.66, 6.2, 6.01, z=-.08, n=3, mat='mt#5a4030', grille='mt#6a5a50'); balus(k, (.06, q - .08), (W - .06, q - .08), 3.91, .60, tr, step=.165, n_=6); [balus(k, (x, 0), (x, q - .1), 3.91, .60, tr, step=.2, n_=6) for x in (.10, W - .10)]
        k.box(6.36, 3.91, q - .34, 6.86, 7.26, q - .02, 'stucco#efece4', lm=10, skip='yY'); k.box(6.30, 0, q - .36, 6.82, 3.70, q - .02, 'stucco#dcd9d2', lm=10, skip='yY'); k.box(-.02, 3.91, q - .30, .30, 7.26, q - .02, 'stucco#efece4', lm=10, skip='yY')
        # the wall over it with its slot, the strip of tin below that
        k.panel((0, 5.80, q - .02), (1, 0, 0), (0, 1, 0), W, 1.46, c, [(3.42, .22, 5.80, .70)], lm=10); k.quad((3.42, 6.02, q - .10), (5.80, 6.02, q - .10), (5.80, 6.50, q - .10), (3.42, 6.50, q - .10), 'mt#3a2a22', lm=0); [k.box(3.42 + i * .20, 6.02, q - .09, 3.45 + i * .20, 6.50, q - .05, 'mt#6e4c3a', lm=0) for i in range(12)]; [k.box(3.42, y, q - .08, 5.80, y + .02, q - .04, 'mt#6e4c3a', lm=0) for y in (6.10, 6.20, 6.30, 6.40)]
        [skin(k, [(x, 5.80, 0), (x, 5.80, q), (x, 7.26, q), (x, 7.26, 0)], None, (x + s * 9, 6, .5), c, 8) for x, s in ((0, -1), (W, 1))]; slope(k, [(2.65, 5.70, q + .42), (6.15, 5.70, q + .42), (6.15, 5.92, q), (2.65, 5.92, q)], 'tin#a9c4b8', 8)
        # the second floor: balusters, a wall in shade, a blue and white sheet on poles
        k.panel((0, 7.42, 0), (1, 0, 0), (0, 1, 0), W, 2.6, 'stucco#cfbfa8', [(2.6, 0, 3.7, 2.1), (4.8, .8, 6.1, 2.0)], lm=8); k.quad((2.6, 7.42, -.10), (3.7, 7.42, -.10), (3.7, 9.52, -.10), (2.6, 9.52, -.10), 'mt#3a2a20', lm=0); window(k, 4.8, 8.22, 6.1, 9.42, z=-.08, n=2, mat='mt#6a4a34', grille='mt#6a5a50'); balus(k, (.06, q - .08), (W - .06, q - .08), 7.42, .58, tr, step=.165, n_=6); [balus(k, (x, 0), (x, q - .1), 7.42, .58, tr, step=.2, n_=6) for x in (.10, W - .10)]
        k.sheet(lambda u, v: np.array([2.6 + 3.9 * u, 9.75 - .85 * v - .14 * np.sin(np.pi * u) * v, .10 + 1.45 * v]), 10, 5, 'awn#8fb0e6', lm=10); k.box(-.1, 10.02, -8, W + .1, 10.16, q + .1, 'concrete#a59a8c', lm=5, skip='y'); [k.box(x, 7.42, q - .2, x + .05, 9.2, q - .15, 'mt#7a6a5c', lm=0) for x in (2.62, 6.44)]
        for y0, y1, n in ((6.35, 8.02, 150), (4.75, 5.86, 90), (8.02, 9.0, 40)): hang(k, (2.9, q + .10), (6.3, q + .10), y0, y1, n, (0, 1), 'vine', .34, int(y0 * 10), '#c9cfa4')
        body(k, W, 10.02, 'greywash#d8c9ae', 8)
    # the post before it with its boxes and coils of wire, another grown over with creeper
    with k.at(50.75, 0, 2.42): k.box(-.13, 0, -.13, .13, 8.6, .13, 'concrete#a29888', lm=12); from lane import meters_; meters_(k); [k.tube([(-.16 + .05 * np.cos(a), 5.0 + i * .35 + .24 * np.sin(a), .16 + .20 * np.cos(a * 1.0)) for a in np.linspace(0, 6.3, 13)], .010, 'mt#1b1c1e', n=4) for i in range(4)]; k.box(-.40, 3.05, -.34, -.06, 3.45, -.10, 'pl#c9ccc6', r=.01, lm=8)
    k.cyl((49.55, 0, 3.42), (49.55, 7.0, 3.42), .06, 'mt#6a5e50', n=7); hang(k, (49.35, 3.32), (49.75, 3.32), 2.6, 7.1, 90, (0, -1), 'vine', .34, 77)
def flags(k):
    """two red flags let down from slanting staffs, by where two pictures put their corners: one on the first shop's balcony, one higher up over the next house"""
    for dx, dy, dz in ((0, 0, 0), (5.87, 2.33, .13)):
        with k.at(dx, dy, dz):
            s, e = np.array([34.29, 3.86, 3.47]), np.array([34.11, 4.52, 2.60]); k.cyl(tuple(s), tuple(e), .011, 'mt#8a6a4a', n=5); a, b = np.array([34.20, 4.18, 3.05]), np.array([34.13, 4.43, 2.72]); S = np.array([a, (34.17, 3.98, 2.99), (34.15, 3.80, 2.94), (34.14, 3.62, 2.92), (34.13, 3.47, 2.88)]); N = np.array([b, (34.13, 4.20, 2.72), (34.13, 3.95, 2.73), (34.13, 3.70, 2.76), (34.13, 3.50, 2.85)]); nv, nu = 9, 9
            at = lambda P, v: np.array([np.interp(v * 4, range(5), P[:, i]) for i in range(3)]); G = np.array([[at(S, v) * (1 - u) + at(N, v) * u + [.045 * np.sin(u * 11 + v * 2.) * min(1, v * 2.5), 0, 0] for v in np.linspace(0, 1, nv)] for u in np.linspace(0, 1, nu)]); k.net(G, 'flag', lm=12, uv=np.array([[(v, u) for v in np.linspace(0, 1, nv)] for u in np.linspace(0, 1, nu)]))
