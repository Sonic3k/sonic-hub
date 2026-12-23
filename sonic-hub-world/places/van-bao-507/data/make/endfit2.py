"""507's end of the gallery in the stair's own axes: the iron rail bar by bar (evenly set), its end post, the end wall with gate, number, edge and corner; film 3110, 1–2.6 s and the turn 27.4–33 s. Fixed: the two cameras of 1.0 and 2.6 s (solved with the stair)"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from scipy.optimize import least_squares
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}; C.update({float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items() if float(k) not in (104.4,)})
I = dict(e=0, s4=.5, d=1, s3=1.5, c=2, s2=2.5, b=3, s1=3.5, a=4, s0=4.5, z=5, S1=5.5, y=6, S2=6.5, x=7, S3=7.5, w=8, end=8)
g15 = lambda **k: {a: (p[0] / 1.5, p[1] / 1.5) for a, p in k.items()}; g14 = lambda **k: {a: (p[0] / 1.4, p[1] / 1.4) for a, p in k.items()}; g2 = lambda **k: {a: (p[0] / 2, 360 + p[1] / 2) for a, p in k.items()}
MID = {1.0: g2(e=(393, 285), s4=(335, 335), d=(262, 352), s3=(172, 425), c=(72, 470)), 2.6: g2(e=(910, 265), s4=(848, 320), d=(768, 345), s3=(678, 405), c=(583, 440), s2=(467, 525), b=(328, 575)),
       27.4: g15(d=(975, 645), c=(812, 780), b=(562, 990), s4=(1037, 603), s3=(897, 722), s2=(703, 888)), 28.4: g15(d=(1432, 232), c=(1225, 352), b=(922, 540), a=(430, 845), s4=(1515, 187), s3=(1338, 297), s2=(1095, 442), s1=(715, 695)),
       28.8: g15(z=(125, 915), a=(905, 640), b=(1487, 440), c=(1885, 300), s0=(575, 775), s1=(1222, 548), s2=(1692, 382)), 29.2: g15(y=(165, 620), z=(912, 572), a=(1662, 542), S1=(548, 612), s0=(1293, 583)),
       29.6: g15(x=(550, 275), y=(1042, 383), z=(1688, 508), S2=(785, 330), S1=(1340, 442), end=(150, 183)), 29.8: g15(x=(1097, 372), y=(1550, 525), S2=(1292, 437), end=(752, 243)), 30.2: g14(end=(1575, 400))}
LOW = {28.4: g15(s2=(1066, 1035), c=(1185, 915), s3=(1278, 835), d=(1365, 755), s4=(1437, 660)), 28.8: g15(b=(1325, 1073), s2=(1480, 992), c=(1630, 915), s3=(1762, 852)), 29.6: g15(x=(700, 862), S2=(868, 920), y=(1055, 985)), 29.8: g15(x=(1095, 932), S2=(1250, 1010))}
# on the end wall and the post: gate's bars (tl, tr, bl, br), its frame's west edge (gw), the number's corners, the wall's west edge (we), its corner with the gallery's long wall (ec); the post: its top at the wall (pa), its top's near corner (pb), the edges down from both, its far edge (pc)
PT = {30.2: g14(br=(850, 948), lr=(686, 150), pa=(1200, 165), pb=(1322, 218)), 30.6: g14(ur=(1187, 228), lr=(1187, 452), pa=(1650, 545), la=(1187, 285), lb=(1187, 393)), 32.0: g14(tl=(392, 93), tr=(1207, 63), ul=(388, 973), ur=(1230, 970), n0=(1120, 268), n1=(1258, 268), n2=(1260, 348), n3=(1123, 348)), 33.0: g14(tl=(398, 503), tr=(1122, 494), n0=(1048, 680), n1=(1168, 680), n2=(1172, 748), n3=(1044, 748), bw=(1514, 296))}
PT[33.0].update(g14(bg=(742, 268)))
PT.update({33.4: g14(tl=(547, 625), tr=(1265, 577), n0=(1205, 768), n1=(1330, 765), n2=(1335, 838), n3=(1210, 842), cc=(442, 208), bg=(877, 375)), 33.8: g14(tl=(1230, 665), cc=(1048, 268), bg=(1522, 357), r0t=(130, 345), r1t=(668, 573), r1b=(665, 895), r0b=(62, 805)),
           34.2: g14(r0t=(1088, 385), r1t=(1620, 537), r1b=(1697, 890), r0b=(1125, 820), l1t=(825, 318), l1b=(815, 787))})
LN = {30.2: dict(pav=[(1202, 300), (1208, 560)], pbv=[(1318, 320), (1315, 500)], pcv=[(1588, 260), (1545, 520)]), 30.6: dict(pav=[(1636, 620), (1590, 920)], pbv=[(1752, 660), (1712, 920)], gw=[(1242, 300), (1248, 700)]),
      32.0: dict(we=[(1653, 60), (1690, 640)], gw=[(1258, 150), (1268, 800)]), 33.4: dict(we=[(1668, 560), (1750, 940)], cl=[(700, 180), (1300, 148)]), 33.8: dict(cl=[(1200, 225), (1600, 118)], ce=[(800, 40), (980, 200)]), 33.0: dict(we=[(1512, 480), (1560, 860)], ec=[(268, 440), (190, 900)], gw=[(1160, 520), (1180, 900)])}
LN = {t: {a: [(p[0] / 1.4, p[1] / 1.4) for p in q] for a, q in v.items()} for t, v in LN.items()}
ts = [27.4, 28.4, 28.8, 29.2, 29.6, 29.8, 30.2, 30.6, 32.0, 33.0, 33.4, 33.8, 34.2]; FX = [1.0, 2.6]
nm = 'xr ym yl z1 q zw gx0 gx1 gy0 gy1 gw we ec nx0 nx1 ny0 ny1 px0 px1 pd py la0 la1 yb uy ly xe cy bx by r0 r1 w0 w1 l1'.split(); x0 = np.array([-.25, .66, .05, -2.68, .323, .25, .25, 1.15, .1, 2.0, .05, -.25, 1.5, .1, .24, 1.7, 1.8, -.1, -.32, .2, .93, 1.0, .85, 2.35, 1.15, .82, 1.6, 2.75, .7, 2.4, -1., -.4, 1.75, 2.1, -1.2]); n = len(nm)
def pj(c, X):
    u = cv2.projectPoints(np.asarray(X, float).reshape(-1, 1, 3), c[:3], c[3:6], K, D)[0].reshape(-1, 2); return u + np.asarray(c[6:8]) * ((np.clip(u[:, 1:2], -400, 1100) - 360) / 360) if len(c) > 6 else u
def world(d):
    w = lambda x, y: (d['xr'] * 0 + x, y, d['zw'])
    P = dict(tl=w(d['gx1'], d['gy1']), tr=w(d['gx0'], d['gy1']), bl=w(d['gx1'], d['gy0']), br=w(d['gx0'], d['gy0']), ul=w(d['gx1'], d['uy']), ur=w(d['gx0'], d['uy']), lr=w(d['gx0'], d['ly']), n0=w(d['nx1'], d['ny1']), n1=w(d['nx0'], d['ny1']), n2=w(d['nx0'], d['ny0']), n3=w(d['nx1'], d['ny0']), pa=w(d['px0'], d['py']), pb=(d['px0'], d['py'], d['zw'] - d['pd']), la=w(d['gx0'], d['la0']), cc=(d['xe'], d['cy'], d['zw']), bg=w(d['bx'], d['by']), r0t=(d['xe'], d['w1'], d['r0']), r1t=(d['xe'], d['w1'], d['r1']), r1b=(d['xe'], d['w0'], d['r1']), r0b=(d['xe'], d['w0'], d['r0']), l1t=(d['xe'], d['w1'], d['l1']), l1b=(d['xe'], d['w0'], d['l1']), lb=w(d['gx0'], d['la1']), bw=w(d['we'], d['yb']))
    v = lambda x, z: (np.array([x, -.1, z]), np.array([x, 2.6, z])); zp = d['zw'] - d['pd']
    L = dict(cl=(np.array([-.2, d['cy'], d['zw']]), np.array([d['xe'], d['cy'], d['zw']])), ce=(np.array([d['xe'], d['cy'], -1.6]), np.array([d['xe'], d['cy'], d['zw']])), gw=v(d['gw'], d['zw']), we=v(d['we'], d['zw']), ec=v(d['xe'], d['zw']), pav=v(d['px0'], d['zw']), pbv=v(d['px0'], zp), pcv=v(d['px1'], zp)); return P, L
def res(v, full=False):
    d = dict(zip(nm, v)); P, L = world(d); o = []; tab = {}
    for j, t in enumerate(FX + ts):
        c = C[t] if t in FX else v[n + 6 * (j - 2):n + 6 * (j - 2) + 6]; s = 1.0 if t in FX else 2.0
        for src, y, tag in ((MID, d['ym'], 'mid'), (LOW, d['yl'], 'low')):
            if t in src: a = list(src[t]); u = pj(c, [(d['xr'], y - (.012 if tag == 'mid' and a_[0] in 'sS' else 0), d['z1'] + I[a_] * d['q']) for a_ in a]) - np.array([src[t][q] for q in a]); o += list(u.ravel() / s); tab[t, tag] = {q: u[i].round(1).tolist() for i, q in enumerate(a)}
        if t in PT: a = list(PT[t]); u = pj(c, [P[q] for q in a]) - np.array([PT[t][q] for q in a]); o += list(u.ravel() / s); tab[t, 'wall'] = {q: u[i].round(1).tolist() for i, q in enumerate(a)}
        for a, pts in LN.get(t, {}).items():
            m = np.linspace(0, 1, 30)[:, None]; X = L[a][0] * (1 - m) + L[a][1] * m; R = cv2.Rodrigues(np.asarray(c[:3], float))[0]; X = X[(X @ R.T + c[3:6])[:, 2] > .08]
            if len(X) < 3: o += [20.] * len(pts); continue
            u = pj(c, X)
            for p in pts: i = int(np.clip(np.argmin(np.hypot(*(u - p).T)), 1, len(u) - 2)); e = u[i + 1] - u[i - 1]; e /= np.linalg.norm(e) + 1e-9; w = np.array(p) - u[i]; r = e[0] * w[1] - e[1] * w[0]; o.append(r / s); tab.setdefault((t, 'edge'), {}).setdefault(a, []).append(round(float(r), 1))
    o += [(d['nx0'] - d['nx1'] + (.14 if False else .145)) / .02, (d['ny1'] - d['ny0'] - .095) / .02, (d['yl'] - .05) / .04, (d['pd'] - .15) / .1, (d['gy0'] - .08) / .02, (d['gy1'] - 2.0) / .04, (d['py'] - .93) / .06]
    for j, t in enumerate(ts):
        c = v[n + 6 * j:n + 6 * j + 6]; ey = float((-cv2.Rodrigues(c[:3])[0].T @ c[3:6])[1]); o += [(ey - 1.5) / .12] if t > 31 else []
    o += []; return tab if full else np.array(o)
def start():
    c = C[28.4][:6].copy(); cams = [C[27.4][:6].copy(), c]; d = dict(zip(nm, x0)); P, L = world(d)
    for t in ts[2:]:
        pts, px = [], []
        for src, y in ((MID, d['ym']), (LOW, d['yl'])):
            for a, p in src.get(t, {}).items(): pts.append((d['xr'], y, d['z1'] + I[a] * d['q'])); px.append(p)
        for a, p in PT.get(t, {}).items(): pts.append(P[a]); px.append(p)
        px = np.array(px); best = None; R = cv2.Rodrigues(c[:3])[0]; e = -R.T @ c[3:6]
        for yaw in np.linspace(-1.8, 1.8, 19):
            for pit in (-.5, 0, .5):
                Y = cv2.Rodrigues(np.array([0, float(yaw), 0]))[0]; R2 = cv2.Rodrigues(np.array([float(pit), 0, 0]))[0] @ R @ Y.T; q0 = np.concatenate([cv2.Rodrigues(R2)[0].ravel(), -R2 @ e])
                def f(q):
                    Rq = cv2.Rodrigues(q[:3])[0]; Z = (np.array(pts) @ Rq.T + q[3:6])[:, 2]; return np.concatenate([np.where(Z[:, None] > .05, pj(q, pts) - px, 900.).ravel() / 6, (-Rq.T @ q[3:6] - e) / .15, [(Rq.T @ [1., 0, 0])[1] / .15, (float((-Rq.T @ q[3:6])[1]) - 1.45) / .1]])
                g = least_squares(f, q0, loss='soft_l1', max_nfev=40)
                if best is None or g.cost < best.cost: best = g
        c = best.x; cams.append(c); print(t, 'start', round(best.cost, 1), (-cv2.Rodrigues(c[:3])[0].T @ c[3:6]).round(2))
    return np.concatenate([x0] + cams)
if __name__ == '__main__':
    r = least_squares(res, start(), loss='soft_l1', x_scale='jac', max_nfev=600); sd = np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac))); d = dict(zip(nm, r.x)); print('cost', round(r.cost, 1), len(r.fun)); print({a: (round(float(b), 3), round(float(s), 3)) for a, b, s in zip(nm, r.x, sd)}); print('last bar', round(d['z1'] + 8 * d['q'], 3), 'post, north face z', round(d['zw'] - d['pd'], 3), 'wall z', round(d['zw'], 3))
    for j, t in enumerate(ts): c = r.x[n + 6 * j:n + 6 * j + 6]; print(t, 'eye', (-cv2.Rodrigues(c[:3])[0].T @ c[3:6]).round(3), end='  ')
    print(); [print(k, q) for k, q in res(r.x, True).items()]; json.dump(dict(d={k: float(v) for k, v in d.items()}, cam={str(t): r.x[n + 6 * j:n + 6 * j + 6].tolist() for j, t in enumerate(ts)}), open('/home/claude/vb/sfm/s/end2.json', 'w'))
