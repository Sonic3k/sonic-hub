"""python3 bake.py <set> <hours> <spp> [--shapes] [--fast]: one set of Văn Miếu, lit among what stands round it that year. Sets: vm (all the years), vm-hoc (from 10/2000), vm-dung (till then),
vm-vuon-a…d and vm-ho-a…c (the garden, the lake), vm-bay-a…d (what was set out in the courts), vm-tet11, vm-tet13 (two New Years he was there)"""
import sys, time, os, pickle; sys.path.insert(0, '/home/claude/vm/make')
from glowpack import *; import light, cay, canh, vmats, json
from canh import *; from vuon import *; import bay, he, rao, pho, noi, tham
RINGS = [[spot(*p) for p in q] for q in (KHU, RING_HV)]                         # the two grounds, in the region's metres
M = vmats.M; OUT = os.environ.get('OUT', '/home/claude/vm/out'); os.makedirs(OUT, exist_ok=True)
def gop(m):
    """what wears the same picture is one material, its colour laid over it corner by corner; what wears none is one of four plain ones: fewer meshes to draw"""
    names, new, scale, tint = m['mats'], [], [], []; uv = m['U'].copy(); K = m['K'].copy(); at = {}; out = []
    for n in names:
        d = M[n]; keep = d.get('emi') is not None or d.get('opacity') is not None or n in ('nuoc', 'nuocxanh', 'nuocden')
        k = n if keep else (f"g_{d['map']}" + ('_c' if d.get('alpha') else '') if d.get('map') else ('g_kim' if d.get('metal', 0) > .4 else 'g_bong' if d.get('rough', .6) < .55 else 'g_tho') + ('2' if d.get('two') else ''))
        if k not in at:
            at[k] = len(out); out.append(k)
            if not keep: M.setdefault(k, {**{q: v for q, v in d.items() if q != 'color'}, 'color': '#ffffff', **({} if d.get('map') else {'nmap': None, 'rough': {'g_kim': .42, 'g_bong': .40, 'g_tho': .88}[k.rstrip('2')], **({'shine': .5} if k[:6] == 'g_bong' else {}), **({'metal': .55} if k[:5] == 'g_kim' else {})})}); [M[k].pop(q) for q in ('nmap', 'thin') if q in M[k] and M[k][q] is None]
        new.append(at[k]); t = d.get('tile'); r = M[k].get('tile'); scale.append((r[0] / t[0], r[1] / t[1]) if t and r and not keep else (1, 1)); tint.append(np.ones(3) if keep else lin(d.get('color', '#ffffff')))
    vm = np.zeros(len(uv), int); vm[m['T'].ravel()] = np.repeat(m['M'], 3); uv *= np.array(scale)[vm]; K *= np.array(tint)[vm]; return {**m, 'mats': out, 'M': np.array(new)[m['M']], 'U': uv, 'K': K}
def kit(f, *a, seed=5):
    g = TK(seed=seed); f(g, *a)
    if not g.charts: g.quad((-1, -1.2, -10), (1, -1.2, -10), (1, -1.2, -12), (-1, -1.2, -12), 'dat', lm=6)      # (a page of light needs something on it: a flag of earth out of sight)
    return gop(g.done())
