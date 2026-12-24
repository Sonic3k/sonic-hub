"""The trees: where they stand (off the views from the air and the panoramas), what kind, how high → cay.json rows [u, v, kind, height, dice]; and the city's own tree shapes laid out as
shades for the light (treeset). Kinds (data/city/make/trees.py): 0 xà cừ 1 sấu 2 bàng 3 bằng lăng 4 phượng 5 hoa sữa 6 sao đen 7 liễu 8 lộc vừng 9 cau vua 10 muồng 11 đa"""
import numpy as np, cv2, json, math, sys, gzip, struct
sys.path.insert(0, '/home/claude/vm'); sys.path.insert(0, '/home/claude/vm/make')
CITY = '/home/claude/sonic-hub/sonic-hub-world/dist/world/ha-noi/city/'
def top(ms, box, s=4):
    """what lies uppermost at each spot, seen from above: the materials' names and the picture of their numbers"""
    from tk import OX, OZ, TURN, G
    a = math.radians(TURN); E = np.array([math.cos(a), -math.sin(a)]); N = np.array([-math.sin(a), -math.cos(a)]); u0, v0, u1, v1 = box; im = np.zeros((int((v1 - v0) * s), int((u1 - u0) * s)), np.int32); names = ['-']; Q, H, I = [], [], []
    for m in ms:
        P = m['P']; d = np.stack([P[:, 0] - OX, P[:, 2] - OZ], 1); uv = np.stack([d @ E, d @ N], 1); T = m['T']; b = len(names); names += m['mats']; Q.append(uv[T]); H.append(P[T][:, :, 1].mean(1) - G); I.append(m['M'] + b)
    Q, H, I = np.concatenate(Q), np.concatenate(H), np.concatenate(I); o = np.argsort(H, kind='stable'); X = ((Q[..., 0] - u0) * s * 16).round().astype(np.int32); Y = ((v1 - Q[..., 1]) * s * 16).round().astype(np.int32)
    for k in o: cv2.fillConvexPoly(im, np.stack([X[k], Y[k]], 1), int(I[k]), 8, 4)
    return names, im
def crowns(day, box, s=4):
    from uvsat import get
    im = get(day, *box, s, grid=False).astype(np.float32); b, g, r = im[..., 0], im[..., 1], im[..., 2]; l = im.mean(-1); leaf = ((g - r) > -4) & ((g - b) > -26) & (l < 118) & (l > 22); return leaf.astype(np.float32), cv2.GaussianBlur(l, (0, 0), 1.6 * s)
KNOWN = [                                                          # those that photographs show standing where they stand
 (-19.5, 8.5, 11, 17), (22.5, 9.0, 11, 13), (-11.5, 51.5, 1, 11.5), (14.3, 50.7, 1, 12), (-9.2, 15, 1, 11), (8.6, 16, 1, 12), (-8.0, 28, 1, 12.5), (9.6, 30, 1, 12), (-9.6, 42, 1, 11), (11.0, 41, 1, 11.5), (-22.5, 47, 1, 12), (25, 48, 0, 15), (-24, 58, 1, 12), (27, 57, 1, 11), (28.8, 12, 1, 11), (-28.2, 27, 1, 9), (31.0, 30, 1, 9),
 (-8.2, 73, 1, 12), (9.6, 74, 1, 11.5), (-7.6, 86, 1, 12.5), (10.4, 87, 1, 13), (-8.4, 97.5, 1, 11), (9.6, 98, 1, 12), (26.5, 106, 11, 15), (-24, 104.5, 1, 13), (-22, 70, 1, 11), (26, 70, 1, 12), (-28.6, 86, 1, 9.5), (33.4, 86, 1, 9.5), (-8.8, 106.6, 1, 11), (10.4, 106.8, 1, 11.5),
 (-19.6, 153.6, 1, 13), (15.6, 153.2, 1, 13.5), (-37.2, 116, 1, 12), (-37.6, 134, 1, 13), (-37.4, 151, 1, 12), (34.2, 117, 1, 12), (34.6, 134, 1, 13), (34.8, 151, 1, 12.5),
 (30.4, 166, 1, 13), (33.2, 176, 0, 15), (30.6, 187, 1, 12.5), (32.8, 197, 1, 13), (30.8, 208, 1, 13.5), (34.6, 215, 1, 12), (21.2, 196, 1, 10), (21.6, 210, 1, 10.5), (-21.6, 197, 1, 10.5), (-22, 211, 1, 11), (-33, 199, 1, 13), (-34.4, 211, 0, 15), (-26.4, 161.5, 1, 10),
 (19.6, 225.6, 11, 18.5), (33.4, 262, 1, 13), (31.4, 274, 0, 16), (34.6, 285, 1, 13), (29.8, 294, 1, 13), (15, 297.4, 1, 12), (0, 297.4, 1, 12.5), (-14, 295.8, 1, 12), (-33.4, 291, 1, 13), (-36.6, 279, 0, 15), (-37.2, 266, 1, 13), (-34.6, 249, 1, 12), (35.6, 243, 1, 12.5), (-34.8, 230.4, 9, 7), (-31.6, 247, 9, 7.5),
 (-20, -29.0, 11, 14.5), (-10.4, -29.6, 0, 16), (12.6, -29.4, 0, 16.5), (22.0, -30.2, 11, 13), (-15.6, -24.2, 1, 12), (11.0, -24.6, 1, 12.5), (-26.6, -23.9, 1, 12), (24.4, -25.2, 1, 12.5), (-29.4, -9.6, 1, 11), (29.0, -11, 1, 11), (-24, -4.6, 1, 10), (22.6, -5.2, 1, 10)]
