"""What the houses and temples round the lake are put together from: walls with arched openings, tiled roofs with lifted corners, balustrades, pillars, letters. Everything in kit.py's metres; a wall
stands in the plane z = 0 with its face towards +z, x from 0 to W"""
import sys, os, math, numpy as np; sys.path.insert(0, os.environ.get('VBMAKE', '/home/claude/vb/make')); import mapbox_earcut as E; from kit import *; import mats; M = mats.M; G = -13.4
def hole(cx, y0, w, h, kind='flat', n=9):
    """an opening's outline, anticlockwise: flat, round (a half circle on top), low (a flat arch), point (two arcs that meet), full (a circle, h its size)"""
    l, r = cx - w / 2, cx + w / 2
    if kind == 'full': return [(cx + w / 2 * math.cos(a), y0 + h / 2 + h / 2 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False)]
    if kind == 'flat': return [(l, y0), (r, y0), (r, y0 + h), (l, y0 + h)]
    if kind == 'round': k = w / 2; t = [(cx + k * math.cos(a), y0 + h - k + k * math.sin(a)) for a in np.linspace(0, math.pi, n)]
    elif kind == 'low': k = w * .22; R = (w * w / 4 + k * k) / (2 * k); a0 = math.asin(w / 2 / R); t = [(cx + R * math.sin(a), y0 + h - R + R * math.cos(a)) for a in np.linspace(a0, -a0, n)]
    else: k = w * .72; t = [(r - w * (1 - math.cos(a)), y0 + h - k + k * math.sin(a) / math.sin(math.pi / 3)) for a in np.linspace(0, math.pi / 3, n // 2 + 1)]; t = t + [(2 * cx - x, y) for x, y in t[-2::-1]]
    return [(l, y0), (r, y0)] + t
def face(g, outline, holes, mat, z=0., back=False, uv0=(0, 0), k=1.):
    """a flat piece with openings"""
    R = [np.asarray(outline, float)] + [np.asarray(h, float)[::-1] for h in holes]; X = np.concatenate(R); T = E.triangulate_float64(X, np.cumsum([len(r) for r in R])).reshape(-1, 3).astype(int); a = X[T]; u, w = a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]; f = u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0] < 0; T[f] = T[f][:, ::-1]
    g.add(np.stack([X[:, 0], X[:, 1], np.full(len(X), z)], 1), np.tile([0, 0, -1. if back else 1.], (len(X), 1)), X * k + uv0, T[:, ::-1] if back else T, mat)
def reveal(g, h, z0, z1, mat, foot=False):
    """the thickness of the wall inside an opening, from z0 (front) back to z1; without its sill unless foot"""
    h = np.asarray(h, float); n = len(h)
    for i in range(n):
        a, b = h[i], h[(i + 1) % n]; d = b - a; l = np.hypot(*d)
        if l < 1e-6 or (not foot and i == 0 and abs(d[1]) < 1e-9): continue
        no = np.array([-d[1], d[0], 0]) / l; g.add([[a[0], a[1], z0], [b[0], b[1], z0], [b[0], b[1], z1], [a[0], a[1], z1]], [no] * 4, [[0, 0], [l, 0], [l, z0 - z1], [0, z0 - z1]], [[0, 2, 1], [0, 3, 2]], mat)
def wall(g, W, H, holes=(), t=.3, mat='m_old', inner=None, y0=0., back=True, fill=None, deep=None, outline=None, foot=False):
    """a wall W by H with openings, its thickness seen in them; fill: a material set back in each opening (a string, or a list one a hole); deep: how far back it lies"""
    o = outline or [(0, y0), (W, y0), (W, H), (0, H)]; face(g, o, holes, mat); [reveal(g, h, 0, -t, inner or mat, foot) for h in holes]
    if back: face(g, o, holes, inner or mat, -t, True)
    if fill:
        for i, h in enumerate(holes):
            m = fill if isinstance(fill, str) else fill[i]
            if m: fit(g, h, m, -(t * .7 if deep is None else deep))
