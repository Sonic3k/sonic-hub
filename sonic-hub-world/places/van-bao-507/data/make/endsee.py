"""python3 endsee.py <out> <spp> <hour> t,t,…: 507's end of the gallery and what is seen past it as drawn now, beside the film: 77-83.4 s with the cameras of awnfit.py, 27.4-34.2 s with those of endfit2.py brought to the drawing's measure"""
import sys, json, light; sys.path.insert(0, '/home/claude/vb/sfm'); from view import *; import block32 as B, mats; M = mats.M
from see import vframe; from sfit import K, D
out, spp, h, T = sys.argv[1], int(sys.argv[2]), sys.argv[3], [float(t) for t in sys.argv[4].split(',')]; q = light.hour(h, True); W, H = 800, 450
A = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/awncams.json')).items()}; E = json.load(open('/home/claude/vb/sfm/s/end2.json')); d = E['d']; S = 2.79 / d['cy']; off = np.array([1.66 - S * d['xe'], 0, B.Z0 - S * d['zw']])
F = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items()}
def cam(t):
    if t in A: c = A[t]; R = cv2.Rodrigues(c[:3])[0]; return R, -R.T @ c[3:6]
    if str(t) in E['cam'] and t > 28.5: c = np.array(E['cam'][str(t)]); R = cv2.Rodrigues(c[:3])[0]; return R, S * (-R.T @ c[3:6]) + off
    c = F[t]; R = cv2.Rodrigues(c[:3])[0]; return R, -R.T @ c[3:6]
k = B.outside_all(2013); B.fifth(k); B.home(k); B.gallery(k, 4); m = k.done(); print(len(m['T']), 'triangles'); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; ims = []
for t in T:
    R, e = cam(t); im = L.pic(eye=e, R=R, f=1075 * W / 1280, W=W, H=H, spp=spp, ex=1., depth=4); f = vframe(3110, t); f = cv2.resize(cv2.undistort(f, K, D), (W, H), interpolation=cv2.INTER_AREA); cv2.putText(f, f'{t:g}', (8, 26), 0, .8, (0, 0, 255), 2); ims.append(np.hstack([f, im if im.dtype == np.uint8 else np.clip(im, 0, 255).astype(np.uint8)])); print(t, e.round(2), flush=True)
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack(ims), [1, 88])
