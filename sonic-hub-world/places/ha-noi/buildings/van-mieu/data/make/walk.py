"""python3 walk.py <out>: the net he walks on in and round the temple, read off the shapes themselves: every face one could stand on, less what stands between knee and brow, as far as he can get from
the street a step at a time (engine/city/walknet.js reads it)"""
import sys, os, json, gzip, struct, math, ctypes as C, numpy as np, cv2; sys.path.insert(0, '/home/claude/vm/make')
from canh import *; import bay, cay, noi
L = C.CDLL('/home/claude/vm/make/libwalk.so'); FP = lambda a: a.ctypes.data_as(C.c_void_p); K = 6
U0, V0, W, H, CELL = -111., -172., 732, 1904, .25; LOW, STEP = -.5, .05
SOFT = ('toc', 'labui', 'sung', 'hoado', 'hoavang', 'hoatim', 'hoahong', 'leaves', 'lathong', 'longden', 'ngu', 'coto', 'sao', 'nen', 'daydo', 'thamdo', 'lanho', 'hoabui', 'hoa2', 'mach', 'machsoc')
WATER = ('nuoc', 'nuocxanh', 'nuocden', 'rui', 'ruido', 'mep', 'voi', 'voicu', 'dacu', 'song', 'buc', 'rao', 'raoden', 'sonphang')
def loc(m):
    a = math.radians(TURN); c, s = math.cos(a), math.sin(a); P = m['P']; dx, dz = P[:, 0] - OX, P[:, 2] - OZ; Q = np.stack([dx * c - dz * s, -dx * s - dz * c, P[:, 1] - G], 1).astype(np.float32); n = m['mats']; hard = np.array([x.split('#')[0] not in SOFT for x in n]); st = np.array([x.split('#')[0] not in SOFT + WATER for x in n]); R = Q[m['T']]; up = (R[..., 2].min(1) > 2.6) & (np.abs(R[..., 0].mean(1) - .3) < 4.4) & (np.abs(R[..., 1].mean(1) - 110.6) < 4.4); return R[~up].reshape(-1, 9), (st[m['M']] * 1 + hard[m['M']] * 2).astype(np.uint8)[~up]      # (nobody climbs the pavilion: its beams, rails and roofs are more layers than a cell holds)
def mask(poly, d=0): im = np.zeros((H, W), np.uint8); q = ((np.array(poly, float) - [U0, V0]) / CELL * 16 - 8).round().astype(np.int32); cv2.fillPoly(im, [q.reshape(-1, 1, 2)], 1, 8, 4); return im > 0
def net(ms, r=.21):
    F = np.full((H, W, K), -99, np.float32); B = np.zeros((H, W, K), np.uint8); T = [loc(m) for m in ms]
    for p, k in T: p = np.ascontiguousarray(p); L.floors(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F))
    for p, k in T: p = np.ascontiguousarray(p); L.ways(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F), FP(B), C.c_float(r), C.c_float(.41), C.c_float(1.62))
    o = np.argsort(-F, axis=2, kind='stable'); F = np.take_along_axis(F, o, 2); B = np.take_along_axis(B, o, 2); ok = (F > -90) & (F < 11)
    for k in range(1, K):                                          # (what lies less than a man's height under another floor is no floor)
        for j in range(k): ok[..., k] &= ~((F[..., j] > -90) & (F[..., j] - F[..., k] < 1.62) & (F[..., j] - F[..., k] > .001))
    return F, ok & (B == 0)
def trunks(F, ok, rows):
    for u, v, k, h, _ in rows:
        r = {11: .75, 0: .48, 1: .34, 9: .30}.get(int(k), .28) * h / 13 + .18; p0, q0 = (u - U0) / CELL, (v - V0) / CELL; n = int(r / CELL) + 1; yy, xx = np.mgrid[max(0, int(q0) - n):min(H, int(q0) + n + 1), max(0, int(p0) - n):min(W, int(p0) + n + 1)]; m = ((xx + .5 - p0) ** 2 + (yy + .5 - q0) ** 2) * CELL ** 2 < r * r; ok[yy[m], xx[m]] &= F[yy[m], xx[m]] > 3
