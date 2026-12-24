"""python3 bake_house.py out phase,phase… hours [spp] : a set of rooms for each phase (<phase>.glow: shapes; <phase>-<hour>.glow/.webp: light), in two looks as places/van-bao-507/data/make/bake_second.py"""
import sys, time; from house_make import *; import light; from glowpack import *; from glow import look; from look_house import LAMPS
light.NORTH = 5.
# rooms as the page knows them: name, x0, y0, z0, x1, y1, z1, eye
Z = [('loi-vao', -1.95, -.2, -9.8, -.8, 3, -3.1, (-1.36, 1.45, -6.2)), ('san', -2.0, -.2, -3.1, 2.0, 9.6, -.1, (0, 1.5, -1.7)), ('truoc', -1.8, -.1, -.1, 1.8, 3.4, 3.85, (0, 1.4, 2.0)), ('sau', -1.8, -.1, 3.85, 1.8, 3.4, 8.3, (0, 1.4, 6.0)), ('thang', -1.8, -.1, 8.3, 1.8, 6.5, 10.4, (-1.1, 1.5, 9.3)), ('bep', -1.8, -.1, 10.4, 1.8, 3.2, 14.4, (-.2, 1.45, 12.4)), ('gac-truoc', -1.8, 3.4, -.1, 1.8, 6.5, 4.55, (0, 4.9, 2.2)), ('gac-sau', -1.8, 3.4, 4.55, 1.8, 6.5, 8.3, (0, 4.9, 6.4))]
class Zoner:
    names = [''] + [z[0] for z in Z]
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, y0, z0, x1, y1, z1, e) in enumerate(Z): o[(c[:, 0] >= x0) & (c[:, 0] < x1) & (c[:, 1] >= y0) & (c[:, 1] < y1) & (c[:, 2] >= z0) & (c[:, 2] < z1) & (o == 0)] = i + 1
        dull = np.array([M[n].get('rough', .6) > .45 and not M[n].get('metal') for n in m['mats']]); o[dull[m['M']]] = 0; o[m['D'] >= 0] = 0; return o
heads = lambda: [dict(id=n, eye=list(e), lo=[x0, max(y0, 0.) if y0 < 1 else UP, z0], hi=[x1, min(y1, H if y0 < 1 and n not in ('san', 'thang') else y1), z1]) for n, x0, y0, z0, x1, y1, z1, e in Z]
def apertures(sc, base):
    o = {}
    for n, *_, e in Z:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
        o[n] = [round(float(np.clip((.17 / (v * base)) ** .72, .22, 7)), 3) for v in q]
    return o
EXPO = dict(sang=22., chieu=34., toi=60.); GLOW = dict(sang=dict(tubeb=5, tubek=5, bulb=4, day=6), chieu=dict(tube=5, tubeb=5, tubek=5, tubeu=5, bulb=4, screen=1.1, day=3), toi=dict(tube=6, tubeb=6, tubek=6, tubeu=6, tubev=5, bulb=5, screen=1.2, day=.05))
if __name__ == '__main__':
    out, ps, hs = sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(','); spp = int(sys.argv[4]) if len(sys.argv) > 4 else 56; os.makedirs(out, exist_ok=True); t = time.time()
    for p in ps:
        m = made(p); pl = Place(m, M, os.environ.get('TEX', '/home/claude/vb/make/tex'), 2048, 1280, 1, Zoner()); pl.shapes(f'{out}/{p}.glow', heads(), dict()); json.dump([[round(float(v), 3) for v in b] for b in m['solids']], open(f'{out}/solids-{p}.json', 'w'))
        for h in hs:
            q = light.hour(h); pl.scene(q['sun'], q['sky'], lampsof(m, LAMPS[h]), portals(), .6); pl.sc.through(); im, V = pl.light(22, 24, 7); im, V = pl.again(im, V, spp, max(48, spp // 2)); g = EXPO[h]; ap = apertures(pl.sc, g); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(f'{out}/{p}', h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=ap)); print(p, h, round(time.time() - t), 's', flush=True)
