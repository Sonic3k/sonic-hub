"""boards sawn out in a pattern: the leaf's veins at the end of the television unit, the white lotus over it, the lotus stems by the
altar. The veins were drawn after the film of 2/2023 (leaf.json: outlines in metres, from the living side's end and the floor)"""
import json, os, numpy as np, math
HERE = os.path.dirname(os.path.abspath(__file__))
def ring(p): return [(float(x), float(y)) for x, y in p]
def petal(c, a, r0, r1, w, n=7, skew=0.):
    """an opening shaped like a petal, from r0 to r1 along the angle a, w wide"""
    t = np.linspace(0, 1, n); q = np.sin(np.pi * t ** .82) * w / 2; d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); l = [np.array(c) + d * (r0 + (r1 - r0) * u) + e * (v + skew * w * u * (1 - u)) for u, v in zip(t, q)]; m = [np.array(c) + d * (r0 + (r1 - r0) * u) - e * (v - skew * w * u * (1 - u)) for u, v in zip(t[::-1][1:-1], q[::-1][1:-1])]; return ring(l + m)
def fan(c, r, a0, a1, n, hub=.03, gap=.011, wave=.10, seed=1, squeeze=1.):
    """a lotus leaf seen from above: what is open between its veins"""
    g = np.random.default_rng(seed); o = []; e = np.linspace(a0, a1, n + 1)
    for i in range(n):
        a, b = e[i], e[i + 1]; R = r * (1 + wave * g.uniform(-1, 1)); q = lambda f, rr: (c[0] + math.cos(f) * rr * squeeze, c[1] + math.sin(f) * rr); s = lambda rr: gap / 2 / rr; r0 = max(hub, gap * 1.6 / (b - a)); o.append(ring([q(a + s(r0), r0), q(a + s(R * .6), R * .6), q(a + s(R), R * .93), q((a + b) / 2, R * (1 + .05 * (i % 2))), q(b - s(R), R * .95), q(b - s(R * .6), R * .6), q(b - s(r0), r0)]))
    return o
