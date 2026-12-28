#!/usr/bin/env python3
"""Columbia Park's measured ground → ../relief.js and ../around.js.
usage: relief.py <dem.tif: the U.S. Geological Survey's 3DEP model, half a metre a point, over world x 4040..4800, z 6660..7160> <c_*.jpg folder: its aerial picture (NAIP 2022, public domain), bands near infrared, red, green, half a metre a point> <map .osm …>
The place's own point: 33.859955 N, 118.345635 W = the South Bay world's (4560, 6960); E = x - 4560, N = 6960 - z; heights over 24.00 m."""
import base64, collections, glob, json, math, os, sys, xml.etree.ElementTree as ET
import numpy as np
OX, OZ, Y0, KX, KZ = 4560.0, 6960.0, 24.0, 92372.14, 110574.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def dem(path):
    from PIL import Image
    return np.array(Image.open(path)).astype(np.float32)
def grid(A, id_, e0, e1, n0, n1, s, unit=0.01):
    """a grid of heights, each the mean of the model round its point, from the south row by row"""
    w, h = int(round((e1 - e0) / s)) + 1, int(round((n1 - n0) / s)) + 1; v = np.zeros((h, w)); r = max(1, int(s))
    for j in range(h):
        for i in range(w):
            x, z = OX + e0 + i * s, OZ - (n0 + j * s); a, b = int((z - 6660) * 2), int((x - 4040) * 2); q = A[max(0, a - r):a + r + 1, max(0, b - r):b + r + 1]; v[j, i] = q.mean() - Y0
    b = np.round(v / unit).astype('<i2').tobytes(); return ' { id: %r, x: %g, n: %g, step: %g, w: %d, h: %d, unit: %g, data: "%s" }' % (id_, e0, n0, s, w, h, unit, base64.b64encode(b).decode())
def lawn(folder, e0, e1, n0, n1, s):
    """how green the ground is, 0 bare … 9 lush, by the near infrared against the red, a figure a cell from the south"""
    import cv2; n = {}
    for f in glob.glob(os.path.join(folder, 'c_*.jpg')):
        i, j = map(int, os.path.basename(f)[2:-4].split('_'))
        if (i, j) in ((8, 13), (9, 13), (8, 14), (9, 14)): n[(i, j)] = cv2.imread(f).astype(np.float32)
    rows = []
    for j in range(int((n1 - n0) / s)):
        t = ''
        for i in range(int((e1 - e0) / s)):
            x, z = OX + e0 + (i + .5) * s, OZ - (n0 + (j + .5) * s); k = (int(x // 500), int(z // 500)); I = n[k]; a, b = int((z - k[1] * 500) * 2), int((x - k[0] * 500) * 2); r = int(s); q = I[max(0, a - r):a + r, max(0, b - r):b + r].reshape(-1, 3).mean(0); v = (q[2] - q[1]) / (q[2] + q[1] + 1); t += str(int(max(0, min(9, round((v + .12) / .38 * 9)))))
        rows.append(t)
    return rows
def houses(files, r=420.0):
    nodes, seen, out = {}, set(), []
    for f in files:
        for ev, e in ET.iterparse(f):
            if e.tag == 'node': nodes[e.get('id')] = ((float(e.get('lon')) + 118.395) * KX - OX, OZ - (33.92290 - float(e.get('lat'))) * KZ); e.clear()
            elif e.tag == 'way':
                tg = {t.get('k'): t.get('v') for t in e.findall('tag')}
                if 'building' in tg and e.get('id') not in seen:
                    p = [nodes[q.get('ref')] for q in e.findall('nd') if q.get('ref') in nodes][:-1]
                    if len(p) >= 3:
                        E, N = sum(a for a, b in p) / len(p), sum(b for a, b in p) / len(p); inpark = -480 < E < 161 and -160 < N < 214
                        if not inpark and -300 < E < r and -r < N < 460:
                            seen.add(e.get('id')); A = abs(sum(p[k][0] * p[(k + 1) % len(p)][1] - p[(k + 1) % len(p)][0] * p[k][1] for k in range(len(p)))) / 2; h = float(tg.get('height', '0').split(' ')[0] or 0) or (4.6 if A < 400 else 7.0)
                            if A > 25: out.append([round(h, 1), 1 if A < 420 else 0] + [round(v, 1) for q in p for v in q])
                e.clear()
    return out

if __name__ == '__main__':
    A = dem(sys.argv[1]); near = (-165, 195, -185, 235); far = (-500, 230, -190, 290)
    open(os.path.join(OUT, 'relief.js'), 'w').write("""/* The ground of Columbia Park, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 28/12/2026 of elevation.nationalmap.gov), cut into two grids. Written by data/relief.py: do not edit.
   Each: its south-west corner in metres east (x) and north (n) of the place's own point (33.859955, -118.345635), its step, its size, and heights in `unit` metres over 24.00 m, little-endian int16 in base64, row by
   row from the south. LAWN: how green the ground is, 0 bare to 9 lush, read off the Survey's aerial picture (NAIP 2022, near infrared against red), a figure every `step` metres, row by row from the south. */
export const RELIEF = [
%s,
%s
];
export const LAWN = { x: %g, n: %g, step: 3, rows: %s };
""" % (grid(A, 'gan', *near, 2.5), grid(A, 'xa', *far, 10), near[0], near[2], json.dumps(lawn(sys.argv[2], *near, 3), separators=(',', ':'))))
    H = houses(sys.argv[3:]); open(os.path.join(OUT, 'around.js'), 'w').write("""/* What stands round the park: the buildings of OpenStreetMap within four hundred metres (heights: Los Angeles County's, in the map). Written by data/relief.py: do not edit. Each: height, 1 a home | 0 a hall or shop, then its corners [E, N, …]. */
export const HOUSES = %s;
""" % json.dumps(H, separators=(',', ':')).replace('],[', '],\n['))
    print(os.path.getsize(os.path.join(OUT, 'relief.js')), os.path.getsize(os.path.join(OUT, 'around.js')), len(H))
