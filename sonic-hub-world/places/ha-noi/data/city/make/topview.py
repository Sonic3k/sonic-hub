"""python3 topview.py x0,z0,x1,z1 out.jpg [scale] : what the scripts hold there, from straight above: ways, houses (grey ones never show from a street), water, green, and the map's own names"""
import sys, pickle, numpy as np, cv2; sys.path.insert(0, '.'); from frame import *; import base as B
x0, z0, x1, z1 = map(float, sys.argv[1].split(',')); s = float(sys.argv[3]) if len(sys.argv) > 3 else 4.; W, H = int((x1 - x0) * s), int((z1 - z0) * s); im = np.full((H, W, 3), 235, np.uint8); P = lambda a: np.round((np.asarray(a, float).reshape(-1, 2) - [x0, z0]) * s).astype(np.int32)
O = pickle.load(open('../out/lots.pkl', 'rb')); F = pickle.load(open('../out/fronts.pkl', 'rb')); seen = np.load('../out/seen.npy'); W_, N, R = B.ways(); inb = lambda p, m=40: p[:, 0].max() > x0 - m and p[:, 0].min() < x1 + m and p[:, 1].max() > z0 - m and p[:, 1].min() < z1 + m; names = []
for e in W_.values():
    t = e.get('tags', {}); g = e.get('geometry') or []
    if len(g) < 2: continue
    if not (t.get('name') or t.get('leisure') or t.get('landuse') or t.get('natural') or t.get('amenity')): continue
    p = B.line(e)
    if not inb(p): continue
    c = (230, 190, 140) if t.get('natural') == 'water' or t.get('landuse') == 'basin' else (160, 220, 170) if t.get('leisure') in ('park', 'garden', 'pitch') or t.get('landuse') in ('grass', 'forest', 'recreation_ground') else (205, 215, 235) if t.get('amenity') in ('school', 'university', 'college', 'hospital') or t.get('landuse') in ('military', 'residential', 'commercial', 'construction', 'retail') else None
    if 'highway' in t: continue
    if len(p) > 3 and np.allclose(p[0], p[-1]):
        if c: cv2.fillPoly(im, [P(p)], c)
        cv2.polylines(im, [P(p)], True, (90, 90, 200), 1, cv2.LINE_AA)
        if t.get('name') or t.get('landuse') or t.get('leisure'): names.append((p.mean(0), t.get('name', '') or t.get('landuse') or t.get('leisure')))
for w in F['ways']:
    if inb(w['p']): cv2.polylines(im, [P(w['p'])], False, {'big': (70, 70, 70), 'mid': (90, 90, 90), 'small': (120, 120, 120), 'alley': (170, 150, 150)}[w['kind']], max(1, int(s * {'big': 9, 'mid': 7, 'small': 5, 'alley': 2}[w['kind']])), cv2.LINE_AA)
for i, p in enumerate(O['P']):
    if not (x0 - 60 < p[0][0] < x1 + 60 and z0 - 60 < p[0][1] < z1 + 60): continue
    h = O['H'][i]; c = (175, 175, 175) if not seen[i] else tuple(int(v) for v in cv2.applyColorMap(np.array([[min(255, int(h * 9))]], np.uint8), cv2.COLORMAP_AUTUMN)[0, 0]); cv2.fillPoly(im, [P(p)], c, cv2.LINE_AA); cv2.polylines(im, [P(p)], True, (60, 60, 60), 1, cv2.LINE_AA)
from PIL import Image, ImageDraw, ImageFont
pi = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(pi); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
for c, n in names:
    x, y = P(c)[0]
    if 0 < x < W and 0 < y < H: d.text((x, y), n[:34], fill=(160, 0, 120), font=f, anchor='mm')
for q in range(int(np.ceil(x0 / 100)) * 100, int(x1), 100): d.text(((q - x0) * s, 2), str(q), fill=(0, 0, 0), font=f)
for q in range(int(np.ceil(z0 / 100)) * 100, int(z1), 100): d.text((2, (q - z0) * s), str(q), fill=(0, 0, 0), font=f)
pi.save(sys.argv[2], quality=88)
