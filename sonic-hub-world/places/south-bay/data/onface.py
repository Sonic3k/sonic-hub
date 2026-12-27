#!/usr/bin/env python3
"""What stands ON a building's face (a tile's `sk` of kind 25, 28, 31–34: a panel, a long balcony, a sign, a pent roof, an awning, a raised front) set on that face, and one before the other where two cross
usage: python3 onface.py <world>      after the bake, before the page is built; any number of times
   A tile keeps a thing's place to 10 cm and the way it faces to a degree. On a slanting face, or one whose outline the bake moved a little, that left a window or a sign up to 0.7 m INSIDE its wall,
   and two of one face in one plane (they flickered) or the front one behind. So each thing is put against the building's outline as the tile holds it: `sk`[3] the face's own direction (0.01°), `sk`[8] how far
   it is moved along that, mm (tilework.js); then, in the rows' order, 14 mm before every panel it covers, and a sign's words before every panel they cross."""
import collections, glob, json, math, os, sys
T = 500
ON = {25: 0.045, 28: 0.01, 31: 0.09, 32: 0.01, 33: 0.05, 34: 0.3}          # how far before the face each is drawn (tilework.js)
IN, OUT_PANEL, OUT = 1.2, 0.6, 0.15                                          # m: pulled out of the wall by at most · back to it by at most: a panel · anything else (words on an awning's cloth stay on the cloth)
CELL, STEP = 20, 0.014

def edges(tiles):
    G = collections.defaultdict(list)
    for (i, j), t in tiles.items():
        for b in t.get('b', []):
            P = [(i * T + b[k] / 10, j * T + b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]
            if len(P) < 3: continue
            s = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if s > 0 else P[::-1]
            for p, q in zip(P, P[1:] + P[:1]):
                l = math.hypot(q[0] - p[0], q[1] - p[1])
                if l < 0.3: continue
                u = ((q[0] - p[0]) / l, (q[1] - p[1]) / l); e = (p, u, l, (u[1], -u[0]), b[0] / 10)   # (its outward side: x east, z south, the ring turned so that its inside lies on the left of u in that frame)
                for g in {(int((p[0] + u[0] * l * k / n) // CELL), int((p[1] + u[1] * l * k / n) // CELL)) for n in (max(1, int(l // 5)),) for k in range(n + 1)}: G[g].append(e)
    return G

def face_of(G, x, z, facing, w, y0):
    """the face the thing hangs on: turned its way (6°), under a fifth of its width at least; the foremost of them → (its direction, how far the thing lies before it)"""
    a = math.radians(facing); f = (math.cos(a), math.sin(a)); best = None; r = int((w / 2 + 2) // CELL) + 1; g0 = (int(x // CELL), int(z // CELL)); seen = set()
    for gx in range(-r, r + 1):
        for gz in range(-r, r + 1):
            for e in G.get((g0[0] + gx, g0[1] + gz), ()):
                if id(e) in seen: continue
                seen.add(id(e)); p, u, l, n, h = e
                if n[0] * f[0] + n[1] * f[1] < 0.9945 or y0 > h + 0.5: continue                # (a lower building's face is not what a sign high on the next one hangs on)
                s = (x - p[0]) * u[0] + (z - p[1]) * u[1]; d = (x - p[0]) * n[0] + (z - p[1]) * n[1]; o = min(l, s + w / 2) - max(0.0, s - w / 2)
                if o < min(0.2 * w, 1.5) or o <= 0.02 or not -IN <= d <= OUT_PANEL: continue
                if best is None or d < best[1]: best = (math.degrees(math.atan2(n[1], n[0])), d)
    return best

def lay(world):
    A = collections.Counter(); tiles, raw = {}, {}
    for f in glob.glob(os.path.join(world, 'tiles', '*_*.json')):
        k = tuple(int(v) for v in os.path.basename(f)[:-5].split('_')); raw[k] = open(f).read(); tiles[k] = json.loads(raw[k])
    G = edges(tiles); far, done = [], {}
    for (i, j), t in tiles.items():
        L = []
        for q in t.get('sk', ()):
            if q[0] not in ON: continue
            x, z, w, h, v = i * T + q[1] / 10, j * T + q[2] / 10, q[5] / 100, q[4] / 100, str(q[6]).split(';'); n0 = int(v[0]) / 100 if v[0].lstrip('-').isdigit() else 0.0
            y0, y1 = (n0, h) if q[0] in (25, 34) else (h - n0 / 2, h + n0 / 2) if q[0] == 31 else (h - n0, h) if q[0] == 33 else (h, max(h, n0))
            fa, off = q[3], 0.0; hit = face_of(G, x, z, q[3], w, y0); A['things on a face'] += 1
            if hit is None: A['no face of the map there (left where they are)'] += 1
            else:
                fa, d = round(hit[0], 2), hit[1]
                if d < 0 or d <= (OUT_PANEL if q[0] == 25 else OUT): off = -d
                if d + ON[q[0]] < 0.004: A['that lay in their wall'] += 1; far.append((round(-d, 2), round(x), round(z)))
                elif abs(d) > 0.004: A['brought to their wall'] += 1 if off else 0
            L.append([q, fa, off, x, z, w / 2, y0, y1])
        def before(p, r):
            """how far r's plane lies before p's (measured along p's facing, at p's own place: two faces a hair apart in direction are metres apart at the map's origin); None where the two do not cross"""
            if abs((p[1] - r[1] + 540) % 360 - 180) > 2 or min(p[7], r[7]) - max(p[6], r[6]) <= 0.03: return None
            a = math.radians(p[1]); fx, fz, dx, dz = math.cos(a), math.sin(a), r[3] - p[3], r[4] - p[4]; d, s_ = dx * fx + dz * fz, dz * fx - dx * fz
            if abs(d) > 1.5 or min(p[5], s_ + r[5]) - max(-p[5], s_ - r[5]) <= 0.03: return None
            d += r[2] - p[2]; return d if abs(d) < 0.25 else None
        P = [p for p in L if p[0][0] == 25]
        for n, p in enumerate(P):
            m = max((d for d in (before(p, r) for r in P[:n]) if d is not None), default=None)
            if m is not None and m + STEP > 0: p[2] += m + STEP; A['panels set before one they cover'] += 1
        for p in L:
            if p[0][0] != 31: continue
            m = max((d + ON[r[0][0]] + 0.02 for r, d in ((r, before(p, r)) for r in L if r[0][0] in (25, 34)) if d is not None), default=None); mine = 0.16 if str(p[0][6]).split(';')[1:2] not in (['-'], ['']) else ON[31]
            if m is not None and m > mine: p[2] += m - mine; A['signs set before what they stand on'] += 1
        for q, fa, off, *_ in L:
            q[3] = int(fa) if fa == int(fa) else fa; mm = int(round(off * 1000)); del q[8:]
            if mm: q.append(mm)
        s = json.dumps(t, separators=(',', ':'))
        if s != raw[(i, j)]: open(os.path.join(world, 'tiles', '%d_%d.json' % (i, j)), 'w').write(s); done[(i, j)] = len(s); A['tiles written'] += 1
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']:
        if (q[0], q[1]) in done: q[2] = done[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('onface:', dict(A)); print(' the deepest in their wall:', sorted(far, reverse=True)[:12]); return A

if __name__ == '__main__': lay(sys.argv[1])
