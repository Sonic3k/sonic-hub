#!/usr/bin/env python3
"""How high things really stand along the streets he drove: read off the county's laser survey of 2016 (U.S. Geological Survey, 3DEP, "CA_LosAngeles_2016", public domain: three points and more a square metre, good to a hand). Until 31/12/2026 a house
was as high as its highest point (the map's number), its roof's shape a guess by its kind, a tree as high as its crown was wide times a number, a palm as high as a rule said.
   · read <world> <folder>     <folder>: the survey cut into squares of 500 m (float32 x, z, height over the sea; uint8 class, return, returns, brightness), run where canopy.py's pictures are (needs cv2, scipy, skimage, shapely): laser_seen.json.gz
        buildings   the map's number (a piece of a building a row cuts: number@x,z) → its bodies, the largest first: [roof (frontage.py ROOFS: 0 flat 1 hipped 2 gabled), the walls' top (dm; a flat roof's with what stands up round its edge), its rise in
                    hundredths, 1 where its ridge runs across the longer side, the mean miss (cm), its area (m²)], and where there are several each one's outline (dm). An outline is cut, along its own two directions, where two roofs lie nearer to what the
                    laser saw than one by a fifth and more. Left out: where less than a third of the outline has anything over it (built since, gone since)
        crowns      [x, z, height, radius, foot of the crown (dm), 0 a tree | 1 a fan palm | 2 a feather palm]: what is no building, no wire and no pole, and green in the aerial picture of 2022 too (what was felled in between is left out)
   · homes <world> <folder> <table>   the homes whose roof came out level, read once more: a sloping one is the likelier (table: the frontage_table.csv.gz of that world)
   · lean <world> <folder> <table>    the buildings of which a piece had fallen away, a lean-to beside a gap, read once more (low)
   · walk <world> <folder> <table>    the ground he can walk beyond the drives' own strip (90 m), read since the same day: its squares, whole
   · since <folder>            after it, in the same place: `since`, the crowns canopy.py reads off the aerial picture of 2022 where the laser had nothing higher than a man: planted since, or low
   frontage.py takes the buildings (before the map's height and any guess; a row's own shape stays, its height does not), canopy.py the crowns."""
import collections, csv, glob, gzip, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); T, M = 500, 12
DT = [('x', 'f4'), ('z', 'f4'), ('y', 'f4'), ('c', 'u1'), ('r', 'u1'), ('n', 'u1'), ('i', 'u1')]


class Seen:
    """what the file says: at(id) → a building's row or None"""
    def __init__(self, f=os.path.join(HERE, 'laser_seen.json.gz')):
        self.J = json.loads(gzip.open(f).read()) if os.path.exists(f) else {'buildings': {}, 'crowns': []}; self.b = self.J['buildings']

    def at(self, id_, x=0.0, z=0.0): return self.b.get('%s@%d,%d' % (id_, round(x), round(z))) or self.b.get(str(id_))


# ── the survey, a square at a time ──
def ground(P, x0, z0, n, c=1.0):
    """how high the ground lies, a point a metre: the mean of the points the survey calls ground, spread over what hides it"""
    import cv2, numpy as np
    g = P[P['c'] == 2]; w = int(n / c); i, j = ((g['x'] - x0) / c).astype(int), ((g['z'] - z0) / c).astype(int); ok = (i >= 0) & (j >= 0) & (i < w) & (j < w)
    S, N = np.zeros((w, w)), np.zeros((w, w)); np.add.at(S, (j[ok], i[ok]), g['y'][ok]); np.add.at(N, (j[ok], i[ok]), 1.0); have = N > 0; out = np.where(have, S / np.maximum(N, 1), np.nan); G = np.where(have, out, 0.0); H = have.astype(float)
    for s in (1, 2, 4, 8, 16, 40, 100):
        a, b = cv2.GaussianBlur(G, (0, 0), s), cv2.GaussianBlur(H, (0, 0), s); out = np.where(np.isnan(out) & (b > 0.02), a / np.maximum(b, 1e-9), out)
    return np.where(np.isnan(out), np.nanmedian(out) if have.any() else 0.0, out)


