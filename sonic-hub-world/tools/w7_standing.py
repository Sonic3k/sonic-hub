"""Round 7 survey, part A: things that stand, against every surface a car drives on — read from the baked tiles exactly as
engine/world/tilework.js draws them (it changes nothing).
python3 tools/w7_standing.py <world dir> <out dir>  → standing.json (every hit with coordinates) and a printed table.

Standing things in the tiles: p 0 tree (trunk r 0.2), 1 palm (r 0.25), 2 street light (pole r 0.08, 9 m), 4 sign post
(r 0.03, 2.25 m), 5 parked car (a box 4.6 × 1.8 about its point, heading p[3]); s signal pole (r 0.14, 6.3 m); q pier
columns (half 0.8–0.85). Surfaces a car drives on: k strips 0/1 (street roadways), o outlines (paving where roads meet),
r ribbons 0/1 (street / service way or lot aisle; 2 runway left out), f structures (freeway, ramp and bridge decks, at
their height: a thing under a deck higher than the thing's top is not in it). Walks: k strips 3 (A = kerb, B = back).
Tests: IN (centre inside a roadway, or the thing's footprint over it for a car), EDGE (outside but within 0.45 m + its
radius of a roadway's edge: AASHTO's 1.5 ft lateral offset from the kerb's face), WALK (on a walk strip with less than
1.2 m of walk left beside it — the clear width, PROWAG R302.3 / ADA 4 ft)."""
import sys, os, json, glob, math
from shapely.geometry import Polygon, Point, LineString, box
from shapely.strtree import STRtree
from shapely import affinity
from shapely.ops import unary_union
T = 500.0
KIND = {0: ('tree', 0.2, 8.0), 1: ('palm', 0.25, 12.0), 2: ('street light', 0.08, 9.0), 4: ('sign post', 0.03, 2.25), 5: ('parked car', 0.9, 1.5)}

def right_normals(X, Z):
    n = len(X); R = []
    for i in range(n):
        a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1
        R.append((-(Z[b] - Z[a]) / l, (X[b] - X[a]) / l))
    return R

def quads(A, B):
    out = []
    for i in range(len(A) - 1):
        p = Polygon([A[i], B[i], B[i + 1], A[i + 1]])
        if not p.is_valid: p = p.buffer(0)
        if p.area > 0.01: out.append(p)
    return out

