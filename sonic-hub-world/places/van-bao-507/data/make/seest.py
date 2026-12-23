"""python3 seest.py <out> <spp> <hour> "x,y,z,h,p[,fov]" …: the stair and the galleries as walked, all floors, the rest of the estate round them"""
import sys, light; from view import *; import block32 as B, mats; from flatall import LAMPS; M = mats.M
out, spp, h = sys.argv[1], int(sys.argv[2]), sys.argv[3]; m = B.lower().done(); O = [B.fifth().done(), B.outside_all(2013).done()]; q = light.hour(h); lm = sum((lampsof(x, LAMPS[h]) for x in (m, *O)), []) if h == 'toi' else []; L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=lm, portals=(), pshare=0); L.pl.scene(q['sun'], q['sky'], lm, (), 0, others=O); L.auto = True; ims = []
for a in sys.argv[4:]:
    x, y, z, hd, p, *f = [float(v) for v in a.split(',')]; f = f[0] if f else 75; r, q_ = np.radians(hd), np.radians(p); d = np.array([np.sin(r) * np.cos(q_), np.sin(q_), -np.cos(r) * np.cos(q_)]); s = np.array([np.cos(r), 0, np.sin(r)]); ims.append(L.pic(eye=np.array([x, y, z]), R=np.stack([s, np.cross(d, s), d]), f=760 / 2 / np.tan(np.radians(f / 2)), W=760, H=480, spp=spp, ex=1., depth=5))
while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, len(ims), 3)]), [1, 88])
