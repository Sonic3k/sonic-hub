"""python3 fill.py : houses that stood in 2016 and have no footprint (torn down since, or never drawn): out of the heights alone, cut into lots the way their neighbours lie → ../out/houses2.npz, as houses.npz with these after the others (src 3)"""
import numpy as np, cv2, pickle, time, math; import base as B; from frame import *
OUT = '../out/'; BL = 400.; MG = 24.; R = 1.
def main():
    t0 = time.time(); z = np.load(OUT + 'houses.npz'); xy, off, h = z['xy'].astype(float), z['off'], z['h']; n = len(off) - 1; lo = np.minimum.reduceat(xy, off[:-1]); hi = np.maximum.reduceat(xy, off[:-1]); D = pickle.load(open(OUT + 'roads.pkl', 'rb')); W = [(o['p'], dict(big=9., mid=7., small=5.).get(o['kind'], 2.4) if o['kind'] != 'alley' else 2.2) for o in D['streets'] + D['alleys'] + D['rest']]
    seen = len(D['streets']) + len(D['alleys'])                                        # (the ways he goes; a house further than 26 m from all of them is only seen over others' roofs)
    wl = np.array([p.min(0) for p, _ in W]); wh = np.array([p.max(0) for p, _ in W]); x0, z0 = np.floor(lo.min(0) / BL).astype(int); x1, z1 = np.ceil(hi.max(0) / BL).astype(int); e = np.roll(xy, -1, 0) - xy; last = off[1:] - 1; e[last] = xy[off[:-1]] - xy[last]; el = np.hypot(*e.T); ph = np.exp(4j * np.arctan2(e[:, 1], e[:, 0])) * el; mid = xy + e / 2; P_, H_, big = [], [], 0; order = {}; cx = np.floor((lo + hi) / 2 / BL).astype(int); rng = np.random.default_rng(3)
    for i in range(x0, x1):
        for j in range(z0, z1):
            o = np.array([i * BL - MG, j * BL - MG]); N = int((BL + 2 * MG) / R); S = np.nonzero((lo[:, 0] < o[0] + N) & (hi[:, 0] > o[0]) & (lo[:, 1] < o[1] + N) & (hi[:, 1] > o[1]) & (h >= 2.))[0]; g = np.stack(np.meshgrid(np.arange(N) + .5, np.arange(N) + .5), -1) + o; H = B.height(g)
            if (H > 3).sum() < 200: continue
            m = np.zeros((N, N), np.uint8); q = lambda p: np.round((p - o) * 16 - 8).astype(np.int32)
            for a in S: cv2.fillPoly(m, [q(xy[off[a]:off[a + 1]])], 1, cv2.LINE_8, 4)
            m = cv2.dilate(m, np.ones((3, 3), np.uint8)); w = np.nonzero((wl[:, 0] < o[0] + N) & (wh[:, 0] > o[0]) & (wl[:, 1] < o[1] + N) & (wh[:, 1] > o[1]))[0]
            for a in w: cv2.polylines(m, [q(W[a][0])], False, 1, max(1, int(round(W[a][1]))), cv2.LINE_8, 4)
            un = ((H > 2.8) & (m == 0)).astype(np.uint8); un = cv2.morphologyEx(un, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); nc, lab, st, cen = cv2.connectedComponentsWithStats(un, connectivity=4)
            # the way the houses lie, felt out over the block
            f = np.zeros((N, N), np.complex64); k = np.nonzero((mid[:, 0] > o[0]) & (mid[:, 0] < o[0] + N) & (mid[:, 1] > o[1]) & (mid[:, 1] < o[1] + N))[0]; c = np.floor(mid[k] - o).astype(int); np.add.at(f, (c[:, 1], c[:, 0]), ph[k])
            for a in w:
                p = W[a][0]; d = np.diff(p, axis=0); L = np.hypot(*d.T)
                for u in range(len(d)):
                    for v in np.arange(3, L[u], 6.): c = (p[u] + d[u] * v / max(L[u], 1e-6) - o).astype(int); 0 <= c[0] < N and 0 <= c[1] < N and f.__setitem__((c[1], c[0]), f[c[1], c[0]] + 10 * np.exp(4j * math.atan2(d[u][1], d[u][0])))
            fr = cv2.GaussianBlur(f.real, (0, 0), 14) + cv2.GaussianBlur(f.real, (0, 0), 45) * .3; fi = cv2.GaussianBlur(f.imag, (0, 0), 14) + cv2.GaussianBlur(f.imag, (0, 0), 45) * .3
            for a in range(1, nc):
                ar = st[a, 4]
                if ar < 16: continue
                X, Y, w_, h_ = st[a, :4]; sub = lab[Y:Y + h_, X:X + w_] == a; ys, xs = np.nonzero(sub); hh = H[Y:Y + h_, X:X + w_][sub]; cx_, cy_ = cen[a]; pts = np.stack([xs + X + .5, ys + Y + .5], 1)
                mr = cv2.minAreaRect(pts.astype(np.float32)); fill = ar / max(1., (mr[1][0] + 1) * (mr[1][1] + 1))
                if ar > 420 and fill > .74 and min(mr[1]) > 13:             # one large house
                    if not (0 <= cx_ + o[0] - i * BL < BL and 0 <= cy_ + o[1] - j * BL < BL): continue
                    cn = max(cv2.findContours(cv2.copyMakeBorder(sub.astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); p = cv2.approxPolyDP(cn, 2.2, True)[:, 0].astype(float) + [X - .5, Y - .5]; p = cv2.boxPoints(((mr[0][0], mr[0][1]), (mr[1][0] + 1, mr[1][1] + 1), mr[2])) if fill > .86 or len(p) < 4 else p; P_.append(np.asarray(p, float) + o); H_.append(float(np.percentile(hh, 65))); big += 1; continue
                t = math.atan2(fi[int(cy_), int(cx_)], fr[int(cy_), int(cx_)]) / 4; U = np.array([math.cos(t), math.sin(t)]); V = np.array([-U[1], U[0]])
                # a lot is narrow along the nearer way: fronts of 4 to 5 m, houses 9 to 13 deep
                far = 1e9
                if len(w):
                    best = (1e9, None); far = 1e9
                    for b in w:
                        if wl[b, 0] > cx_ + o[0] + 40 or wh[b, 0] < cx_ + o[0] - 40 or wl[b, 1] > cy_ + o[1] + 40 or wh[b, 1] < cy_ + o[1] - 40: continue
                        p = W[b][0]; d = np.diff(p, axis=0); s = np.clip(((np.array([cx_, cy_]) + o - p[:-1]) * d).sum(1) / np.maximum((d * d).sum(1), 1e-6), 0, 1); r = np.hypot(*(p[:-1] + d * s[:, None] - np.array([cx_, cy_]) - o).T); u = int(np.argmin(r)); far = min(far, r[u]) if b < seen else far; r[u] < best[0] and (best := (r[u], d[u]))
                    if best[1] is not None and abs(best[1] @ V) > abs(best[1] @ U): U, V = V, -U
                deep = far - .5 * max(mr[1]) > 24; lw, ld = (rng.uniform(8.5, 11.), rng.uniform(11., 14.5)) if deep else (rng.uniform(4.1, 5.2), rng.uniform(9.5, 13.)); a_, b_ = pts @ U, pts @ V; a0, b0 = a_.min() - .5, b_.min() - .5; nu, nv = max(1, round((a_.max() + .5 - a0) / lw)), max(1, round((b_.max() + .5 - b0) / ld)); lw, ld = (a_.max() + .5 - a0) / nu, (b_.max() + .5 - b0) / nv; cu, cv_ = np.minimum(((a_ - a0) / lw).astype(int), nu - 1), np.minimum(((b_ - b0) / ld).astype(int), nv - 1); key = cu * 1000 + cv_
                for kk in np.unique(key):
                    s = key == kk; m_ = s.sum()
                    if m_ < 11 or m_ < .28 * lw * ld: continue
                    ua, ub, va, vb = a_[s].min() - .5, a_[s].max() + .5, b_[s].min() - .5, b_[s].max() + .5; iu, iv = divmod(int(kk), 1000)
                    # where the lump goes on into the next lot the wall between them stands on the line
                    if ua < a0 + iu * lw + 1.2: ua = a0 + iu * lw
                    if ub > a0 + (iu + 1) * lw - 1.2: ub = a0 + (iu + 1) * lw
                    if va < b0 + iv * ld + 1.2: va = b0 + iv * ld
                    if vb > b0 + (iv + 1) * ld - 1.2: vb = b0 + (iv + 1) * ld
                    if m_ < .55 * (ub - ua) * (vb - va): qa, qb = np.percentile(a_[s], [12, 88]); ra, rb = np.percentile(b_[s], [12, 88]); ua, ub, va, vb = max(ua, qa - 1), min(ub, qb + 1), max(va, ra - 1), min(vb, rb + 1)
                    if ub - ua < 2.4 or vb - va < 2.4: continue
                    c = np.array([(ua + ub) / 2, (va + vb) / 2]); ctr = U * c[0] + V * c[1] + o
                    if not (i * BL <= ctr[0] < (i + 1) * BL and j * BL <= ctr[1] < (j + 1) * BL): continue
                    P_.append(np.array([U * ua + V * va, U * ub + V * va, U * ub + V * vb, U * ua + V * vb]) + o); H_.append(float(np.percentile(hh[s], 62)))
        if (i - x0) % 6 == 0: print(i - x0, 'of', x1 - x0, len(P_), 'houses,', big, 'large', round(time.time() - t0), 's', flush=True)
    A = lambda p: abs(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])) / 2; ln = np.array([len(p) for p in P_]); np.savez(OUT + 'houses2.npz', xy=np.concatenate([z['xy'], np.concatenate(P_).astype(np.float32)]), off=np.r_[off, off[-1] + np.cumsum(ln)], h=np.r_[h, np.array(H_, np.float32)], h9=np.r_[z['h9'], np.array(H_, np.float32)], area=np.r_[z['area'], np.array([A(p) for p in P_], np.float32)], src=np.r_[z['src'], np.full(len(P_), 3, np.uint8)]); print(len(P_), 'more', round(time.time() - t0), 's')
if __name__ == '__main__': main()
