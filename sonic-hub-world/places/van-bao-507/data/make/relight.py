"""python3 relight.py <year> <hours>: writes the light files again from what was traced last (out/light-*.npz), after a change of coding or exposure"""
import sys, light, block32 as B; from flatall import *; from zones import *; from glowpack import *; import mats; M = mats.M
y, hs, out = sys.argv[1], sys.argv[2].split(','), '/home/claude/vb/out/world'; OTH = [B.outside_all(int(y)).done(), B.fifth().done(), B.lower().done()]; k = flat(y); m = k.done(); pl = Place(m, M, '/home/claude/vb/make/tex', 4096, 2048, 1, Zoner(M)); src = open('bake_flat.py').read(); GLOW = eval(src[src.index('GLOW = ') + 7:src.index('\nfor h in hs')])
for h in hs:
    z = np.load(f'/home/claude/vb/out/light-{y}-{h}.npz'); im, V, pl.tri = z['im'].astype(np.float32), z['V'], z['tri']; g = EXPO[h]; q = light.hour(h); pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMPS[h]) for x in (m, *OTH)), []), portals(), .6, others=OTH); ap = apertures(pl.sc, g)
    top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(f'{out}/flat-{y}', h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap))
