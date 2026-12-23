"""python3 overl.py out 3:164.7,3:166.5,c:139.2,…: the stair's lines as they are drawn (block32.py) laid over the film; 3 | 2: cameras of hallcam.py, c: those fitted with the stair (sfm/s/fit.json, cams.json)"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm'); import block32 as B; from sfit import K, D; from see import vframe
H = json.load(open('/home/claude/vb/sfm/s/hallcams.json')); C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}; C.update({float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items() if float(k) != 104.4})
def lines():
    o = []; G, Y, R, M_, W, V = (0, 255, 0), (0, 255, 255), (60, 60, 255), (255, 0, 255), (255, 255, 255), (255, 200, 80)
    for n in (5, 4, 3, 2):
        y = B.YF[n]; yl = y - B.LAND; yw, ym, yo, ye = B.lips(n); (LN, ES, MM_, M2_), zu = B.ends(n), B.ends(n + 1)[0]; ze = B.XN if n == 5 else zu; CH = B.CH
        for x, f, a, b, c in ((B.WX, yw, B.WS, B.WN, G), (B.M0, ym, B.MS, ze, Y), (M2_, yo, B.MS, LN, R), (B.E1, ye, ES, LN, M_)): o += [([(x, y + f(a), a), (x, y + f(b), b)], c)]
        for x, f, a, b, c in ((B.WX - .1, yw, B.WS, B.WN, G), (B.M0 + .08, ym, B.MS, ze, Y), (M2_ - .09, yo, B.MS, LN, R), (B.E1 + .19, ye, ES, LN, M_)): o += [([(x, y + f(a) + CH, a), (x, y + f(b) + CH, b)], c)]
        for x, f, z, y0, c in ((B.WX, yw, B.WS, yl, G), (B.M0, ym, B.MS, yl, Y), (M2_, yo, B.MS, yl, R), (B.E1, ye, ES, yl, M_)): o += [([(x, y0, z), (x, y + f(z), z)], c)]
        for x, f, z, c in ((M2_, yo, LN, R), (B.E1, ye, LN, M_)): o += [([(x, y - B.ST, z), (x, y + f(z), z)], c)]
        o += [([(B.WX, yl + i * B.R1, B.ZU - (i - 1) * B.TU), (B.M0, yl + i * B.R1, B.ZU - (i - 1) * B.TU)], V) for i in range(1, 14)] + [([(M2_, yl - (j - 1) * B.R2, B.ZD - (j - 1) * B.TD), (B.E1, yl - (j - 1) * B.R2, B.ZD - (j - 1) * B.TD)], V) for j in range(1, 13)]
        a, b, c_, d = B.POST; pt = 2.2; o += [([(p, yl, q), (p, yl + pt, q)], W) for p, q in ((b, d), (b, c_), (a, c_))] + [([(b, yl, B.ZL), (B.XO, yl, B.ZL)], W), ([(b, yl + .835, B.ZL - .13), (B.XO, yl + .835, B.ZL - .13)], W)]
        for P in (B.P3, B.P4): o += [([(x, y, z), (x, y + 2.2, z)], W) for x, z in ((B.XO, P[0]), (B.XO, P[1]), (B.XI, P[0]))]
    return o
def draw(f, c, L):
    R = cv2.Rodrigues(np.asarray(c[:3], float))[0]; t = np.asarray(c[3:6], float)
    for P, col in L:
        a, b = [R @ np.array(p) + t for p in P]; m = .12
        if a[2] < m and b[2] < m: continue
        if a[2] < m: a = a + (b - a) * (m - a[2]) / (b[2] - a[2])
        if b[2] < m: b = b + (a - b) * (m - b[2]) / (a[2] - b[2])
        q = np.array([a + (b - a) * s for s in np.linspace(0, 1, 24)]); q = q[(np.abs(q[:, 0] / q[:, 2]) < 1.1) & (np.abs(q[:, 1] / q[:, 2]) < .8)]
        if len(q) < 2: continue
        u = cv2.projectPoints(q.reshape(-1, 1, 3), np.zeros(3), np.zeros(3), K, D)[0].reshape(-1, 2)
        if len(c) > 6: u = u + np.asarray(c[6:8]) * ((u[:, 1:2] - 360) / 360)
        cv2.polylines(f, [np.round(u * 8).astype(np.int32)], False, col, 1, cv2.LINE_AA, 3)
    return f
if __name__ == '__main__':
    L = lines(); R = []
    for a in sys.argv[2].split(','):
        k, t = a.split(':'); t = float(t)
        if k == 'c': c = C[min(C, key=lambda q: abs(q - t))]; f = vframe(3110, t)
        else: s = min(H[k], key=lambda q: abs(float(q) - t)); c = H[k][s]; f = cv2.imread(f"/home/claude/vb/sfm/h/{dict(zip('32', ('three', 'two')))[k]}/img/{round(float(s) * 29.97):05d}.jpg"); t = float(s)
        f = draw(f, c, L); cv2.putText(f, f'{k}: {t:.1f}', (8, 40), 0, 1.1, (0, 0, 255), 2); R.append(cv2.resize(f, (1120, 630), interpolation=cv2.INTER_AREA))
    while len(R) % 2: R.append(np.zeros_like(R[0]))
    cv2.imwrite(f'/home/claude/vb/sheets/{sys.argv[1]}.jpg', np.vstack([np.hstack(R[i:i + 2]) for i in range(0, len(R), 2)]), [1, 88])
