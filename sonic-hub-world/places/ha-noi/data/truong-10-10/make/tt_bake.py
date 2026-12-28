"""python3 tt_bake.py <sets> <hours> <spp> [second spp] [--shapes | --boxes]: the school's shapes and light → ../out/<set>.glow, <set>-<hour>.webp/.glow (engine/glow.js), each in the school's own axes among what stands round it in its years"""
import sys, os, math, time; sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']
import light, grime, cv2; from glowpack import *; import tt, tt_boi, tt_crown, tt_town; from kit import Kit
grime.WALLS = grime.WALLS + ('vang',); grime.FLATS = grime.FLATS + ('san', 'xm')
OUT = '/home/claude/tt/out'; TEX = '/home/claude/tt/tex'; M = tt.M; G = -13.4 + tt_town.LIFT
GAIN = dict(sang=25.3, chieu=36.5, toi=60.)                    # (the scale of the city's own light, places/ha-noi/hours.js: a pavement goes on over the seam without a step)
LAMP = dict(sang=dict(lop=(6.3, 6.7, 7.0), hal=(14.4, 14.2, 12.9)), chieu=dict(lop=(4.4, 4.7, 4.9), hal=(10., 9.9, 9.0)), toi=dict(hal=(17., 16.7, 15.0), tube=(7.4, 7.9, 8.2), lop=(7.4, 7.9, 8.2), bulb=(9., 6.6, 3.7), halo=(17., 16.4, 14.), pha=(240., 236., 220.))); SEEN = dict(sang=dict(lop=5., hal=11.), chieu=dict(lop=5., hal=11.), toi=dict(hal=16., tube=7., lop=7., bulb=9., halo=16.))
SETS = {'tt-nha': (tt.nha, 2048, 2048, 1.55), 'tt-trong': (tt.trong, 512, 512, 1.2), 'tt-ban': (tt_boi.ban, 1024, 512, 1.5), 'tt-bg08': (tt.bg('bg08'), 512, 512, 1.), 'tt-bg11': (tt.bg('bg11'), 512, 512, 1.), 'tt-bg01': (tt.bg('bg01'), 512, 512, 1.), 'tt-dat': (tt.dat_, 1024, 1024, 1.6), 'tt-co': (tt.co_, 1024, 1024, 1.7), 'tt-nhab': (tt.nhab, 1024, 1024, 1.6), 'tt-sau': (tt.sau, 512, 512, 1.), 'tt-boi': (tt_boi.boi, 512, 512, 1.), 'tt-lop': (tt_boi.lop, 256, 256, 1.)}
WITH = {'tt-nha': ('tt-trong', 'tt-dat'), 'tt-trong': ('tt-nha',), 'tt-ban': ('tt-nha',), 'tt-bg08': ('tt-nha', 'tt-ban'), 'tt-bg11': ('tt-nha', 'tt-ban'), 'tt-bg01': ('tt-nha', 'tt-ban'), 'tt-dat': ('tt-nha',), 'tt-co': ('tt-nha', 'tt-nhab'), 'tt-nhab': ('tt-nha', 'tt-co'), 'tt-sau': ('tt-nha',), 'tt-boi': ('tt-nha', 'tt-dat'), 'tt-lop': ('tt-nha', 'tt-trong')}
# where an eye settles (its own axes): name, x0, z0, x1, z1, heights, the spots it is judged from (x, z, the floor there). The rooms first, then what is half open, then the ground under the sky
C = tt.CR; HL = tt.HL; F0, F1, F2 = tt.F0, tt.F1, tt.F2
ROOMS = [('covua', C[0] - .1, C[1] - .1, C[2] + .1, C[3] + .1, (F1 - .3, F2 - .2), [(4.6, -19.6, F1), (3.2, -16.2, F1)]), ('hallduoi', HL[0] - .1, HL[1] - .2, HL[2] + .1, HL[3] + .2, (-.5, F2 - .3), [(12., -8., F0), (20., -20., F0), (12., -30., F0)]), ('halltren', HL[0] - .1, HL[1] - .2, HL[2] + .1, HL[3] + .2, (F2 - .3, 14.5), [(12., -8., F2), (20., -20., F2), (12., -30., F2)]),
 ('hiensan', 25.4, -36.4, 28.4, 0, (F2 - .4, 13.), [(26.3, -8., F2), (26.9, -18., F2), (26.3, -30., F2)]), ('sanh', 0, tt.LOB[0], tt.IN, tt.LOB[1], (-.5, F1 - .2), [(3., -10.1, F0), (5.4, -8.4, F0)]), ('thang', 0, tt.LOB[1], tt.IN, 0, (-.5, 12.8), [(6., -5.1, F0), (6., -5.1, F1), (6., -5.1, F2)]), ('loi1', 0, tt.PASS[0] - .2, tt.IN, tt.PASS[1], (F1 - .3, F2 - .3), [(4., -22.4, F1), (1.2, -22.4, F1)]), ('loi2', tt.CO, tt.PASS2[0], tt.IN, tt.PASS2[1], (F2 - .3, 10.), [(4., -17.9, F2)]), ('hanh1', 0, -36.4, tt.CO, tt.LOB[1], (F1 - .3, F2 - .3), [(1., -30., F1), (1., -12., F1)]), ('hanh2', 0, -36.4, tt.CO, tt.LOB[1], (F2 - .3, 10.), [(1., -30., F2), (1., -12., F2)]),
 ('bebac', tt.WX, tt.WB, 0, -33.1, (4.3, 8.4), [(-22., -34.7, tt.DK), (-12., -34.7, tt.DK), (-4., -34.7, tt.DK)]), ('benam', tt.WX, -21.2, 0, tt.WZ, (4.3, 8.4), [(-24., -20.3, tt.DK), (-16., -20.3, tt.DK), (-9., -20.3, tt.DK)]), ('beboi', tt.WX, tt.WB, 0, tt.WZ, (4.3, 8.4), [(-20., -20.6, tt.DK), (-3., -26., tt.DK), (-16., -34.2, tt.DK)]), ('duoibe', tt.WX, tt.WB, tt.CX[3] + .1, -19.3, (-.5, 4.2), [(-24., -28., .44), (-19., -23., .44)])]
