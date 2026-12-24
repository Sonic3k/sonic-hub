"""what a wide street of Hà Nội has: palms, clipped shrubs, globes on iron posts, tall lamps, bus shelters, garden walls, great buildings by their outline"""
from doican import *
M['fan'] = dict(color='#7f9a4e', two=True, thin=.35, rough=.55); M['palmt'] = dict(color='#958d7c', rough=.9); M['shaft'] = dict(color='#7f9a52', rough=.5)
LGF = Frame(-330.7, -150, 11.14)
def E(k, u, v0): return k.at(u, 0, v0, ry=-90)                                # the east side's fronts: x to the south
def Wd(k, u, v1): return k.at(-u, 0, v1, ry=90)                               # the west side's: x to the north
M['rfrond'] = dict(M['frond'], map='rfrond'); M['fanleaf'] = dict(M['frond'], map='fanleaf', sway=[.03, .03, .03, .9])
def plume(k, top, a, up, L, g, m=7):
    """a royal palm's frond: it arches out and down, its two halves hang from the rib"""
    d = np.array([np.cos(a), 0, np.sin(a)]); side = np.array([-np.sin(a), 0, np.cos(a)]); Y = np.array([0, 1., 0]); p = np.array(top, float); bend = 1.25 + .45 * max(up, 0) + g.uniform(-.12, .12); R, E = [p], [up]
    for j in range(1, m + 1): e = up - bend * ((j - .5) / m) ** 1.25; p = p + (d * np.cos(e) + Y * np.sin(e)) * L / m; R.append(p); E.append(up - bend * (j / m) ** 1.25)
    for s in (-1, 1):
        P, N, U, T = [], [], [], []
        for j in range(m + 1): t = j / m; n = -d * np.sin(E[j]) + Y * np.cos(E[j]); f = .38 + .62 * t; w = L * .158; P += [R[j], R[j] + (side * s * np.cos(f) - n * np.sin(f)) * w]; q = nrm(n * np.cos(f) + side * s * np.sin(f)); N += [nrm(n), q]; U += [(t, .5), (t, .5 + .5 * s)]
        for j in range(m): q = 2 * j; T += [[q, q + 1, q + 3], [q, q + 3, q + 2]]
        k.add(np.array(P), np.array(N), np.array(U), T, 'rfrond')
def royal(k, x, z, h, seed=1, y=.16, n=16, L=3.05):
    """a royal palm: a pale ringed trunk swelling a little above its foot, h high, a green neck of 1.6 m, a crown of long fronds, the oldest hanging"""
    g = np.random.default_rng(seed); w = .82 + .04 * g.uniform(-1, 1)
    with k.at(x, y, z): k.lathe([(.33 * w, 0), (.285 * w, .35), (.255 * w, h * .25), (.268 * w, h * .5), (.24 * w, h * .8), (.185 * w, h)], 'palmt', 14); k.lathe([(.185 * w, h), (.20 * w, h + .3), (.15 * w, h + 1.1), (.09 * w, h + 1.65)], 'shaft', 12); [k.lathe([(np.interp(q, [0, .25, .5, .8, 1], [.262, .256, .269, .241, .187]) * w + .001, h * q - .008), (np.interp(q, [0, .25, .5, .8, 1], [.262, .256, .269, .241, .187]) * w + .004, h * q), (np.interp(q, [0, .25, .5, .8, 1], [.262, .256, .269, .241, .187]) * w + .001, h * q + .008)], 'mt#7c7566', 14) for q in np.arange(.12, .95, .22 / h)]
    top = np.array([x, y + h + 1.5, z])
    for i in range(n): a = i * 2.39996 + g.uniform(-.15, .15); plume(k, top, a, 1.28 - 1.62 * (i / (n - 1)) ** .9 + g.uniform(-.08, .08), L * g.uniform(.88, 1.06) * (1 if i > 2 else .8), g)
