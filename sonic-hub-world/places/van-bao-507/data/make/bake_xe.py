"""python3 bake_xe.py <hours> <spp> <out folder>: what goes by on the street (xe.py), lit where it stands at rest, all of it to one measure: it does not keep the lamp it stood under"""
import sys, light, block32 as B, mats, xe; from flatall import LAMPS, EXPO; from glowpack import *; from bake_out import SETS, wb; M = mats.M
hs, spp, out = sys.argv[1].split(','), int(sys.argv[2]), sys.argv[3]; t = time.time(); m = xe.rides(); OTH = [f().done() for f in SETS.values()]; pl = Place(m, M, '/home/claude/vb/make/tex', 64, 64, 1, None); base = f'{out}/xe'; pl.shapes(base + '.glow')
own = np.zeros(len(m['P']), int); own[m['T'].ravel()] = np.repeat(m['D'], 3); GLOW = dict(sang={}, chieu={}, toi=dict(xe=14, rear=3))
for h in hs:
    q = light.hour(h, True); pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMPS[h]) for x in OTH), []), (), 0, others=OTH); im, V = pl.light(spp, spp, 6); l = V.max(1); mid = [np.median(l[own == i]) for i in range(own.max() + 1)]; print(h, 'each', np.round(mid, 3)); g = EXPO[h] * wb('far', h)
    for i, v in enumerate(mid): V[own == i] *= np.median(mid) / v
    pl.write(base, h, im * g, V * g, scale=min(float(np.percentile((V * g).max(1), 99.8)) * 1.3, 40.), lamps=GLOW[h]); print(h, round(time.time() - t), 's', flush=True)
