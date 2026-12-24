"""Quick pictures by the same light that is baked: python3 look.py show <names,…> (things on a floor) — see also see.py for the rooms"""
import base, sys, numpy as np, cv2, os
from view import *; from kit import nrm; import skins, seats as S, green as G, parts as T
def show(names, W=460, H=400, cols=5, spp=20):
    ims = []
    for n in names:
        k = Kit(); f, _, a = n.partition(':'); fn = getattr(S, f, None) or getattr(G, f, None) or getattr(T, f, None); eval(f'fn(k{"," + a if a else ""})', dict(fn=fn, k=k)); m0 = k.done(); lo, hi = m0['P'].min(0), m0['P'].max(0); c = (lo + hi) / 2; r = np.linalg.norm(hi - lo) / 2; T.plane(k, -6, -6, 6, 6, 'greytile', min(0, lo[1]) - .001, lm=4); m = k.done()
        sk = sky('#dfe8f0', '#f4f6f6', '#ffffff', '#8a8a86') * 1.1; L = Look(m, skins.M, sun=(np.array([.5, .8, .45]), np.array([2.2, 2.1, 1.9]), .05), sk=sk, pics=base.TEX); e = c + nrm(np.array([.62, .42, 1.])) * r * 2.5; im = np.ascontiguousarray(L.pic(e, c, fov=50, W=W, H=H, spp=spp, ex=.55)); cv2.putText(im, f'{n[:34]} {len(m["T"]) - 2}', (6, 16), 0, .42, (0, 0, 200), 1, cv2.LINE_AA); ims.append(im)
    sheet(ims, cols, base.OUT + '/show.jpg')
if __name__ == '__main__' and sys.argv[1:2] == ['show']: show(sys.argv[2].split(';'))
