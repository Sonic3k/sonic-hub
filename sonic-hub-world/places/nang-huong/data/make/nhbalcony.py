"""the two balconies on the street's side: the garden one before the living room, the working one before the table (20/8/2013; 23/1, 31/1, 13/7/2014; 25/9/2016; 9/1/2017)"""
from nhrooms import *
import plants as PL
def bloom(k, P, r, cols, rng, up=.6, eye='f4f0dc'):
    """many small five-petalled flowers at P"""
    pts, nn, T, col, i = [], [], [], [], 0; g = lambda c: hexlin(c)
    for p in P:
        n = nrm(np.array([rng.normal(0, 1), abs(rng.normal(0, 1)) + up, rng.normal(0, 1)])); a = nrm(np.cross(n, [.3, .1, 1.])); b = np.cross(n, a); s = r * rng.uniform(.8, 1.2); c = g(cols[rng.integers(len(cols))]) * rng.uniform(.85, 1.1); t0 = rng.uniform(0, 6.28)
        for j in range(5):
            t = t0 + j * 1.2566; d0, d1, d2 = (a * math.cos(t + q) + b * math.sin(t + q) for q in (-.55, 0, .55)); pts += [p, p + d0 * s * .75 + n * s * .12, p + d1 * s + n * s * .16, p + d2 * s * .75 + n * s * .12]; nn += [n] * 4; T += [[i, i + 1, i + 2], [i, i + 2, i + 3]]; col += [c * .75, c, c * 1.05, c]; i += 4
        for q in range(1): t = np.linspace(0, 6.28, 5)[:-1]; pts += [p + n * .004 + (a * math.cos(v) + b * math.sin(v)) * s * .14 for v in t]; nn += [n] * 4; T += [[i, i + 1, i + 2], [i, i + 2, i + 3]]; col += [g(eye)] * 4; i += 4
    k.add(np.array(pts), np.array(nn), np.zeros((len(pts), 2)), T, 'blade#ffffff', lm=0); k.K[-1] = np.clip(np.array(col), 0, 1.6)
def petunia(k, P, r, cols, rng):
    """trumpets with a ruffled rim and a dark throat (23/1/2014)"""
    pts, nn, T, col, i = [], [], [], [], 0; m = 15; g = lambda c: hexlin(c); D_ = g('2f0c2c')
    for p in P:
        n = nrm(np.array([rng.normal(.25, 1), abs(rng.normal(0, 1)) + .5, rng.normal(0, 1)])); a = nrm(np.cross(n, [.3, .1, 1.])); b = np.cross(n, a); s = r * rng.uniform(.8, 1.2); c = g(cols[rng.integers(len(cols))]) * rng.uniform(.85, 1.1); t0 = rng.uniform(0, 6.28); pts.append(p - n * s * .55); nn.append(n); col.append(D_)
        for q, h_, cc in ((.26, -.22, D_ * .6 + c * .4), (.92, .04, c), (1.06, -.03, c * .75 + .20)):
            for j in range(m): t = t0 + j * 2 * math.pi / m; f = 1 + .07 * math.cos(5 * (t - t0)); pts.append(p + (a * math.cos(t) + b * math.sin(t)) * s * q * f + n * s * (h_ + .05 * math.cos(5 * (t - t0)))); nn.append(n); col.append(cc)
        T += [[i, i + 1 + j, i + 1 + (j + 1) % m] for j in range(m)]
        for w in range(2): o = i + 1 + w * m; T += [t for j in range(m) for t in ([o + j, o + m + j, o + m + (j + 1) % m], [o + j, o + m + (j + 1) % m, o + (j + 1) % m])]
        i += 1 + 3 * m
    k.add(np.array(pts), np.array(nn), np.zeros((len(pts), 2)), T, 'blade#ffffff', lm=0); k.K[-1] = np.clip(np.array(col), 0, 1.6)
