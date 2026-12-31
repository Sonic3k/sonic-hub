"""The houses in the park: the old library of 1930 with its gable and its two wings, the little house with the red roof among the palms, the seniors' house, the lodge behind the trees. The library's south side by two of his pictures and the survey; the rest as the survey and the aerial picture have them."""
import math, numpy as np
from kit import nrm
import plan as P
from plan import Y, L
def pane(g, o, u, v, W, H, cols=2, rows=4, deep=.16, frame='sash', glass='pane', n=None):
    """a window's opening filled: jambs, sash bars, dark panes, `deep` behind the wall's face; o its lower left corner as seen, u to the right, v up"""
    o, u, v = (np.array(q, float) for q in (o, u, v)); n = np.cross(u, v); b = o - n * deep
    for a, c, e in ((o, o + u * W, -n), (o + v * H, o + v * H + u * W, -n)): pass
    g.quad(o - n * deep, o + u * W - n * deep, o + u * W, o, 'stucco', lm=8) if False else None
    g.quad(o, o + u * W, o + u * W - n * deep, o - n * deep, 'stucco', lm=8); g.quad(o + v * H - n * deep, o + v * H + u * W - n * deep, o + v * H + u * W, o + v * H, 'stucco', lm=8); g.quad(o, o - n * deep, o + v * H - n * deep, o + v * H, 'stucco', lm=8); g.quad(o + u * W - n * deep, o + u * W, o + u * W + v * H, o + u * W + v * H - n * deep, 'stucco', lm=8)
    g.quad(b, b + u * W, b + u * W + v * H, b + v * H, glass, lm=6); f = .05
    def strip(x0, y0, x1, y1, z=.03): q = b + n * z; g.quad(q + u * x0 + v * y0, q + u * x1 + v * y0, q + u * x1 + v * y1, q + u * x0 + v * y1, frame, lm=0)
    for x in (0, W - f): strip(x, 0, x + f, H)
    for y in (0, H / 2 - f / 2, H - f): strip(0, y, W, y + f)
    for i in range(1, cols + 1): x = W * i / (cols + 1); strip(x - .012, 0, x + .012, H, .02)
    for j in range(1, rows): y = H * j / rows; strip(0, y - .012, W, y + .012, .02)
def wall(g, o, u, W, y0, y1, holes=(), mat='stucco', lm=10):
    """an upright wall from o along u (its right hand seen from outside), y0 to y1, holes (x0, y0, x1, y1) with y in the place's own heights"""
    o = np.array([o[0], y0, o[1]], float); u = np.array([u[0], 0, u[1]], float); g.panel(o, u, (0, 1, 0), W, y1 - y0, mat, [(a, b - y0, c, d - y0) for a, b, c, d in holes], lm=lm, uv0=(0, 0)); return lambda x, y: o + u * x + np.array([0, y - y0, 0])
UP = (0, 1, 0)
def tiles(g, a, b, c, d, lm=6):
    """a roof's slope in half-round tiles: a, b along the eave (seen from outside, left to right), c, d along the ridge; the tiles' picture runs up it"""
    a, b, c, d = (np.array(q, float) for q in (a, b, c, d)); e = nrm(b - a); s = nrm((d - a) - e * ((d - a) @ e)); L_ = [[(q - a) @ e, (q - a) @ s] for q in (a, b, c, d)]; g.quad(a, b, c, d, 'tiles', L_, lm=lm)
