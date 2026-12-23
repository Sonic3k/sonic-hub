"""python3 pairst.py out t,t,… [hour]: frames of film 3110 beside the estate's page, from the cameras fitted with the stair (sfm/s/fit.json, cams.json)"""
import sys, json, subprocess, os, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from see import vframe
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/cams.json')).items()}; C.update({float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/fit.json'))['cam'].items() if float(k) not in (104.4,)})
C0 = C
def run(ts, cams=None, hour='chieu'):
    C = {float(k): np.array(v) for k, v in json.load(open(cams)).items()} if cams else C0
    F = 2 * np.degrees(np.arctan(360 / 1075)); jobs, real = [], {}
    for t in [float(x) for x in ts.split(',')]:
        c = C[min(C, key=lambda q: abs(q - t))]; R = cv2.Rodrigues(c[:3])[0]; eye = -R.T @ c[3:6]; d = R[2]; k = f'ps_{t:g}'; h = float(np.degrees(np.arctan2(d[0], -d[2])) % 360); p = float(np.degrees(np.arcsin(d[1])))
        r_ = np.cross(d, [0, 1., 0]); r_ /= np.linalg.norm(r_); u_ = np.cross(r_, d); W = np.stack([r_, -u_, d]); X, Y = np.meshgrid(np.arange(960) * 1280 / 960 + .5, np.arange(540) * 720 / 540 + .5)
        q_ = np.stack([(X - 640) / 1075, (Y - 360) / 1075, np.ones_like(X)], -1) @ W @ R.T; uv = cv2.projectPoints(q_.reshape(-1, 1, 3), np.zeros(3), np.zeros(3), K, D)[0].reshape(540, 960, 2).astype(np.float32)
        if len(c) > 6: uv = uv + (np.asarray(c[6:8], np.float32) * ((uv[..., 1:2] - 360) / 360)).astype(np.float32)
        real[k] = cv2.remap(vframe(3110, t), uv[..., 0], uv[..., 1], cv2.INTER_LINEAR); jobs.append(dict(out=k, place='ha-noi', year=2013, hour=hour, eye=[float(x) for x in eye], at=[float(x) for x in eye + d], h=h, p=p, fov=float(F)))
    json.dump(jobs, open('/tmp/pairst.json', 'w')); r = subprocess.run(['node', '/home/claude/vb/pairs.mjs', '/tmp/pairst.json'], env=dict(os.environ, PLAYWRIGHT='/opt/npm-tools'), capture_output=True, text=True); print(r.stdout[-200:], r.stderr[-300:]);
    return [(float(j['out'][3:]), real[j['out']], cv2.imread(f"/home/claude/vb/sheets/{j['out']}.png"), j['eye'], np.subtract(j['at'], j['eye'])) for j in jobs]
