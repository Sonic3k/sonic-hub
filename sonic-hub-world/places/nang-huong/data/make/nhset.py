"""everything of one time put together, the rooms as the page knows them, and how a camera opens in each"""
from nhbalcony import *; from nhwood import *; import nhlight as NL; import cv2; from glowpack import fill, lin; from evenout import behind
def flat(ph):
    k = Kit(); shell(k, ph); wallsolids(k)
    if ph in ('n19', 'n23'): tvunit(k, ph); nook(k, ph)
    else: screen(k, ph)
    sofawall(k, ph); diningwall(k, ph); ph == 'trong' and stepshelf(k); kitchen(k, ph); hall(k, ph); rooms_(k, ph); balconies(k, ph); return k
Z = [  # name, x0, z0, x1, z1, eye: where a shiny thing takes its mirror picture from, and how open the eye is there
 ('garden', -1.6, 4.4, -.1, 9., (-.6, 1.5, 6.4)), ('working', -1.6, -.3, -.1, 4.4, (-.6, 1.5, 2.2)), ('living', -.12, 4.0, 4.7, 8.36, (2.3, 1.45, 5.6)), ('dining', -.12, -.08, 4.66, 4.0, (2.6, 1.45, 2.6)), ('entry', 4.7, 4.6, 7.4, 8.36, (5.6, 1.45, 6.2)), ('kitchen', 4.66, 1.64, 7.4, 4.6, (5.7, 1.45, 3.2)), ('bath', 4.66, -.05, 7.4, 1.64, (5.8, 1.45, .8)),
 ('corner', -.3, -4., 3.52, -.08, (2.2, 1.45, -1.6)), ('piano', 3.52, -4., 7.4, -.08, (4.9, 1.45, -1.4)), ('parents', -.3, 8.36, 5.42, 12.7, (3.2, 1.45, 10.4)), ('closet', 5.42, 8.36, 7.4, 12.7, (5.85, 1.45, 9.1)), ('hallway', 7.4, 4.4, 10.3, 7.5, (8.7, 1.45, 5.9))]
def made(ph):
    """the shapes of a time; every face is wound the way its corners look, whatever hand its maker drew it with"""
    m = flat(ph).done(); T, P = m['T'], m['P']; w = (np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]) * m['N'][T].mean(1)).sum(1) < 0; T = T.copy(); T[w] = T[w][:, ::-1]; m['T'] = T; l = [i for i, n in enumerate(m['mats']) if n == 'leafy']
    if l:                                                                     # leaves drawn as two sheets back to back are seen from one side each
        key = np.sort(np.round(P[T] * 2e4).astype(np.int64) @ np.array([1, 1000003, 1009000297]), 1); _, inv, cn = np.unique(key, axis=0, return_inverse=True, return_counts=True); m['M'] = np.where((m['M'] == l[0]) & (cn[inv.reshape(-1)] > 1), len(m['mats']), m['M']).astype(m['M'].dtype); m['mats'] = [*m['mats'], 'leafy1']
    v = np.unique(m['T'][np.isin(m['M'], [i for i, n in enumerate(m['mats']) if n == 'bedp'])]); v = v[(P[v, 0] < .3) & (P[v, 2] > 8.3) & (P[v, 2] < 8.72)]; P = P.copy(); P[v, 2] = 8.74; m['P'] = P          # the panel in the parents' room ends behind the balcony's stone picture, not before it
    if ph == 'trong': m['mats'] = ['whitedoor' if n == 'creamdoor' else n for n in m['mats']]      # the doors were white when he came (20/8/2013), cream once the walls had been painted
    return m
