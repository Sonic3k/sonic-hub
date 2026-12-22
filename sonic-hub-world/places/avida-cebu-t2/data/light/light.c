/* Light in the studio, followed: what falls on a point from the window, from each lamp and off everything else (bake.py drives it).
   A tree of boxes over the room's triangles; rays at it; light straight from what shines, then light handed on from surface to surface
   by gathering what the surfaces round a point give back, again and again. Compiled by bake.py: gcc -O3 -march=native -ffast-math -fopenmp */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <float.h>

#define NL 6              /* layers: the morning's window, the dusk's, the lamp of woven shades, the round light, the corridor's, the night (its sky, the screens) */
#define C3 (NL * 3)
typedef struct { float x, y, z; } v3;
static inline v3 V(const float *p) { v3 a = { p[0], p[1], p[2] }; return a; }
static inline v3 add(v3 a, v3 b) { v3 c = { a.x + b.x, a.y + b.y, a.z + b.z }; return c; }
static inline v3 sub(v3 a, v3 b) { v3 c = { a.x - b.x, a.y - b.y, a.z - b.z }; return c; }
static inline v3 mul(v3 a, float k) { v3 c = { a.x * k, a.y * k, a.z * k }; return c; }
static inline float dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline v3 cross(v3 a, v3 b) { v3 c = { a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x }; return c; }
static inline v3 norm(v3 a) { return mul(a, 1.f / sqrtf(dot(a, a) + 1e-20f)); }
static inline uint32_t rnd(uint32_t *s) { uint32_t x = *s; x ^= x << 13; x ^= x >> 17; x ^= x << 5; return *s = x; }
static inline float rf(uint32_t *s) { return (rnd(s) >> 8) * (1.f / 16777216.f); }
static inline uint32_t hash(uint32_t a) { a = (a ^ 61) ^ (a >> 16); a *= 9; a ^= a >> 4; a *= 0x27d4eb2d; a ^= a >> 15; return a ? a : 1; }

