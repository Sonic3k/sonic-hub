"""The studio's cloth, let fall and pushed about as cloth (cloth.c does the sums): the kit the scenes in scenes.py use.
Lengths in metres, the room's own frame (../../plan.js)."""
import ctypes as C, os, subprocess, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
F, I = np.float32, np.int32
fp, ip = C.POINTER(C.c_float), C.POINTER(C.c_int)


class Sim(C.Structure):
    _fields_ = [(k, C.c_int) for k in 'n ne nbag na ncap nbox gx gy gz nl'.split()] + [(k, fp) for k in 'x p v w'.split()] + [('e', ip), ('el', fp), ('ea', fp), ('ec', fp), ('t', ip), ('bag', ip), ('bagV', fp), ('a', ip), ('at', fp), ('ak', fp), ('cap', fp), ('box', fp), ('grid', fp), ('go', C.c_float * 3), ('gh', C.c_float)] + [(k, C.c_float) for k in 'floorY g damp mu muS thick skin'.split()] + [('rest', fp), ('near', C.c_float), ('nb', ip), ('nbs', ip), ('cap_nb', C.c_int), ('moved', C.c_float), ('inited', C.c_int), ('cell', ip), ('next', ip), ('hn', C.c_int), ('xb', fp)]


_lib = None


def lib():
    global _lib
    if _lib is None:
        so = '/tmp/studio-cloth.so'
        subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', so, os.path.join(HERE, 'cloth.c'), '-lm'])
        _lib = C.CDLL(so); _lib.steps.argtypes = [C.POINTER(Sim), C.c_int, C.c_float]
    return _lib


