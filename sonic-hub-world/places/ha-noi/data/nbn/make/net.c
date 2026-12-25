/* where one may walk on a set's own ground: from its triangles to a net of cells. gcc -O3 -march=native -shared -fPIC -o net.so net.c -lm */
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define K 12
typedef struct { float h[K]; unsigned char bad[K]; unsigned char n; } Cell;
/* does the triangle's shadow on the ground touch the square cell [x0,x1]x[z0,z1]? gives the heights of what lies over it */
static int clip(const float t[3][3], float x0, float z0, float x1, float z1, float *lo, float *hi) {
  float P[12][3], Q[12][3]; int n = 3, m; memcpy(P, t, 9 * sizeof(float));
  for (int s = 0; s < 4 && n; s++) { m = 0; for (int i = 0; i < n; i++) { float *a = P[i], *b = P[(i + 1) % n]; float da, db; if (s == 0) { da = a[0] - x0; db = b[0] - x0; } else if (s == 1) { da = x1 - a[0]; db = x1 - b[0]; } else if (s == 2) { da = a[2] - z0; db = b[2] - z0; } else { da = z1 - a[2]; db = z1 - b[2]; }
      if (da >= 0) { memcpy(Q[m++], a, 12); } if ((da >= 0) != (db >= 0)) { float f = da / (da - db); for (int k = 0; k < 3; k++) Q[m][k] = a[k] + (b[k] - a[k]) * f; m++; } } n = m; memcpy(P, Q, sizeof(float) * 3 * n); }
  if (!n) return 0; *lo = 1e9; *hi = -1e9; for (int i = 0; i < n; i++) { if (P[i][1] < *lo) *lo = P[i][1]; if (P[i][1] > *hi) *hi = P[i][1]; } return 1; }