def load(wd):
    roads, kinds, decks, walks, things = [], [], [], [], []
    global RAISED; RAISED = []                                     # medians, islands, walks' corners and cut outlines: kerbed, not roadway
    for f in sorted(glob.glob(os.path.join(wd, 'tiles', '*.json'))):
        t = json.load(open(f)); ox, oz = t['i'] * T, t['j'] * T
        for k in t.get('k', []):
            kind, n = k[0], (len(k) - 1) >> 2; A, B = [], []; x = z = 0
            for i in range(n):
                x += k[1 + 4 * i]; z += k[2 + 4 * i]
                A.append((ox + x / 100, oz + z / 100)); B.append((ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100))
            if kind in (0, 1):
                for q in quads(A, B): roads.append(q); kinds.append('street')
            elif kind in (6, 7, 8):
                RAISED.extend(quads(A, B))
            elif kind == 3:
                for i in range(n - 1):
                    q = quads(A[i:i + 2], B[i:i + 2])
                    if q: walks.append((q[0], LineString(A[i:i + 2]), LineString(B[i:i + 2])))
        for c in t.get('c', []):
            n = (len(c) - 1) >> 1; P = []; x = z = 0
            for i in range(n): x += c[1 + 2 * i]; z += c[2 + 2 * i]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(P); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: RAISED.append(g)
        for w in t.get('w', []):
            if w[0] == 5: continue                                   # an apron is driven over
            nr = w[1]; at0 = 2 + 2 * nr; n = (len(w) - at0) >> 1; P = []; x = z = 0
            for i in range(n): x += w[at0 + 2 * i]; z += w[at0 + 2 * i + 1]; P.append((ox + x / 100, oz + z / 100))
            if n >= 3:
                g = Polygon(P); g = g if g.is_valid else g.buffer(0)
                if g.area > 0.01: RAISED.append(g)
        for o in t.get('o', []):
            P = [(ox + o[1 + 2 * i] / 10, oz + o[2 + 2 * i] / 10) for i in range((len(o) - 1) >> 1)]
            if len(P) >= 3:
                p = Polygon(P); p = p if p.is_valid else p.buffer(0)
                if p.area > 0.01: roads.append(p); kinds.append('crossing')
        for r in t.get('r', []):
            if r[1] == 2: continue
            P = [(ox + r[2 + 2 * i] / 10, oz + r[3 + 2 * i] / 10) for i in range((len(r) - 2) >> 1)]
            if len(P) >= 2:
                g = LineString(P).buffer(r[0] / 10, cap_style=2)
                if g.area > 0.01: roads.append(g); kinds.append('service/aisle' if r[1] else 'street ribbon')
        for fs in t.get('f', []):
            n = (len(fs) - 6) >> 2
            if n < 2: continue
            wl, wr = fs[2] / 10, fs[3] / 10
            X = [ox + fs[6 + 4 * i] / 10 for i in range(n)]; Z = [oz + fs[7 + 4 * i] / 10 for i in range(n)]
            H = [fs[8 + 4 * i] / 100 for i in range(n)]; F = [fs[9 + 4 * i] for i in range(n)]
            WL = [wl - ((F[i] >> 8) & 255) / 10 for i in range(n)]; WR = [wr - ((F[i] >> 16) & 255) / 10 for i in range(n)]
            R = right_normals(X, Z)
            for i in range(n - 1):
                if (F[i] >> 24) & 1 and (F[i + 1] >> 24) & 1: continue     # covered: a tunnel below ground
                A = [(X[j] - R[j][0] * WL[j], Z[j] - R[j][1] * WL[j]) for j in (i, i + 1)]
                B = [(X[j] + R[j][0] * WR[j], Z[j] + R[j][1] * WR[j]) for j in (i, i + 1)]
                q = quads(A, B)
                if q: decks.append((q[0], min(H[i], H[i + 1]), max(H[i], H[i + 1]), fs[0], fs[1]))
        for p in t.get('p', []):
            if p[0] in KIND:
                nm, r, h = KIND[p[0]]
                if p[0] in (0, 1): h = p[4] / 10 or h
                things.append({'kind': nm, 'x': ox + p[1] / 10, 'z': oz + p[2] / 10, 'r': r, 'h': h, 'a': p[3] if p[0] == 5 else None})
        for s in t.get('s', []):
            things.append({'kind': 'signal pole', 'x': ox + s[0] / 10, 'z': oz + s[1] / 10, 'r': 0.14, 'h': 6.3, 'a': None})
        for q in t.get('q', []):
            x, z, ang, h = ox + q[0] / 10, oz + q[1] / 10, q[2] * math.pi / 180, q[3] / 10
            sx, cz = math.sin(ang), math.cos(ang)
            if q[4] == 2:
                w, c = q[5] / 10, q[6] / 10
                if len(q) > 7: offs = [v / 10 for v in q[7:]]
                else:
                    m = 1 if w <= 11 else 2 if w <= 24 else 3
                    offs = [c + (0 if m == 1 else (k / (m - 1) - 0.5) * w * 0.62) for k in range(m)]
                for o in offs: things.append({'kind': 'pier column', 'x': x - sx * o, 'z': z + cz * o, 'r': 0.8, 'h': h - 1.6, 'a': None})
            elif q[4] == 0 and len(q) > 5:
                for o in [v / 10 for v in q[5:]]: things.append({'kind': 'pier column (rail)', 'x': x - sx * o, 'z': z + cz * o, 'r': 0.85, 'h': h - 1.7, 'a': None})
            elif q[4] != 1: things.append({'kind': 'pier column (rail)', 'x': x, 'z': z, 'r': 0.85, 'h': h - 1.7, 'a': None})
            else:
                for s_ in (-1, 1): things.append({'kind': 'pier column (deck)', 'x': x - sx * s_ * 4.2, 'z': z + cz * s_ * 4.2, 'r': 0.8, 'h': h - 1.3, 'a': None})
    return roads, kinds, decks, walks, things

def corridor(wd, ids, d=60.0):
    geo = []
    for rid in ids:
        r = json.load(open(os.path.join(wd, 'routes', rid + '.json'))); p = r['pts']
        P = [(p[i] / 1000, p[i + 1] / 1000) for i in range(0, len(p), 20)]
        geo.append(LineString(P).buffer(d, resolution=4))
    return unary_union(geo)

ROUTES = ['esa-att', 'att-anza-1a', 'att-anza-1b', 'att-anza-1c', 'att-anza-2a', 'att-anza-2b', 'att-anza-2c']

