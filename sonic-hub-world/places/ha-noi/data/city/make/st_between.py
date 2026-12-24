"""What stands on the strips between two roadways of a street, along the lakes, and the bus stops.
    M = medians(G, F, X) → pieces: (x, z of its middle, heading, length, kind): RAIL steel railings on the narrow strips, HEDGE a clipped hedge along the middle, or one along either kerb where the strip is wide; open where one crosses
    L = shores(G) → pieces alike, FENCE: the railing on the coping round a lake, wherever a street or an alley runs beside it
    B = stops(G, streets) → (x, z, heading the bus goes, 1: with a roof)"""
import collections, zlib, numpy as np, base as B, st_ground as SG; from frame import *; from st_cross import Road, vec, head, RES
RAIL, HEDGE, FENCE = 0, 1, 2; PIECE = 12.
PLANTED = {'Phố Kim Mã', 'Phố Liễu Giai', 'Phố Văn Cao', 'Phố Giảng Võ', 'Phố Láng Hạ', 'Đường Láng Hạ', 'Đường Giảng Võ', 'Đường Nguyễn Chí Thanh', 'Phố Nguyễn Chí Thanh', 'Phố Trần Duy Hưng', 'Đường Trần Duy Hưng', 'Đường Liễu Giai', 'Đường Văn Cao', 'Đường Hoàng Quốc Việt', 'Đường Phạm Hùng'}      # strips known for their beds
def chop(p, longest=PIECE):
    """a row of points a metre apart → straight pieces of some length: (middle, unit vector, length)"""
    import shapely; q = np.array(shapely.LineString(p).simplify(.14).coords); o = []
    for a, b in zip(q[:-1], q[1:]):
        l = float(np.hypot(*(b - a)))
        if l < 1.2: continue
        n = max(1, int(np.ceil(l / longest))); d = (b - a) / l; o += [(a + d * l * (i + .5) / n, d, l / n) for i in range(n)]
    return o
def medians(G, F, X, say=print):
    out = []; st = collections.Counter(); T = None
    if X: from scipy.spatial import cKDTree; XP = np.array([(c.x, c.z) for c in X]); XD = np.array([vec(c.h) for c in X]); T = cKDTree(XP)
    for k, o in enumerate(F['ways']):
        d, ix, c, dep, ot = F['L'][k]
        if not o['one'] or o['kind'] == 'alley' or o['bridge'] or o['tunnel'] or not ((c == 2) & (ot > k)).any(): continue
        q, t = F['q'][k], F['t'][k]; m = np.flatnonzero((c == 2) & (ot > k)); hw = o['w0'] / 2; seed = zlib.crc32((o['name'] or str(o['id'])).encode())
        for i0 in range(0, len(q), 50):
            i = m[(m >= i0) & (m < i0 + 50)]
            if not len(i) or not G.near(*(q[i].mean(0) - 1), *(q[i].mean(0) + 1)): continue
            lo, hi = q[i].min(0), q[i].max(0); R = Road(G, (lo + hi) / 2, float((hi - lo).max()) / 2 + 36); s = np.arange(max(1., hw * .6), 36, RES); n = -np.stack([-t[i][:, 1], t[i][:, 0]], 1); L = R.label(q[i][:, None] + n[:, None] * s[None, :, None]); road = L == SG.ROAD; soft = (L == SG.MEDIAN) | (L == SG.GREEN); a = np.argmax(~road, 1); after = np.arange(len(s))[None] > a[:, None]; back = np.where((road & after).any(1), np.argmax(road & after, 1), -1); keep = {}
            for j in range(len(i)):
                if back[j] < 0 or a[j] == 0 or not soft[j, a[j]:back[j]].mean() > .9: continue
                w = (back[j] - a[j]) * RES
                if w < .3 or w > 26: continue
                mid = q[i[j]] + n[j] * (s[a[j]] + w / 2)
                if T is not None and any(abs((mid - XP[x]) @ XD[x]) < 2.9 for x in T.query_ball_point(mid, 22.)): continue
                keep[int(i[j])] = (q[i[j]] + n[j] * s[a[j]], n[j], w)
            for g in np.split(np.array(sorted(keep), int), np.flatnonzero(np.diff(sorted(keep)) > 1) + 1) if keep else []:
                g = g[1:-1] if len(g) > 4 and (g[0] % 50 or g[-1] % 50 != 49) else g
                if len(g) < 4: continue
                w = float(np.median([keep[x][2] for x in g])); P = lambda f: np.array([keep[x][0] + keep[x][1] * f(keep[x][2]) for x in g]); st['strips, m'] += len(g)
                rows = [(P(lambda v: v / 2), RAIL)] if w < 1.25 else [(P(lambda v: v / 2), HEDGE if seed % 5 else RAIL)] if w < 3.4 else [(P(lambda v: min(.7, v / 2)), HEDGE), (P(lambda v: v - min(.7, v / 2)), HEDGE)] if seed % 8 or o['name'] in PLANTED else []
                for p, kind in rows:
                    for mid, u, l in chop(p): out.append((float(mid[0]), float(mid[1]), head(u), l, kind)); st['railings, m' if kind == RAIL else 'hedges, m'] += l
    say({k: round(v) for k, v in st.items()}, len(out), 'pieces'); return out
