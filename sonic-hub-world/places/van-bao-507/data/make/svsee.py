"""python3 svsee.py <out> <spp> <screenshot> x y z compass pitch [scale]: a street picture beside the shapes seen from the same spot, and the two laid over each other (to look at only)"""
import sys, light; from view import *; import block32 as B, mats; M = mats.M
out, spp, shot = sys.argv[1], int(sys.argv[2]), sys.argv[3]; x, y, z, h, p = map(float, sys.argv[4:9]); sc = float(sys.argv[9]) if len(sys.argv) > 9 else .75
im = cv2.imread(shot); H0, W0 = im.shape[:2]; W, H = int(W0 * sc), int(H0 * sc); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA); f = H / 2
k = B.outside_all(2013); B.gallery(k, 5); B.stair(k, 5); B.dress5(k); [B.gallery(k, n) for n in (4, 3, 2, 1)]; [B.stair(k, n) for n in (4, 3, 2)]; B.dress_low(k); B.ground(k)
import outside; outside.westbalcony(k, '2013'); outside.loggia(k, '2013'); outside.eastcage(k, '2013'); m = k.done(); q = light.hour('chieu'); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True
r, q_ = np.radians(h - 28), np.radians(p); d = np.array([np.sin(r) * np.cos(q_), np.sin(q_), -np.cos(r) * np.cos(q_)]); s = np.array([np.cos(r), 0, np.sin(r)]); dn = np.cross(d, s); R = np.stack([s, dn, d])
a = L.pic(eye=np.array([x, y, z]), R=R, f=f, W=W, H=H, spp=spp, ex=1., depth=4); e = cv2.Canny(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), 60, 140); o = im.copy(); o[e > 0] = (60, 60, 255)
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.hstack([im, a, o]), [1, 88]); print(W, H)
