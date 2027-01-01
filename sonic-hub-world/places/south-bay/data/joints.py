"""joints.py <world dir> [step …]: what ought to touch, touches: laid right after a bake, before anything reads the ground.

1. A raised middle is one thing where two ways of the map follow one another. streets.py lays the middle of a divided
   road way by way; where the next way's begins a little to one side, or its end is taken for the middle's own, both are
   rounded and a notch or a slit stays between them: half a metre of ground seen through the kerb. What is narrower than
   CLOSE there is no opening (the narrowest one, a crosswalk's, is 2.4 m): it is filled, of the kind of what lies on both
   sides of it (a planted bed's goes on planted, else paved): rows of `w`, outlines as streets.py's.
2. Bare ground seen in a slit narrower than SLIT between a roadway and what it ought to reach (the next way's paving where
   the street bends at the joint, its own middle, a walk) is paved: rows of `o`, the paving where roads meet. A strip
   between two walks, or between a walk and a middle, stays as it is: that may be grass.
3. A tunnel's cover reaches to the far edge of what passes over its mouth. The map ends each bore's `tunnel` where its
   drawer did; a road of the airport that lies partly beyond the southbound one's end was a road over an open cut. And two
   bores side by side end together (within TWIN of one another).
4. A wall, a fence or a hedge of the map that runs along an open cut stood on its edge there; the edge drawn here lies a
   little elsewhere (its bank 1 : 2), and a piece of it hung over the bank. Such a piece is left out.
5. A deck that ends over the way on the ground it goes on as (index.json `steps`: where, and how high) comes down to it over
   its last FADE metres, and nothing closes that end.
Run again it finds next to nothing. (steps by name: middles, slits, mouths, hung, ends.)
"""
import sys, os, json, math, collections
import shapely
from shapely.geometry import Polygon, box
from shapely.strtree import STRtree
W = sys.argv[1] + '/tiles/'; T = 500.0; CLOSE = 1.6; LEAST = 0.04; SLIT = 1.2; SEEN = 0.12
CACHE = {}


def pieces(i, j):
    """one tile's roadways (r), walks and aprons (w), raised middles (6 paved, 7 lawn, 8 mulch): [(what, polygon)], world metres"""
    if (i, j) in CACHE: return CACHE[(i, j)]
    f = f'{W}{i}_{j}.json'; out = CACHE[(i, j)] = []
    if not os.path.exists(f): return out
    t = json.load(open(f)); ox, oz = i * T, j * T; what = {0: 'r', 1: 'r', 3: 'w', 5: 'w', 6: 6, 7: 7, 8: 8, 16: 6, 17: 7, 18: 8}
    def add(k, P):
        g = Polygon(P).buffer(0) if len(P) > 2 else None
        if g is not None and g.area > 1e-4: out.append((k, g))
    def steps(q, s):
        P, x, z = [], 0, 0
        for a in range(s, len(q) - 1, 2): x += q[a]; z += q[a + 1]; P.append((ox + x / 100, oz + z / 100))
        return P
    for q in t.get('k', []):
        if q[0] not in what: continue
        A, B, x, z = [], [], 0, 0
        for a in range(1, len(q) - 3, 4): x += q[a]; z += q[a + 1]; A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + q[a + 2]) / 100, oz + (z + q[a + 3]) / 100))
        for n in range(len(A) - 1): add(what[q[0]], [A[n], A[n + 1], B[n + 1], B[n]])
    for q in t.get('w', []):
        if q[0] in what: add(what[q[0]], steps(q, 2 + 2 * q[1]))
    for q in t.get('c', []): add('w', steps(q, 1))
    for q in t.get('o', []): add('r', [(ox + q[a] / 10, oz + q[a + 1] / 10) for a in range(1, len(q) - 1, 2)])
    return out


