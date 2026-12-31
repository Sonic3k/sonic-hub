"""python3 bake_house.py out phase,phase… hours [spp] : a set of rooms for each phase (<phase>.glow: shapes; <phase>-<hour>.glow/.webp: light), in two looks as places/van-bao-507/data/make/bake_second.py"""
import sys, time, cv2, gzip, struct, json; from house_make import *; import light; from glowpack import *; from glow import look; from look_house import LAMPS, hour as the_hour
light.NORTH = 5.
# rooms as the page knows them: name, x0, y0, z0, x1, y1, z1, eye
Z = [('loi-vao', -1.75, -.2, -8.85, -.40, 3, -2.8, (-1.02, 1.45, -5.6)), ('san', -1.80, -.2, -2.8, 1.85, 9.14, -.1, (0, 1.5, -1.55)), ('truoc', -1.62, -.1, -.1, 1.62, 3.67, 3.66, (0, 1.4, 2.0)), ('sau', -1.62, -.1, 3.66, 1.62, 3.67, 8.2, (0, 1.4, 5.9)),
 ('thang', -1.62, -.1, 8.2, 1.90, 3.67, 12.45, (-.95, 1.5, 9.8)), ('phong-an', -1.7, -.1, 12.45, 2.17, 3.67, 17.72, (-.28, 1.45, 14.3)),
 ('dau-thang', -1.62, 3.67, 8.2, 1.90, 6.65, 12.45, (-.72, 5.24, 9.8)), ('phong-dai', -1.62, 3.67, -.1, 1.62, 6.65, 8.2, (0, 5.24, 4.1)), ('phong-ba', -1.7, 3.67, 12.45, 2.17, 6.65, 17.72, (-.13, 5.24, 14.8)),
 ('dau-thang-3', -1.62, 6.65, 8.2, 1.90, 9.64, 12.45, (-.85, 8.24, 9.8)), ('phong-nho', -1.62, 6.65, 5.05, 1.62, 9.64, 8.2, (-.2, 8.24, 6.75)), ('san-vuon', -9.3, 2.2, .8, 9.5, 15.34, 24.6, (.3, 8.24, 15.1))]
class Zoner:
    names = [''] + [z[0] for z in Z]
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, y0, z0, x1, y1, z1, e) in enumerate(Z): o[(c[:, 0] >= x0) & (c[:, 0] < x1) & (c[:, 1] >= y0) & (c[:, 1] < y1) & (c[:, 2] >= z0) & (c[:, 2] < z1) & (o == 0)] = i + 1
        dull = np.array([M[n].get('rough', .6) > .45 and not M[n].get('metal') for n in m['mats']]); out = np.isin(o, [i + 1 for i, z in enumerate(Z) if z[0] in ('san', 'san-vuon')]); o[dull[m['M']] & ~out] = 0; o[m['D'] >= 0] = 0; return o          # (what stands out of doors is left out of the picture as soon as one looks away from it)
heads = lambda: [dict(id=n, eye=list(e), lo=[x0, max(y0, 0.) if y0 < 1 else UP if y0 < 5 else TP, z0], hi=[x1, min(y1, H if y0 < 1 and n not in ('san', 'thang') else y1), z1]) for n, x0, y0, z0, x1, y1, z1, e in Z]
def apertures(sc, base, hour, shut, key=.24):
    """how far a camera opens in each room toward each wind: by the middle of what it sees, and never so far that a sunlit yard goes white, nor a night one grey"""
    out = {'sang': {'san-vuon': .66, 'loi-vao': .8, 'phong-dai': 1.6, 'thang': 1.6 if shut else 1}, 'chieu': {'san-vuon': .66, 'loi-vao': .8, 'thang': 1.6 if shut else 1}, 'toi': {'san': .56, 'san-vuon': .34, 'thang': 1.7 if shut else 1}}[hour]      # what looked too light or too dark in the page after all (shut: the stair behind its wall, before 2010)
    o = {}
    for n, *_, e in Z:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); v = float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)); a1 = (key / (v * base)) ** .72; a2 = (3.4 if n in ('phong-dai', 'phong-ba', 'phong-nho') else 1.7) / (np.percentile(l, 94) * base); q.append(min((a1 ** -3 + a2 ** -3) ** (-1 / 3), 8) * out.get(n, 1))
        md = float(np.median(q)); lo, hi = (.08, 16.) if n in ('san', 'san-vuon') else (max(.08, md * .5), md * 1.6); o[n] = [round(float(np.clip(v, lo, hi)), 3) for v in q]      # (in a room neither the window ahead nor a black wardrobe has the whole say)
    return o
