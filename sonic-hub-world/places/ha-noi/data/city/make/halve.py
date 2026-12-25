"""python3 halve.py folder : takes the street before the estate out of the set `far` and makes a set of its own of it, `pho`: he sets out on the fifth floor's gallery, on the other side of the block, from where nothing of
Vạn Bảo shows, and need not wait for it. The last step, after refit.py and seam.py (run a second time on the same folder it finds nothing left to take). Folder: where the site takes the sets from (far.glow, far-<hour>.glow).
The numbers stay the very ones they were, so that the halves meet without a gap; the light of both lies on one page, far-<hour>.webp (engine/glow.js: `page`)."""
import sys, os, numpy as np; H_ = '/home/claude/hn/'; sys.path[:0] = [H_ + 'repo/sonic-hub-world/places/van-bao-507/data/make']
import refit as RF
EDGE = 14.; HOURS = ('sang', 'chieu', 'toi'); KIND = dict(p=(np.uint16, 3), n=(np.int8, 4), u=(np.uint16, 2), l=(np.uint16, 2), k=(np.uint8, 3), w=(np.uint8, 1))
def side(h, b, C, pick):
    """the triangles for which pick(middles, mesh) holds, as a set: its head, its numbers, and the light on its corners hour by hour"""
    B, ms, V, at, mats = bytearray(), [], 0, {k: [] for k in C}, []
    for q in h['meshes']:
        I = RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(np.int64); I = I[pick(RF.points(b, q)[I].mean(1), q)] if len(I) else I
        if not len(I): continue
        u = np.unique(I); new = np.zeros(q['nv'], np.int64); new[u] = np.arange(len(u)); n = dict(q, nv=len(u), v0=V); V += len(u)
        for k, (T, c) in KIND.items():
            if q.get(k) is None: continue
            a = RF.arr(b, q, k, T, c)[u]; B.extend(b'\0' * (-len(B) % 4)); n[k] = len(B); B.extend(RF.steps(a) if k in (q.get('z') or '') else a.tobytes())
        RF.reindex(B, n, new[I], np.uint32 if len(u) > 65535 else np.uint16)
        for k in C: at[k].append(C[k][q['v0'] + u])
        if q['mat'] not in mats: mats.append(q['mat'])
        n['mat'] = mats.index(q['mat']); ms.append(n)
    return dict(h, meshes=ms, mats=[h['mats'][i] for i in mats], nv=V), B, {k: np.concatenate(v) if v else np.zeros((0, 3), np.uint8) for k, v in at.items()}
SOUTH = (6., 50., 73.)                                                                              # (x0, x1, z1: that stretch of the street is the city's now, read off the pictures: ../drawn/van-bao.txt)
def south(d):
    """what the set `pho` still had of the houses south of the estate's own ground is taken out of it, piece by piece: what hangs together goes or stays whole. It ends with the blue shop on the west side and the tall
    house across from it: python3 halve.py folder south"""
    from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import connected_components
    h, b = RF.load(d + '/pho.glow'); H = {k: RF.load(f'{d}/pho-{k}.glow') for k in HOURS}; C = {k: RF.dec(H[k][1], h['nv']) for k in HOURS}; n = sum(q['ni'] for q in h['meshes']) // 3
    def stays(m, q):
        I = RF.arr(b, q, 'i', np.uint32 if q['nv'] > 65535 else np.uint16, 1, q['ni']).reshape(-1, 3).astype(np.int64); P = RF.points(b, q); u, v = np.unique(np.round(P * 50).astype(np.int64), axis=0, return_inverse=True); J = v.ravel()[I]
        c = connected_components(csr_matrix((np.ones(2 * len(J)), (np.r_[J[:, 0], J[:, 1]], np.r_[J[:, 1], J[:, 2]])), (len(u), len(u))), False)[1][J[:, 0]]; k = c.max() + 1; lo, hi = np.full((k, 3), 1e9), np.full((k, 3), -1e9)
        for a in range(3): np.minimum.at(lo, c, P[I[:, a]]); np.maximum.at(hi, c, P[I[:, a]])
        o = (lo + hi) / 2; long_ = hi[:, 2] - lo[:, 2] > 40; gone = ~long_ & (o[:, 0] > SOUTH[0]) & (o[:, 0] < SOUTH[1]) & (o[:, 2] < SOUTH[2]) & (o[:, 2] > np.where(o[:, 0] > 27, 50.6, 51.9)); return ~gone[c]
    e, E, ce = side(h, b, C, stays); RF.save(f'{d}/pho.glow', e, E); print('pho', n, '->', sum(q['ni'] for q in e['meshes']) // 3, 'triangles,', os.path.getsize(f'{d}/pho.glow') // 1000, 'kB')
    for k in HOURS: RF.save(f'{d}/pho-{k}.glow', H[k][0], RF.enc(ce[k])); print('  ', k, os.path.getsize(f'{d}/pho-{k}.glow') // 1000, 'kB')
def main(d):
    h, b = RF.load(d + '/far.glow'); hs = [k for k in HOURS if os.path.exists(f'{d}/far-{k}.glow')]; H = {k: RF.load(f'{d}/far-{k}.glow') for k in hs}; hs = [k for k in hs if len(H[k][1]) >= 3 * h['nv']]; C = {k: RF.dec(H[k][1], h['nv']) for k in hs}
    east = lambda m, q: (m[:, 0] > EDGE) & (q['node'] < 0)
    a, A, ca = side(h, b, C, lambda m, q: ~east(m, q)); e, E, ce = side(h, b, C, east)
    if not e['meshes']: return print('nothing of the street is left in `far`')
    e.update(nodes=[], page='far')
    for n, (g, G, c) in dict(far=(a, A, ca), pho=(e, E, ce)).items():
        RF.save(f'{d}/{n}.glow', g, G); print(n, sum(q['ni'] for q in g['meshes']) // 3, 'triangles,', g['nv'], 'corners,', os.path.getsize(f'{d}/{n}.glow') // 1000, 'kB')
        for k in hs: t = H[k][0]; RF.save(f'{d}/{n}-{k}.glow', t if n == 'far' else {q: v for q, v in t.items() if q not in ('eye', 'box', 'white')}, RF.enc(c[k])); print('  ', k, os.path.getsize(f'{d}/{n}-{k}.glow') // 1000, 'kB')
if __name__ == '__main__': (south if sys.argv[2:] == ['south'] else main)(sys.argv[1])
