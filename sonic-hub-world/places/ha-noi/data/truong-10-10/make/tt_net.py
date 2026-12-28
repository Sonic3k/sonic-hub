"""python3 tt_net.py [out]: the net he walks on in the school, read off the shapes themselves (engine/city/walknet.js reads it: up to three floors one over the other). The reckoning is Văn Miếu's (buildings/van-mieu/data/make/walk.c), told to keep fourteen surfaces a cell in place of six:
sed 's/#define K 6/#define K 14/' walk.c > walk14.c; gcc -O3 -march=native -shared -fPIC walk14.c -o /home/claude/tt/libwalk14.so -lm"""
import sys, json, gzip, struct, math, ctypes as C, numpy as np, cv2; sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']
import tt, tt_boi, tt_town; from kit import Kit
L = C.CDLL('/home/claude/tt/libwalk14.so'); FP = lambda a: a.ctypes.data_as(C.c_void_p); K = 14; G = -13.4 + tt_town.LIFT
CELL = .2; U0, V0, W, H = -32.4, -8.8, 544, 254; LOW, STEP, TOP = -.5, .05, 7.3
SOFT = ('bebe', 'toe', 'moc', 'phuhuynh', 'rembe', 'reu', 'reud', 'vong', 'mon', 'mass', 'blade', 'luoi', 'luoit', 'man', 'rem'); FLOOR = ('gach40', 'sannuoc', 'bathtile', 'bat', 'go', 'sanxanh', 'da', 'san', 'xm', 'pave', 'buoc', 'co', 'datdo', 'dat')
def loc(m):
    Q = np.stack([m['P'][:, 0], -m['P'][:, 2], m['P'][:, 1]], 1).astype(np.float32); n = [x.split('#')[0] for x in m['mats']]; hard = np.array([x not in SOFT for x in n]); st = np.array([x in FLOOR for x in n]); return np.ascontiguousarray(Q[m['T']].reshape(-1, 9)), np.ascontiguousarray((st[m['M']] * 1 + hard[m['M']] * 2).astype(np.uint8))
def mask(poly): im = np.zeros((H, W), np.uint8); q = ((np.array(poly, float) * [1, -1] - [U0, V0]) / CELL * 16 - 8).round().astype(np.int32); cv2.fillPoly(im, [q.reshape(-1, 1, 2)], 1, 8, 4); return im > 0
def net(ms, r=.20):
    F = np.full((H, W, K), -99, np.float32); B = np.zeros((H, W, K), np.uint8); T = [loc(m) for m in ms]
    for p, k in T: L.floors(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F))
    for p, k in T: L.ways(len(p), FP(p), FP(k), W, H, C.c_float(U0), C.c_float(V0), C.c_float(CELL), FP(F), FP(B), C.c_float(r), C.c_float(.36), C.c_float(1.62))
    o = np.argsort(-F, axis=2, kind='stable'); F = np.take_along_axis(F, o, 2); B = np.take_along_axis(B, o, 2); ok = (F > -90) & (F < TOP)
    for k in range(1, K):
        for j in range(k): ok[..., k] &= ~((F[..., j] > -90) & (F[..., j] - F[..., k] < 1.62) & (F[..., j] - F[..., k] > .001))
    return F, ok & (B == 0)
def trunks(F, ok, trees):
    yy, xx = np.mgrid[0:H, 0:W]
    for x, z, k, h in trees: r = {'xa-cu': .42}.get(k, .20) + .18; n = ((xx + .5) * CELL + U0 - x) ** 2 + ((yy + .5) * CELL + V0 + z) ** 2 < r * r; ok[n] &= F[n] > 2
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
            for k in range(K): i = b + k; m = g[i] & ~seen[i] & (f[i] - f[a] < .5) & (f[i] - f[a] > -.58); j = np.unique(i[m]); seen[j] = True; nx.append(j)
        cur = np.concatenate(nx)
    return seen.reshape(H, W, K)
def codes(F, seen):
    """the floors of each cell from below up, three at most"""
    o = np.where(seen, F, np.inf); o = np.sort(o, axis=2)
    for k in range(1, K): same = np.isfinite(o[..., k]) & (o[..., k] - o[..., k - 1] < .3); o[..., k - 1][same] = np.inf; o = np.sort(o, axis=2)
    n = np.isfinite(o).sum(2); print('floors a cell at most', n.max(), 'cells of four', int((n > 3).sum())); return [np.where(np.isfinite(o[..., k]), np.round((np.where(np.isfinite(o[..., k]), o[..., k], 0) - LOW) / STEP), 0).clip(0, 255).astype(np.uint8) for k in range(3)]
def show(nm, own, c):
    im = np.zeros((H, W * 3, 3), np.uint8)
    for k in range(3): q = im[:, W * k:W * (k + 1)]; q[own] = (50, 50, 50); m = c[k] > 0; q[m] = np.stack([np.full(m.sum(), 90), np.clip(c[k][m].astype(int) * (9 if k == 0 else 2), 0, 255), np.full(m.sum(), 200)], 1)
    cv2.imwrite(f'/home/claude/tt/shots/net-{nm}.png', cv2.resize(im[::-1], None, fx=1.15, fy=1.15, interpolation=cv2.INTER_NEAREST))
