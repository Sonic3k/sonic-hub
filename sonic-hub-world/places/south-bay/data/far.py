"""far.py: what stands beyond the squares held round the eye — the city out to four or five kilometres, the hills and the
mountains round the basin, the towers of the skylines — for engine/world/far.js.

    python3 far.py hills        from the elevations of the U.S. Geological Survey (3D Elevation Program, public domain) and
                                the towers' outlines and heights in OpenStreetMap, both fetched into the folder it is run
                                in: far_hills.json.gz beside this file (kept in git: nothing is fetched again)
    python3 far.py ring         the buildings of the squares the map was not fetched for and that are seen from a road of his: OpenStreetMap's
                                outlines, heights and years, by the Overpass interface, into the folder it is run in: far_ring.json.gz beside this file
    python3 far.py ../world     after a bake, once the tiles are laid: world/far/ — far.json, hills.bin, <I>_<J>.bin

THE CITY. Of every square of the tiles: each building of at least LEAST m² (or 6 m high) as one box — the smallest
rectangle round its outline; one that fills less than SOLID of that, several —, its height, the colour of its walls and of its roof, each tree whose crown is 3 m and more
across the middle, each palm, each street lamp (a point of light after dark). Four by four squares a file:
  for each of the 16 squares (j first): u16 boxes, trees, palms, lamps; then
  a box   u16 x, z (decimetres in the square) · u8 half length, half width (half metres) · u8 its turn (180° in 256) ·
          u8 height (half metres) · u8 wall, roof (numbers in far.json `walls`, `roofs`); the biggest first
  a tree  u16 x, z · u8 the crown's radius (dm) · u8 its kind, or where its height was measured (laser.py) 32 and that in quarters of a metre
  a palm  u16 x, z · u8 height (dm) · u8 0
  a lamp  u16 x, z
THE RING. Round the squares of the tiles, out to SEE from any road he can drive: the same of OpenStreetMap's buildings, without
colours (a kind's, by eye), and trees and lamps strewn among the homes, as many as the known streets have (GUESSED).
THE HILLS. Triangles fitted to the ground's height (its error at most `tol`), y the height over the flat ground this world
stands on, less what the round earth hides at that distance (refraction 0.17), coloured by nothing but height and slope
(engine/world/far.js gives them the hour's air). hills.bin: for each range in far.json `hills` [name, vertices, triangles]:
i16 x, z in 4 m · i16 y in dm · u16 the triangles' corners.
Nothing here is a picture: outlines, heights and places only.
"""
import sys, os, re, json, gzip, math, struct, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SEEN, RING = os.path.join(HERE, 'far_hills.json.gz'), os.path.join(HERE, 'far_ring.json.gz')
LAT0, LON0 = 33.92290, -118.39500; KX = math.cos(math.radians(LAT0)) * 111320.0; KZ = 110574.0; T = 500.0
WALL_OF = {2: (72, 84, 98), 3: (178, 178, 174), 4: (198, 197, 192), 5: (206, 197, 181), 6: (188, 186, 180), 7: (207, 197, 179), 12: (205, 201, 191)}   # (a building with no colour of its own: by its kind, as tilework.js draws them, by eye; a home's is far.js's)
LEAST = 100.0; SOLID = 0.72; SEE = 3500.0; LAST = 2022; CROWN = 30; GROUND = 26.0                                          # (GROUND: how high the plain really lies, m: the median of the elevations over it, 23 to 30)
EYE = (3500.0, 4000.0); R_EARTH = 6371000.0 / (1 - 0.17)
DEMS = {'plain': (-118.47, 33.76, -118.21, 34.00, 260, 266), 'pv': (-118.46, 33.69, -118.24, 33.84, 384, 256), 'north': (-119.10, 33.90, -117.20, 34.50, 350, 133), 'east': (-118.10, 33.55, -117.30, 34.00, 150, 100), 'cat': (-118.64, 33.28, -118.26, 33.50, 90, 62)}
# name, elevations, least height drawn, the error allowed, points at most
HILLS = [('palos verdes', 'pv', 44.0, 5.0, 2600), ('north', 'north', 150.0, 26.0, 3600), ('east', 'east', 170.0, 22.0, 900), ('catalina', 'cat', 8.0, 16.0, 350)]
SKY = {'dtla': (-118.2625, 34.0445, -118.2505, 34.0555), 'century-city': (-118.4215, 34.0530, -118.4095, 34.0620), 'long-beach': (-118.2000, 33.7635, -118.1845, 33.7730), 'wilshire-1': (-118.3110, 34.0585, -118.2960, 34.0650), 'wilshire-2': (-118.2960, 34.0560, -118.2800, 34.0640), 'westwood': (-118.4620, 34.0480, -118.4420, 34.0610)}
TALL = 70.0


