"""the iron rail of the gallery's first bay, bar by bar, out of the pan 27.4–29.8 s of film 3110: how long the bay is from the pier P1 to the post at 507's wall"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from scipy.optimize import least_squares
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}; C.update({float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items() if float(k) not in (104.4,)})
B_ = 's4 d s3 c s2 b s1 a s0 z s-1 y s-2 x s-3 end'.split(); s = 1.5
M = {27.4: dict(d=(975, 645), c=(812, 780), b=(562, 990), s4=(1037, 603), s3=(897, 722), s2=(703, 888)),
     28.4: dict(d=(1432, 232), c=(1225, 352), b=(922, 540), a=(430, 845), s4=(1515, 187), s3=(1338, 297), s2=(1095, 442), s1=(715, 695)),
     28.8: dict(z=(125, 915), a=(905, 640), b=(1487, 440), c=(1885, 300), s0=(575, 775), s1=(1222, 548), s2=(1692, 382)),
     29.2: {'y': (165, 620), 'z': (912, 572), 'a': (1662, 542), 's-1': (548, 612), 's0': (1293, 583)},
     29.6: {'x': (550, 275), 'y': (1042, 383), 'z': (1688, 508), 's-2': (785, 330), 's-1': (1340, 442), 's-3': (372, 235), 'end': (150, 183)},
     29.8: {'x': (1097, 372), 'y': (1550, 525), 's-2': (1292, 437), 's-3': (935, 310), 'end': (752, 243)}}
L = {27.4: dict(s4=(1027, 1022)), 28.4: dict(s2=(1066, 1035), c=(1185, 915), s3=(1278, 835), d=(1365, 755), s4=(1437, 660)), 28.8: dict(b=(1325, 1073), s2=(1480, 992), c=(1630, 915), s3=(1762, 852)), 29.6: {'x': (700, 862), 's-2': (868, 920), 'y': (1055, 985)}, 29.8: {'x': (1095, 932), 's-2': (1250, 1010)}}
T = {27.4: [(300, 760), (600, 661), (900, 488)], 28.4: [(100, 560), (600, 330), (1000, 145)], 28.8: [(100, 525), (900, 285), (1500, 95)]}      # points about the tube's axis
T[27.4] = [(300, (766 + 890) / 2), (600, (608 + 714) / 2), (900, (449 + 541) / 2)]
ts = list(M); n = len(B_); z0 = np.array([-2.9 + .16 * i for i in range(n)])
def pj(c, X): return cv2.projectPoints(np.asarray(X, float).reshape(-1, 1, 3), c[:3], c[3:6], K, D)[0].reshape(-1, 2)
def res(v, full=False):
    z = dict(zip(B_, v[:n])); xr, ym, yl, yt = v[n:n + 4]; o = []; tab = {}
    for j, t in enumerate(ts):
        c = v[n + 4 + 6 * j:n + 10 + 6 * j]
        for src, y in ((M, ym), (L, yl)):
            if t in src:
                a = list(src[t]); u = pj(c, [(xr, y - (.012 if q[0] == 's' and src is M else 0), z[q]) for q in a]) - np.array([src[t][q] for q in a]) / s; o += list(u.ravel() / 1.2); tab[t, 'mid' if src is M else 'low'] = {q: u[i].round(1).tolist() for i, q in enumerate(a)}
        if t in T:
            u = pj(c, [(xr, yt, zz) for zz in np.linspace(-3.0, -1.2, 40)])
            for p in T[t]: p = np.array(p) / s; i = int(np.clip(np.argmin(np.hypot(*(u - p).T)), 1, 38)); e = u[i + 1] - u[i - 1]; e /= np.linalg.norm(e); w = p - u[i]; o.append((e[0] * w[1] - e[1] * w[0]) / 3)
    c0 = v[n + 4:n + 10]; d = c0 - C[27.4][:6]; o += list(d[:3] / .003) + list(d[3:] / .015) + [(xr + .22) / .06, (yl - .06) / .03]; return tab if full else np.array(o)
near = lambda t: C[min(C, key=lambda q: abs(q - t))][:6]
v0 = np.concatenate([z0, [-.22, .69, .06, .885], near(27.4), near(28.4)]); r = None
# the later frames start from the one before, turned by what the bars say
def grow():
    v = np.concatenate([z0, [-.22, .69, .06, .885]]); c = near(28.4).copy(); cams = [near(27.4).copy(), c]; z = dict(zip(B_, z0))
    for t in ts[2:]:
        a = list(M[t]); best = None
        for yaw in np.linspace(-1.6, 1.6, 17):
            R = cv2.Rodrigues(c[:3])[0]; Y = cv2.Rodrigues(np.array([0, yaw, 0]))[0]; R2 = R @ Y.T; e = -R.T @ c[3:6]; q0 = np.concatenate([cv2.Rodrigues(R2)[0].ravel(), -R2 @ e])
            f = lambda q: np.concatenate([(pj(q, [(-.22, .69, z[k]) for k in a]) - np.array([M[t][k] for k in a]) / s).ravel() / 5, (-cv2.Rodrigues(q[:3])[0].T @ q[3:6] - e) / .15])
            g = least_squares(f, q0, loss='soft_l1', max_nfev=60)
            if best is None or g.cost < best.cost: best = g
        c = best.x; cams.append(c); print(t, 'start', round(best.cost, 1), (-cv2.Rodrigues(c[:3])[0].T @ c[3:6]).round(2))
    return np.concatenate([v] + cams)
v0 = grow(); r = least_squares(res, v0, loss='soft_l1', x_scale='jac', max_nfev=500); cov = np.linalg.pinv(r.jac.T @ r.jac); sd = np.sqrt(np.diag(cov))
print('cost', round(r.cost, 1), len(r.fun)); print('x_rail, y_mid, y_low, y_tube', r.x[n:n + 4].round(3), sd[n:n + 4].round(3))
z = r.x[:n]; print({b: (round(float(a), 3), round(float(q), 3)) for b, a, q in zip(B_, z, sd)}); print('steps', np.diff(z).round(3))
for j, t in enumerate(ts): c = r.x[n + 4 + 6 * j:n + 10 + 6 * j]; print(t, 'eye', (-cv2.Rodrigues(c[:3])[0].T @ c[3:6]).round(3))
for k, q in res(r.x, True).items(): print(k, q)
if '--rays' in sys.argv:
    for t in (27.4, 28.4):
        c = near(t); R = cv2.Rodrigues(c[:3])[0]; e = -R.T @ c[3:6]; print(t, 'eye', e.round(3))
        for xr in (-.17, -.22, -.27):
            o = {}
            for nm, src in (('mid', M), ('low', L)):
                for q, p in src.get(t, {}).items():
                    u = cv2.undistortPoints(np.float64([[p]]) / s, K, D).ravel(); d = R.T @ np.array([u[0], u[1], 1.]); k = (xr - e[0]) / d[0]; P = e + k * d; o[nm + ' ' + q] = (round(float(P[2]), 3), round(float(P[1]), 3))
            print('  x', xr, o)
