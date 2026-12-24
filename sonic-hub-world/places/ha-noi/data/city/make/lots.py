"""python3 lots.py [x0,z0,x1,z1] : the footprints made into houses: rows drawn as one are cut into the narrow lots they are, each with its own height; which of their sides look on a street, on an alley, on a neighbour
→ ../out/lots.pkl: dict(P: list of (n, 2), H, fl, kind, src, role: list of u8 a side, y0: list of the height a side begins to show at, way, setb, big)"""
import sys, pickle, time, math, re, numpy as np, cv2, shapely; from shapely.geometry import Polygon, LineString, box as sbox; from shapely.strtree import STRtree; import base as B, years as YR; from frame import *
OUT = '../out/'; RES = .5; HID, SIDE, STREET, LANE, WIN = 0, 1, 2, 3, 4
TUBE, SLAB, OFFICE, VILLA, INST, SHED, TOWER, OLD, TEMPLE, SITE, HALL = range(11)
CAP = {TUBE: 26., OLD: 19.}      # (the heights are read off a net of 2 m that blurs: beside a tower a narrow house would take some of the tower's)
OLDQ = [(21.0400, 105.8465), (21.0415, 105.8485), (21.0372, 105.8545), (21.0318, 105.8555), (21.0308, 105.8545), (21.0312, 105.8470), (21.0345, 105.8445), (21.0375, 105.8450)]      # the 36 streets
# where the villas of the French town and of Ba Đình stand in their gardens: those quarters' outlines, by crossings of their streets (metres of the frame)
VILLAS = [Polygon([(2602, -488), (4314, -780), (4623, -461), (4109, -212), (3772, 14), (2944, 204)]), Polygon([(1392, -1613), (2387, -1910), (2399, -767), (1701, -569), (1347, -688)])]
def known(cls, nm):
    """what the map's own words for a building say of its kind (None: nothing)"""
    if re.search('church|cathedral', cls) or re.search(r'^Nhà thờ', nm) or re.search('stadium|sports|grandstand|pavilion', cls) or re.search(r'^Chợ ', nm): return HALL
    if re.search('temple|pagoda|religious|shrine', cls) or re.search(r'^(Chùa|Đền|Đình|Miếu|Phủ|Quán|Văn Miếu|Am) ', nm): return TEMPLE
    if re.search('civic|government|train_station|theatre|museum|library|post_office|public|entertainment|military', cls) and not re.search('shelter', cls) or re.search(r'^(Nhà hát|Bảo tàng|Ga|Bưu điện|Thư viện|Uỷ ban|Ủy ban|UBND|Toà án|Tòa án|Trường|Đại sứ quán|Bộ) ', nm): return INST
def zones():
    """grounds of schools, hospitals, offices of state, museums and the like, and those of temples, pagodas, communal houses, off the map"""
    W, N, R = B.ways(); o, h = [], []
    for w in list(W.values()):
        t = w.get('tags', {}); g = w.get('geometry')
        if not g or len(g) < 4 or t.get('building'): continue
        k = t.get('amenity') in ('school', 'university', 'college', 'hospital', 'kindergarten', 'townhall', 'police', 'embassy', 'courthouse', 'research_institute', 'community_centre', 'clinic') or t.get('office') in ('government', 'diplomatic') or t.get('landuse') in ('military', 'education', 'institutional', 'religious') or t.get('diplomatic') or t.get('military') or t.get('tourism') == 'museum' or t.get('historic') == 'castle' or t.get('amenity') == 'place_of_worship'
        if k: p = Polygon(B.line(w)); (p.is_valid and p.area > 300) and (h if (t.get('amenity') == 'place_of_worship' or t.get('landuse') == 'religious') and t.get('religion') != 'christian' and 'historic' not in t and p.area < 60000 else o).append(p)
    return o, h
