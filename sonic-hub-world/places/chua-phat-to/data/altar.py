"""The altar set up before the temple for the evening of 1/2/2022: rows of candles in jars on three heights, six small seated ones, the laughing one above them, flowers, fruit. It looks east (+x).
Where each thing stands was measured in his pictures 9051, 9059, 9064 and 9085 (EVIDENCE.md)."""
import numpy as np, math
import figures as F, sdf
XA, XB, XC = -9.20, -9.96, -10.72                       # front edges: the yellow table, the green one behind it, the red tier
TOP, TIER, STEP = .755, 1.05, 1.38
def drape(g, path, y0, y1, mat, folds=3.6, amp=.018, seed=0, lm=22, flare=.05, hem=None, r=.014):
    """cloth that hangs from an edge: a way through points (x, z), seen from its right hand side as one walks along it; round its corners it goes in one piece, and swings out a little towards its foot. folds: a metre; hem(s): how far its lower edge is lifted there (s in metres)"""
    P = [np.array(q, float) for q in path]; W = [P[0]]; N = []
    for i in range(1, len(P) - 1):                                         # (corners rounded)
        a, b = unit2(P[i] - P[i - 1]), unit2(P[i + 1] - P[i]); W += [P[i] - a * r + (a * (1 - math.cos(t)) + 0) * 0 for t in (0,)]; W += [(P[i] - a * r) * (1 - k) ** 2 + P[i] * 2 * k * (1 - k) + (P[i] + b * r) * k * k for k in (.25, .5, .75)]; W.append(P[i] + b * r)
    W.append(P[-1]); W = np.array(W); d = np.linalg.norm(np.diff(W, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]); L = s[-1]; T = np.unique(np.concatenate([np.linspace(0, L, max(6, int(L * 26))), s])); X = np.stack([np.interp(T, s, W[:, k]) for k in (0, 1)], 1); D = np.gradient(X, T, axis=0); D /= np.maximum(np.linalg.norm(D, axis=1), 1e-9)[:, None]; N = np.stack([-D[:, 1], D[:, 0]], 1)
    N = np.stack([np.convolve(np.pad(N[:, k], 2, mode='edge'), np.ones(5) / 5, 'valid') for k in (0, 1)], 1); N /= np.linalg.norm(N, axis=1)[:, None]; q = np.random.default_rng(seed); ph = q.random(4) * 6.28; v = np.linspace(0, 1, 9)[:, None]
    w = np.sin(T * folds * 6.283 + ph[0] + .8 * np.sin(T * folds * 2.1 + ph[1])) + .45 * np.sin(T * folds * 14.1 + ph[2]); o = .012 + flare * (1 - v) + amp * w * (1 - v) ** .7; o = np.where(v > .97, .004, o); low = y0 + (0 if hem is None else hem(T)) * np.ones(len(T)); y = low + (y1 - low) * v
    g.net(np.stack([X[:, 0] + N[:, 0] * o, y, X[:, 1] + N[:, 1] * o], -1), mat, lm=lm)
def unit2(v): return v / max(np.linalg.norm(v), 1e-9)
def pleats(g, p, q, y0, y1, mat, step=.085, deep=.022, lm=22):
    """a pleated skirt along p → q (x, z)"""
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); d = (q - p) / L; n = np.array([-d[1], d[0]]); k = max(1, int(round(L / step))); P = []
    for i in range(k): a = i / k; P += [(a, .004), (a + .70 / k, deep), (a + .76 / k, deep * .9), (a + .80 / k, .0)]
    P.append((1, .004)); P = np.array(P); R = [np.stack([p[0] + d[0] * P[:, 0] * L + n[0] * (P[:, 1] * s + f), np.full(len(P), y), p[1] + d[1] * P[:, 0] * L + n[1] * (P[:, 1] * s + f)], 1) for y, s, f in ((y0, 1.25, .02), ((y0 + y1) / 2, 1.1, .010), (y1 - .03, .9, .004), (y1, .6, .0))]; g.net(np.array(R), mat, lm=lm)
