#!/usr/bin/env python3
"""What grows beside the freeways, tree by tree, read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 0.6 m a point) and written to roadside.json for the bake (world.py): the eucalypts, pines and shrubs on the
banks of I-405, I-105 and their ramps — land of the freeway's that the map knows nothing of.
   · where: within REACH of a freeway's deck (the tiles' `f`), off every deck, street, walk, car park and building the tiles have
   · what is green there, smoothed over a metre: dark, neither as red as dry earth nor as blue as the shade of a house (measured on the groves, the bushes, the bare banks and the shades between z 420 and 700 of I-405)
   · the crowns: into what is green the largest circle that fits, then the next largest beside it, and so on (a grove is so filled with crowns as wide as it is deep, a bush alone is one small circle). Where each stem stands in a grove
     is therefore a guess; where trees stand and where the earth is bare is seen
   · which kind: wide and dark a gum (eucalyptus) or a pine, small a shrub (GUESSED by the crown's width; what Street View showed on the way: SPOTS)
   · python3 roadside.py read <…>/world       in the folder that keeps the pictures (kerbs.py's): roadside_seen.json
And, into the tiles after the bake (after signs.py, before walkzone.py):   python3 roadside.py ../world      (needs shapely)
   · `banks`: the fill of a freeway, held by walls in the bake, comes down in a bare bank where there is room, behind a barrier or a guardrail
   · `sides`: the walls against the noise that were seen (WALLS), the guardrails of steel (STEEL)
   · `plant`: the trees read, in place of those a rule had stood there"""
import collections, json, math, os, sys
import numpy as np, cv2
S, T = 1667, 500.0
REACH, RMAX, RMIN, OFF = 45.0, 5.2, 1.0, 1.2                                     # m: how far from a deck's edge · the widest crown, the least · clear of a deck's edge, a kerb, a wall
def pts(v, k0, sc, delta=False):
    out, x, z = [], 0, 0
    for q in range(k0, len(v) - 1, 2):
        if delta: x += v[q]; z += v[q + 1]; out.append((x / sc, z / sc))
        else: out.append((v[q] / sc, v[q + 1] / sc))
    return out
def mask_of(world, i, j, PX=2.0, pad=60.0):
    """→ (free: where something may grow, near: within REACH of a freeway's deck) over a tile and `pad` round it, PX points a metre"""
    n = int((T + 2 * pad) * PX); no = np.zeros((n, n), np.uint8); deck = np.zeros((n, n), np.uint8)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            f = os.path.join(world, 'tiles', '%d_%d.json' % (i + a, j + b))
            if not os.path.exists(f): continue
            t = json.load(open(f)); ox, oz = a * T + pad, b * T + pad; P = lambda q: np.array([[int((x + ox) * PX * 16), int((z + oz) * PX * 16)] for x, z in q], np.int32)
            for g in t.get('f', []):
                m = (len(g) - 6) // 4; X = [g[6 + 4 * k] / 10 for k in range(m)]; Z = [g[7 + 4 * k] / 10 for k in range(m)]
                if m < 2: continue
                L, R = [], []
                for k in range(m):
                    a_, b_ = max(0, k - 1), min(m - 1, k + 1); l = math.hypot(X[b_] - X[a_], Z[b_] - Z[a_]) or 1; rx, rz = -(Z[b_] - Z[a_]) / l, (X[b_] - X[a_]) / l; w0, w1 = g[2] / 10 - ((g[9 + 4 * k] >> 8) & 255) / 10, g[3] / 10 - ((g[9 + 4 * k] >> 16) & 255) / 10
                    L.append((X[k] - rx * w0, Z[k] - rz * w0)); R.append((X[k] + rx * w1, Z[k] + rz * w1))
                q = P(L + R[::-1]); cv2.fillPoly(no, [q], 1, shift=4)
                if g[0] in (0, 1): cv2.fillPoly(deck, [q], 1, shift=4)
            for v in t.get('k', []):
                m = (len(v) - 1) // 4; x = z = 0; A, B = [], []
                for q in range(m): x += v[1 + 4 * q]; z += v[2 + 4 * q]; A.append((x / 100, z / 100)); B.append(((x + v[3 + 4 * q]) / 100, (z + v[4 + 4 * q]) / 100))
                if m >= 2 and v[0] not in (7, 8, 9): cv2.fillPoly(no, [P(A + B[::-1])], 1, shift=4)
            for v in [q for q in t.get('a', []) if q[0] not in (1, 3)] + t.get('o', []):   # (a park's green and bare ground are where trees stand)
                if len(v) >= 7: cv2.fillPoly(no, [P(pts(v, 1, 10))], 1, shift=4)
            for v in t.get('c', []):
                if len(v) >= 7: cv2.fillPoly(no, [P(pts(v, 1, 100, True))], 1, shift=4)
            for v in t.get('w', []):
                q = pts(v, 2 + 2 * v[1], 100, True)
                if len(q) >= 3: cv2.fillPoly(no, [P(q)], 1, shift=4)
            for v in t.get('r', []):
                q = pts(v, 2, 10)
                if len(q) >= 2: cv2.polylines(no, [P(q)], False, 1, max(1, int(2 * v[0] / 10 * PX)), shift=4)
            for v in t.get('b', []):
                if len(v) >= 8: cv2.fillPoly(no, [P(pts(v, 2, 10))], 1, shift=4)
    d = lambda M, r: cv2.distanceTransform((1 - M).astype(np.uint8), cv2.DIST_L2, 5) <= r * PX
    return ~d(no, OFF), d(deck, REACH) if deck.any() else np.zeros((n, n), bool)
