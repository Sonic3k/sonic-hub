"""what kerbside.py does last with the trees, poles and lamps of the city's own squares, once each has its dry spot: none stands in another, none in the way of an alley, and the arm of a steel lamp reaches out over a roadway.
Of two trunks nearer than eighty centimetres (one tree told twice, by the map and by the row that was guessed) the lower goes, of two steel lamps nearer than three metres one. A pole with its foot in a trunk, a trunk or a pole in the way of an alley where that
crosses the walk to its roadway: to the nearest free spot on the same walk, four metres off at most. A steel lamp whose arm hangs over a walk though a roadway is near turns to it. (The same for what is written down: setdown.mjs; the measures are those of tools/city-ground.mjs: crowd, mouths, unlit.)"""
import math, numpy as np, shapely; from shapely.geometry import Point, box; from shapely.strtree import STRtree; from scipy.spatial import cKDTree
TS = 200.; TWIN, SAME, POLE = .85, 3., .13; RING_ = np.arange(.2, 4.01, .2); FAN = np.concatenate([np.stack([r * np.cos(a := np.arange(n := max(12, int(r * 14))) / n * 2 * np.pi), r * np.sin(a)], 1) for r in RING_])
BREAST = np.array([.039, .05, .026, .03, .06, .028, .02, .088, .096, .023, .039, .066, .083, .052, .015, .055, .087, .175, .023, .02, .063])      # how far a trunk reaches from its middle at breast height, a share of the tree's height, by its sort (tools/city-ground.mjs: TRUNK)
trunk = lambda tk: np.clip(np.asarray(tk)[:, 1] * .002, .08, .5)                                    # (how thick at its foot: a fiftieth of its height, half across; tk: sort, height in decimetres, throw)
arm = lambda a, l: np.stack([np.sin(a) * l, -np.cos(a) * l], -1)                                    # (which way an arm of the length l points)

