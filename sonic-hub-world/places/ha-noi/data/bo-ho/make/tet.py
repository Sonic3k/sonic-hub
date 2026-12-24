"""python3 tet.py out [name…] : the first days of the lunar year round the lake, 2002 (Nhâm Ngọ) and 2011 (Tân Mão), as his pictures of both have them: the country's flag at every house, small flags along the bridge and a banner over
the street in 2002; streamers on the lamps, two banners by the bridge, balloons over the far corner of the lake and a stage by the statue in 2011. Shutters down, few on the road, a white sky: bo-ho/days.js, streets.js.
Which house had its flag out and where exactly the balloons and the stage stood are guesses."""
from flower_street import *; from temple import BRY, P0, LB, deck
from shapely.geometry import LineString, Polygon as Poly; from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../city/make'); from unpack import read, files
M.update(t_co=one('t_co', two=True), t_tet=one('t_tet', two=True), t_xuan=one('t_xuan', emi=(.10, .09, .08), flood=True))
STREETS = ('Phố Đinh Tiên Hoàng', 'Phố Lê Thái Tổ', 'Phố Hàng Khay', 'Phố Cầu Gỗ', 'Phố Hàng Dầu', 'Phố Hàng Gai', 'Phố Hàng Trống', 'Phố Hàng Thùng', 'Phố Lò Sũ', 'Phố Lý Thái Tổ', 'Phố Nguyễn Hữu Huân', 'Phố Tràng Tiền', 'Phố Hàng Đào', 'Phố Đinh Liệt', 'Phố Hàng Bè', 'Phố Bảo Khánh', 'Phố Báo Khánh', 'Phố Lương Văn Can', 'Phố Hàng Bạc')
def town():
    """(the houses, the streets by name, the lamps) out of the city's own squares"""
    S, H, W, L = {}, [], {}, []
    for f in files(HERE + '/../../../world/city', (3000, -1750, 4250, -700)): S.update(read(f))
    for (i, j), t in S.items():
        o = np.array([i * 200, j * 200]); H += [Poly(np.asarray(h, float).reshape(-1, 2) / 100 + o).buffer(0) for h in t['hp'] if len(np.asarray(h).reshape(-1, 2)) > 2]; a = 0; L += [(p[0] / 100 + o[0], p[1] / 100 + o[1]) for p, k in zip(t['sp'], t['sk']) if k[0] == 1]
        for k in range(len(t['wn'])): n = int(t['wn'][k]); q = np.asarray(t['wp'][a:a + n], float) / 100 + o; a += n; m = int(t['wi'][k]) if k < len(t['wi']) else 255; W.setdefault(t['names'][m] if m < len(t['names']) else '', []).append((q, int(t['ww'][k]) / 20))
    return H, W, L
def flag(g, x, z, a, k):
    """the flag on its pole, leaning out from a wall that faces the way a (degrees); k: how far the wind has it"""
    with g.at(x, G + .13, z, ry=a):
        A, B = np.array([0, 3.15, 0.]), np.array([0, 4.45, 1.25]); g.tube([tuple(A), tuple(B)], [.018, .014], 'p#8a5a34', n=3, caps=False); d = (B - A) / np.linalg.norm(B - A); T, L = B, B - d * .82; f = lambda u, v: np.moveaxis(L + (T - L) * v[..., None] + np.stack([k * u ** 1.4 * .55 + .05 * np.sin(u * 7 + v * 2), -1.12 * u, .10 * u * np.ones_like(v)], -1), -1, 0); g.sheet(f, 3, 1, 't_co', uv='unit')
def feast():
    """both years: flags along the fronts"""
    g, r = Kit(lm=0), np.random.default_rng(2); H, W, _ = town(); T = STRtree(H); done = []
    for name in STREETS:
        for q, w in W.get(name, []):
            if len(q) < 2: continue
            l = LineString(q)
            for t in np.arange(2.5, l.length, 5.4):
                p, e = np.array(l.interpolate(t).coords[0]), np.array(l.interpolate(min(l.length, t + .5)).coords[0]) - np.array(l.interpolate(max(0, t - .5)).coords[0]); e /= np.hypot(*e) + 1e-9
                for s in (-1, 1):
                    if r.random() < .34: continue
                    n = np.array([-e[1], e[0]]) * s; ray = LineString([p + n * (w + .6), p + n * (w + 6.5)]); hit = [ray.intersection(H[i]).distance(Point(*p)) for i in T.query(ray) if H[i].intersects(ray)]
                    if not hit or min(hit) < w + 1.4: continue
                    c = p + n * (min(hit) - .02)
                    if LAKE.distance(Point(*c)) > 330 or any((c[0] - u) ** 2 + (c[1] - v) ** 2 < 12 for u, v in done): continue
                    done.append(tuple(c)); flag(g, float(c[0]), float(c[1]), math.degrees(math.atan2(-n[0], -n[1])) + r.uniform(-9, 9), r.uniform(-1, 1))
    print(len(done), 'flags'); return g
