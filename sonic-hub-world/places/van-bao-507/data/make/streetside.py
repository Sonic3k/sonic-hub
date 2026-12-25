"""Vạn Bảo before the block: the roadway, the estate's side of the street with its wall, the two posts of lane 32 and their gate, poles, wires, the lamp — placed by two street pictures of April 2017 (geo/svpts.py) — and the green that covered
all of it in June 2013, as the film from the parents' balcony shows it (3109: 255-262 s: only the lamp stands out of the leaves)."""
from kit import *; from things_out import *; import plants; from plants import tree, bush, hang, palm
import mats; M = mats.M; g = -13.4
M.update(hexpave=dict(map='oldwalk', color='#ffffff', tile=[2., 2.], rough=.92), yardwall=dict(map='yardwall', nmap='yardwall_n', color='#ffffff', tile=[1, 1], clamp=True, rough=.94, nk=1.), sign32=dict(map='sign32', color='#ffffff', tile=[1, 1], clamp=True, rough=.35), oldwall=dict(map='greywash', nmap='oldcement_n', color='#ffffff', tile=[2.02, 2.02], rough=.93, nk=1.1))
# the fronts across the street: the row the film shows runs a little out of the block's square; to the north and the south of it as the later street pictures have them (geo/svc.py)
_FZ, _FX = (-62, -40.8, -28.5, -24.3, -19.8, -16, -14.1, -11.5, 14.6, 16.8, 23.8, 24.4, 30, 43, 98), (24.6, 25.6, 26.25, 26.65, 26.7, 26.85, 26.75, 26.62, 28.84, 28.9, 28.9, 28.0, 28.1, 28.8, 35.4)
FX = lambda z: float(np.interp(z, _FZ, _FX))
KX = lambda z: float(np.interp(z, (-62, -14, 14, 27, 43, 98), (19.2, 20.8, 20.8, 21.7, 22.6, 28.2)))
KERB, WALLX = 20.8, 18.5                              # the kerb and the estate's wall, on the block's side
# the face of that wall, which runs a little out of the block's square, and its posts: from its small holes and corners in two street pictures of April 2017 (geo/yard/pick.py); the small gate between -4.98 and -6.15
_WZ, _WX = (-13.6, -9.6, -7.5, -6.5, -4.95, -3.4, 5.06), (17.88, 17.90, 17.94, 18.05, 18.21, 18.25, 18.42)
WF = lambda z: float(np.interp(z, _WZ, _WX)); WH, GATE = 1.70, (-4.98, -6.15)
def garden(k):
    """from the block's front to the far kerb"""
    from quarter import skin, wire, pole
    Z = (-62, -40.8, -28.5, -24.3, -19.8, -14.1, -11.5, 2, 14, 16.8, 23.8, 30, 43, 62, 98)
    with k.light(5):
        for a, b in zip(Z[:-1], Z[1:]):
            skin(k, [(KX(a), g, a), (FX(a) - .9, g, a), (FX(b) - .9, g, b), (KX(b), g, b)], None, (24, 40, a), 'asphalt#dadad8'); skin(k, [(FX(a) - .9, g, a), (FX(a) - .9, g + .10, a), (FX(b) - .9, g + .10, b), (FX(b) - .9, g, b)], None, (0, g, a), 'concrete', 3); skin(k, [(FX(a) - .9, g + .10, a), (FX(a) + .3, g + .10, a), (FX(b) + .3, g + .10, b), (FX(b) - .9, g + .10, b)], None, (24, 40, a), 'pave', 4)
        # the dust that lies along both kerbs, ragged at its edge
        rd = np.random.default_rng(23)
        for side in (0, 1):
            zs = np.arange(-34, 62, 1.6); wd = np.convolve(rd.uniform(.25, 1.5, len(zs) + 4), np.ones(5) / 5, 'valid') + rd.uniform(-.18, .18, len(zs))
            for z0, z1, w0, w1 in zip(zs[:-1], zs[1:], wd[:-1], wd[1:]):
                e0, e1 = (KX(z0), KX(z1)) if side == 0 else (FX(z0) - .9, FX(z1) - .9); s_ = 1 if side == 0 else -1; skin(k, [(e0, g + .004, z0), (e0 + s_ * w0, g + .004, z0), (e1 + s_ * w1, g + .004, z1), (e1, g + .004, z1)], None, (24, 40, z0), 'concrete#a39d90', 4)
        # the pavement of six-sided stones, dropped where the lane comes out
        for a, b in ((-62, -44), (-44, -27.5), (-27.5, -14), (-14, -7.0), (-3.4, 4.7), (9.9, 14), (14, 23), (23, 38.35), (46, 98)):      # (and where alley 34 comes out, whose own ground runs to the road)
            p, q = KX(a), KX(b); wa, wb = (WF(a) - .1, WF(b) - .1) if -14 <= a < 5 else (WALLX - .15,) * 2 if a >= -14 else [float(np.interp(z, (-60, -46.6, -34.5, -27.5, -23.4, -17.9, -14), (15.7, 16.2, 16.7, 16.9, 17.2, 17.6, 18.2))) for z in (a, b)]; skin(k, [(wa, g + .12, a), (p - .16, g + .12, a), (q - .16, g + .12, b), (wb, g + .12, b)], None, (19, 40, a), 'concrete#b3aea2' if 9 < a < 23 else 'hexpave', 9); skin(k, [(p - .16, g + .13, a), (p, g + .12, a), (q, g + .12, b), (q - .16, g + .13, b)], None, (20, 40, a), 'concrete#b7b1a4', 8); skin(k, [(p, g - .02, a), (q, g - .02, b), (q, g + .12, b), (p, g + .12, a)], None, (60, g, a), 'concrete#b7b1a4', 8); [k.box(x_ - .2, g - .02, z_ - .06, KX(z_), g + .125, z_ + .06, 'concrete#b7b1a4', lm=0) for x_, z_ in ((WALLX, a), (WALLX, b)) if z_ in (4.7, 9.9)]
        # … as far as the walls and gates to the north, which stand back behind the line it was first laid to; and on the other side up to the shops that stand back (a finger higher than the city's own ground, which ends there)
        for a, b, ia, ib, wa, wb in ((-62, -44, 13.2, 13.5, 15.7, 16.35), (-44, -36.2, 13.5, 14.3, 16.35, 16.72), (-36.2, -25.5, 14.3, 14.7, 16.72, 17.12)): skin(k, [(ia, g + .136, a), (wa + .08, g + .136, a), (wb + .08, g + .136, b), (ib, g + .136, b)], None, (19, 40, a), 'hexpave', 9)
        skin(k, [(FX(-62) + .27, g + .094, -62), (FX(-62) + 2.6, g + .094, -62), (FX(-49.2) + 2.6, g + .094, -49.2), (FX(-49.2) + .27, g + .094, -49.2)], None, (24, 40, -55), 'pave', 4)
        # the small gate's apron: from the threshold down to the road, wider at the kerb; a corner of stones on either side of it
        q = [(WF(-4.98) - .25, g + .13, -4.98), (KERB + .05, g + .02, -3.4), (KERB + .05, g + .02, -7.0), (WF(-6.15) - .25, g + .13, -6.15)]; n_ = 5; E = [[np.array(q[0]) * (1 - s) + np.array(q[1]) * s, np.array(q[3]) * (1 - s) + np.array(q[2]) * s] for s in np.linspace(0, 1, n_ + 1)]
        for i in range(n_): skin(k, [E[i][0], E[i + 1][0], E[i + 1][1], E[i][1]], None, (19, 40, -5.5), 'concrete#aaa69c', 10)
        for (x0, z0), (x1, z1), z2 in (((WF(-4.98) - .1, -4.98), (KERB, -3.4), -3.4), ((WF(-6.15) - .1, -6.15), (KERB, -7.0), -7.0)):
            P = [(x0, g + .125, z0), (x1, g + .12, z1), (x0 if z2 > -5 else WF(z2) - .1, g + .12, z2)]; skin(k, P + [P[2]], None, (19, 40, -5), 'hexpave', 9); skin(k, [(x0, g + .125, z0), (x1, g + .12, z1), (x1, g + .01, z1), (x0, g + .10, z0)], None, (19.5, g + .3, -5.55), 'concrete#8f8a80', 9)
        skin(k, [(18.2, g + .015, 4.7), (KERB + .05, g + .015, 4.2), (KERB + .05, g + .015, 10.4), (18.2, g + .015, 9.9)], None, (19, 40, 7), 'concrete#a9a59b', 10)
    # the old wall: brick under broken plaster, dark with damp (its picture: yardwalltex.py), a post at the end of every bay, a dark coping
    import yardwalltex as W_; PST = [(a, q) for a, q in W_.POSTS if q not in (-4.98, -6.52)]; U = lambda z, n: ((W_.A0 if n == 0 else W_.B0) - z) * W_.R / W_.W; V = lambda y, n: (.5 if n == 0 else 0.) + np.clip(y / W_.H, 0, 1) * .5
    def face(n, za, zb, xa, xb, y0, y1, lm=16): k.quad((xa, g + y0, za), (xb, g + y0, zb), (xb, g + y1, zb), (xa, g + y1, za), 'yardwall', [[U(za, n), V(y0, n)], [U(zb, n), V(y0, n)], [U(zb, n), V(y1, n)], [U(za, n), V(y1, n)]], lm)
    with k.light(16):
        for n, zs in ((0, (5.06, 3.58, 3.26, .17, 0., -1.63, -1.90, -3.49, -3.77, -4.62)), (1, (-6.52, -7.41, -7.71, -9.45, -9.72, -11.62, -11.86, -13.55))):
            for i, (a, b) in enumerate(zip(zs[:-1], zs[1:])):
                post = i % 2 == 1; d = .07 if post else 0.; xa, xb = WF(a) + d, WF(b) + d; face(n, a, b, xa, xb, 0, WH); skin(k, [(xa - .24 - 2 * d, g, a), (xb - .24 - 2 * d, g, b), (xb - .24 - 2 * d, g + WH, b), (xa - .24 - 2 * d, g + WH, a)], None, (-60, g, a), 'oldwall#b5aa92', lm=5)
                if post: [skin(k, [(x_ - .07, g, z_), (x_, g, z_), (x_, g + WH, z_), (x_ - .07, g + WH, z_)], None, (x_, g + 1, z_ + s_ * 9), 'oldwall#9d9079', lm=6) for x_, z_, s_ in ((xa, a, 1), (xb, b, -1))]
                m_ = (WF(a) + WF(b)) / 2; k.box(m_ - .28 - d, g + WH, b, m_ + .05 + d, g + WH + .075, a, 'oldwall#6d675c', r=.012, lm=10)
        # the two posts of the small gate, a hand higher, and the sheet of iron that closes it, folded back into the yard
        for z0, z1, h, n in ((-4.98, -4.62, 1.92, 0), (-6.52, -6.15, 1.84, 1)):
            x = 18.28; face(n, z1, z0, x, x, 0, min(h, 1.74)); k.box(x - .36, g, z0, x - .002, g + h - .001, z1, 'oldwall#b0a58f', r=.0, skip='yY', lm=14); k.box(x - .38, g + h, z0 - .02, x + .02, g + h + .05, z1 + .02, 'oldwall#746d61', r=.008, lm=10)
        k.box(17.0, g + .16, -5.035, 17.92, g + 2.0, -5.01, 'mt#8b939a', lm=10); [k.box(17.0, g + y, -5.05, 17.92, g + y + .04, -4.995, 'mt#6f777e', lm=0) for y in (.16, 1.05, 1.96)]; [k.box(x_, g + .1, -5.05, x_ + .04, g + 2.02, -4.995, 'mt#6f777e', lm=0) for x_ in (17.0, 17.9)]
    from vanbao import sign; sign(k, 'n32', (18.292, g + 1.50, -6.22), (18.292, g + 1.50, -6.46), (18.292, g + 1.68, -6.46), (18.292, g + 1.68, -6.22))
    # lane 32: its two posts, the sign, the gate's leaves folded back, the small leaf beside number 34
    for x, z in ((18.71, 8.65), (18.46, 5.30)):
        k.box(x - .24, g, z - .24, x + .24, g + 2.10, z + .24, 'greywash#cfc8b8', r=.01, skip='yY', lm=26); c = [(x - .24, g + 2.10, z - .24), (x + .24, g + 2.10, z - .24), (x + .24, g + 2.10, z + .24), (x - .24, g + 2.10, z + .24)]; t = [(x + a * .11, g + 2.32, z + b * .11) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; [skin(k, [c[i], c[(i + 1) % 4], t[(i + 1) % 4], t[i]], None, ((c[i][0] + c[(i + 1) % 4][0]) / 2 * 9 - x * 8, g + 3, (c[i][2] + c[(i + 1) % 4][2]) / 2 * 9 - z * 8), 'greywash#8f8a80', 20) for i in range(4)]; skin(k, t, None, (x, 40, z), 'greywash#8f8a80', 20); k.solid((x - .24, g, z - .24), (x + .24, g + 2.3, z + .24))
    k.box(18.95, g + .97, 8.44, 18.962, g + 1.50, 8.86, 'pl#1c2c78', lm=0); k.picture((18.9635, g + .98, 8.855), (18.9635, g + .98, 8.445), (18.9635, g + 1.495, 8.445), (18.9635, g + 1.495, 8.855), 'sign32', lm=0)
    def leaf(w, h=2.15, c='pl#c9c7bd'):
        [k.box(x, .06, -.012, x + .022, h - (.10 if i % 2 else .0), .012, c, lm=0) for i, x in enumerate(np.arange(.0, w, .115))]
        [k.box(0, y, -.02, w, y + .04, .02, c, lm=0) for y in (.10, 1.02, 1.90)]; [k.box(x + .004, h - (.10 if i % 2 else 0), -.006, x + .018, h + .08 - (.10 if i % 2 else 0), .006, c, lm=0) for i, x in enumerate(np.arange(.0, w, .115))]
    for x, z, ry, w in ((18.55, 5.62, 188, 1.55), (18.62, 8.35, 172, 1.55), (18.78, 8.95, -72, .85)):
        with k.at(x, g, z, ry=ry): leaf(w)
    # poles, the cabinet of the telephone company, wires from one to the next and to the houses
    k.tube([(18.75, g, 3.84), (18.72, g + 3.6, 3.86), (18.66, g + 7.4, 3.9)], .12, 'mt#6e675b', n=10, lm=8); k.box(19.09, g, 1.75, 19.35, g + 8.3, 2.01, 'concrete#a8a499', r=.02, skip='y', lm=8); k.box(19.2, g, -9.6, 19.46, g + 8.4, -9.34, 'concrete#a8a499', r=.02, skip='y', lm=6);
    k.box(18.38, g + .12, .47, 18.90, g + .47, 1.46, 'mt#93503c', lm=16); [k.box(18.901, g + .12 + .075 * r_, .47, 18.903, g + .126 + .075 * r_, 1.46, 'mt#6f4a3c', lm=0) for r_ in range(1, 5)]; k.box(18.42, g + .47, .57, 18.78, g + 1.55, 1.36, 'pl#b9bcb0', r=.012, lm=22); k.box(18.39, g + 1.55, .53, 18.82, g + 1.61, 1.40, 'pl#a9ad9f', r=.01, lm=0); [k.box(18.782, g + .55 + .32 * j, .62 + .24 * i, 18.788, g + .55 + .32 * j + .24, .62 + .24 * i + .19, 'pa' + ('#e6e4da', '#d3d9dc', '#ddd3bd')[(i + j) % 3], lm=0) for i in range(3) for j in range(3) if (i * 2 + j) % 4]
    for q in range(8):
        a = (18.66 + .03 * q, g + 6.7 - .16 * q, 3.9); b = (19.2, g + 6.9 - .17 * q, 1.88); wire(k, a, b, .12, .012); wire(k, b, (19.33, g + 7.0 - .18 * q, -9.47), .42 + .03 * q, .012); wire(k, a, (21.6, g + 7.0 - .18 * q, 33.2), 1.05, .012)
    for z, y, a in ((-7.6, -7.9, (19.33, g + 6.9, -9.4)), (-.6, -8.4, (19.2, g + 6.8, 1.9)), (4.0, -8.2, (19.2, g + 6.7, 1.9)), (11.6, -8.0, (18.66, g + 6.6, 3.9)), (-13.0, -7.4, (19.33, g + 6.9, -9.4))): wire(k, a, (FX(z) - .1, y, z), .5, .008); wire(k, a, (FX(z) - .1, y - .25, z + .8), .45, .008)
    wire(k, (18.7, g + 6.6, 3.9), (11.7, -6.6, 4.8), .3, .008); wire(k, (19.2, g + 6.8, 1.9), (11.7, -6.8, -2.0), .35, .008); k.tube([(19.2 + .22 * np.cos(t), g + 5.3 + .16 * np.sin(t), 2.05 + .02 * t) for t in np.linspace(0, 25, 60)], .009, 'mt#1f1f21', n=4, caps=False)
    # the lamp: a tall post, green above, in 2013 wrapped in creepers to its head
    x, z = 18.96, 4.75; k.cyl((x, g, z), (x, g + 7.4, z), .07, 'mt#8a9a90', n=10); k.cyl((x, g + 6.2, z), (x, g + 9.0, z), .05, 'gl#2f9a4c', n=8); k.tube([(x, g + 7.3, z), (x + .25, g + 8.1, z - .06), (x + .75, g + 8.75, z - .16), (x + 1.25, g + 9.0, z - .26)], .04, 'gl#2f9a4c', n=8); k.tube([(x + 1.1, g + 8.98, z - .23), (x + 1.75, g + 9.12, z - .36)], .13, 'gl#35a554', n=10); k.ball(x + 1.45, g + 8.93, z - .30, .10, 'streetl', 10, 6); k.lamp('street', 0, (x + 1.45, g + 8.75, z - .30), r=.13)
    for a, s in ((-.05, -1), (.05, 1)): hang(k, (x + a, z - .3 * s), (x + a, z + .3 * s), g + .4, g + 6.6, 330, (s, 0), 'vine', .34, 98 + s)
    for x_, z_ in ((KX(-27.) - .45, -27.),): k.cyl((x_, g, z_), (x_, g + 8.2, z_), .07, 'mt#8a9a90', n=8); k.tube([(x_, g + 8.2, z_), (x_ + .6, g + 8.8, z_), (x_ + 1.6, g + 9.0, z_)], .035, 'me#8a8c90', n=6); k.box(x_ + 1.3, g + 8.93, z_ - .12, x_ + 2.0, g + 9.06, z_ + .12, 'me#a0a3a6', lm=0); k.box(x_ + 1.4, g + 8.91, z_ - .08, x_ + 1.9, g + 8.93, z_ + .08, 'streetl', lm=0); k.lamp('street', 0, (x_ + 1.65, g + 8.75, z_), r=.13)
    # what grows there and what lies behind the wall: frontyard.py. The light tree in flower at the lane's mouth
    T2 = '#d3dac6'; tree(k, 14.2, 6.3, g, 6.9, 2.7, 1000, 'fine', .72, 98, .12, (-.2, .1), 10, tint=T2, bare=.42)
    r_ = np.random.default_rng(12); [k.ball(14.2 + 2.4 * r_.normal() * .5, g + r_.uniform(5.2, 6.9), 6.3 + 2.4 * r_.normal() * .5, .05, 'cl#d9688f', 5, 3) for _ in range(60)]
    k.tube([(18.9, g + 7.0, 4.7), (18.4, g + 6.2, 7.4), (17.6, g + 6.4, 10.6)], .012, 'mt#2a2a26', n=4); [bush(k, 18.3 + a, 5.2 + q, 18.6 + a, 6.2 + q, g + 6.1, .55, 46, 'vine', .34, 110 + int(q)) for a, q in ((.1, 0.), (-.1, 1.1), (-.3, 2.2), (-.6, 3.3), (-.8, 4.4))]
    # solids for the walker
    for q in ((17.98, -3.4, 18.44, 5.05), (17.9, -5.0, 18.30, -3.4), (17.84, -6.55, 18.30, -6.13), (17.62, -13.6, 18.02, -6.5), (18.35, .45, 18.92, 1.48), (18.6, 3.7, 18.9, 4.0), (19.0, 1.7, 19.4, 2.05), (18.85, 4.65, 19.08, 4.86)): k.solid((q[0], g, q[1]), (q[2], g + 2.4, q[3]))
if __name__ == '__main__':
    k = Kit(lm=1.5, seed=9, small=.3); garden(k); m = k.done(); print(len(m['T']), 'triangles')