def flood(F, ok, own, seeds):
    """as far as he gets a step at a time: up .44, down .55"""
    n = H * W * K; f = F.reshape(-1); g = (ok & own[..., None]).reshape(-1); seen = np.zeros(n, bool); st = []
    for u, v in seeds:
        q, p = int((v - V0) / CELL), int((u - U0) / CELL); 
        for k in range(K):
            i = (q * W + p) * K + k
            if g[i] and f[i] < 1.2 and not seen[i]: seen[i] = True; st.append(i)
    cur = np.array(st, np.int64)
    while len(cur):
        nx = []
        for d in (K, -K, W * K, -W * K):
            c = cur + d; good = (c >= 0) & (c < n)
            if abs(d) == K: good &= ((cur // K) % W + (1 if d > 0 else -1)) == np.where(good, (c // K) % W, -9)
            b = (c // K) * K; a = cur[good]; b = b[good]
            for k in range(K): i = b + k; m = g[i] & ~seen[i] & (f[i] - f[a] < .44) & (f[i] - f[a] > -.55); j = np.unique(i[m]); seen[j] = True; nx.append(j)
        cur = np.concatenate(nx)
    return seen.reshape(H, W, K)
def codes(F, seen):
    o = np.where(seen, F, np.nan); lo = np.full((H, W), np.nan); hi = lo.copy()
    for k in range(K - 1, -1, -1): z = o[..., k]; m = ~np.isnan(z); a = m & np.isnan(lo); lo[a] = z[a]; b = m & ~a & (z - lo > 1.6) & np.isnan(hi); hi[b] = z[b]
    c = lambda z: np.where(np.isnan(z), 0, np.round((np.nan_to_num(z) - LOW) / STEP)).clip(0, 255).astype(np.uint8); return c(lo), c(hi)
def main(out):
    kit = lambda f, *a, seed=5: (lambda g: (f(g, *a), g.done())[1])(TK(seed=seed)); rows = cay.loai(json.load(open('/home/claude/vm/make/cay.json'))); c = kit(lambda g: (core(g), noi.do_(g), noi.biada(g))); hh, dd = kit(lambda g: (hoc(g), noi.hocdo(g), noi.hoctuong(g))), kit(dung); D, A = {}, []; at = 0
    TEMPLE = [(-32.7, -25.4), (30.7, -27.5), (31.5, -6.7), (31.6, -3.6), (34.1, 61.9), (36.1, 112.0), (37.2, 156.7), (38.7, 222.0), (39.1, 230.1), (38.4, 299.2), (36.4, 302.3), (-29.9, 297.0), (-34.6, 296.7), (-40.7, 296.1), (-42.3, 256.4), (-37.9, 256.3), (-38.5, 227.8), (-38.3, 222.6), (-38.5, 190.0), (-39.2, 158.2), (-40.4, 112.3), (-31.5, 112.3), (-31.0, 63.9), (-31.8, -1.5), (-31.9, -4.4)]
    LAST = [(-38.6, 225.6), (39.2, 226.6), (39.1, 230.1), (38.4, 299.2), (36.4, 302.3), (-29.9, 297.0), (-40.7, 296.1), (-42.3, 256.4), (-37.9, 256.3)]
    def put(name, own, lo, hi=None, shut=False):
        nonlocal at
        q, p = np.nonzero(own); r0, r1, c0, c1 = q.min(), q.max() + 1, p.min(), p.max() + 1; e = dict(box=[int(c0), int(r0), int(c1), int(r1)]); cut = lambda a: a[r0:r1, c0:c1].tobytes()
        if shut: e['shut'] = at; A.append(cut(own.astype(np.uint8))); at += len(A[-1])
        else:
            e['own'] = at; A.append(cut(own.astype(np.uint8))); at += len(A[-1]); e['lo'] = at; A.append(cut(lo)); at += len(A[-1])
            if hi is not None and hi.any(): e['hi'] = at; A.append(cut(hi)); at += len(A[-1])
        D[name] = e; print(name, e['box'], 'open' if not shut else 'shut', int((lo > 0).sum() if not shut else own.sum()), 'upper', int((hi > 0).sum()) if hi is not None else 0, flush=True)
    st = [(0, -14), (-20, -5), (0, 20), (0, 85), (0, 172), (26, 190), (-27, 190), (0, 224)]
    o = mask(TEMPLE); F, ok = net([c, hh]); trunks(F, ok, rows); s = flood(F, ok, o, st + [(-1.5, 245)]); lo, hi = codes(F, s); last = mask(LAST); put('vm', o & ~last, lo, hi); put('vm-hoc', o & last, lo, hi); keepF, keepS = F, s
    F, ok = net([c, dd]); trunks(F, ok, rows); s2 = flood(F, ok, o, st); lo2, hi2 = codes(F, s2); put('vm-dung', o & last, lo2, hi2)
    g0 = mask(BOX) & ~o
    for k in 'abcd': F, ok = net([kit(vuongiam, k, seed=8), c]); trunks(F, ok, rows); s = flood(F, ok, g0, [(-60, -10), (-60, 100), (-50, 200), (-46, 230), (-46, 270), (-44, 245)]); lo_, hi_ = codes(F, s); put('vm-vuon-' + k, g0, lo_)
    l0 = mask(RING_HV)
    for k in 'abc': F, ok = net([kit(hovan, k, seed=9)]); trunks(F, ok, rows); s = flood(F, ok, l0, [(6, -58), (30, -72), (-15, -60), (3, -52)]); lo_, hi_ = codes(F, s); put('vm-ho-' + k, l0, lo_)
    # the pavements outside, from the walls and fences to the city's own (he.py): joined to it over half a pace, never out on the roadway
    import he; S, _ = he.strips(); a = math.radians(TURN); inv = lambda P: [((x - OX) * math.cos(a) - (z - OZ) * math.sin(a), -(x - OX) * math.sin(a) - (z - OZ) * math.cos(a)) for x, z in P]; hm = np.zeros((H, W), bool); rd = hm.copy()
    for p, _n in S: hm |= mask(inv(p.exterior.coords))
    for t_, _o, p in he.lay((0, 2, 7), 1900, -540, 2150, -20):
        for q in getattr(p, 'geoms', [p]):
            if q.geom_type == 'Polygon': rd |= mask(inv(q.exterior.coords))
    hm = cv2.dilate(hm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0; hm &= ~o & ~g0 & ~l0 & ~rd; F, ok = net([c, kit(vuongiam, 'd', seed=8), kit(he.he, seed=12)]); trunks(F, ok, rows); no = (F < -90).all(2); F[..., 0] = np.where(no, .13, F[..., 0]); ok[..., 0] |= no; ok &= F < .6; lo_, hi_ = codes(F, ok & hm[..., None]); put('vm-he', hm, lo_)
    for k, f in bay.SETS.items():                                   # what was set out only closes cells
        p, kd = loc(kit(f, seed=11)); B = np.zeros((H, W, K), np.uint8); f_ = np.full((H, W, K), -99, np.float32); f_[..., 0] = G0; q = np.ascontiguousarray(p); L.ways(len(q), FP(q), FP(kd), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(f_), FP(B), C.c_float(.21), C.c_float(.30), C.c_float(1.62)); b = B[..., 0] > 0
        for a_, b_, v0, v1 in (bay.LUONG if k[:4] == 'bay-' else []) + (bay.NGANG if k == 'bay-d' else []): b |= mask([(a_, v0), (b_, v0), (b_, v1), (a_, v1)])      # (nobody walks through the beds along the well)
        if b.any(): put('vm-' + k, b, None, shut=True)
    x = np.array([spot(u, v) for u in (U0, U0 + W * CELL) for v in (V0, V0 + H * CELL)]); head = dict(cell=CELL, at=[OX, OZ], turn=TURN, u0=U0, v0=V0, w=W, h=H, low=G + LOW, step=STEP, box=[round(float(q), 2) for q in (*x.min(0), *x.max(0))], layers=D); j = json.dumps(head, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8)
    b = gzip.compress(b'NETZ' + struct.pack('<I', len(j)) + j + b''.join(A), 9, mtime=0); open(out, 'wb').write(b); print(out, len(b) // 1000, 'kB'); np.savez_compressed('/home/claude/vm/make/walk.npz', lo=lo, hi=hi, lo2=lo2)
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/vm/out/vm-di.bin')