def get(url, f):
    """one file, fetched once"""
    import urllib.request, time
    if not os.path.exists(f):
        r = urllib.request.Request(url, headers={'User-Agent': 'sonic-hub-world/1.0 (a private memory project)'}); b = urllib.request.urlopen(r, timeout=100).read(); open(f, 'wb').write(b); time.sleep(2)
    return f


def dem(n):
    import cv2, urllib.parse
    a, b, c, d, w, h = DEMS[n]; q = dict(bbox=f'{a},{b},{c},{d}', bboxSR=4326, imageSR=4326, size=f'{w},{h}', format='tiff', pixelType='F32', interpolation='RSP_BilinearInterpolation', adjustAspectRatio='false', f='image')
    A = cv2.imread(get('https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage?' + urllib.parse.urlencode(q), n + '.tif'), cv2.IMREAD_UNCHANGED).astype(float)
    lon = a + (np.arange(w) + 0.5) * (c - a) / w; lat = d - (np.arange(h) + 0.5) * (d - b) / h
    return A, (lon - LON0) * KX, (LAT0 - lat) * KZ


def fit(A, X, Z, least, tol, most):
    """a net of triangles on a grid of heights: the points where it is furthest off are put in, some at a time, until none is off by more than tol → vertices [x, z, y], triangles"""
    from scipy.spatial import Delaunay
    from scipy.interpolate import LinearNDInterpolator
    h, w = A.shape; A = np.maximum(A, 0.0); gx, gz = np.meshgrid(np.arange(w), np.arange(h)); P = np.column_stack([gx.ravel(), gz.ravel()]).astype(float); V = A.ravel(); high = (A > least * 0.6).ravel()
    s = max(4, w // 16); on = {(i, j) for j in list(range(0, h, s)) + [h - 1] for i in list(range(0, w, s)) + [w - 1]}
    while True:
        Q = np.array(sorted(on), float); k = (Q[:, 1] * w + Q[:, 0]).astype(int); e = np.abs(LinearNDInterpolator(Q, V[k])(P) - V); e[~high] *= 0.15; e = np.nan_to_num(e).reshape(h, w)
        if e.max() < tol or len(on) >= most: break
        n = max(40, len(on) // 5); E = e.copy(); put = 0
        for f in np.argsort(-E.ravel())[:n * 12]:                                  # (the worst first, none beside one just put in)
            j, i = divmod(int(f), w)
            if e[j, i] < tol or put >= n: break
            if E[j, i] < 0: continue
            on.add((i, j)); put += 1; E[max(0, j - 2):j + 3, max(0, i - 2):i + 3] = -1
        if not put: break
    D = Delaunay(Q); k = (Q[:, 1] * w + Q[:, 0]).astype(int); y = V[k]; x, z = X[Q[:, 0].astype(int)], Z[Q[:, 1].astype(int)]
    tri = [t for t in D.simplices if max(y[t]) > least]
    use = sorted({int(v) for t in tri for v in t}); no = {v: a for a, v in enumerate(use)}
    return [[round(float(x[v]), 1), round(float(z[v]), 1), round(float(y[v]), 1)] for v in use], [[no[int(v)] for v in t] for t in tri], float(e.max())


def towers():
    """the towers of the skylines: [x, z, length, width, turn (degrees), height, the year it was finished or 0]"""
    import cv2, xml.etree.ElementTree as ET
    out = []
    for n, (a, b, c, d) in SKY.items():
        R = ET.parse(get(f'https://api.openstreetmap.org/api/0.6/map?bbox={a},{b},{c},{d}', n + '.osm')).getroot(); N = {e.get('id'): ((float(e.get('lon')) - LON0) * KX, (LAT0 - float(e.get('lat'))) * KZ) for e in R if e.tag == 'node'}; k = 0
        for e in R:
            t = {q.get('k'): q.get('v') for q in e.findall('tag')} if e.tag == 'way' else {}
            if 'building' not in t: continue
            try: h = float((t.get('height') or '').split()[0].replace("'", ''))
            except (ValueError, IndexError):
                try: h = float(t.get('building:levels')) * 3.9
                except (ValueError, TypeError): h = 0.0
            P = [N[q.get('ref')] for q in e.findall('nd') if q.get('ref') in N]
            if h < TALL or len(P) < 4: continue
            (x, z), (l, w), r = cv2.minAreaRect(np.array([(x - P[0][0], z - P[0][1]) for x, z in P], np.float32)); y0 = ''.join(q for q in (t.get('start_date') or '')[:4] if q.isdigit())
            if min(l, w) < 12: continue
            out.append([round(float(x + P[0][0])), round(float(z + P[0][1])), round(float(l)), round(float(w)), round(float(r)), round(h), int(y0) if len(y0) == 4 else 0]); k += 1
        print(n, k, 'towers')
    return out


def land():
    """land or sea, square by square (500 m), for 24 km by 27 round the streets: more than half of a square's ground at sea level is sea"""
    i0, j0, nx, nz = -14, -16, 48, 54; D = [dem(n) for n in ('plain', 'pv', 'north', 'east')]; rows = []
    def high(x, z):
        for A, X, Z in D:
            if X[0] <= x <= X[-1] and Z[0] <= z <= Z[-1]: return A[int(round((z - Z[0]) / (Z[-1] - Z[0]) * (len(Z) - 1))), int(round((x - X[0]) / (X[-1] - X[0]) * (len(X) - 1)))]
        return None
    for j in range(j0, j0 + nz):
        r = ''
        for i in range(i0, i0 + nx):
            H = [high((i + u) * T, (j + v) * T) for u in (.15, .5, .85) for v in (.15, .5, .85)]; K = [h for h in H if h is not None]; r += '1' if (sum(h > 0.4 for h in K) * 2 > len(K) if K else i > 0 and j < 34) else '0'
        rows.append(r)
    return {'i0': i0, 'j0': j0, 'rows': rows, 'coast': [-9500, 17500]}              # (coast: beyond those squares the land ends at these z, to the west (Santa Monica) and to the east (Seal Beach))


def hills():
    J = {'note': "the hills and mountains round the basin and the towers of its skylines, as far.py fetched them on 30/12/2026: heights, U.S. Geological Survey, 3D Elevation Program (public domain), fitted by triangles; towers, (c) OpenStreetMap contributors, ODbL",
         'hills': {}, 'towers': towers(), 'land': land()}
    for name, src, least, tol, most in HILLS:
        A, X, Z = dem(src); V, F, e = fit(A, X, Z, least, tol, most); J['hills'][name] = {'v': V, 't': F}; print(name, len(V), 'points', len(F), 'triangles, the furthest off', round(e, 1), 'm')
    with gzip.GzipFile(SEEN, 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':')).encode())
    print(os.path.getsize(SEEN) // 1024, 'kB')


def solids(P, least=24.0):
    """an outline → rectangles that fill it well enough: [((cx, cz), (l, w), turn in degrees)]; the smallest one round it, or that cut in two across its long side until each piece fills its own"""
    import cv2
    (cx, cz), (l, w), r = cv2.minAreaRect(np.array(P, np.float32) - np.float32(P[0])); cx += P[0][0]; cz += P[0][1]
    area = lambda Q: abs(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(Q, Q[1:] + Q[:1]))) / 2
    if (l * w < 1500 or area(P) > SOLID * l * w) and max(l, w) < 250: return [((cx, cz), (l, w), r)]
    a = math.radians(r); c, s = math.cos(a), math.sin(a); todo, out = [[((x - cx) * c + (z - cz) * s, (z - cz) * c - (x - cx) * s) for x, z in P]], []
    def cut(Q, k, m, sg):                                                         # (what of Q lies on one side of the line where its coordinate k is m)
        O = []
        for p, q in zip(Q, Q[1:] + Q[:1]):
            u, v = sg * (p[k] - m), sg * (q[k] - m)
            if u >= 0: O.append(p)
            if u * v < 0: t = u / (u - v); O.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
        return O
    while todo:
        Q = todo.pop()
        if len(Q) < 3 or area(Q) < 60: continue
        x0, x1, z0, z1 = min(q[0] for q in Q), max(q[0] for q in Q), min(q[1] for q in Q), max(q[1] for q in Q); dx, dz = x1 - x0, z1 - z0
        if (area(Q) > SOLID * dx * dz or max(dx, dz) < least) and max(dx, dz) < 250: u, v = (x0 + x1) / 2, (z0 + z1) / 2; out.append(((cx + u * c - v * s, cz + u * s + v * c), (dx, dz), r)); continue
        k = 0 if dx > dz else 1; m = (x0 + x1) / 2 if k == 0 else (z0 + z1) / 2; todo += [cut(Q, k, m, 1), cut(Q, k, m, -1)]
    return out