def cofan(k, x, z, h, seed=1, y=.16, n=30):
    """a fan palm: a rough stem, round pleated leaves on long stalks, the lower ones hanging"""
    g = np.random.default_rng(seed); k.lathe if 0 else None
    with k.at(x, y, z): k.lathe([(.20, 0), (.16, .4), (.15, h * .6), (.19, h * .85), (.15, h)], 'mt#7d705c', 10)
    c0 = np.array([x, y + h, z]); Y = np.array([0, 1., 0])
    for i in range(n):
        a = i * 2.39996 + g.uniform(-.2, .2); up = 1.15 - 1.85 * (i / (n - 1)) ** .85 + g.uniform(-.1, .1); d = np.array([np.cos(a) * np.cos(up), np.sin(up), np.sin(a) * np.cos(up)]); s = np.array([-np.sin(a), 0, np.cos(a)]); st = g.uniform(.85, 1.15); c = c0 + d * st - Y * .10 * st; k.cyl(tuple(c0), tuple(c), .014, 'mt#6f7f45', n=3, caps=False)
        e = up - .55; x_ = np.array([np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]); n_ = nrm(np.cross(s, x_)); n_ = n_ if n_[1] > 0 else -n_; r = g.uniform(.72, .92); A = np.linspace(-2.62, 2.62, 10); P, N, U = [c], [n_], [(.5, .5)]
        for q, lift in ((.55, .07), (1., -.20)):
            for t in A: v = np.cos(t) * x_ + np.sin(t) * s; P.append(c + v * r * q + n_ * r * lift - Y * (r * .13 if q == 1. else 0)); N.append(nrm(n_ + v * (.35 if q == 1. else 0))); U.append((.5 + .5 * q * np.cos(t), .5 + .5 * q * np.sin(t)))
        m = len(A); T = [[0, 1 + j, 2 + j] for j in range(m - 1)] + [t for j in range(m - 1) for t in ([1 + j, 1 + m + j, 2 + m + j], [1 + j, 2 + m + j, 2 + j])]; k.add(np.array(P), np.array(N), np.array(U), T, 'fanleaf')