def fit(g, h, m, z):
    """a picture (0…1 over the opening's own box) or a plain material set into an opening"""
    X = np.asarray(h, float); lo, hi = X.min(0), X.max(0); T = E.triangulate_float64(X, np.array([len(X)])).reshape(-1, 3).astype(int); a = X[T]; u, w = a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]; f = u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0] < 0; T[f] = T[f][:, ::-1]; U = (X - lo) / (hi - lo)
    g.add(np.stack([X[:, 0], X[:, 1], np.full(len(X), z)], 1), np.tile([0, 0, 1.], (len(X), 1)), U if M[m.split('#')[0]].get('clamp') else X, T, m)
def four(g, W, D, fn):
    """fn(g, width, i) at each of the four sides of a block W (x) by D (z) about the middle: 0 front (+z), 1 right (+x), 2 back, 3 left; x from 0"""
    for i, (x, z, ry, w) in enumerate(((-W / 2, D / 2, 0, W), (W / 2, D / 2, 90, D), (W / 2, -D / 2, 180, W), (-W / 2, -D / 2, 270, D))):
        with g.at(x, 0, z, ry=ry): fn(g, w, i)
def band(g, W, D, y0, y1, out, mat, r=0.): g.box(-W / 2 - out, y0, -D / 2 - out, W / 2 + out, y1, D / 2 + out, mat, r=r)
def hip(g, W, D, y0, y1, rw=0., up=.45, mat='m_ngoi', sof='m_eave', nu=10, nv=5, rib='m_lime', curl=.5, bend=1.25, rr=.07, gab=0.):
    """a tiled roof over W by D (its eaves), its ridge rw long: slopes that hang through, corners lifted; gab: how high a gable stands on its short sides (hip and gable)"""
    a, b = W / 2, D / 2; r = rw / 2; H = y1 - y0
    def corner(t): return np.abs(2 * t - 1) ** 5
    def slope(A, B, Ra, Rb):
        A, B, Ra, Rb = (np.array(q, float) for q in (A, B, Ra, Rb))
        def fn(u, v): e = A[:, None, None] * (1 - u) + B[:, None, None] * u; q = Ra[:, None, None] * (1 - u) + Rb[:, None, None] * u; p = e * (1 - v) + q * v; p = np.array(p); p[1] = y0 + H * v ** bend + up * corner(u) * (1 - v) ** 2.2; k = 1 + .035 * corner(u) * (1 - v) ** 3; p[0] *= k; p[2] *= k; return p
        return fn
    C = [(-a, 0, b), (a, 0, b), (a, 0, -b), (-a, 0, -b)]; Rg = [(-r, 0, 0), (r, 0, 0), (r, 0, 0), (-r, 0, 0)]
    for i in range(4):
        fn = slope(C[i], C[(i + 1) % 4], Rg[i], Rg[(i + 1) % 4]); g.sheet(fn, nu, nv, mat); low = lambda u, v, f=fn: f(1 - u, v * .72) - np.array([0, .11, 0])[:, None, None]; g.sheet(low, nu, 2, sof)
        u = np.linspace(0, 1, nu + 1); e = np.moveaxis(fn(u[None], np.zeros((1, nu + 1))), 0, -1)[0]; g.net(np.stack([e - [0, .11, 0], e]), sof)
        if rib:
            v = np.linspace(0, 1, nv * 2 + 1)[:, None]; p = np.moveaxis(fn(np.zeros_like(v), v), 0, -1)[:, 0]; d = p[0] - p[1]; d /= np.linalg.norm(d) + 1e-9; q = np.concatenate([[p[0] + d * curl * .75 + [0, curl * .62, 0], p[0] + d * curl * .5 + [0, curl * .2, 0]], p]) if curl else p; g.tube(q + [0, rr * .6, 0], [rr * .45, rr * .8] + [rr] * len(p) if curl else rr, rib, n=6)
    if rib and rw: g.box(-r - rr, y1 - .06, -rr * 1.2, r + rr, y1 + rr * 3.4, rr * 1.2, rib); [g.tube([(s * r, y1 + rr * 2, 0), (s * (r + curl * .5), y1 + rr * 3, 0), (s * (r + curl * .62), y1 + curl * .8, 0), (s * (r + curl * .3), y1 + curl * 1.05, 0)], [rr * 1.3, rr * 1.2, rr * .9, rr * .4], rib, n=6) for s in ((-1, 1) if curl else ())]
