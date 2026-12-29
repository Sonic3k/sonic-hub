#!/usr/bin/env python3
"""The lanes of the divided streets as they are painted. kerbs.py reads where a roadway's kerbs lie and what lines stand between them, but the bake shared the width out among the lanes the map counts, as evenly as the lines let it: on Hawthorne
Boulevard, where the first lane lies two metres off the bed and the last hugs the walk, every line came out half a metre to two metres aside, on half of its length. Here each roadway is read once more, by itself, on the aerial picture of 2022
(NAIP, U.S. Geological Survey, public domain, 0.6 m a point):
     BENCH_CACHE=<bench.py's> python3 lanes.py read        in the folder that keeps the pictures (n_<i>_<j>.jpg) → lanes_read.json, which world.py lays (LANES_READ)
   · the picture is straightened along the roadway's line, and the line's own wander against the road (the map is drawn by hand) taken out, by laying each fifty metres on the whole
   · over all its length, crossings left out, how much lighter each hand's breadth is than what lies 0.8 m to either side of it: a broken line comes out as a peak a third as high as a solid one. The same for how yellow it is
   · the map says how many lanes there are; of the peaks between the two kerbs those are the lines that part them which leave no strong peak over, and no lane narrower than 2.75 m or wider than 3.9 (4.6 beside a kerb: the gutter is in it). A yellow
     line 0.9 m and more from the left kerb is the left edge: a strip of paint or bare road lies between (`m`); a last strip of 1.4 to 3.4 m beyond the last lane is for parked cars or cycles (`p`)
   · kept only where every line was found and little is left to doubt (SURE); elsewhere what the bake had stays"""
import itertools, json, math, os, pickle, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); FILE = os.path.join(HERE, 'lanes_read.json')
T, S, STEP, O, SIDE, SURE = 500, 1667, 0.5, np.arange(-24, 24.01, 0.1), 8, -1.3
PICS = {}


def pic(i, j):
    import cv2
    if (i, j) not in PICS:
        if len(PICS) > 24: PICS.pop(next(iter(PICS)))
        f = 'n_%d_%d.jpg' % (i, j); PICS[(i, j)] = cv2.imread(f).astype(np.float32) if os.path.exists(f) else None
    return PICS[(i, j)]
def sample(X, Z):
    import cv2
    A = np.full(X.shape + (3,), np.nan, np.float32); I, J = np.floor(X / T).astype(int), np.floor(Z / T).astype(int)
    for i, j in {(int(a), int(b)) for a, b in zip(I.ravel()[::5], J.ravel()[::5])}:
        p = pic(i, j)
        if p is None: continue
        m = (I == i) & (J == j); w = cv2.remap(p, ((X - i * T) * S / T - .5).astype(np.float32), ((Z - j * T) * S / T - .5).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); A[m] = w[m]
    return A
