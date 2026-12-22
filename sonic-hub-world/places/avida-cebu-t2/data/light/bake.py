"""The studio's light, worked out once and for all, one phase of his stay at a time (phases.js): export.mjs's room in, build/<phase>/light.npz out (pack.py makes the page's files of it).

    node export.mjs <phase> (from sonic-hub-world: see there) · python3 bake.py <phase> [quick | bed | straight] · python3 pack.py <phase>
    (bed: only the top of the fitted sheet once more, when nothing but its creases has changed; straight: what comes straight once more, when a lamp or what is outside has)

For each lamp by itself, and for the window at each hour (what is outside it: ../../world/view-*.webp), how much light falls on every point of
the charts (charts.py), on both faces of every point of the cloth, and round every point of a grid in the air: what comes straight, and what
the room hands on (light.c). The page adds up the lamps that burn."""
import ctypes as C, json, os, subprocess, sys, time
import cv2, numpy as np
from charts import B, HERE, HOURS, burn, charts, lay, room

F, I = np.float32, np.int32; fp, ip, bp = C.POINTER(C.c_float), C.POINTER(C.c_int32), C.POINTER(C.c_uint8); NL, C3 = 6, 18
W_, DK, DD, H_ = 3.2, 5.375, 6.86, 2.52; WIN = (1.577, 2.756, .298, 2.109, -.2); SPAN = (-66.99, 79.26, -53.7, 41.85)            # plan.js; outlook.js (SPAN as LAID has it lie)
VH = .08; VO = (-.04, .03, -.12); VN = (42, 32, 89)
quick = 'quick' in sys.argv


class Room(C.Structure):
    _fields_ = [('room', C.c_void_p), ('wash', C.c_void_p), ('ntri', C.c_int), ('leaf', C.c_void_p * 2), ('leafAt', C.c_int * 2), ('tri', fp), ('alb', fp), ('nor', fp), ('two', bp), ('kind', ip), ('ref', ip), ('ch', fp), ('chAt', ip), ('win', C.c_float * 5), ('glass', C.c_float), ('sky', fp * 3), ('sw', C.c_int), ('sh', C.c_int),
                ('sa0', C.c_float), ('sa1', C.c_float), ('se0', C.c_float), ('se1', C.c_float), ('nem', C.c_int), ('em', fp), ('emN', fp), ('emL', fp), ('emA', fp), ('emLay', ip), ('nbulb', C.c_int), ('bulb', fp), ('bulbL', C.c_float), ('vo', C.c_float * 3), ('vh', C.c_float), ('vx', C.c_int), ('vy', C.c_int), ('vz', C.c_int), ('most', C.c_float * 6)]


subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/studio-light.so', os.path.join(HERE, 'light.c'), '-lm']); lib = C.CDLL('/tmp/studio-light.so'); lib.plant.restype = C.c_void_p; lib.plant.argtypes = [fp, C.c_int]
keep = []
def f(a): a = np.ascontiguousarray(a, F); keep.append(a); return a.ctypes.data_as(fp)
def i(a): a = np.ascontiguousarray(a, I); keep.append(a); return a.ctypes.data_as(ip)
t00 = time.time(); say = lambda *a: print(f'{time.time() - t00:6.1f} s', *a, flush=True)