def shores(G, say=print):
    """no railing at Hồ Hoàn Kiếm (grass and a low kerb) nor along the rivers"""
    import shapely; from shapely.strtree import STRtree; from shapely.geometry import Polygon; W, N, R_ = B.ways(); bare = []
    for e in list(W.values()) + list(R_.values()):
        t = e.get('tags', {})
        if not (t.get('natural') == 'water' or t.get('waterway') == 'riverbank') or not (t.get('name') in ('Hồ Hoàn Kiếm', 'Hồ Gươm') or t.get('water') in ('river', 'canal', 'fountain') or t.get('waterway')): continue
        for g in [e.get('geometry')] if e['type'] == 'way' else [m.get('geometry') for m in e.get('members', [])]:
            if g and len(g) > 2: bare.append(shapely.LineString(ll2f([q['lat'] for q in g], [q['lon'] for q in g])).buffer(3.))
    bt = STRtree(bare); out = []; st = collections.Counter(); TS = SG.TS
    for (i, j) in sorted(G.at):
        s = G.square(i, j)
        if SG.WATER not in s.ground: continue
        o = np.array([i, j]) * TS; ways = [shapely.LineString(p) for q in G.near(*(o - 20), *(o + TS + 20)) for p, kd in zip(q.ways, q.wkind) if not kd & 24]
        if not ways: continue
        wt = STRtree(ways); T, _ = G.spots(*(o - 3), *(o + TS + 3))
        for rings in s.ground[SG.WATER]:
            sheet = Polygon(rings[0], rings[1:])
            if sheet.area < 60 and all((abs(r - o) > .05).all() and (abs(r - o - TS) > .05).all() for r in rings[:1]): continue
            for r in rings:
                a, b = r, np.roll(r, -1, 0); edge = lambda c, v: (abs(a[:, c] - v) < .05) & (abs(b[:, c] - v) < .05); border = edge(0, o[0]) | edge(0, o[0] + TS) | edge(1, o[1]) | edge(1, o[1] + TS); k = np.flatnonzero(border); run = [(r if len(k) == 0 else None)] if len(k) == 0 else [np.roll(r, -(u + 1), 0)[:((v - u - 1) % len(r)) + 1] for u, v in zip(k, np.roll(k, -1))]
                for p in run:
                    p = np.r_[p, p[:1]] if len(k) == 0 else p
                    if len(p) < 2: continue
                    ln = shapely.LineString(p)
                    if ln.length < 4: continue
                    m = np.arange(0, ln.length, 1.); q = shapely.get_coordinates(shapely.line_interpolate_point(ln, m)); d = np.gradient(q, axis=0) if len(q) > 1 else np.zeros_like(q); d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1); n = n * np.where(shapely.contains_xy(sheet, *(q + n * .3).T), -1., 1.)[:, None]; pt = shapely.points(q + n * 1.); near = np.zeros(len(q), bool); near[np.unique(wt.query(pt, 'dwithin', distance=15.)[0])] = True; free = np.ones(len(q), bool); free[np.unique(bt.query(shapely.points(q), 'intersects')[0])] = False
                    if not (near & free).any(): continue
                    x = q + n * .8; lab = np.array([_at(G, v) for v in x]) if (near & free).any() else 0; ok = near & free & ~np.isin(lab, (SG.HOUSE, SG.ROAD)); st['shore, m'] += len(q)
                    for g in np.split(np.flatnonzero(ok), np.flatnonzero(np.diff(np.flatnonzero(ok)) > 1) + 1):
                        if len(g) < 5: continue
                        for mid, u, l in chop(q[g] + n[g] * .22): out.append((float(mid[0]), float(mid[1]), head(u), l, FENCE)); st['railing, m'] += l
    say({k: round(v) for k, v in st.items()}, len(out), 'pieces along the water'); return out
