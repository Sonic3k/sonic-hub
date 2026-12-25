"""The trees: where they stand (off the views from the air and the panoramas), what kind, how high → cay.json rows [u, v, kind, height, dice]; and the city's own tree shapes laid out as
shades for the light (treeset). Kinds (data/city/make/trees/trees.py): 0 xà cừ 1 sấu 2 bàng 3 bằng lăng 4 phượng 5 hoa sữa 6 sao đen 7 liễu 8 lộc vừng 9 cau vua 10 muồng 11 đa 15 muỗm 16 nhãn 17 đại 18 cau"""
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
# read off the panoramas of 6/3/2018 (they stand some three metres and a half farther north than their own numbers say): the crooked trees close to the middle path, over which the dice had laid great crowns; the old si east of it; the two bare
# frangipani behind the wall at the middle gate; the arecas in the garden west of the last courts; and off the street's of 10/2018 the two si by the four pillars
BESIDE = [(-3.6, 73.8, 16, 10.2, .21), (-3.1, 83.6, 16, 9.6, .47), (6.5, 73.4, 16, 10.5, .83), (6.0, 83.2, 1, 11.6, .36), (7.8, 93.6, 16, 9.8, .05), (6.3, 102.1, 1, 10.8, .71), (-7.6, 66.5, 15, 11.0, .12), (12.2, 94.4, 11, 13.5, .58), (5.4, 37.0, 1, 12.4, .93), (-3.4, 33.5, 16, 9.0, .29), (-4.0, 48.0, 16, 8.8, .64), (6.6, 51.5, 16, 8.6, .17), (-3.8, 22.5, 16, 8.4, .88),
          (-6.6, 58.4, 17, 4.9, .33), (9.0, 58.4, 17, 4.9, .77), (-19.8, 219.7, 18, 7.4, .15), (-17.9, 225.5, 18, 8.2, .60), (-20.7, 228.6, 18, 7.0, .42), (-26.4, 225.5, 18, 8.6, .90), (-8.0, -29.2, 11, 14.0, .52), (9.0, -30.6, 11, 14.2, .07),
          (-21.0, 116.8, 1, 11.6, .35), (21.7, 116.1, 15, 12.0, .66), (13.4, 107.2, 15, 13.0, .41), (9.2, 104.8, 1, 14.2, .82)]
GONE = [(-10.4, -29.6), (12.6, -29.4), (15.6, 92.9), (16.6, 145.1), (16.6, 125.6), (-14.1, 118.1), (-14.1, 145.1), (6.1, 113.6), (14.4, 113.6)]                                          # (what stood in the list for them)
def loai(rows):
    """not all of them sấu: old muỗm that part low and lean, nhãn with round dark crowns, as the photographs of the courts show between the sấu (which tree is which is guessed). As high as they stand over the walls in the panoramas"""
    known = {(u, v) for u, v, *_ in KNOWN}; o = []
    for u, v, k, h, r in rows:
        yard = -32 < u < 38 and -4 < v < 300
        if (abs(u - 1.2) < 7.3 and -4 < v < 112 and (u, v) not in known) or any(math.hypot(u - a, v - b) < .6 for a, b in GONE): continue
        if k == 1:
            q = (r * 97.13) % 1; a, b = ((.30, .30) if h >= 12.4 else (.24, .60)) if yard else (.18, .34)
            if q < a: k, h = 15, round(h * (.80 if yard else .90), 1)
            elif q < b and h < 13.6: k, h = 16, round(min(h * .76, 10.0), 1)
        o.append([u, v, k, h, r])
    return o + [list(q) for q in BESIDE]