def words(g, x, z, a, W, y, row, h=1.0):
    """a band of cloth across a street W to either side of (x, z), which runs the way a"""
    with g.at(x, G, z, ry=a): v0 = 1 - (row + 1) / 4; P = np.moveaxis((lambda u, v: np.array([(2 * u - 1) * W, y - .3 * (1 - (2 * u - 1) ** 2) + h * v, .10 * np.sin(u * 9)]))(*np.meshgrid(np.linspace(0, 1, 9), [0, 1.])), 0, -1); U = np.stack(np.meshgrid(np.linspace(0, 1, 9), [v0, v0 + .25]), 2).reshape(-1, 2); g.net(P, 't_xuan', uv=U); g.net(P[:, ::-1] - [0, 0, .02], 't_xuan', uv=U); [g.tube([(q * W, y + e, 0), (q * (W + 2.2), y + .5 + e * .4, 0)], .008, 'p#8a8a88', n=3, caps=False) for q in (-1, 1) for e in (0, h)]
def across(W, name, near):
    """(x, z, the way it runs, half its width) of the street of that name where it passes nearest a point"""
    b = min(((float(np.hypot(*(np.array(LineString(q).interpolate(LineString(q).project(Point(*near))).coords[0]) - near))), i) for i, (q, w) in enumerate(W[name]) if len(q) > 1)); q, w = W[name][b[1]]; l = LineString(q); t = l.project(Point(*near)); p, e = l.interpolate(t).coords[0], np.array(l.interpolate(min(l.length, t + 1)).coords[0]) - np.array(l.interpolate(max(0, t - 1)).coords[0]); return p[0], p[1], math.degrees(math.atan2(e[0], e[1])), w
def family(g, r, x, z, a, n):
    """some who stand in a row to have their picture taken, and who takes it"""
    d, e = np.array([math.cos(math.radians(a)), -math.sin(math.radians(a))]), np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
    for i in range(n): folk(g, x + d[0] * (i - n / 2 + .5) * .58, z + d[1] * (i - n / 2 + .5) * .58, a + r.uniform(-8, 8), r, coat=True, y=Y, child=i % 5 == 2)
    folk(g, x + e[0] * 3.1, z + e[1] * 3.1, a + 180, r, coat=True, y=Y, arm=(.30, 1.42, .04))
def y2002():
    g, r = Kit(lm=0), np.random.default_rng(5); _, W, _ = town()
    with g.at(P0[0], G, P0[1], ry=BRY):                                                                            # small flags along both rails of the bridge
        for i, s in enumerate(np.linspace(1.2, LB - 1.2, 25)):
            for d in (-1, 1): y = deck(s) + 1.0; g.tube([(s, y, d * 1.48), (s, y + 1.0, d * 1.62)], .010, 'p#c8b48a', n=3, caps=False); c = 'p' + ('#d8202a', '#e8c21e', '#2a6ac0', '#2f8a4a', '#d8202a')[(i + (d > 0)) % 5]; P = [(s, y + .55, d * 1.56), (s + .44, y + .72 + .05 * math.sin(i), d * 1.60), (s, y + .99, d * 1.62)]; [g.add(P if q else P[::-1], [(0, 0, 1 if q else -1)] * 3, np.zeros((3, 2)), [[0, 1, 2]], c, lm=0) for q in (0, 1)]
    for name, near, y in (('Phố Đinh Tiên Hoàng', (3585, -1360), 6.2), ('Phố Lê Thái Tổ', (3290, -1180), 6.2), ('Phố Hàng Trống', (3255, -1110), 5.2), ('Phố Hàng Khay', (3640, -835), 6.2)): x, z, a, w = across(W, name, near); words(g, x, z, a, w + .4, y, 0)
    family(g, r, *HIM, 6); return g
