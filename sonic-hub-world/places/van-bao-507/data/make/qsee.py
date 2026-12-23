"""python3 qsee.py <out> <spp> STR:248.5 LAN:84.5 …: the modelled neighbourhood from where the camera stood, the frame under each"""
import sys; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
import around as A; import yar2, str2; A.Y2 = yar2.Y2; A.L5 = yar2.L5; A.S2 = str2.S2; from quarter import *; from view import *; import light
def main():
    out, spp = sys.argv[1], int(sys.argv[2]); from block32 import gallery, stair, dress5, dress_low, ground, exterior
    k = quarter(); exterior(k); import outside; outside.westbalcony(k, "2013"); gallery(k, 5); stair(k, 5); dress5(k); [gallery(k, n) for n in (4, 3)]; stair(k, 4); dress_low(k); m = k.done(); q = light.hour('chieu'); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; ims, fr = [], []
    for a in sys.argv[3:]:
        n, t = a.split(':'); v = getattr(A, n); t = float(t); i = v.p.near(t); im = L.pic(eye=v.cam(t), R=v.p.R[i] @ v.M.T, f=1075 * .5, W=640, H=360, spp=spp, ex=1., depth=6); ims.append(im); fr.append(cv2.resize(A.shot(v, t), (640, 360), interpolation=cv2.INTER_AREA))
    c = 3 if len(ims) > 4 else 2; rows = []
    for i in range(0, len(ims), c):
        a, b = ims[i:i + c], fr[i:i + c]
        while len(a) < c: a.append(np.zeros_like(a[0])); b.append(np.zeros_like(b[0]))
        rows += [np.hstack(a), np.hstack(b)]
    cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack(rows), [1, 90]); print(np.vstack(rows).shape)
main()
