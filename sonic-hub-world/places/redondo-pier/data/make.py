# The ground, the shore and the buildings round Redondo Beach's pier: asks the U.S. Geological Survey's height model (3DEP, public domain) and OpenStreetMap (ODbL) for them, cuts the ground into grids and writes
# ../relief.js and ../houses.js. Run in an empty folder, which keeps what was fetched:
#   python3 -I <repo>/sonic-hub-world/places/redondo-pier/data/make.py <repo>/sonic-hub-world/places/redondo-pier
import urllib.request, urllib.parse, json, math, os, sys, base64, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
from scipy import ndimage
S = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/'
LA0, LO0 = 33.8395, -118.3925; KX = 111320 * math.cos(math.radians(LA0)) * 1.0011; KY = 110922.
def ask(url, name):
    if os.path.exists(name): return
    b = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'sonic-hub-world/1 (places)'}), timeout=100).read(); open(name, 'wb').write(b); print(name, len(b))
def raster(name, x0, x1, y0, y1, res):   # metres east/north of the place's point
    q = dict(bbox=','.join(map(str, (LO0 + x0 / KX, LA0 + y0 / KY, LO0 + x1 / KX, LA0 + y1 / KY))), bboxSR=4326, imageSR=4326, size='%d,%d' % (round((x1 - x0) / res), round((y1 - y0) / res)), format='tiff', pixelType='F32', interpolation='RSP_BilinearInterpolation', f='image', adjustAspectRatio='false')
    ask(S + 'exportImage?' + urllib.parse.urlencode(q), name); a = np.array(Image.open(name)); a = np.where(np.isfinite(a) & (a > -5) & (a < 200), a, 0.)
    # the model has the water flat at 0.4 m and lower: under it the shore goes on down, a metre in eighteen
    wet = a < 0.56; d = ndimage.distance_transform_edt(wet) * res; a = np.where(wet, np.maximum(0.56 - d / 18., -3.), a)
    def f(x, y):
        c = np.clip((np.asarray(x, float) - x0) / res - .5, 0, a.shape[1] - 1.01); r = np.clip((y1 - np.asarray(y, float)) / res - .5, 0, a.shape[0] - 1.01); i, j = r.astype(int), c.astype(int); u, v = r - i, c - j
        return (a[i, j] * (1 - v) + a[i, j + 1] * v) * (1 - u) + (a[i + 1, j] * (1 - v) + a[i + 1, j + 1] * v) * u
    return f
near = raster('near.tif', -300, 300, -500, 500, 1.); wide = raster('wide.tif', -1000, 700, -1300, 1500, 2.)
def grid(x0, x1, y0, y1, s, f): xs = np.arange(x0, x1 + .01, s); ys = np.arange(y0, y1 + .01, s); return f(*np.meshgrid(xs, ys))
G = [('gan', 40, 190, -132, 178, 1, .01, near), ('cang', -870, 330, -900, 1230, 6, .02, wide)]
o = []
for n, x0, x1, y0, y1, s, k, f in G:
    g = grid(x0, x1, y0, y1, s, f); q = np.round(g / k).astype('<i2'); o.append(dict(id=n, x=x0, n=y0, step=s, w=g.shape[1], h=g.shape[0], unit=k, data=base64.b64encode(q.tobytes()).decode()))
# where the still water's edge lies along the beach at a height: east of a northing, on the model
def edge(z, y, lo=40, hi=200): xs = np.arange(lo, hi, .5); v = near(xs, np.full(xs.shape, float(y))); i = np.where(v >= z)[0]; return float(xs[i.min()]) if len(i) else hi
E = [[round(float(np.mean([edge(0.9, y + k) for k in (-6, -3, 0, 3, 6)])), 1), int(y)] for y in range(-480, 161, 10)]
open(os.path.join(sys.argv[1], 'relief.js'), 'w').write('''/* The ground round Redondo Beach's pier, measured: the height model of the U.S. Geological Survey (3DEP, public domain; asked on 28/12/2026 of elevation.nationalmap.gov), cut into grids. Written by a script
   (data/make.py): do not edit. Each grid: its south-west corner in metres east (x) and north (n) of the place's own point (33.8395, -118.3925), its step, its size, and heights in `unit` metres as little-endian
   int16 in base64, row by row from the south. The car park's top deck and the shops' terrace are in the model as ground. The water is flat in it at 0.4 m: under that the shore is carried on down, a metre in
   eighteen. EDGE: how far east the water comes at 0.9 m: [east, north], a guess of the same slope below the model's own water. */
export const EDGE = ''' + json.dumps(E).replace(' ', '') + ';\nexport const RELIEF = ' + json.dumps(o, indent=1) + ';\n')

