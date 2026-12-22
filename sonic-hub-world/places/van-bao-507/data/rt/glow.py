"""The light of a place, worked out beforehand (glow.c), from Python: arrays in, pictures out."""
import ctypes as C, os, numpy as np, time
HERE = os.path.dirname(os.path.abspath(__file__))
F, I32, U32, U8 = C.POINTER(C.c_float), C.POINTER(C.c_int32), C.POINTER(C.c_uint32), C.POINTER(C.c_uint8)
TWO, SKIP, CUT, THIN, MIRROR, BLIND = 1, 2, 4, 8, 16, 32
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
    def map(s, W, H, tri=None, spp=32, depth=6, threads=2, seed=1, many=None):
        tri = s.cover(W, H) if tri is None else tri; o = np.zeros((H, W, 3), np.float32); b = np.zeros((H, W), np.float32)
        many = None if many is None else np.ascontiguousarray(many, np.uint8)
        lib.glow_map(W, H, _p(tri, I32), None if many is None else many.ctypes.data_as(C.c_void_p), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(b, F)); return o, b, tri
    def points(s, X, N, spp=64, depth=6, threads=2, seed=1):
        X, N = _f(X), _f(N); o = np.zeros((len(X), 3), np.float32); b = np.zeros(len(X), np.float32)
        lib.glow_points(len(X), _p(X, F), _p(N, F), spp, depth, threads, C.c_uint32(seed), _p(o, F), _p(b, F)); return o, b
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
