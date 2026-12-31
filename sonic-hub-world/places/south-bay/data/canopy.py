#!/usr/bin/env python3
"""The trees along the streets he drove, each where it stands: read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 2022) in near infrared, red and green, and put into a world's tiles in place of the trees a rule
had planted there (one every so many metres behind the walk, some on every lawn: guesses). Where a tree stands and how wide its crown is, is seen; which kind it is, is a guess but where Street View showed it (KINDS, canopy_kinds.json).
   · get <world>        in the folder that keeps the pictures: the squares of 500 m the routes pass, half a metre a point (c_<i>_<j>.jpg: the bands 3, 0, 1)
   · read <world>       in the same folder: canopy_seen.json.gz. What is green in the near infrared ((N - R) / (N + R) over 0.05: neither asphalt, nor a roof, nor a shade is) and dark in the red (a lawn is lighter), smoothed over a metre;
                        into it the largest circle that fits, then the next largest beside it … A crown throws its shade to the west (the pictures were taken in the morning): what is as wide as a tree and throws none is a lawn; what is small
                        and throws none a shrub. The things up in the air lean west in the picture, 0.24 m a metre: the stem stands so much east of its crown's middle
   · since 31/12/2026 what the county's laser survey of 2016 saw goes first (laser.py, laser_seen.json.gz): where each tree and palm stands, how high it is, how wide; the aerial picture says which of them were still there in 2022 and adds what
                        has been planted since. A tree's row then ends with its height in decimetres
   · <world>            into the tiles, after roadside.py and before walkzone.py, any number of times (needs shapely): within REACH of a route's line and WALK of the ground he can walk; not on the freeways' banks (roadside.py), nor in a place built by hand (zones), nor in the
                        1965 streets of El Segundo; a tree frontage_seen.json names stays as it says, with none of these beside it. No stem on a roadway, a drive or in a building, nor where it leaves a walk less than 1.2 m (frontage.py Ground): it
                        stands at the nearest place it may within three metres, or not at all"""
