#!/usr/bin/env python3
"""The trees along the streets he drove, each where it stands: read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 2022) in near infrared, red and green, and put into a world's tiles in place of the trees a rule
had planted there (one every so many metres behind the walk, some on every lawn: guesses). Where a tree stands and how wide its crown is, is seen; which kind it is, is a guess but where Street View showed it (KINDS, canopy_kinds.json).
   · get <world>        in the folder that keeps the pictures: the squares of 500 m the routes pass, half a metre a point (c_<i>_<j>.jpg: the bands 3, 0, 1)
   · read <world>       in the same folder: canopy_seen.json.gz. What is green in the near infrared ((N - R) / (N + R) over 0.05: neither asphalt, nor a roof, nor a shade is) and dark in the red (a lawn is lighter), smoothed over a metre;
                        into it the largest circle that fits, then the next largest beside it … A crown throws its shade to the west (the pictures were taken in the morning): what is as wide as a tree and throws none is a lawn; what is small
                        and throws none a shrub. The things up in the air lean west in the picture, 0.24 m a metre: the stem stands so much east of its crown's middle
   · <world>            into the tiles, after roadside.py and before walkzone.py, any number of times (needs shapely): within REACH of a route's line; not on the freeways' banks (roadside.py), nor in a place built by hand (zones), nor in the
                        1965 streets of El Segundo; a tree frontage_seen.json names stays as it says, with none of these beside it. No stem on a roadway, a drive or in a building, nor where it leaves a walk less than 1.2 m (frontage.py Ground): it
                        stands at the nearest place it may within three metres, or not at all"""
import collections, glob, gzip, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))
REACH, SHRUBS = 60.0, 24.0                                                       # m from a route's line: the trees · the shrubs
LEAN, PX = 0.24, 2.0
RMAX, RMIN = 5.6, 1.0                                                            # m: the widest crown, the least
KINDS = [((3112.0, 3134.0, 4340.0, 5440.0), 80, 'round'), ((2960.0, 3110.0, 6330.0, 7110.0), 80, 'glossy'), ((3134.0, 3300.0, 6330.0, 7110.0), 80, 'glossy'), ((2700.0, 3096.0, 7112.0, 7134.0), 90, 'glossy'),   # (Street View 2021–2022: the jacarandas on Inglewood Avenue's east side, the magnolias of 182nd … 186th Street and of 190th Street's north side)
         ((3084.0, 3116.0, 6130.0, 6320.0), 100, 'gum'), ((3086.0, 3100.0, 5120.0, 5460.0), 90, 'glossy'), ((3100.0, 3112.0, 5560.0, 5830.0), 80, 'round')]   # (the row of gums before the school's field; the small dark street trees of Inglewood Avenue's west side; the median's)
CODE = {'fig': 0, 'round': 1, 'gum': 2, 'upright': 3, 'cypress': 4, 'flowering': 5, 'pine': 6, 'glossy': 9, 'shrub': 12}   # (world.py TREE_KINDS)

