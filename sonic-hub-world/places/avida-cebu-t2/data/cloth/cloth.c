/* A small cloth simulation for the studio's sheets, pillows, curtains and shirts (cloth.py drives it): particles held
   together by threads (distance constraints, solved one after the other over many small steps: XPBD), gravity, air in a
   pillow, contact and friction with what is there (boxes with round edges, the floor, wires, a grid of distances) and
   with the cloth itself (no two particles nearer than its thickness, so that folds lie on folds).
   gcc -O3 -march=native -ffast-math -shared -fPIC -o cloth.so cloth.c -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#ifdef __SSE__
#include <xmmintrin.h>
#endif

typedef struct {
  int n, ne, nbag, na, ncap, nbox, gx, gy, gz, nl;        /* particles, threads, bags of air, holds, wires, boxes, the grid; nl: neighbours found */
  float *x, *p, *v, *w;                                   /* now, before, speed (3n each), 1/mass */
  int *e; float *el, *ea, *ec;                            /* threads: two ends, length, give when pulled, give when pressed (m/N-like) */
  int *t; int *bag; float *bagV;                          /* triangles; a bag's first and last; its room, its push, the most it pushes, (its room now) */
  int *a; float *at, *ak;                                 /* holds: particle, where to (3), how hard along each axis (3; 0: free) */
  float *cap;                                             /* wires: ax ay az bx by bz r */
  float *box;                                             /* boxes: x0 y0 z0 x1 y1 z1 r (their edges' roundness) */
  float *grid; float go[3], gh;                           /* distances to what is there: origin, spacing */
  float floorY, g, damp, mu, muS, thick, skin;            /* the floor, gravity, air's drag, friction, friction on itself, the cloth's thickness against itself, against things */
  float *rest;                                            /* the cloth laid flat (3n): particles that are neighbours there do not push each other; z: which cloth */
  float near;                                             /* …within this distance on it */
  int *nb, *nbs; int cap_nb; float moved; int inited;     /* neighbour list */
  int *cell, *next; int hn;
  float *xb;                                              /* where all were when the list was made */
} Sim;

static inline float len3(float a, float b, float c) { return sqrtf(a * a + b * b + c * c); }

/** which particles are near which: sorted into cells one `reach` wide, each looked up against its own cell and half the ones round it */
static void neighbours(Sim *s, float reach) {
  const float inv = 1.0f / reach, *x = s->x; const int n = s->n, H = s->hn; int *cell = s->cell, *order = s->next, k = 0; static int *key = 0, cap = 0;
  if (cap < n) { key = (int *)realloc(key, sizeof(int) * 4 * n); cap = n; }
  memcpy(s->xb, x, sizeof(float) * 3 * n);
  memset(cell, 0, sizeof(int) * (H + 1));
#define HASH(a, b, c) ((int)(((((unsigned)(a) * 73856093u) ^ ((unsigned)(b) * 19349663u) ^ ((unsigned)(c) * 83492791u))) % (unsigned)H))
  for (int i = 0; i < n; i++) { const int a = (int)floorf(x[3 * i] * inv), b = (int)floorf(x[3 * i + 1] * inv), c = (int)floorf(x[3 * i + 2] * inv), h = HASH(a, b, c); key[4 * i] = a; key[4 * i + 1] = b; key[4 * i + 2] = c; key[4 * i + 3] = h; cell[h]++; }
  int sum = 0; for (int h = 0; h < H; h++) { sum += cell[h]; cell[h] = sum; } cell[H] = sum;
  for (int i = n - 1; i >= 0; i--) order[--cell[key[4 * i + 3]]] = i;
  const float r2 = reach * reach, n2 = s->near * s->near, *rest = s->rest;
  for (int i = 0; i < n; i++) {
    s->nbs[i] = k; const int a = key[4 * i], b = key[4 * i + 1], c = key[4 * i + 2]; const float X = x[3 * i], Y = x[3 * i + 1], Z = x[3 * i + 2], zi = rest[3 * i + 2];
    for (int da = -1; da <= 1; da++) for (int db = -1; db <= 1; db++) for (int dc = -1; dc <= 1; dc++) {
      const int h = HASH(a + da, b + db, c + dc), end = cell[h + 1];
      for (int m = cell[h]; m < end; m++) {
        const int j = order[m]; if (j <= i || key[4 * j] != a + da || key[4 * j + 1] != b + db || key[4 * j + 2] != c + dc) continue;
        const float dx = X - x[3 * j], dy = Y - x[3 * j + 1], dz = Z - x[3 * j + 2]; if (dx * dx + dy * dy + dz * dz > r2) continue;
        const float zj = rest[3 * j + 2];
        if (zi == zj) { const float ru = rest[3 * i] - rest[3 * j], rv = rest[3 * i + 1] - rest[3 * j + 1]; if (ru * ru + rv * rv < n2) continue; } else if ((int)zi == (int)zj) continue;     /* (the two faces of one pillow: 10.0 and 10.5) */
        if (k < s->cap_nb) s->nb[k++] = j;
      }
    }
  }
  s->nbs[n] = k; s->nl = k; s->moved += 1;
}

