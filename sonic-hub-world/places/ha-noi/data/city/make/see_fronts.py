"""python3 see_fronts.py x0,z0,x1,z1 scale out : footprints, streets and what was met on both sides"""
import sys, pickle, numpy as np, cv2
x0, z0, x1, z1 = [float(v) for v in sys.argv[1].split(',')]; k = float(sys.argv[2]); W, H = int((x1 - x0) * k), int((z1 - z0) * k); im = np.full((H, W, 3), 250, np.uint8); z = np.load('../out/houses.npz'); xy, off, h = z['xy'], z['off'], z['h']; P = lambda p: np.round((np.asarray(p) - [x0, z0]) * k * 16).astype(np.int32)
lo = np.minimum.reduceat(xy, off[:-1]); hi = np.maximum.reduceat(xy, off[:-1]); v = np.nonzero((lo[:, 0] < x1) & (hi[:, 0] > x0) & (lo[:, 1] < z1) & (hi[:, 1] > z0))[0]
for i in v:
    c = (225, 235, 225) if h[i] < 2 else tuple(int(q) for q in (np.array([200, 200, 215]) - min(h[i], 40) * 3.6)); cv2.fillPoly(im, [P(xy[off[i]:off[i + 1]])], c, cv2.LINE_AA, 4); cv2.polylines(im, [P(xy[off[i]:off[i + 1]])], True, (150, 150, 150), 1, cv2.LINE_AA, 4)
D = pickle.load(open('../out/fronts.pkl', 'rb')); col = dict(big=(60, 140, 255), mid=(60, 180, 255), small=(120, 200, 120), alley=(230, 160, 200))
for o in D['rest']: cv2.polylines(im, [P(o['p'])], False, (225, 210, 225), 1, cv2.LINE_AA, 4)
for j, o in enumerate(D['ways']):
    if o['p'][:, 0].max() < x0 or o['p'][:, 0].min() > x1 or o['p'][:, 1].max() < z0 or o['p'][:, 1].min() > z1: continue
    cv2.polylines(im, [P(o['p'])], False, col[o['kind']], max(1, int(o['w0'] * k * .25)), cv2.LINE_AA, 4); q, t = D['q'][j], D['t'][j]; n = np.stack([-t[:, 1], t[:, 0]], 1)
    for sd, sg in (('R', 1), ('L', -1)):
        d, ix, c, dep, ot = D[sd][j]; e = q + n * sg * d[:, None]
        for a, cc in zip(P(e)[::1], c):
            if cc != 3: cv2.circle(im, tuple(int(v) for v in a), 16 * (2 if cc == 0 else 1), {0: (30, 30, 220), 1: (0, 190, 220), 2: (200, 120, 0)}[int(cc)], -1, cv2.LINE_AA, 4)
cv2.imwrite(sys.argv[3], im, [1, 88])
