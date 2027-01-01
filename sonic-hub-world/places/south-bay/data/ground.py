"""How high the freeways and their ramps really lie over the streets round them: read off the height model of the U.S. Geological Survey (3DEP, a metre or finer here, public domain), written to deck_heights.json for the
bake (heights_sys.py). The world's streets lie flat at 0 (the ground's own slope, 20 to 40 m over the sea from one end to the other, is left out), so what is kept is the road's height over the streets round it:
   · the model has the ground without its bridges: a way on fill, in a cut or on the ground is in it, a way on a bridge or in a tunnel is not
   · on a viaduct what is known is what Street View's camera says of its own height over the sea (SEEN below: the number in the address of the page), 1.5 m more than the road it stands on — so where the model has the road too
   · and where the two are WRONG metres apart on a way the map calls no bridge, the model has lost the road with the walls that hold it (the first on-ramp to I-105, 3 to 6 m up between two walls, is not in it): that way is taken as a bridge
Run in an empty folder, which keeps the rasters:   python3 -I <repo>/…/data/ground.py <repo>/…/data
   · and since 31/12/2026 how high every bridge near his drives lies, ten metres by ten: the county's laser survey of 2016 (laser.py), whose points lie on the decks. It goes before what Street View's camera says, which came out up to two metres low, and before
     any rule: the viaducts of I-105 lay two to five metres too low, the flyover to I-405 at 20.6 m where it is 24.6
     python3 <repo>/…/data/ground.py laser <repo>/…/data <the survey cut into squares>      after the above, in the same folder: adds `laser` to deck_heights.json"""
import glob, json, math, os, pickle, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
from scipy import ndimage
KX, KZ, LAT0, LON0 = math.cos(math.radians(33.92290)) * 111320.0, 110574.0, 33.92290, -118.39500          # (world.py's projection)
X0, Z0, N, NI, NJ, RES = -1200, -2200, 700, 5, 6, 4.0                                                  # the rasters: 4 m a point
URL = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage?'
BANK = 22.0                                                                                             # m
CAM = 1.5                                                                                              # m: Street View's camera over its road, by the height it gives
WRONG = 1.5                                                                                            # m
# (latitude, longitude, the camera's height) read on 27/12/2026 on his ways between AT&T and Anza; only those on a bridge are used, the others showed that the two agree to half a metre
SEEN = [(33.9310422, -118.3833589, 43), (33.9310054, -118.3810181, 44), (33.9305013, -118.3785097, 46), (33.9295897, -118.3750394, 45), (33.9285319, -118.3676582, 49), (33.9305306, -118.3711676, 49), (33.9305457, -118.3739257, 45),
        (33.9305929, -118.3766344, 45), (33.9310487, -118.3792473, 47), (33.9310601, -118.3825965, 43), (33.9298419, -118.3687273, 42),
        # the first on-ramp to I-105 east from its foot, then I-105 east beside its end
        (33.9291184, -118.3852169, 35), (33.9293959, -118.3852157, 38), (33.9298592, -118.3852168, 40), (33.9302524, -118.3851861, 42), (33.9307072, -118.3850622, 42), (33.9308974, -118.3846635, 42), (33.9309261, -118.3842916, 42),
        (33.9310487, -118.3874069, 40), (33.9309866, -118.3858407, 42), (33.9310072, -118.3847509, 42),
        # I-105 west over against it
        (33.9302463, -118.3752225, 44), (33.9313397, -118.3819247, 45), (33.9313212, -118.3831324, 43), (33.9312623, -118.3852351, 42), (33.9312746, -118.3866066, 40),
        # I-105 east to I-405 south, and I-405 north to I-105 west
        (33.9301406, -118.3774785, 47), (33.9299044, -118.3758158, 46), (33.9292902, -118.3733781, 37), (33.9285926, -118.3716865, 30), (33.9296895, -118.3739845, 32), (33.9195863, -118.3701479, 39),
        (33.9161859, -118.3696723, 38), (33.9181277, -118.3694061, 39), (33.9193573, -118.3696981, 35), (33.9306005, -118.3722952, 47), (33.9303472, -118.3730891, 37), (33.9313734, -118.3870682, 40), (33.9321063, -118.388861, 38)]