# ── the room: what stands in the light's way, what shines ──────────────────────────────────────────────────────────────────
def bedtop():
    """the top of the fitted sheet with every crease of it (../../world/crease.webp), as fine as they are: its light is kept like a floor's, on points 4 mm apart,
    each looking the way the cloth does there"""
    from scipy.interpolate import CloughTocher2DInterpolator
    s = next(q for q in sheets if q['name'] == 'sheet'); mine = np.arange(len(s['P'])); mine = mine[flat(mine, s, 3)]; p = s['P'][mine]; x0, x1, z0, z1 = CREASE; w, h = [int(round(v / FINE)) + 1 for v in (x1 - x0, z1 - z0)]; xx, zz = np.meshgrid(np.linspace(x0, x1, w), np.linspace(z0, z1, h))
    # the slopes back into heights; in the picture are the creases less 0.85 of what is broad in them, which is in the sheet's own points (../cloth/pack.py): taken out of those and put back whole
    c = cv2.imread(os.path.join(HERE, '..', '..', 'world', 'crease.webp'))[..., ::-1].astype(float) / 127.5 - 1; gx, gz = -c[..., 0] / c[..., 2], c[..., 1] / c[..., 2]; H, W = gx.shape; r = (PIC[1] - PIC[0]) / W; fx, fz = np.meshgrid(np.fft.fftfreq(W, r) * 2 * np.pi, np.fft.fftfreq(H, r) * 2 * np.pi); k = fx ** 2 + fz ** 2; k0 = np.where(k > 0, k, 1)
    full = (-1j * fx * np.fft.fft2(gx) - 1j * fz * np.fft.fft2(gz)) / k0 * (k > 0); g = np.exp(-k * .0075 ** 2 / 2); full = full / (1 - .85 * g); at_ = lambda F_, x, z: cv2.remap(np.real(np.fft.ifft2(F_)).astype(F), ((x - PIC[0]) / r - .5).astype(F).reshape(-1, 1) if x.ndim == 1 else ((x - PIC[0]) / r - .5).astype(F), ((z - PIC[2]) / r - .5).astype(F).reshape(-1, 1) if z.ndim == 1 else ((z - PIC[2]) / r - .5).astype(F), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    y = CloughTocher2DInterpolator(p[:, [0, 2]], p[:, 1] - at_(full * g, p[:, 0], p[:, 2])[:, 0])(xx, zz) + at_(full, xx, zz); e = p[flat(mine, s)]; lo, hi = e.min(0) - .002, e.max(0) + .002
    ok = np.isfinite(y) & (xx > lo[0]) & (xx < hi[0]) & (zz > lo[2]) & (zz < hi[2]); y = np.where(ok, y, TOP); gy, gx = np.gradient(y, (z1 - z0) / (h - 1), (x1 - x0) / (w - 1)); N = np.stack([-gx, np.ones_like(gx), -gy], -1); N /= np.linalg.norm(N, axis=2, keepdims=True); P = np.stack([xx, y, zz], -1)
    a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]; q = ok[:-1, :-1] & ok[:-1, 1:] & ok[1:, 1:] & ok[1:, :-1]; return P, N, ok, np.concatenate([np.stack([a, d, b], 2)[q], np.stack([b, d, c], 2)[q]]).astype(F)


raw = open(os.path.join(HERE, '..', '..', 'world', 'cloth.bin'), 'rb').read(); TOP = .532; cloth_ = json.loads(raw[8:8 + int.from_bytes(raw[4:8], 'little')]); PIC, CREASE, CORNER, FINE = cloth_['crease'], cloth_['top'], cloth_['corner'], .008 if quick else .004


def flat(k, s, more=0):
    """which of the fitted sheet's points (by number) lie on its top, short of where it goes over the edges (`more`: that many rows farther out as well)"""
    i, j = k % (s['nu'] + 1), k // (s['nu'] + 1); a, b = CORNER[0] - more, CORNER[1] - more; return (i >= a) & (i <= s['nu'] - a) & (j >= b) & (j <= s['nv'] - b)


tri, alb, tag, sheets = room(); n0 = len(tri); topP, topN, topOk, topT = bedtop(); rough = np.zeros(n0, bool)
for s in sheets:
    if s['name'] == 'sheet': r = slice(s['first'], s['first'] + s['count']); rough[r] = flat(s['I'].astype(np.int64), s).all(1); blue = alb[s['first']]