def plan(ms):
    rng = np.random.default_rng(20); rows = [(u, v, k, round(h * (1.22 if k in (0, 1) and v > -4 else 1.08 if k == 11 else 1.), 1)) for u, v, k, h in KNOWN]
    ISLE = (-24, -124, 22, -86)
    def fill(box, inside, kinds, wts, r, hs, days=('2008-10-13', '2017-12-19'), dens=.55, s=4, extra=None):
        names, t = top(ms, box, s); ok = np.isin(t, [i for i, n in enumerate(names) if n in ('co', 'dat')]).astype(np.uint8); ok = cv2.erode(ok, np.ones((int(1.6 * s) | 1,) * 2, np.uint8)); L = sum(cv2.GaussianBlur(crowns(d, box, s)[0], (0, 0), 1.4 * s) for d in days) / len(days); u0, v0, u1, v1 = box; pts = []
        yy, xx = np.nonzero((ok > 0) & (L > dens)); o = np.argsort(-L[yy, xx] - .5 * rng.random(len(yy)))
        for i in o:
            u, v = u0 + (xx[i] + .5) / s, v1 - (yy[i] + .5) / s
            if inside and cv2.pointPolygonTest(np.array(inside, np.float32), (u, v), True) < 1.2: continue
            if ISLE[0] < u < ISLE[2] and ISLE[1] < v < ISLE[3]: continue
            if any(abs(q[0] - u) < 14 and abs(q[1] - v) < 14 and math.hypot(q[0] - u, q[1] - v) < r * (1.25 if q[2] in (0, 11) else 1) * (.75 if q[2] == 9 else 1) for q in rows + pts): continue
            k = int(rng.choice(kinds, p=np.array(wts) / sum(wts))); pts.append((round(u, 1), round(v, 1), k, round(float(rng.uniform(*hs[k])), 1)))
        rows.extend(pts); return len(pts)
    HS = {0: (14, 18), 1: (12.5, 16.5), 2: (9, 11), 3: (6, 7.5), 4: (8, 9.5), 5: (12, 15), 7: (6.5, 8.5), 9: (6.5, 9), 10: (8, 10), 11: (12, 16)}
    from vuon import BOX, RING_HV
    n1 = fill((-42, 0, 40, 302), [(-31, -1), (33, -1), (36, 112), (38, 300), (-40, 295), (-39, 112), (-31, 112)], [1, 5, 10], [6, 1, 1], 7.8, HS, dens=.62); n2 = fill((-110, -26, -31, 296), BOX, [0, 1, 11, 10, 5, 4, 3, 9], [3, 5, 1.4, 2, 2, .7, 1.0, .8], 7.2, HS, dens=.50); n3 = fill((-58, -170, 71, -45), RING_HV, [1, 7, 3, 10], [3, 3, 1.6, 1.5], 6.2, {**HS, 1: (8, 11)}, days=('2008-10-13', '2017-07-31'), dens=.50)
    rows += [(-9, -106, 11, 13), (3.5, -108.5, 11, 14.5), (-13.6, -97.5, 11, 11), (9.6, -112.4, 1, 9), (-2.6, -97.0, 1, 8.5), (8.4, -103.4, 3, 7), (-3.8, -114.6, 10, 8)]; print('trees:', len(KNOWN), 'known,', n1, 'in the courts,', n2, 'in the garden,', n3, 'by the lake')
    return [[*r, round(float(rng.random()), 3)] for r in rows]