OPEN = ('sant', 'sanl', 'sanb', 'saus')
def grounds(b): return [('sant', tt.X0, -19.3, 0, tt.Z1, (-1, 30), [(-12, -2, 0), (-22, -10, 0), (-6, 4, 0)]), ('sanl', 0, 0, 31.4, tt.Z1, (-1, 30), [(10, 4.4, 0), (22, 5, 0)]), ('sanb', tt.LX, tt.Z0, tt.X1, tt.Z1, (-1, 30), b), ('saus', tt.X0, tt.Z0, tt.LX, tt.HZ, (-1, 30), [(-20, -38.6, 0), (10, -38.6, 0)])]
FS = [(38, -8, 0), (52, -22, 0), (44, -34, 0)]
EYES = {'tt-nha': ROOMS + grounds(FS)}
def look(d, dn): f = np.array([d[0], dn, d[1]], float); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return np.stack([r, np.cross(f, r), f])
def boxof(q):
    """where one of them lies, as the page reads it (engine/glow.js: holds): a box square to the region, and by how much it is turned about its own middle"""
    n, x0, z0, x1, z1, (y0, y1), _ = q; x, z = tt_town.reg((x0 + x1) / 2, (z0 + z1) / 2); a, b = (x1 - x0) / 2, (z1 - z0) / 2; return [round(float(w), 2) for w in (x - a, G + y0, z - b, x + a, G + y1, z + b, tt.PLACE[2])]
def eyes(sc, g, name):
    """how far an eye opens in each of them, looking the region's four ways: by the middling light of what it sees, never so far that what lies in the sun goes white"""
    o, box = {}, {}; most = {25.3: 4.5, 36.5: 4.5, 60.: 3.4}[g]
    for q in EYES[name]:
        n, x0, z0, x1, z1, (y0, y1), spots = q; v4 = []
        for h in (0, 90, 180, 270):                             # (the region's headings: the school's axes are turned)
            t = math.radians(h + tt.PLACE[2]); L = []
            for ex, ez, ey in spots:
                im, _, _, dep = sc.image(np.array([ex, ey + 1.62, ez]), look((math.sin(t), -math.cos(t)), -.06), 60, 96, 64, None, 40, 5); l = np.maximum((im * g) @ [.3, .59, .11], 1e-5); d = np.asarray(dep)
                if (d < .35).mean() < .25: L.append(l[d < 200])   # (not one that stands in a post)
            v = np.sort(np.concatenate(L)) if sum(len(l) for l in L) else np.array([.1]); vv = np.exp(np.log(v).mean() * .7 + np.log(np.percentile(v, 80)) * .3); a1 = (.17 / vv) ** .78; a2 = (1.0 if n in OPEN else 1.15) * .82 / np.percentile(v, 92 if n in OPEN else 94); v4.append(float(np.clip((a1 ** -3 + a2 ** -3) ** (-1 / 3), .012, most)))
        if n == 'covua' and g < 50: v4 = [min(e * 1.45, most) for e in v4]      # (a small room behind a corridor's glass: he sits in it, his eye is used to it, and the panes may go white)
        if n in ('hallduoi', 'halltren') and g < 50: m = float(np.exp(np.mean(np.log(v4)))); v4 = [min(1.52 * m * (e / m) ** .4, most) for e in v4]      # (a great room, its lamps on by day: an eye gets used to the room, not to the window it looks at; what lies in the sun outside may go pale, as the photographs of it have it)
        if n in ('beboi', 'bebac', 'benam', 'duoibe') and g < 50: v4 = [math.sqrt(e * (.33 if n == 'beboi' and g < 30 else .50 if n == 'beboi' else .38 if n == 'duoibe' else .16)) for e in v4]      # (under a roof that is open all round his eye keeps half of the yard's brightness, or the yard beside him goes white)
        if n in OPEN: m = float(np.exp(np.mean(np.log(v4)))); v4 = [min(max(e, m / 1.5), m * 1.5) for e in v4]
        o[n] = [round(e, 3) for e in v4]; box[n] = boxof(q)
    return dict(eye=o, box=box)