FWY = ('motorway', 'motorway_link', 'trunk', 'trunk_link'); STREET = ('primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'living_street')

# (w47) a street that dives: Sepulveda Boulevard under the airport's south runways, and the ramp that leaves it for I-105 east, as he drove home from the terminals on 30/3/2022. The model has its two open cuts and the runways' ground over the
# tunnel; its floor under them is held a deck and a truck's height down (heights.py CLEAR; 15 ft 2 in on the map). The land it is measured against, z → metres over the sea: the runways' level, then rising to Imperial Highway's
DIVE = {'186090927', '37891196', '123461878', '24851820', '1513314889', '123461882', '123461877', '186090926', '1513314887', '111085663', '1513314888', '159764826', '44033276', '159764827', '37891208'}; DIVE_UNDER, FLOOR = {'44033268', '159764829'}, -6.6
DIVE_LAND = [(-2200.0, 31.9), (-1930.0, 32.6), (-1291.0, 32.8), (-1000.0, 35.4), (-900.0, 35.8)]

def fetch():
    for i in range(NI):
        for j in range(NJ):
            name = 'w_%d_%d.tif' % (i, j)
            if os.path.exists(name): continue
            x0, z0 = X0 + i * N * RES, Z0 + j * N * RES; x1, z1 = x0 + N * RES, z0 + N * RES
            q = dict(bbox=','.join(map(str, (x0 / KX + LON0, LAT0 - z1 / KZ, x1 / KX + LON0, LAT0 - z0 / KZ))), bboxSR=4326, imageSR=4326, size='%d,%d' % (N, N), format='tiff', pixelType='F32', interpolation='RSP_BilinearInterpolation', f='image', adjustAspectRatio='false')
            for k in range(20):
                try: b = urllib.request.urlopen(urllib.request.Request(URL + urllib.parse.urlencode(q), headers={'User-Agent': 'places-check/1'}), timeout=100).read(); assert b[:2] in (b'II', b'MM'); open(name, 'wb').write(b); print(name, len(b), flush=True); break
                except Exception as e: print(name, str(e)[:60], flush=True); time.sleep(4)
def raster():
    W = np.full((NJ * N, NI * N), np.nan, 'f4')
    for i in range(NI):
        for j in range(NJ):
            if os.path.exists('w_%d_%d.tif' % (i, j)): W[j * N:(j + 1) * N, i * N:(i + 1) * N] = np.array(Image.open('w_%d_%d.tif' % (i, j)))
    W[(W < -20) | (W > 400)] = np.nan; return W
def at(W, x, z, res=RES):
    x = np.asarray(x, float); z = np.asarray(z, float); c = np.clip((x - X0) / res - .5, 0, W.shape[1] - 1.001); r = np.clip((z - Z0) / res - .5, 0, W.shape[0] - 1.001); i, j = r.astype(int), c.astype(int); u, v = r - i, c - j
    return (W[i, j] * (1 - v) + W[i, j + 1] * v) * (1 - u) + (W[i + 1, j] * (1 - v) + W[i + 1, j + 1] * v) * u
def ways(folder):
    if os.path.exists('ways.pkl'): return pickle.load(open('ways.pkl', 'rb'))
    nodes, W = {}, {}
    for f in sorted(glob.glob(os.path.join(folder, 'osm', '*.osm'))):
        for ev, e in ET.iterparse(f, events=('end',)):
            if e.tag == 'node': nodes[e.get('id')] = ((float(e.get('lon')) - LON0) * KX, (LAT0 - float(e.get('lat'))) * KZ); e.clear()
            elif e.tag == 'way':
                tg = {t.get('k'): t.get('v') for t in e.findall('tag')}
                if 'highway' in tg: W[e.get('id')] = (tg, [n.get('ref') for n in e.findall('nd')])
                e.clear()
            elif e.tag == 'relation': e.clear()
    out = {w: (tg, [nodes[n] for n in nd if n in nodes], [n for n in nd if n in nodes]) for w, (tg, nd) in W.items()}; pickle.dump(out, open('ways.pkl', 'wb')); return out
def along(p, step):
    """points along a line, every `step` metres and its end → [(d, x, z, ux, uz)]"""
    o, d0 = [], 0.0
    for a, b in zip(p, p[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 1e-6: continue
        u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); k = math.ceil(d0 / step - 1e-9)
        while k * step < d0 + L - 1e-9: t = k * step - d0; o.append((k * step, a[0] + u[0] * t, a[1] + u[1] * t, *u)); k += 1
        d0 += L
    if o: o.append((d0, p[-1][0], p[-1][1], *u))
    return o
off = lambda tg, k: tg.get(k) in (None, 'no')

def base(W, WY):
    """the height of the streets, everywhere: the median of the streets' points within some 250 m, the nearer the heavier, smoothed → a raster of 40 m"""
    P = [(x, z) for tg, p, _ in WY.values() if tg.get('highway') in STREET and off(tg, 'bridge') and off(tg, 'tunnel') and len(p) > 1 for _, x, z, *_ in along(p, 25.0)]
    P = np.array(P); H = at(W, P[:, 0], P[:, 1]); ok = np.isfinite(H); P, H = P[ok], H[ok]; S = 40.0; nx, nz = int(NI * N * RES / S), int(NJ * N * RES / S); out = np.full((nz, nx), np.nan, 'f4'); cell = {}
    for (x, z), h in zip(P, H): cell.setdefault((int((x - X0) // 100), int((z - Z0) // 100)), []).append((x, z, h))
    for r in range(nz):
        for c in range(nx):
            x, z = X0 + (c + .5) * S, Z0 + (r + .5) * S; L = [q for a in range(-4, 5) for b in range(-4, 5) for q in cell.get((int((x - X0) // 100) + a, int((z - Z0) // 100) + b), ())]
            if len(L) < 6: continue
            L = np.array(L); d2 = (L[:, 0] - x) ** 2 + (L[:, 1] - z) ** 2; w = np.exp(-d2 / 130.0 ** 2) + 1e-6; k = np.argsort(L[:, 2]); cw = np.cumsum(w[k]); out[r, c] = L[k, 2][np.searchsorted(cw, cw[-1] * 0.5)]
    m = np.isfinite(out); f = ndimage.gaussian_filter(np.where(m, out, 0.0), 2.0); g = ndimage.gaussian_filter(m.astype(float), 2.0); return np.where(g > 0.02, f / np.maximum(g, 1e-6), np.nan)

def levels(P, tree, x, z, ux, uz, la=3.0, lx=3.2):
    """the surfaces the laser found within la along and lx across of a point → [(height over the sea, points, the share of them the survey calls a bridge's deck)]"""
    k = tree.query_ball_point((x, z), math.hypot(la, lx))
    if len(k) < 6: return []
    p = P[k]; dx, dz = p['x'] - x, p['z'] - z; m = (abs(dx * ux + dz * uz) < la) & (abs(-dx * uz + dz * ux) < lx); y, c = p['y'][m], p['c'][m]; o = np.argsort(y); y, c = y[o], c[o]
    if len(y) < 6: return []
    return [(float(np.median(y[g])), len(g), float((c[g] == 17).mean())) for g in np.split(np.arange(len(y)), np.nonzero(np.diff(y) > 0.3)[0] + 1) if len(g) >= 5 and y[g[-1]] - y[g[0]] < 1.2]
def through(S, C):
    """of the surfaces found at each step the way that runs on like a road: no steeper than 7.5 % (at a price), the least bent, the most points under it; none where nothing fits → a height a step, or None"""
    T = []
    for n in range(len(S)):
        row = []
        for a, b, c in [(None, 0, 0)] + list(C[n] or []):
            best = (1e18, None, None)
            for m, (pa, pc, _, last) in enumerate(T[-1]) if T else [(None, (None, 0.0, None, None))]:
                cost = pc + (6.0 if a is None else -0.25 * min(b, 12) - (3.0 if c > 0.5 else 0.0))
                if a is not None and last is not None:
                    gap = (S[n][0] - last[0]) or 1.0; g = (a - last[1]) / gap; cost += max(0.0, abs(g) - 0.075) * 600 + (200 if abs(g) > 0.14 else 0) + (40 * abs(g - last[2]) if last[2] is not None else 0)
                if cost < best[0]: best = (cost, m, last)
            last = best[2]; row.append((a, best[0], best[1], last if a is None else (S[n][0], a, (a - last[1]) / max(1e-6, S[n][0] - last[0]) if last else None)))
        T.append(row)
    k, out = min(range(len(T[-1])), key=lambda q: T[-1][q][1]), [None] * len(S)
    for n in range(len(S) - 1, -1, -1): out[n], k = T[n][k][0], T[n][k][2]
    return out
def laser(data, folder):
    from scipy.spatial import cKDTree
    W = raster(); WY = ways(data); B = base(W, WY); on = lambda tg, k: tg.get(k) not in (None, 'no'); T = 500
    take = {w: along(p, 10.0) for w, (tg, p, _) in WY.items() if tg.get('highway') and tg['highway'] not in ('footway', 'path', 'steps', 'cycleway', 'service', 'pedestrian') and on(tg, 'bridge') and not on(tg, 'tunnel') and len(p) > 1}
    by, C = {}, {}
    for w, S in take.items():
        for n, (d, x, z, ux, uz) in enumerate(S): by.setdefault((int(x // T), int(z // T)), []).append((w, n, x, z, ux, uz))
    for (i, j), S in sorted(by.items()):
        f = os.path.join(folder, '%d_%d.bin' % (i, j))
        if not os.path.exists(f): continue
        P = np.fromfile(f, [('x', 'f4'), ('z', 'f4'), ('y', 'f4'), ('c', 'u1'), ('r', 'u1'), ('n', 'u1'), ('i', 'u1')]); M = np.zeros((130, 130), bool)
        for q in S: a, b = int((q[2] - i * T) // 4) + 2, int((q[3] - j * T) // 4) + 2; M[max(0, b - 2):b + 3, max(0, a - 2):a + 3] = True
        u, v = ((P['x'] - i * T) // 4).astype(int) + 2, ((P['z'] - j * T) // 4).astype(int) + 2; ok = (u >= 0) & (v >= 0) & (u < 130) & (v < 130); ok[ok] = M[v[ok], u[ok]]; P = P[ok]
        if len(P) < 20: continue
        tree = cKDTree(np.column_stack([P['x'], P['z']]))
        for w, n, x, z, ux, uz in S: C[(w, n)] = levels(P, tree, x, z, ux, uz)
    out = {}
    for w, S in sorted(take.items()):
        c = [C.get((w, n)) for n in range(len(S))]
        if not any(c): continue
        q = [[round(S[n][0], 1), round(h - float(at(B, S[n][1], S[n][2], 40.0)), 2)] for n, h in enumerate(through(S, c)) if h is not None]; q = [v for v in q if math.isfinite(v[1])]
        if len(q) >= 2 or len(S) < 4 and q: out[w] = q
    f = os.path.join(data, 'deck_heights.json'); J = json.load(open(f)); J['laser'] = out; J['note'] = J['note'].split(' `laser`')[0] + ' `laser`: on a bridge near his drives, every ten metres, from the laser survey of Los Angeles County of 2016 (U.S. Geological Survey, public domain), less the same; it goes before `seen`'
    json.dump(J, open(f, 'w'), separators=(',', ':')); print(len(out), 'bridges', sum(len(v) for v in out.values()), 'points')

if __name__ == '__main__':
    if sys.argv[1] == 'laser': laser(sys.argv[2], sys.argv[3]); sys.exit()
    data = sys.argv[1]; fetch(); W = raster(); WY = ways(data); B = base(W, WY); bs = lambda x, z: at(B, x, z, 40.0)
    fwy = {w: q for w, q in WY.items() if q[0].get('highway') in FWY and len(q[1]) > 1}; up = {w for w, (tg, _, _) in fwy.items() if not off(tg, 'bridge')}; READ = []
    def model():
        decks = {n for tg, _, nd in WY.values() if tg.get('highway') and not off(tg, 'bridge') for n in (nd[0], nd[-1])} | {n for w in up for n in (fwy[w][2][0], fwy[w][2][-1])}   # where a bridge begins: the model's ground falls away under it there (the abutment's slope), so the last BANK m before it say nothing of the road
        out = {}
        for w, (tg, p, nd) in sorted(fwy.items()):
            if w in up or not off(tg, 'tunnel') or tg.get('covered') == 'yes': continue
            S = along(p, 10.0); x, z = np.array([q[1] for q in S]), np.array([q[2] for q in S]); ux, uz = np.array([q[3] for q in S]), np.array([q[4] for q in S])
            h = np.median([at(W, x - uz * o, z + ux * o) for o in (-3, -1.5, 0, 1.5, 3)], axis=0) - bs(x, z); keep = np.isfinite(h); dd = np.array([q[0] for q in S]); keep &= ((nd[0] not in decks) | (dd >= BANK)) & ((nd[-1] not in decks) | (dd <= dd[-1] - BANK))
            q = [[round(S[k][0], 1), round(float(h[k]), 2)] for k in range(len(S)) if keep[k]]
            if q: out[w] = q
        return out
    for la, lo, a in SEEN:
        x, z = (lo - LON0) * KX, (LAT0 - la) * KZ; near = []
        for w, (tg, p, nd) in fwy.items():
            g, d = min((math.hypot(qx - x, qz - z), d) for d, qx, qz, *_ in along(p, 2.0))
            if g < 14: near.append((g, w, d))
        near.sort(); bridge = [q for q in near if q[1] in up]; READ.append((la, lo, a, round(a - CAM - float(bs(x, z)), 1), (bridge or near or [None])[0]))   # (a bridge's before another way's beside it)
    out = model()
    for la, lo, a, h, best in READ:
        if best and best[1] not in up and out.get(best[1]):
            m = min(out[best[1]], key=lambda q: abs(q[0] - best[2])); print('no bridge', la, lo, a, best[1], 'seen', h, 'the model', m)
            if abs(m[0] - best[2]) < 15 and abs(m[1] - h) > WRONG: up.add(best[1])
    out = model()
    for w in sorted(DIVE | DIVE_UNDER):
        S = along(WY[w][1], 10.0); land = lambda z: float(np.interp(z, *zip(*DIVE_LAND)))
        out[w] = [[round(d, 1), FLOOR if w in DIVE_UNDER else round(max(FLOOR, min(0.0, float(np.median([at(W, x - uz * o, z + ux * o) for o in (-3, -1.5, 0, 1.5, 3)])) - land(z))), 2)] for d, x, z, ux, uz in S if w in DIVE_UNDER or min(math.hypot(x - q[0], z - q[1]) for u in DIVE_UNDER for q in (WY[u][1][0], WY[u][1][-1])) > 12.0]   # (not at the mouths: the raster is 4 m a point, half roof there)
    n = sum(len(q) for q in out.values()); seen = {}
    for la, lo, a, h, best in READ:
        if best and best[1] in up: seen.setdefault(best[1], []).append([round(best[2], 1), h])
        print('seen', la, lo, a, '→', best and (round(best[0], 1), best[1], fwy[best[1]][0].get('ref'), fwy[best[1]][0].get('highway'), 'a bridge' if best[1] in up else 'none'), h)
    for v in seen.values(): v.sort()
    json.dump({'note': 'metres over the streets round it: a way of the map (its number) → [metres along it from its first node, height]. `model`: the U.S. Geological Survey\'s height model (3DEP, public domain), asked on 27/12/2026, less the streets\' height round there; `seen`: on a bridge, from Street View\'s own height of its camera. Written by ground.py',
               'model': out, 'seen': seen}, open(os.path.join(data, 'deck_heights.json'), 'w'), separators=(',', ':'))
    print(len(out), 'ways', n, 'points;', sum(len(v) for v in seen.values()), 'seen')
