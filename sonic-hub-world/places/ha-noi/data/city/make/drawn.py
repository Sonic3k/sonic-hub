"""python3 drawn.py [out.json] [--only=street] : the fronts that were read off photographs (../drawn/*.txt, one file a street) → ../../../world/city/drawn.json, by square, for the page's worker (engine/city/work.js: "fronts that were read off photographs").
Each line there says where along the street a house or a wall stands, what it looks like and in which years. Here it gets its place on the ground; the houses, walls and trees the city had guessed on the same ground are listed, to be left out.
Run again whenever the squares are packed anew (tiles.py, pack.py): what is left out goes by its number in its square."""
import shapely, json, math, os, re, subprocess, sys, collections, statistics, numpy as np; from scipy.spatial import cKDTree; from shapely.geometry import Polygon, LineString, Point, box; from shapely.ops import unary_union; from shapely.prepared import prep; from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = HERE + '/../drawn/'; ONLY = [a[7:] for a in sys.argv[1:] if a.startswith('--only=')]; ARGS = [a for a in sys.argv[1:] if a[:2] != '--']; OUT = ARGS[0] if ARGS else HERE + '/../../../world/city/drawn.json'; TS = 200; Y0, Y1 = 2000, 2018
BOXES = ((1050, -2700, 2800, -300), (-1000, -600, 1400, 1400), (2820, 40, 3980, 720), (1801, -199, 2199, -1), (3001, -1199, 3399, -801))               # the squares round the four streets of the old town's west, round the five of Vạn Bảo's quarter, round Trần Nhân Tông, and before Văn Miếu
RL = dict(right=1, left=-1); MID = json.load(open(SRC + 'middles.json'))                           # (streets whose middle was measured off the pictures themselves, a point every 4 m: middles.json)
STREETS = {  # file: its name on the map, where it begins, which side is to the right of one's way along it
    'phan-dinh-phung': ('Phố Phan Đình Phùng', (1284, -1580), dict(south=1, north=-1, **RL)), 'quan-thanh': ('Phố Quán Thánh', (2521, -2026), dict(north=1, south=-1, **RL)), 'cua-bac': ('Phố Cửa Bắc', (1985, -1789), dict(east=1, west=-1, **RL)), 'hoang-dieu': ('Đường Hoàng Diệu', None, dict(west=1, east=-1, **RL)),
    'van-bao': ('Phố Vạn Bảo', None, RL), 'van-phuc': ('Phố Vạn Phúc', None, RL), 'doi-can': ('Phố Đội Cấn', None, RL), 'doi-can-dong': ('Phố Đội Cấn', None, RL), 'kim-ma': ('Phố Kim Mã', None, RL),
    'lieu-giai': ('Phố Liễu Giai', None, RL), 'doi-can-tay': ('Phố Đội Cấn', None, RL), 'nga-tu-lieu-giai': ('Đường Văn Cao', None, RL), 'nga-tu-kim-ma': ('Đường Nguyễn Chí Thanh', None, RL),
    'tran-nhan-tong': ('Phố Trần Nhân Tông', None, dict(south=1, north=-1, **RL)), 'nha-tho': ('Phố Nhà Thờ', None, dict(south=1, north=-1, **RL)), 'nha-tho-lon': ('Nhà thờ Lớn', None, RL), 'ly-quoc-su': ('Phố Lý Quốc Sư', None, dict(east=1, west=-1, **RL)),
    'ngo-210': ('Ngõ 210 Phố Đội Cấn', None, RL), 'ngo-210-b': ('Ngõ 210 Phố Đội Cấn', None, RL), 'ngo-210-c': ('Ngõ 210 Phố Đội Cấn', None, RL), 'ngach-210-41': ('Ngách 210/41 Phố Đội Cấn', None, RL), 'ngach-294-2': ('Ngách 294/2 Phố Kim Mã', None, RL), 'ngach-294-2-b': ('Ngách 294/2 Phố Kim Mã', None, RL),
    'ngo-294': ('Ngõ 294 Phố Kim Mã', None, RL), 'muong-ke-khe': ('Mương Kẻ Khế', None, RL), 'muong-ke-khe-b': ('Mương Kẻ Khế', None, RL), 'muong-ngoc-ha': ('Ngõ 218 Phố Đội Cấn', None, RL),
    'nui-truc': ('Phố Núi Trúc', None, RL), 'nam-cao': ('Phố Nam Cao', None, RL), 'tran-huy-lieu': ('Phố Trần Huy Liệu', None, RL), 'ngo-truong-10-10': ('Ngõ trường 10-10', None, RL) }        # (Đội Cấn west of Liễu Giai has a line of its own; so has their crossing: it runs from Văn Cao over into Liễu Giai)
PAVING = dict(slate=10, dark=15, rosemoons=17, moons=16, bricks=18, zigzag=19, redzig=26, oldcement=27, palezig=30, ochre=11, slabs=5, oct=35, tanzig=34)                # pavements that are not what the rest of their street is laid with: slabs of pale granite, eight-sided blocks gone dark, cement tiles with a round in a round (pink; grey), small bricks, blocks with a wavy edge (grey-brown; red; pale with dust), cement laid by hand long ago, patched and cracked; small dark squares, and small ochre ones; eight-sided blocks of a brown that has not gone dark; blocks with a wavy edge, the colour of sand (the first lie on top of the last)
LAID = dict(road=0, walk=1, alley=2, belt=3, green=5, tiles=1, stars=1, site=2, works=3, blocks=1, setts=3, tanset=3, lawn=5, water=4, void=-1, **{w: 1 for w in PAVING}); OWN_ = dict(tiles=3, stars=12, site=13, works=13, blocks=6, setts=21, tanset=34, lawn=28, water=63, **PAVING)                                               # what the ground of a street may be: the numbers of its sorts (engine/city/work.js: RISE)
TREES = dict(zip('xa-cu sau bang bang-lang phuong hoa-sua sao-den lieu loc-vung cau-vua muong da bang-non co tung xoai nhan dai cau xa-cu-cao sau-gia'.split(), range(21)))      # (bang-non: the small-leaved sort, newly planted, on three stakes; co: the fan palm; tung: the pine of tiers)
PAVED = {'phan-dinh-phung': 32, 'quan-thanh': 25, 'cua-bac': 33, 'hoang-dieu': 16, 'van-bao': 6, 'van-phuc': 14, 'doi-can': 24, 'doi-can-dong': 24, 'kim-ma': 25, 'lieu-giai': 10, 'doi-can-tay': 24, 'nga-tu-lieu-giai': 10, 'nga-tu-kim-ma': 10, 'tran-nhan-tong': 10, 'nha-tho': 10, 'nha-tho-lon': 10, 'ly-quoc-su': 10, 'nui-truc': 25, 'nam-cao': 18, 'tran-huy-lieu': 18, 'ngo-truong-10-10': 24, **{f: 24 for f in ('ngo-210', 'ngo-210-b', 'ngo-210-c', 'ngach-210-41', 'ngach-294-2', 'ngach-294-2-b', 'ngo-294', 'muong-ke-khe', 'muong-ke-khe-b', 'muong-ngoc-ha')}}                             # their walks, as the pictures of 2014 and 2017 have them (tiles.py: PAVE; 6: eight-sided blocks with a small square between every four, a dull mauve, 14 the same in red, 24 grey, 25 a brown rose, 10: small grey squares, 32: red six-sided ones with lozenges of ochre, 33: small ochre ones, 18: small brown-red ones on edge)
ROOF = dict(t_villa='steep', t_hip='tin', t_tile='old', t_temple='old')
STREETS = {f: v for f, v in STREETS.items() if os.path.exists(SRC + f + '.txt')}; tmp = '/tmp/squares.json'; C = {}
for b in BOXES:
    subprocess.run(['node', HERE + '/squares.mjs', *map(str, b), tmp], check=True, stdout=subprocess.DEVNULL)
    for k, v in json.load(open(tmp)).items(): C[k] = {**C.get(k, {}), **v} if isinstance(v, dict) else C.get(k, []) + v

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
    def __init__(o, f): o.l = even([tuple(p) for p in MID[f]]) if f in MID else middle(*STREETS[f][:2]); o.len = 2 * (len(o.l) - 1); o.tree = cKDTree(np.array(o.l))
    def at(o, s):
        l = o.l; i = max(0, min(len(l) - 2, int(s / 2))); f = s / 2 - i; a, b = l[max(0, i - 3)], l[min(len(l) - 1, i + 4)]; dx, dz = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dz); return l[i][0] + (l[i + 1][0] - l[i][0]) * f, l[i][1] + (l[i + 1][1] - l[i][1]) * f, dx / m, dz / m
    def p(o, s, v): x, z, dx, dz = o.at(s); return x - dz * v, z + dx * v                          # v metres to the right of the way along it
    def of(o, x, z): i = int(o.tree.query((x, z))[1]); X, Z, dx, dz = o.at(2 * i); return 2 * i + (x - X) * dx + (z - Z) * dz, (z - Z) * dx - (x - X) * dz

# ── what is written down ──
PAINT = ('solid', 'dash', '', 'yellow')                                                                  # how a line on the roadway is painted
def years(w):
    m = re.fullmatch(r'(\d{4})?-(\d{4})?', w); return (int(m[1] or Y0), int(m[2] or Y1)) if m and (m[1] or m[2]) else None
