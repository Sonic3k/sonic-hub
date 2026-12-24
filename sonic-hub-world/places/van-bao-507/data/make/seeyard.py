"""python3 seeyard.py <out> <spp> frame …: the estate from the film's own eyes in the yard's model (3110, turned upright), each beside its frame"""
import sys, light; sys.path.insert(0, '/home/claude/vb/yd'); from view import *; import block32 as B, mats; from yd import Yard, KM; M = mats.M
def model(sets=('far', 'low')):
    k = B.outside_all(2013)
    if 'low' in sets: B.lower(k); B.fifth(k)
    return k.done()
def pair(L, Y, n, spp=24, W=960):
    if isinstance(n, str) and ':' in n:                                                                       # a frame out of a lower hall: h3:5247 (hallcams.json), r2:6300 (yd/reg2.json)
        import json; h, f_ = n.split(':'); f_ = int(f_); c = np.array(json.load(open('/home/claude/vb/yd/reg2.json'))[str(f_)] if h == 'r2' else (lambda H: H[min(H, key=lambda a: abs(float(a) * 29.97 - f_))])(json.load(open('/home/claude/vb/sfm/s/hallcams.json'))[h[1]])); R = cv2.Rodrigues(c[:3])[0]; q = W / 1280; f = float(KM[0, 0]) * q; H = int(720 * q); V_ = cv2.VideoCapture('/home/claude/vb/vid/MVI_3110.MOV'); V_.set(1, f_); fr = cv2.resize(V_.read()[1], (W, H), interpolation=cv2.INTER_AREA); cv2.putText(fr, n, (8, 24), 0, .7, (0, 255, 255), 2); return np.hstack([fr, L.pic(eye=-R.T @ c[3:], R=R, f=f, W=W, H=H, c=(W / 2, H / 2), spp=spp, ex=1., depth=4)])
    n = Y.near(int(n)); q = W / 1280; f = float(KM[0, 0]) * q; H = int(720 * q); A = Y.R[n] @ Y.A.T; R = A; im = L.pic(eye=Y.eye(n), R=R, f=f, W=W, H=H, c=(W / 2, H / 2), spp=spp, ex=1., depth=4); fr = cv2.resize(Y.img(n), (W, H), interpolation=cv2.INTER_AREA); cv2.putText(fr, str(n), (8, 24), 0, .7, (0, 255, 255), 2); return np.hstack([fr, im])
if __name__ == '__main__':
    out, spp = sys.argv[1], int(sys.argv[2]); m = model(); q = light.hour('chieu'); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; Y = Yard(0); Y.tie(False); Y.level()
    cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([pair(L, Y, a, spp) for a in sys.argv[3:]]), [1, 88])
