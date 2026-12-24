// which houses show from the streets: from every few metres of every way, all round, how high what stands there rises over what stands before it
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <stdio.h>
typedef struct { int n, w; float cs, x0, z0; const uint8_t *hh; const uint32_t *id; const float *eye; int ne; uint8_t *seen; float far; int az, t, nt; } J;
// polygons into a net: height (half metres) and whose it is; the taller wins
void lay(int nh, const int32_t *n, const float *P, const float *H, int w, float cs, float x0, float z0, uint8_t *hh, uint32_t *id) {
  long a = 0; float X[256];
  for (int k = 0; k < nh; k++) {
    int m = n[k]; const float *p = P + 2 * a; a += m; float lo = 1e9, hi = -1e9; for (int i = 0; i < m; i++) { float z = p[2 * i + 1]; if (z < lo) lo = z; if (z > hi) hi = z; }
    int r0 = (int)ceilf((lo - z0) / cs - .5f), r1 = (int)floorf((hi - z0) / cs - .5f); if (r0 < 0) r0 = 0; if (r1 > w - 1) r1 = w - 1; int v = (int)(H[k] * 2 + .5f); if (v > 255) v = 255; if (v < 1) v = 1; int put = 0;
    for (int r = r0; r <= r1; r++) { float z = z0 + (r + .5f) * cs; int c = 0; for (int i = 0, j = m - 1; i < m; j = i++) { float zi = p[2 * i + 1], zj = p[2 * j + 1]; if ((zi > z) != (zj > z) && c < 256) X[c++] = p[2 * i] + (z - zi) / (zj - zi) * (p[2 * j] - p[2 * i]); }
      for (int i = 1; i < c; i++) { float q = X[i]; int j = i - 1; while (j >= 0 && X[j] > q) { X[j + 1] = X[j]; j--; } X[j + 1] = q; }
      for (int i = 0; i + 1 < c; i += 2) { int c0 = (int)ceilf((X[i] - x0) / cs - .5f), c1 = (int)floorf((X[i + 1] - x0) / cs - .5f); if (c0 < 0) c0 = 0; if (c1 > w - 1) c1 = w - 1; for (int q = c0; q <= c1; q++) { long o = (long)r * w + q; put = 1; if (hh[o] < v) { hh[o] = v; id[o] = k + 1; } } } }
    if (!put) { float cx = 0, cz = 0; for (int i = 0; i < m; i++) { cx += p[2 * i] / m; cz += p[2 * i + 1] / m; } int c = (int)floorf((cx - x0) / cs), r = (int)floorf((cz - z0) / cs); if (c >= 0 && r >= 0 && c < w && r < w) { long o = (long)r * w + c; if (hh[o] < v) { hh[o] = v; id[o] = k + 1; } } }
  }
}
static void *run(void *q) {
  J *j = q; float *C = malloc(sizeof(float) * 2 * j->az); for (int i = 0; i < j->az; i++) { C[2 * i] = cosf((i + .5f) / j->az * 6.2831853f); C[2 * i + 1] = sinf((i + .5f) / j->az * 6.2831853f); }
  for (int e = j->t; e < j->ne; e += j->nt) { float x = (j->eye[3 * e] - j->x0) / j->cs, z = (j->eye[3 * e + 1] - j->z0) / j->cs, y = j->eye[3 * e + 2] * 2, far = j->far / j->cs;
    for (int i = 0; i < j->az; i++) { float dx = C[2 * i], dz = C[2 * i + 1], best = -1e9f, d = 1.f; 
      while (d < far) { int c = (int)(x + dx * d), r = (int)(z + dz * d); if (c < 0 || r < 0 || c >= j->w || r >= j->w) break; long o = (long)r * j->w + c; int h = j->hh[o]; if (h) { float t = (h - y) / d; if (t > best) { best = t; j->seen[j->id[o]] = 1; } } d += d < 60 ? .8f : 1.4f; } } }
  free(C); return 0;
}
void look(int w, float cs, float x0, float z0, const uint8_t *hh, const uint32_t *id, const float *eye, int ne, float far, int az, uint8_t *seen) { pthread_t th[8]; J j[8]; int nt = 2; for (int t = 0; t < nt; t++) { j[t] = (J){0, w, cs, x0, z0, hh, id, eye, ne, seen, far, az, t, nt}; pthread_create(&th[t], 0, run, &j[t]); } for (int t = 0; t < nt; t++) pthread_join(th[t], 0); }
