/* floors and what stands in the way, on a net of cells. gcc -O3 -march=native -shared -fPIC walk.c -o libwalk.so -lm */
#include <math.h>
#include <string.h>
#define K 6
/* P: triangles, 9 floats each (u, v, y) ×3; kind: 1 may be stood on, 2 stands in the way, 3 both. F: w*h*K heights (−99: none), B: w*h*K blocked */
void floors(int nt, const float *P, const unsigned char *kind, int w, int h, float u0, float v0, float c, float *F) {
  for (int t = 0; t < nt; t++) {
    if (!(kind[t] & 1)) continue; const float *a = P + 9 * t, *b = a + 3, *d = a + 6; float ex = b[0] - a[0], ey = b[1] - a[1], ez = b[2] - a[2], fx = d[0] - a[0], fy = d[1] - a[1], fz = d[2] - a[2];
    float nz = ex * fy - ey * fx, nx = ey * fz - ez * fy, ny = ez * fx - ex * fz, L = sqrtf(nx * nx + ny * ny + nz * nz); if (L < 1e-9 || nz / L < .60f) continue;
    float lo0 = fminf(a[0], fminf(b[0], d[0])), hi0 = fmaxf(a[0], fmaxf(b[0], d[0])), lo1 = fminf(a[1], fminf(b[1], d[1])), hi1 = fmaxf(a[1], fmaxf(b[1], d[1]));
    int p0 = fmaxf(0, floorf((lo0 - u0) / c)), p1 = fminf(w - 1, floorf((hi0 - u0) / c)), q0 = fmaxf(0, floorf((lo1 - v0) / c)), q1 = fminf(h - 1, floorf((hi1 - v0) / c));
    for (int q = q0; q <= q1; q++) for (int p = p0; p <= p1; p++) {
      float x = u0 + (p + .5f) * c, y = v0 + (q + .5f) * c, s = ((x - a[0]) * fy - (y - a[1]) * fx) / nz, r = (ex * (y - a[1]) - ey * (x - a[0])) / nz; if (s < -1e-4f || r < -1e-4f || s + r > 1.0001f) continue;
      float z = a[2] + s * ez + r * fz, *f = F + (long)(q * w + p) * K; int k; for (k = 0; k < K; k++) if (fabsf(f[k] - z) < .02f) break; if (k < K) { if (z > f[k]) f[k] = z; continue; }
      int m = 0; for (k = 1; k < K; k++) if (f[k] < f[m]) m = k; if (z > f[m]) f[m] = z;
    }
  }
}
void ways(int nt, const float *P, const unsigned char *kind, int w, int h, float u0, float v0, float c, const float *F, unsigned char *B, float r, float y0, float y1) {
  int R = (int)ceilf(r / c) + 1; float st = .07f;
  for (int t = 0; t < nt; t++) {
    if (!(kind[t] & 2)) continue; const float *a = P + 9 * t, *b = a + 3, *d = a + 6; float l1 = 0, l2 = 0; for (int i = 0; i < 3; i++) { l1 += (b[i] - a[i]) * (b[i] - a[i]); l2 += (d[i] - a[i]) * (d[i] - a[i]); }
    int n1 = (int)ceilf(sqrtf(l1) / st) + 1, n2 = (int)ceilf(sqrtf(l2) / st) + 1; int lq = -1, lp = -1; float lz = -99;
    for (int i = 0; i <= n1; i++) for (int j = 0; j <= n2; j++) {
      float s = (float)i / n1, q_ = (float)j / n2; if (s + q_ > 1.0001f) break; float x = a[0] + (b[0] - a[0]) * s + (d[0] - a[0]) * q_, y = a[1] + (b[1] - a[1]) * s + (d[1] - a[1]) * q_, z = a[2] + (b[2] - a[2]) * s + (d[2] - a[2]) * q_;
      int pc = (int)floorf((x - u0) / c), qc = (int)floorf((y - v0) / c); if (pc == lp && qc == lq && fabsf(z - lz) < .05f) continue; lp = pc; lq = qc; lz = z;
      for (int q = qc - R; q <= qc + R; q++) for (int p = pc - R; p <= pc + R; p++) { if (p < 0 || q < 0 || p >= w || q >= h) continue; float dx = u0 + (p + .5f) * c - x, dy = v0 + (q + .5f) * c - y; if (dx * dx + dy * dy > r * r) continue; long o = (long)(q * w + p) * K; for (int k = 0; k < K; k++) { float f = F[o + k]; if (f > -90 && z > f + y0 && z < f + y1) B[o + k] = 1; } }
    }
  }
}
