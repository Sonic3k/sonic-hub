"""The rooms as the page knows them: where a thing takes its reflections from, and how a camera standing there opens up."""
from flat import *
from glow import look
H = D.H
Z = [  # name, x0, z0, x1, z1, eye
 ('living', -.22, 0, 6.35, 2.95, (3.0, 1.45, 1.75)), ('parents', 5.56, 0, 10.4, 2.95, (8.6, 1.45, 2.2)), ('kitchen', 1.6, 2.93, 4.28, 6.3, (3.2, 1.45, 3.7)), ('wet', -.2, 2.93, 1.62, 6.3, (1.1, 1.45, 3.9)), ('corner', 4.28, 2.93, 6.5, 6.3, (5.45, 1.45, 4.4)), ('big', 6.5, 2.93, 11.6, 6.3, (8.9, 1.45, 4.5)),
 ('loggia', 1.5, 6.2, 5.3, 7.6, (3.0, 1.5, 6.95)), ('west', -1.4, -.1, -.1, 3.0, (-.6, 1.5, 1.5)), ('cage', 10.3, -.1, 11.9, 2.95, (10.95, 1.5, 1.2))]
class Zoner:
    names = [''] + [z[0] for z in Z]
    def __init__(s, mats): s.m = mats
    def __call__(s, c, m):
        o = np.zeros(len(c), int)
        for i, (n, x0, z0, x1, z1, e) in enumerate(Z): o[(c[:, 0] >= x0) & (c[:, 0] < x1) & (c[:, 2] >= z0) & (c[:, 2] < z1) & (o == 0)] = i + 1
        dull = np.array([s.m[n].get('rough', .6) > .45 and not s.m[n].get('metal') for n in m['mats']]); o[dull[m['M']]] = 0; o[m['D'] >= 0] = 0; return o
def heads(): return [dict(id=n, eye=list(e), lo=[x0, 0., z0], hi=[x1, H, z1]) for n, x0, z0, x1, z1, e in Z]
def apertures(sc, base):
    """how bright each room looks from its middle toward the four winds (the page opens the camera's eye by it)"""
    o = {}
    for n, x0, z0, x1, z1, e in Z:
        q = []
        for h in (0, 90, 180, 270):
            a = np.radians(h); im, _, _, _ = sc.image(np.array(e), look(e, (e[0] + np.sin(a), e[1] - .12, e[2] - np.cos(a))), 60, 96, 64, None, 40, 6); l = np.maximum(im @ [.3, .59, .11], 1e-5); q.append(float(np.exp(np.log(l).mean() * .7 + np.log(np.percentile(l, 80)) * .3)))
        o[n] = [round(float(np.clip((.17 / (v * base)) ** .72, .22, 7)), 3) for v in q]
    return o
