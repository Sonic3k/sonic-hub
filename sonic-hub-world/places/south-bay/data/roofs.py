#!/usr/bin/env python3
"""What colour each roof is, read off the aerial picture of the U.S. Geological Survey (NAIP 2022, public domain, 0.6 m a point): every building the map has. Red tiles, grey shingles, white sheet over a flat roof: the picture knows
which; until 29/12/2026 a roof whose colour neither the map nor a look from the street gave had one by its kind, drawn from three or four.
   · a building's points in the picture: its outline drawn in by EDGE_M, moved LEAN × its height to the west (what stands up leans so in that picture); without what is green or in the shade (a tree over it, its own north slope)
   · a flat roof's colour is the commonest of them; a pitched one's that of its lit slopes, the brighter half. The two are told apart by the picture alone (how far apart its light and its dark are), not by the shape the world gives it
   · on the screen a roof stands to a walk as it does in the picture: a share of clean concrete's light there (tones.py CONCRETE), GAIN times that is what it is painted; the picture's own tint is taken off by the middle colour of its
     concrete (WHITE)
     python3 roofs.py read <…>/world        in the folder that keeps the pictures (tones.py's): roofs_seen.json.gz
frontage.py takes them at the bake: after a row of its own (a look from the street) and after the map's word, before its guess. A roof of red tiles is a pitched one."""
import collections, gzip, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SEEN = os.path.join(HERE, 'roofs_seen.json.gz')
S, T, CONCRETE, LEAN, EDGE_M, GAIN, LEAST = 1667, 500.0, 0.444, 0.24, 1.0, 0.5, 14        # (GAIN: a walk's concrete is painted 0.5 of white here; LEAST: points)
LIT, HAZE, CHROMA, RIM = 0.88, 0.02, 1.9, 4.0        # (a slope that faces the sun is lighter in the picture than it would be lying flat · the light of the air itself between the ground and the aircraft · … which pales every colour: by the 40 roofs of
                                           # red tiles seen from the street too, #a5523a to #b5694c there, #bd9581 in the picture)


def centre(P):
    a = x = z = 0.0
    for (x0, z0), (x1, z1) in zip(P, P[1:] + P[:1]): c = x0 * z1 - x1 * z0; a += c; x += (x0 + x1) * c; z += (z0 + z1) * c
    if abs(a) < 1e-6: return sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P), 0.0
    return x / (3 * a), z / (3 * a), abs(a) / 2


