"""python3 ngsee.py <out> <hour> <WxH> <parts> x,y,z:tx,ty,tz[:fov] …   — a look at the lane and the compound before any light is written down. Points in the compound's metres (a, height, o); 'l' before a point: in the lane's (x, height, z)"""
import sys, time, cv2, numpy as np; from ngplan import *; import ngpart; from ngmats import M; from glowpack import *; import nglight as NG
def parts(names):
    o = []
    for n in names.split(','): mod = __import__(n); o.append(getattr(mod, n)())
    return o
def pt(s):
    lane_ = s[0] == 'l'; v = [float(q) for q in s.lstrip('l').split(',')]; a, o = yard(v[0], v[2]) if lane_ else (v[0], v[2]); x, z = region(a, o); return np.array([x, G0 + v[1], z])
if __name__ == '__main__':
    out, hour, size, names = sys.argv[1:5]; W, H = (int(v) for v in size.split('x')); t = time.time(); ks = [k.done() for k in parts(names)]; print('built', round(time.time() - t, 1), [len(m['T']) for m in ks]); pl = Place(ks[0], M, '/home/claude/nh/make/tex', 1024, 1024, .1); q = NG.hour(hour); pl.scene(q['sun'], q['sky'], sum((lampsof(m, NG.LAMPS[hour]) for m in ks), []), (), 0, others=ks[1:]); I = []
    for s in sys.argv[5:]:
        p = s.split(':'); e, a = pt(p[0]), pt(p[1]); fov = float(p[2]) if len(p) > 2 else 70; f = H / 2 / np.tan(np.radians(fov / 2)); c, al, n, z = pl.sc.image(e, look(e, a), f, W, H, spp=20 if hour != 'toi' else 40, depth=4); c = denoise(c, al, n); l = c @ [.3, .59, .11]; ex = .42 / max(1e-4, np.percentile(l[z < 1e4] if (z < 1e4).any() else l, 62)); I.append(tone(c, ex)[..., ::-1]); print(s, 'ex %.2f' % ex, round(time.time() - t, 1), flush=True)
    n = 2 if len(I) > 1 else 1
    while len(I) % n: I.append(np.zeros_like(I[0]))
    cv2.imwrite(out, np.vstack([np.hstack(I[i:i + n]) for i in range(0, len(I), n)]), [1, 88])