# rooms whose floor returns what stands in them (engine/glow.js: zones; engine/city/building.js: gleam): name, x0, y0, z0, x1, y1, z1 on the school's axes, the spot their picture is taken from, what shines there
GLEAM = [('hd', HL[0], F0, HL[1], HL[2], 6.6, HL[3], (16.4, F0 + 1.7, -18.6), ('go',)), ('ht', HL[0], F2, HL[1], HL[2], 13.4, HL[3], (16.4, F2 + 1.7, -18.6), ('go',)), ('cv', C[0], F1, C[1], C[2], F2 - .2, C[3], (4.6, F1 + 1.5, -18.0), ('gach40', 'matban')),
 ('lb', 0, F0, tt.LOB[0], tt.IN, F1 - .3, tt.LOB[1], (3.6, F0 + 1.6, -10.1), ('gach40',)), ('bb', tt.WX, tt.DK, tt.WB, -.05, 8.3, tt.WZ, (-16., tt.DK + 1.5, -27.1), ('sannuoc', 'gachnho', 'bathtile'))]
def zoned(n):
    """which triangle of a set lies in which of them: only what shines there is parted from the rest"""
    Z = GLEAM if n == 'tt-nha' else [q for q in GLEAM if q[0] == 'cv'] if n == 'tt-trong' else []
    def f(c, m):
        z = np.zeros(len(c), int); b = [q.split('#')[0] for q in m['mats']]
        for i, (_, x0, y0, z0, x1, y1, z1, _, what) in enumerate(Z): z[(c >= [x0 - .1, y0 - .1, z0 - .1]).all(1) & (c <= [x1 + .1, y1, z1 + .1]).all(1) & np.isin(m['M'], [j for j, q in enumerate(b) if q in what])] = i + 1
        return z
    f.names = [''] + [q[0] for q in Z]; heads = []
    for q in Z: e = q[7]; X, Y = tt_town.reg(e[0], e[2]); X, Y, H = float(X), float(Y), G + e[1]; heads.append(dict(id=q[0], eye=[round(v, 3) for v in (X, H, Y)], lo=[round(v, 3) for v in (X + q[1] - e[0], G + q[2], Y + q[3] - e[2])], hi=[round(v, 3) for v in (X + q[4] - e[0], G + q[5], Y + q[6] - e[2])], turn=tt.PLACE[2]))
    return f, heads
BACK = {'go': '#645a50'}
def thrown(M):
    """what a varnished floor throws back is half the windows' own light: in the reckoning its brown is a greyer one, or the cream walls over it turn to clay (no photograph has them so)"""
    return {**M, **{n: {**{k: v for k, v in M[n].items() if k != 'map'}, 'color': c} for n, c in BACK.items()}}
def done(f, lm=10): k = Kit(lm=lm); f(k); return k.done()
def rebox(name, h):
    """the rooms' outlines alone written anew into a light that is there already (--boxes)"""
    import gzip, struct, json; f = f'{OUT}/{name}-{h}.glow'; b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; j = json.loads(b[8:8 + n]); old = j['eye']; j['eye'] = {q[0]: old.get(q[0], old.get(q[0] + '.0.0')) for q in EYES[name]}; j['box'] = {q[0]: boxof(q) for q in EYES[name]}
    t = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode(); t += b' ' * (-(8 + len(t)) % 8); open(f, 'wb').write(gzip.compress(b[:4] + struct.pack('<I', len(t)) + t + b[8 + n:], 9, mtime=0)); print(f, len(j['box']), 'boxes')
def lift(m, V):
    """no leaf is black: one hid among the others has a third of the light the middling one has"""
    c = np.zeros(len(m['P']), int); c[m['T'].ravel()] = np.repeat(m['M'], 3); V = V.copy()
    for k, n in enumerate(m['mats']):
        if n.split('#')[0] in ('mass', 'blade', 'leafy'): i = c == k; V[i] = np.maximum(V[i], np.median(V[i], 0) * .34)
    return V