SETS = {**{f'vm-tham{k}': (lambda w=w: kit(tham.tham, w, seed=14)) for k, w in (('', 'san'), ('-v', 'vuon'), ('-h', 'ho'))}, 'vm': lambda: kit(core), 'vm-he': lambda: kit(he.he, seed=12), 'vm-rao': lambda: kit(rao.rao, seed=13), 'vm-hoc': lambda: kit(hoc), 'vm-do': lambda: kit(noi.do_), 'vm-hocdo': lambda: kit(noi.hocdo), 'vm-hoctuong': lambda: kit(noi.hoctuong), 'vm-bia': lambda: kit(noi.biada), 'vm-dung': lambda: kit(dung), **{f'vm-vuon-{s}': (lambda s=s: kit(vuongiam, s, seed=8)) for s in 'abcd'}, **{f'vm-ho-{s}': (lambda s=s: kit(hovan, s, seed=9)) for s in 'abc'}, **{f'vm-{k}': (lambda k=k: kit(bay.SETS[k], seed=11)) for k in bay.SETS}}
# what stands with a set while it is lit
WITH = {'vm-tham': ['vm', 'vm-hoc', 'vm-vuon-c'], 'vm-tham-v': ['vm', 'vm-vuon-d'], 'vm-tham-h': ['vm-ho-c'], 'vm': ['vm-hoc', 'vm-do', 'vm-bia', 'vm-hocdo', 'vm-vuon-c'], 'vm-do': ['vm', 'vm-vuon-c'], 'vm-bia': ['vm', 'vm-vuon-c'], 'vm-hocdo': ['vm-hoc', 'vm-hoctuong', 'vm'], 'vm-hoctuong': ['vm-hoc', 'vm-hocdo', 'vm'], 'vm-he': ['vm', 'vm-hoc', 'vm-vuon-c'], 'vm-rao': [], 'vm-hoc': ['vm', 'vm-hocdo', 'vm-hoctuong', 'vm-vuon-c'], 'vm-dung': ['vm', 'vm-vuon-a'], **{f'vm-vuon-{s}': ['vm', 'vm-hoc'] for s in 'abcd'}, **{f'vm-ho-{s}': [] for s in 'abc'}, **{f'vm-{k}': ['vm', 'vm-hoc'] + (['vm-ho-c'] if k[:2] == 'hc' else ['vm-bia', 'vm-vuon-c']) for k in bay.SETS}}
W0 = {**{f'vm-tham{k}': (256, 128, 1.0) for k in ('', '-v', '-h')}, 'vm': (2048, 3072, 1.45), 'vm-he': (512, 512, 1.0), 'vm-rao': (512, 256, 1.0), 'vm-hoc': (2048, 2048, 1.7), 'vm-do': (1024, 1024, 1.5), 'vm-hocdo': (1024, 1024, 1.5), 'vm-hoctuong': (512, 256, 1.0), 'vm-bia': (1024, 1024, 1.3), 'vm-dung': (1024, 1024, 1.0), **{f'vm-vuon-{s}': (1024, 1536, 1.25) for s in 'abcd'}, **{f'vm-ho-{s}': (1024, 1024, 1.2) for s in 'abc'}, **{f'vm-{k}': (512, 512, 1.0) for k in bay.SETS}}
GAIN = dict(sang=25.3, chieu=36.5, toi=60); WB = dict(sang=(1, 1, 1), chieu=(1, 1, 1), toi=(1, 1, 1))      # (the scale of the city's own light, places/ha-noi/hours.js: so that a pavement goes on over the seam without a step)
# the lamps: indoors they burn by day (the halls are dark), out of doors by night; the red ones hang where a feast is on
DEN = dict(sang={'den': (9, 6.6, 3.8), 'spot': (26, 19, 11.5), 'nen': (.6, .3, .1)}, chieu={'den': (7, 5.1, 2.9), 'spot': (20, 14.6, 8.8), 'nen': (.6, .3, .1)}, toi={'den': (1.6, 1.15, .62), 'spot': (2.4, 1.7, 1.0), 'nen': (.35, .16, .05), 'cau': (3.4, 2.9, 2.0), 'cot': (5.2, 3.9, 2.2), 'longden': (1.3, .16, .06)})
SEEN = dict(sang={'den': 2.2, 'nen': 3}, chieu={'den': 2.4, 'nen': 3}, toi={'den': 1.6, 'nen': 3, 'cau': 3.4, 'cot': 4, 'longden': 1.2})
# where an eye settles: name, the ground it covers (u0, v0, u1, v1), heights, the spot it is judged from, how far down one looks
EYES = [('khue', (-2, 108.4, 2.6, 112.8), (.4, 4.2), (.3, 110.6, 2.3)), ('cong', (-1.8, -2.9, 1.8, 3.4), (.2, 4.0), (0, 0, 2.1)), ('biadong', (20.8, 113.6, 31.8, 153.8), (.3, 3.4), (21.7, 121.3, 1.9)), ('biatay', (-33.4, 114.6, -22.6, 153.2), (.3, 3.4), (-23.5, 122.6, 1.9)), ('daibai', (-14.2, 189.7, 13.8, 198.9), (.5, 7), (-.2, 192.3, 2.2)), ('thuongdien', (-14.2, 203.4, 13.8, 214.6), (.5, 8), (-.2, 204.6, 2.3)),
 ('tavu', (16.4, 164.8, 23, 188.6), (.3, 4.8), (18.6, 176, 1.9)), ('huuvu', (-23.6, 165, -16.6, 189), (.3, 4.8), (-19.1, 176.4, 1.9)), ('tiende', (-16.4, 258.0, 13.4, 268.8), (.6, 8), (-1.5, 264, 2.3)), ('noi', (-5.5, 268.8, 2.5, 274.4), (.6, 5), (-1.5, 271.5, 2.3)), ('haude', (-18.2, 274.8, 14.6, 288.2), (.6, 4.3), (-1.9, 277.6, 2.3)), ('lau2', (-18.2, 274.8, 14.6, 288.2), (4.35, 10), (-1.9, 280.6, 6.0)),
 ('giua', (-14.2, 198.6, 13.8, 203.7), (-.5, 8), (-.2, 201.0, 2.2)), ('hienbai', (-14.2, 186.9, 13.8, 190.0), (-.5, 5), (-.2, 188.3, 2.0)), ('hienhoc', (-16.4, 255.2, 13.4, 258.3), (-.5, 5), (-1.5, 256.6, 2.1)), ('biatruoctay', (-22.6, 114.6, -19.4, 153.2), (-2, 3.4), (-21.2, 124.0, 1.7)), ('biatruocdong', (17.8, 113.6, 20.8, 153.8), (-2, 3.4), (19.3, 121.6, 1.7)),
 ('well', (-38, 112.6, 36, 157), (-2, 40), (-15, 131, 1.75)), ('san', (-16.2, 160.2, 15.8, 189.4), (-1, 40), (0, 172, 1.75)), ('hocsan', (-38, 222, 38, 300), (-1, 40), (-1, 243, 1.75)), ('yard', (-38, 158, 37, 222), (-1, 40), (26, 190, 1.75)), ('court2', (-32, 64, 36, 112), (-1, 40), (.8, 84, 1.75)), ('court1', (-32, -2.4, 34, 63), (-1, 40), (.6, 30, 1.75)), ('tien', (-32.4, -27, 31.4, -2.4), (-1, 40), (0, -14, 1.75)), ('vuon', (-108, -25, -32, 290), (-1, 40), (-64, 60, 1.75)), ('ho', (-56, -170, 69, -46), (-2, 40), (6, -60, 1.75))]
