"""The temple put together, in metres on its own axes (u east, v north from the great gate): what stood there all the years (core), the rebuilt academy (hoc),
what was there while it was being built (dung). The sets that change with the years: change.py"""
from temple import *
# the outer walls and the lines between the courts, off the map
W1, E1 = [(-32.7, -25.4), (-31.9, -4.4), (-31.8, -1.5), (-31.0, 63.9), (-31.5, 112.3)], [(30.7, -27.5), (31.5, -6.7), (31.6, -3.6), (34.1, 61.9), (36.1, 112.0), (37.2, 156.7), (38.7, 222.0)]
W3 = [(-31.5, 112.3), (-40.4, 112.3), (-39.2, 158.2), (-38.5, 190.0), (-38.3, 222.6)]
W5 = [(-38.5, 227.8), (-38.2, 244.0), (-37.9, 256.3), (-42.3, 256.4), (-40.7, 296.1), (-34.6, 296.7), (-29.9, 297.0), (36.4, 302.3), (38.4, 299.2), (39.1, 230.1)]
AO1, AO2, AO3, AO4, GIENG = (-26.2, 17, -15.4, 39), (18.2, 18, 29.0, 40), (-26.6, 75.6, -15.2, 98.3), (20.5, 75.1, 31.8, 97.9), (-12.4, 118.8, 14.7, 144.4)
def core(g):
    hole = lambda a: quadr(*a)
    # ── ground ──
    g.gface([(-32.7, -25.4), (30.7, -27.5), (31.6, -2.6), (-31.8, -2.3)], [], 'gach'); g.gface([(-31.8, -2.3), (31.6, -2.6), (34.1, 61.9), (-31.0, 63.9)], [hole(AO1), hole(AO2)], 'co', lm=5); g.gface([(-31.0, 63.9), (34.1, 61.9), (36.1, 112.0), (-31.5, 112.3)], [hole(AO3), hole(AO4)], 'co', lm=5)
    g.gface([(-40.4, 112.3), (36.1, 112.0), (37.2, 156.7), (-39.2, 158.2)], [hole(GIENG)], 'gach', lm=6); g.gface([(-39.2, 158.2), (37.2, 156.7), (38.7, 222.0), (-38.3, 221.1)], [], 'dat', lm=5); g.gface([(-38.3, 221.1), (38.7, 222.0), (39.1, 230.1), (-38.5, 227.8)], [], 'gach', lm=5)
    # ── the forecourt: two lawns behind low kerbs, an iron fence on a brick foot, the four pillars ──
    for u0, v0, u1, v1 in ((-28.2, -21.8, -5.2, -7.4), (4.6, -22.4, 28.0, -8.4)):
        q = [(u0 + 1, v0), (u1 - 1, v0), (u1, v0 + 1), (u1, v1 - 1), (u1 - 1, v1), (u0 + 1, v1), (u0, v1 - 1), (u0, v0 + 1)]; g.poly(q, 'co', G0 + .10, .12, 'dabac', 5); g.edge([(a + (.3 if a < (u0 + u1) / 2 else -.3), b + (.3 if b < (v0 + v1) / 2 else -.3)) for a, b in q], .22, closed=True)
    for a, b in ((-31.9, -6.3), (6.3, 30.4)): c, d = -25.6 - (a + 32) * .033, -25.6 - (b + 32) * .033; g.wall([(a, c), (b, d)], .52, .34, 'vo', 'dacu', G0 - .02, .07, .03); g.ribbon([(a + (b - a) * k / 16, c + (d - c) * k / 16) for k in range(17)], G0 + .55, G0 + 2.15, 'rao'); [g.box(a + (b - a) * k / 5 - .16, G0, -(c + (d - c) * k / 5) - .16, a + (b - a) * k / 5 + .16, G0 + 2.3, -(c + (d - c) * k / 5) + .16, 'sat', r=.02, skip='y', lm=0) for k in range(6)]
    for q, k in ((W1[:2], 12), (E1[:2], 12)): (a, b), (c, d) = q; b += .4; d -= .4 if q is W1[:2] else 0; g.wall([(a, b), (c, d)], .52, .34, 'vo', 'dacu', G0 - .02, .07, .03); g.ribbon([(a + (c - a) * i / k, b + (d - b) * i / k) for i in range(k + 1)], G0 + .55, G0 + 2.15, 'rao')
    for u, s, h, top in ((-3.05, .86, 5.0, 'nghe'), (.95, .86, 5.0, 'nghe'), (-6.0, .68, 3.7, 'phuong'), (3.9, .68, 3.7, 'phuong')):
        with g.uv(0, -26.6): cotvuong(g, u, 0, 0, s, h, 'xam', ('doi3' if u < 0 else 'doi4') if s > .8 else None, top, (1, -1))
    for u in (-25.5, 23.5):                                        # the two "dismount" steles under their little stone roofs, on the pavement
        with g.uv(u, -30.6, ry=0): g.box(-1.0, 0, -.8, 1.0, .35, .8, 'da', r=.02, skip='y'); [g.box(sx * .78 - .12, .35, sz * .58 - .12, sx * .78 + .12, 2.0, sz * .58 + .12, 'da', skip='yY', lm=0) for sx in (-1, 1) for sz in (-1, 1)]; g.box(-.42, .35, -.10, .42, 1.75, .10, 'dabia', r=.02, skip='y', lm=10); g.box(-1.0, 2.0, -.8, 1.0, 2.16, .8, 'da', r=.02, lm=5); g.roof(1.15, .95, 2.16, 2.95, r=.7, tg=.3, lift=.18, out=.06, mat='xam', under='xam', nu=10, nv=3, ridge='voicu', rw=.12, rh=.14, tip=.2, lm=6, mep='xam')
    # ── the great gate, the walls to either side ──
    with g.uv(0, 0): tamquan(g)
    g.wall([(-31.75, -2.1), (-7.4, -2.05)], 1.78, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai'); g.wall([(7.4, -2.05), (31.55, -2.5)], 1.78, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai')
    g.wall(W1[2:], 1.72, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai'); g.wall(E1[2:], 1.72, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai')
    # ── the first two courts ──
    H = [(-1.32, 5.2), (-1.0, 59.2)]; g.way([(0, 3.9), (.2, 6), (AX['dtm'], 60.3)], 2.7, 'gach'); g.way([(-12.9, 7.0), (-12.9, 39.4), (-14.8, 42.2), (-14.7, 69.0)], 1.7, 'gach'); g.way([(15.0, 7.0), (15.4, 40.4), (17.2, 43.0), (18.2, 69.0)], 1.7, 'gach'); g.way([(-12.9, 6.3), (15.0, 6.3)], 2.2, 'gach')
    g.way([(-14.7, 51.2), (17.7, 50.6)], 1.7, 'gach', G0 + .032)
    for u, v in ((-11.5, 51.4), (14.3, 50.7)): g.way([(u + 2.5 * math.cos(a), v + 2.5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], 1.5, 'gach', G0 + .036, closed=True); g.edge([(u + 1.65 * math.cos(a), v + 1.65 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)[:-1]], .22, closed=True)
    for s in (-1, 1): g.hedge([(s * 1.72 + (.1 if 1 else 0), 8.0), (AX['dtm'] * .86 + s * 1.72, 49.4)]); g.hedge([(AX['dtm'] * .95 + s * 1.72, 52.2), (AX['dtm'] + s * 1.72, 58.8)])
    for pts in ([(-11.8, 8.2), (-11.8, 39.6), (-13.6, 42.5), (-13.6, 47.8)], [(-14.0, 8), (-14.0, 40.0), (-15.9, 42.8), (-15.8, 61.8)], [(13.9, 8.2), (14.2, 40.2), (16.1, 43.0), (16.2, 47.8)], [(16.1, 8), (16.5, 40.5), (18.3, 43.4), (19.1, 61.5)], [(-13.6, 53.6), (-13.5, 61.8)], [(16.6, 53.4), (17.0, 61.6)]): g.edge(pts)
    aovuong(g, *AO1, lily=9); aovuong(g, *AO2, lily=9); g.way([(AO1[2] + 1.0, 16.2), (AO1[2] + 1.0, 39.6)], .9, 'gach', G0 + .02); g.way([(AO2[0] - 1.0, 17.2), (AO2[0] - 1.0, 40.6)], .9, 'gach', G0 + .02)
    with g.uv(AX['dtm'], 63.0): daitrung(g)
    a, b = AX['dtm'] - 3.7, AX['dtm'] + 3.7; tuongtrang(g, (-15.9, 63.2), (-31.0, 63.8)); tuongtrang(g, (a, 63.0), (-13.4, 63.1)); tuongtrang(g, (b, 62.8), (17.2, 62.5)); tuongtrang(g, (19.4, 62.4), (34.1, 61.9))
    with g.uv(-14.65, 63.1): congvom(g, 1.15, 1.18, 2.75, .55, False, 'b_dat')
    with g.uv(18.3, 62.45): congvom(g, 1.15, 1.18, 2.75, .55, False, 'b_thanh')
    g.way([(AX['dtm'], 65.7), (AX['kvc'], 107.0)], 2.7, 'gach'); g.way([(-14.7, 68.6), (18.2, 68.0)], 1.7, 'gach', G0 + .034); g.way([(-13.1, 69.2), (-13.0, 101.2)], 1.6, 'gach'); g.way([(17.5, 68.5), (17.6, 101.2)], 1.6, 'gach'); g.way([(-15.7, 111.6), (-15.8, 103.0), (-14.2, 101.3), (16.0, 101.0), (17.8, 103.0), (17.5, 111.6)], 1.8, 'gach', G0 + .034)
    for s in (-1, 1): g.hedge([(AX['dtm'] + s * 1.72, 70.2), (AX['dtm'] * .3 + AX['kvc'] * .7 + s * 1.72, 99.6)]); g.hedge([(AX['kvc'] + s * 1.72, 102.6), (AX['kvc'] + s * 1.72, 106.4)])
    for pts in ([(-12.0, 70.0), (-11.9, 99.6)], [(-14.2, 70.4), (-14.1, 100)], [(16.4, 70.0), (16.5, 99.6)], [(18.6, 69.6), (18.7, 100)], [(-14.4, 110.8), (-14.4, 103.6), (-13.4, 102.6), (-2.2, 102.4)], [(2.6, 102.3), (15.4, 102.2), (16.4, 103.6), (16.2, 110.8)]): g.edge(pts)
    aovuong(g, *AO3, lily=7); aovuong(g, *AO4, lily=7)
    with g.uv(AX['kvc'], 110.6): khue(g)
    for a, b in (((AX['kvc'] - 2.5, 112.35), (-14.5, 112.15)), ((-16.9, 112.35), (-40.4, 112.3)), ((AX['kvc'] + 2.5, 112.55), (16.4, 112.3)), ((18.7, 112.3), (36.1, 112.0))): g.wall([a, b], 1.85, .46, 'vo', 'dacu', G0 - .02, .11, .05, cap='mai')
    for u, b in ((-15.7, 112.25), (17.55, 112.3)):
        with g.uv(u, b): congvom(g, 1.25, 1.2, 2.95, .62, True)
    # ── the well, its flowers and its paths, the four rows of steles ──
    aovuong(g, *GIENG, y=-.48, water='nuoc', cua=(('e', 12.8), ('w', 12.8)))
    for u0, u1 in ((-15.8, -12.9), (15.2, 18.1)): g.poly(quadr(u0, 116.9, u1, 130.0), 'co', G0 + .03, .05, 'dabac', 5); g.poly(quadr(u0, 132.8, u1, 146.4), 'co', G0 + .03, .05, 'dabac', 5); [g.edge(quadr(u0 + .1, a, u1 - .1, b), .2, closed=True) for a, b in ((117.0, 129.9), (132.9, 146.3))]
    g.poly(quadr(-12.6, 113.0, -2.6, 114.6), 'co', G0 + .02, .04, 'dabac', 5); g.poly(quadr(3.4, 113.0, 15.0, 114.6), 'co', G0 + .02, .04, 'dabac', 5); g.poly(quadr(-22.0, 149.8, -5.4, 157.2), 'co', G0 + .04, .06, 'dabac', 5); g.poly(quadr(3.6, 148.8, 19.2, 156.8), 'co', G0 + .04, .06, 'dabac', 5); [g.edge(q, .2, closed=True) for q in (quadr(-21.9, 149.9, -5.5, 157.0), quadr(3.7, 148.9, 19.1, 156.6))]
    ROW = [(23.4, 121.5, 1), (29.2, 121.5, 1), (23.8, 145.9, 1), (29.6, 145.9, 1), (-25.2, 122.6, -1), (-31.0, 122.8, -1), (-24.8, 145.2, -1), (-30.4, 145.4, -1)]; k = 0
    for u, v, s in ROW:                                            # (they face the well: forty-one on either side)
        with g.uv(u, v, ry=-90 * s):
            nhabia(g, 16.2, 5.0); n = 10 if abs(u) < 28 else 10; r = np.random.default_rng(int(abs(u) * 10 + v) + (7 if u < 0 else 0)); xs = np.linspace(-7.25, 7.25, n)
            for i, x in enumerate(xs): h = 1.35 + .35 * r.random(); rua(g, x, -.25, .36, 0, h, .84 + .22 * r.random(), .17 + .06 * r.random(), .92 + .12 * r.random()); k += 1
    for u, v, s in ((24.4, 133.8, 1), (-26.1, 134.5, -1)):
        with g.uv(u, v, ry=-90 * s): dinhbia(g); rua(g, 0, -.1, .52, 0, 2.05, 1.32, .24, 1.25); k += 1
    g.steles = k
    with g.uv(AX['dthm'], 158.1): daitrung(g, 'b_dthm', 3.35, 2.15, 2.85, 4.7, .52, 'son', 'ngoi', .95, posts=(-1.25, 1.25))
    a, b = AX['dthm'] - 3.4, AX['dthm'] + 3.4; tuongtrang(g, (a, 158.0), (-24.2, 158.05)); tuongtrang(g, (-27.4, 158.1), (-39.2, 158.2)); tuongtrang(g, (b, 157.9), (23.7, 157.4)); tuongtrang(g, (26.1, 157.35), (37.2, 156.8))
    for u in (-25.8, 24.9):
        with g.uv(u, 158.05 if u < 0 else 157.38): congvom(g, 1.2, 1.18, 2.7, .55, False)
    # ── the great court ──
    g.gface([(-16.4, 160.0), (15.9, 160.0), (15.9, 189.8), (-16.4, 189.8)], [], 'san', G0 + .015, 6)
    with g.uv(19.5, 176.6, ry=-90): vu(g, 24.2, 7.2)
    with g.uv(-20.0, 177.0, ry=90): vu(g, 24.2, 7.2)
    with g.uv(AX['db'], 194.2): daibai(g)
    with g.uv(AX['db'], 208.0): thuongdien(g)
    g.slab(-14.6, 198.9, 14.4, 201.35, 'san', G0 + .545, .5, 'dabac', 6); [g.box(u - .18, 0, -201.4, u + .18, 3.1, -198.9, 'voitrang', skip='y', lm=6) for u in (-14.5, 14.2)]
    for s, u in ((-1, -27.6), (1, 26.0)): g.way([(u, 159.0), (u + .2 * s, 220.0)], 1.9, 'gach'); g.way([(s * 15.9, 191), (s * 15.9, 216.4)], 1.7, 'gach'); g.edge([(s * 16.95, 191), (s * 16.95, 215.6)]); [g.edge([(u + d, 160.5), (u + .2 * s + d, 219.4)]) for d in (-1.15, 1.15)]
    g.way([(-16.7, 217.0), (16.7, 217.0)], 1.9, 'gach'); [g.poly(q, 'co', G0 + .02, .04, 'dabac', 5) for q in (quadr(17.6, 191, 24.4, 219.6), quadr(-26.0, 191, -17.6, 219.6), quadr(27.6, 159.4, 36.6, 219.8), quadr(-37.6, 191.5, -29.2, 219.8))]; g.poly(quadr(-37.8, 160.0, -29.0, 191.0), 'gach', G0 + .02, .04, 'dabac', 5)
    with g.uv(-33.9, 180.4, ry=90): nho(g, 18.0, 6.6, 2.7, 4.5, windows=5)
    with g.uv(-34.4, 165.6, ry=90): nho(g, 6.5, 5.0, 2.5, 3.9, windows=2)
    # ── the way into the last court ──
    with g.uv(0, 220.7): daitrung(g, None, 3.6, 2.0, 2.75, 4.5, .45, 'son', 'ngoi', .85, posts=(-1.3, 1.3))
    tuongtrang(g, (-3.7, 221.0), (-27.0, 221.0)); tuongtrang(g, (-29.6, 221.0), (-38.3, 221.1)); tuongtrang(g, (3.7, 221.2), (24.8, 221.1)); tuongtrang(g, (27.2, 221.1), (38.7, 222.0))
    for u in (-28.3, 26.0):
        with g.uv(u, 221.05): congvom(g, 1.2, 1.18, 2.7, .55, False)
    g.wall(W3[1:], 1.72, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai')
    # the two gates to the streets either side of the last court
    for u, v, ry in ((-38.5, 225.2, 90), (39.0, 226.1, 90)):
        with g.uv(u, v, ry=ry): congvom(g, 1.5, 1.35, 2.9, .55, False)
    g.wall(W5, 1.75, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai'); g.wall([(39.1, 230.1), (39.0, 227.6)], 1.75, .42, 'vo', 'dacu', G0 - .02, .10, .05, cap='mai')
    # lanterns of stone along the ways, benches
    for u, v in ((-2.6, 12), (2.7, 12), (-2.4, 26), (3.0, 26), (-2.2, 40), (3.3, 40), (-1.0, 74), (4.0, 74), (-1.3, 88), (3.6, 88), (-10.8, 109), (12.6, 109), (-4.6, 104.6), (5.2, 104.6), (-9.6, 148.6), (8.4, 147.6)):
        with g.uv(u, v): g.longdinh(0, 0, 0, 1.15)
    for u, v, ry in ((-9.0, 45, 0), (9.6, 45, 0), (-9.0, 95, 0), (10.6, 95, 0), (22, 113.1, 0), (-22, 113.3, 0), (18.6, 196, 90), (-18.4, 196, 90)):
        with g.uv(u, v): g.ghe(0, 0, 0, ry)
    import bay; bay.trong(g)
def hoc(g):
    """the academy built again: opened in October 2000"""
    g.gface([(-38.5, 227.8), (39.1, 230.1), (38.4, 299.2), (36.4, 302.3), (-40.7, 296.1), (-42.3, 256.4), (-37.9, 256.3)], [], 'gach', lm=5); c = AX['th']
    with g.uv(c, 263.4): tiende(g)
    with g.uv(c, 271.95): noi(g, 6.0)
    with g.uv(c - .4, 281.6): haude(g)
    with g.uv(19.2, 242.8, ry=-90): vu(g, 26.4, 8.2, .55, 'go', 'ngoimoi', 'moi', 9, 2.95, 5.5, 'closed', 'moi', 1, win=True)
    with g.uv(-22.0, 242.0, ry=90): vu(g, 26.4, 8.2, .55, 'go', 'ngoimoi', 'moi', 9, 2.95, 5.5, 'closed', 'moi', 1, win=True)
    with g.uv(-27.1, 273.1): lau(g, 'chuong')
    with g.uv(23.2, 273.4): lau(g, 'trong')
    beds = [(-24.9, 257.2, -19.6, 266.6), (16.9, 258.2, 22.4, 268.0), (-26.0, 278.6, -21.9, 288.4), (18.7, 278.2, 22.3, 288.2)]; [(g.poly(quadr(*q), 'co', G0 + .05, .07, 'dabac', 5), g.edge(quadr(q[0] + .15, q[1] + .15, q[2] - .15, q[3] - .15), .24, closed=True)) for q in beds]
    g.gface([(24.6, 256), (38.2, 256.5), (38.0, 298.6), (36.0, 301.4), (24.4, 300)], [], 'co', G0 + .02, 5); g.gface([(-41.6, 257.4), (-31.6, 257.4), (-31.6, 279), (-28.4, 279), (-28.4, 296.6), (-40.2, 295.4)], [], 'co', G0 + .02, 5); g.gface([(-28.4, 292.6), (24.4, 294.6), (24.4, 300.4), (-28.4, 296.6)], [], 'co', G0 + .02, 5)
    with g.uv(31.4, 249.1, ry=-90): nho(g, 11.2, 6.0, 2.7, 4.4, windows=3)
    with g.uv(31.5, 236.2, ry=-90): nho(g, 6.4, 5.8, 2.6, 4.1, windows=2)
    with g.uv(-34.2, 237.2, ry=90): nho(g, 12.4, 5.2, 2.6, 4.2, windows=3)
    for u, v in ((-20.6, 256.0), (17.8, 257.0), (-20.6, 268.0), (17.6, 269.0), (-31.6, 268.6), (27.8, 268.8)):
        with g.uv(u, v): g.longdinh(0, 0, 0, 1.2)
    for v in (229.6, 231.8, 234.0): 
        with g.uv(12.0, v, ry=90): pass
def dung(g):
    """1999–2000: the last court dug up, frames going up under scaffolding"""
    g.gface([(-38.5, 227.8), (39.1, 230.1), (38.4, 299.2), (36.4, 302.3), (-40.7, 296.1), (-42.3, 256.4), (-37.9, 256.3)], [], 'dat', lm=5); c = AX['th']; r = np.random.default_rng(4)
    for (w, d, h, v, nx, nz) in ((30, 11, 5.2, 263.4, 9, 4), (32, 13, 7.6, 281.6, 9, 4)):
        with g.uv(c, v):
            g.box(-w / 2, -.1, -d / 2, w / 2, .5, d / 2, 'mt#9a958a', skip='y', lm=6)
            for x in np.linspace(-w / 2 + .5, w / 2 - .5, nx):
                for z in np.linspace(-d / 2 + .5, d / 2 - .5, nz): g.cot(x, z, .5, h - abs(z) * .32, .18, 'go', .06, n=8)
            for z in np.linspace(-d / 2 + .5, d / 2 - .5, nz): g.xa((-w / 2 + .5, z), (w / 2 - .5, z), h - abs(z) * .32 - .4, .14, .28, 'go')
            for x in np.linspace(-w / 2 + .5, w / 2 - .5, nx): g.beam([(x, h - .32 * d / 2 - .1, -d / 2 - .6), (x, h + .5, 0), (x, h - .32 * d / 2 - .1, d / 2 + .6)], .14, .2, 'go')
            for z in np.linspace(-d / 2 - .5, d / 2 + .5, 9): g.box(-w / 2, h + .55 - abs(z) * .42, z - .05, w / 2, h + .65 - abs(z) * .42, z + .05, 'go', lm=0)
            for x in np.linspace(-w / 2 - .8, w / 2 + .8, 12): [g.cyl((x, 0, s * (d / 2 + 1.0)), (x, h + .4, s * (d / 2 + 1.0)), .05, 'mt#b79a62', n=5, caps=False) for s in (-1, 1)]
            for y in (1.9, 3.7, 5.4): [g.cyl((-w / 2 - 1.2, y, s * (d / 2 + 1.0)), (w / 2 + 1.2, y, s * (d / 2 + 1.0)), .045, 'mt#b79a62', n=5, caps=False) for s in (-1, 1)]; [g.box(-w / 2, y, s * (d / 2 + .72) - .25, w / 2, y + .05, s * (d / 2 + .72) + .25, 'mt#9c8358', lm=4) for s in (-1, 1)]
    for u, v, w in ((-14, 240, 3.2), (6, 236, 2.4), (22, 246, 3.0), (-26, 252, 2.6), (9, 247, 2.0)):
        with g.uv(u, v): P = [[(math.cos(a) * w * k * (1 + .1 * math.sin(3 * a)), 1.3 * (1 - k ** 1.3) - .02, math.sin(a) * w * k) for a in np.linspace(0, -2 * math.pi, 17)] for k in (1, .8, .55, .3, .01)]; g.net(P, 'dat' if w > 2.5 else 'mt#b9a98a', 5)
    for i in range(26): u, v = r.uniform(-30, 28), r.uniform(230, 256); 
    for u, v, m in ((-20, 246, 'mt#a5553c'), (-17, 246, 'mt#a5553c'), (16, 240, 'mt#b0603f'), (18.4, 240, 'mt#b0603f'), (-6, 250, 'go'), (0, 251, 'go'), (12, 252, 'go')):
        with g.uv(u, v, ry=r.uniform(-8, 8)): g.box(-1.0, 0, -.5, 1.0, .8, .5, m, r=.01, skip='y', lm=5) if m != 'go' else [g.box(-2.6, .14 * k, -.5 + .22 * j, 2.6, .14 * k + .12, -.32 + .22 * j, 'go', lm=0) for k in range(4) for j in range(4)]