RAILS = ('rail', 'hedge', 'shrubs', 'kerb', 'bed', 'trans', 'rim', 'bedg', 'yellow', 'paintkerb')                                    # what runs along a line: a railing, a clipped hedge, low bushes, kerbstones in red and white, a bed of red leaves, a transformer between its two poles, a hedge no higher than a foot, a bed of green with red flowers over it, a hedge of yellow leaves clipped square, a kerb that is itself painted red and white (written along its middle, 12 cm in from the walk's edge)
run = lambda w: [[float(v) for v in q.split(':')] for q in w]                                      # 40:-2.7:5.8 75:-2.6:5.9 …: at so many metres along, so far from the middle
def parse(f):
    side = None; out = []
    for n, line in enumerate(open(SRC + f + '.txt'), 1):
        w = [] if line.startswith('#') else re.split(r'\s#\s', line)[0].split()
        if not w: continue
        try:
            if w[0] == 'side': side = (STREETS[f][2][w[1]], float(w[2])); continue
            when = years(w[1]) if w[0] in ('lay', 'area', 'line', 'zebra', 'hatch', 'step', 'stairs', 'go', 'light', 'stop') else None; when = when if when and all(1990 < v < 2031 for v in when) else None      # (area 2014- belt …: ground that lay there in those years only, on top of what lies there in all of them; line 2016- …, zebra -2008 …, go -2008 …: painted, or driven on, in those years only)
            if when: w = [w[0], *w[2:]]
            if w[0] == 'lay' and w[2] == 'front': out.append(dict(kind='lay', f=f, n=n, side=0, what=w[1], at=None, span=(float(w[3]), float(w[4])))); continue
            if w[0] == 'lay': assert w[1] in LAID, w[1]; out.append(dict(kind='lay', f=f, n=n, side=0, what=w[1], at=run(w[2:]), when=when)); continue
            if w[0] == 'mouth': a, b = ([float(v) for v in q.split('-')] for q in ((w[2], w[3]) if len(w) > 3 and re.fullmatch(r'[\d.]+-[\d.]+', w[3]) else (w[2], w[2]))); q = dict(z.split('=') for z in w[3:] if '=' in z); out.append(dict(kind='mouth', f=f, n=n, side=0, m=STREETS[f][2][w[1]], near=a, far=b, to=float(q.get('to', 14)), deep=float(q['deep']) if 'deep' in q else None, r=float(q.get('r', 3)), alley='alley' in w)); continue
            if w[0] == 'line': assert w[1] in PAINT, w[1]; out.append(dict(kind='line', f=f, n=n, side=0, dash=PAINT.index(w[1]), w=float(w[2]), at=run(w[3:]), when=when)); continue
            if w[0] == 'hatch': a, b = (float(v) for v in w[1].split('-')); c, d = sorted(float(v) for v in w[2].split(':')); X = lambda o, g: [(s, g * (s - o)) for s in (a, b)]; L = [[[a, c], [b, c]], [[a, d], [b, d]], [[a, c], [a + .01, d]], [[b, c], [b + .01, d]]]; L += [[[s0, c + g * (s0 - o)], [s1, c + g * (s1 - o)]] for g in (1, -1) for o in np.arange(a - (d - c), b + (d - c), 1.7) for s0, s1 in [(max(a, o if g > 0 else o - (d - c)), min(b, o + (d - c) if g > 0 else o))] if s1 - s0 > .25 and all(c - .01 <= c + g * (s - o) + (0 if g > 0 else 0) <= d + .01 for s in (s0, s1))]; out += [dict(kind='line', f=f, n=n, side=0, dash=3, w=float(w[3]) if len(w) > 3 else .14, at=q, when=when) for q in L]; continue      # (hatch 1030-1046 -20:-14: a box crossed all over in yellow, where nobody may stop)
            if w[0] == 'zebra':                                          # (zebra 27-30 -2:9: a crossing, its stripes along the street from 27 to 30, from two metres left of the middle to nine right; across: for those who go along the street, its stripes across it)
                a, b = (float(v) for v in w[1].split('-')); c, d = sorted(float(v) for v in w[2].split(':')); on = 'across' in w; k = max(1, round((b - a if on else d - c) / 1.0))
                out += [dict(kind='line', f=f, n=n, side=0, dash=0, w=.46, at=[[a + (b - a) * (i + .5) / k, c], [a + (b - a) * (i + .5) / k + .01, d]] if on else [[a, c + (d - c) * (i + .5) / k], [b, c + (d - c) * (i + .5) / k]], when=when) for i in range(k)]; continue
            if w[0] in ('cars', 'bikes'): a, b = (float(v) for v in w[1].split('-')); q = dict(z.split('=') for z in w[4:] if '=' in z); out.append(dict(kind='park', yrs=next((years(z) for z in w[4:] if years(z)), None), f=f, n=n, side=0, s=(a, b), car=w[0] == 'cars', v=[float(v) for v in w[2].split(':')], turn=math.radians(float(w[3])), step=float(q.get('step', 2.7 if w[0] == 'cars' else .68)), p=float(q.get('p', .85)))); continue
            if w[0] in ('poles', 'lamps'): said = [q for q in w[1:] if ':' not in q]; how = next((q for q in said if not years(q)), ''); out.append(dict(kind=w[0], f=f, n=n, side=0, how=how, yrs=next((years(q) for q in said if years(q)), None), at=run([q for q in w[1:] if ':' in q]))); continue      # (poles -2016 …, poles light 2017- …: the same poles before and after their cables went into the ground)
            if w[0] == 'ends': out.append(dict(kind='ends', f=f, n=n, side=0, s=float(w[1]))); continue
            if w[0] == 'way': out.append(dict(kind='way', f=f, n=n, side=0, at=run(w[1:]))); continue
            if w[0] in RAILS: y = [years(q) for q in w[1:] if years(q)]; out.append(dict(kind='rail', f=f, n=n, side=0, hedge=RAILS.index(w[0]), at=run([q for q in w[1:] if not years(q)]), y=y[0] if y else None)); continue
            if w[0] == 'area': assert w[1] in LAID, w[1]; out.append(dict(kind='area', f=f, n=n, side=0, what=w[1], at=run(w[2:]), when=when)); continue      # (a piece of ground by its corners, s:v each)
            if w[0] == 'repave': assert w[2] in PAVING, w[2]; out.append(dict(kind='repave', f=f, n=n, side=0, when=years(w[1]), what=w[2], at=run(w[3:]))); continue      # (repave -2014 redzig 760:8.7:17 …: what is walk in there was laid with that in those years)
            if w[0] == 'go': assert w[1] in ('one', 'two'); out.append(dict(kind='go', f=f, n=n, side=0, one=w[1] == 'one', small='small' in w, half=float(w[2]), at=run([q for q in w[3:] if q != 'small']), when=when)); continue      # (go two 4.2 742:18 …: a roadway the map does not know, and whether its traffic goes one way, as it is written here, or both; small: with no more on it than a side street has)
            if w[0] == 'light': q = dict(z.split('=') for z in w[3:] if '=' in z); out.append(dict(kind='light', f=f, n=n, side=0, when=when or (Y0, Y1), at=[float(v) for v in w[1].split(':')], turn=float(w[2]), arm=float(q.get('arm', 0)), back=float(q.get('back', 1)), green=[int(v) for v in q['green'].split(',')], count='count' in w, mast=[float(v) for v in q['mast'].split(':')] if 'mast' in q else None)); continue      # (light 2016- 1214:-1 0 arm=4 back=2 green=0,40,75 count: a traffic light at that spot for whoever comes that way (degrees from the way the street runs), its arm so long over the roadway, the line one waits at so far before it; green from second 0 for 40 of every 75; count: with a clock)
            if w[0] == 'stop': q = dict(z.split('=') for z in w[3:] if '=' in z); out.append(dict(kind='stop', f=f, n=n, side=0, when=when or (Y0, Y1), at=[float(v) for v in w[1].split(':')], turn=float(w[2]), what=q.get('as', 'busstop'), long=float(q.get('long', 0)), wait=int(q.get('wait', 2)))); continue      # (stop -2015 1043:-23.4 180 as=shelter10 long=7 wait=3: where the bus stops, the way the bus goes, what stands there, how long it is along the kerb, how many wait at the most)
            if w[0] == 'without': out.append(dict(kind='without', f=f, n=n, side=0, s=[float(v) for v in re.fullmatch(r'(-?[\d.]+)-(-?[\d.]+)', w[1]).groups()], v=[float(v) for v in w[2].split(':')], any='any' in w[3:])); continue      # (without 738-1262 4:20: the map's ways of this street that run wholly in there are none, others stand here for them; any: whatever they are called)
            if w[0] in ('step', 'stairs'): a, b = (float(v) for v in w[1].split('-')); q = dict(z.split('=') for z in w[3:]); out.append(dict(kind='step', f=f, n=n, side=0, stairs=w[0] == 'stairs', s=(a, b), v=[float(v) for v in re.fullmatch(r'(-?[\d.]+)(?:-(-?[\d.]+))?', w[2][1:]).groups() if v], h=float(q.get('h', .42)), w=float(q.get('w', .3)), when=when)); continue      # (step 761-1117 @8.7 h=.42 w=.3: the ground to the right lies lower (relief.py), a wall of rubble holds the left, a stone so high and so wide on it; stairs 1124.4-1119.6 @8.8-10.4: a flight that goes up from the first to the second, so far out)
            if w[0] in ('path', 'move'): out.append(dict(kind=w[0], f=f, n=n, side=0, half=float(w[1]) if w[0] == 'path' else 0, at=run(w[2 if w[0] == 'path' else 1:]))); continue
            if w[0] == 'thing': yrs = next((years(q) for q in w[2:] if years(q)), None); out += [dict(kind='thing', f=f, n=n, side=0, what=w[1], yrs=yrs, at=[float(v) for v in q.split(':')]) for q in w[2:] if not years(q)]; continue      # (a shape of the street's own kit, s:v:which way it looks, in degrees from the way the street runs)
            if w[0] == 'names': s_, v_ = w[1].split(':'); out.append(dict(kind='names', f=f, n=n, side=0, at=[float(s_), float(v_)], names=[(q.split('@')[0].replace('_', ' '), float(q.split('@')[1])) for q in w[2:]])); continue      # (a post with the streets' names, and which way each plate points)
            if w[0] in ('quiet', 'bare', 'still'): out.append(dict(kind=w[0], f=f, n=n, side=0, at=run(w[1:]))); continue      # (quiet: round this the city puts no railings and hedges of its own between roadways; bare: no crossings of its own: those that are there are written down; still: no traffic lights and no bus stops of its own: the map has them as they are in 2026)
            if w[0] == 'crosses': out.append(dict(kind='crosses', f=f, n=n, side=0, at=run(w[1:]))); continue
            if w[0] == 'halt': out.append(dict(kind='halt', f=f, n=n, side=0, y=years(w[1]), at=run(w[2:]))); continue      # (halt 2013-2013 230:-5 …: the map's way that passes nearest to each place carried nobody in those years)
            if w[0] == 'felled': a, b = (float(v) for v in w[1].split('-')); out.append(dict(kind='felled', f=f, n=n, side=0, at=[[a, *(float(v) for v in w[2].split(':'))], [b, *(float(v) for v in w[2].split(':'))]])); continue
            if w[0] == 'round': out.append(dict(kind='round', f=f, n=n, side=0, at=[float(v) for v in w[1:3]], r=float(w[3]))); continue
            if w[0] == 'front': out.append(dict(kind='front', f=f, n=n, side=side[0], front=side[1], at=run(w[1:]))); continue
            kind = w[0] if w[0] in ('wall', 'gate', 'keep', 'tree', 'clear', 'dry') else 'house'; w = w[1:] if kind != 'house' else w; e = dict(kind=kind, f=f, n=n, side=side[0], front=side[1], v=None, y=(Y0, Y1), h=None, roof=None, around=False, b=None)
            m = re.fullmatch(r'(-?[\d.]+)(?:-([\d.]+))?', w[0]); e['s'] = (float(m[1]), float(m[2] or m[1])); w = w[1:]
            if kind == 'house': fl, h = w[0].split('/'); e.update(fl=int(fl), h=float(h), c=w[1], foot=w[2].split('+'), up=[u.split('+') for u in w[3].split(',')] if w[3] != '-' else [], top=w[4]); w = w[5:]
            elif kind in ('wall', 'gate'): e.update(part=w[0], c=w[1]); w = w[2:]
            elif kind == 'tree': e.update(tree=TREES[w[0]], h=float(w[1])); w = w[2:]
            for q in w:
                if q[0] == '@': v = [-float(q[2:])] if q[1] == '-' else [float(t) for t in q[1:].split('-')]; e['v'] = v      # (@-5: across the middle, looking the other way)
                elif q[:2] == 'h=': e['h'] = float(q[2:])
                elif q[:5] == 'foot=': e['foot_'] = float(q[5:])      # (a wall that begins so high over the ground: a railing on a stone)
                elif q[:2] == 'r=': e['roof'] = q[2:]
                elif q[:2] == 'b=': e['b'] = q[2:]
                elif q[:5] == 'turn=': e['turn'] = math.radians(float(q[5:]))
                elif q[:5] == 'ring=': e['corners'] = [tuple(float(v) for v in p.split(':')) for p in q[5:].split(',')]; e['v'] = [min(v for _, v in e['corners']), max(v for _, v in e['corners'])]; e['s'] = (min(s for s, _ in e['corners']), max(s for s, _ in e['corners'])); e['around'] = True      # (its own outline, corner by corner, the two ends of its front first: a round tower)
                elif q == 'around': e['around'] = True
                elif q[:7] == 'around=': e['around'] = True; e['ends'], e['back'] = ([p for p in s_.split('+') if p] for s_ in (q[7:] + '/').split('/')[:2])      # (around=k_side/k_cage+k_tin: what its gables wear, and its back; without a second its back is as its gables are)
                elif q == 'among': e['around'] = False      # (after ring=: it leans on its neighbours; only its front, and a side that looks on a street, has openings)
                elif q[:4] == 'lime': e['lime'] = int(q[6:]) if q[4:6] == '=-' else 9999      # (a tree with its foot whitewashed; lime=-2015: until then)
                elif q[:5] == 'nopit': e['nopit'] = int(q[7:]) if q[5:7] == '=-' else 9999      # (a tree with neither kerb nor ring round it: it comes up between the blocks; nopit=-2014: until then)
                elif q in ('temples', 'walk', 'stay'): e[q] = True      # (stay: a wall that stands in a roadway, and is meant to)
                elif years(q): e['y'] = years(q)
                else: raise ValueError(q)
            out.append(e)
        except Exception as x: sys.exit(f'{f}.txt line {n}: {line.strip()} ({x!r})')
    return out

