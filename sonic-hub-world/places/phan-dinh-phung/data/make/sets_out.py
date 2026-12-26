"""The school as it is seen from the streets round it (places/ha-noi/buildings/truong-phan-dinh-phung): the same shapes, without what is thin, small or indoors, their light written coarser. In four sets, as inside: oa what always stood · ob until 2008 · oc the building site · od the new houses"""
from kit import *; import nhaa as A, nhab as B, yard as Y, around as O, sets
class Far(Kit):
    def __init__(g, seed=5, drop=(), least=.42, k=.5, thin=.075): super().__init__(seed=seed); g.few = False; g.drop = set(drop) | {'pl', 'gl', 'me', 'cl', 'net', 'railc', 'railp', 'bulbg', 'tubek', 'tubeb', 'streetl', 'pane', 'glass', 'dry', 'flower', 'blade', 'spokes', 'wire', 'courtl', 'desk', 'skirt', 'blacks'}; g.least, g.k_, g.thin = least, k, thin
    def add(g, P, N, U, T, mat, L=None, lm=None, flip=False):
        b = mat.split('#')[0]; Q = np.asarray(P, float).reshape(-1, 3); e = np.sort(np.ptp(Q, axis=0) * np.cbrt(abs(np.linalg.det(g.X[-1][:3, :3]))))
        if b in g.drop or e[2] < g.least or (e[1] < g.thin): return
        lm = g.lm if lm is None else lm; super().add(P, N, U, T, mat, L, max(1.2, lm * g.k_) if lm and lm > 0 else lm, flip)
    def tube(g, path, r, mat, n=8, lm=0, closed=False, caps=True):
        if np.max(r) < g.thin: return
        super().tube(path[::2] + ([path[-1]] if len(path) % 2 == 0 else []) if g.few and len(path) > 4 and np.ndim(r) == 0 else path, r, mat, min(n, 5 if g.few else 6), lm, closed, caps)
    def cyl(g, p, q, r, mat, r1=None, n=12, caps=True, lm=0):
        if max(r, r1 or 0) < g.thin: return
        super().cyl(p, q, r, mat, r1, min(n, 7), caps, lm)
    def lamp(g, *a, **k): pass
    def _edge(g, *a): pass                                               # (a bevel of a few millimetres)
def oa():
    k = Far(5, ('mt', 'terrazzo', 'stept', 'kerb', 'dlouv'), least=.6); A.front(k); A.roof(k); A.back(k); A.ends(k); A.arcade(k); A.corridor(k, A.L2, False); A.corridor(k, A.L3, False); Y.ground(k); Y.stage(k); O.next_school(k); B.villa(k)
    t = Far(9, thin=.13); t.few = True; Y.trees(t, Y.TREES, .32); Y.trees(t, Y.SOUTH, .26); return k, t
def ob(): k = Far(11, ('mt', 'white')); B.row(k); B.gate(k); B.canopy(k); B.B(k); B.westwall(k); B.Cold(k); B.southwall(k); B.southwest(k); B.college(k); B.streetwall(k, 'old'); return (k,)
def oc(): k = Far(11, ('mt', 'white')); B.row(k); B.gate(k); B.canopy(k); B.B(k); B.westwall(k); B.southwall(k, tiles=False, rubble=False); B.southwest(k); B.hoarding(k); B.college(k, 'south'); B.streetwall(k, 'old'); return (k,)
def od(): k = Far(14, ('mt', 'white')); B.B(k, True); B.Cnew(k); B.hall(k); B.bikeshed(k); B.gate(k, True); B.pavilion(k); B.extension(k); B.westwall(k, spans=((-14.6, 43.3), (49.1, 50.4), (57.2, 58))); B.streetwall(k, 'new'); return (k,)
def whole(ks):
    """two kits in one file: the trees' shapes behind the houses'"""
    a = ks[0]
    for b in ks[1:]:
        nv, nc = a.nv, len(a.charts); re = [a.mat(n) for n in b.mats]
        a.P += b.P; a.N += b.N; a.U += b.U; a.L += b.L; a.K += b.K; a.C += [np.where(c >= 0, c + nc, c) for c in b.C]; a.T += [t + nv for t in b.T]; a.M += [np.array(re)[m] for m in b.M]; a.tags += b.tags; a.charts += b.charts; a.solids += b.solids; a.nv += b.nv
        for q in ('D', 'W', 'S'):
            if hasattr(a, q) and isinstance(getattr(a, q), list): setattr(a, q, getattr(a, q) + getattr(b, q))
    return a
sets.ALL.update(oa=lambda: whole(oa()), ob=lambda: whole(ob()), oc=lambda: whole(oc()), od=lambda: whole(od()))
sets.WITH.update(oa=('ob',), ob=('oa',), oc=('oa',), od=('oa',))
if __name__ == '__main__':
    for n in ('oa', 'ob', 'oc', 'od'):
        m = sets.ALL[n]().done(); mt = np.array([q.split('#')[0] for q in m['mats']])[m['M']]; u, c = np.unique(mt, return_counts=True); o = np.argsort(-c); print(n, len(m['T']), 'tris', len(m['P']), 'corners', len(m['charts']), 'charts', [(str(u[i]), int(c[i])) for i in o[:12]], flush=True)