def main():
    wd, od = sys.argv[1], sys.argv[2]
    roads, kinds, decks, walks, things = load(wd)
    rr = STRtree(RAISED); rt = STRtree(roads); dt = STRtree([d[0] for d in decks]); wt = STRtree([w[0] for w in walks])
    cor = corridor(wd, ROUTES)
    from shapely.prepared import prep
    pc = prep(cor)
    hits = []
    for th in things:
        pt = Point(th['x'], th['z'])
        foot = pt.buffer(th['r'], resolution=4)
        if th['kind'] == 'parked car':
            a = math.radians(th['a'] or 0)
            foot = affinity.rotate(box(th['x'] - 2.3, th['z'] - 0.9, th['x'] + 2.3, th['z'] + 0.9), a, origin=(th['x'], th['z']), use_radians=True)
        res = None
        if any(RAISED[i].contains(pt) for i in rr.query(pt)) and th['kind'] != 'parked car':
            th['raised'] = True                                      # on a median, an island or a walk: not in the roadway (EDGE still measured to the roadway)
        # roadway on the ground
        cand = rt.query(foot.buffer(0.45 + 0.01))
        dmin, kin, inside = 1e9, None, False
        for i in cand:
            g = roads[i]
            if th['kind'] == 'parked car':
                # a car in a kerb's parking strip stands on the street's own strip (its parking lane): only a car that
                # stands on the paving where roads meet, or deeper than a parking lane (its middle > 2.6 m in from
                # every edge of the paving round it: in a travel lane or an aisle's middle) is counted
                if g.contains(pt):
                    if kinds[i] == 'crossing': inside = True; kin = 'crossing'; break
                    loc = unary_union([roads[j] for j in cand])
                    depth = loc.exterior.distance(pt) if loc.geom_type == 'Polygon' else min(gg.exterior.distance(pt) for gg in loc.geoms if gg.contains(pt)) if any(gg.contains(pt) for gg in loc.geoms) else 0
                    if depth > 2.6: inside = True; kin = kinds[i] + ' (%.1f m in)' % depth
                    break
                continue
            if g.contains(pt) and not th.get('raised'): inside = True; kin = kinds[i]; break
            if g.contains(pt): continue
            d = g.distance(pt)
            if d < dmin: dmin, kin = d, kinds[i]
        if inside: res = ('IN', kin, 0.0)
        elif th['kind'] != 'parked car' and dmin - th['r'] < 0.45: res = ('EDGE', kin, round(dmin - th['r'], 2))
        # decks: at the thing's height
        if res is None:
            for i in dt.query(foot):
                g, h0, h1, fk, br = decks[i]
                if not g.intersects(foot): continue
                if h0 < th['h'] + 0.3:                     # the deck is lower than the thing's top: it stands in / through the deck
                    res = ('IN', 'deck at %.1f m' % h0 if h0 > 0.25 else 'deck on the ground', 0.0); break
        if res is None and th['kind'] not in ('parked car',) and not th['kind'].startswith('pier'):
            for i in wt.query(pt):
                g, A, B = walks[i]
                if g.contains(pt):
                    da, db = A.distance(pt) - th['r'], B.distance(pt) - th['r']
                    if max(da, db) < 1.2: res = ('WALK', 'walk left %.2f m' % max(da, db), round(max(da, db), 2))
                    break
        if res:
            hits.append({'kind': th['kind'], 'test': res[0], 'on': res[1], 'gap': res[2], 'x': round(th['x'], 2), 'z': round(th['z'], 2),
                         'lat': round(33.92290 - th['z'] / 110574, 6), 'lon': round(th['x'] / 92371.6 - 118.395, 6),
                         'corridor': bool(pc.contains(Point(th['x'], th['z'])))})
    tot = {}
    for th in things:
        tot.setdefault(th['kind'], [0, 0]); tot[th['kind']][0] += 1
        if pc.contains(Point(th['x'], th['z'])): tot[th['kind']][1] += 1
    tab = {}
    for h in hits:
        key = (h['kind'], h['test']); tab.setdefault(key, [0, 0]); tab[key][0] += 1; tab[key][1] += h['corridor']
    json.dump({'totals': tot, 'table': {'%s|%s' % k: v for k, v in tab.items()}, 'hits': hits}, open(os.path.join(od, 'standing.json'), 'w'))
    print('kind | all on map (corridor) | IN map (corr) | EDGE map (corr) | WALK map (corr)')
    for k, (a, c) in sorted(tot.items()):
        row = [tab.get((k, t), [0, 0]) for t in ('IN', 'EDGE', 'WALK')]
        print(k, '|', a, '(%d)' % c, '|', ' | '.join('%d (%d)' % tuple(v) for v in row))
    from collections import Counter
    print('IN by surface:', Counter((h['kind'], h['on'] if not h['on'].startswith('deck at') else 'deck above ground') for h in hits if h['test'] == 'IN'))

main()
