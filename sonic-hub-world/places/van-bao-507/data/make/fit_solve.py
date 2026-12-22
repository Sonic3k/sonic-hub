import pickle, numpy as np, cv2, sys
D = pickle.load(open('/home/claude/vb/fit/out.pkl', 'rb')); res, ids = D['res'], D['ids']; lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
rows = []; views = list(res)
for vi, a in enumerate(views):
    r = res[a]; fr = lin(r['fr'][..., ::-1].astype(np.float32) / 255); raw = r['fr'].max(2); lo = r['fr'].min(2); idm = r['id']; k = np.ones((7, 7), np.uint8); e = (cv2.dilate(idm.astype(np.float32), k) == cv2.erode(idm.astype(np.float32), k)) & (r['z'] > 0) & (raw < 232) & (lo > 14) & (idm >= 0) & (idm < len(ids))
    su, sk = r['sun'], r['sky']; y, x = np.nonzero(e); sel = np.random.default_rng(1).permutation(len(y))[:7000]; y, x = y[sel], x[sel]; rows.append(np.c_[np.full(len(y), vi), idm[y, x], fr[y, x], su[y, x], sk[y, x]])
R = np.concatenate(rows); V, I = R[:, 0].astype(int), R[:, 1].astype(int); F, Su, Sk = R[:, 2:5], np.maximum(R[:, 5:8], 0), np.maximum(R[:, 8:11], 0); nv, ni = len(views), len(ids); cnt = np.bincount(I, minlength=ni)
white = np.array([k[0] == 'limewhite' for k in ids]); L = np.log(np.maximum(F, 1e-4)); G = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
def solve(c, s, it=14, lam=260.):
    m = np.log(np.maximum(np.exp(s) * Su[:, c] + Sk[:, c], 2e-4)); y = L[:, c] / G - m; w = np.ones(len(y)); n = nv + ni; e = np.zeros(nv); b = np.zeros(ni)
    for _ in range(it):
        A = np.zeros((n, n)); r = np.zeros(n); np.add.at(A, (V, V), w); np.add.at(A, (nv + I, nv + I), w); np.add.at(A, (V, nv + I), w); np.add.at(A, (nv + I, V), w); np.add.at(r, V, w * y); np.add.at(r, nv + I, w * y); A[np.arange(nv, n), np.arange(nv, n)] += lam + white * 1e6; A[np.arange(nv), np.arange(nv)] += 1e-3; q = np.linalg.solve(A, r); e, b = q[:nv], q[nv:]; d = y - e[V] - b[I]; w = 1 / np.maximum(np.abs(d), .06) * .06
    return np.minimum(np.abs(d), .7).mean(), e, b
S = []; E = []; B_ = []
for c in range(3):
    g = np.arange(-1.6, 2.01, .3); q = [solve(c, s, 6)[0] for s in g]; k = int(np.argmin(q)); g2 = np.arange(g[k] - .25, g[k] + .26, .1); q2 = [solve(c, s, 8)[0] for s in g2]; s = g2[int(np.argmin(q2))]; er, e, b = solve(c, s); S.append(s); E.append(e); B_.append(b); print('RGB'[c], 'sun ×', round(float(np.exp(s)), 2), 'miss', round(er, 3), [round(float(v), 3) for v in q])
PV = {}
S, E, B_ = np.array(S), np.array(E).T, np.array(B_).T; print('sun per 3.0:', (np.exp(S) * 3).round(2))
for i, a in enumerate(views): print(a, 'exposure', np.exp(E[i]).round(2))
for i in np.argsort(-cnt)[:80]:
    if cnt[i] > 60: k = ids[i]; print(f'{k[0]:12s}', '%3d %3d %3d' % k[1:], cnt[i], 'x', np.exp(B_[i]).round(2))
np.savez('/home/claude/vb/fit/out_sol.npz', s=S, b=B_, e=E, cnt=cnt)

m = np.log(np.maximum(np.exp(S) * Su + Sk, 2e-4)); d = np.abs(L / G - m - E[V] - B_[I]).mean(1); print('contrast', G, {a: round(float(np.median(d[V == i])), 2) for i, a in enumerate(views)}, 'all', round(float(np.median(d) * G), 3))
