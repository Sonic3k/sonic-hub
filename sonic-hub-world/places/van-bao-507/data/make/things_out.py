"""what stands out of doors: motorbikes (bare or under their sheets), water tanks on roofs, air conditioners, aerials, lamp post, power pole, wires, pots, street stall"""
from kit import *; import numpy as np; import zlib
def ell(k, c, r, mat, n=14, m=8, lm=0):
    with k.at(*c): 
        t = np.linspace(0, np.pi, m + 1); a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = np.array([[(r[0] * np.sin(q) * np.cos(b), r[1] * np.cos(q), r[2] * np.sin(q) * np.sin(b)) for b in a] for q in t]); N = nrm(P / (np.array(r) ** 2) + 1e-9); k.ring(P, N, mat, lm=0, flip=False)
def wheel(k, x, y, z, r=.29, w=.075, spokes=True):
    a = np.linspace(0, 2 * np.pi, 22, endpoint=False); b = np.linspace(0, 2 * np.pi, 8, endpoint=False); P = np.array([[(x + (r - w / 2 + np.cos(q) * w / 2) * np.cos(p), y + (r - w / 2 + np.cos(q) * w / 2) * np.sin(p), z + np.sin(q) * w / 2) for q in b] for p in np.append(a, a[0] + 2 * np.pi)]); N = np.array([[(np.cos(q) * np.cos(p), np.cos(q) * np.sin(p), np.sin(q)) for q in b] for p in np.append(a, a[0])]); k.ring(P, N, 'mt#17181a', lm=0)
    k.cyl((x, y, z - .05), (x, y, z + .05), .05, 'me#9a9ca0', n=10)
    if spokes:
        for q in np.linspace(0, 2 * np.pi, 9, endpoint=False): k.tube([(x, y, z), (x + (r - w) * np.cos(q), y + (r - w) * np.sin(q), z)], .004, 'me#b0b2b6', n=3, caps=False)