def y2011():
    g, r = Kit(lm=0), np.random.default_rng(6); _, W, L = town(); n = 0
    ring = [(LineString(q), w) for name in ('Phố Đinh Tiên Hoàng', 'Phố Lê Thái Tổ', 'Phố Hàng Khay') for q, w in W.get(name, []) if len(q) > 1]
    for x, z in L:                                                                                                   # streamers on the lamps along the three streets, on the lake's side
        p = Point(x, z); d = LAKE.distance(p); w = min(ring, key=lambda q: q[0].distance(p)); on = w[0].interpolate(w[0].project(p))
        if w[0].distance(p) < w[1] + 3 and d < LAKE.distance(on): q = LAKE.exterior.interpolate(LAKE.exterior.project(Point(x, z))); n += 1; k = g.at(x, G + .13, z, ry=math.degrees(math.atan2(x - q.x, z - q.y)) + 90); streamers_at(g, k, 0 if z < -1330 or x < 3300 and n % 3 == 0 else 1)
    print(n, 'lamps')
    for name, near, y, row in (('Phố Đinh Tiên Hoàng', (3570, -1368), 6.3, 1), ('Phố Đinh Tiên Hoàng', (3545, -1383), 6.6, 2), ('Phố Hàng Trống', (3258, -1120), 5.4, 1), ('Phố Hàng Trống', (3225, -1030), 5.6, 2), ('Phố Lê Thái Tổ', (3420, -900), 6.4, 1)): x, z, a, w = across(W, name, near); words(g, x, z, a, w + .4, y, row)
    for x, z, h, k, c in ((3708, -905, 31, ('#d8302a', '#f0efe8'), '#d8202a'), (3726, -934, 27, ('#f0efe8', '#d8302a'), '#2a62c0'), (3689, -888, 24, ('#e8c23a', '#d8302a'), '#d8202a'), (3738, -962, 34, ('#2a5ab0', '#f0efe8'), '#2a62c0'), (3664, -874, 29, ('#d8302a', '#f0efe8'), '#e8c81e'), (3716, -1000, 25, ('#f0efe8', '#d8302a'), '#d8202a')): balloon(g, x, z, h, k, c)
    # the stage between the street and the old temple: red letters, two boards the colour of reed mats, blossoms
    with g.at(*STAGE[:1], G + .13, STAGE[1], ry=STAGE[2]):
        g.box(-6, .0, -2.6, 6, 1.15, 2.6, 'p#3a3c40', skip='Y'); g.box(-6.05, 1.10, -2.65, 6.05, 1.20, 2.65, 'p#a8202a'); [g.tube([(x, .1, 2.63), (x + 1, 1.05, 2.63)], .02, 'p#c8ccd0', n=3, caps=False) for x in range(-6, 6)]
        for q in (-1, 1): P = [(q * 5.9, 1.2, -1.6), (q * 3.3, 1.2, -1.9), (q * 3.1, 5.9 if q < 0 else 5.0, -1.9), (q * 5.9, 5.1 if q < 0 else 4.4, -1.6)]; P = P if q < 0 else P[::-1]; g.quad(*P, 'm_weave#e8c89a'); g.quad(*P[::-1], 'p#8a7a62')
        g.quad((-3.0, 1.3, -1.75), (3.6, 1.3, -1.75), (3.6, 4.2, -1.75), (-3.0, 4.2, -1.75), 't_xuan', uv=[(0, 0), (1, 0), (1, .25), (0, .25)]); g.quad((3.6, 1.3, -1.78), (-3.0, 1.3, -1.78), (-3.0, 4.2, -1.78), (3.6, 4.2, -1.78), 'p#6a2a24'); [g.tube([(q * 6.0, 0, -2.2), (q * 6.0, 6.3, -2.2)], .06, 'p#b8bcc0', n=4, caps=False) for q in (-1, 1)]; g.tube([(-6.0, 6.2, -2.2), (6.0, 6.2, -2.2)], .06, 'p#b8bcc0', n=4, caps=False)
        for i in range(26): t = r.uniform(0, 6.28); x, y, R = (-5.6 + r.uniform(0, 2.4) if i % 2 else 3.4 + r.uniform(0, 2.4)), 1.4 + r.uniform(0, 2.2), r.uniform(.16, .34); c = 'p' + ('#f0c83a', '#f4a8c0', '#f8dc6a')[i % 3]; [ell(g, (x + R * .62 * math.cos(t + q * 1.257), y + R * .62 * math.sin(t + q * 1.257), -1.45), (R * .5, R * .5, .03), c, 6, 3) for q in range(5)]
        stop(g, [(-6, -2.6), (6, -2.6), (6, 2.6), (-6, 2.6)], .4, 0, 2.4, True)
    family(g, r, *HIM, 8); return g
def streamers_at(g, k, i):
    with k: streamers(g, i, 't_tet', False)
HIM = min(((x, z, a + 180) for x, z, a in bank(1.7, 2, 1) if not grass(x, z)), key=lambda q: math.hypot(q[0] - 3546, q[1] + 1303))       # on the walk by the water, the bridge behind them (the pictures of both years were taken there)
STAGE = (*(float(v) for v in pt(592.5, 13.2)), way(592.5) + 90)                                                         # its face to the street
ALL = dict(tet_co=feast, tet_2002=y2002, tet_2011=y2011)
if __name__ == '__main__':
    for n in (sys.argv[2:] or ALL): saved(ALL[n](), f'{sys.argv[1]}/{n.replace("_", "-")}.glow', 3.)
