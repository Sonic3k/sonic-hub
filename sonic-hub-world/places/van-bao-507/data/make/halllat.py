"""python3 halllat.py [3|2]: the film's models of the third and the second floor's halls (sfm/hallmap.py → sfm/h/three, two) stood upright and brought to the block's measure by the lattice of the cement tiles alone (.42 m a repeat): floor and north wall's foot for a first standing, the tiles' flowers found in the picture laid flat, the camera solved from them, the model hung on that camera → sfm/s/hallfix.json {S, o, k, at}: metres = (X - o) S^T k + at, x and z of the block (the last upright's south-west foot at -.30, -13.02), heights from the hall's own floor"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make'); from sfit import und, K, D; from scipy.optimize import least_squares
FIX = '/home/claude/vb/sfm/s/hallfix.json'; DIR = {3: 'three', 2: 'two'}
class Hall:
    def __init__(s, d):
        import os; was = os.getcwd(); os.chdir('/home/claude/vb/sfm'); from lib import load; s.r, s.F = load('h/' + d + '/0'); os.chdir(was); s.img = f'/home/claude/vb/sfm/h/{d}/img/'; s.S = np.eye(3); s.k = 1.; s.o = np.zeros(3); s.at = np.zeros(3); s.X = {i: p.xyz for i, p in s.r.points3D.items() if p.error < 2 and p.track.length() >= 3}
    def fix(s, q): s.S, s.o, s.k, s.at = np.array(q['S']), np.array(q['o']), q['k'], np.array(q['at']); return s
    def inside(s, n, poly): P = np.array(poly, np.float32).reshape(-1, 1, 2); return [(s.X[q.point3D_id], q.xy) for q in s.F[n][2].points2D if q.has_point3D() and q.point3D_id in s.X and cv2.pointPolygonTest(P, (float(q.xy[0]), float(q.xy[1])), False) >= 0]
    def ray(s, n, uv): R, t, _ = s.F[n]; u = np.asarray(uv, float).reshape(-1, 2); return -R.T @ t, np.c_[und(u), np.ones(len(u))] @ R
    def w(s, X): return (np.asarray(X) - s.o) @ s.S.T * s.k + s.at
    def cam(s, n): R, t, _ = s.F[n]; return s.w(-R.T @ t)
    def on(s, n, uv, ax, v):
        """where the frame's places lie on the plane x|y|z = v"""
        o, d = s.ray(n, uv); o = s.w(o); d = d @ s.S.T; i = 'xyz'.index(ax); return (o + d * ((v - o[i]) / d[:, i])[:, None]).round(3)
    def to(s, n, P): W = (np.asarray(P, float) - s.at) / s.k @ s.S + s.o; R, t, _ = s.F[n]; q = W @ R.T + t; u = cv2.projectPoints((q / np.maximum(q[:, 2:], 1e-3)).reshape(-1, 1, 3), np.zeros(3), np.zeros(3), K, D)[0].reshape(-1, 2); u[q[:, 2] < .05] = -9; return u
    def flat(s, n, x0, x1, z0, z1, px, y=0.): X, Z = np.meshgrid(np.arange(x0, x1, px) + px / 2, np.arange(z0, z1, px) + px / 2); u = s.to(n, np.stack([X, np.full_like(X, y), Z], -1).reshape(-1, 3)).reshape(*X.shape, 2).astype(np.float32); return cv2.remap(cv2.imread(s.img + f'{n:05d}.jpg'), u[..., 0], u[..., 1], cv2.INTER_CUBIC, borderValue=(40, 0, 40))
