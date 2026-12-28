#!/usr/bin/env python3
"""The freight railways: their tracks, the banks they run on, their bridges over streets, and their level crossings.
rails.json — the map's `railway=rail` ways joined end to end into lines [x, z] in metres, and beside each `h`: how high the track lies over the
ground 42–70 m to either side of it, [metres along, metres up], off the public elevation model (USGS 3DEP, bare earth, 4 m; 1 m at Hawthorne
Blvd) — where that is a metre and more (a bank; the world's ground is flat) and else nothing; `over`: where the map has it on a bridge;
`x`: the streets it meets, [x, z, the street's way °, one-way, the street on a bridge, its name].
usage: <venv>/bin/python rails.py read <osm files…> (needs the model's rasters, dem/lib.py)
       <venv>/bin/python rails.py <world>      after the bake and what grows on its tiles, before walkzone.py; any number of times
A tile's `rl` (engine/world/tilework.js draws it): x, z in decimetres, y in centimetres —
   [0, flags, x, z, y, …]              a track's middle, y the top of its ties (1 ties and rails one by one, 2 on a bridge, 4 in a street's paving)
   [1, colour, x, z, y, a, b, …]       a bank: its top 3.2 m to either side, a and b how far out its foot is on the left and the right (dm)
   [2, 0, x0, z0, x1, z1, y]           a bridge's span between two bearings, y the rails' top
   [3, 0, x, z, facing °, y, half, l, r]  an abutment's face: half its width (dm), l and r how far its wings reach to either side (dm)
   [4, kind, x, z, facing °, arm dm]   a level crossing's signal: crossbuck, red lamps, a gate up (kind 1: and a mast arm over the lanes)
   [5, 0, x0, z0, x1, z1, w cm]        a stop line before it
   [6, 0, x, z, y, r cm]               a pier
What is measured: where the tracks lie, how high their banks are. What is seen: the crossing of Inglewood Ave (street 2025-08 at (3103, 3743)), the
bridge over Hawthorne Blvd (street 2026-10 at (3861, 7065)). GUESSED: the same signals at the other crossings, a street's clear height under a
bridge (4.75 m), the banks' slope (1 : 1.6), and that a street the map has at grade is crossed at grade."""
import collections, glob, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__)); F = os.path.join(HERE, 'rails.json')
KX, KZ = 92372.14, 110574.0
STEP, TOP, SLOPE, CLEAR, GIRDER = 10.0, 3.2, 1.6, 4.75, 1.35
lens = lambda p: (lambda c: c)([0.0] + list(__import__('itertools').accumulate(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]))))

def at(p, c, d):
    """the point d metres along a line, and which way it runs there"""
    import bisect
    d = max(0.0, min(c[-1], d)); k = min(len(p) - 2, max(0, bisect.bisect_right(c, d) - 1)); L = c[k + 1] - c[k] or 1e-9; t = (d - c[k]) / L; a, b = p[k], p[k + 1]
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (b[0] - a[0]) / L, (b[1] - a[1]) / L

