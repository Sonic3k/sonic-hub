"""python3 pairs.py: the camera's own frames and photographs beside the finished pages, from the same places"""
import sys, json, subprocess, os, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
from see3 import *; from see2 import *; from see import vframe; import see3, around as A
F = 2 * np.degrees(np.arctan(360 / 1075)); jobs, real = [], {}
IN = [('B', 122.6), ('K1', 127.6), ('R2', 70.9), ('S1', 224.6), ('H2', 4), ('E', 291.6), ('A', 110.6), ('R3', 79.0), ('K3', 150.2), ('S2', 228.4)]
for n, t in IN:
    e, h, f, (w, H) = see3.POSE[n]; jobs.append(dict(out='pp_' + n, place='van-bao-507', year=2013, hour='chieu', eye=[float(v) for v in e], h=float(h[0]), p=float(h[1]), fov=float(2 * np.degrees(np.arctan(H / 2 / f))))); real['pp_' + n] = cv2.resize(vframe(3109, t), (960, 540), interpolation=cv2.INTER_AREA)
K2 = np.array([[1075., 0, 640], [0, 1075., 360], [0, 0, 1]])
for n, t in [('GAL', 1.2), ('GAL', 4.6), ('GAL', 5.5), ('GAL', 6.5), ('GAL', 7.0), ('GAL', 8.0), ('GAL', 9.0), ('GAL', 11.0), ('GAL', 13.0), ('GAL', 36.8), ('LAN', 76), ('LAN', 78), ('LAN', 80), ('LAN', 84.5), ('YAR', 91), ('YAR', 98), ('LOG', 173.5), ('LOG', 178), ('STR', 262), ('STR', 268), ('STR', 272)]:
    v = getattr(A, n); i = v.p.near(t); R = v.p.R[i] @ v.M.T; d = R[2]; c = v.cam(t); k = f'pp_{n}{t}'; h = float(np.degrees(np.arctan2(d[0], -d[2])) % 360); p = float(np.degrees(np.arcsin(d[1])))
    jobs.append(dict(out=k, place='van-bao-507' if n in ('LOG', 'STR') else 'ha-noi', year=2013, hour='chieu', eye=[float(x) for x in c], at=[float(x) for x in c + d], h=h, p=p, fov=float(F))); fr = A.shot(v, t); real[k] = cv2.resize(cv2.undistort(fr, A.K, A.D, None, K2), (960, 540), interpolation=cv2.INTER_AREA)
    print(k, np.round(c, 2), round(h, 1), round(p, 1))
only = sys.argv[1].split(',') if len(sys.argv) > 1 else None; jobs = [j for j in jobs if not only or j['out'][3:] in only]
json.dump(jobs, open('/tmp/pairs.json', 'w')); r = subprocess.run(['node', '/home/claude/vb/pairs.mjs', '/tmp/pairs.json'], env=dict(os.environ, PLAYWRIGHT='/opt/npm-tools'), capture_output=True, text=True); print(r.stdout[-600:], r.stderr[-600:])
for j in jobs: cv2.imwrite(f"/home/claude/vb/sheets/{j['out']}_real.png", real[j['out']])
rows = [np.hstack([real[j['out']], cv2.imread(f"/home/claude/vb/sheets/{j['out']}.png")]) for j in jobs if os.path.exists(f"/home/claude/vb/sheets/{j['out']}.png")]
for i in range(0, len(rows), 5): cv2.imwrite(f'/home/claude/vb/sheets/pairs_{i // 5}.jpg', cv2.resize(np.vstack(rows[i:i + 5]), None, fx=.9, fy=.9, interpolation=cv2.INTER_AREA), [1, 86])
print(len(rows))