def slot(P, w=.009):
    """a stem: a slit along the points P"""
    P = np.array(P, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; n = np.stack([-t[:, 1], t[:, 0]], 1); u = np.linspace(0, 1, len(P)); k = (w / 2 * (.45 + .55 * np.sin(np.pi * np.clip(u, .06, .94))))[:, None]; return ring(np.r_[P + n * k, (P - n * k)[::-1]])
def oval(c, a, b, tilt=0., n=12, tip=1.): f = np.linspace(0, 2 * np.pi, n, endpoint=False); x, y = np.cos(f) * a, np.sin(f) * b; x = x * (1 - (1 - tip) * np.clip(np.sin(f), 0, 1)); s, d = math.sin(tilt), math.cos(tilt); return ring(np.c_[c[0] + x * d - y * s, c[1] + x * s + y * d])
def leaf(W, H, grow=.0016):
    """the veins of a leaf, W by H; every opening a hair wider than traced"""
    o = []
    for r in json.load(open(HERE + '/leaf.json')):
        p = np.array(r); c = p.mean(0); d = p - c; l = np.linalg.norm(d, axis=1)[:, None]; o.append(ring(p + d / np.maximum(l, 1e-6) * grow))
    return o
def lotusboard(W, H, m=.05, seed=4):
    """lotus flowers in two rows, leaves between them"""
    g = np.random.default_rng(seed); F = []; o = []; x = W - .13; i = 0
    while x > .10: F.append((x, H - .15 if i % 2 == 0 else .21, (.150, .165)[i % 2], .2 * i)); x -= .295; i += 1
    X = lambda p: all(m < x < W - m and m < y < H - m for x, y in p)
    for x, y, r, a in F:
        for j in range(11): f = a + j * 2 * np.pi / 11; q = petal((x, y), f, .050, r * (1.0 if j % 2 else .92), .050 if j % 2 else .040, 6); q = ring([(min(max(u, m), W - m), min(max(v, m), H - m)) for u, v in q]); (max(p[0] for p in q) - min(p[0] for p in q) > .012 and max(p[1] for p in q) - min(p[1] for p in q) > .012) and o.append(q)
        [o.append(oval((x + .027 * math.cos(b), y + .027 * math.sin(b)), .0045, .0045, n=6)) for b in np.arange(7) * 2 * np.pi / 7]
    pts = [np.array(q) for q in o]; tries = 0
    while tries < 6500:
        tries += 1; c = g.uniform([m, m], [W - m, H - m]); L = (.17, .14, .11, .08, .055)[min(4, tries // 1000)] * g.uniform(.85, 1.1); w = L * g.uniform(.36, .50); k = min(F, key=lambda f: math.hypot(f[0] - c[0], f[1] - c[1])); a = math.atan2(c[1] - k[1], c[0] - k[0]) + g.uniform(-.5, .5) + (np.pi / 2 if g.random() < .3 else 0); q = np.array(petal(c, a, -L / 2, L / 2, w, 6, g.uniform(-.5, .5)))
        if not X(q): continue
        if all(np.min(np.linalg.norm(q[:, None] - p[None], axis=2)) > .0125 for p in pts if np.linalg.norm(p.mean(0) - c) < .30) and not any(math.hypot(f[0] - c[0], f[1] - c[1]) < .05 for f in F): pts.append(q); o.append(ring(q))
    return o
def stems(W, H):
    """a lotus pond on a narrow board: three leaves, buds on their stems, an open flower. Outlines from its lower left corner; the pattern was set down where the film shows it (left end 7.56 m, foot .32 m in the flat)"""
    q = lambda z, y: (z - 7.56, y - .32); o = []; A = np.radians
    o += [r for r in fan(q(7.665, 1.965), .175, A(-155), A(150), 15, .035, .011, .12, 2)]
    o += [slot([q(7.93, 1.98), q(7.975, 1.90), q(7.955, 1.78), q(7.925, 1.66)]), slot([q(7.915, 1.61), q(7.895, 1.48), q(7.885, 1.36), q(7.885, 1.25)])]
    o += [oval(q(7.865, 1.615), .034, .050, -.35, tip=.35), slot([q(7.845, 1.555), q(7.825, 1.52), q(7.808, 1.485)]), slot([q(7.795, 1.44), q(7.772, 1.30), q(7.758, 1.19), q(7.752, 1.09)])]
    o += [oval(q(7.705, 1.375), .026, .054, -.05, tip=.3), slot([q(7.702, 1.305), q(7.670, 1.22), q(7.645, 1.13)])]
    f = [(7.795, 1.05), (7.835, 1.115), (7.795, 1.165), (7.855, 1.175), (7.900, 1.215), (7.925, 1.170), (8.025, 1.140), (7.975, 1.085), (7.935, 1.040), (7.895, 1.075), (7.850, 1.035)]; o.append(ring([q(*p) for p in f]))
    o += [r for r in fan(q(7.665, .975), .115, A(-120), A(110), 9, .022, .010, .22, 5)]; o += [slot([q(7.60, .87), q(7.64, .845)], .014), slot([q(7.67, .84), q(7.71, .80)], .014)]
    o += [r for r in fan(q(8.010, .915), .118, A(-200), A(95), 11, .024, .010, .16, 7)]
    o += [oval(q(8.035, .585), .038, .052, .5, tip=.4), slot([q(8.055, .525), q(8.080, .44), q(8.090, .355)])]
    o += [r for r in fan(q(7.725, .405), .165, A(-8), A(172), 11, .034, .011, .2, 9)]
    B = .012; r = []
    for p in o:                                                                      # kept inside the board, and clear of one another
        p = np.clip(np.array(p), [B, B], [W - B, H - B])
        if p[:, 0].max() - p[:, 0].min() > .010 and p[:, 1].max() - p[:, 1].min() > .010: r.append(ring(p))
    return r
def apart(R, d=.004):
    """what is left of a pattern whose openings do not touch: the smaller of two that do goes"""
    A = lambda p: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2; keep = []
    from matplotlib.path import Path
    def dense(p): p = np.array(p + p[:1]); return np.concatenate([p[i] + (p[i + 1] - p[i]) * np.linspace(0, 1, 5, endpoint=False)[:, None] for i in range(len(p) - 1)])
    for p in sorted(R, key=A, reverse=True):
        q = dense(p)
        if all(np.min(np.linalg.norm(q[:, None] - k[None], axis=2)) > d and not Path(k).contains_points(q).any() for k in keep): keep.append(q); yield p
if __name__ == '__main__':
    import cv2
    for n, R, W, H in (('leaf', leaf(.82, 2.5), .88, 2.6), ('white', lotusboard(2.23, .74), 2.23, .74), ('stems', stems(.54, 2.14), .54, 2.14)):
        R = list(apart(R)); s = 500 if n != 'white' else 400; v = np.zeros((int(H * s), int(W * s)), np.uint8); [cv2.fillPoly(v, [np.array([[x * s, (H - y) * s] for x, y in r], np.int32)], 255, cv2.LINE_AA) for r in R]; cv2.imwrite(f'/tmp/cut_{n}.png', v); print(n, len(R), sum(map(len, R)))
