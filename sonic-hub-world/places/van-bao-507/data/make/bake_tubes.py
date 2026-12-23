"""python3 bake_tubes.py <years,…> <spp> <out folder>: the afternoon with its tubes as strong as such tubes are. A first bake had given them a seventh of it (physics: a 36 watt tube sends out some 2500 lumen, 200 candela
a metre; beside a sun of 5000 lux on the wall outside; the film: walls white from the tube, not from the sky). Their missing light is followed by itself and laid over what the day gave (out/light2-<year>-chieu.npz)"""
import sys, light, block32 as B; from flatall import *; from zones import *; from glowpack import *; import mats; M = mats.M
from bake_flat_glow import GLOW
WAS = dict(tube=.5, tubeb=.9, tubeg=.9); NOW = LAMPS['chieu']; MORE = {k: NOW[k] - T_ * v for k, v in WAS.items()}      # (what out/light2-… was made with, and what flatall.py has now)
if __name__ == '__main__':
    ys, spp, out = sys.argv[1].split(','), int(sys.argv[2]), sys.argv[3]; h = 'chieu'; q = light.hour(h); g = EXPO[h]
    for y in ys:
        t = time.time(); OTH = [B.outside_all(int(y)).done(), B.fifth().done(), B.lower().done()]; m = flat(y).done(); pl = Place(m, M, '/home/claude/vb/make/tex', 4096, 2048, 1, Zoner(M)); L = lambda p: sum((lampsof(x, p) for x in (m, *OTH)), [])
        pl.scene(None, np.zeros_like(np.asarray(q['sky'])), L(MORE), (), 0, others=OTH); im, V = pl.light(16, 32, 7); im, V = pl.again(im, V, spp, max(40, spp // 2)); z = np.load(f'/home/claude/vb/out/light2-{y}-{h}.npz'); assert z['im'].shape == im.shape and z['V'].shape == V.shape and (z['tri'] == pl.tri).all(), 'not the same sheet'
        np.savez(f'/home/claude/vb/out/tubes-{y}.npz', im=im.astype(np.float16), V=V.astype(np.float32)); im = im + z['im'].astype(np.float32); V = V + z['V']; np.savez(f'/home/claude/vb/out/light3-{y}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri)
        pl.scene(q['sun'], q['sky'], L(NOW), portals(), .5, others=OTH); ap = apertures(pl.sc, g); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); os.makedirs(out, exist_ok=True); pl.write(f'{out}/flat-{y}', h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap)); print(y, h, round(time.time() - t), 's', ap['living'], ap['big'], flush=True)
