"""The light rail's platforms (stations.json), put into a world's tiles: rows of `pf`, one in the tile its middle lies in:
[kind (0 a flat canopy, 1 a round one), the platform's top over the ground (cm), x, z of one end's middle, x, z of the other's (cm in the tile), how wide (cm), the canopy's colour, the masts' places along it (cm), the lift's x, z (cm) or nothing].
The top lies a metre over the track's deck beside it (`e`, kind 0). And its girders and piers as he photographed them (stations.json `raise`, `viaducts`): `e` [0, the girder's top (dm), 20, its line], [2, the same, how wide, a beam's line], `q` [x, z, the way
the track runs, the girder's top, 0, 3 under two side by side or 4 with a band of yellow and black tiles up each face]; `el`: 1, a tile whose girders are raised already. Runs after the bake, any number of times:
   python3 places/south-bay/data/stations.py places/south-bay/world"""
import glob, json, math, os, sys
T, HERE, UP = 500, os.path.dirname(os.path.abspath(__file__)), 1.0

if __name__ == '__main__':
    world = sys.argv[1]; SJ = json.load(open(os.path.join(HERE, 'stations.json'))); S = SJ['rows']; size = {}; put = 0; TS = {}
    ix = json.load(open(os.path.join(world, 'index.json')))
    for f in glob.glob(os.path.join(world, 'tiles', '*.json')): t = json.load(open(f)); TS[(t['i'], t['j'])] = t
    up = SJ['raise']; more = lambda h: up['by'] * max(0.0, min(1.0, (up['until'] - h / 10) / (up['until'] - up['at'])))     # (h: decimetres)
    for t in TS.values():
        if t.get('el'): continue
        for v in [e for e in t.get('e', []) if e[0] == 0]: v[1] = round(v[1] + 10 * more(v[1])); t['el'] = 1
        for v in [q for q in t.get('q', []) if q[4] == 0]: v[3] = round(v[3] + 10 * more(v[3])); t['el'] = 1
    for V in SJ['viaducts']:
        x0, x1, z0, z1 = V['clear']; h = round(V['h'] * 10); laid = 0
        for (i, j), t in TS.items():
            if not (i * T < x1 and (i + 1) * T > x0 and j * T < z1 and (j + 1) * T > z0): continue
            mine = lambda x, z: x0 <= i * T + x / 10 <= x1 and z0 <= j * T + z / 10 <= z1
            if any(mine(q[0], q[1]) for q in t.get('q', []) if q[4] in (0, 3, 4)): assert not t.get('qd'), 'a tile whose piers are counted (qd)'
            t['q'] = [q for q in t.get('q', []) if not (q[4] in (0, 3, 4) and mine(q[0], q[1]))]; t['e'] = [e for e in t.get('e', []) if not (e[0] == 2 or e[0] == 0 and e[2] == 21) or not mine(e[3], e[4])]   # (what was laid here before: 21 where the bake writes 20)
        def put_in(x, z, key, v): i, j = math.floor(x / T), math.floor(z / T); TS[(i, j)].setdefault(key, []).append(v(i * T, j * T)); TS[(i, j)]['el'] = 1
        for L in V['lines']:
            for (ax, az), (bx, bz) in zip(L, L[1:]):
                n = max(1, math.ceil(math.hypot(bx - ax, bz - az) / 10)); P = [(ax + (bx - ax) * k / n, az + (bz - az) * k / n) for k in range(n + 1)]
                for (px, pz), (qx, qz) in zip(P, P[1:]): put_in((px + qx) / 2, (pz + qz) / 2, 'e', lambda ox, oz: [0, h, 21, round((px - ox) * 10), round((pz - oz) * 10), round((qx - ox) * 10), round((qz - oz) * 10)]); laid += 1
        for a, b, z in V['beams']: put_in((a + b) / 2, z, 'e', lambda ox, oz: [2, h, 8, round((a - ox) * 10), round((z - oz) * 10), round((b - ox) * 10), round((z - oz) * 10)])
        E_ = [(i * T + e[k] / 10, j * T + e[k + 1] / 10, i * T + e[k + 2] / 10, j * T + e[k + 3] / 10) for (i, j), t in TS.items() for e in t.get('e', []) if e[0] == 0 for k in (3,)]
        for x, z, kd in V['piers']:
            ax, az, bx, bz = min(E_, key=lambda g: math.hypot((g[0] + g[2]) / 2 - x, (g[1] + g[3]) / 2 - z)); put_in(x, z, 'q', lambda ox, oz: [round((x - ox) * 10), round((z - oz) * 10), round(math.degrees(math.atan2(bz - az, bx - ax))), h, kd])
        print('%s: %d pieces of girder, %d beams, %d piers' % (V['id'], laid, len(V['beams']), len(V['piers'])))
    decks = [(i * T + e[k] / 10, j * T + e[k + 1] / 10, e[1] / 10) for (i, j), t in TS.items() for e in t.get('e', []) if e[0] == 0 for k in range(3, len(e) - 1, 2)]
    def deck(q):
        """how high the track's deck beside the platform lies: the middle one of its points within 12 m of the platform's line"""
        (ax, az), (bx, bz) = q['from'], q['to']; l = math.hypot(bx - ax, bz - az); ux, uz = (bx - ax) / l, (bz - az) / l
        H = sorted(h for x, z, h in decks if -10 < (x - ax) * ux + (z - az) * uz < l + 10 and abs((z - az) * ux - (x - ax) * uz) < 12); return H[len(H) // 2] if H else None
    rows = {}
    for q in S:
        h = deck(q)
        if h is None: print('no track beside', q['id']); continue
        mx, mz = (q['from'][0] + q['to'][0]) / 2, (q['from'][1] + q['to'][1]) / 2; i, j = math.floor(mx / T), math.floor(mz / T); cm = lambda x, z: [round((x - i * T) * 100), round((z - j * T) * 100)]
        rows.setdefault((i, j), []).append([1 if q['canopy'] == 'vault' else 0, round((h + UP) * 100), *cm(*q['from']), *cm(*q['to']), round(q['w'] * 100), q['colour'], [round(m * 100) for m in q.get('mast', [])], cm(*q['lift']) if q.get('lift') else []]); put += 1
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        old = open(f).read(); t = json.loads(old); key = (t['i'], t['j']); t = TS[key]; t.pop('pf', None)
        for k in ('e', 'q'):
            if k in t and not t[k]: t.pop(k)
        if key in rows: t['pf'] = rows[key]
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[key] = len(body)      # (byte for byte as world.py writes it)
        if body != old: open(f, 'w').write(body)
    for q in ix['tiles']: q[2] = size[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d platforms of %d put' % (put, len(S)))
