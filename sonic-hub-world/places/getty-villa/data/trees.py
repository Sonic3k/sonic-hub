"""Trees grown before they are painted: a trunk, limbs that reach for the air they can have (space colonization: Runions, Lane, Prusinkiewicz 2007), leaves at the ends of the twigs, each as light as the sky over it lets it be.
What each kind looks like, by his pictures of 23/8/2015: the tall pines behind the east walk with their foliage in clouds and their trunks bare (0577, 0645), the one before the west walk like a cone (0580), gums with hanging sprays,
their limbs open to the sky (0617), sycamores with pale limbs, half their leaves brown (0631, 0641), a tall thin one almost bare (0639)."""
import numpy as np, math, cv2; from scipy.spatial import cKDTree; from PIL import Image
C3 = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def egg(r, n, c, R, top=.0):
    """points in an egg about c, more of them near its skin; top: how much of its lower half is left out"""
    d = r.normal(0, 1, (n * 3, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d = d[d[:, 1] > -1 + top * 1.2][:n]; return np.array(c) + d * np.array(R) * (r.random(len(d)) ** (1 / 2.6))[:, None]
def grow(r, trunk, A, step, reach, kill, up=.0, wob=.12, most=260, par=None):
    """nodes (x, y, z) and each one's parent: the trunk's (one after the other, or as par says: several stems out of one foot), then what grows towards the points A"""
    P = [list(p) for p in trunk]; par = [i - 1 for i in range(len(P))] if par is None else list(par); A = A.copy()
    for _ in range(most):
        if not len(A): break
        T = cKDTree(P); d, i = T.query(A); near = d < reach
        if not near.any(): j = int(np.argmin(d)); near[j] = True
        V = A[near] - np.array(P)[i[near]]; V /= np.maximum(np.linalg.norm(V, axis=1), 1e-9)[:, None]; I = i[near]; S = np.zeros((len(P), 3)); np.add.at(S, I, V); k = np.unique(I); D = S[k]; D /= np.maximum(np.linalg.norm(D, axis=1), 1e-9)[:, None]; D = D + r.normal(0, wob, D.shape) + [0, up, 0]; D /= np.linalg.norm(D, axis=1)[:, None]; N = np.array(P)[k] + D * step
        e, _ = T.query(N); ok = e > step * .45
        if not ok.any(): break
        for a, p in zip(k[ok], N[ok]): P.append(list(p)); par.append(int(a))
        d, _ = cKDTree(P).query(A); A = A[d > kill]
    return np.array(P), np.array(par)
def thick(P, par, root, tip, e=2.35):
    """each node's radius: a limb is as thick as the twigs it feeds"""
    n = len(P); w = np.zeros(n); kids = np.zeros(n, int); [kids.__setitem__(p, kids[p] + 1) for p in par if p >= 0]
    for i in range(n - 1, 0, -1):
        if w[i] == 0: w[i] = 1.
        w[par[i]] += w[i]
    w = np.maximum(w, 1) ** (1 / e); w = w / w.max() * root; return np.maximum(w, tip)
def open_sky(L, k, cell=.022):
    """how much of the sky each leaf sees: what stands over it, straight up and to eight sides at 45 degrees"""
    lo = L.min(0) - cell; G = np.floor((L - lo) / cell).astype(int); n = G.max(0) + 3; D = np.zeros(n, np.float32); np.add.at(D, tuple(G.T), 1.); D *= k; o = np.zeros(len(L)); W = 0.
    for dx, dz, w in ((0, 0, 1.6), (1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, .7), (-1, 1, .7), (1, -1, .7), (-1, -1, .7)):
        acc = np.zeros_like(D); q = np.zeros((n[0], n[2]), np.float32)
        for y in range(n[1] - 2, -1, -1):
            q = q + D[:, y + 1]; q = np.roll(np.roll(q, -dx, 0), -dz, 1); acc[:, y] = q + .5 * D[:, y]
        o += w * np.exp(-acc[tuple(G.T)]); W += w
    return o / W
def sunlit(L, k, d, cell=.022):
    """how much of the sun gets through to each leaf, whose way to it is d"""
    d = np.array(d, float); d /= np.linalg.norm(d); u = np.cross(d, (.1, .2, 1.)); u /= np.linalg.norm(u); v = np.cross(d, u); G = np.floor(np.stack([L @ u, L @ v, L @ d], 1) / cell); G = (G - G.min(0)).astype(int); D = np.zeros(G.max(0) + 2, np.float32); np.add.at(D, tuple(G.T), 1.); D *= k; A = np.cumsum(D[:, :, ::-1], 2)[:, :, ::-1] - .5 * D; return np.exp(-A[tuple(G.T)])
LIT = [open_sky]                                                                               # how the leaves are lit: under a grey deck as here, or as another place sets it (sunlit)
def lit(L, k, *a): return LIT[0](L, k, *a)
STAR = [(t, w) for t, w in ((0, 1.), (.6, .48), (1.15, .95), (1.85, .42), (2.6, .66), (3.68, .66), (4.43, .42), (5.13, .95), (5.68, .48))]
def paint(P, par, rad, L, S, light, look, W, H, k=2, seed=1):
    """all of it on one sheet, the farthest first. L: leaves (x, y, z), S: their size (of the height), light: 0…1; look: how a leaf is drawn, three greens from shade to sky, the share of brown ones, the bark"""
    r = np.random.default_rng(seed); im = np.zeros((H * k, W * k, 4), np.uint8); F = (H - 6) * k; X = lambda x: W * k / 2 + x * F; Y = lambda y: H * k - 3 * k - y * F; n = len(L); B = C3(look['bark']); pal = np.array([C3(c) for c in look['col']]); q = np.interp(light, [0, .45, 1], [0, 1, 2]); a = np.clip(q.astype(int), 0, 1); f = (q - a)[:, None]; C = pal[a] * (1 - f) + pal[a + 1] * f
    dry = r.random(n) < look.get('dry', 0)
    if dry.any(): pd = np.array([C3(c) for c in look['brown']]); u = r.random(dry.sum())[:, None]; b = pd[0] * (1 - u) + pd[1] * u; C[dry] = b * (.42 + .72 * light[dry][:, None])
    C = np.clip(C * (1 + r.normal(0, look.get('mix', .10), (n, 1))) * (1 + r.normal(0, .035, (n, 3))), 0, 255); T = cKDTree(L); seen = light[T.query(P, k=6)[1]].mean(1); wl = look.get('wood', .30) + .75 * seen; jobs = [(float(L[i, 2]), 0, i) for i in range(n)] + [(float(max(P[i, 2], P[par[i], 2]) - (.006 if rad[i] < .004 else 0)), 1, i) for i in range(1, len(P)) if par[i] >= 0]; jobs.sort(); D2 = np.zeros((len(P), 2)); q_ = np.arange(1, len(P)); D2[1:] = (P[1:, :2] - P[par[1:], :2]) * [1, -1]; D2[0] = (0, -1); D2 /= np.maximum(np.linalg.norm(D2, axis=1), 1e-9)[:, None]; nor = np.stack([-D2[:, 1], D2[:, 0]], 1); nor[nor[:, 0] < 0] *= -1; thickest = np.full(len(P), -1); [thickest.__setitem__(par[i], i) for i in range(1, len(P)) if thickest[par[i]] < 0 or rad[i] > rad[thickest[par[i]]]]; e0 = r.random(n) * 6.283; sq = .38 + .62 * r.random(n); kind = look['leaf']; sh = 4; Z = 1 << sh
    for z, t, i in jobs:
        if t:
            p = par[i]; w = (rad[i] + rad[p]) * F; c = np.clip(B * wl[i] * (.95 + .10 * r.random()), 0, 255); a, b = (X(P[p, 0]), Y(P[p, 1])), (X(P[i, 0]), Y(P[i, 1]))
            if w < 3: cv2.line(im, (int(a[0] * Z), int(a[1] * Z)), (int(b[0] * Z), int(b[1] * Z)), (*[int(v) for v in c], 255), max(1, int(round(w))), cv2.LINE_AA, sh); continue
            ra, rb = min(rad[p], rad[i] * 1.6) * F, rad[i] * F; na, nb = nor[p] if thickest[p] == i else nor[i], nor[i]          # (strips along it, light to the left, each ending where the next piece begins)
            for u, v, g in ((-1., -.35, 1.08), (-.40, .30, .92), (.25, 1., .70)): cv2.fillPoly(im, [(np.array([(a[0] + na[0] * ra * u, a[1] + na[1] * ra * u), (a[0] + na[0] * ra * v, a[1] + na[1] * ra * v), (b[0] + nb[0] * rb * v, b[1] + nb[1] * rb * v), (b[0] + nb[0] * rb * u, b[1] + nb[1] * rb * u)]) * Z).astype(np.int32)], (*[int(q_) for q_ in np.clip(c * g, 0, 255)], 255), cv2.LINE_AA, sh)
            continue
        x, y, s = X(L[i, 0]), Y(L[i, 1]), S[i] * F; c = (*[int(v) for v in C[i]], 255)
        if kind == 'tuft':
            for g in -math.pi / 2 + r.normal(0, 1.15, 5): m = s * (.6 + .5 * r.random()); cv2.line(im, (int(x * Z), int(y * Z)), (int((x + m * math.cos(g)) * Z), int((y + m * math.sin(g)) * Z)), c, max(1, int(.9 * k)), cv2.LINE_AA, sh)
        else:
            e = e0[i]
            if kind == 'star': Q = np.array([(s * w * math.cos(g), s * w * math.sin(g) * sq[i]) for g, w in STAR])
            elif kind == 'up': e = -math.pi / 2 + r.normal(0, .30); Q = np.array([(0, 0), (s * .5, s * .16), (s * 1.5, 0), (s * .5, -s * .16)])
            elif kind == 'hang': e = math.pi / 2 + r.normal(0, .38); Q = np.array([(0, 0), (s * .45, s * .13), (s * 1.6, 0), (s * .45, -s * .13)])
            else: Q = np.array([(-s, 0), (-s * .3, s * .52 * sq[i]), (s * .5, s * .40 * sq[i]), (s, 0), (s * .5, -s * .40 * sq[i]), (-s * .3, -s * .52 * sq[i])])
            co, si = math.cos(e), math.sin(e); Q = np.stack([x + co * Q[:, 0] - si * Q[:, 1], y + si * Q[:, 0] + co * Q[:, 1]], 1); cv2.fillPoly(im, [(Q * Z).astype(np.int32)], c, cv2.LINE_AA, sh)
    a = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); A = a[..., 3:]; a[..., :3] = np.where(A > 1, a[..., :3] * 255 / np.maximum(A, 1), 0); a[..., 3] = np.clip((a[..., 3] - 30) * 1.45, 0, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def bole(r, top, n=26, bend=.012):
    y = np.linspace(0, top, n); a, b = r.random() * 6.3, r.random() * 6.3; return np.stack([bend * np.sin(a + y * 5.5) - bend * math.sin(a), y, bend * np.sin(b + y * 4.7) - bend * math.sin(b)], 1)
def uneven(r, k=.22):
    """a crown is no turned shape: how far out it reaches differs by the side and the height"""
    a, b, c, d = r.random(4) * 6.3; return lambda az, q: 1 + k * np.sin(2 * az + a) * np.sin(5.2 * q + b) + .7 * k * np.sin(3 * az + c + 7 * q) * np.sin(9 * q + d)
def clouds(r, low, wide, n, size, flat, golden=2.39996):
    """where a pine carries its needles: clouds at the ends of its limbs, one over the other round the trunk; wide(q): how far out at each height of the crown"""
    O = []; u = uneven(r, .30); W = max(wide(t) for t in (.2, .4, .6, .8))
    for i in range(n):
        q = min(1, max(.02, (i + .5) / n + r.normal(0, .02))); a = i * golden + r.normal(0, .35); d = wide(q) * (.50 + .55 * r.random()) * u(a, q); s = size * (.62 + .75 * r.random()) * (.8 + .4 * wide(q) / W)
        if r.random() < .10: continue
        O.append(((d * math.cos(a), low + (1 - low - s * flat - .025) * q, d * math.sin(a)), (s, s * flat, s)))
    return O
def pine(seed, tall=True, W=240, H=512, look=None, full=1.):
    r = np.random.default_rng(seed); low = .33 if tall else .12; wide = (lambda q: .172 * math.sin(math.pi * min(1, .30 + .60 * q)) ** .7) if tall else (lambda q: .225 * (1 - q) ** .60 * min(1, .55 + 2.2 * q) + .02)
    O = clouds(r, low, wide, int((30 if tall else 46) * full), (.052 if tall else .046) * full ** .35, .66); A = np.concatenate([egg(r, int(70 * (R[0] / .05) ** 2), c, R, top=.45) for c, R in O]); T = bole(r, .97); P, par = grow(r, T, A[r.random(len(A)) < .45], .012, .30, .018, up=.10); L = np.concatenate([A + r.normal(0, s_, A.shape) for s_ in (.004, .006, .008, .010, .010, .012)]); L = L[(L[:, 1] < .985)]
    return paint(P, par, thick(P, par, .0115 if tall else .0115, .0009), L, np.full(len(L), .0092), lit(L, .085), look or PINE, W, H, seed=seed)
def gum(seed, W=336, H=512, look=None):
    """a blue gum: limbs that part high and lean out, sprays hanging at their ends, sky between"""
    r = np.random.default_rng(seed); O = []
    for i in range(44): q = r.random() ** .8; a = i * 2.39996; d = .29 * math.sin(math.pi * (.16 + .70 * q)) ** .8 * (.35 + .75 * r.random()); s = .048 * (.75 + .6 * r.random()); O.append(((d * math.cos(a), .30 + .64 * q, d * math.sin(a)), (s, s * 1.15, s)))
    A = np.concatenate([egg(r, int(46 * (R[0] / .05) ** 2), c, R) for c, R in O]); A = A[A[:, 1] < .965]; P, par = grow(r, bole(r, .40, 14, .02), A[r.random(len(A)) < .6], .013, .40, .020, up=.05, wob=.16); L = np.concatenate([A + r.normal(0, .009, A.shape) - [0, .006, 0] for _ in range(9)])
    return paint(P, par, thick(P, par, .016, .0009), L, np.full(len(L), .0072), lit(L, .050), look or GUM, W, H, seed=seed)
def round_(seed, W=400, H=512, look=None, half=.35, low=.16, n=54, size=.075):
    """a round broad-leaved tree: heads close by one another over the whole crown"""
    r = np.random.default_rng(seed); O = []
    u = uneven(r, .16)
    for i in range(n): q = (i + .5) / n; a = i * 2.39996; e = math.asin(max(-1, min(1, 1.72 * q - .72))); d = half * math.cos(e) * (.66 + .34 * r.random()) * u(a, q); s = size * (.7 + .6 * r.random()); O.append(((d * math.cos(a), low + (1 - low - s) * q ** .9, d * math.sin(a)), (s, s * .72, s)))
    A = np.concatenate([egg(r, int(58 * (R[0] / .07) ** 2), c, R) for c, R in O]); A = A[(A[:, 1] < .975) & (A[:, 1] > low * .7)]; P, par = grow(r, bole(r, low + .10, 10), A[r.random(len(A)) < .4], .016, .5, .026, up=.04); L = np.concatenate([A + r.normal(0, .010, A.shape) for _ in range(15)])
    return paint(P, par, thick(P, par, .019, .0009), L, np.full(len(L), .0046), lit(L, .026), look or OAK, W, H, seed=seed)
def umbrella(seed, W=400, H=512):
    """a stone pine: a bare forked trunk, one wide flat head"""
    r = np.random.default_rng(seed); O = []
    for i in range(46): f = (i + .5) / 46; a = i * 2.39996; d = .34 * math.sqrt(f); s = .070 * (.8 + .4 * r.random()); O.append(((d * math.cos(a), .90 - .30 * f ** 2.2 + .015 * r.normal(), d * math.sin(a)), (s, s * .60, s)))
    A = np.concatenate([egg(r, 66, c, R, top=.55) for c, R in O]); A = A[A[:, 1] < .975]; P, par = grow(r, bole(r, .52, 16), A[r.random(len(A)) < .4], .014, .6, .024, up=.02); L = np.concatenate([A + r.normal(0, .009, A.shape) for _ in range(6)])
    return paint(P, par, thick(P, par, .018, .0009), L, np.full(len(L), .0085), lit(L, .055), STONE, W, H, seed=seed)
def cypress(seed, W=112, H=512):
    r = np.random.default_rng(seed); n = 2600; q = r.random(n) ** .8; a = r.random(n) * 6.283; d = .085 * (1 - q) ** .55 * np.minimum(1, q * 9 + .5) * r.random(n) ** .4; A = np.stack([d * np.cos(a), .02 + .95 * q, d * np.sin(a)], 1); L = np.concatenate([A + r.normal(0, .005, A.shape) for _ in range(3)]); P = bole(r, .9); return paint(P, np.arange(len(P)) - 1, np.full(len(P), .004), L, np.full(len(L), .011), lit(L, .05), CYP, W, H, seed=seed)
def sycamore(seed, W=640, H=960, look=None, half=.33, low=.25, n=2300, m=9, size=.0074, air=.68, fork=.13):
    """a sycamore: its trunk parts low into pale limbs that wander, the leaves in loose layers along them; air: how much of the crown is left empty"""
    r = np.random.default_rng(seed); q = r.random((n * 6, 3)) * [2, 1, 2] - [1, 0, 1]; u = uneven(r, .34); e = np.sin(math.pi * (.10 + .87 * q[:, 1] ** 1.25)) ** .7 * u(np.arctan2(q[:, 2], q[:, 0]), q[:, 1]) * .92; ok = np.hypot(q[:, 0], q[:, 2]) < e; A = q[ok]; A = np.stack([A[:, 0] * half, low + (.965 - low) * A[:, 1], A[:, 2] * half], 1)
    f = r.random((9, 3)) * [24, 34, 24] + [7, 16, 7]; ph = r.random((9, 3)) * 6.3; v = sum(np.sin(A[:, 0] * f[i, 0] + ph[i, 0]) * np.sin(A[:, 1] * f[i, 1] + ph[i, 1]) * np.sin(A[:, 2] * f[i, 2] + ph[i, 2]) for i in range(9)); A = A[v > np.quantile(v, air)][:n]      # (holes where the sky comes through)
    P, par = grow(r, bole(r, fork, 7, .02), A[r.random(len(A)) < .7], .013, .40, .021, up=.03, wob=.30); d, i = cKDTree(P).query(A); A = P[i] + (A - P[i]) * np.minimum(1, .035 / np.maximum(d, 1e-6))[:, None]; L = np.concatenate([A + r.normal(0, 1, A.shape) * [.014, .006, .014] for _ in range(m)]); L = L[(L[:, 1] < .985) & (np.abs(L[:, 0]) < W / H / 2 - .012)]
    return paint(P, par, thick(P, par, .017, .0011, 2.2), L, size * (.7 + .6 * r.random(len(L))), lit(L, .045, .016), look or SYC, W, H, seed=seed)
def spread(seed, W=460, H=512, look=None, half=.42, low=.16, n=96):
    """an old pine that has the room: a short trunk, long limbs, its needles in wide layers one over another"""
    r = np.random.default_rng(seed); O = []; u = uneven(r, .16)
    for i in range(n): q = (i + .5) / n; a = i * 2.39996; d = half * math.sin(math.pi * (.20 + .62 * q)) ** .8 * (.35 + .62 * r.random()) * u(a, q); s = .072 * (.7 + .6 * r.random()); O.append(((d * math.cos(a), low + (.95 - low) * q, d * math.sin(a)), (s * 1.15, s * .48, s * 1.15)))
    A = np.concatenate([egg(r, int(60 * (R[0] / .07) ** 2), c, R, top=.45) for c, R in O]); A = A[(A[:, 1] < .98) & (np.abs(A[:, 0]) < W / H / 2 - .015)]; P, par = grow(r, bole(r, low + .05, 10, .03), A[r.random(len(A)) < .4], .014, .6, .024, up=.03); L = np.concatenate([A + r.normal(0, s_, A.shape) for s_ in (.005, .007, .009, .010, .011, .012)])
    return paint(P, par, thick(P, par, .022, .0009), L, np.full(len(L), .0088), lit(L, .070), look or PINE, W, H, seed=seed)
def shrub(seed, look, W=360, H=256, n=40, leaf=.018, dense=1., loose=.02):
    """a bush of the dry hills: many stems out of one foot, its leaves on a low uneven dome"""
    r = np.random.default_rng(seed); O = []; u = uneven(r, .20); hw = W / H / 2
    for i in range(n): f = (i + .5) / n; a = i * 2.39996; d = hw * .78 * math.sqrt(f) * u(a, f); s = .150 * (.7 + .6 * r.random()); O.append(((d * math.cos(a), max(.09, (.82 * math.sqrt(max(0, 1 - f * .96)) - .02) * (.86 + .22 * r.random())), d * math.sin(a)), (s * 1.1, s * .85, s * 1.1)))
    for i in range(int(n * .45)): a = i * 2.39996 + 1.; d = hw * (.62 + .22 * r.random()) * u(a, .9); s = .135 * (.7 + .5 * r.random()); O.append(((d * math.cos(a), .09 + .09 * r.random(), d * math.sin(a)), (s * 1.15, s * .80, s * 1.15)))          # (and a skirt that hides its foot)
    A = np.concatenate([egg(r, int(46 * dense), c, R, top=.2) for c, R in O]); A = A[(A[:, 1] > .015) & (A[:, 1] < .965) & (np.abs(A[:, 0]) < hw - .03)]; F = np.array([[0, .0, 0], [.03, .03, .02], [-.03, .03, -.02]]); P, par = grow(r, F, A[r.random(len(A)) < .5], .030, .9, .045, up=.05, wob=.2); L = np.concatenate([A + r.normal(0, loose, A.shape) for _ in range(7)]); L = L[(L[:, 1] > .01) & (L[:, 1] < .985)]
    return paint(P, par, thick(P, par, .016, .0022), L, leaf * (.75 + .5 * r.random(len(L))), lit(L, .055, .05), look, W, H, seed=seed)
def spire(seed, W=288, H=960, look=None, half=.13):
    """a cypress like a flame: broad low down, a point at its top, small spires of its own along its sides"""
    r = np.random.default_rng(seed); n = 5200; q = r.random(n) ** 1.25; a = r.random(n) * 6.283; ed = half * np.minimum(1, q * 9 + .62) * (1 - q) ** .92 * (1 + .10 * np.sin(a * 5 + q * 9) + .06 * np.sin(a * 9 - q * 17)); d = ed * r.random(n) ** .38; A = np.stack([d * np.cos(a), .012 + .962 * q + .012 * np.sin(a * 7 + q * 40), d * np.sin(a)], 1); L = np.concatenate([A + r.normal(0, 1, A.shape) * [.004, .007, .004] for _ in range(5)]); L = L[L[:, 1] < .99]; P = bole(r, .9, 26, .004); return paint(P, np.arange(len(P)) - 1, np.full(len(P), .004), L, np.full(len(L), .0085), lit(L, .055, .016), look or dict(CYP, leaf='up'), W, H, seed=seed)
def bare(seed, W=240, H=512, n=420):
    """what a fire left of a tree on the ridge: trunk, limbs, twigs"""
    r = np.random.default_rng(seed); A = np.concatenate([egg(r, 30, (.17 * math.cos(i * 2.4) * math.sin(math.pi * (.2 + .7 * i / 14)), .35 + .58 * i / 14, .17 * math.sin(i * 2.4)), (.06, .05, .06)) for i in range(14)]); P, par = grow(r, bole(r, .55, 16, .02), A, .014, .5, .022, up=.06, wob=.25); return paint(P, par, thick(P, par, .013, .0013), np.array([[0, .5, 0], [0, .52, 0], [0, .54, 0], [0, .56, 0], [0, .58, 0], [0, .6, 0]]), np.full(6, .001), np.full(6, .5), dict(OAK, bark='#6a625a'), W, H, seed=seed)
PINE = dict(leaf='tuft', col=('#161f16', '#33462f', '#6b8157'), bark='#5a4a3e', mix=.12)
CONE = dict(leaf='tuft', col=('#171f16', '#374a30', '#6d8655'), bark='#4a3e36', mix=.12)
STONE = dict(leaf='tuft', col=('#142012', '#3b5a2c', '#7da258'), bark='#6a5344', mix=.10)
GUM = dict(leaf='hang', col=('#1d2318', '#4a5239', '#8a8f66'), bark='#8f8270', mix=.14, dry=.10, brown=('#6b5638', '#94794e'))
OAK = dict(leaf='oval', col=('#141d10', '#3a4d2a', '#768a50'), bark='#54483c', mix=.13)
CYP = dict(leaf='oval', col=('#121d12', '#2c4028', '#566f48'), bark='#4a3e36')
SYC = dict(leaf='star', wood=.55, col=('#36341a', '#78703a', '#aca264'), bark='#cfc6b6', mix=.13, dry=.42, brown=('#7c5c30', '#a88a50'))
SYCG = dict(leaf='star', wood=.55, col=('#1f2712', '#4a5a30', '#86965a'), bark='#c4bba8', mix=.13, dry=.12, brown=('#a87a3c', '#c9a462'))
THIN = dict(leaf='star', wood=.42, col=('#45502a', '#6c7446', '#989c62'), bark='#beb4a2', mix=.12, dry=.60, brown=('#785430', '#a48050'))
# ---- twigs: leaf by leaf in space, each folded along its rib, lit from above and shaded by those over it
def outline(kind):
    """half a leaf's edge from its foot to its tip: (along, out)"""
    if kind == 'bay': t = np.linspace(0, 1, 9); return np.stack([t, .19 * np.sin(math.pi * t ** .92) ** .8], 1)
    if kind == 'lance': t = np.linspace(0, 1, 9); return np.stack([t, .075 * np.sin(math.pi * t ** .85) ** .7], 1)
    if kind == 'pome': t = np.linspace(0, 1, 8); return np.stack([t, .17 * np.sin(math.pi * t ** 1.05) ** .7], 1)
    if kind == 'rose': t = np.linspace(0, 1, 9); return np.stack([t, .30 * np.sin(math.pi * t ** .85) ** .8], 1)
    if kind in ('vine', 'ivy'):                                                                    # (five lobes about the place its stalk comes to, toothed; the ivy's are pointed and plain)
        a = np.linspace(math.pi * .95, 0, 46 if kind == 'vine' else 24); m = np.zeros_like(a)
        for t, q, w in (((0, 1., .60), (1.05, .90, .52), (2.15, .74, .50)) if kind == 'vine' else ((0, 1., .42), (1.10, .74, .40), (2.20, .50, .45))): m = np.maximum(m, q * np.exp(-((a - t) / w) ** 2 * .75))
        m = np.maximum(m, .62 if kind == 'vine' else .40) * (1 + (.050 * (np.arange(len(a)) % 2 * 2 - 1) if kind == 'vine' else 0)); m[-1] = 1.04; return np.stack([m * np.cos(a), m * np.sin(a)], 1)
unit3 = lambda v: v / max(np.linalg.norm(v), 1e-9)
def twigs(W, H, k, stems, leaves, seed, flowers=(), LIGHT=(-.25, .85, .46), even=False):
    """stems: (points, width, colour); leaves: dict(p, d, n, l, kind, c (three colours), gloss). Heights and widths in the sheet's height; the sheet's foot is at y = 0"""
    r = np.random.default_rng(seed); im = np.zeros((H * k, W * k, 4), np.uint8); F = (H - 4) * k; X = lambda x: W * k / 2 + x * F; Y = lambda y: H * k - 2 * k - y * F; S = 4; Z = 16; LT = unit3(np.array(LIGHT)); jobs = []
    pts = []
    for q in leaves: pts += [q['p'] + q['d'] * q['l'] * t for t in (.25, .5, .8)]
    o = open_sky(np.array(pts), .16, .030).reshape(-1, 3).mean(1) if len(pts) else []
    if even: o = np.clip(.60 + .16 * r.normal(0, 1, len(leaves)) + np.array([q['p'][2] for q in leaves]) * .9, .25, 1.)          # (a piece of a skin: its rim no lighter than its middle)
    for q, a in zip(leaves, o): q['o'] = float(a); jobs.append((float(q['p'][2] + q['d'][2] * q['l'] * .5), 0, q))
    for P, w, c in stems:
        for a, b in zip(P, P[1:]): jobs.append((float((a[2] + b[2]) / 2) - .004, 1, (a, b, w, c)))
    for f in flowers: jobs.append((float(f['p'][2]) + .02, 2, f))
    jobs.sort(key=lambda j: j[0]); poly = lambda Q, c: cv2.fillPoly(im, [(np.stack([X(Q[:, 0]), Y(Q[:, 1])], 1) * Z).astype(np.int32)], (*[int(v) for v in np.clip(c, 0, 255)], 255), cv2.LINE_AA, S)
    for z, t, q in jobs:
        if t == 1: a, b, w, c = q; cv2.line(im, (int(X(a[0]) * Z), int(Y(a[1]) * Z)), (int(X(b[0]) * Z), int(Y(b[1]) * Z)), (*[int(v) for v in C3(c) * (.62 + .3 * r.random())], 255), max(1, int(w * F)), cv2.LINE_AA, S); continue
        if t == 2:
            c0, c1 = C3(q['c'][0]), C3(q['c'][1]); n = unit3(q['n']); u = unit3(np.cross(n, (.3, 1, .2))); v = np.cross(n, u); s = q['s']; e = r.random() * 6.3
            for j in range(5):
                g = e + j * 1.2566; m = u * math.cos(g) + v * math.sin(g); w = np.cross(n, m); T = np.array([(0, 0), (.35, .16), (.75, .34), (1., .22), (1.02, -.10), (.72, -.30), (.32, -.14)]); Q = q['p'] + (m[None] * T[:, :1] + w[None] * T[:, 1:] + n[None] * (T[:, :1] ** 2 * .22)) * s; f = c0 + (c1 - c0) * r.random(); poly(Q, f * (.80 + .20 * max(0, m[1])))
            Q = q['p'] + (u[None] * np.cos(np.arange(6) * 1.047)[:, None] + v[None] * np.sin(np.arange(6) * 1.047)[:, None]) * s * .16; poly(Q, C3(q['eye'])); continue
        O = outline(q['kind']); d, n = unit3(q['d']), q['n']; n = unit3(n - (n @ d) * d); b = np.cross(d, n); L = q['l']; dr = q.get('droop', .18); C = [C3(c) for c in q['c']]; rib = q['p'][None] + (d[None] * O[:, :1] + np.array([[0, -1., 0]]) * dr * O[:, :1] ** 2) * L
        if q.get('shade'):                                                                          # (what lies under it is darker about its edge)
            E = np.concatenate([rib + b[None] * O[:, 1:] * L, (rib - b[None] * O[:, 1:] * L)[::-1]]); Q = np.stack([X(E[:, 0] + .006), Y(E[:, 1] - .016)], 1); x0, y0 = np.maximum(np.floor(Q.min(0)).astype(int) - 2, 0); x1, y1 = np.minimum(np.ceil(Q.max(0)).astype(int) + 3, (W * k, H * k))
            if x1 > x0 and y1 > y0: M = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(M, [((Q - (x0, y0)) * Z).astype(np.int32)], 255, cv2.LINE_AA, S); M = cv2.GaussianBlur(M, (0, 0), .007 * F).astype(np.float32) / 255; R = im[y0:y1, x0:x1]; R[..., :3] = (R[..., :3] * (1 - q['shade'] * M[..., None])).astype(np.uint8)
        for sgn in (-1, 1):
            fold = q.get('fold', .35); m = unit3(b * sgn * math.cos(fold) + n * math.sin(fold)); nn = unit3(np.cross(d, m) * (1 if np.cross(d, m) @ n > 0 else -1)); edge = rib + m[None] * O[:, 1:] * L; nn = nn if nn[2] > 0 else -nn; li = max(0., float(nn @ LT)); g = min(1.15, (.30 + .70 * q['o']) * (.50 + .62 * li)); x = g * 2; f = C[0] + (C[1] - C[0]) * min(1, x) if x < 1 else C[1] + (C[2] - C[1]) * min(1.1, x - 1); Q = np.concatenate([rib, edge[::-1]]); poly(Q, f)
            if q.get('gloss') and nn[1] > .55 and li > .7: E = rib + m[None] * O[:, 1:] * L * .7; E0 = rib + m[None] * O[:, 1:] * L * .25; poly(np.concatenate([E0[2:-2], E[2:-2][::-1]]), f * 1.18 + q['gloss'])
        if q.get('rib'): a, e = rib[0], rib[-2]; cv2.line(im, (int(X(a[0]) * Z), int(Y(a[1]) * Z)), (int(X(e[0]) * Z), int(Y(e[1]) * Z)), (*[int(v) for v in np.clip(C[2] * (.75 + .3 * q['o']), 0, 255)], 255), max(1, int(q['rib'] * F)), cv2.LINE_AA, S)
        if q['kind'] in ('vine', 'ivy'):
            for t_, l_ in ((.42, .72), (.42, -.72), (-.34, .52), (-.34, -.52)) if q['kind'] == 'vine' else ((.30, .56), (.30, -.56)):
                a = q['p']; e = q['p'] + (d * t_ + b * l_) * L + np.array([0, -1, 0]) * dr * L * t_ ** 2; cv2.line(im, (int(X(a[0]) * Z), int(Y(a[1]) * Z)), (int(X(e[0]) * Z), int(Y(e[1]) * Z)), (*[int(v) for v in np.clip(C[2] * (.66 + .3 * q['o']), 0, 255)], 255), max(1, int(.0024 * F)), cv2.LINE_AA, S)
    a = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32); A = a[..., 3:]; a[..., :3] = np.where(A > 1, a[..., :3] * 255 / np.maximum(A, 1), 0); g = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.6); a[..., :3] *= (1 + .055 * g / g.std())[..., None]; a[..., 3] = np.clip((a[..., 3] - 24) * 1.4, 0, 255); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def hand(r, n, L, fan, lean=.35, sub=0):
    """n stems out of one foot, spread like a hand and to the front and back; each may part"""
    O = []
    for t in range(n):
        a = math.pi / 2 + ((t - (n - 1) / 2) * fan + r.normal(0, .07)); z = r.normal(0, lean); K = L * (.78 + .30 * r.random()); d = np.array([math.cos(a), math.sin(a), z]); s = np.linspace(0, 1, 11); b = r.normal(0, .12); d[0] *= min(1., .40 / max(1e-6, abs(d[0]) * K * 1.12)); P = np.stack([d[0] * K * s * (1 + .12 * s), d[1] * K * s - .06 * K * s ** 2, d[2] * K * s * .6 + b * K * s ** 2 * .3], 1); O.append(P[np.abs(P[:, 0]) < .43])
        for j in range(sub): i = int(r.integers(3, 8)); g = a + (1 if j % 2 else -1) * (.5 + .3 * r.random()); d2 = np.array([math.cos(g), math.sin(g), r.normal(0, .5)]); K2 = K * (.30 + .25 * r.random()); Q = P[i][None] + d2[None] * K2 * np.linspace(0, 1, 7)[:, None]; Q = Q[(np.abs(Q[:, 0]) < .43) & (Q[:, 1] < .95)]; len(Q) > 2 and O.append(Q)
    return O