def blades(k, x, y, z, n, L, w, c, rng, edge=None, droop=1., spread=1.):
    """a tuft of strap leaves that arch over"""
    for i in range(n):
        a = i * 2.4 + rng.uniform(-.3, .3); l = L * rng.uniform(.7, 1.1); up = rng.uniform(.5, 1.25); d = np.array([math.cos(a), 0, math.sin(a)]) * spread; s = np.array([-math.sin(a), 0, math.cos(a)]); m = 6; P = []
        for j in range(m + 1): t = j / m; c_ = np.array([x, y, z]) + d * l * .62 * t ** 1.1 + np.array([0, l * (up * t - droop * .75 * t * t), 0]); q = w * math.sin(math.pi * min(1, t * .86 + .12)) ** .7; P.append([c_ - s * q / 2, c_ - np.array([0, q * .10, 0]), c_ + s * q / 2])
        k.net(np.array(P), 'blade#' + c, lm=0)
        if edge: k.net(np.array([[p[1] - (p[1] - p[0]) * .32 + [0, .002, 0], p[1] + [0, .003, 0], p[1] + (p[2] - p[1]) * .32 + [0, .002, 0]] for p in P]), 'blade#' + edge, lm=0)
def hearts(k, P, r, cols, rng, up=.8):
    """broad pointed leaves on short stalks"""
    for p in P:
        a = rng.uniform(0, 6.28); d = np.array([math.cos(a), 0, math.sin(a)]); s = np.array([-math.sin(a), 0, math.cos(a)]); l = r * rng.uniform(.75, 1.2); rows = []; tilt = rng.uniform(-.55, .15)
        for t, w in ((0, .10), (.06, .60), (.17, .88), (.34, .97), (.54, .80), (.76, .44), (1., .02)): c = np.array(p) + d * l * (t - .2) + np.array([0, l * tilt * t, 0]); rows.append([c - s * w * l * .48 + [0, l * .07 * w, 0], c, c + s * w * l * .48 + [0, l * .07 * w, 0]])
        k.net(np.array(rows), 'blade#' + cols[rng.integers(len(cols))], lm=0)
def trough(k, L=.78, c='e9e6da'):
    """a long white flower box hung on hooks"""
    q = [(-.08, 0), (.08, 0), (.105, .20), (-.105, .20)]
    for (a, b), (c_, d) in zip(q, q[1:] + q[:1]):
        if b == d == .20: continue
        k.quad((-L / 2, b, a), (-L / 2, d, c_), (L / 2, d, c_), (L / 2, b, a), 'pl#' + c, lm=40) if 0 else k.add([[-L / 2, b, a], [L / 2, b, a], [L / 2, d, c_], [-L / 2, d, c_]], [nrm([0, -(c_ - a), (d - b)])if a > 0 else nrm([0, (c_ - a), -(d - b)])] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'pl2#' + c, lm=0)
    for s in (-1, 1): k.add([[s * L / 2, y, z] for z, y in q], [[s, 0, 0]] * 4, q, [[0, 1, 2], [0, 2, 3]], 'pl2#' + c, lm=0)
    k.box(-L / 2 - .008, .19, -.115, L / 2 + .008, .205, -.10, 'pl#' + c, lm=0); k.box(-L / 2 - .008, .19, .10, L / 2 + .008, .205, .115, 'pl#' + c, lm=0); k.box(-L / 2 + .01, .16, -.095, L / 2 - .01, .175, .095, 'soil', lm=0)
