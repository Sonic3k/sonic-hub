"""python3 tn_net.py <out>: the net he walks on in the school, read off the shapes themselves (engine/city/walknet.js reads it; the reckoning is Văn Miếu's: buildings/van-mieu/data/make/walk.c)"""
import sys, json, gzip, struct, math, ctypes as C, numpy as np, cv2; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']
import tn, tn_town; from kit import Kit
L = C.CDLL('/home/claude/tn/libwalk.so'); FP = lambda a: a.ctypes.data_as(C.c_void_p); K = 6; G = -13.4
CELL = .2; U0, V0, W, H = -52.2, -41.0, 348, 292; LOW, STEP = -.5, .05
SOFT = ('reu', 'reud', 'chu', 'redflag', 'mass', 'blade', 'leaves'); NOFLOOR = ('concrete', 'tin', 'mt', 'dat#0')
def loc(m):
    P = m['P']; Q = np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).astype(np.float32); n = [x.split('#')[0] for x in m['mats']]; hard = np.array([x not in SOFT for x in n]); st = np.array([x not in SOFT + NOFLOOR for x in n]); R = Q[m['T']]; return np.ascontiguousarray(R.reshape(-1, 9)), np.ascontiguousarray((st[m['M']] * 1 + hard[m['M']] * 2).astype(np.uint8))
def mask(poly): im = np.zeros((H, W), np.uint8); q = ((np.array(poly, float) * [1, -1] - [U0, V0]) / CELL * 16 - 8).round().astype(np.int32); cv2.fillPoly(im, [q.reshape(-1, 1, 2)], 1, 8, 4); return im > 0
def net(ms, r=.20):
    F = np.full((H, W, K), -99, np.float32); B = np.zeros((H, W, K), np.uint8); T = [loc(m) for m in ms]
    for p, k in T: L.floors(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F))
    for p, k in T: L.ways(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F), FP(B), C.c_float(r), C.c_float(.36), C.c_float(1.62))
    o = np.argsort(-F, axis=2, kind='stable'); F = np.take_along_axis(F, o, 2); B = np.take_along_axis(B, o, 2); ok = (F > -90) & (F < 2.)
    for k in range(1, K):
        for j in range(k): ok[..., k] &= ~((F[..., j] > -90) & (F[..., j] - F[..., k] < 1.62) & (F[..., j] - F[..., k] > .001))
    return F, ok & (B == 0)
def trunks(ok, trees):
    yy, xx = np.mgrid[0:H, 0:W]
    for x, z, k, h in trees: r = {'da': .7, 'xa-cu': .42}.get(k, .20) + .18; ok[((xx + .5) * CELL + U0 - x) ** 2 + ((yy + .5) * CELL + V0 + z) ** 2 < r * r] = False
def flood(F, ok, own, seeds):
    n = H * W * K; f = F.reshape(-1); g = (ok & own[..., None]).reshape(-1); seen = np.zeros(n, bool); st = []
    for u, z in seeds:
        q, p = int((-z - V0) / CELL), int((u - U0) / CELL)
        for k in range(K):
            i = (q * W + p) * K + k
            if g[i] and f[i] < .9 and not seen[i]: seen[i] = True; st.append(i)
    cur = np.array(st, np.int64); assert len(cur), 'nowhere to begin'
    while len(cur):
        nx = []
        for d in (K, -K, W * K, -W * K):
            c = cur + d; good = (c >= 0) & (c < n)
            if abs(d) == K: good &= ((cur // K) % W + (1 if d > 0 else -1)) == np.where(good, (c // K) % W, -9)
            b = (c // K) * K; a = cur[good]; b = b[good]
            for k in range(K): i = b + k; m = g[i] & ~seen[i] & (f[i] - f[a] < .56) & (f[i] - f[a] > -.62); j = np.unique(i[m]); seen[j] = True; nx.append(j)
        cur = np.concatenate(nx)
    return seen.reshape(H, W, K)
def codes(F, seen):
    o = np.where(seen, F, np.nan); lo = np.full((H, W), np.nan)
    for k in range(K - 1, -1, -1): z = o[..., k]; m = ~np.isnan(z) & np.isnan(lo); lo[m] = z[m]
    return np.where(np.isnan(lo), 0, np.round((np.nan_to_num(lo) - LOW) / STEP)).clip(0, 255).astype(np.uint8)
def main(out):
    kit = lambda f: (lambda k: (f(k), k.done())[1])(Kit(lm=4)); D, A = {}, []; at = 0; own = mask(tn_town.RING)
    for name, ms, trees in (('tn-xua', [kit(tn.xua), kit(tn.xua_lop)], tn.TREES), ('tn-nay', [kit(tn.nay)], tn.TREES2)):
        F, ok = net(ms); trunks(ok, trees); s = flood(F, ok, own, [(-10., 10.), (14.6, -11.4), (-14., 18.)]); lo = codes(F, s); q, p = np.nonzero(own); r0, r1, c0, c1 = q.min(), q.max() + 1, p.min(), p.max() + 1; cut = lambda a: a[r0:r1, c0:c1].tobytes()
        e = dict(box=[int(c0), int(r0), int(c1), int(r1)], own=at); A.append(cut(own.astype(np.uint8))); at += len(A[-1]); e['lo'] = at; A.append(cut(lo)); at += len(A[-1]); D[name] = e; print(name, 'open', round(float((lo > 0).sum()) * CELL ** 2), 'm2 of', round(float(own.sum()) * CELL ** 2)); im = np.zeros((H, W, 3), np.uint8); im[own] = (50, 50, 50); im[lo > 0] = np.stack([np.full((lo > 0).sum(), 90), np.clip(lo[lo > 0].astype(int) * 9, 0, 255), np.full((lo > 0).sum(), 200)], 1); cv2.imwrite(f'/home/claude/tn/shots/net-{name}.png', cv2.resize(im[::-1], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST))
    x = np.array([tn_town.reg(u, -v) for u in (U0, U0 + W * CELL) for v in (V0, V0 + H * CELL)]); head = dict(cell=CELL, at=list(tn.PLACE[:2]), turn=tn.PLACE[2], u0=U0, v0=V0, w=W, h=H, low=G + LOW, step=STEP, box=[round(float(q), 2) for q in (*x.min(0), *x.max(0))], layers=D); j = json.dumps(head, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8)
    b = gzip.compress(b'NETZ' + struct.pack('<I', len(j)) + j + b''.join(A), 9, mtime=0); open(out, 'wb').write(b); print(out, round(len(b) / 1000, 1), 'kB', head['box'])
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/tn/out/tn-di.bin')
