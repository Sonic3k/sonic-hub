"""python3 drawn.py [out.json] : the fronts that were read off photographs (../drawn/*.txt, one file a street) → ../../../world/city/drawn.json, by square, for the page's worker (engine/city/work.js: "fronts that were read off photographs").
Each line there says where along the street a house or a wall stands, what it looks like and in which years. Here it gets its place on the ground; the houses, walls and trees the city had guessed on the same ground are listed, to be left out.
Run again whenever the squares are packed anew (tiles.py, pack.py): what is left out goes by its number in its square."""
import json, math, os, re, subprocess, sys, collections, statistics; from shapely.geometry import Polygon, LineString, Point, box; from shapely.ops import unary_union; from shapely.prepared import prep; from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = HERE + '/../drawn/'; OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../../world/city/drawn.json'; TS = 200; Y0, Y1 = 2000, 2017
BOX = (1050, -2700, 2800, -300)                                                                    # the squares round the four streets
STREETS = {  # file: its name on the map, where it begins, which side is to the right of one's way along it
    'phan-dinh-phung': ('Phố Phan Đình Phùng', (1284, -1580), dict(south=1, north=-1)), 'quan-thanh': ('Phố Quán Thánh', (2521, -2026), dict(north=1, south=-1)), 'cua-bac': ('Phố Cửa Bắc', (1985, -1789), dict(east=1, west=-1)), 'hoang-dieu': ('Đường Hoàng Diệu', None, dict(west=1, east=-1)) }
TREES = dict(zip('xa-cu sau bang bang-lang phuong hoa-sua sao-den lieu loc-vung cau-vua muong da'.split(), range(12)))
PAVED = {'phan-dinh-phung': 6, 'quan-thanh': 6, 'cua-bac': 0, 'hoang-dieu': 3}                             # their walks, as the pictures of 2014 and 2017 have them (tiles.py: PAVE; 6: six-sided blocks of a dull red)
ROOF = dict(t_villa='steep', t_hip='tin', t_tile='old', t_temple='old')
tmp = '/tmp/squares.json'; subprocess.run(['node', HERE + '/squares.mjs', *map(str, BOX), tmp], check=True, stdout=subprocess.DEVNULL); C = json.load(open(tmp))

# ── the middle of each street, by the metre from its beginning ──
def even(l, step=2.):
    s = [0.]
    for a, b in zip(l, l[1:]): s.append(s[-1] + math.dist(a, b))
    o, k = [], 0
    for i in range(int(s[-1] / step) + 1):
        t = i * step
        while k + 1 < len(s) - 1 and s[k + 1] < t: k += 1
        f = (t - s[k]) / max(1e-6, s[k + 1] - s[k]); o.append((l[k][0] + (l[k + 1][0] - l[k][0]) * f, l[k][1] + (l[k + 1][1] - l[k][1]) * f))
    return o
