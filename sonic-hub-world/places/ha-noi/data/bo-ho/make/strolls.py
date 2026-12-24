"""python3 strolls.py folder : where people stroll round the lake, and which streets were given to those on foot. Out of the city's own squares (its streets, what is house and what is walk), the lawns and trees of lake.json and
whatever the other scripts noted that stops him (folder/*.solids.json) →
  ../on-foot.json                         the ground closed to wheels on such days, the railings at its ways in (events.py puts them there)
  world/city/strolls.json                 the same rings, and the lines people walk along: `bank` on any day, `foot` in the streets at the week's end, `flowers` in the street of flowers, `garden_…` on the square before the statue of Lý Thái Tổ at each hour (engine/city/street.js walks them)"""
import sys, os, json, glob, math, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); CITY = os.path.join(HERE, '..', '..', '..', 'world', 'city'); sys.path.insert(0, os.path.join(HERE, '..', '..', 'city', 'make'))
from unpack import read, files; from shapely.geometry import LineString, Polygon, Point, box; from shapely.ops import unary_union; from shapely.strtree import STRtree; import cv2
D = json.load(open(HERE + '/../lake.json')); LAKE = Polygon(max(D['lake'], key=len)); LAWN = [Polygon(q[0], q[1:]).buffer(0) for q in D['lawn']]; TREES = np.array([t[:2] for t in D['trees']], float)
S = {}; WAYS = {}
for f in files(CITY, (3000, -1700, 4300, -700)): S.update(read(f))
for (i, j), t in S.items():
    a = 0
    for k in range(len(t['wn'])):
        n = int(t['wn'][k]); p = np.asarray(t['wp'][a:a + n], float) / 100 + [i * 200, j * 200]; a += n; m = int(t['wi'][k]) if k < len(t['wi']) else 255; WAYS.setdefault(t['names'][m] if m < len(t['names']) else '', []).append((p, int(t['wk'][k]), int(t['ww'][k]) / 20))
ways = lambda name, keep=lambda c: True: [(LineString(p), w) for p, k, w in WAYS.get(name, []) if len(p) > 1 and keep(p.mean(0))]
big = lambda g: max(getattr(g, 'geoms', [g]), key=lambda q: q.area); flat = lambda ring, d=1: [round(float(v), d) for q in ring for v in q]
# the streets of the week's end, as the city named them in August 2016, as far as they lie about the lake
WEEK = [('Phố Đinh Tiên Hoàng', None), ('Phố Lê Thái Tổ', None), ('Phố Hàng Khay', None), ('Phố Lê Lai', lambda c: c[0] < 3850), ('Phố Lê Thạch', lambda c: c[0] < 3850), ('Phố Đinh Lễ', lambda c: c[0] < 3860), ('Phố Tràng Tiền', lambda c: c[0] < 3985), ('Phố Trần Nguyên Hãn', lambda c: c[0] < 3700), ('Phố Hàng Dầu', lambda c: c[1] > -1470), ('Phố Lò Sũ', lambda c: c[0] < 3600)]
week = [q for n, k in WEEK for q in ways(n, k or (lambda c: True))]; road = unary_union([l.buffer(w + 1.2, cap_style=2, join_style=1) for l, w in week]).buffer(1.5).buffer(-1.5)
A = Polygon(big(unary_union([l.buffer(7, cap_style=2) for l, w in week] + [LAKE.buffer(14)]).buffer(2)).exterior).simplify(1.2)
hoa = ways('Phố Đinh Tiên Hoàng', lambda c: c[1] > -1401 and c[0] > 3517); B = big(unary_union([l.buffer(8, cap_style=2) for l, w in hoa] + [l.buffer(6) for n in ('Phố Lê Thạch', 'Phố Lê Lai') for l, w in ways(n, lambda c: c[0] < 3790)])); B = Polygon(B.exterior).simplify(1.)
# the ways in: where a street comes over the border
gates = []
for name, L in WAYS.items():
    for p, k, w in L:
        if k & 24 or (k & 3) == 3 or len(p) < 2: continue
        x = LineString(p).intersection(A.exterior)
        for q in getattr(x, 'geoms', [x]):
            if q.is_empty or q.geom_type != 'Point': continue
            l = LineString(p); s = l.project(q); e = np.array(l.interpolate(min(l.length, s + 1)).coords[0]) - np.array(l.interpolate(max(0, s - 1)).coords[0]); e /= np.hypot(*e) + 1e-9
            if not any(math.hypot(q.x - g[0], q.y - g[1]) < 7 for g in gates): gates.append([round(q.x, 2), round(q.y, 2), round(math.degrees(math.atan2(e[0], e[1])), 1), round(w, 2)])