def over(P, G, x0, z0, c=1.0):
    """each point's height over that ground"""
    import numpy as np
    u, v = np.clip((P['x'] - x0) / c - 0.5, 0, G.shape[1] - 1.001), np.clip((P['z'] - z0) / c - 0.5, 0, G.shape[0] - 1.001); i, j = u.astype(int), v.astype(int); a, b = u - i, v - j
    return P['y'] - ((G[j, i] * (1 - a) + G[j, i + 1] * a) * (1 - b) + (G[j + 1, i] * (1 - a) + G[j + 1, i + 1] * a) * b)


# ── a building: its outline cut where that says more than it costs, each body with the roof that fits it best — built the way the page builds one (engine/world/tilework.js roofOn: the rectangles an outline square in itself falls into, a ridge along the
# longer side of each) ──
CAP, WIDEST = 1.0, 16.0                                                            # a miss counts a metre at most (a tree over the roof, a chimney) · a wider body has a lower slope, not a higher roof (tilework.js)

def _frame(q):
    import numpy as np
    d = np.roll(q, -1, 0) - q; k = np.hypot(d[:, 0], d[:, 1]).argmax(); return math.atan2(d[k, 1], d[k, 0])
def _turn(q, a):
    import numpy as np
    c, s = math.cos(a), math.sin(a); return np.column_stack([q[:, 0] * c + q[:, 1] * s, -q[:, 0] * s + q[:, 1] * c])

def _rects(P):
    """the rectangles the page cuts an outline into, in its own frame; None where it is not square in itself"""
    import numpy as np
    from matplotlib.path import Path
    n = len(P); D = np.roll(P, -1, 0) - P
    if (np.minimum(abs(D[:, 0]), abs(D[:, 1])) > 0.14 * np.hypot(D[:, 0], D[:, 1]) + 0.05).any(): return None
    def snap(A):
        o = []
        for v in sorted(A):
            if not o or v - o[-1] > 0.45: o.append(v)
        return o
    us, vs = snap(P[:, 0]), snap(P[:, 1]); nu, nv = len(us) - 1, len(vs) - 1
    if nu < 1 or nv < 1 or nu * nv > 144: return None
    p = Path(P); cell = np.array([[p.contains_point(((us[a] + us[a + 1]) / 2, (vs[b] + vs[b + 1]) / 2)) for a in range(nu)] for b in range(nv)]); used = np.zeros_like(cell); R = []
    for b in range(nv):
        for a in range(nu):
            if not cell[b, a] or used[b, a]: continue
            a1, b1 = a, b
            while a1 + 1 < nu and cell[b, a1 + 1] and not used[b, a1 + 1]: a1 += 1
            while b1 + 1 < nv and cell[b1 + 1, a:a1 + 1].all() and not used[b1 + 1, a:a1 + 1].any(): b1 += 1
            used[b:b1 + 1, a:a1 + 1] = True; R.append((us[a], us[a1 + 1], vs[b], vs[b1 + 1]))
    return R if 0 < len(R) <= 10 else None

def _run(R, u, v, shape, turn):
    """how far up its roof each point lies, metres of run: 1 hipped, 2 gabled; turn: the ridges across the longer sides"""
    import numpy as np
    f = np.zeros(len(u))
    for u0, u1, v0, v1 in R:
        lu, lv = u1 - u0, v1 - v0; along = (lu >= lv) != bool(turn); m = (u >= u0 - 0.3) & (u <= u1 + 0.3) & (v >= v0 - 0.3) & (v <= v1 + 0.3); U, V = np.minimum(u[m] - u0, u1 - u[m]), np.minimum(v[m] - v0, v1 - v[m])
        a = np.minimum(U, V) if shape == 1 else V if along else U; f[m] = np.maximum(f[m], a * min(1.0, WIDEST / max(1.0, lv if along else lu)))
    return np.clip(f, 0, None)

def _slope(f, H):
    """H = e + p f, not minding what is no roof → the walls' top, the rise a metre, the mean miss"""
    import numpy as np
    w = np.ones(len(H), bool); e = p = 0.0
    for _ in range(4):
        x, y = f[w], H[w]
        if len(x) < 4: break
        d = ((x - x.mean()) ** 2).sum(); p = min(1.1, max(0.12, ((x - x.mean()) * (y - y.mean())).sum() / d if d > 1e-6 else 0)); e = float(np.median(y - p * x)); r = abs(H - e - p * f); t = max(0.4, 2.2 * float(np.median(r))); z = r < t
        if (z == w).all(): break
        w = z
    return e, float(p), float(np.minimum(abs(H - e - p * f), CAP).mean())

