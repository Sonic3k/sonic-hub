"""Packs the grids of points scenes.py left in build/ into ../../world/cloth.bin, and the creases of the fitted sheet
(wrinkle.py) into ../../world/crease.webp, a normal map seen from above.

cloth.bin: 'CLTH', the length of a JSON head (uint32), the head — { step, sheets: { name: { nu, nv, at: [x, y, z], holes } } } — then the
numbers, deflated: for each sheet its points in steps of `step` metres from `at`, x then y then z, each number the step's
difference from what its left, upper and upper-left neighbours foretell (int16, all low bytes first, then all high ones);
`holes`: a sheet not whole says, after its points, which are there (a byte each)."""
import json, os, struct, zlib
import cv2, numpy as np
from scenes import BED, HERE, load
import wrinkle as Wr

STEP = 0.00015; OUT = os.path.join(HERE, '..', '..', 'world'); os.makedirs(OUT, exist_ok=True)
head, body = {}, []


def put(name, q):
    ok = np.isfinite(q[..., 0]); at = np.nanmin(q, axis=(0, 1)); g = np.where(ok[..., None], (np.nan_to_num(q) - at) / STEP, 0)
    if not ok.all():                                      # (where nothing is, the nearest point that is: cheap to pack)
        from scipy import ndimage as nd
        _, ix = nd.distance_transform_edt(~ok, return_indices=True); g = g[tuple(ix)]
    g = np.round(g).astype(np.int32); r = g.copy(); r[1:] -= g[:-1]; d = r.copy(); d[:, 1:] -= r[:, :-1]; d = d.transpose(2, 0, 1).astype(np.int16).ravel().view(np.uint8).reshape(-1, 2)
    head[name] = dict(nu=q.shape[1] - 1, nv=q.shape[0] - 1, at=[round(float(v), 5) for v in at], holes=not bool(ok.all())); body.append(d[:, 0].tobytes() + d[:, 1].tobytes())
    if not ok.all(): body.append(ok.astype(np.uint8).tobytes())


if __name__ == '__main__':
    q = load('sheet')['sheet']; ok = np.isfinite(q[..., 0]); cu, cv = int(np.argmax(ok[0])), int(np.argmax(ok[:, 0])); nv, nu = ok.shape[0] - 1, ok.shape[1] - 1
    for k in range(1, min(cu, cv) + 1):                    # (its four corners are sewn: the two edges of each seam on one line)
        for a, b in (((cv - k, cu), (cv, cu - k)), ((cv - k, nu - cu), (cv, nu - cu + k)), ((nv - cv + k, cu), (nv - cv, cu - k)), ((nv - cv + k, nu - cu), (nv - cv, nu - cu + k))): m = (q[a] + q[b]) / 2; q[a] = q[b] = m
    W = np.load(os.path.join(HERE, 'build', 'wrinkle.npz')); H, (X0, X1, Z0, Z1, RES) = W['height'], W['box']
    # the creases: what the grid can carry goes into its points, the rest into the normal map
    soft = cv2.GaussianBlur(H, (0, 0), 0.0075 / RES); S = lambda m, x, z: cv2.remap(m, ((x - X0) / RES - .5).astype(np.float32), ((z - Z0) / RES - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    x, z = np.nan_to_num(q[..., 0]), np.nan_to_num(q[..., 2]); e = np.minimum(np.minimum(x - BED['x0'], BED['x1'] - x), np.minimum(z - BED['z0'], BED['z1'] - z)); top = np.clip((e - .012) / .05, 0, 1) * (np.nan_to_num(q[..., 1]) > BED['y1'] - .012); q[..., 1] += np.where(np.isfinite(q[..., 1]), S(soft, x, z) * top * 1.4 + .0015 * top, 0)
    rest = (H - soft * .85) * 1.4; gy, gx = np.gradient(rest, RES); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); im = np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, 'crease.webp'), im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 88])
    put('sheet', q)
    # what lies on the bed fell on a smooth one: laid on the creased sheet, the undermost most, so that no crease comes through it
    from scipy.interpolate import LinearNDInterpolator
    up = np.isfinite(q[..., 1]) & (np.nan_to_num(q[..., 1]) > BED['y1'] - .012); creased = LinearNDInterpolator(q[up][:, [0, 2]], q[up][:, 1], fill_value=0)

    def lie(p):
        h = p[..., 1] - BED['y1']; y = p[..., 1] + .0045 * np.exp(-np.maximum(h, 0) / .025) * np.clip((h + .03) / .03, 0, 1); p = p.copy(); p[..., 1] = np.maximum(y, creased(p[..., 0], p[..., 2]) + .0012 + .15 * np.clip(h, 0, .03)); return p
    put('heap', lie(load('heap')['heap']))
    for n_, p in sorted(load('pillows').items()): put('pillow_' + n_, lie(p))
    for n_, p in load('curtains').items(): put('curtain_' + n_, p)
    for n_, p in load('washing').items(): put('wash_' + n_, p)
    put('towel', lie(load('towel')['towel']))
    js = json.dumps(dict(step=STEP, crease=[round(float(v), 4) for v in (X0, X1, Z0, Z1)], sheets=head), separators=(',', ':')).encode(); z_ = zlib.compress(b''.join(body), 9)
    with open(os.path.join(OUT, 'cloth.bin'), 'wb') as f: f.write(b'CLTH' + struct.pack('<I', len(js)) + js + z_)
    print('cloth.bin', os.path.getsize(os.path.join(OUT, 'cloth.bin')) // 1024, 'KB ·', sum((v['nu'] + 1) * (v['nv'] + 1) for v in head.values()), 'points · crease.webp', os.path.getsize(os.path.join(OUT, 'crease.webp')) // 1024, 'KB')