def bared(pl, im):
    """in the corner by the balcony's stone picture the walls of the bedroom behind stood out while the light was followed (outer(), a panel's end): what lay behind them has the light of the wall beside it"""
    from scipy.spatial import cKDTree
    (r, c), X, N, mi, ok = pl.where(); im = im.copy(); x, y, z = X.T; near = (z > 8.0) & (z < 8.72) & (x < -.10)
    for on, hid, lit, u, v, d in ((near & (x > -.17) & (N[:, 0] < -.9), z > 8.34, (z > 8.06) & (z < 8.33), y, z, (z - 8.45) / .25), (near & (z > 8.66) & (N[:, 2] < -.9), x > -.36, (x > -.66) & (x < -.38), y, x, (x + .28) / .16), (near & (z > 8.30) & (np.abs(N[:, 1]) > .9), x > -.36, (x > -.66) & (x < -.38), z, x, (x + .28) / .16)):
        for i in np.unique(mi[on]):
            a, b = np.flatnonzero(on & lit & (mi == i)), np.flatnonzero(on & hid & (mi == i))
            if len(a) > 8 and len(b): j = cKDTree(np.c_[u[a], v[a] * .3]).query(np.c_[u[b], v[b] * .3], k=8)[1]; im[r[b], c[b]] = im[r[a][j], c[a][j]].mean(1) * (1 - .3 * np.clip(d[b], 0, 1))[:, None]
    return im
def outer():
    """the storeys above and below, the neighbours and the thickness of the walls: nothing of it is shown, but without it the sky shone in at every joint"""
    k = Kit(); m = 'pl#2a2a2a'; e = .003; y0, y1 = -.46, 3.25; X0, X1, Z0, Z1 = -.22, 10.3, D.CR[1] - .10, D.PR[3] + .10
    def upright(ax, c, a0, a1, holes):
        """a sheet 2 cm thick across the plane at c, with openings (from, to, foot, head)"""
        b = lambda p, q, u, v: q - p > 1e-6 and v - u > 1e-6 and (k.box(p, u, c - .01, q, v, c + .01, m, lm=0) if ax == 'z' else k.box(c - .01, u, p, c + .01, v, q, m, lm=0)); at = a0
        for p, q, u, v in sorted(holes): b(at, p - e, y0, y1); b(p - e, q + e, y0, u - e); b(p - e, q + e, v + e, y1); at = q + e
        b(at, a1, y0, y1)
    upright('z', Z0, X0, X1, [D.WCR, D.WSR]); upright('z', Z1, X0, X1, [D.WPR]); upright('x', X1, Z0, Z1, []); upright('x', X0, Z0, D.CR[3] + .05, []); upright('x', X0, D.PR[1] - .05, Z1, [])
    upright('x', -.06, D.CR[3] + .05, D.PR[1] - .05, [D.GD, D.GL]); [k.box(X0, y0, z - .01, -.05, y1, z + .01, m, lm=0) for z in (D.CR[3] + .05, D.PR[1] - .05)]; [k.box(X0 - .02, y, Z0, X1, y + .02, Z1, m, lm=0) for y in (y0, y1)]; return k.done()
OPEN = ('open', -.12, -.08, 7.4, 8.36, (3.55, 1.45, 5.1))      # the hall's floor is one: it takes its mirror picture from one spot, so that no line runs across it where the living side meets the dining side and the door's
class Zoner:
    names = [''] + [z[0] for z in Z] + ['open']
    def __init__(s, mats): s.m = mats
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, z0, x1, z1, e) in enumerate(Z): o[(c[:, 0] >= x0) & (c[:, 0] < x1) & (c[:, 2] >= z0) & (c[:, 2] < z1) & (o == 0)] = i + 1
        dull = np.array([s.m[n].get('rough', .6) > .45 and not s.m[n].get('metal') for n in m['mats']]); o[dull[m['M']]] = 0; o[m['D'] >= 0] = 0; fl = np.array([n in ('boards', 'blackg') for n in m['mats']])[m['M']] & (np.abs(c[:, 1]) < .02) & (c[:, 0] > OPEN[1]) & (c[:, 0] < OPEN[3]) & (c[:, 2] > OPEN[2]) & (c[:, 2] < OPEN[4]); o[fl] = len(Z) + 1; return o