def _fit(P, u, v, H):
    """→ (the mean miss, roof, walls' top, rise, turned)"""
    import numpy as np
    b = np.round(H / 0.2).astype(int); lo = b.min(); s = np.convolve(np.bincount(b - lo), [1, 1, 1], 'same'); e = float(np.median(H[abs(b - lo - s.argmax()) <= 1])); best = (float(np.minimum(abs(H - e), CAP).mean()), 0, e, 0.0, 0)
    if e < 1.4: return best
    R = _rects(P)
    if R is None: u0, v0 = P.min(0); u1, v1 = P.max(0); R = [(u0, u1, v0, v1)]
    for shape, turn in ((1, 0), (2, 0), (2, 1)):
        e, p, c = _slope(_run(R, u, v, shape, turn), H)
        if c < best[0] - (0.03 if best[1] == 0 else 0.004) and e > 1.7: best = (c, shape, e, p, turn)
    return best

HOMES = ('house', 'terraced home')
def _pitched(P, b, u, v, H):
    """a home's roof is hardly ever level: where the level one misses by more than two hands and more, the best of the sloping ones stands instead, unless it lies further off still. (Of 9249 houses beside his drives 1852 came out level; on the aerial picture two in three of fifteen had a ridge.)"""
    from shapely.geometry import Polygon
    if b[1] != 0 or b[0] < 0.22 or Polygon(P).area < 40: return b
    R = _rects(P)
    if R is None: u0, v0 = P.min(0); u1, v1 = P.max(0); R = [(u0, u1, v0, v1)]
    out = []
    for shape, turn in ((1, 0), (2, 0), (2, 1)):
        f = _run(R, u, v, shape, turn); e, p, c = _slope(f, H)
        if e > 1.7 and p * float(f.max()) > 0.45: out.append((c, shape, e, p, turn))
    w = min(out) if out else None; return w if w and w[0] <= b[0] + 0.05 else b

def _clip(P, ax, at, far):
    import numpy as np
    from shapely.geometry import Polygon, box
    b = (box(at, -1e5, 1e5, 1e5) if far else box(-1e5, -1e5, at, 1e5)) if ax == 0 else (box(-1e5, at, 1e5, 1e5) if far else box(-1e5, -1e5, 1e5, at))
    g = Polygon(P).buffer(0).intersection(b); return [np.array(q.exterior.coords)[:-1] for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > 1]

def _cut(P, u, v, H, depth):
    import numpy as np
    from shapely.geometry import Polygon
    b = _fit(P, u, v, H); n = len(H)
    if depth == 0 or n < 40 or Polygon(P).area < 45 or b[0] < 0.12: return [(P, b, u, v, H)]
    best, lo, hi = None, P.min(0), P.max(0)
    for ax, w in ((0, u), (1, v)):
        S = []
        for q in sorted(list(P[:, ax]) + list(np.arange(lo[ax] + 3, hi[ax] - 2.9, max(1.0, (hi[ax] - lo[ax]) / 22)))):
            if q - lo[ax] >= 2.6 and hi[ax] - q >= 2.6 and (not S or q - S[-1] >= 0.5): S.append(q)
        for at in S:
            m = w < at; k = int(m.sum())
            if k < 15 or n - k < 15: continue
            A, B = _clip(P, ax, at, 0), _clip(P, ax, at, 1)
            if len(A) != 1 or len(B) != 1 or min(Polygon(A[0]).area, Polygon(B[0]).area) < 14: continue
            s = (_fit(A[0], u[m], v[m], H[m])[0] * k + _fit(B[0], u[~m], v[~m], H[~m])[0] * (n - k)) / n
            if best is None or s < best[0]: best = (s, A[0], B[0], m)
    big = Polygon(P).area > 400                                                    # (a works, a mall, a block of flats round its yard: many roofs, no one cut among which says much by itself)
    if best is None or b[0] - best[0] < (max(0.03, 0.05 * b[0]) if big else max(0.10, 0.22 * b[0])): return [(P, b, u, v, H)]
    m = best[3]; return _cut(best[1], u[m], v[m], H[m], depth - 1) + _cut(best[2], u[~m], v[~m], H[~m], depth - 1)

