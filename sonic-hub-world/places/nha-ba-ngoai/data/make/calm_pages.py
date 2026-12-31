"""python3 calm_pages.py from to phase,phase… hours : the pages of light once more, without the squares that saving left on them.
A page holds light in 255 steps of 4 %, and a lossy picture evens out what runs softly over a wall into flats two to five steps apart: seen on bare plaster, most of all under a tube light, as stains with stairs for edges.
Here every texel may move by a few steps from what was saved (LIM; more where the light is strong and saving had cost most), toward the middle of its neighbours on the same chart, and never across an edge the light really has
(more than EDGE steps from one texel to the next). The colour of the light, red and blue against green, runs softer still and is evened out by itself. Then the page is saved without loss: a wall that runs evenly takes hardly any room so,
and the page as a whole two and a half times what it did."""
import sys, os, gzip, json, struct, ctypes, subprocess, tempfile, numpy as np, cv2; from PIL import Image
LIM, EDGE, ROUNDS, HUE = (3.0, 4.5), 6.0, 300, 2.0                 # (LIM: in ordinary light, and under a lamp)
SOFTER = {'g2018': ((3.6, 5.0), 3.0)}                              # (the fullest phase: a little more, so that what is to be loaded for it stays under 3.5 MB)
C = r'''
#include <math.h>
#include <stdlib.h>
#include <string.h>
void calm(float *s, const float *a, const int *id, const float *L, int W, int H, float edge, int rounds) {
  long N = (long)W * H; unsigned char *R = malloc(N), *D = malloc(N); float *t = malloc(sizeof(float) * N * 3);
  #pragma omp parallel for
  for (long i = 0; i < N; i++) { int x = i % W; long y = i / W; float r = 0, d = 0; for (int c = 0; c < 3; c++) { if (x + 1 < W) r = fmaxf(r, fabsf(a[i * 3 + c] - a[(i + 1) * 3 + c])); if (y + 1 < H) d = fmaxf(d, fabsf(a[i * 3 + c] - a[(i + W) * 3 + c])); }
    R[i] = x + 1 < W && id[i] == id[i + 1] && r <= edge; D[i] = y + 1 < H && id[i] == id[i + W] && d <= edge; }
  for (int k = 0; k < rounds; k++) {
    #pragma omp parallel for
    for (long i = 0; i < N; i++) { int x = i % W; long y = i / W; int l = x > 0 && R[i - 1], r = R[i], u = y > 0 && D[i - W], d = D[i], n = l + r + u + d; float lim = L[i];
      for (int c = 0; c < 3; c++) { float v = s[i * 3 + c], q = 0, m; if (l) q += s[(i - 1) * 3 + c]; if (r) q += s[(i + 1) * 3 + c]; if (u) q += s[(i - W) * 3 + c]; if (d) q += s[(i + W) * 3 + c];
        m = v + .225f * (q - n * v); float lo = a[i * 3 + c] - lim, hi = a[i * 3 + c] + lim; t[i * 3 + c] = m < lo ? lo : m > hi ? hi : m; } }
    memcpy(s, t, sizeof(float) * N * 3); }
  free(R); free(D); free(t); }'''
def helper():
    d = tempfile.mkdtemp(); open(f'{d}/calm.c', 'w').write(C); subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', f'{d}/calm.so', f'{d}/calm.c', '-lm']); return ctypes.CDLL(f'{d}/calm.so')
def read(f): b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; return json.loads(b[8:8 + n]), b[8 + n:]
def unstep(b, off, dt, n, c):
    B = np.dtype(dt).itemsize; s = np.frombuffer(b, np.uint8, n * c * B, off).reshape(c, B, n); z = sum(s[:, k].astype(np.uint32) << (8 * k) for k in range(B)); v = (z >> 1).astype(np.int64) ^ -(z & 1).astype(np.int64); return (np.cumsum(v, 1) & ((1 << (8 * B)) - 1)).astype(dt).T
def charts(f, W, H):
    """for every texel the chart it belongs to, by the shapes' own places on the page; what lies between charts goes with the nearest"""
    h, b = read(f); get = lambda q, k, dt, c, n: unstep(b, q[k], dt, n, c) if k in q.get('z', '') else np.frombuffer(b, dt, n * c, q[k]).reshape(n, c); Ls, Ts, n = [], [], 0
    for q in h['meshes']:
        L = get(q, 'l', np.uint16, 2, q['nv']).astype(np.int64); T = get(q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(np.int64); T = T[(L[T][:, :, 0] < 65535).all(1)]; Ls.append(L); Ts.append(T + n); n += len(L)
    L, T = np.concatenate(Ls), np.concatenate(Ts); _, w = np.unique(L[:, 0] * 65536 + L[:, 1], return_inverse=True); w = w.ravel(); up = np.arange(w.max() + 1)
    def root(i):
        while up[i] != i: up[i] = up[up[i]]; i = up[i]
        return i
    for a, c, d in w[T]:
        a, c, d = root(a), root(c), root(d); m = min(a, c, d); up[a] = up[c] = up[d] = m
    r = np.array([root(i) for i in w[T[:, 0]]]); _, r = np.unique(r, return_inverse=True); m = np.zeros((H, W), np.int32); P = np.round(L[T] / 65535 * [W, H] * 16 - 8).astype(np.int32)
    for k in range(len(T)): cv2.fillConvexPoly(m, P[k], int(r.ravel()[k]) + 1, shift=4)
    _, near = cv2.distanceTransformWithLabels((m == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); of = np.zeros(near.max() + 1, np.int32); of[near[m > 0]] = m[m > 0]; return of[near]
if __name__ == '__main__':
    src, out, phases, hours = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4].split(','); lib = helper(); p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    for ph in phases:
        ids = None; LIM_, HUE_ = SOFTER.get(ph, (LIM, HUE))
        for h in hours:
            f = f'{src}/{ph}-{h}.webp'; a = np.array(Image.open(f).convert('RGB')).astype(np.float32); ids = charts(f'{src}/{ph}.glow', a.shape[1], a.shape[0]) if ids is None else ids; s = a.copy(); w0 = os.path.getsize(f)
            L = LIM_[0] + (LIM_[1] - LIM_[0]) * np.clip((a[..., 1] - 158) / 27, 0, 1); go = lambda x, was, lim, edge, n: lib.calm(p(x), p(was), p(ids), p(lim), a.shape[1], a.shape[0], ctypes.c_float(edge), n); go(s, a, L.astype(np.float32), EDGE, ROUNDS)
            c = np.stack([s[..., 0] - s[..., 1], s[..., 2] - s[..., 1], 0 * s[..., 0]], 2).astype(np.float32); u = c.copy(); go(u, c, np.full(L.shape, HUE_, np.float32), 9.0, 150); g = np.round(s[..., 1]); u = np.round(u)
            out_ = np.stack([g + u[..., 0], g, g + u[..., 1]], 2).clip(0, 255).astype(np.uint8); Image.fromarray(out_).save(f'{out}/{ph}-{h}.webp', 'WEBP', lossless=True, quality=100, method=6)
            print(ph, h, f"{ids.max()} charts, moved by {np.abs(out_ - a).mean():.2f} steps, {w0 / 1e3:.0f} → {os.path.getsize(f'{out}/{ph}-{h}.webp') / 1e3:.0f} kB", flush=True)
