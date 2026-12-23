from row10 import *; import pickle
from p3833 import cam, f as mf
F16 = .994 * 1600
g = lambda z: 27.145 + .0504 * (z + 3.33)                       # the grille's own plane (measured from the street and from the cage)
print('model wall 43 at z', [(round(z, 2), np.round(mf(z, -6., 0.), 2)) for z in (-1.95, 0, 2.1)], 'grille', np.round(mf(0, -6., -.32), 2))
WALL = .33
def onwall(c, r, off=WALL):                                        # where a ray meets the plane x = g(z) + off
    # x0 + t rx = 27.145 + off + .0504 (z0 + t rz + 3.33)
    t = (27.145 + off + .0504 * (c[2] + 3.33) - c[0]) / (r[0] - .0504 * r[2]); return c + t * r
def px16(P, p): c, s, u, q = cam(p); v = np.atleast_2d(P) - c; z = v @ q; return np.stack([800 + F16 * (v @ s) / z, 600 - F16 * (v @ u) / z], 1)
def pnp(X, q, x0):
    fn = lambda p: ((px16(X, p) - q) / 4).ravel()
    r = least_squares(fn, x0, loss='cauchy', max_nfev=2000); return r.x, np.linalg.norm(px16(X, r.x) - q, axis=1), r
if __name__ == '__main__':
    M = pickle.load(open('row10m.pkl', 'rb')); 
    for n, x0 in ((3834, [11.5, 1.4, 1.6, 97, -27, 5]), (3831, [11.0, 1.4, 1.2, 95, -3, 0])):
        X, Q = [], []
        for (t, k), (p, q) in M.items():
            if k != n: continue
            for a, b in zip(p, q):
                try: c, r = filmray(t, *a)
                except Exception: continue
                X.append(onwall(c, r)); Q.append(b)
        X, Q = np.array(X), np.array(Q); print(n, len(X), 'points; z', np.round([X[:, 2].min(), X[:, 2].max()], 1), 'y', np.round([X[:, 1].min(), X[:, 1].max()], 1))
        x, e, r = pnp(X, Q, x0); J = r.jac; C = np.linalg.pinv(J.T @ J); print('  pose', np.round(x, 2), '±', np.round(np.sqrt(np.diag(C)), 2), 'median px', round(float(np.median(e)), 1), 'within 12 px', int((e < 12).sum())); pickle.dump((x, X, Q, e), open(f'pose{n}.pkl', 'wb'))
