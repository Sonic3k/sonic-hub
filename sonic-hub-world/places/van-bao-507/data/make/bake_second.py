"""python3 bake_second.py <year> <hours> <spp> <out folder> [--shapes] [--first=<spp>]: the flat's light in two looks. The first (--first: made here; without it the one that bake_flat.py left in
out/light-<year>-<hour>.npz) follows whole paths; the second gathers what the first wrote down and looks at its bright spots on purpose (glow.c: glow_second)"""
import sys, light, block32 as B; from flatall import *; from zones import *; from glowpack import *; import mats; M = mats.M
from bake_flat_glow import GLOW
y, hs, spp, out = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]), sys.argv[4]; t = time.time(); OTH = [B.outside_all(int(y)).done(), B.fifth().done(), B.lower().done()]; m = flat(y).done(); pl = Place(m, M, '/home/claude/vb/make/tex', 4096, 2048, 1, Zoner(M)); base = f'{out}/flat-{y}'; os.makedirs(out, exist_ok=True)
first = next((int(a[8:]) for a in sys.argv if a[:8] == '--first='), 0)
if '--shapes' in sys.argv: pl.shapes(base + '.glow', heads(), dict())
json.dump([[round(float(v), 3) for v in b] for b in m['solids']], open(f'/home/claude/vb/out/solids-{y}.json', 'w'))
for h in hs:
    q = light.hour(h); pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMPS[h]) for x in (m, *OTH)), []), portals(), .6, others=OTH); 
    if first: im, V = pl.light(first, max(24, first), 7)
    else: z = np.load(f'/home/claude/vb/out/light-{y}-{h}.npz'); pl.tri = z['tri']; im, V = z['im'].astype(np.float32), z['V']
    im, V = pl.again(im, V, spp, max(48, spp // 2)); np.savez(f'/home/claude/vb/out/light2-{y}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri)
    g = EXPO[h]; ap = apertures(pl.sc, g); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap)); print(y, h, round(time.time() - t), 's', flush=True)