def gable(g, W, D, y0, y1, over=.35, mat='m_ngoi', sof='m_eave', rib='m_lime', nv=5, bend=1.18, up=.12, curl=.35, wallm='m_lime', t=.22):
    """a roof of two slopes between two end walls that rise over it in steps; ridge along x"""
    a, b, H = W / 2, D / 2 + over, y1 - y0
    for s in (1, -1):
        fn = lambda u, v: np.array([s * a * (2 * u - 1), y0 + H * v ** bend + up * np.abs(2 * u - 1) ** 4 * (1 - v) ** 2, s * b * (1 - v)]); g.sheet(fn, 6, nv, mat); g.sheet(lambda u, v: fn(1 - u, v * .85) - np.array([0, .1, 0])[:, None, None], 4, 2, sof)
    g.box(-a, y1 - .05, -.1, a, y1 + .26, .1, rib)
    for s in (1, -1):
        x = s * a; out = [(-D / 2 - .1, 0), (D / 2 + .1, 0), (D / 2 + .1, y0 + .25), (D * .30, y0 + H * .48), (D * .30, y0 + H * .72), (D * .13, y0 + H * .82), (D * .13, y1 + .42), (-D * .13, y1 + .42), (-D * .13, y0 + H * .82), (-D * .30, y0 + H * .72), (-D * .30, y0 + H * .48), (-D / 2 - .1, y0 + .25)]
        with g.at(x, 0, 0, ry=90 * s): face(g, out, [], wallm, t / 2); face(g, out, [], wallm, -t / 2, True); reveal(g, out[::-1], t / 2, -t / 2, wallm)
        if curl: g.tube([(x - s * .1, y1 + .3, 0), (x + s * curl * .3, y1 + .5, 0), (x + s * curl * .4, y1 + .3 + curl, 0), (x - s * .02, y1 + .3 + curl * 1.3, 0)], [.09, .1, .08, .03], rib, n=6)
def rail(g, path, h=.86, mat='m_stone', every=2.2, w=.16, post=.26, closed=False, pierced='m_pierce', cap=True, y=0.):
    """a stone balustrade along points [(x, z)]: posts, a foot, a rail on top, pierced slabs between"""
    P = [np.array(p, float) for p in path] + ([np.array(path[0], float)] if closed else [])
    for a, b in zip(P[:-1], P[1:]):
        L = np.hypot(*(b - a))
        if L < .05: continue
        n = max(1, round(L / every)); ry = math.degrees(math.atan2(-(b - a)[1], (b - a)[0]))
        with g.at(a[0], y, a[1], ry=ry):
            g.box(0, 0, -w / 2, L, .16, w / 2, mat); g.box(0, h - .14, -w * .62, L, h, w * .62, mat); g.quad((0, .16, .035), (L, .16, .035), (L, h - .14, .035), (0, h - .14, .035), pierced, uv=[[0, 0], [n, 0], [n, 1], [0, 1]]); g.quad((L, .16, -.035), (0, .16, -.035), (0, h - .14, -.035), (L, h - .14, -.035), pierced, uv=[[n, 0], [0, 0], [0, 1], [n, 1]])
            for i in range(n + (0 if closed else 1)): x = L * i / n; g.box(x - post / 2, 0, -post / 2, x + post / 2, h + .12, post / 2, mat); cap and g.box(x - post * .62, h + .12, -post * .62, x + post * .62, h + .2, post * .62, mat)
def stele(g, x, z, ry, W, H, name, y=0., d=.03):
    """a picture on a wall"""
    with g.at(x, y, z, ry=ry): g.picture((-W / 2, 0, d), (W / 2, 0, d), (W / 2, H, d), (-W / 2, H, d), name)
def turned(g, x, z, prof, mat, n=8, y=0.):
    """something turned round its own axis, standing at (x, z)"""
    with g.at(x, y, z): g.lathe(prof, mat, n)
