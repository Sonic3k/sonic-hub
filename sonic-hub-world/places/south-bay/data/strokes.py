#!/usr/bin/env python3
"""How each white lane line beside his drives is painted, to the half metre: where it is solid, where it is broken and at which metre its strokes stand, where there is none. The bake paints by a rule (solid so many metres before a light, broken
elsewhere, nothing from a crossing's first corner to its last); the road does not keep to it: a line runs solid some fourteen metres to a side street and on again behind it, or goes through past a street on the other side. The aerial picture of
2022 (NAIP, U.S. Geological Survey, public domain, 0.6 m a point) shows it: a line four inches wide is a fifth lighter than the asphalt beside it.
     python3 strokes.py read <…>/world        in the folder that keeps the pictures (n_<i>_<j>.jpg, tones.py's), on tiles whose lines are laid (after lines.py): strokes_seen.json.gz
     python3 strokes.py ../world              into the tiles
   · the baked lines that run on from one another, at a joint or over a crossing, are one line (LINK); each is followed on the picture within 0.75 m to either side, and 45 m past its ends
   · lighter than half of what paint is there, for six metres and more: solid; for a stroke's length and again 7.3 m on (24 ft: two strokes at least): broken; else none. Where cars, shade or worn paint hide it, what the bake had stays
   · a baked line of which the picture shows nothing for more than NONE metres lies beside the painted one by more than that reach, or is worn off: it stays too
   · what is found and is yellow is another line; none goes on over a crosswalk into the crossing
   · over a crossing only what hangs together with the line before it or behind it counts (a crosswalk's bars are as long as a stroke)"""
import collections, gzip, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); SEEN = os.path.join(HERE, 'strokes_seen.json.gz')
import lines as LN
S, T, WHITE, STEP = 1667, 500.0, (1, 2, 5), 0.5
OFF, BESIDE, REACH, LINK, PERIOD, NONE = np.arange(-0.75, 0.76, 0.15), 1.05, 45.0, 72.0, 7.32, 26.0


