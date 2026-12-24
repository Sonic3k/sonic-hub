"""Where the plates with the streets' names hang: at every junction of named streets, on a slim pole near the kerb where the two meet, one plate for each street, square to one another, each along its own street, its upper edge
2.5 m over the ground (Bộ Văn hoá - Thông tin, 36/2006/TT-BVHTT: 75 x 40 cm, dark blue, a white line round it, white capitals, the word phố or đường small above the name); and at the mouth of every alley that has a name, on the
wall of the house beside it, or on a pole where no wall stands there.
    poles = plates(G, streets); walls = alleys(G, mouths);  a pole: (x, z, [(name, heading)]);  on a wall: (x, z, heading of the wall's face, name)"""
import re, collections, numpy as np, cv2; from scipy.spatial import cKDTree; import st_ground as SG
RANK = dict(big=3, mid=2, small=1); RES = .125; LONG = .78                                                                                                                               # (a plate and its two arms)
LATER = {'Võ Chí Công', 'Võ Nguyên Giáp', 'Võ Văn Kiệt', 'Trịnh Công Sơn', 'Hoàng Sa', 'Trường Sa'}                                                                                     # named after June 2013
def label(name):
    """what stands on a plate: (the small line, the big line, small one below?) or None where no plate hangs"""
    m = re.match(r'^(phố|đường|đại lộ|quốc lộ|tỉnh lộ)\s+(.+)$', name, re.I)
    if m: return None if m.group(2) in LATER else (m.group(1).upper(), m.group(2).upper(), False)
    m = re.match(r'^(ngõ|ngách|hẻm)\s+(\d[\w/]*)(?:\s+(.*))?$', name, re.I)
    if m:
        k, n, rest = m.group(1), m.group(2), m.group(3) or ''; q = re.match(r'^(ngõ|ngách)\s+(\d[\w/]*)\s+(.*)$', rest, re.I); w = k.lower()
        while q: n = (q.group(2) + '/' + n) if '/' not in n else n; rest = q.group(3); q = re.match(r'^(ngõ|ngách)\s+(\d[\w/]*)\s+(.*)$', rest, re.I)                             # (Ngách 22 Ngõ 575 Phố Kim Mã: 575/22)
        rest = rest if re.match(r'^(phố|đường|đê)\b', rest, re.I) or not rest else 'phố ' + rest; return (rest.upper(), f'{w} {n}'.upper(), True)
    m = re.match(r'^(ngõ)\s+(\D.+)$', name, re.I); return (m.group(1).upper(), m.group(2).upper(), False) if m else None
def groups(p, r):
    """points that lie within r of one another, chained"""
    p = np.asarray(p, float); n = len(p); lab = np.arange(n)
    for i, j in cKDTree(p).query_pairs(r) if n > 1 else []:
        a, b = lab[i], lab[j]
        if a != b: lab[lab == max(a, b)] = min(a, b)
    return [np.flatnonzero(lab == k) for k in np.unique(lab)]
class Corner:
    """a piece of the city round a junction and how far everything in it lies from what"""
    def __init__(s, G, box):
        s.x0, s.z0, x1, z1 = box; s.G = G; s.a = G.patch(s.x0, s.z0, x1, z1, RES); s.h, s.w = s.a.shape; s.S = G.near(s.x0 - 45, s.z0 - 45, x1 + 45, z1 + 45); T, P = G.spots(s.x0 - 3, s.z0 - 3, x1 + 3, z1 + 3); s.far = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) * RES if m.any() else np.full(s.a.shape, 99., np.float32)
        s.road = s.far((s.a == SG.ROAD) | (s.a == SG.NONE) & False); s.wall = s.far((s.a == SG.HOUSE) | (s.a == SG.WALL)); s.off = s.far((s.a != SG.WALK) & (s.a != SG.ROAD)); s.tree = s.spots(T[:, :2]); s.pole = s.spots(P[:, :2]); s.on = {}
    def px(s, p): q = np.floor((np.asarray(p, float) - (s.x0, s.z0)) / RES).astype(int); return np.clip(q, 0, (s.w - 1, s.h - 1))
    def at(s, m, p): q = s.px(p); return m[q[..., 1], q[..., 0]]
    def spots(s, p):
        m = np.zeros(s.a.shape, bool); q = s.px(p) if len(p) else np.zeros((0, 2), int); m[q[:, 1], q[:, 0]] = True; return s.far(m)
    def to(s, name):
        """how far every spot lies from the roadway of that street, and its nearest piece"""
        if name not in s.on:
            D = np.full(s.a.shape, 99., np.float32); s.on[name] = D
            for q in s.S:
                for p, nm, hw, kd in zip(q.ways, q.name, q.half, q.wkind):
                    if nm != name or kd & 24 or p[:, 0].max() < s.x0 - 20 or p[:, 0].min() > s.x0 + s.w * RES + 20 or p[:, 1].max() < s.z0 - 20 or p[:, 1].min() > s.z0 + s.h * RES + 20: continue
                    m = np.zeros(s.a.shape, np.uint8); cv2.polylines(m, [np.round(((p - (s.x0, s.z0)) / RES - .5) * 16).astype(np.int32)], False, 1, 1, cv2.LINE_8, 4)
                    if m.any(): np.minimum(D, np.maximum(0, s.far(m > 0) - hw), out=D)
        return s.on[name]
    def way(s, name, p):
        """which way that street runs beside p (a unit vector)"""
        best = (1e9, np.array([1., 0]))
        for q in s.S:
            for w, nm, kd in zip(q.ways, q.name, q.wkind):
                if nm != name or kd & 24: continue
                a, d = w[:-1], np.diff(w, axis=0); l = np.maximum((d * d).sum(1), 1e-9); t = np.clip(((p - a) * d).sum(1) / l, 0, 1); o = np.hypot(*(a + d * t[:, None] - p).T); i = int(np.argmin(o))
                if o[i] < best[0]: best = (o[i], d[i] / np.sqrt(l[i]))
        return best[1]
