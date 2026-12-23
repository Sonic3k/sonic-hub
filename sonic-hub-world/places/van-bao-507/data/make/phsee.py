"""python3 phsee.py <out> <spp> <photo> x y z heading(flat) pitch roll f/width [scale]: a photograph beside the shapes from where it was taken"""
import sys, light; from view import *; import block32 as B, mats; M = mats.M
out, spp, shot = sys.argv[1], int(sys.argv[2]), sys.argv[3]; x, y, z, h, p, r_, fw = map(float, sys.argv[4:11]); sc = float(sys.argv[11]) if len(sys.argv) > 11 else .5
im = cv2.imread(shot); W = int(1600 * sc); H = int(W * im.shape[0] / im.shape[1]); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA); f = W * fw
k = B.outside_all(2013); m = k.done(); q = light.hour('sang'); L = Look(m, M, sun=None, sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True
a, b, r = np.radians([h, p, r_]); F_ = np.array([np.sin(a) * np.cos(b), np.sin(b), -np.cos(a) * np.cos(b)]); s = np.array([np.cos(a), 0, np.sin(a)]); u = np.cross(s, F_); s, u = s * np.cos(r) + u * np.sin(r), u * np.cos(r) - s * np.sin(r); R = np.stack([s, -u, F_])
o = L.pic(eye=np.array([x, y, z]), R=R, f=f, W=W, H=H, spp=spp, ex=1., depth=4); cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.hstack([im, o]), [1, 88]); print(W, H)