WAX = ['#c8302a', '#c8302a', '#e9e2cf', '#e9e2cf', '#8fa0b4', '#e0862e', '#7a1a20', '#d9b7a8', '#5a6a5a', '#e7c25a']
class Candles:
    """jars with a wick burning in each; at: where every flame is (x, y, z), for the page to draw"""
    def __init__(s, seed=5): s.r = np.random.default_rng(seed); s.at = []
    def jar(s, g, x, y, z, far=False):
        r = s.r; R = .0375 * (.92 + .16 * r.random()); h = .083 * (.9 + .25 * r.random()); w = h * (.48 + .2 * r.random()); c = WAX[int(r.integers(len(WAX)))]; n = 9
        with g.at(x, y, z, ry=float(r.random() * 360)):
            with g.tinted(c): g.lathe([(R * .90, .002), (R * .985, .010), (R * .985, w)], 'wax', n=n, lm=0); g.disc(R * .97, w, 'waxtop', n=n)
            g.lathe([(R, w), (R, h * .84), (R * .86, h * .93), (R * .90, h)], 'jar', n=n, lm=0); g.lathe([(R * .905, h - .004), (R * .925, h + .001), (R * .88, h + .003)], 'rim', n=n, lm=0)
            if not far: a = .62; b = [(R * 1.012 * math.cos(t), R * 1.012 * math.sin(t)) for t in np.linspace(-a, a, 4)]; g.net(np.array([[[p[0], q, -p[1]] for p in b] for q in (w * .25, w * .78)]), 'label', lm=0)
            g.cyl([0, w, 0], [0, w + .012, 0], .0016, 'wick', n=4, caps=False)
        s.at.append((x, y + w + .012, z))
    def field(s, g, x0, x1, z0, z1, y, pitch=.087, full=.97, shape=None, edge=None):
        """rows from x0 (front) to x1 between z0 and z1, not quite in line; edge(x, z): is there room for one"""
        nx = int(abs(x1 - x0) / pitch) + 1; nz = int(abs(z1 - z0) / pitch) + 1
        for i in range(nx):
            for j in range(nz):
                x = x0 + (x1 - x0) * i / max(1, nx - 1) + s.r.normal(0, .007); z = z0 + (z1 - z0) * (j + .25 * (i % 2)) / max(1, nz - 1) + s.r.normal(0, .007)
                if s.r.random() > full or (edge and not edge(x, z)): continue
                s.jar(g, x, y, z, far=i > 2)
def card(g, p, a, b, mat, uv, lm=0):
    """a flat picture with its middle at p, spanned by a (half its width) and b (half its height); seen from both sides"""
    p, a, b = (np.asarray(q, float) for q in (p, a, b)); u0, v0, u1, v1 = uv; g.quad(p - a - b, p + a - b, p + a + b, p - a + b, mat, uv=[[u0, v0], [u1, v0], [u1, v1], [u0, v1]], lm=lm)
def unit(v): v = np.asarray(v, float); return v / max(np.linalg.norm(v), 1e-9)
def stems(g, x, y, z, n, h, spread, r, pic, uv, wide, lean=(0, 0), cards=3, stalk='twig', bow=.25, both=True, curl=0.):
    """a bunch out of a vase: n rods that open out from (x, y, z), each h long, with pictures laid along them"""
    for i in range(n):
        a = r.random() * 6.283; s = spread * r.random() ** .6; L = h * (.78 + .30 * r.random()); d = np.array([math.cos(a) * s + lean[0], 1, math.sin(a) * s + lean[1]]); d /= np.linalg.norm(d); o = np.array([math.cos(a), 0, math.sin(a)]); P = [np.array([x, y, z]) + d * L * t + o * bow * s * L * t * t - np.array([0, curl * t ** 3, 0]) for t in np.linspace(0, 1, 5)]
        if stalk: g.tube(P, [.0045, .004, .0035, .0028, .002], stalk, n=4, caps=False)
        for k in range(cards):
            t = (.30 + .70 * (k + .5) / cards) if cards > 1 else .55; j = min(3, int(t * 4)); f = t * 4 - j; c = P[j] * (1 - f) + P[j + 1] * f; al = unit(P[j + 1] - P[j]); side = unit(np.cross(al, [math.cos(a * 3 + k), .2, math.sin(a * 3 + k)])); u = uv[int(r.integers(len(uv)))]; hl = L * .72 / cards * .62 if cards > 1 else L * .5
            card(g, c, al * hl, side * wide, pic, u); 
            if both: card(g, c + side * .004, al * hl, unit(np.cross(al, side)) * wide, pic, uv[int(r.integers(len(uv)))])
