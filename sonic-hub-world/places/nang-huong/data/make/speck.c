/* Where little light finds its way in (2/2023: the blinds let down by day), single points of a thing's light come out far too dark or too bright. Each point that
   stands out from the middle value of the points round it on the same piece takes the light of those near that value; a shadow's edge, wider than a few points, stays.
   gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC speck.c -o libspeck.so -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int up(const void *a, const void *b) { float x = *(const float *)a, y = *(const float *)b; return (x > y) - (x < y); }
/** im: W×H×3, the light's logarithm (base 2); id: which piece each point belongs to (-1: none); on: 1 where a point may be mended; R: how far to look; far: how many stops off the middle is too far */
void speck(int W, int H, float *im, const int32_t *id, const uint8_t *on, int R, float far, int rounds) {
  float *o = malloc((size_t)W * H * 12);
  for (int z = 0; z < rounds; z++) {
    memcpy(o, im, (size_t)W * H * 12);
    #pragma omp parallel for schedule(dynamic, 16)
    for (int y = 0; y < H; y++) {
      float v[400]; size_t j[400];
      for (int x = 0; x < W; x++) {
        size_t i = (size_t)y * W + x; if (!on[i]) continue; int c = id[i], n = 0;
        for (int b = -R; b <= R; b++) for (int a = -R; a <= R; a++) { if (a * a + b * b > R * R + 1) continue; int X = x + a, Y = y + b; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; size_t k = (size_t)Y * W + X; if (id[k] != c || !on[k]) continue; const float *p = im + 3 * k; j[n] = k; v[n++] = .3f * p[0] + .59f * p[1] + .11f * p[2]; }
        if (n < 6) continue; float q[400]; memcpy(q, v, n * 4); qsort(q, n, 4, up); float m = q[n / 2], l = .3f * im[3 * i] + .59f * im[3 * i + 1] + .11f * im[3 * i + 2]; if (fabsf(l - m) <= far) continue;
        float s[3] = { 0, 0, 0 }; int w = 0; for (int k = 0; k < n; k++) if (fabsf(v[k] - m) <= far) { const float *p = im + 3 * j[k]; s[0] += p[0]; s[1] += p[1]; s[2] += p[2]; w++; }
        if (w) for (int h = 0; h < 3; h++) o[3 * i + h] = s[h] / w;
      }
    }
    memcpy(im, o, (size_t)W * H * 12);
  }
  free(o);
}