/* ── the tree ── */
typedef struct { float lo[3], hi[3]; int32_t left, n; } Node;             /* n > 0: a leaf of n triangles from `left`; else children left, left + 1 */
typedef struct { Node *nodes; int nn; float *t; int32_t *id; int n; } Tree;   /* t: per triangle v0, e1, e2 */
typedef struct { float lo[3], hi[3], c[3]; } Box;
static void grow(float *lo, float *hi, const float *l, const float *h) { for (int k = 0; k < 3; k++) { if (l[k] < lo[k]) lo[k] = l[k]; if (h[k] > hi[k]) hi[k] = h[k]; } }
static float half(const float *lo, const float *hi) { float a = hi[0] - lo[0], b = hi[1] - lo[1], c = hi[2] - lo[2]; return a < 0 ? 0 : a * b + b * c + c * a; }
static void split(Tree *T, Box *b, int32_t *id, int me, int s, int n) {
  Node *N = &T->nodes[me]; float lo[3] = { FLT_MAX, FLT_MAX, FLT_MAX }, hi[3] = { -FLT_MAX, -FLT_MAX, -FLT_MAX }, cl[3], ch[3]; memcpy(cl, lo, 12); memcpy(ch, hi, 12);
  for (int i = s; i < s + n; i++) { Box *q = &b[id[i]]; grow(lo, hi, q->lo, q->hi); grow(cl, ch, q->c, q->c); }
  memcpy(N->lo, lo, 12); memcpy(N->hi, hi, 12);
  if (n <= 3) { N->left = s; N->n = n; return; }
  enum { K = 24 }; float best = half(lo, hi) * n; int ba = -1, bk = 0;
  for (int a = 0; a < 3; a++) {
    float w = ch[a] - cl[a]; if (w < 1e-7f) continue; int cnt[K] = { 0 }; float L[K][3], H[K][3]; for (int k = 0; k < K; k++) for (int j = 0; j < 3; j++) { L[k][j] = FLT_MAX; H[k][j] = -FLT_MAX; }
    for (int i = s; i < s + n; i++) { Box *q = &b[id[i]]; int k = (int)((q->c[a] - cl[a]) / w * K); if (k >= K) k = K - 1; cnt[k]++; grow(L[k], H[k], q->lo, q->hi); }
    float ra[K]; int rc[K]; float l[3] = { FLT_MAX, FLT_MAX, FLT_MAX }, h[3] = { -FLT_MAX, -FLT_MAX, -FLT_MAX }; int c = 0;
    for (int k = K - 1; k > 0; k--) { grow(l, h, L[k], H[k]); c += cnt[k]; ra[k] = half(l, h); rc[k] = c; }
    for (int j = 0; j < 3; j++) { l[j] = FLT_MAX; h[j] = -FLT_MAX; } c = 0;
    for (int k = 0; k < K - 1; k++) { grow(l, h, L[k], H[k]); c += cnt[k]; if (!c || !rc[k + 1]) continue; float cost = half(l, h) * c + ra[k + 1] * rc[k + 1] + half(lo, hi) * .6f; if (cost < best) { best = cost; ba = a; bk = k; } }
  }
  int m = s;
  if (ba >= 0) { float w = ch[ba] - cl[ba]; for (int i = s; i < s + n; i++) { int k = (int)((b[id[i]].c[ba] - cl[ba]) / w * K); if (k >= K) k = K - 1; if (k <= bk) { int32_t t = id[i]; id[i] = id[m]; id[m++] = t; } } }
  if (ba < 0 || m == s || m == s + n) { if (n <= 12) { N->left = s; N->n = n; return; } m = s + n / 2; }
  int c = T->nn; T->nn += 2; N->left = c; N->n = 0; split(T, b, id, c, s, m - s); split(T, b, id, c + 1, m, s + n - m);
}
Tree *plant(const float *tri, int n) {
  Tree *T = calloc(1, sizeof *T); Box *b = malloc(sizeof(Box) * (n + 1)); T->id = malloc(4 * (n + 1)); T->n = n;
  for (int i = 0; i < n; i++) { const float *p = tri + i * 9; for (int k = 0; k < 3; k++) { float l = fminf(p[k], fminf(p[3 + k], p[6 + k])), h = fmaxf(p[k], fmaxf(p[3 + k], p[6 + k])); b[i].lo[k] = l; b[i].hi[k] = h; b[i].c[k] = (l + h) / 2; } T->id[i] = i; }
  T->nodes = malloc(sizeof(Node) * (2 * n + 4)); T->nn = 1; if (n) split(T, b, T->id, 0, 0, n); else { memset(T->nodes, 0, sizeof(Node)); T->nodes[0].lo[0] = 1e9f; T->nodes[0].hi[0] = -1e9f; }
  T->t = malloc(36 * (n + 1)); for (int i = 0; i < n; i++) { const float *p = tri + T->id[i] * 9; float *q = T->t + i * 9; for (int k = 0; k < 3; k++) { q[k] = p[k]; q[3 + k] = p[3 + k] - p[k]; q[6 + k] = p[6 + k] - p[k]; } }
  free(b); return T;
}
/* the nearest triangle a ray meets (any: the first found): its number, how far, where on it */
static int shoot(const Tree *T, v3 o, v3 d, float *tm, float *bu, float *bv, int any) {
  float ix = 1.f / (fabsf(d.x) < 1e-9f ? 1e-9f : d.x), iy = 1.f / (fabsf(d.y) < 1e-9f ? 1e-9f : d.y), iz = 1.f / (fabsf(d.z) < 1e-9f ? 1e-9f : d.z), best = *tm; int hit = -1, st[64], sp = 0, k = 0; if (!T->n) return -1;
  for (;;) {
    const Node *N = &T->nodes[k];
    if (N->n > 0) {
      for (int i = N->left; i < N->left + N->n; i++) {
        const float *q = T->t + i * 9; v3 e1 = V(q + 3), e2 = V(q + 6), h = cross(d, e2); float a = dot(e1, h); if (a > -1e-12f && a < 1e-12f) continue; float f = 1.f / a; v3 s = sub(o, V(q)); float u = f * dot(s, h); if (u < 0 || u > 1) continue; v3 c = cross(s, e1); float v = f * dot(d, c); if (v < 0 || u + v > 1) continue;
        float t = f * dot(e2, c); if (t > 1e-5f && t < best) { best = t; hit = i; *bu = u; *bv = v; if (any) { *tm = t; return T->id[i]; } }
      }
    } else {
      const Node *A = &T->nodes[N->left], *B = A + 1; float ta, tb;
      #define SLAB(M, t0) { float x0 = (M->lo[0] - o.x) * ix, x1 = (M->hi[0] - o.x) * ix, y0 = (M->lo[1] - o.y) * iy, y1 = (M->hi[1] - o.y) * iy, z0 = (M->lo[2] - o.z) * iz, z1 = (M->hi[2] - o.z) * iz; float n_ = fmaxf(fmaxf(fminf(x0, x1), fminf(y0, y1)), fmaxf(fminf(z0, z1), 0.f)), f_ = fminf(fminf(fmaxf(x0, x1), fmaxf(y0, y1)), fminf(fmaxf(z0, z1), best)); t0 = n_ <= f_ * 1.0000004f ? n_ : FLT_MAX; }
      SLAB(A, ta) SLAB(B, tb)
      if (ta < FLT_MAX || tb < FLT_MAX) { int l = N->left, r = l + 1; if (ta <= tb) { if (tb < FLT_MAX) st[sp++] = r; k = l; } else { if (ta < FLT_MAX) st[sp++] = l; k = r; } continue; }
    }
    if (!sp) break;
    k = st[--sp];
  }
  if (hit < 0) return -1;
  *tm = best; return T->id[hit];
}
static inline int blocked(const Tree *T, v3 a, v3 b) { v3 d = sub(b, a); float t = .9995f, u, v; return shoot(T, a, d, &t, &u, &v, 1) >= 0; }

