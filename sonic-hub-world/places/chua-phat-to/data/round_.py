"""What stands round the court: the car park and its cars, the hedge and the house behind it, the bamboo, the side yard with its stalls and the long house hung with pots, Orange Avenue, the houses, the palms.
Where the houses stand and how high they are: OpenStreetMap; the trees' crowns, the paving: the aerial picture (USGS/NAIP); what they look like from the court: his pictures."""
import numpy as np, math, os, json
from altar import card, unit, cluster, stems, tub, drape, pleats, TEA, YORC, ROSE, YEL, LILY, ORCH
from court import bez, view, lantern6
HERE = os.path.dirname(os.path.abspath(__file__)); BAM, MASS = (0, 0, .5, 1), (.5, 0, 1, 1)
def flat(g, x0, z0, x1, z1, y, mat, lm=4): g.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], mat, uv=[[x0, -z1], [x1, -z1], [x1, -z0], [x0, -z0]], lm=lm)
def crown(g, r, c, R, n, size, mat='mass', uv=MASS, low=-.75, hollow=.62):
    """a round head of leaves: cards turned outward on an egg, thicker towards its skin"""
    c, R = np.array(c, float), np.array(R, float)
    for i in range(n):
        d = unit(r.normal(0, 1, 3)); d[1] = max(d[1], low); q = hollow + (1 - hollow) * r.random(); p = c + d * R * q; f = unit(d + r.normal(0, .45, 3)); a = unit(np.cross(f, [0, 1, 0]) + 1e-6); b = np.cross(a, f); t = r.random() * 6.283; s = size * (.75 + .5 * r.random()); card(g, p, (a * math.cos(t) + b * math.sin(t)) * s, (-a * math.sin(t) + b * math.cos(t)) * s, mat, uv)
def treeof(g, r, x, z, h, R, n=150, size=.85, trunk=.16, mat='mass'):
    g.solid([x - trunk - .1, 0, z - trunk - .1], [x + trunk + .1, 3, z + trunk + .1]); y0 = h - 2 * R * .86; g.tube([[x, 0, z], [x + .1, y0 * .6, z], [x + .05, y0 + R * .4, z]], [trunk, trunk * .8, trunk * .55], 'barkd', n=8, caps=False)
    for k in range(5): a = k * 1.26 + r.random(); g.tube([[x + .05, y0 * .8, z], [x + math.cos(a) * R * .35, y0 + R * .3, z + math.sin(a) * R * .35], [x + math.cos(a) * R * .6, y0 + R * .8, z + math.sin(a) * R * .6]], [trunk * .5, trunk * .35, .03], 'barkd', n=5, caps=False)
    crown(g, r, (x, h - R * .92, z), (R, R * .92, R), n, size, mat)
def palm(g, r, x, z, h, thick=.38, n=46, L=3.0, lean=.0):
    """a tall date palm: a rough straight trunk, a ball of fronds that hang at the outside"""
    g.solid([x - thick, 0, z - thick], [x + thick, 3, z + thick]); P = np.array([[x + lean * t * t, h * t, z + lean * .4 * t * t] for t in np.linspace(0, 1, 7)]); g.tube(P, [thick * 1.25, thick, thick * .95, thick * .92, thick * .95, thick * 1.05, thick * 1.35], 'barkp', n=10, caps=False); top = P[-1]
    for i in range(n):
        a = i * 2.39996; e = math.radians(78 - 128 * (i / n) ** .85); o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); K = L * (.85 + .25 * r.random()); s = np.linspace(0, 1, 6); y = math.sin(e) * K * s - (.55 + .25 * math.cos(e)) * K * s ** 2.2; X = math.cos(e) * K * (s - .16 * s ** 2) + .15; C = np.array([top + o * u + [0, v + .1, 0] for u, v in zip(X, y)]); W = .34 * K / 3
        for z_ in (-1, 1):
            up = unit([0, 1, 0]); g.net(np.array([C, C + q * z_ * W + up * W * .42]) if z_ > 0 else np.array([C + q * z_ * W + up * W * .42, C]), 'frond', uv=np.array([[k, .5 if (j == 0) == (z_ > 0) else (1. if z_ > 0 else 0.)] for j in (0, 1) for k in s]), lm=0)
def windowed(g, o, u, W, H, wins, wall, y0=0, frame='whitef', n=None, lm=5, lit=()):
    """a house's wall from corner o along u (seen from u × up), with windows [(u0, v0, u1, v1)]"""
    o, u = np.array(o, float), np.array(u, float); v = np.array([0, 1., 0]); n = np.cross(u, v); g.panel(o, u, v, W, H, wall, wins, lm=lm)
    for i, (a, b, c, d) in enumerate(wins):
        P = lambda s, t, k=0.: o + u * s + v * t + n * k; g.quad(P(a, b, -.06), P(c, b, -.06), P(c, d, -.06), P(a, d, -.06), 'homelit' if i in lit else 'homedark', uv=[[0, 0], [1, 0], [1, 1], [0, 1]], lm=0); f = .07
        for s0, t0, s1, t1 in ((a - f, b - f, c + f, b), (a - f, d, c + f, d + f), (a - f, b, a, d), (c, b, c + f, d), ((a + c) / 2 - .02, b, (a + c) / 2 + .02, d)): g.quad(P(s0, t0, .03), P(s1, t0, .03), P(s1, t1, .03), P(s0, t1, .03), frame, lm=0)
