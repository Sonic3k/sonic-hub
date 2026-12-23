"""the awning over 507's end of the gallery, solved from film 3110 (77–79 s) with the cameras: known are the cage, the rail, the door's side and the end wall; sought its outer edge, two long beams, cross bars, ends"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from scipy.optimize import least_squares
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}
# read in the frames (1280 × 720): points, and points lying on a line
P_ = {77.0: dict(RT=(287, 391), RB=(289, 503), CB=(384, 491), BL=(385, 432), BR=(457, 425), DT=(212, 203), tip=(489, 219), i2=(206, 76), o2=(298, 88), i3=(292, 138), o3=(366, 147), i1=(107, 10)),
      77.8: dict(RT=(250, 464), RB=(252, 590), CB=(352, 580), BL=(361, 512), BR=(438, 510), DT=(183, 266), tip=(482, 301), i2=(180, 126), o2=(281, 142), i3=(272, 200), o3=(356, 212), i1=(74, 43), nw=(262, 28), o1=(170, 20)),
      78.6: dict(RT=(264, 456), RB=(258, 590), CB=(369, 582), BL=(379, 512), BR=(468, 508), DT=(203, 245), tip=(516, 299), i2=(202, 87), o2=(304, 103), i3=(291, 171), o3=(387, 191)),
      79.0: dict(RT=(290, 445), RB=(290, 590), CB=(407, 566), BL=(411, 495), BR=(502, 497), DT=(220, 237), i2=(207, 69), o2=(320, 80), i3=(305, 160), o3=(400, 168))}
L_ = {77.0: dict(wall=[(271, 135), (276, 300)], cage=[(381, 175), (383, 330)], blind=[(453, 225), (455, 330)], rail=[(107, 405)], tube=[(180, 401)], inn=[(140, 30), (240, 100)], out=[(230, 14), (330, 111), (420, 187)], edge=[(300, 10), (350, 69), (420, 145)]),
      77.8: dict(wall=[(250, 190), (246, 500)], cage=[(365, 240), (357, 450)], blind=[(441, 300), (440, 420)], tube=[(33, 470), (140, 467)], inn=[(110, 68), (230, 165)], out=[(200, 50), (330, 185), (420, 277)], edge=[(300, 80), (350, 144), (420, 230)]),
      78.6: dict(wall=[(274, 170), (264, 440)], cage=[(393, 220), (380, 440)], blind=[(474, 300), (471, 420)], tube=[(5, 440), (130, 448)], inn=[(140, 37), (240, 127)], out=[(250, 24), (350, 142), (450, 257)], edge=[(330, 37), (400, 140), (470, 236)]),
      79.0: dict(wall=[(289, 165), (287, 420)], cage=[(413, 195), (409, 440)], blind=[(505, 285), (503, 420)], tube=[(15, 430), (150, 436)], inn=[(140, 24), (240, 105)], out=[(260, 24), (350, 116), (450, 220)], edge=[(360, 25), (420, 108), (480, 190)])}
for t, q in {77.0: dict(es=[(789, 40), (792, 200), (794.5, 400), (801, 640)], en=[(805, 40), (811, 200), (815, 400), (819, 600)], wn=[(869, 40), (873, 200), (877, 400), (886, 640)], p1n=[(43, 100), (47, 370)], p1s=[(96, 100), (96, 480)]),
             77.8: dict(es=[(804.4, 80), (804.6, 240), (806.7, 400), (808.3, 600)], en=[(827, 120), (831, 400), (833, 600)], wn=[(897, 80), (900.6, 240), (901.7, 400), (904.4, 600)], p1s=[(46, 160), (30, 400)]),
             78.6: dict(es=[(872, 80), (873, 240), (874.4, 400), (875, 560)], en=[(903, 80), (905.6, 240), (906.7, 400), (909, 560)], wn=[(983, 80), (986.7, 240), (988, 400), (989, 560)], p1s=[(30, 100), (15, 300)]),
             79.0: dict(es=[(907, 80), (918, 240), (926.7, 400), (932, 560)], en=[(946, 80), (954, 240), (961, 400), (969, 560)], p1s=[(22, 100), (9, 330)])}.items(): L_[t].update(q)
P_.update({80.2: dict(RT=(134, 247), RB=(147, 405), CB=(276, 377), BL=(279, 300), BR=(395, 308), tip=(436, 75.4)),
           81.8: dict(RT=(184, 136), RB=(191, 313), CB=(331, 292), BL=(339, 204.5), BR=(520, 233)),
           83.4: dict(RT=(159, 139), RB=(166, 354), CB=(328.4, 331), BL=(336, 223.7), BR=(581, 257))})
L_.update({80.2: dict(wall=[(115, 26), (126, 140)], cage=[(263, 96), (275, 256)], blind=[(387, 83), (394, 300)], tube=[(0, 231)], es=[(875, 40), (887.3, 200), (895.5, 400), (901, 560)], en=[(947, 400), (953, 500), (958, 600)], wn=[(1053, 40), (1060.5, 200), (1072.7, 400), (1079.5, 560)]),
           81.8: dict(wall=[(176.6, 6), (187.5, 128)], cage=[(328, 19), (334.5, 190)], blind=[(511.5, 19), (520, 230)], tube=[(0, 101)], es=[(1003.6, 200), (1002.7, 400), (1004.5, 590)], en=[(1078.6, 200), (1079.5, 400), (1081.8, 590)], sw=[(545.4, 20), (553, 250)]),
           83.4: dict(wall=[(159, 26), (170.6, 115)], cage=[(333.5, 32), (333.5, 160)], blind=[(579.6, 13), (581, 240)], tube=[(2.5, 105.5)], sw=[(622.5, 19), (625.7, 310)])})
names = 'xe ye xo yo xi yi z1 z2 z3 zs zn sl dx dy'.split(); x0 = np.array([-1.75, 2.35, -1.2, 2.45, -.45, 2.6, -2.9, -1.6, 0., 3.1, -3., 0., .05, .05]); n = len(names)
KN = np.array([[-.22, .875, -.39], [-.22, 0., -.39], [-1.26, -.07, .07], [-1.23, .40, .13], [-1.23, .40, 3.0], [-.30, 0, -.41], [-3.80, 0, -3.08], [-3.80, 0, -3.54], [-4.02, 0, -3.54], [-.42, 0, -3.50], [-.42, 0, -3.06], [-.45, 0, 6.32]])
SG = np.array([(.4, .03, .8), (.4, .03, .8), (.8, .3, .8), (.8, .4, .8), (.8, .4, .8), (.4, .03, .8)] + [(.015,) * 3] * 3 + [(.02,) * 3] * 2 + [(.8,) * 3]); T = list(P_)
def split(v): d = dict(zip(names, v)); k = KN + v[n:n + KN.size].reshape(-1, 3); return d, k, v[n + KN.size:].reshape(len(T), 6)
def world(d, k):
    y = lambda b, z: b + d['sl'] * (z - 0); q = lambda a, z: np.array([d['x' + a], y(d['y' + a], z), z])
    P = dict(RT=k[0], RB=k[1], CB=k[2], BL=k[3], BR=k[4], DT=np.array([.14 - d['dx'], 2.06 + d['dy'], -.25]), tip=q('e', d['zs']), nw=q('e', d['zn']), i1=q('i', d['z1']), o1=q('o', d['zn']), i2=q('i', d['z2']), o2=q('o', d['z2']), i3=q('i', d['z3']), o3=q('o', d['z3']))
    U = np.array([0, 1., 0]); L = dict(wall=(k[5] + U * .2, k[5] + U * 2.6), cage=(k[2] + U * .3, k[2] + U * 2.5), blind=(k[4], k[4] + U * 2), tube=(k[0], np.array([k[0][0], k[0][1] + .01, -3.05])), rail=(k[0], np.array([k[0][0], k[0][1] + .01, -3.05])), es=(k[6] - U * 2, k[6] + U * 2), en=(k[7] - U * 2, k[7] + U * 2), wn=(k[8] - U * 2, k[8] + U * 2), sw=(k[11] - U * 2, k[11] + U * 3), p1n=(k[9], k[9] + U * 2.7), p1s=(k[10], k[10] + U * 2.7), inn=(q('i', -2.6), q('i', 0)), out=(q('o', -2.6), q('o', 2.9)), edge=(q('e', -2.6), q('e', d['zs']))); return P, L
def pj(c, X): return cv2.projectPoints(np.asarray(X, float).reshape(-1, 1, 3), c[:3], c[3:], K, D)[0].reshape(-1, 2)
def res(v, full=False):
    d, k, cs = split(v); P, L = world(d, k); o = []; tab = {}
    for t, c in zip(T, cs):
        a = list(P_[t]); r = (pj(c, [P[q] for q in a]) - np.array([P_[t][q] for q in a])); o += list(r.ravel() / 1.5); tab[t] = {q: r[i].round(1).tolist() for i, q in enumerate(a)}
        for q, pts in L_[t].items():
            m = np.linspace(0, 1, 12)[:, None]; u = pj(c, L[q][0] * (1 - m) + L[q][1] * m)
            for x in pts: i = int(np.argmin(np.hypot(*(u - x).T))); i = min(max(i, 1), 10); e = u[i + 1] - u[i - 1]; e /= np.linalg.norm(e); w = np.array(x) - u[i]; s = float(e[0] * w[1] - e[1] * w[0]); o.append(s / 1.5); tab[t].setdefault(q, []).append(round(s, 1))
    o += list(((k - KN) / SG).ravel()) + [(d['zs'] - k[4][2]) / .12, d['sl'] / .02, (d['dx'] - .05) / .04, (d['dy'] - .05) / .04, ((d['ye'] - d['yo']) / (d['xe'] - d['xo']) - (d['yo'] - d['yi']) / (d['xo'] - d['xi'])) / .06]
    return tab if full else np.array(o)
v0 = np.concatenate([x0, np.zeros(KN.size)] + [C[min(C, key=lambda q: abs(q - t))][:6] for t in T]); r = least_squares(res, v0, loss='soft_l1', x_scale='jac', max_nfev=400); cov = np.linalg.pinv(r.jac.T @ r.jac)
d, k, cs = split(r.x); print('cost', round(r.cost, 1), len(r.fun)); print({a: (round(b, 3), '±', round(s, 3)) for a, b, s in zip(names, r.x, np.sqrt(np.diag(cov)))}); print((k - KN).round(3).tolist())
for t, c in zip(T, cs): R = cv2.Rodrigues(c[:3])[0]; print(t, 'eye', (-R.T @ c[3:]).round(2), 'was', '')
for t, q in res(r.x, True).items(): print(t, q)
json.dump({str(t): c.tolist() for t, c in zip(T, cs)}, open('/home/claude/vb/sfm/s/awncams.json', 'w'))