/* ── the room, and what shines ── */
typedef struct {
  Tree *room, *wash; int ntri;                  /* the triangles; his washing on the rod in a tree of its own: the morning has none */
  Tree *leaf[2]; int leafAt[2];                 /* the table leaf put up (there in the two windows' layers) and hanging (in the others), and the numbers of their first triangles */
  const float *tri, *alb, *nor; const uint8_t *two;   /* corners, colours, face normals, whether a triangle has two faces */
  const int32_t *kind, *ref; /* what light lies on a triangle: kind 0 the volume's, 1 a chart's (ref: which), 2 cloth's (ref: 3 points) */
  const float *ch; const int32_t *chAt; /* charts: o, u, v (9) and the step sizes (2) … ; first texel, w, h */
  float win[5]; float glass; const float *sky[3]; int sw, sh; float sa0, sa1, se0, se1;            /* the window: x0 x1 y0 y1 z; what is seen through it, by the hour */
  int nem; const float *em, *emN, *emL; const float *emA; const int32_t *emLay; int nbulb; const float *bulb; float bulbL;    /* what else shines: triangles, their normals, brightness (3), area, layer; the bare bulbs: x y z, tube's radius, its foot */
  float vo[3], vh; int vx, vy, vz;               /* the volume: a grid of points */
  float most[NL];                                /* the most a thing lit by the volume hands on, by layer */
} Room;