def along(P, n, t0=.10):
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); 
    for i in range(n): q = (t0 + (1 - t0) * (i + .5) / n) * s[-1]; j = min(len(P) - 2, int(np.searchsorted(s, q) - 1)); j = max(0, j); yield P[j] + (P[j + 1] - P[j]) * (q - s[j]) / max(1e-9, s[j + 1] - s[j]), unit3(P[j + 1] - P[j]), i
def sprig(what, seed, W=384, H=384):
    """bay, oleander (in flower and not), pomegranate, rose: a twig half a metre long, for the crowns"""
    r = np.random.default_rng(seed); L, F = [], []
    K = dict(bay=dict(n=7, L=.80, fan=.36, sub=2, m=11, kind='bay', l=.165, c=('#1f3318', '#476833', '#90aa62'), gloss=12, spread=.75, stem='#5d5238', w=.007),
             bloom=dict(n=7, L=.74, fan=.31, sub=1, m=13, kind='lance', l=.25, c=('#2e4617', '#668a35', '#b7cf74'), gloss=0, spread=.42, stem='#6d6a48', w=.007),
             nerium=dict(n=8, L=.80, fan=.27, sub=1, m=13, kind='lance', l=.25, c=('#2e4617', '#668a35', '#b7cf74'), gloss=0, spread=.42, stem='#6d6a48', w=.007),
             pome=dict(n=6, L=.86, fan=.40, sub=3, m=13, kind='pome', l=.088, c=('#4d6a1e', '#93b03c', '#d0df78'), gloss=7, spread=.80, stem='#8f8064', w=.0065),
             rose=dict(n=5, L=.82, fan=.44, sub=2, m=9, kind='rose', l=.092, c=('#2a441c', '#5c8038', '#abc777'), gloss=8, spread=.85, stem='#6a5038', w=.0065))[what]
    S = hand(r, K['n'], K['L'], K['fan'], sub=K['sub'])
    for P in S:
        long = np.linalg.norm(P[-1] - P[0]) / K['L']; m = max(3, int(K['m'] * long))
        for p, d, i in along(P, m, .12):
            for z in ((-1, 1) if what != 'rose' else (-1, 0, 1)):
                side = unit3(np.cross(d, (0, 0, 1)) + r.normal(0, .35, 3)); e = unit3(d * (1 - K['spread'] * abs(z)) + side * z * K['spread'] + r.normal(0, .16, 3) + [0, .10, 0]); nn = unit3(np.array([0, .75, .55]) + r.normal(0, .42, 3)); l_ = K['l'] * (.72 + .45 * r.random()); (abs(p[0] + e[0] * l_) < .485 and p[1] + e[1] * l_ > .01) and L.append(dict(p=p + e * .012, d=e, n=nn, l=K['l'] * (.72 + .45 * r.random()) * (1 - .30 * (i + 1) / m if i > m * .7 else 1), kind=K['kind'], c=K['c'] if not (what == 'rose' and r.random() < .05) else ('#5a2e20', '#94503a', '#c98a66'), gloss=K['gloss'], droop=.16 + .2 * r.random(), fold=.25 + .3 * r.random(), rib=.0026 if K['kind'] in ('bay', 'lance') else 0))
    if what == 'bloom':
        for P in S[::1]:
            if P[-1][1] < .42: continue
            c = P[-1]
            for j in range(9): d = r.normal(0, 1, 3) * [1, .75, .6]; F.append(dict(p=c + unit3(d) * .062 * (.4 + .6 * r.random()) + [0, .012, .01], n=unit3(np.array([0, .35, 1.]) + r.normal(0, .45, 3)), s=.036 * (.85 + .3 * r.random()), c=('#e88fae', '#ffd9e6'), eye='#b8506c'))
    if what == 'pome': pass
    return twigs(W, H, 2, [(P, K['w'] * (1 if len(P) > 8 else .6), K['stem']) for P in S], L, seed, F)
