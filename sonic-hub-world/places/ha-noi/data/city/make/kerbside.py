"""python3 kerbside.py [--near] [--single] [--see] : beside every roadway of the city a walk, and no house out on either. The map gives a street a middle line and a sort, the footprints come from other hands: where a street was guessed wider than it is between
its houses, they stood out on the asphalt, and there no walk was left. Here a house gives way to the roadway and to a walk of 1.2 m beside it (its new side looks on the street as the one that went did), and what is left bare between a roadway
and whatever lies next is walk too. Poles that stood out in a lane go to its side, trees in the water ashore, a trunk or a pole that stood in a house out before its wall where there is room; none stands in another or in the way of an alley (apart.py). In the squares themselves (world/city/sq), so that drawn.py, which reads them, is to be run after it (and before it: the roadways written down by hand count here as well). Run again it finds nothing left to do (--near: only the squares round the streets that are written down, a quarter of a minute: after a change to one of those; --single: only what stands singly, trees and poles; --see: nothing is written).
Three things go by a house's middle: fronts.json (houses known by the day) and the lists fronts.js and khu/pho.js (houses known one by one), whose places are written anew here, and the looks a house throws for itself, which stay as they are as long as its first corner stands."""
import sys, os, re, json, glob, math, time, numpy as np, shapely; from shapely.geometry import MultiPolygon, Polygon, box; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import unpack as U; from apart import apart; from taper import recede, shave, stray, taper
CITY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'world', 'city'); BY = 1.2; TS = 200.; ASIDE = {(1524.8, 2899.3): (1523.8, 2898.6), (4262.2, -776.1): (4263.3, -776.2), (-2201.2, 388.8): (-2201.9, 388.9), (-2158.4, 312.9): (-2159.5, 312.9), (-1960.3, 304.4): (-1960.6, 303.9), (-1949.4, 310.4): (-1949.9, 309.7), (-131.2, 932.7): (-131, 932.2), (328.1, -28.3): (327.5, -28.6), (-2202, 3260.2): (-2200.1, 3260.6), (-2198.7, 3234.5): (-2200, 3234), (-806.8, 6803.5): (-807.5, 6802.4), (-796.1, 6805): (-796.8, 6804.6), (-414.1, 4203.3): (-415.6, 4202.7), (-596.3, 4756.5): (-598.1, 4756.9), (1246.3, -1202): (1246.9, -1201.2), (2353.6, 1965.1): (2353.1, 1965.4), (4285.4, -4197): (4286.1, -4198.6), (5109.4, 1189.3): (5110.2, 1190.5), (5075.6, 1203.1): (5074.9, 1201.4), (5090, 1200.8): (5088.9, 1200.1), (5211.5, 1199.9): (5210.6, 1199.9), (7471.7, 1179.4): (7472.2, 1179.7)}      # (trees and poles where these squares alone do not tell that they stand badly, in a house that was put there by hand (fill.js), in an alley's mouth beside a walk that is written down: where they stand instead. places/ha-noi/checks-ground.mjs finds them)
HID, SIDE, STREET, LANE = 0, 1, 2, 3; ESTATE = box(-14, -62, 40, 46)      # (the estate's own ground, streets.js: his Vạn Bảo goes on where the city's ends)
def railway():
    """the track through the two quarters that have a ground of their own, 2.4 m to either side, and the asphalt they lay across it (world/khu/*.json)"""
    W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'world', 'khu'); line = lambda l: shapely.linestrings(np.array(l, float).reshape(-1, 2)); tracks, tar = [], []
    for n in ('ga', 'thong-nhat'):
        D = json.load(open(os.path.join(W, n + '.json'))); L = D['lines']; tracks += [line(L['sat'])] if 'sat' in L else []
        for k, runs in D['squares'].items():
            o = np.array([int(v) * TS for v in k.split('_')])
            for l in {json.dumps(l) for _, _, r in runs for l in r[next((i for i, l in enumerate(r) if l[:3] == [8, 17, -4]), len(r)):] if l[0] == 0 and l[1] == 0}: tar.append(shapely.polygons(np.cumsum(np.array(json.loads(l)[5], float).reshape(-1, 2), 0) / 100. + o))
    t = shapely.union_all(tracks); near = t.buffer(12); return shapely.union_all([t.buffer(2.4), *[shapely.make_valid(q).intersection(near) for q in tar]])

