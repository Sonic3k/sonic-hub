#!/usr/bin/env python3
"""airfield.py <world>: the airport's south side in a world's tiles, after a bake and before tones.py (which gives every row its tone): any number of times
   · its long sheds: the map says no more of them than `building=yes`, and they stood there as blocks of offices with rows of windows. SEEN from the window of his floor (IMG_6737, 29/4/2021) and on the aerial picture (NAIP 2022):
     sheds of pale metal with roll-up doors: kind 4, the industrial shed's
   · the white hall of 1929 (x 946-992, z -1205...-1159) is built by hand (airfield.js): its block leaves the tiles"""
import json, os, sys, collections
T, BOX, HALL = 500, (-820, -1470, 1480, -960), (940, -1210, 998, -1154)

def main(world):
    n = collections.Counter(); d = os.path.join(world, 'tiles'); size = {}
    for f in sorted(os.listdir(d)):
        i, j = map(int, f[:-5].split('_'))
        if (i + 1) * T <= BOX[0] or i * T >= BOX[2] or (j + 1) * T <= BOX[1] or j * T >= BOX[3]: continue
        p = os.path.join(d, f); t = json.load(open(p)); B, X, keep, hit = t.get('b', []), t.get('bx', []), [], False; tn = t.get('tn') or {}
        for k, b in enumerate(B):
            P = [(i * T + b[q] / 10, j * T + b[q + 1] / 10) for q in range(2, len(b) - 1, 2)]; x, z = (min(q[0] for q in P) + max(q[0] for q in P)) / 2, (min(q[1] for q in P) + max(q[1] for q in P)) / 2
            a = abs(sum(u * z1 - x1 * v for (u, v), (x1, z1) in zip(P, P[1:] + P[:1]))) / 2
            if HALL[0] < x < HALL[2] and HALL[1] < z < HALL[3] and a > 1000: n['left to the hand-built hall'] += 1; hit = True; continue
            if b[1] == 15 and a > 400 and BOX[0] < x < BOX[2] and BOX[1] < z < BOX[3]: b[1] = 4; n['sheds'] += 1; hit = True
            keep.append(k)
        if not hit: continue
        if len(keep) < len(B):
            for name in ('b', 'bx'):
                if name in t: t[name] = [t[name][k] for k in keep]
            if isinstance(tn, dict) and isinstance(tn.get('b'), str) and len(tn['b']) == len(B): tn['b'] = ''.join(tn['b'][k] for k in keep)
        s = json.dumps(t, separators=(',', ':')); open(p, 'w').write(s); size[(i, j)] = len(s)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print('airfield:', dict(n))

if __name__ == '__main__': main(sys.argv[1])