def flesh(m, V):
    """people are made of limbs stuck into one another, and a corner inside a sleeve gets no light: what is far darker than the body round it is brought up to half of that"""
    from scipy.spatial import cKDTree; c = np.zeros(len(m['P']), int); c[m['T'].ravel()] = np.repeat(m['M'], 3); i = np.flatnonzero(np.isin(c, [j for j, n in enumerate(m['mats']) if n.split('#')[0] in ('mt', 'mts')])); P = m['P'][i]; L = V[i] @ [.3, .59, .11]; _, w = cKDTree(P).query(P, 40, distance_upper_bound=.34); ok = w < len(P); q = np.where(ok, L[np.minimum(w, len(P) - 1)], np.nan); md = np.nanpercentile(q, 62, axis=1); C = np.stack([np.nanmedian(np.where(ok, V[i][np.minimum(w, len(P) - 1), k], np.nan), axis=1) for k in range(3)], 1); C = C / np.maximum(C @ [.3, .59, .11], 1e-6)[:, None]; lo = md * .52; V = V.copy(); b = L < lo; V[i[b]] = C[b] * lo[b][:, None]; return V
def calm(pl, im, n=2.2):
    """the colour of the light is evened out over a hand's breadth, its strength left as it is: the page tells sun from sky by its colour (engine/ground.js: dappled), and grain in it would come out as rust and rose"""
    k = (pl.tri >= 0).astype(np.float32); L = np.maximum(im @ np.array([.3, .59, .11], im.dtype), 1e-6); b = lambda q: cv2.GaussianBlur(q, (0, 0), n); w = np.maximum(b(k), 1e-4); m = b((L * k).astype(np.float32)); o = np.stack([b((im[..., i] * k).astype(np.float32)) / np.maximum(m, 1e-9) for i in range(3)], -1); return np.where((w > .02)[..., None], o * L[..., None], im)
def order(base):
    """in what order a set's corners lie in its file: an hour's light holds one value a corner in that very order, so a mesh more or less puts it on the wrong ones (the lids in the yard were black at night)"""
    import gzip, struct, json
    try: b = gzip.open(base + '.glow').read(); j = json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]]); return [(j['mats'][q['mat']].get('id'), q['nv'], q['zone']) for q in j['meshes']]
    except FileNotFoundError: return None
def main():
    F = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']; names, hs, spp = A[0].split(','), A[1].split(','), int(A[2]); sec = int(A[3]) if len(A) > 3 else 0; os.makedirs(OUT, exist_ok=True); light.NORTH = 27.3 - tt.PLACE[2]
    if '--boxes' in F: [rebox(n, h) for n in names for h in hs]; return
    for n in names:
        t = time.time(); f, W, H, sc = SETS[n]; m = done(f); zf, zh = zoned(n); pl = Place(m, M, TEX, W, H, sc, zone=zf, near=.0012); base = f'{OUT}/{n}'; was = order(base); pl.shapes(base + '.glow', zones=zh); pl.mats = thrown(M); left = [q for q in ('sang', 'chieu', 'toi') if (q not in hs or '--shapes' in F) and os.path.exists(f'{base}-{q}.webp')]
        if was != order(base) and left: print(f'!! {n}: its shapes come in another order than before, the light of {left} no longer fits them: bake those hours too', flush=True)
        if '--shapes' in F: continue
        late = n in ('tt-co', 'tt-nhab'); oth = [done(SETS[o][0]) for o in WITH[n]] + [done(lambda k: tt_crown.crowns(k, (tt.NEWT if late else tt.OLDT) + tt.LANET)), done(lambda k: tt_town.town(k, 1. if late else .8))]
        for h in hs:
            q = light.hour(h, True); L = sum((lampsof(x, LAMP[h]) for x in (m, *oth)), []); g = GAIN[h]; pl.scene(q['sun'], q['sky'], L, (), 0, others=oth); im, V = pl.light(max(8, spp // 2) if sec else spp, 24, 6)
            if sec: im, V = pl.again(im, V, sec, max(40, sec // 2), 6)
            im = calm(pl, im); (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ground=0., ledges=(), strength=.35); V = lift(m, V); V = flesh(m, V) if n in ('tt-boi', 'tt-ban', 'tt-lop') else V; e = eyes(pl.sc, g, n) if n in EYES else None
            top = max(min(float(np.percentile(np.concatenate([(im * g)[pl.tri >= 0].max(1), (V * g)[~pl.on].max(1)]), 99.8)) * 1.3, 90. if h == 'chieu' else 46.), .5); pl.write(base, h, im * g, V * g, scale=top, lamps=SEEN[h], q=93, extra=e); print(n, h, round(time.time() - t), 's', {k: v for k, v in (e or {}).get('eye', {}).items() if '.' not in k or k.endswith('.0.0')}, flush=True)
if __name__ == '__main__': main()