def patch(seed, c, kind='rose', l=.10, n=330, W=384, H=384):
    """a piece of a bush's skin, seen from before it: leaves over leaves, thin at its rim"""
    r = np.random.default_rng(seed); u = uneven(r, .30); L = []
    for i in range(n): a = r.random() * 6.283; q = r.random() ** .62; R = .40 * q * float(u(a, .5)); p = np.array([R * math.cos(a), .5 + R * math.sin(a), .20 * (1 - q * q) * r.random()]); e = unit3(np.array([math.cos(a) * .5, .35 + math.sin(a) * .5, .25]) + r.normal(0, .55, 3)); L.append(dict(p=p, d=e, n=unit3(np.array([0, .75, .60]) + r.normal(0, .42, 3)), l=l * (.7 + .5 * r.random()), kind=kind, c=c, gloss=5 if kind == 'bay' else 0, droop=.15, fold=.25 + .3 * r.random(), shade=.30 if l > .07 else 0))
    return twigs(W, H, 2, [], [q for q in L if abs(q['p'][0] + q['d'][0] * q['l']) < .485 and .015 < q['p'][1] + q['d'][1] * q['l'] < .985], seed, even=True)
def head(seed, W=384, H=384):
    """one head of an oleander in flower, a hand wide: its blossoms, some buds, the leaves it sits on"""
    r = np.random.default_rng(seed); L, F, c = [], [], np.array([0, .60, 0])
    for i in range(16): a = i * 2.39996; d = unit3(np.array([math.cos(a), -.10 + .75 * r.random(), .8 * math.sin(a)])); L.append(dict(p=np.array([0, .34, 0]) + d * .05, d=d, n=unit3(np.array([0, .8, .5]) + r.normal(0, .3, 3)), l=.42 * (.8 + .3 * r.random()), kind='lance', c=('#2e4617', '#668a35', '#b7cf74'), droop=.22, fold=.35, rib=.006, shade=.3))
    for i in range(21): d = unit3(r.normal(0, 1, 3) * [1, .8, .7] + [0, .25, .5]); F.append(dict(p=c + d * [.30, .24, .16] * (.55 + .45 * r.random()), n=unit3(d * [1, 1, .4] + [0, .2, .9] + r.normal(0, .22, 3)), s=.135 * (.85 + .3 * r.random()), c=('#ff7cab', '#ffdbe7'), eye='#c4577a'))
    return twigs(W, H, 2, [(np.array([[0, .01, 0], [0, .2, 0], [0, .5, 0]]), .016, '#6d6a48')], L, seed, F)
