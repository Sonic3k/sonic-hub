"""python3 orto.py <out> <y> x0 z0 x1 z1 <px/m> YAR:91 YAR:90 …: the frames laid flat on the level y, north up, with the lines of whole metres"""
import sys; sys.path[:0] = ['/home/claude/vb/sfm', '/home/claude/vb/make', '/home/claude/vb']
import numpy as np, cv2, around as A
import yar2; A.Y2 = yar2.Y2; A.L5 = yar2.L5
out, y = sys.argv[1], float(sys.argv[2]); x0, z0, x1, z1, s = map(float, sys.argv[3:8]); ims = []
for a in sys.argv[8:]:
    n, t = a.split(':'); v = getattr(A, n); t = float(t); i = v.p.near(t); C = np.array(v.cam(t), float); R = v.p.R[i] @ v.M.T; im = A.shot(v, t)
    W, H = int((x1 - x0) * s), int((z1 - z0) * s); gx, gz = np.meshgrid(x0 + (np.arange(W) + .5) / s, z0 + (np.arange(H) + .5) / s); P = np.stack([gx - C[0], np.full_like(gx, y - C[1]), gz - C[2]], -1) @ R.T
    u = P[..., 0] / P[..., 2] * 1075 + 640; w = P[..., 1] / P[..., 2] * 1075 + 360; ok = P[..., 2] > .1; o = cv2.remap(im, u.astype(np.float32), w.astype(np.float32), cv2.INTER_LINEAR, borderValue=(40, 40, 40)); o[~ok] = 40
    for q in range(int(np.ceil(x0)), int(x1) + 1): cv2.line(o, (int((q - x0) * s), 0), (int((q - x0) * s), H), (0, 255, 255) if q % 5 == 0 else (90, 160, 160), 1); cv2.putText(o, str(q), (int((q - x0) * s) + 2, 12), 0, .4, (0, 255, 255), 1)
    for q in range(int(np.ceil(z0)), int(z1) + 1): cv2.line(o, (0, int((q - z0) * s)), (W, int((q - z0) * s)), (0, 255, 255) if q % 5 == 0 else (90, 160, 160), 1); cv2.putText(o, str(q), (2, int((q - z0) * s) - 2), 0, .4, (0, 255, 255), 1)
    ims.append(o); print(a, 'camera', C.round(2))
cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.hstack(ims), [1, 92]); print(np.hstack(ims).shape)