def low(s):
    """a piece half under a roof and half open to the sky (a lean-to beside a gap between two houses, a carport's yard): what fits it best lies on the ground between the two. It is as high as what stands on it, and flat"""
    import numpy as np
    P, b, u, v, H = s; on = H > 1.8
    if b[2] >= 1.5 or on.mean() < 0.35: return s
    e = float(np.median(H[on])); return (P, (float(np.minimum(np.abs(H - e), CAP).mean()), 0, e, 0.0, 0), u, v, H) if np.minimum(np.abs(H[on] - e), CAP).mean() < 0.45 else s          # (a tree's crown over an empty yard is no roof: its points lie at every height)


def whole(S, full):
    """the pieces of an outline of which something stands (1/1/2027: a building does not end where the survey's squares end, nor has it a slot through it where a court lies in the piece): a piece the points do not reach — under half of its squares of
    2 m have one — is as high as the largest that was measured; one that is built on over more than half, at whatever heights, is as high as the middle of what stands there, no higher than the highest measured; the rest is a yard: left out"""
    import numpy as np
    from matplotlib.path import Path
    got = [s for s in S if s[1][2] >= 1.5]
    if not got or len(got) == len(S): return got
    size = lambda P: abs(sum(P[k - 1][0] * P[k][1] - P[k][0] * P[k - 1][1] for k in range(len(P)))) / 2; main = max(got, key=lambda s: size(s[0]))[1][2]; most = max(s[1][2] for s in got); have = {(int(x // 2), int(z // 2)) for x, z in full}; out = []
    for s in S:
        P, b, u, v, H = s
        if b[2] < 1.5:
            (u0, v0), (u1, v1) = P.min(0) // 2, P.max(0) // 2; g = np.array([[x, z] for x in np.arange(u0, u1 + 1) for z in np.arange(v0, v1 + 1)]); g = g[Path(P).contains_points(g * 2 + 1)] if len(g) else g; on = H > 1.8
            if len(g) and sum((int(x), int(z)) in have for x, z in g) < 0.5 * len(g): e = main
            elif len(on) and on.mean() >= 0.5: e = min(most, float(np.median(H[on])))
            else: continue
            s = (P, (float(np.minimum(np.abs(H - e), CAP).mean()) if len(H) else 0.0, 0, e, 0.0, 0), u, v, H)
        out.append(s)
    return out

def bodies(q, X, Z, H, home=False):
    """an outline (n × 2) and the points near it, the ground's among them → [[roof, walls' top (dm), rise (hundredths), turned, how well it fits (cm), its area (m²)] + its outline (dm) where there are several], and what it is, or None and why not"""
    import numpy as np, cv2
    from matplotlib.path import Path
    m = Path(q).contains_points(np.column_stack([X, Z])); X, Z, H = X[m], Z[m], np.clip(H[m], 0, None); area = abs(sum(q[k - 1][0] * q[k][1] - q[k][0] * q[k - 1][1] for k in range(len(q)))) / 2
    a = _frame(q); full = _turn(np.column_stack([X, Z]), a)
    if len(H) < 10: return None, 'too few points'
    if (H > 1.8).mean() < 0.35: return None, 'nothing stands there'
    most = 500 if area < 700 else 1100
    if len(H) > most: k = np.linspace(0, len(H) - 1, most).astype(int); X, Z, H = X[k], Z[k], H[k]
    w = _turn(np.column_stack([X, Z]), a); O = _turn(q, a); S = _cut(O, w[:, 0], w[:, 1], H, 3 if area < 600 else 6); S = whole([low(s) for s in S], full); S = [(s[0], _pitched(s[0], *s[1:])) + s[2:] for s in S] if home else S; out = []
    if not S: return None, 'nothing stands there'
    ring = O.astype(np.float32).reshape(-1, 1, 2)
    for P, (c, shape, e, p, turn), u, v, h in S:
        if shape == 0:                                                             # what stands up round a flat roof's edge is the walls' top
            d = np.array([cv2.pointPolygonTest(ring, (float(x), float(y)), True) for x, y in zip(u, v)]); r = h[(d >= 0) & (d < 0.8)]; r2 = r[(r > e + 0.25) & (r < e + 2.0)]
            if len(r) > 5 and len(r2) >= 0.25 * len(r): e += float(np.percentile(r2, 60)) - e
        g = _turn(P, -a); k = np.roll(g, -1, 0)
        if (g[:, 0] * k[:, 1] - k[:, 0] * g[:, 1]).sum() < 0: g = g[::-1]
        ar = abs((g[:, 0] * np.roll(g, -1, 0)[:, 1] - np.roll(g, -1, 0)[:, 0] * g[:, 1]).sum()) / 2
        out.append([shape, max(18, int(round(e * 10))), int(round(p * 100)), int(turn), int(round(c * 100)), int(round(ar))] + ([int(round(t * 10)) for t in g.ravel()] if len(S) > 1 else []))
    out.sort(key=lambda t: -t[5]); return out, ('one body' if len(out) == 1 else 'two bodies' if len(out) == 2 else 'three bodies and more')


def rows_of(table=None):
    f = gzip.open(table or os.path.join(HERE, 'frontage_table.csv.gz'), 'rt'); f.readline(); C = collections.defaultdict(list); R = [(float(r['x']), float(r['z']), r['id'], r['kind'] in HOMES) for r in csv.DictReader(f)]; n = collections.Counter(q[2] for q in R)
    for x, z, i, home in R: C[(int(x // 20), int(z // 20))].append((x, z, i if n[i] == 1 else '%s@%d,%d' % (i, round(x), round(z)), home))
    return C


def outlines(t, i, j):
    import numpy as np
    return [np.array(b[2:2 + (len(b) - 2) // 2 * 2], float).reshape(-1, 2) / 10 + [i * T, j * T] for b in t.get('b', []) if len(b) >= 8]


def buildings(Q, C, X, Z, H, A, only=None, pick=None):
    """the outlines of a square, the points sorted by x → number → its row"""
    import numpy as np
    out = {}
    for q in Q:
        a, e = np.searchsorted(X, [q[:, 0].min(), q[:, 0].max()]); k = np.arange(a, e)[(Z[a:e] > q[:, 1].min()) & (Z[a:e] < q[:, 1].max())]
        s = [(q[n - 1][0] * q[n][1] - q[n][0] * q[n - 1][1]) for n in range(len(q))]; ar = sum(s) / 2
        if abs(ar) < 4: continue
        cx, cz = sum((q[n - 1][0] + q[n][0]) * s[n] for n in range(len(q))) / (6 * ar), sum((q[n - 1][1] + q[n][1]) * s[n] for n in range(len(q))) / (6 * ar)
        near = min(((math.hypot(r[0] - cx, r[1] - cz), r[2], r[3]) for u in (-1, 0, 1) for v in (-1, 0, 1) for r in C.get((int(cx // 20) + u, int(cz // 20) + v), ())), default=(9, None, False))
        if near[0] > 1.0: A['an outline no row of the table lies on'] += 1; continue
        if only is not None and not (near[2] and any(b[0] == 0 and b[4] >= 22 for b in only.get(near[1], ()))): continue
        if pick is not None and not pick(near[1], abs(ar)): continue
        r, why = bodies(q, X[k], Z[k], H[k], near[2]); A['buildings: ' + why] += 1
        if r: out[near[1]] = r
    return out


# ── the trees and the palms ──
def crowns_of(X, Z, H, on, x0, z0, n, c=0.5):
    """the points that are no ground (x, z, height over the ground; on: over a building) of a square of n metres from (x0, z0) → [x, z, height, radius, foot of the crown, how many points]: every top, and what falls away from it on all sides"""
    import cv2, numpy as np
    from scipy.spatial import cKDTree
    from skimage.segmentation import watershed
    k = (H > 1.5) & (H < 45) & ~on; X, Z, H = X[k] - x0, Z[k] - z0, H[k]
    if len(H) < 20: return np.zeros((0, 6))
    q = np.column_stack([X, Z, H]); k = cKDTree(q).query_ball_point(q, 1.3, return_length=True) >= 5; X, Z, H = X[k], Z[k], H[k]           # (a wire, a pole: few points, one behind the other)
    if len(H) < 20: return np.zeros((0, 6))
    w = int(n / c); i, j = np.clip((X / c).astype(int), 0, w - 1), np.clip((Z / c).astype(int), 0, w - 1); V = np.zeros((w, w), np.float32); np.maximum.at(V, (j, i), H.astype(np.float32))
    V = cv2.morphologyEx(V, cv2.MORPH_CLOSE, np.ones((3, 3))); S = cv2.GaussianBlur(V, (0, 0), 1.3); peak = (S == cv2.dilate(S, np.ones((3, 3)))) & (S > 1.5); b, a = np.nonzero(peak); o = np.argsort(-S[b, a]); taken = np.zeros((w, w), bool); mark = np.zeros((w, w), np.int32); m = 0
    for k in o:
        y, x = b[k], a[k]
        if taken[y, x]: continue
        r = max(1.4, 0.15 * S[y, x] + 0.8) / c; m += 1; mark[y, x] = m; y0, y1, xa, xb = max(0, int(y - r)), min(w, int(y + r) + 1), max(0, int(x - r)), min(w, int(x + r) + 1); yy, xx = np.ogrid[y0:y1, xa:xb]; taken[y0:y1, xa:xb] |= (yy - y) ** 2 + (xx - x) ** 2 <= r * r
    lab = watershed(-S, mark, mask=V > 1.5)[j, i]; o = np.argsort(lab, kind='stable'); lab, X, Z, H = lab[o], X[o], Z[o], H[o]; e = np.searchsorted(lab, np.arange(1, m + 2)); out = []
    for k in range(m):
        s = slice(e[k], e[k + 1])
        if e[k + 1] - e[k] < 6: continue
        x, z, h = X[s], Z[s], H[s]; t = float(np.percentile(h, 98)); u = h > max(1.5, 0.42 * t); cx, cz = np.average(x[u], weights=h[u]), np.average(z[u], weights=h[u])
        out.append((x0 + cx, z0 + cz, t, float(np.percentile(np.hypot(x[u] - cx, z[u] - cz), 88)), float(np.percentile(h, 8)), len(h)))
    return np.array(out).reshape(-1, 6)


def green(i, j):
    """→ how(x, z, r, h): how much of a crown so high there is green in the aerial picture of 2022 (canopy.py's, near infrared; what stands up leans in it: canopy.py `leans`)"""
    import cv2, numpy as np, canopy
    N, R, G, have, pad = canopy.bands(i, j); f = lambda V: cv2.GaussianBlur(V, (0, 0), 0.8 * canopy.PX); nd = f((N - R) / (N + R + 1)); M = np.where(have, nd > 0.05, False)
    def how(x, z, r, h):
        best = 0.0; k = max(1, int(0.75 * r * canopy.PX)); b = int((z - (j * T - pad)) * canopy.PX)
        for t in (l * u for l in canopy.leans(x) for u in (0.5, 0.8)):               # (which height of it is seen: its lower side or its top)
            a = int((x + t * h - (i * T - pad)) * canopy.PX); W = M[max(0, b - k):b + k + 1, max(0, a - k):a + k + 1]
            if W.size: best = max(best, float(W.mean()))
        return best
    return how if have.any() else None


def kind_of(h, r, foot, low, free):
    """a tree 0, a fan palm 1, a feather palm 2 — by its figure: a palm is a small head on a bare stem (low: the share of its points under six tenths of its height; free: how far off the next crown begins)"""
    if h > 5.5 and low < 0.22 and foot > 0.55 * h and r < 0.34 * h:
        if r <= 2.3 and h >= 7.0 and free > -0.6: return 1
        if r <= 3.4 and h <= 15.0 and free > 0.2: return 2
    return 0


def read(world, folder, only=None, table=None):
    import cv2, numpy as np
    from scipy.spatial import cKDTree
    A, C, B, W = collections.Counter(), rows_of(table), {}, []
    for f in sorted(glob.glob(os.path.join(folder, '*_*.bin'))):
        i, j = map(int, os.path.basename(f)[:-4].split('_')); t = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if only and (i, j) not in only or not os.path.exists(t): continue
        P = np.fromfile(f, DT); Q = outlines(json.load(open(t)), i, j); x0, z0, n = i * T - M, j * T - M, T + 2 * M
        if len(P) < 500: continue
        G = ground(P, x0, z0, n); H = over(P, G, x0, z0); o = np.argsort(P['x'], kind='stable'); X, Z, H, R, g_ = P['x'][o].astype(float), P['z'][o].astype(float), H[o], P['n'][o], P['c'][o] == 2
        B.update(buildings(Q, C, X, Z, H, A)); X, Z, H, R = X[~g_], Z[~g_], H[~g_], R[~g_]; on = np.zeros(len(X), bool)
        for q in Q:                                                                 # what lies on a building, not what hangs over it
            a, e = np.searchsorted(X, [q[:, 0].min() - 0.5, q[:, 0].max() + 0.5]); k = np.arange(a, e)[(Z[a:e] > q[:, 1].min() - 0.5) & (Z[a:e] < q[:, 1].max() + 0.5)]; q32 = q.astype(np.float32).reshape(-1, 1, 2)
            k = k[[cv2.pointPolygonTest(q32, (float(X[m]), float(Z[m])), True) > -0.5 for m in k]] if len(k) else k
            if len(k) > 3: on[k] = H[k] < np.percentile(H[k], 60) + 1.2
        V = crowns_of(X, Z, H, on, x0, z0, n); how = green(i, j)
        if not len(V): continue
        tree = cKDTree(V[:, :2]); all_ = cKDTree(np.column_stack([X, Z]))
        for k, (x, z, h, r, foot, m) in enumerate(V):
            if not (i * T <= x < i * T + T and j * T <= z < j * T + T): continue
            p = all_.query_ball_point((x, z), max(1.0, r)); hp, np_ = H[p], R[p]; hp_ = hp[(hp > 1.5) & (hp < h + 2)]; soft = float((np_[hp > 1.5] > 1).mean()) if (hp > 1.5).any() else 0.0; g = how(x, z, r, h) if how else 1.0
            if not (g >= 0.35 or g >= 0.12 and soft >= 0.35): A['tops that are not green in 2022, left out'] += 1; continue
            d, near = tree.query((x, z), k=2); free = float(d[1] - r - V[near[1], 3]) if len(V) > 1 else 9.0; low = float((hp_ < 0.6 * h).mean()) if len(hp_) else 1.0
            kd = kind_of(h, r, foot, low, free); W.append([round(x * 10), round(z * 10), round(h * 10), round(r * 10), round(foot * 10), kd]); A[('trees', 'fan palms', 'feather palms')[kd]] += 1
        print(i, j, len(B), len(W), flush=True)
    J = {'note': 'what stands along his drives, measured: the laser survey of Los Angeles County of 2016 (U.S. Geological Survey, 3DEP, public domain), read by laser.py, whose head says what each number is', 'buildings': B, 'crowns': W}
    print({k: A[k] for k in sorted(A)}); return J


def homes(world, folder, table, J, A):
    """the homes that came out with a level roof read again (_pitched). world and table: those the survey was read with, the outlines still whole"""
    import numpy as np
    C = rows_of(table)
    for f in sorted(glob.glob(os.path.join(folder, '*_*.bin'))):
        i, j = map(int, os.path.basename(f)[:-4].split('_')); t = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if not os.path.exists(t): continue
        P = np.fromfile(f, DT); Q = outlines(json.load(open(t)), i, j); x0, z0, n = i * T - M, j * T - M, T + 2 * M
        if len(P) < 500: continue
        H = over(P, ground(P, x0, z0, n), x0, z0); o = np.argsort(P['x'], kind='stable'); J['buildings'].update(buildings(Q, C, P['x'][o].astype(float), P['z'][o].astype(float), H[o], A, J['buildings']))
        print(i, j, dict(A), flush=True)
    return J


def lean(world, folder, table, J, A):
    """the buildings of which a piece had fallen away read again (low, whole). world and table: as for homes"""
    import numpy as np
    C, B = rows_of(table), J['buildings']; part = lambda k, ar: k in B and sum(b[5] for b in B[k]) < 0.97 * ar
    for f in sorted(glob.glob(os.path.join(folder, '*_*.bin'))):
        i, j = map(int, os.path.basename(f)[:-4].split('_')); t = os.path.join(world, 'tiles', '%d_%d.json' % (i, j))
        if not os.path.exists(t): continue
        P = np.fromfile(f, DT); Q = outlines(json.load(open(t)), i, j); x0, z0, n = i * T - M, j * T - M, T + 2 * M
        if len(P) < 500: continue
        H = over(P, ground(P, x0, z0, n), x0, z0); o = np.argsort(P['x'], kind='stable')
        for k, r in buildings(Q, C, P['x'][o].astype(float), P['z'][o].astype(float), H[o], A, None, part).items():
            if k not in B or len(r) > len(B[k]): A['read again: new' if k not in B else 'read again: a piece more'] += 1; B[k] = r
        print(i, j, dict(A), flush=True)
    return J


def walk(world, folder, table, J, A):
    """the ground he can walk (canopy.py walks) read after the drives' own strip. folder: its squares, all their points; world and table: as for homes. The crowns of these squares are taken anew, a building not read before goes in, one read before when it shows a piece more"""
    N, B = read(world, folder, None, table), J['buildings']; sq = {tuple(map(int, os.path.basename(f)[:-4].split('_'))) for f in glob.glob(os.path.join(folder, '*_*.bin'))}; old = J['crowns']
    J['crowns'] = [q for q in old if (q[0] // (10 * T), q[1] // (10 * T)) not in sq] + N['crowns']; A['crowns before'] = len(old); A['crowns now'] = len(J['crowns'])
    for k, r in N['buildings'].items():
        if k not in B or len(r) > len(B[k]): A['buildings: new' if k not in B else 'buildings: a piece more'] += 1; B[k] = r
    return J


def since(folder, J, A):
    """the crowns the aerial picture of 2022 shows (canopy_seen.json.gz) where the laser had nothing higher than a man in 2016 → [x, z, radius (dm), 0 a tree | 1 in flower | 2 a shrub, how high it was then (dm)]; the others stand in `crowns` already"""
    import numpy as np, canopy
    from scipy.spatial import cKDTree
    by, out = collections.defaultdict(list), []
    for a, b, c, k in json.loads(gzip.open(os.path.join(HERE, 'canopy_seen.json.gz')).read())['crowns']: by[(int(a // (10 * T)), int(b // (10 * T)))].append((a / 10, b / 10, c / 10, k))
    for (i, j), Q in sorted(by.items()):
        f = os.path.join(folder, '%d_%d.bin' % (i, j))
        if not os.path.exists(f): continue
        P = np.fromfile(f, DT); x0, z0 = i * T - M, j * T - M; H = over(P, ground(P, x0, z0, T + 2 * M), x0, z0); tree = cKDTree(np.column_stack([P['x'], P['z']]))
        for x, z, r, k in Q:
            h, n = 0.0, 0
            for l in canopy.leans(x):
                e = tree.query_ball_point((x - 1.5 * l, z), max(0.9, 0.7 * r)); n = max(n, len(e))
                if len(e) > 2: h = max(h, float(np.percentile(H[e], 85)))
            if n < 3: A['crowns of 2022 outside the survey'] += 1; continue
            if h > 1.5: A['crowns of 2022 the laser saw too'] += 1; continue
            A['crowns of 2022 with nothing higher than a man there in 2016'] += 1; out.append([round(x * 10), round(z * 10), round(r * 10), k, max(0, round(h * 10))])
    J['since'] = out; return J


if __name__ == '__main__':
    if sys.argv[1] == 'homes':
        A = collections.Counter(); f = os.path.join(HERE, 'laser_seen.json.gz'); J = json.loads(gzip.open(f).read()); was = collections.Counter(b[0] for r in J['buildings'].values() for b in r); J = homes(sys.argv[2], sys.argv[3], sys.argv[4], J, A); print('roofs', dict(was), '→', dict(collections.Counter(b[0] for r in J['buildings'].values() for b in r)))
        with gzip.GzipFile(f, 'wb', mtime=0) as g: g.write(json.dumps(J, separators=(',', ':')).encode())
        sys.exit()
    if sys.argv[1] in ('lean', 'walk'):
        A = collections.Counter(); f = os.path.join(HERE, 'laser_seen.json.gz'); J = (lean if sys.argv[1] == 'lean' else walk)(sys.argv[2], sys.argv[3], sys.argv[4], json.loads(gzip.open(f).read()), A); print(dict(A))
        with gzip.GzipFile(f, 'wb', mtime=0) as o: o.write(json.dumps(J, separators=(',', ':')).encode())
        sys.exit()
    if sys.argv[1] == 'since':
        A = collections.Counter(); f = os.path.join(HERE, 'laser_seen.json.gz'); J = since(sys.argv[2], json.loads(gzip.open(f).read()), A); print({k: A[k] for k in sorted(A)})
        with gzip.GzipFile(f, 'wb', mtime=0) as g: g.write(json.dumps(J, separators=(',', ':')).encode())
        print(f, os.path.getsize(f) // 1024, 'kB'); sys.exit()
    J = read(sys.argv[2], sys.argv[3], {tuple(map(int, q.split('_'))) for q in sys.argv[4:]} or None); f = os.path.join(HERE, 'laser_seen.json.gz') if len(sys.argv) == 4 else os.path.join(sys.argv[3], 'try.json.gz')
    with gzip.GzipFile(f, 'wb', mtime=0) as g: g.write(json.dumps(J, separators=(',', ':')).encode())
    print(f, os.path.getsize(f) // 1024, 'kB')