def routes(world):
    """the routes' lines, a point every five metres"""
    out = []
    for f in sorted(glob.glob(os.path.join(world, 'routes', '*.json'))):
        p = json.load(open(f))['pts']; out.append([(p[2 * k] / 1000, p[2 * k + 1] / 1000) for k in range(0, len(p) // 2, 10)])
    return out
def squares(world, m=REACH):
    s = collections.Counter()
    for P in routes(world):
        for q in {(int((x + a) // T), int((z + b) // T)) for x, z in P for a in (-m, 0, m) for b in (-m, 0, m)}: s[q] += 1
    return [q for q, _ in s.most_common()]
def near(world, m):
    """the squares of 5 m that lie within m of a route's line"""
    n = int(m // 5) + 1; disc = [(a, b) for a in range(-n, n + 1) for b in range(-n, n + 1) if (a * a + b * b) * 25 <= m * m]; seen = {(int(x // 5), int(z // 5)) for P in routes(world) for x, z in P}
    return {(i + a, j + b) for i, j in seen for a, b in disc}

# ── the pictures ──
def get(world):
    import time, urllib.parse, urllib.request
    KX, KZ, URL = 92372.14, 110574.0, 'https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer/exportImage?'
    for i, j in squares(world):
        f = 'c_%d_%d.jpg' % (i, j)
        if os.path.exists(f): continue
        a = dict(bbox='%f,%f,%f,%f' % (i * T / KX - 118.395, 33.92290 - (j + 1) * T / KZ, (i + 1) * T / KX - 118.395, 33.92290 - j * T / KZ), bboxSR=4326, imageSR=4326, size='1000,1000', format='jpg', compressionQuality='90', f='image', adjustAspectRatio='false', bandIds='3,0,1', interpolation='RSP_BilinearInterpolation')
        for t in range(4):
            try:
                b = urllib.request.urlopen(urllib.request.Request(URL + urllib.parse.urlencode(a), headers={'User-Agent': 'places-check/1'}), timeout=100).read(); assert b[:2] == b'\xff\xd8'; open(f, 'wb').write(b); print(f, flush=True); break
            except Exception as e: print(f, str(e)[:60], flush=True); time.sleep(4)
def bands(i, j, pad=30.0):
    """a square and `pad` m round it: near infrared, red, green, PX points a metre, and where there is a picture"""
    import cv2, numpy as np
    n = int((T + 2 * pad) * PX); O = np.zeros((n, n, 3), np.uint8); have = np.zeros((n, n), bool); w = int(T * PX)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            f = 'c_%d_%d.jpg' % (i + a, j + b)
            if not os.path.exists(f): continue
            I = cv2.imread(f); x0, y0 = int((a * T + pad) * PX), int((b * T + pad) * PX); xa, xb, ya, yb = max(0, x0), min(n, x0 + w), max(0, y0), min(n, y0 + w)
            if xb > xa and yb > ya: O[ya:yb, xa:xb] = I[ya - y0:yb - y0, xa - x0:xb - x0]; have[ya:yb, xa:xb] = True
    return O[..., 2].astype(np.float32), O[..., 1].astype(np.float32), O[..., 0].astype(np.float32), have, pad
def crowns(i, j):
    """→ [x, z, the crown's radius, 0 a tree | 1 a jacaranda in flower | 2 a shrub]"""
    import cv2, numpy as np
    N, R, G, have, pad = bands(i, j); bl = lambda M, s: cv2.GaussianBlur(M, (0, 0), s * PX); nd = bl((N - R) / (N + R + 1), .8); Rs, Gs, dark = bl(R, .8), bl(G, .8), bl(R, .7)
    M = ((nd > .05) & (Rs < 112) & have).astype(np.uint8); M = cv2.morphologyEx(M, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); out = []
    while True:
        D = cv2.distanceTransform(np.pad(M, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]; used = np.zeros_like(M); got = 0
        for q in np.argsort(-D.ravel())[:20000]:
            y, x = divmod(int(q), M.shape[1]); d = D[y, x] / PX
            if d < RMIN * .8: break
            if used[y, x]: continue
            r = min(RMAX * (.62 + .38 * ((x * 73856093 ^ y * 19349663) % 997) / 997), d * 1.15); k = int(max(1, r * .7 * PX)); s = (slice(max(0, y - k), y + k + 1), slice(max(0, x - k), x + k + 1))   # (no two alike: how wide each is within a grove is not seen)
            shade = min(float(dark[max(0, y - 2):y + 3, max(0, int(x - (r + o) * PX) - 1):max(1, int(x - (r + o) * PX) + 2)].mean()) for o in (.8, 1.6, 2.4, 3.4, 4.6) if x - (r + o) * PX > 2) if x > (r + 6) * PX else 0.0
            cv2.circle(used, (x, y), int((r + min(RMAX, r) * .9) * PX), 1, -1); cv2.circle(M, (x, y), int(r * .92 * PX) + 1, 0, -1); got += 1; X, Z = i * T - pad + (x + .5) / PX, j * T - pad + (y + .5) / PX
            if not (i * T <= X < i * T + T and j * T <= Z < j * T + T): continue
            tree = shade < 100 and r >= 1.7 or shade < 75 and r >= 1.2; flower = float(Gs[s].mean() - Rs[s].mean()) < -2 and float(Rs[s].mean()) > 80
            if tree: out.append((X, Z, r, 1 if flower else 0))
            elif r < 1.8: out.append((X, Z, r, 2))
        if not got: break
    return out
def read(world):
    A, out = collections.Counter(), []; sq = [q for q in squares(world) if os.path.exists('c_%d_%d.jpg' % q)]; far, by = near(world, REACH), near(world, SHRUBS)
    for i, j in sorted(sq):
        for x, z, r, k in crowns(i, j):
            if (int(x // 5), int(z // 5)) in (by if k == 2 else far): out.append([int(round(x * 10)), int(round(z * 10)), int(round(r * 10)), k]); A[('trees', 'in flower', 'shrubs')[k]] += 1
    J = {'note': 'the crowns along the routes, read off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain) by canopy.py: [x, z, the crown\'s radius (dm), 0 a tree | 1 a jacaranda in flower | 2 a shrub]; squares: the squares of 500 m that were looked at', 'squares': sorted(sq), 'crowns': out}
    with gzip.GzipFile(os.path.join(HERE, 'canopy_seen.json.gz'), 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':')).encode())
    print(dict(A), len(sq), 'squares', os.path.getsize(os.path.join(HERE, 'canopy_seen.json.gz')) // 1024, 'kB')

# ── into the tiles ──
HINTS = []                                                                       # canopy_kinds.json: [x, z, kind], seen from the street, to some metres
def kind_of(x, z, r, k):
    k = 0 if k == 1 else k                                                       # (a jacaranda is green but for May and June: a round tree)
    h_ = min(((math.hypot(a - x, b - z), kd) for a, b, kd in HINTS if abs(a - x) < 9 and abs(b - z) < 9), default=None)
    if h_ and h_[0] < 9.0 and (k != 2) == (h_[1] != 'shrub'): return h_[1]
    if k == 2: return 'shrub'
    h = (int(x * 7) * 73856093 ^ int(z * 7) * 19349663) % 100
    for (x0, x1, z0, z1), share, kd in KINDS:
        if x0 <= x <= x1 and z0 <= z <= z1 and h < share: return kd
    if r > 4.0: return 'fig' if h < 60 else 'round' if h < 85 else 'gum'
    return 'round' if h < 62 else 'fig' if h < 76 else 'glossy' if h < 90 else 'gum' if r > 2.6 else 'round'
def height(kd, r): return {'fig': 2.14, 'round': 2.9, 'gum': 5.1, 'upright': 3.4, 'cypress': 4.4, 'flowering': 1.9, 'pine': 5.0, 'glossy': 2.4, 'shrub': 2.0}[kd] * r
def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import LineString, Point, Polygon
    from shapely.strtree import STRtree
    from shapely.prepared import prep
    HINTS[:] = json.load(open(os.path.join(HERE, 'canopy_kinds.json')))['rows']; J = json.loads(gzip.open(os.path.join(HERE, 'canopy_seen.json.gz')).read()); sq = {tuple(q) for q in J['squares']}; far = near(world, REACH); tiles = {}
    for i, j in {(i + a, j + b) for i, j in sq for a in (-1, 0, 1) for b in (-1, 0, 1)}:
        f = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if os.path.exists(f): tiles[(i, j)] = json.load(open(f))
    was = {k: json.dumps(t, separators=(',', ':')) for k, t in tiles.items()}; G = FR.Ground(tiles); A = collections.Counter()
    zones = [prep(Polygon([(z['ring'][q], z['ring'][q + 1]) for q in range(0, len(z['ring']) - 1, 2)]).buffer(1.0)) for z in json.load(open(os.path.join(world, 'zones.json')))]
    rs = os.path.join(HERE, 'roadside_seen.json'); banks = {tuple(c) for c in json.load(open(rs))['cells']} if os.path.exists(rs) else set(); S = json.load(open(os.path.join(HERE, 'frontage_seen.json')))
    boxes = [q['box'] for q in S.get('street_trees', []) if q.get('box') and (q.get('rows') or q.get('none') or q.get('at'))]                  # (a street whose trees were seen one by one, or that has none: as its rows say)
    named = collections.defaultdict(list)
    for at in [q['at'] for q in S.get('trees', [])] + [e['at'] for q in S.get('street_trees', []) for e in q.get('at') or [] if e.get('at')]: named[(int(at[0] // 10), int(at[1] // 10))].append(at)
    def told(x, z, m): return any(math.hypot(a[0] - x, a[1] - z) < m for i in range(-1, 2) for j in range(-1, 2) for a in named.get((int(x // 10) + i, int(z // 10) + j), ()))
    def ours(x, z):
        """whether the trees there are this file's to say"""
        if (int(x // 5), int(z // 5)) not in far or (int(x // T), int(z // T)) not in sq or (int(x // 10), int(z // 10)) in banks: return False
        if any(b[0] <= x <= b[1] and b[2] <= z <= b[3] for b in boxes): return False
        p = Point(x, z); return not any(q.contains(p) for q in zones)
    B, H, W = [], [], []                                                           # (buildings, hedges, walls and fences)
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T
        for b in t.get('b', []):
            P = [(ox + b[k] / 10, oz + b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]
            if len(P) >= 3: g = Polygon(P); B.append(g if g.is_valid else g.buffer(0))
        for b in t.get('bl', []):
            if len(b) >= 6: (H if b[0] % 16 in (4, 5) else W).append(LineString([(ox + b[k] / 10, oz + b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]))
    bt, ht, wt = STRtree(B), STRtree(H) if H else None, STRtree(W) if W else None
    from roadside import by_decks
    deck = by_decks(tiles, 2.1)                                                    # (no trunk that would come up through a raised deck's barrier)
    def free(x, z):
        if G.why(x, z, 0.25) or deck(x, z): return False
        p = Point(x, z); return not any(B[q].distance(p) < 0.35 for q in bt.query(p.buffer(0.35)))
    def ball(x, z, r):
        """(w28) whether a shrub of radius r may stand there: it is as wide on the ground as in the air — not over a walk or a roadway by more than a hand, nor halfway through a wall (they stood in the walks of Inglewood Ave, and through its garden walls)"""
        d = Point(x, z).buffer(max(0.2, r - 0.2))
        return free(x, z) and not any(G.roads[q].intersects(d) for q in (G.rt.query(d) if G.rt else ())) and not any(G.walks[q][0].intersects(d) for q in (G.wt.query(d) if G.wt else ())) and not any(W[q].distance(Point(x, z)) < 0.88 * r for q in (wt.query(d) if wt is not None else ()))
    new = collections.defaultdict(list); put = collections.defaultdict(list)
    for a, b, c, k in sorted(J['crowns'], key=lambda q: -q[2]):
        x, z, r = a / 10, b / 10, c / 10; kd = kind_of(x, z, r, k); x += LEAN * 0.65 * min(12.0, height(kd, r))
        if not ours(x, z): continue
        if told(x, z, max(2.2, 0.75 * r)): A['beside a tree the rows name: left to it'] += 1; continue
        if r < 2.2 and ht is not None and any(H[q].distance(Point(x, z)) < 1.3 for q in ht.query(Point(x, z).buffer(1.3))): A['a hedge, there already'] += 1; continue
        at = None
        for d in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
            for q in range(1 if d == 0 else 12):
                X, Z = x + math.cos(q * math.pi / 6) * d, z + math.sin(q * math.pi / 6) * d
                if free(X, Z): at = (X, Z); break
            if at or (k == 2 and d >= 1.0): break
        if kd == 'shrub':                                                          # (its place first, then its size: as big as it was read where it fits within 1.5 m, else smaller)
            at = None
            for f in (1.0, 0.8, 0.62, 0.45):
                if r * f < 0.45 and f < 1: break
                for d in (0.0, 0.5, 1.0, 1.5):
                    at = next(((X, Z) for X, Z in ((x + math.cos(q * math.pi / 6) * d, z + math.sin(q * math.pi / 6) * d) for q in range(1 if d == 0 else 12)) if ball(X, Z, r * f)), None)
                    if at: break
                if at: A['shrubs made smaller to fit'] += f < 1; r *= f; break
        if not at: A['no room for the stem, left out (%s)' % ('a shrub' if k == 2 else 'a tree')] += 1; continue
        if any(math.hypot(at[0] - u, at[1] - v) < 0.55 * min(r, w) for i in (-1, 0, 1) for j in (-1, 0, 1) for u, v, w in put.get((int(at[0] // 12) + i, int(at[1] // 12) + j), ())): A['two stems at one place: one'] += 1; continue
        put[(int(at[0] // 12), int(at[1] // 12))].append((at[0], at[1], r)); i, j = int(at[0] // T), int(at[1] // T)
        if (i, j) in tiles: new[(i, j)].append([0, int(round((at[0] - i * T) * 10)), int(round((at[1] - j * T) * 10)), CODE[kd], max(8, int(round(r * 10)))]); A['planted, ' + kd] += 1
    n = 0
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; P = t.get('p', []); own = t.pop('pn', 0); mine = t.pop('pc', 0); tail = P[len(P) - own:] if own else []; P = P[:len(P) - own] if own else P; P = P[:len(P) - mine] if mine else P   # (`pc`: how many of them are this file's, before roadside.py's `pn` at the end)
        keep = [q for q in P if q[0] != 0 or not ours(ox + q[1] / 10, oz + q[2] / 10) or told(ox + q[1] / 10, oz + q[2] / 10, 2.6)]; A['trees of a rule taken away'] += len(P) - len(keep); add = new.get((i, j), [])
        t['p'] = keep + add + tail
        if add: t['pc'] = len(add)
        if own: t['pn'] = own
        if not t['p']: t.pop('p')
        head = ('v', 'i', 'j', 'g'); s = json.dumps({**{k: t[k] for k in head if k in t}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':'))
        if s != was[(i, j)]: open(os.path.join(world, 'tiles', '%d_%d.json' % (i, j)), 'w').write(s); n += 1; was[(i, j)] = s
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']:
        if (q[0], q[1]) in was: q[2] = len(was[(q[0], q[1])])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print({k: A[k] for k in sorted(A)}, n, 'tiles written')

if __name__ == '__main__':
    if sys.argv[1] == 'get': get(sys.argv[2])
    elif sys.argv[1] == 'read': read(sys.argv[2])
    else: lay(sys.argv[1])
