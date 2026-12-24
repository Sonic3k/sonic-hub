"""python3 groundlight.py hour … : the light the estate's own set (far) has, at points strewn over its faces → /home/claude/hn/out/traced-<hour>.npz: P, N, V (rgb: radiance a white face would give back, in the hour's scale), what (paint)"""
import sys; sys.path.insert(0, '/home/claude/vb/make')
import refit, numpy as np
from PIL import Image
D = '/home/claude/vb/out/fin/'
dec = lambda v, top: (2. ** (16 * v) - 1) * top / (2 ** 16 - 1)
def strewn(hour, each=1.2, seed=1):
    g = np.random.default_rng(seed); h, b = refit.load(D + 'far.glow'); H, B = refit.load(D + f'far-{hour}.glow'); top = H['scale']; im = np.asarray(Image.open(D + f'far-{hour}.webp').convert('RGB')).astype(np.float32) / 255; hh, ww = im.shape[:2]
    v = refit.unstep(B, 0, np.uint8, h['nv'], 3) if H.get('steps') else np.frombuffer(B, np.uint8, h['nv'] * 3).reshape(-1, 3); oP, oN, oV, oM = [], [], [], []
    for q in h['meshes']:
        P, N = refit.points(b, q), refit.arr(b, q, 'n', np.int8, 4)[:, :3] / 127.; T = refit.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(int); L = refit.arr(b, q, 'l', np.uint16, 2) / 65535.; c = v[q['v0']:q['v0'] + q['nv']] / 255.
        A = np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) / 2; n = g.poisson(A / each); t = np.repeat(np.arange(len(T)), n)
        if not len(t): continue
        r1, r2 = np.sqrt(g.random(len(t))), g.random(len(t)); w = np.stack([1 - r1, r1 * (1 - r2), r1 * r2], 1); K = T[t]; p = (P[K] * w[..., None]).sum(1); nn = N[K[:, 0]]; l = (L[K] * w[..., None]).sum(1); own = L[K[:, 0], 0] > .9999
        lt = im[(np.clip(1 - l[:, 1], 0, 1) * hh).astype(int).clip(0, hh - 1), (l[:, 0] * ww).astype(int).clip(0, ww - 1)]; lt = np.where(own[:, None], (c[K] * w[..., None]).sum(1), lt); oP.append(p); oN.append(nn); oV.append(dec(lt, top)); oM += [h['mats'][q['mat']]['id']] * len(p)
    return np.concatenate(oP), np.concatenate(oN), np.concatenate(oV), np.array(oM)
if __name__ == '__main__':
    for hour in sys.argv[1:]:
        P, N, V, M = strewn(hour); np.savez_compressed(f'/home/claude/hn/out/traced-{hour}.npz', P=P.astype(np.float32), N=N.astype(np.float32), V=V.astype(np.float32), M=M); lu = V @ [.3, .59, .11]; up = N[:, 1] > .9; print(hour, len(P))
        for nm, m in (('asphalt', (M == 'asphalt')), ('asphalt z 30-46', (M == 'asphalt') & (P[:, 2] > 30) & (P[:, 2] < 46)), ('asphalt z -46..-20', (M == 'asphalt') & (P[:, 2] > -46) & (P[:, 2] < -20)), ('roofs open', up & (P[:, 1] > 3) & (P[:, 1] < 12)), ('fronts across, looking west', (N[:, 0] < -.9) & (P[:, 0] > 24) & (P[:, 0] < 30) & (P[:, 1] < -2)), ('fronts looking east', (N[:, 0] > .9) & (P[:, 0] > 15) & (P[:, 0] < 24) & (P[:, 1] < -2)), ('high west', (N[:, 0] < -.9) & (P[:, 1] > 3)), ('high east', (N[:, 0] > .9) & (P[:, 1] > 3)), ('high north', (N[:, 2] < -.9) & (P[:, 1] > 3)), ('high south', (N[:, 2] > .9) & (P[:, 1] > 3))): print('  %-28s' % nm, m.sum(), np.round(np.percentile(lu[m], [10, 25, 50, 75, 90]), 2) if m.sum() else '')