def house(g, r, x0, x1, z0, z1, h, wall, roof, axis=None, faces='xXzZ', lit=.35, base=.5, eave=.55):
    """a one- or two-storey house by its outline and height: walls with windows on the sides that are seen, a gabled roof"""
    x0, x1, z0, z1 = x0 + eave, x1 - eave, z0 + eave, z1 - eave; W, D = x1 - x0, z1 - z0; axis = axis or ('x' if W > D else 'z'); hw = max(2.6, h * .60) if h < 5 else h * .74
    S = dict(X=((x1, 0, z1), (0, 0, -1), D), x=((x0, 0, z0), (0, 0, 1), D), Z=((x0, 0, z1), (1, 0, 0), W), z=((x1, 0, z0), (-1, 0, 0), W))
    for f in faces:
        o, u, L = S[f]; k = max(1, int(L / 3.0)); wins = []; fl = [(.95, 2.15)] if hw < 4 else [(.95, 2.15), (3.4, 4.5)]
        for b, t in fl: wins += [((i + .5) * L / k - .62, b, (i + .5) * L / k + .62, t) for i in range(k)]
        windowed(g, o, u, L, hw, wins, wall, lit=[i for i in range(len(wins)) if r.random() < lit], lm=4)
    e = eave
    if axis == 'x':
        m = (z0 + z1) / 2; rise = h - hw; k = rise / (D / 2); ye = hw - k * e
        for s in (-1, 1): z = z0 - e if s < 0 else z1 + e; a, b, c, d = [x0 - e, ye, z], [x1 + e, ye, z], [x1 + e, h, m], [x0 - e, h, m]; Q_ = (b, a, d, c) if s < 0 else (a, b, c, d); g.quad(*Q_, roof, lm=5); g.quad(*[[p[0], p[1] - .05, p[2]] for p in Q_[::-1]], 'eave', lm=2); a2, b2 = [x0 - e, ye - .14, z], [x1 + e, ye - .14, z]; g.quad(*((b2, a2, a, b) if s < 0 else (a2, b2, b, a)), 'whitef', lm=3)
        for x, s in ((x0, -1), (x1, 1)): g.add([[x, hw, z0], [x, hw, z1], [x, h - .02, m]], [[s, 0, 0]] * 3, [[z0, hw], [z1, hw], [m, h]], [[0, 1, 2]] if s < 0 else [[1, 0, 2]], wall, [[z0, hw], [z1, hw], [m, h]], 4)
    else:
        m = (x0 + x1) / 2; rise = h - hw; k = rise / (W / 2); ye = hw - k * e
        for s in (-1, 1): x = x0 - e if s < 0 else x1 + e; a, b, c, d = [x, ye, z0 - e], [x, ye, z1 + e], [m, h, z1 + e], [m, h, z0 - e]; Q_ = (a, b, c, d) if s < 0 else (b, a, d, c); g.quad(*Q_, roof, lm=5); g.quad(*[[p[0], p[1] - .05, p[2]] for p in Q_[::-1]], 'eave', lm=2); a2, b2 = [x, ye - .14, z0 - e], [x, ye - .14, z1 + e]; g.quad(*((a2, b2, b, a) if s < 0 else (b2, a2, a, b)), 'whitef', lm=3)
        for z, s in ((z0, -1), (z1, 1)): g.add([[x0, hw, z], [x1, hw, z], [m, h - .02, z]], [[0, 0, s]] * 3, [[x0, hw], [x1, hw], [m, h]], [[1, 0, 2]] if s < 0 else [[0, 1, 2]], wall, [[x0, hw], [x1, hw], [m, h]], 4)
CARS = None
def car(g, kind, x, z, ry, colour):
    """one of the world's own cars (engine/world/cars.js, taken over once into cars.json): no maker's shape, blank plates; its nose looks to −z before it is turned"""
    global CARS; CARS = CARS or json.load(open(os.path.join(HERE, 'cars.json')))
    L, W = CARS[kind]['L'] / 2, CARS[kind]['W'] / 2; g.solid([x - W, 0, z - L], [x + W, 1.6, z + L])
    with g.at(x, 0, z, ry=ry):
        for part, mat in (('paint', 'carpaint#' + colour.lstrip('#')), ('glass', 'carglass'), ('trim', 'cartrim')):
            q = CARS[kind][part]; P, N = np.array(q['p']).reshape(-1, 3), np.array(q['n']).reshape(-1, 3); T = np.array(q['i']).reshape(-1, 3) if q['i'] else np.arange(len(P)).reshape(-1, 3); g.add(P, N, P[:, [0, 2]], T, mat)
            if part == 'trim' and q['c']: g.K[-1] = np.array(q['c']).reshape(-1, 3)
        g.quad([-1.0, .006, 2.4], [1.0, .006, 2.4], [1.0, .006, -2.4], [-1.0, .006, -2.4], 'under', lm=0)
def sign(g, x, z, ry, y=2.45, w=.30, h=.46):
    """a parking sign seen from behind: a post of punched square tube, a bare plate"""
    with g.at(x, 0, z, ry=ry): g.box(-.024, 0, -.024, .024, y, .024, 'galv', lm=0); g.box(-w / 2, y - h, .026, w / 2, y, .029, 'galvp', lm=0); [g.box(-.006, .3 + .1 * i, -.0245, .006, .312 + .1 * i, .0245, 'dark', lm=0) for i in range(int((y - .5) / .1))]
