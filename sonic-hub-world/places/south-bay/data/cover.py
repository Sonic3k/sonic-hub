#!/usr/bin/env python3
"""What the ground beside the streets he drove is covered with, read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 2022): the asphalt of the yards and car parks the map does not draw, the pale concrete of drives and
forecourts, bare earth, lawns. The map says a lot is `retail`; that its ground is asphalt from the walk to the door, or a lawn with a drive across it, only a picture says. Until now all of it was one colour a square, that of a yard.
   · read <world>       after a bake, in the folder that keeps the pictures (canopy.py get: c_<i>_<j>.jpg near infrared, red, green; beside it, one folder up, kerbs.py's n_<i>_<j>.jpg red, green, blue): cover_seen.json.gz.
                        Half a metre a point, smoothed over 0.6 m: green where the near infrared outweighs the red; else earth where red outweighs blue; else pale (concrete) or dark (asphalt). What a tree, a roof, a car or a shade covers is taken
                        for what lies nearest beside it. Only within REACH of a route's line and on the ground he can walk (canopy.py walks), off the roadways, walks, decks and car parks the tiles have, not in a place built by hand (zones)
                        (w46) and beside the freeways too, within BANKS of a route's line, on the level ground alone — not over an open cut, not under the slope of a bank, both of which wear their own: until 30/12/2026 the ground there was left
                        out whole, and a square of offices with a freeway through it was asphalt from the ramps to the walls, where the picture has bare earth, shrubs and a service road
   · <world>            into the tiles (`a`: + `ac`, how many of them are these), any number of times"""
import collections, gzip, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REACH, BANKS, PX, PAD = 55.0, 100.0, 2.0, 12.0
KIND = {'asphalt': 0, 'concrete': 7 + 32, 'earth': 3, 'lawn': 1}                 # (tilework.js AREA; + 32: laid over what lies round it)
LEAST = {'asphalt': 60.0, 'concrete': 24.0, 'earth': 120.0, 'lawn': 60.0}        # m²

