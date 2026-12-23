"""python3 curve.py: how the film's camera turns light into a picture: the middling colours of every large surface in the frames (fit_in.py) against the light the model has there"""
import pickle, numpy as np, cv2; from scipy.optimize import least_squares
d = pickle.load(open('/home/claude/vb/fit/in.pkl', 'rb')); names = d['names']; R = []; F = list(d['out'])
for j, (n, o) in enumerate(d['out'].items()):
    if n == 'H2': continue
    for i in np.unique(o['id']):
        if i < 0 or i >= len(names): continue
        m = cv2.erode((o['id'] == i).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        if m.sum() < 220: continue
        f, l = np.median(o['fr'][m], 0), np.median(o['im'][m], 0)
        if f.max() > 246 or f.max() < 12: continue
        R.append((j, i, m.sum(), f, l))
enc = lambda v: np.where(v <= .0031308, 12.92 * v, 1.055 * np.maximum(v, 1e-9) ** (1 / 2.4) - .055) * 255
J = np.array([r[0] for r in R]); W = np.sqrt(np.array([r[2] for r in R]) / 500.).clip(.6, 3); FR = np.array([r[3] for r in R]); LM = np.maximum(np.array([r[4] for r in R]), 1e-6); print(len(R), 'surfaces in', len(set(J)), 'frames')
KEEP = {'wall', 'wallwhite', 'ceil', 'laminate', 'mah', 'mahd', 'kitchenwood', 'creamtile', 'whitetile', 'plaid', 'mauve', 'cab', 'sofawood', 'bedwood', 'aluw', 'shelfwood', 'terracotta', 'trim', 'goldleaf', 'quilt', 'white', 'steelm'}; GOOD = np.array([names[r[1]][0] in KEEP for r in R]); nf = len(F)
def curve(x, p): g, b, a = p; y = np.maximum(x, 1e-9) ** g; return y * (1 + .25 * b) / (1 + b * y) + a
def res(v, full=False):
    p, G = (np.exp(v[0]), np.exp(v[1]), v[2]), v[3:].reshape(-1, 3); x = LM * np.exp(G[J]); out = enc(np.clip(curve(x, p), 0, 1)); return out if full else np.concatenate([((out - FR) * W[:, None])[GOOD].ravel() / 12, (G - G.mean(1, keepdims=True)).ravel() * 1.5, [v[0] * 3, v[1] * .5, v[2] * 40]])
g0 = []
for j in range(nf):
    w = (J == j) & np.array([names[r[1]][0] == 'wall' for r in R]); w = w if w.any() else J == j; f = (FR[w].mean(1) / 255.) ** 2.2; g0.append(np.log(np.median(f) / np.median(LM[w].mean(1))) if w.any() else 0.)
v0 = np.concatenate([[0., np.log(.4), .002], np.repeat(g0, 3)]); lo = np.concatenate([[-.5, -4., 0.], v0[3:] - 1.6]); hi = np.concatenate([[.5, 1.5, .02], v0[3:] + 1.6])
s = least_squares(res, v0, loss='soft_l1', bounds=(lo, hi)); p = np.exp(s.x[0]), np.exp(s.x[1]), s.x[2]; G = s.x[3:].reshape(-1, 3); print('gamma %.3f, shoulder %.3f, black %.4f' % p, 'left over', np.median(abs(res(s.x, True) - FR)[GOOD]).round(1))
for j, n in enumerate(F): print(n, 'opening %.2f' % np.exp(G[j, 1]), 'white r/g %.2f b/g %.2f' % (np.exp(G[j, 0] - G[j, 1]), np.exp(G[j, 2] - G[j, 1])))
# what each paint would need
out = res(s.x, True); acc = {}
def inv(v, p): s_ = np.clip(v / 255., 1e-4, .999); l = np.where(s_ <= .04045, s_ / 12.92, ((s_ + .055) / 1.055) ** 2.4); y = np.maximum(l - p[2], 1e-5); y = y / np.maximum((1 + .25 * p[1]) - p[1] * y, 1e-3); return y ** (1 / p[0])
for r, o in zip(R, out): acc.setdefault(names[r[1]][0], []).append((r[2], inv(r[3], p) / np.maximum(r[4] * np.exp(G[r[0]]), 1e-7), F[r[0]], r[3].round(), o.round()))
for k, v in sorted(acc.items(), key=lambda q: -sum(a[0] for a in q[1])): w = np.array([a[0] for a in v], float); q = np.exp((np.log(np.array([a[1] for a in v])) * w[:, None]).sum(0) / w.sum()); print(f'{k:12} {int(w.sum()):6}', q.round(2), ' '.join(f"{a[2]}:{a[3].astype(int).tolist()}/{a[4].astype(int).tolist()}" for a in sorted(v, key=lambda a: -a[0])[:4]))
