"""Bicycles of the kind everybody came to school on (photograph of 12/5/2008 behind the yellow wall): two low tubes, mudguards, a wire basket in front, a rack behind, a broad black saddle. No maker's name on them"""
from sk import *
def wheel2(k, x, y, r=.325):
    a = np.linspace(0, 2 * np.pi, 19)[:-1]; k.tube([(x + r * math.cos(t), y + r * math.sin(t), 0) for t in a], .017, 'mt#1b1b1c', n=4, closed=True, caps=False); k.tube([(x + (r - .022) * math.cos(t), y + (r - .022) * math.sin(t), 0) for t in a], .008, 'me#a9acaf', n=3, closed=True, caps=False)
    R = r - .02; pic(k, x - R, y - R, x + R, y + R, 'spokes', 0, 0, True); k.cyl((x, y, -.045), (x, y, .045), .016, 'me#a9acaf', n=5, caps=False)
def guard(k, x, y, a0, a1, m, r=.355, w=.026):
    t = np.radians(np.linspace(a0, a1, 8)); k.net(np.array([[(x + r * math.cos(q), y + r * math.sin(q), z) for z in (-w, 0, w)] if True else 0 for q in t]) + np.array([[[0, -.008, 0], [0, 0, 0], [0, -.008, 0]]]), m, two=True, lm=0)
def bicycle(k, col='gl#1f6f7c', basket=True, g=None, child=False):
    """1.7 m long along x, its front to +x, leaning on its stand"""
    g = g or np.random.default_rng(1); s = 'me#b4b8ba'; b = 'pl#1a1a1c'; T = lambda p, r, m=col, n=5: k.tube([(*q, 0) if len(q) == 2 else q for q in p], r, m, n=n, caps=False)
    X0_, X1_ = -.52, .54; y = .335; wheel2(k, X0_, y); wheel2(k, X1_, y); guard(k, X0_, y, 12, 172, col); guard(k, X1_, y, 20, 158, col)
    T([(.40, .60), (.34, .86)], .019); T([(.385, .665), (.12, .47), (-.185, .50)], .015); T([(.395, .615), (.08, .36), (-.08, .285)], .016); T([(-.08, .285), (-.255, .80)], .016)
    for z in (-.05, .05): T([(-.08, .285, z * .4), (X0_, y, z)], .009, n=4); T([(-.215, .67, z * .4), (X0_, y, z)], .008, n=4); T([(.40, .60, z * .5), (.46, .50, z), (X1_, y, z)], .011, s if g.random() < .5 else col, 5)
    T([(.345, .85), (.33, .965)], .012, s); T([(.13, 1.00, -.27), (.25, 1.03, -.26), (.355, 1.0, -.12), (.345, .965, 0), (.355, 1.0, .12), (.25, 1.03, .26), (.13, 1.00, .27)], .011, s, 5); [T([(.10, .995, z), (.21, 1.022, z * .985)], .017, b) for z in (-.272, .272)]
    T([(-.25, .78), (-.265, .86)], .012, s); P = [(-.40, .895, .020, .075), (-.36, .905, .032, .098), (-.28, .900, .030, .080), (-.18, .896, .022, .036), (-.10, .888, .014, .018)]; a = np.linspace(0, 2 * np.pi, 9)[:-1]; R = np.array([[(x, yy + h * math.sin(q), w * math.cos(q)) for q in a] for x, yy, h, w in P]); c = R.mean(1, keepdims=True); k.ring(R, nrm(R - c), b, lm=0, flip=True); k.add(R[0], np.tile([-1., 0, 0], (8, 1)), np.zeros((8, 2)), [[0, i, i + 1] for i in range(1, 7)], b); k.add(R[-1], np.tile([1., 0, 0], (8, 1)), np.zeros((8, 2)), [[0, i + 1, i] for i in range(1, 7)], b)
    k.cyl((-.08, .285, .035), (-.08, .285, .045), .088, s, n=9); T([(-.08, .285, .06), (.02, .16, .075)], .008, s, 4); T([(-.08, .285, -.06), (-.18, .41, -.075)], .008, s, 4); k.box(-.02, .145, .075, .06, .165, .155, b, lm=0); k.box(-.22, .40, -.155, -.14, .42, -.075, b, lm=0); T([(-.09, .37, .042), (X0_, .365, .042)], .012, 'mt#2a2a2b', 4)
    for z in (-.075, .075): T([(-.26, .73, z), (-.80, .735, z)], .006, b, 3); T([(-.72, .735, z), (X0_, y, z * .8)], .005, b, 3)
    for q in (-.30, -.44, -.58, -.72, -.80): T([(q, .735, -.075), (q, .735, .075)], .005, b, 3)
    if basket:
        A = [(.47, .74, .11), (.72, .74, .11)]; H = .25; C = lambda x, z, u: (x + (x - .59) * .16 * u, .74 + H * u, z * (1 + .30 * u))
        for (xa, za), (xb, zb) in zip([(.47, -.11), (.72, -.11), (.72, .11), (.47, .11)], [(.72, -.11), (.72, .11), (.47, .11), (.47, -.11)]): p, q = C(xa, za, 0), C(xb, zb, 0); u, v = C(xb, zb, 1), C(xa, za, 1); w = math.hypot(xb - xa, zb - za); k.quad(p, q, u, v, 'wire', [(0, 0), (w, 0), (w * 1.2, H), (-w * .1, H)], 0); k.tube([v, u], .005, b, n=3, caps=False)
        k.quad((.47, .742, -.11), (.47, .742, .11), (.72, .742, .11), (.72, .742, -.11), 'wire', [(0, 0), (.22, 0), (.22, .25), (0, .25)], 0)
    T([(-.10, .27, -.03), (-.20, .015, -.20)], .009, s, 4)
COLS = ('gl#2b6470', 'gl#17181b', 'gl#1c1d20', 'gl#28406a', 'gl#1b1c1f', 'gl#5e1f22', 'me#9a9ea2', 'gl#27493a', 'gl#37707c', 'gl#24262a', 'gl#2a2c33', 'gl#3a2a24')
def rank(k, x0, z0, dx, dz, n, ry, seed, y=0., gap=1.):
    """n of them side by side, no two quite alike in how they lean"""
    g = np.random.default_rng(seed)
    for i in range(n):
        if g.random() > gap: continue
        with k.at(x0 + dx * i + g.normal(0, .04), y, z0 + dz * i + g.normal(0, .04), ry=ry + g.normal(0, 4.5), rz=0):
            with k.at(rx=-g.uniform(4, 8)): bicycle(k, COLS[int(g.integers(len(COLS)))], g.random() < .82, g)
