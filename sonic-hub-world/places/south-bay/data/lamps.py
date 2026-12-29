#!/usr/bin/env python3
"""The street lights of a street that has its own (lamps.json), where they were seen and by the step they keep between: laid into a world's tiles in place of the rule's lights there. A tile's `p` of type 2: [2, x, z, the way its arm points, which lamp: 0 one arm · 1 two
arms, one each way · 2 a post with two globes · 3 (w31) two arms, a long one and lower down a short one; + 4 a teal banner on it, + 8 an orange one, (its light: 1 white, 2 orange)], of type 6 a lamp hung
under a bridge: [6, x, z, its lower edge over the street (dm), its light] (engine/world/tilework.js draws them).
usage: <venv>/bin/python lamps.py <world>      after the bake, before walkzone.py; any number of times
   · between the roadways: across the street at each place, what is no roadway (frontage.py Ground: 0.45 m off every kerb, no walk narrowed under 1.2 m). Where an aisle for parked cars runs in the median one light with two arms stands near its middle, clear of the
     aisle; else one at either edge, 0.9 m in from the kerb, its arm over the roadway beside it
   · on the walks: 0.75 m behind the outer kerb. Where a crossing, a drive or a turn lane lies at the place, the nearest within 8 m along; else none"""
import glob, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))
R, SLIDE = 0.2, (0.0, 2.0, -2.0, 4.0, -4.0, 6.0, -6.0, 8.0, -8.0)

def places(q):
    """where along the street: the seen ones, and between and beyond them by the step"""
    s = sorted(q['seen']); out = [(z, True) for z in s]; a, b, st = q['from'], q['to'], q['step']
    for u, v in zip([None] + s, s + [None]):
        if u is None: out += [(v - k * st, False) for k in range(1, 400) if v - k * st >= a]
        elif v is None: out += [(u + k * st, False) for k in range(1, 400) if u + k * st <= b]
        else: n = max(1, round((v - u) / st)); out += [(u + (v - u) * k / n, False) for k in range(1, n)]
    return sorted(out)

def hung_and_lit(world, D, A, done):
    """the lamps hung under a bridge (`hung`: in their box the rule's lights go: no pole stands through the girder), and what light the others of a street have (`lit`: box, light)"""
    n = 0
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        s = open(f).read(); t = json.loads(s); i, j = t['i'], t['j']; ox, oz = i * T, j * T; box = lambda b: b[0] < ox + T and b[1] > ox and b[2] < oz + T and b[3] > oz
        H = [r for r in D.get('hung', []) if box(r['box'])]; L = [r for r in D.get('lit', []) if box(r['box'])]
        if not H and not L: continue
        P = t.get('p', []); own = t.get('pn', 0) + t.get('pc', 0); head, tail = (P[:len(P) - own], P[len(P) - own:]) if own else (P, []); at = lambda q, b: b[0] <= ox + q[1] / 10 <= b[1] and b[2] <= oz + q[2] / 10 <= b[3]
        keep = [q[:5] if q[0] == 2 else q for q in head if q[0] != 6 and not (q[0] == 2 and any(at(q, r['box']) for r in H))]; A['lights of the rule under a bridge taken away'] += sum(1 for q in head if q[0] == 2) - sum(1 for q in keep if q[0] == 2)
        for q in keep:
            if q[0] != 2: continue
            for r in L:
                if at(q, r['box']): q += [r['light']]; A['lights with a light of their own'] += 1; break
        new = [[6, round((x - ox) * 10), round((z - oz) * 10), round(r['y'] * 10), light] for r in H for x, z, light in r['at'] if ox <= x < ox + T and oz <= z < oz + T]; A['hung under a bridge'] += len(new); t['p'] = keep + new + tail
        first = ('v', 'i', 'j', 'g'); w = json.dumps({**{k: t[k] for k in first if k in t}, **{k: t[k] for k in sorted(t) if k not in first}}, separators=(',', ':'))
        if w != s: open(f, 'w').write(w); n += 1; done[(i, j)] = len(w)
    return n