def library(g):
    S0, S1, SM, N0, NM, N1 = -1.7, 1.33, -8.9, -26.45, -19.1, -30.3; W0, WM, G0, G1 = -24.05, -25.0, -13.7, -1.95; base = -1.4; TOP, MID = 7.32, 9.28
    # the south wing: three windows over three, four holes for the rain under its parapet (IMG_7873, 7875)
    ups = [(-22.05, 2.74, -20.8, 4.80), (-18.97, 2.74, -17.72, 4.80), (-15.9, 2.72, -14.65, 4.78)]; low = [(-22.05, -.55, -20.8, 1.22), (-19.0, -.55, -17.75, 1.2), (-16.0, -.55, -14.72, 1.2)]
    f = wall(g, (W0, S0), (1, 0), G0 - W0, base, TOP, [(a - W0, b, c - W0, d) for a, b, c, d in ups + low])
    for a, b, c, d in ups + low: pane(g, f(a - W0, b), (1, 0, 0), UP, c - a, d - b, 2, 4)
    for a, b, c, d in ups: g.box(a - .1, b - .14, S0 - .02, c + .1, b, S0 + .09, 'stucco', lm=0)
    for x in (-20.99, -19.47, -17.94, -16.39): g.cyl((x, 6.13, S0 - .05), (x, 6.13, S0 + .012), .075, 'pane', n=8)
    g.box(W0 - .03, TOP, S0 - .30, G0, TOP + .06, S0 + .04, 'stucco', lm=6)
    # the north wing, its twin (GUESSED: no picture looks at it)
    f = wall(g, (G0, N0), (-1, 0), G0 - W0, base, TOP, [(G0 - c, b, G0 - a, d) for a, b, c, d in ups + low]); [pane(g, f(G0 - c, b), (-1, 0, 0), UP, c - a, d - b, 2, 4) for a, b, c, d in ups + low]
    # the west front: both wings' ends and the middle between them, windows to the sea
    for z0, z1, x, t, n in ((SM, S0, W0, TOP, 3), (NM, SM, WM, MID, 4), (N0, NM, W0, TOP, 3)):
        k = (z1 - z0) / n; H = [(k * (i + .5) - .6, y, k * (i + .5) + .6, y + h_) for i in range(n) for y, h_ in ((-.55, 1.75), (2.72, 2.06))]; f = wall(g, (x, z0), (0, 1), z1 - z0, base, t, H); [pane(g, f(a, b), (0, 0, 1), UP, c - a, d - b, 2, 4) for a, b, c, d in H]
    wall(g, (W0, SM), (-1, 0), .95, base, MID); wall(g, (WM, NM), (1, 0), .95, base, MID); wall(g, (WM, SM), (1, 0), 23., TOP - .8, MID); wall(g, (-2.0, NM), (-1, 0), 23., TOP - .8, MID)
    g.box(WM - .04, MID, SM - .32, -2.0, MID + .10, SM + .05, 'tilecap', lm=5); g.box(WM - .04, MID, NM - .05, -2.0, MID + .10, NM + .32, 'tilecap', lm=5); g.box(WM - .04, MID, NM, WM + .3, MID + .10, SM, 'tilecap', lm=5)
    for z in (SM - .85, NM + .05): g.box(WM - .02, MID, z, WM + .95, MID + .42, z + .80, 'stucco', lm=8); g.box(WM - .06, MID + .42, z - .04, WM + .99, MID + .50, z + .84, 'tilecap', lm=0)
    for z0, z1, t in ((SM, S0, 6.85), (N0, NM, 6.85), (NM, SM, 8.6)): g.quad((WM if t > 8 else W0, t, z1), (G0 + (8 if t > 8 else 0), t, z1), (G0 + (8 if t > 8 else 0), t, z0), (WM if t > 8 else W0, t, z0), 'roofing', lm=3)
    for x, z, s in ((-22.3, -4.4, .55), (-20.9, -5.6, .4), (-17.2, -12.4, .9), (-9.3, -14.2, .9)): g.box(x - s, 6.85 if z > SM else 8.6, z - s, x + s, (6.85 if z > SM else 8.6) + s * 1.3, z + s, 'metal', lm=0)
    # the long house with its two gables
    ZE = 6.95; C = (G0 + G1) / 2; A0, A1 = C - 1.55, C + 1.55; e0 = [(G0, 7.73), (A0 - .62, 9.12), (A0, 9.12), (A0, 9.78), (A1, 9.78), (A1, 9.12), (A1 + .62, 9.12), (G1, 7.55)]
    for z, s in ((S1, 1), (N1, -1)):
        hole = (A0 + .05, 1.55, A1 - .05, 5.95); u = (s, 0); o = (G0, z) if s > 0 else (G1, z); X = lambda x: x - G0 if s > 0 else G1 - x
        f = wall(g, o, u, G1 - G0, base, 7.5, [(min(X(hole[0]), X(hole[2])), hole[1], max(X(hole[0]), X(hole[2])), hole[3])]); pane(g, f(min(X(hole[0]), X(hole[2])), hole[1]), (s, 0, 0), UP, hole[2] - hole[0], hole[3] - hole[1], 3, 5, .22)
        pts = [(G0, 7.5)] + e0 + [(G1, 7.5)]; V = np.array([(x, y, z) for x, y in pts]); import mapbox_earcut as E; q = np.array(pts, float); T = E.triangulate_float64(q, np.array([len(q)], np.uint32)).reshape(-1, 3).astype(int); a, b, c = q[T[:, 0]], q[T[:, 1]], q[T[:, 2]]; k = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); T[(k > 0) != (s > 0)] = T[(k > 0) != (s > 0)][:, ::-1]; g.add(V, np.tile([0, 0, float(s)], (len(V), 1)), q - [G0, base], T, 'stucco', q, 10)
        for (x0, y0), (x1, y1) in zip(e0, e0[1:]):                                          # the parapet's top, a third of a metre deep
            a, b = np.array([x0, y0, z]), np.array([x1, y1, z]); d = np.array([0, 0, -.34 * s]); q = [a, b, b + d, a + d] if s > 0 else [b, a, a + d, b + d]; g.quad(*q, 'stucco', lm=6)
        # the round hood over the tall window, drawn in the plaster
        t = np.linspace(0, math.pi, 25); r0, r1 = 1.5, 1.60; zz = z + s * .035; P0 = [(C - r0 * math.cos(a), 5.95 + r0 * .97 * math.sin(a), zz) for a in t]; P1 = [(C - r1 * math.cos(a), 5.95 + r1 * .97 * math.sin(a), zz) for a in t]
        for i in range(24): q = [P0[i], P0[i + 1], P1[i + 1], P1[i]]; q = q if (np.cross(np.subtract(q[1], q[0]), np.subtract(q[3], q[0]))[2] > 0) == (s > 0) else q[::-1]; g.quad(*q, 'stuccod', lm=0)
        for x in (C - 3.15, C + 3.15, C): g.cyl((x, 7.02 if x != C else 8.5, z - s * .05), (x, 7.02 if x != C else 8.5, z + s * .012), .07, 'pane', n=8)
        g.quad(*( [(G0, 7.5, z - .34 * s), (G1, 7.5, z - .34 * s), (G1, 9.0, z - .34 * s), (G0, 9.0, z - .34 * s)][::-1 if s > 0 else 1]), 'stucco', lm=0)
    hE = [(1.2 + 3.1 * i, 2.7, 2.35 + 3.1 * i, 4.8) for i in range(3)]
    f = wall(g, (G1, S1), (0, -1), S1 + 10.0, base, ZE, [(a, 2.7, c, 4.8) for a, _, c, _ in hE]); [pane(g, f(a, b), (0, 0, -1), UP, c - a, d - b, 2, 4) for a, b, c, d in hE]
    f = wall(g, (G1, -18.9), (0, -1), -18.9 - N1, base, ZE, [(a, 2.7, c, 4.8) for a, _, c, _ in hE]); [pane(g, f(a, b), (0, 0, -1), UP, c - a, d - b, 2, 4) for a, b, c, d in hE]
    wall(g, (G0, N1), (0, 1), 3.9, base, 7.2); wall(g, (G0, S0), (0, 1), S1 - S0, base, 7.73)
    r0, r1 = -10.4, -4.9; tiles(g, (G1 + .45, ZE - .12, S1 - .3), (G1 + .45, ZE - .12, N1 + .3), (r1, 8.8, N1 + .3), (r1, 8.8, S1 - .3)); tiles(g, (G0, 6.72, N1 + .3), (G0, 6.72, S1 - .3), (r0, 8.8, S1 - .3), (r0, 8.8, N1 + .3)); g.quad((r0, 8.8, S1 - .3), (r1, 8.8, S1 - .3), (r1, 8.8, N1 + .3), (r0, 8.8, N1 + .3), 'roofing', lm=3)
    g.quad((G1 + .45, ZE - .12, N1 + .3), (G1 + .45, ZE - .12, S1 - .3), (G1, ZE - .02, S1 - .3), (G1, ZE - .02, N1 + .3), 'eave', lm=3)
    # the way in, on the east: a porch that stands out, five steps (OpenStreetMap; its face GUESSED)
    z0, z1, x = -18.9, -10.0, -1.0; f = wall(g, (x, z1), (0, -1), z1 - z0, base, 8.9, [(3.2, 1.55, 5.7, 5.2)]); pane(g, f(3.2, 1.55), (0, 0, -1), UP, 2.5, 3.65, 1, 3, .5, 'door', 'door'); wall(g, (G1 - 3, z1), (1, 0), 4., base, 8.9); wall(g, (x, z0), (-1, 0), 4., base, 8.9); g.box(-5, 8.9, z0 - .05, x + .05, 9.02, z1 + .05, 'tilecap', lm=4); y = Y(1.6, -14.5)
    for i in range(6): g.box(x, y - .3, -17.2, x + 2.4 - i * .4, y + (1.5 - y) * (i + 1) / 6, -11.7, 'slab', lm=5, skip='y')
    g.box(-24.6, base, -7.6, -24.05, 2.3, -4.2, 'stucco', lm=5); [g.box(-26.2 + .0, base, -1.6 - .32 * i, -24.05, base + .24 * (i + 1), -1.6 - .32 * (i + 1), 'slab', lm=4) for i in range(14)]; g.box(-26.3, base, -6.2, -26.12, 3.2, -1.6, 'stucco', lm=5)            # the steps up to the side door on the west (IMG_7873, by the map)
