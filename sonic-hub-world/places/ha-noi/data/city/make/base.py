"""What every step needs: the height of 2016 under any point of the frame, the footprints of a square, the ways of the map."""
import numpy as np, pickle, os; from frame import *
D = '/home/claude/hn/data/'; _h = None; SRC = 'h13.npz' if os.path.exists(D + 'h13.npz') else 'h16.npz'      # (years.py: June 2013 laid over the heights of 2016)
def _load():
    global _h
    if _h is None:
        z = np.load(D + SRC); H = z['H']; x0, y0, st = float(z['x0']), float(z['y0']), float(z['step'])
        from pyproj import Transformer; T = Transformer.from_crs('EPSG:4326', 'EPSG:32648', always_xy=True); g = np.stack(np.meshgrid(np.linspace(-9000, 9000, 13), np.linspace(-9500, 9500, 13)), -1).reshape(-1, 2); la, lo = f2ll(g); X, Y = T.transform(lo, la); P = lambda q: np.stack([np.ones(len(q)), q[:, 0], q[:, 1], q[:, 0] ** 2, q[:, 0] * q[:, 1], q[:, 1] ** 2], 1); k = 1e-3; C = np.linalg.lstsq(P(g * k), np.stack([X, Y], 1), rcond=None)[0]; e = P(g * k) @ C - np.stack([X, Y], 1); assert np.abs(e).max() < .3, np.abs(e).max()
        _h = (H, x0, y0, st, C, P, k)
    return _h
def height(p):
    """metres above the ground of what stood at p (n, 2) in June 2013, as far as that is known, else in 2016 (0: nothing)"""
    H, x0, y0, st, C, P, k = _load(); p = np.asarray(p, float); s = p.shape[:-1]; q = P(p.reshape(-1, 2) * k) @ C; c = ((q[:, 0] - x0) / st).astype(int); r = ((y0 - q[:, 1]) / st).astype(int); ok = (c >= 0) & (c < H.shape[1]) & (r >= 0) & (r < H.shape[0]); o = np.zeros(len(q), np.float32); o[ok] = H[r[ok], c[ok]] / 2.; return o.reshape(s)
def ways():
    W, N, R = pickle.load(open(D + 'osm.pkl', 'rb')); return W, N, R
def line(w): return ll2f([g['lat'] for g in w['geometry']], [g['lon'] for g in w['geometry']])