tri = np.concatenate([np.where(rough[:, None, None], 0, tri), topT]); alb = np.concatenate([alb, np.broadcast_to(blue, (len(topT), 3))]); tag = np.concatenate([tag, np.zeros(len(topT), np.uint8)]); lamp, washing, two = tag & 15, (tag & 16) > 0, (tag & 32) > 0; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); A = np.linalg.norm(n, axis=1); nor = n / np.maximum(A, 1e-12)[:, None]; A = A / 2
leaf = [np.flatnonzero((tag & k > 0) & (A > 1e-10)) for k in (64, 128)]; solid = np.flatnonzero((lamp == 0) & ~washing & (tag < 64) & (A > 1e-10)); wash = np.flatnonzero(washing & (A > 1e-10)); shine = np.flatnonzero((lamp > 0) & (lamp != 2) & (A > 1e-10)); screens = lamp == 5
solid = np.concatenate([solid, np.flatnonzero(screens & (tag < 64) & (A > 1e-10))])          # (a screen is in the way as well)
R = Room(); R.room = lib.plant(f(tri[solid]), len(solid)); o = len(solid); solid = np.concatenate([solid, *leaf]); R.leaf[:] = [lib.plant(f(tri[k]), len(k)) for k in leaf]; R.leafAt[:] = [o, o + len(leaf[0])]          # (what stands so by day, what at night: the table's leaf, the door)
R.wash = lib.plant(f(tri[wash]), len(wash)); R.ntri = len(solid); T, al = tri[solid], np.clip(alb[solid], .004, .9).astype(F)
R.tri, R.alb, R.nor = f(T), f(al), f(nor[solid]); two8 = two[solid].astype(np.uint8); keep.append(two8); R.two = two8.ctypes.data_as(bp)
R.win[:] = WIN; R.glass = .86
BURN = burn(); PARTS = BURN['sang']['parts']; MUCH = BURN['chieu']['out'][1]


def outside(h):
    """what stands outside, as light. In the morning: how bright each part of it was, solved from the photographs (lit.js: BURN, `parts`: a telephone draws the sky as dark as the
    land), the parts going over into one another. Towards evening his picture, the sky two or three times as bright as it is there; at night the picture"""
    step = lambda lo, hi, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - lo) / (hi - lo), 0, 1)); H, W = 392, 600; e = SPAN[3] - (np.arange(H) + .5) / H * (SPAN[3] - SPAN[2]); a = SPAN[0] + (np.arange(W) + .5) / W * (SPAN[1] - SPAN[0])
    if h == 'sang':
        low, high = step(0, 1.6, e), step(11, 19, e); q = [np.ones(W), *(step(c - 4, c + 4, a) for c in (-45, -22, 0, 22, 45)), np.zeros(W)]; w = np.stack([q[i] - q[i + 1] for i in range(6)])
        return sum(((row[:, None] * (np.array(of) @ w)[None])[..., None] * np.array(hue)) for row, of, hue in zip((1 - low, low - high, high), PARTS['of'], PARTS['hue']))
    p = cv2.imread(os.path.join(HERE, '..', '..', 'world', f'view-{h}.webp')).astype(F)[..., ::-1] / 255; l = np.where(p <= .04045, p / 12.92, ((p + .055) / 1.055) ** 2.4)
    if h == 'toi': return cv2.GaussianBlur(l, (0, 0), 96)                                      # (a town's small lights, spread over six degrees: a few rays find them all)
    l = cv2.resize(l * (1 + 2.2 * np.clip((l.min(2, keepdims=True) - .72) / .28, 0, 1)), (W, H), interpolation=cv2.INTER_AREA); Y = (l @ np.array([.3, .5, .2], F))[..., None]; right = np.clip((a - 30) / 30, 0, 1)[None]; up = step(.6, 2.2, e)[:, None]; m = MUCH           # (what the camera burnt out was brighter than it says)
    return (Y + (l - Y) * .6) * (up * (np.interp(e, [4, 20, 36], m[:3])[:, None] * (1 - right) + m[3] * right) + (1 - up) * (m[4] * (1 - right) + m[5] * right))[..., None]