def heads(): return [dict(id=n, eye=list(e), lo=[x0, 0., z0], hi=[x1, D.BH if n in ('corner', 'piano') else D.H, z1]) for n, x0, z0, x1, z1, e in (*Z, OPEN)]
def apertures(sc, base, key=.17):
    """how bright each room looks from its middle toward its four sides (the page opens the camera's eye by it)"""
    from glow import look; o = {}
    for n, x0, z0, x1, z1, e in Z:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 32, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); v = float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)); a1 = (key / (v * base)) ** .72; a2 = .9 / (np.percentile(l, 92) * base); q.append((a1 ** -3 + a2 ** -3) ** (-1 / 3) if n in ('kitchen', 'entry', 'bath', 'closet', 'hallway') else a1)      # (where no window is in sight, a patch of sun is kept from going white)
        o[n] = [round(float(np.clip(v, .035, 9)), 3) for v in q]
    return o
PLAIN = ('wallw', 'green', 'greyw', 'lilac', 'ceilw', 'walltop', 'outw')
def whites(pl, im, amount=.55):
    """what a camera would balance its white by in each room: the colour of the light on its plain walls, part of the way"""
    (r, c), X, N, mi, ok = pl.where(); L = im[r, c]; names = np.array(pl.m['mats']); w = np.isin(names[mi], PLAIN); o = {}
    for n, x0, z0, x1, z1, e in Z:
        k = w & (X[:, 0] >= x0) & (X[:, 0] < x1) & (X[:, 2] >= z0) & (X[:, 2] < z1)
        if k.sum() < 50: continue
        g = np.exp(np.log(np.maximum(L[k], 1e-7)).mean(0)); g = g / g[1]; o[n] = [round(float(np.clip(v, .5, 2)), 3) for v in (1 / g) ** amount]
    return o
def evened(pl, im):
    """plain walls and ceilings without what grain was left in them (van-bao-507/data/rt/even.c); the ceilings, where nothing throws a sharp shadow, more so"""
    import ctypes; lib = ctypes.CDLL('/home/claude/nh/rt/libeven.so'); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); names = np.array([n.split('#')[0] for n in m['mats']]); mine = np.isin(names, PLAIN)[m['M'][t]] & (tri >= 0); up = m['N'][m['T'][t, 0], 1] < -.9
    (r, c), X, N, mi, ok = pl.where(); w = np.isin(names[mi], PLAIN); hid = behind(pl, r[w], c[w], X[w], N[w]); ci[hid] = -1; mine &= ~hid
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); F = ctypes.c_float; o = im.copy()
    for on, ss, sr in ((mine & ~up, 8., .16), (mine & up, 13., .34)): on = np.ascontiguousarray(on.astype(np.uint8)); lib.even(tri.shape[1], tri.shape[0], P(q, F), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), 10, 10, F(ss), F(sr), 2); w = on > 0; o[w] = 2. ** q[w]
    near = hid & (cv2.dilate(mine.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0); f = fill(o, mine, 5); o[near] = f[near]          # … and right behind the edge of what hangs there, the light beside it
    # everything else: what lies right under something (a panel's field on its board, a door on its frame) takes the light of what shows beside it, then a little of the same
    w = ~np.isin(names[mi], PLAIN); h2 = behind(pl, r[w], c[w], X[w], N[w], near=.022); rest = (tri >= 0) & ~np.isin(names, PLAIN)[m['M'][t]]; seen = rest & ~h2; c2 = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); o = beside(o, c2, seen, h2 & rest); c2[h2] = -1
    q = np.ascontiguousarray(np.log2(np.maximum(o, 1e-7)).astype(np.float32)); on = np.ascontiguousarray(seen.astype(np.uint8)); lib.even(tri.shape[1], tri.shape[0], P(q, F), P(np.ascontiguousarray(c2), ctypes.c_int32), P(on, ctypes.c_uint8), 0, 0, F(2.3), F(.42), 2); o[seen] = 2. ** q[seen]; return beside(o, np.where(tri >= 0, m['C'][m['T'][t, 0]], -1), seen, h2 & rest)