PLAIN = ('pt', 'lime', 'cast', 'yardlime'); TILED = ('cream40', 'yardtile', 'yardcement', 'figg', 'figb', 'stonefl', 'garden', 'mould', 'dull')
def whites(pl, im, amount=.55):
    """what a camera would balance its white by in each room: the colour of the light on its plain walls, a little over half the way (all the way would turn a green wall cream as one looks at it from the next room)"""
    (r, c), X, N, mi, ok = pl.where(); G = im[r, c]; w = np.isin(np.array([n.split('#')[0] for n in pl.m['mats']])[mi], PLAIN); o = {}
    for n, x0, y0, z0, x1, y1, z1, e in Z:
        k = w & (X[:, 0] >= x0) & (X[:, 0] < x1) & (X[:, 1] >= y0) & (X[:, 1] < y1) & (X[:, 2] >= z0) & (X[:, 2] < z1)
        if k.sum() > 50: g = np.exp(np.log(np.maximum(G[k], 1e-7)).mean(0)); g = g / g[1]; o[n] = [round(float(np.clip(v, .6, 1.7)), 3) for v in (1 / g) ** amount]
    return o
def enclosed(pl):
    """what lies inside a closed thing or right behind one (the wall in the back of a stair, the floor under a chest) meets no light at all. Where it looks from within at the underside of a tread or a board, too few of its rays end on
    the backs of faces for Place.light to know it for hidden: it stayed on the page as a black spot, and that ran out from under every edge. The first look of the first hour tells which it is, by day no spot in the open is without any
    light; from then on they are hidden and take the light from beside them (a second look would find light there: what the first had filled in). What the few rays of that look found nothing for may still be a dark corner in the open (the
    landing of the stair of 1995 was sown with such spots, and light from under it ran up its wall): it is asked again, with many"""
    sc = pl.sc; mp, pt, lum = sc.map, sc.points, lambda a: a @ np.array([.3, .59, .11], np.float32); pl.hid = getattr(pl, 'hid', {})
    def known(what, l, b, on, ask):
        if what not in pl.hid:
            mid = np.median(l[on & (b < .35)]); dark = lambda l, b: (l <= 0) | (b > .04) & (l < .01 * mid); k = on & dark(l, b); q = np.flatnonzero(k & (b < .35)); o, e = ask(q); k.ravel()[q] = dark(lum(o), e) | (e >= .35); pl.hid[what] = k
            print(f'  {(k & (b < .35)).sum()} of {on.sum()} lie inside something, {len(q)} looked so at first', flush=True)
        b = b.copy(); b[pl.hid[what]] = 1.; return b
    def map_(*a, **q):
        o, b, t = mp(*a, **q); pl.tri = t
        def ask(i): (r, c), X, N, _, _ = pl.where(); j = np.searchsorted(r * t.shape[1] + c, i); return pt((X[j] + N[j] * 6e-4).astype(np.float32), N[j].astype(np.float32), 256, 6, seed=21)
        return o, known('page', lum(o), b, t >= 0, ask), t
    def points_(X, N, *a, **q):
        if len(X) != (~pl.on).sum(): return pt(X, N, *a, **q)
        if 'at' not in pl.hid: pl.hid['at'] = further_in(pl, pt, X, N, lum)
        o, b = pt(pl.hid['at'], N, *a, **q); return o, known('corners', lum(o), b, np.ones(len(b), bool), lambda i: pt(pl.hid['at'][i], N[i], 256, 6, seed=21))
    sc.map, sc.points = map_, points_
