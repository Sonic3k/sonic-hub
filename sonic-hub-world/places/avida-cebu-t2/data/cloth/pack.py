"""Packs the grids of points scenes.py left in build/ into ../../world/cloth.bin, and the creases of the fitted sheet
(wrinkle.py) into ../../world/crease.webp, a normal map of it laid flat: its top as seen from above and, round that, its four sides folded up
(`crease`: from where to where; a point of a side lies as far out as it is down).

cloth.bin: 'CLTH', the length of a JSON head (uint32), the head — { step, seen, sheets: { name: { nu, nv, at: [x, y, z], holes } } } — then the
numbers, deflated: for each sheet its points in steps of `step` metres from `at`, x then y then z, each number the step's
difference from what its left, upper and upper-left neighbours foretell (int16, all low bytes first, then all high ones);
`holes`: a sheet not whole says, after its points, which are there (a byte each)."""
import json, os, struct, zlib
import cv2, numpy as np
from scenes import BACK, NOW, HERE, laid, load
import wrinkle as Wr

ROD = 2.055, .055                                           # the rod's height and how far from the wall (plan.js)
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
    H = (H - .35 * cv2.GaussianBlur(H, (0, 0), .0075 / RES)) * .95; H, X0, X1, Z0, Z1 = Wr.over(H, (X0, X1, Z0, Z1), RES); F, sure = W['foot'], W['sure']; k = int(round(.23 / RES)); at_ = np.s_[k:k + F.shape[0], H.shape[1] - k:H.shape[1] - k + F.shape[1]]; H[at_] = H[at_] * (1 - sure) + F * .95 * sure          # (down the side at the foot his own)
    box = [round(float(v), 4) for v in (X0, X1, Z0, Z1)]; soft = cv2.GaussianBlur(H, (0, 0), 0.0075 / RES); S = lambda m, x, z: cv2.remap(m, ((x - X0) / RES - .5).astype(np.float32), ((z - Z0) / RES - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    p = np.nan_to_num(q); ii, jj = np.meshgrid(np.arange(nu + 1), np.arange(nv + 1)); down = np.maximum(NOW['y1'] + .002 - p[..., 1], 0); sx, sz = np.where(ii < cu, -1, np.where(ii > nu - cu, 1, 0)), np.where(jj < cv, -1, np.where(jj > nv - cv, 1, 0)); x, z = p[..., 0] + sx * down, p[..., 2] + sz * down
    gu, gv = np.gradient(q, axis=1), np.gradient(q, axis=0); nn = np.nan_to_num(np.cross(gv, gu)); nn /= np.linalg.norm(nn, axis=2, keepdims=True) + 1e-12; nn = np.where((np.linalg.norm(nn, axis=2) < .5)[..., None], np.stack([sx, (sx == 0) & (sz == 0), np.where(sx == 0, sz, 0)], -1), nn); q += np.where(ok, S(soft, x, z) * 1.4, 0)[..., None] * nn
    rest = (H - soft * .85) * 1.4; gy, gx = np.gradient(rest, RES); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); im = np.clip(np.round((n * .5 + .5) * 255), 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, 'crease.webp'), im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 88])
    put('sheet', q)
    # what lies on the bed fell on a smooth one: laid on the creased sheet, the undermost most, so that no crease comes through it
    from scipy.interpolate import LinearNDInterpolator
    up = np.isfinite(q[..., 1]) & (np.nan_to_num(q[..., 1]) > NOW['y1'] - .012); creased = LinearNDInterpolator(q[up][:, [0, 2]], q[up][:, 1], fill_value=0)

    def lie(p):
        p = laid(p); h = p[..., 1] - NOW['y1']; y = p[..., 1] + .0045 * np.exp(-np.maximum(h, 0) / .025) * np.clip((h + .03) / .03, 0, 1); p[..., 1] = np.maximum(y, creased(p[..., 0], p[..., 2]) + .0012 + .15 * np.clip(h, 0, .03)); return p
    # what lies where the photographs have it: the crumpled top sheet and the pillow behind it (heap.py), the left pillow, the folded corner and the towel (corner.py); where on their picture each is (`seen`: heap.webp's size, then from the left, from the top, how wide, how high)
    H_, C_ = load('heap'), load('corner'); size = lambda f, n: f[n + '_seen'].shape[1::-1]; seen, x_, y_ = {'heap': [0, 0, *size(H_, 'heap')]}, 0, H_['heap_seen'].shape[0] + 4
    for f, n_, under in ((H_, 'pillow', None), (C_, 'left', None), (C_, 'pillow_top2', 'towel'), (C_, 'cuff', 'cuff_in')):          # (side by side, or two in a column)
        seen[n_] = [x_, y_, *size(f, n_)]
        if under: seen[under] = [x_, y_ + seen[n_][3] + 4, *size(f, under)]
        x_ += seen[n_][2] + 4
    seen['size'] = [max(q[0] + q[2] for q in seen.values()), max(q[1] + q[3] for q in seen.values())]
    over = lambda p: np.maximum(p[..., 1], np.nan_to_num(creased(p[..., 0], p[..., 2]), nan=0) + .0012)
    for n_ in ('heap', 'pillow'): p = H_[n_].astype(np.float64); p[:-1, :, 1] = over(p[:-1]); put(n_, p)
    for n_ in ('left', 'left_under', 'cuff', 'cuff_in', 'towel'): p = C_[n_].astype(np.float64); p[..., 1] = over(p) + (.0008 if n_ in ('left', 'cuff') else 0); put(n_, p)
    json.dump(seen, open(os.path.join(HERE, 'build', 'seen.json'), 'w'))
    pic, plain = os.path.join(OUT, 'heap.webp'), np.zeros((seen['size'][1], seen['size'][0], 3), np.uint8); plain[:] = (225, 188, 154); x_, y_, w_, h_ = seen['towel']; plain[y_:y_ + h_, x_:x_ + w_] = (216, 227, 245)
    old = cv2.imread(pic)
    if old is None or old.shape != plain.shape: cv2.imwrite(pic, plain, [cv2.IMWRITE_WEBP_QUALITY, 90]); print('heap.webp: another size, plain cloth on it until ../light/pack.py has made it')
    for n_, p in sorted(load('pillows').items()):
        if n_[-1] == '2': put('pillow_' + n_, lie(p + BACK))
    for n_, p in load('curtains').items():                                                 # (they were hung on a rod 2 m up, 7 cm from the wall: brought nearer to it, what lies on the wall stays on it)
        z = p[..., 2]; put('curtain_' + n_, np.stack([p[..., 0], p[..., 1] * ROD[0] / 2.0, np.where(z < .07, z * ROD[1] / .07, z + ROD[1] - .07)], -1))
    for n_, p in load('washing').items(): put('wash_' + n_, p)
    js = json.dumps(dict(step=STEP, crease=box, seen=seen, top=[round(float(v), 4) for v in W['box'][:4]], corner=[cu, cv], sheets=head), separators=(',', ':')).encode(); z_ = zlib.compress(b''.join(body), 9)
    with open(os.path.join(OUT, 'cloth.bin'), 'wb') as f: f.write(b'CLTH' + struct.pack('<I', len(js)) + js + z_)
    print('cloth.bin', os.path.getsize(os.path.join(OUT, 'cloth.bin')) // 1024, 'KB ·', sum((v['nu'] + 1) * (v['nv'] + 1) for v in head.values()), 'points · crease.webp', os.path.getsize(os.path.join(OUT, 'crease.webp')) // 1024, 'KB')