def middle(name, start):
    L = [list(map(tuple, w['line'])) for w in C['ways'] if w['name'] == name]
    if start is None:                                                                              # two roadways: the middle between them, every ten metres of a straight line from end to end
        a, b = (1783, -1731), (2215, -550); d = (b[0] - a[0], b[1] - a[1]); n = math.hypot(*d); d = (d[0] / n, d[1] / n); r = collections.defaultdict(list)
        for q in [q for l in L for q in even(l, 1.)] + [p for l in L for p in l]: r[int(((q[0] - a[0]) * d[0] + (q[1] - a[1]) * d[1]) // 10)].append((q[1] - a[1]) * d[0] - (q[0] - a[0]) * d[1])
        return even([(a[0] + d[0] * (k * 10 + 5) - d[1] * m, a[1] + d[1] * (k * 10 + 5) + d[0] * m) for k in sorted(r) for m in [(min(r[k]) + max(r[k])) / 2]])
    near = lambda l, p: min(math.dist(l[0], p), math.dist(l[-1], p)); cur = min(L, key=lambda l: near(l, start)); L.remove(cur); out = cur[::-1] if math.dist(cur[-1], start) < math.dist(cur[0], start) else cur[:]
    while L:
        b = min(L, key=lambda l: near(l, out[-1]))
        if near(b, out[-1]) > 12: break
        L.remove(b); b = b if math.dist(b[0], out[-1]) <= math.dist(b[-1], out[-1]) else b[::-1]; out += [p for p in b if math.dist(p, out[-1]) > .3]
    return even(out)
class Street:
    def __init__(o, name, start): o.l = middle(name, start); o.len = 2 * (len(o.l) - 1)
    def at(o, s):
        l = o.l; i = max(0, min(len(l) - 2, int(s / 2))); f = s / 2 - i; a, b = l[max(0, i - 3)], l[min(len(l) - 1, i + 4)]; dx, dz = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dz); return l[i][0] + (l[i + 1][0] - l[i][0]) * f, l[i][1] + (l[i + 1][1] - l[i][1]) * f, dx / m, dz / m
    def p(o, s, v): x, z, dx, dz = o.at(s); return x - dz * v, z + dx * v                          # v metres to the right of the way along it
    def of(o, x, z): i = min(range(len(o.l)), key=lambda i: (o.l[i][0] - x) ** 2 + (o.l[i][1] - z) ** 2); X, Z, dx, dz = o.at(2 * i); return 2 * i + (x - X) * dx + (z - Z) * dz, (z - Z) * dx - (x - X) * dz

# ── what is written down ──
def years(w):
    m = re.fullmatch(r'(\d{4})?-(\d{4})?', w); return (int(m[1] or Y0), int(m[2] or Y1)) if m and (m[1] or m[2]) else None
def parse(f):
    side = None; out = []
    for n, line in enumerate(open(SRC + f + '.txt'), 1):
        w = line.split('#')[0].split() if line.startswith('#') else line.split()
        if not w: continue
        try:
            if w[0] == 'side': side = (STREETS[f][2][w[1]], float(w[2])); continue
            kind = w[0] if w[0] in ('wall', 'gate', 'keep', 'tree', 'clear', 'dry') else 'house'; w = w[1:] if kind != 'house' else w; e = dict(kind=kind, f=f, n=n, side=side[0], front=side[1], v=None, y=(Y0, Y1), h=None, roof=None, around=False, b=None)
            a, b = (w[0].split('-') + [w[0]])[:2]; e['s'] = (float(a), float(b)); w = w[1:]
            if kind == 'house': fl, h = w[0].split('/'); e.update(fl=int(fl), h=float(h), c=w[1], foot=w[2].split('+'), up=[u.split('+') for u in w[3].split(',')] if w[3] != '-' else [], top=w[4]); w = w[5:]
            elif kind in ('wall', 'gate'): e.update(part=w[0], c=w[1]); w = w[2:]
            elif kind == 'tree': e.update(tree=TREES[w[0]], h=float(w[1])); w = w[2:]
            for q in w:
                if q[0] == '@': v = [float(t) for t in q[1:].split('-')]; e['v'] = v
                elif q[:2] == 'h=': e['h'] = float(q[2:])
                elif q[:2] == 'r=': e['roof'] = q[2:]
                elif q[:2] == 'b=': e['b'] = q[2:]
                elif q[:5] == 'turn=': e['turn'] = math.radians(float(q[5:]))
                elif q == 'around': e['around'] = True
                elif q in ('temples', 'walk'): e[q] = True
                elif years(q): e['y'] = years(q)
                else: raise ValueError(q)
            out.append(e)
        except Exception as x: sys.exit(f'{f}.txt line {n}: {line.strip()} ({x!r})')
    return out

H = C['houses']; PH = [Polygon(h['ring']).buffer(0) for h in H]; T = STRtree(PH); S = {f: Street(*STREETS[f][:2]) for f in STREETS}
def fronts(st, side, usual):
    """how far from the middle the houses begin on that side, by the metre: the city's own footprints, where they lie near the usual distance"""
    r = []
    for s in range(int(st.len) + 1):
        l = LineString([st.p(s, side * 4), st.p(s, side * (usual + 4))]); d = [Point(st.p(s, 0)).distance(PH[i].intersection(l)) for i in T.query(l, 'intersects')]; r.append(min(d) if d else None)
    r = [q if q and abs(q - usual) < 3 else None for q in r]; o = []
    for s in range(len(r)): w = [q for q in r[max(0, s - 6):s + 7] if q]; o.append(statistics.median(w) if len(w) > 2 else usual)
    return o
def turned(st, side, t, w, d, x, z):
    """the corners of a thing that stands on another street behind a corner: from its near end its front runs w metres, turned by so much away from this street"""
    _, _, dx, dz = st.at(st.of(x, z)[0]); nx, nz = -dz * side, dx * side; c, s = math.cos(t), math.sin(t); u = (dx * c + nx * s, dz * c + nz * s); v = (nx * c - dx * s, nz * c - dz * s); A, B = (x, z), (x + u[0] * w, z + u[1] * w); back = lambda p: (p[0] + v[0] * d, p[1] + v[1] * d)
    return [B, A, back(A), back(B)] if side < 0 else [A, B, back(B), back(A)]
gone, wgone, items, walks, dry = set(), {}, [], [], []; FR = {}
for f, st in S.items():
    E = parse(f); foot = [st.of(*PH[i].centroid.coords[0]) if PH[i].distance(LineString(st.l)) < 130 else None for i in range(len(H))]
    for side in (1, -1):
        L = [e for e in E if e['side'] == side]; usual = next((e['front'] for e in L), None)
        if usual is None: continue
        fr = fronts(st, side, usual); mean = lambda a, b: statistics.mean(fr[max(0, int(a)):max(int(a), int(b)) + 1] or [usual]); near = {i: min(abs(st.of(*p)[1]) for p in H[i]['ring']) for i, q in enumerate(foot) if q and q[1] * side > 0}
        # neighbours that stand at the same time meet: a gap of less than 70 cm between two fronts is a slip of the eye
        hs = [e for e in L if e['kind'] == 'house' and not e['around'] and not e['v']]
        for e in hs:
            for q in hs:
                g = q['s'][0] - e['s'][1]
                if q is not e and 0 < abs(g) < .7 and q['y'][0] <= e['y'][1] and e['y'][0] <= q['y'][1]: e['s'] = (e['s'][0], q['s'][0])
        for e in L:
            a, b = e['s']
            if e['kind'] == 'house':
                if not e['v']: e['v'] = [mean(a, b)]
                if len(e['v']) < 2: d = [max(abs(st.of(*p)[1]) for p in H[i]['ring']) for i, v in near.items() if v < e['v'][0] + 4 and min(b, max(st.of(*p)[0] for p in H[i]['ring'])) - max(a, min(st.of(*p)[0] for p in H[i]['ring'])) > .3 * (b - a)]; e['v'].append(min(e['v'][0] + 24, max(e['v'][0] + 9, statistics.median(d) if d else 0)))
                v0, v1 = e['v']; q = (a, b) if side < 0 else (b, a); e['ring'] = [st.p(q[1], side * v0), st.p(q[0], side * v0), st.p(q[0], side * v1), st.p(q[1], side * v1)] if 'turn' not in e else turned(st, side, e['turn'], b - a, v1 - v0, *st.p(a, side * v0)); e['poly'] = Polygon(e['ring'])
            elif e['kind'] in ('wall', 'gate'):
                v = e['v'][0] if e['v'] else usual; n = 1 if e['kind'] == 'gate' else max(1, round((b - a) / 13.6)); P = [st.p(a + (b - a) * k / n, side * v) for k in range(n + 1)] if 'turn' not in e else [tuple(p + (q - p) * k / n for p, q in zip(*(turned(st, side, e['turn'], b - a, 1, *st.p(a, side * v))[i] for i in ((1, 0) if side < 0 else (0, 1))))) for k in range(n + 1)]; e['line'] = P[::-1] if side > 0 else P; e['v'] = [v]
            elif e['kind'] == 'tree': e['at'] = st.p(a, side * e['v'][0])
        # what was guessed there goes: the first row of the stretches that are written down, whatever lies in the gardens before a house that stands back, and all that stands where a written one does
        said = [e for e in L if e['kind'] in ('house', 'wall', 'gate', 'clear')]; keep = [e['s'] for e in L if e['kind'] == 'keep']; deep = lambda s: max([e['v'][1] - 3 for e in said if e['kind'] == 'house' and e['s'][0] - 9 < s < e['s'][1] + 9] + [e['v'][-1] + 6 for e in said if e['kind'] != 'house' and e['s'][0] - 1 < s < e['s'][1] + 1] + [0])
        over = lambda s: any(e['s'][0] - 1.6 < s < e['s'][1] + 1.6 for e in said) and not any(a < s < b for a, b in keep)
        for i, v in near.items():
            s, m = foot[i]
            if over(s) and abs(m) < deep(s) + 2 and v < max([50] + [e['v'][-1] for e in said if e['kind'] == 'clear' and e['v'] and e['s'][0] < s < e['s'][1]]) and not (H[i]['kind'] == 8 and any(e.get('temples') and e['s'][0] < s < e['s'][1] for e in L)): gone.add(i)      # (temples: those the map has there stay)
        for e in said:
            if e['kind'] != 'house': continue
            for i in T.query(e['poly'], 'intersects'):
                if PH[i].intersection(e['poly']).area > min(.2 * PH[i].area, .3 * e['poly'].area): gone.add(i)
        for k, w in enumerate(C['walls']):
            P = [st.of(*p) for p in w['line']]
            if min(math.dist(p, q) for p in w['line'] for q in st.l[::4]) > 60 or not any(side * v > 0 for _, v in P): continue
            l = LineString(w['line']); n = max(1, int(l.length)); cut = []
            for q in range(n):
                p = l.interpolate((q + .5) * l.length / n); s, v = st.of(p.x, p.y); cut.append(side * v > 0 and over(s) and abs(v) < deep(s) + 4)
            if any(cut): c0 = wgone.get(k); wgone[k] = [x or y for x, y in zip(cut, c0)] if c0 else cut
        items += [e for e in L if e['kind'] in ('house', 'wall', 'gate', 'tree')]; dry += [Polygon([st.p(q, side * v) for q, v in ((a, e['v'][0]), (b, e['v'][0]), (b, e['v'][1]), (a, e['v'][1]))]) for e in L if e['kind'] == 'dry' for a, b in [e['s']]]
        # how far out the first thing stands that is written down, by the metre: as far as that the walk goes
        till = [min((e['v'][0] for e in L if (e['kind'] in ('house', 'wall', 'gate') or e.get('walk')) and e['s'][0] - .5 <= s <= e['s'][1] + .5), default=0) for s in range(int(st.len) + 1)]; s = 0
        while s < len(till):
            r = s
            while r < len(till) and till[r]: r += 1
            if r - s > 2: Q = range(s, r); walks.append((f, Polygon([st.p(q, side * 2) for q in Q] + [st.p(q, side * till[q]) for q in reversed(Q)]).buffer(0)))
            s = max(r, s + 1)

# ── at the corners ──
# a front is read from its own street; where it would stand in another (on a roadway of the map, or before the building line of another of the four) it ends short of that
ROAD = [Polygon(g['rings'][0], g['rings'][1:]).buffer(0) for g in C['ground'] if g['ty'] == 0]; RT = STRtree(ROAD); LINE = {}
for f, st in S.items():
    d = {e['side']: e['front'] - .3 for e in parse(f)}; Q = range(-min(40, int(min([LineString(o.l).distance(Point(st.p(0, 0))) for g, o in S.items() if g != f]))) if f == 'hoang-dieu' else 0, int(st.len), 2); far = lambda s, v: st.p(s, v) if s >= 0 else tuple(p + s * q for p, q in zip(st.p(0, v), st.at(0)[2:])); LINE[f] = Polygon([far(q, d[1]) for q in Q] + [far(q, -d[-1]) for q in reversed(Q)]).buffer(0)
def taken(e, shape, by): return unary_union([ROAD[i].buffer(by) for i in RT.query(shape.buffer(3), 'intersects')] + [LINE[g] for g in S if g != e['f'] and LINE[g].intersects(shape)])
short, was, items = [], items, []
for e in was:
    items.append(e)
    st = S[e['f']]; side = e['side']
    if 'turn' in e: continue
    if e['kind'] == 'house':
        t = taken(e, e['poly'], 1.2)
        if e['poly'].intersection(t).area < .3: continue
        t = prep(t); a, b = e['s']; v0, v1 = e['v']; n = max(4, round((b - a) / .2)); rows = []
        for k in range(max(2, round((v1 - v0) / .5)) + 1):                                         # by depth: the longest stretch of it that stands clear
            v = v0 + (v1 - v0) * k / max(2, round((v1 - v0) / .5)); best = (0, 0); q0 = None
            for q in range(n + 2):
                ok = q <= n and not t.contains(Point(st.p(a + (b - a) * q / n, side * v)))
                if ok and q0 is None: q0 = q
                if not ok and q0 is not None: best = max(best, (q - 1 - q0, -q0)); q0 = None
            rows.append((v, a - (b - a) * best[1] / n, a + (b - a) * (best[0] - best[1]) / n))
        w = max(y - x for _, x, y in rows[:max(1, len(rows) // 3)]); m = next((k for k, (_, x, y) in enumerate(rows) if y - x < .55 * w), len(rows))
        if m < 2 or w < .45 * (b - a): short.append(f"  {e['f']} {e['n']}: stands in another street, not cut"); continue
        rows = rows[:m]; v1 = rows[-1][0]; end = []
        for i, sg in ((1, 1), (2, -1)):                                                            # each end a straight line that keeps clear at every depth
            x0, x1 = rows[0][i], rows[-1][i]; d = max(sg * (r[i] - (x0 + (x1 - x0) * (r[0] - v0) / max(.1, v1 - v0))) for r in rows); end.append((x0 + sg * d, x1 + sg * d))
        (a0, a1), (b0, b1) = end; q = ((a0, a1), (b0, b1)) if side < 0 else ((b0, b1), (a0, a1)); e['ring'] = [st.p(q[1][0], side * v0), st.p(q[0][0], side * v0), st.p(q[0][1], side * v1), st.p(q[1][1], side * v1)]; e['poly'] = Polygon(e['ring']); e['v'] = [v0, v1]; short.append(f"  {e['f']} {e['n']}: {a:.0f}-{b:.0f} now {a0:.1f}-{b0:.1f}, behind {a1:.1f}-{b1:.1f} to {v1:.0f}"); e['s'] = (min(a0, a1), max(b0, b1))
    elif e['kind'] in ('wall', 'gate'):
        l = LineString(e['line']); r = l.difference(taken(e, l, .3))
        if r.length > l.length - .3: continue
        items.pop(); P = [p for p in [max(getattr(r, 'geoms', [r]), key=lambda p: p.length)] if p.length > (.8 if e['kind'] == 'wall' else 2)]; short.append(f"  {e['f']} {e['n']}: {e['kind']} of {l.length:.0f} m, {sum(p.length for p in P):.0f} m of it kept"); items += [{**e, 'line': list(p.coords)} for p in P]

# ── into the squares ──
P2 = lambda c: [round(255 * math.sqrt(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)) for v in (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))]      # (a colour as the square root of the light it gives back: rules.js)
names = dict(parts=[], colours=[], roofs=[], boards=[]); idx = lambda k, v: names[k].index(v) if v in names[k] else (names[k].append(v), len(names[k]) - 1)[1]
kit = {m['n'] for m in json.load(open(HERE + '/../../../world/city/kit.json'))['mods']}
def part(p, e):
    if p not in kit: sys.exit(f"{e['f']}.txt line {e['n']}: no part {p} in the kit")
    return idx('parts', p)
sq = {}; key = lambda x, z: f'{math.floor(x / TS)}_{math.floor(z / TS)}'
def cell(k): return sq.setdefault(k, dict(n=C['n'][k], out=[], wout=[], tout=[], sout=[], kept=[], h=[], w=[], trees=[], pave=[], land=[]))
cm = lambda P, k: [round((v - int(k.split('_')[a]) * TS) * 100) for p in P for a, v in enumerate(p)]
for i in sorted(gone): cell(H[i]['sq'])['out'].append(H[i]['k'])
for k, cut in sorted(wgone.items()):
    w = C['walls'][k]; c = cell(w['sq']); c['wout'].append(w['k']); l = LineString(w['line']); n = len(cut); q = 0
    while q < n:
        if cut[q]: q += 1; continue
        r = q
        while r < n and not cut[r]: r += 1
        if r - q > 2: a, b = q * l.length / n, r * l.length / n; pts = [l.interpolate(a)] + [Point(p) for p in w['line'] if a + .5 < l.project(Point(p)) < b - .5] + [l.interpolate(b)]; c['kept'].append([w['kind'], cm([(p.x, p.y) for p in pts], w['sq'])])
        q = r
polys = [e['poly'] for e in items if e['kind'] == 'house']; TP = STRtree(polys)
for t in C['trees']:
    if len(TP.query(Point(t['at']).buffer(.5), 'intersects')): cell(t['sq'])['tout'].append(t['k'])
for t in C['poles']:
    if len(TP.query(Point(t['at']).buffer(.3), 'intersects')): cell(t['sq'])['sout'].append(t['k'])
for e in items:
    y = list(e['y'])
    if e['kind'] == 'house':
        c = e['poly'].centroid; k = key(c.x, c.y); d = lambda v: round(v * 10)
        cell(k)['h'].append([*y, e['side'] * (1 + list(S).index(e['f'])), d(e['s'][0]), d(e['s'][1]), d(e['v'][0]), d(e['v'][1]), round(e['h'] * 100), e['fl'], idx('colours', P2(e['c'])), idx('roofs', e['roof'] or ROOF.get(e['top'], 'flat')), int(e['around']), idx('boards', e['b']) if e['b'] else -1, [part(p, e) for p in e['foot']], [[part(p, e) for p in u] for u in e['up']], part(e['top'], e) if e['top'] != '-' else -1, cm(e['ring'], k)])
    elif e['kind'] == 'tree': k = key(*e['at']); cell(k)['trees'].append([*cm([e['at']], k), e['tree'], round(e['h'] * 10), *y])
    else:
        for a, b in zip(e['line'], e['line'][1:]): k = key((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); cell(k)['w'].append([*y, round((e['h'] or 0) * 100), idx('colours', P2(e['c'])), part(e['part'], e), int(e['kind'] == 'gate'), cm([a, b], k)])
ground = [(g, Polygon(g['rings'][0], g['rings'][1:]).buffer(0)) for g in C['ground']]
for g, p in ground:
    if p.is_empty or g['ty'] != 1: continue
    f, st = max(S.items(), key=lambda q: p.intersection(LineString(q[1].l).buffer(24)).area)
    if p.intersection(LineString(st.l).buffer(30)).area > .6 * p.area and g['own'] != PAVED[f]: cell(g['sq'])['pave'].append([g['k'], PAVED[f]])
for g, p in ground:                                                                                # water the map has where there was none in these years: a lawn
    if g['ty'] == 4 and any(p.intersection(d).area > .5 * p.area for d in dry): cell(g['sq'])['pave'].append([g['k'], 0, 5])
# the map's walks end some metres before many a front: what is left between is paved like them, but for what the map has there itself (a roadway, a lawn, water, a house)
GT = STRtree([p for _, p in ground]); WT = STRtree([p for g, p in ground if g['ty'] == 1]); laid = 0
for f, a in walks:
    a = a.difference(unary_union([ground[i][1].buffer(-.05) for i in GT.query(a, 'intersects')])).difference(unary_union([PH[i] for i in T.query(a, 'intersects') if i not in gone]))
    for p in getattr(a.buffer(-.2).buffer(.2, join_style=2).simplify(.03), 'geoms', None) or [a.buffer(-.2).buffer(.2, join_style=2).simplify(.03)]:
        if p.is_empty or p.area < 2 or not len(WT.query(p.buffer(.5), 'intersects')): continue
        x0, z0, x1, z1 = p.bounds
        for i in range(math.floor(x0 / TS), math.floor(x1 / TS) + 1):
            for j in range(math.floor(z0 / TS), math.floor(z1 / TS) + 1):
                c = p.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS)); k = f'{i}_{j}'
                for q in getattr(c, 'geoms', [c]):
                    if q.geom_type == 'Polygon' and q.area > .5 and k in C['n']: laid += q.area; cell(k)['land'].append([PAVED[f], *[cm(list(r.coords)[:-1], k) for r in (q.exterior, *q.interiors)]])
json.dump(dict(years=[Y0, Y1], **names, sq=sq), open(OUT, 'w'), separators=(',', ':'))

# ── what does not agree with itself ──
bad = 0; print('ended before another street:', *short, sep='\n')
for e in items:
    if e['kind'] == 'house' and (o := sum(e['poly'].intersection(ROAD[i]).area for i in RT.query(e['poly'], 'intersects'))) > 1.5: bad += 1; print(f"  on a roadway: {e['f']} {e['n']}: {o:.0f} m2")
hs = [e for e in items if e['kind'] == 'house']
for a in range(len(hs)):
    for b in TP.query(hs[a]['poly'], 'intersects'):
        p, q = hs[a], hs[b]
        if b <= a or q['y'][0] > p['y'][1] or p['y'][0] > q['y'][1]: continue
        o = p['poly'].intersection(q['poly']).area
        if o > .12 * min(p['poly'].area, q['poly'].area): bad += 1; print(f"  in each other: {p['f']} {p['n']} and {q['f']} {q['n']}: {o:.0f} m2")
left = [i for i in range(len(H)) if i not in gone and any(PH[i].intersection(polys[j]).area > 4 for j in TP.query(PH[i], 'intersects'))]
print(f"{len(hs)} houses, {sum(e['kind'] in ('wall', 'gate') for e in items)} walls and gates, {sum(e['kind'] == 'tree' for e in items)} trees; left out: {len(gone)} houses, {len(wgone)} walls, {sum(len(c['tout']) for c in sq.values())} trees, {sum(len(c['sout']) for c in sq.values())} poles; paved anew: {sum(len(c['pave']) for c in sq.values())}, added: {laid:.0f} m2 in {sum(len(c['land']) for c in sq.values())} pieces; {len(sq)} squares, {os.path.getsize(OUT) / 1024:.0f} kB; {bad} in each other, {len(left)} of the city's still touch one")
