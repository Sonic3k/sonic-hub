"""which way the block runs in the street film: the vanishing point of the cage's own bars (they run along the block's front), against the piece's axes, which had been set by the houses across"""
import sys; sys.path.insert(0,'/home/claude/vb/sfm'); import around as A, cv2, numpy as np
from ortho import K, D
def refine(g, a, b, n=80, w=12):
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); m = np.array([-d[1], d[0]]); P = []
    for t in np.linspace(.02, .98, n):
        c = a+(b-a)*t; s = np.arange(-w, w+.01, .5); q = c+s[:, None]*m; v = cv2.remap(g, q[:, 0].astype(np.float32)[None], q[:, 1].astype(np.float32)[None], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[0]; e = np.abs(np.gradient(v))
        for i in np.argsort(-e)[:3]:
            if e[i] > 3: P.append(q[i])
    P = np.array(P); best = None; r = np.random.default_rng(1)
    for _ in range(600):
        i, j = r.integers(0, len(P), 2); u = P[j]-P[i]; l = np.linalg.norm(u)
        if l < 40: continue
        k = np.abs((P-P[i])@np.array([-u[1], u[0]])/l) < 1.2
        if best is None or k.sum() > best.sum(): best = k
    return P[best]
def direction(edges, g):
    N = []
    for a, b in edges:
        P = refine(g, a, b); q = cv2.undistortPoints(P.reshape(-1, 1, 2).astype(np.float64), K, D).reshape(-1, 2); q = np.c_[q, np.ones(len(q))]; q /= np.linalg.norm(q, axis=1)[:, None]; n = np.linalg.svd(q)[2][-1]; N.append(n)
    N = np.array(N); s = np.linalg.svd(N); d = s[2][-1]; return d, np.degrees(np.arcsin(np.abs(N@d))), N
E = {269: [((650, 235), (1000, 5)), ((672, 355), (1270, 168)), ((690, 440), (1270, 398)), ((690, 466), (1270, 468)), ((712, 567), (1270, 670)), ((712, 590), (1180, 718))],
     268: [((440, 178), (700, 6)), ((470, 300), (1240, 100)), ((500, 408), (1270, 424)), ((500, 436), (1270, 508)), ((530, 522), (1160, 716)), ((560, 628), (720, 716))]}
if __name__ == '__main__':
    for t, ed in E.items():
        im = A.frame(3109, int(A.STR.p.n[A.STR.p.near(t)])); g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.).astype(np.float32); d, r, N = direction(ed, g); i = A.STR.p.near(t); w = A.STR.M@A.STR.p.R[i].T@d; w = -w if w[2] > 0 else w; print(t, 'n', int(A.STR.p.n[i]), 'bars run toward', round(np.degrees(np.arctan2(w[0], -w[2])), 2), 'tilt', round(np.degrees(np.arcsin(w[1])), 2), 'off', np.round(r, 2))
