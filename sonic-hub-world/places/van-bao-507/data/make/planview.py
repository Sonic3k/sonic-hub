"""python3 planview.py <out> <spp> "x,y,z,h,p[,fov]" …: quick pictures of the estate out of the shapes themselves, each lit on the spot"""
import sys, light; from view import *; import block32 as B, mats; M = mats.M
def main():
    out, spp = sys.argv[1], int(sys.argv[2]); hour = 'chieu'; W, H = 800, 480; k = B.outside_all(2013); B.gallery(k, 5); B.stair(k, 5); B.dress5(k); [B.gallery(k, n) for n in (4, 3, 2, 1)]; [B.stair(k, n) for n in (4, 3, 2)]; B.dress_low(k); B.ground(k); import outside; outside.westbalcony(k, '2013'); outside.loggia(k, '2013'); outside.eastcage(k, '2013'); m = k.done(); q = light.hour(hour); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; ims = []
    for a in sys.argv[3:]:
        x, y, z, h, p, *f = [float(v) for v in a.split(',')]; f = f[0] if f else 70; r, q_ = np.radians(h), np.radians(p); d = np.array([np.sin(r) * np.cos(q_), np.sin(q_), -np.cos(r) * np.cos(q_)]); s = np.array([np.cos(r), 0, np.sin(r)]); dn = np.cross(d, s); R = np.stack([s, dn, d]); ims.append(L.pic(eye=np.array([x, y, z]), R=R, f=W / 2 / np.tan(np.radians(f / 2)), W=W, H=H, spp=spp, ex=1., depth=4))
    c = 2 if len(ims) > 1 else 1
    while len(ims) % c: ims.append(np.zeros_like(ims[0]))
    o = np.vstack([np.hstack(ims[i:i + c]) for i in range(0, len(ims), c)]); cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', o, [1, 90]); print(o.shape)
main()