def cabin(g):
    """the little house among the palms: plaster, its gables over the roof, half-round tiles, a band of dark slits under the eave (IMG_7877, 7867)"""
    y0 = min(Y(x, z) for x, z in ((12, 80), (17, 76), (22, 82), (17, 88))) - .3; y = Y(15, 78)
    with g.at(17.1, 0, 81.8, ry=-34.06):                                                 # its x runs along the short way, to the south-east; its z to the south-west
        A, B = 4.3, 5.2; E0, RID = 4.02, 5.2; n = 2.35
        for s in (-1, 1):                                                                 # the two long sides
            u = (0, 1) if s < 0 else (0, -1); o = (s * A, -B) if s < 0 else (s * A, B); H = [(1.3, y + 2.35, 4.35, y + 2.78), (6.05, y + 2.35, 9.1, y + 2.78)]; f = wall(g, o, u, 2 * B, y0, E0 - .1, H, 'cream')
            for a, b, c, d in H: q = f(a, b) - np.array([s * .14, 0, 0]); uu = np.array([0, 0, u[1]]) * (c - a); h_ = np.array([0, d - b, 0]); g.quad(q, q + uu, q + uu + h_, q + h_, 'dark', lm=0); O_ = q + np.array([s * .14, 0, 0]); [g.quad(*k_, 'cream', lm=0) for k_ in ((O_, O_ + uu, q + uu, q), (q + h_, q + uu + h_, O_ + uu + h_, O_ + h_), (O_, q, q + h_, O_ + h_), (q + uu, O_ + uu, O_ + uu + h_, q + uu + h_))]
            for a, b in ((0, 1.02), (4.6, 5.8), (9.38, 10.4)): q = f(a, y0); uu = np.array([0, 0, u[1]]); nn = np.array([s * .06, 0, 0]); w = b - a; g.box(*np.minimum(q, q + uu * w + nn), *np.maximum(q, q + uu * w + nn + np.array([0, E0 - .1 - y0, 0])), 'cream', lm=7); g.box(*np.minimum(q - uu * .02, q + uu * (w + .02) + nn * 1.5), *np.maximum(q - uu * .02, q + uu * (w + .02) + nn * 1.5 + np.array([0, y + .86 - y0, 0])), 'stuccob', lm=7)
            e = [(s * (A + .55), E0 - .1, -B + .16), (s * (A + .55), E0 - .1, B - .16), (0, RID, B - .16), (0, RID, -B + .16)]; e = e if s < 0 else [e[1], e[0], e[3], e[2]]; tiles(g, *e)
            q = [(s * (A + .55), E0 - .14, -B + .16), (s * (A + .55), E0 - .14, B - .16), (s * A, E0 - .02, B - .16), (s * A, E0 - .02, -B + .16)]; g.quad(*(q if s > 0 else q[::-1]), 'eave', lm=3); g.box(*sorted((s * (A + .52), s * (A + .60)))[:1], E0 - .2, -B + .16, *sorted((s * (A + .52), s * (A + .60)))[1:], E0 - .06, B - .16, 'eave', lm=0)
        for s in (-1, 1):                                                                 # the gables, their tops capped
            z = s * B; pts = [(-A - .1, y0), (A + .1, y0), (A + .1, E0 + .38), (0, RID + .26), (-A - .1, E0 + .38)]
            for q_, zz in ((s, z), (-s, z - s * .24)): V = np.array([(px, py, zz) for px, py in pts]); T = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4]]); T = T if q_ > 0 else T[:, ::-1]; g.add(V, np.tile([0, 0, float(q_)], (5, 1)), np.array(pts), T, 'cream', np.array(pts), 9)
            for (x0, ya), (x1, yb) in (((-A - .16, E0 + .37), (0, RID + .27)), ((0, RID + .27), (A + .16, E0 + .37))): a, b, c, d = (np.array(k) for k in ((x0, ya, z + s * .05), (x1, yb, z + s * .05), (x1, yb, z - s * .29), (x0, ya, z - s * .29))); up = np.array([0, .07, 0]); q = [a + up, b + up, c + up, d + up]; q = q if s > 0 else q[::-1]; g.quad(*q, 'tilecap', lm=5); g.quad(*([a, b, b + up, a + up] if s > 0 else [b, a, a + up, b + up]), 'tilecap', lm=0)
        for s in (-1, 1):                                                                 # … the ends of those caps' walls
            for t in (-1, 1): z0, z1 = sorted((s * B, s * (B - .24))); x_ = t * (A + .1); k_ = [(x_, y0, z1), (x_, y0, z0), (x_, E0 + .38, z0), (x_, E0 + .38, z1)]; g.quad(*(k_ if t > 0 else k_[::-1]), 'cream', lm=0)
        for z, s in ((-B, -1), (B, 1)): g.box(-1.0, y0, z + s * .01, .1, y + 2.1, z + s * .03, 'door', lm=0); g.box(1.4, y0, z + s * .01, 2.5, y + 2.1, z + s * .03, 'door', lm=0)
