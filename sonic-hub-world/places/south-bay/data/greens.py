"""What lies in a green lies on it: a car park, a pond, a path's paving or a patch of bare earth that the map draws inside a park (`a` kinds 0, 2, 3, 4 in a larger kind 1) is laid over the park's grass (+ 32, tilework.js), not under it.
Before, the parks' own car parks were grass with cars on it (Columbia Park's by W 190th St, Alondra Park's), and their ponds could not be seen. What cover.py read as asphalt inside a park stays under its grass: half of it is artificial turf or a tree's shade. world.py calls `over` before the lots' ground is laid; for a world already baked: python3 greens.py <world>"""
import json, glob, os, sys
OVER = 32
def over(tiles, counts):
    from shapely.geometry import Polygon
    P = lambda q: Polygon([(q[k], q[k + 1]) for k in range(1, len(q) - 1, 2)]).buffer(0); done = []
    for key, t in sorted(tiles.items()):
        a_ = t.get('a', ()); read = len(a_) - t.get('ac', 0); A = [(q, P(q), k >= read) for k, q in enumerate(a_) if len(q) >= 7]; G = [(q, p) for q, p, _ in A if q[0] == 1]
        if not G: continue
        for q, p, seen in A:
            if q[0] not in (0, 2, 3, 4) or (seen and q[0] == 0) or p.area < 900 or not any(g.area > p.area and g.intersection(p).area > 0.6 * p.area for _, g in G): continue          # (dm²: nine metres square)
            isles = [g for _, g in G if g.area <= p.area and g.intersection(p).area > 400]
            if isles:                                                              # (a lot's own planted islands stay green: the paving is cut round them, in as many pieces as have no hole)
                for g in isles: p = p.difference(g.buffer(1))
                parts = []; todo = list(getattr(p, 'geoms', [p]))
                while todo:
                    s = todo.pop()
                    if s.geom_type != 'Polygon': todo += list(getattr(s, 'geoms', [])); continue
                    if s.area < 200: continue
                    if not s.interiors: parts.append(s); continue
                    from shapely.geometry import box; c = s.interiors[0].centroid; x0, z0, x1, z1 = s.bounds; todo += [s.intersection(box(x0 - 1, z0 - 1, c.x, z1 + 1)), s.intersection(box(c.x, z0 - 1, x1 + 1, z1 + 1))]
                if not parts: continue
                rows = [[q[0] + OVER] + [int(round(v)) for xz in s.exterior.coords[:-1] for v in xz] for s in sorted(parts, key=lambda s: -s.area)]; q[:] = rows[0]; t['a'][0:0] = rows[1:]                                    # (before the others: the last ones are cover.py's to take back)
            else: q[0] += OVER
            counts['greens: ' + {0: 'car parks', 2: 'paving', 3: 'bare earth', 4: 'water'}[q[0] & 15] + ' laid over the park round it'] += 1; done.append((key, q[0] & 15))
    return done
if __name__ == '__main__':
    import collections
    C = collections.Counter(); size = {}; W = sys.argv[1]
    for f in sorted(glob.glob(os.path.join(W, 'tiles', '*.json'))):                # (one square at a time: all of them at once are a gigabyte)
        old = open(f, encoding='utf-8').read(); t = json.loads(old); key = (t['i'], t['j'])
        if not over({key: t}, C): continue
        ascii_ = not any(ord(c) > 127 for c in old); assert json.dumps(json.loads(old), separators=(',', ':'), ensure_ascii=ascii_) == old, f + ': written in another way'
        s = json.dumps(t, separators=(',', ':'), ensure_ascii=ascii_); open(f, 'w', encoding='utf-8').write(s); size[key] = len(s)
    p = os.path.join(W, 'index.json')
    if size and os.path.exists(p):
        ix = json.load(open(p, encoding='utf-8'))
        for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
        json.dump(ix, open(p, 'w', encoding='utf-8'), separators=(',', ':'))
    print(dict(C))
