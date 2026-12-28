#!/usr/bin/env python3
"""What lies behind the kerbs of the streets he drove: a walk at the kerb, or a strip of grass or earth and the walk behind it, read off the aerial picture of the U.S. Geological Survey (NAIP, public domain, 2022). The rule had laid every walk at the
kerb. `verges.py <data>` in the folder that keeps the pictures (canopy.py's; kerbs.py's one folder up), after kerbs.py → verges_read.json: a way of the map → [its left side, its right one], each [the strip's width, the walk's, what the strip is], or null
where too little was seen (trees, shade, cars). From each kerb outwards, 7 m: at every fifth of a metre how much of the way's length is pale concrete, how much green, how much bare earth, of what is not in the shade; the walk is the band where more than
half is concrete. world.py lays them (streets.py `walk`, `strip`) where no row of frontage_seen.json says otherwise, the ways of a walk zone left out (there each kerb was looked at). Good to some 0.3 m."""
import collections, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REACH, STEP, FAR, LEAST = 22.0, 0.2, 7.0, 24.0                                    # m from a drive's line; m; m; a way's length

def main(data):
    import numpy as np, canopy as CN, kerbs as K
    world = os.path.join(data, '..', 'world'); near = CN.near(world, REACH); here = os.getcwd(); os.chdir('..'); W = K.ways(data); J = json.load(open(os.path.join(data, 'kerbs_read.json'))); S = json.load(open(os.path.join(data, 'kerbs_seen.json')))
    zones = [[(z['ring'][q], z['ring'][q + 1]) for q in range(0, len(z['ring']) - 1, 2)] for z in json.load(open(os.path.join(world, 'zones.json')))]
    def zoned(x, z): return any(sum((a[1] > z) != (b[1] > z) and x < a[0] + (z - a[1]) / (b[1] - a[1]) * (b[0] - a[0]) for a, b in zip(r, r[1:] + r[:1])) % 2 for r in zones)
    seen = S.get('ways', {}); out, A = {}, collections.Counter(); v = np.arange(-1.0, FAR, STEP) + STEP / 2; nir = {}
    def nd_at(X, Z):
        o = np.full(X.shape, np.nan, 'f4'); I, Jj = np.floor(X / 500).astype(int), np.floor(Z / 500).astype(int)
        for i, j in {(a, b) for a, b in zip(I.ravel(), Jj.ravel())}:
            if (i, j) not in nir:
                os.chdir(here); N, R, G, have, pad = CN.bands(i, j, 0.0); os.chdir('..'); nir[(i, j)] = (N - R) / (N + R + 1) if have.any() else None
            if nir[(i, j)] is None: continue
            m = (I == i) & (Jj == j); a = nir[(i, j)]; o[m] = a[np.clip(((Z[m] - j * 500) * CN.PX).astype(int), 0, a.shape[0] - 1), np.clip(((X[m] - i * 500) * CN.PX).astype(int), 0, a.shape[1] - 1)]
        return o
    for w, (tg, P, nd) in sorted(W.items()):
        if w in seen: q = seen[w]; wd = sum(q['w']); off = q['off']; lr = (-wd / 2, wd / 2)
        elif w in J['roadways']: lr, off = J['roadways'][w][0], J['roadways'][w][1]
        elif w in J['ways'] and J['ways'][w][0]: wd = J['ways'][w][0]; lr, off = (-wd / 2, wd / 2), J['ways'][w][1] or [[0.0, 0.0]]
        else: continue
        if tg.get('highway', '').endswith('_link') or tg.get('bridge'): continue
        P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = d[-1]
        if L < LEAST or not any((int(x // 5), int(z // 5)) in near for x, z in P): continue
        if any(zoned(np.interp(t * L, d, P[:, 0]), np.interp(t * L, d, P[:, 1])) for t in (0.0, .25, .5, .75, 1.0)): A['ways in a walk zone, left to their rows'] += 1; continue   # (where he walks each kerb was looked at)
        s = np.arange(3.0, L - 3.0, 1.0)
        if len(s) < 12: continue
        x, z = np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1]); ux, uz = np.interp(s + 3, d, P[:, 0]) - np.interp(s - 3, d, P[:, 0]), np.interp(s + 3, d, P[:, 1]) - np.interp(s - 3, d, P[:, 1]); q = np.hypot(ux, uz) + 1e-9; ux, uz = ux / q, uz / q; o = np.interp(s, [a[0] for a in off], [a[1] for a in off]); row = []
        one = w in J['roadways']
        for sg, edge in ((-1, lr[0]), (1, lr[1])):
            if one and sg < 0: row.append(None); continue                          # (the bed's side)
            u = o[:, None] + edge + sg * v[None]; X, Z = x[:, None] - uz[:, None] * u, z[:, None] + ux[:, None] * u; C = np.nan_to_num(K.sample(X, Z)); V = C.mean(2); D = C[..., 0] - C[..., 2]; n = np.nan_to_num(nd_at(X, Z))
            green = (n > .06) & (V > 92); pale = (V > 146) & (D < 44) & ~green; earth = (V > 104) & (D > 17) & ~green & ~pale; known = green | pale | earth; k = known.sum(0); ok = k > max(6, .2 * len(s))
            p, g, e = pale.sum(0) / np.maximum(1, k), green.sum(0) / np.maximum(1, k), earth.sum(0) / np.maximum(1, k); walk = ok & (p > .5); runs = []; i = 0
            while i < len(v):
                if not walk[i]: i += 1; continue
                j = i
                while j + 1 < len(v) and walk[j + 1]: j += 1
                runs.append((v[i] - STEP / 2, v[j] + STEP / 2)); i = j + 1
            runs = [r for r in runs if r[1] - r[0] >= .9 and r[0] < 4.6 and r[1] > .7]
            if not runs or ok.mean() < .6: row.append(None); A['sides not read'] += 1; continue
            a, b = runs[0]; b = min(b, a + 4.0) if a > .7 else b
            if a <= .7: row.append([0.0, round(float(min(4.5, max(1.2, b))), 1), '']); A['sides with the walk at the kerb'] += 1; continue
            m = (v > .2) & (v < a - .1); kind = 'grass' if g[m].mean() > .42 else 'earth' if m.any() else 'grass'
            row.append([round(float(a), 1), round(float(min(2.6, max(1.2, b - a))), 1), kind]); A['sides with a strip of ' + kind] += 1; A['… m of it'] += round(L)
        if any(row): out[w] = row
    os.chdir(here); f = os.path.join(data, 'verges_read.json')
    open(f, 'w').write('{"note": ' + json.dumps('what lies behind each kerb of the streets he drove, read off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain) by verges.py: a way of the map → [left, right], each [the strip between kerb and walk, m, the walk, m, what the strip is] or null (not read)') + ',\n "ways": {\n' + ',\n'.join('  "%s": %s' % (w, json.dumps(r)) for w, r in sorted(out.items())) + '\n }\n}\n'); print(dict(A), len(out), 'ways')
if __name__ == '__main__': main(os.path.abspath(sys.argv[1]))
