"""What lies round the park to three kilometres: the sand and the pier in the north-west, the loop of road before it, the terraces of flats to the north, the avenue and its shops to the east, the hotel to the south; then only what the haze leaves. By the survey of 2016 (ground, roofs, crowns) and OpenStreetMap (outlines, roads); past the survey by the pier's own place (places/redondo-pier). Its light is reckoned (light.py)."""
import os, json, math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as Box
from shapely.ops import unary_union
import plan as P, ground as G, green
from land import drape, along
A = json.load(open(os.path.join(P.HERE, 'around.json'))); YG = np.array(A['y'], float) / 10; WET = np.array(A['wet'], bool); X0, Z0, C = A['x0'], A['z0'], A['c']; X1, Z1 = X0 + C * (YG.shape[1] - 1), Z0 + C * (YG.shape[0] - 1); NEAR = G.ALL; EDGE = [e for e in A['edge'] if Z0 - 20 < e[1] < Z1 + 20]
def wide(x, z):
    u, v = np.clip((np.asarray(x, float) - X0) / C, 0, YG.shape[1] - 1.001), np.clip((np.asarray(z, float) - Z0) / C, 0, YG.shape[0] - 1.001); i, j = u.astype(int), v.astype(int); a, b = u - i, v - j; return YG[j, i] * (1 - a) * (1 - b) + YG[j, i + 1] * a * (1 - b) + YG[j + 1, i] * (1 - a) * b + YG[j + 1, i + 1] * a * b
def hh(x, z):
    """the park's own ground at its edge, then the wider net's"""
    x, z = np.asarray(x, float), np.asarray(z, float); a, b, c, d = NEAR.bounds; o = np.hypot(np.maximum(np.maximum(a - x, x - c), 0), np.maximum(np.maximum(b - z, z - d), 0)); t = np.clip(o / 14, 0, 1); return P.h(np.clip(x, a, c), np.clip(z, b, d)) * (1 - t) + wide(x, z) * t
TONES = [(1.0, .95, .86), (.94, .92, .88), (1.0, .88, .74), (.88, .84, .78), (.94, .82, .72), (.84, .85, .86), (1.0, .96, .90), (.86, .72, .60)]
def block(g, F, y0, y1, tint, mat='front', roof='roofing', par=.4, lm=0, red=False):
    """a house from its outline: its front's picture along every wall, a storey to three metres; a flat roof behind a parapet, or a low one of tiles"""
    F = np.array(F, float); s = .5 * (F[:, 0] * np.roll(F[:, 1], -1) - np.roll(F[:, 0], -1) * F[:, 1]).sum(); F = F if s > 0 else F[::-1]; run = 0; storeys = max(1, round((y1 - y0) / 3.0)); k0 = sum(len(q) for q in g.K)
    for a, b in zip(F, np.roll(F, -1, 0)):
        d = b - a; l = np.hypot(*d)
        if l < .3: continue
        n = np.array([d[1], 0, -d[0]]) / l; u0 = round(run / 3) * 3; w = max(3, round(l / 3) * 3) if l > 2 else .2; V = [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])]; U = [(u0, 0), (u0 + w, 0), (u0 + w, storeys * 3), (u0, storeys * 3)]; f = np.cross(np.subtract(V[1], V[0]), np.subtract(V[2], V[0])) @ n; g.add(V, [n] * 4, U, [[0, 1, 2], [0, 2, 3]] if f > 0 else [[0, 2, 1], [0, 3, 2]], mat, lm=lm); g.K[-1] = g.K[-1] * np.array(tint); run += l
    pol = Polygon(F).buffer(0)
    if red and pol.area < 700:
        q = pol.minimum_rotated_rectangle; R = np.array(q.exterior.coords[:4]); e0, e1 = R[1] - R[0], R[2] - R[1]; R = R if np.hypot(*e0) >= np.hypot(*e1) else np.roll(R, -1, 0); L_, W_ = np.hypot(*(R[1] - R[0])), np.hypot(*(R[2] - R[1])); m0, m1 = (R[0] + R[3]) / 2, (R[1] + R[2]) / 2; ax = (m1 - m0) / L_; h_ = min(W_ * .19, 2.2); r0, r1 = m0 + ax * W_ * .4, m1 - ax * W_ * .4; Q = lambda p, y: (p[0], y, p[1])
        for poly in ((Q(R[0], y1), Q(R[1], y1), Q(r1, y1 + h_), Q(r0, y1 + h_)), (Q(R[2], y1), Q(R[3], y1), Q(r0, y1 + h_), Q(r1, y1 + h_)), (Q(R[1], y1), Q(R[2], y1), Q(r1, y1 + h_)), (Q(R[3], y1), Q(R[0], y1), Q(r0, y1 + h_))):
            v = np.array(poly); n = np.cross(v[1] - v[0], v[2] - v[0]); n = n / np.linalg.norm(n); T = [[0, 1, 2], [0, 2, 3]][:len(v) - 2]; T = T if n[1] > 0 else [t[::-1] for t in T]; g.add(v, [n if n[1] > 0 else -n] * len(v), v[:, [0, 2]] * [1, 1.2], T, 'roofred', lm=0)
    else: drape(g, pol, roof, lambda x, z: np.full(np.shape(x), y1 - par), 0., cell=60., lm=0)