def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import LineString, Point
    from shapely.strtree import STRtree
    import collections
    A = collections.Counter(); n = 0; done = {}
    ROWS = json.load(open(os.path.join(HERE, 'lamps.json'))); n += hung_and_lit(world, ROWS, A, done)
    for row in ROWS['rows']:
        x0, x1, z0, z1 = row['box']; tiles = {}
        for i in range(int(x0 // T) - 1, int(x1 // T) + 2):
            for j in range(int(z0 // T) - 1, int(z1 // T) + 2):
                f = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
                if os.path.exists(f): tiles[(i, j)] = json.load(open(f))
        was = {k: json.dumps(t, separators=(',', ':')) for k, t in tiles.items()}; G = FR.Ground(tiles); new = []
        if not G.roads: continue                                                 # (a small build that does not reach this street)
        def road(x, z, ways=True):
            p = Point(x, z); return any(G.roads[q].contains(p) for q in G.rt.query(p) if ways or q not in G.drives)
        def ok(x, z): return G.why(x, z, R) is None
        def put(x, z, a, kd): new.append((x, z, a, kd)); A[('one arm', 'two arms', 'two globes', 'a long arm and a short one')[kd % 4]] += 1
        m = row.get('median')
        for z, seen in places(m) if m else ():
            for d in SLIDE:
                c = z + d; X = [m['between'][0] + k * .25 for k in range(int((m['between'][1] - m['between'][0]) * 4) + 1)]; S = [x for x in X if not road(x, c, False)]
                if not S: continue
                runs = [[S[0]]]                                                  # (what lies between the two roadways: the widest piece with no street in it)
                for x in S[1:]: (runs[-1].append(x) if x - runs[-1][-1] < .3 else runs.append([x]))
                W = max(runs, key=len); lo, hi = W[0], W[-1]
                if hi - lo < 1.5: continue
                if any(road(x, c) for x in W):                                   # (an aisle in it)
                    q = min((x for x in W if ok(x, c)), key=lambda x: abs(x - m['middle']), default=None)
                    if q is None or abs(q - m['middle']) > 6.0: continue
                    put(q, c, 0, 1 + m['banner']); break
                if hi - lo < 5.0:
                    q = (lo + hi) / 2
                    if not ok(q, c): continue
                    put(q, c, 0, 1 + m['banner']); break
                if ok(lo + .9, c) and ok(hi - .9, c): put(lo + .9, c, 180, m['banner']); put(hi - .9, c, 0, m['banner']); break
            else: A['no room in the median'] += 1
        w = row.get('walks')
        for z, seen in places(w) if w else ():
            for sg in (-1, 1):
                for d in SLIDE:
                    c = z + d; x = m['between'][0 if sg < 0 else 1]; k = 0                 # (from the roadway's inner side outwards over it to the outer kerb)
                    while k < 160 and not road(x, c, False): x += sg * .25; k += 1
                    while k < 160 and road(x, c, False): x += sg * .1; k += 1
                    if k >= 160 or not x0 < x < x1: continue
                    x += sg * .75
                    if ok(x, c): put(x, c, 0 if sg < 0 else 180, 2 + w['banner']); break
                else: A['no room on the walk'] += 1
        for x, z, a, kd in row.get('own', ()):
            if ok(x, z): put(x, z, a, kd)
            else: A['own: no room at its place'] += 1
        street = LineString(row['along']).buffer(row['within']) if row.get('along') else None   # (a street that does not run straight: the rule's lights are its own only near its line)
        def rule(x, z): return x0 <= x <= x1 and z0 <= z <= z1 and (street is None or street.contains(Point(x, z)))
        for (i, j), t in tiles.items():
            P = t.get('p', []); own = t.get('pn', 0) + t.get('pc', 0); head, tail = (P[:len(P) - own], P[len(P) - own:]) if own else (P, []); ox, oz = i * T, j * T   # (canopy.py's and roadside.py's trees stay at the end)
            keep = [q for q in head if not (q[0] == 2 and rule(ox + q[1] / 10, oz + q[2] / 10))]; A['lights of the rule (or laid before) taken away'] += len(head) - len(keep)
            add = [[2, round((x - ox) * 10), round((z - oz) * 10), a, kd] for x, z, a, kd in new if ox <= x < ox + T and oz <= z < oz + T]
            if len(keep) != len(head) or add: t['p'] = keep + add + tail
            first = ('v', 'i', 'j', 'g'); s = json.dumps({**{k: t[k] for k in first if k in t}, **{k: t[k] for k in sorted(t) if k not in first}}, separators=(',', ':'))
            if s != was[(i, j)]: open(os.path.join(world, 'tiles', '%d_%d.json' % (i, j)), 'w').write(s); n += 1; done[(i, j)] = len(s)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']:
        if (q[0], q[1]) in done: q[2] = done[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print({k: A[k] for k in sorted(A)}, n, 'tiles written')

if __name__ == '__main__': lay(sys.argv[1])
