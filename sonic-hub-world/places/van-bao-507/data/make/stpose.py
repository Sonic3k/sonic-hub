"""more frames of the stair given their camera's place: features carried from frames already placed, their depth taken off the drawn shapes (→ sfm/s/cams.json)"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
import sortho as SO, block32 as B; from sfit import K, D, dist, und; from see import vframe
from embreex import rtcore_scene as rtcs; from embreex.mesh_construction import TriangleMesh
class Rays:
    def __init__(s, *ms):
        P, T, n = [], [], 0
        for m in ms: P.append(m['P']); T.append(m['T'] + n); n += len(m['P'])
        s.V = np.concatenate(P).astype(np.float32)[np.concatenate(T)]; s.sc = rtcs.EmbreeScene(); s.me = TriangleMesh(s.sc, s.V)
    def hit(s, o, d):
        """origins, directions (n, 3) → distances (inf: nothing)"""
        r = s.sc.run(np.ascontiguousarray(o, np.float32), np.ascontiguousarray(d, np.float32), query='DISTANCE'); return np.where(r > 1e8, np.inf, r)
def rt(c): return cv2.Rodrigues(np.asarray(c[:3], float))[0], np.asarray(c[3:6], float)
def unlean(c, p): p = np.asarray(p, float); return p - np.asarray(c[6:8]) * ((p[:, 1:2] - 360) / 360) if len(c) > 6 else p
def world(R_, c, px):
    """where the rays through pixels (n, 2) end on the shapes"""
    R, t = rt(c); q = und(unlean(c, px)); d = np.c_[q, np.ones(len(q))] @ R; L = np.linalg.norm(d, axis=1); d = d / L[:, None]; o = np.tile(-R.T @ t, (len(d), 1)); k = R_.hit(o, d); return o + d * k[:, None], k
sift = cv2.SIFT_create(6000, contrastThreshold=.012); _k = {}
def feat(t):
    if t not in _k: g = cv2.cvtColor(vframe(3110, t), cv2.COLOR_BGR2GRAY); g = cv2.createCLAHE(2.5, (8, 8)).apply(g); _k[t] = sift.detectAndCompute(g, None); _k[t] = (np.array([p.pt for p in _k[t][0]]), _k[t][1])
    return _k[t]
def carry(R_, cams, a, b, see=False):
    """frame b's camera from frame a's"""
    (pa, da), (pb, db) = feat(a), feat(b); m = cv2.BFMatcher().knnMatch(da, db, k=2); m = [x for x, y in m if x.distance < .78 * y.distance]
    if len(m) < 20: return None
    A, Q = pa[[x.queryIdx for x in m]], pb[[x.trainIdx for x in m]]; F, ok = cv2.findFundamentalMat(A, Q, cv2.USAC_MAGSAC, 1.5, .999, 5000); ok = ok.ravel() > 0; A, Q = A[ok], Q[ok]
    X, k = world(R_, cams[a], A); Xs = [world(R_, cams[a], A + np.array(o))[1] for o in ((5, 0), (-5, 0), (0, 5), (0, -5))]; g = np.isfinite(k) & (k < 14) & np.all([np.abs(x - k) < .06 * k + .03 for x in Xs], 0); X, Q = X[g], Q[g]
    if len(X) < 14: return None
    ok, r, t, i = cv2.solvePnPRansac(X, Q, K, D, reprojectionError=7, iterationsCount=4000, flags=cv2.SOLVEPNP_SQPNP)
    if not ok or i is None or len(i) < 12: return None
    i = i.ravel(); r, t = cv2.solvePnPRefineLM(X[i], Q[i], K, D, r, t); e = np.hypot(*(cv2.projectPoints(X[i], r, t, K, D)[0].reshape(-1, 2) - Q[i]).T); return np.r_[r.ravel(), t.ravel()], len(i), len(X), float(np.median(e))
if __name__ == '__main__':
    S = SO.load(); cams = {t: np.array(c) for t, c in S.cam.items()}; import os; J = '/home/claude/vb/sfm/s/cams.json'; os.path.exists(J) and '--new' not in sys.argv and cams.update({float(t): np.array(c) for t, c in json.load(open(J)).items() if float(t) not in cams}); R_ = Rays(B.fifth().done(), B.lower().done()); n0 = len(cams)
    want = [float(t) for r in (sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else ('23.0-28.4/.2', '37.0-44.8/.4', '58.8-60.4/.4', '71.8-94/.4', '94.4-109.6/.4', '133.4-149/.4')) for t in np.arange(*[float(v) for v in r.split('/')[0].split('-')][:1], float(r.split('/')[0].split('-')[1]) + .01, float(r.split('/')[1]))]
    want = [round(t, 1) for t in want if round(t, 1) not in cams]; lost = 0
    while want:
        want.sort(key=lambda t: min(abs(t - c) for c in cams)); t = want.pop(0); near = sorted(cams, key=lambda c: abs(c - t))[:3]; best = None
        for a in near:
            if abs(a - t) > 3: continue
            try: r = carry(R_, cams, a, t)
            except cv2.error: r = None
            if r and (best is None or r[1] > best[1]): best = (*r, a)
        if best is None: lost += 1; print(t, 'lost', flush=True); continue
        c = best[0]; R, tv = rt(c); print(t, 'from', best[4], 'fits %d of %d, %.1f px' % best[1:4], 'at', (-R.T @ tv).round(2), flush=True); cams[t] = c; json.dump({str(t): list(map(float, c)) for t, c in cams.items()}, open(J, 'w'))
    json.dump({str(t): list(map(float, c)) for t, c in cams.items()}, open('/home/claude/vb/sfm/s/cams.json', 'w')); print(len(cams) - n0, 'more frames placed,', lost, 'lost')