json.dump(dict(note='made by make/strolls.py from OpenStreetMap ways (ODbL) kept in world/city', weekend=flat(list(A.exterior.coords)[:-1]), flowers=flat(list(B.exterior.coords)[:-1]), gates=gates), open(HERE + '/../on-foot.json', 'w'), separators=(',', ':'))
print(len(gates), 'ways in')
# ── the lines ──
def held(names, dated=True):
    o = []
    for f in glob.glob(sys.argv[1] + '/*.solids.json'):
        n = os.path.basename(f)[:-12]
        if names(n): o += [box(q[0], q[2], q[3], q[5]) for q in json.load(open(f)) if q[1] < -11.6]
    return o
EVENT = lambda n: n.startswith(('pho-hoa', 'dai-le', 'di-bo', 'vuon-hoa')); R = 4                                             # four cells a metre
def ground(solids, near=.45, square=None):
    """a grid over the lake and its streets: 0 nobody walks, else what the city says: 1 roadway, 2 walk, 3 lawn; square: one more piece that is paved"""
    x0, z0, x1, z1 = 3000, -1600, 4000, -600; g = np.zeros(((z1 - z0) * R, (x1 - x0) * R), np.uint8)
    q = lambda r: np.round((np.asarray(r, float) - [x0, z0]) * R).astype(np.int32); m = np.zeros_like(g)
    for name, L in WAYS.items():
        for p, k, w in L:
            if k & 24 or len(p) < 2: continue
            cv2.polylines(m, [q(p)], False, 2, int((w + 3.2) * 2 * R))
    for name, L in WAYS.items():
        for p, k, w in L:
            if k & 24 or len(p) < 2 or (k & 3) == 3: continue
            cv2.polylines(m, [q(p)], False, 1, int(w * 2 * R))
    wide = np.zeros_like(g); cv2.fillPoly(wide, [q(LAKE.buffer(24).exterior.coords)], 1); m[(wide > 0) & (m == 0)] = 2
    if square is not None: a = np.zeros_like(g); cv2.fillPoly(a, [q(square)], 1); m[(a > 0) & (m == 0)] = 2
    for l in LAWN: a = np.zeros_like(g); cv2.fillPoly(a, [q(r.coords) for r in [l.exterior, *l.interiors]], 1); m[(a > 0)] = 3
    no = np.zeros_like(g); cv2.fillPoly(no, [q(r) for r in D['lake']], 1)
    for (i, j), t in S.items():                                                                              # houses
        for h in t['hp']: p = np.asarray(h, float).reshape(-1, 2) / 100 + [i * 200, j * 200]; cv2.fillPoly(no, [q(p)], 1)
    for b in solids: b_ = b.bounds; cv2.rectangle(no, tuple(int(v) for v in q(b_[:2])), tuple(int(v) for v in q(b_[2:])), 1, -1)
    for t in TREES: cv2.circle(no, tuple(int(v) for v in q(t)), int(.55 * R), 1, -1)
    no = cv2.dilate(no, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(near * 2 * R) | 1,) * 2)); m[no > 0] = 0; return m, x0, z0
def line(G, base, offs, like, want=0., turn=.7, least=16):
    """the easiest way beside a line `base`: `offs` metres off it, over what `like` says ({1: roadway, 2: walk, 3: lawn} → what a step there costs), as near `want` as may be; in pieces where nobody gets through"""
    m, x0, z0 = G; L = base.length; n = int(L); P = np.array([base.interpolate(s).coords[0] for s in np.arange(n) + .5]); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); T[0], T[-1] = P[1] - P[0], P[-1] - P[-2]; T = np.stack([np.convolve(np.pad(T[:, i], 6, mode='edge'), np.ones(13) / 13, 'valid') for i in (0, 1)], 1); T /= np.hypot(*T.T)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); K = len(offs); O = []; cost = None; back = []
    def end(i):
        nonlocal cost, back
        if len(back) >= least:
            k = int(np.argmin(cost)); q = []
            for u in range(len(back) - 1, -1, -1): q.append(P[i - len(back) + u] + N[i - len(back) + u] * offs[k]); k = back[u][k]
            q = np.array(q[::-1])
            for _ in range(6): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
            O.append(q)
        cost, back = None, []
    for i in range(n):
        X = P[i] + N[i][None] * offs[:, None]; c = ((X - [x0, z0]) * R).astype(int); v = m[np.clip(c[:, 1], 0, m.shape[0] - 1), np.clip(c[:, 0], 0, m.shape[1] - 1)]; own = np.array([like.get(int(q), 1e9) for q in v]) + abs(offs - want) * .05
        if cost is None: 
            if own.min() < 1e8: cost = own.copy(); back = [np.arange(K)]
            continue
        st = np.stack([np.where(np.arange(K) - d >= 0, np.roll(cost, d), 1e9) if d > 0 else np.where(np.arange(K) - d < K, np.roll(cost, d), 1e9) if d < 0 else cost for d in (0, 1, -1)]) + np.array([0, turn, turn])[:, None]; b = st.argmin(0); new = st.min(0) + own
        if new.min() > 1e8: end(i); continue
        cost = np.minimum(new, 1e9); back.append(np.arange(K) - np.array([0, 1, -1])[b])
    end(n); return O
