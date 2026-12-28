#!/usr/bin/env python3
"""The ground, the houses and the trees round Avenue H and Doris Way (Redondo Beach and Torrance) → ../town.js.
usage: town.py <near.tif: the U.S. Geological Survey's 3DEP height model, half a metre a point, over world x 1740..2160, z 11300..11760> <area.osm: OpenStreetMap, ODbL> <trees.json: the crowns read off the Survey's aerial picture by ../../south-bay/data/canopy.py>
The place's own point: 33.818626 N, 118.373890 W = the South Bay world's (1950, 11530); E = x - 1950, N = 11530 - z; heights over 19.00 m."""
import base64, json, math, os, sys, xml.etree.ElementTree as ET
import numpy as np
OX, OZ, Y0, KX, KZ = 1950.0, 11530.0, 19.0, 92372.14, 110574.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'town.js')
AREA = (-175, 175, -185, 185)                                                              # E0, E1, N0, N1

NAMES = {'5871': 'trang', '5767': 'nau', '5706': 'gach', '5784': 'xuong', '5971': 'lan-can', '5870': 'do', '5834': 'ben-do', '5862': 'xam-cot', '2401': 'den', '2614': 'mai-bang', '2553': 'xam'}   # (the houses in his pictures, by the last four figures of their way on the map)
def grid(A, id_, e0, e1, n0, n1, s, unit=0.01):
    w, h = int(round((e1 - e0) / s)) + 1, int(round((n1 - n0) / s)) + 1; v = np.zeros((h, w)); r = max(1, int(s))
    for j in range(h):
        for i in range(w):
            x, z = OX + e0 + i * s, OZ - (n0 + j * s); a, b = int((z - 11300) * 2), int((x - 1740) * 2); v[j, i] = A[max(0, a - r):a + r + 1, max(0, b - r):b + r + 1].mean() - Y0
    b = np.round(v / unit).astype('<i2').tobytes(); return ' { id: %r, x: %g, n: %g, step: %g, w: %d, h: %d, unit: %g, data: "%s" }' % (id_, e0, n0, s, w, h, unit, base64.b64encode(b).decode())

def rects(P):
    """a house's footprint as the largest right-angled boxes that lie in it, turned its own way: a hip roof on each, all at one eave and one slope, is the roof of the whole → [[E, N of the middle, how long, how deep, turn in degrees]]"""
    n = len(P); a = max(range(n), key=lambda i: math.dist(P[i], P[(i + 1) % n])); t = math.atan2(P[(a + 1) % n][1] - P[a][1], P[(a + 1) % n][0] - P[a][0]); c, s = math.cos(t), math.sin(t)
    Q = [(x * c + y * s, -x * s + y * c) for x, y in P]
    def inside(x, y):
        k = False
        for (x0, y0), (x1, y1) in zip(Q, Q[1:] + Q[:1]):
            if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: k = not k
        return k
    def near(v): out = []; [out.append(q) for q in sorted(v) if not out or q - out[-1] > 0.45]; return out
    X, Y = near([q[0] for q in Q]), near([q[1] for q in Q]); ok = np.array([[inside((X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2) for i in range(len(X) - 1)] for j in range(len(Y) - 1)])
    R = []
    for i0 in range(len(X) - 1):
        for i1 in range(i0, len(X) - 1):
            for j0 in range(len(Y) - 1):
                for j1 in range(j0, len(Y) - 1):
                    if ok[j0:j1 + 1, i0:i1 + 1].all(): R.append((i0, i1, j0, j1))
    big = [r for r in R if not any(q != r and q[0] <= r[0] and q[1] >= r[1] and q[2] <= r[2] and q[3] >= r[3] for q in R)]; out = []
    for i0, i1, j0, j1 in big:
        w, d = X[i1 + 1] - X[i0], Y[j1 + 1] - Y[j0]
        if min(w, d) < 2.2 or w * d < 12: continue
        x, y = (X[i0] + X[i1 + 1]) / 2, (Y[j0] + Y[j1 + 1]) / 2; out.append([round(x * c - y * s, 2), round(x * s + y * c, 2), round(w, 2), round(d, 2), round(math.degrees(t), 1)])
    return sorted(out, key=lambda r: -r[2] * r[3])[:7]

if __name__ == '__main__':
    from PIL import Image
    A = np.array(Image.open(sys.argv[1])).astype(np.float32); T = ET.parse(sys.argv[2]).getroot(); N = {n.get('id'): ((float(n.get('lon')) + 118.395) * KX - OX, OZ - (33.92290 - float(n.get('lat'))) * KZ) for n in T.iter('node')}
    H = []
    for w in T.iter('way'):
        t = {q.get('k'): q.get('v') for q in w.iter('tag')}
        if not t.get('building'): continue
        p = [N[q.get('ref')] for q in w.iter('nd')][:-1]
        if len(p) < 3: continue
        if sum(p[k][0] * p[(k + 1) % len(p)][1] - p[(k + 1) % len(p)][0] * p[k][1] for k in range(len(p))) < 0: p = p[::-1]
        e, n = sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)
        if not (AREA[0] < e < AREA[1] and AREA[2] < n < AREA[3]): continue
        h = float(t.get('height', '4.5')); base = float(t['ele']) - h if t.get('ele') else float(np.median([A[int((OZ - q[1] - 11300) * 2), int((OX + q[0] - 1740) * 2)] for q in p]))
        H.append([NAMES.get(w.get('id')[-4:]) or 'w' + w.get('id')[-4:], h, round(base - Y0, 2), int(t.get('start_date', '1947')[:4]), [round(v, 2) for q in p for v in q], rects(p)])
    G = [[round(x - OX, 1), round(OZ - z, 1), r, k] for x, z, r, k in json.load(open(sys.argv[3])) if AREA[0] < x - OX < AREA[1] and AREA[2] < OZ - z < AREA[3]]
    open(OUT, 'w').write("""/* The ground, the houses and the trees round Avenue H and Doris Way, measured. Written by data/town.py: do not edit.
   RELIEF: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 28/12/2026 of elevation.nationalmap.gov): its south-west corner in metres east (x) and north (n) of the place's own point (33.818626, -118.373890), its step, its size, heights in
   `unit` metres over 19.00 m, little-endian int16 in base64, row by row from the south. HOUSES: OpenStreetMap (c) its contributors, ODbL: [which (the last four figures of its way on the map; those in his pictures by a name of our own), how high its roof over its floor, its floor (metres over 19.00 m), built in, its outline [E, N, …], the boxes its roof stands on [E, N, long, deep, turn]].
   CROWNS: every tree's crown read off the Survey's aerial picture (NAIP 2022, public domain): [E, N, radius, 0 a small one · 1 a big one · 2 a shrub]. */
export const RELIEF = [
%s
];
export const HOUSES = [
%s
];
export const CROWNS = %s;
""" % (grid(A, 'pho', AREA[0], AREA[1], AREA[2], AREA[3], 2.5), ',\n'.join(' ' + json.dumps(h, separators=(',', ':')) for h in H), json.dumps(G, separators=(',', ':'))))
    print(len(H), 'houses', sum(len(h[5]) for h in H), 'boxes', len(G), 'crowns')
