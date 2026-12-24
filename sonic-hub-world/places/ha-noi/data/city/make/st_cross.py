"""Crossings, stop lines and traffic lights: the map says where one crosses and which junctions have lights; how wide the roadway is there, where the kerbs and the walks lie, the squares say.
    X = crossings(G, streets) → [Cross]: x, z, heading of the street, how far the stripes reach to its left and right, half their depth along it
    S, L = lights(G, streets, X) → heads: (x, z, heading of whom it stops, how far beyond the stop line it stands, how far its arm reaches over the lanes (0: none), start, green, cycle, offset, junction), stop lines: (x, z, heading, to the left, to the right)"""
import collections, math, zlib, numpy as np, base as B, st_ground as SG; from frame import *
RES = .125; DEEP = 1.75                                                                      # (half a crossing's depth: the stripes are 3.5 m long)
head = lambda d: float(np.degrees(np.arctan2(d[0], -d[1])) % 360)
vec = lambda h: np.array([math.sin(math.radians(h)), -math.cos(math.radians(h))])
Cross = collections.namedtuple('Cross', 'x z h left right deep signal way node')
def tangent(p, i):
    """a way's direction at its corner i"""
    a = p[max(0, i - 1)]; b = p[min(len(p) - 1, i + 1)]; d = b - a; l = np.hypot(*d); return d / l if l > 1e-6 else np.array([1., 0])
class Road:
    """the roadway round a spot, as far as r"""
    def __init__(s, G, p, r): s.o = np.floor(np.asarray(p) - r); s.a = G.patch(*s.o, *(s.o + 2 * r + 1), RES, walls=False); s.h, s.w = s.a.shape
    def label(s, q): c = np.floor((np.asarray(q, float) - s.o) / RES).astype(int); ok = (c >= 0).all(-1) & (c[..., 0] < s.w) & (c[..., 1] < s.h); c = np.clip(c, 0, (s.w - 1, s.h - 1)); return np.where(ok, s.a[c[..., 1], c[..., 0]], SG.NONE)
    def reach(s, p, d, far):
        """how far the roadway goes on from p along d"""
        t = np.arange(0, far, RES); on = s.label(p + d * t[:, None]) == SG.ROAD; k = np.flatnonzero(~on); return float(t[k[0]]) if len(k) else far
def across(R, p, t, half, far=16.):
    """the kerbs left and right of p, for the whole depth of a crossing: (left, right)"""
    n = np.array([-t[1], t[0]]); l, r = [], []
    for u in (-half, -half / 2, 0, half / 2, half): q = p + t * u; l.append(R.reach(q, -n, far)); r.append(R.reach(q, n, far))
    return min(l), min(r)