out = dict(bank=[], foot=[], flowers=[]); solids = held(lambda n: not EVENT(n)); G0 = ground(solids)
shore = LAKE.buffer(3.2, join_style=1).simplify(.4).exterior; shore = LineString(shore.coords); o = np.arange(-2.4, 5.0, .25)
for want in (0., 2.2): out['bank'] += line(G0, shore, o if want == 0 else np.arange(-2.4, 7., .25), {2: 0., 3: .8}, want)
outer = LineString(LAKE.buffer(12, join_style=1).simplify(.6).exterior.coords)
for want in (0., 4.): out['bank'] += line(G0, outer, np.arange(-5., 12., .25), {2: 0., 3: 1.2}, want)
def chain(L):
    """ways of one name put end to end"""
    from shapely.ops import linemerge; m = linemerge([l for l, w in L]); return [g for g in getattr(m, 'geoms', [m]) if g.length > 24]
G1 = ground(solids + held(lambda n: n.startswith(('di-bo', 'dai-le'))), .5); G2 = ground(solids + held(lambda n: n.startswith('pho-hoa')), .5)
for name, keep in WEEK:
    for c in chain(ways(name, keep or (lambda c: True))):
        for a in ((-5.4, -2.6, 0., 2.6, 5.4) if 'Tiên Hoàng' in name else (-3., 0., 3.)): out['foot'] += [q for q in line(G1, c, np.arange(a - 2.4, a + 2.5, .3), {1: 0., 2: .4}, a) if A.contains(LineString(q).centroid)]
for c in chain(hoa):
    for a in (-6.6, -4.6, 4.6, 6.6): out['flowers'] += line(G2, c, np.arange(a - 1.8, a + 1.9, .3), {1: 0., 2: .4}, a)
# the square before the statue of Lý Thái Tổ (big.py: statue; garden.py: who stands there at each hour): along both its sides and its middle, across it before the steps and by the street, askew
C0, TH = np.array([3804.6, -1091.8]), math.atan2(-.962, .273); at_ = lambda x, z: tuple(C0 + [x * math.cos(TH) + z * math.sin(TH), -x * math.sin(TH) + z * math.cos(TH)])
for hour in ('sang', 'chieu', 'toi', 'nghi'):
    Gq = ground(solids + held(lambda n: n == 'vuon-hoa-' + hour), .4, [at_(x, z) for x, z in ((-21, 25.8), (21, 25.8), (21, 82), (-21, 82))]); out['garden_' + hour] = []
    for a, b, w in (((-13.6, 82), (-13.6, 27), 2.6), ((13.6, 82), (13.6, 27), 2.6), ((0, 82), (0, 27), 4.5), ((-15, 28), (15, 28), 1.4), ((-14, 67), (14, 67), 3.), ((-12, 74), (11, 28), 3.)): out['garden_' + hour] += line(Gq, LineString([at_(*a), at_(*b)]), np.arange(-w, w + .01, .25), {2: 0., 1: .3, 3: 6.}, 0, least=10)
thin = lambda q: flat(LineString(q).simplify(.12).coords, 2); o = dict(note='made by data/bo-ho/make/strolls.py', rings=dict(weekend=flat(list(A.exterior.coords)[:-1]), flowers=flat(list(B.exterior.coords)[:-1])), lanes={k: [thin(q) for q in v] for k, v in out.items()})
json.dump(o, open(CITY + '/strolls.json', 'w'), separators=(',', ':')); print({k: (len(v), round(sum(LineString(q).length for q in v))) for k, v in out.items()}, os.path.getsize(CITY + '/strolls.json') // 1000, 'kB')