def stop(g, path, w=.3, y0=0., y1=2.4, closed=False):
    """what nobody walks through, along points (x, z) of the present frame: a row of small boxes square to the world"""
    P = [np.array(p, float) for p in path] + ([np.array(path[0], float)] if closed else [])
    for a, b in zip(P[:-1], P[1:]):
        L = float(np.hypot(*(b - a))); n = max(1, int(math.ceil(L / .45)))
        for i in range(n):
            c = a + (b - a) * (i + .5) / n; q = g.X[-1] @ np.array([c[0], 0, c[1], 1.]); h = max(w / 2, L / n * .36); g.solids.append([q[0] - h, q[1] + y0, q[2] - h, q[0] + h, q[1] + y1, q[2] + h])
def saved(g, path, cut=1.7, ground=G, spp=80, power=1., pics='/home/claude/vb/make/tex'):
    import shapeset, json; m = g.done(); json.dump([[v if isinstance(v, (str, int)) else round(float(v), 2) for v in q] for q in g.solids], open(path.replace('.glow', '.solids.json'), 'w')); print(os.path.basename(path), len(m['T']), 'triangles drawn'); return shapeset.write(m, M, path, pics, cut, ground, spp, (), power)
def at_plan(p, q):
    """frame of a front that runs from p to q (x, z) with its face to the right of the way: (x, z, ry, length)"""
    p, q = np.array(p, float), np.array(q, float); d = q - p; return p[0], p[1], math.degrees(math.atan2(-d[1], d[0])), float(np.hypot(*d))
M.update(m_old=dict(map='m_old', color='#ffffff', tile=[3.2, 3.2], rough=.95), m_ngoi=dict(map='m_ngoi', color='#ffffff', tile=[1.25, 1.25], rough=.9), m_eave=dict(map='oldpaint', color='#4a2c22', tile=[1.6, 1.6], rough=.8), m_lime=dict(map='oldpaint', color='#dcd8cc', tile=[2.4, 2.4], rough=.9), m_stone=dict(map='g_kerb', color='#b9bab4', tile=[1.4, 1.4], rough=.95),
         m_pierce=dict(map='m_pierce', color='#ffffff', tile=[1, 1], alpha='cut', rough=.95), m_grey=dict(map='oldpaint', color='#a9aaa4', tile=[2.2, 2.2], rough=.95), m_rock=dict(map='m_old', color='#8c8a82', tile=[1.4, 1.4], rough=1.), m_lacq=dict(map='oldpaint', color='#7c2a1e', tile=[1.2, 1.2], rough=.6), m_red=dict(color='#c8231c', rough=.5), m_dark=dict(color='#1b1713', rough=.8), m_plank=dict(map='pine', color='#77706a', tile=[1.4, .28], rough=.8), m_gold=dict(color='#d8a83a', rough=.4, metal=.3), m_white=dict(color='#e9e7e0', rough=.8), m_brick=dict(map='m_brick', color='#ffffff', tile=[1.2, 1.2], rough=.95))
