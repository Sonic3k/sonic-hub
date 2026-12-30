"""The light of a place, worked out beforehand (glow.c), from Python: arrays in, pictures out."""
import ctypes as C, os, numpy as np, time
HERE = os.path.dirname(os.path.abspath(__file__))
F, I32, U32, U8 = C.POINTER(C.c_float), C.POINTER(C.c_int32), C.POINTER(C.c_uint32), C.POINTER(C.c_uint8)
TWO, SKIP, CUT, THIN, MIRROR, BLIND, LONE = 1, 2, 4, 8, 16, 32, 64
class S(C.Structure):
    _fields_ = [('nv', C.c_int), ('nt', C.c_int), ('P', F), ('N', F), ('UV', F), ('T', U32), ('M', I32), ('LM', F),
                ('nm', C.c_int), ('alb', F), ('emi', F), ('par', F), ('mtex', I32), ('mflag', I32),
                ('ntex', C.c_int), ('tw', I32), ('th', I32), ('tofs', I32), ('tex', U8),
                ('sdir', C.c_float * 3), ('srad', C.c_float * 3), ('srad_ang', C.c_float),
                ('skw', C.c_int), ('skh', C.c_int), ('sky', F), ('nl', C.c_int), ('L', F), ('np', C.c_int), ('Q', F), ('pshare', C.c_float), ('near_', C.c_float)]
