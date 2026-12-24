"""python3 roads.py : the streets that are built, and the alleys he may walk into → ../out/roads.pkl: a list of dicts {id, name, cls, kind: big|mid|small|alley, one, p (n, 2), lanes, w (given), bridge, tunnel, layer}"""
import re, json, pickle, collections, heapq, numpy as np, shapely; from shapely.geometry import Polygon, LineString, Point; from shapely.strtree import STRtree; import base as B; from frame import *
BOX = (20.968, 105.750, 21.095, 105.875)                                          # south, west, north, east: the inner city
HOME = [(21.0395, 105.8095), (21.0385, 105.8240), (21.0322, 105.8250), (21.0262, 105.8240), (21.0218, 105.8180), (21.0238, 105.8105), (21.0300, 105.8078), (21.0345, 105.8085)]   # his own quarter: every alley of it
ALLEY = re.compile(r'^(ngõ|ngách|hẻm|kiệt|ngo|ngach)\b', re.I); BIG = {'motorway', 'trunk', 'primary', 'secondary', 'motorway_link', 'trunk_link', 'primary_link', 'secondary_link'}; MID = {'tertiary', 'tertiary_link'}; SMALL = {'residential', 'unclassified', 'living_street', 'pedestrian', 'service', 'busway'}
# opened after June 2013 (the heights are of 2016: what was opened later still has houses on it there, and goes by that)
LATER = ['Võ Chí Công', 'Vành đai 2,5', 'Vành đai 2 trên cao', 'Trần Phú - Kim Mã', 'Hoàng Cầu', 'Đường Vành đai 1', 'Nguyễn Hoàng Tôn kéo dài']
FREE = [-20000000]
def keep_step(o, p):
    """a way gets new points among which its old ones still are: its nodes keep step with them (a point put in between has a number nobody shares)"""
    q, n, j = np.asarray(o['p'], float), [], 0
    for a in p:
        if j < len(q) and np.hypot(*(a - q[j])) < 1e-6: n.append(o['nodes'][j]); j += 1
        else: FREE[0] -= 1; n.append(FREE[0])
    assert j == len(q), (o['id'], j, len(q)); o['p'], o['nodes'] = p, n
