#!/usr/bin/env python3
"""A street's lanes read way by way, all by itself, off the aerial picture of 2022 (NAIP, U.S. Geological Survey, public domain, 0.6 m a point): the rows of kerbs_seen.json that have an `off` and no `why` came from here (w46). lanes.py reads the
divided streets' roadways and says nothing where it is not sure; kerbs.py takes two-way streets for one width all along. Here each way is taken alone, two-way or one-way:
     python3 follow.py ways <the .osm files>               the map's lines, as world.py has them before anything is read → follow_ways.pkl (needs shapely, as world.py does)
     python3 follow.py read <way,way,…>                    in the folder that keeps the pictures (n_<i>_<j>.jpg) and that file → the rows, to be looked at beside the picture before they go into kerbs_seen.json (needs cv2)
   · the picture is straightened along the map's line. How far the road runs beside that line, metre by metre, is found by laying each ten metres on the whole street's cross-section (its light, its light lines, its yellow lines), the best way
     through all of them (dynamic programming: a road does not jump) — and once more on the cross-section that comes out, until nothing moves
   · on the picture so aligned, each line stands out along the whole street: how much whiter, how much yellower than what lies 0.8 m to either side of it, and over how much of the way it shows (a dash within six metres)
   · where the road may end on each side: where kerbs.py had its kerb, and every place where the ground turns lighter and stays so. A one-way roadway may also begin at a yellow line (paint parts it from the other one)
   · of the ways to share the road out among the lanes the map counts, or one more or less a side, the one whose lines are seen best, with no strong line left over, no lane under 2.6 m or over 4.5 (a parking strip's more at a kerb), the two
     directions' edge yellow, and no lane on ground of another colour than the rest (a bed, the walk)
   · kept (`kept`) only where at most a third of the lines had to be supposed, each of the others shows over half the way, and the yellow edge is seen"""
import itertools, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
DO, DS, H = 0.1, 0.5, 16; O = np.arange(-H, H + DO / 2, DO)


def ridge(I, d=8): R = np.zeros_like(I); R[d:-d] = I[d:-d] - np.maximum(I[:-2 * d], I[2 * d:]); return np.clip(R, -3, 22)
class Strip:
    'the picture along a line: across it 10 cm a row, along it half a metre a column; its light G, its light lines R, its yellow lines Y'
    def __init__(s, P):
        import lanes as L
        P = np.array(P); a = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s.len = float(a[-1]); q = s.q = np.arange(0, a[-1], DS)
        f = lambda t: (np.interp(np.clip(t, 0, a[-1]), a, P[:, 0]), np.interp(np.clip(t, 0, a[-1]), a, P[:, 1]))
        X, Z = f(q); (x0, z0), (x1, z1) = f(q - 1.5), f(q + 1.5); h = np.hypot(x1 - x0, z1 - z0) + 1e-9; nx, nz = -(z1 - z0) / h, (x1 - x0) / h
        s.A = np.nan_to_num(L.sample(X[None] + nx[None] * O[:, None], Z[None] + nz[None] * O[:, None])).astype(np.float32); s.G = s.A.mean(2); s.R = ridge(s.G); s.Y = ridge((s.A[:, :, 1] + s.A[:, :, 2]) / 2 - s.A[:, :, 0])


def dp(S, pen, J):
    'the best way through S from its first column to its last, a step of one row costing `pen`'
    n, m = S.shape; D = S[:, 0].copy(); B = np.zeros((n, m), int)
    for t in range(1, m):
        best = np.full(n, -1e9, np.float32); arg = np.zeros(n, int)
        for j in range(-J, J + 1):
            a = np.full(n, -1e9, np.float32); lo, hi = max(0, j), min(n, n + j); a[lo:hi] = D[lo - j:hi - j] - pen * abs(j); w = a > best; best[w] = a[w]; arg[w] = np.arange(n)[w] - j
        D = best + S[:, t]; B[:, t] = arg
    p = [int(np.argmax(D))]
    for t in range(m - 1, 0, -1): p.append(int(B[p[-1], t]))
    return np.array(p[::-1])