def specked(pl, im, rooms=()):
    """the time with its blinds let down by day (2/2023): little light finds a way in, and single points of the things came out far too dark or too bright; each that stands out takes the light round it (speck.c). The floors are left as they are: the sun lies on them through the bars. rooms: only in these (by evening, those where no lamp burns)"""
    import ctypes; lib = ctypes.CDLL('/home/claude/nh/rt/libspeck.so'); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.ascontiguousarray(np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32)); names = np.array([n.split('#')[0] for n in m['mats']]); on = np.ascontiguousarray(((tri >= 0) & ~np.isin(names, PLAIN + ('boards', 'greyg', 'blackg', 'terrac'))[m['M'][t]]).astype(np.uint8))
    if rooms: c = m['P'][m['T']].mean(1); inside = np.any([(c[:, 0] > x0) & (c[:, 0] < x1) & (c[:, 2] > z0) & (c[:, 2] < z1) for n, x0, z0, x1, z1, e in Z if n in rooms], 0); on *= inside[t]
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); lib.speck(tri.shape[1], tri.shape[0], P(q, ctypes.c_float), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), 4, ctypes.c_float(.35), 3); o = im.copy(); w = on > 0; o[w] = 2. ** q[w]; return o
def underbowls(pl, im):
    """a lamp's bowl throws a ring of shadow two points wide on the ceiling it hangs from, which came out in pieces: close round it the ceiling has the light of a hand further out"""
    (r, c), X, N, mi, ok = pl.where(); o = im.copy()
    for l in pl.m['lamps']:
        if l['name'] != 'bulb' or l['kind'] != 0: continue
        d = np.hypot(X[:, 0] - l['c'][0], X[:, 2] - l['c'][2]); up = (N[:, 1] < -.9) & (np.abs(X[:, 1] - l['c'][1] - .16) < .03); a, b = up & (d < .29), up & (d >= .29) & (d < .36)
        if a.any() and b.sum() > 6: o[r[a], c[a]] = np.exp(np.log(np.maximum(im[r[b], c[b]], 1e-7)).mean(0))
    return o
def beside(o, ci, seen, hid, steps=6):
    """points nobody sees, next to points that are seen on the same piece: they take their light, or it would run over the edge"""
    o = o.copy(); have = seen.copy(); left = hid.copy()
    for _ in range(steps):
        s, n = np.zeros_like(o), np.zeros(have.shape, np.float32)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)): h = np.roll(have, (dy, dx), (0, 1)) & (np.roll(ci, (dy, dx), (0, 1)) == ci) & left; s[h] += np.roll(o, (dy, dx), (0, 1))[h]; n[h] += 1
        k = n > 0; o[k] = s[k] / n[k][:, None]; have |= k; left &= ~k
    return o
def mended(pl, V):
    """what carries its light at its corners: a corner that lies in a joint is black and drags its face down with it; it takes the middling light of the corners near it that look the same way, and the rest are drawn a little toward theirs"""
    from scipy.spatial import cKDTree
    m = pl.m; i = np.flatnonzero(~pl.on); P, N = m['P'][i], m['N'][i]; A = np.c_[P, N * .05]; d, j = cKDTree(A).query(A, k=14, workers=2); l = np.log2(np.maximum(V[i], 1e-7)); g = l @ np.array([.3, .59, .11], np.float32); ok = d < .10; V = V.copy()
    for _ in range(2):
        n = np.where(ok, g[j], np.nan); med = np.nanmedian(n, 1); top = np.nanpercentile(n, 70, axis=1); low = (g < top - 1.1) & (ok.sum(1) > 3); w = (np.abs(g[j] - np.where(low, top, g)[:, None]) < .8) & ok; w[:, 0] &= ~low; s = w.sum(1); k = s > 1; l[k] = np.where(low[k, None], (l[j[k]] * w[k][..., None]).sum(1) / s[k][:, None], .45 * l[k] + .55 * (l[j[k]] * w[k][..., None]).sum(1) / s[k][:, None]); g = l @ np.array([.3, .59, .11], np.float32)
    d, j = cKDTree(np.c_[P, N * .10]).query(np.c_[P, N * .10], k=24, workers=2); c = np.clip(l[:, [0, 2]] - l[:, [1]], -4, 4); near = (d < .8) & (g[j] > -16); near[:, 0] = False             # a corner far more coloured than all those round it: one stray ray. It keeps how bright it is and takes their colour
    med = np.stack([np.nanmedian(np.where(near, c[:, q][j], np.nan), 1) for q in (0, 1)], 1); off = (np.abs(c) > np.abs(med) + 1).any(1) & (near.sum(1) > 4) & (g > -16); u = 2. ** np.c_[med[off, 0], np.zeros(off.sum()), med[off, 1]]; l[off] = np.log2(np.maximum(u * ((2. ** l[off]) @ np.array([.3, .59, .11]) / (u @ np.array([.3, .59, .11])))[:, None], 1e-7))
    V[i] = 2. ** l; return V