def main(box=None):
    t0 = time.time(); F = pickle.load(open(OUT + 'fronts.pkl', 'rb')); z = np.load(OUT + 'houses2.npz'); xy, off, h, h9, area = z['xy'].astype(float), z['off'], z['h'], z['h9'], z['area']; given = z['k'] if 'k' in z.files else None; meta = pickle.load(open(OUT + 'houses_meta.pkl', 'rb')); ways = F['ways']; hits = {}
    for j, o in enumerate(ways):
        q, t = F['q'][j], F['t'][j]; n = np.stack([-t[:, 1], t[:, 0]], 1); kw = dict(big=3, mid=3, small=2, alley=1)[o['kind']]
        if box and (o['p'][:, 0].max() < box[0] - 60 or o['p'][:, 0].min() > box[2] + 60 or o['p'][:, 1].max() < box[1] - 60 or o['p'][:, 1].min() > box[3] + 60): continue
        for sd, sg in (('R', 1), ('L', -1)):
            d, ix, c, dep, ot = F[sd][j]; m = np.nonzero(c == 0)[0]
            for a in m: hits.setdefault(int(ix[a]), []).append((*(q[a] + n[a] * sg * d[a]), kw, j, d[a] - o['w0'] / 2))
    lo = np.minimum.reduceat(xy, off[:-1]); hi = np.maximum.reduceat(xy, off[:-1]); sel = np.nonzero((lo[:, 0] < box[2]) & (hi[:, 0] > box[0]) & (lo[:, 1] < box[3]) & (hi[:, 1] > box[1]) if box else np.ones(len(h), bool))[0]; sel = sel[h[sel] >= 2.]; print(len(sel), 'footprints,', len(hits), 'of them seen from a way', round(time.time() - t0), 's', flush=True)
    up = [Polygon(ll2f(r[:, 0], r[:, 1])).buffer(2.) for r, o_ in YR.rings('years.json') if o_['do'] == 'site' and o_['h'] > 3 and o_['id'] not in YR.OWN]; ut = STRtree(up)      # (what was going up in June 2013)
    hw = [(Polygon(ll2f(r[:, 0], r[:, 1])).buffer(1.), float(o_["h"])) for r, o_ in YR.rings("towers.json")]; hw = [a for a in hw if a[0].area < 9000]; hw.sort(key=lambda a: a[0].area); hwt = STRtree([a for a, _ in hw])      # (how high the towers are: read off the picture of 13/6/2013, for the net of heights ends at 99 m)
    zn, holy = zones(); zt = STRtree(zn); hy = STRtree(holy); oldq = Polygon(ll2f([a for a, b in OLDQ], [b for a, b in OLDQ])); rng = np.random.default_rng(7); O = dict(P=[], H=[], kind=[], src=[], role=[], way=[], setb=[], big=[], old=[])
    def put(p, H, kind, i, role, way, sb, big, old=0): O['P'].append(p); O['H'].append(H); O['kind'].append(kind); O['src'].append(i); O['role'].append(role); O['way'].append(way); O['setb'].append(sb); O['big'].append(big); O['old'].append(old)
    for c_, i in enumerate(sel):
        p = xy[off[i]:off[i + 1]]; p = p[:-1] if np.allclose(p[0], p[-1]) else p
        if len(p) < 3: continue
        s = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); p = p if s > 0 else p[::-1]; e = np.roll(p, -1, 0) - p; L = np.maximum(np.hypot(*e.T), 1e-6); u = e / L[:, None]; out = np.stack([u[:, 1], -u[:, 0]], 1); g = Polygon(p); H = float(h[i]); inst = bool(len(zt.query(g.representative_point(), 'intersects'))); q = hits.get(int(i), []); cov = np.zeros(len(p)); lane = np.zeros(len(p)); wy = np.full(len(p), -1); sb = np.full(len(p), 99.)
        for x, y, kw, j, d in q:
            r = np.array([x, y]) - p; a = np.clip((r * u).sum(1), 0, L); dd = np.hypot(*(r - u * a[:, None]).T); k = int(np.argmin(dd + (np.abs(a - L / 2) > L / 2) * .3))
            if kw > 1: cov[k] += 1; wy[k] = j; sb[k] = min(sb[k], d)
            else: lane[k] += 1; wy[k] = j if wy[k] < 0 else wy[k]; sb[k] = min(sb[k], d) if cov[k] == 0 else sb[k]
        role = np.where((cov > 1.2) & (cov > .25 * L), STREET, np.where((lane > .9) & (lane > .25 * L), LANE, SIDE)).astype(np.uint8); mr = g.minimum_rotated_rectangle; mc = np.array(mr.exterior.coords); a_, b_ = sorted((np.hypot(*(mc[1] - mc[0])), np.hypot(*(mc[2] - mc[1])))); fill = g.area / max(a_ * b_, 1); md = meta.get(int(i), {}); cls = (md.get('cls') or '') + ' ' + (md.get('sub') or '')
        old = int(oldq.contains(g.representative_point())); slab = 7.5 <= a_ <= 15.5 and b_ >= 28 and 10 <= H <= 19.5 and fill > .72 and not old
        say = known(cls, md.get('name') or ''); say = None if say == INST and g.area < 90 else say; c0_ = g.representative_point(); m_ = int(np.argmax(np.where(role == STREET, cov, 0)))
        villa = 90 <= g.area <= 420 and 6 <= H <= 14 and b_ < 2.2 * a_ and a_ > 7.5 and fill > .66 and sb[m_] > 1.2 and any(v.contains(c0_) for v in VILLAS)
        if say is None and H < 10 and len(hy.query(c0_, 'intersects')): say = TEMPLE if g.area > 12 else SHED
        if say is None and inst and g.area <= 90: say = INST if g.area > 25 and H > 3.4 else SHED      # (in the ground of a school or an office no house is a shop, however small)
        kind = say if say is not None else TOWER if H >= 34 and g.area > 180 else INST if inst and g.area > 90 else SLAB if slab else OFFICE if (g.area > 420 and H > 13) or (H >= 24 and g.area > 120) else HALL if g.area > 700 and H < 12 else SHED if H < 3.6 or (g.area > 600 and H < 8.5) else OLD if old else VILLA if villa else TUBE
        if given is not None and given[i] >= 0: kind = int(given[i])
        if g.area > 90 and len(ut.query(g.representative_point(), 'intersects')): kind = SITE
        elif g.area > 120 and len(tw := hwt.query(g.representative_point(), 'intersects')): H = hw[min(tw)][1]; kind = TOWER if H >= 34 and kind not in (INST, TEMPLE) else kind
        k = int(np.argmax(np.where(role == STREET, cov, 0) + np.where(role == LANE, lane * .4, 0))); free = role[k] in (STREET, LANE)
        # a row: cut along its longest front into lots
        if kind in (TUBE, OLD) and free and L[k] > 6.6 and a_ > 4.5 and sb[k] < 7.5:
            n = max(1, int(round(L[k] / rng.uniform(3.7, 4.7)))); w = rng.uniform(.8, 1.25, n); w = np.r_[0, np.cumsum(w / w.sum())] * L[k]; o, U, V = p[k], u[k], -out[k]
            for m in range(n):
                ua, ub = w[m] - (80 if m == 0 else 0), w[m + 1] + (80 if m == n - 1 else 0); st = Polygon([o + U * ua - V * 60, o + U * ub - V * 60, o + U * ub + V * 90, o + U * ua + V * 90]); r = g.intersection(st); rs = [r] if r.geom_type == 'Polygon' else [x for x in getattr(r, 'geoms', []) if x.geom_type == 'Polygon']
                for r in rs:
                    if r.area < 5: continue
                    r = r.simplify(.15); pp = np.array(r.exterior.coords)[:-1]
                    if len(pp) < 3: continue
                    s = np.sum(pp[:, 0] * np.roll(pp[:, 1], -1) - np.roll(pp[:, 0], -1) * pp[:, 1]); pp = pp if s > 0 else pp[::-1]; ee = np.roll(pp, -1, 0) - pp; el = np.maximum(np.hypot(*ee.T), 1e-6); mid = pp + ee / 2; rl = np.full(len(pp), SIDE, np.uint8)
                    for a in range(len(pp)):      # each side keeps the part its edge of the row had; where it was cut it is a wall between neighbours
                        x = mid[a] - p; t_ = np.clip((x * u).sum(1), 0, L); dd = np.hypot(*(x - u * t_[:, None]).T); b = int(np.argmin(dd)); rl[a] = role[b] if dd[b] < .25 and abs((ee[a] / el[a]) @ u[b]) > .97 else SIDE
                    c0 = o + U * (w[m] + w[m + 1]) / 2; S = c0 + V * np.array([2.5, 4.5, 6.5, 8.5, 10.5])[:, None]; hs = B.height(S); hs = hs[hs > 2]; hh = float(np.percentile(hs, 65)) if len(hs) > 1 else H; put(pp, min(hh, CAP[kind], max(H + 8, 14)) + float(rng.choice([-3.2, 0, 0, 0, 3.2], p=[.14, .3, .24, .2, .12])) * (hh > 5), kind, int(i), rl, int(wy[k]), float(sb[k]), int(role[k] == STREET), old)
        else: put(p, min(H, CAP.get(kind, 999.)), kind, int(i), role, int(wy[k]), float(sb[k]), int(role[k] == STREET), old)
        if c_ % 50000 == 0: print(c_, round(time.time() - t0), 's', flush=True)
    O['H'] = np.clip(np.array(O['H'], np.float32), 2.6, None); print(len(O['P']), 'houses', round(time.time() - t0), 's', {n_: int((np.array(O['kind']) == v).sum()) for n_, v in dict(tube=0, slab=1, office=2, villa=3, inst=4, shed=5, tower=6, old=7, temple=8, site=9, hall=10).items()}, flush=True)
    # sides against a neighbour, and from which height they show over it
    P = O['P']; lo = np.array([p.min(0) for p in P]); hi = np.array([p.max(0) for p in P]); cen = (lo + hi) / 2; BL = 400.; cell = np.floor(cen / BL).astype(int); order = {}; [order.setdefault(tuple(c), []).append(i) for i, c in enumerate(cell)]; hb = shapely.box(lo[:, 0], lo[:, 1], hi[:, 0], hi[:, 1]); tr = STRtree(hb); Y0 = [None] * len(P); R4 = .25; H = O['H']
    for (cx, cz), mine in order.items():
        o = np.array([cx * BL - 45, cz * BL - 45]); N = int((BL + 90) / R4); r = np.zeros((N, N), np.int32)
        for i in tr.query(sbox(*o, *(o + BL + 90))): cv2.fillPoly(r, [np.round((P[i] - o) / R4 * 16 - 8).astype(np.int32)], int(i) + 1, cv2.LINE_8, 4)
        for i in mine:
            p = P[i]; e = np.roll(p, -1, 0) - p; L = np.maximum(np.hypot(*e.T), 1e-6); n = np.stack([e[:, 1], -e[:, 0]], 1) / L[:, None]; y0 = np.zeros(len(p), np.float32)
            for a in range(len(p)):
                t = np.array([.15, .38, .62, .85]) if L[a] > 1.5 else np.array([.5]); s = p[a] + e[a] * t[:, None]; v = np.zeros(len(t))
                for d in (.5, 1.0): c = np.clip(((s + n[a] * d - o) / R4).astype(int), 0, N - 1); j = r[c[:, 1], c[:, 0]] - 1; v = np.maximum(v, np.where((j >= 0) & (j != i), H[np.maximum(j, 0)], 0))
                y0[a] = np.min(v) if (v > 0).mean() > .7 else 0.
            y0[(O['role'][i] == STREET) & (y0 < H[i] - .5)] = 0; Y0[i] = y0
    # a house that looks on a street over something the map has between them (a lay-by, a strip of green, a car park) and was not met from it: its open side toward the street is its front
    wl = [LineString(o['p']) for o in ways]; wt = STRtree(wl); hw_ = np.array([(o.get('w0') or o.get('w') or 6.) / 2 for o in ways]); bare = np.array([i for i in range(len(P)) if not np.isin(O['role'][i], (STREET, LANE)).any() and O['kind'][i] in (TUBE, OLD, OFFICE, SLAB, SHED, HALL, INST, VILLA)], int); a_, b_ = wt.query(shapely.points(cen[bare]), 'dwithin', 24.); near = {}; [near.setdefault(int(bare[x]), []).append(int(y)) for x, y in zip(a_, b_)]; turned = 0
    for i, W in near.items():
        W = [w for w in W if not ways[w]['bridge'] and not ways[w]['tunnel']]
        if not W: continue
        p = P[i]; e = np.roll(p, -1, 0) - p; L = np.maximum(np.hypot(*e.T), 1e-6); n = np.stack([e[:, 1], -e[:, 0]], 1) / L[:, None]; best = None
        for a in np.flatnonzero((L > 2.4) & (Y0[i] < .3)):
            m = p[a] + e[a] / 2; r = LineString([m + n[a] * .3, m + n[a] * 22]); s0 = shapely.Point(m)
            for w in W:
                x = wl[w].intersection(r)
                if x.is_empty: continue
                d = s0.distance(x) - hw_[w]
                if d < 13 and (best is None or d < best[0]) and not any(int(j) != i and shapely.Polygon(P[j]).intersects(LineString([m + n[a] * .3, m + n[a] * max(d, .5)])) for j in tr.query(r)): best = (d, a, w)
        if best: O['role'][i] = O['role'][i].copy(); O['role'][i][best[1]] = LANE if ways[best[2]]['kind'] == 'alley' else STREET; O['way'][i] = best[2]; turned += 1
    print(turned, 'houses turned toward the street before them', round(time.time() - t0), 's', flush=True)
    O['y0'] = Y0; k = np.concatenate([np.where(y >= H[i] - .4, 0, r) for i, (y, r) in enumerate(zip(Y0, O['role']))]); print('sides: hidden, plain, street, lane:', np.bincount(k.astype(int), minlength=4), round(time.time() - t0), 's'); pickle.dump(O, open(OUT + 'lots.pkl', 'wb'), 4)
if __name__ == '__main__': main([float(v) for v in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