def masks(world, i, j, tiles, zones, far, banks, wide):
    """→ (where something may be laid, the buildings, the squares beside the freeways) over a square and PAD m round it"""
    import cv2, numpy as np
    n = int((T + 2 * PAD) * PX); no = np.zeros((n, n), np.uint8); house = np.zeros((n, n), np.uint8); flat = np.zeros((n, n), np.uint8); S = 16
    def P(q, a, b): return np.array([[int(((x + a * T + PAD) * PX) * S), int(((z + b * T + PAD) * PX) * S)] for x, z in q], np.int32)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            t = tiles.get((i + a, j + b))
            if t is None: continue
            if t.get('h'):                                                        # (`h`: the square with its open cuts taken out)
                for v in t['h']: cv2.fillConvexPoly(flat, P([(v[q] / 10, v[q + 1] / 10) for q in (0, 2, 4)], a, b), 1, shift=4)
            else: cv2.fillPoly(flat, [P([(0, 0), (T, 0), (T, T), (0, T)], a, b)], 1, shift=4)
            for v in t.get('k', []):
                m = (len(v) - 1) // 4; x = z = 0; A, B = [], []
                for q in range(m): x += v[1 + 4 * q]; z += v[2 + 4 * q]; A.append((x / 100, z / 100)); B.append(((x + v[3 + 4 * q]) / 100, (z + v[4 + 4 * q]) / 100))
                if v[0] in (7, 8, 9): continue
                for q in range(m - 1): cv2.fillConvexPoly(no, P([A[q], B[q], B[q + 1], A[q + 1]], a, b), 1, shift=4)
            for v in t.get('o', []) + [q for q in t.get('a', []) if q[0] & 15 not in (1,)]:
                if len(v) >= 7: cv2.fillPoly(no, [P([(v[q] / 10, v[q + 1] / 10) for q in range(1, len(v) - 1, 2)], a, b)], 1, shift=4)
            for v in t.get('c', []):
                x = z = 0; Q = []
                for q in range(1, len(v) - 1, 2): x += v[q]; z += v[q + 1]; Q.append((x / 100, z / 100))
                if len(Q) >= 3: cv2.fillPoly(no, [P(Q, a, b)], 1, shift=4)
            for v in t.get('sl', []):                                             # a run of stalls is asphalt, also where the map draws no car park under it (what reads as a lawn there is a tree over the cars)
                (x, y), (e, g_), (l, m) = v[:2], [q * (v[6] - 1) for q in v[2:4]], v[4:6]; Q = P([(p / 100, q / 100) for p, q in ((x, y), (x + e, y + g_), (x + e + l, y + g_ + m), (x + l, y + m))], a, b); cv2.fillPoly(no, [Q], 1, shift=4); cv2.polylines(no, [Q], True, 1, 3, shift=4)
            for v in t.get('r', []):
                Q = [(v[q] / 10, v[q + 1] / 10) for q in range(2, len(v) - 1, 2)]
                if len(Q) >= 2: cv2.polylines(no, [P(Q, a, b)], False, 1, max(1, int(2 * v[0] / 10 * PX)), shift=4)
            for g in t.get('f', []):
                Q = [(g[q] / 10, g[q + 1] / 10) for q in range(6, len(g) - 3, 4)]
                if len(Q) >= 2: cv2.polylines(no, [P(Q, a, b)], False, 1, max(1, int((g[2] + g[3]) / 10 * PX)), shift=4)
                for q in range(len(Q) - 1):                                       # the slope of a bank, 2 across to 1 down (tilework.js bankAt)
                    (h0, b0), (h1, _) = g[8 + 4 * q:10 + 4 * q], g[12 + 4 * q:14 + 4 * q]; sl = b0 // 281474976710656 % 4
                    if not sl or h0 <= 5 or h1 <= 5: continue
                    ux, uz = Q[q + 1][0] - Q[q][0], Q[q + 1][1] - Q[q][1]; l = math.hypot(ux, uz) or 1; ux, uz = ux / l, uz / l
                    for bit, sg, hw in ((1, -1, g[2] / 10 - (b0 >> 8 & 255) / 10), (2, 1, g[3] / 10 - (b0 >> 16 & 255) / 10)):
                        if sl & bit: e0, e1 = hw + h0 / 50, hw + h1 / 50; cv2.fillConvexPoly(no, P([(Q[q][0] - uz * sg * hw, Q[q][1] + ux * sg * hw), (Q[q + 1][0] - uz * sg * hw, Q[q + 1][1] + ux * sg * hw), (Q[q + 1][0] - uz * sg * e1, Q[q + 1][1] + ux * sg * e1), (Q[q][0] - uz * sg * e0, Q[q][1] + ux * sg * e0)], a, b), 1, shift=4)
            for v in t.get('b', []):
                if len(v) >= 8: cv2.fillPoly(house, [P([(v[q] / 10, v[q + 1] / 10) for q in range(2, len(v) - 1, 2)], a, b)], 1, shift=4)
    no = cv2.erode(no, np.ones((3, 3), np.uint8))                                 # (what is laid runs half a metre in under the walks and the kerbs)
    ok = np.zeros((n, n), np.uint8); bk = np.zeros((n, n), np.uint8); c = int(5 * PX); x0, z0 = i * T - PAD, j * T - PAD
    for a in range(int(x0 // 5), int((x0 + n / PX) // 5) + 1):
        for b in range(int(z0 // 5), int((z0 + n / PX) // 5) + 1):
            by = (a // 2, b // 2) in banks
            if (a, b) in (wide if by else far):
                u, v = int((a * 5 - x0) * PX), int((b * 5 - z0) * PX); ok[max(0, v):max(0, v + c), max(0, u):max(0, u + c)] = 1
                if by: bk[max(0, v):max(0, v + c), max(0, u):max(0, u + c)] = 1
    for z in zones: cv2.fillPoly(ok, [np.array([[int((x - x0) * PX), int((y - z0) * PX)] for x, y in z], np.int32)], 0)
    flat = cv2.erode(cv2.morphologyEx(flat, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)); return (ok > 0) & (no == 0) & (flat > 0), house > 0, bk > 0

def ground(i, j, bk=None):
    """what the picture shows there: 0 not known (a tree, a shade), 1 lawn, 2 earth, 3 concrete, 4 asphalt (bk: beside a freeway, where a dull or a pale brown is earth, and so is what trees and shrubs stand on)"""
    import cv2, numpy as np, canopy as CN
    N, R, G, have, pad = CN.bands(i, j, PAD); n = N.shape[0]; O = np.zeros((n, n, 3), np.uint8); w = int(T * PX); got = np.zeros((n, n), bool)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            f = os.path.join('..', 'n_%d_%d.jpg' % (i + a, j + b))
            if not os.path.exists(f) or (a or b) and not got.any() and False: continue
            I = cv2.imread(f); I = cv2.resize(I, (w, w), interpolation=cv2.INTER_AREA); x0, y0 = int((a * T + PAD) * PX), int((b * T + PAD) * PX); xa, xb, ya, yb = max(0, x0), min(n, x0 + w), max(0, y0), min(n, y0 + w)
            if xb > xa and yb > ya: O[ya:yb, xa:xb] = I[ya - y0:yb - y0, xa - x0:xb - x0]; got[ya:yb, xa:xb] = True
    bl = lambda M, s: cv2.GaussianBlur(M.astype(np.float32), (0, 0), s * PX); nd = bl((N - R) / (N + R + 1), .6); red = bl(R, .6); B_, G_, R_ = (bl(O[..., q], .6) for q in range(3)); V = (B_ + G_ + R_) / 3
    C = np.where(nd > .03, np.where(red < 112, 0, 1), np.where(V < 60, 0, np.where(R_ - B_ > 20, 2, np.where(V > 158, 3, 4)))).astype(np.uint8); C[~(have & got)] = 0
    if bk is not None and bk.any():
        C[bk & (C > 2) & (R_ - B_ > 9)] = 2; C[bk & (C == 0) & (nd > .03) & have & got] = 2; L = cv2.morphologyEx((C == 1).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); C[bk & (C == 1) & (L == 0)] = 2
    return C
def nearest(C, known):
    """the class of the nearest known point, everywhere"""
    import cv2, numpy as np
    _, L = cv2.distanceTransformWithLabels((~known).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); lut = np.zeros(L.max() + 1, np.uint8); lut[L[known]] = C[known]; return lut[L]
def rings(M, least, eps=0.45):
    """the outlines of a mask (points of the picture), each without holes: a hole is joined to the outline by a cut"""
    import cv2, numpy as np
    from shapely.geometry import Polygon, box
    out = []; cs, h = cv2.findContours(M.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if h is None: return out
    for k, c in enumerate(cs):
        if h[0][k][3] >= 0 or cv2.contourArea(c) < least * PX * PX: continue
        e = eps
        while True:
            q = cv2.approxPolyDP(c, e * PX, True)[:, 0]
            if len(q) <= 180: break
            e *= 1.4
        if len(q) < 3: continue
        g = Polygon(q).buffer(0); m = h[0][k][2]
        while m >= 0:
            if cv2.contourArea(cs[m]) >= 9 * PX * PX and len(cs[m]) >= 4: hq = cv2.approxPolyDP(cs[m], e * PX, True)[:, 0]; g = g.difference(Polygon(hq).buffer(0)) if len(hq) >= 3 else g
            m = h[0][m][0]
        todo = list(getattr(g, 'geoms', [g]))
        while todo:                                                                # (an outline of the tiles has no holes: a piece with one is cut in two through it)
            p = todo.pop()
            if p.geom_type != 'Polygon' or p.area < 6 * PX * PX: continue
            if p.interiors: x = Polygon(p.interiors[0]).centroid.x; x0, y0, x1, y1 = p.bounds; todo += [q for s in (box(x0 - 1, y0 - 1, x, y1 + 1), box(x, y0 - 1, x1 + 1, y1 + 1)) for q in getattr(p.intersection(s), 'geoms', [p.intersection(s)])]; continue
            r = list(p.exterior.coords)[:-1]
            if 3 <= len(r) <= 215: out.append(r)
    return out
def read(world):
    import cv2, numpy as np, canopy as CN
    tiles = {}
    for f in os.listdir(os.path.join(world, 'tiles')): t = json.load(open(os.path.join(world, 'tiles', f))); t['a'] = t['a'][:len(t['a']) - t['ac']] if t.get('ac') else t.get('a', []); tiles[(t['i'], t['j'])] = t
    zones = [[(z['ring'][q], z['ring'][q + 1]) for q in range(0, len(z['ring']) - 1, 2)] for z in json.load(open(os.path.join(world, 'zones.json')))]; far, wide, close = CN.near(world, REACH) | CN.walks(world, 20.0), CN.near(world, BANKS), CN.near(world, 25.0) | CN.walks(world, 0.0); rs = os.path.join(HERE, 'roadside_seen.json'); banks = {tuple(c) for c in json.load(open(rs))['cells']} if os.path.exists(rs) else set()
    out, A = [], collections.Counter()
    for i, j in sorted(CN.squares(world)):
        if (i, j) not in tiles or not os.path.exists('c_%d_%d.jpg' % (i, j)) or not os.path.exists(os.path.join('..', 'n_%d_%d.jpg' % (i, j))): A['squares left out'] += 1; continue
        free, house, bk = masks(world, i, j, tiles, zones, far, banks, wide); C = ground(i, j, bk); known = (C > 0) & ~house & free
        if known.sum() < 200: continue
        F = nearest(C, known)
        if bk.any():                                                              # (beside a freeway: no scraps — what is smaller than some 5 m across there is part of what lies round it)
            G = F.copy()
            for c in (3, 4, 1): o = cv2.morphologyEx((F == c).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); G[bk & (F == c) & (o == 0)] = 0
            F = np.where(bk & (G == 0), nearest(G, (G > 0)), F)
        a = int(PAD * PX); w = int(T * PX); K = np.ones((3, 3), np.uint8); disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); paved = tiles[(i, j)].get('g', 1) == 0
        # (w28) a strip under 6.5 m wide between two roadways, away from any house, is planted ground, not asphalt: what is dark there is the shade of its shrubs (Anza Ave beside its frontage road: bare earth with a row of bushes, seen 2022-01)
        fr = free.astype(np.uint8); strip = (fr > 0) & (cv2.morphologyEx(fr, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) == 0) & (cv2.dilate(house.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))) == 0) & ~bk; F[strip & (F == 4)] = 2
        for c, name in ((4, 'asphalt'), (2, 'earth'), (3, 'concrete'), (1, 'lawn')):
            if name == 'lawn' and not paved: continue                            # (the ground of a square of homes is a yard's already)
            M = ((F == c) & free).astype(np.uint8); M = cv2.morphologyEx(M, cv2.MORPH_CLOSE, disc); M = cv2.morphologyEx(M, cv2.MORPH_OPEN, disc); M &= free.astype(np.uint8); M = M[a:a + w, a:a + w]
            for r in rings(M, LEAST[name]):
                if not any((int((i * T + x / PX) // 5), int((j * T + z / PX) // 5)) in close for x, z in r): r = [tuple(map(float, v)) for v in cv2.approxPolyDP(np.array(r, np.float32).reshape(-1, 1, 2), 1.0 * PX, True)[:, 0]]   # (what lies nowhere near his line: to a metre)
                if len(r) < 3: continue
                q = [v for x, z in r for v in (int(round(x / PX * 10)), int(round(z / PX * 10)))]; out.append([i, j, KIND[name]] + q); A[name] += 1; A['points'] += len(r)
    J = {'note': 'what the ground beside the routes is covered with, read off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain) by cover.py: [i, j, the tiles\' kind of area, x, z, … (dm in the square)]', 'areas': out}
    with gzip.GzipFile(os.path.join(HERE, 'cover_seen.json.gz'), 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':')).encode())
    print(dict(A), os.path.getsize(os.path.join(HERE, 'cover_seen.json.gz')) // 1024, 'kB')
def lay(world):
    by = collections.defaultdict(list); J = json.loads(gzip.open(os.path.join(HERE, 'cover_seen.json.gz')).read()); size = {}; n = 0
    for q in J['areas']: by[(q[0], q[1])].append(q[2:])
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        p = os.path.join(world, 'tiles', f); old = open(p).read(); t = json.loads(old); key = (t['i'], t['j']); a = t.get('a', []); k = t.pop('ac', 0); a = a[:len(a) - k] if k else a; new = by.get(key, [])
        if new: t['a'] = a + new; t['ac'] = len(new)
        elif a: t['a'] = a
        else: t.pop('a', None)
        head = ('v', 'i', 'j', 'g'); s = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[key] = len(s)
        if s != old: open(p, 'w').write(s); n += 1
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(len(J['areas']), 'areas,', n, 'tiles written')

if __name__ == '__main__':
    if sys.argv[1] == 'read': read(sys.argv[2])
    else: lay(sys.argv[1])