THRU = dict(stripes=(.04, (1., .62, .30)), stripesv=(.10, (1., .55, .20)), stripesl=(.26, (1., .64, .26)), nightcloth=(.10, (1., .55, .20)), oldcur=(.45, (1., .98, .9)), oldtop=(.12, (1., 1., 1.)), blade=(.30, (1.02, 1.08, .7)), leaves=(.35, (1.02, 1.08, .7)))
def through(pl, im, V):
    """cloth and leaves show the light that falls on their other side (van-bao-507/data/make/after.py)"""
    from scipy.spatial import cKDTree
    names = [n.split('#')[0] for n in pl.m['mats']]; (r, c), X, N, mi, ok = pl.where(); im, V = im.copy(), V.copy(); T = pl.m['T']; off = ~pl.on
    for i in range(len(names)):
        if names[i] not in THRU: continue
        t, tint = THRU[names[i]]; tint = np.array(tint, np.float32)
        def pairs(P, Q, L):
            A = np.c_[P, Q * .03]; d, j = cKDTree(A).query(np.c_[P, -Q * .03], k=min(4, len(P)), workers=2); d, j = d.reshape(len(P), -1), j.reshape(len(P), -1); w = np.where(d < .025, 1 / (d + .002), 0); s = w.sum(1); b = (L[j] * w[..., None]).sum(1) / np.maximum(s, 1e-9)[:, None]; return b, s > 0
        k = np.flatnonzero(mi == i)
        if len(k): a = im[r[k], c[k]]; b, w = pairs(X[k], N[k], a); im[r[k][w], c[k][w]] = (1 - t) * a[w] + t * tint * b[w]
        v = np.unique(T[pl.m['M'] == i]); v = v[off[v]]
        if len(v): a = V[v]; b, w = pairs(pl.m['P'][v], pl.m['N'][v], a); V[v[w]] = (1 - t) * a[w] + t * tint * b[w]
    return im, V
def levelled(pl, V, names=(('gl', '#f0eee4'),)):
    """a row of keys, lit at its corners alone: each corner takes the middling light of those along the row that face the same way"""
    from scipy.spatial import cKDTree
    m = pl.m; V = V.copy()
    for n, tint in names:
        if n not in m['mats']: continue
        i = np.unique(m['T'][m['M'] == list(m['mats']).index(n)]); i = i[np.abs(m['K'][i] - lin(tint)).max(1) < .012]
        if len(i) < 50: continue
        Q = m['P'][i] - m['P'][i].mean(0); a = np.linalg.eigh(Q.T @ Q)[1][:, 2]; l = Q @ a; A = np.c_[l, (Q - l[:, None] * a) * 5, m['N'][i] * .5]; j = cKDTree(A).query(A, k=min(90, len(i)))[1]; q = np.sort(V[i][j], 1); n_ = q.shape[1]; V[i] = q[:, n_ // 6:n_ - n_ // 6].mean(1)
    return V
