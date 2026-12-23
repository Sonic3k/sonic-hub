/* What grain is left in the light on plain walls and ceilings, taken out (make/after.py):
   along the rim of a piece of wall, where the last points are looked at through a crack of a wall's thickness, a running middle
   value in the direction of the rim (a line of light past a curtain runs on along it and stays; spots do not); then an evening-out
   over a hand's breadth that stops at every real step of the light (a sixth of a stop).
   gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC even.c -o libeven.so -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int up(const void *a, const void *b) { float x = *(const float *)a, y = *(const float *)b; return (x > y) - (x < y); }
/** im: W×H×3, the light's logarithm (base 2); id: which piece each point belongs to (-1: none); on: 1 where a point is to be evened */
void even(int W, int H, float *im, const int32_t *id, const uint8_t *on, int rim, int len, float ss, float sr, int rounds) {
  float *o = malloc((size_t)W * H * 12); memcpy(o, im, (size_t)W * H * 12);
  #pragma omp parallel for schedule(dynamic, 16)
  for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
    size_t i = (size_t)y * W + x; if (!on[i]) continue; int c = id[i], l = rim + 1, r = l, u = l, d = l;
    for (int k = 1; k <= rim; k++) { if (l > rim && (x - k < 0 || id[i - k] != c)) l = k; if (r > rim && (x + k >= W || id[i + k] != c)) r = k; if (u > rim && (y - k < 0 || id[i - (size_t)k * W] != c)) u = k; if (d > rim && (y + k >= H || id[i + (size_t)k * W] != c)) d = k; }
    int a = l < r ? l : r, b = u < d ? u : d, m = a < b ? a : b; if (m > rim) continue;
    int thin = l + r <= rim ? 1 : u + d <= rim ? 2 : 0; int along = thin ? thin : a <= b ? 1 : 2;                     /* 1: the rim runs up and down, 2: sideways */
    float q[3][129]; int n = 0, L = thin ? len * 2 : len; if (L > 64) L = 64;
    for (int k = -L; k <= L; k++) { int X = along == 1 ? x : x + k, Y = along == 1 ? y + k : y; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; size_t j = (size_t)Y * W + X; if (id[j] != c) continue; for (int h = 0; h < 3; h++) q[h][n] = im[3 * j + h]; n++; }
    float w = thin ? 1.f : m <= rim * .55f ? 1.f : (rim + 1 - m) / (rim * .45f + 1);
    for (int h = 0; h < 3; h++) { qsort(q[h], n, 4, up); o[3 * i + h] = im[3 * i + h] + (q[h][n / 2] - im[3 * i + h]) * w; }
  }
  memcpy(im, o, (size_t)W * H * 12); int R = (int)ceilf(ss * 2); float g[128]; for (int k = 0; k <= R && k < 128; k++) g[k] = expf(-.5f * k * k / (ss * ss));
  for (int z = 0; z < rounds * 2; z++) {
    #pragma omp parallel for schedule(dynamic, 16)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
      size_t i = (size_t)y * W + x; if (!on[i]) continue; int c = id[i]; const float *p = im + 3 * i; float l0 = .3f * p[0] + .59f * p[1] + .11f * p[2], s[3] = { p[0], p[1], p[2] }, sw = 1;
      for (int e = -1; e <= 1; e += 2) for (int k = 1; k <= R; k++) {
        int X = z & 1 ? x : x + e * k, Y = z & 1 ? y + e * k : y; if (X < 0 || Y < 0 || X >= W || Y >= H) break; size_t j = (size_t)Y * W + X; if (id[j] != c) break;
        const float *v = im + 3 * j; float dl = (.3f * v[0] + .59f * v[1] + .11f * v[2] - l0) / sr; if (dl > 4 || dl < -4) break; float w = g[k] * expf(-.5f * dl * dl); s[0] += w * v[0]; s[1] += w * v[1]; s[2] += w * v[2]; sw += w;
      }
      for (int h = 0; h < 3; h++) o[3 * i + h] = s[h] / sw;
    }
    memcpy(im, o, (size_t)W * H * 12);
  }
  free(o);
}