def hall(n): return Hall(DIR[n]).fix(json.load(open(FIX))[str(n)])
# frame, a piece of bare floor in it, the north wall's foot, the upright's near foot; the flowers of the strip and of the gallery: (column, row) and where they lie in the flat picture (metres from that foot, model's own measure × what makes the camera 2 m high)
CASE = {3: dict(n=5171, floor=[(160, 330), (790, 330), (900, 560), (760, 700), (130, 700), (110, 520)], wall=[(140, 212.8), (524, 206.4)], foot=(832, 356)), 2: dict(n=5910, floor=[(250, 500), (700, 500), (1000, 560), (1100, 690), (300, 690)], wall=[(136, 297.6), (880, 280)], foot=(934.4, 467.2))}
def solve(n):
    c = CASE[n]; h = Hall(DIR[n]); A = c['n']; P = np.array([a for a, _ in h.inside(A, c['floor'])]); g = np.random.default_rng(1); best = (0, None); th = np.median(np.linalg.norm(P - np.median(P, 0), axis=1)) * .012
    for _ in range(1500):
        a, b, d = P[g.choice(len(P), 3, False)]; m = np.cross(b - a, d - a); l = np.linalg.norm(m)
        if l > 1e-9: k = np.abs((P - a) @ m / l) < th; best = max(best, (int(k.sum()), k), key=lambda q: q[0])
    Q = P[best[1]]; m0 = Q.mean(0); up = np.linalg.svd(Q - m0)[2][2]; up = up if up @ (h.ray(A, (640, 360))[0] - m0) > 0 else -up; e = np.cross(up, [0, 0, 1.]); e /= np.linalg.norm(e); h.S = np.stack([e, up, np.cross(e, up)]); h.o = m0; q = h.on(A, c['wall'], 'y', 0.); x = (q[1] - q[0]) @ h.S; x /= np.linalg.norm(x); h.S = np.stack([x, up, np.cross(x, up)]); h.k = 2. / h.cam(A)[1]; f = h.on(A, c['foot'], 'y', 0.)[0]; h.at = -np.array([f[0], 0, f[2]])
    # the flowers: every spot of the flat picture that looks like the mean of its fellows, on a lattice of its own
    px = .004; x0, x1, z0, z1 = -4.6, 2.2, -2.6, 2.8; o = h.flat(A, x0, x1, z0, z1, px); v = (o.astype(int).sum(2) > 85) & True; G = cv2.cvtColor(o, cv2.COLOR_BGR2GRAY).astype(np.float32); G -= cv2.GaussianBlur(G, (0, 0), 24); pts = []
    if n == 2: pts = json.load(open('/home/claude/vb/sfm/s/hall2flowers.json'))              # (the second's strip is worn and half in shade: its flowers were pointed at by hand)
    for (a0, a1, b0, b1), gal in (((-3.4, .25, -2.05, -.85), 0), ((.35, 1.7, .25, 2.6), 1)) if n != 2 else ():
        W_ = G[int((b0 - z0) / px):int((b1 - z0) / px), int((a0 - x0) / px):int((a1 - x0) / px)]; best = None
        for pr in np.arange(.39, .47, .005):                                                     # the repeat, as this measure has it; the lattice that stands best on dark hearts within light stars
            r = int(pr * .20 / px); yy, xx = np.mgrid[-r:r + 1, -r:r + 1] * px / pr; rr = np.hypot(xx, yy); T = np.where(rr < .085, -1.1, np.where(rr < .19, .9, 0)).astype(np.float32); T -= T.mean(); S_ = cv2.matchTemplate(W_, T, cv2.TM_CCORR_NORMED); step = pr / px
            for ph in np.arange(0, step, 4):
                for qh in np.arange(0, step, 4): u, w = np.meshgrid(np.arange(ph, S_.shape[1] - 1, step), np.arange(qh, S_.shape[0] - 1, step)); s_ = S_[w.astype(int), u.astype(int)].mean() if u.size > 5 else -1; best = max(best or (-9,), (float(s_), pr, ph, qh, r), key=lambda t: t[0])
        s_, pr, ph, qh, r = best; print('  lattice', gal, 'stands', round(s_, 2), 'repeat', round(pr, 3)); step = pr / px; T = None; C = [(i, j, (a0 - x0) / px + ph + i * step + r, (b0 - z0) / px + qh + j * step + r) for i in range(12) for j in range(12) if ph + i * step + 2 * r < W_.shape[1] and qh + j * step + 2 * r < W_.shape[0]]; R_ = 48
        for it in range(8):
            Pt = [cv2.getRectSubPix(G, (2 * R_ + 1,) * 2, (float(a), float(b))) for _, _, a, b in C]; Pt = [(p - p.mean()) / (p.std() + 1e-6) for p in Pt]; T = np.mean(Pt, 0); T = np.float32((T + T[::-1, ::-1]) / 2 * cv2.createHanningWindow((2 * R_ + 1,) * 2, cv2.CV_32F)); N = []
            for i, j, a, b in C: M_ = cv2.matchTemplate(cv2.getRectSubPix(G, (2 * R_ + 31,) * 2, (float(a), float(b))), T, cv2.TM_CCOEFF_NORMED); _, vv, _, l = cv2.minMaxLoc(M_); N.append((i, j, a + (l[0] - 15) * .8, b + (l[1] - 15) * .8, vv))
            C = [q[:4] for q in N]
        pts += [(gal, i, j, *h.to(A, [[x0 + (a + .5) * px, 0, z0 + (b + .5) * px]])[0]) for i, j, a, b, vv in N if vv > .5]
    gl, I, J, U = np.array([p[0] for p in pts]), np.array([p[1] for p in pts]), np.array([p[2] for p in pts]), np.array([p[3:] for p in pts]); g0 = gl == 0
    def res(p, full=False):
        a1, b1, e_, r_ = p[6:10]; X = np.where(g0[:, None], np.c_[.42 * I, 0 * I, .42 * J], np.c_[a1 + .42 * (I + np.sin(r_) * J), e_ + 0 * I, b1 + .42 * (J - np.sin(r_) * I)]); q = cv2.projectPoints(X.reshape(-1, 1, 3), p[:3], p[3:6], K, D)[0].reshape(-1, 2) - U; return q if full else np.r_[q.ravel(), p[8] / .02, p[9] / .01]
    ok, r, t = cv2.solvePnP(np.c_[.42 * I, 0. * I, .42 * J][g0], U[g0], K, D, flags=cv2.SOLVEPNP_IPPE); s_ = None
    for a1 in np.arange(.6, 4.4, .3):
        q = least_squares(res, np.r_[r.ravel(), t.ravel(), a1, 1.9, 0, 0], loss='soft_l1', f_scale=1.); s_ = q if s_ is None or q.cost < s_.cost else s_
    p = s_.x; e = np.hypot(*res(p, True).T); R = cv2.Rodrigues(p[:3])[0]; Cw = -R.T @ p[3:6]; print(n, len(pts), 'flowers, middle miss %.2f px, worst %.1f' % (np.median(e), e.max())); Ra, ta, _ = h.F[A]; h.S = R.T @ Ra; h.o = -Ra.T @ ta; h.k = 1.; h.at = np.zeros(3); kk = [-Cw[1] / ((a - h.o) @ h.S.T)[1] for a, _ in h.inside(A, c['floor'])]; h.k = float(np.median(kk)); h.at = Cw.copy(); f = h.on(A, c['foot'], 'y', 0.)[0]; h.at = Cw + np.array([-.30 - f[0], 0, -13.02 - f[2]]); return dict(S=h.S.tolist(), o=h.o.tolist(), k=h.k, at=h.at.tolist())
if __name__ == '__main__':
    import os; O = json.load(open(FIX)) if os.path.exists(FIX) else {}
    for n in [int(a) for a in sys.argv[1:]] or (3, 2): O[str(n)] = solve(n); json.dump(O, open(FIX, 'w')); h = hall(n); print('   camera', h.cam(CASE[n]['n']).round(2), 'north wall foot', h.on(CASE[n]['n'], CASE[n]['wall'], 'y', 0.).tolist())
