"""python3 signs.py [squares [file]] : what stands and is painted on the streets, for every square tiles.py made (default ../cityall) → ../kit/street.bin
gzip of 'HNS1', the head's length, a JSON head { names, sq: [[i, j, how many of each kind]], at, … }, the numbers: every kind of number by itself, low bytes apart from high ones, some as the step from the one before (at: [where, how many, columns, two bytes?, steps?]), square after square in the head's order. Read by street.js.
    plates with the streets' names (st_names.py) · house numbers along every way (st_numbers.py) · crossings, stop lines, lights (st_cross.py) · railings and hedges between roadways, railings along the lakes, bus stops (st_between.py)
To be run again whenever the squares were made anew: the numbers go with the squares' own pieces of way."""
import sys, os, re, json, gzip, struct, pickle, time, collections, numpy as np, shapely; import st_ground as SG, st_names as SN, st_numbers as SQ, st_cross as SC, st_between as SB, fronts as FR; from pack import planes
TS = 200.; U = .05                                                                             # (spots in steps of 5 cm from their square's corner)
turn = lambda h, n=256: np.round(np.asarray(h, float) / 360 * n).astype(np.int64) % n
def bend(m, v, tol):
    """the corners of a rising line that matter: no number is out by more than tol for the ones left away"""
    keep = [0, len(m) - 1]; st = [(0, len(m) - 1)]
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        e = np.abs(np.interp(m[a + 1:b], [m[a], m[b]], [v[a], v[b]]) - v[a + 1:b]); k = int(np.argmax(e))
        if e[k] > tol: keep.append(a + 1 + k); st += [(a, a + 1 + k), (a + 1 + k, b)]
    return sorted(keep)
def numbers(s, N):
    """a square's ways: for each how many corners its line of house numbers has on the left and on the right (0, 0: no numbers; + 16: the odd ones are there), then (how far along the piece 0..255, the number)"""
    cn, kt, kv = [], [], []
    for p, nm, kd in zip(s.ways, s.name, s.wkind):
        L = N.of(nm) if nm and not kd & 24 else None; l = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        if L is None or l[-1] < 3: cn += [0, 0]; continue
        a, b = L.at(p[0] + (p[1] - p[0]) * .02), L.at(p[-1] + (p[-2] - p[-1]) * .02); up = b[0] >= a[0]
        if abs(abs(b[0] - a[0]) - l[-1]) > max(12., .35 * l[-1]): cn += [0, 0]; continue                  # (a loop, a side arm of the same name: nothing is known there)
        for side in (-1, 1):                                                                        # left, right of the piece as it runs
            m, v = L.knots(side if up else -side); lo, hi = min(a[0], b[0]), max(a[0], b[0]); i = (m > lo) & (m < hi); M = np.r_[lo, m[i], hi]; V = np.interp(M, m, v); f = (M - lo) / max(hi - lo, 1e-6)
            if not up: f, V = 1 - f[::-1], V[::-1]
            tol = .6
            while len(k := bend(f, V, tol)) > 15: tol *= 1.5
            cn.append(len(k) + (16 if side * (1 if up else -1) == L.odd else 0)); kt += [round(f[j] * 255) for j in k]; kv += [round(V[j]) for j in k]
    return cn, kt, kv