def bunch(seed, c, W=384, H=384, n=13, l=.225, turn=.0, kind='vine', stalk='#7a6a48'):
    """a shoot of the vine (or ivy) as a sheet: leaves as big as a hand, those before over those behind; turn: how many are going yellow"""
    r = np.random.default_rng(seed); L = []; S = []; Y = ('#7f8422', '#c3c23c', '#ebe87c'); S.append((np.array([[-.30, .12, 0], [-.10, .40, .02], [.10, .60, -.02], [.30, .84, 0]]), .008, stalk)); lim = .49; G = []
    for _ in range(4000):
        x, y = r.random() * .8 - .4, .08 + .84 * r.random()
        if (x / .40) ** 2 + ((y - .5) / .42) ** 2 < 1.15 and all(math.hypot(x - u, y - v) > l * .62 for u, v in G): G.append((x, y))
        if len(G) >= n: break
    for x, y in G:
        a = -math.pi / 2 + r.normal(0, .80); d = unit3(np.array([math.cos(a), math.sin(a), r.normal(.12, .30)])); nn = unit3(np.array([0, .45, 1.]) + r.normal(0, .40, 3)); s = l * (.70 + .40 * r.random()); p = np.array([min(lim - s, max(-lim + s, x)), min(.985 - s, max(.015 + s, y)), -.12 + .24 * r.random()]); L.append(dict(p=p - d * s * .25, d=d, n=nn, l=s, kind=kind, c=Y if r.random() < turn else c, gloss=6 if kind == 'ivy' else 0, droop=.10 + .2 * r.random(), fold=.10 + .30 * r.random(), rib=.0032 if kind == 'vine' else .0026, shade=.42))
    return twigs(W, H, 2, S, L, seed)
