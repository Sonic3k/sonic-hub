"""plain walls and ceilings without what grain was left in their light (van-bao-507/data/rt/even.c, built beside glow.c)"""
import ctypes, gzip, json, struct, numpy as np; LIB = '/home/claude/nh/rt/libeven.so'
def evenout(pl, im, runs, rim=10, along=10):
    """runs: [(materials, facing: None | 'down', how wide (texels), what counts as a real step of the light (stops))]"""
    lib = ctypes.CDLL(LIB); tri = pl.tri; t = np.maximum(tri, 0); m = pl.m; ci = np.where(tri >= 0, m['C'][m['T'][t, 0]], -1).astype(np.int32); names = np.array([n.split('#')[0] for n in m['mats']]); down = m['N'][m['T'][t, 0], 1] < -.9
    q = np.ascontiguousarray(np.log2(np.maximum(im, 1e-7)).astype(np.float32)); P = lambda a, c: a.ctypes.data_as(ctypes.POINTER(c)); F = ctypes.c_float; o = im.copy()
    for mats, face, ss, sr in runs: on = np.isin(names, mats)[m['M'][t]] & (tri >= 0) & (down if face == 'down' else ~down); on = np.ascontiguousarray(on.astype(np.uint8)); lib.even(tri.shape[1], tri.shape[0], P(q, F), P(ci, ctypes.c_int32), P(on, ctypes.c_uint8), rim, along, F(ss), F(sr), 2); w = on > 0; o[w] = 2. ** q[w]
    return o
def behind(pl, r, c, X, N, near=.12):
    """which of these spots lie right behind something (a picture, a shelf, a sofa's back): nobody sees them, and the light they were given must not get into their neighbours'  (pip install embreex)"""
    from embreex.rtcore_scene import EmbreeScene; from embreex.mesh_construction import TriangleMesh
    m = pl.m; Q = m['P'][m['T']].astype(np.float32); sc = EmbreeScene(); TriangleMesh(sc, Q); q = sc.run((X + N * .001).astype(np.float32), N.astype(np.float32), output=1); d, f = q['tfar'], q['primID']; F = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0])
    back = (f >= 0) & (d < .6) & ((F[np.maximum(f, 0)] * N).sum(1) > 0); o = np.zeros(pl.tri.shape, bool); o[r, c] = (d < near) | back; return o          # (back: it lies within a beam or a cupboard that stands against the wall)
def head(path): b = gzip.decompress(open(path, 'rb').read()); return json.loads(b[8:8 + struct.unpack('<I', b[4:8])[0]])
