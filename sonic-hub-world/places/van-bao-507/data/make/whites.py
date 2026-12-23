"""python3 whites.py [set]: what colour the light on the walls of each room is, hour by hour (what a camera would balance its white against)"""
import gzip, struct, json, sys, numpy as np, cv2
sys.path.insert(0, '/home/claude/vb/make'); D = '/home/claude/vb/out/w2/'; NEW = '/home/claude/vb/out/w3/'; RANGE = 16
pick = lambda f: NEW + f if __import__('os').path.exists(NEW + f) else D + f
def load(f): r = gzip.open(f).read(); n = struct.unpack('<I', r[4:8])[0]; return json.loads(r[8:8 + n]), r, 8 + n
def unstep(r, off, T, n, c):
    B = np.dtype(T).itemsize; s = np.frombuffer(r, np.uint8, n * c * B, off); a = np.zeros((n, c), np.int64)
    for k in range(c):
        z = np.zeros(n, np.int64)
        for b in range(B): z |= s[(k * B + b) * n:(k * B + b + 1) * n].astype(np.int64) << (8 * b)
        a[:, k] = np.cumsum((z >> 1) ^ -(z & 1))
    return a.astype(T) if T != np.int8 else a.astype(np.int8)
def arr(r, at, q, k, T, c, n=None): n = q['nv'] if n is None else n; return unstep(r, at + q[k], T, n, c) if k in (q.get('z') or '') else np.frombuffer(r, T, n * c, at + q[k]).reshape(n, c)
ROOM = [['living', -0.22, 0, 6.35, 2.95], ['parents', 5.56, 0, 10.4, 2.95], ['kitchen', 1.6, 2.93, 4.28, 6.3], ['wet', -0.2, 2.93, 1.62, 6.3], ['corner', 4.28, 2.93, 6.5, 6.3], ['big', 6.5, 2.93, 11.6, 6.3], ['loggia', 1.5, 6.2, 5.3, 7.6], ['west', -1.4, -0.1, -0.1, 3.0], ['cage', 10.3, -0.1, 11.9, 2.95]]
if __name__ == '__main__':
    y = sys.argv[1] if len(sys.argv) > 1 else '2013'; h, r, at = load(D + f'flat-{y}.glow'); out = {}
    for hour in ('sang', 'chieu', 'toi'):
        v, rv, atv = load(pick(f'flat-{y}-{hour}.glow')); page = cv2.imread(pick(f'flat-{y}-{hour}.webp'))[:, :, ::-1]; s = v['scale'] / (2 ** RANGE - 1); W, H = page.shape[1], page.shape[0]; acc = {}
        for q in h['meshes']:
            if h['mats'][q['mat']]['id'] not in ('wall', 'wallwhite', 'ceil', 'ext'): continue
            P = arr(r, at, q, 'p', np.uint16, 3).astype(float) / 65535 * (np.array(q['box'][3:]) - q['box'][:3]) + q['box'][:3]; L = arr(r, at, q, 'l', np.uint16, 2).astype(float) / 65535; I = arr(r, at, q, 'i', np.uint16 if q['nv'] <= 65535 else np.uint32, 1, q['ni']).reshape(-1, 3)
            for t in I:
                if L[t, 0].max() > .9999: continue
                a, b, c = P[t]; A = np.linalg.norm(np.cross(b - a, c - a)) / 2; n = int(np.clip(A * 40, 4, 400)); u = np.random.default_rng(1).random((n, 2)); m = u.sum(1) > 1; u[m] = 1 - u[m]; w = np.c_[1 - u.sum(1), u]; p = w @ P[t]; l = w @ L[t]; x = page[np.clip((l[:, 1] * H).astype(int), 0, H - 1), np.clip((l[:, 0] * W).astype(int), 0, W - 1)] / 255.; e = (2 ** (x * RANGE) - 1) * s
                for (n_, x0, z0, x1, z1) in ROOM:
                    k = (p[:, 0] >= x0) & (p[:, 0] < x1) & (p[:, 2] >= z0) & (p[:, 2] < z1)
                    if k.any(): acc.setdefault(n_, []).append((e[k], np.full(k.sum(), A / n)))
        print(hour, {n: [round(float(q), 2) for q in (lambda E, w: (lambda g: (g[0] / g[1], np.exp((np.log(E[:, 1] + 1e-6) * w).sum() / w.sum()), g[2] / g[1]))(np.exp((np.log(E + 1e-6) * w[:, None]).sum(0) / w.sum())))(np.concatenate([a for a, _ in l]), np.concatenate([b for _, b in l]))] for n, l in acc.items()})