def cluster(g, p, n, R, r, pic, uv, size, look=(1, .3, 0)):
    """blossoms or leaves round a point, turned more or less towards `look`"""
    for i in range(n):
        d = unit(r.normal(0, 1, 3)); c = np.asarray(p, float) + d * R * r.random() ** .5; f = unit(d * .8 + unit(look) * .9 + r.normal(0, .25, 3)); a = unit(np.cross(f, [0, 1, 0]) + 1e-6); b = np.cross(a, f) * -1; t = r.random() * 6.283 if size[1] == size[0] else r.normal(0, .5); A = a * math.cos(t) + b * math.sin(t); B = -a * math.sin(t) + b * math.cos(t); s = .8 + .45 * r.random(); u = uv[int(r.integers(len(uv)))]; card(g, c, A * size[0] * s / 2, B * size[1] * s / 2, pic, u)
YEL = [(0, .5, 1, 1), (0, 0, 1, .5)]; GLA = [(0, 0, .5, 1), (.5, 0, 1, 1)]; LILY, ORCH, YORC, ROSE = [(0, 0, .25, 1)], [(.25, 0, .5, 1)], [(.5, 0, .75, 1)], [(.75, 0, 1, 1)]; TEA = [(0, 0, .5, 1), (.5, 0, 1, 1)]
def pomelo(g, x, y, z, r, R=.075):
    with g.tinted('#b7b23c'): g.lathe([(1e-4, -R), (R * .60, -R * .84), (R * .95, -R * .30), (R * .93, R * .22), (R * .62, R * .78), (R * .26, R * 1.12), (1e-4, R * 1.2)], 'fruit', n=16, lm=0) if False else None
    with g.at(x, y, z, rz=float(r.normal(0, 12)), rx=float(r.normal(0, 12))): g.lathe([(1e-4, -R), (R * .60, -R * .84), (R * .97, -R * .30), (R * .93, R * .22), (R * .62, R * .78), (R * .26, R * 1.12), (1e-4, R * 1.2)], 'fruit#b9b23a' if r.random() < .6 else 'fruit#9fa83a', n=16, lm=0)
def hat(g, x, y, z, R=.105, ry=90, rx=68):
    """a small cone hat of palm leaf, set up on its edge so that its top looks at the one who comes"""
    with g.at(x, y, z, ry=ry):
        with g.at(0, 0, 0, rx=rx): g.lathe([(R, 0), (R * .75, R * .16), (R * .5, R * .32), (R * .25, R * .47), (.002, R * .60)], 'straw', n=20, lm=0, sharp=()); [g.lathe([(R * k, R * (.64 * (1 - k)) - .001), (R * k + .0022, R * (.64 * (1 - k)) + .0016), (R * k - .0016, R * (.64 * (1 - k)) + .003)], 'straw#d8b98a', n=20, lm=0) for k in (.98, .8, .62, .44, .26)]