def polys(g): return [p for p in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])) if p.geom_type == 'Polygon' and p.area > 0]
flat = lambda g: MultiPolygon(polys(shapely.make_valid(g))); off = lambda a, b: shapely.difference(flat(a), flat(b), grid_size=.01); one = lambda l: shapely.union_all([flat(q) for q in l] or [Polygon()], grid_size=.01)
def solid(R):
    p = Polygon(R[0], [r for r in R[1:] if len(r) > 2]) if len(R[0]) > 2 else Polygon(); return p if p.is_valid else p.buffer(0)
def cut(p, role, y0, Z, least=9.):
    """a house's ring without what lies in Z: (ring, roles, heights its sides begin at) or None: nothing worth standing is left; further pieces of some size after it"""
    P = Polygon(p); P = P if P.is_valid else P.buffer(0); out = []; n = len(p); e = np.roll(p, -1, 0) - p; L = np.maximum(np.hypot(*e.T), 1e-6); went = np.zeros(4)
    for a in range(n): l = shapely.linestrings([p[a], p[(a + 1) % n]]); went[int(role[a]) & 3] += l.intersection(Z).length
    new = STREET if went[STREET] > .3 else LANE if went[LANE] > .3 else SIDE if went[HID] + went[SIDE] > .3 else STREET
    for q in sorted(polys(P.difference(Z)), key=lambda q: -q.area):
        q = Polygon(q.exterior).simplify(.12)
        if q.area < (least if not out else 16) or q.buffer(-.8).area < 1: continue
        r = np.array(q.exterior.coords)[:-1]; s = np.sum(r[:, 0] * np.roll(r[:, 1], -1) - np.roll(r[:, 0], -1) * r[:, 1]); r = r if s > 0 else r[::-1]; k = int(np.argmin(np.hypot(*(r - p[0]).T))); r = np.roll(r, -k, 0)
        f = np.roll(r, -1, 0) - r; M = np.maximum(np.hypot(*f.T), 1e-6); mid = r + f / 2; ro, yo = [], []
        for a in range(len(r)):
            x = mid[a] - p; t = np.clip((x * e).sum(1) / L, 0, L); d = np.hypot(*(x - e * (t / L)[:, None]).T); b = int(np.argmin(d + .3 * (np.abs((e @ f[a]) / L / M[a]) < .97))); same = d[b] < .16 and (e[b] @ f[a]) / L[b] / M[a] > .97; ro.append(int(role[b]) if same else new); yo.append(int(y0[b]) if same else 0)
        out.append((r, ro, yo))
    return out