def tree(g, r, x, z, R, y, top, i):
    """a crown by the survey: a few big boughs, a trunk"""
    n = int(16 + 5 * R); a = np.arange(n) * 2.39996 + r.random() * 6; q = np.sqrt((np.arange(n) + .5) / n); hgt = max(1.6, top * .62); d = np.stack([q * np.cos(a), np.sqrt(np.maximum(0, 1 - q * q)) * np.where(r.random(n) < .3, -.35, 1.), q * np.sin(a)], 1); M = np.array([x, y + top - hgt * .55, z]) + d * [R, hgt * .5, R] * .82; U = green.unit; ey = U(d + r.normal(0, .35, d.shape) + [0, .3, 0]); ex = U(np.cross(ey, U(d + r.normal(0, .5, d.shape)))); dark = r.random(); green.card(g, M, ex, ey, (.55 + .22 * R) * (.8 + .4 * r.random(n)), 1., ('small', 'broad', 'scale')[i % 3], np.tile([.72, .78, .70], (n, 1)) * (.72 + .4 * dark) * (.9 + .2 * r.random((n, 1))), N=U(d + [0, .3, 0])); g.cyl((x, y - .3, z), (x, y + top - hgt * .5, z), .10 + .035 * R, 'bark2', n=5, caps=False); g.K[-1] = g.K[-1] * green.BARK * .9
