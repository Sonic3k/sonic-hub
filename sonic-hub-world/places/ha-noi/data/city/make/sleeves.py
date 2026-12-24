"""python3 sleeves.py [folder] : in winter nobody goes about in short sleeves. Every limb was drawn by itself (st_people.py, bikes.py), so a bare forearm or shin is a long thin piece
of the paint 'skin': here they are found and marked in the finished files, street-kit.bin (kind 15 a forearm, 14 a shin) and traffic.bin (bits 10 and 11 of what a corner is: 1 the rider's
forearm, 2 that of who sits behind, 3 a shin), and street.js and traffic.js clothe them on cold days. After st_kit.py and bikes.py; done twice it changes nothing.
folder: where the four files are (default: the place's own world/city)"""
import sys, os, gzip, json, struct, numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
D = (sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../world/city')).rstrip('/') + '/'
def pieces(P, own, edges):
    """which corners hang together: by the faces they share, or because they are at one place (own: whose they are, their paint)"""
    n = len(P); at = np.unique(np.column_stack([np.round(P * 1000).astype(int), own]), axis=0, return_inverse=True)[1].reshape(-1); e = np.concatenate([*edges, np.column_stack([np.arange(n), n + at])])
    return connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (2 * n, 2 * n)), directed=False)[1][:n]
def limbs(P, on, part):
    """the long pieces, straight or bent once, among the corners `on` (a hand and a neck are short): (their corners, how thick, the highest, how far forward)"""
    for p in np.unique(part[on]):
        i = np.flatnonzero(on & (part == p)); Q = P[i] - P[i].mean(0)
        if len(i) < 6: continue
        a = np.linalg.svd(Q, full_matrices=False)[2]; w = np.ptp(Q @ a.T, axis=0)
        if w[0] > .17 and w[2] < .145: yield i, w[2], P[i, 1].max(), P[i, 0].max()
def load(f): b = gzip.decompress(open(D + f, 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; return bytearray(b), 8 + n, json.loads(b[8:8 + n])['at']
def save(f, b): open(D + f, 'wb').write(gzip.compress(bytes(b), 9, mtime=0))
def people():
    b, o, at = load('street-kit.bin'); M = json.load(open(D + 'street.json'))
    def row(k):
        a, n, c, wide, step = at[k]; out = np.empty((n, c), np.int64)
        for q in range(c): p = o + a + q * n * (2 if wide else 1); u = np.frombuffer(b, np.uint8, n, p).astype(np.int64); u = u | np.frombuffer(b, np.uint8, n, p + n).astype(np.int64) << 8 if wide else u; out[:, q] = np.cumsum((u >> 1) ^ -(u & 1)) & 65535 if step else u
        return out
    P = row('pos').astype(np.uint16).astype(np.int16) / 1000.; K = row('kind')[:, 0].copy(); I = row('idx')[:, 0]; k0 = np.where((K & 15) > 13, (K & ~15) | 3, K); K = k0.copy(); said = {}
    for name, s in M['shapes'].items():
        for v0, nv, i0, solid, cut in s['at']:
            T = I[i0:i0 + solid + cut].reshape(-1, 3); k = k0[v0:v0 + nv]
            if not len(T) or not ((k & 15) == 3).any(): continue
            for i, thick, hi, _ in limbs(P[v0:v0 + nv], (k & 15) == 3, pieces(P[v0:v0 + nv], k, [T[:, :2], T[:, 1:]])):
                if thick > .09 and hi > .8: continue                                              # (a face)
                shin = thick > .09; K[v0 + i] = (k[i] & ~15) | (14 if shin else 15); said.setdefault(name, []).append('shin' if shin else 'arm')
    a, n = at['kind'][:2]; b[o + a:o + a + n] = K.astype(np.uint8).tobytes(); save('street-kit.bin', b); return said
def riders():
    b, o, at = load('traffic.bin'); M = json.load(open(D + 'traffic.json')); nv, nq = M['corners'], M['quads']; w = o + at['pos'][0]; X = np.frombuffer(b, np.int16, 4 * nv, w).reshape(4, nv).copy(); F = np.frombuffer(b, np.uint16, 4 * nq, o + at['quad'][0]).reshape(4, nq).T.astype(np.int64)
    X[3] &= 1023; P = X[:3].T / 1000.; own = np.zeros(nv, int); said = {}
    for i, l in enumerate(M['looks']):
        for q, (a, n) in enumerate(l['at']): own[np.unique(F[a * 16:(a + n) * 16])] = 4 * i + q + 1
    part = pieces(P, own * 16 + (X[3] & 15), [F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]]])
    for i, _, hi, x in limbs(P, (X[3] & 15) == 8, part):
        if hi > 1.32: continue                                                                      # (a neck)
        c = 3 if hi < .8 else 1 if x > 0 else 2; X[3, i] |= c << 10; said.setdefault(M['looks'][(own[i[0]] - 1) // 4]['n'], []).append(('', 'arm', "arm behind", 'shin')[c])
    b[w:w + 8 * nv] = X.tobytes(); save('traffic.bin', b); return said
if __name__ == '__main__':
    for f in (people, riders): print(f.__name__, {k: {x: v.count(x) for x in dict.fromkeys(v)} for k, v in f().items()})
    print({f: os.path.getsize(D + f) for f in ('street-kit.bin', 'traffic.bin')})