def plain(g, F, y0, y1, mat='stuccof', roof='roofing', lm=3, par=.35):
    """a house from its outline: walls, a flat roof behind a low parapet"""
    g.extrude(F, y0, y1, mat, lm=lm, top=False); g.extrude(F, y1 - par - .02, y1 - par, roof, lm=2)
def lodge(g):
    """the lodge on Catalina Avenue: pale plaster, few windows to the park"""
    F = np.array(L['elks'][:-1]); plain(g, F, Y(84, 30) - 1.2, 9.4); plain(g, [(86, 17), (102, 16), (103.4, 41), (87.4, 42)], 9., 11.6)
    for z in (6, 24, 46, 54): g.box(80.0 if z < 18 else 84.5 if z < 39 else 81.4, 2.2, z - .7, (80.0 if z < 18 else 84.5 if z < 39 else 81.4) + .3, 3.6, z + .7, 'dark', lm=0)
def seniors(g):
    """the seniors' house: a low L under red tiles (its roof: survey)"""
    S = [np.array(p) for p in L['senior'][:-1]]; y0 = Y(48, -60) - .6; E0, RID = 4.0, 6.1
    for A, B, w in (((39.8, -72.6), (56.2, -56.4), 13.2), ((61.0, -62.6), (47.4, -48.8), 12.2)):
        a, b = np.array(A), np.array(B); d = (b - a) / np.hypot(*(b - a)); l = float(np.hypot(*(b - a))); ry = -math.degrees(math.atan2(d[1], d[0]))
        with g.at(a[0], 0, a[1], ry=ry):
            k = w / 2 - .6; g.box(0, y0, -k, l, E0, k, 'stuccow', lm=4, skip='yY')
            for s in (-1, 1): e = [(-.6, E0 - .12, s * (k + .6)), (l + .6, E0 - .12, s * (k + .6)), (l + .6, RID, 0), (-.6, RID, 0)]; e = e if s > 0 else [e[1], e[0], e[3], e[2]]; tiles(g, *e, lm=3)
            for s in (-1, 1):
                x = -.0 if s < 0 else l; V = np.array([(x, E0, -k * s), (x, E0, k * s), (x, RID - .1, 0)]); V = V if s < 0 else V; n = np.array([float(s), 0, 0]); T = [[0, 1, 2]] if np.cross(V[1] - V[0], V[2] - V[0]) @ n > 0 else [[0, 2, 1]]; g.add(V, [n] * 3, V[:, 1:], T, 'stuccow', V[:, 1:], 3)
            for i in range(int(l / 2.6)): x = 1.6 + 2.6 * i; [g.box(x - .6, 1.7, s * k - .02, x + .6, 3.2, s * k + .02, 'dark', lm=0) for s in (-1, 1)]
def build(g): library(g); cabin(g); lodge(g); seniors(g)
