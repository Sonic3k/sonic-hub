"""python3 eyefront.py <world> : how far a camera opens in the yard before the block, hour by hour, and that written into what the page reads (fifth-<hour>.glow: `eye`, `box`), without tracing the fifth floor's light again (bake_out.py: eyes)"""
import sys, numpy as np, bake_out as BO, refit as RF
from bake_out import *
FRONT = [('front', (10.4, -13.8, -13.8, 18.5, 40, 5.75), (14.6, -11.9, -2.5))]
def main(dst, hs=('chieu', 'sang', 'toi')):
    K_ = {n: f() for n, f in SETS.items() if n not in ALONE}; Ms = {n: k.done() for n, k in K_.items()}; m = Ms['home']; pl = Place(m, M, '/home/claude/vb/make/tex', 512, 256, .3, None)
    for h in hs:
        q = light.hour(h, True); L = sum((lampsof(x, LAMPS[h]) for x in Ms.values()), []); pl.scene(q['sun'], q['sky'], L, (), 0, others=[x for n, x in Ms.items() if n != 'home']); e = {n: [min(2.6 if EXPO[h] > 40 else 1.7, v) for v in q_] for n, q_ in eyes(pl.sc, EXPO[h], FRONT).items()}; print(h, e, flush=True)
        f = f'{dst}/fifth-{h}.glow'; H, b = RF.load(f); H['eye'] = {**H.get('eye', {}), **e}; H['box'] = {**H.get('box', {}), **{n: [round(float(x), 2) for x in b_] for n, b_, _ in FRONT}}; RF.save(f, H, b); print(' written', f, len(H['eye']))
if __name__ == '__main__': main(sys.argv[1])