def clump(k, x, z, r, h, y=.16, seed=1, tint='#a8b878'): bush(k, x - r, z - r, x + r, z + r, y, h, int(150 * r), 'fine', .62, seed, tint)
def hedge(k, a, b, w, h, y=.16, mat='hedge'):
    """a clipped hedge from a to b"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); ry = -np.degrees(np.arctan2(b[1] - a[1], b[0] - a[0]))
    with k.at(a[0], y, a[1], ry=ry): k.box(0, 0, -w / 2, L, h, w / 2, mat, r=min(.05, h * .3), lm=5)
def globes(k, x, z, y=.16):
    """an iron post with five white globes"""
    with k.at(x, y, z):
        k.lathe([(.26, 0), (.26, .12), (.17, .2), (.15, .7), (.09, .8), (.065, 1.0), (.055, 3.3), (.10, 3.36), (.05, 3.45), (.045, 3.8)], 'mt#22302a', 12); ell(k, (0, 4.02, 0), (.21, .21, .21), 'streetl', 12, 8)
        for a in (0, 1.571, 3.1416, 4.712): c, s = np.cos(a), np.sin(a); k.tube([(0, 3.3, 0), (c * .35, 3.18, s * .35), (c * .62, 3.36, s * .62)], .022, 'mt#22302a', n=5); ell(k, (c * .62, 3.55, s * .62), (.18, .18, .18), 'streetl', 11, 7)
        k.lamp('street', 0, (0, 3.75, 0), r=.17)
def tall(k, x, z, dx, dz, h=9.6, r=2.2, two=False, y=.13):
    """a tall street lamp of grey steel, its arm toward (dx, dz)"""
    n = math.hypot(dx, dz); dx, dz = dx / n, dz / n; k.cyl((x, y, z), (x, y + h, z), .085, 'me#a4a7aa', n=10); k.box(x - .16, y, z - .16, x + .16, y + .5, z + .16, 'me#8c8f92', lm=0)
    for s in ((1, -1) if two else (1,)):
        ex, ez = x + dx * r * s, z + dz * r * s; k.tube([(x, y + h - .3, z), (x + dx * r * .35 * s, y + h + .35, z + dz * r * .35 * s), (ex, y + h + .55, ez)], .04, 'me#a4a7aa', n=6)
        with k.at(ex, y + h + .52, ez, ry=-np.degrees(np.arctan2(dz * s, dx * s))): k.box(-.1, -.06, -.16, .75, .07, .16, 'pl#c4c8ca', r=.03, lm=0); k.box(.0, -.075, -.12, .65, -.058, .12, 'streetl', lm=0); k.lamp('street', 0, (.32, -.22, 0), r=.19)
def shelter(k, SG, W=9., s='busq', t='busstop'):
    """a bus shelter: x along the kerb, open toward +z"""
    for x in (.1, W / 2, W - .1): k.box(x - .05, 0, -.7, x + .05, 2.6, -.6, 'me#9a9ea2', lm=0); k.tube([(x, 2.6, -.65), (x, 2.85, .1), (x, 2.7, .9)], .035, 'me#9a9ea2', n=5)
    k.net(np.array([[(x, 2.62 + .28 * np.sin(np.pi * (.15 + .7 * v)), -.85 + 1.85 * v) for x in np.linspace(-.1, W + .1, 5)] for v in np.linspace(0, 1, 6)])[::-1], 'pl#cfd6da', lm=6); k.net(np.array([[(x, 2.60 + .28 * np.sin(np.pi * (.15 + .7 * v)), -.85 + 1.85 * v) for x in np.linspace(-.1, W + .1, 5)] for v in np.linspace(0, 1, 6)]), 'pl#b9c0c4', lm=5)
    for i, q in enumerate((s, t)): a = .4 + i * (W / 2); k.box(a - .06, .55, -.72, a + W / 2 - .74, 2.25, -.56, 'me#8a8e92', lm=0); SG.put(k, q, a, .66, -.545, w=W / 2 - .86, h=1.48, lm=12, thick=0)
    k.box(.5, .42, -.45, W - .5, .47, -.1, 'me#a8acb0', lm=6); [k.box(x, 0, -.32, x + .06, .42, -.24, 'me#7a7e82', lm=0) for x in (.8, W / 2, W - .9)]
def gardenwall(k, P, base=.9, h=2.1, m='stucco#e2c894', cap='stucco#eadcb8', iron='mt#2a3a34', step=3.2, w=.24, pil=.42):
    """a low wall with piers and an iron fence on it, along the points (x, z)"""
    for a, b in zip(P[:-1], P[1:]):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); ry = -np.degrees(np.arctan2(b[1] - a[1], b[0] - a[0]))
        with k.at(a[0], 0, a[1], ry=ry):
            k.box(0, 0, -w / 2, L, base, w / 2, m, lm=7, skip=''); k.box(-.02, base, -w / 2 - .04, L + .02, base + .07, w / 2 + .04, cap, lm=0)
            if h > base + .2:
                n = max(1, int(round(L / step))); [(k.box(i * L / n - pil / 2, 0, -pil / 2, i * L / n + pil / 2, h + .1, pil / 2, m, lm=5, skip='y'), k.box(i * L / n - pil / 2 - .05, h + .1, -pil / 2 - .05, i * L / n + pil / 2 + .05, h + .22, pil / 2 + .05, cap, lm=0)) for i in range(n + 1)]; bars(k, (0, 0), (L, 0), base + .1, h, .16, iron, .010)
def tower(k, P, H, mat, y0=0., roof='concrete#b0a898', par=1.2, only=None, lm=1.6, other=None, tile=None, pc=None):
    """a great building by its outline (x, z): each wall wears its picture from the ground's corner up"""
    P = np.array(P, float); a = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))); P = P if a > 0 else P[::-1]; n = len(P)                       # (with z to the south this order runs clockwise seen from above)
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]; L = np.linalg.norm(q - p)
        if L < .05: continue
        d = (q - p) / L; o = np.array([d[1], -d[0]]); m = mat if only is None or i in only else other or mat; T = M[m.split('#')[0]].get('tile') or [4, 4]; r = max(1, round(L / (T[0] / {'acad': 6, 'teal': 10, 'darkgl': 10, 'fins': 8, 'junior': 8, 'redwhite': 8, 'ktt': 8, 'whiteb': 6, 'brownst': 5, 'conc3': 6}.get(m.split('#')[0], 1)))); c = T[0] / {'acad': 6, 'teal': 10, 'darkgl': 10, 'fins': 8, 'junior': 8, 'redwhite': 8, 'ktt': 8, 'whiteb': 6, 'brownst': 5, 'conc3': 6}.get(m.split('#')[0], 1) * r; o2 = i * 3 * T[0] / 7
        # seen from outside, x runs from q to p
        skin(k, [(q[0], y0, q[1]), (p[0], y0, p[1]), (p[0], y0 + H, p[1]), (q[0], y0 + H, q[1])], [(o2, 0), (o2 + c, 0), (o2 + c, H), (o2, H)], (p[0] + o[0] * 99, y0, p[1] + o[1] * 99), m, lm); skin(k, [(q[0], y0 + H, q[1]), (p[0], y0 + H, p[1]), (p[0], y0 + H + par, p[1]), (q[0], y0 + H + par, q[1])], None, (p[0] + o[0] * 99, y0, p[1] + o[1] * 99), pc or 'stucco#d8ceb0', 1.5)
    flat(k, P, y0 + H, roof, 1)
def street_tree(k, x, z, h=7.5, r=2.6, s=1, n=330, th=.15, tint='#b4c294', white=True, lean=(0, 0), pit=True):
    if pit: k.box(x - .75, .11, z - .75, x + .75, .15, z + .75, 'mt#5a4c3e', lm=0); [k.box(*b, 'concrete#a8a296', lm=0) for b in ((x - .85, .11, z - .85, x + .85, .19, z - .75), (x - .85, .11, z + .75, x + .85, .19, z + .85), (x - .85, .11, z - .75, x - .75, .19, z + .75), (x + .75, .11, z - .75, x + .85, .19, z + .75))]
    xacu(k, x, z, h, r, s, n, th, white, lean, tint=tint, size=1.15, bare=.42)
def sq_walk(era): return dict(mat='smallsq#d8d4cc' if era != '98' else 'pave#b4aca0')
def grass(k, P, y=.17, lm=5): flat(k, P, y, 'grass', lm)
