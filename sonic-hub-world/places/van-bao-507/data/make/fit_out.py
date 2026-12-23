"""python3 fit_out.py: what colour things have: the frames of the video against the modelled place lit by the sun alone and by the sky alone → how much lighter, darker, bluer each paint must be, and how strong the sun was against the sky"""
import sys; sys.path.insert(0, '/home/claude/vb/sfm'); import around as A, light, block32 as B, mats, outside; from glowpack import *; from kit import Kit; import pickle
M = mats.M; W, H = 480, 270
VIEWS = 'GAL:1.2 GAL:4.6 GAL:36.8 LAN:78 LAN:84.5 YAR:91 YAR:98 YAR:104.6 LOG:173.5 LOG:178 STR:262 STR:268 STR:272'.split()
def main():
    ks = [B.outside_all(2013), B.fifth(), B.lower(), B.home()]; ms = [k.done() for k in ks]; names = []
    # every paint a number: base + tint as authored
    pl = Place(ms[1], M, '/home/claude/vb/make/tex', 1024, 2048, 1, None); q = light.hour('chieu'); d = q['sun'][0]; out = {}
    ids = {}; 
    def idscene():
        nonlocal ms
        P, T, C_, nv = [], [], [], 0
        for m in ms:
            K = np.round(m['K'][m['T'][:, 0]] * 255).astype(int); key = [(m['mats'][a], *k) for a, k in zip(m['M'], K)]; r = np.array([ids.setdefault(k, len(ids)) for k in key]); P.append(m['P']); T.append(m['T'] + nv); C_.append(r); nv += len(m['P'])
        n = len(ids); mt = [dict(alb=((i % 32) / 32 + .01, (i // 32 % 32) / 32 + .01, (i // 1024) / 32 + .01), flag=0) for i in range(n)]
        cut = [M[k[0]].get('alpha') == 'cut' or (M[k[0]].get('opacity') is not None and not M[k[0]].get('shade')) for k in ids]
        for i, c in enumerate(cut):
            if c: mt[i]['flag'] = SKIP
        return Scene(np.concatenate(P), np.concatenate(T), np.concatenate(C_), np.zeros((nv, 2)), mt, (), sky=np.ones((2, 4, 3)))
    allm = ms; S0 = idscene(); ms = ms[:3]; S1 = idscene(); print(len(ids), 'paints'); far = lambda a: a[:3] in ('LOG', 'STR')
    cams = []
    for a in VIEWS:
        n, t = a.split(':'); v = getattr(A, n); t = float(t); i = v.p.near(t); cams.append((a, v.cam(t), v.p.R[i] @ v.M.T, cv2.resize(cv2.undistort(A.shot(v, t), A.K, A.D, None, np.array([[1075., 0, 640], [0, 1075., 360], [0, 0, 1]])), (W, H), interpolation=cv2.INTER_AREA)))
    f = 1075 * W / 1280; res = {}
    for a, c, R, fr in cams:
        o, al, n, z = (S1 if far(a) else S0).image(c, R, f, W, H, None, 1, 1); g = np.round((al - .01) * 32).astype(int); res[a] = dict(id=g[..., 0] + g[..., 1] * 32 + g[..., 2] * 1024, z=z, fr=fr, n=n)
    for nm, sun, sk in (('sun', (d, np.array([3., 3., 3.]), .012), np.zeros((2, 4, 3))), ('sky', None, q['sky'])):
        for w in (0, 1):
          sc = pl.scene(sun, sk, (), (), 0, others=[m for i, m in enumerate(allm) if i != 1 and not (w and i == 3)])
          for a, c, R, fr in cams:
            if far(a) != bool(w): continue
            o, al, n, z = sc.image(c, R, f, W, H, None, 32, 6); res[a][nm] = denoise(o, al, n)
    pickle.dump(dict(res=res, ids=list(ids)), open('/home/claude/vb/fit/out.pkl', 'wb')); print('done')
main()
