"""python3 views.py out hour name:x,y,z,h,p[,fov] …: the page from anywhere → sheets/<out>.jpg"""
import sys, json, subprocess, os, cv2, numpy as np
out, hour = sys.argv[1:3]; J = []
for a in sys.argv[3:]:
    n, v = a.split(':'); v = [float(q) for q in v.split(',')]; h, p = np.radians(v[3]), np.radians(v[4]); d = [np.sin(h) * np.cos(p), np.sin(p), -np.cos(h) * np.cos(p)]; J.append(dict(out=f'vw_{n}', place='ha-noi', year=2013, hour=hour, eye=v[:3], at=[v[i] + d[i] for i in range(3)], h=v[3], p=v[4], fov=v[5] if len(v) > 5 else 62))
json.dump(J, open('/tmp/views.json', 'w')); r = subprocess.run(['node', '/home/claude/vb/pairs.mjs', '/tmp/views.json'], env=dict(os.environ, PLAYWRIGHT='/opt/npm-tools'), capture_output=True, text=True); print(r.stderr[-300:]); I = []
for j in J: a = cv2.imread(f"/home/claude/vb/sheets/{j['out']}.png"); cv2.putText(a, j['out'][3:], (8, 28), 0, .9, (0, 255, 255), 2); I.append(a)
if len(I) % 2: I.append(np.zeros_like(I[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack([np.hstack(I[i:i + 2]) for i in range(0, len(I), 2)]), [1, 88])