H = C['houses']; PH = [Polygon(h['ring']).buffer(0) for h in H]; T = STRtree(PH); S = {f: Street(f) for f in STREETS}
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
gone, wgone, items, walks, dry = set(), {}, [], [], []; FR = {}; ALL = {f: parse(f) for f in S}; LAYS = [f for f in S if any(e['kind'] in ('lay', 'area') and not e.get('when') for e in ALL[f])]      # (in the order of STREETS: where two streets meet, the first of them lays its walk)
for f in LAYS:                                                                                     # (lay walk front 78 604: from the fronts of one side to those of the other)
    R = {s: sorted(q for e in ALL[f] if e['kind'] == 'front' and e['side'] == s for q in e['at']) for s in (1, -1)}
    for e in ALL[f]:
        if e['kind'] == 'lay' and e['at'] is None: v = lambda s, sd: float(np.interp(s, *zip(*R[sd]))) + .3; a, b = e['span']; e['at'] = [[s, -v(s, -1), v(s, 1)] for s in sorted({a, b, *np.arange(math.ceil(a / 2) * 2, b, 2.), *[q[0] + d for r_ in R.values() for q in r_ for d in (-.05, .05) if a < q[0] + d < b]})]
for f, st in S.items():
    E = ALL[f]; off_ = shapely.distance(PH, LineString(st.l)); foot = [st.of(*PH[i].centroid.coords[0]) if off_[i] < 130 else None for i in range(len(H))]
    for side in (1, -1):
        L = [e for e in E if e['side'] == side]; usual = next((e['front'] for e in L), None)
        if usual is None: continue
        own = [q for e in L if e['kind'] == 'front' for q in e['at']]; L = [e for e in L if e['kind'] != 'front']; line = (lambda s: float(np.interp(s, *zip(*sorted(own))))) if own else None      # (where the pictures' own distances are written down, the fronts stand on that line, aslant if it is)
        fr = fronts(st, side, usual) if not own else [line(s) for s in range(int(st.len) + 1)]; mean = lambda a, b: statistics.mean(fr[max(0, int(a)):max(int(a), int(b)) + 1] or [usual]); near = {i: min(abs(st.of(*p)[1]) for p in H[i]['ring']) for i, q in enumerate(foot) if q and q[1] * side > 0}
        # neighbours that stand at the same time meet: a gap of less than 70 cm between two fronts is a slip of the eye
        hs = [e for e in L if e['kind'] == 'house' and not e['around'] and not e['v']]
        for e in hs:
            for q in hs:
                g = q['s'][0] - e['s'][1]
                if q is not e and 0 < abs(g) < .7 and q['y'][0] <= e['y'][1] and e['y'][0] <= q['y'][1]: e['s'] = (e['s'][0], q['s'][0])
        for e in L:
            a, b = e['s']
            if e['kind'] == 'house':
                bent = None if e['v'] or not own else (line(a), line(b))
                if not e['v']: e['v'] = [mean(a, b)]
                if len(e['v']) < 2: d = [max(abs(st.of(*p)[1]) for p in H[i]['ring']) for i, v in near.items() if v < e['v'][0] + 4 and min(b, max(st.of(*p)[0] for p in H[i]['ring'])) - max(a, min(st.of(*p)[0] for p in H[i]['ring'])) > .3 * (b - a)]; e['v'].append(min(e['v'][0] + 24, max(e['v'][0] + 9, statistics.median(d) if d else 0)))
                v0, v1 = e['v']; q = (a, b) if side < 0 else (b, a); v2 = dict(zip((a, b), bent or (v0, v0))); e['ring'] = [st.p(q[1], side * v2[q[1]]), st.p(q[0], side * v2[q[0]]), st.p(q[0], side * v1), st.p(q[1], side * v1)] if 'turn' not in e else turned(st, side, e['turn'], b - a, v1 - v0, *st.p(a, side * v0))
                if 'corners' in e: R = [st.p(s, side * v) for s, v in e['corners']]; way = lambda P: sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])) > 0; e['ring'] = R if way(R) == way(e['ring']) else [R[1], R[0], *R[:1:-1]]
                e['poly'] = Polygon(e['ring'])
            elif e['kind'] in ('wall', 'gate'):
                v = e['v'][0] if e['v'] else usual; n = 1 if e['kind'] == 'gate' else max(1, round((b - a) / 13.6)); run_ = lambda t: st.p(a + (b - a) * t, side * (v + (e['v'][1] - v) * t if e['v'] and len(e['v']) > 1 else v if e['v'] or not own else line(a + (b - a) * t)))
                if e['kind'] == 'wall' and 'turn' not in e and e['v']:                                        # (round a bend in shorter pieces, or it would stand across the lane)
                    off_ = lambda n: max(LineString([run_(k / n), run_((k + 1) / n)]).distance(Point(run_((k + q) / n))) for k in range(n) for q in (.25, .5, .75))
                    while off_(n) > .22 and (b - a) / (n + 1) > 1.7: n += 1
                    if n > max(1, round((b - a) / 13.6)): print(f"  {e['f']} {e['n']}: wall of {b - a:.0f} m goes round a bend in {n} pieces")
                P = [run_(k / n) for k in range(n + 1)] if 'turn' not in e else [tuple(p + (q - p) * k / n for p, q in zip(*(turned(st, side, e['turn'], b - a, 1, *st.p(a, side * v))[i] for i in ((1, 0) if side < 0 else (0, 1))))) for k in range(n + 1)]; e['line'] = P[::-1] if side > 0 else P; e['v'] = [min(e['v'])] if e['v'] else [v]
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
        while s < len(till) and f not in LAYS:                                                     # (a street whose ground is written down has its walks from there)
            r = s
            while r < len(till) and till[r]: r += 1
            if r - s > 2: Q = range(s, r); walks.append((f, Polygon([st.p(q, side * 2) for q in Q] + [st.p(q, side * till[q]) for q in reversed(Q)]).buffer(0)))
            s = max(r, s + 1)