def further_in(pl, pt, X, N, lum):
    """from where the corners of what has no place on the page are lit. A long face has corners at its two ends only: where both stand in something (a bar between two posts, the edge of a stone behind an oven) or in the dark beside it, the
    whole of it went black. Such a corner is lit from further in on its own faces, toward their middles, as far as it takes"""
    i = np.flatnonzero(~pl.on); T = pl.m['T'][(~pl.on)[pl.m['T']].any(1)]; P = pl.m['P']; mid = P[T].mean(1); n = len(P); c, k, far = np.zeros((n, 3)), np.zeros(n), np.zeros(n)
    for j in range(3): np.add.at(c, T[:, j], mid); np.add.at(k, T[:, j], 1); np.maximum.at(far, T[:, j], np.linalg.norm(mid - P[T[:, j]], axis=1))
    c = (c / np.maximum(k, 1)[:, None])[i]; far = far[i]; P0 = P[i]; X = np.array(X, np.float32); s_ = np.full(len(i), .06); o, b = pt(X, N, 48, 6, seed=11); l = lum(o); shut = (l <= 0) | (b >= .35); was = shut.sum()
    def spot(j, s): d = (c[j] - P0[j]) * np.reshape(s, (-1, 1)); return P0[j] + d - N[j] * np.minimum((d * N[j]).sum(1, keepdims=True), 0) + N[j] * 6e-4
    def look(j, s): o, b = pt(spot(j, s), N[j], 48, 6, seed=12); return lum(o), b
    for s in (.16, .34, .6, .9):
        j = np.flatnonzero(shut)
        if not len(j): break
        m, b = look(j, s); g = (m > 0) & (b < .35); s_[j[g]] = s; l[j[g]] = m[g]; shut[j[g]] = False
    # the more light there is a third of the way in, the further in (little by little, so that of two doors side by side one does not come out twice as light as the other)
    j = np.flatnonzero(~shut & (far > .10)); m, b = look(j, .34); t = np.clip((np.where(b < .35, m, 0) / np.maximum(l[j], 1e-9) - 1.2) / 1.6, 0, 1); s_[j] = np.maximum(s_[j], .06 + .28 * t); j = np.flatnonzero(s_ > .061); X[j] = spot(j, s_[j])
    print(f'  corners: {was} of {len(i)} stood in something, {shut.sum()} still do; {len(j)} lit from further in', flush=True); return X
def unspecked(pl, im):
    """a grain of light that stands alone on a plain wall, half as bright again as what lies round it, takes the middle of its neighbours"""
    tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.float32); K = np.ones((5, 5), np.uint8); one = (cv2.dilate(ci, K) == cv2.erode(ci, K)) & (tri >= 0) & np.isin(np.array([n.split('#')[0] for n in m['mats']]), PLAIN + TILED)[m['M'][t]]
    l = (im @ np.array([.3, .59, .11], np.float32)).astype(np.float32); hot = one & (l > 1.35 * cv2.medianBlur(l, 5)); few = cv2.boxFilter(hot.astype(np.float32), -1, (9, 9), normalize=False) <= 12; w = hot & few; o = im.astype(np.float32).copy()
    for c in range(3): q = cv2.medianBlur(np.ascontiguousarray(o[..., c]), 5); o[..., c][w] = q[w]
    return o
def evened(pl, im):
    """plain walls and ceilings without what grain was left in them (places/van-bao-507/data/rt/even.c); the ceilings, where nothing throws a sharp shadow, more so"""
    import ctypes; lib = ctypes.CDLL(os.environ.get('EVEN', '/home/claude/bh/rt/libeven.so')); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); names = np.array([n.split('#')[0] for n in m['mats']]); mine, floors = (np.isin(names, w)[m['M'][t]] & (tri >= 0) for w in (PLAIN, TILED)); up = m['N'][m['T'][t, 0], 1] < -.9
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); F = ctypes.c_float; o = im.copy()
    for on, ss, sr in ((mine & ~up, 7., .15), (mine & up, 12., .32), (floors, 4.5, .12)): on = np.ascontiguousarray(on.astype(np.uint8)); lib.even(tri.shape[1], tri.shape[0], P(q, F), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), 8, 8, F(ss), F(sr), 2); w = on > 0; o[w] = 2. ** q[w]
    # what colour the light has changes slower than how much there is: grain of colour goes everywhere
    l = np.maximum(o @ np.array([.3, .59, .11], np.float32), 1e-7)[..., None]; c = np.log2(np.maximum(o, 1e-7) / l); on = (tri >= 0)
    for sg, who, near in ((3.5, on, .30), (9., mine, .22)): w = cv2.GaussianBlur(who.astype(np.float32), (0, 0), sg)[..., None]; b = cv2.GaussianBlur(np.where(who[..., None], c, 0).astype(np.float32), (0, 0), sg) / np.maximum(w, 1e-4); own = (np.abs(b - c).max(-1, keepdims=True) < near) & who[..., None]; o = np.where(own, l * 2. ** b, o)
    return o.astype(np.float32)