def crossings(G, streets, say=print):
    W, N, _ = B.ways(); at = {}
    for k, o in enumerate(streets):
        if o['kind'] == 'alley' or o['tunnel'] or o['bridge']: continue
        for i, n in enumerate(o['nodes']): at.setdefault(n, []).append((k, i))
    out = []; st = collections.Counter(); taken = collections.defaultdict(list)
    for id_, e in N.items():
        t = e.get('tags', {})
        if id_ not in at or 'crossing' not in t.get('highway', '') and not t.get('crossing'): continue
        k, i = max(at[id_], key=lambda q: dict(big=2, mid=1, small=0)[streets[q[0]]['kind']]); o = streets[k]; c, m = t.get('crossing', ''), t.get('crossing:markings', ''); sig = c == 'traffic_signals' or 'traffic_signals' in t.get('highway', '') or t.get('crossing:signals') == 'yes'
        if m == 'no' or c in ('unmarked', 'no', 'informal'): st['not marked'] += 1; continue
        if not (sig or m or c in ('marked', 'zebra', 'uncontrolled')) and o['kind'] == 'small': st['nothing said, a small street'] += 1; continue
        p = np.asarray(o['p'][i], float)
        if not G.near(*(p - 1), *(p + 1)): continue
        d = tangent(o['p'], i); R = Road(G, p, 30.); w = o['w0'] if o.get('w0') else 7.; best = None
        # where the street meets another its mouth is wide: the stripes lie where the kerbs have drawn together again
        for s in sorted(np.arange(-12, 12.1, .5), key=abs):
            q = p + d * s; l, r = across(R, q, d, DEEP)
            if l < 1.2 or r < 1.2 or l + r > 30: continue
            c_ = (l + r) + abs(s) * .45 + (3 if l + r > w * 1.45 + 2 else 0)
            if best is None or c_ < best[0] - .3: best = (c_, q, l, r)
        if best is None: st['no roadway there'] += 1; continue
        _, q, l, r = best; cell = tuple((q // 10).astype(int))
        if any(np.hypot(*(q - u)) < 5 and abs(d @ v) > .7 for a in (-1, 0, 1) for b in (-1, 0, 1) for u, v in taken[cell[0] + a, cell[1] + b]): st['twice'] += 1; continue
        taken[cell].append((q, d)); out.append(Cross(float(q[0]), float(q[1]), head(d), l - .22, r - .22, DEEP, sig, k, i)); st['crossings'] += 1; st['with lights'] += sig
    say(dict(st)); return out
def lights(G, streets, X, say=print):
    W, N, _ = B.ways(); at = collections.defaultdict(list); pos = {}
    for k, o in enumerate(streets):
        if o['kind'] == 'alley' or o['tunnel'] or o['bridge']: continue
        for i, n in enumerate(o['nodes']): at[n].append((k, i)); pos[n] = np.asarray(o['p'][i], float)
    deg = {n: sum((0 < i) + (i < len(streets[k]['nodes']) - 1) for k, i in L) for n, L in at.items()}; meet = [n for n in at if deg[n] >= 3]; sig = [n for n in at if (t := N.get(n, {}).get('tags', {})) and ('traffic_signals' in t.get('highway', '') or t.get('crossing') == 'traffic_signals' or t.get('crossing:signals') == 'yes')]
    if not sig: return [], [], 0
    from scipy.spatial import cKDTree; from st_names import groups
    P = np.array([pos[n] for n in sig]); M = np.array([pos[n] for n in meet]); T = cKDTree(M); heads, lines = [], []; st = collections.Counter(); by = collections.defaultdict(list); [by[c.way].append(c) for c in X]; used = set(); jid = 0
    # each light belongs to the nearest meeting of streets; meetings that share lights or lie close together are one junction
    near = collections.defaultdict(list)
    for n, p in zip(sig, P): d, j = T.query(p, k=1); near[int(j)].append(n) if d < 45 else None
    J = sorted(near); Q = np.array([M[j] for j in J]) if J else np.zeros((0, 2))
    for g in groups(Q, 40.) if len(Q) else []:
        V = {meet[J[k]] for k in g}; c0 = np.mean([pos[n] for n in V], 0); V |= {meet[k] for k in T.query_ball_point(c0, 34.)}
        if not G.near(*(c0 - 1), *(c0 + 1)): continue
        arms = []
        for v in V:
            for k, i in at[v]:
                o = streets[k]
                for step in (-1, 1):
                    j = i + step; L = 0.; path = [np.asarray(o['p'][i], float)]; kk, end = k, None; oo = o; came = v
                    while 0 <= j < len(oo['nodes']) and L < 60:
                        p = np.asarray(oo['p'][j], float); L += float(np.hypot(*(p - path[-1]))); path.append(p); n = oo['nodes'][j]
                        if deg.get(n, 0) >= 3: end = n; break
                        j += step
                    if len(path) < 2 or end in V and L < 60: continue
                    if o['one'] and step > 0: continue                                       # (it leads away from here)
                    arms.append((k, v, path, L))
        if len(arms) < 2: st['junctions of one arm'] += 1; continue
        # each arm: where its traffic waits: before its crossing, or where the kerbs have drawn together
        jid += 1; A_ = []
        for k, v, path, L in arms:
            o = streets[k]; w = o['w0']; path = np.array(path); s = np.r_[0, np.cumsum(np.hypot(*np.diff(path, axis=0).T))]; f = lambda m: np.array([np.interp(m, s, path[:, 0]), np.interp(m, s, path[:, 1])]); zeb = [c for c in by[k] if np.hypot(c.x - path[0][0], c.z - path[0][1]) < 34]; R = Road(G, path[0], 40.); m0 = None
            if zeb: c = min(zeb, key=lambda c: np.hypot(c.x - path[0][0], c.z - path[0][1])); d = path[min(1, len(path) - 1)] - path[0]; m0 = float(np.hypot(c.x - path[0][0], c.z - path[0][1])) + DEEP + 1.4; m0 = m0 if (np.array([c.x, c.z]) - path[0]) @ d > 0 and m0 < s[-1] + 4 else None
            if m0 is None:
                for m in np.arange(2.5, 22, .5):
                    q = f(m); d = f(m + .5) - f(m - .5); d = d / max(1e-6, np.hypot(*d)); l, r = across(R, q, d, .5)
                    if l > 1 and r > 1 and l + r < w * 1.3 + 1.5: m0 = m + 1.; break
            if m0 is None: st['arms without a place'] += 1; continue
            m0 = min(m0, s[-1]); q = f(m0); d = f(max(0, m0 - 1.)) - f(min(s[-1], m0 + 1.)); d = d / max(1e-6, np.hypot(*d)); l, r = across(R, q, d, .3)            # d: the way the traffic comes in
            if r < 1. or l + r > 34: st['arms without a place'] += 1; continue
            A_.append((k, q, d, l, r, o))
        if len(A_) < 2: st['junctions of one arm'] += 1; continue
        # which arms have green together: those that lie along one line
        sets = []; weight = lambda a: (dict(big=2, mid=1, small=0)[a[5]['kind']], a[3] + a[4])                 # (the biggest street first; nobody has green together with one who comes more than 45 degrees across him)
        for a in sorted(range(len(A_)), key=lambda a: weight(A_[a]), reverse=True):
            mine = next((s_ for s_ in sets if all(abs(A_[a][2] @ A_[b][2]) > .7072 for b in s_)), None)
            if mine is None: sets.append([a])
            else: mine.append(a)
        grp = [next(g_ for g_, s_ in enumerate(sets) if a in s_) for a in range(len(A_))]
        used_g = sorted(set(grp)); seed = zlib.crc32(np.round(c0).astype(np.int64).tobytes()); wide = lambda g_: max(dict(big=2, mid=1, small=0)[a[5]['kind']] for a, x in zip(A_, grp) if x == g_); green = {g_: (24, 30, 38)[wide(g_)] + (seed >> (4 * g_)) % 7 for g_ in used_g}; start = {}; t = 0
        for g_ in used_g: start[g_] = t; t += green[g_] + 3 + 2
        if len(used_g) == 1: t += 22                                                          # (a crossing on an open stretch: green but for those who cross)
        for (k, q, d, l, r, o), g_ in zip(A_, grp):
            n = np.array([-d[1], d[0]]); whole = bool(o['one']); L0 = l if whole else .1; lines.append((float(q[0]), float(q[1]), head(d), float(L0 - .2 if whole else -.12), float(r - .2)))
            R = Road(G, q, 52.); T_, P_ = G.spots(*(q - 50), *(q + 50)); near_ = np.concatenate([T_[:, :2], P_[:, :2], np.array([h_[:2] for h_ in heads[-12:]]).reshape(-1, 2)]); best = None
            # the pole: on the walk to the right of the line, or a little nearer the junction; where there is no room, over there, beyond it
            for far_ in (0, 1):
                for u in np.arange(-.6, 9., .3) if not far_ else np.arange(9., 46, .5):
                    for v in (.45, .7, 1., 1.4, 2., 2.8):
                        p = q + d * u + n * (r + v)
                        if R.label(p) != SG.WALK or R.label(p + n * -(v + .5)) != SG.ROAD or (R.label(p + np.array([[.3, 0], [-.3, 0], [0, .3], [0, -.3]])) == SG.HOUSE).any(): continue
                        if len(near_) and np.hypot(*(near_ - p).T).min() < .75: continue
                        c_ = abs(u) + 2 * v
                        if best is None or c_ < best[0]: best = (c_, p, u)
                if best: break
            if best is None: st['heads without a place'] += 1; continue
            st['beyond the junction'] += far_; over = (l + r if whole else r) > 6.6 and o['kind'] == 'big'; reach = float(np.clip((r + (l if whole else 0)) * .55, 3.2, 6.)) if over else 0.
            heads.append((float(best[1][0]), float(best[1][1]), head(d), float(best[2]), reach, start[g_], green[g_], t, seed % t, jid)); st['heads'] += 1; st['over the lanes'] += over
        st['junctions'] += 1; st[f'{len(used_g)} phases'] += 1
    say(dict(st)); return heads, lines, jid