# ── a street's own ground: roadway, walks, belts, the mouths of its side streets, the lines on it, as they were measured (lay, mouth, round, line) ──
def band(st, at):
    at = sorted(at); s0, s1 = at[0][0], at[-1][0]; Q = sorted({float(q) for q in np.arange(math.ceil(s0 / 2) * 2, s1, 2)} | {q[0] for q in at}); a, b = (np.interp(Q, [q[0] for q in at], [q[i] for q in at]) for i in (1, 2)); return Polygon([st.p(s, v) for s, v in zip(Q, a)] + [st.p(s, v) for s, v in zip(Q[::-1], b[::-1])]).buffer(0)
def lanes(f, s): return sorted([float(np.interp(s, [q[0] for q in at], [q[i] for q in at])) for i in (1, 2)] for e in ALL[f] if e['kind'] == 'lay' and e['what'] == 'road' and not e.get('when') for at in [sorted(e['at'])] if at[0][0] <= s <= at[-1][0])
soft = lambda p, by: p.buffer(by, quad_segs=6).buffer(-by, quad_segs=6)
plot_ = lambda e: band(S[e['f']], e['at']) if e['kind'] == 'lay' else Polygon([S[e['f']].p(*q) for q in e['at']]).buffer(0); laid_ = lambda w, fs=None: unary_union([plot_(e) for f in (fs or LAYS) for e in ALL[f] if e['kind'] in ('lay', 'area') and e['what'] == w and not e.get('when')])
LAID_ = {w: laid_(w) for w in LAID}; ROADS, WALKS, ALLEYS, MOUTHS = LAID_['road'], {f: laid_('walk', [f]) for f in LAYS}, LAID_['alley'], []
ON_ = prep(unary_union([ROADS, *WALKS.values()]).buffer(-1.))                                      # (and no wall the city guessed stands out on a walk or a roadway that is written down)
for k, w in enumerate(C['walls']):
    l = LineString(w['line'])
    if ON_.intersects(l): n = max(1, int(l.length)); cut = [ON_.contains(l.interpolate((q + .5) * l.length / n)) for q in range(n)]; c0 = wgone.get(k); wgone[k] = [x or y for x, y in zip(cut, c0)] if c0 else cut
for f in LAYS:
    for e in ALL[f]:
        if e['kind'] == 'mouth':
            st, side = S[f], e['m']; a, b = e['near']; c, d = e['far']; k = lanes(f, (a + b) / 2); kerb = (max(q[1] for q in k) if side > 0 else -min(q[0] for q in k)) if k else 4; to = kerb + e['deep'] if e['deep'] is not None else e['to']; q = Polygon([st.p(s, side * v) for s, v in ((a, kerb - 1.5), (a, kerb), (c, to), (d, to), (b, kerb), (b, kerb - 1.5))]).buffer(0); near = q.buffer(3 * e['r'])
            rim = lambda s: (max(q_[1] for q_ in lanes(f, s)) if side > 0 else -min(q_[0] for q_ in lanes(f, s))) if lanes(f, s) else kerb; Q = np.arange(a - 3 * e['r'] - 2, b + 3 * e['r'] + 2.1, 1.); past = Polygon([st.p(s, side * (rim(s) - .4)) for s in Q] + [st.p(s, side * (to + 3 * e['r'] + 2)) for s in Q[::-1]]).buffer(0)      # (its corners are rounded where it leaves the street, not across the street's own belts)
            u = soft(ROADS.intersection(near).union(q), e['r']).intersection(near).intersection(past).union(q); new = u.difference(ROADS); MOUTHS.append(new)
            if e['alley']: ALLEYS = ALLEYS.union(new)
            else: ROADS = ROADS.union(new)
        elif e['kind'] == 'round': p = Point(S[f].p(*e['at'])); ROADS = ROADS.union(soft(ROADS.intersection(p.buffer(4 * e['r'] + 12)), e['r']).intersection(p.buffer(3 * e['r'] + 8)))
for f in LAYS:                                                                                     # (what of the map's own roadway lies beyond the walks as they were is walk too, up to the houses that stand on it)
    st = S[f]; R = [sorted(e['at']) for e in ALL[f] if e['kind'] == 'lay' and e['what'] == 'road' and not e.get('when')]; bits = []; span = unary_union([band(st, [[at[0][0], -40, 40], [at[-1][0], -40, 40]]) for at in R])      # (no farther than the street was measured: past its end the map's roadway goes on)
    for w in C['ways']:
        if w['name'] != STREETS[f][0]: continue
        l = LineString(w['line']); q = [l.interpolate(d) for d in np.arange(0, l.length + 1.9, 2.)]; sv = [st.of(p.x, p.y) for p in q]
        for a, b, (s, v), (s2, v2) in zip(q, q[1:], sv, sv[1:]):
            if abs(v) < 9 and any(at[0][0] + 1 < s < at[-1][0] - 1 and at[0][0] + 1 < s2 < at[-1][0] - 1 for at in R) and a.distance(b) > .1: bits.append(LineString([a, b]).buffer(w['w'] + .5))
    WALKS[f] = unary_union([WALKS[f], *(b.intersection(span) for b in bits)])
HOLD = box(-14, -62, 40, 46); ROADS, ALLEYS = ROADS.difference(HOLD), ALLEYS.difference(HOLD); WALKS = {f: w.difference(HOLD) for f, w in WALKS.items()}       # (the estate's own ground: streets.js)
K = unary_union([*WALKS.values(), ROADS, ALLEYS, *[LAID_[w] for w in ('belt', 'green', 'lawn', 'tiles', 'stars', 'site', 'blocks', 'setts', 'tanset', 'water', 'void', *PAVING)]]); GREEN, BELT, TILES, STARS, SITE, BLOCKS = (LAID_[w].difference(ROADS.difference(LAID_['road'])) for w in ('green', 'belt', 'tiles', 'stars', 'site', 'blocks')); BLOCKS = BLOCKS.difference(LAID_['road']); TILES, STARS, SITE, BLOCKS = (g.difference(GREEN).difference(BELT) for g in (TILES, STARS, SITE, BLOCKS)); BELT = BELT.difference(GREEN); ROADS = ROADS.difference(unary_union([BELT, GREEN, TILES, STARS, SITE, BLOCKS])); ALLEYS = ALLEYS.difference(ROADS); GREEN = GREEN.difference(ALLEYS); LAWN = LAID_['lawn'].difference(unary_union([ROADS.difference(LAID_['road']), ALLEYS])); GREEN = GREEN.difference(LAWN); ROADS = ROADS.difference(LAWN); BELT = BELT.difference(LAWN); TANS = LAID_['tanset'].difference(GREEN); SETTS = LAID_['setts'].difference(unary_union([GREEN, TANS])); ROADS = ROADS.difference(unary_union([SETTS, TANS])); BELT = BELT.difference(unary_union([SETTS, TANS])); PAV = {}
for w in PAVING: PAV[w] = LAID_[w].difference(unary_union([ROADS, ALLEYS, GREEN, LAWN, BELT, SETTS, TANS, LAID_['void'], *PAV.values()]))
# water: a canal the map has not (water), or had not in some years (-2013 water). Under it the ground that lies under all is cut away; round it the page builds a bank (engine/city/work.js: bank). void: the map's ground goes there, and only what is written with its years comes in its place
WATER = LAID_['water'].difference(unary_union([ROADS, ALLEYS])); GREEN = GREEN.difference(WATER); WET = [(tuple(e['when']), plot_(e)) for f in LAYS for e in ALL[f] if e['kind'] in ('lay', 'area') and e['what'] == 'water' and e.get('when')]; HOLE = unary_union([WATER, *[g for _, g in WET]]).buffer(0)
# ── at the corners ──
# a front is read from its own street; where it would stand in another (on a roadway of the map, or before the building line of another of the four) it ends short of that
K = shapely.set_precision(K.buffer(0), 1e-4); off_K = lambda q: q.difference(K) if q.intersects(K) else q                                    # (a tenth of a millimetre: unions of many strips leave edges that cross each other by less than that)
ROAD = [q for q in (off_K(Polygon(g['rings'][0], g['rings'][1:]).buffer(0)) for g in C['ground'] if g['ty'] == 0) if not q.is_empty] + [q for q in getattr(ROADS, 'geoms', [ROADS]) if not q.is_empty]; RT = STRtree(ROAD); LINE = {}
for f, st in S.items():
    d = {e['side']: e['front'] - .3 for e in ALL[f] if e['side']}; Q = range(-min(40, int(min([LineString(o.l).distance(Point(st.p(0, 0))) for g, o in S.items() if g != f]))) if f == 'hoang-dieu' else 0, int(st.len), 2); far = lambda s, v: st.p(s, v) if s >= 0 else tuple(p + s * q for p, q in zip(st.p(0, v), st.at(0)[2:])); LINE[f] = Polygon([far(q, d[1]) for q in Q] + [far(q, -d[-1]) for q in reversed(Q)]).buffer(0)
OWN = {f: laid_('road', [f]).buffer(2.5) for f in LAYS}
def taken(e, shape, by):
    t = unary_union([ROAD[i].buffer(by) for i in RT.query(shape.buffer(3), 'intersects')] + [LINE[g] for g in S if g != e['f'] and LINE[g].intersects(shape)]); return t.difference(OWN[e['f']]) if e['f'] in OWN else t      # (its own roadway was measured with its front: no need to keep clear of it)
