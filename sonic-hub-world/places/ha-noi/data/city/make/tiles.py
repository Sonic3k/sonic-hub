"""python3 tiles.py out x0,z0,x1,z1 : the squares of the city (200 m), each a file of its own: <i>_<j>.bin (gzip of 'HNT1', the head's length, a JSON head, the numbers), and index.json"""
import sys, os, json, gzip, struct, zlib, pickle, time, re, collections, numpy as np, shapely; from shapely.geometry import Polygon, LineString, Point, box as sbox; from shapely.ops import unary_union, linemerge; from shapely.strtree import STRtree
import base as B; from frame import *; import ground as G, stands as S_, walls as W_L, lots as LT
TS = 200.; BLOCK = 4; OUT = os.environ.get('HNOUT', '../out/'); KIND = dict(big=0, mid=1, small=2, alley=3)
GR = dict(road=0, walk=1, alley=2, median=3, water=4, green=5, plaza=6, rail=7, base=8)      # (base: what lies under all, written only where water cuts a hole in it; elsewhere the page lays the whole square)
# what a street's walks are paved with (groundtex.py): 0 red and pale squares 1 six-sided cement blocks 2 zigzag blocks 3 grey ribbed squares 4 clay tiles 5 granite; the known ones by name, the others each its own by a throw
PAVE = {'Vạn Bảo': 1, 'Nguyễn Thái Học': 1, 'Kim Mã': 2, 'Liễu Giai': 3, 'Đinh Tiên Hoàng': 0, 'Lê Thái Tổ': 0, 'Hàng Khay': 0, 'Tràng Tiền': 5}      # (his pictures of 2010 to 2013; Tràng Tiền: a guess)
def pave(w):
    n = w['name'].replace('Phố ', '').replace('Đường ', '')
    return PAVE[n] if n in PAVE else int(np.searchsorted(np.cumsum([.34, .15, .15, .22]), (zlib.crc32((n or str(w['id'] // 7)).encode()) % 1000) / 1000)) if n or w['kind'] != 'alley' else 3
BELTS = json.load(open(OUT + 'belts.json')) if os.path.exists(OUT + 'belts.json') else dict(trees=[], green=[], sheets=[], paths=[])      # (roads.py: the great trees of Phố Kim Mã, the hoardings in the middle of streets)
def nature():
    W, N, R = B.ways(); wa, gr, tr = [], [], []
    def poly(e):
        if e['type'] == 'way': return Polygon(B.line(e)) if len(e.get('geometry', [])) > 3 else None
        out = [LineString(ll2f([g['lat'] for g in m['geometry']], [g['lon'] for g in m['geometry']])) for m in e.get('members', []) if m.get('geometry') and m.get('role') in ('outer', '')]; inn = [LineString(ll2f([g['lat'] for g in m['geometry']], [g['lon'] for g in m['geometry']])) for m in e.get('members', []) if m.get('geometry') and m.get('role') == 'inner']
        if not out: return None
        a = unary_union(list(shapely.ops.polygonize(unary_union(out)))); i = unary_union(list(shapely.ops.polygonize(unary_union(inn)))) if inn else None; return a.difference(i) if i is not None else a
    for e in list(W.values()) + list(R.values()):
        t = e.get('tags', {}); w = t.get('natural') == 'water' or t.get('waterway') == 'riverbank' or t.get('landuse') in ('reservoir', 'basin'); g = t.get('leisure') in ('park', 'garden', 'pitch', 'golf_course') or t.get('landuse') in ('grass', 'forest', 'meadow', 'village_green', 'recreation_ground', 'flowerbed', 'cemetery') or t.get('natural') in ('wood', 'scrub', 'grassland')
        if not (w or g): continue
        try: p = poly(e)
        except Exception: continue
        if p is None or p.is_empty: continue
        p = p if p.is_valid else p.buffer(0); (wa if w else gr).append(p)
    gr += [Polygon(np.reshape(r, (-1, 2))).buffer(0) for r in BELTS['green']]
    for n in N.values():
        t = n.get('tags', {})
        if t.get('natural') == 'tree': tr.append((*ll2f(n['lat'], n['lon']), t.get('species', '') or t.get('genus', '')))
    return wa, gr, tr
class Pack:
    def __init__(s): s.b = bytearray(); s.h = {}
    def put(s, k, a): a = np.ascontiguousarray(a); s.b.extend(b'\0' * (-len(s.b) % 4)); s.h[k] = [len(s.b), int(a.size)]; s.b.extend(a.tobytes())
    def pack(s, **k): j = json.dumps(dict(k, at=s.h), separators=(',', ':'), ensure_ascii=False).encode(); j += b' ' * (-(8 + len(j)) % 4); return gzip.compress(b'HNT1' + struct.pack('<I', len(j)) + j + bytes(s.b), 9, mtime=0)
# the houses at the two ends of the estate's piece of Vạn Bảo were drawn as far as they show from its own floors and no farther: the sides they lack toward the streets are closed here, a blind wall each (x0, z0, x1, z1, height)
CLOSE = [(10.6, 46.95, 22.25, 47.25, 9.7), (28.75, 45.9, 46.0, 46.2, 20.6), (41.65, -65.3, 41.95, -56.0, 18.3), (41.65, -55.9, 41.95, -47.6, 15.4)]
def main(out, box):
    t0 = time.time(); os.makedirs(out, exist_ok=True); F = pickle.load(open(OUT + 'fronts.pkl', 'rb')); O = pickle.load(open(OUT + 'lots.pkl', 'rb')); ways = F['ways']; wl = [LineString(o['p']) for o in ways]; wt = STRtree(wl); wa, gr, tr = nature(); wat, grt = STRtree(wa), STRtree(gr); trp = np.array([(x, z) for x, z, _ in tr]) if tr else np.zeros((0, 2)); print(len(ways), 'ways', len(O['P']), 'houses', len(wa), 'waters', len(gr), 'greens', len(tr), 'trees', round(time.time() - t0), 's', flush=True)
    E = pickle.load(open('/home/claude/vb/out/estate.pkl', 'rb')); hold = E['hold']; ex0, ez0 = E['box'][:2]; EH = E['high']
    ground = hold.difference(shapely.union_all([sbox(13, -70, 27, -62), sbox(20, 43, 37, 54)]))      # (Phố Vạn Bảo's own piece in the estate's sets ends at these two lines; what lies beyond them there is only its filling, and goes)
    def ours(p):
        """does a house of the city stand where the estate has its own"""
        c = p.mean(0)
        if not (ex0 - 40 < c[0] < E['box'][2] + 40 and ez0 - 40 < c[1] < E['box'][3] + 40): return False
        g = Polygon(p); g = g if g.is_valid else g.buffer(0); return g.area > 0 and g.intersection(hold).area > .22 * g.area
    gone = {i for i, p in enumerate(O['P']) if ours(p)}; print(len(gone), 'houses give way to the estate'); show = np.load(OUT + 'seen.npy') if os.path.exists(OUT + 'seen.npy') else np.ones(len(O['P'])); gone |= set(np.flatnonzero(show == 0).tolist())      # (seen.py: what never shows from a street is not sent)
    for x0, z0, x1, z1, h_ in CLOSE: O['P'].append(np.array([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], float)); O['H'] = np.append(O['H'], np.float32(h_)); O['kind'].append(0); O['role'].append(np.ones(4, np.uint8)); O['way'].append(-1); O['y0'].append(np.zeros(4, np.float32))
    cen = np.array([p.mean(0) for p in O['P']]); at = collections.defaultdict(list); [at[tuple(c)].append(i) for i, c in enumerate(np.floor(cen / TS).astype(int)) if i not in gone]; W_ = {}
    def of(j):
        if j not in W_: W_[j] = G.widths(ways[j], F['L'][j], F['R'][j])
        return W_[j]
    ST_ = {}; TR = STRtree(shapely.points(trp)) if len(trp) else None
    def stand(k):
        if k not in ST_:
            near_ = trp[TR.query(wl[k].buffer(30))] if TR is not None else trp; ST_[k] = S_.along(ways[k], F['q'][k], F['t'][k], *of(k), F['L'][k], F['R'][k], near_, lambda p: False)
        return ST_[k]
    GR_ = W_L.Grounds(*LT.zones(), wa); WA = {}
    one = [k for k, w in enumerate(ways) if w['one'] and w['kind'] in ('big', 'mid') and len(F['q'][k]) > 1]; T1 = STRtree([wl[k] for k in one]); way_ = lambda k: (lambda v: v / max(np.hypot(*v), 1e-6))(np.array(F['q'][k][-1]) - np.array(F['q'][k][0]))
    TW = {k for k in one for b in T1.query(wl[k].buffer(50)) if ways[one[b]]['name'] == ways[k]['name'] and way_(one[b]) @ way_(k) < -.5}      # (one roadway of two)
    def wall(k):
        if k not in WA: WA[k] = W_L.along(ways[k], F['q'][k], F['t'][k], *of(k), F['L'][k], F['R'][k], GR_, k in TW)
        return WA[k]
    nwall, lone = [0], [0]; index = []; size = 0; blocks = collections.defaultdict(list)
    for i in range(int(np.floor(box[0] / TS)), int(np.ceil(box[2] / TS))):
        for j in range(int(np.floor(box[1] / TS)), int(np.ceil(box[3] / TS))):
            o = np.array([i * TS, j * TS]); sq = sbox(*o, *(o + TS)); big = sq.buffer(30, join_style=2); near = [k for k in wt.query(big) if wl[k].intersects(big)]
            if not near and (i, j) not in at: continue
            road, walk, lane, rk = [], [], [], []; wv = []
            for k in near:
                w = ways[k]; q, t = F['q'][k], F['t'][k]; hw, a, b = of(k); ln = wl[k]
                if w['tunnel']: continue
                if w['kind'] == 'alley': lane.append(ln.buffer(hw, cap_style=2, join_style=1, quad_segs=3)); continue
                road.append(ln.buffer(hw, cap_style=1 if w['kind'] == 'small' else 2, join_style=1, quad_segs=4)); rk.append(k)
                if w['bridge'] or '_link' in w['cls']: continue
                Q = np.r_[[w['p'][0]], q, [w['p'][-1]]]; T_ = np.r_[t[:1], t, t[-1:]]
                for d, sd, (dd, ix, c, dep, ot) in ((a, -1, F['L'][k]), (b, 1, F['R'][k])):
                    c = np.r_[c[:1], c, c[-1:]]; d = np.r_[d[:1], d, d[-1:]]; use = c != 2
                    for r in np.split(np.arange(len(use)), np.nonzero(np.diff(use.astype(int)))[0] + 1):
                        if len(r) > 1 and use[r[0]]: walk.append(G.strip(Q[r], T_[r], hw - .2, d[r], sd)); wv.append(pave(w))
            R = G.corners(unary_union(road), 5.) if road else Polygon(); L = unary_union(lane).difference(R) if lane else Polygon(); K = unary_union(walk).difference(R) if walk else Polygon()
            # the ground between two roadways of one street
            M = Polygon()
            tw = [ln_ for k in rk for ln_ in [wl[k]] if ways[k]['one'] and ways[k]['kind'] != 'small']
            if len(tw) > 1: c = unary_union([l.buffer(17, cap_style=2) for l in tw]); near_ = [G.strip(F['q'][k][m], F['t'][k][m], of(k)[0] - .2, np.minimum(F['L'][k][0][m], 34), -1) for k in rk if ways[k]['one'] for r_ in [np.nonzero(F['L'][k][2] == 2)[0]] for m in (np.split(r_, np.nonzero(np.diff(r_) > 1)[0] + 1) if len(r_) else []) if len(m) > 1]; M = unary_union(near_).difference(R).difference(K) if near_ else M
            wtr = unary_union([wa[k].intersection(big) for k in wat.query(big)]) if len(wa) else Polygon(); wtr = wtr.difference(R.buffer(1.)); grn = unary_union([gr[k].intersection(big) for k in grt.query(big)]).difference(unary_union([R, K, L, wtr])) if len(gr) else Polygon(); L = L.difference(K); pk = Pack(); gt, gn, gp = [], [], []
            KV, no = [], Polygon(); ws = shapely.make_valid(wtr.intersection(sq).simplify(.3)); ws = unary_union([p for p in ([ws] if ws.geom_type == 'Polygon' else getattr(ws, 'geoms', [])) if p.geom_type in ('Polygon', 'MultiPolygon') and p.area > 4]); under = sq.difference(ws) if not ws.is_empty else Polygon()
            for v in sorted(set(wv)): g = unary_union([a for a, b in zip(walk, wv) if b == v]).difference(R); g = g.difference(no); no = no.union(g); KV.append((1 | v << 4, g))
            for k_, r_ in BELTS['paths']:
                g = Polygon(np.reshape(r_, (-1, 2))).buffer(0)
                if g.intersects(big): g = g.difference(unary_union([R, L, K])); M = M.difference(g); grn = grn.difference(g); KV.append((1 | k_ << 4, g))
            for nm, g in (('road', R), *KV, ('alley', L), ('median', M), ('water', ws), ('green', grn), ('base', under)):
                g = g.intersection(sq); g = g.difference(ground) if sq.intersects(ground) else g
                for rs in G.rings(g, .05 if nm not in ('water', 'base') else 0): gt += [GR.get(nm, nm), len(rs)]; gn += [len(r) for r in rs]; gp += [np.round((r - o) * 100) for r in rs]
            pk.put('gt', np.array(gt, np.uint8)); pk.put('gn', np.array(gn, np.uint16)); pk.put('gp', (np.concatenate(gp) if gp else np.zeros((0, 2))).astype(np.int16))
            hs = at.get((i, j), []); pk.put('hn', np.array([len(O['P'][h]) for h in hs], np.uint8)); pk.put('hp', (np.concatenate([np.round((O['P'][h] - o) * 100) for h in hs]) if hs else np.zeros((0, 2))).clip(-32768, 32767).astype(np.int16)); pk.put('hh', np.array([O['H'][h] * 100 for h in hs]).clip(0, 65535).astype(np.uint16)); pk.put('hk', np.array([O['kind'][h] for h in hs], np.uint8)); rng = np.random.default_rng(((i + 500) * 1000 + j + 500)); pk.put('hs', rng.integers(0, 65536, len(hs)).astype(np.uint16))
            pk.put('hr', np.concatenate([O['role'][h] for h in hs]).astype(np.uint8) if hs else np.zeros(0, np.uint8)); pk.put('hy', np.concatenate([np.clip(np.round(O['y0'][h] * 4), 0, 255) for h in hs]).astype(np.uint8) if hs else np.zeros(0, np.uint8))
            # the ways themselves, for lines on the road and for walking
            wn, wk, ww, wp, wi = [], [], [], [], []; names = sorted({ways[k]['name'] for k in near if ways[k]['name']}); no = {n: q for q, n in enumerate(names)}
            for k in near:
                g = wl[k].intersection(sq)
                for l in ([g] if g.geom_type == 'LineString' else [x for x in getattr(g, 'geoms', []) if x.geom_type == 'LineString']):
                    if l.length < .3: continue
                    p = np.array(l.simplify(.1).coords); wn.append(len(p)); wk.append(KIND[ways[k]['kind']] | (4 if ways[k]['one'] else 0) | (8 if ways[k]['bridge'] else 0) | (16 if ways[k]['tunnel'] else 0)); ww.append(round(of(k)[0] * 20)); wp.append(np.round((p - o) * 100)); wi.append(no.get(ways[k]['name'], 255))
            pk.put('wn', np.array(wn, np.uint8)); pk.put('wi', np.array(wi, np.uint8)); pk.put('wk', np.array(wk, np.uint8)); pk.put('ww', np.array(ww).clip(0, 255).astype(np.uint8)); pk.put('wp', (np.concatenate(wp) if wp else np.zeros((0, 2))).astype(np.int16))
            # trees and poles: none on a roadway, none in a house
            tt = [r for k in near for r in stand(k)[0]] ; ss = [r for k in near for r in stand(k)[1]]; mp = [(x, z, S_.kind_of(''), 0, 0) for x, z in (trp[TR.query(sq)] if TR is not None else [])]
            HU = shapely.unary_union([Polygon(O['P'][h]).buffer(.6) for u in (-1, 0, 1) for v in (-1, 0, 1) for h in at.get((i + u, j + v), []) if Polygon(O['P'][h]).is_valid and sq.buffer(3).intersects(sbox(*O['P'][h].min(0), *O['P'][h].max(0)))])
            # walls where no house stands: not across a way, not in a house, not along the water
            out_ = big.difference(R); isle = [g for g in ([out_] if out_.geom_type == 'Polygon' else out_.geoms) if g.area < 900 and not g.intersects(big.exterior)] + [M] + [Polygon(np.reshape(r_, (-1, 2))).buffer(0) for _, r_ in BELTS['paths']]      # (and none on an island in a junction, none on the ground between two roadways)
            no_ = shapely.union_all([shapely.make_valid(v) for v in (R.buffer(.7), L.buffer(.6), K.buffer(-.3), wtr.buffer(4.), HU, *(g.buffer(2.5) for g in isle if not g.is_empty and g.intersects(big)))], grid_size=.01); nh = shapely.make_valid(HU); fn, fk, fp, fw = [], [], [], []
            for p, kd, mid in [(np.reshape(r, (-1, 2)), W_L.SHEET, 1) for r in BELTS['sheets']] + [(*q, 0) for k in near for q in wall(k)]:      # (mid: a hoarding that stands in the middle of a roadway)
                g = LineString(p)
                if not g.intersects(sq): continue
                g = shapely.difference(g, nh if mid else no_, grid_size=.01).intersection(sq); g = g.difference(hold.buffer(1.)) if sq.intersects(hold) else g
                for l in ([g] if g.geom_type == 'LineString' else [x for x in getattr(g, 'geoms', []) if x.geom_type == 'LineString']):
                    if l.length < 1.6: continue
                    e = np.array(l.simplify(.12).coords); l0 = LineString(p); e = e if l0.project(Point(e[0])) <= l0.project(Point(e[-1])) else e[::-1]; fw.append((e, kd, l, mid))
            for a, (e, kd, l, mid) in enumerate(fw):               # a short piece that joins nothing at either end stands for no yard
                if l.length < 9 and not mid and all(sq.exterior.distance(Point(q)) > .1 and HU.distance(Point(q)) > 1.8 and all(b == a or w[2].distance(Point(q)) > 1.8 for b, w in enumerate(fw)) for q in (e[0], e[-1])): lone[0] += 1; continue
                fn.append(len(e)); fk.append(kd); fp.append(np.round((e - o) * 100))
            pk.put('fn', np.array(fn, np.uint8)); pk.put('fk', np.array(fk, np.uint8)); pk.put('fp', (np.concatenate(fp) if fp else np.zeros((0, 2))).astype(np.int16)); nwall[0] += len(fn)
            def free(rows, pad):
                if not rows: return []
                a = np.array([r[:2] for r in rows]); ok = (a[:, 0] >= o[0]) & (a[:, 0] < o[0] + TS) & (a[:, 1] >= o[1]) & (a[:, 1] < o[1] + TS); ok &= ~shapely.contains_xy(R.buffer(pad), a[:, 0], a[:, 1]) if not R.is_empty else True; ok &= ~shapely.contains_xy(HU, a[:, 0], a[:, 1]) if not HU.is_empty else True; ok &= ~shapely.contains_xy(hold, a[:, 0], a[:, 1]) if sq.intersects(hold) else True; return [r for r, y in zip(rows, ok) if y]
            sa = [r for r in ss if r[2] == 2]; HU, HU_ = HU.buffer(-.5), HU; sa = [(r[0], r[1], 0, *r[3:]) for r in free(sa, .15)]; HU = HU_; tt, ss = free(tt, .35), free([r for r in ss if r[2] != 2], .15) + sa;      # (an alley's poles stand hard against its houses)
            tt += free([tuple(r) for r in BELTS['trees'] if o[0] <= r[0] < o[0] + TS and o[1] <= r[1] < o[1] + TS], .3); mp = free(mp, .1); rng2 = np.random.default_rng((i + 500) * 7919 + j + 500)
            for x, z, k_, *_ in mp: sp = int(rng2.choice([0, 1, 1, 2, 3])); lo, hi = S_.SIZE[sp]; tt.append((x, z, sp, rng2.uniform(lo, hi), rng2.integers(256)))
            # parks and gardens: a tree each 80 m2 or so
            for g in ([grn] if grn.geom_type == 'Polygon' else list(getattr(grn, 'geoms', []))):
                g = g.intersection(sq)
                if g.is_empty or g.area < 60: continue
                b = g.bounds; n_ = int((b[2] - b[0]) * (b[3] - b[1]) / 95); u = rng2.random((n_, 2)) * [b[2] - b[0], b[3] - b[1]] + b[:2]; u = u[shapely.contains_xy(g, u[:, 0], u[:, 1])]
                for x, z in u: sp = int(rng2.choice([0, 1, 2, 3, 4, 10, 11], p=[.3, .2, .1, .12, .12, .11, .05])); lo, hi = S_.SIZE[sp]; tt.append((x, z, sp, rng2.uniform(lo, hi) * .9, rng2.integers(256)))
            pk.put('tp', np.round((np.array([r[:2] for r in tt]).reshape(-1, 2) - o) * 100).astype(np.int16)); pk.put('tk', np.array([(r[2], min(255, round(r[3] * 10)), r[4]) for r in tt], np.uint8).reshape(-1)); pk.put('sp', np.round((np.array([r[:2] for r in ss]).reshape(-1, 2) - o) * 100).astype(np.int16)); pk.put('sk', np.array([(r[2], round(r[3] / 360 * 255), r[4]) for r in ss], np.uint8).reshape(-1))
            on = [ways[O['way'][h]]['name'] if O['way'][h] >= 0 else '' for h in hs]; st_ = sorted({n for n in on if n}); so = {n: q for q, n in enumerate(st_)}; pk.put('hw', np.array([so.get(n, 255) for n in on], np.uint8)); b = pk.pack(i=i, j=j, names=names, streets=st_); blocks[(i // BLOCK, j // BLOCK)].append((i, j, b)); index.append([i, j]); size += len(b)
        print(i, len(index), 'squares', round(size / 1e6, 2), 'MB', round(time.time() - t0), 's', flush=True)
    at = {}; os.makedirs(out + '/sq', exist_ok=True)
    for (I, J), L in blocks.items():
        q, r = bytearray(), []
        for i, j, b in L: r.append([i, j, len(q), len(b)]); q += b
        open(f'{out}/sq/{I}_{J}.bin', 'wb').write(q); at[f'{I}_{J}'] = r
    print(nwall[0], 'stretches of wall'); json.dump(dict(size=TS, squares=index, blocks=at), open(out + '/index.json', 'w'), separators=(',', ':')); print(len(blocks), 'files')
if __name__ == '__main__': main(sys.argv[1], [float(v) for v in sys.argv[2].split(',')])
