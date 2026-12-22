"""the pictures of 13 July 2010 set where they were taken: by the grille of number 43, whose four corners are known from the street and the film, and by what is upright and level on the row"""
from row10 import *; from p3833 import cam
F16 = .994 * 1600; gx = lambda z: 27.145 + .0504 * (z + 3.33)
def px16(X, p): c, s, u, q = cam(p); v = np.atleast_2d(X) - c; z = v @ q; return np.stack([800 + F16 * (v @ s) / z, 600 - F16 * (v @ u) / z], 1)
G = [P['43 grille TL'], P['43 grille TR'], P['43 grille BL'], P['43 grille BR']]
# seams: name -> (offset of its plane from the grille's, [(x, y) of points down it])
OBS = {3834: dict(grille=[(132, 521), (497, 531), (149, 731), (490, 733)], seams={'41|43': (.33, [(47, 80), (86, 500), (113, 760)]), '43|45': (.33, [(556, 110), (541, 420), (533, 560), (527, 790)]), '45 R': (.33, [(941, 272), (921, 440), (903, 560), (896, 690)])},
              levels={'43 rail top': (.30, [(47, 72), (556, 106)]), '43 course': (.30, [(84, 492), (536, 506)]), '43 foot of rail': (.30, [(57, 172), (550, 198)])})}
def solve(n, x0, sig=(.12, .35, .8), mid=(11.5, 1.4, 1.4)):
    O = OBS[n]; sn, ln = list(O['seams']), list(O['levels']); ns = len(sn)
    def un(p): return p[:6], p[6:6 + ns], p[6 + ns:6 + ns + len(ln)], p[6 + ns + len(ln):].reshape(-1, 2) if False else None
    def res(p, full=False):
        q, zs, ys, _ = un(p); o = list(((px16(np.array(G), q) - np.array(O['grille'])) / 8).ravel())
        for z, n_ in zip(zs, sn):                              # an upright line: each picked point must lie on it
            off, pts = O['seams'][n_]; a, b = px16([[gx(z) + off, -3, z], [gx(z) + off, -9, z]], q); d = (b - a) / np.linalg.norm(b - a); o += [((np.array(t) - a) @ [d[1], -d[0]]) / 2.5 for t in pts]
        for y, n_ in zip(ys, ln):
            off, pts = O['levels'][n_]; a, b = px16([[gx(-3.6) + off, y, -3.6], [gx(.8) + off, y, .8]], q); d = (b - a) / np.linalg.norm(b - a); o += [((np.array(t) - a) @ [d[1], -d[0]]) / 2.5 for t in pts]
        o += list((q[:3] - np.array(mid)) / np.array(sig)); return np.array(o)
    r = least_squares(res, np.concatenate([x0, [-3.7, .9, 5.2], [-2.4, -6., -3.3]]), loss='soft_l1', max_nfev=3000); q, zs, ys, _ = un(r.x); J = r.jac; C = np.linalg.pinv(J.T @ J); return r.x, res(r.x), np.sqrt(np.diag(C)), sn, ln
if __name__ == '__main__':
    x, o, s, sn, ln = solve(3834, [11.5, 1.4, 1.4, 97, -27, 5]); print('pose', np.round(x[:6], 2), '±', np.round(s[:6], 2)); print(dict(zip(sn, np.round(x[6:9], 2))), dict(zip(ln, np.round(x[9:12], 2)))); print('grille px', np.round((px16(np.array(G), x[:6]) - np.array(OBS[3834]['grille'])), 1).tolist()); print(np.round(o, 1))
    np.save('pose3834.npy', x)