short, was, items = [], items, []
for e in was:
    items.append(e)
    st = S[e['f']]; side = e['side']
    if 'turn' in e or 'corners' in e or e.get('stay'): continue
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
SIGNS = ('u_board', 'u_board_r', 'u_board_r', 'u_board_w', 'u_board_g', 'u_board', 'u_board_y', 'u_board_r', 'u_board_w', 'u_board')      # (u_board: a big sign whose colour nobody wrote down; u_board_b, _r, _g, _w, _y: blue, red, green, white, yellow)
def part(p, e):
    if p == 'u_board': p = SIGNS[(e['n'] * 7 + e['f'].__len__() * 3 + int(e['s'][0])) % len(SIGNS)]
    p = 'u_board' if p == 'u_board_b' else p
    if p not in kit: sys.exit(f"{e['f']}.txt line {e['n']}: no part {p} in the kit")
    return idx('parts', p)
sq = {}; key = lambda x, z: f'{math.floor(x / TS)}_{math.floor(z / TS)}'
def cell(k): return sq.setdefault(k, dict(n=C['n'][k], out=[], wout=[], tout=[], sout=[], kept=[], h=[], w=[], trees=[], pave=[], land=[], gout=[], bed=[], over=[], lines=[], ways=[], poles=[], rails=[], things=[], posts=[], halt=[], quiet=[], bare=[], cars=[], drops=[], steps=[], dirs=[], go=[], dl=[], ds=[], gos=[], still=[], lights=[], stops=[]))
cm = lambda P, k: [round((v - int(k.split('_')[a]) * TS) * 100) for p in P for a, v in enumerate(p)]
for i in sorted(gone): cell(H[i]['sq'])['out'].append(H[i]['k'])
for k, cut in sorted(wgone.items()):
    w = C['walls'][k]; c = cell(w['sq']); c['wout'].append(w['k']); l = LineString(w['line']); n = len(cut); q = 0
    while q < n:
        if cut[q]: q += 1; continue
        r = q
        while r < n and not cut[r]: r += 1
        if r - q > min(5, .7 * n): a, b = q * l.length / n, r * l.length / n; pts = [l.interpolate(a)] + [Point(p) for p in w['line'] if a + .5 < l.project(Point(p)) < b - .5] + [l.interpolate(b)]; c['kept'].append([w['kind'], cm([(p.x, p.y) for p in pts], w['sq'])])
        q = r
polys = [e['poly'] for e in items if e['kind'] == 'house']; TP = STRtree(polys)
# ── a house at a corner ── which of its other sides have a roadway or a lane before them, within nine metres and no house between: a side that looks on a street has windows and shutters, it is no blind wall (engine/city/work.js: asWritten)
OLD = [i for i in range(len(H)) if i not in gone]; OT = STRtree([PH[i] for i in OLD]); WAYS_ = ROAD + [q for q in getattr(ALLEYS, 'geoms', [ALLEYS]) if not q.is_empty] + [q for q in (off_K(Polygon(g['rings'][0], g['rings'][1:]).buffer(0)) for g in C['ground'] if g['ty'] == 2) if not q.is_empty]; WT_ = STRtree(WAYS_); BY = [e for e in items if e['kind'] == 'house']
def looks(e):
    if e['around'] or len(e['ring']) != 4: return 0
    y = min(max(2013, e['y'][0]), e['y'][1]); m = e['poly'].centroid; o = 0
    for i in (1, 2, 3):
        (ax, az), (bx, bz) = e['ring'][i], e['ring'][(i + 1) % 4]; l = math.hypot(bx - ax, bz - az); n = 0
        if l < 4: continue
        nx, nz = (bz - az) / l, (ax - bx) / l; k = 1 if (ax - m.x) * nx + (az - m.y) * nz > 0 else -1
        for f in (.2, .5, .8):
            x, z = ax + (bx - ax) * f, az + (bz - az) * f; p = Point(x, z); r = LineString([(x + nx * k * .3, z + nz * k * .3), (x + nx * k * 9, z + nz * k * 9)]); near = lambda G: min((p.distance(q) for q in (g.intersection(r) for g in G) if not q.is_empty), default=99)
            way = near(WAYS_[j] for j in WT_.query(r, 'intersects')); n += way < 9 and way < near([PH[OLD[j]] for j in OT.query(r, 'intersects')] + [polys[j] for j in TP.query(r, 'intersects') if BY[j] is not e and BY[j]['y'][0] <= y <= BY[j]['y'][1]])
        o |= (n > 1) << i
    return o
row = set(); at = np.array([t['at'] for t in C['trees']])                                           # where the trees of a street's row are written down one by one, the city's own of that row go
for f, st in S.items():
    P = np.array(st.l)
    for side in (1, -1):
        W = [e for e in items if e['f'] == f and e['side'] == side and e['kind'] == 'tree']
        if f not in MID or len(W) < 4: continue
        for i in np.flatnonzero((np.abs(at - (P.min(0) + P.max(0)) / 2) < (P.max(0) - P.min(0)) / 2 + 40).all(1)):
            s, v = st.of(*at[i]); v *= side
            if 3 < v < W[0]['front'] + 1.5 and min(e['s'][0] for e in W) - 25 < s < max(e['s'][0] for e in W) + 25 and any(abs(e['s'][0] - s) < 40 for e in W): row.add(i)
if LAYS:                                                                                           # none stands in a roadway that was measured, nor on its walks where the trees of its row are written down
    for f in LAYS:
        W = [e['s'][0] for e in items if e['f'] == f and e['kind'] == 'tree'];
        for i in np.flatnonzero(shapely.contains_xy(WALKS[f], at)):
            if W and min(abs(S[f].of(*at[i])[0] - s) for s in W) < 90: row.add(int(i))
    row |= {int(i) for i in np.flatnonzero(shapely.contains_xy(unary_union([ROADS, ALLEYS, *[band(S[e['f']], e['at']) for f in LAYS for e in ALL[f] if e['kind'] == 'felled']]).buffer(.4), at))}
for i, t in enumerate(C['trees']):
    if i in row or len(TP.query(Point(t['at']).buffer(.5), 'intersects')): cell(t['sq'])['tout'].append(t['k'])
for t in C['poles']:
    if len(TP.query(Point(t['at']).buffer(.3), 'intersects')): cell(t['sq'])['sout'].append(t['k'])
for e in items:
    y = list(e['y'])
    if e['kind'] == 'house':
        c = e['poly'].centroid; k = key(c.x, c.y); d = lambda v: round(v * 10)
        cell(k)['h'].append([*y, e['side'] * (1 + list(S).index(e['f'])), d(e['s'][0]), d(e['s'][1]), d(e['v'][0]), d(e['v'][1]), round(e['h'] * 100), e['fl'], idx('colours', P2(e['c'])), idx('roofs', e['roof'] or ROOF.get(e['top'], 'flat')), int(e['around']) | looks(e), idx('boards', e['b']) if e['b'] else -1, [part(p, e) for p in e['foot']], [[part(p, e) for p in u] for u in e['up']], part(e['top'], e) if e['top'] != '-' else -1, cm(e['ring'], k), *([[part(p, e) for p in e['ends']], [part(p, e) for p in e['back']]] if e.get('ends') else [])])
    elif e['kind'] == 'tree':
        k = key(*e['at']); cell(k)['trees'].append([*cm([e['at']], k), e['tree'], round(e['h'] * 10), *y, *([e.get('lime') or 0, *([e['nopit']] if e.get('nopit') else [])] if e.get('lime') or e.get('nopit') else [])])
        if e['tree'] == TREES['xa-cu-cao']: cell(k)['things'].append(['tuft', *cm([e['at']], k), round(e['at'][0] * 7919) % 360])                   # (these stand on a lawn: the grass at their foot)
    else:
        for a, b in zip(e['line'], e['line'][1:]): k = key((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); cell(k)['w'].append([*y, round((e['h'] or 0) * 100), idx('colours', P2(e['c'])), part(e['part'], e), int(e['kind'] == 'gate') | round(100 * e.get('foot_', 0)) << 1, cm([a, b], k)])
# ── the measured ground, laid into the squares ──
def polys_of(g): return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area > .04]
def into(ty, own, shape, k='bed', when=()):
    n = 0
    for p in polys_of(shape):
        p = p.simplify(.02).buffer(0); x0, z0, x1, z1 = p.bounds
        for i in range(math.floor(x0 / TS), math.floor(x1 / TS) + 1):
            for j in range(math.floor(z0 / TS), math.floor(z1 / TS) + 1):
                q_ = f'{i}_{j}'
                if q_ not in C['n']: continue
                for q in polys_of(p.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS))): cell(q_)[k].append([*when, ty | own << 4, *[cm(list(r.coords)[:-1], q_) for r in (q.exterior, *q.interiors)]]); n += 1
    return n
