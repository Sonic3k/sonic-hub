"""python3 seey.py <out> <spp> <year> <hour> ["x,y,z,h,p[,fov]" …]: the flat as it stood in a year, from a few spots, quickly"""
import sys; from flatall import *; from view import *; import mats, light; M = mats.M
def main():
    out, spp, y, h = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; V = sys.argv[5:] or ["7.1,1.52,3.62,98,-9,74", "10.9,1.52,4.9,285,-9,74", "10.6,1.52,3.5,250,-9,74", "1.05,1.52,2.0,74,-8,74", "5.2,1.52,2.3,280,-10,74", "5.62,1.45,3.86,262,-17,74", "3.05,1.52,2.35,170,-10,74", "0.75,1.52,0.75,130,-10,74"]
    k = flat(y); m = k.done(); q = light.hour(h); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=lampsof(m, LAMPS[h]), portals=portals(), pshare=.6); L.auto = True; ims = []
    for a in V:
        x, y_, z, hd, p, *f = [float(v) for v in a.split(',')]; f = f[0] if f else 70; r, q_ = np.radians(hd), np.radians(p); d = np.array([np.sin(r) * np.cos(q_), np.sin(q_), -np.cos(r) * np.cos(q_)]); s = np.array([np.cos(r), 0, np.sin(r)]); dn = np.cross(d, s); R = np.stack([s, dn, d]); ims.append(L.pic(eye=np.array([x, y_, z]), R=R, f=640 / 2 / np.tan(np.radians(f / 2)), W=640, H=384, spp=spp, ex=1., depth=5))
    c = 3 if len(ims) > 4 else 2
    while len(ims) % c: ims.append(np.zeros_like(ims[0]))
    o = np.vstack([np.hstack(ims[i:i + c]) for i in range(0, len(ims), c)]); cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', o, [1, 88]); print(o.shape, len(m['T']))
main()
