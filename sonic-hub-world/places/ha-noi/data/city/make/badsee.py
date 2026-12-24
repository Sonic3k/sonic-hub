"""python3 badsee.py [names] : which shapes of the parts are seen from behind by the light (missing floors, walls that let the light in)"""
import sys; A = sys.argv[1:]; sys.argv = ['x']
import kitbake as K, numpy as np, collections; from glowpack import Place; import io, contextlib
for n in A or [q for q in K.MODS if q[0] != 't']:
    md = K.MODS[n]; k = K.shape(n); k2 = K.Kit(lm=6, seed=3); K.around(k2, md['w'], md['h']); m, m2 = k.done(), k2.done()
    with contextlib.redirect_stdout(io.StringIO()): pl = Place(m, K.M, K.TEX, 256, 1024, 1.0, None); pl.scene(None, K.SKY, [], (), 0, others=[m2])
    im, bad, tri = pl.sc.map(pl.W, pl.H, None, 12, 3, seed=1, many=pl.many); q = tri[(tri >= 0) & (bad >= .35)]; c = collections.Counter(); 
    for t, v in collections.Counter(map(int, q)).items(): P = m['P'][m['T'][t]]; c[(m['mats'][m['M'][t]], tuple(m['N'][m['T'][t][0]].round(1)), round(float(P[:, 2].mean()), 1))] += v
    print('%-10s %5.1f %%' % (n, 100 * len(q) / max(1, (tri >= 0).sum())), [(k_[0], *[float(q) for q in k_[1]], k_[2], v) for k_, v in c.most_common(3)] if len(q) > .12 * (tri >= 0).sum() else '', flush=True)