static inline void skyAt(const Room *R, int k, v3 d, float *c) {
  float a = atan2f(d.x, -d.z) * 57.29578f, e = asinf(d.y) * 57.29578f, x = (a - R->sa0) / (R->sa1 - R->sa0) * R->sw, y = (R->se1 - e) / (R->se1 - R->se0) * R->sh; int i = x < 0 ? 0 : x >= R->sw ? R->sw - 1 : (int)x, j = y < 0 ? 0 : y >= R->sh ? R->sh - 1 : (int)y; const float *p = R->sky[k] + (j * R->sw + i) * 3; c[0] = p[0]; c[1] = p[1]; c[2] = p[2];
}
/* light straight on to a point: hands each ray of it (its direction, its colour × solid angle × brightness) to `f` */
#define EACH_LIGHT(...) \
  for (int a_ = 0; a_ < nw; a_++) for (int b_ = 0; b_ < nw; b_++) { \
    float W = R->win[1] - R->win[0], H = R->win[3] - R->win[2]; v3 q = { R->win[0] + (a_ + rf(&s)) / nw * W, R->win[2] + (b_ + rf(&s)) / nw * H, R->win[4] }; v3 dv = sub(q, p); float r2 = dot(dv, dv); v3 w = mul(dv, 1.f / sqrtf(r2)); if (w.z >= -1e-4f || !FACES(w)) continue; \
    if (blocked(R->room, p, q)) continue; float g = -w.z * W * H / (nw * nw) / fmaxf(r2, .0016f) * R->glass; int out = R->wash && blocked(R->wash, p, q), up = blocked(R->leaf[0], p, q); float c[3]; \
    if (!up) { skyAt(R, 0, w, c); { const int L = 0; const float K = g; __VA_ARGS__ } } if (!out && !up) { skyAt(R, 1, w, c); { const int L = 1; const float K = g; __VA_ARGS__ } } if (!out && !blocked(R->leaf[1], p, q)) { skyAt(R, 2, w, c); { const int L = 5; const float K = g; __VA_ARGS__ } } } \
  for (int i = 0; i < ne; i++) { \
    int m = pick[i]; const float *t = R->em + m * 9; float u = rf(&s), v = rf(&s); if (u + v > 1) { u = 1 - u; v = 1 - v; } v3 q = add(V(t), add(mul(sub(V(t + 3), V(t)), u), mul(sub(V(t + 6), V(t)), v))); v3 dv = sub(q, p); float r2 = dot(dv, dv); v3 w = mul(dv, 1.f / sqrtf(r2)); float ce = -dot(w, V(R->emN + m * 3)); if (ce <= 1e-3f || !FACES(w)) continue; \
    if (blocked(R->room, p, q) || blocked(R->leaf[1], p, q) || (R->wash && blocked(R->wash, p, q))) continue; float g = ce / fmaxf(r2, .0004f) * pw[i]; const float *c = R->emL + m * 3; { const int L = R->emLay[m]; const float K = g; __VA_ARGS__ } } \
  for (int k = 0; k < R->nbulb; k++) for (int i = 0; i < nb; i++) { \
    const float *B = R->bulb + k * 5; v3 q = { B[0] + (rf(&s) - .5f) * .036f, B[1] + (rf(&s) - .5f) * .06f, B[2] + (rf(&s) - .5f) * .036f }; v3 dv = sub(q, p); float r2 = dot(dv, dv); v3 w = mul(dv, 1.f / sqrtf(r2)); if (!FACES(w)) continue; \
    if (B[3] > 0) { float dx = p.x - q.x, dy = p.y - q.y, dz = p.z - q.z, ox = q.x - B[0], oz = q.z - B[2], A = dx * dx + dz * dz, Bq = ox * dx + oz * dz, Cq = ox * ox + oz * oz - B[3] * B[3], D = Bq * Bq - A * Cq; float tt = A > 1e-12f ? (-Bq + sqrtf(fmaxf(D, 0))) / A : 9.f; if (tt < 1 && q.y + dy * tt > B[4]) continue; if (dy > 0) continue; } \
    if (blocked(R->room, p, q) || blocked(R->leaf[1], p, q) || (R->wash && blocked(R->wash, p, q))) continue; float g = R->bulbL / nb / fmaxf(r2, .0009f); if (B[3] <= 0) { float t = -w.y; t = t < 0 ? 0 : t > .85f ? 1 : t / .85f; g *= 1 - .93f * t * t * (3 - 2 * t); }          /* (such a bulb shines forwards: round the bare one the ceiling is no brighter than elsewhere, IMG_4824) */ static const float c[3] = { 1, 1, 1 }; { const int L = 2; const float K = g; __VA_ARGS__ } }