def read(world):
    import numpy as np, cv2
    K = S / T; rows = []; n = collections.Counter(); conc = []
    lin = lambda v: np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    tiles = [json.load(open(os.path.join(world, 'tiles', f))) for f in sorted(os.listdir(os.path.join(world, 'tiles')))]
    pic = {}
    def picture(i, j):
        if (i, j) not in pic:
            if len(pic) > 6: pic.pop(next(iter(pic)))
            f = 'n_%d_%d.jpg' % (i, j); pic[(i, j)] = cv2.imread(f) if os.path.exists(f) else None
        return pic[(i, j)]
    def points(P, i, j, dx, edge, to=None):
        """the picture's points inside an outline (metres of the tile), its edge left out — or, with `to`, those from `edge` to `to` metres inside it"""
        a = picture(i, j)
        if a is None: return None
        p = (np.array(P) + [dx, 0]) * K; x0, y0 = np.maximum(0, np.floor(p.min(0)).astype(int)); x1, y1 = np.minimum(S, np.ceil(p.max(0)).astype(int) + 1)
        if x1 - x0 < 3 or y1 - y0 < 3: return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [(p - [x0, y0]).round().astype(np.int32)], 1)
        inner = lambda d: cv2.erode(np.pad(m, 1), np.ones((2 * int(round(d * K)) + 1,) * 2, np.uint8))[1:-1, 1:-1] if d else m
        e = inner(edge)
        if to is not None: e = e & (1 - inner(to))
        elif e.sum() < 3 * LEAST and edge < 2: e = cv2.erode(np.pad(m, 1), np.ones((3, 3), np.uint8))[1:-1, 1:-1]
        return a[y0:y1, x0:x1][e > 0][:, ::-1].astype(np.float32)
    def colour(v, n, least=0.5):
        """the roof's own colour among its points and whether that is of red clay tiles, or None"""
        q = v * bal; r, g, bl = q[:, 0], q[:, 1], q[:, 2]; L = 0.2126 * r + 0.7152 * g + 0.0722 * bl; ok = ~((g > r * 1.03) & (g > bl * 1.06)) & (L > 62)
        if ok.sum() < LEAST or ok.mean() < 0.25: return None
        clay = ok & (r > 1.09 * g) & (r > 1.14 * bl) & (r - g > 1.15 * (g - bl)); share = clay.sum() / ok.sum(); red = share > least       # (red tiles: much redder than green, and hardly greener than blue; tan and brown shingles fall as far from green to blue)
        if red: ok = clay
        q, L = q[ok], L[ok]; h = np.convolve(np.histogram(L, bins=np.arange(60, 256, 4))[0], [.25, .5, .25], 'same'); k = 62 + 4 * int(np.argmax(h)); near = np.abs(L - k) < 9
        if near.mean() > 0.55: c = np.median(q[near], 0); f = 1.0; n['of one light'] += 1
        else: c = np.median(q[L >= np.percentile(L, 55)], 0); f = LIT; n['by its lit side'] += 1
        A = np.maximum(lin(c / 255) - HAZE, 0.004) / (CONCRETE - HAZE) * GAIN * f; Y = float(A @ [0.2126, 0.7152, 0.0722])         # its light, and its colour with the haze's veil taken off
        if red: A = (Y + (A - Y) * CHROMA) * 0.35 + CLAY * Y * 0.65; A *= 0.72; n['of red tiles'] += 1
        else: A = Y + (A - Y) * (1.35 if A[0] >= A[2] else 0.55 + (CHROMA - 0.55) * min(1.0, max(0.0, A[2] / max(A[0], 0.01) - 1.6)))   # (a grey roof is a little blue in the picture, by the sky's light: half of that taken off; only what is blue indeed is made so)
        A = np.clip(A, 0.012, 0.78); s = np.where(A <= 0.0031308, A * 12.92, 1.055 * A ** (1 / 2.4) - 0.055); q = (s * 255).round().astype(int); return int(q[0]) << 16 | int(q[1]) << 8 | int(q[2]), bool(red), share
    for t in tiles:                                                                       # the picture's white: the middle colour of the map's concrete
        for a in t.get('a', []):
            if a[0] & 15 != 2: continue
            v = points([(a[k] / 10, a[k + 1] / 10) for k in range(1, len(a) - 1, 2)], t['i'], t['j'], 0.0, 1.0)
            if v is not None and len(v) > 60: conc.append(np.median(v, 0))
    CLAY = np.array([0.46, 0.141, 0.072]) / 0.204                                          # (the colour of clay tiles, #b5694c, at the light of one)
    white = np.median(np.array(conc), 0); bal = white.mean() / white; print('concrete in the picture', white.round(), 'of', len(conc))
    for t in tiles:
        for b in t.get('b', []):
            P = [(b[k] / 10, b[k + 1] / 10) for k in range(2, len(b) - 1, 2)]
            if len(P) < 3: continue
            cx, cz, area = centre(P); dx = -LEAN * b[0] / 10; v = points(P, t['i'], t['j'], dx, EDGE_M)
            if v is None or len(v) < 3 * LEAST: n['no picture, or too small'] += 1; continue
            c = colour(v, n)
            if c is None: n['under a tree or in the shade'] += 1; continue
            row = [round(t['i'] * T + cx, 1), round(t['j'] * T + cz, 1), int(round(area)), '%06x' % c[0]] + ([1] if c[1] else [])
            if area > 180 and not c[1]:                                               # red tiles round a flat middle: the rim by itself
                rim, mid = points(P, t['i'], t['j'], dx, 0.6, RIM), points(P, t['i'], t['j'], dx, RIM + 1.0)
                if len(rim) > 40 and len(mid) > 60:
                    a_, b_ = colour(rim, collections.Counter(), 0.3), colour(mid, collections.Counter())
                    if a_ and b_ and a_[1] and b_[2] < 0.12: row.append('%06x' % a_[0]); n['of red tiles round a flat middle'] += 1
            rows.append(row)
    J = {'note': "the colour of each building's roof in the aerial picture (NAIP 2022, U.S. Geological Survey, public domain), read by roofs.py: [x, z of its outline's middle (m of the world), its outline's m², the colour it is painted, 1 where it is of red tiles or, where these go round a flat middle, their colour]", 'rows': rows}
    with gzip.GzipFile(SEEN, 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':'), ensure_ascii=False).encode())
    print(dict(n), len(rows), 'roofs')


class Seen:
    """the rows, looked up by a building's middle"""
    def __init__(self):
        self.G = collections.defaultdict(list)
        if os.path.exists(SEEN):
            for x, z, a, c, *t in json.load(gzip.open(SEEN))['rows']: self.G[(int(x // 10), int(z // 10))].append((x, z, a, int(c, 16), bool(t and t[0] == 1), int(t[0], 16) if t and t[0] != 1 else None))
    def at(self, x, z, area):
        """→ (its colour, whether it is of red tiles, the colour of its rim of red tiles or None) or None"""
        best = None
        for i in range(int(x // 10) - 1, int(x // 10) + 2):
            for j in range(int(z // 10) - 1, int(z // 10) + 2):
                for q in self.G.get((i, j), ()):
                    d = math.hypot(q[0] - x, q[1] - z)
                    if d < 3.0 and (area is None or 0.5 < (q[2] + 1) / (area + 1) < 2.0) and (best is None or d < best[0]): best = (d, q[3:])
        return best[1] if best else None


if __name__ == '__main__': read(sys.argv[2])