def _at(G, p):
    """what lies at a point"""
    c = (int(p[0] // 20), int(p[1] // 20)); P = getattr(G, 'bits', None)
    if P is None: P = G.bits = collections.OrderedDict()
    if c not in P:
        P[c] = G.patch(c[0] * 20., c[1] * 20., c[0] * 20. + 20, c[1] * 20. + 20, .25)
        if len(P) > 400: P.popitem(last=False)
    a = P[c]; return a[min(79, int((p[1] - c[1] * 20) * 4)), min(79, int((p[0] - c[0] * 20) * 4))]
def stops(G, streets, say=print):
    import shapely; from shapely.strtree import STRtree
    W, N, _ = B.ways(); S = [o for o in streets if o['kind'] in ('big', 'mid', 'small') and not o['tunnel'] and not o['bridge']]; ln = [shapely.LineString(o['p']) for o in S]; tr = STRtree(ln); out = []; st = collections.Counter()
    for e in N.values():
        t = e.get('tags', {})
        if t.get('highway') != 'bus_stop' or 'BRT' in (t.get('network', '') + t.get('operator', '')): continue                                                           # (the fast line came in 2016)
        p = ll2f(e['lat'], e['lon'])
        if not G.near(*(p - 1), *(p + 1)): continue
        c = [(ln[j].distance(shapely.Point(p)) - S[j]['w0'] / 2 - (3 if S[j]['kind'] == 'big' else 0), j) for j in tr.query(shapely.Point(p).buffer(28))]
        if not c: st['no street near'] += 1; continue
        j = min(c)[1]; m = ln[j].project(shapely.Point(p)); q = np.array(ln[j].interpolate(m).coords[0]); a, b = (np.array(ln[j].interpolate(max(0, min(ln[j].length, m + v))).coords[0]) for v in (-1.5, 1.5)); d = (b - a) / max(1e-6, np.hypot(*(b - a))); n = np.array([-d[1], d[0]])
        if not S[j]['one'] and (p - q) @ n < 0: d, n = -d, -n                                                                                                                # (one drives on the right: the stop is on the right of whoever goes that way)
        R = Road(G, q, 30.); T, P = G.spots(q[0] - 28, q[1] - 28, q[0] + 28, q[1] + 28); near = np.concatenate([T[:, :2], P[:, :2]]); soft = lambda x: np.isin(R.label(x), (SG.WALK, SG.MEDIAN, SG.GREEN)); seed = zlib.crc32(np.round(p * 10).astype(np.int64).tobytes()); want = t.get('shelter') == 'yes' or (t.get('shelter') != 'no' and S[j]['kind'] == 'big' and seed % 100 < 42); got = None
        for roof in ((1, 0) if want else (0,)):
            for u in sorted(np.arange(-9, 9.1, .75), key=abs):
                r = R.reach(q + d * u + n * 1., n, 18.) + 1.; x = q + d * u + n * (r + (1.35 if roof else .45))
                if r > 17: continue
                box = x + (d * np.linspace(-2.2, 2.2, 9)[:, None, None] + n * np.linspace(-1., 1., 5)[None, :, None]) if roof else x + np.stack(np.meshgrid((-.25, 0, .25), (-.25, 0, .25)), -1).reshape(-1, 2)
                if not soft(box.reshape(-1, 2)).all() or (len(near) and np.hypot(*(near - x).T).min() < .8): continue
                if roof and len(near) and ((np.abs((near - x) @ d) < 2.5) & (np.abs((near - x) @ n) < 1.3)).any(): continue
                if roof and np.isin(R.label((x + d * np.linspace(-2.2, 2.2, 9)[:, None, None] + n * np.array([1.4, 1.8, 2.2])[None, :, None]).reshape(-1, 2)), (SG.HOUSE, SG.NONE, SG.WATER)).any(): continue                    # (one still gets by behind it)
                got = (float(x[0]), float(x[1]), head(d), roof); break
            if got: break
        if got is None: st['no room'] += 1; continue
        out.append(got); st['with a roof' if got[3] else 'a pole'] += 1
    say(dict(st)); return out