import collections, glob, gzip, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))
REACH, SHRUBS = 60.0, 24.0                                                       # m from a route's line: the trees · the shrubs
WALK = 74.0                                                                      # m round the ground he can walk (zones.json) the same: until 31/12/2026 only the drives' own strip was read, and half the trees of the streets he walks were a rule's
LEAN, PX = 0.24, 2.0
def leans(x):
    """how far what stands up lies beside its foot in that picture, metres east a metre of height: it was put together from strips flown north and south, one over x 3000 and one over x 7000, and leans away from the middle of its own (measured on 5400
    tall crowns the laser survey places, 31/12/2026; until then it was held to lean 0.24 m to the west everywhere, and the trees of Anza Avenue stood a metre and a half, those of Amie Avenue up to four beside where they are)"""
    a, b = (x - 3000.0) / 9000.0, (x - 7000.0) / 6200.0
    return (a,) if x < 4150 else (b,) if x > 4850 else (a, b)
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
    for q in {(x * 5 // T, z * 5 // T) for x, z in walks(world)}: s[q] += 1
    return [q for q, _ in s.most_common()]
def walks(world, m=WALK):
    """the squares of 5 m that lie on the ground he can walk (zones.json) or within m of it"""
    import cv2, numpy as np
    f, out = os.path.join(world, 'zones.json'), set()
    for z in json.load(open(f)) if os.path.exists(f) else []:
        P = np.array(z['ring'], float).reshape(-1, 2); lo, hi = np.floor((P.min(0) - m) / 5).astype(int) - 1, np.ceil((P.max(0) + m) / 5).astype(int) + 1; w, h = hi - lo + 1; M = np.zeros((h, w), np.uint8)
        cv2.fillPoly(M, [np.round((P / 5 - lo) * 16).astype(np.int32)], 1, shift=4); r = int(math.ceil(m / 5)); M = cv2.dilate(M, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) if r else M
        v, u = np.nonzero(M); out.update(zip((u + lo[0]).tolist(), (v + lo[1]).tolist()))
    return out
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
    A, out = collections.Counter(), []; sq = [q for q in squares(world) if os.path.exists('c_%d_%d.jpg' % q)]; far, by = near(world, REACH) | walks(world), near(world, SHRUBS) | walks(world, 10.0)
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
UNIT = {'fig': 2.14, 'round': 2.9, 'gum': 5.1, 'upright': 3.4, 'cypress': 4.4, 'flowering': 1.9, 'pine': 5.0, 'glossy': 2.4, 'shrub': 2.0}
def height(kd, r): return UNIT[kd] * r
def by_shape(x, z, r, h):
    """which of the forms a crown so wide and so high is most like (measured: the laser survey); what was seen from the street goes before it"""
    if h < 2.4: return 'shrub'
    near_ = min(((math.hypot(a - x, b - z), kd) for a, b, kd in HINTS if abs(a - x) < 6 and abs(b - z) < 6 and kd != 'shrub'), default=None)
    if near_ and near_[0] < 6.0: return near_[1]
    q, n = h / max(0.8, r), (int(x * 7) * 73856093 ^ int(z * 7) * 19349663) % 100
    for (x0, x1, z0, z1), share, kd in KINDS:
        if x0 <= x <= x1 and z0 <= z <= z1 and n < share and 0.6 < q * WIDE[kd] / UNIT[kd] < 1.7: return kd
    if q > 9.0: return 'cypress' if r < 1.7 else 'gum'
    if q > 5.4: return 'upright' if h < 8.5 else 'gum' if n < 75 else 'pine'
    if q > 4.3: return 'round' if h < 7.0 else 'pine' if n < 45 else 'gum' if n < 75 else 'round'
    if q > 2.8: return 'round' if n < 70 else 'glossy'
    return 'fig' if n < 58 else 'glossy' if n < 82 else 'round'
WIDE = {'fig': 1.1, 'round': 0.95, 'gum': 0.9, 'upright': 0.65, 'cypress': 0.45, 'flowering': 1.05, 'pine': 1.05, 'glossy': 1.1, 'shrub': 1.0}   # (how wide each form's crown is drawn, its row's radius being one, against the radius laser.py gives: measured on engine/plants.js treeUnit)
HEAD = (2.2, 1.3)                                                                 # m a palm's fronds reach over its trunk's end, the row's height: a fan palm's, a feather palm's (plants.js palmHead)
YOUNG = 7.0                                                                       # m: a tree not so high in 2016 was still growing (he drove there from 2019 to 2022)
TALL = (2.3, 3.05, 5.45, 3.4, 4.3, 2.1, 5.0, 2.05, 3.34, 2.6, 3.2, 2.0, 2.0)      # how high each kind is drawn, its row's radius being one (tilework.js TREE_TALL)
STRIP = 84.0                                                                      # m from a route's line: as far as the laser survey was read (to 90; round the ground he can walk to 80: WALK)
def merged(J, world, A):
    """what the laser survey of 2016 saw, and what the aerial picture of 2022 shows where it saw nothing → [x, z, the crown's radius, 0 a tree | 1 in flower | 2 a shrub | 3 a fan palm | 4 a feather palm, its height or None]"""
    import laser as LZ
    S = LZ.Seen().J; out = []; strip = near(world, STRIP) | walks(world) if S['crowns'] else set(); inside = lambda x, z: (int(x // 5), int(z // 5)) in strip
    cell = lambda x, z: (int(x // 10), int(z // 10)); round_ = lambda by, x, z: [q for i in (-1, 0, 1) for j in (-1, 0, 1) for q in by.get((cell(x, z)[0] + i, cell(x, z)[1] + j), ())]; now, then = collections.defaultdict(list), collections.defaultdict(list)
    for a, b, c, k in J['crowns']:
        if k != 2: now[cell(a / 10, b / 10)].append((a / 10, b / 10, c / 10))
    for q in S['crowns']: then[cell(q[0] / 10, q[1] / 10)].append((q[0] / 10, q[1] / 10, q[3] / 10))
    for x, z, h, r, f, kd in S['crowns']:
        x, z, h, r = x / 10, z / 10, h / 10, r / 10
        if not inside(x, z): continue
        A['seen by the laser'] += 1
        if not kd and 2.4 <= h < YOUNG and all(math.hypot(q[0] - x, q[1] - z) < 0.01 or math.hypot(q[0] - x, q[1] - z) > r + q[2] + 1.0 for q in round_(then, x, z)):   # a young tree that stands alone: how much wider its crown is in the picture of 2022, so much it has grown
            x2 = x + leans(x)[0] * 0.6 * h; c = min((math.hypot(q[0] - x2, q[1] - z), q[2]) for q in round_(now, x2, z)) if round_(now, x2, z) else None
            if c and c[0] < 1.2 + 0.3 * r and c[1] > 1.25 * r: g = min(1.6, c[1] / r); h, r = h * g ** 0.75, r * g; A['young in 2016, wider in 2022: grown by as much'] += 1
        if not kd and h >= 2.4 and r <= 4.5 and h < 1.3 * r:                       # a crown low and wide is several small trees side by side (one alone would be a disc on a stick)
            t = ((int(x * 7) * 73856093 ^ int(z * 7) * 19349663) % 628) / 100; A['low and wide: three side by side'] += 1
            out += [(x + 0.5 * r * math.cos(t + k * 2.094), z + 0.5 * r * math.sin(t + k * 2.094), 0.58 * r, 0, h * (1.0, 0.92, 0.86)[k]) for k in range(3)]; continue
        out.append((x, z, max(0.7, min(r, 7.5)), kd + 2 if kd else 0, h))
    for x, z, r, k, h in S.get('since', []):
        x, z, r, h = x / 10, z / 10, r / 10, h / 10
        if not inside(x, z): continue
        if h >= 0.5: out.append((x, z, r, 2, h)); A['low in 2016: a shrub so high'] += 1
        elif k != 2: out.append((x, z, r, k, min(6.0, 2.0 * r))); A['planted since: a young tree (GUESSED how high)'] += 1
        elif r >= 1.0: out.append((x, z, r, 2, 0.6)); A['green, and no higher than a hand in 2016: low cover'] += 1
    for a, b, c, k in J['crowns']:
        x, z, r = a / 10, b / 10, c / 10
        if not inside(x, z): out.append((x - leans(x)[0] * 0.75 * min(12.0, height(kind_of(x, z, r, k), r)), z, r, k, None))
    return out
def by_hand():
    """(1/1/2027) what the places built by hand in this world pave and plant themselves, and the tiles know nothing of: the ground no tree of this file's may stand on, and their own trees [(x, z, how wide)…]. Since the walking grounds have the survey's trees too, the court on
    N Douglas St had five of them among its tables (he could not get round the planter) and every palm by the towers of N Nash St a broad-leaved tree in its place"""
    from shapely.geometry import LineString, Polygon, box
    P = lambda f: json.load(open(os.path.join(HERE, '..', f), encoding='utf-8')); E, A, G = P('edge.json'), P('anza.json'), P('gardena-streets.json'); al, pk, hs = A['alley'], A['park'], A['house']; out = []
    out += [box(*q).buffer(0.3) for q in E['walk']['area']] + [box(*q[:4]).buffer(0.6) for q in E['court']['hedges']['list']]
    for f in ('att-walk.json', 'att-yard.json'):                                   # (the walk before the towers and the yard beside it: all that grows there was read off the aerial picture and his own)
        d = P(f); R = [q[:4] for q in d['beds'] + d['hedges']] + [[q[0], q[1], q[0], q[1]] for q in d['palms'] + d['trees']]; out.append(box(min(q[0] for q in R), min(q[1] for q in R), max(q[2] for q in R), max(q[3] for q in R)).buffer(2.0))
    out += [Polygon(al['west'] + al['wall'][:5][::-1]), Polygon(hs['outline']).convex_hull.buffer(1.0), Polygon(pk['lot']), Polygon(pk['playground']).buffer(0.5), Polygon(pk['plaza']).buffer(0.3)] + [LineString(q).buffer(1.2) for q in pk['paths']]   # (his alley, his home, the park's lot and paths)
    own = [(q['at'][0], q['at'][1], q['r']) for q in E['court']['olives']] + [(x, z, 2.0) for x, z in E['maple']['trees']] + [(q[1], q[2], q[4]) for q in al['trees'] + pk['trees']] + [(q[0], q[1], q[3]) for q in pk['row']] + [(x, z, 2.2) for x, z in A['spencer']['trees']] + [(t['at'][0], t['at'][1], 0.6 * t['r']) for q in G['streets'] for t in q['trees']]
    return out, own

def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import LineString, Point, Polygon
    from shapely.strtree import STRtree
    from shapely.prepared import prep
    HINTS[:] = json.load(open(os.path.join(HERE, 'canopy_kinds.json')))['rows']; J = json.loads(gzip.open(os.path.join(HERE, 'canopy_seen.json.gz')).read()); sq = {tuple(q) for q in J['squares']}; laser = os.path.exists(os.path.join(HERE, 'laser_seen.json.gz')); far = near(world, STRIP if laser else REACH) | walks(world); tiles = {}
    for i, j in {(i + a, j + b) for i, j in sq for a in (-1, 0, 1) for b in (-1, 0, 1)}:
        f = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if os.path.exists(f): tiles[(i, j)] = json.load(open(f))
    was = {k: json.dumps(t, separators=(',', ':')) for k, t in tiles.items()}; G = FR.Ground(tiles); A = collections.Counter()
    zones = [prep(Polygon([(z['ring'][q], z['ring'][q + 1]) for q in range(0, len(z['ring']) - 1, 2)]).buffer(1.0)) for z in json.load(open(os.path.join(world, 'zones.json')))]
    sites = []
    if laser:
        import world as WD
        sites = [tuple(q) for q in WD.SITE_GROUND] + [(WD.ESA_BOX[0], WD.ESA_BOX[2], WD.ESA_BOX[1], WD.ESA_BOX[3])]
        ground, own_ = by_hand(); gt = STRtree(ground)
    rs = os.path.join(HERE, 'roadside_seen.json'); banks = {tuple(c) for c in json.load(open(rs))['cells']} if os.path.exists(rs) else set(); S = json.load(open(os.path.join(HERE, 'frontage_seen.json')))
    boxes = [q['box'] for q in S.get('street_trees', []) if q.get('box') and (q.get('rows') or q.get('none') or q.get('at'))]                  # (a street whose trees were seen one by one, or that has none: as its rows say)
    named = collections.defaultdict(list)
    for at in [q['at'] for q in S.get('trees', [])] + [e['at'] for q in S.get('street_trees', []) for e in q.get('at') or [] if e.get('at')]: named[(int(at[0] // 10), int(at[1] // 10))].append(at)
    for r_ in json.load(open(os.path.join(HERE, 'planted.json')))['rows']:
        for at in [q[:2] for q in r_.get('palms', [])] + [q[:2] for q in r_.get('trees', [])]: named[(int(at[0] // 10), int(at[1] // 10))].append(at)
    def told(x, z, m): return any(math.hypot(a[0] - x, a[1] - z) < m for i in range(-1, 2) for j in range(-1, 2) for a in named.get((int(x // 10) + i, int(z // 10) + j), ()))
    def paved_there(x, z): p = Point(x, z); return any(ground[q].covers(p) for q in gt.query(p))
    def ours(x, z):
        """whether the trees there are this file's to say"""
        if (int(x // 5), int(z // 5)) not in far or (int(x // T), int(z // T)) not in sq or (int(x // 10), int(z // 10)) in banks: return False
        if any(b[0] - 1 <= x <= b[1] + 1 and b[2] - 1 <= z <= b[3] + 1 for b in boxes): return False      # (a metre round it: a tree on its very edge stood in it once the tile had it in decimetres, 186th Street)
        if laser: return not any(a <= x <= c and b <= z <= d for a, b, c, d in sites) and not paved_there(x, z) and not any(math.hypot(a - x, b - z) < r + 1.2 for a, b, r in own_)      # (31/12/2026: round his home too the trees stand where the laser saw them; the places built by hand keep their own)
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
        if G.why(x, z, 0.25) or deck(x, z) or laser and paved_there(x, z) or any(b[0] <= x <= b[1] and b[2] <= z <= b[3] for b in boxes): return False                 # (nor, moved aside, into a stretch whose trees were seen one by one)
        p = Point(x, z); return not any(B[q].distance(p) < 0.35 for q in bt.query(p.buffer(0.35)))
    def ball(x, z, r):
        """(w28) whether a shrub of radius r may stand there: it is as wide on the ground as in the air — not over a walk or a roadway by more than a hand, nor halfway through a wall (they stood in the walks of Inglewood Ave, and through its garden walls)"""
        d = Point(x, z).buffer(max(0.2, r - 0.2))
        return free(x, z) and not any(G.roads[q].intersects(d) for q in (G.rt.query(d) if G.rt else ())) and not any(G.walks[q][0].intersects(d) for q in (G.wt.query(d) if G.wt else ())) and not any(W[q].distance(Point(x, z)) < 0.88 * r for q in (wt.query(d) if wt is not None else ()))
    new = collections.defaultdict(list); put = collections.defaultdict(list)
    M = merged(J, world, A); by = collections.defaultdict(list)
    for q in M:
        if q[4]: by[(int(q[0] // 10), int(q[1] // 10))].append(q)
    for x, z, r, k, hh in sorted(M, key=lambda q: -q[2]):
        kd = 'palm' if k > 2 else 'shrub' if k == 2 else by_shape(x, z, r, hh) if hh else kind_of(x, z, r, k)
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
        if (i, j) not in tiles: continue
        u, v = int(round((at[0] - i * T) * 10)), int(round((at[1] - j * T) * 10)); A['planted, ' + kd] += 1
        new[(i, j)].append([1, u, v, k - 3, int(round(max(1.5, hh - HEAD[k - 3] * min(1.0, r / 2.4)) * 10)), int(round(max(1.2, min(3.6, r / 0.94)) * 10))] if k > 2 else [0, u, v, CODE[kd], max(8, int(round((r / WIDE[kd] if hh else r) * 10)))] + ([-1, int(round(hh * 10))] if hh else []))
    def measured(q, ox, oz):
        """a tree or a palm a row names: where, and of what kind, the row says; how high and how wide it is, the laser, if it saw one there"""
        x, z = ox + q[1] / 10, oz + q[2] / 10; c = min(((math.hypot(m[0] - x, m[1] - z), m) for i in (-1, 0, 1) for j in (-1, 0, 1) for m in by.get((int(x // 10) + i, int(z // 10) + j), ())), key=lambda m: m[0], default=None)
        if c is None or c[0] > 2.5 or c[1][4] < 2.0: return q
        r, h = c[1][2], c[1][4]
        if q[0] == 1:
            h -= HEAD[1 if q[3] == 1 else 0]
            if not 0.4 < h / (q[4] / 10) < 2.2: return q
            A['palms a row names: their height from the laser'] += 1; return q[:4] + [int(round(h * 10)), int(round(max(1.2, min(3.6, r / 0.94)) * 10))]
        if q[3] == 12 or len(q) > 6: return q
        r = min(r, h / 1.3)                                                       # (wider than that it is its neighbours' leaves too)
        if h < YOUNG and q[3] < len(TALL): g = max(1.0, min(1.6, 0.95 * TALL[q[3]] * q[4] / 10 / h)); h, r = h * g, r * g; A['young in 2016, taller as the row saw it: grown'] += g > 1.02
        A['trees a row names: their height from the laser'] += 1; w = max(0.7 * q[4], min(1.5 * q[4], r * 10 / WIDE.get(next((n for n, c_ in CODE.items() if c_ == q[3]), ''), 1.0))); return q[:4] + [int(round(w)), q[5] if len(q) > 5 else -1, int(round(h * 10))]
    n = 0
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; P = t.get('p', []); own = t.pop('pn', 0); mine = t.pop('pc', 0); tail = P[len(P) - own:] if own else []; P = P[:len(P) - own] if own else P; P = P[:len(P) - mine] if mine else P   # (`pc`: how many of them are this file's, before roadside.py's `pn` at the end)
        keep = [q for q in P if q[0] not in ((0, 1) if laser else (0,)) or not ours(ox + q[1] / 10, oz + q[2] / 10) or told(ox + q[1] / 10, oz + q[2] / 10, 2.6)]; A['trees of a rule taken away'] += len(P) - len(keep); add = new.get((i, j), [])
        if laser: keep = [measured(q, ox, oz) if q[0] in (0, 1) else q for q in keep]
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