def wander(s, reach=2.6, rounds=5):
    'how far the road runs beside its line, all along it'
    import cv2
    n = len(s.q); cs = np.arange(0, n, 10); feat = []
    for c in cs: a, b = max(0, c - 12), min(n, c + 13); feat.append(np.concatenate([np.clip(np.median(s.G[:, a:b], 1), 60, 220) / 8.0 - np.median(s.G) / 8.0, s.R[:, a:b].mean(1) * 1.4, s.Y[:, a:b].mean(1) * 1.4]))
    P = np.clip(np.stack(feat, 1).reshape(3, len(O), len(cs)), -8, 8) * np.exp(-0.5 * (O / 10.0) ** 2)[None, :, None]; m = int(round(reach / DO)); d = np.zeros(len(cs), int)
    for _ in range(rounds):
        T = np.mean([np.roll(P[:, :, k], -d[k], 1) for k in range(len(cs))], 0); T = T - T.mean(1, keepdims=True); S = np.zeros((2 * m + 1, len(cs)), np.float32)
        for j, sh in enumerate(range(-m, m + 1)): S[j] = (np.roll(P, -sh, 1) * T[:, :, None]).sum((0, 1))
        S = S / (np.sqrt((T ** 2).sum()) * np.sqrt((P ** 2).sum((0, 1))) + 1e-6) * 60; d2 = dp(S, 1.6, 2) - m; d2 = d2 - int(np.median(d2))
        if np.all(d2 == d): break
        d = d2
    return np.interp(np.arange(n), cs, cv2.GaussianBlur((d * DO).astype(np.float32).reshape(1, -1), (5, 1), 1.0).ravel())
def lines_seen(mw, my, R, Y, lo, hi):
    'every line that stands out between lo and hi: (x, how much whiter, how much yellower, over how much of the way it shows)'
    import cv2
    def peaks(m, I, floor):
        w = cv2.dilate(cv2.dilate(I.astype(np.float32), np.ones((3, 1))), np.ones((1, 13))); return [(float(O[i]), float((w[i] > 4.5).mean())) for i in range(3, len(O) - 3) if lo <= O[i] <= hi and m[i] >= floor and m[i] >= m[i - 3:i + 4].max() - 1e-6]
    at_ = lambda x: int(round((x + H) / DO)); out = []
    for x, sh in sorted(peaks(mw, R, 0.8) + peaks(my, Y, 0.6)):
        q = (x, float(mw[at_(x) - 3:at_(x) + 4].max()), float(my[at_(x) - 3:at_(x) + 4].max()), sh)
        if out and abs(out[-1][0] - x) < .55: p = out[-1]; out[-1] = (p[0] if p[1] + max(0, p[2]) >= q[1] + max(0, q[2]) else x, max(q[1], p[1]), max(q[2], p[2]), max(sh, p[3]))
        else: out.append(q)
    return out
def share(kl, kr, Pk, combos):
    """the best way to share the road out: combos (lanes against the way, a lane between, lanes along it) → its lines [(x, kind, strength, shown)]. A white line is hardly yellower than what lies beside it (−0.8 to 0.9), a yellow one is
    (0.7 to 13); one that nobody sees may stand midway between two that are seen"""
    best = None; LO, HI, KER = 2.6, 4.45, 7.8; sW = lambda p: min(p[1], 7) * min(1, p[3] / .7) - 1.3 - 0.8 * min(5, max(0, p[2] - 1.0)); sY = lambda p: (0.5 * min(p[1], 8) + 1.2 * min(max(p[2], 0), 4)) * min(1, p[3] / .75) - (1.6 if p[2] < .3 else 0)
    P = [p for p in Pk if kl + LO - .3 < p[0] < kr - LO + .3]; xs = [kl] + sorted(p[0] for p in P if p[1] > 1.4 or p[2] > 1.0) + [kr]
    for x, y in zip(xs, xs[1:]):
        for k in (2, 3, 4):
            if 2.7 <= (y - x) / k <= 4.1: P += [(x + (y - x) * i / k, 0.0, 0.0, 1.0) for i in range(1, k)]
    P.sort(); Ys = [p for p in P if p[2] > .25 or p[1] > 4]
    def fill(a, b, n, ka, kb):
        c = [p for p in P if a + LO - .25 < p[0] < b - LO + .25]; r = None
        if n < 1: return None
        for q in itertools.combinations(c, n - 1):
            e = [a] + [p[0] for p in q] + [b]; w = [y - x for x, y in zip(e, e[1:])]; hi = [KER if (i == 0 and ka) or (i == n - 1 and kb) else HI for i in range(n)]
            if any(v < LO - .25 or v > h for v, h in zip(w, hi)): continue
            sc = sum(sW(p) for p in q) - 0.35 * sum(abs(v - 3.35) for v in w if v <= HI) - 0.8 * sum(max(0, v - HI - .15) for v in w); un = [p for p in c if p not in q and p[1] > 2.0 and p[3] > .6]
            sc -= 0.6 * sum(min(p[1], 6) - 1.3 for p in un if min(abs(p[0] - x) for x in e) > 1.0)
            if r is None or sc > r[0]: r = (sc, q, w)
        return r
    L_ = lambda q, k: [(p[0], k, p[1] if k == 'w' else max(p[1], p[2]), p[3]) for p in q]; over = lambda *own: 0.6 * sum(max(0, min(p[2], 5) - 1.5) for p in P if p not in own and min(abs(p[0] - y[0]) for y in own) > 1.0)
    for nb, c, nf in combos:
        if nb == 0 and c == 0:
            f = fill(kl, kr, nf, True, True); g = f and (f[0], L_(f[1], 'w'), (nb, c, nf), f[2])
            if g and (best is None or g[0] > best[0]): best = g
            continue
        for ys in ([(y,) for y in Ys] if c == 0 else [(y, z) for y, z in itertools.combinations(Ys, 2) if 2.5 <= z[0] - y[0] <= 5.2]):
            l, r = fill(kl, ys[0][0], nb, True, False), fill(ys[-1][0], kr, nf, False, True)
            if not l or not r: continue
            sc = l[0] + r[0] + (sY(ys[0]) - 1.0 if c == 0 else (sY(ys[0]) + sY(ys[1])) * .8 - 1.2 - 0.3 * abs(ys[1][0] - ys[0][0] - 3.4)) - over(*ys)
            if best is None or sc > best[0]: best = (sc, L_(l[1], 'w') + L_(ys, 'y') + L_(r[1], 'w'), (nb, c, nf), l[2] + ([ys[1][0] - ys[0][0]] if c else []) + r[2])
    return best
