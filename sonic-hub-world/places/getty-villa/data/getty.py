"""The long garden of the villa at Malibu as it was on 23/8/2015: all of its shapes."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../south-bay/data/att')]
import numpy as np; from kit import Kit, hexlin; import mats
ALIAS, KEEP, OVER = {}, {'sea', 'redfloor'}, {'beam', 'cofferin', 'white', 'column'}          # (OVER: what the red floors light from under: bake.py calm)
def made(parts=None):
    """parts: names of the pieces (walks house south | ground pool hedges arbour bench bronzes plants small | round), all of them when none is named"""
    import villa, garden
    g = Kit(lm=20); g.step = .6; villa.build(g, parts); garden.build(g, parts)
    if parts is None or 'round' in parts:
        import round_; round_.build(g)
    # the plain colours go together: one stuff a roughness, each thing's own colour laid on its corners (fewer pieces for the page to draw)
    names = list(g.mats)
    for i, name in enumerate(names):
        d = mats.M[name]
        if set(d) <= {'color', 'rough'} and name not in KEEP: to = ('over8' if d['rough'] >= .72 else 'over6') if name in OVER else 'plain8' if d['rough'] >= .72 else 'plain6' if d['rough'] >= .5 else 'plain4'; j = g.mat(to); c = hexlin(d['color']); hit = [(M == i) for M in g.M]; [None for _ in ()]; ALIAS[i] = (j, c)
    for k, M in enumerate(g.M):
        u = int(M[0]) if len(M) else -1
        if u in ALIAS: j, c = ALIAS[u]; g.M[k] = np.full(len(M), j); g.K[k] = g.K[k] * c
    used = sorted({int(M[0]) for M in g.M if len(M)}); back = {o: n for n, o in enumerate(used)}; inv = {v: k for k, v in g.mats.items()}; g.mats = {inv[o]: n for o, n in back.items()}; g.M = [np.full(len(M), back[int(M[0])]) if len(M) else M for M in g.M]; ALIAS.clear()
    return g
