"""Vườn Giám, the garden west of the temple, as it lay in four stretches of years (a 2000, b 2001–2006, c 2007–2008, d 2009–2018: views from the air of 30/3/2000, 5/11/2002,
13/10/2008, and 22/6/2009 and after; pictures from the ground of 12/2013–12/2016), and Hồ Văn over the street (hovan) in its three (a 2000–2006, b 2007–2016, c 2017–2018)."""
from site_ import *
from local_ import uvof
import json
BOX = [(-98.0, -23.9), (-107.1, -19.1), (-109.4, -11.7), (-109.3, -4.7), (-108.5, 4.7), (-61.0, 226.0), (-54.7, 252.7), (-45.7, 291.9), (-40.7, 296.1), (-42.3, 256.4), (-37.9, 256.3), (-38.5, 227.8), (-38.3, 222.6), (-38.5, 190.0), (-39.2, 158.2), (-40.4, 112.3), (-31.5, 112.3), (-31.0, 63.9), (-31.8, -1.5), (-32.7, -25.4)]
C8, STAR, BED, P1, P2 = (-70.3, 22.1), (-67.0, 76.0), (-66.3, 79.0), (-78.0, 52.4), (-51.0, 52.0)
ring = lambda c, r, n=28, a0=0: [(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for a in np.linspace(a0, a0 + 2 * math.pi, n, endpoint=False)]
def star(c, r, k=9, d=.17, n=6): return [(c[0] + r * (1 - d * abs(math.cos(k * a / 2)) ** 1.6 + .0) * math.cos(a), c[1] + r * (1 - d * abs(math.cos(k * a / 2)) ** 1.6) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, k * n, endpoint=False)]
def bang(g, outline, holes, mat, y, lm, step=82):
    """a long piece of ground in bands, so that none is longer than the light's page is wide"""
    from shapely.geometry import Polygon, box
    P = Polygon(outline, [h for h in holes]).buffer(0); v0, v1 = P.bounds[1], P.bounds[3]; n = max(1, int(math.ceil((v1 - v0) / step)))
    for k in range(n):
        q = P.intersection(box(P.bounds[0] - 1, v0 + (v1 - v0) * k / n, P.bounds[2] + 1, v0 + (v1 - v0) * (k + 1) / n))
        for r in (getattr(q, 'geoms', None) or [q]):
            if r.geom_type == 'Polygon' and r.area > .01: g.gface(list(r.exterior.coords)[:-1], [list(h.coords)[:-1] for h in r.interiors], mat, y, lm)
def batgiac(g):
    """the pavilion of eight sides: a tiled roof in two tiers on sixteen posts"""
    y = .62; R = 6.2; o8 = lambda r, a=math.pi / 8: [(r * math.cos(a + k * math.pi / 4), r * math.sin(a + k * math.pi / 4)) for k in range(8)]
    g.extrude(o8(R + .45), 0, y * .5, 'dabac', 6); g.extrude(o8(R), y * .5, y, 'gach', 7, side='dabac'); H, h2 = 3.35, 5.15; W = 'son'
    for r, h, q in ((R - .75, H, .15), (3.0, 4.9, .17)):
        for x, z in o8(r): g.cot(x, z, y, h, q, 'sonden', .12)
        p = o8(r); [g.xa(p[k], p[(k + 1) % 8], h - .32, .14, .26, 'sonden') for k in range(8)]
    def tier(r0, r1, h0, h1, lift):
        f = lambda t: 1.18 * t - .18 * t * t; n = 8
        for k in range(8):
            with g.at(ry=-(k * 45 + 90)):
                w0, w1 = r0 * math.tan(math.pi / 8), r1 * math.tan(math.pi / 8); s, t = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(1, 0, 5)); e = np.abs(s) ** 4 * t ** 1.5; P = np.stack([s * (w0 + (w1 - w0) * t), h0 - (h0 - h1) * f(t) + lift * e, r0 + (r1 - r0) * t], -1); d = np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1); v = np.concatenate([[0], np.cumsum(d)]); U = np.stack([P[..., 0], np.tile(v[:, None], (1, n + 1))], -1); g.net(P, 'ngoi', 5, uv=U); Q = P - [0, .12, 0]; g.net(Q[:, ::-1], 'rui', 4, uv=U[:, ::-1]); g.net(np.stack([Q[0], P[0]]), 'mep', 0)
                g.beam(np.stack([P[::-1, -1, 0], P[::-1, -1, 1] - .04, P[::-1, -1, 2]], 1), .2, .24, 'voi'); q = P[0, -1]; g.cuon((q[0], q[1] + .08, q[2]), (math.sin(math.pi / 8), math.cos(math.pi / 8)), .5, 'voi', 1.0, 9, 1, .19)
    tier(2.95, R + 1.15, 4.95, 3.12, .42); g.extrude(o8(2.95), 4.5, 5.35, 'sonphang', 6, top=False); tier(.35, 4.0, 7.2, 5.3, .34); g.lathe if 0 else None
    with g.at(0, 7.1, 0): g.lathe([(.42, 0), (.46, .18), (.22, .34), (.34, .62), (.20, .92), (.05, 1.22)], 'voi', 10)
    for k in (0, 2, 4, 6):
        a = k * math.pi / 4 - math.pi / 2
        with g.at(ry=-(math.degrees(a) - 90)): g.box(-1.0, 0, R * .92, 1.0, y * .5, R * .92 + 1.0, 'dabac', r=.01, skip='y', lm=5)
