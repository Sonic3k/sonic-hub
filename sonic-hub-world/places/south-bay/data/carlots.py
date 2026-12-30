#!/usr/bin/env python3
"""The cars in a dealer's lot (carlots.json), row by row as the aerial picture shows them: laid into a world's tiles as parked cars (a tile's `p` of type 5: [5, x, z, the way the nose points, colour]).
usage: <venv>/bin/python carlots.py <world>      after the bake, before walkzone.py; any number of times: what it laid before (within 0.3 m of a row's place) is taken away first
   · none where it would stand in a wall, on a roadway or a walk, or in a car that is there already"""
import collections, json, math, os, sys
T, HERE, CLEAR = 500, os.path.dirname(os.path.abspath(__file__)), 2.25

def box(x, z, a, l=4.7, w=1.85):
    from shapely.geometry import Polygon
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return Polygon([(x + c * u - s * v, z + s * u + c * v) for u, v in ((l / 2, w / 2), (l / 2, -w / 2), (-l / 2, -w / 2), (-l / 2, w / 2))])

def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import Polygon
    from shapely.strtree import STRtree
    A = collections.Counter(); done = {}
    for row in json.load(open(os.path.join(HERE, 'carlots.json')))['rows']:
        X, Z = [c[0] for c in row['cars']], [c[1] for c in row['cars']]; tiles = {}
        for i in range(int((min(X) - 30) // T), int((max(X) + 30) // T) + 1):
            for j in range(int((min(Z) - 30) // T), int((max(Z) + 30) // T) + 1):
                f = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
                if os.path.exists(f): tiles[(i, j)] = json.load(open(f))
        was = {k: json.dumps(t, separators=(',', ':')) for k, t in tiles.items()}; mine = {(round(c[0], 1), round(c[1], 1)) for c in row['cars']}
        for (i, j), t in tiles.items():
            own = t.get('pn', 0) + t.get('pc', 0); P = t.get('p', []); head, tail = (P[:len(P) - own], P[len(P) - own:]) if own else (P, [])
            t['p'] = [q for q in head if not (q[0] == 5 and any(math.hypot(i * T + q[1] / 10 - x, j * T + q[2] / 10 - z) < 0.3 for x, z in mine))] + tail
        G = FR.Ground(tiles); walls = [Polygon([(i * T + b[2 + 2 * k] / 10, j * T + b[3 + 2 * k] / 10) for k in range((len(b) - 2) // 2)]).buffer(0) for (i, j), t in tiles.items() for b in t.get('b', []) if len(b) >= 8]; wt = STRtree(walls)
        there = [box(i * T + q[1] / 10, j * T + q[2] / 10, q[3]) for (i, j), t in tiles.items() for q in t.get('p', []) if q[0] == 5]
        for x, z, a, c in row['cars']:
            b = box(x, z, a); i, j = int(x // T), int(z // T)
            if (i, j) not in tiles: A['no tile'] += 1; continue
            if any(G.roads[q].intersects(b) for q in G.rt.query(b) if q not in G.drives): A['would stand on a street'] += 1; continue
            if any(walls[q].intersects(b) for q in wt.query(b)): A['would stand in a wall'] += 1; continue
            if any(b.intersection(o).area > 0.4 for o in there): A['a car is there'] += 1; continue
            t = tiles[(i, j)]; own = t.get('pn', 0) + t.get('pc', 0); k = len(t['p']) - own; t['p'].insert(k, [5, round((x - i * T) * 10), round((z - j * T) * 10), a, c]); there.append(b); A['cars'] += 1
        for (i, j), t in tiles.items():
            s = json.dumps(t, separators=(',', ':'))
            if s != was[(i, j)]: open(os.path.join(world, 'tiles', '%d_%d.json' % (i, j)), 'w').write(s); done[(i, j)] = len(s)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']:
        if (q[0], q[1]) in done: q[2] = done[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(dict(A), len(done), 'tiles written')

def in_the_way(world):
    """a parked car whose middle lies less than CLEAR from the line of one of his drives is taken away (the bake puts none there; a lane that was moved by a hand's breadth since may)"""
    near, n = {}, 0
    for f in os.listdir(os.path.join(world, 'routes')):
        r = json.load(open(os.path.join(world, 'routes', f))); P, y = r['pts'], r.get('y')
        for k in range(len(P) // 2):
            if not (y and y[k] > 1500): x, z = P[2 * k] / 1000, P[2 * k + 1] / 1000; near.setdefault((int(x // 4), int(z // 4)), []).append((x, z))
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        f = os.path.join(world, 'tiles', f); t = json.load(open(f)); bad = []
        for k, q in enumerate(t.get('p', [])):
            if q[0] != 5: continue
            x, z = t['i'] * T + q[1] / 10, t['j'] * T + q[2] / 10; a, b = int(x // 4), int(z // 4)
            if any(math.hypot(x - u, z - v) < CLEAR for c in (-1, 0, 1) for d in (-1, 0, 1) for u, v in near.get((a + c, b + d), ())): bad.append(k)
        if bad: t['p'] = [q for k, q in enumerate(t['p']) if k not in bad]; n += len(bad); open(f, 'w').write(json.dumps(t, separators=(',', ':')))
    print('parked cars in the way of a drive, taken away:', n)

if __name__ == '__main__': lay(sys.argv[1]); in_the_way(sys.argv[1])
