"""python3 bake_out.py <set> <hours> <spp> <out> [page width] [--shapes]: one set of the estate (far, fifth, lower, home) or of the way to the block behind it (ngo), lit among the others"""
import sys, light, grime; from flatall import LAMPS, EXPO; from glowpack import *; import block32 as B, mats, plants, ngo as N
from zones import Z as _; M = mats.M
SETS = dict(far=lambda: B.outside_all(2013), fifth=B.fifth, lower=B.lower, home=B.home, ngo=N.ngo); WITH = dict(ngo=('ngo', 'far')); ALONE = ('ngo',)      # (the alley's houses stand in `far` as plain bodies, for whoever looks from the estate: lit there without the drawn ones round them)
FLAG = [a for a in sys.argv[1:] if a[:2] == '--']; A = [a for a in sys.argv[1:] if a[:2] != '--']
# what the film's camera made of the evening's blue: it balanced its white to the shade out of doors (qsee.py against frames, view by view)
WB = dict(far=(1.17, .975, .82), home=(1.17, .975, .82), fifth=(1.07, .99, .93), lower=(1.10, .985, .89), ngo=(1.17, .975, .82)); wb = lambda n, h: np.array((1., 1., 1.) if h in ('toi', 'chieu') else WB[n], np.float32)      # (the evening's light has its warmth from light.west; the page balances the rest: places/ha-noi/place.js)
GLOW = dict(sang={}, chieu={}, toi=dict(bulbg=6, street=8, panes=1.1, led=3)); W0 = dict(ngo=2048, far=2048, fifth=2048, lower=2048, home=1024); SC = dict(ngo=2.3, far=2.3, fifth=1.7, lower=1.25, home=1.1)
# where a camera's eye settles out of doors: name, box (x0, y0, z0, x1, y1, z1), the spot it is judged from
EYES = []; M2_ = -1.95                                                           # (the two flights of the stair have eyes of their own, looked up before the hall's and the landing's)
for n in (5, 4, 3, 2, 1):
    y = -3.2 * (5 - n); a = y - .3 if n > 1 else y - .75
    if n > 1: EYES += [(f'down{n}', (M2_, y - 2.35, -9.95, -.35, y + .45, -5.7), (-1.2, y - .75, -7.7), -.30), (f'head{n}', (M2_, y - .35, -5.7, -.35, y + .45, -4.7), (-1.2, y + .12, -5.2), -.42), (f'up{n}', (-3.85, y + .05, -10.3, M2_, y + 1.8, -6.4), (-3., y + .85, -8.2))]
    EYES += [(f'north{n}', (1.8, a, -15.3, 9.3, y + 2.9, -13.2), (4.2, y + 1.5, -14.2)), (f'gallery{n}', (-.35, a, -13.5 if n in (5, 1) else -15.4, 1.8, y + 2.9, 0), (.8, y + 1.5, -6.)), (f'hall{n}', (-3.6 if n != 3 else -5., a, -13.5 if n in (5, 1) else -15.4, -.35, y + 2.9, -8.8), (-1.6, y + 1.5, -11.2))] + ([(f'landing{n}', (-3.95, y - 1.82, -8.8, -.35, y + 2.9 if n == 5 else y + 1.38, -2.7), (-1.9, y - .12, -3.8))] if n > 1 else [])
