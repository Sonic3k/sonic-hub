#!/usr/bin/env python3
# The ground round the bus stop at Hawthorne Boulevard and Carson Street, Torrance: asks the U.S. Geological Survey's height model (3DEP, public domain) for it, cuts it into grids and writes ../relief.js; and what stands
# farther off, from OpenStreetMap (© OpenStreetMap contributors, ODbL): ../town.js. Run in an empty folder, which keeps what was fetched:
#   python3 -I <repo>/sonic-hub-world/places/hawthorne-344/data/make.py <repo>/sonic-hub-world/places/hawthorne-344
import base64, json, math, os, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
from scipy import ndimage
S = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/'
KX, KZ, LA0, LO0 = 92372.14, 110574., 33.92290 - 9960 / 110574., -118.39500 + 3915 / 92372.14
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
near = raster('near.tif', -420, 320, -640, 480, 1., 9.); hills = raster('hills.tif', -7000, 5000, -9600, 1400, 20.)
def grid(x0, x1, y0, y1, s, f): xs = np.arange(x0, x1 + .01, s); ys = np.arange(y0, y1 + .01, s); return f(*np.meshgrid(xs, ys))
o = []
for n, x0, x1, y0, y1, s, k, f in [('gan', -400, 300, -620, 460, 5, .01, near), ('doi', -5200, 3620, -9300, -1390, 70, .1, hills)]:
    g = grid(x0, x1, y0, y1, s, f); q = np.round(g / k).astype('<i2'); o.append(dict(id=n, x=x0, n=y0, step=s, w=g.shape[1], h=g.shape[0], unit=k, data=base64.b64encode(q.tobytes()).decode()))
open(os.path.join(sys.argv[1], 'relief.js'), 'w').write('''/* The ground round Hawthorne Boulevard and Carson Street, and the hills of Palos Verdes to the south, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 28/12/2026 of
   elevation.nationalmap.gov), smoothed over nine metres near by, cut into grids. Written by a script (data/make.py): do not edit. Each grid: its south-west corner in metres east (x) and north (n) of the place's own
   point (33.832825, -118.352617), its step, its size, and heights in `unit` metres as little-endian int16 in base64, row by row from the south. */
export const RELIEF = ''' + json.dumps(o, indent=1) + ';\n')

# ── the town: every building of the map round it, a plain body each, but for those the place builds itself ──
BOX = {'b3_8': (-118.3627392, 33.8413257, -118.3514804, 33.8507311), 'b3_9': (-118.3627392, 33.8322820, -118.3514804, 33.8416874), 'b3_10': (-118.3627392, 33.8232382, -118.3514804, 33.8326437), 'b3_11': (-118.3627392, 33.8141945, -118.3514804, 33.8236000),
       'b4_8': (-118.3519134, 33.8413257, -118.3406546, 33.8507311), 'b4_9': (-118.3519134, 33.8322820, -118.3406546, 33.8416874), 'b4_10': (-118.3519134, 33.8232382, -118.3406546, 33.8326437), 'b4_11': (-118.3519134, 33.8141945, -118.3406546, 33.8236000)}
OWN = {'285835113', '1001253222', '1315402717', '442823528', '442823529', '442823873', '155813617', '155813625', '155813631', '285842366', '155813628', '155813613', '442275258', '442823280', '729420152', '729420153'}   # built here, or not there yet in 2015
HOTEL = [(-260, 160), (-130, 160), (-130, 240), (-260, 240)]
N, W = {}, {}
for n, b in BOX.items():
    ask('https://api.openstreetmap.org/api/0.6/map?bbox=%s,%s,%s,%s' % b, n + '.osm'); r = ET.parse(n + '.osm').getroot()
    for e in r.iter('node'): N[e.get('id')] = ((float(e.get('lon')) - LO0) * KX, (float(e.get('lat')) - LA0) * KZ)
    for w in r.iter('way'): W[w.get('id')] = ({t.get('k'): t.get('v') for t in w.iter('tag')}, [x.get('ref') for x in w.iter('nd')])
    for q in r.iter('relation'):
        t = {x.get('k'): x.get('v') for x in q.iter('tag')}
        if 'building' in t:
            for m in q.iter('member'):
                if m.get('role') == 'outer' and m.get('ref') in W and 'building' not in W[m.get('ref')][0]: W[m.get('ref')][0].update(t)
def thin(P, tol):   # Douglas–Peucker
    if len(P) < 3: return P
    a, b = np.array(P[0]), np.array(P[-1]); u = b - a; l = np.hypot(*u) or 1e-9; d = [abs((p[0] - a[0]) * u[1] - (p[1] - a[1]) * u[0]) / l if l > 1e-6 else math.hypot(p[0] - a[0], p[1] - a[1]) for p in P[1:-1]]; k = int(np.argmax(d))
    return thin(P[:k + 2], tol)[:-1] + thin(P[k + 1:], tol) if d[k] > tol else [P[0], P[-1]]
H = []
for i, (t, nd) in W.items():
    if 'building' not in t or i in OWN or t.get('location') == 'underground': continue
    P = [N[x] for x in nd if x in N]
    if len(P) < 4 or nd[0] != nd[-1]: continue
    cx, cy = np.mean([p[0] for p in P]), np.mean([p[1] for p in P]); far = math.hypot(cx, cy)
    if HOTEL[0][0] < cx < HOTEL[1][0] and 160 < cy < 240: continue
    try: h = float(t['height']) if t.get('height') else float(t['building:levels']) * 3.3 if t.get('building:levels') else 5.
    except ValueError: h = 5.
    a = abs(sum(P[k][0] * P[k + 1][1] - P[k + 1][0] * P[k][1] for k in range(len(P) - 1))) / 2
    if a < 60 or (far > 700 and h < 7.5 and a < 900) or (far > 420 and h < 5.5 and a < 400) or not (-900 < cx < 900 and -1550 < cy < 1100): continue
    Q = thin(P, 1.6 if far < 400 else 3.)[:-1]
    if len(Q) >= 3: H.append([round(h, 1), [[round(x, 1), round(y, 1)] for x, y in Q]])
H.sort(key=lambda q: math.hypot(*q[1][0]))
open(os.path.join(sys.argv[1], 'town.js'), 'w').write('''/* The town round Hawthorne Boulevard and Carson Street: [height, outline] of each building of the map, thinned (OpenStreetMap, © OpenStreetMap contributors, ODbL; asked in 12/2026), but for those the place builds itself and those not
   there yet in 2015. Written by a script (data/make.py): do not edit. Metres east and north of the place's own point. */
export const TOWN = ''' + json.dumps(H, separators=(',', ':')) + ';\n'); print(len(H), 'buildings')
