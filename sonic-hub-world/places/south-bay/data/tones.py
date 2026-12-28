#!/usr/bin/env python3
"""How light each piece of paving is, read off the aerial picture of the U.S. Geological Survey (NAIP 2022, public domain, 0.6 m a point): every strip of a street, every crossing's middle, every car park, every
service way. A street laid last year is dark, one of thirty years is pale, a car park sealed again is nearly black, a crossing may be of concrete: the picture knows which.
   · a piece's tone is the commonest one in it (the peak of its histogram: cars, paint and the shade of trees are to its sides), taken as light, over that of clean concrete in the same picture (CONCRETE: the median of
     the 3520 concrete areas the map has); a piece whose peak is a small share of it, or as dark as shade is, takes its neighbours'
   · what is written is a share, in hundredths, of the asphalt's own tone (engine/world/asphalt.js TONE): SCALE sets the two so that a street stands to the walk beside it on the screen as it does in the picture
     (Hawthorne Boulevard: 0.44 in the aerial picture, 0.46–0.49 in his of 30/8/2015, IMG_0922 and 0936)
   · 2015 and 2019 to 2021 wear the tones of 2022: which street was laid anew in between is not known
     python3 tones.py read <…>/world        in the folder that keeps the pictures (kerbs.py's): tones_seen.json.gz
And, into the tiles after the bake, last of all:   python3 tones.py ../world"""
import collections, gzip, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SEEN = os.path.join(HERE, 'tones_seen.json.gz')
S, T, CONCRETE, SCALE, LO, HI = 1667, 500.0, 0.444, 1.96, 45, 200
KINDS = 'koar'