# the rooms whose lacquer, gold and bronze return what stands round them (engine/glow.js: zones): name, the ground each covers (u0, v0, u1, v1), heights, the spot its picture is taken from
PHONG = [('daibai', (-14.2, 189.7, 13.8, 198.9), (.5, 6.6), (-.2, 192.9, 2.5)), ('thuongdien', (-14.2, 201.4, 13.8, 214.6), (.5, 7.4), (-.2, 205.3, 2.6)), ('haude', (-18.2, 274.8, 14.6, 288.4), (.6, 4.35), (-1.9, 279.0, 2.6)), ('lau2', (-14.6, 277.4, 10.8, 285.8), (4.4, 9.6), (-1.9, 280.2, 6.3))]
BONG = ('g_bong', 'g_kim', 'g_vm_cham', 'g_vm_thung_c', 'g_vm_tuong2', 'g_vm_dovat', 'g_vm_cotrong')
def zone(P, m):
    """which room a shiny triangle lies in (what does not shine belongs to none)"""
    a = math.radians(TURN); dx, dz = P[:, 0] - OX, P[:, 2] - OZ; u, v, y = dx * math.cos(a) - dz * math.sin(a), -dx * math.sin(a) - dz * math.cos(a), P[:, 1] - G; o = np.zeros(len(P), int); on = np.isin(m['M'], [i for i, n in enumerate(m['mats']) if n.rstrip('2') in BONG])
    for i, (n, (u0, v0, u1, v1), (y0, y1), _) in enumerate(PHONG): o[on & (u > u0) & (u < u1) & (v > v0) & (v < v1) & (y > y0 - .3) & (y < y1 + .4)] = i + 1
    return o