def apart(those, around, road, lane, lake, built, walk):
    M = {'told twice': 0, 'apart': 0, "out of an alley's way": 0, 'turned to the roadway': 0, 'no room': 0, 'in from the kerb': 0, 'grown less': 0}; O = {k: np.array([k[0] * TS, k[1] * TS]) for k, _ in those}; at = dict(those); roads = {}
    def near(k):                                                                                    # the roadways of a square and ten metres about it
        if k not in roads: roads[k] = around(k, road, box(*O[k], *(O[k] + TS)).buffer(10, join_style=2)); shapely.prepare(roads[k])
        return roads[k]
    def lot(w, more): ks = [k for k, t in those if len(t[w])]; return [(k, i) for k in ks for i in range(len(at[k][w]))], np.concatenate([at[k][w] / 100. + O[k] for k in ks]), np.concatenate([at[k][more] for k in ks]).astype(float)
    def fell(w, more, who):
        by = {}; [by.setdefault(k, []).append(i) for k, i in who]; M['told twice'] += len(who)
        for k, l in by.items(): t = at[k]; keep = np.ones(len(t[w]), bool); keep[l] = False; t[w], t[more] = t[w][keep], t[more][keep]
    lit = lambda k, C, a: np.min([shapely.distance(near(k), shapely.points(C + arm(a, l))) for l in (1.7, 2.4)], 0) if not near(k).is_empty else np.zeros(len(C))      # (how far off the roadway the head hangs: 0, over it)
    who, C, K = lot('tp', 'tk'); no = set()
    for i, j in sorted(cKDTree(C).query_pairs(TWIN)):
        if i not in no and j not in no: no.add(i if K[i][1] < K[j][1] else j)
    fell('tp', 'tk', [who[i] for i in no]); who, C, K = lot('sp', 'sk'); no = set(); S = np.flatnonzero(K[:, 0] == 1)
    for i, j in sorted(cKDTree(C[S]).query_pairs(SAME)):
        i, j = int(S[i]), int(S[j])
        if i not in no and j not in no: a, b = (float(lit(who[q][0], C[q:q + 1], K[q:q + 1, 1] / 255 * 2 * np.pi)[0]) for q in (i, j)); no.add(i if a > b else j)      # (the one whose arm reaches out stays)
    fell('sp', 'sk', [who[i] for i in no])
    _, T, TK = lot('tp', 'tk'); _, P, _ = lot('sp', 'sk'); thick = trunk(TK); trunks, posts = cKDTree(T), cKDTree(P); went = {True: [], False: []}      # (went: where trunks, and poles, have just been put)
    free = lambda p, q, tree: all(math.dist(X[m], p) >= room or (mine and math.dist(X[m], q) < .02) for X, K, mine, room in ((T, trunks, tree, 2. if tree else .95), (P, posts, not tree, .95 if tree else .6)) for m in K.query_ball_point(p, 2.1)) and all(math.dist(r, p) >= (2. if tree and x else .95 if tree or x else .6) for x in (True, False) for r in went[x][-400:])
    for k, t in those:
        o = O[k]; sq = box(*o, *(o + TS)); W = walk[k]; pieces = []; a = 0; full = None
        if not W.is_empty:
            shapely.prepare(W)
            for n, w, kd in zip(t['wn'], t['ww'], t['wk']):                                          # where a way goes out over the walk to its roadway (one that runs along a walk comes to none within fourteen metres)
                l = t['wp'][a:a + n] / 100. + o; a += int(n)
                if kd & 24 or n < 2 or not W.intersects(l := shapely.linestrings(l)): continue
                x = l.intersection(W)
                for p in getattr(x, 'geoms', [x]):
                    if p.geom_type == 'LineString' and .3 < p.length < 14 and (Point(p.coords[0]).distance(near(k)) < .3) != (Point(p.coords[-1]).distance(near(k)) < .3): pieces.append((p, w / 20.))
        ways = STRtree([p for p, _ in pieces]) if pieces else None
        for w, tree in (('sp', False), ('tp', True)):
            if not len(t[w]): continue
            C = t[w] / 100. + o; ill = np.zeros(len(C), int)
            if not tree: d, j = trunks.query(C); ill[d < thick[np.minimum(j, len(thick) - 1)] + POLE] = 1
            if ways is not None: q, j = ways.query(shapely.points(C), predicate='dwithin', distance=.7); d = shapely.distance(shapely.points(C[q]), np.array([p for p, _ in pieces])[j]); ill[q[d < np.minimum(.7, np.array([h for _, h in pieces])[j] * .6)]] = 2
            for i in np.flatnonzero(ill):
                q = C[i]
                if full is None: r = sq.buffer(10, join_style=2); full = shapely.union_all([near(k).buffer(.42), around(k, lake, r), around(k, built, r).buffer(.42, quad_segs=3), around(k, lane, r).buffer(-.28), *[p.buffer(h + .3) for p, h in pieces]]); shapely.prepare(full); edge = shapely.boundary(near(k))
                N = q + FAN; ok = np.flatnonzero(~shapely.contains_xy(full, N) & ((N > o) & (N < o + TS)).all(1))
                if not tree and t['sk'][i][0] == 1 and len(ok): ok = ok[shapely.distance(edge, shapely.points(N[ok])) < max(1., shapely.distance(edge, Point(q)) + .2)]      # (a lamp of steel stays by its kerb)
                for c in ok:
                    if free(N[c], q, tree): t[w][i] = np.round((N[c] - o) * 10).astype(int) * 10; went[tree].append(N[c]); M['apart' if ill[i] == 1 else "out of an alley's way"] += 1; break
                else: M['no room'] += 1
        # a big trunk set hard by the kerb would come out over the roadway: in from it, or, where the walk is as narrow as its foot, to the walk's middle and no higher than fits there
        if len(t['tp']) and not near(k).is_empty:
            C = t['tp'] / 100. + o; b = BREAST[np.minimum(t['tk'][:, 0] & 31, 20)] * t['tk'][:, 1] / 10.; d = shapely.distance(near(k), shapely.points(C))
            for i in np.flatnonzero((d < b - .06) & (d > 0)):
                N = C[i] + FAN[np.hypot(*FAN.T) < 1.7]; e = shapely.distance(near(k), shapely.points(N)); wall = shapely.distance(around(k, built, box(*(C[i] - 4), *(C[i] + 4))), shapely.points(N)); on = shapely.contains_xy(W, N) & ((N > o) & (N < o + TS)).all(1) & (wall > .3)
                fit = np.flatnonzero(on & (e > b[i] + .06)); fit = [c for c in fit if free(N[c], C[i], True)][:1]
                if fit: t['tp'][i] = np.round((N[fit[0]] - o) * 10).astype(int) * 10; went[True].append(N[fit[0]]); M['in from the kerb'] += 1; continue
                c = max(np.flatnonzero(on), key=lambda c: min(e[c], .9) - .02 * math.dist(N[c], C[i]), default=None) if on.any() else None
                if c is not None and e[c] > d[i] + .05 and free(N[c], C[i], True): t['tp'][i] = np.round((N[c] - o) * 10).astype(int) * 10; went[True].append(N[c]); room = e[c]
                else: room = d[i]
                t['tk'][i][1] = max(30, min(int(t['tk'][i][1]), int((room + .04) / BREAST[min(int(t['tk'][i][0]) & 31, 20)] * 10))); M['grown less'] += 1
        s = np.flatnonzero(t['sk'][:, 0] == 1) if len(t['sp']) else []
        if len(s) and not near(k).is_empty:
            C = t['sp'][s] / 100. + o
            for i in np.flatnonzero(lit(k, C, t['sk'][s, 1] / 255. * 2 * np.pi) > .01):
                l = shapely.shortest_line(Point(C[i]), near(k)); (x, z), (X, Z) = l.coords[0], l.coords[-1]
                if not .05 < l.length < 4: continue
                t['sk'][s[i]][1] = round(math.atan2(X - x, z - Z) / (2 * math.pi) * 255) % 255; M['turned to the roadway'] += 1; p = np.array([X, Z]) - np.array([X - x, Z - z]) / l.length * .6
                if l.length > 1.3 and free(p, C[i], False) and shapely.contains_xy(W, *p): t['sp'][s[i]] = np.round((p - o) * 10).astype(int) * 10; went[False].append(p)      # (and up to its kerb, where that has moved away from it)
    return M