/* which shining triangles a point asks: each layer's own share, chosen by how large and bright they are */
static int choose(const Room *R, uint32_t *s, const int *per, int32_t *pick, float *pw) {
  int n = 0;
  for (int L = 2; L < NL; L++) {
    float tot = 0; for (int m = 0; m < R->nem; m++) if (R->emLay[m] == L) tot += R->emA[m] * (R->emL[m * 3] + R->emL[m * 3 + 1] + R->emL[m * 3 + 2]); if (tot <= 0) continue; int k = per[L];
    float u = rf(s) / k, at = 0; int m = 0; float c = 0; for (; m < R->nem && at < k; m++) { if (R->emLay[m] != L) continue; float w = R->emA[m] * (R->emL[m * 3] + R->emL[m * 3 + 1] + R->emL[m * 3 + 2]) / tot; c += w; while (at < k && u + at / k < c) { pick[n] = m; pw[n++] = R->emA[m] / (w * k); at += 1; } }
  }
  return n;
}
/* straight light on n points with normals → E[n][C3]; round the window itself, a hand from it, it is asked four times as closely each way */
void direct(const Room *R, const float *P, const float *N, int n, int nw0, int nb, const int *per, uint32_t seed, float *E) {
  int cap = 0; for (int L = 0; L < NL; L++) cap += per[L] + 2;
  #pragma omp parallel for schedule(dynamic, 256)
  for (int i = 0; i < n; i++) {
    v3 p = V(P + i * 3), nn = V(N + i * 3); float *e = E + (size_t)i * C3; uint32_t s = hash(seed + i * 7919u); int32_t pick[cap]; float pw[cap]; int ne = choose(R, &s, per, pick, pw); for (int k = 0; k < C3; k++) e[k] = 0;
    const float *w0 = R->win; int nw = nw0 <= 12 && p.z < .3f && p.x > w0[0] - .3f && p.x < w0[1] + .3f && p.y > w0[2] - .3f && p.y < w0[3] + .3f ? nw0 * 4 : nw0;
    #define FACES(w) (dot(w, nn) > 1e-3f)
    EACH_LIGHT( float f = K * dot(w, nn); e[L * 3] += c[0] * f; e[L * 3 + 1] += c[1] * f; e[L * 3 + 2] += c[2] * f; )
    #undef FACES
  }
}
/* the same for points of the volume: how much comes, and from where → A[n][NL][3][4] (all of it; along x, y, z) */
void directVol(const Room *R, const float *P, int n, int nw, int nb, const int *per, uint32_t seed, float *A) {
  int cap = 0; for (int L = 0; L < NL; L++) cap += per[L] + 2;
  #pragma omp parallel for schedule(dynamic, 64)
  for (int i = 0; i < n; i++) {
    v3 p = V(P + i * 3); float *a = A + (size_t)i * C3 * 4; uint32_t s = hash(seed + i * 7919u); int32_t pick[cap]; float pw[cap]; int ne = choose(R, &s, per, pick, pw); memset(a, 0, C3 * 16);
    #define FACES(w) 1
    EACH_LIGHT( for (int h = 0; h < 3; h++) { float f = K * c[h], *q = a + (L * 3 + h) * 4; q[0] += f; q[1] += f * w.x; q[2] += f * w.y; q[3] += f * w.z; } )
    #undef FACES
  }
}
/* what lies on a surface where a ray met it (E: charts, then cloth's two faces; A: the volume) times its colour */
static inline void given(const Room *R, const float *E, const float *A, int t, v3 h, v3 d, float bu, float bv, float *out) {
  const float *al = R->alb + t * 3; v3 fn = V(R->nor + t * 3); float side = dot(d, fn); const float *e; float tmp[C3];
  if (R->kind[t] == 1) { int c = R->ref[t * 3]; const float *q = R->ch + c * 11; const int32_t *at = R->chAt + c * 3; v3 r = sub(h, V(q)); int i = (int)(dot(r, V(q + 3)) / q[9] + .5f), j = (int)(dot(r, V(q + 6)) / q[10] + .5f); i = i < 0 ? 0 : i >= at[1] ? at[1] - 1 : i; j = j < 0 ? 0 : j >= at[2] ? at[2] - 1 : j; e = E + (size_t)(at[0] + j * at[1] + i) * C3; }
  else if (R->kind[t] == 2) { int k = bu + bv < .5f ? 0 : bu > bv ? 1 : 2, n = R->ref[t * 3 + k]; e = E + (size_t)n * C3 + (side > 0 ? C3 : 0); }       /* (a point's two faces lie side by side) */
  else {
    if (side > 0) fn = mul(fn, -1); v3 q = add(h, mul(fn, R->vh * .55f)); int i = (int)((q.x - R->vo[0]) / R->vh + .5f), j = (int)((q.y - R->vo[1]) / R->vh + .5f), k = (int)((q.z - R->vo[2]) / R->vh + .5f); i = i < 0 ? 0 : i >= R->vx ? R->vx - 1 : i; j = j < 0 ? 0 : j >= R->vy ? R->vy - 1 : j; k = k < 0 ? 0 : k >= R->vz ? R->vz - 1 : k;
    const float *a = A + (size_t)((k * R->vy + j) * R->vx + i) * C3 * 4; for (int c = 0; c < C3; c++) { const float *b = a + c * 4; float v = b[0] * .25f + .5f * (b[1] * fn.x + b[2] * fn.y + b[3] * fn.z), m = R->most[c / 3]; tmp[c] = v < 0 ? 0 : v > m ? m : v; }   /* (the shades' own withes, a finger from their bulbs, are not to throw sparks) */ e = tmp;
  }
  for (int l = 0; l < NL; l++) for (int c = 0; c < 3; c++) out[l * 3 + c] = e[l * 3 + c] * al[c];
}
/* what comes back along a ray from p along d, by layer: off the room, or off the leaf before it (put up by day, hanging by night: each only in its layers).
   0: nothing; -1: it met the room from the inside; `far`: how far it went to meet the room */
