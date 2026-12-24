"""python3 pack.py in out : the squares tiles.py made, written small: a file for each 4 x 4 of them, every kind of number by itself, corners as the step from the one before (10 cm; the ground 5), low bytes apart from high ones.
What a throw of the dice gives (which face a house has) is not written: the page throws them itself, from where the house stands"""
import sys, os, json, gzip, struct, numpy as np; from scipy.spatial import cKDTree
TYPES = dict(gt='u1', gn='u2', gp='i2', hn='u1', hp='i2', hh='u2', hk='u1', hs='u2', hr='u1', hy='u1', hw='u1', wn='u1', wk='u1', ww='u1', wi='u1', wp='i2', tp='i2', tk='u1', sp='i2', sk='u1', fn='u1', fk='u1', fp='i2')
UNIT = dict(gp=5, hp=10, wp=10, tp=10, sp=10, fp=10)
def read(b):
    r = gzip.decompress(b); n = struct.unpack('<I', r[4:8])[0]; h = json.loads(r[8:8 + n]); at = 8 + n; o = {k: v for k, v in h.items() if k != 'at'}
    for k, t in TYPES.items(): q = h['at'].get(k); T = np.dtype(t); o[k] = np.frombuffer(r, T, q[1], at + q[0]).copy() if q else np.zeros(0, T)
    return o
def walk(src, keep=lambda i, j: True):
    """the squares tiles.py left in a folder, one after another (a file holds a block of them, index.json says where each begins)"""
    for b, L in json.load(open(src + '/index.json'))['blocks'].items():
        if any(keep(i, j) for i, j, *_ in L):
            raw = open(f'{src}/sq/{b}.bin', 'rb').read()
            for i, j, o, n in L:
                if keep(i, j): yield read(raw[o:o + n])
def mend(src, bit):
    """python3 pack.py --mend folder bit : the squares of a run of tiles.py over a smaller box (bit) take the place of those in the folder"""
    idx = json.load(open(src + '/index.json')); new = {}
    for b, L in json.load(open(bit + '/index.json'))['blocks'].items(): raw = open(f'{bit}/sq/{b}.bin', 'rb').read(); new.update({(i, j): raw[o:o + n] for i, j, o, n in L})
    for b, L in idx['blocks'].items():
        if not any((i, j) in new for i, j, *_ in L): continue
        raw = open(f'{src}/sq/{b}.bin', 'rb').read(); q, r = bytearray(), []
        for i, j, o, n in L: c = new.pop((i, j), raw[o:o + n]); r.append([i, j, len(q), len(c)]); q += c
        open(f'{src}/sq/{b}.bin', 'wb').write(q); idx['blocks'][b] = r
    json.dump(idx, open(src + '/index.json', 'w'), separators=(',', ':')); print('mended;', len(new), 'squares had no place')
def morton(x, z):
    x, z = (np.clip(v, -20000, 40000).astype(np.int64) + 20000 >> 5 for v in (x, z)); o = np.zeros(len(x), np.int64)
    for i in range(11): o |= ((x >> i) & 1) << (2 * i) | ((z >> i) & 1) << (2 * i + 1)
    return o
def steps(p, n, unit):
    """corners of rings (n of them each), in units, as steps: a ring's first from the last ring's first, the others from the one before"""
    p = np.round(np.asarray(p, float).reshape(-1, 2) / unit).astype(np.int64); d = p.copy(); d[1:] -= p[:-1]; s = np.r_[0, np.cumsum(n)[:-1]].astype(int) if len(n) else np.zeros(0, int)
    if len(s): d[s] = p[s] - np.r_[[[0, 0]], p[s[:-1]]]
    return d
def planes(d): z = ((d << 1) ^ (d >> 63)).astype(np.uint16) if d.dtype != np.uint16 else d; z = z.reshape(len(z), -1) if z.size else np.zeros((0, 1), np.uint16); return b''.join((z[:, c] >> (8 * k) & 255).astype(np.uint8).tobytes() for c in range(z.shape[1]) for k in (0, 1))
def chain(P):
    """an order in which each house stands beside the one before it, and at which corner of its own it is to begin: from the last one's second corner to the nearest corner still free"""
    n = len(P); left = np.ones(n, bool); X = np.concatenate(P); own = np.repeat(np.arange(n), [len(p) for p in P]); no = np.concatenate([np.arange(len(p)) for p in P]); T = cKDTree(X); o, r = [], []; at = X[np.argmin(X.sum(1))]
    for _ in range(n):
        k = 24
        while True:
            _, i = T.query(at, k=min(k, len(X))); i = np.atleast_1d(i); i = i[left[own[i]]]
            if len(i) or k >= len(X): break
            k *= 8
        i = i[0]; h = own[i]; left[h] = False; o.append(h); r.append(no[i]); m = len(P[h]); at = P[h][(no[i] + 1) % m]
    return o, r