# ── the map ──
BOX = {'a.osm': (-118.3985, 33.8365, -118.3885, 33.8425), 'b.osm': (-118.4030, 33.8425, -118.3900, 33.8500), 'c.osm': (-118.3930, 33.8293, -118.3862, 33.8366)}
N, W = {}, {}
for n, b in BOX.items():
    ask('https://api.openstreetmap.org/api/0.6/map?bbox=%s,%s,%s,%s' % b, n); r = ET.parse(n).getroot()
    for e in r.iter('node'): N[e.get('id')] = ((float(e.get('lon')) - LO0) * KX, (float(e.get('lat')) - LA0) * KY)
    for w in r.iter('way'): W[w.get('id')] = ({t.get('k'): t.get('v') for t in w.iter('tag')}, [x.get('ref') for x in w.iter('nd')])
    for q in r.iter('relation'):
        t = {x.get('k'): x.get('v') for x in q.iter('tag')}
        if 'building' in t:
            for m in q.iter('member'):
                if m.get('role') == 'outer' and m.get('ref') in W and 'building' not in W[m.get('ref')][0]: W[m.get('ref')][0].update(t)
OWN = {'22372380', '46269684', '378576243', '378576248', '378576292', '378576294', '384615485', '439541324', '439541397', '1037247624', '386208616'}   # what this place builds itself, or lies on
def thin(P, tol):   # Douglas–Peucker
    if len(P) < 3: return P
    a, b = np.array(P[0]), np.array(P[-1]); u = b - a; l = np.hypot(*u) or 1e-9; d = [abs((p[0] - a[0]) * u[1] - (p[1] - a[1]) * u[0]) / l if l > 1e-6 else math.hypot(p[0] - a[0], p[1] - a[1]) for p in P[1:-1]]; k = int(np.argmax(d))
    return thin(P[:k + 2], tol)[:-1] + thin(P[k + 1:], tol) if d[k] > tol else [P[0], P[-1]]
H = []
for i, (t, nd) in W.items():
    if 'building' not in t or i in OWN or t.get('location') == 'underground': continue
    P = [N[x] for x in nd if x in N]
    if len(P) < 4 or nd[0] != nd[-1]: continue
    cx, cy = np.mean([p[0] for p in P]), np.mean([p[1] for p in P]); h = t.get('height'); lv = t.get('building:levels')
    try: h = float(h) if h else float(lv) * 3.1 if lv else 0
    except ValueError: h = 0
    area = abs(sum(P[k][0] * P[k + 1][1] - P[k + 1][0] * P[k][1] for k in range(len(P) - 1))) / 2
    if not h: h = 7. if area > 150 else 4.
    if area < 30 or not (-560 < cx < 330 and -1100 < cy < 1150): continue
    far = math.hypot(cx - 40, cy - 60); P = P[:-1]; j = int(np.argmax([math.hypot(p[0] - P[0][0], p[1] - P[0][1]) for p in P])); Q = thin(P[:j + 1], 1.2 if far < 400 else 2.5)[:-1] + thin(P[j:] + P[:1], 1.2 if far < 400 else 2.5)[:-1]
    if len(Q) < 3: continue
    if sum(Q[k][0] * Q[(k + 1) % len(Q)][1] - Q[(k + 1) % len(Q)][0] * Q[k][1] for k in range(len(Q))) < 0: Q = Q[::-1]
    H.append((cy, [round(h, 1), [[round(p[0], 1), round(p[1], 1)] for p in Q]]))
H.sort(key=lambda a: -a[0])
open(os.path.join(sys.argv[1], 'houses.js'), 'w').write('''/* The buildings round about, as OpenStreetMap has them: each outline, its corners to a metre or two, and its height (from the map; a level is 3.1 m where it gives only levels; 7 m where it gives nothing).
   [height, [[east, north], …]], north to south, metres of the place. © OpenStreetMap contributors (ODbL). Written by data/make.py. */
export const HOUSES = [
''' + ''.join('  ' + json.dumps(h).replace(' ', '') + ',\n' for _, h in H) + '];\n'); print(len(H), 'buildings')
