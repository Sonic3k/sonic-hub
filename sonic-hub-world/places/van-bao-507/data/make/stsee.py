"""python3 stsee.py <out> <spp> <hour> t,t,… [wire]: the stair as drawn, from where the film's camera stood (sfm/s/fit.json), beside the frames"""
import sys, light; sys.path.insert(0, '/home/claude/vb/sfm'); from view import *; import block32 as B, mats; from flatall import LAMPS; M = mats.M
import sortho as SO; from see import vframe
out, spp, h, T = sys.argv[1], int(sys.argv[2]), sys.argv[3], [float(t) for t in sys.argv[4].split(',')]; S = SO.load(); a5, lo = B.fifth().done(), B.lower().done(); far = [B.outside_all(2013).done()] if len(sys.argv) > 5 and 'far' in sys.argv[5] else []
q = light.hour(h, True); ims = []; L5 = L4 = None; W, H = 800, 450
for t in T:
    up_ = t < 110; me, ot = (a5, lo) if up_ else (lo, a5)
    if up_:
        if L5 is None: L5 = Look(me, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L5.pl.scene(q['sun'], q['sky'], [], (), 0, others=[ot, *far]); L5.auto = True
        L = L5
    else:
        if L4 is None: L4 = Look(me, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L4.pl.scene(q['sun'], q['sky'], [], (), 0, others=[ot, *far]); L4.auto = True
        L = L4
    R, tv = S.rt(S.cam[t]); im = L.pic(eye=-R.T @ tv, R=R, f=1075 * W / 1280, W=W, H=H, spp=spp, ex=1., depth=4); f = cv2.resize(vframe(3110, t), (W, H), interpolation=cv2.INTER_AREA); cv2.putText(f, f'{t:g}', (8, 26), 0, .8, (0, 255, 255), 2); ims.append(np.hstack([f, im if im.dtype == np.uint8 else np.clip(im, 0, 255).astype(np.uint8)]))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack(ims), [1, 88]); print(ims[0].shape)