def round_(i, j, lap):
    """the pieces of a tile and of its neighbours that reach into it (or lap round it)"""
    B = box(i * T - lap, j * T - lap, i * T + T + lap, j * T + T + lap)
    return [(k, g) for a in (-1, 0, 1) for b in (-1, 0, 1) for k, g in pieces(i + a, j + b) if g.intersects(B)]


def tiles():
    for f in sorted(os.listdir(W)):
        i, j = map(int, f[:-5].split('_'))
        for k in [k for k in CACHE if k[0] < i - 1]: del CACHE[k]
        yield i, j


def write(new):
    for (i, j), rows in new.items():
        f = f'{W}{i}_{j}.json'; t = json.load(open(f))
        for k, row in rows: t.setdefault(k, []).append(row)
        json.dump(t, open(f, 'w'), separators=(',', ':'))


def middles():
    """1: every tile's middles closed over what is narrower than CLOSE"""
    new = collections.defaultdict(list); n = collections.Counter(); seen = []; CACHE.clear()
    for i, j in tiles():
        M = [(k, g) for k, g in round_(i, j, 20) if k in (6, 7, 8)]
        if not M: continue
        U = shapely.union_all([g.buffer(.01) for _, g in M]); G = [g for _, g in M]; tr = STRtree(G)
        C = U.buffer(CLOSE / 2, join_style=2).buffer(-CLOSE / 2, join_style=2).difference(U)
        for p in getattr(C, 'geoms', [C]):
            c = p.representative_point()
            if p.area < LEAST or not (i * T <= c.x < i * T + T and j * T <= c.y < j * T + T): continue
            # what it lies between holds most of its rim (a hollow bend of one kerb is no gap)
            near = [q for q in tr.query(p.buffer(.06)) if G[q].distance(p) < .06]; rim = p.exterior; on = rim.intersection(U.buffer(.03)).length / max(rim.length, 1e-6)
            if on < 0.6: n['left: open along its rim'] += 1; continue
            kinds = collections.Counter(M[q][0] for q in near); kd = 6 if 6 in kinds else kinds.most_common(1)[0][0]
            g = p.buffer(.012, join_style=2).simplify(.01); P = list(shapely.geometry.polygon.orient(Polygon(g.exterior), 1.0).exterior.coords)[:-1]
            q = [(int(round((x - i * T) * 100)), int(round((z - j * T) * 100))) for x, z in P]; q = [v for a, v in enumerate(q) if v != q[a - 1]]
            if len(q) < 3: continue
            r = [q[0][0], q[0][1]]
            for a, b in zip(q, q[1:]): r += [b[0] - a[0], b[1] - a[1]]
            new[(i, j)].append(('w', [kd, 0] + r))
            if kd != 6: new[(i, j)].append(('w', [kd + 10, 0] + r))
            n['closed'] += 1; n['m2'] += p.area; seen.append((round(p.area, 2), round(c.x, 1), round(c.y, 1), kd))
    write(new); seen.sort(reverse=True); print('raised middles made one where two ways follow one another:', {k: round(v, 1) for k, v in n.items()}, seen[:10], flush=True)


def slits():
    """2: the ground seen in a slit beside a roadway, paved"""
    new = collections.defaultdict(list); n = collections.Counter(); seen = []; CACHE.clear()
    for i, j in tiles():
        M = round_(i, j, 5)
        if not M: continue
        U = shapely.union_all([g.buffer(.015) for _, g in M]); R = [g for k, g in M if k == 'r']; tr = STRtree(R) if R else None
        if tr is None: continue
        C = U.buffer(SLIT / 2, join_style=2).buffer(-SLIT / 2, join_style=2).difference(U)
        for p in getattr(C, 'geoms', [C]):
            c = p.representative_point()
            if p.area < SEEN or not (i * T <= c.x < i * T + T and j * T <= c.y < j * T + T): continue
            if not any(R[q].distance(p) < .06 for q in tr.query(p.buffer(.06))): n['left: no roadway beside it'] += 1; continue
            g = p.buffer(.06, join_style=2).simplify(.02); P = list(Polygon(g.exterior).exterior.coords)[:-1]
            if len(P) < 3: continue
            new[(i, j)].append(('o', [0] + [v for x, z in P for v in (round((x - i * T) * 10, 1), round((z - j * T) * 10, 1))]))
            n['paved'] += 1; n['m2'] += p.area; seen.append((round(p.area, 2), round(c.x, 1), round(c.y, 1)))
    write(new); seen.sort(reverse=True); print('slits of bare ground beside a roadway, paved:', {k: round(v, 1) for k, v in n.items()}, seen[:14], flush=True)


