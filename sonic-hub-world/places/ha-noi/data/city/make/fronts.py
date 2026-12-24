"""python3 fronts.py [x0,z0,x1,z1] : looks out from every metre of every street to both sides: how far the first house stands, which one it is, or what else is met → ../out/fronts.pkl: per way {s, L: (d, i, c), R: (d, i, c)}; c: 0 a house, 1 another way, 2 its own street's other roadway, 3 nothing within reach"""
import sys, pickle, time, numpy as np, cv2, shapely; from shapely.geometry import LineString; from shapely.strtree import STRtree; import base as B
OUT = '../out/'; RES = .5; BL = 500.; MG = 62.; REACH = 48.; W0 = dict(motorway=11., trunk=11., primary=10.5, secondary=8., tertiary=7.5, residential=6., unclassified=6., living_street=5., pedestrian=6., service=4.5)
def width(o):
    c = o['cls'].replace('_link', ''); one = o['one']
    if o['w'] and 2 <= o['w'] <= 40: return o['w']
    if o['kind'] == 'alley': return 2.2 if o['foot'] else 2.8 if c == 'service' else 3.2
    if '_link' in o['cls']: return (o['lanes'] or 1) * 3.6 + 1.
    n = o['lanes']
    if n: return n * (3.4 if o['kind'] == 'big' else 3.2) + (.6 if o['kind'] == 'big' else 0) if n > 1 else 5.6 if o['kind'] == 'small' else 4.5
    return W0.get(c, 6.) if one or o['kind'] != 'big' else {'secondary': 11., 'primary': 14., 'trunk': 15.}.get(c, 11.)