# ── boards and shop fronts cut out of one picture ──
KINDS = ('photo', 'silk', 'bank', 'cafe', 'gift', 'fast', 'drug', 'shoe', 'roll', 'tour', 'clock', 'book', 'eat', 'ice', 'suit', 'gold')
def shop(g, x0, y0, x1, y1, kind, z=0., mat='s_shops'):
    k = KINDS.index(kind); u, v = (k % 4) / 4, 1 - (k // 4) / 4; e = .002; g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv=[[u + e, v - .25 + e], [u + .25 - e, v - .25 + e], [u + .25 - e, v - e], [u + e, v - e]])
def under(g, x0, y0, x1, y1, kind, z=0., mat='s_shops'):
    """the front without its board"""
    k = KINDS.index(kind); u, v = (k % 4) / 4, 1 - (k // 4) / 4; e = .002; g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv=[[u + e, v - .25 + e], [u + .25 - e, v - .25 + e], [u + .25 - e, v - .055], [u + e, v - .055]])
def row(i, n, a=0., b=1.): return a, 1 - (i + 1) / n + .004, b, 1 - i / n - .004                    # the i-th of n rows of letters, as (u0, v0, u1, v1)
def board(g, x0, y0, x1, y1, mat, r, z=0.): u0, v0, u1, v1 = r; g.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, uv=[[u0, v0], [u1, v0], [u1, v1], [u0, v1]])
def strip(g, P, y0, y1, mat, r=None, tile=1., P1=None):
    """a band standing on a line of points (x, z), y0 to y1; r: the part of a picture it shows from its first point to its last; else u runs in metres. P1: its upper line (it leans)"""
    P = np.asarray(P, float); Q = P if P1 is None else np.asarray(P1, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; a = np.stack([P[:, 0], np.full(len(P), y0), P[:, 1]], 1); b = np.stack([Q[:, 0], np.full(len(Q), y1), Q[:, 1]], 1); u = s / s[-1]
    uv = np.concatenate([np.stack([s, np.full(len(s), y0)], 1), np.stack([s, np.full(len(s), y1)], 1)]) * tile if r is None else np.concatenate([np.stack([r[0] + u * (r[2] - r[0]), np.full(len(s), r[1])], 1), np.stack([r[0] + u * (r[2] - r[0]), np.full(len(s), r[3])], 1)]); g.net(np.stack([a, b]), mat, uv=uv)
def shelf(g, P, Q, y, mat, up=True):
    """a level ring between two lines of points of the same number"""
    P, Q = np.asarray(P, float), np.asarray(Q, float); a = np.stack([P[:, 0], np.full(len(P), y), P[:, 1]], 1); b = np.stack([Q[:, 0], np.full(len(Q), y), Q[:, 1]], 1); n = np.cross(np.gradient(a, axis=0), b - a)[:, 1].sum(); f = (n > 0) == up; g.net(np.stack([a, b] if f else [b, a]), mat, uv=np.concatenate([P, Q] if f else [Q, P]))
def lamp(g, x, z, h=3.4, col='m_green', y=0., arms=1, globe=.17):
    """an iron lamp post of the lake's walks"""
    with g.at(x, y, z):
        g.lathe([(.16, 0), (.15, .28), (.08, .4), (.06, 1.0), (.05, h - .2), (.07, h - .12), (.03, h)], col, 8)
        if arms == 1: g.ball(0, h + globe, 0, globe, 'm_globe', 10, 6)
        else: [(g.tube([(0, h - .1, 0), (s * .22, h + .05, 0), (s * .42, h - .02, 0)], .022, col, n=5), g.ball(s * .42, h + globe * .75, 0, globe, 'm_globe', 10, 6)) for s in (-1, 1)]
M.update(m_cream=dict(map='oldpaint', color='#dccfae', tile=[2.6, 2.6], rough=.9), m_newwhite=dict(map='oldpaint', color='#f1efe9', tile=[3.4, 3.4], rough=.9), m_yellow=dict(map='oldpaint', color='#dcc07a', tile=[2.6, 2.6], rough=.9), m_glassd=dict(map='m_pane', color='#ffffff', tile=[3.3, 3.3], rough=.1), m_iron=dict(color='#23282a', rough=.5), m_teal=dict(color='#1f7a68', rough=.5), m_green=dict(color='#28463a', rough=.5), m_globe=dict(color='#f4efe0', rough=.4, emi=(1.0, .86, .62)), m_roofred=dict(map='m_ngoi', color='#e08a6a', tile=[1.25, 1.25], rough=.9), m_steel=dict(color='#b9bec0', rough=.4),
         m_bars=dict(map='m_bars', color='#3a4446', tile=[1.05, 1.05], alpha='cut', two=True, rough=.6), m_railg=dict(map='m_bars', color='#2a8a76', tile=[1.05, 1.05], alpha='cut', two=True, rough=.6), m_leaf=dict(map='g_lawn', color='#9ab07a', tile=[.9, .9], rough=1.), m_wood=dict(map='pine', color='#6a4632', tile=[1., .2], rough=.7), m_sash=dict(map='m_sash', color='#ffffff', tile=[1, 1], rough=.3, emi=(.62, .48, .30), flood=True), g_fan=dict(map='g_fan', color='#ffffff', tile=[1.6, 1.6], rough=.9), g_hex=dict(map='g_hex', color='#ffffff', tile=[1.35, 1.35], rough=.9), g_bed=dict(map='g_bed', color='#ffffff', tile=[2.6, 2.6], rough=1.),
         s_shops=dict(map='s_shops', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, emi=(1.0, .88, .66), flood=True), s_terrace=dict(map='s_terrace', color='#ffffff', tile=[1, 1], rough=.5, emi=(1.0, .74, .42), flood=True), l_jaws=dict(map='l_jaws', color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', two=True, rough=.5, emi=(1.3, 1.2, 1.1), flood=True), l_long=dict(map='l_long', color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', two=True, rough=.5, emi=(1.1, 1.05, 1.0), flood=True))
# ── fronts of large houses, floor by floor ──
def fl(h, k='flat', w=1.4, hh=2.0, sill=.9, n=1, fill='m_sash', deep=None, trim=0., bal=None, sh=None, gap=None):
    """a storey: its height h; in each bay n openings of a kind, w wide and hh high from sill up, what fills them; trim: a raised frame; bal: a balcony (its depth), sh: shutters of a colour"""
    return dict(h=h, k=k, w=w, hh=hh, sill=sill, n=n, fill=fill, deep=deep, trim=trim, bal=bal, sh=sh, gap=gap)
def front(g, L, floors, bays, mat, y0=0., t=.35, pil=0., pilm=None, bands=.12, bandm=None, back=False):
    """a front L wide from the ground up in the plane z = 0 (its face to +z): one wall a storey, all its openings in it; pil: how far pilasters stand out between the bays"""
    y = y0; b = L / bays; bandm = bandm or mat
    for i, f in enumerate(floors):
        if callable(f): y += f(g, y, L, b); continue
        hs = []
        if f['k']:
            for j in range(bays):
                for q in range(f['n']): c = b * (j + .5) + (0 if f['n'] == 1 else (q - (f['n'] - 1) / 2) * (f['gap'] or b / f['n'] * .86)); hs.append(hole(c, f['sill'], f['w'], f['hh'], f['k'], 9))
        with g.at(0, y, 0):
            wall(g, L, f['h'], hs, t, mat, back=back, fill=f['fill'], deep=f['deep'] or t * .72)
            for h in hs:
                X = np.array(h); x0, x1, a, e = X[:, 0].min(), X[:, 0].max(), X[:, 1].min(), X[:, 1].max()
                if f['trim']: d = f['trim']; [g.box(*q, bandm, skip='z') for q in ((x0 - .16, a - .12, 0, x1 + .16, a, d), (x0 - .16, a, 0, x0, e + .05, d * .6), (x1, a, 0, x1 + .16, e + .05, d * .6))]; f['k'] == 'flat' and g.box(x0 - .22, e, 0, x1 + .22, e + .2, d * 1.4, bandm, skip='z')
                if f['sh']: w = (x1 - x0) / 2; top = e - (w if f['k'] == 'round' else 0); [g.quad((p, a, .05), (p + w, a, .05), (p + w, top, .05), (p, top, .05), f['sh'], uv=[[0, 0], [1, 0], [1, 1], [0, 1]]) for p in (x0 - w - .02, x1 + .02)]
                if f['bal']: d = f['bal']; g.box(x0 - .35, -.05, 0, x1 + .35, .1, d, bandm, skip='z'); g.quad((x0 - .3, .1, d - .05), (x1 + .3, .1, d - .05), (x1 + .3, 1.0, d - .05), (x0 - .3, 1.0, d - .05), 'm_bars'); [g.quad((x, .1, .0), (x, .1, d - .05), (x, 1.0, d - .05), (x, 1.0, .0), 'm_bars') for x in (x0 - .3, x1 + .3)]
            if bands: g.box(-.02, f['h'] - .22, 0, L + .02, f['h'], bands, bandm, skip='z')
        if pil: [g.box(max(x - .2, 0), y, 0, min(x + .2, L), y + f['h'], pil, pilm or bandm, skip='zyY') for x in np.linspace(0, L, bays + 1)]
        y += f['h']
    return y
def edges(ring):
    """a ring's sides in the order that gives every front its face outward: (p, q, length)"""
    R = [np.array(p, float) for p in ring]; A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(R, R[1:] + R[:1])); R = R if A < 0 else R[::-1]; return [(a, b, float(np.hypot(*(b - a)))) for a, b in zip(R, R[1:] + R[:1])]
def on(g, p, q, y=G + .13): x, z, ry, _ = at_plan(p, q); return g.at(x, y, z, ry=ry)
def mansard(g, ring, y0, h, inn, mat='m_slate'):
    """a slate slope all round over a ring, drawn in by inn metres at its top"""
    from shapely.geometry import Polygon; P = np.array(ring, float); A = np.roll(P, -1, 0); P = P if (P[:, 0] * A[:, 1] - A[:, 0] * P[:, 1]).sum() < 0 else P[::-1]; n = len(P); d = np.roll(P, -1, 0) - P; d /= np.hypot(*d.T)[:, None]; nn = np.stack([d[:, 1], -d[:, 0]], 1); m = nn + np.roll(nn, 1, 0); m /= np.maximum(np.hypot(*m.T), .4)[:, None]; m /= np.maximum((m * nn).sum(1), .5)[:, None]; Q = P + m * inn
    for i in range(n): a, b, c, e = P[i], P[(i + 1) % n], Q[(i + 1) % n], Q[i]; l = float(np.hypot(*(b - a))); g.quad((a[0], y0, a[1]), (b[0], y0, b[1]), (c[0], y0 + h, c[1]), (e[0], y0 + h, e[1]), mat, uv=[[0, 0], [l, 0], [l - inn, h], [inn, h]])
    g.extrude([tuple(p) for p in Q], y0 + h - .05, y0 + h, 'm_flat')
def dome(g, x, y, z, r, h, mat='m_slate', n=8, fin=True):
    with g.at(x, y, z): g.lathe([(r, 0), (r * .98, h * .3), (r * .8, h * .62), (r * .45, h * .88), (r * .12, h), (r * .12, h * 1.1), (.02, h * 1.3)], mat, n); fin and g.cyl((0, h * 1.2, 0), (0, h * 1.7, 0), .04, 'm_iron', n=5)
def column(g, x, z, y0, y1, r, mat, n=12):
    with g.at(x, 0, z): g.lathe([(r * 1.35, y0), (r * 1.35, y0 + r * .5), (r * 1.05, y0 + r * .8), (r, y0 + r * 1.2), (r * .86, y1 - r * 1.6), (r * 1.1, y1 - r * 1.1), (r * 1.4, y1 - r * .4), (r * 1.4, y1)], mat, n)
M.update(m_flat=dict(map='m_old', color='#b8b2a8', tile=[4., 4.], rough=1.), m_slate=dict(map='m_ngoi', color='#8a96a4', tile=[1.0, 1.0], rough=.7), m_shutg=dict(map='m_shut', color='#2c7a5a', tile=[1, 1], clamp=True, rough=.7), m_shutb=dict(map='m_shut', color='#6a4a34', tile=[1, 1], clamp=True, rough=.7), m_shutw=dict(map='m_shut', color='#4a7a9a', tile=[1, 1], clamp=True, rough=.7), m_ochre=dict(map='oldpaint', color='#e2b866', tile=[2.6, 2.6], rough=.9), m_conc=dict(map='oldpaint', color='#cfcdc6', tile=[2.6, 2.6], rough=.9), m_beige=dict(map='oldpaint', color='#e4d2b0', tile=[3., 3.], rough=.9), m_ashlar=dict(map='m_ashlar', color='#ffffff', tile=[2.4, 1.6], rough=.9), m_green=dict(color='#28463a', rough=.5), m_bronze=dict(map='oldpaint', color='#5a4030', tile=[1.2, 1.2], rough=.4), m_granite=dict(map='g_kerb', color='#8a5e4a', tile=[2., 2.], rough=.4), m_latt=dict(map='m_latt', color='#ffffff', tile=[3.6, 3.6], rough=.9), m_clock=dict(map='m_clock', color='#ffffff', tile=[1, 1], clamp=True, rough=.4, emi=(1.0, .95, .8), flood=True),
         l_big=dict(map='l_big', color='#ffffff', tile=[1, 1], clamp=True, alpha='cut', two=True, rough=.5, emi=(1.2, 1.2, 1.2), flood=True), m_net=dict(map='cloth', color='#4f8a5a', tile=[.5, .5], two=True, rough=1.))