def undimmed(pl, im, g):
    """where hardly any light comes and the eye opens wide for it (the far half of the long bedroom of a morning), the grain that is left shows as blotches on every box and board: there the light is run together over a hand's breadth"""
    import ctypes; lib = ctypes.CDLL(os.environ.get('EVEN', '/home/claude/bh/rt/libeven.so')); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); l = im @ np.array([.3, .59, .11], np.float32) * g; w = np.clip((.16 - cv2.GaussianBlur(l.astype(np.float32), (0, 0), 3)) / .10, 0, 1) * (tri >= 0)
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); o = q.copy(); on = np.ascontiguousarray((w > 0).astype(np.uint8)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); F = ctypes.c_float; lib.even(tri.shape[1], tri.shape[0], P(q, F), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), 3, 5, F(4.), F(.55), 2); return (2. ** (o + (q - o) * w[..., None])).astype(np.float32)
def through_glass(pl, im, spp=256, let=.55):
    """figured glass shows the light that comes through it from the other side, and only a little of the room's own (the tracer lets light pass, but writes on the glass what falls on its face)"""
    m = pl.m; t = np.maximum(pl.tri, 0); w = np.isin(np.array([n.split('#')[0] for n in m['mats']])[m['M'][t]], ['kinhhoa']) & (pl.tri >= 0)
    if not w.any(): return im
    (r, c), X, N, _, _ = pl.where(); k = w[r, c]; r, c, X, N = r[k], c[k], X[k], N[k]; pane = m['C'][m['T'][pl.tri[r, c], 0]]; L, bad = pl.sc.points(X - N * 2e-3, -N, spp, 5, seed=9); L = np.asarray(L, np.float32); o = im.astype(np.float32).copy()
    for q in np.unique(pane):                              # across a pane it changes little: a plane laid through what was found
        j = pane == q; g = j & (np.asarray(bad) < .3)
        if g.sum() < 12: continue
        A = np.c_[np.ones(g.sum()), X[g][:, :2]]; mid = np.median(L[g], 0); B, *_ = np.linalg.lstsq(A, np.minimum(L[g], mid * 2.5), rcond=None); o[r[j], c[j]] = im[r[j], c[j]] * (1 - let) + let * np.clip(np.c_[np.ones(j.sum()), X[j][:, :2]] @ B, mid * .5, mid * 1.8)
    return o
def evenly(f):
    """says in the head of the shapes that the light on pale plaster and tiles is to be read evenly (engine/glow.js: GLOW_EVEN): the steps it is written down in showed there as patches of pink and green"""
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n])
    for m in h['mats']:
        if m['id'].split('#')[0] in ('cast', 'lime', 'yardlime', 'cream40', 'yardtile', 'yardcement'): m['even'] = True
    j = json.dumps(h, ensure_ascii=False, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8); open(f, 'wb').write(gzip.compress(b'GLOW' + struct.pack('<I', len(j)) + j + b[8 + n:], 9, mtime=0))
EXPO = dict(sang=22., chieu=34., toi=60.); GLOW = dict(sang=dict(tube=4, tubeb=5, tubek=5, tubev=5, bulb=4, day=6, screen=.9, flame=2.4), chieu=dict(tube=5, tubeb=5, tubek=5, tubeu=5, tubev=5, bulb=4, screen=1.1, day=3, flame=2.4), toi=dict(tube=6, tubeb=6, tubek=6, tubeu=6, tubev=5, bulb=5, screen=1.2, day=.05, flame=2.4))
if __name__ == '__main__':
    out, ps, hs = sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(','); spp = int(sys.argv[4]) if len(sys.argv) > 4 else 64; os.makedirs(out, exist_ok=True); t = time.time()
    for p in ps:
        m = made(p); pl = Place(m, M, os.environ.get('TEX', '/home/claude/vb/make/tex'), 2048, 2048, 1, Zoner()); pl.shapes(f'{out}/{p}.glow', heads(), dict()); evenly(f'{out}/{p}.glow'); json.dump([[round(float(v), 3) for v in b] for b in m['solids']], open(f'{out}/solids-{p}.json', 'w'))
        for h in hs:
            q = the_hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, LAMPS[h]), portals(), .6); pl.sc.through(); enclosed(pl); im, V = pl.light(22, 24, 7); im, V = pl.again(im, V, spp, max(40, spp // 2)); del pl.sc.map, pl.sc.points; g = EXPO[h]; im = through_glass(pl, undimmed(pl, evened(pl, unspecked(pl, im)), g)); ap = apertures(pl.sc, g, h, p < 'e'); wh = whites(pl, im); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(f'{out}/{p}', h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap, white=wh)); print(p, h, round(time.time() - t), 's', ap['truoc'], wh, flush=True)
