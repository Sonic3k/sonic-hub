"""The gate of the Swedish embassy on ngõ 294 Kim Mã: the white iron gate set back from the street, the guard's box under its small red roof, two poles, the flag. In axes of its own: x along the lane toward Kim Mã, z to its south side, zero in the lane's middle 66 m from its western end. PLACE says where that lies.
Read off one all-round picture of 6/2019 (bearings, and distances by heights taken for a man's measure: a metre either way) and the map's drive. That it was so in 2000 to 2005 is a guess: the houses behind were.
python3 sq.py [spp] : shapes and light → ../out/sq-cong.*"""
import sys, math, numpy as np; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']
import tn, tn_bake, tn_crown, light; from sk import *; from glowpack import *; from kit import Kit
PLACE = (514.86, 61.77, -24.01); W_ = 'mt#eceae2'; M = dict(tn.M); P = tn.P; M.update(ngoido=P('tin', '#b8503c', 1.1, .8, nmap='tin_n', nk=.8), rust=P('tn_trang', '#c07a5a', 3.4, .93, nmap='lime_n', nk=.4))
def bars(k, w, h):
    """a leaf of white bars in a white frame"""
    [k.box(x, .10, -.025, x + .05, h, .025, W_, lm=0) for x in (0, w - .05)]; [k.box(0, y, -.025, w, y + .05, .025, W_, lm=0) for y in (.12, h * .55, h - .12)]; n = int(w / .125); [k.box(.05 + (w - .1) * i / n - .011, .14, -.011, .05 + (w - .1) * i / n + .011, h - .02, .011, W_, lm=0) for i in range(1, n)]
def gate(k):
    z = -13.
    for x in (1.2, 2.55, 8.1): k.box(x - .16, 0, z - .16, x + .16, 1.95, z + .16, 'trang', lm=9); k.box(x - .2, 1.95, z - .2, x + .2, 2.03, z + .2, 'trang#d9d4c6', lm=0)
    with k.at(1.36, 0, z): bars(k, 1.03, 1.72)
    with k.at(2.71, 0, z): bars(k, 2.6, 1.72)
    with k.at(7.94, 0, z, ry=180): bars(k, 2.6, 1.72)
    with k.at(5.34, 1.05, z + .03, rx=90): k.disc(.19, .012, 'mt#c8402c', 18); k.disc(.13, .016, 'mt#e8c24a', 18)
def box(k):
    x0, x1, z0, z1, h = -5.4, -3.0, -11.3, -9.0, 2.3; q = (.55, 1.0, 1.35, 1.85)
    for (x, z, ry, w) in ((x0, z1, 0, x1 - x0), (x1, z1, 90, z1 - z0), (x1, z0, 180, x1 - x0), (x0, z0, -90, z1 - z0)):
        with k.at(x, 0, z, ry=ry):
            H = [rect(.45, 0, 1.25, 2.0)] if ry == 90 else [rect(*q)] if ry in (0, 180) else []; poly(k, rect(0, 0, w, h), H, 'rust', 0, lm=12)
            if ry in (0, 180): reveal(k, rect(*q), 0, -.12, 'rust'); frame(k, *q, .06, .05, W_, -.04); k.quad((q[0], q[1], -.09), (q[2], q[1], -.09), (q[2], q[3], -.09), (q[0], q[3], -.09), 'gl#2c3436', lm=6); k.box((q[0] + q[2]) / 2 - .02, q[1], -.06, (q[0] + q[2]) / 2 + .02, q[3], -.02, W_, lm=0)
            if ry == 90: k.quad((.45, 0, -.08), (1.25, 0, -.08), (1.25, 2.0, -.08), (.45, 2.0, -.08), 'mt#5a4a40', lm=6); reveal(k, rect(.45, 0, 1.25, 2.0), 0, -.1, 'rust')
            foot(k, 0, w)
    k.box(x0 - .12, 0, z0 - .12, x1 + .12, .10, z1 + .12, 'grey', lm=5, skip='y'); tn.hiproof(k, x0, z0, x1, z1, h + .10, .95, .42, 'ngoido')
