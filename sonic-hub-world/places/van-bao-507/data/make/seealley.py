"""python3 seealley.py <out> <spp> <strip> …: the alley's sides laid out as its street pictures are (ways/elev.py), each stretch from the spots those were taken at: N1 … N4, S1 … S4, A1 … B3"""
import sys, light, cv2; from view import *; import block32 as B, ngo as N, mats; M = mats.M; G = -13.4
def flat(L, s, top, k=70, spp=8):
    w, hh = int(s.L * k), int((top + .6) * k); x = (np.arange(w) + .5) / k; O = np.zeros((hh, w, 3), np.uint8); T = np.array([e[0] for e in s.eyes]); D = np.array([e[1] for e in s.eyes]); who = np.argmin(abs(x[:, None] - T[None]), 1); e, n = s.e, np.array([-s.e[1], s.e[0]]); lift = s.m[1, 3]
    for i in np.unique(who):
        a, b = np.flatnonzero(who == i)[[0, -1]]; c = s.P0 + e * T[i] + n * D[i]; q = -n; R = np.array([[e[0], 0, e[1]], [0, -1., 0], [q[0], 0, q[1]]]); O[:, a:b + 1] = L.pic(eye=np.array([c[0], lift + s.h, c[1]]), R=R, f=float(k * D[i]), W=int(b - a + 1), H=hh, c=(float(T[i] * k - a), float((top - s.h) * k)), spp=spp, ex=1., depth=4)
    for q in range(1, int(s.L) + 1): v = int(q * k); cv2.line(O, (v, 0), (v, hh), (255, 255, 0) if q % 5 else (0, 255, 255), 1); cv2.putText(O, str(q), (v + 2, 12), 0, .42, (0, 255, 255), 1)
    for q in range(0, int(top) + 1): r = int((top - q) * k); cv2.line(O, (0, r), (w, r), (255, 255, 0) if q % 5 else (0, 255, 255), 1)
    return O
def looker(far=True):
    K = [N.ngo()] + ([B.outside_all(2013)] if far else []); ms = [k.done() for k in K]; q = light.hour('chieu'); L = Look(ms[0], M, sun=None, sk=sky('#dfe6ee', '#eef0f2', '#f4f2ee', '#b8b4aa'), lamps=[], portals=(), pshare=0) if len(ms) == 1 else Look(join(ms), M, sun=None, sk=sky('#dfe6ee', '#eef0f2', '#f4f2ee', '#b8b4aa'), lamps=[], portals=(), pshare=0); L.auto = True; return L
def join(ms):
    """several sets as one, for a look"""
    o = {}; v = c = 0; names = []; P = dict(P=[], N=[], U=[], L=[], C=[], T=[], M=[], K=[], D=[])
    for m in ms:
        ids = []
        for n in m['mats']: (names.append(n) if n not in names else None); ids.append(names.index(n))
        ids = np.array(ids); [P[q].append(m[q]) for q in ('P', 'N', 'U', 'L', 'K')]; P['C'].append(np.where(m['C'] >= 0, m['C'] + c, -1)); P['T'].append(m['T'] + v); P['M'].append(ids[m['M']]); P['D'].append(np.full(len(m['T']), -1)); v += len(m['P']); c += len(m['charts'])
    o = {q: np.concatenate(a) for q, a in P.items()}; o.update(mats=names, charts=np.concatenate([np.array(m['charts']).reshape(-1, 3) for m in ms]), nodes=[], solids=[], lamps=[]); return o
S = dict(N1=N.N1, N2=N.N2, N3=N.N3_, N4=N.N4_, S1=N.S1, S2=N.S2, S3=N.S3, S4=N.S4, A1=N.A1, A2=N.A2, A3=N.A3, B1=N.B1, B2=N.B2, B3=N.B3)
if __name__ == '__main__':
    out, spp = sys.argv[1], int(sys.argv[2]); L = looker()
    for n in sys.argv[3:]: cv2.imwrite(f'/home/claude/vb/sheets/{out}-{n}.jpg', flat(L, S[n], 9. if n == 'N1' else 11. if n[0] in 'NS' else 10., 70 if n[0] in 'NS' else 44, spp), [1, 88]); print(n, flush=True)