def crowns(world, i, j):
    f = 'n_%d_%d.jpg' % (i, j)
    if not os.path.exists(f): return None
    PX, pad = 2.0, 60.0; free, near = mask_of(world, i, j, PX, pad); a = int(pad * PX); n = int(T * PX); M = (free & near)[a:a + n, a:a + n]
    if not M.any(): return [], []
    N = near[a:a + n, a:a + n]; m10 = int(10 * PX); cells = [[int(i * 50 + x), int(j * 50 + y)] for y in range(50) for x in range(50) if N[y * m10:(y + 1) * m10, x * m10:(x + 1) * m10].mean() > .6]
    I = cv2.resize(cv2.imread(f), (n, n), interpolation=cv2.INTER_LINEAR); I = cv2.GaussianBlur(I, (0, 0), 0.9 * PX).astype(np.int16); b, g, r = I[:, :, 0], I[:, :, 1], I[:, :, 2]; V = (b + g + r) / 3
    G = ((V < 104) & (V > 30) & (g - b > -9) & (r - g < 5.5) & (r - g > -13) & M).astype(np.uint8); G = cv2.morphologyEx(G, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); C = cv2.connectedComponents(G, connectivity=8)[1]; big = collections.Counter(); out = []
    while True:
        D = cv2.distanceTransform(np.pad(G, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]; got = 0; order = np.argsort(-D.ravel())[:20000]; used = np.zeros_like(G)
        for q in order:                                                          # (many at a time: the widest first, each clear of those just placed)
            y, x = divmod(int(q), n); d = D[y, x] / PX
            if d < RMIN * .8: break
            rr = min(RMAX * (0.62 + 0.38 * ((x * 73856093 ^ y * 19349663) % 997) / 997), d * 1.12)   # (no two alike: within a grove how wide each is is not seen)
            if used[y, x]: continue
            k = int(max(1, rr * .6 * PX)); v = V[max(0, y - k):y + k + 1, max(0, x - k):x + k + 1]; out.append((float(i * T + (x + .5) / PX), float(j * T + (y + .5) / PX), float(rr), float(v.mean()), int(C[y, x]))); big[int(C[y, x])] = max(big[int(C[y, x])], rr); cv2.circle(used, (x, y), int((rr + min(RMAX, rr) * .9) * PX), 1, -1); cv2.circle(G, (x, y), int(rr * .92 * PX) + 1, 0, -1); got += 1
        if not got: break
    return [q[:4] for q in out if q[2] >= 1.2 and (q[2] >= 2.0 or big[q[4]] < 2.2)], cells             # (what is left between a grove's crowns is no bush of its own)

# ── into the tiles ──
RUN, ROOM, LEAST = 2.0, 0.4, 10.0                                                # a bank's fall, 1 : 2 · m of room past its foot · the shortest bank, m (GUESSED)
def outline(P0, P1, a0, b0, a1, b1): return [(P0[0] + P0[2] * a0, P0[1] + P0[3] * a0), (P1[0] + P1[2] * a1, P1[1] + P1[3] * a1), (P1[0] + P1[2] * b1, P1[1] + P1[3] * b1), (P0[0] + P0[2] * b0, P0[1] + P0[3] * b0)]
def rows_of(g, ox, oz):
    """a deck's points in the world: [(x, z, rx, rz, its height, flags, width left, right)]"""
    n = (len(g) - 6) // 4; X = [ox + g[6 + 4 * k] / 10 for k in range(n)]; Z = [oz + g[7 + 4 * k] / 10 for k in range(n)]; out = []
    for k in range(n):
        a, b = max(0, k - 1), min(n - 1, k + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1.0; v = g[9 + 4 * k]
        out.append((X[k], Z[k], -(Z[b] - Z[a]) / l, (X[b] - X[a]) / l, g[8 + 4 * k] / 100, v, g[2] / 10 - ((v >> 8) & 255) / 10, g[3] / 10 - ((v >> 16) & 255) / 10))
    return out
def banks(tiles, keep_out):
    """a freeway's or a ramp's fill comes down in a planted bank wherever there is room for it — nothing of the map's lies on its foot: no street, walk, service way, car park, building, post, wall, nor another deck —, and else is held by its
    wall as before: bits 48 (left), 49 (right) of a segment's first point (tilework.js). Not on a bridge, not in a walk zone (`keep_out`: outlines; he would walk into the bank), none shorter than LEAST"""
    from shapely.geometry import Polygon, LineString, Point, box
    from shapely.strtree import STRtree
    from shapely.prepared import prep
    A = collections.Counter(); geo, dk = {}, []; KO = [prep(Polygon(q).buffer(30.0)) for q in keep_out] + [prep(box(x0, z0, x1, z1)) for x0, x1, z0, z1 in (w['box'] for w in UPRIGHT)]
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; G = []; W = lambda q: [(ox + x, oz + z) for x, z in q]
        for v in t.get('k', []):
            n = (len(v) - 1) // 4; x = z = 0; P, Q = [], []
            for q in range(n): x += v[1 + 4 * q]; z += v[2 + 4 * q]; P.append((ox + x / 100, oz + z / 100)); Q.append((ox + (x + v[3 + 4 * q]) / 100, oz + (z + v[4 + 4 * q]) / 100))
            if n >= 2: G.append(Polygon(P + Q[::-1]).buffer(0))
        for v in t.get('a', []):
            if v[0] not in (1, 3) and len(v) >= 7: G.append(Polygon(W(pts(v, 1, 10))).buffer(0))
        for v in t.get('o', []):
            if len(v) >= 7: G.append(Polygon(W(pts(v, 1, 10))).buffer(0))
        for v in t.get('c', []):
            if len(v) >= 7: G.append(Polygon(W(pts(v, 1, 100, True))).buffer(0))
        for v in t.get('w', []):
            q = pts(v, 2 + 2 * v[1], 100, True); G += [Polygon(W(q)).buffer(0)] if len(q) >= 3 else []
        for v in t.get('r', []):
            q = pts(v, 2, 10); G += [LineString(W(q)).buffer(v[0] / 10)] if len(q) >= 2 else []
        for v in t.get('b', []):
            if len(v) >= 8: G.append(Polygon(W(pts(v, 2, 10))).buffer(0.5))
        for v in t.get('p', []):
            if v[0] in (2, 4, 5): G.append(Point(ox + v[1] / 10, oz + v[2] / 10).buffer(0.8))
        for x, z, dx, dz, lx, lz, m in t.get('sl', []):                            # (a car park's stalls, cm: m lines, each (lx, lz) long, (dx, dz) from the last)
            q = [(0, 0), (dx * (m - 1), dz * (m - 1)), (dx * (m - 1) + lx, dz * (m - 1) + lz), (lx, lz)]; G.append(Polygon([(ox + (x + a) / 100, oz + (z + b) / 100) for a, b in q]).buffer(0.1))
        for v in t.get('s', []): G.append(Point(ox + v[0] / 10, oz + v[1] / 10).buffer(0.8))
        for v in t.get('bl', []):
            q = [(ox + v[k] / 10, oz + v[k + 1] / 10) for k in range(2, len(v) - 1, 2)] if len(v) > 5 else []
            G += [LineString(q).buffer(0.4)] if len(q) >= 2 else []
        geo[(i, j)] = (STRtree(G), G)
        for fi, g in enumerate(t.get('f', [])):
            R = rows_of(g, ox, oz)
            for k in range(len(R) - 1): dk.append(((i, j), fi, Polygon(outline(R[k], R[k + 1], -R[k][6], R[k][7], -R[k + 1][6], R[k + 1][7])).buffer(0)))
    D = STRtree([q for _, _, q in dk])
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T
        for fi, g in enumerate(t.get('f', [])):
            if g[0] not in (0, 1): continue
            R = rows_of(g, ox, oz); n = len(R)
            for k in range(n):                                                     # (its own of an earlier run taken off)
                if g[8 + 4 * k] > 0 and g[9 + 4 * k] >= 1 << 48: g[9 + 4 * k] &= ~(3 << 48)
            for bit, sg, wi in ((1, -1, 6), (2, 1, 7)):
                ok = []
                for k in range(n - 1):
                    a, b = R[k], R[k + 1]; fl = a[5] & b[5]
                    if min(a[4], b[4]) < 0.3 or not fl & bit or fl & 32 or fl & 8 or fl & (64 if bit == 1 else 128): ok.append(None); continue
                    q = Polygon(outline(a, b, sg * (a[wi] + 0.3), sg * (a[wi] + a[4] * RUN + ROOM), sg * (b[wi] + 0.3), sg * (b[wi] + b[4] * RUN + ROOM))).buffer(0); good = not q.is_empty and not any(z.intersects(q) for z in KO)
                    if good: good = not any((dk[m][0], dk[m][1]) != ((i, j), fi) and dk[m][2].intersection(q).area > 0.05 for m in D.query(q, predicate='intersects'))
                    if good:
                        c = q.centroid; I, J = int(c.x // T), int(c.y // T)
                        for key in {(I + u, J + v) for u in (-1, 0, 1) for v in (-1, 0, 1)}:
                            if key in geo and any(geo[key][1][m].intersection(q).area > 0.05 for m in geo[key][0].query(q, predicate='intersects')): good = False; break
                    ok.append(good)
                k = 0
                while k < n - 1:
                    if not ok[k]: k += 1; continue
                    e = k
                    while e < n - 1 and ok[e]: e += 1
                    L = sum(math.hypot(R[m + 1][0] - R[m][0], R[m + 1][1] - R[m][1]) for m in range(k, e)); whole = k == 0 or e == n - 1   # (one that runs to the piece's end goes on in the next)
                    if L >= LEAST or whole and L >= 3.0:
                        for m in range(k, e): g[9 + 4 * m] |= 1 << (47 + bit)
                        A['m of bank'] += L
                    k = e
                A['m of wall left on fill'] += sum(math.hypot(R[m + 1][0] - R[m][0], R[m + 1][1] - R[m][1]) for m in range(n - 1) if ok[m] is False)
    return A
# what stands along a deck's edge, where somebody saw it: a box, the way its roads run, their right side; `kind` 0 a freeway, 1 a ramp (none: both)
# (`line`: where the wall itself stands, by its shade in the aerial picture, up to a few metres outside the bake's deck; what is dark up to SHADE m on its road side is that shade and the trees', no tree)
SHADE = 7.0
WALLS = [dict(box=(2262.0, 2345.0, 1195.0, 2062.0), way=(0, -1), top=37, block=0, line=[(2294.1, 2065.9), (2293.2, 2006.0), (2293.1, 1956.1), (2293.1, 1906.0), (2292.8, 1855.9), (2292.5, 1755.9), (2293.4, 1655.9), (2292.3, 1505.9), (2293.7, 1355.9), (2293.8, 1255.9), (2298.0, 1205.9), (2301.4, 1155.9), (2306.2, 1105.9), (2311.6, 1056.0), (2317.9, 991.3)], src='seen: Street View on I-405 northbound at (2290, 1546), 9/2025: a wall of brown blocks, 3.5 to 4 m, on the concrete barrier; its two ends by its shade on the shoulder in the aerial picture (NAIP): from z 2060 to z 990'),
         dict(box=(2262.0, 2345.0, 985.0, 1195.0), way=(0, -1), kind=1, top=37, block=0, src='the same, on along the exit to El Segundo Blvd'),
         dict(box=(3375.0, 3560.0, 3740.0, 3892.0), way=(-0.76, -0.65), top=28, block=1, line=[(3563.2, 3891.0), (3491.0, 3829.1), (3453.3, 3796.2), (3416.7, 3762.2), (3380.5, 3727.5), (3344.4, 3693.0), (3324.0, 3673.7)], src='seen: Street View on I-405 northbound at (3448, 3802), 10/2026, and on the exit to Inglewood Ave at (3334, 3705), 11/2026: sand-coloured blocks on the barrier, a little over the camera; it ends some 45 m past the second. Its beginning by its shade in the aerial picture, z 3890'),
         dict(box=(3240.0, 3400.0, 3672.0, 3760.0), way=(-0.76, -0.65), kind=1, top=28, block=1, src='the same, along the exit'),
         dict(box=(2225.0, 2256.0, 1462.0, 1512.0), way=(0, 1), kind=0, top=25, block=1, src='seen: Street View on I-405 southbound at (2246, 1439), 9/2021: on the bridge over W 135th Street a wall of sand-coloured blocks on the barrier, level with the camera')]   # (heights: GUESSED to a quarter of a metre)
# where the fill was seen to stand in walls, with car parks up to their foot; and the fences of chain link behind a barrier (`sw`, kind 2; `side`: 1 the left, 2 the right)
UPRIGHT = [dict(box=(880.0, 945.0, -735.0, -636.0), src='seen: Street View 11/2020 up the first on-ramp to I-105 from Atwood Way, five views from (903.6, -657.5) on: concrete barriers on upright walls, a car park on either hand; the aerial picture (NAIP) has its stalls at the walls\' feet')]
FENCES = [dict(box=(895.0, 906.0, -693.0, -641.0), way=(0, -1), kind=1, side=1, top=28, block=2, src='seen: the same views: a fence of chain link behind the left barrier, from the street to some 35 m up the ramp, its top 2.8 m over the road (by the camera 2.45 m up: 2.75, 2.77 and 2.88)'),
          dict(box=(902.0, 945.0, -663.0, -641.0), way=(-0.77, -0.63), kind=1, side=2, top=28, block=2, src='the same, along the lane that turns up from the east'),
          dict(box=(905.0, 916.0, -688.0, -660.0), way=(-0.2, -0.98), kind=1, side=2, top=28, block=2, src='the same, on along the right barrier')]
BARE = [dict(box=(884.0, 902.0, -660.0, -636.0), src='seen: Street View 8/2025 from (902.9, -637.8): no tree at the corner of the car park by the ramp\'s foot')]
STEEL = [dict(box=(2340.0, 2420.0, 118.0, 172.0), way=(0, 1), src='seen: Street View on I-405 southbound at (2394, 103), 4/2021: a guardrail along the shoulder before the post of the signs over the road'),
         dict(box=(2225.0, 2256.0, 1425.0, 1462.0), way=(0, 1), kind=0, src='seen: Street View on I-405 southbound at (2246, 1439), 9/2021: a W-beam guardrail up to the bridge\'s barrier'),
         dict(box=(2230.0, 2256.0, 2238.0, 2300.0), way=(0, 1), kind=0, src='seen: Street View on I-405 southbound at (2251, 2189), 9/2021: a W-beam guardrail before the bridge over Rosecrans Avenue'),
         dict(box=(2278.0, 2300.0, 2300.0, 2470.0), way=(0, -1), kind=0, src='seen: Street View on I-405 northbound at (2283, 2415), 3/2021: a W-beam guardrail on wooden posts between the freeway and the entrance from Rosecrans Avenue'),
         dict(box=(2278.0, 2300.0, 1000.0, 1110.0), way=(0, -1), kind=0, src='seen: Street View on I-405 northbound at (2280, 1066), 4/2021: a W-beam guardrail between the freeway and the exit to El Segundo Boulevard, grass behind it'),
         dict(box=(2290.0, 2340.0, 500.0, 700.0), way=(0.18, -0.98), kind=0, src='seen: Street View on I-405 northbound at (2315, 621), 4/2021: a W-beam guardrail on wooden posts beside the ramp\'s bridge')]
DIKES = [dict(box=(2150.0, 2420.0, 172.0, 2660.0), way=(0, 1), src='seen: Street View on I-405 southbound at z 499, 802, 1033 (4/2021), 1298, 1699, 2106 and 2502 (9/2021): no guardrail and no barrier, the asphalt of the shoulder ends at a low dike and the bank begins behind it, earth, dry grass, shrubs and trees (the steel guardrails of the pictures of 2025 came with the works since 2023); at z 2798 a barrier of concrete')]
# the outer rail of the freeway's older bridges: concrete lower than elsewhere and a tube of steel on it (`sw`, kind 3), on the stretch drawn as a bridge
TUBES = [dict(box=(2235.0, 2275.0, 2290.0, 2350.0), way=(0, 1), kind=0, src='seen: Street View on I-405 southbound at (2250, 2278), 9/2021: a tube on the barrier over Rosecrans Avenue'),
         dict(box=(2275.0, 2305.0, 2290.0, 2355.0), way=(0, -1), kind=0, src='GUESSED: the other side of the same bridge'),
         dict(box=(2560.0, 2630.0, 3080.0, 3145.0), way=(0.76, 0.65), kind=0, src='seen: Street View on I-405 southbound at (2566, 3077), 12/2022: the same over Marine Avenue'),
         dict(box=(2630.0, 2715.0, 3095.0, 3170.0), way=(-0.76, -0.65), kind=0, src='GUESSED: the other side of the same bridge'),
         dict(box=(3065.0, 3130.0, 3515.0, 3575.0), way=(0.73, 0.68), kind=0, src='seen from afar: Street View on I-405 southbound at (3083, 3520), 12/2022, over Inglewood Avenue'),
         dict(box=(3080.0, 3155.0, 3480.0, 3550.0), way=(-0.73, -0.68), kind=0, src='GUESSED: the other side of the same bridge'),
         dict(box=(3490.0, 3565.0, 3885.0, 3950.0), way=(0.76, 0.65), kind=0, src='seen: Street View on I-405 southbound at (3507, 3894), 4/2021: the same over Manhattan Beach Boulevard'),
         dict(box=(3495.0, 3580.0, 3865.0, 3955.0), way=(-0.76, -0.65), kind=0, src='GUESSED: the other side of the same bridge'),
         dict(box=(3790.0, 3995.0, 4095.0, 4305.0), way=(-0.76, -0.65), kind=0, src='seen: Street View on I-405 northbound at (3934, 4221), 3/2021: a tube on posts some 3 m apart over the barrier of the bridge over Hawthorne Boulevard, on either side of the freeway'),
         dict(box=(3790.0, 3995.0, 4095.0, 4305.0), way=(0.76, 0.65), kind=0, src='the same view')]
def shade(x, z):
    """whether what is dark there lies on the road's side of a wall that was seen, in its shade"""
    for w in WALLS:
        for (ax, az), (bx, bz) in zip(w.get('line', []), w.get('line', [])[1:]):
            l = math.hypot(bx - ax, bz - az); ux, uz = (bx - ax) / l, (bz - az) / l; t = (x - ax) * ux + (z - az) * uz
            if -1 <= t <= l + 1 and -SHADE < (x - ax) * -uz + (z - az) * ux < 0.7: return True
    return False
def along(g, R, w):
    """the runs [first point, last point) of deck g (its points R) whose right side (`side` 1: left) the row w means"""
    side = w.get('side', 2)
    x0, x1, z0, z1 = w['box']; n = len(R); k = 0; d = (R[-1][0] - R[0][0], R[-1][1] - R[0][1])
    if g[0] != w.get('kind', g[0]) or d[0] * w['way'][0] + d[1] * w['way'][1] < 0.6 * math.hypot(*d): return
    on = [x0 <= (a[0] + b[0]) / 2 <= x1 and z0 <= (a[1] + b[1]) / 2 <= z1 and (a[5] & b[5] & side or a[5] >> 27 + side & 1) and not (a[5] & b[5] & 8) for a, b in zip(R, R[1:])]
    while k < n - 1:
        if not on[k]: k += 1; continue
        e = k
        while e < n - 1 and on[e]: e += 1
        yield k, e, sum(math.hypot(R[m + 1][0] - R[m][0], R[m + 1][1] - R[m][1]) for m in range(k, e)); k = e
def sides(tiles):
    """the walls against the noise that stand on a deck's outer barrier (`sw`: which deck of `f`, from which of its points, to which, its side: 1 left | 2 right, how high over the road (dm), which blocks: 0 brown | 1 sand | 2 none, a fence of chain link | 3 none, a tube of steel on a low barrier) and the guardrails of steel that stand on a bank in the barrier's place (`gr`: deck, from, to, side; side + 4: only a dike of asphalt)"""
    A = collections.Counter()
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; sw, gr = [], []
        for fi, g in enumerate(t.get('f', [])):
            if g[0] not in (0, 1): continue
            R = rows_of(g, ox, oz)
            for w in WALLS:
                for k, e, m in along(g, R, w): sw += [fi, k, e, 2, w['top'], w['block']]; A['m of sound wall'] += m
            for w in FENCES:
                for k, e, m in along(g, R, w): sw += [fi, k, e, w['side'], w['top'], w['block']]; A['m of fence on a barrier'] += m
            for w in TUBES:
                for k, e, m in along(g, R, w):
                    a = k
                    while a < e:
                        if not R[a][5] & R[a + 1][5] & 32: a += 1; continue
                        b = a
                        while b < e and R[b][5] & R[b + 1][5] & 32: b += 1
                        sw += [fi, a, b, 2, 9, 3]; A['m of tube on a bridge\'s barrier'] += sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(R[a:b], R[a + 1:b + 1])); a = b
            for w in DIKES:
                for k, e, m in along(g, R, w): gr += [fi, k, e, 6]; A['m of dike'] += m
            for w in STEEL:                                                       # (after the dikes: where both are said the guardrail stands)
                for k, e, m in along(g, R, w): gr += [fi, k, e, 2]
        for key, v in (('sw', sw), ('gr', gr)):
            t.pop(key, None)
            if v: t[key] = v
    return A
KINDS = {'gum': 2, 'round': 1, 'pine': 6, 'shrub': 12}                            # (world.py TREE_KINDS)
def kind_of(x, z, r, v):
    """what stands there, by its crown and by what was seen along the way (SPOTS); r its crown's radius, v how light it is"""
    if v > 86 and r < 4.2 or r < 1.9: return 'shrub'
    for (x0, x1, z0, z1), share, k in SPOTS:
        if x0 <= x <= x1 and z0 <= z <= z1 and (int(x * 7) * 73856093 ^ int(z * 7) * 19349663) % 100 < share: return k
    return 'gum' if r > 2.4 else 'round'
SPOTS = [((2190.0, 2262.0, 1380.0, 1780.0), 75, 'pine'), ((2190.0, 2280.0, 2440.0, 2600.0), 45, 'pine')]   # (Street View along I-405 southbound, 8–10/2025: tall pines on the bank at z 1523; figs and pines at z 2513; eucalypts at z 534 and z 863)
def by_decks(tiles, m=2.0, up=0.5):
    """→ whether a point lies within m of the edge of a deck that stands more than `up` off the ground (each side of it as wide as it is): a trunk there would come up through its barrier — or (w28) in an open cut:
    on its roadway or its planted slope (1 : 2, world.py SLOPE_RUN), where what is planted at the ground's height hung in the air"""
    g = collections.defaultdict(list)
    for (i, j), t in tiles.items():
        for f in t.get('f', []):
            P = [(i * T + f[6 + 4 * k] / 10, j * T + f[7 + 4 * k] / 10, f[8 + 4 * k] / 100, f[9 + 4 * k]) for k in range((len(f) - 6) >> 2)]
            for a, b in zip(P, P[1:]):
                low = max(-a[2], -b[2])
                if max(a[2], b[2]) > up: row = (a, b, f[2] / 10 + m, f[3] / 10 + m)
                elif low > 0.05 and not (a[3] >> 24 & 1 and b[3] >> 24 & 1): row = (a, b, *(f[q] / 10 + 0.4 + (2.0 * low if (a[3] | b[3]) >> bit & 1 else 0.0) for q, bit in ((2, 48), (3, 49))))
                else: continue
                e = max(row[2], row[3]) + 1
                for u in range(int((min(a[0], b[0]) - e) // 50), int((max(a[0], b[0]) + e) // 50) + 1):
                    for v in range(int((min(a[1], b[1]) - e) // 50), int((max(a[1], b[1]) + e) // 50) + 1): g[(u, v)].append(row)
    def near_(x, z):
        for a, b, l, r in g.get((int(x // 50), int(z // 50)), ()):
            dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1e-9; s = max(0.0, min(1.0, ((x - a[0]) * dx + (z - a[1]) * dz) / L / L)); d = math.hypot(x - a[0] - dx * s, z - a[1] - dz * s)
            if d < (r if (z - a[1]) * dx - (x - a[0]) * dz > 0 else l): return True
        return False
    return near_
def plant(tiles, seen, keep_out, world=None):
    """the crowns read, a tree each; the trees a rule had stood there are taken away (they were guesses: what stands there is seen)"""
    from shapely.geometry import Polygon, Point
    from shapely.prepared import prep
    KO = [prep(Polygon(q)) for q in keep_out]; A = collections.Counter(); by = collections.defaultdict(list); cells = {tuple(c) for c in seen['cells']}
    deck = by_decks(tiles, 2.1)                                                    # (the tiles keep decimetres)
    rows = [(x, z, r, KINDS[kind_of(x, z, r, v)], None) for x, z, r, v in seen['trees']]
    if world and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'laser_seen.json.gz')):   # (31/12/2026: what the laser survey saw goes first — laser.py, canopy.py `merged`)
        import canopy as CN
        rows = []
        for x, z, r, k, h in CN.merged({'crowns': [[x * 10, z * 10, r * 10, 2 if v > 86 and r < 4.2 or r < 1.9 else 0] for x, z, r, v in seen['trees']]}, world, A):
            if (int(x // 10), int(z // 10)) not in cells: continue
            if k > 2: rows.append((x, z, -r, k - 3, max(1.5, h - CN.HEAD[k - 3] * min(1.0, r / 2.4)))); continue
            spot = next((kd for (x0, x1, z0, z1), share, kd in SPOTS if x0 <= x <= x1 and z0 <= z <= z1 and (int(x * 7) * 73856093 ^ int(z * 7) * 19349663) % 100 < share), None)
            kd = 'shrub' if k == 2 or h and h < 2.4 else spot or (CN.by_shape(x, z, r, h) if h else kind_of(x, z, r, 0)); rows.append((x, z, r / CN.WIDE[kd] if h else r, CN.CODE[kd], h))
    for x, z, r, k, h in rows:
        if not any(q.contains(Point(x, z)) for q in KO) and not shade(x, z):
            if deck(x, z): A['too near a raised deck, or in a cut: left out'] += 1; continue
            by[(int(x // T), int(z // T))].append((x, z, r, k, h))
    for (i, j), t in tiles.items():
        ox, oz = i * T, j * T; P = t.get('p', []); P = P[:len(P) - t.pop('pn', 0)]
        bare = lambda q: any(w['box'][0] <= ox + q[1] / 10 <= w['box'][1] and w['box'][2] <= oz + q[2] / 10 <= w['box'][3] for w in BARE)
        gone = [q for q in P if q[0] in (0, 1) and bare(q) or q[0] in (0, 1) and (int((ox + q[1] / 10) // 10), int((oz + q[2] / 10) // 10)) in cells and not any(k.contains(Point(ox + q[1] / 10, oz + q[2] / 10)) for k in KO)]; A['trees of a rule taken away'] += len(gone); ids = {id(q) for q in gone}; P = [q for q in P if id(q) not in ids]
        new = [[1, int(round((x - ox) * 10)), int(round((z - oz) * 10)), k, int(round(h * 10)), int(round(max(1.2, min(3.6, -r / 0.94)) * 10))] if r < 0 else [0, int(round((x - ox) * 10)), int(round((z - oz) * 10)), k, max(8, int(round(r * 10)))] + ([-1, int(round(h * 10))] if h else []) for x, z, r, k, h in by.get((i, j), [])]
        A['planted, trees'] += sum(1 for q in new if q[0] == 0 and q[3] != 12); A['planted, shrubs'] += sum(1 for q in new if q[0] == 0 and q[3] == 12); A['planted, palms'] += sum(1 for q in new if q[0] == 1)
        if new or gone: t['p'] = P + new
        if new: t['pn'] = len(new)
    return A

if __name__ == '__main__':
    if sys.argv[1] == 'read':                                                     # in the pictures' folder: python3 roadside.py read <world> [i_j …]
        W = sys.argv[2]; want = [tuple(map(int, a.split('_'))) for a in sys.argv[3:]] or sorted(tuple(map(int, f[:-5].split('_'))) for f in os.listdir(os.path.join(W, 'tiles')) if f.endswith('.json')); A = collections.Counter(); out, cells = [], []
        for i, j in want:
            f = os.path.join(W, 'tiles', '%d_%d.json' % (i, j)); near_ = any(os.path.exists(q) and any(g[0] in (0, 1) for g in json.load(open(q)).get('f', [])) for q in (os.path.join(W, 'tiles', '%d_%d.json' % (i + a, j + b)) for a in (-1, 0, 1) for b in (-1, 0, 1)))
            if not near_: continue
            c = crowns(W, i, j)
            if c is None: A['tiles with no picture'] += 1; print('no picture', i, j); continue
            A['crowns'] += len(c[0]); A['tiles'] += 1; out += c[0]; cells += c[1]; print(i, j, len(c[0]), flush=True)
        json.dump({'note': 'what grows beside the freeways, read off the aerial picture (NAIP, U.S. Geological Survey, public domain) on 27/12/2026 by roadside.py: trees: [x, z, the crown\'s radius (m), how light it is (0 … 255)]; cells: the squares of 10 m that were looked at (x // 10, z // 10): there no rule plants a tree',
                   'trees': [[round(x, 1), round(z, 1), round(r, 1), int(v)] for x, z, r, v in out], 'cells': sorted(cells)}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roadside_seen.json'), 'w'), separators=(',', ':')); print(dict(A)); sys.exit()
    W = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); tiles = {}
    for f in sorted(os.listdir(os.path.join(W, 'tiles'))):
        if f.endswith('.json'): t = json.load(open(os.path.join(W, 'tiles', f))); tiles[(t['i'], t['j'])] = t
    was = {k: json.dumps(t, separators=(',', ':')) for k, t in tiles.items()}; seen = json.load(open(os.path.join(H, 'roadside_seen.json')))
    zones = [[(z['ring'][q], z['ring'][q + 1]) for q in range(0, len(z['ring']) - 1, 2)] for z in json.load(open(os.path.join(W, 'zones.json')))]
    A = banks(tiles, zones); A.update(sides(tiles)); A.update(plant(tiles, seen, zones, W)); n = 0
    for k, t in tiles.items():
        s = json.dumps(t, separators=(',', ':'))
        if s != was[k]: open(os.path.join(W, 'tiles', '%d_%d.json' % k), 'w').write(s); n += 1
    f = os.path.join(W, 'index.json'); ix = json.load(open(f))                    # (the points index.json lists for the page's reader of a deck's flags, world.py xsec_probe: the banks laid here are in them)
    for q in ix.get('xsec_probe', []):
        t = tiles.get(tuple(map(int, q[0].split('_'))))
        if t and q[1] < len(t.get('f', [])) and 9 + 4 * q[2] < len(t['f'][q[1]]): v = t['f'][q[1]][9 + 4 * q[2]]; q[3:7] = [((v >> 32) & 255) / 10, ((v >> 40) & 255) / 10, (v >> 31) & 1, (v >> 48) & 3]
    for q in ix['tiles']:
        if (q[0], q[1]) in tiles: q[2] = os.path.getsize(os.path.join(W, 'tiles', '%d_%d.json' % (q[0], q[1])))
    json.dump(ix, open(f, 'w'), separators=(',', ':'))
    print({k: round(v) for k, v in A.items()}, n, 'tiles written')