def read(files):
    import xml.etree.ElementTree as ET; sys.path.insert(0, '/home/claude/yr/dem'); import lib, numpy as np
    N, W = {}, {}
    for f in files:
        for ev, e in ET.iterparse(f):
            if e.tag == 'node': N[e.get('id')] = (round((float(e.get('lon')) + 118.395) * KX, 1), round((33.92290 - float(e.get('lat'))) * KZ, 1)); e.clear()
            elif e.tag == 'way':
                t = {q.get('k'): q.get('v') for q in e.findall('tag')}
                if t.get('railway') == 'rail': W[e.get('id')] = (t, [q.get('ref') for q in e.findall('nd')])
                e.clear()
    W = {w: (t, [n for n in nd if n in N]) for w, (t, nd) in W.items()}; W = {w: v for w, v in W.items() if len(v[1]) > 1}
    ends = collections.defaultdict(set)                                             # (two ways of one kind that meet end to end, and no third: one line)
    for w, (t, nd) in W.items():
        for n in (nd[0], nd[-1]): ends[n].add(w)
    left, out = set(W), []
    key = lambda w: (W[w][0].get('service', 'main'), W[w][0].get('name', ''))
    while left:
        w = min(left); left.discard(w); nd = list(W[w][1]); br = [bool(W[w][0].get('bridge'))] * (len(nd) - 1)
        for head in (False, True):
            while True:
                n = nd[0] if head else nd[-1]; nx = [q for q in ends[n] if q in left and key(q) == key(w)]
                if len(nx) != 1: break
                q = nx[0]; left.discard(q); m = W[q][1]; m = m if (m[-1] == n if head else m[0] == n) else m[::-1]; b = [bool(W[q][0].get('bridge'))] * (len(m) - 1)
                if head: nd, br = m[:-1] + nd, b + br
                else: nd, br = nd + m[1:], br + b
        p = [N[n] for n in nd]; c = lens(p)
        if c[-1] < 40: continue
        rel = []; ds = [k * STEP for k in range(int(c[-1] // STEP) + 1)] + [c[-1]]
        over = []
        for k, v in enumerate(br):
            if v: (over[-1].__setitem__(1, round(c[k + 1], 1)) if over and abs(over[-1][1] - c[k]) < 0.2 else over.append([round(c[k], 1), round(c[k + 1], 1)]))
        for d in ds:
            x, z, ux, uz = at(p, c, d)
            if any(a - 14 < d < b + 14 for a, b in over): rel.append(None); continue        # (on a bridge the bare earth is the street)
            ring = [float(lib.g(x - uz * o + ux * s, z + ux * o + uz * s)) for o in (-70, -55, -42, 42, 55, 70) for s in (-20, 0, 20)]; rel.append(float(lib.g(x, z)) - float(np.median(ring)))
        kn = [k for k, v in enumerate(rel) if v is not None]; rel = [float(np.interp(k, kn, [rel[q] for q in kn])) if kn else 0.0 for k in range(len(rel))]
        sm = [sum(rel[max(0, k - 2):k + 3]) / len(rel[max(0, k - 2):k + 3]) for k in range(len(rel))]
        h = [min(10.0, max(0.0, (v - 1.0) * 2.2 / 1.2) if v < 2.2 else v) for v in sm]
        out.append(dict(id=w, name=key(w)[1], service=key(w)[0], p=[list(q) for q in p], over=over, h=[[round(d), round(v, 1)] for k, (d, v) in enumerate(zip(ds, h)) if v > 0.05 or any(h[q] > 0.05 for q in (k - 1, k + 1) if 0 <= q < len(h))]))
    HW = {}                                                                         # (where the map has a street over a track: the point, the street's way there, its one-way)
    for f in files:
        for ev, e in ET.iterparse(f):
            if e.tag == 'way':
                t = {q.get('k'): q.get('v') for q in e.findall('tag')}; hw = t.get('highway', '')
                if hw in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'motorway_link', 'primary_link', 'secondary_link', 'tertiary_link'): HW[e.get('id')] = (t, [q.get('ref') for q in e.findall('nd')])
                e.clear()
            elif e.tag == 'node': e.clear()
    G = collections.defaultdict(list)
    for w, (t, nd) in HW.items():
        q = [N[n] for n in nd if n in N]
        for a, b in zip(q, q[1:]):
            for i in range(int(min(a[0], b[0]) // 100), int(max(a[0], b[0]) // 100) + 1):
                for j in range(int(min(a[1], b[1]) // 100), int(max(a[1], b[1]) // 100) + 1): G[(i, j)].append((w, a, b))
    for q in out:
        X = {}
        for a, b in zip(q['p'], q['p'][1:]):
            for i in range(int(min(a[0], b[0]) // 100), int(max(a[0], b[0]) // 100) + 1):
                for j in range(int(min(a[1], b[1]) // 100), int(max(a[1], b[1]) // 100) + 1):
                    for w, c, d in G.get((i, j), ()):
                        D = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
                        if abs(D) < 1e-9: continue
                        t_ = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / D; u_ = ((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / D
                        if not (0 <= t_ <= 1 and 0 <= u_ <= 1): continue
                        tg = HW[w][0]; x, z = a[0] + (b[0] - a[0]) * t_, a[1] + (b[1] - a[1]) * t_
                        X[(round(x), round(z))] = [round(x, 1), round(z, 1), round(math.degrees(math.atan2(d[1] - c[1], d[0] - c[0])), 1), {'yes': 1, '-1': -1}.get(tg.get('oneway'), 0), 1 if tg.get('bridge') else 0, tg.get('name') or tg['highway']]
        q['x'] = [X[k] for k in sorted(X)]
    out.sort(key=lambda q: (q['service'] != 'main', q['name'], q['id']))
    note = __doc__.split('usage:')[0].strip()
    open(F, 'w').write('{"note": ' + json.dumps(note, ensure_ascii=False) + ',\n"lines": [\n' + ',\n'.join(json.dumps(q, separators=(',', ':')) for q in out) + '\n]}\n')
    print(len(W), 'ways', len(out), 'lines', round(sum(lens(q['p'])[-1] for q in out) / 1000, 1), 'km, on a bank', round(sum(1 for q in out for v in q['h'] if v[1] > 0.5) * STEP / 1000, 1), 'km')


def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import Point, Polygon, LineString
    from shapely.strtree import STRtree
    A = collections.Counter(); RT = set()                                            # (100 m squares a drive goes through, and those beside them)
    for f in glob.glob(os.path.join(world, 'routes', '*.json')):
        P = json.load(open(f))['pts']
        for k in range(0, len(P) - 1, 60): i, j = int(P[k] // 100000), int(P[k + 1] // 100000); RT.update((i + a, j + b) for a in (-1, 0, 1) for b in (-1, 0, 1))
    files = {tuple(int(v) for v in os.path.basename(f)[:-5].split('_')): f for f in glob.glob(os.path.join(world, 'tiles', '*_*.json'))}
    TL, WAS, OUT = {}, {}, collections.defaultdict(list); clear = []                # (clear: pieces of track no tree, light or parked car may stand on)
    def tile(k):
        if k not in TL: s_ = open(files[k]).read(); TL[k] = json.loads(s_); WAS[k] = s_; TL[k].pop('rl', None)
        return TL[k]
    def add(x, z, row):
        k = (int(x // T), int(z // T))
        if k in files: OUT[k].append(row)
    dm = lambda v, o: int(round((v - o) * 10))
    for ln in json.load(open(F))['lines']:
        p, c = [tuple(q) for q in ln['p']], None; c = lens(p); L = c[-1]; near = set()
        for d in range(0, int(L) + 60, 60):
            x, z, _, _ = at(p, c, d)
            for a in (-70, 0, 70):
                for b in (-70, 0, 70): near.add((int((x + a) // T), int((z + b) // T)))
        tiles = {k: tile(k) for k in near if k in files}
        if not tiles: continue
        G = FR.Ground(tiles); WK = [w[0] for w in G.walks]
        BL = [Polygon([(k[0] * T + q[i] / 10, k[1] * T + q[i + 1] / 10) for i in range(2, len(q) - 1, 2)]).buffer(0) for k, t in tiles.items() for q in t.get('b', ()) if len(q) >= 8]; bt = STRtree(BL) if BL else None
        LM = [((k[0] * T + (q[2] + q[4]) / 200, k[1] * T + (q[3] + q[5]) / 200)) for k, t in tiles.items() for q in t.get('m', ()) if q[0] == 1 and 25 <= q[1] <= 65 and len(q) == 6 and math.hypot(q[4] - q[2], q[5] - q[3]) > 180]   # (the stop lines streets.py paints at the map's level crossings)
        street = lambda q: any(i not in G.drives and G.roads[i].contains(q) for i in G.rt.query(q)) if G.rt else False
        paved = lambda q: any(G.roads[i].contains(q) for i in G.rt.query(q)) if G.rt else False
        walk = lambda q: any(WK[i].contains(q) for i in G.wt.query(q)) if G.wt else False
        deck = lambda q: any(G.decks[i].contains(q) for i in G.dt.query(q)) if G.dt else False
        house = lambda q: any(BL[i].contains(q) for i in bt.query(q)) if bt else False
        def runs(test, step=1.0, a=0.0, b=None, gap=0.0):
            o = []; d = a; b = L if b is None else b
            while d <= b:
                x, z, _, _ = at(p, c, d)
                if test(Point(x, z)): (o[-1].__setitem__(1, d) if o and d - o[-1][1] <= step + gap + 0.01 else o.append([d, d]))
                d += step
            return o
        inside = lambda d, R, m=0.0: any(a - m <= d <= b + m for a, b in R)
        # the openings under the map's bridges: from kerb to kerb, the walks with them, on the track's middle and 3.5 m to either side
        spans = []
        for a, b in ln['over']:
            U = []
            for o in (-3.5, 0.0, 3.5):
                d = max(0.0, a - 16)
                while d <= min(L, b + 16):
                    x, z, ux, uz = at(p, c, d); q = Point(x - uz * o, z + ux * o)
                    if street(q) or walk(q): U.append(d)
                    d += 0.5
            if not U: A['bridges of the map with no street under them here: left as they are'] += 1; continue
            U.sort(); R = [[U[0], U[0]]]
            for d in U: (R[-1].__setitem__(1, d) if d - R[-1][1] < 14 else R.append([d, d]))
            spans += [[u - 0.9, v + 0.9] for u, v in R if v - u > 3]
        spans.sort()
        grade = [r for r in runs(street) if r[1] - r[0] >= 1 and not any(a - 2 < r[1] and r[0] < b + 2 for a, b in spans)]
        while True:                                                                 # (a car park's lane by the bridge goes under it too: the bridge is as much longer)
            lots = [r for r in runs(paved) if not any(a - 2 < r[1] and r[0] < b + 2 for a, b in spans + grade)]; j = next(((k, r) for k, (a, b) in enumerate(spans) for r in lots if a - 45 < r[1] and r[0] < b + 45), None)
            if not j: break
            k, r = j; spans[k] = [min(spans[k][0], r[0] - 0.9), max(spans[k][1], r[1] + 0.9)]; A['car park lanes under a bridge'] += 1
        def whole(r, test):                                                          # (a track that goes over a street aslant: it is let into the paving as far as either of its rails is on it, not its middle alone)
            on = lambda d: any(test(Point(x - uz * o, z + ux * o)) for x, z, ux, uz in (at(p, c, d),) for o in (-1.5, 1.5)); a, b = r
            while a - 0.5 >= max(0.0, r[0] - 8) and on(a - 0.5): a -= 0.5
            while b + 0.5 <= min(L, r[1] + 8) and on(b + 0.5): b += 0.5
            return [a, b]
        letin = [whole(r, street) for r in grade] + [whole(r, paved) for r in lots]
        under = runs(deck, 2.0)
        ds, hs = [v[0] for v in ln['h']] or [0], [v[1] for v in ln['h']] or [0.0]
        def h_(d):
            import bisect
            k = bisect.bisect_right(ds, d) - 1; v = 0.0
            if 0 <= k < len(ds) - 1 and ds[k + 1] - ds[k] < 2.5 * STEP: v = hs[k] + (hs[k + 1] - hs[k]) * (d - ds[k]) / (ds[k + 1] - ds[k])
            elif 0 <= k and abs(d - ds[k]) < STEP: v = hs[k]
            for a, b in spans: v = max(v, CLEAR + GIRDER - 0.03 * max(0.0, a - 4 - d, d - b - 4))
            for a, b in grade: v = min(v, 0.035 * max(0.0, a - 7 - d, d - b - 7))
            for a, b in lots: v = min(v, 0.05 * max(0.0, a - 2 - d, d - b - 2))
            for a, b in under: v = min(v, 0.035 * max(0.0, a - 12 - d, d - b - 12)) if not inside(d, spans, 30) else v
            return max(0.0, v)
        cut = sorted({round(k * STEP, 1) for k in range(int(L // STEP) + 1)} | {round(L, 1)} | {round(q, 1) for r in spans for q in r} | {round(q, 1) for r in letin for q in (r[0] - 9, r[0] - 0.7, r[1] + 0.7, r[1] + 9)}); cut = [d for d in cut if 0 <= d <= L]; cut = [d for k, d in enumerate(cut) if k == 0 or d - cut[k - 1] > 0.25]
        H = {d: sum(h_(d + e) for e in (-8, -4, 0, 4, 8)) / 5 if not inside(d, spans, 6) else h_(d) for d in cut}
        for _ in range(3):                                                          # (no step in a bank: 6 % at the most, but where a street at grade and a bridge leave no room for it)
            for seq in (cut, cut[::-1]):
                for d, e in zip(seq, seq[1:]):
                    if not inside(e, spans, 6): H[e] = min(H[e], H[d] + 0.06 * abs(e - d))
        A['steps'] += sum(1 for d, e in zip(cut, cut[1:]) if abs(H[d] - H[e]) > 0.12 * (e - d) + 0.25)
        flush = lambda d: min(1.0, max(0.0, min([9.0] + [max(a - 0.7 - d, d - b - 0.7) for a, b in letin]) / 8.3))
        # the tracks, the banks: piece by piece, a tile's own
        cur = None
        def free(d, sg, want):
            x, z, ux, uz = at(p, c, d); o = TOP
            while o < want:
                q = Point(x - uz * sg * (o + 0.7), z + ux * sg * (o + 0.7))
                if paved(q) or walk(q) or house(q) or deck(q): break
                o += 0.4
            return min(want, max(TOP + 0.35, o))
        bank = None
        for d, e in zip(cut, cut[1:]):
            m = (d + e) / 2; x, z, ux, uz = at(p, c, m); k = (int(x // T), int(z // T)); on = inside(m, spans); st = not on and inside(m, letin, 0.7)
            fl = (1 if (int(x // 100), int(z // 100)) in RT else 0) + (2 if on else 0) + (4 if st else 0); ox, oz = k[0] * T, k[1] * T
            pt = lambda v: (lambda q: [dm(q[0], ox), dm(q[1], oz), int(round(H[v] * 100 + (2 if st else 2 + 20 * flush(v))))])(at(p, c, v))
            if not (cur and cur[0] == k and cur[1][1] == fl and cur[2] == d): cur = [k, [0, fl] + pt(d), d]; (OUT[k].append(cur[1]) if k in files else None)
            cur[1] += pt(e); cur[2] = e; A['m of track'] += e - d
            clear.append((at(p, c, d)[:2], at(p, c, e)[:2]))
            if on or max(H[d], H[e]) < 0.25: bank = None; continue
            bp = lambda v: (lambda q: [dm(q[0], ox), dm(q[1], oz), int(round(H[v] * 100)), int(round(free(v, -1, TOP + SLOPE * H[v]) * 10)), int(round(free(v, 1, TOP + SLOPE * H[v]) * 10))])(at(p, c, v))
            if not (bank and bank[0] == k and bank[2] == d): bank = [k, [1, 0] + bp(d), d]; (OUT[k].append(bank[1]) if k in files else None)
            bank[1] += bp(e); bank[2] = e; A['m on a bank'] += e - d
        # the bridges
        for a, b in spans:
            mids = []
            for r in runs(lambda q: not paved(q), 0.5, a + 5, b - 5):
                if r[1] - r[0] >= 1.4: mids.append((r[0] + r[1]) / 2)
            pier = [min(mids, key=lambda v: abs(v - (a + b) / 2))] if b - a > 21 and mids else []
            if b - a > 21 and not pier: A['spans of over 21 m with no pier: no room between the lanes'] += 1
            K = [a] + pier + [b]
            for u, v in zip(K, K[1:]):
                q, w = at(p, c, u), at(p, c, v); mx, mz = (q[0] + w[0]) / 2, (q[1] + w[1]) / 2; k = (int(mx // T), int(mz // T)); add(mx, mz, [2, 0, dm(q[0], k[0] * T), dm(q[1], k[1] * T), dm(w[0], k[0] * T), dm(w[1], k[1] * T), int(round(max(H.get(round(a, 1), 0), CLEAR + GIRDER) * 100))]); A['bridge spans'] += 1
            for v in pier: q = at(p, c, v); k = (int(q[0] // T), int(q[1] // T)); add(q[0], q[1], [6, int(round(math.degrees(math.atan2(q[3], q[2])))), dm(q[0], k[0] * T), dm(q[1], k[1] * T), int((CLEAR) * 100), 45]); A['piers'] += 1
            for v, sg in ((a, 1), (b, -1)):
                q = at(p, c, v); hv = max(CLEAR + GIRDER, h_(v)); k = (int(q[0] // T), int(q[1] // T)); fx, fz = q[2] * sg, q[3] * sg
                def wing(s_):                                                       # (how far its wing runs before it would stand on a street or a walk)
                    o = TOP + 0.3
                    while o < TOP + SLOPE * hv:
                        g = Point(q[0] - fz * s_ * (o + 0.5) + fx * 0.3, q[1] + fx * s_ * (o + 0.5) + fz * 0.3)
                        if paved(g) or walk(g) or house(g): break
                        o += 0.3
                    return o
                add(q[0], q[1], [3, 0, dm(q[0], k[0] * T), dm(q[1], k[1] * T), int(round(math.degrees(math.atan2(fz, fx)))), int(round(hv * 100)), int(TOP * 10), int(round(wing(-1) * 10)), int(round(wing(1) * 10))]); A['abutments'] += 1
        # the level crossings: on each side of a public street the signal at the right-hand kerb, its stop line
        for x, z, hd, one, br, name in ln.get('x', ()):
            d = min((k * 1.0 for k in range(int(L) + 1)), key=lambda v: (at(p, c, v)[0] - x) ** 2 + (at(p, c, v)[1] - z) ** 2)
            if br or not inside(d, grade, 2.0): continue
            tx, tz = at(p, c, d)[2:]; r = math.radians(hd); A['level crossings of streets'] += 1
            for sg in (1, -1):
                if one and one != sg: continue
                ux, uz = math.cos(r) * sg, math.sin(r) * sg; si = max(0.3, abs(tx * uz - tz * ux)); back = 4.6 / si; done = False
                off = lambda X_, Z_: abs((X_ - x) * tz - (Z_ - z) * tx)
                for extra in (0, 1, 2, 3, 4.5, 6, 8):
                    X0, Z0 = x - ux * (back + extra), z - uz * (back + extra); o = 0.0
                    if not street(Point(X0, Z0)):                                      # (the map's line beside the paving: from its nearest edge)
                        while o < 6 and not street(Point(X0 - uz * o, Z0 + ux * o)): o += 0.25
                    while o < 26 and street(Point(X0 - uz * o, Z0 + ux * o)): o += 0.2
                    if o >= 26 or o < 1.5: continue
                    for q in (0.95, 1.3, 1.7, 2.2, 3.0):
                        X1, Z1 = X0 - uz * (o + q), Z0 + ux * (o + q)
                        if off(X1, Z1) < 3.6 or G.why(X1, Z1, 0.2) or house(Point(X1, Z1)): continue
                        done = True; break
                    if done: break
                if not done: A['no room for a signal'] += 1; continue
                mast = o >= 6.0; add(X1, Z1, [4, 1 if mast else 0, dm(X1, (X1 // T) * T), dm(Z1, (Z1 // T) * T), int(round(math.degrees(math.atan2(-uz, -ux)))), int(round(min(o - 1.2, 9.0) * 10)) if mast else 0]); A['signals' + (' with an arm over the lanes' if mast else '')] += 1
                l = 0.0
                if one:
                    while l < 22 and street(Point(X0 - ux * 2.4 + uz * l, Z0 - uz * 2.4 - ux * l)): l += 0.25
                S0, S1 = (X0 - ux * 2.4 + uz * (l - 0.35 if one else -0.25), Z0 - uz * 2.4 - ux * (l - 0.35 if one else -0.25)), (X0 - ux * 2.4 - uz * (o - 0.35), Z0 - uz * 2.4 + ux * (o - 0.35)); mx, mz = (S0[0] + S1[0]) / 2, (S0[1] + S1[1]) / 2; kx, kz = (mx // T) * T, (mz // T) * T
                if any(abs((q[0] - mx) * ux + (q[1] - mz) * uz) < 9 and abs((q[0] - mx) * uz - (q[1] - mz) * ux) < 5 for q in LM): continue        # (one is there)
                if street(Point(*S0)) and street(Point(*S1)): add(mx, mz, [5, 0, dm(S0[0], kx), dm(S0[1], kz), dm(S1[0], kx), dm(S1[1], kz), 60]); A['stop lines'] += 1
    # what stood on a track, or low in a bank, is gone
    CL = [LineString(q) for q in clear if math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) > 0.05]; ct = STRtree(CL)
    for k, t in TL.items():
        ox, oz = k[0] * T, k[1] * T; P = t.get('p')
        if P and any(q[0] in (0, 1, 2, 5) for q in P):
            n = len(P); keep = []; end = n; seg = {}
            for i, q in enumerate(P):
                x, z = ox + q[1] / 10, oz + q[2] / 10; lim = {0: 2.6, 1: 2.4, 2: 2.6, 5: 4.2}.get(q[0], 0)
                bad = lim and any(CL[g].distance(Point(x, z)) < lim for g in ct.query(Point(x, z).buffer(lim)))
                if bad: seg[i] = 1; A['trees, lights and parked cars on a track, taken away'] += 1
                else: keep.append(q)
            if seg:
                for nm in ('pn', 'pc'):                                                 # (canopy.py's trees, then roadside.py's: the list's last)
                    if t.get(nm): a_ = end - t[nm]; t[nm] -= sum(1 for i in seg if a_ <= i < end); end = a_
                t['p'] = keep
    n = 0
    for k, s_ in WAS.items():
        t = TL[k]
        if OUT.get(k): t['rl'] = OUT[k]
        first = ('v', 'i', 'j', 'g'); s = json.dumps({**{q: t[q] for q in first if q in t}, **{q: t[q] for q in sorted(t) if q not in first}}, separators=(',', ':'))
        if s != s_: open(files[k], 'w').write(s); n += 1
    print('rails:', {k: round(v) for k, v in A.items()}, n, 'tiles written', sum(len(json.dumps(v)) for v in OUT.values()) // 1024, 'kB'); return A

if __name__ == '__main__': read(sys.argv[2:]) if sys.argv[1] == 'read' else lay(sys.argv[1])