def build(g, C=None):
    r = np.random.default_rng(77); C = C or Candles()
    # ── the two tables in front: folding tables with cloths laid over them ──
    zA, zB = (-10.20, -7.20), (-10.34, -6.62)
    g.box(XA, TOP - .045, zA[0], XB + .02, TOP - .004, zA[1], 'tabletop', lm=10); g.box(XB, TOP - .045, zB[0], XC - .10, TOP - .004, zB[1], 'tabletop', lm=10)
    g.quad([XB, TOP, zA[1] - .12], [XA, TOP, zA[1] - .12], [XA, TOP, zA[0]], [XB, TOP, zA[0]], 'yellow', lm=20); g.quad([XC - .08, TOP + .001, zB[1]], [XB + .015, TOP + .001, zB[1]], [XB + .015, TOP + .001, zB[0]], [XC - .08, TOP + .001, zB[0]], 'green', lm=20)
    drape(g, [(XA - .16, zA[1] - .02), (XA, zA[1] - .02), (XA, zA[0]), (XB - .01, zA[0])], .045, TOP, 'yellow', amp=.015, seed=1, lm=34, hem=lambda s: .55 * np.clip(1 - s / .13, 0, 1) ** 1.1 + .012 * np.sin(s * 5))
    drape(g, [(XC - .06, zB[1]), (XB, zB[1]), (XB, zA[1] - .06)], .10, TOP, 'green', folds=2.6, amp=.018, seed=3, lm=28, hem=lambda s: .34 * np.clip(1 - np.abs(s - .82) / .42, 0, 1) * 0 + .26 * np.clip(1 - s / .62, 0, 1) ** .8); drape(g, [(XB + .004, zA[0]), (XB + .004, zB[0]), (XC - .10, zB[0])], .10, TOP, 'green', folds=2.8, amp=.016, seed=5, lm=28)
    for x0, z0, z1 in ((XA - .10, zA[0] + .22, zA[1] - .22), (XB - .12, zB[0] + .25, zB[1] - .25)):
        for z in (z0, z1):
            for x in (x0, x0 - .52): g.cyl([x, .02, z], [x, TOP - .05, z], .016, 'steel', n=8)
            g.box(x0 + .03, .0, z - .03, x0 - .55, .035, z + .03, 'steel', lm=0); g.cyl([x0, .42, z], [x0 - .52, .42, z], .012, 'steel', n=6)
    # ── the red tier, its skirts to the ground at both ends, and the step on it ──
    zc0, zc1 = -10.62, -5.95; XK = -12.55; pleats(g, (XC, zc1), (XC, zc0 + .28), TOP - .02, TIER, 'red', lm=30); pleats(g, (XK, zc1), (XC, zc1), .03, TIER, 'red'); pleats(g, (XC, zB[1] + .0), (XC, zB[1] - .30), .03, TOP, 'red') if False else None
    ca = np.linspace(0, math.pi / 2, 7); arc = [(XC - .28 + .28 * math.cos(a), zc0 + .28 - .28 * math.sin(a)) for a in ca]
    for a, b in zip(arc[:-1], arc[1:]): pleats(g, a, b, .03, TIER, 'red', step=.075)
    pleats(g, arc[-1], (XK, zc0), .03, TIER, 'red'); pleats(g, (XC + .001, zc1), (XC + .001, zB[1] + .0), .03, TOP, 'red')
    outline = [(XC, zc1), *arc, (XK, zc0), (XK, zc1)]; g.extrude([(x, z) for x, z in outline], TIER - .012, TIER, 'red', lm=26)
    XS, s0, s1 = -11.62, -10.12, -6.42; m = 40; zz = np.linspace(s1, s0, m + 1); top = STEP - .33 * np.clip((np.abs(zz - (s0 + s1) / 2) - 1.45) / .40, 0, 1) ** 2.2                     # its cloth falls off in a round line at both ends
    g.net(np.array([[[XS + .010 * math.sin(i * 1.7) * (1 - t), TIER + (top[i] - TIER) * t, zz[i]] for i in range(m + 1)] for t in (0, .5, 1)]), 'red', lm=30); g.net(np.array([[[XS - .95 * t, top[i], zz[i]] for i in range(m + 1)] for t in (0, 1)]), 'red', lm=16)
    pleats(g, (XK, zc0), (XK, zc1), .03, TIER, 'red', lm=8); g.net(np.array([[[XS - .95, TIER + (top[i] - TIER) * t, zz[i]] for i in range(m + 1)] for t in (1, 0)]), 'red', lm=8)
    # ── the jars ──
    C.field(g, XA - .085, XB + .05, zA[1] - .24, zA[0] + .08, TOP); C.field(g, XB - .02, XC + .05, zB[1] - .10, zB[0] + .09, TOP + .001); C.field(g, XC - .055, -11.13, zc1 - .30, zc0 + .10, TIER, edge=lambda x, z: z > zc0 + .30 or math.hypot(x - (XC - .28), z - (zc0 + .28)) < .22 or x < XC - .28)
    # ── the six, south to north ──
    for (robe, edge), z in zip((('#3c7a34', '#a9b050'), ('#24201f', '#b08a3a'), ('#8c1d22', '#c79a3a'), ('#26348c', '#b9a04a'), ('#d6c27e', '#b08a3a'), ('#1d4a34', '#b39a4a')), (-6.88, -7.41, -7.95, -8.48, -9.02, -9.56)):
        with g.at(-11.40, TIER + .002, z, ry=90 + float(r.normal(0, 3))): sdf.put(g, F.monk(robe, edge, h=.455), 'glaze')
    # ── the laughing one ──
    S = F.laughing()
    with g.at(-11.98, STEP, -8.42, ry=90, s=.868): sdf.put(g, S, 'glaze'); g.box(-.46, -.0, -.30, .46, .02, .36, 'plinth', lm=0)
    # ── flowers ──
    for z, d in ((-6.62, 1), (-10.28, -1)):                                 # tall glass vases with the red sword lilies
        with g.at(-11.30, TIER, z): g.lathe([(.055, 0), (.052, .015), (.060, .16), (.072, .31)], 'vase', n=18, lm=0); [g.cyl([.02 * math.cos(a), .01, .02 * math.sin(a)], [.045 * math.cos(a + 2), .32, .045 * math.sin(a + 2)], .006, 'stalk', n=4, caps=False) for a in np.arange(11) * .57]
        stems(g, -11.30, TIER + .22, z, 13, .80, .42, r, 'gladi', GLA, .085, lean=(.06, -.05 * d), cards=1, stalk=None, bow=.35); stems(g, -11.30, TIER + .20, z, 16, .62, .55, r, 'blade', [(0, 0, 1, 1)], .014, cards=1, stalk=None, both=False)
        cluster(g, (-11.25, TIER + .30, z + .02 * d), 9, .13, r, 'tea', TEA, (.22, .22))
    for z in (-7.30, -9.55):                                                # pussy willow in small dark vases
        with g.at(-11.95, STEP, z): g.lathe([(.05, 0), (.075, .07), (.070, .16), (.036, .22), (.045, .25)], 'darkvase', n=16, lm=0)
        stems(g, -11.95, STEP + .20, z, 15, .66, .34, r, 'willow', [(0, 0, 1, 1)], .105, cards=1, stalk=None, bow=.2)
    for z, wrap in ((-6.67, 'meshred'), (-10.17, 'meshgold')):               # forsythia in boxes wrapped with net
        g.box(-12.24, STEP - .30, z - .13, -11.98, STEP + .30, z + .13, 'potdark', lm=0); [g.net(np.array([[[-12.11 + math.cos(a) * R, y, z + math.sin(a) * R] for a in np.linspace(0, 6.283, 17)] for y, R in ((STEP + .02, .16), (STEP + .22, .20), (STEP + .40, .27))]), wrap, lm=0) for _ in (0,)]
        stems(g, -12.10, STEP + .28, z, 30, 1.20, .34, r, 'yellow1', YEL, .060, cards=4, bow=.30, both=True)
    for i in range(46):                                                     # and the yellow boughs behind, all along
        z = -7.0 - 2.75 * r.random(); stems(g, -12.40 - .25 * r.random(), STEP + .05, z, 1, 1.05 + .42 * r.random(), .5, r, 'yellow2', YEL, .058, cards=4, bow=.35)
    for z, n in ((-7.68, 4), (-9.28, 4)):                                   # pomelos heaped, with their leaves
        for i in range(n): pomelo(g, -11.80 + .07 * (i % 2) + r.normal(0, .01), STEP + .085 + .12 * (i // 3), z - .12 + .13 * (i % 3) + (.06 if i == 3 else 0), r, .078)
        cluster(g, (-11.82, STEP + .22, z), 9, .19, r, 'tea', TEA, (.26, .26))
    for z in (-6.98, -7.62, -9.27, -9.86):                                  # pink lilies over the edge of the step, sprays of white orchids falling from them, striped leaves
        cluster(g, (-11.54, STEP + .15, z), 4, .09, r, 'bloom', LILY, (.17, .17)); cluster(g, (-11.56, STEP + .05, z + .02), 5, .11, r, 'bloom', ROSE, (.075, .075)); cluster(g, (-11.62, STEP + .07, z), 7, .14, r, 'tea', TEA, (.20, .20))
        for k in range(8): y = r.normal(0, .06); h = .10 + .07 * r.random(); card(g, (-11.53 + .012 * k, STEP + .03 - h, z + y), unit([.25 * r.normal(), 0, 1 if k % 2 else -1]) * h * .62, np.array([.05 * r.normal(), 1, .25 * r.normal()]) * h, 'bloom', ORCH[0])
    for z in (-7.15, -7.70, -9.05, -9.74, -10.08): hat(g, -11.545, STEP + .055, z, .098, ry=90 + float(r.normal(0, 9)))
    for i in range(9): z = -6.75 - .43 * i; w = .5 * (-1) ** i; card(g, (-11.60, STEP + .02 + .03 * math.sin(i * 2.), z), unit([.35, 0, 1]) * .10, unit([.5, .9, w * .2]) * .075, 'hosta', (0, 0, 1, 1))
    # ── camellias in tubs at both ends of it ──
    tub(g, -10.78, -5.42, r, 1.55); tub(g, -10.95, -11.18, r, 1.70)
    # ── small red envelopes on the boughs ──
    for i in range(26): z = -6.6 - 3.7 * r.random(); y = 1.75 + 1.05 * r.random(); a = r.random() * 6.283; g.quad(*[np.array([-12.2 + .5 * r.random() * 0 + .15 * math.cos(z * 9), y, z]) + np.array([math.cos(a) * u, v, math.sin(a) * u]) for u, v in ((-.021, -.036), (.021, -.036), (.021, .036), (-.021, .036))], 'envelope', two=True, lm=0)
    g.solid([-12.7, 0, -10.75], [-9.06, 2.2, -5.85]); g.solid([-12.7, 0, -10.6], [-9.85, 2.2, -5.85])
    # ── what sends light: a plate over every group of flames ──
    flames(g, C); return C
def tub(g, x, z, r, h, R=.21, leaves=70, bloom=9, pot='tubgreen'):
    g.solid([x - R * 1.5, 0, z - R * 1.5], [x + R * 1.5, 1.2, z + R * 1.5])
    with g.at(x, 0, z): g.lathe([(R * .80, .0), (R * .86, .02), (R, .36), (R * 1.07, .37), (R * 1.07, .41), (R * .98, .41), (R * .95, .36)], pot, n=20, lm=0, sharp=(2, 3, 4)); g.disc(R * .95, .355, 'soil', n=20)
    for i in range(5): a = i * 1.26 + r.random(); g.tube([[x + .02 * math.cos(a), .35, z + .02 * math.sin(a)], [x + .10 * math.cos(a), .35 + (h - .35) * .35, z + .10 * math.sin(a)], [x + .24 * math.cos(a + .3), .35 + (h - .35) * .8, z + .24 * math.sin(a + .3)]], [.013, .010, .005], 'twig', n=5, caps=False)
    H = h - .55
    for i in range(leaves):
        a, u = r.random() * 6.283, r.random(); q = (.18 + .30 * math.sin(math.pi * min(1, u * .9 + .12)) ** .7) * (.45 + .55 * r.random() ** .5); c = np.array([x + math.cos(a) * q, .52 + H * u, z + math.sin(a) * q]); f = unit([math.cos(a), .35, math.sin(a)]); s = .17 + .07 * r.random(); A = unit(np.cross([0, 1, 0], f)); B = unit(np.cross(f, A)) ; t = r.normal(0, .5); card(g, c, (A * math.cos(t) + B * math.sin(t)) * s, (-A * math.sin(t) + B * math.cos(t)) * s, 'tea', TEA[i % 2])
    for i in range(bloom): a, u = r.random() * 6.283, r.random(); q = .44; cluster(g, (x + math.cos(a) * q, .7 + H * u, z + math.sin(a) * q), 1, .01, r, 'bloom', ROSE, (.085, .085), look=(math.cos(a), .2, math.sin(a)))
def flames(g, C, cell=.34):
    P = np.array(C.at); k = {}
    for p in P: k.setdefault((round(p[0] / cell), round(p[1] / .2), round(p[2] / cell)), []).append(p)
    for q in k.values(): q = np.array(q); c = q.mean(0); w = max(.05, np.ptp(q[:, 0]) / 2 + .03), max(.05, np.ptp(q[:, 2]) / 2 + .03); a = 4 * w[0] * w[1]; g.lamp(f'flame{len(q)}', 1, [c[0] - w[0], c[1] + .020, c[2] - w[1]], [0, 0, 2 * w[1]], [2 * w[0], 0, 0], two=1); g.lamps[-1]['n'] = len(q) / a