def corners(C, A, B, reach=6.5):
    """the spots for a pole where streets A and B meet, the best of every corner: [(cost, x, z)]"""
    dA, dB = C.to(A), C.to(B); W = C.a == SG.WALK; n, lab, st, _ = cv2.connectedComponentsWithStats(W.astype(np.uint8), connectivity=4); edge = (st[:, 0] == 0) | (st[:, 1] == 0) | (st[:, 0] + st[:, 2] == C.w) | (st[:, 1] + st[:, 3] == C.h); real = (st[:, 4] * RES * RES > 16) | edge; real[0] = False
    ok = W & real[lab] & (C.road > .3) & (C.road < 1.7) & (C.wall > .4) & (C.tree > 1.0) & (C.pole > .7) & (dA < reach) & (dB < reach); cost = dA + dB + 2.5 * np.abs(C.road - .5) + 1.2 * np.clip(1.6 - C.tree, 0, 1); near = (W & real[lab] & (dA < reach + 2) & (dB < reach + 2)).astype(np.uint8); n, lab = cv2.connectedComponents(near, connectivity=4); o = []
    for k in range(1, n):
        m = ok & (lab == k)
        if not m.any(): o.append((99., 0., 0.)); continue
        c = np.where(m, cost, 1e9); r, q = np.unravel_index(int(np.argmin(c)), c.shape); o.append((float(c[r, q]), C.x0 + (q + .5) * RES, C.z0 + (r + .5) * RES))
    return o
head = lambda d: float(np.degrees(np.arctan2(d[0], -d[1])) % 360)                                                                                                                          # (clockwise from the frame's north)
def arm(C, name, other, p):
    """which way from its pole a plate runs: along its street, away from the one it meets"""
    d = C.way(name, p); D = C.to(other); a, b = C.at(D, p + d * 1.2), C.at(D, p - d * 1.2); s = 1 if a + .02 >= b else -1
    # not into a tree or a house, not out over the roadway
    f = lambda e: min(C.at(C.tree, p + e * LONG * .6) - .75, C.at(C.wall, p + e * LONG) - .1, C.at(C.road, p + e * LONG) - .05); return d * s if f(d * s) > 0 or f(d * s) >= f(-d * s) else -d * s