for k, h in enumerate(('sang', 'chieu', 'toi')): R.sky[k] = f(cv2.resize(outside(h).astype(F), (252, 164), interpolation=cv2.INTER_AREA)); R.sw, R.sh = 252, 164
R.sa0, R.sa1, R.se0, R.se1 = SPAN
layer = np.array([0, 2, 0, 3, 4, 5]); L_ = np.array([0, 5.0, 0, 1.0, 1.0, .55]); E_ = alb[shine] * L_[lamp[shine], None]                                                # (a lamp's own colour is how strongly it shines beside its other parts: export.mjs)
E_[(lamp[shine] == 1) & (nor[shine][:, 1] > .25)] *= .3                                        # (the head of a tube of glass, behind its bulb, is much the darker)
R.nem = len(shine); R.em, R.emN, R.emL, R.emA, R.emLay = f(tri[shine]), f(nor[shine]), f(E_), f(A[shine]), i(layer[lamp[shine]])
c = tri[lamp == 2].mean(1); g = []                                                             # the six bulbs, each in its tube of glass but one
for q in c:
    k = next((k for k in g if np.hypot(q[0] - k[0][0], q[2] - k[0][2]) < .08), None)
    if k: k.append(q)
    else: g.append([q])
tube = tri[lamp == 1].reshape(-1, 3); bulbs = []
for k in g: m = np.mean(k, 0); d = np.hypot(tube[:, 0] - m[0], tube[:, 2] - m[2]) < .06; bulbs.append([*m, .0445 if d.any() else 0., tube[d, 1].min() if d.any() else 0.])
R.nbulb, R.bulb, R.bulbL = len(bulbs), f(np.array(bulbs)), .0045 * 25; say(len(solid), 'triangles in the way,', len(wash), 'of washing,', len(shine), 'shine; bulbs', np.round(bulbs, 3).tolist())