zone.names = [''] + [q[0] for q in PHONG]
def zones():
    o = []
    for n, (u0, v0, u1, v1), (y0, y1), (u, v, e) in PHONG: (cx, cz), (x, z) = spot((u0 + u1) / 2, (v0 + v1) / 2), spot(u, v); w, d = (u1 - u0) / 2, (v1 - v0) / 2; o.append(dict(id=n, eye=[round(x, 2), round(G + e, 2), round(z, 2)], lo=[round(cx - w, 2), round(G + y0, 2), round(cz - d, 2)], hi=[round(cx + w, 2), round(G + y1, 2), round(cz + d, 2)]))
    return o
def manh(rows):
    """a room's box lies square to the region, the temple does not: a long room is cut in pieces of some nine metres, each with a box of its own, all with the one eye"""
    o = []
    for n, (u0, v0, u1, v1), y, e in rows:
        a, b = u1 - u0, v1 - v0; k = max(1, math.ceil(max(a, b) / 9.5)) if n not in OPEN_ and max(a, b) > 12 else 1
        for i in range(k): o.append((n if k == 1 else f'{n}.{i}', (u0 + a * i / k, v0, u0 + a * (i + 1) / k, v1) if a > b else (u0, v0 + b * i / k, u1, v0 + b * (i + 1) / k), y, e))
    return o
OPEN_ = ('well', 'san', 'hocsan', 'yard', 'court2', 'court1', 'tien', 'vuon', 'ho')
TOI = dict(biadong=(.55, 5, 1.5), biatay=(.55, 5, 1.5), tavu=(.55, 4.2, 1), huuvu=(.55, 4.2, 1), daibai=(.8, 2.2, 1.1), tiende=(.8, 2.2, 1.1), thuongdien=(.8, 2.2, 1.1), noi=(.8, 2.2, 1.1), giua=(.8, 2.2, 1.1), hienbai=(.7, 2.2, 1), hienhoc=(.7, 2.2, 1), biatruoctay=(.6, 2.8, .6), biatruocdong=(.6, 2.8, .6))
# (open on a side, or just before a dark hall: what one goes there for stands in the shade. The eye opens to the darker so many tenths of the picture, lets the brightest burn out so many times over, and opens so much wider (or less wide) still)
def look(d, dn): f = np.array([d[0], dn, d[1]], float); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return np.stack([r, np.cross(f, r), f])
def trongnha(pl):
    """which texels of a page lie within doors (vien.py)"""
    (r, c), X, *_ = pl.where(); a = math.radians(TURN); dx, dz = X[:, 0] - OX, X[:, 2] - OZ; u, v, y = dx * math.cos(a) - dz * math.sin(a), -dx * math.sin(a) - dz * math.cos(a), X[:, 1] - G; o = np.zeros(pl.tri.shape, bool)
    for n, (u0, v0, u1, v1), (y0, y1), _ in EYES:
        if n in ('daibai', 'thuongdien', 'tavu', 'huuvu', 'tiende', 'noi', 'haude', 'lau2', 'biadong', 'biatay'): k = (u > u0) & (u < u1) & (v > v0) & (v < v1) & (y > y0) & (y < y1); o[r[k], c[k]] = True
    return o
def eyes(sc, g):
    o, box, had = {}, {}, {}
    for n, (u0, v0, u1, v1), (y0, y1), (u, v, e) in manh(EYES):
        n_ = n.split('.')[0]
        c = np.array([spot(a, b) for a, b in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]); m = c.mean(0); a = math.radians(TURN); w, d = (u1 - u0) / 2, (v1 - v0) / 2; k = 1.; box[n] = [round(float(x), 2) for x in (m[0] - w * k, G + y0, m[1] - d * k, m[0] + w * k, G + y1, m[1] + d * k)]; x, z = spot(u, v); q = []
        if n_ in had: o[n] = had[n_]; continue
        for h in (0, 90, 180, 270):
            t = math.radians(h); im, _, _, dep = sc.image(np.array([x, G + e, z]), look((math.sin(t), -math.cos(t)), -.06), 60, 96, 64, None, 48, 5); l = np.maximum((im * g) @ [.3, .59, .11], 1e-5); near = np.asarray(dep) < 200; m_ = near if near.mean() > .15 else np.ones(l.shape, bool); v_ = np.sort(l[m_]); sh, ov, wi = TOI.get(n_, (1, 1, 1)); w_ = v_[:max(1, int(len(v_) * sh))]; vv = np.exp(np.log(w_).mean() * .7 + np.log(np.percentile(w_, 80)) * .3); a1 = (.17 / vv) ** .78; a2 = 1.15 * .82 / np.percentile(v_, 94) * ov; q.append(round(float(np.clip(wi * (a1 ** -3 + a2 ** -3) ** (-1 / 3), .012, 3.2 if g[1] > 40 else 2.2)), 3))
        o[n] = had[n_] = q
    return dict(eye=o, box=box)