#define DAY 6             /* the numbers of the two windows' layers, three colours each */
static int back(const Room *R, const float *E, const float *A, v3 p, v3 d, float *o, float *far) {
  float t = 50, bu, bv, u; int h = shoot(R->room, p, d, &t, &bu, &bv, 0), in = h >= 0 && !R->two[h] && dot(d, V(R->nor + h * 3)) > 0, any = h >= 0 && !in; *far = h < 0 ? 50 : t;
  if (any) given(R, E, A, h, add(p, mul(d, t)), d, bu, bv, o); else for (int c = 0; c < C3; c++) o[c] = 0;
  for (int k = 0; k < 2; k++) {
    u = t; int q = shoot(R->leaf[k], p, d, &u, &bu, &bv, 0); if (q < 0) continue; q += R->leafAt[k]; float l[C3]; int inside = dot(d, V(R->nor + q * 3)) > 0; if (!inside) given(R, E, A, q, add(p, mul(d, u)), d, bu, bv, l);
    for (int c = k ? DAY : 0; c < (k ? C3 : DAY); c++) o[c] = inside ? 0 : l[c]; any = 1;
  }
  return in ? -1 : any;
}
/* light off everything round a point: m rays over its half of the sky. G[n][C3]; bad[n]: the share of rays that met something's inside (< 0: that share
   and more met something nearer than a thumb: the point is covered) */