def rail(k, z0, z1, wires=True):
    X = D.BO - .075; k.box(D.BO - .15, D.PAR, z0, D.BO + .02, D.PAR + .035, z1, 'wallw', r=.004, lm=30); k.cyl((X, D.RAIL, z0), (X, D.RAIL, z1), .032, 'rail', n=16, lm=0)
    for y in (.84, .95, 1.06): k.cyl((X, y, z0), (X, y, z1), .011, 'rail', n=8, caps=False)
    n = max(2, round((z1 - z0) / 1.0)); [k.box(X - .006, D.PAR + .03, z - .025, X + .006, D.RAIL - .02, z + .025, 'rail', r=.002, lm=0) for z in np.linspace(z0 + .06, z1 - .06, n + 1)]
    if wires: [k.cyl((X - .05, D.PAR + .03, z), (X - .05, D.BC, z), .0016, 'steel', n=3, caps=False) for z in np.arange(z0 + .05, z1, .072)]
def slab(k, z0, z1, wall, parapet=None):
    X0, X1 = D.BO, -.12
    with k.light(50):
        floor(k, (X0, z0, X1, z1), 'terrac', y=D.BF, uv0=(0, 0)); ceil(k, (X0 - .15, z0, X1, z1), 'ceilw', D.BC)
        if parapet: k.quad((X0, D.BF, z1), (X0, D.BF, z0), (X0, D.PAR, z0), (X0, D.PAR, z1), 'parapet', uv=[[0, 0], [1, 0], [1, 1], [0, 1]])
        else: face(k, 'E', X0, z0, z1, 'outw', y0=D.BF, y1=D.PAR)
        face(k, 'W', X0 - .15, z0, z1, 'outw', y0=-.35, y1=D.PAR); k.box(X0 - .15, D.BC, z0, X0 - .10, D.BC + .35, z1, 'outw', lm=20)
    k.solid((X0 - .16, 0, z0), (X0, 2.6, z1))
