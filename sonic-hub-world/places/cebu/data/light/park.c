/* Light in the park, followed: how much of the sky each point of a grid sees and what the lamps of the evening give there, what the
   ground and the walls hand on counted in. gcc -O3 -march=native -ffast-math -fopenmp park.c -lm -o build/park
     park in.bin out.bin nx ny nz x0 y0 z0 cell rays rounds
   in: int32 triangles, int32 lamps, lamps × (x y z r g b down day), then the corners (9 floats), the colours (3), the marks (a byte)
   out: for every point (x runs first, then y, then z) 20 floats: the sky's a, bx, by, bz; the lamps' a, bx, by, bz for r, g, b (12);
        whether the point stands in the open (1) or inside something (0); what comes straight from the lamps that burn by day, and from all (by their brightness); 1 spare
   A face that looks along n gets a + b·n of what is there. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <float.h>
typedef struct { float x, y, z; } v3;
static inline v3 V(const float *p) { v3 a = { p[0], p[1], p[2] }; return a; }
static inline v3 add(v3 a, v3 b) { v3 c = { a.x + b.x, a.y + b.y, a.z + b.z }; return c; }
static inline v3 sub(v3 a, v3 b) { v3 c = { a.x - b.x, a.y - b.y, a.z - b.z }; return c; }
static inline v3 mul(v3 a, float k) { v3 c = { a.x * k, a.y * k, a.z * k }; return c; }
static inline float dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline v3 cross(v3 a, v3 b) { v3 c = { a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x }; return c; }
static inline uint32_t rnd(uint32_t *s) { uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; return *s = x; }
static inline float rf(uint32_t *s) { return (rnd(s) >> 8) * (1.f / 16777216.f); }
static inline uint32_t hash(uint32_t a) { a = (a ^ 61) ^ (a >> 16); a *= 9; a ^= a >> 4; a *= 0x27d4eb2d; a ^= a >> 15; return a ? a : 1; }
/* the tree of boxes */
typedef struct { float lo[3], hi[3]; int32_t left, n; } Node;
typedef struct { float lo[3], hi[3], c[3]; } Box;
static Node *nodes; static int nn; static float *tt; static int32_t *id; static const float *tri, *col; static const uint8_t *mark; static int N;
static void grow(float *lo, float *hi, const float *l, const float *h) { for (int k = 0; k < 3; k++) { if (l[k] < lo[k]) lo[k] = l[k]; if (h[k] > hi[k]) hi[k] = h[k]; } }
static float half(const float *lo, const float *hi) { float a = hi[0] - lo[0], b = hi[1] - lo[1], c = hi[2] - lo[2]; return a < 0 ? 0 : a * b + b * c + c * a; }
static void split(Box *b, int me, int s, int n) {
  Node *Q = &nodes[me]; float lo[3] = { FLT_MAX, FLT_MAX, FLT_MAX }, hi[3] = { -FLT_MAX, -FLT_MAX, -FLT_MAX }, cl[3], ch[3]; memcpy(cl, lo, 12); memcpy(ch, hi, 12);
  for (int i = s; i < s + n; i++) { Box *q = &b[id[i]]; grow(lo, hi, q->lo, q->hi); grow(cl, ch, q->c, q->c); }
  memcpy(Q->lo, lo, 12); memcpy(Q->hi, hi, 12); if (n <= 3) { Q->left = s; Q->n = n; return; }
  enum { K = 16 }; float best = half(lo, hi) * n; int ba = -1, bk = 0;
  for (int a = 0; a < 3; a++) {
    float w = ch[a] - cl[a]; if (w < 1e-6f) continue; int cnt[K] = { 0 }; float L[K][3], H[K][3]; for (int k = 0; k < K; k++) for (int j = 0; j < 3; j++) { L[k][j] = FLT_MAX; H[k][j] = -FLT_MAX; }
    for (int i = s; i < s + n; i++) { Box *q = &b[id[i]]; int k = (int)((q->c[a] - cl[a]) / w * K); if (k >= K) k = K - 1; cnt[k]++; grow(L[k], H[k], q->lo, q->hi); }
    float ra[K]; int rc[K]; float l[3] = { FLT_MAX, FLT_MAX, FLT_MAX }, h[3] = { -FLT_MAX, -FLT_MAX, -FLT_MAX }; int c = 0;
    for (int k = K - 1; k > 0; k--) { grow(l, h, L[k], H[k]); c += cnt[k]; ra[k] = half(l, h); rc[k] = c; } for (int j = 0; j < 3; j++) { l[j] = FLT_MAX; h[j] = -FLT_MAX; } c = 0;
    for (int k = 0; k < K - 1; k++) { grow(l, h, L[k], H[k]); c += cnt[k]; if (!c || !rc[k + 1]) continue; float cost = half(l, h) * c + ra[k + 1] * rc[k + 1] + half(lo, hi) * .6f; if (cost < best) { best = cost; ba = a; bk = k; } }
  }
  int m = s; if (ba >= 0) { float w = ch[ba] - cl[ba]; for (int i = s; i < s + n; i++) { int k = (int)((b[id[i]].c[ba] - cl[ba]) / w * K); if (k >= K) k = K - 1; if (k <= bk) { int32_t t = id[i]; id[i] = id[m]; id[m++] = t; } } }
  if (ba < 0 || m == s || m == s + n) { if (n <= 10) { Q->left = s; Q->n = n; return; } m = s + n / 2; }
  int c = nn; nn += 2; Q->left = c; Q->n = 0; split(b, c, s, m - s); split(b, c + 1, m, s + n - m);
}
static void plant(void) {
  Box *b = malloc(sizeof(Box) * (N + 1)); id = malloc(4 * (N + 1)); nodes = malloc(sizeof(Node) * (2 * (size_t)N + 4)); nn = 1;
  for (int i = 0; i < N; i++) { const float *p = tri + (size_t)i * 9; for (int k = 0; k < 3; k++) { float l = fminf(p[k], fminf(p[3 + k], p[6 + k])), h = fmaxf(p[k], fmaxf(p[3 + k], p[6 + k])); b[i].lo[k] = l; b[i].hi[k] = h; b[i].c[k] = (l + h) / 2; } id[i] = i; }
  split(b, 0, 0, N); tt = malloc(36 * ((size_t)N + 1)); for (int i = 0; i < N; i++) { const float *p = tri + (size_t)id[i] * 9; float *q = tt + (size_t)i * 9; for (int k = 0; k < 3; k++) { q[k] = p[k]; q[3 + k] = p[3 + k] - p[k]; q[6 + k] = p[6 + k] - p[k]; } } free(b);
}
/* the nearest triangle (any: the first). Leaves and frosted panes let about half of the rays go by, by the ray's own dice */
static int shoot(v3 o, v3 d, float *tm, uint32_t dice, int any) {
  float ix = 1.f / (fabsf(d.x) < 1e-9f ? 1e-9f : d.x), iy = 1.f / (fabsf(d.y) < 1e-9f ? 1e-9f : d.y), iz = 1.f / (fabsf(d.z) < 1e-9f ? 1e-9f : d.z), best = *tm; int hit = -1, st[96], sp = 0, k = 0;
  for (;;) {
    const Node *Q = &nodes[k];
    if (Q->n > 0) {
      for (int i = Q->left; i < Q->left + Q->n; i++) {
        const float *q = tt + (size_t)i * 9; v3 e1 = V(q + 3), e2 = V(q + 6), h = cross(d, e2); float a = dot(e1, h); if (a > -1e-12f && a < 1e-12f) continue; float f = 1.f / a; v3 s = sub(o, V(q)); float u = f * dot(s, h); if (u < 0 || u > 1) continue; v3 c = cross(s, e1); float v = f * dot(d, c); if (v < 0 || u + v > 1) continue;
        float t = f * dot(e2, c); if (t > 1e-4f && t < best) { int m = mark[id[i]]; if ((m & 5) && (hash(dice ^ (uint32_t)id[i] * 2654435761u) & 255) < 122) continue; best = t; hit = i; if (any) { *tm = t; return id[i]; } }
      }
    } else {
      const Node *A = &nodes[Q->left], *B = A + 1; float ta, tb;
      #define SLAB(M, t0) { float x0 = (M->lo[0] - o.x) * ix, x1 = (M->hi[0] - o.x) * ix, y0 = (M->lo[1] - o.y) * iy, y1 = (M->hi[1] - o.y) * iy, z0 = (M->lo[2] - o.z) * iz, z1 = (M->hi[2] - o.z) * iz; float n_ = fmaxf(fmaxf(fminf(x0, x1), fminf(y0, y1)), fmaxf(fminf(z0, z1), 0.f)), f_ = fminf(fminf(fmaxf(x0, x1), fmaxf(y0, y1)), fminf(fmaxf(z0, z1), best)); t0 = n_ <= f_ * 1.0000004f ? n_ : FLT_MAX; }
      SLAB(A, ta) SLAB(B, tb)
      if (ta < FLT_MAX || tb < FLT_MAX) { int l = Q->left, r = l + 1; if (ta <= tb) { if (tb < FLT_MAX) st[sp++] = r; k = l; } else { if (ta < FLT_MAX) st[sp++] = l; k = r; } continue; }
    }
    if (!sp) break; k = st[--sp];
  }
  if (hit < 0) return -1; *tm = best; return id[hit];
}
int main(int c, char **v) {
  FILE *f = fopen(v[1], "rb"); fseek(f, 0, SEEK_END); long len = ftell(f); rewind(f); char *raw = malloc(len + 8); if (fread(raw, 1, len, f) != (size_t)len) return 1; fclose(f);
  N = ((int32_t *)raw)[0]; int nl = ((int32_t *)raw)[1]; const float *lamp = (float *)(raw + 8); tri = lamp + nl * 8; col = tri + (size_t)N * 9; mark = (uint8_t *)(col + (size_t)N * 3);
  int nx = atoi(v[3]), ny = atoi(v[4]), nz = atoi(v[5]), M = atoi(v[10]), rounds = atoi(v[11]); float x0 = atof(v[6]), y0 = atof(v[7]), z0 = atof(v[8]), h = atof(v[9]); size_t P = (size_t)nx * ny * nz;
  plant(); fprintf(stderr, "%d triangles, %d boxes, %d lamps, %zu points\n", N, nn, nl, P);
  float *D = calloc(P, 80), *A = calloc(P, 64), *B = calloc(P, 64); int64_t open_ = 0;     /* D: what comes straight; A: all, as known so far (16 floats) */
  #define AT(i, j, k) ((((size_t)(k)) * ny + (j)) * nx + (i))
  for (int r = 0; r <= rounds; r++) {
    #pragma omp parallel for schedule(dynamic, 64) reduction(+ : open_)
    for (size_t p = 0; p < P; p++) {
      int i = p % nx, j = p / nx % ny, k = p / nx / ny; v3 o = { x0 + (i + .5f) * h, y0 + (j + .5f) * h, z0 + (k + .5f) * h }; float *a = B + p * 16, *q0 = D + p * 20; uint32_t s = hash(p * 7919u + 77); 
      if (!r) {
        /* the lamps, straight */
        for (int l = 0; l < nl; l++) { const float *L = lamp + l * 8; v3 dv = sub(V(L), o); float r2 = dot(dv, dv), pk = fmaxf(L[3], fmaxf(L[4], L[5])); if (pk < .0025f * r2) continue; r2 = fmaxf(r2, .16f * h * h); v3 w = mul(dv, 1.f / sqrtf(dot(dv, dv) + 1e-9f)); float dn = L[6] > 0 ? (1 - L[6]) + L[6] * 2.f * powf(fmaxf(0, w.y), 1.5f) : 1; if (dn <= 0) continue;
          int see = 0; for (int e = 0; e < 4; e++) { v3 oo = { o.x + (rf(&s) - .5f) * h * .5f, o.y + (rf(&s) - .5f) * h * .5f, o.z + (rf(&s) - .5f) * h * .5f }; v3 d2 = sub(V(L), oo); float t = 1 - .12f / sqrtf(dot(d2, d2) + 1e-6f); if (t < .05f) { see++; continue; } if (shoot(oo, d2, &t, rnd(&s), 1) < 0) see++; }
          float g = dn * see / 4.f / r2, br = (L[3] * .3f + L[4] * .5f + L[5] * .2f) * g; q0[17] += br * L[7]; q0[18] += br; for (int c3 = 0; c3 < 3; c3++) { float *q = q0 + 4 + c3 * 4, I = L[3 + c3] * g; q[0] += I * .25f; q[1] += I * .5f * w.x; q[2] += I * .5f * w.y; q[3] += I * .5f * w.z; } }
      }
      float sum[16] = { 0 }, r1 = rf(&s), r2 = rf(&s); int in = 0;
      for (int m = 0; m < M; m++) {
        float u = r1 + m * .7548776662f, w = r2 + m * .5698402910f; u -= floorf(u); w -= floorf(w); float z = 1 - 2 * u, q = sqrtf(fmaxf(0, 1 - z * z)), an = 6.2831853f * w; v3 d = { q * cosf(an), z, q * sinf(an) }; float t = 400; int hit = shoot(o, d, &t, s + m * 31u, 0); float L[4] = { 0 };
        if (hit < 0) L[0] = d.y > 0 ? 1.f : .35f;
        else {
          const float *T = tri + (size_t)hit * 9; v3 n = cross(sub(V(T + 3), V(T)), sub(V(T + 6), V(T))); n = mul(n, 1.f / sqrtf(dot(n, n) + 1e-20f)); float sd = dot(n, d); if (sd > 0) { if (!(mark[hit] & 3)) { in++; continue; } n = mul(n, -1); }
          const float *C = col + (size_t)hit * 3; if (!r) { L[0] = 0; } else {
            v3 e = add(add(o, mul(d, t)), mul(n, h * .8f)); int a1 = (int)floorf((e.x - x0) / h), b1 = (int)floorf((e.y - y0) / h), c1 = (int)floorf((e.z - z0) / h);
            if (a1 < 0 || b1 < 0 || c1 < 0 || a1 >= nx || b1 >= ny || c1 >= nz) L[0] = (C[0] + C[1] + C[2]) / 3 * (.675f + .325f * n.y) * .8f;
            else { const float *g = A + AT(a1, b1, c1) * 16; float en = fmaxf(0, g[0] + g[1] * n.x + g[2] * n.y + g[3] * n.z); L[0] = (C[0] * .3f + C[1] * .5f + C[2] * .2f) * en; for (int c3 = 0; c3 < 3; c3++) { const float *y = g + 4 + c3 * 4; L[1 + c3] = C[c3] * fmaxf(0, y[0] + y[1] * n.x + y[2] * n.y + y[3] * n.z); } } }
        }
        for (int c3 = 0; c3 < 4; c3++) { float *y = sum + c3 * 4; y[0] += L[c3]; y[1] += L[c3] * d.x; y[2] += L[c3] * d.y; y[3] += L[c3] * d.z; }
      }
      if (!r) { q0[16] = in < M * .22f; open_ += in < M * .22f; }
      int ok = M - in < 8 ? 8 : M - in; for (int e = 0; e < 16; e++) a[e] = sum[e] / ok * (e % 4 ? 2.f : 1.f); for (int e = 4; e < 16; e++) a[e] += q0[e];
    }
    /* what stands inside something takes its neighbours' */
    float *t = A; A = B; B = t;
    for (int g = 0; g < 3; g++) { uint8_t *ok = malloc(P); for (size_t p = 0; p < P; p++) ok[p] = D[p * 20 + 16] > 0; for (size_t p = 0; p < P; p++) if (!ok[p]) { int i = p % nx, j = p / nx % ny, k = p / nx / ny, m = 0; float s[16] = { 0 }; for (int e = 0; e < 27; e++) { int a1 = i + e % 3 - 1, b1 = j + e / 3 % 3 - 1, c1 = k + e / 9 - 1; if (a1 < 0 || b1 < 0 || c1 < 0 || a1 >= nx || b1 >= ny || c1 >= nz) continue; size_t q = AT(a1, b1, c1); if (!ok[q]) continue; int w = (e % 3 == 1) + (e / 3 % 3 == 1) + (e / 9 == 1) + 1; m += w; for (int y = 0; y < 16; y++) s[y] += w * A[q * 16 + y]; } if (m) { for (int y = 0; y < 16; y++) A[p * 16 + y] = s[y] / m; D[p * 20 + 16] = .5f; } else memset(A + p * 16, 0, 64); } free(ok); }
    for (size_t p = 0; p < P; p++) if (D[p * 20 + 16] == .5f && r < rounds) D[p * 20 + 16] = 0;
    fprintf(stderr, "round %d\n", r);
  }
  /* smoothed: a point takes a share of the six beside it, where nothing stands between them */
  #pragma omp parallel for schedule(dynamic, 256)
  for (size_t p = 0; p < P; p++) { int i = p % nx, j = p / nx % ny, k = p / nx / ny; v3 o = { x0 + (i + .5f) * h, y0 + (j + .5f) * h, z0 + (k + .5f) * h }; float s[16], w = 2; for (int y = 0; y < 16; y++) s[y] = 2 * A[p * 16 + y]; if (D[p * 20 + 16] == 1) for (int e = 0; e < 6; e++) { int d3[3] = { 0 }; d3[e / 2] = e % 2 ? 1 : -1; int a1 = i + d3[0], b1 = j + d3[1], c1 = k + d3[2]; if (a1 < 0 || b1 < 0 || c1 < 0 || a1 >= nx || b1 >= ny || c1 >= nz) continue; size_t q = AT(a1, b1, c1); if (D[q * 20 + 16] != 1) continue; float t = h; v3 d = { d3[0], d3[1], d3[2] }; if (shoot(o, d, &t, 1, 1) >= 0) continue; w += 1; for (int y = 0; y < 16; y++) s[y] += A[q * 16 + y]; } for (int y = 0; y < 16; y++) B[p * 16 + y] = s[y] / w; }
  f = fopen(v[2], "wb"); for (size_t p = 0; p < P; p++) { float o[20] = { 0 }; memcpy(o, B + p * 16, 64); o[16] = D[p * 20 + 16]; o[17] = D[p * 20 + 17]; o[18] = D[p * 20 + 18]; fwrite(o, 4, 20, f); } fclose(f); fprintf(stderr, "%lld points in the open\n", (long long)open_); return 0;
}
