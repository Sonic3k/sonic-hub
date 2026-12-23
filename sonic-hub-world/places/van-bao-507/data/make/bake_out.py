"""python3 bake_out.py <set> <hours> <spp> <out> [page width] [--shapes]: one set of the estate (far, fifth, lower, home), lit among all the others"""
import sys, light, grime; from flatall import LAMPS, EXPO; from glowpack import *; import block32 as B, mats, plants
from zones import Z as _; M = mats.M
SETS = dict(far=lambda: B.outside_all(2013), fifth=B.fifth, lower=B.lower, home=B.home); FLAG = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']
# what the film's camera made of the evening's blue: it balanced its white to the shade out of doors (qsee.py against frames, view by view)
WB = dict(far=(1.17, .975, .82), home=(1.17, .975, .82), fifth=(1.07, .99, .93), lower=(1.10, .985, .89)); wb = lambda n, h: np.array(WB[n] if h != 'toi' else (1., 1., 1.), np.float32)
GLOW = dict(sang={}, chieu={}, toi=dict(bulbg=6, street=8, panes=1.1, led=3)); W0 = dict(far=2048, fifth=2048, lower=2048, home=1024); SC = dict(far=2.3, fifth=1.7, lower=1.25, home=1.1)
# where a camera's eye settles out of doors: name, box (x0, y0, z0, x1, y1, z1), the spot it is judged from
EYES = []
for n in (5, 4, 3, 2, 1):
    y = -3.2 * (5 - n); a = y - .3 if n > 1 else y - .75
    EYES += [(f'north{n}', (1.8, a, -15.3, 9.3, y + 2.9, -13.2), (4.2, y + 1.5, -14.2)), (f'gallery{n}', (-.35, a, -13.5, 1.8, y + 2.9, 0), (.8, y + 1.5, -6.)), (f'hall{n}', (-3.6, a, -13.5, -.35, y + 2.9, -8.8), (-1.6, y + 1.5, -11.2))] + ([(f'landing{n}', (-3.95, y - 1.82, -8.8, -.35, y + 2.9 if n == 5 else y + 1.38, -2.7), (-1.9, y - .12, -3.8))] if n > 1 else [])
EYES += [('yard', (-24, -13.8, -16, -.3, 40, 14.5), (-6.6, -11.9, 1.5)), ('lane', (-.3, -13.8, 5, 18.6, 40, 13.5), (6, -11.9, 8.2)), ('lane49', (28.6, -13.8, 14.4, 38, 40, 24.4), (31, -11.9, 18.5)), ('streetn', (18.6, -13.8, -70, 30, 40, -11), (22.7, -11.9, -20.5)), ('streets', (18.6, -13.8, 13, 30, 40, 70), (23.6, -11.9, 20.)), ('street', (18.6, -13.8, -70, 30, 40, 70), (22.8, -11.9, 1.)), ('sky', (-400, 4, -400, 400, 400, 400), (-8, 14, -4))]
DIRT = dict(far=1., home=.45, lower=.55, fifth=.25); LEDGES = (2.95, -.2, -3.4, -6.6, -9.8)
def eyes(sc, base):
    """how far a camera would open toward each wind: by the middle of what it sees, and never so far that the bright side of the street goes white"""
    o = {}
    for n, b, e in EYES:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, dep = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] - .1, e[2] - np.cos(a))), 60, 96, 64, None, 32, 5); l = np.maximum(im @ [.3, .59, .11], 1e-5) * base; near = np.asarray(dep) < 200; m = near if near.mean() > .15 else np.ones(l.shape, bool); v = np.exp(np.log(l[m]).mean() * .7 + np.log(np.percentile(l[m], 80)) * .3); a1 = (.17 / v) ** .78; a2 = (1.9 if n[:6] == 'street' or n == 'lane49' else 1.) * .82 / np.percentile(l[m], 94); q.append(float((a1 ** -3 + a2 ** -3) ** (-1 / 3)))
        o[n] = [round(float(np.clip(v, .05, (2.6 if base > 40 else 1.7) if n in ('yard', 'lane', 'lane49', 'street', 'streetn', 'streets') else 4)), 3) for v in q]
    return o
def main():
    name, hs, spp, out = A[0], A[1].split(','), int(A[2]), A[3]; W = int(A[4]) if len(A) > 4 else W0[name]; t = time.time(); os.makedirs(out, exist_ok=True); K_ = {n: f() for n, f in SETS.items()}; Ms = {n: k.done() for n, k in K_.items()}; m = Ms[name]; pl = Place(m, M, '/home/claude/vb/make/tex', W, 4096, SC[name], None); base = f'{out}/{name}'; pl.shapes(base + '.glow'); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'/home/claude/vb/out/solids-{name}.json', 'w'))
    if '--shapes' in FLAG: return
    for h in hs:
        q = light.hour(h); L = sum((lampsof(x, LAMPS[h]) for x in Ms.values()), []); pl.scene(q['sun'], q['sky'], L, (), 0, others=[x for n, x in Ms.items() if n != name]); im, V = pl.light(spp, max(24, 48 if spp > 30 else spp // 2), 6); (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ledges=LEDGES, strength=DIRT[name]); print('  weathered', round(float(ok), 3)); np.savez(f'/home/claude/vb/out/light-{name}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri); g = EXPO[h]; e = eyes(pl.sc, g) if name == 'fifth' else {}
        g = g * wb(name, h); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=e, box={n: [round(float(x), 2) for x in b_] for n, b_, _e in EYES}) if e else None); print(name, h, round(time.time() - t), 's', e, flush=True)
if __name__ == '__main__': main()