def main(src='../cityall', out='../kit/street.bin'):
    t0 = time.time(); D = pickle.load(open('../out/roads.pkl', 'rb')); S = D['streets'] + D['alleys']; [o.__setitem__('w0', FR.width(o)) for o in S]; F = pickle.load(open('../out/fronts.pkl', 'rb')); [o.__setitem__('w0', FR.width(o)) for o in F['ways']]; G = SG.Ground(src); hold = pickle.load(open('/home/claude/vb/out/estate.pkl', 'rb'))['hold'].buffer(.8); print(len(G.at), 'squares', round(time.time() - t0), 's', flush=True)
    N = SQ.Numbers(S, D['alleys'] + D['rest']); print(dict(N.stats), len(N.mouths), 'mouths of alleys', round(time.time() - t0), 's', flush=True)
    X = SC.crossings(G, S); H, L, nj = SC.lights(G, S, X); print(round(time.time() - t0), 's', flush=True); P = SN.plates(G, D['streets']); A = SN.alleys(G, N.mouths); print(round(time.time() - t0), 's', flush=True); M = SB.medians(G, F, X) + SB.shores(G); B = SB.stops(G, S); print(round(time.time() - t0), 's', flush=True)
    kinds = dict(P=P, A=A, X=X, L=L, H=H, B=B, M=M); by = {k: collections.defaultdict(list) for k in kinds}
    for k, rows in kinds.items():
        R = [r for r in rows if not hold.contains(shapely.Point(r[0], r[1]))]
        for r in R if k == 'M' else sorted(R, key=lambda r: (r[0], r[1])): c = (int(r[0] // TS), int(r[1] // TS)); c in G.at and by[k][c].append(r)          # (the pieces between roadways follow one another)
    names = collections.Counter(n for r in P for n, _ in r[2]) + collections.Counter(r[3] for r in A); names = [n for n, _ in names.most_common()]; no = {n: i for i, n in enumerate(names)}; sq = []; col = collections.defaultdict(list)
    for (i, j) in sorted(G.at):
        s = G.square(i, j); o = np.array([i, j]) * TS; r = {k: by[k].get((i, j), []) for k in kinds}; cn, kt, kv = numbers(s, N); G.at[i, j] = s; spot = lambda R: [tuple(np.clip(np.round((np.array(q[:2]) - o) / U), 0, 3999).astype(int)) for q in R]
        for k in kinds: col[k].extend(spot(r[k]))
        col['Pn'] += [len(q[2]) for q in r['P']]; pl = [p for q in r['P'] for p in q[2]]; col['pn'] += [no[n] for n, _ in pl]; col['ph'] += list(turn([h for _, h in pl])); col['An'] += [no[q[3]] for q in r['A']]; col['Ah'] += list(turn([q[2] for q in r['A']])); col['Ak'] += [q[4] for q in r['A']]
        col['Xh'] += list(turn([q.h for q in r['X']])); col['Xl'] += [round(q.left * 10) for q in r['X']]; col['Xr'] += [round(q.right * 10) for q in r['X']]; col['Lh'] += list(turn([q[2] for q in r['L']])); col['Ll'] += [round(q[3] * 10) + 20 for q in r['L']]; col['Lr'] += [round(q[4] * 10) for q in r['L']]
        for k, c in (('Hh', turn([q[2] for q in r['H']])), ('Ha', [round(q[4] * 10) for q in r['H']]), ('Hd', [round(q[3] * 5) + 5 for q in r['H']]), ('Hs', [q[5] for q in r['H']]), ('Hg', [q[6] for q in r['H']]), ('Ht', [q[7] for q in r['H']]), ('Ho', [q[8] for q in r['H']]), ('Bh', turn([q[2] for q in r['B']])), ('Bk', [q[3] for q in r['B']]), ('Mh', turn([q[2] for q in r['M']], 65536)), ('Ml', [round(q[3] * 10) for q in r['M']]), ('Mk', [q[4] for q in r['M']]), ('Nc', cn), ('Nt', kt), ('Nv', kv)): col[k] += list(c)
        sq.append([i, j, *(len(r[k]) for k in 'PAXLHBM'), len(pl), len(cn) // 2, len(kt)])
    body, at, size = bytearray(), {}, {}; STEP = {'M', 'Mh', 'Nv', *kinds}; wide = {'pn', 'An', 'Mh', 'Nv', *kinds}
    for k, c in col.items():
        a = np.array(c, np.int64).reshape(len(c), -1)
        if k in STEP: d = np.diff(a, axis=0, prepend=np.zeros((1, a.shape[1]), np.int64)); d = (d + 32768) % 65536 - 32768; a = (d << 1) ^ (d >> 63)
        assert a.min(initial=0) >= 0 and a.max(initial=0) < (65536 if k in wide else 256), (k, a.min(), a.max()); at[k] = [len(body), len(a), a.shape[1], int(k in wide), int(k in STEP)]; b = planes(a.astype(np.uint16)) if k in wide else a.astype(np.uint8).T.tobytes(); body.extend(b); size[k] = len(gzip.compress(b, 9))
    j = json.dumps(dict(names=names, sq=sq, at=at), separators=(',', ':'), ensure_ascii=False).encode(); r = gzip.compress(b'HNS1' + struct.pack('<I', len(j)) + j + bytes(body), 9, mtime=0); open(out, 'wb').write(r)
    print({k: len(v) for k, v in kinds.items()}, nj, 'junctions with lights;', len(names), 'names;', len(r) / 1e3, 'kB', round(time.time() - t0), 's'); print('head', len(gzip.compress(j, 9)), size)
if __name__ == '__main__': main(*sys.argv[1:])
