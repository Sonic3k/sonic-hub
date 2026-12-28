#!/usr/bin/env python3
# The ground round the park on Emerald Street, Torrance: asks the U.S. Geological Survey's height model (3DEP, public domain) for it, cuts it into a grid and writes ../relief.js; and what stands farther off, from OpenStreetMap
# (© OpenStreetMap contributors, ODbL): ../town.js. Run in an empty folder, which keeps what was fetched:
#   python3 -I <repo>/sonic-hub-world/places/emerald-park/data/make.py <repo>/sonic-hub-world/places/emerald-park
import base64, json, math, os, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
from scipy import ndimage
S = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/'
KX, KZ, LA0, LO0 = 92372.14, 110574., 33.92290 - 9011.5 / 110574., -118.39500 + 3289.6 / 92372.14
def ask(url, name):
    if os.path.exists(name): return
    b = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'sonic-hub-world/1 (places)'}), timeout=100).read(); open(name, 'wb').write(b); print(name, len(b))
def raster(name, x0, x1, y0, y1, res, soft=0):   # metres east/north of the place's point
    q = dict(bbox=','.join(map(str, (LO0 + x0 / KX, LA0 + y0 / KZ, LO0 + x1 / KX, LA0 + y1 / KZ))), bboxSR=4326, imageSR=4326, size='%d,%d' % (round((x1 - x0) / res), round((y1 - y0) / res)), format='tiff', pixelType='F32', interpolation='RSP_BilinearInterpolation', f='image', adjustAspectRatio='false')
    ask(S + 'exportImage?' + urllib.parse.urlencode(q), name); a = np.array(Image.open(name)); a = np.where(np.isfinite(a) & (a > -50) & (a < 2000), a, 0.)
    if soft: a = ndimage.gaussian_filter(ndimage.median_filter(a, int(soft / res) | 1), soft / res / 2)
    def f(x, y):
        c = np.clip((np.asarray(x, float) - x0) / res - .5, 0, a.shape[1] - 1.01); r = np.clip((y1 - np.asarray(y, float)) / res - .5, 0, a.shape[0] - 1.01); i, j = r.astype(int), c.astype(int); u, v = r - i, c - j
        return (a[i, j] * (1 - v) + a[i, j + 1] * v) * (1 - u) + (a[i + 1, j] * (1 - v) + a[i + 1, j + 1] * v) * u
    return f
near = raster('near.tif', -640, 260, -200, 260, 1., 7.)
x0, x1, y0, y1, s, k = -620, 240, -180, 240, 5, .01
g = near(*np.meshgrid(np.arange(x0, x1 + .01, s), np.arange(y0, y1 + .01, s))); q = np.round(g / k).astype('<i2')
open(os.path.join(sys.argv[1], 'relief.js'), 'w').write('''/* The ground round the park on Emerald Street, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 28/12/2026 of elevation.nationalmap.gov), smoothed over seven metres, cut into a
   grid. Written by a script (data/make.py): do not edit. Its south-west corner in metres east (x) and north (n) of the place's own point (33.841403, -118.359388), its step, its size, and heights in `unit` metres as
   little-endian int16 in base64, row by row from the south. */
export const RELIEF = ''' + json.dumps([dict(id='gan', x=x0, n=y0, step=s, w=g.shape[1], h=g.shape[0], unit=k, data=base64.b64encode(q.tobytes()).decode())]) + ';\n')
for E, N in [(0, -.9), (-30, -6), (-60, -6), (-100, -6), (-200, -6), (-600, -6), (100, -6), (-40, 30), (-70, 20), (-80, 40), (-92, 15), (-92, 40), (-92, 90), (-10, 60), (-20, -19), (0, -19)]: print(E, N, round(float(near(E, N) - near(0, -.9)), 2))

# ── the town: every building of the map round it, a plain body each, but for those the place builds itself ──
B = 'https://api.openstreetmap.org/api/0.6/map?bbox=%.7f,%.7f,%.7f,%.7f'
OWN = {'442852540'}
N, W = {}, {}
for n, (a, b, c, d) in {'w': (-640, -190, -300, 250), 'm': (-310, -190, -40, 250), 'e': (-50, -190, 250, 250)}.items():
    ask(B % (LO0 + a / KX, LA0 + b / KZ, LO0 + c / KX, LA0 + d / KZ), n + '.osm'); r = ET.parse(n + '.osm').getroot()
    for e in r.iter('node'): N[e.get('id')] = ((float(e.get('lon')) - LO0) * KX, (float(e.get('lat')) - LA0) * KZ)
    for w in r.iter('way'): W[w.get('id')] = ({t.get('k'): t.get('v') for t in w.iter('tag')}, [x.get('ref') for x in w.iter('nd')])
def thin(P, tol):   # Douglas–Peucker
    if len(P) < 3: return P
    a, b = np.array(P[0]), np.array(P[-1]); u = b - a; l = np.hypot(*u) or 1e-9; d = [abs((p[0] - a[0]) * u[1] - (p[1] - a[1]) * u[0]) / l if l > 1e-6 else math.hypot(p[0] - a[0], p[1] - a[1]) for p in P[1:-1]]; k = int(np.argmax(d))
    return thin(P[:k + 2], tol)[:-1] + thin(P[k + 1:], tol) if d[k] > tol else [P[0], P[-1]]
H = []
for i, (t, nd) in W.items():
    if 'building' not in t or i in OWN or t.get('location') == 'underground': continue
    P = [N[x] for x in nd if x in N]
    if len(P) < 4 or nd[0] != nd[-1]: continue
    cx, cy = np.mean([p[0] for p in P]), np.mean([p[1] for p in P])
    try: h = float(t['height']) if t.get('height') else float(t['building:levels']) * 3.3 if t.get('building:levels') else 5.
    except ValueError: h = 5.
    a = abs(sum(P[k][0] * P[k + 1][1] - P[k + 1][0] * P[k][1] for k in range(len(P) - 1))) / 2
    if a < 40 or not (-640 < cx < 250 and -190 < cy < 250): continue
    Q = thin(P, 1.0 if math.hypot(cx, cy) < 160 else 1.8)[:-1]
    if len(Q) >= 3: H.append([i, t.get('building'), round(h, 1), [[round(x, 1), round(y, 1)] for x, y in Q]])
H.sort(key=lambda q: math.hypot(*q[3][0]))
json.dump(H, open('town.json', 'w'))
open(os.path.join(sys.argv[1], 'town.js'), 'w').write('''/* The houses round the park on Emerald Street: [kind, height, outline] of each building of the map, thinned (OpenStreetMap, © OpenStreetMap contributors, ODbL; asked on 28/12/2026), but for the storage's own, which the
   place builds itself. Written by a script (data/make.py): do not edit. Metres east and north of the place's own point. */
export const TOWN = ''' + json.dumps([[q[1], q[2], q[3]] for q in H], separators=(',', ':')) + ';\n'); print(len(H), 'buildings')
