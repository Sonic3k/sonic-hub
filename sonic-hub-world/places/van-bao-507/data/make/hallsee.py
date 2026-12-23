"""python3 hallsee.py <out> <spp> <hour> 3:173.2,2:194.8,…: the lower halls as drawn now beside the film, from the film's own places (hallcam.py)"""
import sys, json, light; sys.path.insert(0, '/home/claude/vb/sfm'); from view import *; import block32 as B, mats; M = mats.M
from see import vframe; from sfit import K, D
out, spp, h, T = sys.argv[1], int(sys.argv[2]), sys.argv[3], [(a.split(':')[0], float(a.split(':')[1])) for a in sys.argv[4].split(',')]; q = light.hour(h, True); W, H = 800, 450; C = json.load(open('/home/claude/vb/sfm/s/hallcams.json'))
k = B.outside_all(2013); B.lower(k); B.gallery(k, 5); m = k.done(); print(len(m['T']), 'triangles'); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; ims = []
for n, t in T:
    s = min(C[n], key=lambda v: abs(float(v) - t)); c = np.array(C[n][s]); R = cv2.Rodrigues(c[:3])[0]; e = -R.T @ c[3:6]; im = L.pic(eye=e, R=R, f=1075 * W / 1280, W=W, H=H, spp=spp, ex=1., depth=4); f = cv2.imread(f"/home/claude/vb/sfm/h/{'three' if n == '3' else 'two'}/img/{round(float(s) * 29.97):05d}.jpg"); f = cv2.resize(cv2.undistort(f, K, D), (W, H), interpolation=cv2.INTER_AREA); cv2.putText(f, f'{n}: {float(s):.1f}', (8, 26), 0, .8, (0, 0, 255), 2); ims.append(np.hstack([f, im if im.dtype == np.uint8 else np.clip(im, 0, 255).astype(np.uint8)])); print(n, s, e.round(2), flush=True)
for i in range(0, len(ims), 4): cv2.imwrite(f'/home/claude/vb/sheets/{out}_{i // 4}.jpg', np.vstack(ims[i:i + 4]), [1, 88])