def bong(g, u, v, r, h=.33, mats=('hoado', 'hoavang')):
    """a round bed of flowers: strips one within the other"""
    for k, q in enumerate(np.linspace(r, .5, max(3, int(r / .55)))): n = max(8, int(q * 5)); g.ribbon(ring((u, v), q, n), G0 + .02, G0 + h + .05 * k * .3, mats[k * len(mats) // max(3, int(r / .55)) % len(mats)], True, lm=0, tilt=.06)
def denduong(g, u, v, h=3.3):
    """a park lamp of the garden: a dark post with four white globes"""
    with g.uv(u, v): g.lathe([(.16, 0), (.16, .25), (.08, .45), (.055, 1.2), (.05, h)], 'sat', 8); [(g.tube([(0, h - .1, 0), (dx * .28, h - .05, dz * .28), (dx * .42, h + .10, dz * .42)], .022, 'sat', 5), g.ball(dx * .42, h + .27, dz * .42, .165, 'cau', 9, 6)) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))]; g.ball(0, h + .42, 0, .165, 'cau', 9, 6); g.lamp('cau', 0, (0, h + .3, 0), r=.4)
def vuongiam(g, st):
    i = 'abcd'.index(st); holes = [star(STAR, 8.4)] if i == 0 else []; holes += [ring(P1, 5.0, 26), ring(P2, 4.6, 26)] if i >= 2 else [ring((-77, 48), 2.6, 18)] if i == 1 else []; bang(g, BOX, holes, 'co', G0, 4)
    # the fence round it: a low wall of stone, iron over it, posts; gates at the south-east corner and by the last court
    F = [(-34.6, -25.3), (-98.0, -23.9), (-107.1, -19.1), (-109.4, -11.7), (-109.3, -4.7), (-108.5, 4.7), (-61.9, 221.5)]; F2 = [(-60.4, 229), (-55.8, 247.5)], [(-54.2, 254.6), (-45.7, 291.9), (-40.9, 295.9)]; m = 'raoden' if i < 2 else 'rao'
    for path in (F, *F2):
        g.wall(path, .55, .34, 'dalat', 'dacu', G0 - .02, .08, .04, lm=4); q = np.array(path, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); n = max(2, int(s[-1] / 2.6)); t = np.linspace(0, s[-1], n + 1); P = np.stack([np.interp(t, s, q[:, k]) for k in (0, 1)], 1); g.ribbon([tuple(p) for p in P], G0 + .58, G0 + 2.18, m); 
        for p in P[::3]: g.box(p[0] - .14, G0, -p[1] - .14, p[0] + .14, G0 + 2.35, -p[1] + .14, 'sat' if i >= 2 else 'voi', skip='y', lm=0)
        g.edge([tuple(p) for p in P[::2]] if len(P) > 4 else [tuple(p) for p in P], .3, off=.05) if i >= 2 else None
    way = lambda pts, w, m='gach', y=.03, **k: g.way(pts, w, m, G0 + y, **k); E = 'dat' if i == 0 else 'gach'
    way([(-34.4, -24.8), (-33.6, 60), (-33.0, 111.0)] if i >= 2 else [(-34.4, -24.8), (-33.8, 58)], 2.4 if i else 2.0, E if i < 2 else 'gach'); way([(-32.4, -4.6), (-48.6, -3.2)], 2.2, E)
    if i == 0:
        for pts, w in (([(-104, 30), (-88, 26), (-72, 34), (-60, 26), (-48, 10), (-48.6, -3)], 3.4), ([(-98, 78), (-78, 76)], 4.0), ([(-58, 74), (-46, 62), (-34, 60)], 3.0), ([(-67, 66), (-70, 50), (-72, 34)], 2.6), ([(-66, 86), (-60, 120), (-50, 170), (-44, 220)], 2.0)): g.way(pts, w, 'dat', G0 + .02)
        g.way(ring(STAR, 9.9, 30), 2.6, 'xam', G0 + .03, closed=True)
    if i <= 1:                                                     # the pond like a star, dry by 2002
        P = star(STAR, 8.4); g.gface(P, [], 'nuocxanh' if i == 0 else 'dat', -.35 if i == 0 else G0 - .02, 5); Q = P + [P[0]]
        for a, b in zip(Q[:-1], Q[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]); e = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); g.panel((b[0], -.7, -b[1]), (-e[0], 0, e[1]), (0, 1, 0), L, 1.1, 'xam', lm=0) if i == 0 else None
        g.way(P, .34, 'voitrang', G0 + .30, .30, closed=True, flat=True)
        if i: g.way(ring(STAR, 9.8, 30), 2.2, 'dat', G0 + .02, closed=True)
    if i == 1: g.way(ring((-77, 48), 2.8, 20), .35, 'xam', G0 + .25, .25, closed=True); g.gface(ring((-77, 48), 2.6, 18), [], 'nuocxanh', G0 - .3, 5); g.way([(-70, 32), (-71, 46), (-68, 64)], 3.0, 'dat', G0 + .02); g.way([(-104, 28), (-88, 24), (-78, 22)], 4.0, 'dat', G0 + .02)
    if i >= 1:
        with g.uv(*C8): batgiac(g)
        g.gface([(C8[0] + (9.5 + (2.5 if a < 0 else 0)) * math.cos(a), C8[1] + (9.0 + (2.5 if a < 0 else 0)) * math.sin(a)) for a in np.linspace(-math.pi, math.pi, 33)[:-1]], [], 'gach', G0 + .02, 5)
    if i >= 2:
        way([(-69.4, 31), (-68.4, 43.4), (-67.6, 63.6)], 3.0); way([(-61.5, 21.5), (-47.2, 20.6), (-33.9, 19.7)], 2.0)
        for c in (P1, P2): g.way(ring(c, 5.2, 28), .42, 'xam', G0 + .32, .34, closed=True); g.gface(ring(c, 5.0, 26), [], 'nuocxanh', G0 - .28, 5); rocks(g, *c); g.way(ring(c, 6.6, 28), 1.2, 'gach' if i > 2 else 'dat', G0 + .02, closed=True)
        g.way(ring(BED, 9.6, 34), 1.0, 'gach', G0 + .03, closed=True); g.edge(ring(BED, 8.9, 26), .24, closed=True); (g.edge(ring(BED, 5.2, 18), .22, closed=True), bong(g, *BED, 4.2)) if i == 2 else [g.ribbon(ring(BED, 7.2 + .28 * k, 34), G0 + .03, G0 + .36, 'hoavang' if k % 2 else 'hoado', True, tilt=.05) for k in range(5)]
    if i == 3:
        loop = [(-68.4, 43.4), (-58.9, 41.7), (-53, 37.5), (-48.9, 30), (-48, 20.6), (-52.8, 10.5), (-62.6, 4.2), (-76, 3.9), (-86.6, 7.8), (-92.6, 17.5), (-92.4, 25.6), (-88.9, 34), (-85.8, 37), (-78, 41.2), (-70.2, 43.5)]; g.way(loop[:-1], 2.0, 'gach', G0 + .028, closed=True)
        for pts in ([(-85.8, 37), (-88.9, 44), (-89.7, 48), (-88, 54.8), (-84.9, 59), (-82, 61.5), (-78.7, 62.9), (-75, 63.9), (-68, 63.8), (-62.2, 64.4), (-57.8, 65.7), (-55, 67.5), (-51.2, 68.3)], [(-51.2, 68.3), (-51, 73), (-51.5, 78.4), (-52, 83.5), (-54, 90.2), (-53.4, 94.7), (-50.8, 97), (-48.3, 100), (-45.7, 105), (-42.8, 108.3), (-33.2, 109.9)], [(-51.2, 68.3), (-47, 65.4), (-41.2, 63), (-38.3, 62.6), (-33.4, 66)], [(-42.8, 108.3), (-51, 115), (-60, 129.6), (-62, 137), (-60, 143.5), (-57, 147), (-53, 149.3), (-42.6, 152)], [(-42.7, 111), (-42.7, 222)], [(-42.7, 194.8), (-49, 192.8), (-54, 186), (-55.3, 181), (-53, 175), (-50, 172), (-42.7, 166)]): g.way(pts, 1.8, 'gach', G0 + .03)
        # the star of clipped green in the round bed, there in every view from the air from 6/2009 on
        g.poly([(BED[0] + r * math.cos(t), BED[1] + r * math.sin(t)) for k in range(10) for r, t in [((6.4 if k % 2 == 0 else 2.6), math.pi / 2 + k * math.pi / 5)]], 'hangrao', G0 + .30, .28, lm=5)
        g.gface(quadr(-103, -21.5, -38, -5.0), [], 'gach', G0 + .015, 4)         # the ground where motorbikes were left
    g.way([(-63.0, 225.8), (-38.5, 226.6)], 3.2, 'gach' if i else 'dat', G0 + .03); g.way([(-56, 252.6), (-41.8, 251.8), (-42.2, 228.3)], 2.4, 'gach' if i > 1 else 'dat', G0 + .025)
    if i >= 2: [denduong(g, u, v) for u, v in ((-72.5, 38), (-65, 57), (-80, 14), (-60.5, 12), (-46, 24), (-36.4, 40), (-36.2, 84), (-58, 88), (-45, 128), (-45, 170), (-45, 205), (-87, 40), (-75, 90))]
    if i >= 2:
        for u, v, r in ((-72, 46, 90), (-65.5, 46, 90), (-71, 58, 90), (-64.8, 60, 90), (-55, 71, 0), (-78, 72, 40), (-54.6, 84, 90)):
            with g.uv(u, v): g.ghe(0, 0, 0, r)