def main(see=False, near=False, single=False):
    t0 = time.time(); F = {}; S = {}
    for f in sorted(glob.glob(CITY + '/sq/*.bin')): q = U.read(f); F[f] = list(q); S.update(q)
    D = json.load(open(CITY + '/drawn.json'))['sq']; FR = json.load(open(CITY + '/fronts.json')); plots = FR['plots']; G = {k: U.ground(t) for k, t in S.items()}; road = {}; mine = {}
    for k, g in G.items():
        d = D.get(f'{k[0]}_{k[1]}'); no = set((d or {}).get('gout') or []); R = [(q, solid(r)) for q, (ty, _, r) in enumerate(g) if ty == 0]; mine[k] = shapely.union_all([r for _, r in R] or [Polygon()]); own = shapely.union_all([r for q, r in R if q not in no] or [Polygon()]); o = np.array([k[0] * TS, k[1] * TS]); by = []
        if d: by = [solid([np.reshape(r, (-1, 2)) / 100. + o for r in R]) for kind, *R in (d.get('bed') or []) if kind & 15 == 0] + [solid([np.reshape(r, (-1, 2)) / 100. + o for r in R]) for _, _, kind, *R in (d.get('over') or []) if kind & 15 == 0]
        road[k] = shapely.union_all([own, *by]) if by else own
    lists = [os.path.join(CITY, '..', '..', f) for f in ('fronts.js', 'khu/pho.js')]; texts = [open(f).read() for f in lists]; WHERE = re.compile(r'\[\s*(-?\d+(?:\.\d+)?),\s*(-?\d+(?:\.\d+)?),\s*(?=\[|\{)'); byname = np.array([[float(v) for v in q] for t in texts for q in WHERE.findall(t)]); went = []      # (houses known one by one by their middle: what is left of one of them is kept, however small, and its line in the list follows it)
    print(len(S), 'squares read', round(time.time() - t0), 's', flush=True); N = dict(cut=0, gone=0, pieces=0, known=0, walk=0., places=0, thorns=0, cracks=0, holes=0, ways=0, lawns=0); TOLD_ = {tuple(int(v) for v in q.split('_')) for q in D}; keep = {}; H = {k: [p / 100. + [k[0] * TS, k[1] * TS] for p in t['hp']] for k, t in S.items()}; about = {}
    those = [(k, t) for k, t in S.items() if not near or any(f'{k[0] + a}_{k[1] + b}' in D for a in (-1, 0, 1) for b in (-1, 0, 1))]; ground = [] if single else those
    around = lambda k, w, m: shapely.union_all([w[q].intersection(m) for a in (-1, 0, 1) for b in (-1, 0, 1) for q in [(k[0] + a, k[1] + b)] if q in w and not w[q].is_empty] or [Polygon()])
    for k, t in ground:
        sq = box(k[0] * TS, k[1] * TS, (k[0] + 1) * TS, (k[1] + 1) * TS); R = around(k, road, sq.buffer(45, join_style=2))
        if R.is_empty or not H[k]: continue
        Z = R.buffer(BY, quad_segs=3); near_ = R.buffer(BY - .12, quad_segs=3); shapely.prepare(near_); P = shapely.make_valid(np.array([Polygon(p) for p in H[k]])); hit = np.flatnonzero(shapely.intersects(near_, P) & (t['hh'][:len(P)] > 0))
        if not len(hit): continue
        ov = shapely.area(shapely.intersection(P[hit], near_)); hit = hit[ov > .06]; c = np.split(np.arange(len(t['hr'])), np.cumsum(t['hn'].astype(int))[:-1]); ro = [t['hr'][q] for q in c]; yo = [t['hy'][q] for q in c]; more = []
        for h in hit:
            p = H[k][h]; m = p.mean(0); known = np.hypot(*(byname - m).T).min() < .75; got = cut(p, ro[h], yo[h], Z, 5. if known else 9.); key = lambda m: f'{math.floor(m[0] * 2 + .5)},{math.floor(m[1] * 2 + .5)}'; N['cut'] += 1
            if not got: t['hh'][h] = 0; N['gone'] += 1; continue
            r, a, b = got[0]; r = np.round((r - [k[0] * TS, k[1] * TS]) * 10) / 10 + [k[0] * TS, k[1] * TS]; H[k][h] = r; ro[h] = np.array(a, np.uint8); yo[h] = np.array(b, np.uint8)
            if key(m) in plots: plots[key(r.mean(0))] = plots.pop(key(m)); N['known'] += 1
            if known: went.append((byname[np.argmin(np.hypot(*(byname - m).T))], r.mean(0)))
            for q in got[1:]: more.append((h, q)); N['pieces'] += 1
        for h, (r, a, b) in more:
            H[k].append(r); ro.append(np.array(a, np.uint8)); yo.append(np.array(b, np.uint8))
            for w in ('hk', 'hw', 'hh'): t[w] = np.append(t[w], t[w][h]).astype(t[w].dtype)
        t['hp'] = [np.round((p - [k[0] * TS, k[1] * TS]) * 10).astype(int) * 10 for p in H[k]]; t['hn'] = np.array([len(p) for p in t['hp']], np.uint8); t['hr'] = np.concatenate(ro); t['hy'] = np.concatenate(yo)
    # (a house that the squares have no height for, and only the list of the houses known by the day raises, gives way as the others do)
    key = lambda m: f'{math.floor(m[0] * 2 + .5)},{math.floor(m[1] * 2 + .5)}'
    for k, t in those:
        z = [h for h in np.flatnonzero(t['hh'][:len(H[k])] == 0) if key(H[k][h].mean(0)) in plots]
        if not z: continue
        o = np.array([k[0] * TS, k[1] * TS]); R = around(k, road, box(*o, *(o + TS)).buffer(20, join_style=2)); c = np.split(np.arange(len(t['hr'])), np.cumsum(t['hn'].astype(int))[:-1]); ro, yo = [t['hr'][q] for q in c], [t['hy'][q] for q in c]; back = 0
        for h in z:
            p = H[k][h]; q = Polygon(p).buffer(0)
            if q.intersection(R).area < .1: continue
            got = cut(p, ro[h], yo[h], R.buffer(.12, quad_segs=3), 5.); was = plots.pop(key(p.mean(0))); back += 1; N['known'] += 1
            if not got: continue
            r, a, b = got[0]; r = np.round((r - o) * 10) / 10 + o; H[k][h] = r; ro[h] = np.array(a, np.uint8); yo[h] = np.array(b, np.uint8); plots[key(r.mean(0))] = was
        if back: t['hp'] = [np.round((p - o) * 10).astype(int) * 10 for p in H[k]]; t['hn'] = np.array([len(p) for p in t['hp']], np.uint8); t['hr'] = np.concatenate(ro); t['hy'] = np.concatenate(yo)
    print('houses:', N, round(time.time() - t0), 's', flush=True)
    built = {k: shapely.union_all(shapely.make_valid(np.array([Polygon(p) for p, h in zip(H[k], t['hh']) if h > 0]))) if len(H[k]) else Polygon() for k, t in S.items()}
    more_ = {}
    for k, t in ground:
        sq = box(k[0] * TS, k[1] * TS, (k[0] + 1) * TS, (k[1] + 1) * TS); R = around(k, mine, sq.buffer(3, join_style=2))
        if R.is_empty: continue
        g = G[k]; Q = [solid(r) for _, _, r in g]; rest = one([q for (ty, _, _), q in zip(g, Q) if ty != 8] + [around(k, built, sq.buffer(2, join_style=2))])
        E = off(R.buffer(BY, quad_segs=3).intersection(sq).difference(ESTATE), rest); E = off(E.buffer(-.12, join_style=2).buffer(.13, join_style=2).intersection(sq), rest); new = [e for e in polys(E) if e.area > .35]
        R8 = around(k, mine, sq.buffer(9, join_style=2)); lawn = off(off(shapely.buffer(shapely.buffer(R8, 3.5, join_style='mitre'), -3.5, join_style='mitre').intersection(sq).difference(ESTATE), R8), one([rest, *new])); lawn = [e for e in polys(lawn.buffer(-.3, join_style=2).buffer(.3, join_style=2).intersection(lawn)) if e.area > 3]; N['lawns'] += round(sum(e.area for e in lawn))      # (and what divides two roadways less than seven metres apart, where the map has nothing: the earth between their walks is a lawn)
        thorn = {}; hair = []; a = 0
        for n_, kd, w in zip(t['wn'], t['wk'], t['ww']):                                           # (a walk that lies over the middle of a way that is driven on gives way to it)
            l = t['wp'][a:a + n_] / 100. + [k[0] * TS, k[1] * TS]; a += int(n_)
            if kd & 24 or kd & 3 == 3 or n_ < 2 or not (ESTATE.disjoint(shapely.linestrings(l))): continue
            l = shapely.linestrings(l); on = [q for q, (ty, _, _) in enumerate(g) if ty in (1, 3) and l.intersection(Q[q]).length > 4]
            for q in on:
                if k in TOLD_: continue
                b = l.intersection(Q[q]).buffer(max(1.6, w / 20. * .9), cap_style=2).intersection(Q[q]); Q[q] = off(Q[q], b); thorn[q] = Q[q]; hair += polys(b); N['ways'] += 1
        for q, (ty, own, _) in enumerate(g):                                                       # (a thorn thinner than a hand at a corner of a walk drew its kerb thin for metres)
            if ty in (1, 3, 5): u = Q[q].buffer(-.04, join_style=2).buffer(.04, join_style=2); not u.is_empty and shapely.hausdorff_distance(Q[q], u) > .08 and thorn.setdefault(q, u)
        for q, (ty, own, _) in enumerate(g):                                                       # (nor does a belt between two roadways end in a hair of itself: less than two feet wide it is roadway)
            if ty == 3: b = thorn.get(q, Q[q]); u = b.buffer(-.3, join_style=2).buffer(.3, join_style=2).intersection(b); h = [p for p in polys(b.difference(u)) if p.area > .12]; h and hair.extend(p.buffer(.02) for p in h) or None; h and thorn.__setitem__(q, off(b, one(h)))
        for q, (ty, own, r) in enumerate(g):                                                       # (an outline that crosses or touches itself is cut into triangles wrongly: some of it is missing on the page, some lies beside it)
            if ty not in (4, 8) and q not in thorn and not Polygon(r[0], [x for x in r[1:] if len(x) > 2]).is_valid: thorn[q] = Q[q]
        own_r = one([q for (ty, _, _), q in zip(g, Q) if ty == 0]); crack = off(own_r.buffer(.2, join_style=2).buffer(-.2, join_style=2), one([own_r, rest])); hair += [p.buffer(.02) for p in polys(crack) if p.area > .04]      # (between two roadways side by side a slit a hand wide, with the earth in it)
        paved = one([q for (ty, _, _), q in zip(g, Q) if ty != 8] + new + lawn); fill = {}                 # (a hole in the pavement, bare earth no larger than a room with paving all round it and no house on it: of the sort that lies round it)
        for e in [p for w in polys(paved) for r_ in w.interiors for p in polys(off(off(Polygon(r_), paved), built[k].intersection(box(*w.bounds)))) if .1 < p.area < 30 and p.buffer(-.05).area > .02]:
            b = e.buffer(.06); w = [(b.intersection(Q[q]).area, q) for q, (ty, _, _) in enumerate(g) if ty not in (4, 8) and Q[q].distance(e) < .06]; r_ = [x for x in w if g[x[1]][0] == 0]; w = [x for x in w if g[x[1]][0]]; N['holes'] += 1
            if not w or sum(x[0] for x in r_) > .7 * sum(x[0] for x in r_ + w): hair.append(e.buffer(.02))
            else: fill.setdefault(max(w)[1], []).append(e)
        N['thorns'] += len(thorn); N['cracks'] += len(hair); more_[k] = hair
        if not new and not thorn and not hair and not fill and not lawn: continue
        walks = [q for q, (ty, _, _) in enumerate(g) if ty == 1]; N['places'] += len(new); N['walk'] += sum(e.area for e in new); add = fill
        for e in new:
            b = e.buffer(.06); w = [(q, b.intersection(Q[q]).area) for q in walks]; w = [q for q in w if q[1] > .004]
            if w: add.setdefault(max(w, key=lambda q: q[1])[0], []).append(e)
            else: n_ = min(walks, key=lambda q: Q[q].distance(e)) if walks else None; add.setdefault(('new', g[n_][1] if n_ is not None and Q[n_].distance(e) < 40 else 3), []).append(e)
        rings = lambda p: [np.array(p.exterior.coords)[:-1], *(np.array(h.coords)[:-1] for h in p.interiors if Polygon(h).area > .02)]; grid = lambda p: polys(shapely.set_precision(p, .05)); o = []      # (on the net the corners are kept in, so that nothing crosses once they are rounded)
        for q, (ty, own, r) in enumerate(g):
            if q not in add and q not in thorn: o.append((ty, own, r)); continue
            u = one([thorn.get(q, Q[q]), *add.get(q, [])]); u = u.buffer(.03, join_style=2).buffer(-.07, join_style=2).buffer(.04, join_style=2) if ty in (1, 3, 5) else u; u = off(u, one([x for y, ((ty_, _, _), x) in enumerate(zip(g, Q)) if y != q and ty_ != 8]))
            o += [(ty, own, rings(e)) for p in polys(u) if p.area > .2 for e in grid(p.simplify(.02))]
        o += [(0, 0, rings(e)) for p in hair for e in grid(p) if e.area > .02]
        for q, es in add.items():
            if isinstance(q, tuple): o += [(1, q[1], rings(e)) for p in polys(one(es)) if p.area > .35 for e in grid(p.simplify(.02))]
        o += [(5, 0, rings(e)) for p in lawn for e in grid(p.simplify(.02)) if e.area > 1]
        U.lay(t, o)
    print('walks:', {a: round(b) for a, b in N.items()}, round(time.time() - t0), 's', flush=True)
    for k, h in more_.items():
        if h: road[k] = one([road[k], *h])                                                         # (what has just become roadway)
    G = {k: U.ground(t) for k, t in S.items()}; print('houses known by name that the roadway gives way to: %d, in %d squares' % recede(S, G, road, around, lambda m: f'{math.floor(m[0] * 2 + .5)},{math.floor(m[1] * 2 + .5)}' in plots or np.hypot(*(byname - m).T).min() < .35, TOLD_, solid, polys, off, one, U.lay), round(time.time() - t0), 's', flush=True)
    alone = stray(S, road, polys); print('pieces of roadway that hang together with no street: %d, %d m2' % (len(alone), sum(p.area for p in alone)), round(time.time() - t0), 's', flush=True)
    for i in range(4):                                                                             # (what one cut leaves behind may be thin again)
        G = {k: U.ground(t) for k, t in S.items()}; n = shave(S, G, road, around, solid, polys, off, one, U.lay, () if i else alone); print('slivers of kerb in a roadway: %d, cuts of asphalt in a walk: %d' % tuple(n), round(time.time() - t0), 's', flush=True)
        if sum(n) < 9: break
    G = {k: U.ground(t) for k, t in S.items()}; print('kerbs that jumped aside: %d, in %d squares' % taper(S, G, road, around, {k for k in TOLD_ if D[f'{k[0]}_{k[1]}'].get('gout')}, solid, polys, off, one, U.lay), round(time.time() - t0), 's', flush=True); G = {k: U.ground(t) for k, t in S.items()}
    # what stands singly: a pole out in a lane goes to its side (hard against the houses, where there is no more room), one on a roadway to the walk beside it, a tree in the water ashore
    lane = {k: one([solid(r) for ty, _, r in g if ty == 2]) for k, g in G.items()}; lake = {k: one([solid(r) for ty, _, r in g if ty == 4]) for k, g in G.items()}; M = {'poles': 0, 'trees': 0, 'felled': 0, 'out of houses': 0, 'onto a walk': 0}; walk = {k: one([solid(r) for ty, _, r in g if ty in (1, 3)]) for k, g in G.items()}
    RAD = np.arange(.2, 9.1, .2); FAN = np.concatenate([np.stack([r * np.cos(a := np.arange(n := max(12, int(r * 14))) / n * 2 * np.pi), r * np.sin(a)], 1) for r in RAD]); CLOSE, STEP_ = int((np.hypot(*FAN.T) < 2.55).sum()), int((np.hypot(*FAN.T) < 1.15).sum())      # (places round a spot, the nearest first)
    for k, t in those:
        o = np.array([k[0] * TS, k[1] * TS]); sq = box(*o, *(o + TS)).buffer(10, join_style=2); R = around(k, road, sq); L = around(k, lane, sq); W = around(k, lake, sq); B = around(k, built, sq); hard = one([R, L]); stay = np.ones(len(t['tp']), bool)
        for w, no, deep, out in (('sp', L, .35, .12), ('tp', L, .35, .15)):                        # out in a lane: to its side
            no = flat(no)
            if no.is_empty or not len(t[w]): continue
            P = shapely.points(t[w] / 100. + o); e = no.boundary
            for i in np.flatnonzero(shapely.contains(no, P)):
                if P[i].distance(e) <= deep: continue
                a = shapely.shortest_line(P[i], e); (x, z), (X, Z) = a.coords[0], a.coords[-1]; d = max(a.length, 1e-6); to = lambda by: (X + (X - x) / d * by, Z + (Z - z) / d * by); q = to(out); q = to(-.15) if shapely.contains_xy(one([B, R]), *q) else q
                M['poles' if w == 'sp' else 'trees'] += 1; t[w][i] = np.round((np.array(q) - o) * 10).astype(int) * 10
        for w, foot, room in (('sp', .2, (.5, .34, .22)), ('tp', .28, (.7, .45, .3))):            # with a foot on a roadway, a tree in the water: to the nearest dry spot with room for it
            if not len(t[w]): continue
            wet = one([R.buffer(foot), W]) if w == 'tp' else flat(R.buffer(foot)); C = t[w] / 100. + o; inn = np.flatnonzero(shapely.contains_xy(wet, C)) if not wet.is_empty else []; bars = {}
            for i in inn:
                for m in room:
                    if m not in bars: bars[m] = one([R.buffer(m), W, B, L]); shapely.prepare(bars[m])
                    near_ = C[i] + FAN; ok = np.flatnonzero(~shapely.contains_xy(bars[m], near_) & ((near_ > o) & (near_ < o + TS)).all(1))
                    if len(ok) and (m == room[-1] or np.hypot(*FAN[ok[0]]) < 5): t[w][i] = np.round((near_[ok[0]] - o) * 10).astype(int) * 10; M['poles' if w == 'sp' else 'trees'] += 1; break
                else:
                    if w == 'tp': stay[i] = False; M['felled'] += 1
        for w in ('sp', 'tp'):                                                                     # within a house, though there is a dry spot with room for it beside: out before the wall (a tree in the middle of a block stays: a crown over the roofs is what one sees there)
            C = t[w] / 100. + o; inn = np.flatnonzero(shapely.contains_xy(B, C)) if len(C) and not B.is_empty else []; full = None
            for i in inn:
                if full is None: full = one([R.buffer(.42), W, B.buffer(.42, quad_segs=3), L.buffer(-.28)]); shapely.prepare(full)
                near_ = C[i] + FAN[:CLOSE]; ok = np.flatnonzero(~shapely.contains_xy(full, near_) & ((near_ > o) & (near_ < o + TS)).all(1))
                if len(ok): t[w][i] = np.round((near_[ok[0]] - o) * 10).astype(int) * 10; M['out of houses'] += 1
            for i in np.flatnonzero(shapely.contains_xy(L, C)) if len(C) and not L.is_empty else []:      # in an alley's mouth, though there is a walk within a step beside it: onto the walk
                near_ = C[i] + FAN[:STEP_]; ok = np.flatnonzero(shapely.contains_xy(walk[k].buffer(-.37), near_) & ~shapely.contains_xy(B.buffer(.36), near_) & ~shapely.contains_xy(R.buffer(.42), near_)) if not walk[k].is_empty else []
                if len(ok): t[w][i] = np.round((near_[ok[0]] - o) * 10).astype(int) * 10; M['onto a walk'] += 1
            for i, (x, z) in enumerate(t[w] / 100. + o) if len(t[w]) else []:
                to = ASIDE.get((round(float(x), 1), round(float(z), 1)))
                if to: t[w][i] = np.round((np.array(to) - o) * 10).astype(int) * 10; M['out of houses'] += 1
        t['tp'], t['tk'] = t['tp'][stay], t['tk'][stay]
    M.update(apart(those, around, road, lane, lake, built, walk))
    # a wall or a fence ends at the kerb of a roadway that it would cross (the rails of a flyover's ramps, drawn on the map's ground, lay across the street below)
    M['walls'] = 0; rail = railway()                                                                 # (nor does one run across the railway, or over the asphalt a street has where it crosses that)
    for k, t in those:
        if not len(t['fn']): continue
        o = np.array([k[0] * TS, k[1] * TS]); L_ = np.split(t['fp'] / 100. + o, np.cumsum(t['fn'].astype(int))[:-1]); R = flat(around(k, road, box(*o, *(o + TS)).buffer(2, join_style=2)).union(rail.intersection(box(*o, *(o + TS))))); deep = R.buffer(-.55); new = []; hit = False
        if R.is_empty: continue
        shapely.prepare(R)
        for q, kd in zip(L_, t['fk']):
            l = shapely.linestrings(q) if len(q) > 1 else None
            out = [p for p in getattr(l.intersection(R), 'geoms', [l.intersection(R)]) if p.geom_type == 'LineString' and not p.is_empty and p.intersects(deep)] if l is not None and shapely.intersects(R, l) else []      # (hard by the edge it stands where it stands)
            if not out: new.append((q, kd)); continue
            hit = True; M['walls'] += 1; r = l.difference(shapely.union_all(out).buffer(.15)); new += [(np.array(p.coords), kd) for p in getattr(r, 'geoms', [r]) if p.geom_type == 'LineString' and p.length > 1.5]
        if hit: t['fp'] = np.concatenate([np.round((q - o) * 10).astype(int) * 10 for q, _ in new] or [np.zeros((0, 2), int)]); t['fn'] = np.array([len(q) for q, _ in new], np.uint8); t['fk'] = np.array([kd for _, kd in new], np.uint8)
    print('standing singly:', M, round(time.time() - t0), 's', flush=True)
    if see: return S, N
    size = [0, 0]
    for f, ks in F.items(): size[0] += os.path.getsize(f); size[1] += U.write(f, [S[k] for k in ks])
    for f, t in zip(lists, texts):
        u = WHERE.sub(lambda q: next((f'[{b[0]:.1f}, {b[1]:.1f}, ' for a, b in went if abs(a[0] - float(q[1])) < .01 and abs(a[1] - float(q[2])) < .01), q[0]), t)
        if u != t: open(f, 'w').write(u); print('moved in', os.path.basename(f))
    json.dump(FR, open(CITY + '/fronts.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('written:', size[0] // 1000, '→', size[1] // 1000, 'kB', round(time.time() - t0), 's')
if __name__ == '__main__': main('--see' in sys.argv, '--near' in sys.argv, '--single' in sys.argv)