def bamboo(g, r, x, z):
    g.solid([x - .95, 0, z - .95], [x + .95, 3, z + .95])
    for i in range(44):
        a, q = r.random() * 6.283, .85 * r.random() ** .5; o = np.array([math.cos(a), 0, math.sin(a)]); H = 5.2 + 2.4 * r.random(); s = .9 + 1.5 * r.random(); P = bez([[x + o[0] * q, 0, z + o[2] * q], [x + o[0] * (q + .12 * s), H * .5, z + o[2] * (q + .12 * s)], [x + o[0] * (q + .55 * s), H * .85, z + o[2] * (q + .55 * s)], [x + o[0] * (q + 1.2 * s), H, z + o[2] * (q + 1.2 * s)]], 4); g.tube(P, np.linspace(.022, .006, len(P)), 'culm', n=5, caps=False)
        for k in range(26): t = .18 + .82 * r.random(); j = min(len(P) - 2, int(t * (len(P) - 1))); p = P[j] + (P[j + 1] - P[j]) * r.random(); q_ = a + r.normal(0, 1.1); d = np.array([math.cos(q_), 0, math.sin(q_)]); s2 = .27 + .15 * r.random(); card(g, p + d * s2 * .55 - [0, s2 * .55, 0], d * s2 * .75 * (-1) ** k + [0, .08 * r.normal(), 0], unit([.12 * r.normal(), 1, .12 * r.normal()]) * s2 * .75, 'bamboo', BAM)
def carpark(g, r):
    for x in (-12.6, -9.4, -7.75, -5.4):                                # the bays along the court's edge: a blue kerb line, blue lines between
        flat(g, x - .055, -17.8, x + .055, -11.95, .004, 'blueline', lm=0)
    flat(g, -12.65, -11.97, -5.35, -11.83, .0042, 'blueline', lm=0); [flat(g, -9.4, -17.4 + 1.0 * k, -7.75, -17.3 + 1.0 * k, .004, 'blueline', lm=0) for k in range(5)]
    for i in range(8): flat(g, -25.6 + 2.72 * i - .05, -28.2, -25.6 + 2.72 * i + .05, -23.4, .004, 'whiteline', lm=0)
    import sedan
    for x, z, c in ((-10.95, -16.6, '#5d6f82'), (-6.62, -14.40, '#e9eaea')): sedan.build(g, x, z, 180, c); g.solid([x - .94, 0, z - 2.46], [x + .94, 1.6, z + 2.46])
    for x, k, c, ry in ((-21.6, 'compact', '#8d9094', 0), (-18.85, 'sedan', '#24282c', 0), (-16.1, 'sedan', '#1c3a2c', 0), (-13.4, 'suv', '#1a1c20', 0), (-10.7, 'compact', '#a9adb0', 180), (-7.95, 'suv', '#d8d9d8', 0)): car(g, k, x, -25.7, ry, c)
    car(g, 'minivan', -30.5, -25.7, 0, '#6a2a2c'); car(g, 'sedan', -36, -25.6, 180, '#b9bcc0')
    sign(g, -11.95, -12.95, 0); sign(g, -4.85, -12.9, 8); sign(g, -6.8, -11.1, 84); bamboo(g, r, -2.9, -14.0)
    g.solid([-46, 0, -30.4], [-1.7, 2, -28.4]); g.box(-24.2, 0, -30.3, -5.0, 1.75, -28.7, 'hedge', lm=6)               # the hedge: a clipped body with leaves on it
    for i in range(330): x = -24.2 + 19.2 * r.random(); t = r.random(); p = (x, 1.75 * t + .1, -28.68) if i % 4 else (x, 1.80, -30.2 + 1.5 * r.random()); f = np.array([0, .2, 1.]) if i % 4 else np.array([0, 1., .1]); a = unit(np.cross([0, 1, 0.1], f)); b = np.cross(f, a); card(g, p, a * .30, unit(b) * .30, 'mass', MASS)
    for x, z, h, R in ((-22.6, -30.0, 7.0, 3.1), (-12.6, -29.6, 6.6, 2.55), (-29.5, -29.4, 6.6, 3.0), (-1.9, -27.0, 8.6, 3.7), (-36.5, -31, 7.5, 3.4)): treeof(g, r, x, z, h, R, n=250, size=.62)
    # the house beyond the hedge: pale yellow boards, white window frames, a grey roof with a porch gable
    house(g, r, -20.6, -6.0, -45.4, -33.6, 4.7, 'boards', 'shingle', axis='x', faces='ZX', lit=.5); g.box(-15.2, 0, -34.6, -10.6, 2.75, -33.0, 'boards', lm=4, skip='yz'); m = -12.9; [g.quad(*q, 'shingle', lm=4) for q in (([-15.7, 2.70, -32.6], [m, 3.75, -32.6], [m, 3.75, -38], [-15.7, 2.70, -38]), ([m, 3.75, -32.6], [-10.1, 2.70, -32.6], [-10.1, 2.70, -38], [m, 3.75, -38]))]; g.add([[-15.2, 2.72, -33.0], [-10.6, 2.72, -33.0], [m, 3.70, -33.0]], [[0, 0, 1]] * 3, [[0, 0], [4, 0], [2, 1]], [[0, 1, 2]], 'boards', [[0, 0], [4.6, 0], [2.3, 1]], 4)
    windowed(g, [-15.2, 0, -32.995], [1, 0, 0], 4.6, 2.7, [(.5, .9, 1.9, 2.1), (2.7, .9, 4.1, 2.1)], 'boards', lit=(0,)); house(g, r, -30.4, -22.2, -35.4, -30.4, 2.9, 'boardsg', 'shingle', faces='ZX', lit=0)