KIND = {'house': 1, 'detached': 1, 'residential': 1, 'yes': 1, 'garage': 1, 'garages': 1, 'apartments': 5, 'hotel': 3, 'office': 2, 'commercial': 3, 'retail': 5, 'industrial': 4, 'warehouse': 4, 'hangar': 4, 'parking': 6, 'school': 5, 'stadium': 3, 'church': 5, 'hospital': 3}   # (which of WALL_OF a kind of the map's wears; a home, 1, one of far.js's own)
ROOF_OF = {1: (0x8a837a, 0x9a8f82, 0x7d7f82, 0x8f8378, 0xa39a8c), 0: (0xc9c8c3, 0xbfbfbd, 0xd2d1cc, 0xb3b2ae)}


def ring():
    """the squares round the tiles that are seen from his roads → far_ring.json.gz: {'i_j': [[x, z (dm in the square), length, width (dm), turn, height (dm), its kind (KIND), the year or 0], …]}, the biggest first"""
    import urllib.request, urllib.parse, time, glob
    W = os.path.join(HERE, '..', 'world'); known = {tuple(map(int, f[:-5].split('_'))) for f in os.listdir(os.path.join(W, 'tiles'))}; L = json.loads(gzip.open(SEEN).read())['land']; pts = set()
    for f in glob.glob(os.path.join(W, 'routes', '*.json')): P = json.load(open(f))['pts']; pts |= {(round(P[k] / 250000), round(P[k + 1] / 250000)) for k in range(0, len(P) - 1, 400)}
    away = lambda i, j: min(math.hypot((i + .5) * T - 250 * x, (j + .5) * T - 250 * z) for x, z in pts); need = {}
    for b, row in enumerate(L['rows']):
        for a, c in enumerate(row):
            q = (L['i0'] + a, L['j0'] + b)
            if c == '1' and q not in known and away(*q) < SEE: need[q] = away(*q)
    ask = lambda q, f: get('https://overpass.kumi.systems/api/interpreter?' + urllib.parse.urlencode({'data': '[out:json][timeout:90];' + q}), f)
    deg = lambda x0, z0, x1, z1: f'{LAT0 - z1 / KZ:.6f},{LON0 + x0 / KX:.6f},{LAT0 - z0 / KZ:.6f},{LON0 + x1 / KX:.6f}'; E = {}
    for I, K in sorted({(i // 4, j // 4) for i, j in need}):
        S = [(i, j) for i, j in need if (i // 4, j // 4) == (I, K)]; b = deg(min(i for i, _ in S) * T, min(j for _, j in S) * T, max(i for i, _ in S) * T + T, max(j for _, j in S) * T + T)
        for e in json.load(open(ask(f'way[building]({b});out tags geom;', f'{I}_{K}.json')))['elements']:
            if e['type'] == 'way': E[('w', e['id'])] = e
    I0, I1, J0, J1 = min(i for i, _ in need), max(i for i, _ in need) + 1, min(j for _, j in need), max(j for _, j in need) + 1; b = deg(I0 * T, J0 * T, I1 * T, J1 * T)
    for e in json.load(open(ask(f'relation[building]({b});out geom;', 'rel.json')))['elements']:
        for n, m in enumerate(m for m in e.get('members', []) if m['role'] == 'outer' and m.get('geometry')): E[('r', e['id'], n)] = dict(tags=e['tags'], geometry=m['geometry'])
    more = json.load(open(ask(f'(way["building:part"]["height"]({b});way["building:part"]["building:levels"]({b});way["man_made"="storage_tank"]({b}););out tags geom;', 'part.json')))['elements']
    for e in more:
        if e['tags'].get('man_made') == 'storage_tank': E[('t', e['id'])] = dict(e, tags=dict(e['tags'], building='industrial', height=e['tags'].get('height', '11')))
    xy = lambda g: ((g['lon'] - LON0) * KX, (LAT0 - g['lat']) * KZ); num = lambda v: float((re.match(r'\s*(\d+(?:\.\d+)?)', v or '') or [0, 0])[1]); part = []
    for e in more:
        if 'building:part' in e['tags']: h = num(e['tags'].get('height')) or 3.6 * num(e['tags'].get('building:levels')); P = [xy(g) for g in e['geometry']]; part.append((sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P), h))
    out, n = collections.defaultdict(list), collections.Counter()
    for k, e in E.items():
        t = e['tags']; P = [xy(g) for g in e.get('geometry', [])]; y = num((t.get('start_date') or '0')[:4]) if (t.get('start_date') or '0')[:4].isdigit() else 0
        if len(P) < 4 or y > LAST or t['building'] in ('roof', 'construction', 'no'): n['left out'] += 1; continue
        xs, zs = [p[0] for p in P], [p[1] for p in P]; q = (int((min(xs) + max(xs)) / 2 // T), int((min(zs) + max(zs)) / 2 // T))
        if q not in need: continue
        h = num(t.get('height')) or 3.6 * num(t.get('building:levels')) or max([p[2] for p in part if min(xs) <= p[0] <= max(xs) and min(zs) <= p[1] <= max(zs)] or [0]); a = abs(sum(u * z1 - x1 * v for (u, v), (x1, z1) in zip(P, P[1:] + P[:1]))) / 2; kd = KIND.get(t['building'], 5)
        if t.get('tourism') == 'hotel' or 'otel' in t.get('name', ''): kd = 3; h = h or (24.0 if a > 1500 else 9.0)
        if not h: h = 38.0 if t['building'] == 'stadium' else 4.6 if a < 260 else 7.5 if a < 1200 else 9.0; n['no height'] += 1
        if t['building'] == 'yes' and (a > 420 or h > 9): kd = 5 if a < 1500 else 4 if h < 16 else 3
        if t.get('name') == 'Theme Building': continue                              # (an arch on four legs: no box)
        if a < LEAST * .8 and h < 6: n['small'] += 1; continue
        for (x, z), (l, w), r in solids(P): out[q].append([round((x - q[0] * T) * 10), round((z - q[1] * T) * 10), round(l * 10), round(w * 10), round(r % 180), round(h * 10), kd, int(y)])
    for q, B in out.items():
        B.sort(key=lambda b: -b[2] * b[3] * max(b[5], 30)); d = need[q] - 350; B[:] = B[:math.ceil(len(B) * (1 if d < 1500 else .6 if d < 2300 else .34 if d < 3200 else .2)) + 4]; n['boxes'] += len(B)   # (far.js takes no more of them than that from any road)
    with gzip.GzipFile(RING, 'wb', mtime=0) as f: f.write(json.dumps({'note': 'buildings round the squares of the tiles, (c) OpenStreetMap contributors, ODbL, as far.py fetched them on 30/12/2026', 'squares': sorted(map(list, need)), 'b': {f'{i}_{j}': B for (i, j), B in sorted(out.items())}}, separators=(',', ':')).encode())
    print(len(need), 'squares', dict(n), os.path.getsize(RING) // 1024, 'kB')


def lay(world):
    J = json.loads(gzip.open(SEEN).read()); out = os.path.join(world, 'far'); os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(os.path.join(out, f))
    B, rows = b'', []
    for name, m in J['hills'].items():
        V = np.array(m['v']); d2 = (V[:, 0] - EYE[0]) ** 2 + (V[:, 1] - EYE[1]) ** 2; y = V[:, 2] - GROUND - d2 / (2 * R_EARTH); F = np.array(m['t'], np.uint16)
        # (turned to face up: x east, z south)
        a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; up = (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]) - (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]); F[up < 0] = F[up < 0][:, [0, 2, 1]]
        B += np.round(V[:, :2] / 4).astype('<i2').tobytes() + np.clip(np.round(y * 10), -32000, 32000).astype('<i2').tobytes() + F.astype('<u2').tobytes(); rows.append([name, len(V), len(F)])
    open(os.path.join(out, 'hills.bin'), 'wb').write(B)
    ch = collections.defaultdict(dict); W, R = collections.Counter(), collections.Counter(); n = collections.Counter()
    q8 = lambda c, s: tuple(min(255, int(round(v / s)) * s) for v in ((c >> 16) & 255, (c >> 8) & 255, c & 255))   # (colours to a coarse step: a number a building)
    row = lambda x, z, l, w, r, h, wl, rf: (l * w * max(h, 3.0), min(4999, max(0, round(x * 10))), min(4999, max(0, round(z * 10))), min(255, max(1, round(l))), min(255, max(1, round(w))), round(r % 180 / 180 * 256) % 256, min(255, max(2, round(h * 2))), wl, rf)
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        t = json.load(open(os.path.join(world, 'tiles', f))); bx = []
        for b, x in zip(t.get('b', []), t.get('bx', [])):
            wl = q8(x[3], 24) if x[3] >= 0 else WALL_OF.get(b[1]); rf = q8(x[2], 20)
            for (cx, cz), (l, w), r in solids([(b[i] / 10, b[i + 1] / 10) for i in range(2, len(b) - 1, 2)]):
                h = b[0] / 10 + (min(l, w) * 0.17 if x[0] else 0.3)
                if l * w < LEAST and h < 6.0 or not (-20 <= cx <= 520 and -20 <= cz <= 520): continue
                W[wl] += 1; R[rf] += 1; bx.append(row(cx, cz, l, w, r, h, wl, rf))
        bx.sort(key=lambda q: -q[0])
        tr = [(q[1], q[2], min(255, q[4]), min(255, 32 + round(q[6] / 2.5)) if len(q) > 6 else min(31, max(0, q[3]))) for q in t.get('p', []) if q[0] == 0 and q[4] >= CROWN]; tr.sort(key=lambda q: -q[2])
        pa = [(q[1], q[2], min(255, q[4])) for q in t.get('p', []) if q[0] == 1]; la = [(q[1], q[2]) for q in t.get('p', []) if q[0] == 2]
        ch[(t['i'] // 4, t['j'] // 4)][(t['i'] % 4, t['j'] % 4)] = (bx, tr, pa, la); n['boxes'] += len(bx); n['trees'] += len(tr); n['palms'] += len(pa); n['lamps'] += len(la)
    seen = json.load(open(os.path.join(HERE, 'far_seen.json')))['rows']; hexa = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); at = lambda q, x, z: q['box'][0] <= x < q['box'][2] and q['box'][1] <= z < q['box'][3]
    ringed = json.loads(gzip.open(RING).read()); here = {tuple(map(int, f[:-5].split('_'))) for f in os.listdir(os.path.join(world, 'tiles'))}; more = [q for q in ringed['squares'] if tuple(q) not in here]
    for i, j in more:
        bx, tr, pa, la = [], [], [], []; rnd = np.random.RandomState((i * 7349 + j * 9151 + 5) % 2 ** 32)
        for q in seen:                                                                                    # (what his pictures show otherwise)
            for x, z, l, w, r, h, a, b in q.get('put', []):
                if (int(x // T), int(z // T)) == (i, j): wl, rf = hexa(a), hexa(b); W[wl] += 1000; R[rf] += 1000; bx.append(row(x - i * T, z - j * T, l, w, r, h, wl, rf)); n['boxes as seen'] += 1
        for x, z, l, w, r, h, kd, _ in ringed['b'].get(f'{i}_{j}', []):
            own = next((q for q in seen if at(q, i * T + x / 10, j * T + z / 10)), None)
            if own and 'put' in own: continue
            wl = hexa(own['wall']) if own else WALL_OF.get(kd); n['walls as seen'] += bool(own)
            if own: W[wl] += 1000
            C = ROOF_OF[int(kd == 1)]; rf = q8(C[rnd.randint(len(C))], 20); W[wl] += 1; R[rf] += 1; bx.append(row(x / 10, z / 10, l / 10, w / 10, r, h / 10, wl, rf)); a = rnd.uniform(0, 2 * math.pi); u = max(l, w) / 20 + 3 + 4 * rnd.rand(); q = [min(4999, max(0, round(v))) for v in (x + 10 * u * math.cos(a), z + 10 * u * math.sin(a))]; d = rnd.rand()
            if kd in (1, 5): tr += [(q[0], q[1], int(30 + 25 * rnd.rand()), int(rnd.randint(3)))] if d < .55 else []; pa += [(q[0], q[1], int(110 + 80 * rnd.rand()))] if d > .93 else []
            if rnd.rand() < .16: la.append((min(4999, max(0, x + 150)), min(4999, max(0, z + 150))))
        tr = tr[:110]; tr.sort(key=lambda q: -q[2]); ch[(i // 4, j // 4)][(i % 4, j % 4)] = (bx, tr, pa[:30], la[:30]); n['boxes round them'] += len(bx)
    walls, roofs = [k for k, _ in W.most_common(255)], [k for k, _ in R.most_common(255)]; wi, ri = {k: a for a, k in enumerate(walls)}, {k: a for a, k in enumerate(roofs)}
    near = lambda c, L, D: D[c] if c in D else min((a for a, k in enumerate(L) if k), key=lambda a: sum((u - v) ** 2 for u, v in zip(L[a], c)))
    u16 = lambda *v: struct.pack('<%dH' % len(v), *[int(max(0, min(65535, q))) for q in v]); size = []
    for (I, K), sq in sorted(ch.items()):
        s = b''
        for j in range(4):
            for i in range(4):
                bx, tr, pa, la = sq.get((i, j), ([], [], [], [])); s += u16(len(bx), len(tr), len(pa), len(la))
                for _, x, z, l, w, r, h, wl, rf in bx: s += u16(x, z) + bytes((l, w, r, h, near(wl, walls, wi) if wl else wi[None], near(rf, roofs, ri)))
                for x, z, r, kd in tr: s += u16(x, z) + bytes((r, kd))
                for x, z, h in pa: s += u16(x, z) + bytes((h, 0))
                for x, z in la: s += u16(x, z)
        open(os.path.join(out, f'{I}_{K}.bin'), 'wb').write(s); size.append([I, K, len(s)])
    json.dump({'note': 'what stands beyond the squares held (data/far.py)', 'hills': rows, 'towers': J['towers'], 'land': J['land'], 'walls': [list(k) if k else None for k in walls], 'roofs': [list(k) for k in roofs], 'files': size, 'squares': sorted([*map(list, here), *more])}, open(os.path.join(out, 'far.json'), 'w'), separators=(',', ':'))
    print('far:', dict(n), len(size), 'files', sum(q[2] for q in size) // 1024, 'kB, hills', len(B) // 1024, 'kB', [r[:3] for r in rows])


if __name__ == '__main__': {'hills': hills, 'ring': ring}.get(sys.argv[1], lambda: lay(sys.argv[1]))()