def plates(G, streets, say=print):
    at = collections.defaultdict(lambda: [None, {}])
    for o in streets:
        if o['kind'] == 'alley' or not o['name'] or o['bridge'] or o['tunnel'] or not label(o['name']): continue
        for i, q in zip(o['nodes'], o['p']): r = at[i]; r[0] = q; r[1][o['name']] = max(r[1].get(o['name'], 0), RANK[o['kind']])
    pair = collections.defaultdict(list)
    for q, nm in at.values():
        for a in sorted(nm):
            for b in sorted(nm):
                if a < b: pair[a, b].append((q, nm[a], nm[b]))
    poles = []; seen = collections.defaultdict(list); st = collections.Counter(); jobs = [(a, b, L, g) for (a, b), L in pair.items() for g in groups([q for q, _, _ in L], 48.)]; jobs.sort(key=lambda j: -max(j[2][k][1] + j[2][k][2] for k in j[3]))
    for a, b, L, g in jobs:
        p = np.array([L[k][0] for k in g]); r = max(L[k][1] + L[k][2] for k in g); lo, hi = p.min(0) - 26, p.max(0) + 26
        if not G.near(*lo, *hi): continue
        C = Corner(G, (*np.floor(lo), *np.ceil(hi))); c = sorted(corners(C, a, b)); good = [q for q in c if q[0] < 90]; st['corners'] += len(c); st['no room'] += len(c) - len(good); st['junctions'] += 1
        if not good: st['junctions without'] += 1; continue
        # two small streets: one pole where they form a T, two across from one another where they cross; a wide one has them at every corner
        n = 1 if r <= 3 and len(c) <= 2 else 2 if r <= 4 else 4; pick = [good.pop(0)]
        while good and len(pick) < n: k = max(range(len(good)), key=lambda i: min(np.hypot(good[i][1] - q[1], good[i][2] - q[2]) for q in pick) - good[i][0] * .5); pick.append(good.pop(k))
        for _, x, z in pick:
            q = np.array([x, z]); pl = [(a, head(arm(C, a, b, q))), (b, head(arm(C, b, a, q)))]; cell = (int(x // 8), int(z // 8)); old = [k for u in (-1, 0, 1) for v in (-1, 0, 1) for k in seen[cell[0] + u, cell[1] + v] if np.hypot(poles[k][0] - x, poles[k][1] - z) < 5]
            if old:                                                                                                                                                                          # (three names at one corner: one pole)
                k = old[0]; have = {n for n, _ in poles[k][2]}; poles[k][2].extend([q_ for q_ in pl if q_[0] not in have][: 4 - len(have)]); st['joined'] += 1; continue
            seen[cell].append(len(poles)); poles.append((x, z, pl)); st['poles'] += 1
    say(dict(st)); return poles
def fronts(G, x, z, r):
    """the faces of houses and walls near a spot: (left end, right end as one stands before them, 1: a house 0: a wall)"""
    o = []
    for s in G.near(x - r, z - r, x + r, z + r):
        for p, y0, kind in zip(s.houses, s.y0, s.kind):
            if p[:, 0].max() < x - r or p[:, 0].min() > x + r or p[:, 1].max() < z - r or p[:, 1].min() > z + r: continue
            q = np.roll(p, -1, 0); [o.append((b, a, 1)) for a, b, y in zip(p, q, y0) if y < .1]                                                                                           # (a house's corners run the way its outside lies on their right: work.js, plan)
        for p in s.walls: [o.append((a, b, 0)) for a, b in zip(p[:-1], p[1:]) if np.hypot(*((a + b) / 2 - (x, z))) < r + 4]
    return o
def alleys(G, mouths, say=print):
    """→ [(x, z, heading the plate looks to, name, on a house?)]: on the face beside the mouth that looks on the street"""
    o = []; st = collections.Counter(); st_ = collections.Counter(); done = {}
    for name, street, q, far, way in mouths:
        if not label(name) or not label(street): st['no plate'] += 1; continue
        e = (far - q) / max(1e-6, np.hypot(*(far - q))); n = np.array([-e[1], e[0]]); c = q + e * 6; k = (name, int(q[0] // 12), int(q[1] // 12))
        if k in done or not G.near(*(q - 1), *(q + 1)): continue
        done[k] = 1; best = None; o0 = c - 17; A = G.patch(*o0, *(o0 + 34), .25); at = lambda p: A[tuple(np.clip(((p - o0) / .25).astype(int), 0, 135)[::-1])]
        for a, b, house in fronts(G, *c, 13.):
            d = b - a; l = float(np.hypot(*d))
            if l < .9: continue
            u = d / l; out = np.array([-u[1], u[0]])                                                                                                                                         # (from the left end to the right one; the street before it)
            if out @ -e < .55: continue
            sa, sb = (a - q) @ n, (b - q) @ n; t = (a if abs(sa) < abs(sb) else b); off, deep = min(abs(sa), abs(sb)), (t - q) @ e
            if sa * sb < 0 or off > 6.5 or deep < 1.2 or deep > 15: continue                                                                                                                # (a face right across the mouth closes it)
            m = t + (u if t is a else -u) * min(l / 2, .5); f = m + out * .5
            see = [at(m + out * w) for w in (.6, 1.1, 1.6, 2.1, 2.6, 3.1)]; k_ = next((i for i, v in enumerate(see) if v in (SG.WALK, SG.ROAD)), 9)                                          # (it hangs where the street is, not at a bend far inside)
            if k_ == 9 or any(v in (SG.HOUSE, SG.WALL) for v in see[:k_]): st_['too deep inside'] += 1; continue
            score = off + .35 * deep + (0 if house else .4)
            if best is None or score < best[0]: best = (score, m + out * .035, out, house)
        if best is None: st['no wall there'] += 1; continue
        o.append((float(best[1][0]), float(best[1][1]), head(best[2]), name, best[3])); st['on a wall'] += 1
    say(dict(st), dict(st_)); return o