def avenue(g, r):
    """Orange Avenue and what stands along it and beyond"""
    flat(g, -90, -90, 95, 90, -.045, 'yard', lm=1.2); flat(g, 2.35, -88, 14.1, 88, -.02, 'asphalt', lm=5); flat(g, -90, 27.0, 2.35, 34.2, -.02, 'asphalt', lm=2); flat(g, 14.1, 12.6, 92, 20.6, -.02, 'asphalt', lm=2.5); flat(g, 14.1, -36.2, 92, -31.6, -.03, 'asphalt', lm=2)
    for z0, z1 in ((-88, -28.4), (-17.2, 27.0), (34.2, 88)): flat(g, -1.7, z0, .55, z1, .0, 'concrete', lm=5); g.box(2.18, -.05, z0, 2.36, .01, z1, 'kerb', lm=3); flat(g, .55, z0, 2.18, z1, -.004, 'soil2', lm=4)
    flat(g, -5.35, -17.2, -1.7, 26.4, -.002, 'soil2', lm=5); flat(g, -4.9, -13.2, -1.7, -8.6, .002, 'slate', lm=8); flat(g, -5.4, -8.3, -1.7, -5.0, .002, 'slate', lm=8)
    for z0, z1 in ((-88, -36.2), (-31.6, 12.6), (20.6, 88)): g.box(14.1, -.05, z0, 14.28, .01, z1, 'kerb', lm=3); flat(g, 14.28, z0, 15.7, z1, -.004, 'soil2', lm=3); flat(g, 15.7, z0, 17.2, z1, .0, 'concrete', lm=3)
    [flat(g, 8.17, z, 8.27, z + 3, -.012, 'yellowline', lm=0) for z in np.arange(-86, 86, 9.)]
    # the houses, by the map: outline, height; the ones across the avenue with the colours of 9091
    H = [(17.7, 30.2, -19.0, 2.3, 4.0, 'boardsg', 'shingled', 'z', 'xzZ', .45), (18.8, 30.8, -70.7, -38.4, 4.4, 'boardsb', 'shingled', 'z', 'xzZ', .35), (18.0, 31.0, 28.7, 47.3, 3.7, 'boards', 'shingle', 'z', 'xz', .35), (32.0, 41.8, -17.2, 2.0, 4.0, 'boards', 'shingle', 'z', 'xZ', .3), (30.8, 43.8, -70.8, -43.9, 6.3, 'plasterw', 'shingle', 'z', 'xZ', .3), (31.9, 43.1, 28.8, 46.4, 3.6, 'plasterw', 'shingled', 'z', 'z', .3), (44.7, 58, -17.5, 2.1, 4.3, 'plasterw', 'shingled', 'z', 'Z', .2), (59.3, 71.2, -74.6, -36.8, 6.3, 'plasterw', 'shingle', 'z', 'xZ', .3), (22.8, 30.5, -31.9, -24.2, 2.9, 'boardsg', 'shingled', 'x', 'xZz', 0),
        (34.9, 42.4, -31.8, -24.1, 3.1, 'boards', 'shingle', 'x', 'Z', 0), (-18.1, -1.7, 34.6, 45.2, 3.3, 'plasterw', 'shingle', 'x', 'zX', .3), (-18.0, -1.6, 15.2, 26.3, 3.2, 'plastert', 'roofw', 'x', 'zXZ', .2), (-30.5, -20.5, 15.4, 26.0, 3.1, 'plastert', 'shingleb', 'x', 'z', 0), (-41.7, -31.5, 15.4, 24.6, 3.2, 'plasterw', 'roofw', 'x', 'z', 0), (-44.4, -31.2, -44.9, -39.2, 3.4, 'plasterw', 'shingle', 'x', 'Z', .3), (-18.9, -1.0, -76.4, -61.6, 6.1, 'plasterw', 'shingled', 'x', 'ZX', .3), (-44.1, -30.8, -74.6, -48.3, 3.6, 'plasterw', 'shingle', 'z', 'Z', .3), (18.1, 30.7, 48.1, 59.2, 4.0, 'boardsb', 'shingle', 'z', 'x', .3), (-65.2, -55.2, 6.7, 24.6, 4.0, 'plasterw', 'shingle', 'z', 'X', 0), (-70.3, -59.2, -16.3, -3.3, 3.6, 'plastert', 'shingle', 'z', 'X', .2), (45, 57, 28.7, 45.9, 3.6, 'boards', 'shingle', 'z', 'z', .2)]
    for x0, x1, z0, z1, h, w, f, ax, fc, l in H: house(g, r, x0, x1, z0, z1, h, w, f, ax, fc, l)
    g.box(21, .0, 1.9, 27, 2.3, 4.2, 'boardsg', lm=3, skip='y'); g.box(20.6, 2.3, 1.7, 27.4, 2.42, 4.6, 'shingled', lm=3)
    for x, z, h, R in ((3.0, .6, 8.4, 3.7), (1.3, 11.4, 8.0, 3.6), (4.6, -39, 8.5, 4.0), (16.0, 24, 7.5, 3.2), (24, 25, 9.0, 5.0), (33, 24, 9, 4.6), (15.8, -29.5, 6.0, 2.2), (29.5, 5.5, 6.2, 2.6), (13.5, 40, 8, 3.8), (-3.0, 30.0, 6.0, 2.4), (-26.5, 5.6, 5.0, 2.4), (-32.5, 5.4, 5.4, 2.8), (50, 24.5, 8, 4.0), (45, -26, 8, 3.8), (62, -24, 9, 4.2), (-50, -30, 9, 4.4), (-60, -26, 8, 4.0)): treeof(g, r, x, z, h, R, n=int(46 * R), size=.80 if R < 4.2 else 1.05)
    for x, z, h, t in ((1.45, -16.2, 10.5, .42), (1.5, -9.1, 10.8, .44), (15.2, -23.0, 11.5, .42), (15.1, -9.6, 11.8, .42), (15.3, 6.5, 12.0, .40), (29.8, 10.6, 12.5, .40), (1.4, -52, 12, .4), (15.2, -45, 12, .4), (15.2, -64, 12.5, .4), (1.5, 44, 12, .4), (45, 10.6, 12, .38), (-56, 30, 12, .38), (60, 11, 13, .36)): palm(g, r, x, z, h, t, n=54 if abs(x) < 17 and abs(z) < 30 else 34, L=3.1)
    for x, z in ((1.75, -4.4), (15.0, -34.0), (1.75, 34.8), (15.0, 24.5), (1.75, -58)): g.cyl([x, 0, z], [x, 10.2, z], .14, 'pole', r1=.10, n=8); g.box(x - 1.1, 9.3, z - .05, x + 1.1, 9.42, z + .05, 'pole', lm=0)
    for x, Z in ((1.75, (-58, -4.4, 34.8)), (15.0, (-34., 24.5))):
        for a, b in zip(Z[:-1], Z[1:]):
            for dx in (-1.0, -.4, .5, 1.0): t = np.linspace(0, 1, 9); g.tube([[x + dx, 9.45 - 1.1 * 4 * q * (1 - q) * .5, a + (b - a) * q] for q in t], .012, 'dark', n=3, caps=False)
    for x, z, ry, k, c in ((12.9, -2.6, 0, 'suv', '#c9cccd'), (12.9, 4.8, 0, 'compact', '#30363c'), (3.55, 18.5, 180, 'sedan', '#7a7f84'), (12.9, -27, 0, 'sedan', '#8a2a26'), (3.5, -33, 180, 'suv', '#e4e4e2'), (12.9, 30, 0, 'minivan', '#4a5560')): car(g, k, x, z, ry, c)