def garden(k, ph):
    """before the living room"""
    z0, z1 = D.BL; X0, X1 = D.BO, -.12; new = ph != 'trong'; g = D.GL; rng = np.random.default_rng(12); wl = 'green' if new else 'wallw'
    slab(k, z0, z1, wl, new); rail(k, z0 + .02, 8.32)
    with k.light(60):
        face(k, 'W', X1, z0, z1, wl, [(g[0], g[1], 0, g[3])], y0=D.BF, y1=D.BC) if 0 else None; k.panel((X1, D.BF, z0), (0, 0, 1), (0, 1, 0), z1 - z0, D.BC - D.BF, wl, [(g[0] - z0, 0, g[1] - z0, g[3] - D.BF)]); face(k, 'S', z0, X0 - .15, X1, wl, y0=D.BF, y1=D.BC)
        M_ = D.MUR
        if new: k.quad((X1 + .10, D.BF, z1), (X0, D.BF, z1), (X0, M_, z1), (X1 + .10, M_, z1), 'mural', uv=[[0, 0], [1, 0], [1, 1], [0, 1]]); face(k, 'N', z1, X0, 0, wl, y0=M_, y1=D.BC); k.quad((X1 - .012, D.BF, g[1] + .03), (X1 - .012, D.BF, z1), (X1 - .012, M_, z1), (X1 - .012, M_, g[1] + .03), 'muralside', uv=[[.5, 0], [1, 0], [1, 1], [.5, 1]]); k.quad((X0 + .001, D.BF, z1), (X0 + .001, D.BF, 8.32), (X0 + .001, M_, 8.32), (X0 + .001, M_, z1), 'muralside', uv=[[0, 0], [.5, 0], [.5, 1], [0, 1]]); face(k, 'E', X0, 8.32, z1, wl, y0=M_, y1=D.BC)
        else: face(k, 'N', z1, X0, 0, 'oldslate', y0=D.BF, y1=2.3); face(k, 'N', z1, X0, 0, wl, y0=2.3, y1=D.BC); k.panel((X1 - .012, D.BF, g[1] + .03), (0, 0, 1), (0, 1, 0), z1 - g[1] - .03, 2.33, 'oldslate'); face(k, 'E', X0, 8.32, z1, 'oldslate', y0=D.BF, y1=2.3); face(k, 'E', X0, 8.32, z1, wl, y0=2.3, y1=D.BC)
        k.box(X0 - .15, -.35, 8.32, X0, D.BC + .35, z1 + .15, 'wallw', lm=30, skip='X'); k.box(X0 - .15, -.35, z1, X1, D.BC + .35, z1 + .15, 'outw', lm=20, skip='zX')
    # the kerb of the bed: dark split tiles in a curve from the glass to the parapet
    K_ = [(-.13, 8.12), (-.20, 7.80), (-.27, 7.40), (-.36, 7.02), (-.50, 6.66), (-.70, 6.36), (-.92, 6.12), (-1.12, 5.80), (-1.22, 5.45), (-1.29, 5.15)]; t = np.linspace(0, 9, 46); C = np.stack([np.interp(t, range(10), [p[i] for p in K_]) for i in (0, 1)], 1); C = np.stack([np.convolve(np.pad(C[:, i], 3, mode='edge'), np.ones(7) / 7, 'valid') for i in (0, 1)], 1); d = nrm(np.gradient(C, axis=0)); nn = np.stack([-d[:, 1], d[:, 0]], 1); h = .20; In, Ou = C + nn * -.0, C + nn * .10
    for A, s in ((In, -1), (Ou, 1)): P = np.array([np.c_[A[:, 0], np.full(len(A), y), A[:, 1]] for y in (D.BF, h)]); N = np.tile(np.c_[nn[:, 0] * s, 0 * nn[:, 0], nn[:, 1] * s], (2, 1, 1)); k.ring(P if s < 0 else P, N, 'kerb', closed=False, lm=50, flip=s < 0) 
    P = np.array([np.c_[A[:, 0], np.full(len(A), h), A[:, 1]] for A in (In, Ou)]); k.ring(P, np.tile([0, 1., 0], (2, len(C), 1)), 'kerb', closed=False, lm=50, flip=False)
    ed = 1 if (Ou[20][0] < In[20][0]) else 0; E_ = Ou if ed else In; soil = [tuple(p) for p in E_] + [(X0, 8.70), (-.13, 8.70)]; k.extrude(soil, D.BF, .13, 'soil', lm=30); k.solid((-.9, 0, 6.6), (X1 - .15, .3, 8.7)) if 0 else None; k.solid((X0, 0, 6.3), (-.55, .4, 8.7)); k.solid((X0, 0, 5.3), (-1.05, .4, 6.3))
    with k.at(-.12, 2.18, 7.62, ry=-90):                                              # the air conditioner's outer half on its bracket, the white hose
        k.box(-.40, 0, .04, .40, .54, .32, 'pl#d9d8d0', r=.01, lm=40); [k.box(-.36, .05 + i * .038, .32, .16, .062 + i * .038, .326, 'pl#b9b8ae', lm=0) for i in range(12)]; [k.box(s * .3 - .015, -.03, 0, s * .3 + .015, 0, .36, 'pl#8a8a84', lm=0) for s in (-1, 1)]
    k.tube([(-.16, 2.2, 8.16), (-.17, 1.9, 8.18), (-.15, 1.2, 8.17), (-.16, .4, 8.18), (-.17, .25, 8.20), (-.30, .23, 8.24)], .018, 'pl#e6e4dc', n=8)
    if ph == 'trong':                                                                 # three ledges with gravel, a rockery in the basin
        for y, w in ((.98, .84), (1.42, .72), (1.86, .56)): cx = -.68; n = 12; k.extrude([(cx - w / 2, z1), (cx + w / 2, z1)] + [(cx + w / 2 * math.cos(a), z1 - .24 * math.sin(a)) for a in np.linspace(0, math.pi, n + 1)], y - .13, y, 'kerb', lm=40, bottom=True); k.extrude([(cx - w / 2 + .04, z1)] + [(cx - w / 2 * .9 * math.cos(a), z1 - .20 * math.sin(a)) for a in np.linspace(0, math.pi, n + 1)], y, y + .012, 'soil', lm=0)
        for x, z, h_, r, s in ((-.30, 8.38, .92, .10, 1), (-.40, 8.44, .52, .10, 2), (-1.05, 8.40, .74, .12, 3), (-.90, 8.28, .40, .13, 4), (-.66, 8.42, .24, .22, 5), (-1.10, 8.02, .36, .13, 6), (-.98, 8.18, .22, .16, 7)):      # pale craggy stones, hollowed by water
            q = np.random.default_rng(s); f = q.uniform(0, 6, 6)
            def crag(u, v):
                a = -u * 6.283; b = 1 + .20 * np.sin(3 * a + f[0] + v * 5) + .16 * np.sin(7 * a + f[1] - v * 11) + .12 * np.sin(13 * a + f[2] + v * 23) + .20 * np.sin(v * 17 + f[3]) * np.sin(2 * a + f[4]); R_ = r * (1.12 - .80 * v ** 1.3) * np.clip(b, .30, 2); lean = .05 * np.sin(v * 4 + f[5]); return np.array([x + lean + R_ * np.cos(a), .09 + h_ * v * (1 + .05 * np.sin(5 * a + f[2])), z + R_ * np.sin(a)])
            k.sheet(crag, 44, 26, 'crag', lm=0)
        return
    if ph == 'n23':
        [blades(k, x, .13, z, 9, .5, .05, '6a6a3a', rng, droop=1.3) for x, z in ((-.9, 7.9), (-.6, 8.2))]; put(k, lambda: k.ball(0, .12, 0, .20, 'soil#cfc8ba', 14, 9, sy=.8), -.55, .06, 7.45); return
    # the bed's plants
    [blades(k, x, .14, z, n, L, w, c, rng, e) for x, z, n, L, w, c, e in ((-.62, 8.22, 16, .62, .055, '3f6a30', 'c8cf8a'), (-.95, 7.92, 14, .70, .060, '46743a', 'b8c878'), (-1.02, 7.10, 12, .55, .08, '2f5a34', '8ab060'), (-.70, 7.55, 12, .42, .05, '4a2f38', None), (-.98, 6.62, 11, .50, .07, '356a38', '9abf6a'))]
    [blades(k, x, .14, z, 22, L, .030, '4a7a34', rng, droop=1.35, spread=1.2) for x, z, L in ((-.35, 8.42, .60), (-1.15, 8.10, .55), (-.90, 7.30, .52), (-1.10, 6.30, .45))]
    P = [np.array([np.interp(t, range(10), [p[0] for p in K_]) - .16 - rng.uniform(0, .20), .20 + rng.uniform(0, .20), np.interp(t, range(10), [p[1] for p in K_])]) for t in rng.uniform(1.2, 7.4, 280)]; hearts(k, P, .078, ('93ad58', '86a44e', 'a4bb6c', '6c9040', '78a04e'), rng)
    # the boxes on the rail
    fl = dict(moi=(('b02a82', 'a02478', 'bc4090', '8c1f74'), .036), he14=(('c81e3a', 'd83a5a', 'c22840', 'e0607a', 'd84a78'), .030), n16=(('c23a6a', 'd86a8a', 'b82a50'), .028), n19=(('c84a7a', 'e8e0e4', 'b83a60'), .026))[ph]
    for i, z in enumerate((5.38, 6.20, 7.02, 7.84)):
        with k.at(X0 + .13, D.PAR + .04, z, ry=90): trough(k)
        [k.tube([(D.BO - .075, D.RAIL + .036, z + s * .28), (D.BO - .02, D.RAIL + .02, z + s * .28), (X0 + .02, 1.0, z + s * .28), (X0 + .04, .74, z + s * .28)], .006, 'pl#e6e4da', n=6) for s in (-1, 1)]
        n = 58 if ph == 'moi' else 46 if ph == 'he14' else 30; u, v = rng.uniform(-.40, .40, n * 3), rng.uniform(-1, 1, n * 3); y = D.PAR + .20 + (.30 if ph == 'moi' else .17) * (1 - (u / .46) ** 4) * (1 - v ** 2 * .6) * rng.uniform(.35, 1, n * 3); Q = np.stack([X0 + .14 + v * .19, y, z + u], 1); PL.cards(k, Q, nrm(np.stack([v, np.full(n * 3, .9), u], 1)), .17, 'long' if ph == 'he14' else 'broad', rng, '#ffffff', drop=.3)
        B = Q[rng.integers(0, len(Q), n)] + np.stack([rng.normal(.02, .05, n), rng.uniform(.01, .07, n), rng.normal(0, .03, n)], 1); petunia(k, B[:34], fl[1], fl[0], rng) if ph == 'moi' else bloom(k, B, fl[1], fl[0], rng, eye='f4e8c0' if ph != 'he14' else 'f6e4e0')
    if ph != 'moi':                                                                   # pots of golden pothos on chains
        for x, y, z in ((-1.02, 1.86, 5.95), (-1.05, 1.62, 6.75)):
            with k.at(x, y, z): k.lathe([(.07, 0), (.10, .12), (.105, .13), (.105, .14), (.095, .14), (1e-4, .12)], 'mt#7a6a60', 18); [k.tube([(.10 * math.cos(a), .13, .10 * math.sin(a)), (0, .62, 0)], .002, 'steel', n=4) for a in np.arange(3) * 2.09]; k.cyl((0, .62, 0), (0, D.BC - y, 0), .002, 'steel', n=4)
            P = [np.array([x, y, z]) + np.array([math.cos(a) * r, h_, math.sin(a) * r]) for a, r, h_ in zip(rng.uniform(0, 6.28, 88), rng.uniform(.03, .19, 88), rng.uniform(.08, .32, 88))]
            for j in range(4):
                a = rng.uniform(0, 6.28); L = rng.uniform(.3, .75); q = [np.array([x, y + .14, z]) + np.array([math.cos(a) * .15 * min(1, 3 * t), -.0 - L * t ** 1.2 + .05 * math.sin(3 * t), math.sin(a) * .15 * min(1, 3 * t)]) for t in np.linspace(0, 1, 8)]; k.tube(q, .0025, 'blade#6a8a3a', n=4, caps=False); P += [p + rng.normal(0, .02, 3) for p in q[1:]] + [p + rng.normal(0, .02, 3) for p in q[2:]]
            hearts(k, P, .062, ('92b044', '7fa038', 'a6c257', '668c34'), rng)
    if ph == 'moi':                                                                   # Tết: a bare tree hung with strings of lights (31/1/2014)
        x, z = -.62, 7.95; k.at; B = []
        with k.at(x, .13, z): k.lathe([(.12, 0), (.17, .22), (.18, .24), (.16, .24), (1e-4, .2)], 'mt#e2e0d8', 22)
        def twig(p, a, e, L, r, d):
            q = p + np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)]) * L; m_ = (p + q) / 2 + rng.normal(0, L * .05, 3); k.tube([tuple(p), tuple(m_), tuple(q)], [r, r * .85, r * .65], 'bark', n=5, caps=False); B.extend([m_, q])
            if d: [twig(p + (q - p) * rng.uniform(.55, 1), a + rng.uniform(-1.2, 1.2), np.clip(e + rng.uniform(-.5, .5), .1, 1.35), L * rng.uniform(.6, .85), r * .62, d - 1) for _ in range(3)]
        twig(np.array([x, .33, z]), .4, 1.45, .45, .020, 4); B = np.array([b for b in B if X0 + .02 < b[0] < -.16 and 5.2 < b[2] < 8.66]); 
        for i, c in enumerate(('fb', 'fv', 'fg')):
            P = B[i::3] + rng.normal(0, .02, B[i::3].shape); P = P[:46]
            for p in P: k.ball(*p, .008, c, 6, 4)
        for i in range(5): p = B[rng.integers(len(B))]; k.lamp('fairy', 0, tuple(p), r=.02)
        k.tube([tuple(p) for p in B[::4][np.argsort(B[::4][:, 1])]], .0014, 'mt#1f2a20', n=3, caps=False)
