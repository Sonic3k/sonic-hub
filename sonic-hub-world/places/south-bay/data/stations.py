"""The light rail's platforms (stations.json), put into a world's tiles: rows of `pf`, one in the tile its middle lies in:
[kind (0 a flat canopy, 1 a round one), the platform's top over the ground (cm), x, z of one end's middle, x, z of the other's (cm in the tile), how wide (cm), the canopy's colour, the masts' places along it (cm), the lift's x, z (cm) or nothing].
The top lies a metre over the track's deck beside it (`e`, kind 0). Runs after the bake, any number of times:
   python3 places/south-bay/data/stations.py places/south-bay/world"""
import glob, json, math, os, sys
T, HERE, UP = 500, os.path.dirname(os.path.abspath(__file__)), 1.0

if __name__ == '__main__':
    world = sys.argv[1]; S = json.load(open(os.path.join(HERE, 'stations.json')))['rows']; size = {}; put = 0; TS = {}
    ix = json.load(open(os.path.join(world, 'index.json')))
    for f in glob.glob(os.path.join(world, 'tiles', '*.json')): t = json.load(open(f)); TS[(t['i'], t['j'])] = t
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
        old = open(f).read(); t = json.loads(old); key = (t['i'], t['j']); t.pop('pf', None)
        if key in rows: t['pf'] = rows[key]
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{k: t[k] for k in head}, **{k: t[k] for k in sorted(t) if k not in head}}, separators=(',', ':')); size[key] = len(body)      # (byte for byte as world.py writes it)
        if body != old: open(f, 'w').write(body)
    for q in ix['tiles']: q[2] = size[(q[0], q[1])]
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('%d platforms of %d put' % (put, len(S)))