def pot(g, x, y, z, r, k, c, R=.115):
    """a hanging pot on its hook under the eave: k says what grows in it"""
    with g.at(x, y, z): g.disc(R * .72, -.16, 'plain#' + c.lstrip('#'), n=12, up=False); g.lathe([(R * .72, -.16), (R * .95, .0), (R, .02), (R * .9, .02)], 'plain#' + c.lstrip('#'), n=12, lm=0); [g.cyl([R * math.cos(a), .02, R * math.sin(a)], [0, .30, 0], .0018, 'steel', n=3, caps=False) for a in (0, 2.09, 4.19)]
    p = np.array([x, y, z])
    if k == 0: stems(g, x, y, z, 12, .34, .8, r, 'blade', [(0, 0, 1, .5)], .020, cards=1, stalk=None, both=False)
    elif k == 1: cluster(g, p + [0, .10, 0], 10, .16, r, 'tea', TEA, (.20, .20), look=(0, 1, -1))
    elif k == 2: stems(g, x, y, z, 11, .40, 1.3, r, 'blade', [(0, .5, 1, 1)], .032, cards=1, stalk=None, both=False, curl=.18)
    else: cluster(g, p + [0, .16, -.05], 6, .15, r, 'bloom', ORCH, (.16, .22), look=(0, .2, -1)); stems(g, x, y, z, 7, .26, .8, r, 'blade', [(0, .5, 1, 1)], .024, cards=1, stalk=None, both=False)
