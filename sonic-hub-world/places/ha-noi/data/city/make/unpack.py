"""The packed squares (pack.py) read back into numbers, changed, and written again: for mending a few squares by hand without the pictures and tables they were first made from.
    S = blocks(folder, keep) → { (i, j): square }, corners in centimetres;   save(folder, S) writes the files those squares lie in"""
import sys, os, json, gzip, struct, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pack import steps, planes, guess, UNIT
U1 = {'gt': 0, 'hn': 3, 'hk': 3, 'hw': 3, 'hr': 4, 'hy': 4, 'wn': 5, 'wk': 5, 'ww': 5, 'wi': 5, 'fn': 9, 'fk': 9}
zig = lambda v: (v.astype(np.int64) >> 1) ^ -(v.astype(np.int64) & 1)
def rings(d, cn, unit):
    """steps → corners: a ring's first from the last ring's first, the others from the one before"""
    d = zig(d); s = np.r_[0, np.cumsum(cn)].astype(int); out = np.empty_like(d); f = np.zeros(2, int)
    for a, b in zip(s[:-1], s[1:]):
        if b > a: f = f + d[a]; q = d[a:b].copy(); q[0] = f; out[a:b] = np.cumsum(q, 0)
    return out * unit
def read(path):
    r = gzip.decompress(open(path, 'rb').read()); n = struct.unpack('<I', r[4:8])[0]; h = json.loads(r[8:8 + n]); B = np.frombuffer(r, np.uint8, offset=8 + n); N = np.array([s['n'] for s in h['sq']]).reshape(-1, 11).sum(0); at = np.zeros(11, int); out = {}
    raw = lambda k, m: B[h['at'][k]:h['at'][k] + m]
    def wide(k, m, c): o = h['at'][k]; q = B[o:o + 2 * c * m].reshape(2 * c, m).astype(np.uint16); return np.stack([q[2 * i] | q[2 * i + 1] << 8 for i in range(c)], 1)
    A = {k: raw(k, N[c]) for k, c in U1.items()}; A.update(gn=wide('gn', N[1], 1)[:, 0], hh=wide('hh', N[3], 1)[:, 0], gp=wide('gp', N[2], 2), hp=wide('hp', N[4], 2), wp=wide('wp', N[6], 2), fp=wide('fp', N[10], 2), tp=wide('tp', N[7], 2), sp=wide('sp', N[8], 2)); tk = raw('tk', 2 * N[7]).reshape(2, -1); sk = raw('sk', 3 * N[8]).reshape(3, -1)
    for s in h['sq']:
        m = s['n']; sub = lambda k, c: A[k][at[c]:at[c] + m[c]].copy(); t = dict(i=s['i'], j=s['j'], names=s.get('names', []), streets=s.get('streets', [])); [t.__setitem__(k, sub(k, c)) for k, c in U1.items()]; t['gn'], t['hh'] = sub('gn', 1), sub('hh', 3)
        t['gp'] = rings(sub('gp', 2), t['gn'], 5); t['wp'] = rings(sub('wp', 6), t['wn'], 10); t['fp'] = rings(sub('fp', 10), t['fn'], 10); t['tp'] = np.cumsum(zig(sub('tp', 7)), 0) * 10; t['sp'] = np.cumsum(zig(sub('sp', 8)), 0) * 10; t['tk'] = tk[:, at[7]:at[7] + m[7]].T.copy(); t['sk'] = sk[:, at[8]:at[8] + m[8]].T.copy()
        d = zig(sub('hp', 4)); P = []; a = np.zeros(2, int); u = v = np.zeros(2, int); o = 0
        for n in t['hn'].astype(int):
            q = np.zeros((n, 2), int)
            for i in range(n): q[i] = d[o + i] + (a if i == 0 else q[0] + u if i == 1 else q[1] + v if i == 2 else q[0] + q[2] - q[1] if i == 3 else q[i - 1])
            a, u, v = q[1], q[1] - q[0], q[2] - q[1]; o += n; P.append(q * 10)
        t['hp'] = P; at += np.array(m); out[(t['i'], t['j'])] = t
    return out