/* T: n triangles of 9 floats (x, height over the street, z); fl: 1 may be stood on, 2 is in the way (or both) */
void net(int n, const float *T, const unsigned char *fl, float X, float Z, float s, int W, int H, const unsigned char *in, const float *seeds, int ns, const unsigned char *tight, unsigned char *low, unsigned char *up) {
  Cell *C = calloc((size_t)W * H, sizeof(Cell)); float m = s * .5f;
  for (int i = 0; i < n; i++) { if (!(fl[i] & 1)) continue; const float (*t)[3] = (const float (*)[3])(T + 9 * i); float x0 = fminf(t[0][0], fminf(t[1][0], t[2][0])), x1 = fmaxf(t[0][0], fmaxf(t[1][0], t[2][0])), z0 = fminf(t[0][2], fminf(t[1][2], t[2][2])), z1 = fmaxf(t[0][2], fmaxf(t[1][2], t[2][2]));
    int c0 = fmaxf(0, ceilf((x0 - X) / s - .5f)), c1 = fminf(W - 1, floorf((x1 - X) / s - .5f)), r0 = fmaxf(0, ceilf((z0 - Z) / s - .5f)), r1 = fminf(H - 1, floorf((z1 - Z) / s - .5f)); float ax = t[1][0] - t[0][0], az = t[1][2] - t[0][2], bx = t[2][0] - t[0][0], bz = t[2][2] - t[0][2], d = ax * bz - bx * az; if (fabsf(d) < 1e-9f) continue;
    for (int r = r0; r <= r1; r++) for (int c = c0; c <= c1; c++) { if (!in[r * W + c]) continue; float px = X + (c + .5f) * s - t[0][0], pz = Z + (r + .5f) * s - t[0][2], u = (px * bz - bx * pz) / d, v = (ax * pz - px * az) / d; if (u < -1e-4f || v < -1e-4f || u + v > 1.0001f) continue; float y = t[0][1] + u * (t[1][1] - t[0][1]) + v * (t[2][1] - t[0][1]); if (y < -.3f || y > 8.5f) continue;
      Cell *q = C + r * W + c; int k; for (k = 0; k < q->n; k++) if (fabsf(q->h[k] - y) < .06f) { if (y > q->h[k]) q->h[k] = y; break; } if (k == q->n && q->n < K) q->h[q->n++] = y; } }
  for (int i = 0; i < n; i++) { if (!(fl[i] & 2)) continue; const float (*t)[3] = (const float (*)[3])(T + 9 * i); float ylo = fminf(t[0][1], fminf(t[1][1], t[2][1])), yhi = fmaxf(t[0][1], fmaxf(t[1][1], t[2][1])); if (yhi < .1f || ylo > 10.5f) continue; float x0 = fminf(t[0][0], fminf(t[1][0], t[2][0])), x1 = fmaxf(t[0][0], fmaxf(t[1][0], t[2][0])), z0 = fminf(t[0][2], fminf(t[1][2], t[2][2])), z1 = fmaxf(t[0][2], fmaxf(t[1][2], t[2][2]));
    int c0 = fmaxf(0, floorf((x0 - X) / s)), c1 = fminf(W - 1, floorf((x1 - X) / s)), r0 = fmaxf(0, floorf((z0 - Z) / s)), r1 = fminf(H - 1, floorf((z1 - Z) / s));
    for (int r = r0; r <= r1; r++) for (int c = c0; c <= c1; c++) { Cell *q = C + r * W + c; if (!q->n) continue; float lo, hi; if (!clip(t, X + c * s, Z + r * s, X + (c + 1) * s, Z + (r + 1) * s, &lo, &hi)) continue; for (int k = 0; k < q->n; k++) if (hi > q->h[k] + .36f && lo < q->h[k] + 1.6f) q->bad[k] = 1; } }
  /* his body's width: what stands in a neighbour's way stands in his — not in the `tight` cells (a door, a narrow stair), where he goes sideways if he must */
  unsigned char *g = calloc((size_t)W * H * K, 1);
  for (int r = 0; r < H; r++) for (int c = 0; c < W; c++) { Cell *q = C + r * W + c; for (int k = 0; k < q->n; k++) { int b = q->bad[k]; static const int D[4][2] = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } }; for (int e = 0; e < 4 && !b && !tight[r * W + c]; e++) { int C2 = c + D[e][0], R2 = r + D[e][1]; if (C2 < 0 || R2 < 0 || C2 >= W || R2 >= H) continue; Cell *p = C + R2 * W + C2; int B = 0, G = 0; for (int j = 0; j < p->n; j++) if (fabsf(p->h[j] - q->h[k]) < .3f) { if (p->bad[j]) B = 1; else G = 1; } if (B && !G) b = 1; } g[((size_t)r * W + c) * K + k] = b ? 0 : 1; } }
  /* what can be reached from the seeds, a step of up to 34 cm at a time */
  int *Q = malloc(sizeof(int) * (size_t)W * H * K), a = 0, b = 0;
  for (int i = 0; i < ns; i++) { int c = (seeds[3 * i] - X) / s, r = (seeds[3 * i + 2] - Z) / s; for (int dr = -3; dr <= 3; dr++) for (int dc = -3; dc <= 3; dc++) { int c2 = c + dc, r2 = r + dr; if (c2 < 0 || r2 < 0 || c2 >= W || r2 >= H) continue; size_t o = ((size_t)r2 * W + c2) * K; Cell *q = C + r2 * W + c2; for (int k = 0; k < q->n; k++) if (g[o + k] == 1 && fabsf(q->h[k] - seeds[3 * i + 1]) < .5f) { g[o + k] = 2; Q[b++] = o + k; } } }
  while (a < b) { int o = Q[a++], k = o % K, i = o / K, c = i % W, r = i / W; float h = C[i].h[k]; static const int D[8][2] = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 }, { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } }; for (int e = 0; e < 8; e++) { int c2 = c + D[e][0], r2 = r + D[e][1]; if (c2 < 0 || r2 < 0 || c2 >= W || r2 >= H) continue; int j = r2 * W + c2; for (int q = 0; q < C[j].n; q++) if (g[(size_t)j * K + q] == 1 && fabsf(C[j].h[q] - h) < .34f) { g[(size_t)j * K + q] = 2; Q[b++] = j * K + q; } } }
  for (int i = 0; i < W * H; i++) { low[i] = in[i] ? 1 : 0; up[i] = 0; if (!in[i]) continue; float L = 1e9, U = -1e9; for (int k = 0; k < C[i].n; k++) if (g[(size_t)i * K + k] == 2) { float h = C[i].h[k]; if (h < L) L = h; }
    if (L > 1e8) continue; for (int k = 0; k < C[i].n; k++) if (g[(size_t)i * K + k] == 2) { float h = C[i].h[k]; if (h > L + 1.9f) { if (h > U) U = h; } else if (h > L && h < L + .5f) L = h; } int v = (int)lroundf((L + .2f) / .04f) + 2; low[i] = v < 2 ? 2 : v > 255 ? 255 : v; if (U > 0) { v = (int)lroundf((U + .2f) / .04f) + 2; up[i] = v > 255 ? 255 : v; } }
  free(C); free(g); free(Q); }