def pieces(t):
    """→ (list, index, outline in metres of the tile, a line along it) of what is paved in a tile"""
    for q, o in enumerate(t.get('k', [])):
        if o[0] > 1: continue
        x = z = 0; A = []; B = []
        for i in range(1, len(o) - 3, 4):
            x += o[i]; z += o[i + 1]; A.append((x / 100, z / 100)); B.append(((x + o[i + 2]) / 100, (z + o[i + 3]) / 100))
        yield 'k', q, A + B[::-1], [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(A, B)]
    for q, o in enumerate(t.get('o', [])):
        P = [(o[i] / 10, o[i + 1] / 10) for i in range(1, len(o) - 1, 2)]; yield 'o', q, P, None
    for q, o in enumerate(t.get('a', [])):
        if o[0] & 15: continue
        P = [(o[i] / 10, o[i + 1] / 10) for i in range(1, len(o) - 1, 2)]; yield 'a', q, P, None
    for q, o in enumerate(t.get('r', [])):
        if o[1] > 2: continue
        L = [(o[i] / 10, o[i + 1] / 10) for i in range(2, len(o) - 1, 2)]; w = o[0] / 10; A = []; B = []
        for i, p in enumerate(L):
            a, b = L[max(0, i - 1)], L[min(len(L) - 1, i + 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1; A.append((p[0] - dz / l * w, p[1] + dx / l * w)); B.append((p[0] + dz / l * w, p[1] - dx / l * w))
        yield 'r', q, A + B[::-1], L


def read(world):
    import numpy as np, cv2
    K, rows, n = S / T, [], collections.Counter()
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        t = json.load(open(os.path.join(world, 'tiles', f))); i, j = t['i'], t['j']; pic = 'n_%d_%d.jpg' % (i, j)
        if not os.path.exists(pic): n['no picture'] += 1; continue
        a = cv2.GaussianBlur(cv2.imread(pic), (0, 0), 0.8).astype(np.float32).mean(2)
        for kind, q, P, L in pieces(t):
            p = np.array(P) * K; x0, y0 = np.maximum(0, np.floor(p.min(0)).astype(int) - 1); x1, y1 = np.minimum(S, np.ceil(p.max(0)).astype(int) + 1)
            if x1 - x0 < 3 or y1 - y0 < 3: n['off the picture'] += 1; continue
            m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [(p - [x0, y0]).round().astype(np.int32)], 1); e = cv2.erode(m, np.ones((5, 5), np.uint8)); m = e if e.sum() > 40 else m
            v = a[y0:y1, x0:x1][m > 0]
            if len(v) < 30: n['too small'] += 1; continue
            h = np.convolve(np.histogram(v, bins=np.arange(60, 232, 2))[0], [.05, .1, .2, .3, .2, .1, .05], 'same'); k = int(np.argmax(h))
            if kind == 'a':                                                              # a car park is full of cars, most of them white or silver: its asphalt is the darkest tone that many of its points share (over the shade's)
                up = [q for q in range(13, len(h) - 1) if h[q] >= h[q - 1] and h[q] > h[q + 1] and h[q] > 0.42 * h[k]]; k = up[0] if up else k
            k = 60 + 2 * k + 1; near = v[np.abs(v - k) < 7]; share = len(near) / len(v)
            c = np.argwhere(m > 0).mean(0); at = min(L, key=lambda s: math.hypot(s[0] * K - x0 - c[1], s[1] * K - y0 - c[0])) if L else min(((x, y) for y, x in np.argwhere(m > 0)[::max(1, int(m.sum()) // 400)]), key=lambda s: math.hypot(s[0] - c[1], s[1] - c[0]))
            at = at if L else ((at[0] + x0) / K, (at[1] + y0) / K)
            if share < (0.14 if kind == 'a' else 0.28) or k < 86: n['no clear peak'] += 1; continue
            rows.append([KINDS.index(kind), round(i * T + at[0], 1), round(j * T + at[1], 1), int(round(float(np.median(near)))), int(m.sum() / K / K)]); n[kind] += 1
    J = {'note': 'how light each piece of paving is in the aerial picture (NAIP 2022, U.S. Geological Survey, public domain), read by tones.py: [kind (%s), x, z (m of the world), tone (0-255), m²]' % KINDS, 'rows': rows}
    with gzip.GzipFile(SEEN, 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':'), ensure_ascii=False).encode())
    print(dict(n), len(rows), 'rows')


def inside(x, z, P):
    c = False
    for i in range(len(P)):
        (x0, z0), (x1, z1) = P[i - 1], P[i]
        if (z0 > z) != (z1 > z) and x < (x1 - x0) * (z - z0) / (z1 - z0) + x0: c = not c
    return c


def write(world):
    G, C = collections.defaultdict(list), 40.0
    for r in json.load(gzip.open(SEEN))['rows']: G[(int(r[1] // C), int(r[2] // C))].append(r)
    share = lambda tone: max(LO, min(HI, round(100 * SCALE * (tone / 255) ** 2.2 / CONCRETE)))
    n, all_, size = collections.Counter(), [], {}
    for f in sorted(os.listdir(os.path.join(world, 'tiles'))):
        p = os.path.join(world, 'tiles', f); old = open(p).read(); t = json.loads(old); i, j = t['i'], t['j']; t.pop('tn', None); out = {}
        for kind, q, P, L in pieces(t):
            kn = KINDS.index(kind); P = [(x + i * T, z + j * T) for x, z in P]; xs, zs = [s[0] for s in P], [s[1] for s in P]
            near = [r for a in range(int(min(xs) // C) - 1, int(max(xs) // C) + 2) for b in range(int(min(zs) // C) - 1, int(max(zs) // C) + 2) for r in G.get((a, b), ())]
            on = [r for r in near if r[0] == kn and inside(r[1], r[2], P)]
            if on: v = sum(r[3] * (r[4] + 1) for r in on) / sum(r[4] + 1 for r in on); n[kind] += 1
            else:                                                                            # its neighbours': of its own kind first, a street for whatever is small
                cx, cz = sum(xs) / len(xs), sum(zs) / len(zs); near = [r for r in near if r[0] == kn] or [r for r in near if r[0] == 0]
                if not near: n[kind + ' none'] += 1; continue
                w = [1 / (4 + math.hypot(r[1] - cx, r[2] - cz)) ** 2 for r in near]; v = sum(a * r[3] for a, r in zip(w, near)) / sum(w); n[kind + ' by its neighbours'] += 1
            s = share(v); out.setdefault(kind, [0] * len(t[kind]))[q] = s
            if kind == 'k': all_.append(s)
        if out: t['tn'] = out
        head = ('v', 'i', 'j', 'g'); body = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[(i, j)] = len(body)      # (as world.py writes it)
        if body != old: open(p, 'w').write(body)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':'))
    all_.sort(); print(dict(n)); print('streets: a tenth under %d, half under %d, a tenth over %d (hundredths of the asphalt\'s tone)' % tuple(all_[int(len(all_) * k)] for k in (.1, .5, .9)))


if __name__ == '__main__': read(sys.argv[2]) if sys.argv[1] == 'read' else write(sys.argv[1])