COVER, WALLS, TWIN = 1 << 24, 3, 14.0                                                          # (a deck's fourth number at each point: covered · a wall on either side)


def mouths():
    """3: the cover of a tunnel led on under what passes over its mouth"""
    n = collections.Counter(); seen = []
    for f in sorted(os.listdir(W)):
        t = json.load(open(W + f)); ox, oz = t['i'] * T, t['j'] * T; over = None; hit = False; pts_ = lambda e: [(ox + e[6 + 4 * k] / 10, oz + e[7 + 4 * k] / 10) for k in range((len(e) - 6) // 4)]
        bores = [(a, shapely.LineString(Q[k:k + 2])) for a, e in enumerate(t.get('f', [])) for Q in [pts_(e)] for k in range(len(Q) - 1) if e[9 + 4 * k] & e[13 + 4 * k] & COVER and e[8 + 4 * k] < -300]
        def twin(a, p, u):                                                        # (does another bore's cover run beside point p of deck a, u its way)
            for b, l in bores:
                if b == a or l.distance(shapely.Point(p)) > TWIN: continue
                q = l.interpolate(l.project(shapely.Point(p)))
                if abs((p[0] - q.x) * u[0] + (p[1] - q.y) * u[1]) < 1.0: return True
            return False
        for a, e in enumerate(t.get('f', [])):
            m = (len(e) - 6) // 4; P = pts_(e); on = lambda k: e[9 + 4 * k] >> 24 & 1
            for k, d in [(k, 1) for k in range(m - 1) if on(k) and not on(k + 1)] + [(k, -1) for k in range(1, m) if on(k) and not on(k - 1)]:
                if e[8 + 4 * k] > -300: continue                                     # (less than three metres down: no room under a road)
                if over is None:
                    G = [g for q, g in pieces(t['i'], t['j'])]
                    for v in t.get('r', []):
                        L = [(ox + v[q] / 10, oz + v[q + 1] / 10) for q in range(2, len(v) - 1, 2)]
                        if len(L) > 1: G.append(shapely.LineString(L).buffer(v[0] / 10, cap_style=2))
                    over = shapely.union_all(G)
                q = k + d
                while 0 <= q < m and e[8 + 4 * q] < -300:
                    l = math.dist(P[q - d], P[q]) or 1.0
                    if not (shapely.LineString([P[q - d], P[q]]).intersection(over).length > 0.5 or twin(a, P[q], ((P[q][0] - P[q - d][0]) / l, (P[q][1] - P[q - d][1]) / l))): break
                    e[9 + 4 * q] |= COVER | WALLS; hit = True; n['points covered'] += 1; seen.append((round(P[q][0], 1), round(P[q][1], 1))); q += d
        if hit: json.dump(t, open(W + f, 'w'), separators=(',', ':'))
    print("tunnels' covers led on under what passes over their mouths:", dict(n), seen[:12], flush=True)


def hung():
    """4: pieces of a wall, a fence or a hedge (`bl`) over an open cut or its banks, left out"""
    n = 0; seen = []; Q = []
    for i, j in sorted(tiles()):
        for e in json.load(open(f'{W}{i}_{j}.json')).get('f', []):
            P = [(i * T + e[6 + 4 * k] / 10, j * T + e[7 + 4 * k] / 10, e[8 + 4 * k] / 100, e[9 + 4 * k]) for k in range((len(e) - 6) // 4)]
            for a, b in zip(P, P[1:]):
                if min(a[2], b[2]) > -0.3 or a[3] & b[3] & COVER: continue
                l = math.dist(a[:2], b[:2]) or 1.0; rx, rz = -(b[1] - a[1]) / l, (b[0] - a[0]) / l; bank = a[3] >> 48 & 3
                def edge(p, s, bit):
                    o = e[2 if s < 0 else 3] / 10 - (p[3] >> (8 if s < 0 else 16) & 255) / 10 + (2 * max(0.0, -p[2]) if bank & bit else 0.0); return p[0] + rx * s * o, p[1] + rz * s * o
                Q.append(Polygon([edge(a, -1, 1), edge(b, -1, 1), edge(b, 1, 2), edge(a, 1, 2)]).buffer(0).buffer(-0.35))
    tree = STRtree(Q)
    for i, j in sorted(tiles()):
        f = f'{W}{i}_{j}.json'; t = json.load(open(f)); out = []; hit = False
        for b in t.get('bl', []):
            P = [(b[k], b[k + 1]) for k in range(2, len(b) - 1, 2)]; run = [P[0]]
            for p, q in zip(P, P[1:]):
                s = shapely.LineString([(i * T + p[0] / 10, j * T + p[1] / 10), (i * T + q[0] / 10, j * T + q[1] / 10)])
                if any(Q[k].intersection(s).length > 0.3 for k in tree.query(s)):
                    n += 1; hit = True; seen.append((round(s.centroid.x), round(s.centroid.y)))
                    if len(run) > 1: out.append(b[:2] + [v for c in run for v in c])
                    run = [q]
                else: run.append(q)
            if len(run) > 1: out.append(b[:2] + [v for c in run for v in c])
        if hit: t['bl'] = out; json.dump(t, open(f, 'w'), separators=(',', ':'))
    print('pieces of a wall or a fence that hung over an open cut, left out:', n, seen[:20], flush=True)


def ends():
    """5: the decks' ends that index.json `steps` names, brought down to the ground"""
    FADE, CLOSED = 12.0, 1 << 30; g = sys.argv[1] + '/index.json'; ix = json.load(open(g)); left = []; done = []
    for x, z, up in ix.get('steps', []):
        hit = False
        for i, j in {(int((x + a) // T), int((z + b) // T)) for a in (-1, 1) for b in (-1, 1)}:
            f = f'{W}{i}_{j}.json'
            if not os.path.exists(f): continue
            t = json.load(open(f)); was = hit
            for e in t.get('f', []):
                n = (len(e) - 6) // 4; at = lambda k: (i * T + e[6 + 4 * k] / 10, j * T + e[7 + 4 * k] / 10)
                for ks in (range(n), range(n - 1, -1, -1)):
                    if n < 2 or math.dist(at(ks[0]), (x, z)) > 0.3 or abs(e[8 + 4 * ks[0]] / 100 - up) > 0.02: continue
                    s = 0.0; p = at(ks[0])
                    for k in ks:
                        s += math.dist(at(k), p); p = at(k)
                        if s >= FADE: break
                        e[8 + 4 * k] = max(0, int(round(e[8 + 4 * k] - 100 * up * (1 - s / FADE))))
                    e[9 + 4 * ks[0]] &= ~CLOSED; hit = True
            if hit and not was: json.dump(t, open(f, 'w'), separators=(',', ':'))
        (done if hit else left).append([x, z, up])
    if done or not left: ix['steps'] = left; ix['counts']['bridges: decks meeting the ground with a step over 5 cm'] = len(left); json.dump(ix, open(g, 'w'), separators=(',', ':'))
    print('decks brought down to the way on the ground they end at:', done, 'left:', left, flush=True)


for step in ([globals()[k] for k in sys.argv[2:]] or (middles, slits, mouths, hung, ends)): step()