def guess(P):
    """the houses' corners against what the ones before let one expect: the first against the last one's second, the second and the third as the last one's lay, the rest as if the house were square"""
    out = []; a = np.zeros(2, int); u = v = np.zeros(2, int)
    for p in P:
        d = np.empty_like(p); d[0] = p[0] - a; n = len(p)
        if n > 1: d[1] = p[1] - p[0] - u
        if n > 2: d[2] = p[2] - p[1] - v
        for i in range(3, n): d[i] = p[i] - (p[0] + p[2] - p[1] if i == 3 else p[i - 1])
        a = p[1 % n]; u = p[1 % n] - p[0]; v = p[2 % n] - p[1 % n]; out.append(d)
    return np.concatenate(out) if out else np.zeros((0, 2), int)
def tidy(t):
    """a square with its houses in a row, neighbour by neighbour"""
    n = t['hn'].astype(int); s = np.r_[0, np.cumsum(n)].astype(int); hp = np.round(t['hp'].reshape(-1, 2) / 10.).astype(np.int64)
    if len(n):
        P = [hp[s[k]:s[k + 1]] for k in range(len(n))]; o, r = chain(P); ix = np.concatenate([s[k] + (np.arange(n[k]) + q) % n[k] for k, q in zip(o, r)]); t['hd'] = guess([hp[s[k] + (np.arange(n[k]) + q) % n[k]] for k, q in zip(o, r)]); t['hr'], t['hy'] = t['hr'][ix], t['hy'][ix]; t['hy'] = np.where(t['hr'] == 0, 0, t['hy'])
        for k in ('hn', 'hh', 'hk', 'hw'): t[k] = t[k][o] if len(t[k]) else t[k]
    else: t['hd'] = np.zeros((0, 2), int)
    tp = t['tp'].reshape(-1, 2); tk = t['tk'].reshape(-1, 3); o = np.lexsort((morton(tp[:, 0], tp[:, 1]), tk[:, 0])); t['tp'], t['tk'] = tp[o].ravel(), tk[o]; sp = t['sp'].reshape(-1, 2); sk = t['sk'].reshape(-1, 3); o = np.lexsort((morton(sp[:, 0], sp[:, 1]), sk[:, 2], sk[:, 0])); t['sp'], t['sk'] = sp[o].ravel(), sk[o]; return t
def main(src, out):
    os.makedirs(out + '/sq', exist_ok=True); idx = json.load(open(src + '/index.json')); size = 0; kinds = {}; T = 0
    for b, L in idx['blocks'].items():
        raw = open(f'{src}/sq/{b}.bin', 'rb').read(); S = [tidy(read(raw[o:o + n])) for _, _, o, n in L]; body, at, sq = bytearray(), {}, []
        def put(k, x): at[k] = len(body); body.extend(x); kinds[k] = kinds.get(k, 0) + len(gzip.compress(bytes(x), 9))
        cat = lambda k: np.concatenate([t[k] for t in S]) if S else np.zeros(0)
        for k in ('gt', 'hn', 'hk', 'hr', 'hy', 'hw', 'wn', 'wk', 'ww', 'wi', 'fn', 'fk'): put(k, cat(k).astype(np.uint8).tobytes())
        put('gn', planes(cat('gn').astype(np.uint16))); put('hh', planes(np.round(cat('hh') / 10.).astype(np.uint16)))
        put('hp', planes(np.concatenate([t['hd'] for t in S])))
        for k, c in (('gp', 'gn'), ('wp', 'wn'), ('fp', 'fn')): put(k, planes(np.concatenate([steps(t[k], t[c].astype(int), UNIT[k]) for t in S])))
        for k in ('tp', 'sp'): put(k, planes(np.concatenate([steps(t[k], np.full(len(t[k]) // 2, 1), UNIT[k]) for t in S])))
        put('tk', np.concatenate([t['tk'] for t in S])[:, :2].T.tobytes()); put('sk', np.concatenate([t['sk'] for t in S]).T.tobytes())
        for t in S: sq.append(dict(i=t['i'], j=t['j'], names=t.get('names', []), streets=t.get('streets', []), n=[len(t['gt']), len(t['gn']), len(t['gp']) // 2, len(t['hn']), len(t['hp']) // 2, len(t['wn']), len(t['wp']) // 2, len(t['tp']) // 2, len(t['sp']) // 2, len(t['fn']), len(t['fp']) // 2])); T += 1
        j = json.dumps(dict(at=at, sq=sq), separators=(',', ':'), ensure_ascii=False).encode(); r = gzip.compress(b'HNT2' + struct.pack('<I', len(j)) + j + bytes(body), 9, mtime=0); open(f'{out}/sq/{b}.bin', 'wb').write(r); size += len(r)
    json.dump(dict(size=idx['size'], squares=idx['squares'], blocks=sorted(idx['blocks'])), open(out + '/index.json', 'w'), separators=(',', ':')); print(T, 'squares', round(size / 1e6, 2), 'MB', round(size / max(T, 1) / 1e3, 2), 'kB each; was', round(sum(n for L in idx['blocks'].values() for *_, n in L) / 1e6, 2), 'MB'); print({k: round(v / 1e3) for k, v in sorted(kinds.items(), key=lambda q: -q[1])}, 'kB')
if __name__ == '__main__': mend(*sys.argv[2:4]) if sys.argv[1] == '--mend' else main(*sys.argv[1:3])
