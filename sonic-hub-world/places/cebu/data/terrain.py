"""The hills round Cebu IT Park, as seen from it: the ground's height on rings round the park's middle, from 150 m out to
25 km, from the Terrarium elevation tiles (Mapzen / AWS open data: SRTM and others, about 75 m a pixel at zoom 11).
Writes places/cebu/hills.json — heights above the park's own ground in metres, ring by ring — which the site draws as
the far hills behind the city (itpark.js, the rings from 1.1 km out) and his window looks out on (places/avida-cebu-t2,
all of them). site.py reads `height` from here for the ground under what his window sees. Run from this folder:

    python3 terrain.py
"""
import json, math, os, urllib.request
import numpy as np
from PIL import Image
from osmload import LAT0, LON0, KX, KZ

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'dem')
Z = 11
R_MAX = 25000.0
def tile_xy(lat, lon):
    n = 2 ** Z; return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
def _get(tx, ty):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, '%d_%d_%d.png' % (Z, tx, ty))
    if not os.path.exists(f):
        with urllib.request.urlopen('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png' % (Z, tx, ty), timeout=30) as r: open(f, 'wb').write(r.read())
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float64)
    return a[:, :, 0] * 256 + a[:, :, 1] + a[:, :, 2] / 256 - 32768
_x0, _y0 = tile_xy(LAT0 + R_MAX / KZ, LON0 - R_MAX / KX); _x1, _y1 = tile_xy(LAT0 - R_MAX / KZ, LON0 + R_MAX / KX)
TX = range(int(_x0), int(_x1) + 1); TY = range(int(_y0), int(_y1) + 1)
BIG = np.vstack([np.hstack([_get(tx, ty) for tx in TX]) for ty in TY])
def height_ll(lat, lon):
    """the ground's height above the sea (m), bilinear between the tiles' pixels"""
    x, y = tile_xy(lat, lon); px = (x - TX[0]) * 256 - 0.5; py = (y - TY[0]) * 256 - 0.5
    i, j = int(math.floor(px)), int(math.floor(py)); fx, fy = px - i, py - j
    i = max(0, min(BIG.shape[1] - 2, i)); j = max(0, min(BIG.shape[0] - 2, j))
    return BIG[j, i] * (1 - fx) * (1 - fy) + BIG[j, i + 1] * fx * (1 - fy) + BIG[j + 1, i] * (1 - fx) * fy + BIG[j + 1, i + 1] * fx * fy
H0 = height_ll(LAT0, LON0)
def height(x, z):
    """the ground's height above IT Park's own (m) at a point of the world (x east, z south of the park's middle); the sea at its level"""
    return max(height_ll(LAT0 - z / KZ, LON0 + x / KX) - H0, -H0)

RADII = [round(150 * (R_MAX / 150) ** (k / 59)) for k in range(60)]          # 150 m to 25 km, each ring some 9 % farther
STEP = 2                                                                       # degrees between the spokes

if __name__ == '__main__':
    rows = [[int(round(height(r * math.sin(math.radians(a)), -r * math.cos(math.radians(a))))) for a in range(0, 360, STEP)] for r in RADII]
    out = {'note': 'Heights (m) above Cebu IT Park\'s ground (%.0f m above the sea), on rings round its middle (radii in m) and spokes every %d° clockwise from north; the sea at its own level. Terrarium tiles, zoom %d (data/terrain.py).' % (H0, STEP, Z),
           'ground': round(H0), 'step': STEP, 'radii': RADII, 'h': rows}
    with open(os.path.join(os.path.dirname(HERE), 'hills.json'), 'w') as f: json.dump(out, f, separators=(',', ':'))
    hi = max((h, r, k * STEP) for r, row in zip(RADII, rows) for k, h in enumerate(row))
    print('ground %.0f m above the sea; the highest %d m above it, %d m off at %d°' % (H0, hi[0], hi[1], hi[2]))
