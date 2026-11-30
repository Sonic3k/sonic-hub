#!/usr/bin/env python3
"""Finds the crowns of the trees in an aerial picture of the world (13/6/2013, Esri Wayback release 15084, the Pléiades
picture at about 0.55 m a pixel; looked at, not kept: the picture is not stored in the repo) and writes them for the
bake: trees/crowns.json, [[x, z, r]] in the world frame, metres.

A crown is green, and rougher than a lawn or a painted roof; it is not on a house (the footprints of the map and of the
machine are masked out). The crowns are packed into what is green like disks into a shape: the widest first, each as
wide as its distance to the edge of the green (2–8 m), none in another.

usage: python3 trees.py <picture.jpg> x0 x1 z0 z1      (the picture's box in the world frame)"""
import sys, json, math, os
import numpy as np, cv2
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
img, x0, x1, z0, z1 = sys.argv[1], *map(float, sys.argv[2:6])
im = cv2.imread(img)[:, :, ::-1].astype(np.float32)          # RGB
H, W = im.shape[:2]; mx = (x1 - x0) / W; mz = (z1 - z0) / H; m = (mx + mz) / 2
R, G, B = im[:, :, 0], im[:, :, 1], im[:, :, 2]
green = (G - np.maximum(R, B))
lum = (R + G + B) / 3
# roughness: the local spread of the luminance in a 5-pixel window (a crown is all leaf and shadow; a lawn is smooth)
mean = cv2.blur(lum, (5, 5)); sq = cv2.blur(lum * lum, (5, 5)); rough = np.sqrt(np.maximum(sq - mean * mean, 0))
mask = (green > 6) & (lum > 28) & (lum < 175) & (rough > 7.5)
# not on a house
houses = np.zeros((H, W), np.uint8)
def to_px(p): return [int((p[0] - x0) / mx), int((p[1] - z0) / mz)]
for f in json.load(open(os.path.join(HERE, 'ms', 'footprints.json'))):
    if len(f['pts']) >= 3: cv2.fillPoly(houses, [np.array([to_px(p) for p in f['pts']], np.int32).reshape(-1, 1, 2)], 1)
tiles = os.path.join(HERE, '..', 'world', 'tiles')
for fn in os.listdir(tiles):
    i, j = map(int, fn[:-5].split('_')); d = json.load(open(os.path.join(tiles, fn)))
    for b in d.get('b', []):
        if b[3] in (1, 4): continue                          # made up, or the machine's own (already masked above)
        pts = [(b[k] / 10 + i * 160, b[k + 1] / 10 + j * 160) for k in range(4, len(b), 2)]
        if len(pts) >= 3: cv2.fillPoly(houses, [np.array([to_px(p) for p in pts], np.int32).reshape(-1, 1, 2)], 1)
for st in json.load(open(os.path.join(HERE, '..', 'world', 'sites.json'))).values():
    for w in st['ways']:
        if w['tags'].get('building') and len(w['pts']) >= 3: cv2.fillPoly(houses, [np.array([to_px(p) for p in w['pts']], np.int32).reshape(-1, 1, 2)], 1)
mask &= houses == 0
mask = ndimage.binary_opening(mask, iterations=1)
mask = ndimage.binary_closing(mask, iterations=2)
lab, n = ndimage.label(mask)
sizes = ndimage.sum(mask, lab, range(1, n + 1))
keep = np.isin(lab, np.nonzero(sizes * m * m >= 8)[0] + 1)
dt = ndimage.distance_transform_edt(keep) * m                 # metres to the edge of the green
crowns = []; D = dt.copy()
yy, xx = np.mgrid[0:H, 0:W]
while True:
    k = np.argmax(D); r = D.flat[k]
    if r < 1.7: break
    py, px = divmod(k, W); r = min(r * 1.15, 8.0)
    crowns.append([round(x0 + (px + 0.5) * mx, 1), round(z0 + (py + 0.5) * mz, 1), round(r, 1)])
    rr = int(r * 1.05 / m) + 1
    ya, yb, xa, xb = max(0, py - rr), min(H, py + rr + 1), max(0, px - rr), min(W, px + rr + 1)
    sub = (yy[ya:yb, xa:xb] - py) ** 2 + (xx[ya:yb, xa:xb] - px) ** 2 <= (r * 0.95 / m) ** 2
    D[ya:yb, xa:xb][sub] = 0
os.makedirs(os.path.join(HERE, 'trees'), exist_ok=True)
json.dump(crowns, open(os.path.join(HERE, 'trees', 'crowns.json'), 'w'), separators=(',', ':'))
print('crowns:', len(crowns), '· green share %.1f%%' % (keep.mean() * 100), '· mean radius %.1f m' % (sum(c[2] for c in crowns) / max(1, len(crowns))))
# a picture of what was found, for looking (not kept in the repo)
if len(sys.argv) > 6:
    vis = im[:, :, ::-1].astype(np.uint8).copy()
    for x, z, r in crowns: cv2.circle(vis, (int((x - x0) / mx), int((z - z0) / mz)), max(1, int(r / m)), (0, 255, 255), 1)
    cv2.imwrite(sys.argv[6], vis)
