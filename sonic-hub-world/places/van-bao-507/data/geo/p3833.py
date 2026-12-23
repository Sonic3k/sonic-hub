"""his own pictures out of the cage in the rain, 13 July 2010 (IMG_3831-3834): where he stood, and how the row across the street lies in them"""
import sys, numpy as np; sys.path.insert(0, '/home/claude/vb/make')
from scipy.optimize import least_squares
from quarter import ME, X0
F = .994 * 1280; W, H = 1280, 960
w = lambda x, y, z: (ME @ np.array([x, y, z, 1.]))[:3]
f = lambda z, y, d=0.: w(X0(z, d), y, z)
O33 = {'43 rail L': (f(-1.95, -2.45), (300, 833)), '43 rail R': (f(2.1, -2.45), (680, 848)), '43 eave L': (f(-1.9, -.45, -.05), (308, 640)), '43 eave R': (f(2.12, -.45, -.05), (676, 640)), '43 apex': (f(.1, 1.3, -.05), (492, 530)),
    '45 rail L': (f(2.12, -3.0), (683, 845)), '45 rail R': (f(6.03, -3.0), (1007, 848)), '41 edge': (f(-1.98, -.4), (303, 700)), '41 up edge': (f(-2.02, 3.0, 1.1), (333, 250))}
O34 = {'43 rail L': (f(-1.95, -2.45), (42, 58)), '43 rail R': (f(2.1, -2.45), (442, 85)), '45 rail R': (f(6.03, -3.0), (768, 113)), '45 balc R': (f(6.03, -4.95 - .2, -.1), (745, 375)), '43 grille TL': (f(-1.5, -6.35, -.32), (105, 418)), '43 grille BR': (f(1.82, -8.95, -.32), (393, 585)), '41|43': (f(-1.95, -6.2), (66, 395)), '43|45': (f(2.1, -6.2), (430, 408)), '49 corner foot': (f(9.75, -11.), (955, 735)), '49 corner up': (f(9.75, -5.2), (1060, 225))}
def cam(p):
    a, b, r = np.radians(p[3:6]); q = np.array([np.sin(a) * np.cos(b), np.sin(b), -np.cos(a) * np.cos(b)]); s = np.array([np.cos(a), 0, np.sin(a)]); u = np.cross(s, q); s, u = s * np.cos(r) + u * np.sin(r), u * np.cos(r) - s * np.sin(r); return np.array(p[:3]), s, u, q
def px(P, p, F=F): c, s, u, q = cam(p); v = np.array(P, float) - c; z = v @ q; return np.array([W / 2 + F * (v @ s) / z, H / 2 - F * (v @ u) / z])
def fit(O, x0, box=((11.0, 1.1, .1), (11.7, 1.9, 2.8))):
    lo = list(box[0]) + [-360] * 3; hi = list(box[1]) + [360] * 3
    return least_squares(lambda p: np.concatenate([(px(P, p) - np.array(q)) / 10 for P, q in O.values()]), x0, loss='soft_l1', bounds=(lo, hi)).x
if __name__ == '__main__':
    for nm, O, x0 in (('3833', O33, [11.4, 1.5, 1.4, 92, 3, 0]), ('3834', O34, [11.4, 1.5, 1.4, 100, -20, 0])):
        P = fit(O, x0); print(nm, np.round(P, 2)); [print('  %-22s' % n, np.round(px(q[0], P) - np.array(q[1]), 0)) for n, q in O.items()]