def lift(m, V):
    """no leaf and no flower is black: one hid among the others has a third of the light the middling one of its kind has"""
    c = np.zeros(len(m['P']), int); c[m['T'].ravel()] = np.repeat(m['M'], 3); V = V.copy()
    for k, n in enumerate(m['mats']):
        i = c == k
        if M[n].get('alpha') and i.any(): V[i] = np.maximum(V[i], np.median(V[i], 0) * .32)
    return V
def main():
    [M.setdefault(k, dict(color='#ffffff', rough=r, **({'metal': .55} if k[:5] == 'g_kim' else {}), **({'two': True} if k[-1] == '2' else {}))) for a, r in (('g_tho', .88), ('g_bong', .40), ('g_kim', .42)) for k in (a, a + '2')]
    A = [a for a in sys.argv[1:] if a[:2] != '--']; F = [a for a in sys.argv[1:] if a[:2] == '--']; name, hs, spp = A[0], A[1].split(','), min(int(A[2]) if len(A) > 2 else 48, 26); t0 = time.time(); m = SETS[name](); W, H, sc = W0[name]; base = f'{OUT}/{name}'
    near = .0012; trong = name in ('vm', 'vm-hoc', 'vm-do', 'vm-hocdo', 'vm-hoctuong'); pl = Place(m, M, '/home/claude/vm/make/tex', W, H, sc, near=near, zone=zone if trong else None); used = {pl.zoneNames[z] for z in np.unique(pl.z)}; pl.shapes(base + '.glow', zones=[q for q in zones() if q['id'] in used] if trong else ())
    if '--shapes' in F: return
    oth = [SETS[n]() for n in WITH[name]]; f = '/home/claude/vm/make/quanh.pkl'
    if not os.path.exists(f): pickle.dump((gop(canh.quanh()), cay.treeset(cay.loai(json.load(open('/home/claude/vm/make/cay.json'))) + canh.cayngoai())), open(f, 'wb'))
    oth += pickle.load(open(f, 'rb'))
    for h in hs:
        q = light.hour(h, True); L = sum((lampsof(x, DEN[h]) for x in (m, *oth)), []) + (pho.forTracer(RINGS) if h == 'toi' else []); g = np.array(WB[h], np.float32) * GAIN[h]; pl.scene(q['sun'], q['sky'], L, (), 0, others=oth); im, V = pl.light(max(12, spp // 3), 24, 5)
        if '--fast' not in F: im, V = pl.again(im, V, spp, max(48, spp), 5)
        if name[:6] == 'vm-bay': V = lift(m, V)
        if name == 'vm-he':                                         # where it goes on from the city's own pavement it has the city's own light, five metres on what was traced
            import shapely; (r, c), X, _, _, _ = pl.where(); a = np.array(RINGS[0]); d = shapely.distance(shapely.points(X[:, 0], X[:, 2]), he.strips()[1])
            w = np.clip(d / 5, 0, 1); w = (w * w * (3 - 2 * w))[:, None]; C = pho.City(*a.min(0), *a.max(0), RINGS); im[r, c] = im[r, c] * w + C.light(h, X) / g * (1 - w); im = fill(im, pl.tri >= 0)
        if trong or name == 'vm-bia': pl.inner = trongnha(pl)
        e = eyes(pl.sc, g) if name == 'vm' else {}
        top = max(min(float(np.percentile(np.concatenate([(im * g)[pl.tri >= 0].max(1), (V * g)[~pl.on].max(1)]), 99.8)) * 1.3, 90. if h == 'chieu' else 46.), .5); pl.write(base, h, im * g, V * g, scale=top, lamps=SEEN[h], q=92, extra=e or None); print(name, h, round(time.time() - t0), 's', e.get('eye', ''), flush=True)
if __name__ == '__main__': main()