def longhouse(g, r):
    """the long low house along the south side (9030): tan plaster, a red board under the eave with hooks, pots of orchids hung from it, windows with white frames, a cooler in one of them"""
    Z = 7.62; X0, X1 = -19.1, -3.1; W = X1 - X0; wins = [(.55, 1.12, 2.45, 2.28), (5.2, 1.0, 6.8, 2.2), (9.6, 1.0, 11.4, 2.2)]                   # (measured from its west end: u runs west)
    U = lambda x: X1 - x; hs = [(U(X0 + c), b, U(X0 + a), d) for a, b, c, d in wins]; windowed(g, [X1, 0, Z], [-1, 0, 0], W, 2.62, [(-(0) + q[0], q[1], q[2], q[3]) for q in hs], 'plastert', lm=22, lit=(1,)); windowed(g, [X1, 0, 13.9], [0, 0, -1], 6.28, 2.62, [(2.0, .95, 4.2, 2.1)], 'plastert', lm=8); g.quad([X0, 0, Z], [X0, 0, 13.9], [X0, 2.62, 13.9], [X0, 2.62, Z], 'plastert', lm=8)
    e = .62; g.quad([X1 + e, 2.52, Z - e], [X0 - e * .5, 2.52, Z - e], [X0 - e * .5, 2.76, Z - e], [X1 + e, 2.76, Z - e], 'redboard', lm=12); g.quad([X0 - .3, 2.53, Z - e], [X1 + e, 2.53, Z - e], [X1 + e, 2.60, Z], [X0 - .3, 2.60, Z], 'eave', lm=8); g.quad([X1 + e, 2.76, Z - e], [X0 - .3, 2.76, Z - e], [X0 - .3, 4.05, 10.75], [X1 + e, 4.05, 10.75], 'shingleb', lm=8); g.quad([X0 - .3, 2.76, 14.5], [X1 + e, 2.76, 14.5], [X1 + e, 4.05, 10.75], [X0 - .3, 4.05, 10.75], 'shingleb', lm=4)
    [g.quad([X1 + e, 2.72, a], [X1, 2.72, a], [X1, 4.01, 10.75], [X1 + e, 4.01, 10.75], 'eave', two=True, lm=3) for a in (Z - e, 14.5)]
    g.quad([X1 + e, 2.52, 14.5], [X1 + e, 2.52, Z - e], [X1 + e, 2.76, Z - e], [X1 + e, 2.76, 14.5], 'redboard', lm=5); G5 = [[X1, 2.62, 13.9], [X1, 2.62, Z], [X1, 2.95, Z], [X1, 4.03, 10.75], [X1, 2.95, 13.9]]; g.add(G5, [[1, 0, 0]] * 5, [[p[2], p[1]] for p in G5], [[0, 1, 2], [0, 2, 3], [0, 3, 4]], 'plastert', [[p[2], p[1]] for p in G5], 5)
    house(g, r, -47.0, -19.6, 6.8, 14.6, 4.4, 'plastert', 'shingleb', axis='x', faces='zX', lit=.2, eave=.45)
    g.box(-18.55, 1.16, Z - .34, -17.98, 1.52, Z + .02, 'cooler', r=.012, lm=20); [g.box(-18.50, 1.20 + .034 * i, Z - .346, -18.10, 1.212 + .034 * i, Z - .338, 'dark', lm=0) for i in range(9)]           # the cooler under the window's west half
    g.solid([-19.2, 0, Z - .64], [-12.1, 3, 14]); g.solid([-19.2, 0, Z - .02], [-3, 3, 14]); g.solid([-47, 0, 6.8], [-19.1, 3, 14.6]); g.box(-19.0, 0, Z - .62, -12.2, .34, Z - .50, 'brick', lm=12); g.box(-12.32, 0, Z - .62, -12.2, .34, Z, 'brick', lm=8); g.quad([-19.0, .30, Z], [-12.3, .30, Z], [-12.3, .30, Z - .5], [-19.0, .30, Z - .5], 'soil', lm=4)
    for i in range(24): x = -18.9 + 6.5 * r.random(); k = i % 3; stems(g, x, .30, Z - .27, 9, .55 + .5 * r.random(), .8, r, 'blade' if k else 'tea', [(0, .5, 1, 1)] if k == 1 else [(0, 0, 1, .5)] if k else TEA, .05 if k else .14, cards=1 if k else 2, stalk=None if k else 'twig', both=False, curl=.10)
    for i in range(9): a = i * .70; o = np.array([math.cos(a) * .8, 0, -abs(math.sin(a)) * .5 - .1]); g.net(np.array([[np.array([-17.35, .32, Z - .30]) + o * (.06 + .42 * t) + unit(np.cross(o, [0, 1, 0])) * w * .085 * math.sin(math.pi * min(1, t * .85 + .12)) + [0, .95 * t - .22 * t * t, 0] for w in (-1, 0, 1)] for t in np.linspace(0, 1, 7)]), 'birdnest', lm=0, two=True)
    C = ['#a8462c', '#b85a38', '#8c3a26', '#2a2c2a', '#b8603c', '#5c2c20', '#2f4a30']
    for i in range(34): x = -18.95 + .43 * i + r.normal(0, .05); top = 2.50 if x < -3.2 else 2.5; y = (2.12, 1.96, 2.18, 1.62)[i % 4] + r.normal(0, .04); z = Z - .52 - .06 * (i % 2); pot(g, x, y, z, r, int(r.integers(4)), C[int(r.integers(7))]); g.cyl([x, y + .30, z], [x, top + .06, z], .0016, 'steel', n=3, caps=False)
    with g.at(-17.55, 1.95, Z - .55): [g.tube([[.02 * math.cos(a), .10, .02 * math.sin(a)], [.11 * math.cos(a), .06, .11 * math.sin(a)], [.13 * math.cos(a), -.12 - .1 * (i % 3), .13 * math.sin(a)], [.09 * math.cos(a), -.34 - .16 * (i % 4) * .5, .09 * math.sin(a)]], [.006, .010, .008, .002], 'airplant', n=4, caps=False) for i, a in enumerate(np.arange(30) * .618)]