def shapes():
    b = gzip.open(CITY + 'trees.bin').read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n]); at = 8 + n; g = lambda k, t: np.frombuffer(b, t, h['at'][k][1], at + h['at'][k][0]); return json.load(open(CITY + 'trees.json'))['trees'], g('pos', np.int16).reshape(-1, 3), g('nor', np.int8).reshape(-1, 4), g('uv', np.int16).reshape(-1, 2), g('col', np.uint8).reshape(-1, 4), g('idx', np.uint16)
def treeset(rows):
    """the trees as the light finds them: Kit.done()'s own form, no light of their own written down"""
    from tk import OX, OZ, TURN, G
    meta, pos, nor, uv, col, idx = shapes(); a0 = math.radians(TURN); P, N, U, T, M, K = [], [], [], [], [], []; nv = 0
    for u, v, k, h, r in rows:
        i = int(k) * 2 + (0 if (r * 5.3) % 1 < .5 else 1); t = meta[i]; v0, n, i0, ni = t['at']; s = h / t['h']; a = r * 6.2832; c, q = math.cos(a), math.sin(a); p = pos[v0:v0 + n] / 1000. * s; w = np.stack([p[:, 0] * c + p[:, 2] * q, p[:, 1], p[:, 2] * c - p[:, 0] * q], 1); X = OX + u * math.cos(a0) - v * math.sin(a0); Z = OZ - u * math.sin(a0) - v * math.cos(a0); w = w + [X, G + (.1 if v > -26 else 0), Z]; kd = np.round(nor[v0:v0 + n, 3]).astype(int); f = uv[v0:v0 + n] / 4096.
        fr = f - np.floor(f); A = np.where((kd > 2)[:, None], np.stack([.5 + .5 * f[:, 0], .5 * (1 - f[:, 1])], 1), np.where((kd > 1)[:, None], np.stack([.5 * f[:, 0], .5 + .25 * (1 - f[:, 1])], 1), np.where((kd > 0)[:, None], np.stack([.5 * f[:, 0], .5 * (1 - f[:, 1])], 1), np.stack([.002 + .49 * fr[:, 0], .752 + .24 * fr[:, 1]], 1)))); A[:, 1] = 1 - A[:, 1]
        tr = idx[i0:i0 + ni].reshape(-1, 3).astype(int); P.append(w); N.append(np.zeros((n, 3))); U.append(A); T.append(tr + nv); M.append((kd[tr[:, 0]] > 0).astype(int)); K.append((col[v0:v0 + n, :3] / 255.) ** 2 * (col[v0:v0 + n, 3:4] / 255.) ** 1); nv += n
    P, N, U, T, M, K = (np.concatenate(q) for q in (P, N, U, T, M, K)); KQ = np.round(K * 6) / 6 + .02
    # a card of leaves with holes in it is slow to follow light through: here each is as much smaller as its holes are large, and whole
    q = T[M == 1]; vs = np.unique(q); par = np.arange(len(P)); 
    for _ in range(3):
        for a_, b_ in ((0, 1), (1, 2), (2, 0)): lo = np.minimum(par[q[:, a_]], par[q[:, b_]]); np.minimum.at(par, q[:, a_], lo); np.minimum.at(par, q[:, b_], lo)
    root = par[vs]; uq, inv = np.unique(root, return_inverse=True); n_ = np.bincount(inv); c = np.stack([np.bincount(inv, P[vs, k]) / n_ for k in range(3)], 1); P[vs] = c[inv] + (P[vs] - c[inv]) * .62
    # (a colour a face: the tracer sorts its materials by it, so there are only a few)
    f0 = T[:, 0]; KK = K.copy(); KK[T.ravel()] = np.repeat(np.round(K[f0] * 8) / 8 + .02, 3, 0); return dict(P=P, N=N, U=U, L=np.zeros((len(P), 2)), C=np.full(len(P), -1), T=T, M=M, K=KK, D=np.full(len(T), -1), nodes=[], solids=[], lamps=[], tag=np.zeros(len(T), object), mats=['vocay', 'lacay'], charts=np.zeros((0, 3)))
if __name__ == '__main__':
    import pickle
    from vuon import *
    g = TK(); core(g); c = g.done(); g = TK(); hoc(g); h = g.done(); g = TK(seed=8); vuongiam(g, 'd'); v = g.done(); g = TK(seed=8); vuongiam(g, 'c'); v2 = g.done(); g = TK(seed=9); hovan(g, 'b'); w = g.done(); g = TK(seed=9); hovan(g, 'c'); w2 = g.done()
    rows = plan([c, h, v2, v, w2, w]); json.dump(rows, open('cay.json', 'w')); print(len(rows)); t = treeset(rows); print('leaves and wood:', len(t['T']))