# ── the charts, cut down to what can be seen from where one may stand ───────────────────────────────────────────────────
Ch = charts(tri[:n0], tag[:n0], sheets); of = np.full(len(tri), -1, I)
for k, q in enumerate(Ch): of[q['tris']] = k
rng = np.random.default_rng(1); m = 6_000_000 if quick else 24_000_000; lo = np.stack([np.full(len(Ch), np.inf)] * 2, 1); hi = -lo.copy(); seen = np.zeros(len(Ch), np.int64)
for part in range(m // 2_000_000):
    k = 2_000_000; e = np.stack([rng.uniform(.2, 3., k), rng.uniform(1.0, 1.75, k), rng.uniform(.22, 6.25, k)], 1); bad = (e[:, 2] > DK - .1) & (e[:, 0] < 2.3); e[bad, 0] = rng.uniform(2.3, 3., bad.sum()); d = rng.normal(size=(k, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
    ids, at = np.empty(k, I), np.empty((k, 3), F); lib.look(C.byref(R), f(e), f(d), k, ids.ctypes.data_as(ip), at.ctypes.data_as(fp)); keep[-2:] = []; h = ids >= 0; cid = of[solid[ids[h]]]; at = at[h][cid >= 0]; cid = cid[cid >= 0]; U, V = np.stack([q['u'] for q in Ch])[cid], np.stack([q['v'] for q in Ch])[cid]; a = np.stack([(at * U).sum(1), (at * V).sum(1)], 1)
    for ax in (0, 1): np.minimum.at(lo[:, ax], cid, a[:, ax]); np.maximum.at(hi[:, ax], cid, a[:, ax])
    seen += np.bincount(cid, minlength=len(Ch))
kept = []
for k, q in enumerate(Ch):
    if seen[k] < (4 if quick else 14): continue
    q['lo'], q['hi'] = np.maximum(q['lo'], lo[k] - .03), np.minimum(q['hi'], hi[k] + .03); q['area'] = min(q['area'], float(np.prod(q['hi'] - q['lo'])))
    if min(q['hi'] - q['lo']) < .015: continue
    kept.append(q)
name = os.path.join(B, 'light.npz'); bed, again = 'bed' in sys.argv, 'straight' in sys.argv; old = np.load(name) if bed or again else None
if old is not None:                                                                                            # (the same pieces as before, to a hair)
    assert len(kept) == len(old['ch']) - 1 and all(q['n'] @ c[9:12] > .9999 and abs(q['d'] - c[12]) < .001 for q, c in zip(kept, old['ch'])), 'more than the bed has changed: a whole run is needed'
    for q, c in zip(kept, old['ch']): q['lo'] = np.array([c[:3] @ c[3:6], c[:3] @ c[6:9]]); q['hi'] = q['lo'] + c[13:15] * (c[17:19] - 1)
top = dict(n=np.array([0., 1, 0]), d=TOP, u=np.array([1., 0, 0]), v=np.array([0., 0, 1]), lo=np.array([CREASE[0], CREASE[2]]), hi=np.array([CREASE[1], CREASE[3]]), area=1., tris=np.arange(n0, len(tri)), size=topP.shape[1::-1])
Ch = kept + [top]; HT = lay(Ch, 1024, 1.9 if quick else 1.); assert (top['w'], top['h']) == topP.shape[1::-1], (top['w'], top['h'], topP.shape); say(len(Ch), 'charts seen, picture 1024 ×', HT, '·', sum(q['w'] * q['h'] for q in Ch), 'texels')

# ── the points: the charts' texels, the cloth's points (its two faces side by side), the air's ──────────────────────────────────────
P, N, at = [], [], []; o = 0
for q in Ch:
    jj, ii = np.mgrid[0:q['h'], 0:q['w']]; q['o'] = q['u'] * q['lo'][0] + q['v'] * q['lo'][1] + q['n'] * q['d']; p = q['o'] + q['u'] * (ii[..., None] * q['s'][0]) + q['v'] * (jj[..., None] * q['s'][1]) + q['n'] * .0012
    if q is top: P.append((topP + topN * .0012).reshape(-1, 3)); N.append(topN.reshape(-1, 3))
    else: P.append(p.reshape(-1, 3)); N.append(np.broadcast_to(q['n'], (p.shape[0] * p.shape[1], 3)))
    at.append((o, q['w'], q['h'])); o += q['w'] * q['h']
NT = o; Sh = {}
for s in sheets:
    if s['name'] in Sh: continue
    q = np.linalg.norm(s['Q'], axis=1, keepdims=True); nn = np.where(q > .5, s['Q'] / np.maximum(q, 1e-6), [0, 1., 0]); Sh[s['name']] = dict(at=o, n=len(nn), nu=s['nu'], nv=s['nv'], ok=q[:, 0] > .5); P.append(np.stack([s['P'] + nn * .003, s['P'] - nn * .003], 1).reshape(-1, 3)); N.append(np.stack([nn, -nn], 1).reshape(-1, 3)); o += 2 * len(nn)
P, N = np.concatenate(P).astype(F), np.concatenate(N).astype(F)
kind, ref = np.zeros(len(tri), I), np.zeros((len(tri), 3), I)
for k, q in enumerate(Ch): kind[q['tris']] = 1; ref[q['tris'], 0] = k
for s in sheets: r = slice(s['first'], s['first'] + s['count']); kind[r] = 2; ref[r] = s['I'].astype(np.int64) * 2 + Sh[s['name']]['at']
R.kind, R.ref = i(kind[solid]), i(ref[solid]); R.ch, R.chAt = f(np.array([[*q['o'], *q['u'], *q['v'], *q['s']] for q in Ch])), i(np.array(at))
R.vo[:] = VO; R.vh = VH; R.vx, R.vy, R.vz = VN; kk, jj, ii = np.mgrid[0:VN[2], 0:VN[1], 0:VN[0]]; PV = np.stack([VO[0] + ii * VH, VO[1] + jj * VH, VO[2] + kk * VH], -1).reshape(-1, 3).astype(F); NV = len(PV); say(len(P), 'points on surfaces,', NV, 'in the air')

# ── straight light, then the light handed on ─────────────────────────────────────────────────────────────────────────────────────
per = i(np.array([0, 0, 24, 24, 12, 12]) if quick else np.array([0, 0, 200, 80, 56, 24])); nw, nb = (6, 2) if quick else (16, 6)
D, DV = np.empty((len(P), C3), F), np.empty((NV, C3 * 4), F); ptr = lambda a: a.ctypes.data_as(fp)
t0 = at[-1][0]
if bed: assert old['at'].tolist() == [list(q) for q in at] and len(old['D']) == len(P); D[:], DV[:] = old['D'], old['DV']
for q, r, m in () if bed else ((0, slice(0, t0), nw), (1, slice(t0, NT), 7 if quick else 16), (2, slice(NT, len(P)), 7 if quick else 18)): lib.direct(C.byref(R), f(P[r]), f(N[r]), len(P[r]), m, nb, per, 11 + q, D[r].ctypes.data_as(fp))         # (cloth stands on edge to the window, and is looked at closely: more rays)
if bed: lib.direct(C.byref(R), f(P[t0:NT]), f(N[t0:NT]), NT - t0, 16, nb, per, 12, D[t0:NT].ctypes.data_as(fp))
else: lib.directVol(C.byref(R), f(PV), NV, nw, max(2, nb // 2), per, 12, ptr(DV))
if not bed:                                                                                                       # (the gap of the door lies close to the walls it lights: asked for that light alone many times more)
    q = np.flatnonzero((P[:, 2] > 4.9) & (np.arange(len(P)) < NT)); more = i(np.array([0, 0, 1, 1, 40 if quick else 500, 1])); e = np.empty((len(q), C3), F); lib.direct(C.byref(R), f(P[q]), f(N[q]), len(q), 1, 1, more, 29, ptr(e)); D[q, 12:15] = e[:, 12:15]
    if any('den-may' in BURN[h]['lamps'] for h in HOURS):                          # (the ceiling over the lamp of woven shades: through the cane each point sees another bit of glass, which leaves clouds; asked many times more)
        q = np.flatnonzero((N[:, 1] < -.99) & (P[:, 1] > H_ - .03) & (np.arange(len(P)) < NT)); more = i(np.array([0, 0, 60 if quick else 1500, 1, 1, 1])); e = np.empty((len(q), C3), F); lib.direct(C.byref(R), f(P[q]), f(N[q]), len(q), 1, 4 if quick else 60, more, 31, ptr(e)); D[q, 6:9] = e[:, 6:9]; say(len(q), 'points of the ceiling')
say('straight light')
fl = [k for k, q in enumerate(Ch) if q['n'][1] > .99 and abs(q['d']) < .01][0]; o, w, h = at[fl]; R.most[:] = [float(v) for v in D[o:o + w * h].reshape(-1, NL, 3).mean((0, 2)) * 14]


def fill(E, bad):
    """points that lie inside things, or under them, take their neighbours' light"""
    for q, (o, w, h) in zip(Ch, at):
        e = E[o:o + w * h].reshape(h, w, C3); b = bad[o:o + w * h].reshape(h, w); b = (b < 0) | (b > .45)
        if not b.any(): continue
        if b.all(): continue
        a = np.where(b[..., None], 0, e); k = (~b).astype(F); k0 = k.copy()
        for _ in range(48):
            if (k > 0).all(): break
            s = cv2.GaussianBlur(np.dstack([a[..., c:c + 3] for c in range(0, C3, 3)]).astype(F) * (k > 0)[..., None], (3, 3), 0) if False else np.stack([cv2.blur((a[..., c] * (k > 0)).astype(F), (3, 3)) for c in range(C3)], -1); z = cv2.blur((k > 0).astype(F), (3, 3)); new = (k == 0) & (z > 1e-6); a[new] = s[new] / z[new][:, None]; k[new] = 1
        E[o:o + w * h] = np.where((k0 > 0)[..., None], e, a).reshape(-1, C3)


def fillV(A, bad):
    from scipy import ndimage as nd
    g = A.reshape(VN[2], VN[1], VN[0], -1).copy(); ok = (bad <= .3).reshape(g.shape[:3]); w = ok.astype(F); g[~ok] = 0
    for _ in range(10):
        if (w > 0).all(): break
        z = nd.uniform_filter(w, 3, mode='constant'); s = np.stack([nd.uniform_filter(g[..., c] * w, 3, mode='constant') for c in range(g.shape[-1])], -1); new = (w == 0) & (z > 1e-6); g[new] = s[new] / z[new][:, None]; w[new] = 1
    return g.reshape(-1, g.shape[-1])


G, GV = np.zeros_like(D), np.zeros_like(DV); bad, badV = np.zeros(len(P), F), np.zeros(NV, F); rounds = [] if bed or again else [24, 32, 48, 160] if quick else [32, 48, 64, 96, 128, 640]
if again: G[:], GV[:], bad[:], badV[:] = old['G'], old['GV'], old['bad'], old['badV']
if bed:
    G[:], GV[:], bad[:], badV[:] = old['G'], old['GV'], old['bad'], old['badV']; E, AV = D + G, fillV(DV + GV, badV); fill(E, bad); r = slice(t0, NT); lib.gather(C.byref(R), ptr(E), ptr(AV), f(P[r]), f(N[r]), NT - t0, 640, 105, G[r].ctypes.data_as(fp), bad[r].ctypes.data_as(fp)); bad[r][~topOk.ravel()] = 1.; say('the bed')
for r, m in enumerate(rounds):
    E, AV = D + G, DV + GV
    if r: fill(E, bad); AV = fillV(AV, badV)
    lib.gather(C.byref(R), ptr(E), ptr(AV), f(P), f(N), len(P), m, 100 + r, ptr(G), ptr(bad)); bad[t0:NT][~topOk.ravel()] = 1.; lib.gatherVol(C.byref(R), ptr(E), ptr(AV), f(PV), NV, max(m // 2, 48), 200 + r, ptr(GV), ptr(badV)); keep[-3:] = []
    fl = [k for k, q in enumerate(Ch) if q['n'][1] > .99 and abs(q['d']) < .01][0]; o, w, h = at[fl]; say('round', r, m, 'rays · floor', (D + G)[o:o + w * h].reshape(-1, NL, 3).mean((0, 2)).round(4).tolist())
# ── every other thing's points: what comes to each, straight and handed on (the page has the air's light for them, on a grid of eight centimetres; what each point gets beside that: pack.py) ──
Th = room.things; Pt = (Th['P'] + Th['N'] * .002).astype(F); Nt = np.ascontiguousarray(Th['N'], F); TD, TG, badT = np.empty((len(Pt), C3), F), np.empty((len(Pt), C3), F), np.empty(len(Pt), F)
if bed: TD[:], TG[:], badT[:] = old['TD'], old['TG'], old['badT']
else:
    lib.direct(C.byref(R), f(Pt), f(Nt), len(Pt), 6 if quick else 14, max(2, nb // 2), per, 41, ptr(TD)); E, AV = D + G, DV + GV; fill(E, bad); AV = fillV(AV, badV)
    if again: TG[:], badT[:] = old['TG'], old['badT']
    else: lib.gather(C.byref(R), ptr(E), ptr(AV), f(Pt), f(Nt), len(Pt), 64 if quick else 256, 301, ptr(TG), ptr(badT))
    keep[-4:] = []; say(len(Pt), 'points of', len(Th['names']), 'other things')
np.savez(name, TD=TD, TG=TG, badT=badT, D=D, G=G, bad=bad, DV=DV, GV=GV, badV=badV, NT=NT, at=np.array(at), ch=np.array([[*q['o'], *q['u'], *q['v'], *q['n'], q['d'], *q['s'], q['x'], q['y'], q['w'], q['h']] for q in Ch]), H=HT, names=np.array(list(Sh)), sh=np.array([[s['at'], s['n'], s['nu'], s['nv']] for s in Sh.values()]), ok=np.concatenate([s['ok'] for s in Sh.values()])); say('done')
