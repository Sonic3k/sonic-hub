"""python3 near.py <out> <spp> <hour> x,y,z>x,y,z[>fov] …: quick looks at the shapes from anywhere"""
import sys, light; from view import *; import block32 as B, mats; M = mats.M
out, spp, h = sys.argv[1], int(sys.argv[2]), sys.argv[3]; q = light.hour(h, True); a5, lo = B.fifth().done(), B.lower().done(); far = [B.outside_all(2013).done()] if 'far' in sys.argv else []; ims = []; L5 = L4 = None
for v in sys.argv[4:]:
    if '>' not in v: continue
    p = v.split('>'); e, a = [np.array([float(x) for x in s.split(',')]) for s in p[:2]]; fov = float(p[2]) if len(p) > 2 else 64
    if e[1] > -.6:
        if L5 is None: L5 = Look(a5, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L5.pl.scene(q['sun'], q['sky'], [], (), 0, others=[lo, *far]); L5.auto = True
        L = L5
    else:
        if L4 is None: L4 = Look(lo, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L4.pl.scene(q['sun'], q['sky'], [], (), 0, others=[a5, *far]); L4.auto = True
        L = L4
    im = L.pic(eye=e, at=a, fov=fov, W=760, H=480, spp=spp, ex=1., depth=4); ims.append(im)
sheet(ims, 2, f'/home/claude/vb/sheets/{out}.jpg')
