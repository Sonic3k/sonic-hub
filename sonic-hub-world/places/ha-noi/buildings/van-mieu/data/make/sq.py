"""the city's own numbers of a square (engine/city/work.js: unpack), read here: houses, trees, poles, ways"""
import json, gzip, struct, numpy as np, os
B = '/home/claude/sonic-hub/sonic-hub-world/dist/world/ha-noi/city/'
zig = lambda v: (v >> 1) ^ -(v & 1)
def dice(x, z): m = 0xffffffff; return ((((x + 40000) * 73856093) & m) ^ (((z + 40000) * 19349663) & m)) & m
_c = {}
def block(bi, bj):
    if (bi, bj) in _c: return _c[bi, bj]
    f = f'{B}sq/{bi}_{bj}.bin'; out = {}
    if not os.path.exists(f): _c[bi, bj] = out; return out
    b = gzip.open(f).read(); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n]); D = np.frombuffer(b, np.uint8, offset=8 + n); N = [sum(s['n'][k] for s in h['sq']) for k in range(11)]
    def wide(k, m, c): o = h['at'][k]; return np.stack([D[o + 2 * q * m:o + 2 * q * m + m].astype(int) | D[o + (2 * q + 1) * m:o + (2 * q + 1) * m + m].astype(int) << 8 for q in range(c)], 1)
    raw = lambda k, m: D[h['at'][k]:h['at'][k] + m].astype(int); gt, gn, gp = (lambda a, b_, c: (raw('gt', a), wide('gn', b_, 1)[:, 0], wide('gp', c, 2)))(*N[:3]); Ngt, Ngn, Ngp, Nh, Nhp, Nw, Nwp, Nt, Ns, Nf, Nfp = N
    hn, hk, hw, hh, hr, hy, hp = raw('hn', Nh), raw('hk', Nh), raw('hw', Nh), wide('hh', Nh, 1)[:, 0], raw('hr', Nhp), raw('hy', Nhp), wide('hp', Nhp, 2); wn, wk, ww, wi, wp = raw('wn', Nw), raw('wk', Nw), raw('ww', Nw), raw('wi', Nw), wide('wp', Nwp, 2); tk, tp = raw('tk', Nt * 2), wide('tp', Nt, 2); sk, sp = raw('sk', Ns * 3), wide('sp', Ns, 2); at = [0] * 11
    for s in h['sq']:
        nn = s['n']; o = at[:]; t = dict(i=s['i'], j=s['j'], names=s.get('names'), streets=s.get('streets'), houses=[]); p = o[4]; ax = az = ux = uz = vx = vz = 0
        for k in range(o[3], o[3] + nn[3]):
            m = hn[k]; X, Z = [], []
            for i in range(m):
                dx, dz = zig(int(hp[p + i, 0])), zig(int(hp[p + i, 1]))
                if i == 0: X.append(ax + dx); Z.append(az + dz)
                elif i == 1: X.append(X[0] + ux + dx); Z.append(Z[0] + uz + dz)
                elif i == 2: X.append(X[1] + vx + dx); Z.append(Z[1] + vz + dz)
                elif i == 3: X.append(X[0] + X[2] - X[1] + dx); Z.append(Z[0] + Z[2] - Z[1] + dz)
                else: X.append(X[-1] + dx); Z.append(Z[-1] + dz)
            t['houses'].append(dict(ring=[(s['i'] * 200 + a / 10, s['j'] * 200 + b_ / 10) for a, b_ in zip(X, Z)], kind=int(hk[k]), way=int(hw[k]), h=int(hh[k]) / 10, hr=hr[p:p + m].tolist(), hy=hy[p:p + m].tolist(), hs=dice(X[0], Z[0]) >> 16, n=k - o[3])); ax, az, ux, uz, vx, vz = X[1], Z[1], X[1] - X[0], Z[1] - Z[0], X[2] - X[1], Z[2] - Z[1]; p += m
        x = z = 0; t['trees'] = []
        for i in range(nn[7]): x += zig(int(tp[o[7] + i, 0])); z += zig(int(tp[o[7] + i, 1])); t['trees'].append((s['i'] * 200 + x / 10, s['j'] * 200 + z / 10, int(tk[o[7] + i]), int(tk[Nt + o[7] + i])))
        x = z = 0; t['poles'] = []                                          # (kind 0 a pole with a bulb, 1 a tall lamp; the way its arm points)
        for i in range(nn[8]): x += zig(int(sp[o[8] + i, 0])); z += zig(int(sp[o[8] + i, 1])); t['poles'].append((s['i'] * 200 + x / 10, s['j'] * 200 + z / 10, int(sk[o[8] + i]), int(sk[Ns + o[8] + i]) / 255 * 2 * np.pi))
        t['ways'] = []; q = o[6]; fx = fz = 0
        for r in range(o[5], o[5] + nn[5]):
            P = []; x = z = 0
            for i in range(wn[r]):
                u, v = zig(int(wp[q, 0])), zig(int(wp[q, 1])); q += 1
                if i: x += u; z += v
                else: fx += u; fz += v; x, z = fx, fz
                P.append((s['i'] * 200 + x / 10, s['j'] * 200 + z / 10))
            t['ways'].append(dict(kind=int(wk[r]), wide=int(ww[r]), name=int(wi[r]), pts=P))
        t['ground'] = []; q = o[2]; r = o[1]; fx = fz = 0                   # what lies on the ground: (sort, its own pavement or 0, rings in metres), as work.js draws it
        for k in range(o[0], o[0] + nn[0], 2):
            R = []
            for _ in range(gt[k + 1]):
                P = []; x = z = 0
                for i in range(gn[r]):
                    u, v = zig(int(gp[q, 0])), zig(int(gp[q, 1])); q += 1
                    if i: x += u; z += v
                    else: fx += u; fz += v; x, z = fx, fz
                    P.append((s['i'] * 200 + x * .05, s['j'] * 200 + z * .05))
                R.append(P); r += 1
            t['ground'].append((int(gt[k]) & 15, int(gt[k]) >> 4, R))
        out[s['i'], s['j']] = t; at = [a + b_ for a, b_ in zip(at, nn)]
    _c[bi, bj] = out; return out
def square(i, j): return block(i // 4, j // 4).get((i, j))
def houses(x0, z0, x1, z1):
    o = []
    for i in range(int(x0 // 200), int(x1 // 200) + 1):
        for j in range(int(z0 // 200), int(z1 // 200) + 1):
            t = square(i, j)
            if t:
                for h in t['houses']: c = np.mean(h['ring'], 0); (o.append(dict(h, sq=(i, j), names=t['names'])) if x0 < c[0] < x1 and z0 < c[1] < z1 else None)
    return o
if __name__ == '__main__':
    H = houses(1800, -700, 2300, 100); print(len(H), H[0]); t = square(10, -2); print(t['names'], t['streets'][:3] if t['streets'] else None, len(t['trees']), [(w['kind'], w['wide'], w['name']) for w in t['ways']][:12])
    from collections import Counter; print(Counter(h['kind'] for h in H), np.percentile([h['h'] for h in H], [5, 25, 50, 75, 95]))
