"""which triangles are small things (a wheel's spoke, a stool, a packet): they are written down apart, and the page leaves them out from afar"""
import numpy as np; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
PLAIN = ('mt', 'pl', 'gl', 'me', 'cl', 'pa', 'steelm', 'rubber')
def zone(c, m):
    """small things in a plain colour: all in one material, so that they are one mesh"""
    z = zone1(c, m, False); base = np.array([q.split('#')[0] for q in m['mats']]); p = np.isin(base, PLAIN)[m['M']]; z = z * p; m['mats'] = list(m['mats']) + ([] if 'mt' in m['mats'] else ['mt']); mt = m['mats'].index('mt'); m['M'] = m['M'].copy(); m['M'][z > 0] = mt; print(f'  small things: {z.mean():.0%} of {len(z)} triangles'); return z
def zone1(c, m, say=True):
    T, P = m['T'], m['P']; n = len(P); e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]]]); _, lab = connected_components(coo_matrix((np.ones(len(e), np.int8), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False); k = lab.max() + 1; lo = np.full((k, 3), 1e9); hi = np.full((k, 3), -1e9)
    for a in range(3): np.minimum.at(lo[:, a], lab, P[:, a]); np.maximum.at(hi[:, a], lab, P[:, a])
    d = np.sort(hi - lo, 1); small = (d[:, 2] < .62) | ((d[:, 2] < 1.7) & (d[:, 1] < .08)); keep = np.array([q.split('#')[0] in ('leaves', 'bangla', 'bark', 'barkw', 'frond', 'rfrond', 'fanleaf', 'fan', 'grass', 'streetl') for q in m['mats']])[m['M']]; z = (small[lab[T[:, 0]]] & ~keep).astype(int); say and print(f'  small things: {z.mean():.0%} of {len(T)} triangles'); return z
zone1.names = ['', 'd']; zone.names = ['', 'd']