def main(box=None):
    t0 = time.time(); D = pickle.load(open(OUT + 'roads.pkl', 'rb')); ST = [o for o in D['streets'] + D['alleys']]; REST = D['rest']; z = np.load(OUT + 'houses2.npz'); xy, off, h = z['xy'].astype(float), z['off'], z['h']; n = len(off) - 1; bb = np.stack([np.minimum.reduceat(xy, off[:-1]), np.maximum.reduceat(xy, off[:-1])], 1)
    names = {}; S = []
    for k, o in enumerate(ST + REST):
        o['w0'] = width(o); ln = LineString(o['p']); m = max(1, int(ln.length)); s = (np.arange(m) + .5) * ln.length / m; q = shapely.get_coordinates(shapely.line_interpolate_point(ln, s)); a = shapely.get_coordinates(shapely.line_interpolate_point(ln, np.maximum(0, s - 1.5))); b = shapely.get_coordinates(shapely.line_interpolate_point(ln, np.minimum(ln.length, s + 1.5))); d = b - a; d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; S.append((s, q, d)); o['len'] = ln.length; o['g'] = names.setdefault(o['name'], len(names)) if o['name'] else -k - 2
    A = ST + REST; nS = len(ST); K = np.concatenate([np.full(len(s[0]), k) for k, s in enumerate(S[:nS])]); Q = np.concatenate([s[1] for s in S[:nS]]); T = np.concatenate([s[2] for s in S[:nS]]); dirs = np.array([o['p'][-1] - o['p'][0] for o in A]); g = np.array([o['g'] for o in A]); w = np.array([o['w0'] for o in A]); one = np.array([o['one'] for o in A]); print(len(K), 'metres of street', round(time.time() - t0), 's', flush=True)
    res = {s: [np.full(len(K), REACH, np.float32), np.full(len(K), -1, np.int32), np.full(len(K), 3, np.uint8), np.zeros(len(K), np.float32), np.full(len(K), -1, np.int32)] for s in 'LR'}; cell = np.floor(Q / BL).astype(int); wl = [LineString(o['p']) for o in A]; wt = STRtree(wl); hb = shapely.box(bb[:, 0, 0], bb[:, 0, 1], bb[:, 1, 0], bb[:, 1, 1]); ht = STRtree(hb); cells = sorted(set(map(tuple, cell)))
    if box: cells = [c for c in cells if c[0] * BL < box[2] and (c[0] + 1) * BL > box[0] and c[1] * BL < box[3] and (c[1] + 1) * BL > box[1]]
    for ci, (cx, cz) in enumerate(cells):
        o = np.array([cx * BL - MG, cz * BL - MG]); N = int((BL + 2 * MG) / RES); bx = shapely.box(*o, *(o + BL + 2 * MG)); hr = np.zeros((N, N), np.int32); wr = np.zeros((N, N), np.int32); F = 16
        for i in ht.query(bx):
            if h[i] < 2.: continue
            cv2.fillPoly(hr, [np.round((xy[off[i]:off[i + 1]] - o) / RES * F - F / 2).astype(np.int32)], int(i) + 1, cv2.LINE_8, 4)
        for j in sorted(wt.query(bx), key=lambda j: w[j]): cv2.polylines(wr, [np.round((A[j]['p'] - o) / RES).astype(np.int32)], False, int(j) + 1, max(1, int(round(max(1.5, w[j] * .8) / RES))))
        me = np.nonzero((cell == (cx, cz)).all(1))[0]; q, t, k = Q[me], T[me], K[me]; gk, wk = g[k], w[k]; dk = t
        for side, sg in (('R', 1.), ('L', -1.)):
            nrm = np.stack([-t[:, 1], t[:, 0]], 1) * sg      # x east, z south: to the right of the way is (-dz, dx)
            d = np.full(len(me), REACH); ix = np.full(len(me), -1); c = np.full(len(me), 3, np.uint8); run = np.ones(len(me), bool); dep = np.zeros(len(me)); ot = np.full(len(me), -1); r0 = np.maximum(.8, wk * .5 - 1.2)
            for st in np.arange(0, REACH, RES):
                a = np.nonzero(run & (st >= r0 - RES))[0]
                if not len(a): continue
                p = np.floor((q[a] + nrm[a] * st - o) / RES).astype(int); p = np.clip(p, 0, N - 1); hh = hr[p[:, 1], p[:, 0]]; ww = wr[p[:, 1], p[:, 0]] - 1; m = (ww >= 0) & (ww != k[a]); jj = ww[m]; am = a[m]
                if len(jj):
                    dj = dirs[jj]; dj = dj / np.maximum(np.hypot(*dj.T), 1e-6)[:, None]; dt = (dj * dk[am]).sum(1); same = (g[jj] == gk[am]) | ((g[jj] < -1) & (gk[am] < -1) & (np.abs(dt) > .9) & (st < wk[am] * .5 + 1.5)); near = st < wk[am] * .5 + 1.5; skip = same & near; along = np.abs(dt) > .9; hit = ~skip & ~((st < wk[am] * .5 + .6) & along); ah = am[hit]; tw = same[hit] & (np.abs(dt[hit]) > .7); c[ah] = np.where(tw, 2, 1); d[ah] = st; ot[ah] = jj[hit]; run[ah] = False
                b = hh > 0; ab = a[b]; ok = run[ab]; ab = ab[ok]; d[ab] = st; ix[ab] = hh[b][ok] - 1; c[ab] = 0; run[ab] = False
            # how deep the houses stand there
            f = np.nonzero(c == 0)[0]; go = np.ones(len(f), bool); miss = np.zeros(len(f))
            for st in np.arange(1., 26., 1.):
                p = np.clip(np.floor((q[f] + nrm[f] * (d[f] + st)[:, None] - o) / RES).astype(int), 0, N - 1); on = hr[p[:, 1], p[:, 0]] > 0; miss = np.where(on, 0, miss + 1); go &= miss < 2; dep[f] = np.where(go & on, st, dep[f])
            for a_, v in zip(res[side], (d, ix, c, dep, ot)): a_[me] = v
        if ci % 100 == 0: print(ci, 'of', len(cells), round(time.time() - t0), 's', flush=True)
    cut = np.r_[0, np.cumsum([len(s[0]) for s in S[:nS]])]; pickle.dump(dict(ways=ST, rest=REST, s=[s[0] for s in S[:nS]], q=[s[1] for s in S[:nS]], t=[s[2] for s in S[:nS]], **{x: [tuple(a[cut[k]:cut[k + 1]] for a in res[x]) for k in range(nS)] for x in 'LR'}), open(OUT + 'fronts.pkl', 'wb'), 4)
    for x in 'LR': print(x, {n_: round(float((res[x][2] == v).mean()), 3) for n_, v in dict(house=0, other=1, twin=2, open=3).items()}, 'median d', np.median(res[x][0][res[x][2] == 0]))
if __name__ == '__main__': main([float(v) for v in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
