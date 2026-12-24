"""the slab's edge under the iron rail, seen from the stair (3110: 78–83 s), laid flat: plane x = -.36, z from the first upright to the cage"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
from sfit import K, D; from see import vframe
C = {float(k): np.array(v) for k, v in json.load(open('/home/claude/vb/sfm/s/awncams.json')).items()}; X = -.36; Z = (-3.1, .5); Y = (.12, -.42); ppm = 220
w, h = int((Z[1] - Z[0]) * ppm), int((Y[0] - Y[1]) * ppm); z, y = np.meshgrid(Z[0] + (np.arange(w) + .5) / ppm, Y[0] - (np.arange(h) + .5) / ppm); P = np.stack([np.full_like(z, X), y, z], -1).reshape(-1, 1, 3); R = []
for t in (77.8, 78.6, 79.0, 80.2, 81.8, 83.4):
    c = C[t]; uv = cv2.projectPoints(P, c[:3], c[3:6], K, D)[0].reshape(h, w, 2).astype(np.float32); Zc = (P.reshape(-1, 3) @ cv2.Rodrigues(c[:3])[0].T + c[3:6])[:, 2].reshape(h, w); uv[Zc < .1] = -9; im = cv2.remap(vframe(3110, t), uv[..., 0], uv[..., 1], cv2.INTER_CUBIC); cv2.putText(im, str(t), (5, 18), 0, .6, (0, 0, 255), 2); R.append(im)
    for v in (0, -.23): cv2.line(im, (0, int((Y[0] - v) * ppm)), (6, int((Y[0] - v) * ppm)), (0, 255, 255), 2)
cv2.imwrite('/home/claude/vb/sheets/slab.png', cv2.resize(np.vstack(R), None, fx=1.8, fy=1.8, interpolation=cv2.INTER_CUBIC))
# ── one picture of it, for block32.gallery: z -3.08 … .12, y .0 … -.26
def cut(t, y0=.0, y1=-.26, z0=-3.08, z1=.12, ppm=260):
    w, h = int((z1 - z0) * ppm), int((y0 - y1) * ppm); z, y = np.meshgrid(z0 + (np.arange(w) + .5) / ppm, y0 - .028 - (np.arange(h) + .5) / ppm * .92); P = np.stack([np.full_like(z, X), y, z], -1).reshape(-1, 1, 3); c = C[t]
    uv = cv2.projectPoints(P, c[:3], c[3:6], K, D)[0].reshape(h, w, 2).astype(np.float32); return cv2.remap(vframe(3110, t), uv[..., 0], uv[..., 1], cv2.INTER_CUBIC).astype(np.float32), z
a, z = cut(78.6); b, _ = cut(81.8); s = (z > -1.2) & (z < -.6); g = np.median(b[s], 0) / np.median(a[s], 0); a = a * g; k = np.clip((z + 1.35) / .3, 0, 1)[..., None]; o = a * (1 - k) + b * k
l = cv2.GaussianBlur(o, (0, 0), 60); o = o / l * np.median(l, (0, 1)) * np.array([1.0, 1.02, 1.04]); o = np.clip(o * 1.0, 0, 255).astype(np.uint8)
m = np.zeros(o.shape[:2], np.uint8); dark = (cv2.GaussianBlur(o, (0, 0), 1.2).max(2) < 78); m[dark] = 255; m[:, :int(.02 * 260)] = 255; m = cv2.dilate(m, np.ones((5, 5), np.uint8)); o = cv2.inpaint(o, m, 4, cv2.INPAINT_TELEA)
o = cv2.resize(o, (1024, 84), interpolation=cv2.INTER_AREA); cv2.imwrite('/home/claude/vb/sheets/slab2.png', cv2.resize(o, None, fx=1.8, fy=1.8)); np.save('/home/claude/vb/make/pic/slabedge.npy', o); print(o.shape, np.median(o, (0, 1)))