def loft(k, S, mat, n=12):
    """a skin through ellipses across x: (x, y, half height, half width)"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = np.array([[(x, y + h * np.sin(q), w * np.cos(q)) for q in a] for x, y, h, w in S]); d = np.gradient(P, axis=0); e = np.roll(P, -1, 1) - np.roll(P, 1, 1); N = nrm(np.cross(e, d)); c = np.array([[(x, y, 0)] for x, y, h, w in S]); s = np.sign(((P - c) * N).sum(-1).mean()); k.ring(P, N * s, mat, lm=0)
def moto(k, col='#8a1c1c', kind='wave', cover=None, stand=True):
    """1.9 m long along x, its front to the east, on its stand"""
    if cover:
        X = np.linspace(-1.0, 1.0, 17); Z = np.linspace(-1, 1, 11); H = lambda x: .72 + .26 * np.exp(-((x - .52) / .17) ** 2) + .10 * np.exp(-((x + .35) / .5) ** 2) - .25 * np.clip(abs(x) - .8, 0, 1) * 4; G = []
        r = np.random.default_rng(zlib.crc32(str(col).encode()) % 999)
        for x in X: G.append([(x + r.normal(0, .012), max(.05, H(x) * (1 - abs(z) ** 3.4 * .86) + r.normal(0, .012)), z * (.27 + .12 * abs(z) + (.16 if abs(x - .52) < .2 else 0) * (1 - abs(z) * .4)) + r.normal(0, .012)) for z in Z])
        k.net(np.array(G), 'cl' + cover, lm=0, two=False); k.tag = k.tag; wheel(k, .62, .29, 0, spokes=False); wheel(k, -.62, .29, 0, spokes=False); return
    wheel(k, .63, .29, 0); wheel(k, -.60, .29, 0); m = 'gl' + col; blk = 'pl#1b1c1f'
    if kind == 'wave':       # the underbone everybody had
        loft(k, [(.42, .92, .02, .02), (.40, .80, .13, .10), (.36, .62, .17, .13), (.26, .46, .10, .10), (.10, .40, .07, .08), (-.10, .46, .10, .10), (-.35, .62, .10, .11), (-.70, .72, .07, .08), (-.86, .76, .02, .03)], m); loft(k, [(.12, .70, .02, .06), (.0, .75, .045, .11), (-.3, .79, .05, .13), (-.62, .83, .04, .11), (-.72, .84, .01, .04)], blk)
        k.tube([(.63, .29, .05), (.52, .62, .05), (.44, .86, .03)], .022, 'me#8f9196', n=6); k.tube([(.63, .29, -.05), (.52, .62, -.05), (.44, .86, -.03)], .022, 'me#8f9196', n=6); loft(k, [(.40, .57, .02, .04), (.60, .62, .03, .06), (.82, .56, .015, .05)], m)
    else:                    # a scooter
        loft(k, [(.50, 1.0, .02, .03), (.47, .86, .13, .16), (.42, .60, .20, .20), (.36, .36, .10, .17), (.10, .28, .05, .16), (-.12, .34, .10, .16), (-.35, .52, .20, .17), (-.70, .60, .16, .15), (-.88, .66, .04, .06)], m); loft(k, [(.02, .72, .02, .08), (-.1, .76, .045, .14), (-.4, .80, .05, .15), (-.7, .82, .035, .12), (-.8, .82, .01, .04)], blk); k.tube([(.63, .29, .06), (.50, .70, .05)], .025, blk, n=6); loft(k, [(.45, .55, .02, .05), (.63, .60, .03, .08), (.84, .52, .015, .06)], m)
    loft(k, [(.32, 1.0, .02, .05), (.42, 1.02, .06, .11), (.53, 1.0, .045, .08), (.56, .99, .01, .02)], m); k.tube([(.40, 1.02, -.33), (.42, 1.05, 0), (.40, 1.02, .33)], .014, blk, n=6)
    for s in (-1, 1): k.tube([(.40, 1.03, s * .24), (.43, 1.16, s * .27)], .005, 'me#8f9196', n=4); ell(k, (.43, 1.19, s * .28), (.012, .035, .055), blk, 8, 5); ell(k, (-.80, .70, s * .09), (.03, .025, .03), 'gl#c9551c', 6, 4)
    ell(k, (.55, .98, 0), (.02, .045, .07), 'gl#dfe3e6', 8, 5); ell(k, (-.86, .72, 0), (.025, .03, .06), 'gl#a81c14', 8, 5); k.tube([(-.15, .26, .12), (-.55, .28, .14), (-.88, .36, .15)], .035, 'me#a6a8ab', n=7); k.box(-.18, .2, -.1, .16, .42, .1, 'me#77797d', lm=0); [k.tube([(-.05, .28, -.1), q], .012, blk, n=5) for q in [(-.1, .02, -.2) if stand else (-.38, .24, -.13)]]; k.box(-.92, .5, -.09, -.90, .64, .09, 'pl#f0f0ec', lm=0)
def tank(k, r=.5, L=1.35, leg=.35):
    """a stainless water tank lying on its stand, a blue band round it"""
    a = np.linspace(0, 2 * np.pi, 18, endpoint=False); P = [[(x, leg + r + q * np.sin(b), q * np.cos(b)) for b in a] for x, q in ((-L / 2, .02), (-L / 2, r * .8), (-L / 2 + .05, r), (-.2, r), (.2, r), (L / 2 - .05, r), (L / 2, r * .8), (L / 2, .02))]; P = np.array(P); N = np.array([[(0, np.sin(b), np.cos(b)) for b in a]] * len(P), float); N[:2] = (-1, 0, 0); N[-2:] = (1, 0, 0); k.ring(P[:4], N[:4], 'steelm', lm=0); k.ring(P[3:5], N[3:5], 'pl#2a5fb0', lm=0); k.ring(P[4:], N[4:], 'steelm', lm=0)
    for x in (-L * .35, L * .35): k.box(x - .02, 0, -r * .8, x + .02, leg + r * .35, r * .8, 'me#8a8c90', lm=0)
def tankup(k, r=.45, h=1.2, leg=.5):
    k.lathe([(1e-3, leg), (r, leg), (r, leg + h), (r * .3, leg + h + .22), (1e-3, leg + h + .24)], 'steelm', 16, sharp=(1, 2)); [k.cyl((r * .7 * c, 0, r * .7 * s), (r * .7 * c, leg, r * .7 * s), .02, 'me#8a8c90', n=5) for c, s in ((1, 0), (-.5, .87), (-.5, -.87))]
def aerial(k, h=2.4):
    k.cyl((0, 0, 0), (0, h, 0), .018, 'me#7a7c80', n=5); k.cyl((-.5, h - .15, 0), (.6, h - .15, 0), .01, 'me#8f9196', n=4)
    for i in range(8): x = -.45 + i * .14; k.cyl((x, h - .15, -.32 + i * .02), (x, h - .15, .32 - i * .02), .006, 'me#8f9196', n=3)
def acbox(k):
    """an outdoor unit against a wall behind it (z 0), its fan to the front"""
    k.box(-.4, 0, .04, .4, .55, .34, 'pl#d9d9d4', r=.01, lm=0)
    with k.at(-.1, .275, .342, rx=90): k.disc(.215, 0, 'mt#4a4c4e', 18); 
    for q in range(6): k.box(-.32, .1 + q * .06, .343, .12, .106 + q * .06, .347, 'pl#c9c9c4', lm=0)
    for x in (-.3, .3): k.box(x - .015, -.04, 0, x + .015, 0, .36, 'me#6a6c70', lm=0)
def wire(k, a, b, sag=.5, r=.011, n=9, mat='mt#1a1a1c'):
    a, b = np.array(a, float), np.array(b, float); k.tube([tuple(a + (b - a) * t - [0, sag * 4 * t * (1 - t), 0]) for t in np.linspace(0, 1, n)], r, mat, n=3, caps=False)
def pole(k, h=7.5): 
    k.box(-.11, 0, -.08, .11, h, .08, 'concrete', lm=10); [k.box(-.7, y, -.04, .7, y + .07, .04, 'me#6a6c70', lm=0) for y in (h - .4, h - 1.1)]; [k.lathe([(.03, 0), (.045, .03), (.03, .06), (.045, .09), (.01, .12)], 'gl#6a3a2a', 8) for _ in ()]; k.box(-.25, h - 3.2, .08, .25, h - 2.5, .3, 'me#9a9ca0', lm=0)
def pot(k, r=.18, h=.3, mat='pl#a85a3a'): k.lathe([(1e-3, 0), (r * .7, 0), (r, h * .9), (r * 1.1, h * .92), (r * 1.1, h), (r * .92, h), (r * .88, h * .86), (1e-3, h * .86)], mat, 14, sharp=(1, 3, 4, 5))
