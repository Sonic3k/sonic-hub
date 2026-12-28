#!/usr/bin/env python3
"""A signal head for the driver who has none. A crossing's signals are stood for the streets that meet there (standing.py); a shopping centre's way out that a signal holds too gets none, and his car waited there for a light he could not see. This step looks at every place where
one of his drives waits for a signal: where no head faces him (a pole whose traffic goes his way, up to 85 m past the stop, within 30 m aside) one is stood across the street he comes out to: the far corner on his right, its arm out over his lane. That there is a signal is the
map's word and the drives'; where its pole stands is GUESSED.
usage: <venv>/bin/python heads.py <world>      after the bake, before walkzone.py; any number of times (its own rows end in 2)"""
import collections, glob, json, math, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))

def lay(world):
    sys.path.insert(0, HERE); import frontage as FR
    from shapely.geometry import Point
    S, files = collections.defaultdict(list), {}
    for f in glob.glob(os.path.join(world, 'tiles', '*.json')):
        k = tuple(map(int, os.path.basename(f)[:-5].split('_'))); files[k] = f; t = json.load(open(f)); q = t.get('s', [])
        mine = [s for s in q if len(s) == 7 and s[6] == -2]
        if mine: t['s'] = [s for s in q if s not in mine]; json.dump(t, open(f, 'w'), separators=(',', ':'))
        for s in t.get('s', []): S[((k[0] * T + s[0] / 10) // 100, (k[1] * T + s[1] / 10) // 100)].append((k[0] * T + s[0] / 10, k[1] * T + s[1] / 10, s[2]))
    want = {}
    for f in sorted(glob.glob(os.path.join(world, 'routes', '*.json'))):
        r = json.load(open(f)); P, H = r['pts'], r['hd']
        for c in r['ctl']:
            if c[1] != 0: continue
            i = min(len(H) - 1, int(round(c[0] * 2))); x, z, h = P[2 * i] / 1000, P[2 * i + 1] / 1000, H[i] / 1e5; ux, uz = math.cos(h), math.sin(h)
            seen = any(abs((math.degrees(h) - a + 180) % 360 - 180) < 35 and -2 < (X - x) * ux + (Z - z) * uz < 85 and abs(-(X - x) * uz + (Z - z) * ux) < 30 for p in (-1, 0, 1) for q in (-1, 0, 1) for X, Z, a in S[(x // 100 + p, z // 100 + q)])
            if not seen: want.setdefault((round(x / 8), round(z / 8), c[2], c[3]), (x, z, h, c[2], c[3], os.path.basename(f)[:-5]))
    out = []
    for x, z, h, ctl, grp, who in want.values():
        ux, uz = math.cos(h), math.sin(h); i, j = int(x // T), int(z // T); tiles = {(a, b): json.load(open(files[(a, b)])) for a in (i - 1, i, i + 1) for b in (j - 1, j, j + 1) if (a, b) in files}; G = FR.Ground(tiles)
        road = lambda X, Z: any(G.roads[q].contains(Point(X, Z)) for q in G.rt.query(Point(X, Z)) if q not in G.drives); best = None
        for s in (3.0, 4.0, 5.0, 2.0, 6.0, 1.0, 7.5, 0.0, 9.0, 11.0, 13.0, 15.0, -2.0, -4.0):                                    # (metres to the right of his way)
            crossed = 0.0
            for q in range(6, 160):
                f = q / 2; X, Z = x + ux * f - uz * s, z + uz * f + ux * s
                if road(X, Z): crossed += 0.5; continue
                if crossed < 7.0: continue
                if G.why(X, Z, 0.2) is None: best = (f, s, X, Z); break
                if f > 75: break
            if best: break
        if not best: out.append((who, round(x, 1), round(z, 1), 'no place')); continue
        f, s, X, Z = best; k = (int(X // T), int(Z // T)); t = json.load(open(files[k])); arm = max(2.5, min(14.0, s + 1.0))
        t.setdefault('s', []).append([int(round((X - k[0] * T) * 10)), int(round((Z - k[1] * T) * 10)), int(round(math.degrees(h))), int(round(arm * 10)), grp, ctl, -2]); json.dump(t, open(files[k], 'w'), separators=(',', ':')); out.append((who, round(x, 1), round(z, 1), 'at', round(X, 1), round(Z, 1), 'ahead', f, 'right', s))
    return out

if __name__ == '__main__': o = lay(sys.argv[1]); print('heads for drivers who had none:', len(o), o)
