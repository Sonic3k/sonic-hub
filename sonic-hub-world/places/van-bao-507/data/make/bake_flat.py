"""python3 bake_flat.py <year> <hours> <spp> <out folder> [page width]: the flat's shapes and its light, as files for the page"""
import sys, light, block32 as B; from flatall import *; from zones import *; from glowpack import *; import mats; M = mats.M
y, hs, spp, out = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]), sys.argv[4]; W = int(sys.argv[5]) if len(sys.argv) > 5 else 4096
os.makedirs(out, exist_ok=True); t = time.time(); OTH = [B.outside_all(int(y)).done(), B.fifth().done(), B.lower().done()]; k = flat(y); m = k.done(); pl = Place(m, M, '/home/claude/vb/make/tex', W, 2048, 1, Zoner(M)); base = f'{out}/flat-{y}'
fans = [n for n in m['nodes']]; pl.shapes(base + '.glow', heads(), dict())
json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'/home/claude/vb/out/solids-{y}.json', 'w'))
GLOW = dict(sang={}, chieu=dict(tube=5, tubeb=5, tubeg=5, tubep=3, screen=1.1, led=3), toi=dict(tube=6, tubeb=6, tubeg=6, tubep=6, tubek=6, bulb=5, ceiling=1.6, down=5, screen=1.2, led=3, altar=3))
for h in hs:
    q = light.hour(h); pl.scene(q['sun'], q['sky'], sum((lampsof(x, LAMPS[h]) for x in (m, *OTH)), []), portals(), .6, others=OTH); im, V = pl.light(spp, max(32, spp // 2), 7); np.savez(f'/home/claude/vb/out/light-{y}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri); g = EXPO[h]; ap = apertures(pl.sc, g); print(h, ap, flush=True); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap))
print('all', round(time.time() - t), 's')