def build(g):
    """→ the kit's marks: from where on its light is a leaf's"""
    r = np.random.default_rng(77); ALL = Box(X0 + 1, Z0 + 1, X1 - 1, Z1 - 1).difference(NEAR.buffer(-.05)); sea = Polygon([(X0 - 9, Z0 - 40)] + [(e[0] - 10, e[1]) for e in sorted(EDGE, key=lambda e: e[1])] + [(X0 - 9, Z1 + 40)]).buffer(0); land = ALL.difference(sea)
    top = [(-150, Z0 - 9), (-138, -190), (-118, -160), (-97, -150), (-84, -104), (-79, -66), (-68, 20), (-66, 80), (-64, 140), (-61, 159), (-59, Z1 + 9)]; sand = land.intersection(Polygon([(X0 - 40, Z0 - 40)] + top + [(X0 - 40, Z1 + 40)]).buffer(0)); road = unary_union([LineString(l).buffer(w / 2) for w, l in A['roads'] if len(l) > 1] + [Polygon(k).buffer(0) for k in A['parks']]).intersection(land).difference(sand); green_ = unary_union([Box(-60, -150, 100, -62), Box(-20, -256, 104, -130), Box(-84, 159, -44, 222)]).intersection(land).difference(unary_union([road, sand])); rest = land.difference(unary_union([road, sand, green_]))
    drape(g, sand, 'sand', hh, 0., cell=12., lm=0); drape(g, road, 'asphalt', hh, .02, cell=10., lm=0); drape(g, green_, 'verge', hh, 0., cell=12., lm=0); drape(g, rest, 'pavedfar', hh, 0., cell=12., lm=0)
    drape(g, NEAR.buffer(.5), 'pavedfar', lambda x, z: P.h(x, z), -.32, cell=6., lm=0)                     # under the park's own ground, so that no gap in it shows the sky
    H = [Polygon(o['p']).buffer(0) for o in A['houses']]; near = {384615488, 438848280, 378576288, 378576256, 384615482, 378576254}
    for o, q in zip(A['houses'], H):
        if o['h'] is None or str(o['id']).lstrip('s').isdigit() and int(str(o['id']).lstrip('s')) in near and str(o['id'])[0] != 's' or q.is_empty: continue
        if NEAR.buffer(-3).contains(q.centroid): continue
        y0 = (o['g'] - 15 if o['g'] is not None else -7.6) - .6; x, z = o['c']; pier = x < -84 and z < -120
        if pier and y0 < -7.4: y0 = -7.6
        y1 = o['h'][2] - 15; t = TONES[int(abs(x * 7 + z * 3)) % 8]; low = pier or o['k'] in ('retail', 'commercial', 'garages', 'yes'); block(g, o['p'], y0, y1 + .3, t if not pier else (.74, .79, .84), 'shopfar' if low else 'front', red=(o['k'] in ('house', 'residential') and int(abs(x)) % 3 != 0) or (o['k'] == 'apartments' and o['area'] < 160))
    roofs = unary_union([q.buffer(.5) for q in H])
    # the pier: its decks on their piles
    for y, p in A['decks']:
        q = Polygon(p).buffer(0).intersection(Box(-330, -420, -60, -90))
        if q.is_empty: continue
        drape(g, q, 'pavedfar', lambda x, z, y=y: np.full(np.shape(x), y), 0., cell=60., lm=0)
        for ring in ([q.exterior] if q.geom_type == 'Polygon' else [k.exterior for k in q.geoms]):
            c = np.array(ring.coords)
            for a, b in zip(c, c[1:]): n = np.array([(b - a)[1], 0, -(b - a)[0]]); n = n / max(np.linalg.norm(n), 1e-6); n = n if ring.is_ccw else -n; V = [(a[0], y - .9, a[1]), (b[0], y - .9, b[1]), (b[0], y + .05, b[1]), (a[0], y + .05, a[1])]; f = np.cross(np.subtract(V[1], V[0]), np.subtract(V[2], V[0])) @ n; g.add(V, [n] * 4, [(0, 0)] * 4, [[0, 1, 2], [0, 2, 3]] if f > 0 else [[0, 2, 1], [0, 3, 2]], 'timber', lm=0)
            Q, _ = along(c, 8.); [g.cyl((a, -17, b), (a, y - .8, b), .24, 'timber', n=6, caps=False) for a, b in Q if a < -120]
    x, z, R, ea, tp = A['tower']; g.cyl((x, A['decks'][1][0], z), (x, ea, z), R * .82, 'stuccow', n=12, caps=False); g.cyl((x, ea, z), (x, tp + 1.2, z), R * 1.05, 'roofing', r1=.3, n=12, caps=False)
    palms = np.array([q[:2] for q in P.FARPALM]); m0 = sum(len(q) for q in g.P)
    for i, (x, z, R, y, t) in enumerate(A['crowns']):
        if t > 24 or x < -58 or (x < -36 and z < -150) or np.hypot(*(palms - [x, z]).T).min() < 3.5 or roofs.contains(Point(x, z)) or R < .9: continue
        if t > 12 and R <= 3.8: green.farpalm(g, r, x, z, y - 15 + t + .6, i); continue                  # (tall and thin: one of the avenue's palms)
        tree(g, r, x, z, R, y - 15, t, i)
    m1 = sum(len(q) for q in g.P)
    for b, r_, h_ in ((240.2, 1500., 13.), (293.6, 1300., 9.)): b = math.radians(b); x, z = math.sin(b) * r_, -math.cos(b) * r_; u = np.array([math.cos(b), 0, math.sin(b)]); n = np.array([-math.sin(b), 0, math.cos(b)]); g.add([np.array([x, -14, z]) + u * h_ * .28 * k + [0, y, 0] for k, y in ((-1, 1.2), (1, 1.2), (.1, h_))], [n] * 3, [(0, 0)] * 3, [[0, 1, 2]] if np.cross(u * 2, [0, 1, 0]) @ n > 0 else [[0, 2, 1]], 'stuccow', lm=0)          # two small sails on the horizon (IMG_7876)
    # past the survey: houses as the haze shows them, the land as the pier's place knows it
    for i, o in enumerate(A['far']): block(g, o['p'], o['g'] - 15.5, o['g'] - 15 + o['h'], TONES[i % 8], red=False)
    R_, Y_ = np.array(A['R'], float), np.array([[np.nan if v is None else v for v in q] for q in A['Y']], float); na = Y_.shape[1]; an = np.arange(na) * 2 * math.pi / na; k = R_ < 3300; R_, Y_ = R_[k], Y_[k]
    for j in range(1, len(R_)):                                                              # where that model ends the land goes on as it was, a little lower each step
        bad = (Y_[j] <= -1.9) & (Y_[j - 1] > 4) & (R_[j] > 1150); Y_[j][bad] = Y_[j - 1][bad] * .985
    Y_ = Y_ - 15 - R_[:, None] ** 2 / 1.49e7; XY = np.stack([np.sin(an)[None] * R_[:, None], -np.cos(an)[None] * R_[:, None]], -1); V = np.concatenate([XY[..., :1], Y_[..., None], XY[..., 1:]], -1); inn = (np.abs(XY[..., 0]) < 236) & (XY[..., 1] < 214) & (XY[..., 1] > -250); T = []
    for j in range(len(R_) - 1):
        for i in range(na):
            q = [(j, i), (j + 1, i), (j + 1, (i + 1) % na), (j, (i + 1) % na)]
            if all(inn[a] for a in q) or max(Y_[a] for a in q) < -14.6: continue
            I = [a * na + b for a, b in q]; T += [[I[0], I[1], I[2]], [I[0], I[2], I[3]]]
    W = V.reshape(-1, 3); T = np.array(T); f = np.cross(W[T[:, 1]] - W[T[:, 0]], W[T[:, 2]] - W[T[:, 0]]); T[f[:, 1] < 0] = T[f[:, 1] < 0][:, ::-1]; us, inv = np.unique(T.ravel(), return_inverse=True); W = W[us]; T = inv.reshape(-1, 3); N = np.zeros_like(W); f = np.cross(W[T[:, 1]] - W[T[:, 0]], W[T[:, 2]] - W[T[:, 0]]); [np.add.at(N, T[:, i], f) for i in range(3)]; N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); W[:, 1] -= .8; g.add(W, N, W[:, [0, 2]], T, 'landfar', lm=0)
    g.quad((0, -40, 0), (1, -40, 0), (1, -40, -1), (0, -40, -1), 'timber', lm=4)                   # (the packer asks for one sheet of light at least: this one lies under the ground)
    return dict(leaf=(m0, m1))