def write(path, S):
    body, at, sq = bytearray(), {}, []; put = lambda k, x: (at.__setitem__(k, len(body)), body.extend(x)); S = list(S); cat = lambda k: np.concatenate([np.asarray(t[k]) for t in S])
    for k in ('gt', 'hn', 'hk', 'hr', 'hy', 'hw', 'wn', 'wk', 'ww', 'wi', 'fn', 'fk'): put(k, cat(k).astype(np.uint8).tobytes())
    put('gn', planes(cat('gn').astype(np.uint16))); put('hh', planes(cat('hh').astype(np.uint16))); put('hp', planes(np.concatenate([guess([np.round(p / 10).astype(int) for p in t['hp']]) for t in S])))
    for k, c in (('gp', 'gn'), ('wp', 'wn'), ('fp', 'fn')): put(k, planes(np.concatenate([steps(t[k], t[c].astype(int), UNIT[k]) for t in S])))
    for k in ('tp', 'sp'): put(k, planes(np.concatenate([steps(t[k], np.full(len(t[k]), 1), UNIT[k]) for t in S])))
    put('tk', cat('tk').reshape(-1, 2).astype(np.uint8).T.tobytes()); put('sk', cat('sk').reshape(-1, 3).astype(np.uint8).T.tobytes())
    for t in S: sq.append(dict(i=t['i'], j=t['j'], names=t['names'], streets=t['streets'], n=[len(t['gt']), len(t['gn']), len(t['gp']), len(t['hn']), int(sum(len(p) for p in t['hp'])), len(t['wn']), len(t['wp']), len(t['tp']), len(t['sp']), len(t['fn']), len(t['fp'])]))
    j = json.dumps(dict(at=at, sq=sq), separators=(',', ':'), ensure_ascii=False).encode(); r = gzip.compress(b'HNT2' + struct.pack('<I', len(j)) + j + bytes(body), 9, mtime=0); open(path, 'wb').write(r); return len(r)
def files(folder, box):
    """the files whose squares touch (x0, z0, x1, z1), metres"""
    x0, z0, x1, z1 = box; return sorted({f'{folder}/sq/{i // 4}_{j // 4}.bin' for i in range(int(x0 // 200), int(x1 // 200) + 1) for j in range(int(z0 // 200), int(z1 // 200) + 1) if os.path.exists(f'{folder}/sq/{i // 4}_{j // 4}.bin')})
def ground(t):
    """a square's ground: [(sort, whose, rings in the region's metres)]"""
    o, r, p = [], 0, 0
    for k in range(0, len(t['gt']), 2):
        q = []
        for _ in range(t['gt'][k + 1]): n = int(t['gn'][r]); r += 1; q.append(t['gp'][p:p + n] / 100. + [t['i'] * 200, t['j'] * 200]); p += n
        o.append((int(t['gt'][k]) & 15, int(t['gt'][k]) >> 4, q))
    return o
def lay(t, G):
    """the other way: [(sort, whose, rings)] → the square's own numbers"""
    gt, gn, gp = [], [], []
    for ty, own, R in G: gt += [ty | own << 4, len(R)]; [(gn.append(len(q)), gp.append(np.round((np.asarray(q) - [t['i'] * 200, t['j'] * 200]) * 20) * 5)) for q in R]
    t['gt'], t['gn'], t['gp'] = np.array(gt, np.uint8), np.array(gn, np.uint16), np.concatenate(gp).astype(np.int64) if gp else np.zeros((0, 2), np.int64)
if __name__ == '__main__':                                                                       # what is read and written again must be the same bytes
    W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'world', 'city')
    for f in sys.argv[1:]: a = open(f'{W}/sq/{f}.bin', 'rb').read(); S = read(f'{W}/sq/{f}.bin'); write('/tmp/sq.bin', S.values()); b = open('/tmp/sq.bin', 'rb').read(); print(f, len(S), 'squares', len(a), len(b), gzip.decompress(a) == gzip.decompress(b))
