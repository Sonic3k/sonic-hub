"""python3 seesides.py <W|E|…> <out> <spp> z0,z1 …: the estate's street sides as a picture from the street would lay them out squarely, each stretch seen from where the street pictures of 2017 were taken (ways/vbsides.py), so that the two sheets can be laid beside each other"""
import sys, json, light; from view import *; import block32 as B, mats; M = mats.M; G = -13.4
W_ = lambda z: float(np.interp(z, (-80, -60, -46.6, -34.5, -27.5, -23.4, -17.95, -13.4, 5, 9.9, 13, 22.35, 37.4, 46, 60, 80, 100, 120), (13.9, 15.7, 16.2, 16.7, 16.9, 17.2, 17.7, 18.4, 18.55, 19.2, 19.45, 20.35, 21.5, 22.35, 24.0, 26.8, 30.4, 34.4)))
E_ = lambda z: float(np.interp(z, (-80, -62, -40.8, -28.5, -24.3, -19.8, -16, -14.1, -11.5, 14.6, 16.8, 23.8, 24.4, 30, 43, 98, 120), (22.6, 24.6, 25.6, 26.25, 26.65, 26.7, 26.85, 26.75, 26.62, 28.84, 28.9, 28.9, 28.0, 28.1, 28.8, 35.4, 39.)))
def strip(L, P0, P1, cams, k=44, top=12., h=2.5, spp=8):
    P0, P1 = np.array(P0, float), np.array(P1, float); Ln = np.linalg.norm(P1 - P0); e = (P1 - P0) / Ln; n = np.array([-e[1], e[0]]); w, hh = int(Ln * k), int((top + .6) * k); s = (np.arange(w) + .5) / k; O = np.zeros((hh, w, 3), np.uint8)
    T = np.array([(np.array(c) - P0) @ e for c in cams]); D = np.array([(np.array(c) - P0) @ n for c in cams]); who = np.argmin(abs(s[:, None] - T[None]), 1)
    for i in np.unique(who):
        a, b = np.flatnonzero(who == i)[[0, -1]]; d = abs(D[i]); f = k * d; q = -np.sign(D[i]) * n; R = np.array([[e[0], 0, e[1]], [0, -1., 0], [q[0], 0, q[1]]]); im = L.pic(eye=np.array([cams[i][0], G + h + .22, cams[i][1]]), R=R, f=float(f), W=int(b - a + 1), H=int(hh), c=(float(T[i] * k - a), float((top - h) * k)), spp=spp, ex=1., depth=4); O[:, a:b + 1] = im
    for q in range(1, int(Ln) + 1): x = int(q * k); cv2.line(O, (x, 0), (x, hh), (255, 255, 0) if q % 5 else (0, 255, 255), 1); p = P0 + e * q; cv2.putText(O, f'{p[0]:.0f},{p[1]:.0f}', (x + 2, hh - 4), 0, .36, (0, 255, 255), 1) if q % 5 == 0 else None
    for q in range(0, int(top) + 1): r = int((top - q) * k); cv2.line(O, (0, r), (w, r), (255, 255, 0) if q % 5 else (0, 255, 255), 1); cv2.putText(O, str(q), (2, r - 2), 0, .42, (0, 255, 255), 1)
    return O
def looker():
    k = B.outside_all(2013); m = k.done(); q = light.hour('chieu'); L = Look(m, M, sun=None, sk=sky('#dfe6ee', '#eef0f2', '#f4f2ee', '#b8b4aa'), lamps=[], portals=(), pshare=0); L.auto = True; return L
if __name__ == '__main__':
    side, out, spp = sys.argv[1], sys.argv[2], int(sys.argv[3]); J = json.load(open('/home/claude/ways/chainvb.json'))['2017']; cams = [(v[0] - 2.25, v[1] + .45) for v in J.values() if v[2].startswith('2017') and (v[0] > 19 or v[1] < -60)]; L = looker(); f = W_ if side == 'W' else E_; T = []
    for a in sys.argv[4:]: z0, z1 = [float(v) for v in a.split(',')]; T.append(strip(L, (f(z0), z0), (f(z1), z1), cams, spp=spp))
    w = max(t.shape[1] for t in T); cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([np.pad(t, ((0, 6), (0, w - t.shape[1]), (0, 0))) for t in T]), [1, 88])