class Cloth:
    """Sheets of cloth and what they lie on. add() sheets, sew(), hold(), then ready() and run()."""

    def __init__(s, thick=0.0105, skin=0.004, near=0.03, mu=0.5, muS=0.35, damp=0.8, g=-9.8, floor=0.0, sub=25):
        s.X, s.R, s.W = [], [], []; s.E, s.EL, s.EA, s.EC = [], [], [], []; s.T = []; s.caps, s.boxes = [], []; s.sheets = []; s.bags, s.bagV = [], []
        s.n = 0; s.par = dict(thick=thick, skin=skin, near=near, mu=mu, muS=muS, damp=damp, g=g, floorY=floor); s.sub = sub; s.dt = 1 / 60 / sub; s.sdf = None; s.holds = {}; s.k = 1 / s.dt ** 2

    def add(s, nu, nv, hu, hv, pos, bend=30., press=6., shear=2.0, pull=0.0, mask=None, slack=1.0, kind=None, bend4=-1., pattern=None):
        """a sheet of (nu+1) × (nv+1) points hu, hv apart, laid by pos(u, v) → (…, 3); pattern(u, v) → where each point lies on the
        cloth laid flat (else at u, v), slack how much longer the threads are than that. The numbers say how easily it gives (0:
        not at all): bend in folding, bend4 in broad folds (over four threads; < 0: no matter), press when pressed along its
        threads, shear across them, pull along them. `kind`: two sheets of kinds 10.0 and 10.5 never touch (the two faces of
        one pillow)"""
        jj, ii = np.mgrid[0:nv + 1, 0:nu + 1]; u, v = ii * hu, jj * hv; P = np.asarray(pos(u, v), F).reshape(-1, 3); N = P.shape[0]; o = s.n; ix = (jj * (nu + 1) + ii) + o; k = s.k
        U, V = pattern(u, v) if pattern else (u, v); flat = np.stack([U.ravel(), V.ravel()], 1); ok = np.ones_like(ix, bool) if mask is None else mask(u, v)
        s.X.append(P); s.R.append(np.concatenate([flat, np.full((N, 1), len(s.sheets) if kind is None else kind, float)], 1)); s.W.append(np.where(ok.ravel(), 1., 0)); s.n += N

        def link(a, b, ea, ec, k1=1.0):
            m = ok.ravel()[a.ravel() - o] & ok.ravel()[b.ravel() - o]; a, b = a.ravel()[m], b.ravel()[m]; n = len(a)
            s.E.append(np.stack([a, b], 1)); s.EL.append(np.linalg.norm(flat[a - o] - flat[b - o], axis=1) * slack * k1); s.EA.append(np.full(n, ea / k)); s.EC.append(np.full(n, ec / k if ec >= 0 else -1.))
        link(ix[:, :-1], ix[:, 1:], pull, press); link(ix[:-1], ix[1:], pull, press); link(ix[:-1, :-1], ix[1:, 1:], shear, shear * 3); link(ix[:-1, 1:], ix[1:, :-1], shear, shear * 3)
        link(ix[:, :-2], ix[:, 2:], 1e9, bend); link(ix[:-2], ix[2:], 1e9, bend)
        if bend4 >= 0: link(ix[:, :-4], ix[:, 4:], -1e9, bend4, .985); link(ix[:-4], ix[4:], -1e9, bend4, .985)
        q = ok[:-1, :-1] & ok[1:, :-1] & ok[:-1, 1:] & ok[1:, 1:]
        s.sheets.append(dict(ix=ix, ok=ok, cell=q, nu=nu, nv=nv)); return len(s.sheets) - 1

    def sew(s, a, b, l=0.0, give=0.0):
        a, b = np.ravel(a), np.ravel(b); s.E.append(np.stack([a, b], 1)); n = len(a); s.EL.append(np.full(n, l)); s.EA.append(np.full(n, give / s.k)); s.EC.append(np.full(n, -1. if l else give / s.k))

    def air(s, sheets, room, push, most, upto=None):
        """a bag of air inside sheets [(sheet, side)]: `side` 1 when u × v points out of it; room m³, push m/s² at half its room, at
        most `most`; only the part of the sheets with u up to `upto`"""
        T = []
        for sheet, side in sheets:
            q = s.sheets[sheet]; ix = q['ix']; a, b, c, d = [k[q['cell']] for k in (ix[:-1, :-1], ix[:-1, 1:], ix[1:, 1:], ix[1:, :-1])]; u = np.concatenate(s.R)
            t = np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)]); t = t if side > 0 else t[:, [0, 2, 1]]
            T.append(t if upto is None else t[u[t][:, :, 0].max(1) <= upto + 1e-6])
        t = np.concatenate(T); o = sum(map(len, s.T)); s.T.append(t); s.bags.append((o, o + len(t))); s.bagV.append([room, push, most, 0]); return len(s.bags) - 1

    def wire(s, a, b, r): s.caps.append([*a, *b, r])
    def block(s, b, r): s.boxes.append([*b, r])

    def ready(s):
        s.x = np.ascontiguousarray(np.concatenate(s.X), F); s.p = s.x.copy(); s.v = np.zeros_like(s.x); s.w = np.ascontiguousarray(np.concatenate(s.W), F); s.rest = np.ascontiguousarray(np.concatenate(s.R), F)
        s.e = np.ascontiguousarray(np.concatenate(s.E), I); s.el, s.ea, s.ec = [np.ascontiguousarray(np.concatenate(q), F) for q in (s.EL, s.EA, s.EC)]
        # the threads in an order that does not favour one side of the cloth: colours shuffled in blocks (the same every time)
        r = np.random.default_rng(5).permutation(len(s.e)); r = r[np.argsort(r // 64 * 0 + np.repeat(np.arange(len(r) // 512 + 1), 512)[:len(r)], kind='stable')]; s.e, s.el, s.ea, s.ec = [np.ascontiguousarray(q[r]) for q in (s.e, s.el, s.ea, s.ec)]
        s.t = np.ascontiguousarray(np.concatenate(s.T), I) if s.T else np.zeros((0, 3), I); s.bagA, s.bagF = np.ascontiguousarray(np.asarray(s.bags, I).reshape(-1, 2)), np.ascontiguousarray(np.asarray(s.bagV, F).reshape(-1, 4))
        s.capA, s.boxA = np.asarray(s.caps, F).reshape(-1, 7), np.asarray(s.boxes, F).reshape(-1, 7)
        n = s.n; s.nb = np.zeros(n * 90, I); s.nbs = np.zeros(n + 1, I); s.hn = 2 * n + 7; s.cell, s.next = np.zeros(s.hn + 1, I), np.zeros(n, I)
        S = s.S = Sim(); S.n, S.ne, S.nbag, S.ncap, S.nbox = n, len(s.e), len(s.bagA), len(s.capA), len(s.boxA)
        f, i = lambda q: q.ctypes.data_as(fp), lambda q: q.ctypes.data_as(ip)
        S.x, S.p, S.v, S.w, S.rest = f(s.x), f(s.p), f(s.v), f(s.w), f(s.rest); S.e, S.el, S.ea, S.ec = i(s.e), f(s.el), f(s.ea), f(s.ec); S.t, S.bag, S.bagV = i(s.t), i(s.bagA), f(s.bagF); S.cap, S.box = f(s.capA), f(s.boxA)
        s.xb = np.zeros_like(s.x); S.xb = f(s.xb); S.nb, S.nbs, S.cap_nb, S.cell, S.next, S.hn = i(s.nb), i(s.nbs), len(s.nb), i(s.cell), i(s.next), s.hn; S.inited = 0
        for k, v in s.par.items(): setattr(S, k, v)
        if s.sdf is not None:
            g, o, h = s.sdf; s.gridA = np.ascontiguousarray(g, F); S.grid = f(s.gridA); S.gz, S.gy, S.gx = g.shape; S.gh = h
            for k in range(3): S.go[k] = o[k]
        s.setHolds([], np.zeros((0, 3)), np.zeros((0, 3))); return s

    def setHolds(s, ids, at, k):
        s.hA, s.hT, s.hK = np.ascontiguousarray(np.asarray(ids, I).ravel()), np.ascontiguousarray(np.asarray(at, F).reshape(-1, 3)), np.ascontiguousarray(np.asarray(k, F).reshape(-1, 3))
        s.S.na = len(s.hA); s.S.a, s.S.at, s.S.ak = s.hA.ctypes.data_as(ip), s.hT.ctypes.data_as(fp), s.hK.ctypes.data_as(fp)

    def run(s, seconds, each=None, sub=None):
        """steps the cloth; each(t) before every sixtieth of a second"""
        L = lib(); sub = sub or s.sub; m = int(round(seconds * 60))
        for k in range(m):
            if each: each(k / 60)
            L.steps(C.byref(s.S), sub, 1 / 60 / sub)
        return s

    def at(s, sheet): q = s.sheets[sheet]; return s.x[q['ix']]
    def speed(s): return float(np.sqrt((s.v ** 2).sum(1)).mean())


def distances(tris, lo, hi, h):
    """a grid of signed distances to closed surfaces (triangles as (k, 3, 3) points): which cells lie inside, by the crossings along x,
    then how far each is from the skin"""
    from scipy import ndimage as nd
    lo, hi = np.asarray(lo, float), np.asarray(hi, float); nx, ny, nz = [int(np.ceil((hi[k] - lo[k]) / h)) + 1 for k in range(3)]; inside = np.zeros((nz, ny, nx), bool)
    for T in tris:
        cross = np.zeros((nz, ny, nx + 1), np.int32); A, B, D = T[:, 0], T[:, 1], T[:, 2]
        ya, yb, yd = [(q[:, 1] - lo[1]) / h for q in (A, B, D)]; za, zb, zd = [(q[:, 2] - lo[2]) / h + 1e-4 for q in (A, B, D)]
        y0, y1 = np.ceil(np.minimum(np.minimum(ya, yb), yd)).astype(int), np.floor(np.maximum(np.maximum(ya, yb), yd)).astype(int); z0, z1 = np.ceil(np.minimum(np.minimum(za, zb), zd)).astype(int), np.floor(np.maximum(np.maximum(za, zb), zd)).astype(int)
        for k in range(len(T)):
            for j in range(max(0, y0[k]), min(ny - 1, y1[k]) + 1):
                for q in range(max(0, z0[k]), min(nz - 1, z1[k]) + 1):
                    d = (zb[k] - zd[k]) * (ya[k] - yd[k]) + (yd[k] - yb[k]) * (za[k] - zd[k])
                    if abs(d) < 1e-9: continue
                    a = ((zb[k] - zd[k]) * (j - yd[k]) + (yd[k] - yb[k]) * (q - zd[k])) / d; b = ((zd[k] - za[k]) * (j - yd[k]) + (ya[k] - yd[k]) * (q - zd[k])) / d; c = 1 - a - b
                    if a < 0 or b < 0 or c < 0: continue
                    x = (a * A[k, 0] + b * B[k, 0] + c * D[k, 0] - lo[0]) / h; cross[q, j, int(np.clip(np.ceil(x), 0, nx))] += 1
        inside |= (np.cumsum(cross, 2)[:, :, :nx] % 2) == 1
    d = (nd.distance_transform_edt(~inside) - nd.distance_transform_edt(inside)) * h; from scipy.spatial import cKDTree
    # near the skin the true distance, from points strewn close on it
    near = np.argwhere(np.abs(d) < 4 * h); q = near[:, ::-1] * h + lo; P = []
    for T in tris:
        m = max(1, int(np.ceil(np.sqrt((np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)).max()) / (h * 0.3))))
        for i in range(m + 1):
            for j in range(m + 1 - i): a, b = i / m, j / m; P.append(T[:, 0] * (1 - a - b) + T[:, 1] * a + T[:, 2] * b)
    r, _ = cKDTree(np.concatenate(P)).query(q, workers=2); s = np.where(inside[tuple(near.T)], -1, 1); d[tuple(near.T)] = s * r
    return nd.gaussian_filter(d.astype(F), 0.6), lo, h


def look(sheets, eye, at, fov=40, w=900, h=650, light=(0.5, 0.75, -0.45), cols=None, out=None):
    """a quick picture of some sheets of points, for the eye while working (points that are not there: nan)"""
    import cv2
    eye, at = np.asarray(eye, float), np.asarray(at, float); f = at - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); fl = h / 2 / np.tan(np.radians(fov / 2)); L = np.asarray(light) / np.linalg.norm(light)
    P, C_, D = [], [], []
    for k, q in enumerate(sheets):
        n1 = np.cross(q[1:, 1:] - q[:-1, :-1], q[:-1, 1:] - q[1:, :-1]); n1 /= np.linalg.norm(n1, axis=2, keepdims=True) + 1e-9; c = (q[1:, 1:] + q[:-1, :-1]) / 2; s = np.sign((n1 * (eye - c)).sum(2)); lam = np.clip((n1 @ L) * s, 0, 1) * 0.75 + 0.2 + 0.1 * (n1[..., 1] * s)
        z = (c - eye) @ f; quad = np.stack([q[:-1, :-1], q[:-1, 1:], q[1:, 1:], q[1:, :-1]], 2); v = quad - eye; zz = v @ f; pt = np.stack([w / 2 + fl * (v @ r) / zz, h / 2 - fl * (v @ u) / zz], -1); there = np.isfinite(pt).all((2, 3)).ravel()
        P.append(pt.reshape(-1, 4, 2)[there]); D.append(z.ravel()[there]); col = np.asarray((cols or [(214, 178, 140)] * len(sheets))[k], float); C_.append((lam.ravel()[:, None] * col).clip(0, 255)[there])
    P, D, C_ = np.concatenate(P), np.concatenate(D), np.concatenate(C_); im = np.full((h, w, 3), 60, np.uint8)
    for k in np.argsort(-D):
        if D[k] > 0.05: cv2.fillConvexPoly(im, np.round(P[k] * 8).astype(np.int32), tuple(map(float, C_[k])), cv2.LINE_8, 3)
    if out: cv2.imwrite(out, im)
    return im


def smooth(q, n=1, k=0.5):
    """the grid's small jitter taken out: each point drawn towards the mean of its four neighbours, then back out (it does not shrink)"""
    ok = np.isfinite(q[..., 0])
    for _ in range(n):
        for s in (k, -k * 1.04):
            z = np.where(ok[..., None], q, 0); p = np.pad(z, ((1, 1), (1, 1), (0, 0))); m = np.pad(ok.astype(float), 1); a = p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]; c = m[:-2, 1:-1] + m[2:, 1:-1] + m[1:-1, :-2] + m[1:-1, 2:]
            q = np.where((ok & (c == 4))[..., None], q + s * (a / np.maximum(c, 1)[..., None] - z), q)
    return q