def main(out):
    kit = lambda f: (lambda k: (f(k), k.done())[1])(Kit(lm=4)); D, A = {}, []; at = [0]; ring = mask(tt_town.RING); fld = mask([(31.4, -41.2), (75.7, -41.2), (75.7, 8.05), (31.4, 8.05)]); base = [kit(tt.nha), kit(tt.trong), kit(tt.basin)]
    def put(name, box, own=None, floors=(), shut=None):
        c0, r0, c1, r1 = box; cut = lambda a: a[r0:r1, c0:c1].tobytes(); e = dict(box=[int(v) for v in box]); add = lambda b: (at.append(at[-1] + len(b)), A.append(b), at[-2])[2]
        if shut is not None: e['shut'] = add(cut(shut.astype(np.uint8)))
        else:
            e['own'] = add(cut(own.astype(np.uint8)))
            for k, c in zip(('lo', 'hi', 'top'), floors): e[k] = add(cut(c)) if c.any() or k == 'lo' else None
            e = {k: v for k, v in e.items() if v is not None}
        D[name] = e
    def boxof(m): q, p = np.nonzero(m); return p.min(), q.min(), p.max() + 1, q.max() + 1
    seeds = [(-14., 0.), (12., 5.), (-22., -27.), (16., -20.), (3., -10.), (60., -5.), (45., -10.)]; got = {}
    for name, ms, trees in (('tt-dat', base + [kit(tt.dat_)], tt.OLDT), ('tt-co', base + [kit(tt.co_), kit(tt.nhab)], tt.NEWT)):
        F, ok = net(ms); trunks(F, ok, trees); s = flood(F, ok, ring, [q for q in seeds]); got[name] = codes(F, s); show(name, ring, got[name])
        print(name, 'open', [round(float((c > 0).sum()) * CELL ** 2) for c in got[name]], 'm2')
    put('tt-nha', boxof(ring), ring, [np.where(fld, 0, c) for c in got['tt-dat']])
    for n in ('tt-dat', 'tt-co'): put(n, boxof(fld), fld, got[n][:1])
    F, ok = net(base + [kit(tt.dat_), kit(tt.nhab)]); trunks(F, ok, tt.NEWT); c = codes(F, flood(F, ok, ring, seeds))[0]; put('tt-nhab', boxof(fld), shut=fld & (c == 0) & (got['tt-dat'][0] > 0))
    hall = mask([(tt.HL[0], tt.HL[1]), (tt.HL[2], tt.HL[1]), (tt.HL[2], tt.HL[3]), (tt.HL[0], tt.HL[3])])
    F, ok = net(base + [kit(tt_boi.ban)]); c = codes(F, flood(F, ok, ring, seeds[:5]))[0]; put('tt-ban', boxof(hall), shut=hall & (c == 0) & (got['tt-dat'][0] > 0)); print('ban left', round(float((hall & (c > 0)).sum()) * CELL ** 2), 'm2')
    be = mask([(-29.4, -36.), (-.02, -36.), (-.02, -19.4), (-29.4, -19.4)]); F, ok = net(base + [kit(tt.dat_), kit(tt_boi.boi)]); trunks(F, ok, tt.OLDT); c = codes(F, flood(F, ok, ring, seeds)); put('tt-boi', boxof(be), be, c); show('tt-boi', ring, c); print('open at the pool in a lesson', [round(float((be & (q > 0)).sum()) * CELL ** 2) for q in c], 'm2')      # (who stands and swims there takes his place: a layer of its own, all three floors)
    lop = mask([(tt.CR[0], tt.CR[1]), (tt.CR[2], tt.CR[1]), (tt.CR[2], tt.CR[3]), (tt.CR[0], tt.CR[3])]); F, ok = net(base + [kit(tt.dat_), kit(tt_boi.lop)]); trunks(F, ok, tt.OLDT); c = codes(F, flood(F, ok, ring, seeds)); put('tt-lop', boxof(lop), lop, c); show('tt-lop', ring, c); print('open in the class-room in a lesson', [round(float((lop & (q > 0)).sum()) * CELL ** 2, 1) for q in c], 'm2, else', [round(float((lop & (q > 0)).sum()) * CELL ** 2, 1) for q in got['tt-dat']])
    x = np.array([tt_town.reg(u, -v) for u in (U0, U0 + W * CELL) for v in (V0, V0 + H * CELL)]); head = dict(cell=CELL, at=list(tt.PLACE[:2]), turn=tt.PLACE[2], u0=U0, v0=V0, w=W, h=H, low=round(G + LOW, 3), step=STEP, box=[round(float(q), 2) for q in (*x.min(0), *x.max(0))], layers=D); j = json.dumps(head, separators=(',', ':')).encode(); j += b' ' * (-(8 + len(j)) % 8)
    b = gzip.compress(b'NETZ' + struct.pack('<I', len(j)) + j + b''.join(A), 9, mtime=0); open(out, 'wb').write(b); print(out, round(len(b) / 1000, 1), 'kB', head['box'])
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/tt/out/tt-di.bin')
