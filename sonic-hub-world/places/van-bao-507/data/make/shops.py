"""The ground floors of the row across the street, built as shapes: the film from the balcony has them small and behind leaves, and one stands right before them on the pavement. After the film (3109: 255-262 s) and the street pictures of April 2017
(where 47 was already gone: that one is after the film alone)."""
from kit import *; from things_out import *; import plants, mats
from streetside import FX; from quarter import skin
M = mats.M; g = -13.4; P0 = g + .10
M.update(sign49=dict(map='sign49', color='#ffffff', tile=[1, 1], clamp=True, rough=.4), numbers=dict(map='numbers', color='#ffffff', tile=[1, 1], clamp=True, rough=.35), shoplit=dict(color='#e9e4d8', rough=.8, emi=(.92, .95, 1.), lamp='panes'))
def house(k, z0, off):
    """a board on the pavement before a front: x to the south, z toward the street"""
    a = np.array([FX(z0) - off, z0]); d = np.array([.085, 1.]) / np.hypot(.085, 1); m = np.eye(4); m[:3, 0] = d[0], 0, d[1]; m[:3, 2] = -d[1], 0, d[0]; m[:3, 3] = a[0], P0, a[1]; return k.at(m=m)
def plate(k, i, x, y, z=.012, s=.26):
    u0, v0 = (i % 4) / 4, 1 - (i // 4 + 1) / 2; k.quad((x, y, z), (x + s, y, z), (x + s, y + s * .75, z), (x, y + s * .75, z), 'numbers', [(u0, v0), (u0 + .25, v0), (u0 + .25, v0 + .5), (u0, v0 + .5)], lm=0)
def lattice(k, x0, x1, h, c, z=0., back=None):
    """a concertina gate drawn part of the way"""
    n = max(3, int((x1 - x0) / .15)); xs = np.linspace(x0, x1 - .014, n + 1); [k.box(x, .02, z - .012, x + .014, h, z + .012, c, lm=0) for x in xs]
    for y0 in np.arange(.12, h - .3, .62):
        for i in range(n): a, b = xs[i] + .007, xs[i + 1] + .007; k.tube([(a, y0, z), (b, y0 + .3, z)], .006, c, n=3, caps=False); k.tube([(b, y0, z), (a, y0 + .3, z)], .006, c, n=3, caps=False)
    if back: k.quad((x0, 0, z - .1), (x1, 0, z - .1), (x1, h, z - .1), (x0, h, z - .1), back, lm=8)
def shutter(k, x0, x1, h, c='pl#8f969a', z=0.):
    """a roller door let down"""
    n = int(h / .115); [k.box(x0, .02 + i * h / n, z - .02, x1, .02 + (i + .84) * h / n, z + .012, c, lm=9, skip='zyxX') for i in range(n)]; k.quad((x0, 0, z - .012), (x1, 0, z - .012), (x1, h, z - .012), (x0, h, z - .012), 'pl#5f6568', lm=5); k.box(x0 - .06, 0, z - .03, x0, h + .05, z + .05, 'pl#7d8488', lm=0); k.box(x1, 0, z - .03, x1 + .06, h + .05, z + .05, 'pl#7d8488', lm=0); k.box(x0 - .06, h, z - .05, x1 + .06, h + .32, z + .16, 'pl#9aa1a5', r=.02, lm=8); k.box((x0 + x1) / 2 - .12, .06, z + .012, (x0 + x1) / 2 + .12, .1, z + .03, 'me#c9ccd0', lm=0)
def room(k, x0, x1, h, depth, wall, floor='pave#b9a898', lit=True):
    """what one sees through an open front"""
    k.quad((x0, 0, -depth), (x1, 0, -depth), (x1, h, -depth), (x0, h, -depth), wall, lm=8); k.quad((x0, 0, 0), (x0, 0, -depth), (x0, h, -depth), (x0, h, 0), wall, lm=8); k.quad((x1, 0, -depth), (x1, 0, 0), (x1, h, 0), (x1, h, -depth), wall, lm=8); k.quad((x0, 0, 0), (x1, 0, 0), (x1, 0, -depth), (x0, 0, -depth), floor, lm=8); k.quad((x0, h, -depth), (x1, h, -depth), (x1, h, 0), (x0, h, 0), 'stucco#d9d6cc', lm=6)
    if lit: x = (x0 + x1) / 2; k.box(x - .6, h - .06, -depth * .45, x + .6, h - .03, -depth * .45 + .12, 'shoplit', lm=0); k.lamp('bulbg', 0, (x, h - .25, -depth * .45), r=.12)
def shops(k):
    was, k.step = k.step, .8
    with k.light(10):
        # 39: dark granite at the posts and in a deep band over them (the film has the band, small), a small gate of brown bars, a wide one of ribbed sheet, a row of turned bronze bars between
        with house(k, -14.0, .40):
            w, h, S = 5.88, 2.32, 'pl#7a5a3e'; GR = 'granite#8c918e'; [k.box(x, 0, -.35, x + v, 3.0, .03, GR, r=.01, lm=9) for x, v in ((0, .22), (1.18, .48), (w - .34, .34))]; k.box(0, 3.0, -.5, w, 4.16, .10, GR, r=.01, lm=9); k.box(0, 0, -.9, w, .02, .0, 'pave#8a8378', lm=6); k.box(.2, 0, -2.4, w - .3, 3.0, -2.3, 'stucco#5d5a52', lm=5); k.box(3.2, .4, -2.32, 4.4, 2.2, -2.28, 'gl#2b3336', lm=4)
            [k.box(x, .10, -.09, x + .03, h, -.06, S, lm=0) for x in np.arange(.24, 1.17, .085)]; [k.box(.22, y, -.10, 1.18, y + .05, -.05, S, lm=0) for y in (.08, 1.1, h - .05)]; plants.bush(k, .3, -.05, 1.1, .1, .95, .35, 34, 'broad', .3, 933)
            for x0, x1 in ((1.68, 3.58), (3.60, w - .36)): k.box(x0, .06, -.10, x1, 2.10, -.06, S, lm=14); [k.box(x, .12, -.06, x + .022, 2.04, -.048, 'pl#6a4c34', lm=0) for x in np.arange(x0 + .05, x1 - .04, .075)]; [k.box(x0, y, -.06, x1, y + .06, -.04, S, lm=0) for y in (.06, 2.04)]
            [k.cyl((x, 2.14, -.08), (x + .10, 2.86, -.08), .014, 'mt#a58a5c', n=4, caps=False) for x in np.arange(1.7, w - .4, .16)]; [k.box(1.66, y, -.095, w - .34, y + .03, -.065, 'mt#a58a5c', lm=0) for y in (2.14, 2.84)]; plate(k, 1, 1.29, 2.05, .034)
        # 41: a grey roller door under the board, red-brown posts, one step
        with house(k, -8.02, .40):
            w, h = 4.33, 3.05; k.box(0, 0, -.4, .32, h + .55, .03, 'pl#7a2f2a', r=.01); k.box(w - .32, 0, -.4, w, h + .55, .03, 'pl#7a2f2a', r=.01); shutter(k, .40, w - .40, h, 'pl#a3a9ad', -.1); k.box(.32, 0, -.4, w - .32, .16, .22, 'granite#c9c2b4', r=.01); k.box(0, h + .30, -.4, w, h + .60, .04, 'stucco#d9cbbb'); plate(k, 2, w - .30, 2.0, .04, .24)
        # 43: glass doors with a rack of clothes behind, a folding gate beside, an olive sheet over both
        with house(k, -3.62, .45):
            w, h = 4.42, 2.72; [k.box(x, 0, -.4, x + v, h + .45, .02, 'stucco#d9c9a2', r=.01) for x, v in ((0, .30), (2.86, .22), (w - .26, .26))]; k.box(0, h, -.4, w, h + .5, .0, 'stucco#d9c9a2'); room(k, .30, 2.86, h, 2.4, 'stucco#cfc9ba', 'pave#cdbfa8')
            for x in (.32, 1.16, 2.0, 2.80): k.box(x, .02, -.08, x + .05, h - .02, -.03, 'pl#dfe1e0', lm=0)
            [k.box(.32, y, -.08, 2.85, y + .05, -.03, 'pl#dfe1e0', lm=0) for y in (.02, 2.1, h - .07)]; k.quad((.34, .06, -.055), (2.84, .06, -.055), (2.84, h - .05, -.055), (.34, h - .05, -.055), 'glass', lm=0, two=True) if 'glass' in M else None
            from eastside import garment
            k.cyl((.55, 1.75, -1.1), (2.5, 1.75, -1.1), .014, 'chrome', n=8); [k.cyl((x, 0, -1.1), (x, 1.75, -1.1), .014, 'chrome', n=8) for x in (.6, 2.45)]
            for i in range(7):
                with k.at(.75 + i * .25, 1.72, -1.1, ry=62): garment(k, 'shirt' if i % 3 else 'towel', ('#c9b7a0', '#7a8fa8', '#d9d4c8', '#a05a5a', '#5f6f5a', '#e0d9e4', '#8a7a9a')[i], 900 + i)
            lattice(k, 3.1, w - .28, h - .05, 'pl#8d95a0', -.1, 'gl#33373c'); plate(k, 3, .02, 1.72, .03, .24)
            q = [(-.08, h + .32, .02), (w + .02, h + .32, .02), (w + .02, h - .12, 1.05), (-.08, h - .12, 1.05)]; skin(k, q, None, (2, 40, 1), 'tin#8f8a6a', 12); skin(k, [np.array(p) - [0, .015, 0] for p in q], None, (2, -40, 1), 'mt#5a5648', 6); [k.tube([(x, h - .2, .02), (x, h - .14, 1.0)], .012, 'mt#4a463c', n=4) for x in (.3, 2.2, 4.1)]
        # 45: its low white wall with pierced blocks and bars above, the gate to the north, a porch behind
        with house(k, .90, 1.0):
            w = 4.40; k.quad((0, 0, -2.2), (w, 0, -2.2), (w, 2.95, -2.2), (0, 2.95, -2.2), 'stucco#cfc7b0', lm=6); k.quad((0, 0, 0), (w, 0, 0), (w, 0, -2.2), (0, 0, -2.2), 'pave#a9a094', lm=6); k.box(0, 2.95, -2.3, w, 3.2, .10, 'stucco#dcdcd6', r=.01); [k.box(x, 0, -2.2, x + .1, 2.95, .0, 'stucco#d3d2ca') for x in (0, w - .1)]
            for x, v in ((1.5, 1.1), (3.0, .9)): k.box(x, .9, -2.19, x + v, 2.2, -2.14, 'gl#24201e', lm=5); [k.box(x + i * (v - .05) / 3, .9, -2.14, x + i * (v - .05) / 3 + .05, 2.2, -2.1, 'pl#3a2f2a', lm=0) for i in range(4)]
            k.box(.02, 0, -.16, .30, 2.2, .06, 'stucco#b9b9b2', r=.01); k.box(1.18, 0, -.14, w, 1.42, .04, 'stucco#dddcd6', lm=22, skip='Y'); k.box(1.12, 1.42, -.17, w + .02, 1.52, .07, 'stucco#d0cfc6', r=.012); k.box(1.18, 1.52, -.14, 1.42, 2.0, .04, 'stucco#dddcd6', r=.008)
            for i in range(6): x = 1.62 + i * .46; k.box(x, 1.02, .032, x + .30, 1.32, .046, 'gl#1f1e1c', lm=0); k.tube([(x + .15 + .085 * np.cos(a), 1.17 + .085 * np.sin(a), .052) for a in np.linspace(0, 6.283, 15)], .016, 'stucco#c9c6ba', n=5, caps=False); [k.box(*q, 'stucco#c9c6ba', lm=0) for q in ((x, 1.155, .046, x + .07, 1.185, .064), (x + .23, 1.155, .046, x + .30, 1.185, .064), (x + .135, 1.02, .046, x + .165, 1.09, .064), (x + .135, 1.25, .046, x + .165, 1.32, .064))]
            [k.box(x, 1.52, -.06, x + .012, 2.95, -.048, 'mt#6a5a4e', lm=0) for x in np.arange(1.45, w - .05, .17)]; [k.box(1.42, y, -.062, w - .02, y + .012, -.046, 'mt#6a5a4e', lm=0) for y in np.arange(1.72, 2.95, .2)]
            k.box(.32, .06, -.07, 1.16, 1.05, -.04, 'mt#74433a', lm=16); [k.box(x, 1.05, -.06, x + .014, 2.12, -.046, 'mt#74433a', lm=0) for x in np.arange(.34, 1.16, .1)]; [k.box(.32, y, -.075, 1.16, y + .05, -.035, 'mt#74433a', lm=0) for y in (.05, 1.02, 1.55, 2.1)]; plate(k, 4, 1.22, 1.72, .046, .2)
            for i in range(9): x = 1.3 + .33 * i; y = .35 + .3 * ((i * 7) % 3) / 2; k.box(x, y, .04, x + .2, y + .26, .044, 'pa' + ('#d9dee4', '#e6e0cc', '#cfd6cf')[i % 3], lm=0)
            plants.bush(k, .4, -.5, w, .5, 2.95, .95, 260, 'broad', .5, 930, tint='#dbe3cc'); plants.hang(k, (1.6, .12), (w, .12), 1.9, 3.1, 120, (0, 1), 'vine', .4, 931)
        # 47: a shut double door of boards in grey plaster under the blue sheet
        with house(k, 5.32, -.55):
            w = 4.05; k.box(0, 0, -.3, w, 3.3, .0, 'stucco#b9b5ab', lm=10); k.box(.7, 0, .0, 3.3, 2.45, .06, 'mt#5d6f74', lm=16); [k.box(x, .02, .06, x + .02, 2.43, .072, 'mt#4a5a5e', lm=0) for x in np.linspace(.72, 3.26, 17)]; [k.box(.7, y, .06, 3.3, y + .07, .085, 'mt#4f6064', lm=0) for y in (.3, 1.2, 2.2)]; k.box(1.98, 0, .06, 2.02, 2.45, .09, 'mt#3f4d50', lm=0); k.box(1.86, 1.05, .085, 2.14, 1.13, .11, 'me#9a9c98', lm=0); plate(k, 5, .2, 1.9, .012, .24); k.box(0, 0, .0, w, .12, .5, 'concrete#a59f92', lm=8)
            k.box(3.45, 0, .1, 3.95, .55, .6, 'pa#a5825c', r=.01, lm=0); k.box(.12, 0, .12, .55, .42, .5, 'pl#4f7fae', r=.03, lm=0)
        # 49: the hairdresser's: an open front between white brick posts, red tiles, mirrors and two chairs, the black board
        with house(k, 9.46, .55):
            w, h = 4.95, 2.62; [k.box(x, 0, -.5, x + .42, h + .1, .02, 'stucco#dcd9d2', r=.008) for x in (0, w - .42)]
            for x in (0, w - .42): [k.box(x + (.21 if (j % 2) else 0) * (i == 0) * 0 + .005 + i * .21, .02 + j * .075, .02, x + .20 + i * .21, .02 + j * .075 + .064, .034, 'pl#e6e4de', lm=0, skip='zxX') for j in range(34) for i in range(2)]
            room(k, .42, w - .42, h, 3.4, 'stucco#d9d9d6', 'terracotta#c96a55'); k.box(0, h, -.4, w, h + .16, .06, 'gl#1a1a1c', r=.006); k.box(-.05, h + .16, .0, w + .05, h + 1.06, .34, 'gl#18181b', r=.01, lm=12); k.picture((.55, h + .22, .345), (w - .55, h + .22, .345), (w - .55, h + 1.0, .345), (.55, h + 1.0, .345), 'sign49', lm=0)
            for i in range(2):
                z = -1.0 - i * 1.15; k.box(.43, .9, z - .4, .46, 2.0, z + .4, 'gl#8fa3a8', lm=0); k.box(.43, .78, z - .45, .72, .84, z + .45, 'pl#3a3230', lm=0)
                with k.at(1.45, 0, z): k.cyl((0, 0, 0), (0, .06, 0), .24, 'chrome', n=16); k.cyl((0, .06, 0), (0, .42, 0), .035, 'chrome', n=10); k.box(-.26, .42, -.25, .26, .54, .25, 'gl#221f20', r=.04, lm=0); k.box(.18, .54, -.24, .28, 1.05, .24, 'gl#221f20', r=.04, lm=0); [k.box(-.2, .66, s * .27 - .025, .2, .71, s * .27 + .025, 'gl#221f20', r=.012, lm=0) for s in (-1, 1)]
            lattice(k, w - 1.0, w - .44, h - .05, 'pl#a9a59c', -.12); k.box(-.18, 0, .3, .05, 1.0, .5, 'gl#c23a34', r=.02, lm=0); plate(k, 6, w - .36, 1.9, .05, .22)
            pass
    k.step = was
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); shops(k); m = k.done(); print(len(m['T']), 'triangles', [n for n in m['mats'] if n.split('#')[0] not in M][:9])