VINE = dict(green=('#223f0e', '#528319', '#a6cc42'), dark=('#18300d', '#3a6518', '#78a333'), young=('#4f7c14', '#96bf2c', '#d6ea66'), ivy=('#101f12', '#26452a', '#5f8456'))
def shrubs(): return [sprig(w, s) for w, s in (('bay', 101), ('nerium', 104), ('pome', 103), ('rose', 107), ('nerium', 105))] + [head(31)]
def vines(): return [bunch(21, VINE['green']), bunch(24, VINE['dark'], turn=.05), bunch(27, VINE['young'], turn=.0), bunch(30, VINE['green'], turn=.45), bunch(33, VINE['ivy'], n=56, l=.118, kind='ivy', stalk='#3a3426')]
# ---- the sheets, and where on them each tree stands: name → (its left, its width, both in dots; how far out its crown reaches, of its height)
def lay(W): x = 0; O = {}; [O.__setitem__(n, (x_, w, q)) for (n, w, q), x_ in zip(W, np.cumsum([0] + [w for _, w, _ in W[:-1]]).tolist())]; return O, sum(w for _, w, _ in W)
FAR, FARW = lay([('pine', 240, .20), ('pine2', 240, .20), ('pine3', 240, .20), ('cone', 288, .25), ('euca', 336, .31), ('euca2', 336, .31), ('leaf', 400, .37), ('leaf2', 320, .29), ('stone', 400, .38), ('cypress', 112, .10), ('palm', 384, .33)]); NEAR, NEARW = lay([('syc', 640, .32), ('sycg', 640, .32), ('sparse', 640, .28)]); HILL, HILLW = lay([('leaf', 200, .37), ('euca', 168, .31), ('leaf2', 160, .29), ('pine', 120, .20)])
SETS = dict(pine=('pine', 'pine2', 'pine3'), euca=('euca', 'euca2'), leaf=('leaf', 'leaf2'))
def sheets(palm):
    """what stands beyond the walls (512 high), the sycamores over the drive, nearer and so larger (960), the wood on the hill behind the house in the haze of the sea (256)"""
    G = dict(pine=lambda: pine(3), pine2=lambda: pine(8), pine3=lambda: pine(14), cone=lambda: pine(5, False, 288, look=CONE), euca=lambda: gum(4), euca2=lambda: gum(9), leaf=lambda: round_(6), leaf2=lambda: round_(16, 320, half=.24, low=.10, n=58, size=.066), stone=lambda: umbrella(7), cypress=lambda: cypress(2), palm=palm, syc=lambda: sycamore(11), sycg=lambda: sycamore(12, look=SYCG, air=.62), sparse=lambda: sycamore(13, look=THIN, half=.27, low=.14, n=1500, m=5, size=.0040, air=.40))
    P = {n: f() for n, f in G.items()}; far, near, hill = Image.new('RGBA', (FARW, 512)), Image.new('RGBA', (NEARW, 960)), Image.new('RGBA', (HILLW, 256)); [far.paste(P[n], (x, 0)) for n, (x, w, _) in FAR.items()]; [near.paste(P[n], (x, 0)) for n, (x, w, _) in NEAR.items()]
    for n, (x, w, _) in HILL.items(): a = np.asarray(P[n].resize((w, 256), Image.LANCZOS)).astype(np.float32).copy(); a[..., :3] = a[..., :3] * .52 + np.array(HAZE) * .48; hill.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA'), (x, 0))
    return far, near, hill
HAZE = (150, 150, 132)
if __name__ == '__main__':
    import sys, time
    for n, f in dict(p1=lambda: pine(3), p2=lambda: pine(8), cone=lambda: pine(5, False, 288, look=CONE), gum=lambda: gum(4), oak=lambda: round_(6), stone=lambda: umbrella(7), cyp=lambda: cypress(2), syc=lambda: sycamore(11), sycg=lambda: sycamore(12, look=SYCG, air=.62), thin=lambda: sycamore(13, look=THIN, half=.27, low=.14, n=1000, m=5, size=.0052, air=.45), **{'s%d' % i: (lambda i=i: shrubs()[i]) for i in range(6)}, **{'v%d' % i: (lambda i=i: vines()[i]) for i in range(5)}).items():
        if len(sys.argv) > 2 and n not in sys.argv[2].split(','): continue
        t = time.time(); f().save(f'{sys.argv[1]}/{n}.png'); print(n, round(time.time() - t, 1), 's', flush=True)
