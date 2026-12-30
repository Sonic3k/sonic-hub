/* glow: the light of a place, worked out beforehand by following paths of light through its triangles.
   Built as a shared library and called from glow.py (numpy arrays in, float pictures out). Rays: Intel Embree 4.
     glow_map     the light falling on every texel of a light map (irradiance / pi: what a white wall would show)
     glow_points  the same for single points with normals (small things carry their light on their vertices)
     glow_sh      light from all round at points in the air, as four numbers a colour (moving things)
     glow_image   a picture from a camera with the same light: to lay beside a photograph
     glow_second  hands in what a first look found (its light map, its points' light): from then on a ray that meets those
                  shapes again takes the light written there instead of going on, and the bright spots among it (sun on a
                  floor, a wall beside a lamp) are looked at on purpose, like lamps. A second look is nearly free of grain
   What sends light: the sun (a small disc), a sky (a picture of it, row 0 at the top of the dome), lamps (spheres,
   rectangles, tubes). `portals` are the openings the sky comes in by: rays are sent there on purpose. */
#include "include/rtcore.h"
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <omp.h>
#define PI 3.14159265358979f
typedef struct { float x, y, z; } V;
static inline V v3(float x, float y, float z) { V r = { x, y, z }; return r; }
static inline V add(V a, V b) { return v3(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline V sub(V a, V b) { return v3(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline V mul(V a, float s) { return v3(a.x * s, a.y * s, a.z * s); }
static inline V had(V a, V b) { return v3(a.x * b.x, a.y * b.y, a.z * b.z); }
static inline float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline V cross(V a, V b) { return v3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline V norm(V a) { float l = sqrtf(dot(a, a)); return l > 1e-20f ? mul(a, 1 / l) : v3(0, 1, 0); }
static inline float maxc(V a) { return fmaxf(a.x, fmaxf(a.y, a.z)); }

typedef struct { uint64_t s; } Rng;
static inline uint32_t pcg(Rng *r) { uint64_t o = r->s; r->s = o * 6364136223846793005ULL + 1442695040888963407ULL; uint32_t x = (uint32_t)(((o >> 18u) ^ o) >> 27u), t = o >> 59u; return (x >> t) | (x << ((-t) & 31)); }
static inline float rnd(Rng *r) { return (pcg(r) >> 8) * (1.0f / 16777216.0f); }
static inline Rng seed(uint64_t a, uint64_t b) { Rng r; r.s = a * 0x9E3779B97F4A7C15ULL ^ (b + 0xD1B54A32D192ED03ULL); pcg(&r); pcg(&r); return r; }

enum { TWO = 1, SKIP = 2, CUT = 4, THIN = 8, MIRROR = 16, BLIND = 32, LONE = 64 };   /* two-sided; not there for light (clear glass); cut out by its picture's alpha; lets light through (cloth, leaves: par[0]); glossy in pictures (par[1]); throws no shadow but is lit; its level faces have the sun in a picture of its own (glow_sun), not on the page */
typedef struct {
  int nv, nt; const float *P, *N, *UV; const uint32_t *T; const int32_t *M; const float *LM;
  int nm; const float *alb, *emi, *par; const int32_t *mtex, *mflag;
  int ntex; const int32_t *tw, *th, *tofs; const uint8_t *tex;
  float sdir[3], srad[3], srad_ang;
  int skw, skh; const float *sky;
  int nl; const float *L;                     /* 16 a lamp: kind (0 sphere, 1 rectangle, 2 tube), centre or corner xyz, u xyz, v xyz, radius, two-sided, light rgb, - */
  int np; const float *Q;                     /* 9 a portal: corner, u, v */
  float pshare, near_;                        /* the share of rays sent to the portals; how far off its surface a ray begins */
} Scene;
static RTCDevice dev; static RTCScene rs; static Scene S;
static V *Ng;                                  /* faces' own normals */
static float *Qa; static V *Qn;

static inline V vtx(int i) { return v3(S.P[3 * i], S.P[3 * i + 1], S.P[3 * i + 2]); }
static inline float lin(uint8_t c) { static float t[256]; static int k = 0; if (!k) { for (int i = 0; i < 256; i++) { float x = i / 255.f; t[i] = x <= .04045f ? x / 12.92f : powf((x + .055f) / 1.055f, 2.4f); } k = 1; } return t[c]; }
static void texel(int m, float u, float v, float *o) {
  int t = S.mtex[m], w = S.tw[t], h = S.th[t]; u -= floorf(u); v -= floorf(v);
  float x = u * w - .5f, y = (1 - v) * h - .5f; int x0 = (int)floorf(x), y0 = (int)floorf(y); float fx = x - x0, fy = y - y0; const uint8_t *d = S.tex + S.tofs[t];
  o[0] = o[1] = o[2] = o[3] = 0;
  for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { int X = ((x0 + i) % w + w) % w, Y = ((y0 + j) % h + h) % h; const uint8_t *p = d + 4 * (Y * w + X); float k = (i ? fx : 1 - fx) * (j ? fy : 1 - fy); o[0] += k * lin(p[0]); o[1] += k * lin(p[1]); o[2] += k * lin(p[2]); o[3] += k * p[3] / 255.f; }
}
typedef struct { int hit; float t; V p, ng, ns, alb; int m, back; float u, v; } Hit;
static inline void uvAt(int f, float u, float v, float *uv) { const uint32_t *t = S.T + 3 * f; float w = 1 - u - v; for (int k = 0; k < 2; k++) uv[k] = w * S.UV[2 * t[0] + k] + u * S.UV[2 * t[1] + k] + v * S.UV[2 * t[2] + k]; }
static Hit trace(V o, V d, float tmax) {
  Hit h; h.hit = 0; float tn = 0; struct RTCRayHit q;
  for (int go = 0; go < 24; go++) {
    q.ray.org_x = o.x; q.ray.org_y = o.y; q.ray.org_z = o.z; q.ray.dir_x = d.x; q.ray.dir_y = d.y; q.ray.dir_z = d.z; q.ray.tnear = tn; q.ray.tfar = tmax; q.ray.mask = -1; q.ray.flags = 0; q.ray.time = 0; q.hit.geomID = RTC_INVALID_GEOMETRY_ID; q.hit.instID[0] = RTC_INVALID_GEOMETRY_ID;
    rtcIntersect1(rs, &q, NULL);
    if (q.hit.geomID == RTC_INVALID_GEOMETRY_ID) return h;
    int f = q.hit.primID, m = S.M[f]; float a[4]; h.alb = v3(S.alb[3 * m], S.alb[3 * m + 1], S.alb[3 * m + 2]);
    if (S.mtex[m] >= 0) { float uv[2]; uvAt(f, q.hit.u, q.hit.v, uv); texel(m, uv[0], uv[1], a); if ((S.mflag[m] & CUT) && a[3] < .5f) { tn = q.ray.tfar + 1e-4f; continue; } h.alb = had(h.alb, v3(a[0], a[1], a[2])); }
    h.hit = 1; h.t = q.ray.tfar; h.p = add(o, mul(d, h.t)); h.ng = Ng[f]; h.m = m; h.back = dot(h.ng, d) > 0; if (h.back) h.ng = mul(h.ng, -1); h.u = q.hit.u; h.v = q.hit.v; h.ns = h.ng; h.hit = f + 1; return h;
  }
  return h;
}
/** how much gets through from o to tmax along d (0 or 1; what is cut out by a picture lets it by, cloth lets some by) */
static float open_(V o, V d, float tmax) {
  float tn = 0, k = 1;
  for (int go = 0; go < 24; go++) {
    struct RTCRayHit q; q.ray.org_x = o.x; q.ray.org_y = o.y; q.ray.org_z = o.z; q.ray.dir_x = d.x; q.ray.dir_y = d.y; q.ray.dir_z = d.z; q.ray.tnear = tn; q.ray.tfar = tmax; q.ray.mask = 1; q.ray.flags = 0; q.ray.time = 0; q.hit.geomID = RTC_INVALID_GEOMETRY_ID; q.hit.instID[0] = RTC_INVALID_GEOMETRY_ID;
    rtcIntersect1(rs, &q, NULL);
    if (q.hit.geomID == RTC_INVALID_GEOMETRY_ID) return k;
    int f = q.hit.primID, m = S.M[f];
    if (S.mflag[m] & CUT) { float a[4], uv[2]; uvAt(f, q.hit.u, q.hit.v, uv); texel(m, uv[0], uv[1], a); if (a[3] < .5f) { tn = q.ray.tfar + 1e-4f; continue; } }
    return 0;
  }
  return 0;
}
static inline V skyAt(V d) {
  if (!S.sky) return v3(0, 0, 0);
  float th = acosf(fmaxf(-1, fminf(1, d.y))) / PI, ph = atan2f(d.x, -d.z) / (2 * PI); if (ph < 0) ph += 1;   /* column 0: north (-z), going round by the east (+x) */
  float x = ph * S.skw - .5f, y = th * S.skh - .5f; int x0 = (int)floorf(x), y0 = (int)floorf(y); float fx = x - x0, fy = y - y0; V o = { 0, 0, 0 };
  for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { int X = ((x0 + i) % S.skw + S.skw) % S.skw, Y = y0 + j; Y = Y < 0 ? 0 : Y >= S.skh ? S.skh - 1 : Y; const float *p = S.sky + 3 * (Y * S.skw + X); o = add(o, mul(v3(p[0], p[1], p[2]), (i ? fx : 1 - fx) * (j ? fy : 1 - fy))); }
  return o;
}
static inline void frame(V n, V *a, V *b) { *a = norm(fabsf(n.y) < .9f ? cross(v3(0, 1, 0), n) : cross(v3(1, 0, 0), n)); *b = cross(n, *a); }
static inline V cosdir(V n, float u, float w) { V a, b; frame(n, &a, &b); float r = sqrtf(u), p = 2 * PI * w; return norm(add(add(mul(a, r * cosf(p)), mul(b, r * sinf(p))), mul(n, sqrtf(fmaxf(0, 1 - u))))); }
/** the chance per solid angle that a ray sent to the portals from x goes along d */
static float portalPdf(V x, V d) {
  float p = 0; for (int k = 0; k < S.np; k++) { const float *q = S.Q + 9 * k; float dn = dot(d, Qn[k]); if (fabsf(dn) < 1e-5f) continue; V c = v3(q[0], q[1], q[2]), u = v3(q[3], q[4], q[5]), v = v3(q[6], q[7], q[8]); float t = dot(sub(c, x), Qn[k]) / dn; if (t < 1e-3f) continue; V h = sub(add(x, mul(d, t)), c); float a = dot(h, u) / dot(u, u), b = dot(h, v) / dot(v, v); if (a < 0 || a > 1 || b < 0 || b > 1) continue; p += t * t / (fabsf(dn) * Qa[k]); }
  return p / S.np;
}
/* 1: sun and sky come in by the portals only. For a house drawn as single walls with nothing behind them: else every face laid against the back of a wall would look out into the open day, and shine beside the dark ones on the page */
static int Through = 0;
void glow_through(int on) { Through = on; }
static __thread int Lone = 0;                    /* (set before the first spot of a path that is to go without the sun) */
/** light straight from the sun and from one lamp on a surface at x facing n, over pi */
static V straight(V x, V n, Rng *r) {
  V o = { 0, 0, 0 }; int lone = Lone; Lone = 0;
  V sd = v3(S.sdir[0], S.sdir[1], S.sdir[2]); float c = dot(n, sd);
  if (!lone && S.srad[0] + S.srad[1] + S.srad[2] > 0 && c > -.01f) {
    V a, b; frame(sd, &a, &b); float q = sqrtf(rnd(r)) * S.srad_ang, p = 2 * PI * rnd(r); V d = norm(add(sd, add(mul(a, q * cosf(p)), mul(b, q * sinf(p))))); c = dot(n, d);
    if (c > 0 && (!Through || portalPdf(x, d) > 0)) { float k = open_(add(x, mul(n, S.near_)), d, 1e6f); if (k > 0) o = add(o, mul(v3(S.srad[0], S.srad[1], S.srad[2]), c * k / PI)); }
  }
  if (S.nl) {
    float w[256], sum = 0; int nl = S.nl > 256 ? 256 : S.nl;
    for (int i = 0; i < nl; i++) { const float *l = S.L + 16 * i; V c0 = v3(l[1], l[2], l[3]); if (l[0] == 1) c0 = add(c0, mul(add(v3(l[4], l[5], l[6]), v3(l[7], l[8], l[9])), .5f)); else if (l[0] == 2) c0 = add(c0, mul(v3(l[4], l[5], l[6]), .5f)); V e = sub(c0, x); float d2 = fmaxf(dot(e, e), .05f), A = l[0] == 0 ? 4 * PI * l[10] * l[10] : l[0] == 1 ? sqrtf(dot(cross(v3(l[4], l[5], l[6]), v3(l[7], l[8], l[9])), cross(v3(l[4], l[5], l[6]), v3(l[7], l[8], l[9])))) : 2 * PI * l[10] * sqrtf(dot(v3(l[4], l[5], l[6]), v3(l[4], l[5], l[6]))); w[i] = A * (l[12] + l[13] + l[14]) / d2; sum += w[i]; }
    if (sum > 0) {
      float u = rnd(r) * sum; int i = 0; while (i < nl - 1 && u > w[i]) { u -= w[i]; i++; } const float *l = S.L + 16 * i; float pi = w[i] / sum; V y, ln; float A;
      if (l[0] == 0) { V c0 = v3(l[1], l[2], l[3]), to = sub(x, c0); float D = sqrtf(dot(to, to)); if (D <= l[10] * 1.02f) return o; to = mul(to, 1 / D); float cm = l[10] / D, z = cm + (1 - cm) * rnd(r), s = sqrtf(fmaxf(0, 1 - z * z)), p = 2 * PI * rnd(r); V a, b; frame(to, &a, &b); ln = add(add(mul(a, s * cosf(p)), mul(b, s * sinf(p))), mul(to, z)); y = add(c0, mul(ln, l[10])); A = 2 * PI * l[10] * l[10] * (1 - cm); }
      else if (l[0] == 1) { V a = v3(l[4], l[5], l[6]), b = v3(l[7], l[8], l[9]); y = add(v3(l[1], l[2], l[3]), add(mul(a, rnd(r)), mul(b, rnd(r)))); ln = cross(a, b); A = sqrtf(dot(ln, ln)); ln = mul(ln, 1 / A); if (l[11] > 0 && dot(ln, sub(x, y)) < 0) ln = mul(ln, -1); }
      else { V a = v3(l[4], l[5], l[6]); float Ln = sqrtf(dot(a, a)); V ax = mul(a, 1 / Ln), c0 = add(v3(l[1], l[2], l[3]), mul(a, rnd(r))), to = sub(x, c0); to = norm(sub(to, mul(ax, dot(to, ax)))); V sd2 = cross(ax, to); float p = (rnd(r) - .5f) * PI; ln = add(mul(to, cosf(p)), mul(sd2, sinf(p))); y = add(c0, mul(ln, l[10])); A = PI * l[10] * Ln; }
      V d = sub(y, x); float D2 = dot(d, d), D = sqrtf(D2); d = mul(d, 1 / D); float cx = dot(n, d), cl = -dot(ln, d);
      if (cx > 0 && cl > 0) { float k = open_(add(x, mul(n, S.near_)), d, D - fmaxf(.004f, S.near_ * 4)); if (k > 0) o = add(o, mul(v3(l[12], l[13], l[14]), k * cx * cl * A / (D2 * pi * PI))); }
    }
  }
  return o;
}
/* ── the second look ── */
static inline float cr2_(const float *a, const float *b, const float *c) { return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); }
static int Cv, Ct, Cw, Ch, Nc; static const float *Cm, *Cp;      /* the first look: how many corners and triangles it holds, its page (light over pi), its corners' light */
static const float *Cc;                                          /* 8 a heap of bright spots: its middle, its facing, its power, its size (below 0: seen from both sides) */
static const int32_t *Cs, *Bf, *Bx, *Bh, *Bpage, *Bface;         /* where each heap begins; each spot's triangle, its texel (-1: the whole triangle), its heap; which spot a texel, a triangle is */
static const float *Bl, *Ba, *Bcdf;                              /* each spot's light given off (rgb and how bright), its size in m2, the sum of power up to it within its heap */
void glow_second(int cv, int ct, int w, int h, const float *page, const float *points, int nc, const float *heaps, const int32_t *start, const int32_t *face, const int32_t *texel_, const int32_t *heap, const float *give, const float *area, const float *cdf, const int32_t *ofPage, const int32_t *ofFace) {
  Cv = cv; Ct = ct; Cw = w; Ch = h; Cm = page; Cp = points; Nc = nc; Cc = heaps; Cs = start; Bf = face; Bx = texel_; Bh = heap; Bl = give; Ba = area; Bcdf = cdf; Bpage = ofPage; Bface = ofFace;
}
/** the light the first look wrote down where a ray met it; spot: which bright spot that is (-1: none) */
static V written(int f, float u, float v, int *spot) {
  const uint32_t *t = S.T + 3 * f; float w = 1 - u - v; const float *a = S.LM + 2 * t[0], *b = S.LM + 2 * t[1], *c = S.LM + 2 * t[2];
  if (a[0] >= 0 && b[0] >= 0 && c[0] >= 0) {
    float x = w * a[0] + u * b[0] + v * c[0], y = w * a[1] + u * b[1] + v * c[1]; int tx = (int)fminf(Cw - 1, fmaxf(0, x)), ty = (int)fminf(Ch - 1, fmaxf(0, y)); *spot = Nc ? Bpage[ty * Cw + tx] : -1;
    x = fminf(Cw - 1.001f, fmaxf(0, x - .5f)); y = fminf(Ch - 1.001f, fmaxf(0, y - .5f)); int x0 = (int)x, y0 = (int)y; float fx = x - x0, fy = y - y0; V o = { 0, 0, 0 };
    for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { const float *p = Cm + 3 * ((y0 + j) * (size_t)Cw + x0 + i); o = add(o, mul(v3(p[0], p[1], p[2]), (i ? fx : 1 - fx) * (j ? fy : 1 - fy))); }
    return o;
  }
  *spot = Nc ? Bface[f] : -1; const float *p = Cp + 3 * t[0], *q = Cp + 3 * t[1], *r = Cp + 3 * t[2]; return v3(w * p[0] + u * q[0] + v * r[0], w * p[1] + u * q[1] + v * r[1], w * p[2] + u * q[2] + v * r[2]);
}
/** how much each heap of bright spots may give to x, facing n; their sum */
static float weigh(V x, V n, float *w) {
  float s = 0; for (int i = 0; i < Nc; i++) { const float *c = Cc + 8 * i; V d = sub(v3(c[0], c[1], c[2]), x); float D2 = dot(d, d), R = fabsf(c[7]), D = sqrtf(D2) + 1e-6f, cx = dot(n, d) / D, cl = -dot(v3(c[3], c[4], c[5]), d) / D, sl = fminf(1, R / D); if (c[7] < 0) cl = fabsf(cl); cx = fmaxf(0, cx + sl); cl = fmaxf(0, cl + sl); w[i] = c[6] * fminf(1, cx) * fminf(1, cl) / fmaxf(D2, R * R); s += w[i]; }
  return s;
}
/** one bright spot looked at on purpose, weighed against the chance that a ray sent about would have met it. ps: the share of those sent to the portals */
static V bright(V x, V n, const float *w, float sum, float ps, Rng *r) {
  V o = { 0, 0, 0 }; if (!(sum > 0)) return o; float u = rnd(r) * sum; int c = 0; while (c < Nc - 1 && u > w[c]) { u -= w[c]; c++; } if (!(w[c] > 0)) return o;
  int lo = Cs[c], hi = Cs[c + 1] - 1; float pw = Bcdf[hi], g = rnd(r) * pw; while (lo < hi) { int m = (lo + hi) / 2; if (Bcdf[m] < g) lo = m + 1; else hi = m; }
  int i = lo, f = Bf[i]; const uint32_t *t = S.T + 3 * f; float a, b;
  if (Bx[i] >= 0) { const float *A = S.LM + 2 * t[0], *B = S.LM + 2 * t[1], *C = S.LM + 2 * t[2]; float p[2] = { Bx[i] % Cw + rnd(r), Bx[i] / Cw + rnd(r) }, Q = cr2_(A, B, C); a = cr2_(B, C, p) / Q; b = cr2_(C, A, p) / Q; a = fmaxf(0, a); b = fmaxf(0, b); float e = fmaxf(0, 1 - a - b), q = a + b + e; a /= q; b /= q; }
  else { float q = sqrtf(rnd(r)); a = 1 - q; b = q * rnd(r); }
  V y = add(add(mul(vtx(t[0]), a), mul(vtx(t[1]), b)), mul(vtx(t[2]), 1 - a - b)), d = sub(y, x); float D2 = dot(d, d), D = sqrtf(D2); if (D < .004f) return o; d = mul(d, 1 / D);
  float cx = dot(n, d), cl = -dot(Ng[f], d); if (S.mflag[S.M[f]] & TWO) cl = fabsf(cl); if (cx <= 1e-4f || cl <= 1e-4f) return o;
  float pa = w[c] / sum * Bl[4 * i + 3] / pw, pl = pa * D2 / cl, pg = (1 - ps) * cx / PI + (ps > 0 ? ps * portalPdf(x, d) : 0), k = open_(add(x, mul(n, S.near_)), d, D - fmaxf(.006f, S.near_ * 4)); if (k <= 0) return o;
  return mul(v3(Bl[4 * i], Bl[4 * i + 1], Bl[4 * i + 2]), k * cx / PI / (pl + pg));                                             /* (light over pi, both ways of finding it weighed together) */
}
/** light arriving at x (facing n) from all round, over pi: one path. u, w: its first direction's two numbers. in: set when it begins inside something */
static V around(V x, V n, float u, float w, int depth, Rng *r, int *inside, float *far_) {
  V sum = straight(x, n, r), T = v3(1, 1, 1); if (inside) *inside = 0; if (far_) *far_ = 1e6f; float hw[Nc + 1], hs = 0; int look = 0;
  if (Cm && Nc) { hs = weigh(x, n, hw); sum = add(sum, bright(x, n, hw, hs, S.np ? S.pshare : 0, r)); look = 1; }
  for (int k = 0; k < depth; k++) {
    V d; float ps = S.np ? S.pshare : 0; if (!k && ps > 0) { if (u < ps) u = -1; else u = (u - ps) / (1 - ps); } else if (k) { u = rnd(r); w = rnd(r); if (ps > 0) { if (u < ps) u = -1; else u = (u - ps) / (1 - ps); } }
    if (u < 0) { int j = (int)(rnd(r) * S.np); if (j >= S.np) j = S.np - 1; const float *q = S.Q + 9 * j; d = norm(sub(add(v3(q[0], q[1], q[2]), add(mul(v3(q[3], q[4], q[5]), rnd(r)), mul(v3(q[6], q[7], q[8]), rnd(r)))), x)); }
    else d = cosdir(n, u, w);
    float c = dot(n, d); if (c <= 1e-4f) break;
    float pc = c / PI, pdf = ps > 0 ? (1 - ps) * pc + ps * portalPdf(x, d) : pc; T = mul(T, pc / pdf);   /* light over pi: the surface's share c/pi */
    Hit h = trace(add(x, mul(n, S.near_)), d, 1e6f);
    if (!h.hit) { if (!Through || portalPdf(x, d) > 0) sum = add(sum, had(T, skyAt(d))); break; }
    if (!k && far_) *far_ = h.t;
    int fl = S.mflag[h.m]; if (h.back && !(fl & (TWO | THIN))) { if (!k && inside) *inside = 1; break; }
    if (Cm && h.hit <= Ct && !(fl & THIN)) {                                       /* back on the shapes of the first look: what it wrote there */
      int i; V l = had(h.alb, written(h.hit - 1, h.u, h.v, &i)); if (i >= 0 && look && hs > 0) { int c = Bh[i]; float cl = fabsf(dot(Ng[h.hit - 1], d)), pl = hw[c] / hs * Bl[4 * i + 3] / Bcdf[Cs[c + 1] - 1] * h.t * h.t / fmaxf(cl, 1e-4f); l = mul(l, pdf / (pdf + pl)); }
      sum = add(sum, had(T, l)); break;
    }
    look = 0; T = had(T, h.alb); n = h.ng;
    if (fl & THIN) { float t = S.par[4 * h.m]; if (rnd(r) < t) n = mul(n, -1); }
    x = h.p; if (k > 1) { float q = fminf(.95f, maxc(T)); if (rnd(r) > q) break; T = mul(T, 1 / q); }
    sum = add(sum, had(T, straight(x, n, r))); if (Cm && Nc && (fl & THIN)) { hs = weigh(x, n, hw); sum = add(sum, had(T, bright(x, n, hw, hs, ps, r))); look = 1; }
  }
  return sum;
}
int glow_open(const Scene *s) {
  S = *s; Cm = NULL; Nc = 0; if (dev) { rtcReleaseScene(rs); rtcReleaseDevice(dev); free(Ng); free(Qa); free(Qn); }
  dev = rtcNewDevice("threads=2"); if (!dev) return -1; rs = rtcNewScene(dev); rtcSetSceneFlags(rs, RTC_SCENE_FLAG_ROBUST); rtcSetSceneBuildQuality(rs, RTC_BUILD_QUALITY_HIGH);
  int keep = 0; Ng = malloc(sizeof(V) * (S.nt + 1)); uint32_t *ix = malloc(12 * (size_t)S.nt + 64);
  for (int f = 0; f < S.nt; f++) { V a = vtx(S.T[3 * f]), b = vtx(S.T[3 * f + 1]), c = vtx(S.T[3 * f + 2]); Ng[f] = norm(cross(sub(b, a), sub(c, a))); int fl = S.mflag[S.M[f]]; for (int k = 0; k < 3; k++) ix[3 * f + k] = (fl & (SKIP | BLIND)) ? S.T[3 * f] : S.T[3 * f + k]; keep += !(fl & (SKIP | BLIND)); }
  RTCGeometry g = rtcNewGeometry(dev, RTC_GEOMETRY_TYPE_TRIANGLE);
  float *vb = rtcSetNewGeometryBuffer(g, RTC_BUFFER_TYPE_VERTEX, 0, RTC_FORMAT_FLOAT3, 12, S.nv); memcpy(vb, S.P, 12 * (size_t)S.nv);
  uint32_t *ib = rtcSetNewGeometryBuffer(g, RTC_BUFFER_TYPE_INDEX, 0, RTC_FORMAT_UINT3, 12, S.nt); memcpy(ib, ix, 12 * (size_t)S.nt); free(ix);
  rtcCommitGeometry(g); rtcAttachGeometry(rs, g); rtcReleaseGeometry(g); rtcCommitScene(rs);
  Qa = malloc(4 * (S.np + 1)); Qn = malloc(sizeof(V) * (S.np + 1)); for (int k = 0; k < S.np; k++) { const float *q = S.Q + 9 * k; V n = cross(v3(q[3], q[4], q[5]), v3(q[6], q[7], q[8])); Qa[k] = sqrtf(dot(n, n)); Qn[k] = mul(n, 1 / Qa[k]); }
  lin(0); return keep;
}
/* ── a light map ── */
static inline float cr2(const float *a, const float *b, const float *c) { return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); }
/** which triangle each texel shows (-1: none); LM in texels */
void glow_cover(int W, int H, int32_t *tri) {
  for (int i = 0; i < W * H; i++) tri[i] = -1; float *best = calloc((size_t)W * H, 4);
  for (int f = 0; f < S.nt; f++) {
    const uint32_t *t = S.T + 3 * f; const float *a = S.LM + 2 * t[0], *b = S.LM + 2 * t[1], *c = S.LM + 2 * t[2]; if (a[0] < 0 || b[0] < 0 || c[0] < 0) continue;
    float A = cr2(a, b, c); if (fabsf(A) < 1e-9f) continue; int x0 = (int)fmaxf(0, floorf(fminf(a[0], fminf(b[0], c[0])) - .5f)), x1 = (int)fminf(W - 1, ceilf(fmaxf(a[0], fmaxf(b[0], c[0])) + .5f)), y0 = (int)fmaxf(0, floorf(fminf(a[1], fminf(b[1], c[1])) - .5f)), y1 = (int)fminf(H - 1, ceilf(fmaxf(a[1], fmaxf(b[1], c[1])) + .5f));
    for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) {
      int n = 0; for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) { float p[2] = { x + (i + .5f) / 4, y + (j + .5f) / 4 }; float u = cr2(b, c, p) / A, v = cr2(c, a, p) / A, w = 1 - u - v; if (u >= -1e-4f && v >= -1e-4f && w >= -1e-4f) n++; }
      if (n > best[y * W + x]) { best[y * W + x] = n; tri[y * W + x] = f; }
    }
  }
  free(best);
}
/** out: light rgb; in_: the share of its rays that began inside something */
static float CLAMP = 8;
void glow_clamp(float v) { CLAMP = v; }
void glow_map(int W, int H, const int32_t *tri, const uint8_t *many, int spp0, int depth, int threads, uint32_t sd, float *out, float *in_) {   /* many: how many times over each triangle's texels are looked at (small charts are not evened out as well as wide ones) */

  #pragma omp parallel for schedule(dynamic, 1) num_threads(threads)
  for (int by = 0; by < (H + 15) / 16; by++) for (int y = by * 16; y < by * 16 + 16 && y < H; y++) for (int x = 0; x < W; x++) {
    int i = y * W + x, f = tri[i]; out[3 * i] = out[3 * i + 1] = out[3 * i + 2] = 0; in_[i] = 0; if (f < 0) continue; int spp = many ? spp0 * many[f] : spp0, g = (int)ceilf(sqrtf((float)spp));
    const uint32_t *t = S.T + 3 * f; const float *a = S.LM + 2 * t[0], *b = S.LM + 2 * t[1], *c = S.LM + 2 * t[2]; float A = cr2(a, b, c); V P0 = vtx(t[0]), P1 = vtx(t[1]), P2 = vtx(t[2]), n = Ng[f], sum = { 0, 0, 0 }; int bad = 0, k = 0; Rng r = seed(i, sd);
    for (int s = 0; s < spp; s++) {
      float p[2] = { x + rnd(&r), y + rnd(&r) }, u = cr2(b, c, p) / A, v = cr2(c, a, p) / A, w; u = fmaxf(0, u); v = fmaxf(0, v); w = fmaxf(0, 1 - u - v); float q = u + v + w; u /= q; v /= q; w /= q;
      const float e = .002f; u = e + (1 - 3 * e) * u; v = e + (1 - 3 * e) * v; w = 1 - u - v;
      V X = add(add(mul(P0, u), mul(P1, v)), mul(P2, w)); int ins; Lone = (S.mflag[S.M[f]] & LONE) && n.y > .7f; V l = around(X, n, ((s % g) + rnd(&r)) / g, ((s / g) + rnd(&r)) / g, depth, &r, &ins, NULL);
      if (ins) { bad++; continue; } float mx = maxc(l); if (!(mx < 1e4f)) continue; if (mx > CLAMP) l = mul(l, CLAMP / mx); sum = add(sum, l); k++;
    }
    if (k) sum = mul(sum, 1.f / k); out[3 * i] = sum.x; out[3 * i + 1] = sum.y; out[3 * i + 2] = sum.z; in_[i] = (float)bad / spp;
  }
}
/** the colour under each texel (its share of light thrown back), and in the middle of each triangle: what the bright spots are found with */
void glow_colour(int W, int H, const int32_t *tri, float *page, int nt, float *faces) {
  #pragma omp parallel for schedule(dynamic, 4096)
  for (int i = 0; i < W * H; i++) {
    int f = tri[i]; page[3 * i] = page[3 * i + 1] = page[3 * i + 2] = 0; if (f < 0) continue; int m = S.M[f]; float q[4] = { 1, 1, 1, 1 };
    if (S.mtex[m] >= 0) { const uint32_t *t = S.T + 3 * f; const float *a = S.LM + 2 * t[0], *b = S.LM + 2 * t[1], *c = S.LM + 2 * t[2]; float A = cr2(a, b, c), p[2] = { i % W + .5f, i / W + .5f }, w = fmaxf(0, cr2(b, c, p) / A), u = fmaxf(0, cr2(c, a, p) / A), v = fmaxf(0, 1 - w - u), z = u + v + w, uv[2]; uvAt(f, u / z, v / z, uv); texel(m, uv[0], uv[1], q); }
    for (int k = 0; k < 3; k++) page[3 * i + k] = S.alb[3 * m + k] * q[k];
  }
  for (int f = 0; f < nt; f++) { int m = S.M[f]; float q[4] = { 1, 1, 1, 1 }, uv[2]; if (S.mtex[m] >= 0) { uvAt(f, 1 / 3.f, 1 / 3.f, uv); texel(m, uv[0], uv[1], q); } for (int k = 0; k < 3; k++) faces[3 * f + k] = S.alb[3 * m + k] * q[k]; }
}
/** how much of the sun's disc is seen from spots that lie level, each looked at all over a square `wide` metres across */
void glow_sun(int n, const float *X, float wide, int spp, int threads, uint32_t sd, float *out) {
  V d0 = v3(S.sdir[0], S.sdir[1], S.sdir[2]), a, b; frame(d0, &a, &b); int g = (int)ceilf(sqrtf((float)spp));
  #pragma omp parallel for schedule(dynamic, 2048) num_threads(threads)
  for (int i = 0; i < n; i++) {
    Rng r = seed(i, sd + 313); float t = 0;
    for (int s = 0; s < spp; s++) { V x = v3(X[3 * i] + wide * (((s % g) + rnd(&r)) / g - .5f), X[3 * i + 1] + S.near_, X[3 * i + 2] + wide * (((s / g) + rnd(&r)) / g - .5f)); float q = sqrtf(rnd(&r)) * S.srad_ang, p = 2 * PI * rnd(&r); t += open_(x, norm(add(d0, add(mul(a, q * cosf(p)), mul(b, q * sinf(p))))), 1e6f); }
    out[i] = t / spp;
  }
}
void glow_points(int n, const float *X, const float *Nn, const uint8_t *lone, int spp, int depth, int threads, uint32_t sd, float *out, float *in_) {
  int g = (int)ceilf(sqrtf((float)spp));
  #pragma omp parallel for schedule(dynamic, 256) num_threads(threads)
  for (int i = 0; i < n; i++) {
    V x = v3(X[3 * i], X[3 * i + 1], X[3 * i + 2]), m = v3(Nn[3 * i], Nn[3 * i + 1], Nn[3 * i + 2]), sum = { 0, 0, 0 }; int bad = 0, k = 0; Rng r = seed(i, sd + 77);
    for (int s = 0; s < spp; s++) { int ins; Lone = lone ? lone[i] : 0; V l = around(x, m, ((s % g) + rnd(&r)) / g, ((s / g) + rnd(&r)) / g, depth, &r, &ins, NULL); if (ins) { bad++; continue; } float mx = maxc(l); if (!(mx < 1e4f)) continue; if (mx > CLAMP) l = mul(l, CLAMP / mx); sum = add(sum, l); k++; }
    if (k) sum = mul(sum, 1.f / k); out[3 * i] = sum.x; out[3 * i + 1] = sum.y; out[3 * i + 2] = sum.z; in_[i] = (float)bad / spp;
  }
}
/** light round points in the air: for each colour the four first harmonics of the light over pi a surface there would get, so that L(n) = c0 + c1 nx + c2 ny + c3 nz */
void glow_sh(int n, const float *X, int spp, int depth, int threads, uint32_t sd, float *out, float *in_) {
  #pragma omp parallel for schedule(dynamic, 16) num_threads(threads)
  for (int i = 0; i < n; i++) {
    V x = v3(X[3 * i], X[3 * i + 1], X[3 * i + 2]); Rng r = seed(i, sd + 991); V c[4]; memset(c, 0, sizeof c); int bad = 0;
    for (int s = 0; s < spp; s++) {   /* six faces' worth of light: a surface turned each way */
      int ax = s % 6; V m = v3(ax == 0 ? 1 : ax == 1 ? -1 : 0, ax == 2 ? 1 : ax == 3 ? -1 : 0, ax == 4 ? 1 : ax == 5 ? -1 : 0); int ins; V l = around(x, m, rnd(&r), rnd(&r), depth, &r, &ins, NULL); if (ins) { bad++; continue; } float mx = maxc(l); if (!(mx < 1e4f)) continue; if (mx > 40) l = mul(l, 40 / mx);
      c[0] = add(c[0], mul(l, 1.f / spp)); c[1] = add(c[1], mul(l, 3 * m.x / spp)); c[2] = add(c[2], mul(l, 3 * m.y / spp)); c[3] = add(c[3], mul(l, 3 * m.z / spp));
    }
    for (int k = 0; k < 4; k++) { out[12 * i + 3 * k] = c[k].x; out[12 * i + 3 * k + 1] = c[k].y; out[12 * i + 3 * k + 2] = c[k].z; } in_[i] = (float)bad / spp;
  }
}
/** a picture: cam = eye, right, down, forward (rows of a pinhole with focal f in pixels, centre cx cy). Also what is seen first: its colour and its normal (for the denoiser), its distance */
void glow_image(int W, int H, const float *cam, float f, float cx, float cy, int spp, int depth, int threads, uint32_t sd, float *out, float *alb, float *nrm, float *dep) {
  V E = v3(cam[0], cam[1], cam[2]), R = v3(cam[3], cam[4], cam[5]), D = v3(cam[6], cam[7], cam[8]), F = v3(cam[9], cam[10], cam[11]);
  #pragma omp parallel for schedule(dynamic, 4) num_threads(threads)
  for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
    int i = y * W + x; Rng r = seed(i, sd + 5); V sum = { 0, 0, 0 }, as = { 0, 0, 0 }, ns = { 0, 0, 0 }; float z = 0;
    for (int s = 0; s < spp; s++) {
      V d = norm(add(F, add(mul(R, (x + rnd(&r) - cx) / f), mul(D, (y + rnd(&r) - cy) / f)))), o = E, T = v3(1, 1, 1);
      for (int k = 0; k < 4; k++) {
        Hit h = trace(o, d, 1e6f); if (!h.hit) { V l = had(T, skyAt(d)); sum = add(sum, l); if (!k) as = add(as, v3(1, 1, 1)); if (!k) z += 1e4f; break; }
        int fl = S.mflag[h.m]; V n = h.ng; if (!k) { as = add(as, h.alb); ns = add(ns, n); z += h.t; }
        sum = add(sum, had(T, v3(S.emi[3 * h.m], S.emi[3 * h.m + 1], S.emi[3 * h.m + 2])));
        if (fl & MIRROR) { float c = -dot(d, n), F0 = S.par[4 * h.m + 1], fr = F0 + (1 - F0) * powf(1 - fmaxf(0, c), 5); if (rnd(&r) < fr) { d = sub(d, mul(n, 2 * dot(d, n))); float ro = S.par[4 * h.m + 2]; if (ro > 0) { V q = cosdir(d, rnd(&r) * ro * ro, rnd(&r)); if (dot(q, n) > 0) d = q; } o = add(h.p, mul(n, S.near_)); continue; } }
        T = had(T, h.alb); if (fl & THIN) { if (rnd(&r) < S.par[4 * h.m]) n = mul(n, -1); }
        V l = had(T, around(h.p, n, rnd(&r), rnd(&r), depth, &r, NULL, NULL)); float mx = maxc(l); if (mx > 30) l = mul(l, 30 / mx); if (mx == mx) sum = add(sum, l); break;
      }
    }
    float q = 1.f / spp; out[3 * i] = sum.x * q; out[3 * i + 1] = sum.y * q; out[3 * i + 2] = sum.z * q; alb[3 * i] = as.x * q; alb[3 * i + 1] = as.y * q; alb[3 * i + 2] = as.z * q; nrm[3 * i] = ns.x * q; nrm[3 * i + 1] = ns.y * q; nrm[3 * i + 2] = ns.z * q; dep[i] = z * q;
  }
}