static inline void touch(Sim *s, int i, float nx, float ny, float nz, float pen, float mu) {
  float *x = s->x + 3 * i, *p = s->p + 3 * i; x[0] += nx * pen; x[1] += ny * pen; x[2] += nz * pen;
  float dx = x[0] - p[0], dy = x[1] - p[1], dz = x[2] - p[2], dn = dx * nx + dy * ny + dz * nz; dx -= dn * nx; dy -= dn * ny; dz -= dn * nz;
  const float d = len3(dx, dy, dz); if (d < 1e-9f) return; const float k = mu * pen >= d ? 1.0f : mu * pen / d; x[0] -= dx * k; x[1] -= dy * k; x[2] -= dz * k;
}

static float gridAt(const Sim *s, float x, float y, float z, float *g) {
  const float fx = (x - s->go[0]) / s->gh, fy = (y - s->go[1]) / s->gh, fz = (z - s->go[2]) / s->gh;
  const int i = (int)floorf(fx), j = (int)floorf(fy), k = (int)floorf(fz);
  if (i < 0 || j < 0 || k < 0 || i >= s->gx - 1 || j >= s->gy - 1 || k >= s->gz - 1) return 1e3f;
  const float a = fx - i, b = fy - j, c = fz - k; const float *G = s->grid; const int ys = s->gx, zs = s->gx * s->gy, o = i + j * ys + k * zs;
  const float c000 = G[o], c100 = G[o + 1], c010 = G[o + ys], c110 = G[o + ys + 1], c001 = G[o + zs], c101 = G[o + zs + 1], c011 = G[o + ys + zs], c111 = G[o + ys + zs + 1];
  const float x00 = c000 + (c100 - c000) * a, x10 = c010 + (c110 - c010) * a, x01 = c001 + (c101 - c001) * a, x11 = c011 + (c111 - c011) * a;
  if (g) {
    g[0] = ((c100 - c000) * (1 - b) + (c110 - c010) * b) * (1 - c) + ((c101 - c001) * (1 - b) + (c111 - c011) * b) * c;
    g[1] = (x10 - x00) * (1 - c) + (x11 - x01) * c; g[2] = (x01 + (x11 - x01) * b) - (x00 + (x10 - x00) * b);
    const float L = len3(g[0], g[1], g[2]) + 1e-9f; g[0] /= L; g[1] /= L; g[2] /= L;
  }
  return (x00 + (x10 - x00) * b) * (1 - c) + (x01 + (x11 - x01) * b) * c;
}