def rocks(g, u, v):
    r = np.random.default_rng(int(abs(u)))
    for k in range(9):
        a = r.uniform(0, 6.28); q = r.uniform(0, 1.7); s = r.uniform(.4, .95) * (1.25 - q * .3); P = []
        for t, w in ((0, 1.15), (.35, 1.0), (.7, .62), (1.0, .18)): P.append([(math.cos(b) * s * w * (1 + .22 * math.sin(3 * b + k)), t * s * 2.3 * (1.3 - q * .35), math.sin(b) * s * w * (1 + .22 * math.cos(2 * b + k))) for b in np.linspace(0, -2 * math.pi, 10)])
        with g.uv(u + math.cos(a) * q, v + math.sin(a) * q, G0 - .4): g.net(P, 'xam', 0)
# ── Hồ Văn ──
RING_HV = [tuple(p) for p in uvof(178995315)[:-1]]; NORTH = ((-13.5, -79.4), (29.5, -47.2)); JET = (5.6, -79.7)
LAMPS = ((-22, -81), (16, -80.8), (28.5, -72), (-13.8, -56), (45, -86), (60, -108), (54, -138), (30, -163), (-6, -164), (-34, -144), (-50, -133), (-48, -106), (-34, -90))
def hovan(g, st):
    """the lake over the street, its islet Kim Châu, the ground between it and the pavement"""
    i = 'abc'.index(st); lake = uvof(9964402)[:-1]; isle = uvof(9964421)[:-1]; A = lambda p: ((p[:, 0] * np.roll(p[:, 1], -1)) - (np.roll(p[:, 0], -1) * p[:, 1])).sum() / 2; lake = lake if A(lake) > 0 else lake[::-1]; isle = isle if A(isle) > 0 else isle[::-1]; c = lake.mean(0)
    from shapely.geometry import Polygon
    S = Polygon(lake); off = lambda d: np.array(S.buffer(d, join_style=2).exterior.coords)[:-1][::-1 if not Polygon(lake).buffer(d).exterior.is_ccw else 1]
    Y = -.95                                                       # the water, a little under the street
    if i == 0:                                                     # bare banks, weed on the west side, grass and rubble to the north
        g.gface(RING_HV, [lake], 'dat', G0 - .03, 4); g.gface(list(map(tuple, lake)), [list(map(tuple, isle))], 'nuocxanh', Y, 4); q = list(map(tuple, lake)); q.append(q[0])
        for a, b in zip(q[:-1], q[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]); e = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-e[1], e[0]); P = np.array([[a[0] + n[0] * 1.6, Y - .3, -(a[1] + n[1] * 1.6)], [b[0] + n[0] * 1.6, Y - .3, -(b[1] + n[1] * 1.6)], [b[0], G0 - .03, -b[1]], [a[0], G0 - .03, -a[1]]]); g.quad(P[1], P[0], P[3], P[2], 'dat', lm=3)
        r = np.random.default_rng(3); w = lake[lake[:, 0] < c[0]]
        for k in range(46): p = w[r.integers(len(w))]; t = r.uniform(.04, .30); x, z = p[0] + (c[0] - p[0]) * t + r.uniform(-3, 3), p[1] + (c[1] - p[1]) * t + r.uniform(-3, 3); s = r.uniform(1.0, 2.4); b = r.uniform(0, 6.3); g.add([[x + s * math.cos(b + h), Y + .02, -(z + s * math.sin(b + h))] for h in (0, math.pi / 2, math.pi, 3 * math.pi / 2)], [[0, 1, 0]] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]], [[0, 1, 2], [0, 2, 3]], 'sung', lm=0)
    else:
        g.gface(RING_HV, [lake], 'co', G0 - .01, 4); g.gface(list(map(tuple, lake)), [list(map(tuple, isle))], 'nuocden', Y, 4); q = list(map(tuple, lake)); q.append(q[0])
        for a, b in zip(q[:-1], q[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]); e = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); g.panel((b[0], Y - .4, -b[1]), (-e[0], 0, e[1]), (0, 1, 0), L, G0 - Y + .4, 'vo', lm=4)
        g.way(list(map(tuple, off(1.9))), 2.6, 'gach', G0 + .03, closed=True); par(g, list(map(tuple, off(.18))), open_=[(2057 if 0 else JET[0], JET[1])]); g.edge(list(map(tuple, off(3.4))), .24, closed=True)
        # the ground towards the street: two lawns with a round bed in each and the way between them; tiled over in 2017
        (u0, v0), (u1, v1) = NORTH
        if i == 1:
            m = JET[0]; g.gface(quadr(u0, v0, u1, v1), [], 'gach', G0 + .02, 5)
            for a, b in ((u0 + 1.0, m - 2.6), (m + 2.6, u1 - 1.0)): g.poly(quadr(a, v0 + 9.5, b, v1 - 1.2), 'co', G0 + .14, .14, 'dabac', 5); g.edge(quadr(a + .3, v0 + 9.8, b - .3, v1 - 1.5), .22, closed=True); bong(g, (a + b) / 2, (v0 + v1) / 2 + 4.2, 3.4, mats=('hoatim', 'hoado'))
        else:
            g.gface(quadr(u0, v0, u1, v1), [], 'gach', G0 + .02, 5); g.poly(quadr(u0 + 13, v1 - 9.5, u0 + 20, v1 - 3.5), 'co', G0 + .10, .1, 'dabac', 5)
        # the two small gardens of the bank, south-west and north-east
        for q, bed in (([(-39.8, -146.6), (-24.8, -146.4), (-18.6, -148.4), (-15.6, -152), (-11.4, -162.4), (-22, -158.4), (-29.4, -154.8)], (-24.5, -151.6)), ([(30.4, -72.0), (38, -71), (45.8, -73.2), (53, -79.6), (58.4, -89.6), (59.6, -98.2), (57.2, -94.6), (44.6, -81.4), (37, -75.4)], (48, -80.6))): g.way(q, 1.7, 'gach', G0 + .032, closed=True); bong(g, *bed, 2.0, mats=('hoavang', 'hoado')); g.edge(ring(bed, 2.5, 14), .22, closed=True)
        # the landing where the boat to the islet lay
        g.box(JET[0] - 2.6, Y - .5, -JET[1] - .5, JET[0] + 2.6, G0 + .03, -JET[1] + 3.4, 'gach', lm=5, skip='y'); [denduong(g, *p) for p in LAMPS]
        # a low wall and an iron fence along the pavement
        F = [(u0 - 2, v1 + 1.2), ((u0 + u1) / 2 - 5.0, v1 + .6)], [((u0 + u1) / 2 + 5.0, v1 + .2), (u1 + 2, v1 - .3)]
        for a, b in F: g.wall([a, b], .55, .34, 'dalat', 'dacu', G0 - .02, .08, .04, lm=4); n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 2.6); g.ribbon([(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)], G0 + .58, G0 + 2.18, 'rao')
    # the islet: a bank of stones, earth, the small shrine under the trees
    g.gface(list(map(tuple, isle)), [], 'dat', Y + .75, 4); q = list(map(tuple, isle)); q.append(q[0])
    for a, b in zip(q[:-1], q[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]); e = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); g.panel((a[0], Y - .4, -a[1]), (e[0], 0, -e[1]), (0, 1, 0), L, 1.15, 'vo', lm=3)
    ic = isle.mean(0)
    with g.uv(ic[0], ic[1], Y + .75): g.box(-.8, 0, -.7, .8, .7, .7, 'xam', skip='y', lm=5); g.box(-.6, .7, -.5, .6, 1.7, .5, 'voi', skip='y', lm=5); g.roof(.85, .75, 1.7, 2.3, r=.5, tg=.3, lift=.14, out=.05, mat='xam', under='xam', nu=8, nv=3, ridge='voicu', rw=.1, rh=.12, tip=.16, lm=5, mep='xam'); [g.box(s * 2.0 - .28, 0, -.08, s * 2.0 + .28, 1.25, .08, 'dabia', r=.02, skip='y', lm=5) for s in (-1, 1)]
