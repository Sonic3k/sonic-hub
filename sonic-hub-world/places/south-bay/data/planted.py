#!/usr/bin/env python3
"""Trees and palms seen one by one in his own pictures (planted.json), put into a world's tiles in place of the rule's in their box: `p` of type 0 [0, x, z, its kind, the crown's radius] and 1 [1, x, z, 0 a fan palm, how high], decimetres.
usage: python3 planted.py <world>      after lamps.py, before canopy.py; any number of times"""
import glob, json, os, sys
T, HERE = 500, os.path.dirname(os.path.abspath(__file__))

def lay(world):
    n = 0; put = gone = 0; ix = json.load(open(os.path.join(world, 'index.json')))
    for f in sorted(glob.glob(os.path.join(world, 'tiles', '*.json'))):
        s = open(f).read(); t = json.loads(s); ox, oz = t['i'] * T, t['j'] * T
        R = [r for r in json.load(open(os.path.join(HERE, 'planted.json')))['rows'] if r['box'][0] < ox + T and r['box'][1] > ox and r['box'][2] < oz + T and r['box'][3] > oz]
        if not R: continue
        P = t.get('p', []); own = t.get('pn', 0) + t.get('pc', 0); head, tail = (P[:len(P) - own], P[len(P) - own:]) if own else (P, [])
        inside = lambda q: any(r['box'][0] <= ox + q[1] / 10 <= r['box'][1] and r['box'][2] <= oz + q[2] / 10 <= r['box'][3] for r in R)
        keep = [q for q in head if not (q[0] in (0, 1) and inside(q))]; gone += len(head) - len(keep); here = lambda x, z: ox <= x < ox + T and oz <= z < oz + T; d = lambda v, o: round((v - o) * 10)
        new = [[1, d(x, ox), d(z, oz), 0, round(h * 10)] for r in R for x, z, h in r.get('palms', ()) if here(x, z)] + [[0, d(x, ox), d(z, oz), k, round(c * 10)] for r in R for x, z, k, c in r.get('trees', ()) if here(x, z)]; put += len(new); t['p'] = keep + new + tail
        first = ('v', 'i', 'j', 'g'); w = json.dumps({**{k: t[k] for k in first if k in t}, **{k: t[k] for k in sorted(t) if k not in first}}, separators=(',', ':'))
        if w != s: open(f, 'w').write(w); n += 1
        for q in ix['tiles']:
            if q[0] == t['i'] and q[1] == t['j']: q[2] = len(w)
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    print('planted: %d put, %d of the rule\'s (or laid before) taken away, %d tiles written' % (put, gone, n))

if __name__ == '__main__': lay(sys.argv[1])