def combos(t):
    'the ways to share it out that the map allows, and (at a price) those with a lane more or less a side: what the map says of lanes is often old'
    N, f, b = int(t.get('lanes') or 0), int(t.get('lanes:forward') or 0), int(t.get('lanes:backward') or 0)
    if t.get('oneway') == 'yes': C = [(0, 0, n) for n in ([N] if N else [1, 2, 3])]
    elif f and b: C = [(b, 1 if t.get('lanes:both_ways') else 0, f)] + ([(b, 1, f)] if not t.get('lanes:both_ways') else []) + ([(b - 1, 1, f)] if b > 1 else []) + ([(b, 1, f - 1)] if f > 1 else [])
    elif not N: C = [(1, 0, 1), (1, 1, 1), (2, 0, 2), (2, 1, 2)]
    else: C = [(b_, c_, N - b_ - c_) for c_ in (0, 1) for b_ in range(1, N) if N - b_ - c_ >= 1 and abs(b_ - (N - b_ - c_)) <= 1] + ([(N // 2, 1, N // 2)] if N in (2, 4, 6) else [])
    out = {c: 0.0 for c in C}
    for nb, c, nf in C:
        for a, b in ((1, 0), (0, 1), (1, 1), (-1, 0), (0, -1)):
            q = (nb + a if nb else 0, c, nf + b) if nb or not a else None
            if q and (q[0] >= 1 or not nb) and q[2] >= 1 and q not in out: out[q] = 1.6 * (abs(a) + abs(b))
    return out
def read(t, P, kerb=None):
    """a way (its tags, its line) → how it is shared out: score, combo, lines, w, off, the kerbs kl and kr about the line so moved, `bed` (a one-way roadway that begins at a yellow line: where the kerb left of it lies). `kerb`: where kerbs.py has its
    kerbs, about the map's line"""
    import cv2
    s = Strip(P); off = wander(s); al = lambda I, k: np.stack([np.interp(O + off[j], O, I[:, j]) for j in range(0, len(s.q), k)], 1); G, R, Y = al(s.G, 2), al(s.R, 2), al(s.Y, 2); g, mw, my = np.median(G, 1), R.mean(1), Y.mean(1)
    d = np.array([g[min(len(O) - 1, i + 5)] - g[max(0, i - 5)] for i in range(len(O))]); K_ = [[], []]; one = t.get('oneway') == 'yes'
    def dashed(x):
        i = int(round((x + H) / DO)); j = max(range(max(0, i - 5), min(len(O), i + 6)), key=lambda j: mw[j]); f0 = float((R[max(0, j - 1):j + 2].max(0) > 4.5).mean()); return mw[j] > 1.6 and .10 < f0 < .55 and float((cv2.dilate(R[j:j + 1].astype(np.float32), np.ones((1, 15))) > 4.5).mean()) > .7
    for k, sg in ((0, -1), (1, 1)):                                                    # where it may end: at the kerb known, or where it turns lighter and stays so
        if kerb: x = kerb[k] - off.mean(); b = max((i for i in range(len(O)) if abs(O[i] - x) <= 1.1), key=lambda i: sg * d[i] - 2.0 * abs(O[i] - x)); K_[k].append((float(O[b]), float(sg * d[b]), 0.0))
        rims = sorted(((float(O[i]), float(sg * d[i])) for i in range(6, len(O) - 6) if 5.0 <= sg * O[i] <= 14.6 and sg * d[i] > 7 and sg * d[i] >= max(sg * d[j] for j in range(max(0, i - 7), min(len(O), i + 8)))), key=lambda q: -q[1])[:4]
        K_[k] += [(x, e, (0.8 + 0.25 * min(3, abs(x - K_[k][0][0])) if kerb else 0.0)) for x, e in rims if (not K_[k] or abs(x - K_[k][0][0]) > .8) and not dashed(x)]
        if not K_[k]: K_[k] = [(sg * 9.0, 0.0, 1.0)]
    A3 = np.stack([al(s.A[:, :, k], 3) for k in range(3)], 2); col = np.median(A3, 1); sp = A3.std(1).mean(1); rb = col[:, 2] - col[:, 0]; gg = col[:, 1] - (col[:, 2] + col[:, 0]) / 2
    def odd(kl, kr, L):                                                               # (its colours across: a bed of earth or grass, tan concrete, are no lane)
        e = [kl] + [x[0] for x in L] + [kr]; f = lambda v, x: float(np.median(v[np.abs(O - x) <= .7])); q = np.array([(f(rb, x), f(gg, x), f(g, x), f(sp, x)) for x in ((a + b) / 2 for a, b in zip(e, e[1:]))]); r = np.median(q, 0); lo = q[:, 3].min() + 1
        return sum(1 for a in q if abs(a[0] - r[0]) > 9 or abs(a[1] - r[1]) > 7 or abs(a[2] - r[2]) > 48 or (abs(a[0] - r[0]) > 5 and a[3] > 1.8 * lo))
    if one: K_[0] += [(p[0], 2.0 * min(p[2], 6) + min(20, k0[1]) * .3, k0[2], k0[0]) for k0 in list(K_[0]) for p in lines_seen(mw, my, R, Y, -14, 3) if p[2] > 1.6 and p[3] > .55 and p[0] - k0[0] > .7]
    best = None; C = combos(t); by = {v: [c for c, u in C.items() if u == v] for v in sorted(set(C.values()))}
    for kl, el, pl, *bed in K_[0]:
        for kr, er, pr in K_[1]:
            if kr - kl < 6.5: continue
            Pk = lines_seen(mw, my, R, Y, kl + 2.0, kr - 2.0)
            for pen, cs in by.items():
                b = share(kl, kr, Pk, cs)
                if b and (best is None or b[0] - pen - pl - pr + 0.05 * (min(30, el) + min(30, er)) - 4.0 * odd(kl, kr, b[1]) > best['score']):
                    best = dict(score=b[0] - pen - pl - pr + 0.05 * (min(30, el) + min(30, er)) - 4.0 * odd(kl, kr, b[1]), lines=b[1], combo=b[2], w=b[3], kl=kl, kr=kr, bed=bed[0] if bed else None)
    if not best: return None
    def rdp(p, e):
        if len(p) < 3: return p
        a, b = p[0], p[-1]; v = [abs(a[1] + (b[1] - a[1]) * (x - a[0]) / ((b[0] - a[0]) or 1) - y) for x, y in p]; i = int(np.argmax(v)); return [a, b] if v[i] < e else rdp(p[:i + 1], e)[:-1] + rdp(p[i:], e)
    L = best['lines']; seen = [l for l in L if l[2] != 0]; best['off'] = [[round(float(a), 1), round(float(c), 2)] for a, c in rdp([(s.q[i], off[i]) for i in range(0, len(off), 4)], .12)]; best['len'] = s.len
    best['kept'] = bool(L) and len(L) - len(seen) <= len(L) / 3 and all(l[3] >= .5 for l in seen) and best['score'] >= 1.3 * len(L) + 1 and (one or any(l[1] == 'y' and l[2] > 1.2 for l in L)) and max(best['w']) < 8 and max(abs(b) for a, b in best['off']) < 2.3
    return best
def row(t, q, ref=None):
    """what was read → a row of kerbs_seen.json. `ref`: the kerbs known about the map's line: kept where they lie within 1.2 m of what was read (the gutter is lighter than the road, the kerb itself lies some 0.4 m past where it begins). A
    lane wider than 5.6 m by a kerb has a strip for parked cars in it"""
    one = t.get('oneway') == 'yes'; xs = [l[0] for l in q['lines']]; mo = float(np.mean(np.interp(np.linspace(0, q['len'], 60), [a for a, _ in q['off']], [b for _, b in q['off']]))); bed = q['bed']; kl, kr = q['kl'], q['kr']; a_, b_ = (.25, .45) if one else (.4, .4); k0 = bed if bed is not None else kl
    l = ref[0] - mo if ref and abs(ref[0] - mo - k0) < 1.2 else k0 - a_; r = ref[1] - mo if ref and abs(ref[1] - mo - kr) < 1.2 else kr + b_
    if bed is None and xs[0] - l < 2.4: l = min(l, k0 - a_)
    if r - xs[-1] < 2.4: r = max(r, kr + b_)
    if one:
        strip = bed is not None and kl - l >= .9; e = [l] + ([kl] if strip else []) + xs + [r]; prof = ('m' if strip else '') + 'f' * (len(xs) + 1); w = [round(b - a, 2) for a, b in zip(e, e[1:])]
        if w[-1] > 5.6: w = w[:-1] + [round(w[-1] - 2.4, 2), 2.4]; prof += 'p'
        out = {'l': round(l, 2), 'r': round(r, 2), 'off': q['off'], 'lanes': w}
        if prof != 'f' * int(t.get('lanes') or 0): out['prof'] = prof; out['line'] = [False, False]
        return out
    nb, c, nf = q['combo']; prof = 'b' * nb + 'c' * c + 'f' * nf; e = [l] + xs + [r]; w = [round(b - a, 2) for a, b in zip(e, e[1:])]
    if w[0] > 5.6: w = [2.3, round(w[0] - 2.3, 2)] + w[1:]; prof = 'q' + prof
    if w[-1] > 5.6: w = w[:-1] + [round(w[-1] - 2.3, 2), 2.3]; prof += 'p'
    m = (l + r) / 2; return {'prof': prof, 'w': w, 'off': [[a, round(b + m, 2)] for a, b in q['off']], 'line': [False, False]}


if __name__ == '__main__' and sys.argv[1] == 'ways':
    import pickle
    os.environ['KERBS_READ'] = os.environ['LANES_READ'] = '0'; cwd = os.getcwd(); files = [os.path.abspath(f) for f in sys.argv[2:]]; import world as WD; os.chdir(HERE)
    was = WD.World.read_lines; keep = {}
    def grab(self, *a, **k): keep.update({w: (dict(t), [self.xz[n] for n in nd if n in self.xz]) for w, (t, nd) in self.ways.items() if t.get('highway')}); return was(self, *a, **k)
    WD.World.read_lines = grab; WD.World(files); os.chdir(cwd); pickle.dump(keep, open('follow_ways.pkl', 'wb'))      # (as they are when world.py lays what was read on them: `off` is told from there)
elif __name__ == '__main__':
    import pickle
    ways = pickle.load(open('follow_ways.pkl', 'rb')); K = json.load(open(os.path.join(HERE, 'kerbs_read.json'))); out = {'roadways': {}, 'ways': {}}
    for w in sys.argv[2].split(','):
        t, P = ways[w]; one = t.get('oneway') == 'yes'; q = K['roadways' if one else 'ways'].get(w); m = float(np.mean([v[1] for v in q[1]])) if q and q[1] else 0.0; ref = None if not q or not q[0] else (q[0][0] + m, q[0][1] + m) if one else (m - q[0] / 2, m + q[0] / 2)
        r = read(t, P, ref)
        if not r: print(w, t.get('name'), 'nothing read', file=sys.stderr); continue
        out['roadways' if one else 'ways'][w] = row(t, r, ref); print(w, t.get('name'), 'kept' if r['kept'] else 'NOT SURE', round(r['score'], 1), r['combo'], [(round(l[0], 1), l[1], round(l[2], 1), round(l[3], 2)) for l in r['lines']], file=sys.stderr)
    print(json.dumps(out))
