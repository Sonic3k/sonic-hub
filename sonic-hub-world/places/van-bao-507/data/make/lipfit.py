"""the copings of the two lower flights the film goes down (into the third and the second hall): where their parapets end and how high the lips lie, read off its frames with the cameras of hallcam.py. Heights over the landing at the south end, over the hall at the north end"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm'); import block32 as B; from sfit import K, D; from scipy.optimize import least_squares
H = json.load(open('/home/claude/vb/sfm/s/hallcams.json')); P = ('MS', 'yoS', 'LNw', 'yoN', 'ES', 'yeS', 'LNe', 'yeN', 'M2', 'E1', 'M0', 'ymS'); p0 = np.array([B.MS, .86, B.LN, .965, B.ES, .745, B.LN, .957, B.M2, B.E1, B.M0, .69]); sd = np.array([.4, .3, .4, .4, .4, .3, .4, .4, .05, .05, .06, .3])
S = {'3': {165.532: dict(wS=(350, 140), wSf=(470, 770), mS=(150, 195), mSf=(310, 780), wN=(703, 262), wNf=(715, 470), eS=(1545, 60), eSf=(1465, 655), eN=(1040, 245), eNf=(1015, 465), el=[(1480, 88), (1250, 172)], wl=[(540, 205)]), 166.5: dict(wS=(500, 625), mS=(340, 665), wN=(833, 665), wNf=(845, 877), eN=(1160, 665), eNf=(1155, 880), el=[(1528, 588)]),
           168.635: dict(wN=(572, 295), wNf=(590, 552), eN=(1000, 303), eNf=(965, 558), wl=[(0, 415), (250, 365)], el=[(1250, 350), (1550, 400)]), 169.136: dict(wN=(553, 300), wNf=(596, 574), eN=(1025, 275), eNf=(997, 546), wl=[(0, 645), (250, 495), (450, 357)], el=[(1200, 302), (1500, 365)])},
     '2': {189.223: dict(wS=(352, 118), wSf=(445, 738), mSf=(290, 745), wN=(817, 295), wNf=(840, 462), eS=(1540, 80), eSf=(1495, 762), eN=(1160, 262), eNf=(1168, 457), el=[(1445, 130)], wl=[(600, 215)]), 190.123: dict(wN=(757, 437), wNf=(785, 622), eN=(1140, 408), eNf=(1140, 618), el=[(1290, 428), (1500, 460)], wl=[(250, 432), (500, 437)]),
           190.791: dict(wN=(738, 545), wNf=(760, 745), eN=(1165, 522), eNf=(1160, 765), wl=[(500, 610), (250, 695), (0, 768)], el=[(1290, 565), (1600, 720)]), 191.725: dict(wN=(590, 488), wNf=(640, 710), eN=(1093, 418), eNf=(1090, 650), wl=[(450, 558), (300, 650)], el=[(1250, 460), (1450, 530), (1600, 570)])}}
def pts(p, y):
    q = dict(zip(P, p)); L = B.ST - B.LAND; f = lambda x, h, z: np.array([x, y + h, z]); return dict(wS=f(q['M2'], L + q['yoS'], q['MS']), wSf=f(q['M2'], L, q['MS']), wN=f(q['M2'], q['yoN'], q['LNw']), wNf=f(q['M2'], 0, q['LNw']), eS=f(q['E1'], L + q['yeS'], q['ES']), eSf=f(q['E1'], L, q['ES']), eN=f(q['E1'], q['yeN'], q['LNe']), eNf=f(q['E1'], 0, q['LNe']), mS=f(q['M0'], L + q['ymS'], q['MS']), mSf=f(q['M0'], L, q['MS']))
out = {}
for n, y in (('3', B.YF[3]), ('2', B.YF[2])):
    cams = {t: np.array(H[n][min(H[n], key=lambda s: abs(float(s) - t))]) for t in S[n]}; pr = lambda c, X: cv2.projectPoints(np.asarray(X, float).reshape(-1, 1, 3), c[:3], c[3:6], K, D)[0].reshape(-1, 2); nm = []
    def res(p, full=False):
        X = pts(p, y); o = []; nm.clear()
        for t, ob in S[n].items():
            for k, v in ob.items():
                if k in ('wl', 'el'):
                    R = cv2.Rodrigues(cams[t][:3])[0]; e = -R.T @ cams[t][3:6]; a, b = X[k[0] + 'N'], X[k[0] + 'S']; m = np.linspace(0, 1, 60)[:, None]; Q = a + (b - a) * m; Q = Q[((Q @ R.T + cams[t][3:6])[:, 2] > .15)]; u = pr(cams[t], Q)
                    for w in v: w = np.array(w) / 1.25; d = np.linalg.norm(u - w, axis=1); i = min(max(int(d.argmin()), 1), len(u) - 2); g = u[i + 1] - u[i - 1]; g = g / np.linalg.norm(g); o += [(w - u[i]) @ [-g[1], g[0]] / 3.]; nm.append((t, k))
                else: d = (pr(cams[t], X[k])[0] - np.array(v) / 1.25) / (4. if k[-1] != 'f' else 5.); o += list(d); nm.append((t, k)); nm.append((t, k))
        return np.array(o) if full else np.r_[np.array(o), (p - p0) / sd * .5]
    s = least_squares(res, p0, loss='soft_l1', f_scale=1.5); r = res(s.x, True) * 4; out[n] = dict(zip(P, s.x.round(3).tolist())); print(n, out[n]); print('   miss', *(f'{t:.0f}{k} {v:.0f}' for (t, k), v in zip(nm, r) if abs(v) > 7))
json.dump(out, open('/home/claude/vb/sfm/s/lips.json', 'w'))