def stalls(g, r):
    """the stalls of that afternoon in the side yard: tables with cloths, a cone of red and white balls, clay stoves over charcoal in zinc buckets with the rice-paper cakes on them"""
    Z = 5.35
    def table(x, z, w, d, top, cloth, seed, ry=0):
        g.solid([x - w / 2, 0, z - d / 2], [x + w / 2, 1, z + d / 2])
        with g.at(x, 0, z, ry=ry): g.box(-w / 2, .70, -d / 2, w / 2, .735, d / 2, top, lm=14); (drape(g, [(w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2), (-w / 2, d / 2)], .05, .738, cloth, folds=2.6, amp=.020, seed=seed, lm=20), g.quad([-w / 2, .739, d / 2], [w / 2, .739, d / 2], [w / 2, .739, -d / 2], [-w / 2, .739, -d / 2], cloth, lm=18)) if cloth else [g.cyl([sx * (w / 2 - .14), 0, sz * (d / 2 - .1)], [sx * (w / 2 - .14), .70, sz * (d / 2 - .1)], .014, 'steel', n=6) for sx in (-1, 1) for sz in (-1, 1)]
    table(-16.05, Z, 1.55, .78, 'tabletop', 'damask', 3); table(-14.25, Z + .1, 1.5, .78, 'tabletop', 'redcloth', 5); table(-18.35, Z + .25, 1.35, .80, 'tabletop', None, 7); table(-12.3, Z + .15, 1.7, .78, 'tabletop', 'yellow', 9); table(-10.2, Z + .2, 1.6, .78, 'tabletop', 'redcloth', 11)
    for k in range(13):                                                    # the cone of balls
        R = .135 * (1 - k / 13.5); n = max(1, int(6.283 * R / .040)); [g.ball(-15.62 + R * math.cos(a * 6.283 / n + k), .76 + .034 * k, Z - .02 + R * math.sin(a * 6.283 / n + k), .021, 'ballr' if (a + k) % 2 else 'ballw', n=7, m=5) for a in range(n)]
    for i, (dx, dz) in enumerate(((-.36, -.12), (.12, .14), (.42, -.16))):
        with g.at(-18.35 + dx, .735, Z + .25 + dz): g.lathe([(.115, 0), (.150, .19), (.156, .195), (.150, .20)], 'zinc', n=18, lm=0); g.lathe([(.125, .19), (.168, .225), (.172, .275), (.150, .275), (.130, .24)], 'clay', n=18, lm=0); g.disc(.13, .235, 'embers', n=14); [g.cyl([-.17, .285, y], [.17, .285, y], .0016, 'steel', n=3, caps=False) for y in np.linspace(-.15, .15, 11)]; [g.cyl([y, .287, -.17], [y, .287, .17], .0016, 'steel', n=3, caps=False) for y in np.linspace(-.15, .15, 11)]; g.disc(.115, .295, 'foil', n=18); g.disc(.100, .300, 'cake', n=16); [g.disc(.018, .302, 'cakeg', n=5) if False else g.ball(.07 * math.cos(a), .301, .07 * math.sin(a) * .8, .014, 'cakeg' if j % 3 else 'cakep', n=5, m=3, sy=.4) for j, a in enumerate(np.arange(11) * 2.4)]
    for x in (-14.6, -14.2, -13.9): g.box(x - .10, .739, Z - .02, x + .10, .86, Z + .22, 'giftbox', r=.004, lm=0)
    for i in range(7): g.lathe if False else None; x = -12.8 + .17 * i; [g.lathe([(.030, 0), (.038, .115)], 'cup', n=10, lm=0) for _ in ()]; 
    for i in range(12):
        with g.at(-12.95 + .11 * (i % 6), .739, Z + .02 + .12 * (i // 6)): g.lathe([(.031, .0), (.039, .118)], 'cup', n=11, lm=0); g.lathe([(.0305, .006), (.0375, .100)], 'juice', n=11, lm=0); g.disc(.0375, .100, 'juice', n=11)
    with g.tinted('#f0b060'):
        for i in range(22): x, z = -19 + 13 * r.random(), 1.2 + 4.6 * r.random(); a = r.random() * 6.283; d = np.array([math.cos(a), 0, math.sin(a)]); card(g, (x, .014, z), d * .075, np.array([d[2], .12, -d[0]]) * .030, 'dryleaf', (0, .5, 1, 1))            # fallen leaves
def maitree(g, r):
    """the yellow blossoms by the temple's south corner (9041-9048): boughs from a blue-and-white jar, over a yellow rail, red envelopes on them"""
    x, z = -13.35, .55; rail = lambda a, b, y: g.cyl([a[0], y, a[1]], [b[0], y, b[1]], .024, 'yellowp', n=8)
    g.solid([x - .8, 0, z - .8], [x + .8, 1.4, z + .75]); g.solid([-15.7, 0, 1.2], [-11.5, 1.1, 1.5]); g.solid([-11.75, 0, -.5], [-11.45, 1.1, 1.45]); g.solid([-16, 0, -5.65], [-14.3, 1.8, -.85]); g.solid([-26.6, 0, 0], [-23.8, 1.4, 2.0])
    with g.at(x, 0, z): g.lathe([(.20, 0), (.26, .12), (.29, .30), (.25, .42), (.28, .46), (.26, .46), (.23, .42)], 'bluewhite', n=22, lm=0); g.disc(.23, .41, 'soil', n=18)
    tips = []
    for i in range(34):                                                    # limbs that bend, side shoots along them, blossoms on both
        a = r.random() * 6.283; e = .20 + .95 * r.random() ** .8; H = 1.55 + 1.05 * r.random(); o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); w = r.normal(0, .07, 2); P = [np.array([x, .42, z]) + o * e * H * t * (.45 + .45 * t) + q * (w[0] * math.sin(t * 5) + w[1] * math.sin(t * 9)) + [0, H * t * (1.04 - .30 * e * t * t), 0] for t in np.linspace(0, 1, 8)]; g.tube(P, [.012, .010, .0085, .007, .0055, .0045, .0035, .0025], 'twig', n=4, caps=False)
        for k in range(13):
            t = .20 + .80 * (k + r.random()) / 13; j = min(6, int(t * 7)); p = P[j] + (P[j + 1] - P[j]) * (t * 7 - j); d = unit(unit(P[j + 1] - P[j]) * .7 + r.normal(0, .55, 3) + [0, .10, 0]); L = .16 + .26 * r.random(); W = [p, p + d * L * .55 + [0, .02, 0], p + d * L]; g.tube(W, [.0032, .0024, .0014], 'twig', n=3, caps=False); tips.append(W[2]); s = unit(np.cross(d, r.normal(0, 1, 3)))
            card(g, p + d * L * .55, d * L * .62, s * L * .20, 'yellow3', YEL[k % 2]); card(g, p + d * L * .60, d * L * .62, unit(np.cross(d, s)) * L * .20, 'yellow3', YEL[(k + 1) % 2])
    for i in range(16): p = tips[int(r.integers(len(tips)))]; b = r.random() * 6.283; g.quad(*[p + np.array([math.cos(b) * u, v - .075, math.sin(b) * u]) for u, v in ((-.034, -.058), (.034, -.058), (.034, .058), (-.034, .058))], 'envelope', two=True, lm=0) if p[1] > .8 else None
    for a, b in (((-15.6, 1.35), (-11.6, 1.35)), ((-11.6, 1.35), (-11.6, -.45))):
        for y in (.42, .98): rail(a, b, y)
        for p in (a, b, tuple((np.array(a) + np.array(b)) / 2)): g.cyl([p[0], 0, p[1]], [p[0], 1.0, p[1]], .026, 'yellowp', n=8)
    for y in (.35, .70, 1.05): rail((-16.8, -.30), (-23.6, -.30), y)      # the rail before the south windows, creepers with yellow flowers on it (9032)
    for x_ in np.linspace(-16.8, -23.6, 6): g.cyl([x_, 0, -.30], [x_, 1.07, -.30], .024, 'yellowp', n=8)
    for i in range(15):
        x_ = -16.9 - 6.6 * i / 14 + r.normal(0, .1); H = .9 + 1.3 * r.random(); P = [np.array([x_ + .16 * math.sin(k * 5 + i), H * k, -.42 + .08 * math.cos(k * 7 + i)]) for k in np.linspace(0, 1, 9)]; g.tube(P, .0045, 'twig', n=3, caps=False)
        for j in range(1, 9): cluster(g, P[j], 3, .10, r, 'tea', TEA, (.15, .15), look=(r.normal(), .4, 1.2)); [card(g, P[j] + r.normal(0, .07, 3), unit(r.normal(0, 1, 3)) * .13, unit(r.normal(0, 1, 3)) * .042, 'yellow3', YEL[(j + q) % 2]) for q in range(2 if j > 3 else 0)]
    g.solid([-23.8, 0, -.75], [-16.6, 1.1, -.18])
    # the raised way along the temple's front to the doors, its yellow rails
    x1 = -14.42; g.box(-15.99, 0, -5.55, x1, .58, -.95, 'slab', lm=14, skip='y'); X = x1 + .0
    for y in (.80, 1.10, 1.38, 1.62): g.cyl([X, y, -5.45], [X, y, -1.0], .021, 'yellowp', n=8); g.cyl([X, y, -1.0], [-15.9, y, -1.0], .021, 'yellowp', n=8)
    for z_ in (-5.45, -4.0, -2.5, -1.0): g.cyl([X, .55, z_], [X, 1.64, z_], .024, 'yellowp', n=8)
    for x_, z_, h in ((-24.9, .9, 2.9), (-26.1, .5, 2.3), (-24.2, 1.6, 2.0)):                                   # the feathery palms by the corner
        for i in range(15): a = i * 2.4; e = .25 + .75 * r.random(); o = np.array([math.cos(a), 0, math.sin(a)]); q = np.array([-o[2], 0, o[0]]); s = np.linspace(0, 1, 6); L = .95 + .35 * r.random(); C = np.array([[x_, h * .35, z_] + o * (e * L * t) + [0, h * .65 * t * (1.2 - .55 * t * (1 + e)), 0] for t in s]); [g.net(np.array([C, C + q * z2 * .22 + [0, .05, 0]]) if z2 > 0 else np.array([C + q * z2 * .22 + [0, .05, 0], C]), 'frondl', uv=np.array([[k, .5 if (j == 0) == (z2 > 0) else (1. if z2 > 0 else 0.)] for j in (0, 1) for k in s]), lm=0) for z2 in (-1, 1)]
    treeof(g, r, -20.1, 6.15, 6.3, 2.0, n=130, size=.52, trunk=.09, mat='massy')
def yardlamps(g):
    """the warm lamps under the hall's south eave that light the side yard after dark (9041-9048), one more on its north side"""
    for x, z, s in ((-16.6, -1.35, 1), (-22.0, -1.35, 1), (-28.0, -1.45, 1), (-36.0, .12, 1), (-38.0, -16.20, -1), (-24.0, -14.7, -1)):
        g.box(x - .10, 3.72, z - .07, x + .10, 3.86, z + .07, 'iron', lm=0); y = 3.71; a, b = [x - .09, y, z - .06], [0, 0, .12]; g.quad([x - .09, y, z - .06], [x + .09, y, z - .06], [x + .09, y, z + .06], [x - .09, y, z + .06], 'floodl', lm=0); f = unit([.10, -.80, .60 * s]); u = unit(np.cross(f, [0, 0, 1.])); v = np.cross(f, u) * -1; c = np.array([x, y - .03, z + .05 * s]); u, v = (u, v) if np.dot(np.cross(u, v), f) > 0 else (v, u); g.lamp('yard', 1, c - u * .08 - v * .08, u * .16, v * .16)
def northside(g, r):
    with g.at(-2.9, 0, 0): eating(g, r)
def eating(g, r):
    """the north wall of the temple's hall, where they sat to eat (9037): a folding table along the wall, chairs, a grey-blue door"""
    z = -15.97; g.box(-34.6, 1.06, z - .02, -31.4, 1.10, z, 'redline', lm=0); g.box(-36.3, 0, z - .05, -35.3, 2.15, z, 'bluedoor', lm=10); g.box(-37.2, 0, -17.0, -36.7, 3.95, z, 'stucco', lm=8)
    g.solid([-34.5, 0, z - 1.05], [-31.9, 1, z]); g.box(-34.4, .70, z - 1.0, -32.0, .74, z - .22, 'tabletop', r=.01, lm=16); [g.cyl([x, 0, y], [x, .7, y], .014, 'steel', n=6) for x in (-34.1, -32.3) for y in (z - .9, z - .32)]
    for x, ry in ((-33.8, 180), (-33.1, 176), (-32.4, 184), (-31.5, 100)):
        with g.at(x, 0, z - (1.42 if ry > 150 else .6), ry=ry - 180): g.box(-.24, .42, -.24, .24, .47, .22, 'chairs', r=.015, lm=0); g.box(-.24, .62, -.27, .24, .92, -.23, 'chairs', r=.012, lm=0); [g.tube([[sx * .26, 0, .24], [sx * .27, .64, .20], [sx * .26, .66, -.22], [sx * .24, .9, -.27]], .013, 'dark', n=6) for sx in (-1, 1)]; [g.tube([[sx * .25, 0, -.30], [sx * .25, .45, -.24]], .013, 'dark', n=6) for sx in (-1, 1)]
    for i, x in enumerate((-33.9, -33.6, -32.9)):
        with g.at(x, .74, z - .55 + .1 * (i % 2)): g.lathe([(.031, .0), (.039, .118)], 'cup', n=11, lm=0); g.lathe([(.0305, .006), (.0375, .090)], 'juice', n=11, lm=0); g.disc(.0375, .090, 'juice', n=11)
def build(g):
    r = np.random.default_rng(101); carpark(g, r); avenue(g, r); longhouse(g, r); stalls(g, r); maitree(g, r); yardlamps(g); northside(g, r)