def shapes():
    """the city's tree shapes (data/city/make/trees/trees.py): wood and the dark insides of the lumps corner by corner (places in mm, what each is: 0, 2 wood, 1 a palm's leaf, 4 the inside), the sprays of leaves a row each (middle, two half sides); colours as roots"""
    b = gzip.open(CITY + 'trees.bin').read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n])['at']; at = 8 + n; g = lambda k, t, c: np.frombuffer(b, t, h[k][1], at + h[k][0]).reshape(-1, c) if c > 1 else np.frombuffer(b, t, h[k][1], at + h[k][0]); return json.load(open(CITY + 'trees.json'))['trees'], g('pos', np.int16, 3) / 1000., g('nor', np.int8, 4)[:, 3], (g('col', np.uint8, 4)[:, :3] / 255.) ** 2, np.cumsum(g('idx', np.int16, 1).astype(int)), g('mid', np.int16, 3) / 1000., g('lay', np.int8, 10)[:, :6] / 90., (g('hue', np.uint8, 4)[:, :3] / 255.) ** 2
def treeset(rows):
    """the trees as the light finds them: Kit.done()'s own form, no light of their own written down"""
    from tk import OX, OZ, TURN, G
    meta, pos, kind, col, idx, mid, lay, hue = shapes(); a0 = math.radians(TURN); P, T, M, K = [], [], [], []; nv = 0
    of = {}; [of.setdefault(t['k'], []).append(t) for t in meta]                                  # (as many shapes as a kind has, chosen as the page does: engine/city/trees.js, variant)
    for u, v, k, h, r in rows:
        t = of[int(k)][min(len(of[int(k)]) - 1, int((r * 5.3) % 1 * len(of[int(k)])))]; v0, n, i0, ni, _ = t['at']; c0, nc = t['cards']; s = h / t['h']; a = r * 6.2832; c, q = math.cos(a), math.sin(a); U, V = lay[c0:c0 + nc, :3] * .70, lay[c0:c0 + nc, 3:] * .70       # (a card of leaves with holes in it is slow to follow light through: here each is as much smaller as its holes are large, and whole)
        X = mid[c0:c0 + nc]; p = np.concatenate([pos[v0:v0 + n], np.stack([X - U - V, X + U - V, X + U + V, X - U + V], 1).reshape(-1, 3)]) * s; w = np.stack([p[:, 0] * c + p[:, 2] * q, p[:, 1], p[:, 2] * c - p[:, 0] * q], 1) + [OX + u * math.cos(a0) - v * math.sin(a0), G + (.1 if v > -26 else 0), OZ - u * math.sin(a0) - v * math.cos(a0)]
        S = idx[i0:i0 + ni].reshape(-1, 3); L = np.arange(nc)[:, None] * 4 + n; T.append(np.concatenate([S, np.concatenate([L + [0, 1, 3], L + [1, 2, 3]], 1).reshape(-1, 3)]) + nv); kd = kind[v0:v0 + n][S[:, 0]]; M.append(np.r_[((kd == 1) | (kd == 4)).astype(int), np.ones(2 * nc, int)]); P.append(w); K.append(np.concatenate([col[v0:v0 + n], np.repeat(hue[c0:c0 + nc], 4, 0)])); nv += len(p)
    P, T, M, K = (np.concatenate(q) for q in (P, T, M, K))
    # (a colour a face: the tracer sorts its materials by it, so there are only a few)
    f0 = T[:, 0]; KK = K.copy(); KK[T.ravel()] = np.repeat(np.round(K[f0] * 8) / 8 + .02, 3, 0); return dict(P=P, N=np.zeros((len(P), 3)), U=np.zeros((len(P), 2)), L=np.zeros((len(P), 2)), C=np.full(len(P), -1), T=T, M=M, K=KK, D=np.full(len(T), -1), nodes=[], solids=[], lamps=[], tag=np.zeros(len(T), object), mats=['vocay', 'lacay'], charts=np.zeros((0, 3)))
if __name__ == '__main__':
    import pickle
    from vuon import *
    g = TK(); core(g); c = g.done(); g = TK(); hoc(g); h = g.done(); g = TK(seed=8); vuongiam(g, 'd'); v = g.done(); g = TK(seed=8); vuongiam(g, 'c'); v2 = g.done(); g = TK(seed=9); hovan(g, 'b'); w = g.done(); g = TK(seed=9); hovan(g, 'c'); w2 = g.done()
    rows = plan([c, h, v2, v, w2, w]); json.dump(rows, open('cay.json', 'w')); print(len(rows)); t = treeset(rows); print('leaves and wood:', len(t['T']))