EYES += [('yard', (-24, -13.8, -16, -.3, 40, 14.5), (-6.6, -11.9, 1.5)), ('lane', (-.3, -13.8, 5, 18.6, 40, 13.5), (6, -11.9, 8.2)), ('lane49', (28.6, -13.8, 14.4, 38, 40, 24.4), (31, -11.9, 18.5)), ('streetn', (18.6, -13.8, -70, 30, 40, -11), (22.7, -11.9, -20.5)), ('streets', (18.6, -13.8, 13, 30, 40, 70), (23.6, -11.9, 20.)), ('street', (18.6, -13.8, -70, 30, 40, 70), (22.8, -11.9, 1.)), ('sky', (-400, 4, -400, 400, 400, 400), (-8, 14, -4))]
WAY = [('ngach', (-33.4, -13.8, 22, -22.4, 40, 47.2), (-28.4, -11.9, 37.)), ('ngo34a', (-2, -13.8, 36, 23.6, 40, 51), (11., -11.9, 43.3)), ('ngo34b', (-40, -13.8, 43, -2, 40, 62), (-20., -11.9, 50.2)), ('ngo34c', (-76, -13.8, 49, -40, 40, 72), (-58., -11.9, 60.2)), ('ngo260s', (-94, -13.8, 30, -74, 40, 74), (-82.6, -11.9, 46.)), ('ngo260n', (-101, -13.8, 3.2, -80, 40, 30), (-87.6, -11.9, 16.)), ('mouth222', (-106, -13.8, -27, -72, 40, 3.2), (-85., -11.9, -5.)), ('lane222', (-72, -13.8, -27, -21, 40, -1), (-50., -11.9, -10.6))]
DIRT = dict(ngo=1., far=1., home=.45, lower=.55, fifth=.25); LEDGES = (2.95, -.2, -3.4, -6.6, -9.8)
# how much further, or less far, the film's camera had opened than that rule says, toward the four winds (exfit.py, view by view): on the way down a flight it looks at dark steps between lit walls
FILMED = dict(gallery5=(.78, 1, 1, .92), hall5=(1, 1, 1.4, 1), landing5=(1, .8, 1, 1), landing=(1.45, 1, 1, 1), head=(1.8, 1.2, 1, 1.2), down=(1.4, 1, 1.2, 1))
def eyes(sc, base, at=EYES):
    """how far a camera would open toward each wind: by the middle of what it sees, and never so far that the bright side of the street goes white"""
    o = {}
    for n, b, e, *dn in at:
        q = []; dn = dn[0] if dn else -.1                                                                # (how far down one looks there: on the way down a stair, at the steps)
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, dep = sc.image(np.array(e, float), look(e, (e[0] + np.sin(a), e[1] + dn, e[2] - np.cos(a))), 60, 96, 64, None, 32, 5); l = np.maximum(im @ [.3, .59, .11], 1e-5) * base; near = np.asarray(dep) < 200; m = near if near.mean() > .15 else np.ones(l.shape, bool); v = np.exp(np.log(l[m]).mean() * .7 + np.log(np.percentile(l[m], 80)) * .3); a1 = (.17 / v) ** .78; a2 = (1.9 if n[:6] == 'street' or n == 'lane49' else 1.) * .82 / np.percentile(l[m], 94); q.append(float((a1 ** -3 + a2 ** -3) ** (-1 / 3)))
        f = FILMED.get(n) or FILMED.get(n[:-1], (1, 1, 1, 1)); o[n] = [round(float(np.clip(v * f_, .015, (2.6 if base > 40 else 1.7) if n in ('yard', 'lane', 'lane49', 'street', 'streetn', 'streets') or at is WAY else 4)), 3) for v, f_ in zip(q, f)]
    return o
def without(m, *tags): w = ~np.isin(m['tag'].astype(str), tags); return dict(m, **{k: v[w] for k, v in m.items() if isinstance(v, np.ndarray) and len(v) == len(w)})      # (the plain houses that stand for the alley's own when it is not there: ngo.beyond)
def main():
    name, hs, spp, out = A[0], A[1].split(','), int(A[2]), A[3]; W = int(A[4]) if len(A) > 4 else W0[name]; t = time.time(); os.makedirs(out, exist_ok=True); K_ = {n: f() for n, f in SETS.items() if (n in WITH[name] if name in WITH else n not in ALONE)}; Ms = {n: k.done() for n, k in K_.items()}; Ms.update(far=without(Ms['far'], 'beyond')) if name == 'ngo' else None; m = Ms[name]; pl = Place(m, M, '/home/claude/vb/make/tex', W, 4096, SC[name], None); base = f'{out}/{name}'; pl.shapes(base + '.glow'); json.dump([[round(float(v), 3) for v in s] for s in m['solids']], open(f'/home/claude/vb/out/solids-{name}.json', 'w'))
    if '--shapes' in FLAG: return
    for h in hs:
        q = light.hour(h, True); L = sum((lampsof(x, LAMPS[h]) for x in Ms.values()), []); pl.scene(q['sun'], q['sky'], L, (), 0, others=[x for n, x in Ms.items() if n != name]); im, V = pl.light(spp, max(24, 48 if spp > 30 else spp // 2), 6); (r, c), P_, N_, M_, ok = pl.where(); im[r, c] *= grime.factor(P_, N_, M_, m['mats'], ledges=LEDGES, strength=DIRT[name]); print('  weathered', round(float(ok), 3)); np.savez(f'/home/claude/vb/out/light-{name}-{h}.npz', im=im.astype(np.float16), V=V.astype(np.float32), tri=pl.tri); g = EXPO[h]; at = dict(fifth=EYES, ngo=WAY).get(name); e = eyes(pl.sc, g, at) if at else {}
        g = g * wb(name, h); top = min(float(np.percentile((im * g)[pl.tri >= 0].max(1), 99.8)) * 1.3, 90. if h == 'chieu' else 40.); pl.write(base, h, im * g, V * g, scale=top, lamps=GLOW[h], extra=dict(eye=e, box={n: [round(float(x), 2) for x in b_] for n, b_, *_e in at}) if e else None); print(name, h, round(time.time() - t), 's', e, flush=True)
if __name__ == '__main__': main()