void steps(Sim *s, int count, float dt) {
#ifdef __SSE__
  _mm_setcsr(_mm_getcsr() | 0x8040);                      /* numbers too small to matter are nought: they are slow */
#endif
  const int n = s->n; float *x = s->x, *p = s->p, *v = s->v, *w = s->w; const float idt2 = 1.0f / (dt * dt), margin = s->thick * 0.9f, vmax = 0.3f * s->thick / dt;
  for (int q = 0; q < count; q++) {
    /* the air in a pillow pushes each triangle of its wall outwards, the harder the less room it has */
    for (int m = 0; m < s->nbag; m++) {
      const int k0 = s->bag[2 * m], k1 = s->bag[2 * m + 1]; float V = 0;
      for (int k = k0; k < k1; k++) { const float *a = x + 3 * s->t[3 * k], *b = x + 3 * s->t[3 * k + 1], *c = x + 3 * s->t[3 * k + 2]; V += a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2]) + a[2] * (b[0] * c[1] - b[1] * c[0]); }
      V /= 6; s->bagV[4 * m + 3] = V; const float pr = fminf(s->bagV[4 * m + 2], s->bagV[4 * m + 1] * fmaxf(0, s->bagV[4 * m] / fmaxf(V, 1e-5f) - 1)); if (pr <= 0) continue;
      for (int k = k0; k < k1; k++) {
        const int a = s->t[3 * k], b = s->t[3 * k + 1], c = s->t[3 * k + 2]; const float ux = x[3 * b] - x[3 * a], uy = x[3 * b + 1] - x[3 * a + 1], uz = x[3 * b + 2] - x[3 * a + 2], vx = x[3 * c] - x[3 * a], vy = x[3 * c + 1] - x[3 * a + 1], vz = x[3 * c + 2] - x[3 * a + 2];
        const float f = pr * dt / 6.0f, nx = (uy * vz - uz * vy) * f, ny = (uz * vx - ux * vz) * f, nz = (ux * vy - uy * vx) * f;
        for (int q2 = 0; q2 < 3; q2++) { const int i = s->t[3 * k + q2]; v[3 * i] += nx * w[i]; v[3 * i + 1] += ny * w[i]; v[3 * i + 2] += nz * w[i]; }
      }
    }
    const float dk = 1.0f - s->damp * dt; 
    for (int i = 0; i < n; i++) {
      p[3 * i] = x[3 * i]; p[3 * i + 1] = x[3 * i + 1]; p[3 * i + 2] = x[3 * i + 2]; if (w[i] == 0) continue;
      v[3 * i + 1] += s->g * dt; float a = v[3 * i] * dk, b = v[3 * i + 1] * dk, c = v[3 * i + 2] * dk; const float L = len3(a, b, c); if (L > vmax) { const float k = vmax / L; a *= k; b *= k; c *= k; }
      x[3 * i] += a * dt; x[3 * i + 1] += b * dt; x[3 * i + 2] += c * dt;
    }
    /* the list of who is near whom is made again when somebody has gone half the margin */
    { float far = 0; const float *xb = s->xb; if (s->inited) for (int i = 0; i < n; i++) { const float a = x[3 * i] - xb[3 * i], b = x[3 * i + 1] - xb[3 * i + 1], c = x[3 * i + 2] - xb[3 * i + 2], d = a * a + b * b + c * c; far = far > d ? far : d; }
      if (!s->inited || far > margin * margin * 0.25f) { neighbours(s, s->thick + margin); s->inited = 1; } }
    /* threads */
    for (int k = 0; k < s->ne; k++) {
      const int i = s->e[2 * k], j = s->e[2 * k + 1]; const float wi = w[i], wj = w[j], W = wi + wj; if (W == 0) continue;
      const float dx = x[3 * i] - x[3 * j], dy = x[3 * i + 1] - x[3 * j + 1], dz = x[3 * i + 2] - x[3 * j + 2], L = len3(dx, dy, dz) + 1e-9f, C = L - s->el[k];
      const float al = (C > 0 ? s->ea[k] : s->ec[k]); if (al < 0) continue; const float f = -C / (W + al * idt2) / L;
      x[3 * i] += dx * f * wi; x[3 * i + 1] += dy * f * wi; x[3 * i + 2] += dz * f * wi; x[3 * j] -= dx * f * wj; x[3 * j + 1] -= dy * f * wj; x[3 * j + 2] -= dz * f * wj;
    }
    /* holds */
    for (int k = 0; k < s->na; k++) { const int i = s->a[k]; for (int m = 0; m < 3; m++) { const float h = s->ak[3 * k + m]; if (h > 0) x[3 * i + m] += (s->at[3 * k + m] - x[3 * i + m]) * h; } }
    /* itself */
    const float th = s->thick, th2 = th * th, soft = 2.5f * dt;   /* (pushed apart no faster than this many m/s: nothing pops) */
    for (int i = 0; i < n; i++) for (int k = s->nbs[i]; k < s->nbs[i + 1]; k++) {
      const int j = s->nb[k]; const float dx = x[3 * i] - x[3 * j], dy = x[3 * i + 1] - x[3 * j + 1], dz = x[3 * i + 2] - x[3 * j + 2], d2 = dx * dx + dy * dy + dz * dz;
      if (d2 >= th2 || d2 < 1e-12f) continue; const float W = w[i] + w[j]; if (W == 0) continue; const float L = sqrtf(d2), f = fminf((th - L) * 0.5f, soft) / L / W, a = f * w[i], b = f * w[j];
      x[3 * i] += dx * a; x[3 * i + 1] += dy * a; x[3 * i + 2] += dz * a; x[3 * j] -= dx * b; x[3 * j + 1] -= dy * b; x[3 * j + 2] -= dz * b;
      /* rubbing */
      const float nx = dx / L, ny = dy / L, nz = dz / L; float rx = (x[3 * i] - p[3 * i]) - (x[3 * j] - p[3 * j]), ry = (x[3 * i + 1] - p[3 * i + 1]) - (x[3 * j + 1] - p[3 * j + 1]), rz = (x[3 * i + 2] - p[3 * i + 2]) - (x[3 * j + 2] - p[3 * j + 2]);
      const float rn = rx * nx + ry * ny + rz * nz; rx -= rn * nx; ry -= rn * ny; rz -= rn * nz; const float R = len3(rx, ry, rz); if (R < 1e-9f) continue; const float lim = s->muS * (th - L) + 1e-7f, fr = (R < lim ? 1.0f : lim / R) / W;
      x[3 * i] -= rx * fr * w[i]; x[3 * i + 1] -= ry * fr * w[i]; x[3 * i + 2] -= rz * fr * w[i]; x[3 * j] += rx * fr * w[j]; x[3 * j + 1] += ry * fr * w[j]; x[3 * j + 2] += rz * fr * w[j];
    }
    /* what is there */
    for (int i = 0; i < n; i++) {
      if (w[i] == 0) continue; float *X = x + 3 * i; const float sk = s->skin;
      if (X[1] < s->floorY + sk) touch(s, i, 0, 1, 0, s->floorY + sk - X[1], s->mu);
      for (int k = 0; k < s->nbox; k++) {
        const float *B = s->box + 7 * k, r = B[6], hx = (B[3] - B[0]) / 2 - r, hy = (B[4] - B[1]) / 2 - r, hz = (B[5] - B[2]) / 2 - r, cx = (B[0] + B[3]) / 2, cy = (B[1] + B[4]) / 2, cz = (B[2] + B[5]) / 2;
        const float qx = X[0] - cx, qy = X[1] - cy, qz = X[2] - cz, ax = fabsf(qx) - hx, ay = fabsf(qy) - hy, az = fabsf(qz) - hz;
        if (ax > r + sk || ay > r + sk || az > r + sk) continue; const float mx = fmaxf(ax, 0), my = fmaxf(ay, 0), mz = fmaxf(az, 0), L = len3(mx, my, mz); float nx = 0, ny = 0, nz = 0, d;
        if (L > 1e-9f) { d = L - r; nx = copysignf(mx / L, qx); ny = copysignf(my / L, qy); nz = copysignf(mz / L, qz); } else { d = fmaxf(ax, fmaxf(ay, az)) - r; if (d == ay - r) ny = copysignf(1, qy); else if (d == ax - r) nx = copysignf(1, qx); else nz = copysignf(1, qz); }
        if (d < sk) touch(s, i, nx, ny, nz, sk - d, s->mu);
      }
      for (int k = 0; k < s->ncap; k++) {
        const float *K = s->cap + 7 * k, bx = K[3] - K[0], by = K[4] - K[1], bz = K[5] - K[2], ax = X[0] - K[0], ay = X[1] - K[1], az = X[2] - K[2]; float t = (ax * bx + ay * by + az * bz) / (bx * bx + by * by + bz * bz + 1e-12f); t = fminf(1, fmaxf(0, t));
        const float dx = ax - bx * t, dy = ay - by * t, dz = az - bz * t, L = len3(dx, dy, dz) + 1e-9f, r = K[6] + sk; if (L < r) touch(s, i, dx / L, dy / L, dz / L, r - L, s->mu);
      }
      if (s->grid) { float g[3]; const float d = gridAt(s, X[0], X[1], X[2], g); if (d < sk) touch(s, i, g[0], g[1], g[2], fminf(sk - d, 4.0f * dt), s->mu); }
    }
    for (int i = 0; i < 3 * n; i++) v[i] = (x[i] - p[i]) / dt;
  }
}