swept = set()
if LAYS:
    into(0, 0, ROADS); into(2, 0, ALLEYS); into(3, 0, BELT); into(5, 0, GREEN); into(5, OWN_['lawn'], LAWN); into(1, 3, TILES); into(1, 12, STARS); into(2, 13, SITE); into(1, 6, BLOCKS); into(3, OWN_['setts'], SETTS); into(3, OWN_['tanset'], TANS); into(4, OWN_['water'], WATER); REP = [(e['when'], e['what'], band(S[f], e['at'])) for f in LAYS for e in ALL[f] if e['kind'] == 'repave']; OVER_ = collections.defaultdict(list); [OVER_[tuple(e['when'])].append(plot_(e)) for f in LAYS for e in ALL[f] if e.get('when') and e['kind'] in ('lay', 'area') and LAID[e['what']] == 1]
    ANEW, OVER = [(e_, w, B, box(*B.bounds)) for e_, w, B in REP], [(e_, B, box(*B.bounds)) for e_, B in ((k_, unary_union(L)) for k_, L in OVER_.items())]
    def paved(own, g, y=(Y0, Y1), reps=ANEW, overs=OVER):
        """a walk's ground: where it was laid anew within the years that are shown, each time in its own years (of two layings of one place each has its own); and under what lies on it in some years only it lies in the others: two walks at one height would show through each other"""
        if g.is_empty or y[0] > y[1]: return
        for n, ((a, b), B, near_) in enumerate(overs):
            if a > y[1] or b < y[0] or not near_.intersects(g): continue
            p = g.intersection(B)
            if p.is_empty or p.area < .005: continue
            [paved(own, p, q, reps, overs[n + 1:]) for q in ((y[0], a - 1), (b + 1, y[1]))]; g = g.difference(B)
        for n, ((a, b), w, B, near_) in enumerate(reps):
            if a > y[1] or b < y[0] or not near_.intersects(g): continue
            p = g.intersection(B)
            if p.is_empty or p.area < .005: continue
            into(1, OWN_[w], p, 'over', (max(a, y[0]), min(b, y[1]))); [paved(own, p, q, reps[n + 1:], ()) for q in ((y[0], a - 1), (b + 1, y[1]))]; g = g.difference(B)
        into(1, own, g) if y == (Y0, Y1) else into(1, own, g, 'over', y)
    [paved(PAVING[w], g) for w, g in PAV.items()]; rest = K.difference(unary_union([ROADS, ALLEYS, BELT, GREEN, LAWN, TILES, STARS, SITE, BLOCKS, SETTS, TANS, WATER, LAID_['void'], *PAV.values()]))      # (tiles: a strip between roadways laid with grey squares of cement; stars: a path of small pink ones; site: the trodden earth of a building site)
    firm = lambda g: shapely.set_precision(g.buffer(0), 1e-4); rest = firm(rest)                   # (as K above: edges that cross each other by less than a tenth of a millimetre)
    for f in WALKS: w_ = firm(WALKS[f]); paved(PAVED[f], rest.intersection(w_)); rest = firm(rest.difference(w_))
    dated = collections.defaultdict(list)
    for f in LAYS:
        for e in ALL[f]:
            if e.get('when') and e['kind'] in ('lay', 'area'): dated[tuple(e['when'])].append((e['what'], f, plot_(e)))
    for when, L in sorted(dated.items()):                                                          # (what lies in the middle of others: the finer ground wins, a belt over the path round it)
        top_ = Polygon()
        for w_ in ('water', 'belt', 'setts', 'tanset', 'green', 'lawn', 'tiles', 'blocks', 'works', 'stars', *PAVING, 'walk', 'site', 'alley', 'road'):
            for f in LAYS:
                g_ = unary_union([p for q, h, p in L if q == w_ and h == f]).difference(top_); g_.is_empty or into(LAID[w_], OWN_.get(w_, PAVED[f] if w_ == 'walk' else 0), g_, 'over', when)
            top_ = unary_union([top_, *[p for q, _, p in L if q == w_]])
    for i in range(math.floor(HOLE.bounds[0] / TS), math.floor(HOLE.bounds[2] / TS) + 1) if not HOLE.is_empty else []:      # (what lies under all: whole in a square without water, in the map's own pieces where there is some)
        for j in range(math.floor(HOLE.bounds[1] / TS), math.floor(HOLE.bounds[3] / TS) + 1):
            k = f'{i}_{j}'; sq_ = box(i * TS, j * TS, i * TS + TS, j * TS + TS)
            if k not in C['n'] or HOLE.intersection(sq_).area < .1: continue
            under = [(g['k'], Polygon(g['rings'][0], g['rings'][1:]).buffer(0)) for g in C['ground'] if g['sq'] == k and g['ty'] == 8]; cell(k)['gout'] += [n for n, p in under if p.intersects(HOLE)]
            for p in [p for _, p in under if p.intersects(HOLE)] or ([] if under else [sq_]): into(8, 0, p.difference(HOLE))
    near = prep(K); ALONG = {f: LineString(S[f].l).buffer(max([abs(v) for e in ALL[f] if e['kind'] == 'front' for _, v in e['at']] or [12]) + 3) for f in LAYS}
    for i, g in enumerate(C['ground']):
        if g['ty'] in (4, 8): continue
        p = Polygon(g['rings'][0], g['rings'][1:]).buffer(0)
        if not near.intersects(p) or p.intersection(K).area < .02: continue
        swept.add((g['sq'], g['k'])); cell(g['sq'])['gout'].append(g['k'])
        for q in polys_of(p.difference(K.buffer(.01))):
            own = g['own']
            if g['ty'] == 1 and not own:                                                           # (a strip of the map's walk that is left along the street itself, behind what was measured, wears what the street's walk wears, not what the dice laid there)
                f = next((f for f in LAYS if q.distance(WALKS[f]) < .1 and q.within(ALONG[f])), None); own = PAVED[f] if f else own
            cell(g['sq'])['bed'].append([g['ty'] | own << 4, *[cm(list(r.coords)[:-1], g['sq']) for r in (q.exterior, *q.interiors)]])
    # the lines painted on it
    for f in LAYS:
        for e in ALL[f]:
            if e['kind'] != 'line': continue
            st = S[f]; at = sorted(e['at']); Q = sorted({float(q) for q in np.arange(math.ceil(at[0][0] / 4) * 4, at[-1][0], 4)} | {q[0] for q in at}); l = LineString([st.p(s, float(np.interp(s, [q[0] for q in at], [q[1] for q in at]))) for s in Q]); x0, z0, x1, z1 = l.bounds
            for i in range(math.floor(x0 / TS), math.floor(x1 / TS) + 1):
                for j in range(math.floor(z0 / TS), math.floor(z1 / TS) + 1):
                    for q in getattr(l.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS)), 'geoms', None) or [l.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS))]:
                        if q.geom_type == 'LineString' and q.length > .3 and f'{i}_{j}' in C['n']: cell(f'{i}_{j}')['dl' if e.get('when') else 'lines'].append([*(e.get('when') or ()), int(e['dash']), round(e['w'] * 100), round(l.project(Point(q.coords[0])) * 100), *cm(list(q.coords), f'{i}_{j}')])
    for f in LAYS:                                                                                 # crosses of ochre tiles let into a walk: three metres over, their arms in steps of two feet
        for s, v in [q for e in ALL[f] if e['kind'] == 'crosses' for q in e['at']]:
            for a, b in ((1.5, .6), (.9, 1.8), (.3, 3.)):
                p, q = S[f].p(s - a, v), S[f].p(s + a, v); k = key(*S[f].p(s, v))
                if k in C['n']: cell(k)['lines'].append([2, round(b * 100), 0, *cm([p, q], k)])
    import random                                                                                  # cars and motorbikes that stand in rows: where, their heads turned so far to the right of the way along the street
    for f in LAYS:
        for e in ALL[f]:
            if e['kind'] != 'park': continue
            a, b = e['s']; v0, v1 = e['v'][0], e['v'][-1]; s = a + e['step'] / 2; dice = random.Random(f'{f} {a} {b} {v0}')      # (a throw of its own for every row: what is added elsewhere moves none of them)
            while s < b:
                if dice.random() < e['p']:
                    q = S[f].p(s + dice.uniform(-.12, .12), v0 + (v1 - v0) * (s - a) / (b - a) + dice.uniform(-.15, .15) * (2 if e['car'] else 1)); dx, dz = S[f].at(s)[2:]; h = math.atan2(dz, dx) + e['turn'] + dice.gauss(0, .035 if e['car'] else .06) + (math.pi if e['car'] and dice.random() < .3 else 0); k = key(*q)
                    if k in C['n']: cell(k)['cars'].append([*cm([q], k), round(math.degrees(h)) % 360, round(dice.random() * 999) + (1000 if e['car'] else 0), *(e['yrs'] or ())])
                s += e['step']
    for f in LAYS:                                                                                 # hedges and railings between the roadways, in pieces of six metres
        for e in ALL[f]:
            if e['kind'] != 'rail': continue
            P = [S[f].p(*e['at'][0])]
            for (s0, v0), (s1, v1) in zip(e['at'], e['at'][1:]): n = 1 if e['hedge'] == 5 else max(1, round(math.hypot(s1 - s0, v1 - v0) / 6)); P += [S[f].p(s0 + (s1 - s0) * q / n, v0 + (v1 - v0) * q / n) for q in range(1, n + 1)]
            for p, q in zip(P, P[1:]):
                k = key((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                if k in C['n']: cell(k)['rails'].append([int(e['hedge']), *cm([p, q], k), *(e['y'] or ())])
    parts_ = lambda l: [(f'{i}_{j}', list(q.coords) if l.project(Point(q.coords[0])) <= l.project(Point(q.coords[-1])) else list(q.coords)[::-1]) for i in range(math.floor(l.bounds[0] / TS), math.floor(l.bounds[2] / TS) + 1) for j in range(math.floor(l.bounds[1] / TS), math.floor(l.bounds[3] / TS) + 1) for g in [l.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS))] for q in getattr(g, 'geoms', [g]) if q.geom_type == 'LineString' and q.length > .05 and f'{i}_{j}' in C['n']]
    for f in LAYS:
        for e in ALL[f]:
            if e['kind'] == 'step':
                a, b = e['s']
                if e['stairs']: P = [S[f].p(s, v) for s, v in ((a, e['v'][0]), (b, e['v'][0]), (b, e['v'][1]), (a, e['v'][1]))]; k = key(*P[0]); cell(k)['ds' if e.get('when') else 'steps'].append([*(e.get('when') or ()), 1, 0, 0, *cm(P, k)]); continue
                Q = [a, *[q for q in np.arange(math.ceil(a / 4) * 4, b, 4.) if a + .3 < q < b - .3], b]
                for k, p in parts_(LineString([S[f].p(s, e['v'][0] + (e['v'][-1] - e['v'][0]) * (s - a) / (b - a)) for s in Q])): cell(k)['ds' if e.get('when') else 'steps'].append([*(e.get('when') or ()), 0, round(e['h'] * 100), round(e['w'] * 100), *cm(p, k)])
            if e['kind'] == 'go':
                for k, p in parts_(LineString([S[f].p(*q) for q in e['at']])): cell(k)['gos' if e.get('when') else 'go'].append([*(e.get('when') or ()), 4 if e['one'] else 2 if e['small'] else 1, round(e['half'] * 20), STREETS[f][0], *cm(p, k)])
        # (its bearing every four metres, evened over twenty-five, and the same for as long as it stays within a degree: what is laid in a pattern runs true along it)
        st = S[f]; g = lambda s: np.array([st.at(min(max(s + d, 0), st.len - .1))[2:] for d in range(-12, 13, 4)]).mean(0); run_, was = [], None
        for s in range(0, int(st.len), 4):
            d = g(s); a = math.degrees(math.atan2(d[1], d[0])); a = was if was is not None and abs((a - was + 180) % 360 - 180) < 1.1 else round(a * 2) / 2; p, q = st.p(s, 0), st.p(min(s + 4, st.len - .1), 0)
            if a == was: run_[-1][1] = q
            else: run_.append([p, q, a])
            was = a
        for p, q, a in run_:
            for i in range(math.floor((min(p[0], q[0]) - 45) / TS), math.floor((max(p[0], q[0]) + 45) / TS) + 1):
                for j in range(math.floor((min(p[1], q[1]) - 45) / TS), math.floor((max(p[1], q[1]) + 45) / TS) + 1):
                    if f'{i}_{j}' in sq: sq[f'{i}_{j}']['dirs'].append([round(v, 1) for v in (p[0] - i * TS, p[1] - j * TS, q[0] - i * TS, q[1] - j * TS)] + [a])
    # the map's ways run up the middle of the roadways as they were (the traffic goes by them): a way keeps its number, its corners move
    TOLD = {f: [sorted(e['at']) for e in ALL[f] if e['kind'] == 'way'] for f in LAYS}              # (way 72:-6.3:1 …: where the traffic keeps, when that is not the whole roadway)
    def mids(f, s):
        own = [[float(np.interp(s, [q[0] for q in at], [q[i] for q in at])) for i in (1, 2)] for at in TOLD[f] if at[0][0] <= s <= at[-1][0]]; return [((a + b) / 2, (b - a) / 2) for a, b in own or lanes(f, s)]
    NAME = {STREETS[f][0]: [g for g in LAYS if STREETS[g][0] == STREETS[f][0]] for f in LAYS}; bent = 0; dropped = []; whose = lambda w: min(NAME[w['name']], key=lambda f: min(S[f].tree.query(p)[0] for p in w['line'])) if w['name'] in NAME else None; ENDS = {e['f']: e['s'] for f in LAYS for e in ALL[f] if e['kind'] == 'ends'}      # (ends 606: there the roadway stopped in those years; what the map has beyond it is a path: width 0)
    LESS = [(f, e) for f in LAYS for e in ALL[f] if e['kind'] == 'without' and e['any']]; WITHIN = lambda sv, e: all(e['s'][0] <= s <= e['s'][1] and e['v'][0] <= v <= e['v'][1] for s, v in sv)
    for w in C['ways']:
        if any(WITHIN([S[f].of(*p) for p in w['line']], e) for f, e in LESS): cell(w['sq'])['ways'].append([w['k'], -1, *cm(w['line'], w['sq'])]); dropped.append((w['sq'], w['k'])); continue
        f = whose(w)
        if not f: continue
        st = S[f]; sv = [st.of(*p) for p in w['line']]; ends = [(e['at'][0][0], e['at'][-1][0]) for e in ALL[f] if e['kind'] == 'lay' and e['what'] == 'road' and not e.get('when')]; far = min((abs(v) for _, v in sv), default=99)
        if any(e['kind'] == 'without' and WITHIN(sv, e) for e in ALL[f]): cell(w['sq'])['ways'].append([w['k'], -1, *cm(w['line'], w['sq'])]); dropped.append((w['sq'], w['k'])); continue
        if far > 32: continue
        if f in ENDS and min(s for s, _ in sv) > ENDS[f] - 2: cell(w['sq'])['ways'].append([w['k'], 0, *cm(w['line'], w['sq'])]); continue
        if not any(a < s < b for s, _ in sv for a, b in ends): continue
        one = 0 if not w['kind'] & 4 or abs(sv[-1][0] - sv[0][0]) < 6 else 1 if sv[-1][0] > sv[0][0] else -1
        med = statistics.median([v for _, v in sv]); lo, hi = min(a for a, _ in ends), max(b for _, b in ends); ln = LineString(w['line']); X0, Z0 = (int(v) * TS for v in w['sq'].split('_')); out, W_ = [], []
        for d in sorted({*np.arange(0, ln.length, 8.), ln.length, *[ln.project(Point(p)) for p in w['line']]}):
            p = ln.interpolate(d); s, v = st.of(p.x, p.y); M = mids(f, s)
            if f in ENDS and s > ENDS[f]: continue
            if not M: out.append((p.x, p.y)); continue
            if one and len(M) > 1: M = sorted(M)[1:] if one > 0 else sorted(M)[:-1]                     # (whoever goes one way only keeps to the right: with the street in the roadway on its right, against it in the one on its left)
            m, half = min(M, key=lambda q: abs(q[0] - med)); k = max(0., min(1., (min(s - lo, hi - s) + 2) / 14)); W_.append(half); q = st.p(s, v + (m - v) * k)
            for axis, o in ((0, X0), (1, Z0)):                                                     # (its end on the edge of a square stays on that edge)
                for edge in (o, o + TS):
                    if abs((p.x, p.y)[axis] - edge) < .06 and abs(q[axis] - edge) > .001:
                        dx, dz = st.at(s)[2:]; g = (dx, dz)[axis]; t_ = (edge - q[axis]) / g if abs(g) > .3 else 0; q = (q[0] + dx * t_, q[1] + dz * t_); q = (edge, q[1]) if axis == 0 else (q[0], edge)
            out.append((min(X0 + TS, max(X0, q[0])), min(Z0 + TS, max(Z0, q[1]))))
        if W_: bent += 1; cell(w['sq'])['ways'].append([w['k'], round(statistics.median(W_) * 20), *cm([p for a, p in enumerate(out) if a in (0, len(out) - 1) or math.dist(p, out[a - 1]) > .3], w['sq'])])
    # (path 4.1 22:51 …: the map's way that begins and ends nearest to where this one does runs along it; move 20:-13 20:-16: a knot of ways moves, on the edge of a square along that edge)
    xy_ = lambda f, q: np.array(S[f].p(*q)); laid_ways = {}
    for f in LAYS:
        for e in ALL[f]:
            if e['kind'] != 'path': continue
            P = [xy_(f, q) for q in e['at']]; far_ = lambda w: min(math.dist(w['line'][0], P[0]) + math.dist(w['line'][-1], P[-1]), math.dist(w['line'][0], P[-1]) + math.dist(w['line'][-1], P[0])); w = min(C['ways'], key=far_)
            if far_(w) > 9: print(f"  {f} {e['n']}: no way of the map's begins and ends there ({far_(w):.0f} m off)"); continue
            Q = P if math.dist(w['line'][0], P[0]) < math.dist(w['line'][0], P[-1]) else P[::-1]; laid_ways[(w['sq'], w['k'])] = (w, e['half'], [np.array(w['line'][0]), *Q[1:-1], np.array(w['line'][-1])])
    for f in LAYS:
        for e in ALL[f]:
            if e['kind'] != 'move': continue
            a, b = (xy_(f, q) for q in e['at']); hit = 0
            for w in C['ways']:
                k = (w['sq'], w['k'])
                if k in dropped: continue
                line = laid_ways[k][2] if k in laid_ways else [np.array(p, float) for p in w['line']]; new = []
                for p in line:
                    if math.dist(p, a) < 1.6: q = b.copy(); q = np.array([p[i] if abs(p[i] / TS - round(p[i] / TS)) < 3e-4 else q[i] for i in (0, 1)]); hit += 1; new.append(q)
                    else: new.append(p)
                if any(p is not q for p, q in zip(line, new)): laid_ways[k] = (w, laid_ways[k][1] if k in laid_ways else w['w'], new)
            if not hit: print(f"  {f} {e['n']}: no knot there")
    for (sq_, k), (w, half, line) in laid_ways.items(): X0, Z0 = (int(v) * TS for v in sq_.split('_')); cell(sq_)['ways'].append([k, round(half * 20), *cm([(min(X0 + TS, max(X0, p[0])), min(Z0 + TS, max(Z0, p[1]))) for p in line], sq_)])
    # its poles and lamps stand behind the kerb as it was
    moved = 0; POSTS = {f: [e for e in ALL[f] if e['kind'] in ('poles', 'lamps')] for f in LAYS}; wide = K.buffer(4)
    for t in C['poles']:
        p = Point(t['at']); f = min(LAYS, key=lambda f: LineString(S[f].l).distance(p)); st = S[f]; s, v = st.of(*t['at'])
        if POSTS[f] and wide.contains(p) and min(e['at'][0][0] for e in POSTS[f]) - 30 < s < max(e['at'][-1][0] for e in POSTS[f]) + 30: cell(t['sq'])['sout'].append(t['k']) if t['k'] not in cell(t['sq'])['sout'] else None; continue
        if not near.contains(p) and K.distance(p) > 1: continue
        R = lanes(f, s)
        if not R: continue
        side = 1 if v > (R[0][0] + R[-1][1]) / 2 else -1; q = st.p(s, R[-1][1] + .6 if side > 0 else R[0][0] - .6); k = key(*q); c = cell(t['sq'])
        if t['k'] not in c['sout']: c['sout'].append(t['k'])
        if ROADS.union(ALLEYS).distance(Point(q)) > .3 and k in C['n']: moved += 1; cell(k)['poles'].append([*cm([q], k), t['kind'], t['a'], t['u']])
    # those written down one by one: where their feet are; the arm over the roadway; the cables from one to the next (a run of its own number, engine/city/work.js: itemsOf), and from some of them to the houses about
    HF = [(e, LineString([e['ring'][0], e['ring'][1]])) for e in items if e['kind'] == 'house' and not e['around']]; HT = STRtree([l for _, l in HF]); hung = 0
    for f in LAYS:
        for e in POSTS[f]:
            P = [S[f].p(s, v) for s, v in e['at']]; heavy = e['how'] == 'heavy'; sort_ = lambda u: 'heavy' if (u * .37) % 1 > .86 else 'light' if (u * .37) % 1 < .06 else ''      # (things.js: slack; a run's number says how many cables it carries)
            if e['kind'] == 'poles':
                m = np.mean(P, 0); busy = {t['u'] for t in C['poles'] if math.dist(t['at'], m) < 420} | {q[4] for c in sq.values() for q in c['poles']}; u = next(u for u in sorted(range(256), key=lambda u: ((u * 53 + e['n'] * 17) % 256)) if u not in busy and sort_(u) == e['how'])
            else: u = 0
            for (s, v), q in zip(e['at'], P):
                R = lanes(f, s); c = min((abs(v - (a + b) / 2), (a + b) / 2) for a, b in R)[1] if R else 0; dx, dz = S[f].at(s)[2:]; g = 1 if c > v else -1; ax, az = -dz * g, dx * g; k = key(*q)                           # (across, toward the roadway's middle)
                if k not in C['n']: continue
                cell(k)['poles'].append([*cm([q], k), (5 if any(q['kind'] == 'lamps' for q in POSTS[f]) else 0) if e['kind'] == 'poles' else (dict(arm=13 if f == 'kim-ma' else 8, old=8, two=9 if f == 'kim-ma' else 3, globe=4) if f in ('van-bao', 'kim-ma') else dict(arm=2, two=3, globe=4, mast=9)).get(e['how'], 1), round(math.atan2(ax, -az) / (2 * math.pi) * 255) % 255, u, *(e.get('yrs') or ())])
                if e['kind'] == 'poles':
                    near_ = sorted((HF[i][1].distance(Point(q)), int(i)) for i in HT.query(Point(q).buffer(17))); dice = random.Random(round(s * 10)); seen_ = 0
                    for d, i in near_:
                        h_, l = HF[i]
                        if d < 1.6 or h_['h'] < 4.4 or seen_ >= (5 if heavy else 1 if e['how'] == 'light' else 4) or dice.random() < .25: continue
                        a = l.interpolate(max(.4, min(l.length - .4, l.project(Point(q)) + dice.uniform(-2.5, 2.5)))); cell(k)['drops'].append([*cm([q, (a.x, a.y)], k), round(100 * (5.2 + dice.random() * .9)), round(100 * min(h_['h'] - .5, 3.6 + dice.random() * 2.4))]); seen_ += 1; hung += 1
    print(f"{sum(len(e['at']) for v in POSTS.values() for e in v)} poles and lamps written down, {hung} cables to houses")
    print(f"ground as measured: {K.area:.0f} m2 ({ROADS.area:.0f} roadway), {len(swept)} pieces of the map's taken away or cut, {bent} ways bent, {moved} poles moved")
