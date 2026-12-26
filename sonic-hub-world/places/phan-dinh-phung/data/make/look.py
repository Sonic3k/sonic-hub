"""python3 look.py <out prefix> <sets, comma> <hour> '<name>:x,y,z,h,p[,fov];…' [spp] [w h]: traced looks, with the pictures on, no light baked"""
import sys, time; sys.path.insert(0, '/home/claude/sch/make'); import sets, sets_out; from see import *
out, ns, hr, V = sys.argv[1:5]; spp = int(sys.argv[5]) if len(sys.argv) > 5 else 6; W, H = (int(v) for v in (sys.argv[6:8] or (720, 460))); t = time.time()
E = Eye([sets.ALL[n]().done() for n in ns.split(',')], hr); print('ready', round(time.time() - t), 's', flush=True)
for v in V.split(';'):
    if not v.strip(): continue
    n, q = v.strip().split(':'); q = [float(x) for x in q.split(',')]; t = time.time(); im = E(q[:3], q[3], q[4], q[5] if len(q) > 5 else 62, W, H, spp); cv2.imwrite(f'{out}_{n}.jpg', im, [1, 92]); print(n, round(time.time() - t, 1), 's', flush=True)