def par(g, pts, open_=()):
    """the pale parapet of the lake: posts, a rail, panels of dark lattice in every other bay"""
    q = np.array(pts + [pts[0]], float)
    for a, b in zip(q[:-1], q[1:]):
        L = np.linalg.norm(b - a); n = max(1, int(round(L / 2.6))); d = (b - a) / L; ry = math.degrees(math.atan2(d[1], d[0]))
        with g.at(a[0], G0, -a[1], ry=ry):
            for k in range(n):
                x0, x1 = L * k / n, L * (k + 1) / n; m = a + d * (x0 + x1) / 2
                if any(math.hypot(m[0] - o[0], m[1] - o[1]) < 2.9 for o in open_): continue
                g.box(x0 - .14, 0, -.14, x0 + .14, .92, .14, 'voitrang', skip='y', lm=0); g.box(x0 + .14, .66, -.09, x1 - .14, .78, .09, 'voitrang', skip='xX', lm=4)
                if k % 2: w = x1 - x0 - .28; g.quad((x0 + .14, .06, 0), (x1 - .14, .06, 0), (x1 - .14, .66, 0), (x0 + .14, .66, 0), 'lancan', [[0, 0], [w, 0], [w, .5], [0, .5]], lm=0)
                else: g.box(x0 + .14, 0, -.06, x1 - .14, .66, .06, 'voitrang', skip='xXyY', lm=4)