lib = C.CDLL(os.path.join(HERE, 'libglow.so'))
def _f(a): return np.ascontiguousarray(a, np.float32)
def _p(a, t): return a.ctypes.data_as(t)
class Scene:
    """P (n,3) · T (m,3) · M (m,) material of each triangle · UV (n,2) · mats: [dict(alb, emi, par, tex, flag)] · textures: [uint8 (h,w,4)]"""
    def __init__(s, P, T, M, UV, mats, textures=(), LM=None, sun=None, sky=None, lamps=(), portals=(), pshare=.5, near=5e-4):
        s.k = k = {}; k['P'] = _f(P); k['T'] = np.ascontiguousarray(T, np.uint32); k['M'] = np.ascontiguousarray(M, np.int32); k['UV'] = _f(UV); k['N'] = np.zeros((1, 3), np.float32)
        k['LM'] = _f(LM) if LM is not None else np.full((len(P), 2), -1, np.float32)
        k['alb'] = _f([m['alb'] for m in mats]); k['emi'] = _f([m.get('emi', (0, 0, 0)) for m in mats]); k['par'] = _f([list(m.get('par', (0, .04, 0, 0))) for m in mats])
        k['mtex'] = np.ascontiguousarray([m.get('tex', -1) for m in mats], np.int32); k['mflag'] = np.ascontiguousarray([m.get('flag', 0) for m in mats], np.int32)
        tw = [t.shape[1] for t in textures]; th = [t.shape[0] for t in textures]; ofs = np.cumsum([0] + [t.size for t in textures])[:-1] if textures else [0]
        k['tw'] = np.ascontiguousarray(tw or [1], np.int32); k['th'] = np.ascontiguousarray(th or [1], np.int32); k['tofs'] = np.ascontiguousarray(ofs, np.int32); k['tex'] = np.concatenate([np.ascontiguousarray(t, np.uint8).ravel() for t in textures]) if textures else np.zeros(4, np.uint8)
        q = s.s = S(); q.nv = len(k['P']); q.nt = len(k['T']); q.nm = len(mats); q.ntex = len(textures)
        for n, t in dict(P=F, N=F, UV=F, T=U32, M=I32, LM=F, alb=F, emi=F, par=F, mtex=I32, mflag=I32, tw=I32, th=I32, tofs=I32, tex=U8).items(): setattr(q, n, _p(k[n], t))
        s.light(sun, sky, lamps, portals, pshare, near)
    def light(s, sun=None, sky=None, lamps=(), portals=(), pshare=.5, near=5e-4):
        """sun: (dir towards it, irradiance rgb facing it, half angle rad) · sky: float (h,w,3), row 0 zenith, column 0 north, going round by the east · lamps: [16 numbers] · portals: [9 numbers]"""
        k, q = s.k, s.s
        d, r, a = sun or ((0, 1, 0), (0, 0, 0), .005); d = np.array(d, float); d /= np.linalg.norm(d)
        q.sdir[:] = [float(x) for x in d]; q.srad[:] = [float(x) for x in r]; q.srad_ang = a
        k['sky'] = _f(sky if sky is not None else np.zeros((2, 4, 3))); q.skh, q.skw = k['sky'].shape[:2]; q.sky = _p(k['sky'], F)
        k['L'] = _f(lamps if len(lamps) else np.zeros((1, 16))); q.nl = len(lamps); q.L = _p(k['L'], F)
        k['Q'] = _f(portals if len(portals) else np.zeros((1, 9))); q.np = len(portals); q.Q = _p(k['Q'], F); q.pshare = pshare; q.near_ = near
        lib.glow_open(C.byref(q)); return s
    def cover(s, W, H):
        t = np.zeros((H, W), np.int32); lib.glow_cover(W, H, _p(t, I32)); return t
    def through(s, on=True):
        """sun and sky by the portals only (glow.c: Through)"""
        lib.glow_through(int(on))
    def map(s, W, H, tri=None, spp=32, depth=6, threads=2, seed=1, many=None):
        tri = s.cover(W, H) if tri is None else tri; o = np.zeros((H, W, 3), np.float32); b = np.zeros((H, W), np.float32)
        many = None if many is None else np.ascontiguousarray(many, np.uint8)
        lib.glow_map(W, H, _p(tri, I32), None if many is None else many.ctypes.data_as(C.c_void_p), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(b, F)); return o, b, tri
    def second(s, page, points, tri, nv, nt, above=6., most=60000):
        """a second look: page (H,W,3) and points (nv,3) are what the first one found, for the first nv corners and nt triangles; tri: what each texel shows. What gives off more than `above` times
        the middling light is looked at on purpose"""
        k, H, W = s.k, *page.shape[:2]; c = k['c2'] = {}; c['page'] = _f(page); c['pts'] = _f(points); col = np.zeros((H, W, 3), np.float32); fc = np.zeros((nt, 3), np.float32); tr = np.ascontiguousarray(tri, np.int32); lib.glow_colour(W, H, _p(tr, I32), _p(col, F), nt, _p(fc, F))
        T, P, LM, fl = k['T'][:nt], k['P'], k['LM'], k['mflag'][k['M'][:nt]]; a, b, d = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; cr = np.cross(b - a, d - a); A3 = np.linalg.norm(cr, axis=1) / 2; Nf = cr / np.maximum(A3 * 2, 1e-12)[:, None]; L = LM[T]; on = (L[..., 0] >= 0).all(1); A2 = abs((L[:, 1, 0] - L[:, 0, 0]) * (L[:, 2, 1] - L[:, 0, 1]) - (L[:, 1, 1] - L[:, 0, 1]) * (L[:, 2, 0] - L[:, 0, 0])) / 2; per = A3 / np.maximum(A2, 1e-9)
        lum = lambda q: q @ np.array([.3, .59, .11], np.float32); good = (fl & (THIN | SKIP | BLIND)) == 0; i = np.flatnonzero(tr.ravel() >= 0); f = tr.ravel()[i]; g = col.reshape(-1, 3)[i] * c['page'].reshape(-1, 3)[i]; ar = np.minimum(per[f], np.percentile(per[on], 99)); l = lum(g); o = np.argsort(l); cs = np.cumsum(ar[o]); mid = l[o][np.searchsorted(cs, cs[-1] / 2)]
        gv = np.where(~on[:, None], fc * c['pts'][T].mean(1), 0); lv = lum(gv); thr = max(mid * above, 1e-9)      # (a page with next to nothing on it has no middling light)
        while True:
            q = (l > thr) & good[f] & (A3[f] > 1e-9) & (A2[f] > 1e-9); qv = (lv > thr) & good & ~on & (A3 > 1e-6)
            if q.sum() + qv.sum() <= most: break
            thr *= 1.25
        face = np.concatenate([f[q], np.flatnonzero(qv)]).astype(np.int32); tex = np.concatenate([i[q], np.full(qv.sum(), -1)]).astype(np.int32); give = np.concatenate([g[q], gv[qv]]); area = np.concatenate([ar[q], A3[qv]]); lm = np.concatenate([l[q], lv[qv]]); two = (fl[face] & TWO) > 0
        if not len(face): lib.glow_second(nv, nt, W, H, _p(c['page'], F), _p(c['pts'], F), 0, *[None] * 10); return 0, 0
        t = T[face]; m = (a[face] + b[face] + d[face]) / 3; j = tex >= 0; u = np.stack([tex[j] % W + .5, tex[j] // W + .5], 1); q0, q1, q2 = L[face[j], 0], L[face[j], 1], L[face[j], 2]; cr2 = lambda x, y, z: (y[:, 0] - x[:, 0]) * (z[:, 1] - x[:, 1]) - (y[:, 1] - x[:, 1]) * (z[:, 0] - x[:, 0]); Q = cr2(q0, q1, q2); w0, w1 = cr2(q1, q2, u) / Q, cr2(q2, q0, u) / Q; m[j] = a[face[j]] * w0[:, None] + b[face[j]] * w1[:, None] + d[face[j]] * (1 - w0 - w1)[:, None]
        nf = Nf[face]; cell = .5
        while True:
            ax = np.argmax(abs(nf), 1); key = np.concatenate([np.floor(m / cell).astype(int), (ax * 2 + (nf[np.arange(len(nf)), ax] > 0))[:, None], two[:, None]], 1); uq, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.reshape(-1)
            if len(uq) <= 220: break
            cell *= 1.2
        o = np.argsort(inv, kind='stable'); face, tex, give, area, lm, m, nf, two, inv = face[o], tex[o], give[o], area[o], lm[o], m[o], nf[o], two[o], inv[o]; n = len(uq); pw = lm * area; start = np.searchsorted(inv, np.arange(n + 1)); cdf = np.cumsum(pw); base = np.concatenate([[0], cdf])[start[:-1]]; cdf = cdf - base[inv]
        P_ = np.bincount(inv, pw, n); mid3 = np.stack([np.bincount(inv, pw * m[:, x], n) for x in range(3)], 1) / P_[:, None]; nn = np.stack([np.bincount(inv, pw * nf[:, x], n) for x in range(3)], 1); nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9); R = np.sqrt(np.bincount(inv, pw * ((m - mid3[inv]) ** 2).sum(1), n) / P_) * 1.4 + .05; tw = np.bincount(inv, two, n) > 0
        c['heaps'] = _f(np.concatenate([mid3, nn, P_[:, None], np.where(tw, -R, R)[:, None]], 1)); c['start'] = np.ascontiguousarray(start, np.int32); c['face'] = np.ascontiguousarray(face, np.int32); c['tex'] = np.ascontiguousarray(tex, np.int32); c['heap'] = np.ascontiguousarray(inv, np.int32); c['give'] = _f(np.concatenate([give, lm[:, None]], 1)); c['area'] = _f(area); c['cdf'] = _f(cdf)
        op = np.full(W * H, -1, np.int32); j = tex >= 0; op[tex[j]] = np.flatnonzero(j); of = np.full(nt, -1, np.int32); of[face[~j]] = np.flatnonzero(~j); c['op'], c['of'] = op, of
        lib.glow_second(nv, nt, W, H, _p(c['page'], F), _p(c['pts'], F), n, _p(c['heaps'], F), _p(c['start'], I32), _p(c['face'], I32), _p(c['tex'], I32), _p(c['heap'], I32), _p(c['give'], F), _p(c['area'], F), _p(c['cdf'], F), _p(op, I32), _p(of, I32)); return len(face), n
    def sun(s, X, wide=.04, spp=16, threads=2, seed=1):
        """how much of the sun each of these level spots sees, 0 to 1"""
        X = _f(X); o = np.zeros(len(X), np.float32); lib.glow_sun(len(X), _p(X, F), C.c_float(wide), spp, threads, C.c_uint32(seed), _p(o, F)); return o
    def points(s, X, N, spp=64, depth=6, threads=2, seed=1, lone=None):
        X, N = _f(X), _f(N); lone = None if lone is None else np.ascontiguousarray(lone, np.uint8); o = np.zeros((len(X), 3), np.float32); b = np.zeros(len(X), np.float32)
        lib.glow_points(len(X), _p(X, F), _p(N, F), None if lone is None else lone.ctypes.data_as(C.c_void_p), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(b, F)); return o, b
    def sh(s, X, spp=256, depth=6, threads=2, seed=1):
        X = _f(X); o = np.zeros((len(X), 4, 3), np.float32); b = np.zeros(len(X), np.float32)
        lib.glow_sh(len(X), _p(X, F), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(b, F)); return o, b
    def image(s, eye, R, f, W, H, c=None, spp=16, depth=5, threads=2, seed=1):
        """R: rows right, down, forward (a camera as in photogrammetry: x right, y down, z forward) in the scene's axes"""
        cam = _f(np.concatenate([np.ravel(eye), np.ravel(R)])); o, a, n = (np.zeros((H, W, 3), np.float32) for _ in range(3)); z = np.zeros((H, W), np.float32); cx, cy = c or (W / 2, H / 2)
        lib.glow_image(W, H, _p(cam, F), C.c_float(f), C.c_float(cx), C.c_float(cy), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(a, F), _p(n, F), _p(z, F)); return o, a, n, z
def denoise(col, alb=None, nrm=None, lightmap=False):
    import pyoidn as O
    col = np.ascontiguousarray(col, np.float32); out = np.zeros_like(col)
    with O.Device() as d:
        d.commit()
        with O.Filter(d, O.OIDN_FILTER_TYPE_RT_LIGHTMAP if lightmap else O.OIDN_FILTER_TYPE_RT) as f:
            f.set_image(O.OIDN_IMAGE_COLOR, col, O.OIDN_FORMAT_FLOAT3); keep = []
            if alb is not None: a = np.ascontiguousarray(alb, np.float32); keep.append(a); f.set_image(O.OIDN_IMAGE_ALBEDO, a, O.OIDN_FORMAT_FLOAT3)
            if nrm is not None: n = np.ascontiguousarray(nrm, np.float32); keep.append(n); f.set_image(O.OIDN_IMAGE_NORMAL, n, O.OIDN_FORMAT_FLOAT3)
            f.set_image(O.OIDN_IMAGE_OUTPUT, out, O.OIDN_FORMAT_FLOAT3)
            if not lightmap: f.set_bool('hdr', True)
            f.commit(); f.execute()
        e = d.get_error()
        if e: print('oidn', e)
    return out
def look(eye, at, up=(0, 1, 0)):
    f = np.array(at, float) - eye; f /= np.linalg.norm(f); r = np.cross(f, up); r /= np.linalg.norm(r); return np.array([r, -np.cross(r, f), f])
def tone(c, ex=1.0):
    """linear light → 8-bit picture through the filmic curve three.js uses (ACES, as its ACESFilmicToneMapping)"""
    c = np.clip(c * ex / .6, 0, None); A = np.array([[.59719, .35458, .04823], [.076, .90834, .01566], [.0284, .13383, .83777]]); B = np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]])
    v = c @ A.T; v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .432951) + .238081); v = np.clip(v @ B.T, 0, 1); return (np.where(v <= .0031308, 12.92 * v, 1.055 * v ** (1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