def foot(k, a, b): tn.foot(k, a, b, .012, .4, 0, 5, 1.2)
def flag(k, x, z, h):
    """the Swedish flag in a light wind, seven metres up"""
    k.cyl((x, 0, z), (x, h, z), .055, W_, r1=.035, n=8); k.ball(x, h + .05, z, .07, 'mt#d8c070', 8, 6); L, T = 1.7, 1.05; f = lambda u, v: (x + .05 + L * u * .92, h - .12 - T * v - .30 * u ** 1.4, z + .13 * math.sin(u * 7. + v * 1.1) * (.2 + u))
    U, V = (0, 5 / 16, 7 / 16, 1), (0, .4, .6, 1)
    for i in range(3):
        for j in range(3):
            n = (4, 2, 7)[i]; Q = np.array([[f(U[i] + (U[i + 1] - U[i]) * a / n, V[j] + (V[j + 1] - V[j]) * b / 3) for a in range(n + 1)] for b in range(4)]); k.net(Q, 'mt#e8b828' if i == 1 or j == 1 else 'mt#1d5a9a', lm=0, two=True)
def sq(k): gate(k); box(k); flag(k, 10.4, -16.6, 8.6); k.cyl((12.6, 0, -16.9), (12.6, 8.6, -16.9), .055, W_, r1=.035, n=8)
TREES = [(-6.6, -5.4, 'xa-cu', 12.6), (13., -5.6, 'muong', 11.), (22., -5.6, 'xa-cu', 13.), (0., -10.6, 'nhan', 6.4), (18., -12., 'nhan', 7.), (-12.6, -5.4, 'muong', 12.4)]
if __name__ == '__main__':
    spp = int(sys.argv[1]) if len(sys.argv) > 1 else 48; light.NORTH = 27.3 - PLACE[2]; k = Kit(lm=10); sq(k); m = k.done(); pl = Place(m, M, '/home/claude/tn/tex', 512, 1024, 1., near=.0012); base = tn_bake.OUT + '/sq-cong'; pl.shapes(base + '.glow')
    def ground(k): k.quad((-60, -.02, 40), (60, -.02, 40), (60, -.02, -60), (-60, -.02, -60), 'mt#8f8a80', lm=0); k.box(-40, 0, -10.4, -5.8, 2.1, -10.2, 'mt#a5583f', lm=0); k.box(8.3, 0, -13.2, 42, 2.4, -13., 'mt#a5583f', lm=0)
    def globes(k): [(k.lamp('bulb', 0, (x, y, z), r=.12), k.box(x - .01, y + .2, z - .01, x + .01, y + .22, z + .01, 'mt#ffffff', lm=0)) for x, y, z in ((0, 3.6, -9.4), (13, 3.6, -8.4), (4, 6.4, -5))]      # (the lamps on their low posts, and what comes over from the street's: ../../city/drawn/ngo-294.txt)
    oth = [tn_bake.done(lambda k: tn_crown.crowns(k, TREES)), tn_bake.done(ground), tn_bake.done(globes)]
    for h in ('sang', 'chieu', 'toi'):
        q = light.hour(h, True); g = tn_bake.GAIN[h]; pl.scene(q['sun'], q['sky'], sum((tn_bake.lampsof(x, tn_bake.LAMP[h]) for x in oth), []), (), 0, others=oth); im, V = pl.light(spp, spp, 5); im = tn_bake.calm(pl, im); top = max(float(np.percentile(np.concatenate([(im * g)[pl.tri >= 0].max(1), (V * g)[~pl.on].max(1)]), 99.8)) * 1.3, .5); pl.write(base, h, im * g, V * g, scale=top, lamps={}, q=93); print(h, round(top, 2))
