"""python3 awn.py out t,t,… x,y,z;x,y,z … : lines of the world over straightened frames of film 3110 (cameras of the stair)"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from see import vframe
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}; C.update({float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items() if float(k) not in (104.4,)})
L = [[tuple(map(float, p.split(','))) for p in a.split(';')] for a in sys.argv[3:]]; rows = []
for t in [float(x) for x in sys.argv[2].split(',')]:
    q = min(C, key=lambda q: abs(q - t)); c = C[q]; R = cv2.Rodrigues(c[:3])[0]; im = vframe(3110, q).copy(); h, w = im.shape[:2]; s = w / 1280
    for i, l in enumerate(L):
        P = np.concatenate([np.linspace(a, b, 60) for a, b in zip(l[:-1], l[1:])]); Z = (R @ P.T).T + c[3:6]; ok = Z[:, 2] > .05; uv = cv2.projectPoints(P.reshape(-1, 1, 3), c[:3], c[3:6], K, D)[0].reshape(-1, 2)
        if len(c) > 6: uv = uv + np.outer((uv[:, 1] - 360) / 360, c[6:8])
        for j in range(len(P) - 1):
            if ok[j] and ok[j + 1] and np.abs(uv[j]).max() < 5000 and np.abs(uv[j + 1]).max() < 5000: cv2.line(im, tuple(int(v * s) for v in uv[j]), tuple(int(v * s) for v in uv[j + 1]), [(0, 0, 255), (0, 255, 0), (255, 255, 0), (255, 0, 255), (0, 255, 255)][i % 5], 2)
    cv2.putText(im, f'{q:g}', (10, 40), 0, 1.2, (0, 255, 255), 3); rows.append(cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA))
if len(rows) % 2: rows.append(np.zeros_like(rows[0]))
cv2.imwrite(f'/home/claude/vb/sheets/{sys.argv[1]}.jpg', np.vstack([np.hstack(rows[i:i + 2]) for i in range(0, len(rows), 2)]), [1, 88])