def gather(world):
    """the white lines beside his drives, on the ground"""
    tiles = LN.tiles_of(world); near = LN.beside_drives(world); L = []
    for key, t in tiles.items():
        ox, oz = key[0] * T, key[1] * T
        for n, l in enumerate(t.get('m', [])):
            if l[0] not in WHITE or l[1] >= 25 or len(l) < 6: continue
            P = [(ox + l[q] / 100, oz + l[q + 1] / 100) for q in range(2, len(l) - 1, 2)]; P = [p for i, p in enumerate(P) if i == 0 or math.dist(p, P[i - 1]) > 0.02]
            if len(P) < 2 or sum(math.dist(a, b) for a, b in zip(P, P[1:])) < 3 or not any(near(*p) for p in (P[0], P[len(P) // 2], P[-1])): continue
            L.append(LN.Line(key, n, l[0], l[1], P))
    return tiles, L


def chains(L):
    """the lines that run on from one another → [[(line, 1 if as drawn), …], …]"""
    G, C, E = collections.defaultdict(list), 25.0, []
    for i, s in enumerate(L):
        for e in (0, 1): p, d = s.end(e); E.append((i, e, p, d)); G[(int(p[0] // C), int(p[1] // C))].append((i, e, p, d))
    cand = []
    for i, e, p, d in E:
        for a in range(-3, 4):
            for b in range(-3, 4):
                for j, f, q, g in G.get((int(p[0] // C) + a, int(p[1] // C) + b), ()):
                    if (j, f) <= (i, e) or j == i or d[0] * g[0] + d[1] * g[1] > -0.975: continue
                    u, v = (q[0] - p[0]) * d[0] + (q[1] - p[1]) * d[1], (q[1] - p[1]) * d[0] - (q[0] - p[0]) * d[1]
                    if -1.6 < u < LINK and abs(v) < min(1.7, 0.7 + 0.03 * max(0.0, u)): cand.append((abs(v) + 0.03 * abs(u), i, e, j, f))
    for _, i, e, j, f in sorted(cand):
        if L[i].next[e] is None and L[j].next[f] is None: L[i].next[e] = (j, f); L[j].next[f] = (i, e)
    done, out = set(), []
    for i in range(len(L)):
        if i in done: continue
        a, e, met = i, 0, {i}
        while L[a].next[e] is not None and L[a].next[e][0] not in met: a, f = L[a].next[e]; e = 1 - f; met.add(a)
        b, o, seq = a, 1 - e, []
        while True:
            seq.append((b, o)); done.add(b); n = L[b].next[o]
            if n is None or n[0] in done: break
            b, o = n[0], 1 - n[1]
        out.append(seq)
    return out


def path(L, seq):
    """a chain as one line, a point every STEP metres → its points, and which baked line each lies on (−1: over a crossing, −2: past its end)"""
    P, W = [], []
    for i, o in seq: q = L[i].P if o else L[i].P[::-1]; P += q; W += [i] * len(q)
    p0, d0 = L[seq[0][0]].end(0 if seq[0][1] else 1); p1, d1 = L[seq[-1][0]].end(1 if seq[-1][1] else 0)
    P = [(p0[0] + d0[0] * REACH, p0[1] + d0[1] * REACH)] + P + [(p1[0] + d1[0] * REACH, p1[1] + d1[1] * REACH)]; W = [-2] + W + [-2]
    s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; q = np.arange(0, s[-1], STEP); X, Z = np.interp(q, s, [p[0] for p in P]), np.interp(q, s, [p[1] for p in P])
    k = np.clip(np.searchsorted(s, q, side='right') - 1, 0, len(P) - 2); w = np.array([W[a] if W[a] == W[a + 1] and W[a] >= 0 else (-2 if a == 0 or a == len(P) - 2 else -1) for a in k])
    return smooth(X, 9), smooth(Z, 9), w


def smooth(v, n):
    if len(v) <= 2 * n: return v
    K = np.hanning(n + 2)[1:-1]; K /= K.sum(); return np.convolve(np.r_[2 * v[0] - v[n // 2:0:-1], v, 2 * v[-1] - v[-2:-n // 2 - 1:-1]], K, 'valid')


PIC = collections.OrderedDict()
def air(x, z, hue=0):
    """the picture's light at points of the world (hue = 1: how much redder than blue it is, which yellow paint is)"""
    import cv2
    out = np.full(x.shape, np.nan, np.float32); I, J = np.floor(x / T).astype(int), np.floor(z / T).astype(int)
    for i, j in set(zip(I.ravel().tolist(), J.ravel().tolist())):
        if (i, j) not in PIC:
            f = 'n_%d_%d.jpg' % (i, j); a = cv2.imread(f).astype(np.float32) if os.path.exists(f) else None; PIC[(i, j)] = None if a is None else (a.mean(2), a[:, :, 2] - a[:, :, 0])
            while len(PIC) > 24: PIC.popitem(last=False)
        p = PIC[(i, j)]
        if p is None: continue
        p = p[hue]; m = (I == i) & (J == j); u, v = np.clip((x[m] - i * T) * S / T - 0.5, 0, S - 1.001), np.clip((z[m] - j * T) * S / T - 0.5, 0, S - 1.001); a, b = u.astype(int), v.astype(int); fu, fv = u - a, v - b; c, d = np.minimum(a + 1, S - 1), np.minimum(b + 1, S - 1)
        out[m] = (p[b, a] * (1 - fu) + p[b, c] * fu) * (1 - fv) + (p[d, a] * (1 - fu) + p[d, c] * fu) * fv
    return out


def look(X, Z):
    """how much lighter than what is beside it the ground is along a line, on its best course within reach → that, how far aside the course lies, where cars or shade hide it"""
    dx, dz = np.gradient(X), np.gradient(Z); l = np.hypot(dx, dz) + 1e-9; nx, nz = -dz / l, dx / l; g = lambda o: air(X + nx * o, Z + nz * o); n, m, h = len(X), 60, len(OFF)
    mid, lo, hi = (np.array([g(o + b) for o in OFF]) for b in (0, -BESIDE, BESIDE)); base = (lo + hi) / 2; b0 = np.pad(np.nanmedian(base, 0), m, mode='edge'); tone = np.nanmedian(np.lib.stride_tricks.sliding_window_view(b0, 2 * m + 1), 1)      # (the asphalt hereabouts, 30 m each way)
    bl, bh = np.abs(lo - tone) > 20, np.abs(hi - tone) > 20; blind = (bl & bh) | np.isnan(mid); R = np.nan_to_num(mid - np.where(bl & ~bh, hi, np.where(bh & ~bl, lo, base))); R = np.array([np.convolve(r, [.25, .5, .25], 'same') for r in R])
    V = np.where(blind, 0, np.clip(R, -4, 26)) - 0.6 * np.abs(OFF)[:, None]; A = 6.0 * np.abs(np.subtract.outer(np.arange(h), np.arange(h))); D, B = V[:, 0].copy(), np.zeros(V.shape, np.int16); a = np.arange(h)
    for i in range(1, n): q = D[:, None] - A; B[:, i] = q.argmax(0); D = q[B[:, i], a] + V[:, i]
    c = np.zeros(n, int); c[-1] = D.argmax()
    for i in range(n - 1, 0, -1): c[i - 1] = B[c[i], i]
    a = np.arange(n); o = OFF[c]; y = lambda b: air(X + nx * (o + b), Z + nz * (o + b), 1); yellow = np.convolve(np.nan_to_num(y(0) - (y(-BESIDE) + y(BESIDE)) / 2), np.ones(9) / 9, 'same')
    return R[c, a], o, blind[c, a], yellow


def bars(tiles):
    """the crosswalks' lines and the limit lines, by squares of 10 m"""
    G = collections.defaultdict(list)
    for (i, j), t in tiles.items():
        for l in t.get('m', []):
            if l[1] < 25: continue
            P = [(i * T + l[q] / 100, j * T + l[q + 1] / 100) for q in range(2, len(l) - 1, 2)]
            for a, b in zip(P, P[1:]):
                n = max(1, int(math.dist(a, b) / 5))
                for c in {(int((a[0] + (b[0] - a[0]) * k / n) // 10), int((a[1] + (b[1] - a[1]) * k / n) // 10)) for k in range(n + 1)}: G[c].append((a, b))
    return G


def met(X, Z, G):
    """at which points of a line it goes over one of them"""
    out = np.zeros(len(X), bool)
    for i in range(len(X) - 1):
        p, q = (X[i], Z[i]), (X[i + 1], Z[i + 1]); r = (q[0] - p[0], q[1] - p[1])
        for a, b in {*G.get((int(p[0] // 10), int(p[1] // 10)), ()), *G.get((int(q[0] // 10), int(q[1] // 10)), ())}:
            s = (b[0] - a[0], b[1] - a[1]); d = r[0] * s[1] - r[1] * s[0]
            if abs(d) < 1e-9: continue
            u, v = ((a[0] - p[0]) * s[1] - (a[1] - p[1]) * s[0]) / d, ((a[0] - p[0]) * r[1] - (a[1] - p[1]) * r[0]) / d
            if 0 <= u < 1 and -0.05 <= v <= 1.05: out[i] = True
    return out


def runs(m): d = np.diff(np.r_[0, np.asarray(m).astype(int), 0]); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def tell(R, blind, w, yellow, bar):
    """for each half metre: 1 solid, 5 broken, 0 none, −1 not to be told; and where the strokes begin. yellow: how yellow what was found is; bar: is a crosswalk or a limit line there"""
    n, m = len(R), 120; r = np.pad(np.where(blind, np.nan, R), m, constant_values=np.nan); v = np.lib.stride_tricks.sliding_window_view(r, 2 * m + 1)[:, ::2]
    with np.errstate(all='ignore'):
        import warnings; warnings.simplefilter('ignore'); top = np.where(np.isfinite(v).sum(1) > 20, np.nan_to_num(np.nanpercentile(v, 80, axis=1)), 0)
    glare = R > np.maximum(40, 2.6 * top); blind = blind | (np.convolve(glare, np.ones(5), 'same') > 0)      # (a car's roof, a tree's edge in the sun: no paint is as light as that)
    R = np.where(yellow > 7, 0, R); on, faint, J, st = (R > np.maximum(6.0, 0.5 * top)) & ~blind, top < 7, [], []      # (a yellow line is another's)
    for a, b in runs(on):                                                      # (short interruptions belong to the run)
        if J and a - J[-1][1] <= 2: J[-1][1] = b
        else: J.append([a, b])
    kind = np.zeros(n, int)
    for a, b in J:
        l, q = (b - a) * STEP, R[a + 1:b - 1]
        if l >= 7: kind[a:b] = 1 if q.std() < 0.42 * q.mean() and (l >= 10 or (w[max(0, a - 24):b + 24] < 0).any()) else -1      # (even from end to end; a short one only by a crossing)
        elif 1.5 <= l < 5.5: st.append((a, b))
        elif l >= 5.5: kind[a:b] = -1
    for (a, b), (c, d) in zip(st, st[1:]):
        g = (c + d - a - b) / 2 * STEP; k = round(g / PERIOD)
        if 1 <= k <= (6 if (w[a:d] >= 0).all() else 3) and abs(g - PERIOD * k) < 0.8 + 0.25 * k and not (kind[b:c] == 1).any(): kind[a:d] = 5
    for a, b in runs(kind == 5):                                               # (three strokes and more, or two beside others: a pair alone may be anything)
        if (b - a) * STEP < 11 and not any(kind[i] > 0 for i in (max(0, a - 20), min(n - 1, b + 20))): kind[a:b] = -1
    kind[(blind | faint) & (kind == 0)] = -1
    for a, b in runs(w < 0):                                                   # (no lane line goes on over a crosswalk or a limit line into the crossing, nor from one crosswalk to the other)
        lo, hi = max(0, a - 6), min(n, b + 6); k = np.where(bar[lo:hi])[0] + lo
        if not len(k): continue
        c, d = k[0], k[-1] + 1
        if a == 0: c = 0
        elif b == n: d = n
        elif d - c < 14: c, d = (c, b) if (c + d) < (a + b) else (a, d)
        kind[c:d] = 0
    for a, b in runs(kind > 0):                                                # what stands alone over a crossing or past a line's end is not the line's
        if (w[a:b] < 0).all() and not ((b - a) * STEP >= 8 and (kind[a:b] == 1).all() and (w[max(0, a - 20):b + 20] >= 0).any()): kind[a:b] = 0      # (a solid piece that begins or ends within ten metres of where the baked line does is)
    for a, b in runs(kind <= 0):                                               # hidden, or short of a stroke, between two pieces of one kind on the open road: that kind
        p, q = (kind[a - 1] if a else 0), (kind[b] if b < n else 0)
        if p == q and p > 0 and (w[a:b] >= 0).all() and (kind[a:b] == -1).mean() > 0.4 and (b - a) * STEP < (14 if p == 1 else 40): kind[a:b] = p
    for a, b in runs((kind == 0) & (w >= 0)):                                  # (nothing at all for long: the line lies elsewhere, or is worn off)
        if (b - a) * STEP > NONE: kind[a:b] = -1
    return kind, [a for a, b in st]


def read(world):
    tiles, L = gather(world); rows, n, G = [], collections.Counter(), bars(tiles)
    for seq in chains(L):
        X, Z, w = path(L, seq); R, o, blind, yellow = look(X, Z); kind, st = tell(R, blind, w, yellow, met(X, Z, G)); was = np.array([L[i].kind if i >= 0 else 0 for i in w]); known = kind >= 0
        good = kind > 0; f = np.where(good, o, np.nan); idx = np.arange(len(o)); f = np.interp(idx, idx[good], o[good]) if good.sum() > 10 else 0 * o; f = np.clip(smooth(smooth(f, 41), 41), -0.6, 0.6)      # (how far aside the paint lies, eased: a line bends slowly)
        dx, dz = np.gradient(X), np.gradient(Z); l = np.hypot(dx, dz) + 1e-9; X, Z = X - dz / l * f, Z + dx / l * f
        K = [(int(kind[a]), a, b) for v in (1, 5, 0, -1) for a, b in runs(kind == v)]; K.sort(key=lambda q: q[1]); st = set(st)
        a0, b0 = min([a for v, a, b in K if v > 0] + [int(np.argmax(w >= 0))]), max([b for v, a, b in K if v > 0] + [len(w) - int(np.argmax(w[::-1] >= 0))])
        K = [(v, max(a, a0), min(b, b0)) for v, a, b in K if b > a0 and a < b0]
        for v, a, b in K: n[{1: 'solid', 5: 'broken', 0: 'none', -1: 'not to be told'}[v]] += (b - a) * STEP / 1000
        n['none, where the bake had one'] += ((kind == 0) & (was > 0)).sum() * STEP / 1000; n['paint, where the bake had none'] += ((kind > 0) & (was == 0)).sum() * STEP / 1000; n['solid for broken'] += ((kind == 1) & (was > 1)).sum() * STEP / 1000; n['broken for solid'] += ((kind == 5) & (was == 1)).sum() * STEP / 1000
        P = [(round(float(X[i]), 2), round(float(Z[i]), 2)) for i in range(a0, b0, 4)] + [(round(float(X[b0 - 1]), 2), round(float(Z[b0 - 1]), 2))]
        rows.append([int(np.median([L[i].wide for i, _ in seq])), [round(c * 100) for p in P for c in p], [[v, round((a - a0) * STEP, 1), round((b - a0) * STEP, 1)] for v, a, b in K]])
    J = {'note': 'how the white lane lines beside his drives are painted, read by strokes.py off the aerial picture (NAIP 2022, U.S. Geological Survey, public domain): [width in cm, its points (cm of the world: x, z, … every 2 m), [[1 solid, 5 broken, 0 none, -1 not to be told; from, to, metres along it], …]]', 'rows': rows}
    with gzip.GzipFile(SEEN, 'wb', mtime=0) as f: f.write(json.dumps(J, separators=(',', ':'), ensure_ascii=False).encode())
    print(len(L), 'lines of the bake,', len(rows), 'as they run on;', 'km:', {k: round(v, 1) for k, v in n.items()})


def lay(world):
    rows = json.load(gzip.open(SEEN))['rows']; tiles, L = gather(world); n = collections.Counter(); C = 1.0; G = {}
    for r, (wide, P, K) in enumerate(rows):                                      # where the picture told: a point every half metre
        P = np.array(P, float).reshape(-1, 2) / 100; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.arange(0, s[-1], 0.5); X, Z = np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1])
        for v, a, b in K:
            if v < 0: continue
            for i in range(int(a / 0.5), min(len(q), int(math.ceil(b / 0.5)))): G.setdefault((int(X[i] // C), int(Z[i] // C)), []).append((X[i], Z[i], r))
    told = lambda x, z: any(math.hypot(x - a, z - b) < 0.95 for u in (-1, 0, 1) for w in (-1, 0, 1) for a, b, _ in G.get((int(x // C) + u, int(z // C) + w), ()))
    gone, add = collections.defaultdict(set), []
    for l in L:                                                                  # a baked line stays where the picture did not tell
        s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(l.P, l.P[1:])])]; q = np.r_[np.arange(0, s[-1], 0.5), s[-1]]; X, Z = np.interp(q, s, [p[0] for p in l.P]), np.interp(q, s, [p[1] for p in l.P]); keep = np.array([not told(x, z) for x, z in zip(X, Z)])
        if keep.all(): continue
        gone[l.key].add(l.n); n['lines painted anew'] += 1
        for a, b in runs(keep):
            if (b - a) * 0.5 >= 2: add.append((l.kind, l.wide, [(X[i], Z[i]) for i in sorted({a, *range(a, b, 6), b - 1})])); n['pieces left as baked'] += 1
    for wide, P, K in rows:
        P = np.array(P, float).reshape(-1, 2) / 100; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        for v, a, b in K:
            if v > 0 and b - a >= 1.5: a, b = (a + 0.25, b - 0.25); q = np.r_[np.arange(a, b, 4.0), b]; add.append((v, wide, list(zip(np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1]))))); n['solid' if v == 1 else 'broken'] += 1
    for key, N in gone.items(): tiles[key]['m'] = [l for k, l in enumerate(tiles[key]['m']) if k not in N]
    add = apart(add, n)
    for kind, wide, P in add:                                                    # a line belongs to the squares it lies in: cut at their edges
        k0 = None; run = []
        def put(k, R):
            if k in tiles and len(R) > 1: tiles[k].setdefault('m', []).append([kind, wide] + [int(round((v - o * T) * 100)) for p in thin(R) for v, o in zip(p, k)])
        for i, p in enumerate(P):
            k = (int(p[0] // T), int(p[1] // T))
            if k0 is not None and k != k0: run.append(p); put(k0, run); run = [P[i - 1]] if False else []
            k0 = k; run.append(p)
        put(k0, run)
    size = {}
    for k, t in tiles.items():
        f = os.path.join(world, 'tiles', '%d_%d.json' % k); head = ('v', 'i', 'j', 'g'); body = json.dumps({**{q: t[q] for q in head if q in t}, **{q: t[q] for q in sorted(t) if q not in head}}, separators=(',', ':')); size[k] = len(body)      # (as world.py writes it)
        if body != open(f).read(): open(f, 'w').write(body)
    ix = json.load(open(os.path.join(world, 'index.json')))
    for q in ix['tiles']: q[2] = size.get((q[0], q[1]), q[2])
    json.dump(ix, open(os.path.join(world, 'index.json'), 'w'), separators=(',', ':')); print(dict(n))


def apart(add, n, WIDE=1.5):
    """two lane lines never run side by side nearer than a lane is wide: where the lines of two ways of the map overlap a little askew, the shorter one's piece goes"""
    G, out = {}, []
    for kind, wide, P in sorted(add, key=lambda l: -sum(math.dist(a, b) for a, b in zip(l[2], l[2][1:]))):
        s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; q = np.r_[np.arange(0, s[-1], 0.5), s[-1]]; X, Z = np.interp(q, s, [p[0] for p in P]), np.interp(q, s, [p[1] for p in P]); dx, dz = np.gradient(X), np.gradient(Z); l = np.hypot(dx, dz) + 1e-9; dx, dz = dx / l, dz / l; ok = np.ones(len(q), bool)
        for i in range(len(q)):
            for u in (-1, 0, 1):
                for w in (-1, 0, 1):
                    for a, b, da, db in G.get((int(X[i] // 2) + u, int(Z[i] // 2) + w), ()):
                        ex, ez = a - X[i], b - Z[i]
                        if abs(da * dx[i] + db * dz[i]) > 0.97 and abs(ex * dx[i] + ez * dz[i]) < 0.4 and abs(ex * dz[i] - ez * dx[i]) < WIDE: ok[i] = False
        for i in range(len(q)): G.setdefault((int(X[i] // 2), int(Z[i] // 2)), []).append((X[i], Z[i], dx[i], dz[i])) if ok[i] else None
        if ok.all(): out.append((kind, wide, P)); continue
        n['lines cut that ran beside another'] += 1; out += [(kind, wide, [(X[i], Z[i]) for i in sorted({a, *range(a, b, 6), b - 1})]) for a, b in runs(ok) if (b - a) * 0.5 >= 1.5]
    return out


def thin(P, e=0.02):
    """without the points a straight line does without"""
    if len(P) < 3: return P
    (ax, az), (bx, bz) = P[0], P[-1]; l = math.hypot(bx - ax, bz - az) or 1e-9; d = [abs((p[0] - ax) * (bz - az) - (p[1] - az) * (bx - ax)) / l for p in P]; k = max(range(len(P)), key=lambda i: d[i])
    return [P[0], P[-1]] if d[k] < e else thin(P[:k + 1], e)[:-1] + thin(P[k:], e)


if __name__ == '__main__': read(sys.argv[2]) if sys.argv[1] == 'read' else lay(sys.argv[1])