def join(o):
    """Vạn Bảo as the film measured it (places/ha-noi/walk.js: KERB, FRONT) lies up to 4 m off the map's line: within the estate the ways are laid on it, and led back to the map's over 45 m beyond"""
    p = np.asarray(o['p'], float)
    if p[:, 0].max() < -20 or p[:, 0].min() > 80 or p[:, 1].max() < -110 or p[:, 1].min() > 95: return
    zm = [-140., -123.9, -86, -62.3, -44, -23.1, 8.5, 22, 35.6, 43.4, 73, 95.6, 106.8, 125]; xm = [12.6, 12.4, 15.8, 17.6, 18.9, 20.4, 24.2, 26.2, 28.2, 27.7, 33.4, 39.4, 42.1, 46]; k = lambda z: np.interp(z, [-62, -14, 14, 27, 43, 98], [19.2, 20.8, 20.8, 21.7, 22.6, 28.2]); f = lambda z: np.interp(z, [-62, -40.8, -28.5, -24.3, -19.8, -16, -14.1, -11.5, 14.6, 16.8, 23.8, 24.4, 30, 43, 98], [24.6, 25.6, 26.25, 26.65, 26.7, 26.85, 26.75, 26.62, 28.84, 28.9, 28.9, 28.0, 28.1, 28.8, 35.4]); q = [p[:1]]
    for a, b in zip(p[:-1], p[1:]): n = max(1, int(np.hypot(*(b - a)) // 8) if min(a[1], b[1]) < 95 and max(a[1], b[1]) > -110 else 1); q.append(a + (b - a) * (np.arange(1, n + 1) / n)[:, None])
    p = np.concatenate(q); keep_step(o, p.copy()); z = p[:, 1]; c = np.clip(z, -62, 47); d = (k(c) + f(c) - 1) / 2 - np.interp(c, zm, xm); w = np.clip(1 - np.maximum(-62 - z, z - 47) / 45, 0, 1); w = w * w * (3 - 2 * w); s = d * w * np.exp(-((p[:, 0] - np.interp(z, zm, xm)) / 14) ** 2); p[:, 0] += s; o['p'] = p
def then(out, spare):
    """the streets of June 2013 (../data/roads13.json: read off the picture from the air of 13/6/2013): what was not there goes, what was narrower gets its width, two roadways the green they had between them, as far as
    the houses beside them leave room; the belts of old trees on Phố Kim Mã that the metro has taken since, the hoardings round what was being built → ../out/belts.json"""
    drop, new, trees, green, sheets, wide, paths = set(), [], [], [], [], [], []; line = lambda l: ll2f(np.array(l)[:, 0], np.array(l)[:, 1]); rng = np.random.default_rng(13)
    z = np.load('../out/houses.npz'); xy, off = z['xy'].astype(float), z['off']; HP = shapely.make_valid(np.array([Polygon(xy[off[i]:off[i + 1]]) if z['h'][i] >= 2 and off[i + 1] - off[i] > 2 else Polygon() for i in range(len(off) - 1)])); HT = STRtree(HP)
    def off_to(p, u, S, far):      # from each point the way u looks: how far to the nearest of these shapes
        o = np.full(len(p), np.nan)
        for i in range(len(p)):
            r = LineString([p[i], p[i] + u[i] * far]); q = Point(p[i]); x = [g.intersection(r).distance(q) for g in (S(r) if callable(S) else S) if g.intersects(r)]; o[i] = min(x) if x else np.nan
        return o
    def square(p): t = np.gradient(p, axis=0); t /= np.maximum(np.hypot(*t.T), 1e-6)[:, None]; return np.stack([-t[:, 1], t[:, 0]], 1)
    fine = lambda p, s=8.: shapely.get_coordinates(shapely.segmentize(LineString(p), s))
    for k, r in enumerate(json.load(open(B.D + 'roads13.json'))):
        ids, nm = set(r['ids']), r['name']
        if r['do'] in ('none', 'site', 'line'): drop |= ids
        if r['do'] == 'site' and nm.startswith('flyover'): sheets += [np.round(fine(o['p']) + square(fine(o['p'])) * s * 5.8, 1).ravel().tolist() for o in out if o['id'] in ids for s in (1, -1)]
        if r['do'] == 'line': new.append(dict(id=-1000 - k, name='Phố Kim Mã', cls='primary' if r['w'] > 12 else 'residential', kind='big' if r['w'] > 12 else 'small', one=0, round=False, p=line(r['line']), nodes=[-(k * 1000 + i + 1) for i in range(len(r['line']))], lanes=None, w=float(r['w']), bridge=False, tunnel=False, layer=0, foot=False, access=None, surface='asphalt', then=1))
        if r['do'] != 'narrow': continue
        if ids: [o.update(w=float(r['w']), then=1) for o in out + spare if o['id'] in ids]; continue
        s = nm.split(',')[0]; east = 'from Vạn Bảo to Núi Trúc' in nm; drop |= {706486128, 967878670} if east else set()      # (the second roadway to the west, laid through the belt of trees with the metro, 2016-2017)
        L = [o for o in out if o['name'] == s and not o['bridge'] and not o['tunnel'] and not o['round'] and o['id'] not in drop and (not east or (o['p'][:, 0].min() > 180 and o['p'][:, 0].max() < 1120))]; med = r.get('median', 0)
        for o in L: o.update(w=float(r['w']), then=1)
        if not med: continue
        was = {o['id']: LineString(o['p']) for o in L if o['one']}
        for o in L:
            if o['id'] not in was or len(o['p']) < 2 or was[o['id']].length < 25: continue
            p = fine(o['p'], 12.); keep_step(o, p); n = square(p); d = off_to(p, -n, [g for i, g in was.items() if i != o['id']], 48)      # (one keeps to the right here: the other roadway lies to the left)
            if np.isnan(d).mean() > .5: continue
            i = np.arange(len(p)); d = np.interp(i, i[~np.isnan(d)], d[~np.isnan(d)]); room = np.nan_to_num(off_to(p, n, lambda r_: HP[HT.query(r_, 'intersects')], 45), nan=45.) - r['w'] / 2 - 3.2; m = np.clip(np.minimum((med + r['w'] - d) / 2, room), 0, None); m = np.array([m[max(0, a - 2):a + 3].min() for a in i]); m = np.convolve(np.pad(m, 2, 'edge'), np.ones(5) / 5, 'valid'); o['p'] = p + n * m[:, None]
        if east: wide += [o for o in L if o['id'] in was]
    # two rows of great trees between the roadways of Phố Kim Mã, where there is room for them
    for o in wide:
        if o['p'][-1][0] < o['p'][0][0] or LineString(o['p']).length < 25: continue
        p = fine(o['p'], 1.); n = square(p); p = p[::3]; n = n[::3]; d = off_to(p, -n, [LineString(q['p']) for q in wide if q is not o], 60)
        # and the ground under them: grey squares where the buses stop; before that a lawn with a strip of red bricks along the northern kerb (his pictures of 8/2010 to 11/2010)
        for east_, k, near, far in ((True, 3, .3, .3), (False, 4, None, .25)):
            use = np.nan_to_num(d, nan=0) - o['w'] > 2.4; use &= (p[:, 0] >= 330) == east_
            for r in np.split(np.flatnonzero(use), np.flatnonzero(np.diff(np.flatnonzero(use)) > 1) + 1):
                if len(r) > 1: a = p[r]; u = n[r]; D = d[r][:, None]; lo = a - u * (o['w'] / 2 + near) if near else a - u * (D - o['w'] / 2 - 1.5); paths.append([k, np.round(np.r_[lo, (a - u * (D - o['w'] / 2 - far))[::-1]], 1).ravel().tolist()])
        p, n, d = p[::3], n[::3], d[::3]
        for a, u, D in zip(p, n, d):
            h = (D - o['w']) / 2
            if not h > 1.2: continue
            for s in ((-1, 1) if h > 3.4 else (0,)): c = a - u * (D / 2 + s * min(5.5, h - 2.)) + rng.normal(0, .5, 2); trees.append([round(float(c[0]), 1), round(float(c[1]), 1), 0, round(float(rng.uniform(16, 22) if h > 3.4 else rng.uniform(13, 17)), 1), int(rng.integers(256))])
    gone = {n for o in out + spare if o['id'] in drop for n in o['nodes']}; nl = [LineString(o['p']) for o in new]
    for o in out + spare:            # what ended at a street that has moved goes on as far as it
        if o['id'] in drop: continue
        for e in (0, -1):
            if o['nodes'][e] in gone and nl:
                q = Point(o['p'][e]); g = min(nl, key=lambda l: l.distance(q)); d = g.distance(q)
                if 1 < d < 45: x = np.array(g.interpolate(g.project(q)).coords); o['p'] = np.r_[x, o['p']] if e == 0 else np.r_[o['p'], x]; o['nodes'] = [-9000000 - o['id']] + list(o['nodes']) if e == 0 else list(o['nodes']) + [-9000001 - o['id']]
    if len(new) == 2:                # the belt between Phố Kim Mã and the lower street north of it
        a, b = sorted(new, key=lambda o: -o['w']); la, lb = LineString(a['p']), LineString(b['p']); s = np.arange(6, la.length - 4, 8.); A = np.array([la.interpolate(v).coords[0] for v in s]); Q = np.array([lb.interpolate(lb.project(Point(v))).coords[0] for v in A]); u = Q - A; h = np.hypot(*u.T); ok = h > 20; A, u, h = A[ok], u[ok] / h[ok][:, None], h[ok]; lo, hi = A + u * 11.5, A + u * (h - 5.2)[:, None]; green.append(np.round(np.r_[lo, hi[::-1]], 1).ravel().tolist()); m = h * .5 + 3.2; paths.append([3, np.round(np.r_[A + u * (m - 1.)[:, None], (A + u * (m + 1.)[:, None])[::-1]], 1).ravel().tolist()])      # (and the walk through it)
        for q, w, g in zip(A, u, h):
            for e in np.arange(14., g - 6.5, 7.5): c = q + w * (e + (0 if abs(e - g * .5 - 3.2) > 2.4 else 2.6 * np.sign(e - g * .5 - 3.2 + .01))) + rng.normal(0, .6, 2); trees.append([round(float(c[0]), 1), round(float(c[1]), 1), 0, round(float(rng.uniform(15, 22)), 1), int(rng.integers(256))])
    if len(new) == 2: new.append(meet_kim_ma({o['id']: o for o in out}, *sorted(new, key=lambda o: -o['w'])))
    json.dump(dict(trees=trees, green=green, sheets=sheets, paths=paths), open('../out/belts.json', 'w')); print(len(drop), 'ways of later years left out,', len(new), 'put back,', len(trees), 'great trees on Phố Kim Mã,', len(sheets), 'hoardings'); return [o for o in out if o['id'] not in drop] + new, [o for o in spare if o['id'] not in drop]
def bow(a, u, b, v, k=.42, n=9):
    """a smooth line from a, where it goes the way of u, to b, where it goes the way of v (without a itself)"""
    m = np.hypot(*(b - a)) * k; f = np.arange(1, n + 1)[:, None] / n; return (1 - f) ** 3 * a + 3 * (1 - f) ** 2 * f * (a + u * m) + 3 * (1 - f) * f * f * (b - v * m) + f ** 3 * b
def meet_kim_ma(at, wide, low, vb=28104599, nk=11838452, north=194422286, south=967878669, back=58., half=5.):
    """Phố Kim Mã at Vạn Bảo. West of it one carriageway of 20 m with a fence along its middle: two roadways that touch. The northern one of the eastern part goes over the crossing and bends into the northern half of it (the lower street
    ends on that half, further on), the southern half goes over the crossing into the southern one: one junction with its lights, where nobody has to cross another's way who goes straight on. Gives the eastward half as a way of its own"""
    unit = lambda v: v / max(np.hypot(*v), 1e-9); fresh = lambda n: [FREE.__setitem__(0, FREE[0] - 1) or FREE[0] for _ in range(n)]
    V = at[vb]; e = 0 if V['p'][0][1] > V['p'][-1][1] else -1; D = np.array(V['p'][e]); l = LineString(wide['p']); s = l.project(Point(D)); pt = lambda v: np.array(l.interpolate(v).coords[0]); way = lambda v: unit(pt(min(s, v + 4)) - pt(max(0, v - 4))); right = lambda u: np.array([-u[1], u[0]]); side = lambda v, k: pt(v) + right(way(v)) * k * half * min(1., v / 24)
    tee, mid = -7000001, -7000002; first = wide['nodes'][0]; T = side(s - back, -1); S = np.r_[np.arange(0, s - 12, 9.)]
    K = at[nk]; q, r = (K['p'][-2], K['p'][-1]) if np.hypot(*(K['p'][-1] - D)) < 2 else (K['p'][1], K['p'][0]); u = way(s - 6); a, b = right(u) @ (q - D), right(u) @ (r - D); Z = r + (q - r) * (half - b) / (a - b); k = len(K['p']) - 1 if np.hypot(*(K['p'][-1] - D)) < 2 else 1; K['p'] = np.insert(K['p'], k, Z, 0); K['nodes'] = [*K['nodes'][:k], mid, *K['nodes'][k:]]
    east = dict(wide, id=wide['id'] - 100, one=1, w=2 * half + .4, p=np.array([side(v, 1) for v in S] + [Z]), nodes=[first, *fresh(len(S) - 1), mid])
    W = np.arange(s - back - 9, 4, -9.); wide.update(one=1, w=2 * half + .4, p=np.array([T] + [side(v, -1) for v in W] + [pt(0)]), nodes=[tee, *fresh(len(W)), first])
    o = at[south]; m = LineString(o['p'][1:]); Q = np.array(m.interpolate(36.).coords[0]); h = unit(np.array(m.interpolate(40.).coords[0]) - Q); f = [j for j, v in enumerate(o['p']) if (v - Q) @ h > 3]; o.update(p=np.r_[Z[None], bow(Z, u, Q, h), o['p'][f]], nodes=[mid, *fresh(9), *(o['nodes'][j] for j in f)])
    u = -way(s - back); y = LineString(low['p']); apart = lambda v: y.distance(Point(side(v, -1))); v = next(v for v in np.arange(s - back, 0, -3.) if apart(v) > half + 4.5); lee = -7000003; o = wide; i = int(np.argmin(np.hypot(*(o['p'] - side(v + 14, -1)).T))); o['nodes'][i] = lee; Y = o['p'][i]      # (the lower street comes to it where the two draw apart)
    q = [j for j, r in enumerate(low['p']) if (r - side(v, -1)) @ u > 0]; low.update(p=np.array([low['p'][j] for j in q] + [Y]), nodes=[low['nodes'][j] for j in q] + [lee])
    o = at[north]; k = next(j for j, v in enumerate(o['nodes']) if v in V['nodes']); A = o['p'][k]; o.update(p=np.r_[o['p'][:k + 1], bow(A, unit(A - o['p'][k - 1]), T, u)], nodes=[*o['nodes'][:k + 1], *fresh(8), tee])
    return east
def main():
    W, N, R = B.ways(); hq = Polygon(ll2f([a for a, b in HOME], [b for a, b in HOME])); out, spare = [], []
    for w in W.values():
        t = w.get('tags', {}); h = t.get('highway'); g = w.get('geometry')
        if not h or not g or len(g) < 2 or h in ('construction', 'proposed', 'steps', 'raceway', 'corridor', 'elevator', 'platform', 'track', 'cycleway'): continue
        if h in ('footway', 'path') and (t.get('footway') in ('sidewalk', 'crossing', 'traffic_island', 'link', 'access_aisle') or t.get('crossing') or t.get('indoor') or t.get('golf')): continue
        la, lo = np.array([q['lat'] for q in g]), np.array([q['lon'] for q in g])
        if la.max() < BOX[0] or la.min() > BOX[2] or lo.max() < BOX[1] or lo.min() > BOX[3]: continue
        p = ll2f(la, lo); n = t.get('name', ''); al = bool(ALLEY.match(n)); kind = 'big' if h in BIG else 'mid' if h in MID else 'small' if (h in SMALL and n and not al) else 'alley'
        o = dict(id=w['id'], name=n, cls=h, kind=kind, one={'yes': 1, '1': 1, '-1': -1}.get(t.get('oneway'), 1 if h in ('motorway',) or t.get('junction') == 'roundabout' else 0), round=t.get('junction') == 'roundabout', p=p, nodes=w['nodes'], lanes=int(re.match(r'\d+', t['lanes']).group()) if re.match(r'\d+', t.get('lanes', '')) else None, w=float(re.match(r'[\d.]+', t['width']).group()) if re.match(r'[\d.]+', t.get('width', '')) else None, bridge=t.get('bridge') not in (None, 'no'), tunnel=t.get('tunnel') not in (None, 'no'), layer=int(t.get('layer', 0) or 0) if re.match(r'^-?\d+$', str(t.get('layer', 0))) else 0, foot=h in ('footway', 'path'), access=t.get('access'), surface=t.get('surface'))
        if o['one'] == -1: o['p'] = p[::-1]; o['nodes'] = o['nodes'][::-1]; o['one'] = 1
        (out if kind != 'alley' else spare).append(o)
    print(len(out), 'ways of streets', len(spare), 'of alleys and paths')
    out, spare = then(out, spare)
    # what was not there yet in 2016 has houses on its middle in the heights of that year
    keep, gone = [], collections.Counter()
    for o in out:
        s = shapely.segmentize(LineString(o['p']), 4.); q = np.array(s.coords); q = q[:-1] + np.diff(q, axis=0) / 2 if len(q) > 1 else q; c = (B.height(q) > 3.).mean(); L = s.length
        if any(k in o['name'] for k in LATER if k in ('Võ Chí Công', 'Vành đai 2,5', 'Vành đai 2 trên cao', 'Trần Phú - Kim Mã')) or (c > .45 and L > 40 and not o['bridge'] and not o['tunnel'] and not o.get('then')): gone[o['name'] or '?'] += round(L); continue
        keep.append(o)
    print('left out, m:', gone.most_common(40)); out = keep
    # the alleys one may walk into: all of the estate's own quarter; elsewhere those that lead from a street to a place on a list (points.json: not in the repo)
    nd = {}; [nd.setdefault(i, tuple(q)) for o in out + spare for i, q in zip(o['nodes'], o['p'])]; G = collections.defaultdict(list); st = set()
    for k, o in enumerate(out + spare):
        for a, b in zip(o['nodes'][:-1], o['nodes'][1:]): l = float(np.hypot(*(np.array(nd[a]) - nd[b]))); G[a].append((b, l, k)); G[b].append((a, l, k))
        if o['kind'] != 'alley': st |= set(o['nodes'])
    P = [p for p in json.load(open(B.D + 'points.json')) if BOX[0] < p['lat'] < BOX[2] and BOX[1] < p['lon'] < BOX[3] and p['count'] >= 6]; ls = [LineString(o['p']) for o in out]; tr = STRtree(ls); las = [LineString(o['p']) for o in spare]; tra = STRtree(las); want = set(); far = 0
    for p in P:
        q = Point(ll2f(p['lat'], p['lon'])); i = tr.nearest(q); d = ls[i].distance(q)
        if d < 32: continue
        j = tra.nearest(q)
        if las[j].distance(q) > min(30, d): continue
        o = spare[j]; a0 = min(o['nodes'], key=lambda n: q.distance(Point(nd[n]))); dist = {a0: 0.}; prev = {}; H = [(0., a0)]; end = None
        while H:
            c, a = heapq.heappop(H)
            if a in st: end = a; break
            if c > dist[a] or c > 420: continue
            for b, l, k in G[a]:
                if c + l < dist.get(b, 1e9): dist[b] = c + l; prev[b] = (a, k); heapq.heappush(H, (c + l, b))
        if end is None: far += 1; continue
        a = end
        while a in prev: a, k = prev[a]; want.add(k - len(out)) if k >= len(out) else None
    def beside(o, l):      # a footpath along a street's kerb is its walk, not an alley
        return o['foot'] and np.mean([ls[tr.nearest(l.interpolate(v, normalized=True))].distance(l.interpolate(v, normalized=True)) < 13 for v in (.1, .3, .5, .7, .9)]) > .5
    mine = [o for i, o in enumerate(spare) if (i in want) or (not beside(o, las[i]) and hq.intersects(las[i]) and hq.intersection(las[i]).length > .5 * las[i].length and o['access'] not in ('private', 'no'))]; print(len(P), 'places on the list;', len(want), 'pieces of alley lead to them', far, 'not reached;', len(mine), 'pieces of alley in all,', round(sum(LineString(o['p']).length for o in mine) / 1000, 1), 'km')
    ids = {o['id'] for o in mine}; rest = [o for o in spare if o['id'] not in ids and not o['foot']]
    [join(o) for o in out + mine + rest]
    L = collections.Counter(); [L.update({o['kind']: LineString(o['p']).length / 1000}) for o in out]; print('km', {k: round(v) for k, v in L.items()}); pickle.dump(dict(streets=out, alleys=mine, rest=rest), open('../out/roads.pkl', 'wb'), 4)
if __name__ == '__main__': main()
