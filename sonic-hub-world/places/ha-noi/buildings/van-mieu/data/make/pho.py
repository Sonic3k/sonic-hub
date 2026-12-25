"""the light of the streets as the city itself reckons it (engine/city/work.js: heights, lighter, lampsOf; city.js: lightOf), so that a pavement goes on over the temple's edge without a step;
and the streets' lamps as lamps for the tracer"""
import json, math, re, numpy as np, sq
from shapely.geometry import Polygon, Point
G, CS = -13.4, 2
HOURS = {m[1]: json.loads(re.sub(r"(\w+):", r'"\1":', re.sub(r", grey: .*\}$", '}', m[2])).replace("'", '"')) for m in re.finditer(r"^  (\w+): (\{.*\}),$", open('/home/claude/sonic-hub/sonic-hub-world/places/ha-noi/hours.js').read(), re.M)}
def lamps(rings, reach=40):
    """[x, height, z, strength] of the lamps that stand within so many metres of the grounds"""
    P = [Polygon(r) for r in rings]; o = []
    for i in range(8, 13):
        for j in range(-5, 2):
            t = sq.square(i, j)
            for x, z, k, a in (t['poles'] if t else []):
                if k > 1 or min(p.distance(Point(x, z)) for p in P) > reach: continue
                o.append([x + math.sin(a) * 2.2, 9.5, z - math.cos(a) * 2.2, 5.] if k == 1 else [x + math.sin(a) * 1.3, 6.2, z - math.cos(a) * 1.3, 1.9])
    return o
def forTracer(rings, r=.25, k=1.25):
    """as the tracer takes them: small spheres that give the ground beneath them what the city gives it"""
    c = np.array(HOURS['toi']['lamp']); return [[0, x, G + y, z, 0, 0, 0, 0, 0, 0, r, 0, *(8.68 * s * c / r ** 2 * k).tolist(), 0] for x, y, z, s in lamps(rings)]
class City:
    """the city's light on level ground in a box, on its own net of four metres"""
    def __init__(s, x0, z0, x1, z1, rings):
        s.X0, s.Z0 = 4 * math.floor(x0 / 4) - 4, 4 * math.floor(z0 / 4) - 4; s.nx, s.nz = int((x1 - s.X0) // 4) + 3, int((z1 - s.Z0) // 4) + 3; s.gx, s.gz = s.X0 - 160, s.Z0 - 160
        w, h = (s.nx * 4 + 320) // CS, (s.nz * 4 + 320) // CS; g = np.zeros((h, w), np.float32); P = [Polygon(r) for r in rings]
        for q in sq.houses(s.gx, s.gz, s.gx + w * CS, s.gz + h * CS):
            r = np.array(q['ring']); c = r.mean(0); n = sum(any(p.contains(Point(*v)) for p in P) for v in [c, *((r + c) / 2)])
            if n >= .4 * (len(r) + 1): continue
            a, b = np.floor((r.min(0) - (s.gx, s.gz)) / CS).astype(int).clip(0), np.ceil((r.max(0) - (s.gx, s.gz)) / CS).astype(int) + 1; xs = s.gx + (np.arange(a[0], min(b[0], w)) + .5) * CS; zs = s.gz + (np.arange(a[1], min(b[1], h)) + .5) * CS; X, Z = np.meshgrid(xs, zs); ins = np.zeros(X.shape, bool)
            for (xa, za), (xb, zb) in zip(r, np.roll(r, 1, 0)): k = (za > Z) != (zb > Z); ins ^= k & (X < xa + (Z - za) / ((zb - za) or 1e-9) * (xb - xa))
            v = g[a[1]:a[1] + len(zs), a[0]:a[0] + len(xs)]; v[ins] = np.maximum(v[ins], q['h'])
        s.g = g; X, Z = np.meshgrid(s.X0 + 4. * np.arange(s.nx), s.Z0 + 4. * np.arange(s.nz)); s.X, s.Z = X, Z; s.under = s.at(X, Z) > 0; o = np.zeros(X.shape)
        for k in range(12):
            a = (k + .5) / 12 * 2 * math.pi; t = np.zeros(X.shape)
            for d in (2.5, 4, 6, 9, 13, 18, 25, 34, 46, 62, 84, 112, 146): t = np.maximum(t, (s.at(X + math.cos(a) * d, Z + math.sin(a) * d) - .1) / d)
            o += 1 - (t / np.sqrt(1 + t * t)) ** 2
        s.sky = o / 12; s.L = lamps(rings, 60); b = np.zeros(X.shape)
        for x, y, z, k in s.L: dy = y - .1; d2 = (x - X) ** 2 + dy ** 2 + (z - Z) ** 2 + 1; d = np.sqrt(d2); b += np.where(d2 <= 800, k * dy / d * np.minimum(3.6, (d / dy) ** 2) * .62 / d2 * (1 - d2 / 800), 0)
        s.lamp = np.minimum(1, b * 14)
    def at(s, x, z):
        c, r = np.floor((x - s.gx) / CS).astype(int), np.floor((z - s.gz) / CS).astype(int); k = (c >= 0) & (r >= 0) & (c < s.g.shape[1]) & (r < s.g.shape[0]); return np.where(k, s.g[r.clip(0, s.g.shape[0] - 1), c.clip(0, s.g.shape[1] - 1)], 0)
    def light(s, hour, P):
        """light over pi in the scale of the pages, on level ground at each point"""
        h = HOURS[hour]; l = np.minimum(1.25, .02 + s.sky * 1.05)[..., None] * np.array(h['up'])
        if 'sun' in h:
            sx, sy, sz = h['sun']['dir']; hl = math.hypot(sx, sz); q = sy / hl; e = np.ones(s.X.shape); d = 2; done = np.zeros(s.X.shape, bool)
            while d < 150: H = s.at(s.X + sx / hl * d, s.Z + sz / hl * d) - (.1 + q * d); k = (H > 0) & ~done; e = np.where(k, np.maximum(0, 1 - H / 1.5), e); done |= e <= 0; d += 2 if d < 30 else 5
            l = l + ((e * sy) + .035 * np.minimum(1, s.sky * 2))[..., None] * np.array(h['sun']['rgb'])
        if 'lamp' in h: l = l + s.lamp[..., None] * np.array(h['lamp'])
        l = l * h['gain']; full = ~s.under
        for _ in range(6):                                                     # under a house: what its neighbours have
            n = np.zeros(l.shape); c = np.zeros(full.shape); p, f = np.pad(l * full[..., None], ((1, 1), (1, 1), (0, 0))), np.pad(full, 1)
            for a in range(3):
                for b in range(3): n += p[a:a + l.shape[0], b:b + l.shape[1]]; c += f[a:a + l.shape[0], b:b + l.shape[1]]
            new = ~full & (c > 0); l[new] = n[new] / c[new][:, None]; full = full | new
        u, v = (P[:, 0] - s.X0) / 4, (P[:, 2] - s.Z0) / 4; i, j = np.floor(u).astype(int).clip(0, s.nx - 2), np.floor(v).astype(int).clip(0, s.nz - 2); a, b = (u - i)[:, None], (v - j)[:, None]
        return l[j, i] * (1 - a) * (1 - b) + l[j, i + 1] * a * (1 - b) + l[j + 1, i] * (1 - a) * b + l[j + 1, i + 1] * a * b
