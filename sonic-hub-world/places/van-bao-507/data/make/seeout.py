"""python3 seeout.py <out> <spp> <hour> "x,y,z,h,p[,fov]" …: the estate from a few spots, quickly"""
import sys, light; from view import *; import block32 as B, mats; from flatall import LAMPS; M = mats.M
out, spp, h = sys.argv[1], int(sys.argv[2]), sys.argv[3]; k = B.outside_all(2013); m = k.done(); q = light.hour(h); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=lampsof(m, LAMPS[h]) if h == 'toi' else [], portals=(), pshare=0); L.auto = True; ims = []
for a in sys.argv[4:]:
    x, y, z, hd, p, *f = [float(v) for v in a.split(',')]; f = f[0] if f else 70; r, q_ = np.radians(hd), np.radians(p); d = np.array([np.sin(r) * np.cos(q_), np.sin(q_), -np.cos(r) * np.cos(q_)]); s = np.array([np.cos(r), 0, np.sin(r)]); ims.append(L.pic(eye=np.array([x, y, z]), R=np.stack([s, np.cross(d, s), d]), f=960 / 2 / np.tan(np.radians(f / 2)), W=960, H=600, spp=spp, ex=1., depth=4))
while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]), [1, 88])