void gather(const Room *R, const float *E, const float *A, const float *P, const float *N, int n, int m, uint32_t seed, float *G, float *bad) {
  #pragma omp parallel for schedule(dynamic, 128)
  for (int i = 0; i < n; i++) {
    v3 p = V(P + i * 3), nn = V(N + i * 3), t1 = norm(fabsf(nn.x) > .5f ? cross(nn, (v3){ 0, 1, 0 }) : cross(nn, (v3){ 1, 0, 0 })), t2 = cross(nn, t1); uint32_t s = hash(seed + i * 104729u); float r1 = rf(&s), r2 = rf(&s), sum[C3] = { 0 }, o[C3]; int in = 0, close = 0;
    for (int k = 0; k < m; k++) {
      float u = r1 + k * .7548776662f, v = r2 + k * .5698402910f; u -= floorf(u); v -= floorf(v); float r = sqrtf(u), a = 6.2831853f * v; v3 d = add(add(mul(t1, r * cosf(a)), mul(t2, r * sinf(a))), mul(nn, sqrtf(1 - u)));
      float t; int h = back(R, E, A, p, d, o, &t); if (t < .02f) close++; if (h < 0) { in++; continue; } if (h) for (int c = 0; c < C3; c++) sum[c] += o[c];
    }
    float *g = G + (size_t)i * C3; for (int c = 0; c < C3; c++) g[c] = sum[c] / m; bad[i] = close > m * .8f ? -1.f : (float)in / m;
  }
}
/* the same round a point of the volume: every way */
void gatherVol(const Room *R, const float *E, const float *A, const float *P, int n, int m, uint32_t seed, float *G, float *bad) {
  #pragma omp parallel for schedule(dynamic, 64)
  for (int i = 0; i < n; i++) {
    v3 p = V(P + i * 3); uint32_t s = hash(seed + i * 104729u); float r1 = rf(&s), r2 = rf(&s), o[C3], sum[C3 * 4]; memset(sum, 0, sizeof sum); int in = 0;
    for (int k = 0; k < m; k++) {
      float u = r1 + k * .7548776662f, v = r2 + k * .5698402910f; u -= floorf(u); v -= floorf(v); float z = 1 - 2 * u, r = sqrtf(fmaxf(0, 1 - z * z)), a = 6.2831853f * v; v3 d = { r * cosf(a), z, r * sinf(a) };
      float t; int h = back(R, E, A, p, d, o, &t); if (h < 0) { in++; continue; } if (h) for (int c = 0; c < C3; c++) { float *q = sum + c * 4; q[0] += o[c]; q[1] += o[c] * d.x; q[2] += o[c] * d.y; q[3] += o[c] * d.z; }
    }
    float *g = G + (size_t)i * C3 * 4, w = 12.566371f / m / 3.14159265f; for (int c = 0; c < C3 * 4; c++) g[c] = sum[c] * w; bad[i] = (float)in / m;       /* (what a surface gives back is its light × colour / π) */
  }
}
/* what can be seen from where one may stand: which triangle each ray met, and where (for bake.py: the charts are cut down to it); the leaf up for one ray, hanging for the next */
void look(const Room *R, const float *P, const float *D, int n, int32_t *id, float *at) {
  #pragma omp parallel for schedule(dynamic, 1024)
  for (int i = 0; i < n; i++) { v3 p = V(P + i * 3), d = V(D + i * 3); float t = 50, u, v; int h = shoot(R->room, p, d, &t, &u, &v, 0), q = shoot(R->leaf[i & 1], p, d, &t, &u, &v, 0); if (q >= 0) h = q + R->leafAt[i & 1]; if (h >= 0 && !R->two[h] && dot(d, V(R->nor + h * 3)) > 0) h = -1; id[i] = h; at[i * 3] = p.x + d.x * t; at[i * 3 + 1] = p.y + d.y * t; at[i * 3 + 2] = p.z + d.z * t; }
}