ground = [(g, Polygon(g['rings'][0], g['rings'][1:]).buffer(0)) for g in C['ground'] if (g['sq'], g['k']) not in swept]; NEAR = {f: LineString(st.l).buffer(24) for f, st in S.items()}; WIDE = {f: LineString(st.l).buffer(max(30, max(e['front'] for e in items if e['f'] == f) + 8)) for f, st in S.items()}
for g, p in ground:
    if p.is_empty or g['ty'] != 1: continue
    f = max(S, key=lambda q: p.intersection(NEAR[q]).area if p.intersects(NEAR[q]) else 0)
    if p.intersects(WIDE[f]) and p.intersection(WIDE[f]).area > .6 * p.area and g['own'] != PAVED[f]: cell(g['sq'])['pave'].append([g['k'], PAVED[f]])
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
# … and up to the walls of whoever brings the ground behind them himself (../drawn/upto.json: his ring, how far off it the map's walk may end), laid with what the walk it carries on is laid with (laid: boxes where the page lays that anew, fronts.js: LAID)
UPTO = [(u, Polygon(np.reshape(u['ring'], (-1, 2))).buffer(0)) for u in json.load(open(SRC + 'upto.json'))]; WG = [(g, p) for g, p in ground if g['ty'] == 1]
for u, R in UPTO:
    a = R.buffer(u['wide'], join_style=2).difference(unary_union([R.buffer(-.15), *[q.buffer(.1) for v, q in UPTO if v is not u], *[ground[i][1].buffer(.35 if ground[i][0]['ty'] in (0, 2) else -.05) for i in GT.query(R.buffer(u['wide'] + 1), 'intersects') if ground[i][0]['ty'] != 8]])).difference(unary_union([PH[i] for i in T.query(R.buffer(u['wide']), 'intersects') if i not in gone]).difference(R.buffer(1.5)))
    if 'only' in u: a = a.intersection(box(*u['only']))
    for p in polys_of(a.buffer(-.12).buffer(.12, join_style=2).simplify(.03)):
        by = max(((p.buffer(.6).intersection(q).area, g['own']) for g, q in WG if q.distance(p) < .6), default=None)
        if p.area < 3 or not by: continue
        parts = [(p.intersection(box(*b[:4])), b[4]) for b in u.get('laid', [])]; parts.append((p.difference(unary_union([box(*b[:4]) for b in u.get('laid', [])])), by[1]))
        for r, own in parts:
            if r.is_empty: continue
            x0, z0, x1, z1 = r.bounds
            for i in range(math.floor(x0 / TS), math.floor(x1 / TS) + 1):
                for j in range(math.floor(z0 / TS), math.floor(z1 / TS) + 1):
                    k = f'{i}_{j}'
                    for q in polys_of(r.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS))) if k in C['n'] else []:
                        if q.area > .5: laid += q.area; print(f"  before {u['id']}: {q.area:.0f} m2 of {own} in {k}"); cell(k)['land'].append([own, *[cm(list(c.coords)[:-1], k) for c in (q.exterior, *q.interiors)]])