def working(k, ph):
    """before the dining table: washing, basins, a drying rack"""
    z0, z1 = D.BD; X0, X1 = D.BO, -.12; g = D.GD; wl = 'green' if ph != 'trong' else 'wallw'; slab(k, z0, z1, wl); rail(k, z0 + .28, z1 - .02)
    with k.light(50): k.panel((X1, D.BF, z0), (0, 0, 1), (0, 1, 0), z1 - z0, D.BC - D.BF, wl, [(g[0] - z0, 0, g[1] - z0, g[3] - D.BF)]); face(k, 'N', z1, X0 - .15, X1, wl, y0=D.BF, y1=D.BC); face(k, 'S', z0, X0, X1, wl, y0=D.BF, y1=D.BC); k.box(X0 - .15, -.35, z0 - .15, X0, D.BC + .35, z0 + .26, 'wallw', lm=30, skip='X'); k.box(X0 - .15, -.35, z0 - .15, X1, D.BC + .35, z0, 'outw', lm=20, skip='ZX')
    with k.at(-.12, 2.18, 1.4, ry=-90): k.box(-.40, 0, .04, .40, .54, .32, 'pl#d9d8d0', r=.01, lm=40); [k.box(-.36, .05 + i * .038, .32, .16, .062 + i * .038, .326, 'pl#b9b8ae', lm=0) for i in range(12)]
    if ph in ('trong', 'n23'): return
    y = D.BF
    with k.at(-.92, y, .32, ry=0): k.box(-.30, 0, -.29, .30, .88, .29, 'pl#e4e6e6', r=.02, lm=40); k.box(-.27, .88, -.26, .27, .93, .20, 'pl#c8ccd0', r=.012, lm=0); k.box(-.27, .90, -.29, .27, 1.0, -.20, 'pl#d6d9da', r=.01, lm=0); k.solid((-.3, 0, -.3), (.3, .9, .3))
    put(k, lambda: basin(k, .44, .44, .14, '2f5fa8'), -.55, y, 2.62); put(k, lambda: k.lathe([(.10, 0), (.14, .25), (.147, .25), (.147, .26), (.135, .26), (.10, .012), (1e-4, .012)], 'pl#b8323a', 20), -.62, y, 1.72)
    k.cyl((-.78, 2.35, .3), (-.78, 2.35, 3.9), .012, 'rail', n=8)
    for i, (z, c, w, h) in enumerate(((1.2, 'c8d0d8', .42, .62), (1.7, '6a8ab0', .40, .66), (2.15, 'e8e4da', .44, .60), (2.7, 'b84a5a', .38, .55), (3.15, '4a5a6a', .40, .70), (3.6, 'e8d8c0', .36, .5))): put(k, lambda: folds(k, w, h, 'cl#' + c, n=4, d=.03, seed=i + 4), -.78, 2.33 - h, z, ry=90 + 8 * (i % 3))
    with k.at(-.98, y, 3.55): k.lathe([(.14, 0), (.19, .26), (.2, .28), (.18, .28), (1e-4, .24)], 'mt#8a5a42', 20); rng = np.random.default_rng(3); blades(k, 0, .24, 0, 14, .62, .045, '46743a', rng, 'a8bf6a')
def outerskin(k, ph):
    """the house's own face beyond the rooms' walls, seen from the balconies"""
    [k.box(*q, 'outw', lm=8) for q in ((-.45, -.4, -4.05, -.30, 3.1, -.25), (-.45, -.4, 8.85, -.30, 3.1, 12.5))]
def balconies(k, ph): garden(k, ph); working(k, ph)