def smooth(v, n):
    if len(v) <= 2 * n: n = max(3, len(v) // 2 | 1)
    if len(v) < 7: return v
    K = np.hanning(n + 2)[1:-1]; K /= K.sum(); return np.convolve(np.r_[2 * v[0] - v[n // 2:0:-1], v, 2 * v[-1] - v[-2:-n // 2 - 1:-1]], K, 'valid')
def shifted(R, d):
    n, m = R.shape; i = np.arange(m)[None] + d[:, None] * 10; j = np.clip(np.floor(i).astype(int), 0, m - 2); f = np.clip(i - j, 0, 1); r = np.arange(n)[:, None]; return R[r, j] * (1 - f) + R[r, j + 1] * f
def wander(R, l, r, most=2.0, slow=1.1):
    """how far right of the drawn line the road runs, from half metre to half metre: for every eight metres how well what lies there fits the whole's cross-section at each shift, and of all the ways through them the one that fits best and turns least (a tenth of a metre
    aside costs a fifth of a perfect fit: a road does not jump, and where a lane's line is taken for the next one's it would)"""
    n = len(R); d = np.zeros(n); sel = (O > l + .8) & (O < r - .8); U = np.arange(-most, most + .01, .1)
    if n < 70 or not sel.any(): return d
    C = np.arange(20, n - 19, 16); Q = np.stack([R[max(0, c - 24):c + 24].mean(0) for c in C])
    for _ in range(4):
        ref = shifted(R, d).mean(0); ref = ref - ref[sel].mean(); nr = float(np.linalg.norm(ref[sel])) + 1e-6; G = np.zeros((len(C), len(U)))
        for a, u in enumerate(U):
            q = np.roll(Q, -int(round(u * 10)), 1)[:, sel]; q = q - q.mean(1, keepdims=True); G[:, a] = q @ ref[sel] / (np.linalg.norm(q, axis=1) + 2.0) / nr - .06 * abs(u)
        P_ = slow * np.abs(U[:, None] - U[None]); T_ = G[0].copy(); back = []
        for k in range(1, len(C)):
            M = T_[None] - P_; j = M.argmax(1); back.append(j); T_ = M[np.arange(len(U)), j] + G[k]
        j = int(T_.argmax()); way = [j]
        for q in reversed(back): j = int(q[j]); way.append(j)
        e = np.interp(np.arange(n), C, U[way[::-1]]); K = np.hanning(43); K /= K.sum(); e = np.convolve(np.pad(e, 21, mode='edge'), K, 'valid'); done = np.abs(e - d).max() < .05; d = e
        if done: break
    return d


def section(P, l, r, n):
    """a roadway drawn along P, its kerbs l and r metres from that line, of n lanes by the map → (its strips' letters, how wide each is, how sure, lines not found, [[metres along, how far right the road runs], …], the peaks left over)"""
    s = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; q = np.arange(0, s[-1], STEP)
    if len(q) < 16: return None
    X, Z = smooth(np.interp(q, s, [p[0] for p in P]), 41), smooth(np.interp(q, s, [p[1] for p in P]), 41); dx, dz = np.gradient(X), np.gradient(Z); h = np.hypot(dx, dz) + 1e-9; nx, nz = -dz / h, dx / h
    A = sample(X[:, None] + nx[:, None] * O[None], Z[:, None] + nz[:, None] * O[None]); k = int(min(3.0, s[-1] * .12) / STEP); A = A[k:len(A) - k]
    if not np.isfinite(A).mean() > .98: return None
    V = np.nan_to_num(A.mean(2)); B = np.nan_to_num((A[:, :, 1] + A[:, :, 2]) / 2 - A[:, :, 0]); R, Y = np.zeros_like(V), np.zeros_like(V)      # (B: how yellow)
    R[:, SIDE:-SIDE] = V[:, SIDE:-SIDE] - np.maximum(V[:, :-2 * SIDE], V[:, 2 * SIDE:]); Y[:, SIDE:-SIDE] = B[:, SIDE:-SIDE] - np.maximum(B[:, :-2 * SIDE], B[:, 2 * SIDE:]); R, Y = np.clip(R, -4, 26), np.clip(Y, -4, 40)
    d = wander(R, l, r); A = shifted(R, d); p = np.sort(A, 0)[int(len(A) * .05):].mean(0); y = shifted(Y, d).mean(0); K = np.array([.25, .5, .25]); p, y = np.convolve(p, K, 'same'), np.convolve(y, K, 'same'); inn = (O > l) & (O < r); noise = float(np.median(np.abs(p[inn] - np.median(p[inn]))))
    top = lambda v, i: v[i] == v[i - 3:i + 4].max(); C = [(float(O[i]), float(p[i])) for i in range(3, len(O) - 3) if l + .7 < O[i] < r - .9 and top(p, i) and p[i] > max(.45, np.median(p[inn]) + 2.2 * noise)]; yel = [i for i in range(3, len(O) - 3) if l - .5 < O[i] < l + 3.8 and top(y, i) and y[i] > 2.5]; left, pre, wid = l, '', []
    if yel:
        i = max(yel, key=lambda i: y[i])
        if O[i] - l >= .9: left = float(O[i]); pre = 'm'; wid = [left - l]
    C = [c for c in C if c[0] > left + 1.6]; p0 = float(np.median(sorted([c[1] for c in C], reverse=True)[:max(1, n - 1)])) if C else 1.0; best = None
    cost = lambda v, edge: 0.0 if 2.75 <= v <= (4.6 if edge else 3.9) else (2.75 - v) * 2.2 if v < 2.75 else (v - (4.6 if edge else 3.9)) * .9
    if len(C) > 11: return None
    for park in (0, 1):
        for take in range(0, min(len(C), n - 1 + park) + 1):
            for c in itertools.combinations(C, take):
                E = [left] + [x for x, _ in c] + [r]; miss = n - 1 + park - take; w = [v - u for u, v in zip(E, E[1:])]; v_ = sum(min(1, g / p0) for _, g in c) - .7 * sum(min(1, g / p0) for x, g in C if (x, g) not in c) - .65 * miss - .3 * park
                if park and (len(w) < 2 or not 1.4 <= w[-1] <= 3.4): continue
                parts = [1] * len(w)
                for _ in range(miss): k_ = max(range(len(w) - park), key=lambda i: w[i] / parts[i]); parts[k_] += 1
                D = [v / t for v, t in zip(w, parts) for _ in range(t)]; v_ -= sum(cost(v, i in (0, len(D) - 1)) for i, v in enumerate(D[:len(D) - park]))
                if best is None or v_ > best[0]: best = (v_, D, park, miss, c)
    if best is None: return None
    v_, D, park, miss, c = best; at = [i for i in range(0, len(d), 40)] + [len(d) - 1]; bend = [[round((i + k) * STEP, 1), round(float(d[i]), 2)] for i in at]; bend = bend if max(abs(b[1]) for b in bend) >= .12 else []
    return pre + 'f' * (len(D) - park) + 'p' * park, [round(x, 2) for x in wid + D], round(v_ - (n - 1), 2), miss, bend, [round(x, 1) for x, g in C if (x, g) not in c and g > .5 * p0]


def read():
    import world as WD
    W = pickle.load(open(os.path.join(os.environ['BENCH_CACHE'], 'W.pkl'), 'rb')) if os.environ.get('BENCH_CACHE') else WD.World(sys.argv[2:]); K = json.load(open(os.path.join(HERE, 'kerbs_read.json')))['roadways']; out, no = {}, 0; far = 0
    for w in sorted(K):
        tg, nd = W.ways.get(w, ({}, [])); P = [W.xz[n] for n in nd if n in W.xz]; n = (tg.get('lanes') or '').split(';')[0]
        if len(P) < 2 or not n.isdigit() or not 1 <= int(n) <= 9: continue
        g = section(P, K[w][0][0], K[w][0][1], int(n))
        if g is None: no += 1; continue
        out[w] = [g[0], g[1], g[2], g[3], g[4]] + ([g[5]] if g[5] else [])
    good = {w: v for w, v in out.items() if v[3] == 0 and v[2] >= SURE}
    json.dump({'note': "the lanes of the divided streets' roadways as read off the aerial picture (NAIP, U.S. Geological Survey, public domain) by lanes.py: a way of the map → [its strips from its left kerb to its right one (m: beside the yellow line, f: a lane, p: for parked cars or cycles), how wide each is, m, how sure (0: every line found, nothing over), [[metres along it, how far to the right of its drawn line the road runs there], …]]. Read by a rule, not by eye; what kerbs_seen.json has comes first",
               'ways': {w: [v[0], v[1], v[2], v[4]] for w, v in sorted(good.items())}}, open(FILE, 'w'), separators=(',', ':')); print(len(K), 'roadways,', len(out), 'read,', no, 'without a picture,', len(good), 'kept')
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'read': pickle.dump(read(), open('/tmp/lanes-all.pkl', 'wb'))