for f in S:      # (what was seen to stand at its spot; the corners' posts with the streets' names)
    for e in ALL[f]:
        if e['kind'] in ('quiet', 'bare', 'still'):
            g_ = Polygon([S[f].p(*q) for q in e['at']]).buffer(0); x0, z0, x1, z1 = g_.bounds
            for i in range(math.floor(x0 / TS), math.floor(x1 / TS) + 1):
                for j in range(math.floor(z0 / TS), math.floor(z1 / TS) + 1):
                    if f'{i}_{j}' in C['n']: [cell(f'{i}_{j}')[e['kind']].append(cm(list(q.exterior.coords)[:-1], f'{i}_{j}')) for q in polys_of(g_.intersection(box(i * TS, j * TS, i * TS + TS, j * TS + TS)))]
        if e['kind'] == 'halt':
            for q in e['at']:
                p_ = Point(S[f].p(*q)); w_ = min(C['ways'], key=lambda w: LineString(w['line']).distance(p_)); m_ = LineString(w_['line']).distance(p_); print(f"  {f} {e['n']}: {q[0]:g}:{q[1]:g} halts {w_['name']} {w_['sq']}/{w_['k']}, {m_:.1f} m off"); cell(w_['sq'])['halt'].append([*e['y'], w_['k']])
        if e['kind'] not in ('thing', 'names', 'light', 'stop'): continue
        s_, v_ = e['at'][:2]; q = S[f].p(s_, v_); k = key(*q); d = np.array(S[f].p(s_ + .5, v_)) - S[f].p(s_ - .5, v_); run_ = math.degrees(math.atan2(d[0], -d[1]))
        if k not in C['n']: continue
        if e['kind'] == 'thing': cell(k)['things'].append([e['what'], *cm([q], k), round(run_ + (e['at'][2] if len(e['at']) > 2 else 0)) % 360, *(e.get('yrs') or [])])
        elif e['kind'] == 'light': g_, l_, t_ = e['green']; cell(k)['lights'].append([*e['when'], *cm([q], k), round(run_ + e['turn']) % 360, round(e['arm'] * 100), round(e['back'] * 100), g_, l_, t_, int(e['count']), *(cm([S[f].p(*e['mast'])], k) if e['mast'] else [])])
        elif e['kind'] == 'stop': cell(k)['stops'].append([*e['when'], e['what'], *cm([q], k), round(run_ + e['turn']) % 360, round(e['long'] * 100), e['wait']])
        else: cell(k)['posts'].append([*cm([q], k), *[[n, round(run_ + a) % 360] for n, a in e['names']]])
for c in sq.values():
    for k in ('gout', 'bed', 'over', 'lines', 'ways', 'poles', 'rails', 'things', 'posts', 'halt', 'quiet', 'bare', 'still', 'cars', 'drops', 'dl', 'ds', 'gos', 'lights', 'stops'):
        if not c[k]: del c[k]
if ONLY:                                                                                           # (--only=tran-nhan-tong: that street's squares are laid anew, the others stay as they lie in the file)
    was_ = json.load(open(HERE + '/../../../world/city/drawn.json')); P_ = np.array(S[ONLY[0]].l); x0, z0, x1, z1 = *(P_.min(0) - 90), *(P_.max(0) + 90); its = lambda k: (lambda i, j: i * TS < x1 and i * TS + TS > x0 and j * TS < z1 and j * TS + TS > z0)(*map(int, k.split('_')))
    rest = {k: v for k, v in was_['sq'].items() if not its(k)}; H_, W_ = [h for c in rest.values() for h in c['h']], [w for c in rest.values() for w in c['w']]; most = dict(colours=max([h[9] for h in H_] + [w[3] for w in W_]), roofs=max(h[10] for h in H_), boards=max(h[12] for h in H_), parts=max([q for h in H_ for q in (*h[13], *(v for u in h[14] for v in u), h[15])] + [w[4] for w in W_]))
    for k, n in most.items(): assert names[k][:n + 1] == was_[k][:n + 1], f'{k}: the lists begin otherwise than in the file: run it for all'
    sq = {**{k: v for k, v in was_['sq'].items() if not its(k)}, **{k: v for k, v in sq.items() if its(k)}}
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
