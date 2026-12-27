"""Trường THCS Thống Nhất, 42 ngõ 210 Đội Cấn, in axes of its own: x its east, z its south, y up from the lane; zero is the north-west corner of the two-storey house. PLACE says where those axes lie in the region.
Where things stand: pictures from the air of 30/3/2000, 5/11/2002, 13/10/2008, 9/2/2010, 19/6/2012 and 28/7/2017 laid over the map's outlines. How they looked: his seven class pictures of 2001 to 2005 (README.md says what of it is measured, seen or guessed).
  xua       the school he went to: the yard, the house with the stage before it, two rows of class-rooms under flat roofs, wall and gates, as it stood until it was rebuilt
  xua_lop   what stands in the class-rooms and under the shed: seen from close by only
  le(y)     the blue curtain on the stage on the closing days of three years
  nay       what was built between 2005 and 10/2008"""
import sys, math, numpy as np
sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']
from sk import *; import smats; from xedap import rank, bicycle
M = smats.M; P = smats.P; PIC = smats.PIC; PLACE = (339.7, -160.9, 24.3); FL = .15
M.update(vang=P('tn_vang', '#ffffff', 4.2, .93, nmap='lime_n', nk=.4), cam=P('tn_cam', '#ffffff', 3.8, .93, nmap='lime_n', nk=.4), trang=P('tn_trang', '#ffffff', 3.9, .93, nmap='lime_n', nk=.4), san=P('tn_san', '#ffffff', 4., .94, nmap='concrete_n', nk=.4), xm=P('tn_xm', '#ffffff', 5., .94, nmap='concrete_n', nk=.3), hoa=P('tn_hoa', '#ffffff', .8, .6),
 reu=dict(map='tn_reu', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), reud=dict(map='tn_reud', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), chu=dict(map='tn_chu', color='#ffffff', tile=[1, 1], clamp=True, rough=.9, alpha='blend'),
 bang=PIC('tn_bang', .6), so=PIC('tn_so', .4), cong=PIC('tn_cong', .45), canh=PIC('tn_canh', .8), canhn=PIC('tn_canhn', .7), den=PIC('tn_den', .6), bangron=PIC('tn_bangron', .85), ngo=PIC('tn_ngo', .4), le02=PIC('tn_le02', .95), le03=PIC('tn_le03', .95), le05=PIC('tn_le05', .95), dat=P('tn_dat', '#ffffff', 4., .98, nmap='concrete_n', nk=.8), vangmoi=P('limefresh', '#ecd08a', 3.2, .92, nmap='lime_n', nk=.35), tan=dict(color='#5f7a3c', rough=.7, two=True, thin=.30), nhakinh=dict(color='#ffffff', rough=.12), bulbg=dict(color='#fff0d8', rough=.5, emi=(1., .80, .52), lamp='bulb'))
IRON = 'mt#2c4236'; WOOD = 'mt#6b4a34'; GREY = 'concrete#cbc6b4'; PALE = 'mt#cfd0c4'; DARK = 'mt#15130f'
def face(side, x, z): return dict(x=x, z=z, ry={'S': 0, 'W': -90, 'N': 180, 'E': 90}[side])
"""(a wall's own frame: x along it to the right as one faces it, z out of it. S: it looks south …)"""
def foot(k, x0, x1, z=.012, h=.5, y=0., seed=0, w=2.2):
    """moss along a wall's foot, in pieces that do not come back too soon"""
    n = max(1, round((x1 - x0) / w)); s = (x1 - x0) / n
    for i in range(n): f = (i * 7 + seed) % 3; u = (.0, .5) if f == 0 else (.5, 1.) if f == 1 else (1., .5); pic(k, x0 + i * s, y, x0 + (i + 1) * s, y + h * (.8 + .4 * ((i * 5 + seed) % 4) / 3), 'reu', z, 6, uv=((u[0], 0), (u[1], 0), (u[1], 1), (u[0], 1)))
def run(k, x0, x1, y0, y1, z=.012): pic(k, x0, y0, x1, y1, 'reud', z, 8)
def grille(k, x0, y0, x1, y1, z, step=.12, mat=IRON, r=.007):
    n = max(2, round((x1 - x0) / step)); [k.cyl((x0 + (x1 - x0) * i / n, y0, z), (x0 + (x1 - x0) * i / n, y1, z), r, mat, n=4, caps=False) for i in range(1, n)]; [k.box(x0, y - .011, z - .009, x1, y + .011, z + .009, mat, lm=0) for y in (y0 + (y1 - y0) * .3, y0 + (y1 - y0) * .72)]
def leaves(k, x0, y0, x1, y1, a, b, mat='canh', z=.03, t=.035, lm=14):
    """two leaves in an opening, how far each is thrown back (0 shut, 178 flat against the wall)"""
    w = (x1 - x0) / 2 - .01
    with k.at(x0, 0, z, ry=-a): leaf(k, w, y1 - y0 - .03, mat, t, y0 + .015, 'mt#7d857a' if mat == 'canh' else 'mt#4a382b', lm)
    with k.at(x1, 0, z, ry=180 + b): leaf(k, w, y1 - y0 - .03, mat, t, y0 + .015, 'mt#7d857a' if mat == 'canh' else 'mt#4a382b', lm)
def hood(k, x0, x1, y, d=.5, t=.12): k.box(x0, y, 0, x1, y + t, d, 'trang#d6cfbd', skip='z', lm=10); pic(k, x0, y - .002, x1, y + t, 'reu', d + .004, 0, uv=((0, .2), (.6, .2), (.6, 1), (0, 1)))
def panes(k, x0, y0, x1, y1, z=-.13, rows=3, mat=PALE):
    """a window with two casements of three panes each, iron bars behind, a room's dark behind those"""
    k.quad((x0, y0, z - .07), (x1, y0, z - .07), (x1, y1, z - .07), (x0, y1, z - .07), 'gl#20262a', lm=6); frame(k, x0, y0, x1, y1, .06, .07, mat, z + .03); m = (x0 + x1) / 2; k.box(m - .045, y0 + .06, z - .04, m + .045, y1 - .06, z + .03, mat, lm=0)
    for a, b in ((x0 + .06, m - .045), (m + .045, x1 - .06)): [k.box(a, y0 + (y1 - y0) * j / rows - .018, z - .03, b, y0 + (y1 - y0) * j / rows + .018, z + .02, mat, lm=0) for j in range(1, rows)]
def tubelamp(k, x, y, z):
    """a tube of light under a ceiling at y, along x"""
    k.box(x - .6, y - .055, z - .04, x + .6, y, z + .04, 'pl#d9dad4', lm=0); k.box(x - .56, y - .08, z - .016, x + .56, y - .055, z + .016, 'glow', lm=0); k.lamp('tube', 2, (x, y - .085, z), (.55, 0, 0), (0, 0, 0), .02, 0)
def bulblamp(k, x, y, z, arm=.45):
    """a bulb under a small enamel hat, on an iron arm out of a wall at z"""
    k.cyl((x, y + .12, z), (x, y + .16, z + arm), .012, 'mt#3a3d3c', n=5)
    with k.at(x, y, z + arm): k.lathe([(.02, .16), (.035, .13), (.14, .04), (.145, .03), (.12, .045), (.02, .10)], 'mt#58675f', 12); k.ball(0, .015, 0, .042, 'bulbg', 8, 6); k.lamp('bulb', 0, (0, .01, 0), r=.05)
def lampcup(k, x, y): k.box(x - .03, y - .03, 0, x + .03, y + .03, .35, 'me#8d9194', lm=0); k.box(x - .16, y - .16, .3, x + .16, y + .06, .46, 'mt#6f7474', lm=0); k.quad((x - .14, y - .165, .32), (x + .14, y - .165, .32), (x + .14, y - .165, .45), (x - .14, y - .165, .45), 'bulbg', lm=0) if 0 else None
def horn(k):
    with k.at(0, 0, .10, rx=90): k.lathe([(.05, 0), (.055, .12), (.09, .24), (.16, .34), (.23, .40), (.225, .405), (.15, .34), (.08, .24), (.03, .12)], 'pl#9aa3a0', 14, sharp=(4, 5)); k.lathe([(1e-3, .05), (.045, .06), (.05, .25), (1e-3, .32)], 'pl#8a928f', 8)
    k.box(-.07, -.07, .02, .07, .07, .2, 'pl#8a928f', lm=0)

# ── a row of class-rooms under one flat roof: his pictures of 2004-05 show five bays of it. In its own frame the wall with the doors is z 0, the gallery before it, a bay 3.6 m, a room two bays ──
BAY, GAL, DEEP, HB, HS, HR = 3.6, 1.75, 5.9, 2.98, 3.28, 3.50
def openings(n):
    H = []
    for b in range(0, n, 2): x = b * BAY; H += [('d', x + .55, FL, x + 1.60, 2.2), ('w', x + 2.25, 1., x + 3.30, 2.2), ('w', x + 4.05, 1., x + 5.10, 2.2), ('d', x + 5.65, FL, x + 6.70, 2.2)]
    return H
def row(k, n, no, seed, wall_='cam'):
    """no: which of the plates hang over its rooms, from its left"""
    L = n * BAY; g = np.random.default_rng(seed); H = openings(n); hs = [rect(a, b, c, d) for _, a, b, c, d in H]
    k.box(0, 0, 0, L, FL, GAL + .02, 'xm#d8d2c4', lm=9, skip='yz'); foot(k, 0, L, GAL + .03, .14, 0, seed, 3.)
    wall(k, rect(0, FL, L, HS), hs, wall_, .20, None, 13, None, 10); foot(k, 0, L, .012, .42, FL, seed + 1, 2.6)
    for i, (t, a, b, c, d) in enumerate(H):
        if t == 'w': grille(k, a, b, c, d, -.10); k.box(a - .06, b - .06, -.02, c + .06, b, .05, wall_ + '#d9d2c2', lm=6)
        else: k.box(a, FL, -.2, c, FL + .03, .02, GREY, lm=6)
        shut = g.random() < .22 and not (t == 'd' and i % 4 == 0); o = (0., 0.) if shut else (g.choice([176., 172., 150., 118.]), g.choice([176., 172., 158., 112.])); leaves(k, a, b, c, d, *o)
    for b in range(n):                                                          # square holes with a cross, over door and window
        for x in (b * BAY + 1.08, b * BAY + 2.78) if b % 2 == 0 else (b * BAY + .95, b * BAY + 2.55): k.quad((x - .15, 2.62, .003), (x + .15, 2.62, .003), (x + .15, 2.92, .003), (x - .15, 2.92, .003), DARK, lm=0); pic(k, x - .17, 2.60, x + .17, 2.94, 'xvent', .02, 0)
    for r, q in enumerate(no):
        if q is None: continue
        x = r * 2 * BAY + 1.08; u, v = (q % 4) / 4, 1 - (q // 4 + 1) / 2; k.box(x - .21, 2.30, 0, x + .21, 2.51, .02, DARK, skip='zZ', lm=0); pic(k, x - .21, 2.30, x + .21, 2.51, 'so', .021, 24, uv=((u, v), (u + .25, v), (u + .25, v + .5), (u, v + .5)))
    for i in range(n + 1):                                                      # the posts, their heads white, the beam on them, the low slits over it
        x = i * BAY; k.box(x - .14, FL, GAL - .30, x + .14, 2.60, GAL - .02, 'vang#f3dfb4', r=.012, skip='yY', lm=12); k.box(x - .143, 2.60, GAL - .303, x + .143, HB, GAL - .017, 'trang', skip='yY', lm=10)
        for y0, y1 in ((HB + .10, HS),): [k.box(q - .06, y0, GAL - .25, q + .06, y1, GAL - .07, 'trang', skip='yY', lm=0) for q in ((x, x + BAY / 2) if i < n else (x,))]
    k.box(-.14, HB, GAL - .27, L + .14, HB + .10, GAL - .05, 'trang', lm=10); k.box(-.4, HS, -DEEP - .35, L + .4, HR, GAL + .42, GREY, lm=7, mats=dict(Y='concrete#8f8b7c', Z='trang#efe6cc', y='trang')); foot(k, -.4, L + .4, GAL + .424, HR - HS, HS, seed + 2, 3.4)
    k.quad((0, HS - .004, 0), (L, HS - .004, 0), (L, HS - .004, 0), (0, HS - .004, 0), 'trang', lm=0) if 0 else None
    for b in range(1, n, 4): tubelamp(k, b * BAY + BAY / 2, HS - .005, GAL * .42)
    # the rooms as one sees them from outside: four walls, a floor, a ceiling; what stands in them is another set
    zb = -DEEP
    for r in range(n // 2):
        x0, x1 = r * 2 * BAY + .10, (r + 1) * 2 * BAY - .10; Hr = [(a, b, c, d) for t, a, b, c, d in H if x0 < a < x1]; B = [(x0 + q, 2.25, x0 + q + .9, 2.85) for q in (.8, 3.05, 5.3)]
        k.quad((x0, FL + .002, -.2), (x1, FL + .002, -.2), (x1, FL + .002, zb), (x0, FL + .002, zb), 'hoa#cdbfa6', lm=6); k.quad((x0, HS - .006, zb), (x1, HS - .006, zb), (x1, HS - .006, -.2), (x0, HS - .006, -.2), 'trang', lm=4)      # (clear of the roof's own underside, or the two shimmer through each other)
        for y0, y1, m in ((FL, 1.15, 'mt#8fa79a'), (1.15, HS, 'trang#f2ecd8')):
            with k.at(0, 0, zb): poly(k, rect(x0, y0, x1, y1), [rect(a, b, c, d) for a, b, c, d in B] if y0 > 1 else [], m, 0, lm=6)
            with k.at(x0, 0, -.2, ry=90): poly(k, rect(0, y0, DEEP - .2, y1), [], m, 0, lm=6)
            with k.at(x1, 0, zb, ry=-90): poly(k, rect(0, y0, DEEP - .2, y1), [], m, 0, lm=6)
            with k.at(x1, 0, -.2, ry=180): poly(k, rect(0, y0, x1 - x0, y1), [rect(x1 - c, max(b, y0), x1 - a, min(d, y1)) for a, b, c, d in Hr if min(d, y1) - max(b, y0) > .01], m, 0, lm=6)
        for a, b, c, d in B:
            with k.at(0, 0, zb): reveal(k, rect(a, b, c, d), 0, -.22, 'trang'); grille(k, a, b, c, d, -.12, .15)
    with k.at(L, 0, zb - .22, ry=180): wall(k, rect(0, 0, L, HS), [rect(L - (r * 2 * BAY + .10 + q + .9), 2.25, L - (r * 2 * BAY + .10 + q), 2.85) for r in range(n // 2) for q in (.8, 3.05, 5.3)], 'trang#c9c2ae', .01, None, 4); foot(k, 0, L, .012, .7, 0, seed + 3, 3.2)
    for x, ry, z in ((0, -90, zb - .22), (L, 90, 0)):                            # its two ends; the gallery is open there
        with k.at(x, 0, z, ry=ry): poly(k, rect(0, 0, DEEP + .22, HS), [], wall_, 0, lm=8); foot(k, 0, DEEP + .22, .012, .6, 0, seed + 4, 2.4)
def desk4(k):
    """a table for four with its bench, all planks, brown and worn"""
    k.box(-1.0, .70, -.21, 1.0, .735, .21, 'mt#8a5f3c', r=.004, lm=7); k.box(-.95, .52, -.17, .95, .54, .17, 'mt#6b4a30', lm=0); k.box(-.96, .56, -.20, .96, .70, -.185, 'mt#7a5436', lm=0); k.box(-1.0, .41, .40, 1.0, .44, .64, 'mt#8a5f3c', r=.004, lm=7)
    for x in (-.88, 0, .88): [k.box(x - .025, 0, z - .025, x + .025, h, z + .025, 'mt#6b4a30', lm=0, skip='yY') for z, h in ((-.17, .70), (.16, .70), (.43, .41), (.61, .41))]; k.box(x - .02, .10, -.17, x + .02, .15, .61, 'mt#6b4a30', lm=0)
def room(k, x0, x1, z0, z1, seed, lm=8):
    """what stands in a class-room: the blackboard on its left wall, the desk before it, two files of six tables, a red strip, two fans, two tubes; guessed, as such rooms were"""
    g = np.random.default_rng(seed); zm = (z0 + z1) / 2
    with k.at(x0, 0, zm, ry=90):
        k.box(-1.72, .95, .01, 1.72, 2.22, .05, 'mt#7a5436', skip='z', lm=0); pic(k, -1.66, 1.01, 1.66, 2.16, 'den', .054, 20); k.box(-1.66, .92, .05, 1.66, .95, .13, 'mt#7a5436', lm=0); pic(k, -1.45, 2.42, 1.45, 2.78, 'bangron', .012, 14)
        with k.at(1.55, 0, 1.05): k.box(-.6, .72, -.3, .6, .76, .3, 'mt#8a5f3c', r=.004, lm=8); k.box(-.57, .12, -.28, .57, .72, -.25, 'mt#7a5436', lm=4); [k.box(q - .03, 0, z - .03, q + .03, .72, z + .03, 'mt#6b4a30', lm=0, skip='yY') for q in (-.55, .55) for z in (-.25, .25)]
        with k.at(1.55, 0, .45, ry=180): k.box(-.20, .42, -.2, .20, .45, .2, 'mt#8a5f3c', lm=0); k.box(-.20, .70, .17, .20, .92, .20, 'mt#8a5f3c', lm=0); [k.box(q - .02, 0, z - .02, q + .02, .92 if z > 0 else .42, z + .02, 'mt#6b4a30', lm=0, skip='yY') for q in (-.18, .18) for z in (-.18, .18)]
    for i in range(5):
        for s in (-1, 1):
            with k.at(x0 + 2.35 + i * .98 + g.normal(0, .025), FL, zm + s * 1.52 + g.normal(0, .03), ry=90 + g.normal(0, .8)): desk4(k)
    for t in (.33, .72):
        with k.at(x0 + (x1 - x0) * t, HS, zm, ry=90): k.box(-.62, -.10, -.04, .62, -.03, .04, 'pl#e2e2dc', lm=0); k.box(-.58, -.13, -.016, .58, -.10, .016, 'glow', lm=0)
    for t in (.52, .88):
        with k.at(x0 + (x1 - x0) * t, HS, zm):
            k.cyl((0, -.42, 0), (0, 0, 0), .014, 'pl#dcdcd4', n=6); k.lathe([(1e-3, -.55), (.09, -.53), (.10, -.46), (.03, -.42)], 'pl#dcdcd4', 9)
            for a in (17, 137, 257):
                with k.at(0, -.49, 0, ry=a): k.box(.1, -.004, -.06, .62, .004, .06, 'pl#dcdcd4', lm=0)
def furnish(k, n, seed):
    for r in range(n // 2): room(k, r * 2 * BAY + .10, (r + 1) * 2 * BAY - .10, -DEEP, -.2, seed + r)

# ── the house of two storeys with the bay in its middle, and the stage before it ──
AW, AD, F1, F2, TOP, BX0, BX1, BZ = 12.2, 12.8, 3.80, 7.30, 8.0, 4.15, 8.65, 1.3      # (its front, 12.8 m, looks west; the bay 4.5 m wide, standing out 1.3)
def house(k, new=False):
    w = 'vang' if not new else 'vangmoi'; tr = 'trang#efe6cc'; W1 = [(1.45, 1.45, 2.80, 2.78), (10.0, 1.45, 11.35, 2.78)]; W2 = [(1.45, 5.05, 2.80, 6.55), (10.0, 5.05, 11.35, 6.55)]; door = (5.75, F1, 7.05, 6.20)
    with k.at(**face('W', 0, 0)):
        hs = [rect(*q) for q in W1 + W2] + [rect(*door)]; wall(k, rect(0, 0, AD, TOP), hs, w, .22, None, 13, None, 10)
        for q in W1: panes(k, *q); hood(k, q[0] - .32, q[2] + .32, q[3] + .16, .55)
        for q in W2: panes(k, *q); hood(k, q[0] - .32, q[2] + .32, q[3] + .14, .5); leaves(k, *q, 172, 168, z=.03)
        k.quad((door[0], F1, -.2), (door[2], F1, -.2), (door[2], door[3], -.2), (door[0], door[3], -.2), DARK, lm=4); leaves(k, *door, 160, 150, z=.02)
        k.box(BX0, 0, 0, BX1, F1 - .12, BZ, w, skip='zyY', lm=14); k.box(BX0, F1 - .12, 0, BX1, F1, BZ, w, skip='zy', lm=14, mats=dict(Y='terracotta#b09a86'))      # the bay: blind below, its roof the balcony
        for x0, z0, x1, z1 in ((BX0, BZ - .14, BX1, BZ), (BX0, 0, BX0 + .14, BZ - .14), (BX1 - .14, 0, BX1, BZ - .14)): k.box(x0, F1, z0, x1, 4.50, z1, w, skip='yY', lm=14)
        k.box(BX0 - .12, 4.50, 0, BX1 + .12, 4.60, BZ + .12, tr, lm=8, skip='z'); k.box(BX0 - .06, 4.60, 0, BX1 + .06, 4.74, BZ + .06, tr, lm=8, skip='zy') if 0 else (k.box(BX0 - .06, 4.60, BZ - .18, BX1 + .06, 4.74, BZ + .06, tr, lm=8, skip='y'), [k.box(a, 4.60, 0, b, 4.74, BZ - .18, tr, lm=6, skip='yzZ') for a, b in ((BX0 - .06, BX0 + .18), (BX1 - .18, BX1 + .06))])
        if not new:
            pic(k, BX0 + .16, 3.72, BX1 - .16, 4.20, 'chu', BZ + .008, 20); run(k, BX0 + .02, BX0 + .62, .52, 4.46, BZ + .010); run(k, BX1 - .30, BX1 - .02, 1.4, 4.46, BZ + .010)
            with k.at(BX0, 0, 0, ry=-90): run(k, .25, 1.25, .1, 4.3, .010)
            k.box(BX0 - 1.12, .79, 0, BX0 - .02, 1.70, .035, 'mt#54402f', skip='z', lm=0); pic(k, BX0 - 1.09, .82, BX0 - .05, 1.67, 'bang', .037, 26); k.box(BX1 + .02, .79, 0, BX1 + 1.12, 1.70, .035, 'mt#54402f', skip='z', lm=0); pic(k, BX1 + .05, .82, BX1 + 1.09, 1.67, 'bang', .037, 26)
        for x in (3.35, 9.75): lampcup(k, x, 3.62)
        with k.at(10.35, 3.45, .02, ry=-14): horn(k)
        with k.at(2.5, 4.55, .02, ry=16): horn(k)
        foot(k, 0, BX0, .012, .7, 0, 3); foot(k, BX1, AD, .012, .7, 0, 5); [run(k, x, x + .5, 3.0, TOP - .05) for x in (.05, 3.3, 9.0, 12.2)]
        for i, x in enumerate((4.5, 5.0, 7.75, 8.3)):                            # pots along the balcony's edge
            with k.at(x, 4.74 if 0 else F1, BZ - .42): k.lathe([(.09, 0), (.13, .02), (.17, .24), (.18, .26), (.15, .26), (.14, .22)], 'terracotta#a8674a', 9); pot(k, .95 + .2 * (i % 2), i)
    for side, x, z, L, dr in (('N', AW, 0, AW, True), ('S', 0, AD, AW, True), ('E', AW, AD, AD, False)):
        with k.at(**face(side, x, z)):
            n = 4; s = L / n; q1 = [(s * i + s / 2 - .62, 1.45, s * i + s / 2 + .62, 2.78) for i in range(n) if not (dr and i == 1)]; q2 = [(s * i + s / 2 - .62, 5.05, s * i + s / 2 + .62, 6.55) for i in range(n)]; d = [(s * 1.5 - .7, .30, s * 1.5 + .7, 2.78)] if dr else []
            wall(k, rect(0, 0, L, TOP), [rect(*q) for q in q1 + q2 + d], w, .22, None, 9, None, 8)
            for q in q1 + q2: panes(k, *q); hood(k, q[0] - .3, q[2] + .3, q[3] + .15, .48)
            for i, q in enumerate(q2): leaves(k, *q, *((172, 170) if (i + len(side)) % 3 else (0, 0)), z=.03)
            for q in d: leaves(k, *q, 0, 0, 'canhn', -.12); k.box(q[0] - .5, q[3] + .15, 0, q[2] + .5, q[3] + .27, .95, GREY, skip='z', lm=6); k.box(q[0] - .3, 0, 0, q[2] + .3, .15, .72, GREY, skip='zy', lm=6); k.box(q[0] - .3, .15, 0, q[2] + .3, .30, .40, GREY, skip='zy', lm=6)
            foot(k, 0, L, .012, .75, 0, ord(side)); [run(k, x_, x_ + .5, 2.9, TOP - .05) for x_ in (.05, L * .5 - .25, L - .55)]
    # moulding under the roof's low wall, the roof, the house over its stair
    for a, y0, y1, o in ((0, 7.18, 7.30, .16), (1, TOP - .02, TOP + .10, .07)):
        k.box(-o, y0, -o, AW + o, y1, 0, tr, lm=6); k.box(-o, y0, AD, AW + o, y1, AD + o, tr, lm=6); k.box(-o, y0, 0, 0, y1, AD, tr, lm=6, skip='zZ'); k.box(AW, y0, 0, AW + o, y1, AD, tr, lm=6, skip='zZ')
    if not new:
        t = .14; k.quad((0, F2 + .02, AD), (AW, F2 + .02, AD), (AW, F2 + .02, 0), (0, F2 + .02, 0), 'terracotta#9a7a68', lm=4)
        for q in ((0, 0, AW, t), (0, AD - t, AW, AD), (0, t, t, AD - t), (AW - t, t, AW, AD - t)): k.box(q[0], F2, q[1], q[2], TOP, q[3], 'grey', lm=4, skip='y')
        k.box(4.6, F2, 4.9, 7.3, F2 + 2.3, 8.0, 'vang', lm=6, skip='yY'); k.box(4.35, F2 + 2.3, 4.65, 7.55, F2 + 2.45, 8.25, GREY, lm=5)
def pot(k, h, seed):
    """something green in a pot"""
    g = np.random.default_rng(seed + 40)
    for _ in range(9):
        a = g.uniform(0, 6.3); l = h * g.uniform(.5, 1.); q = np.linspace(0, 1, 4); d = np.array([math.cos(a), 0, math.sin(a)]); s = np.cross(d, [0, 1, 0]); c = np.array([[d * (l * .55 * u ** 1.4) + [0, .22 + l * (u - .35 * u * u), 0] + s * w * .035 * math.sin(math.pi * min(.97, u + .12)) for w in (-1, 1)] for u in q]); k.net(c, 'blade#6f9a5a', two=False, lm=0)
SX0, SX1, SZ0, SZ1, SH = 4.02, 8.78, 1.3, 3.25, .52
def stage(k):
    """half a metre high, faced and yellow once, its floor of patterned tiles; before it the pole between two green irons"""
    with k.at(**face('W', 0, 0)):
        k.box(SX0, 0, SZ0, SX1, SH, SZ1, 'vang', lm=14, skip='zyY'); k.quad((SX0, SH, SZ1), (SX1, SH, SZ1), (SX1, SH, SZ0), (SX0, SH, SZ0), 'hoa', lm=12); k.box(SX0 - .03, SH - .06, SZ1 - .02, SX1 + .03, SH + .004, SZ1 + .035, 'trang#d8cba8', lm=6)
        foot(k, SX0, SX1, SZ1 + .012, SH * .95, 0, 1, 1.6)
        with k.at(SX0, 0, SZ0, ry=-90): foot(k, 0, SZ1 - SZ0, .012, SH * .9, 0, 2, 1.9)
        with k.at(SX1, 0, SZ1, ry=90): foot(k, 0, SZ1 - SZ0, .012, SH * .9, 0, 4, 1.9)
        for x0, x1 in ((.1, 2.55), (10.15, AD - .1)):                            # beds of brick along the wall, clipped green in them
            k.box(x0, 0, .02, x1, .50, 1.15, 'vang', lm=10, skip='zyY'); k.box(x0 - .03, .44, 1.0, x1 + .03, .52, 1.19, 'trang#d8cba8', lm=6); k.quad((x0, .46, 1.0), (x1, .46, 1.0), (x1, .46, .02), (x0, .46, .02), 'dat', lm=4); foot(k, x0, x1, 1.162, .44, 0, 7, 1.7)
def pole(k, x, z, h, col, flag=True, low=.45):
    k.cyl((x, 0, z), (x, h, z), .034, col, r1=.026, n=8); [k.box(x - .045, 0, z + s * .085 - .02, x + .045, .78, z + s * .085 + .02, 'mt#1f5a3c', lm=0) for s in (-1, 1)]; k.box(x - .03, .30, z - .07, x + .03, .34, z + .07, 'mt#1f5a3c', lm=0); k.ball(x, h + .03, z, .05, 'mt#c9a23a', 8, 6)
    if flag:                                                                     # it hangs in no wind, in long folds, toward the yard
        U, V = np.linspace(0, 1, 13), np.linspace(0, 1, 9); Q = np.array([[(x - .04 - (.55 * u + .10 * v) * (1 - .25 * v), h - .06 - .95 * v - .62 * u ** 1.25, z + .10 * math.sin(u * 9 + v * 1.7) * (.25 + u) - .05 * u) for u in U] for v in V]); k.net(Q, 'redflag', lm=0, two=False)
        c = Q[4, 6]; e, f = nrm(Q[4, 7] - Q[4, 5]), nrm(Q[3, 6] - Q[5, 6]); n = nrm(np.cross(e, f)); R = .20
        for s in (1, -1): pts = np.array([c + n * s * .012 + (e * math.sin(i * math.pi / 5) * s + f * math.cos(i * math.pi / 5)) * (R if i % 2 == 0 else R * .4) for i in range(10)]); k.add(np.r_[[c + n * s * .012], pts], np.tile(n * s, (11, 1)), np.zeros((11, 2)), [[0, 1 + (i + 1) % 10, 1 + i] for i in range(10)], 'mt#e8c23a', None, 0)

# ── wall, gates, the keeper's room, the shed ──
EX, WX, NZ, SZ, SX, SZ2 = 16.6, -51.5, -16.6, 34.4, -6.4, 40.4; G1, G2 = (-6.95, -3.85), (14.4, 17.6)      # (its ground: from WX to EX and NZ to SZ, and west of SX as far as SZ2)
def oldwall(k, L, h=2.15, seed=1, cap=True, wire_=False, mat='vang'):
    """a run of the school's wall in its own frame, seen from both sides"""
    k.box(0, 0, -.22, L, h, 0, mat, lm=8, skip='yY'); k.box(-.0, h, -.28, L, h + .09, .06, 'concrete#8d897a', lm=5); foot(k, 0, L, .012, .85, 0, seed, 2.8); n = max(1, int(L / 5)); g = np.random.default_rng(seed)
    for i in range(int(L / 3.1)): x = g.uniform(0, max(.1, L - .7)); run(k, x, x + g.uniform(.4, .75), h - g.uniform(.8, 1.7), h + .0)
    with k.at(L, 0, -.22, ry=180): foot(k, 0, L, .012, .85, 0, seed + 2, 2.8)
    for i in range(int(L / 3.4) + 1): x = min(L - .12, .12 + i * 3.4); k.box(x - .16, 0, -.30, x + .16, h + .14, .08, mat, lm=5, skip='y')
    if wire_:
        for i in range(int(L / 2.6) + 1): k.cyl((min(L, i * 2.6), h, -.11), (min(L, i * 2.6), h + .55, .02), .012, 'mt#6a5a4a', n=4)
        [k.cyl((0, h + y, -.11 + y * .24), (L, h + y, -.11 + y * .24), .004, 'mt#5a5046', n=3, caps=False) for y in (.18, .34, .5)]
def gatepost(k, x, h=2.7, w=.46): k.box(x - w / 2, 0, -w, x + w / 2, h, 0, 'vang', lm=10, skip='yY'); k.box(x - w / 2 - .07, h, -w - .07, x + w / 2 + .07, h + .10, .07, 'trang#d8cba8', lm=5); prism(k, [(-w - .02, h + .10), (.02, h + .10), (-w / 2, h + .34)], x - w / 2 - .02, x + w / 2 + .02, 'trang#d8cba8', 0); foot(k, x - w / 2, x + w / 2, .012, .8, 0, 3)
def irongate(k, w, h, col='mt#4a7560'):
    """a leaf from its hinge along x: sheet below, bars above"""
    k.box(0, .08, -.02, w, h * .56, .02, col, lm=8); [k.box(x, .06, -.03, x + .05, h, .03, col, lm=0) for x in (0, w - .05)]; [k.box(0, y, -.03, w, y + .05, .03, col, lm=0) for y in (.06, h * .56, h - .05)]; n = max(3, int(w / .13)); [k.cyl((.05 + (w - .1) * i / n, h * .58, 0), (.05 + (w - .1) * i / n, h - .03, 0), .009, col, n=4, caps=False) for i in range(1, n)]
    k.box(0, .30, .021, w, .33, .03, col, lm=0); [k.box(q[0], q[1], -.026, q[2], q[3], .026, 'mt#7a4a30', lm=0) for q in ((.06, .08, w - .06, .11),)]
def walls(k):
    with k.at(**face('E', EX, 0)):                                               # along the lane: x runs north, 0 is this house's front line
        S = [(-SZ, -G2[1]), (-G2[0], .2), (-G1[0], -NZ)]
        for i, (a, b) in enumerate(S):
            with k.at(a): oldwall(k, b - a, 2.2, 11 + i, wire_=True)
        for (z0, z1), sign in ((G1, True), (G2, False)):
            a, b = -z1, -z0; gatepost(k, a - .02); gatepost(k, b + .02); w = (b - a - .5) / 2
            with k.at(a + .23, 0, -.23, ry=(100 if sign else 0)): irongate(k, w, 2.35, 'mt#4a7560' if sign else 'mt#3a5c4b')
            with k.at(b - .23, 0, -.23, ry=180 - (62 if sign else 0)): irongate(k, w, 2.35, 'mt#4a7560' if sign else 'mt#3a5c4b')
            if sign: m = (a + b) / 2; k.box(m - 1.95, 2.98, -.16, m + 1.95, 3.96, -.10, 'mt#6a6f70', lm=0); pic(k, m - 1.92, 3.0, m + 1.92, 3.94, 'cong', -.095, 26); [k.box(x - .03, 2.5, -.2, x + .03, 3.9, -.16, 'mt#4a4f50', lm=0) for x in (m - 1.6, m + 1.6)]
    with k.at(**face('N', EX, NZ)): oldwall(k, 6.4, 2.2, 21)
    with k.at(**face('N', -26.2, NZ)): oldwall(k, -26.2 - WX, 2.2, 23)
    with k.at(**face('W', WX, NZ)): oldwall(k, SZ2 - NZ, 2.2, 25)
    with k.at(**face('S', WX, SZ2)): oldwall(k, SX - WX, 2.2, 27)
    with k.at(**face('E', SX, SZ2)): oldwall(k, SZ2 - SZ, 2.2, 28)
    with k.at(**face('S', 7.4, SZ)): oldwall(k, EX - 7.4, 2.2, 29)
def keeper(k, w='vang'):
    """the keeper's room by the gate, its window to the lane (its place: Google's picture of 9/2018; that it stood in his years is a guess)"""
    x0, x1, z0, z1, h = 13.7, EX, -3.36, -.2, 2.75
    with k.at(**face('E', x1, z1)): wall(k, rect(0, 0, z1 - z0, h), [rect(.9, 1.0, 2.1, 2.1)], w, .2, None, 11); panes(k, .9, 1.0, 2.1, 2.1, -.1, 2); grille(k, .9, 1.0, 2.1, 2.1, -.03); foot(k, 0, z1 - z0, .012, .8, 0, 2)
    with k.at(**face('N', x1, z0)): wall(k, rect(0, 0, x1 - x0, h), [rect(1.5, 0, 2.4, 2.1)], w, .2, None, 10); k.quad((1.5, 0, -.18), (2.4, 0, -.18), (2.4, 2.1, -.18), (1.5, 2.1, -.18), DARK, lm=0); leaves(k, 1.5, 0, 2.4, 2.1, 165, 0, 'canhn')
    with k.at(**face('W', x0, z0)): wall(k, rect(0, 0, z1 - z0, h), [rect(.9, 1.0, 2.1, 2.1)], w, .2, None, 8); panes(k, .9, 1.0, 2.1, 2.1, -.1, 2)
    with k.at(**face('S', x0, z1)): poly(k, rect(0, 0, x1 - x0, h), [], w, 0, lm=8)
    k.box(x0 - .35, h, z0 - .35, x1 + .35, h + .14, z1 + .35, GREY, lm=6); k.lamp('bulb', 0, (x1 + .25, 2.5, z0 + 1.), r=.05)
SHED = (13.4, 16.3, .9, 13.2)
def shed(k):
    """a lean-to of fibre-cement sheets on thin posts along the wall: where the pupils' bicycles stood (guessed: a dark strip there in 2002, bicycles under roofs at the edge of his pictures)"""
    x0, x1, z0, z1 = SHED; n = 5
    for i in range(n + 1): z = z0 + (z1 - z0) * i / n; k.cyl((x0 + .1, 0, z), (x0 + .1, 2.12, z), .032, 'mt#5f6a62', n=6); k.cyl((x0 + .02, 2.12, z), (x1, 2.42, z), .022, 'mt#5f6a62', n=5)
    [k.cyl((x, y, z0 - .1), (x, y, z1 + .1), .02, 'mt#5f6a62', n=5) for x, y in ((x0 + .1, 2.15), ((x0 + x1) / 2, 2.29), (x1 - .1, 2.43))]; a, b = np.array([x0 - .3, 2.13, 0]), np.array([x1 + .05, 2.47, 0])
    k.quad(a + [0, 0, z1 + .2], b + [0, 0, z1 + .2], b + [0, 0, z0 - .2], a + [0, 0, z0 - .2], 'tin#a7a79c', lm=7); k.quad(b + [0, -.02, z1 + .2], a + [0, -.02, z1 + .2], a + [0, -.02, z0 - .2], b + [0, -.02, z0 - .2], 'tin#8f8f84', lm=5)
def shed_bikes(k):
    x0, x1, z0, z1 = SHED; rank(k, 14.95, z0 + .4, 0, .52, 23, 0, 7, gap=.80)

# ── the yard: slabs before the house, smooth cement round them, earth under the trees by the canal ──
"""the trees of his years (x, z, kind, height): the two rows by his pictures, the grove in the west and along the wall from the air"""
TREES = [(-2.6, 1.0, 'bang-lang', 6.2), (-3.0, 3.6, 'bang-lang', 5.6), (-3.1, 10.0, 'bang-lang', 6.0), (-2.7, 12.4, 'phuong', 7.4),
 (-21.6, -6.4, 'bang-lang', 6.8), (-15.4, -5.9, 'phuong', 6.6), (-9.0, -6.3, 'bang-lang', 7.0), (-1.4, -5.2, 'bang-lang', 6.4), (6.4, -6.2, 'phuong', 7.6),
 (-24.2, 2.6, 'sao-den', 15.5), (-23.2, 12.6, 'xa-cu', 14.), (-25.4, 20.2, 'xa-cu', 13.), (-14.6, 21.6, 'phuong', 8.6), (-6.4, 21.8, 'bang', 8.2), (3.2, 20.6, 'phuong', 9.4), (10.4, 17.2, 'xa-cu', 13.5),
 (-31.0, -12.0, 'xa-cu', 14.5), (-38.2, -12.6, 'xa-cu', 13.), (-46.6, -11.8, 'muong', 11.), (-43.2, -6.2, 'muong', 12.), (-49.2, -2.4, 'xa-cu', 13.), (-48.6, 7.2, 'xa-cu', 14.), (-49.4, 16.6, 'muong', 11.5), (-48.8, 26.2, 'xa-cu', 13.5), (-49.0, 36.0, 'bang', 9.), (-33.6, -4.2, 'xa-cu', 15.), (-40.6, 1.6, 'xa-cu', 14.), (-32.4, 6.8, 'muong', 11.5), (-42.8, 10.2, 'xa-cu', 15.), (-34.8, 15.6, 'xa-cu', 13.5), (-41.4, 20.4, 'muong', 12.), (-32.6, 23.2, 'bang', 9.), (-42.6, 29.4, 'xa-cu', 14.), (-30.4, 37.2, 'bang', 9.), (-19.6, 37.6, 'nhan', 8.), (17.35, 8.2, 'da', 15.), (14.6, 28.6, 'nhan', 8.), (17.75, -9.7, 'muong', 11.5)]
BEDS = [t for t in TREES if t[0] > -26 and t[0] < 13]
def ground(k, trees=BEDS, slab='san', kerb='vang'):
    g = [(-24., -5.2, 0., 23.4, slab, 9), (-28., -8.65, 16.6, -5.2, 'xm', 9), (-28., -5.2, -24., 23.4, 'xm', 7), (0., -5.2, 16.6, 0., 'xm', 7), (12.2, 0., 16.6, 12.8, 'xm', 7), (0., 12.8, 16.6, 23.4, 'xm', 7), (-28., 23.4, 16.6, 25.65, 'xm', 8), (10., NZ - .1, 16.6, -8.65, 'xm', 7), (WX - .2, NZ - .1, -28., 25.65, 'dat', 5), (WX - .2, 25.65, -36., 40.5, 'dat', 5), (-36., 33.5, -6.3, 40.5, 'dat', 4), (-28., NZ - .1, -26., -8.65, 'dat', 5), (7.2, 25.65, 16.6, 34.5, 'xm#b5ad9c', 5), (16.6, NZ - .1, 16.95, 34.5, 'xm#cfc6b6', 5)]
    for x0, z0, x1, z1, m, lm in g:
        L = np.array([(x0, z1), (x1, z1), (x1, z0), (x0, z0)]); k.quad(*[(a, 0., b) for a, b in L], m, [(a, -b) for a, b in L], lm)
    for x, z, kind, h in trees:                                                  # a low square kerb round each trunk that stands in the cement
        s = .62 if h < 9 else .85; H = .22
        for a, b, c, d in ((-s, -s, s, -s + .12), (-s, s - .12, s, s), (-s, -s + .12, -s + .12, s - .12), (s - .12, -s + .12, s, s - .12)): k.box(x + a, 0, z + b, x + c, H, z + d, kerb, lm=8, skip='y')
        k.quad((x - s, .14, z + s), (x + s, .14, z + s), (x + s, .14, z - s), (x - s, .14, z - s), 'dat', lm=5)
    if slab == 'san': k.quad((-17.6, .003, 1.4), (-15.1, .003, 1.4), (-15.1, .003, -.4), (-17.6, .003, -.4), 'xm#d8d0c0', lm=7); k.quad((-9.4, .003, 15.7), (-6.5, .003, 15.7), (-6.5, .003, 13.9), (-9.4, .003, 13.9), 'xm#cfc6b4', lm=7)      # (places mended with cement)
def bench(k, L=2.2): k.box(-L / 2, .40, -.15, L / 2, .44, .15, WOOD, r=.004, lm=8); [k.box(x - .03, 0, -.13, x + .03, .40, .13, WOOD, lm=0, skip='yY') for x in (-L / 2 + .15, L / 2 - .15)]; k.box(-L / 2 + .12, .30, -.13, L / 2 - .12, .38, -.105, WOOD, lm=0)
def stonebench(k): k.box(-.65, .38, -.19, .65, .46, .19, 'xm#e6e0d2', r=.01, lm=8); [k.box(x - .06, 0, -.15, x + .06, .38, .15, 'grey', lm=0, skip='yY') for x in (-.45, .45)]
def drum(k):
    """the school's drum on its stand"""
    with k.at(0, 1.02, 0, rx=90):
        with k.at(0, -.36, 0): k.lathe([(.27, 0), (.33, .16), (.35, .36), (.33, .56), (.27, .72)], 'mt#6e3323', 16, sharp=()); k.disc(.268, .721, 'mt#d8c39a', 16); k.disc(.268, -.001, 'mt#d8c39a', 16, False); [k.lathe([(.276, y), (.283, y + .02), (.278, y + .04)], 'mt#2a1c14', 16) for y in (.03, .65)]
    for x in (-.36, .36): k.box(x - .03, 0, -.03, x + .03, 1.25, .03, WOOD, lm=0); k.box(x - .03, 0, -.32, x + .03, .06, .32, WOOD, lm=0)
    k.box(-.36, 1.2, -.025, .36, 1.25, .025, WOOD, lm=0); k.box(-.36, .55, -.025, .36, .59, .025, WOOD, lm=0)
R1 = dict(side='S', x=-26., z=-10.4); R2 = dict(side='N', x=7.2, z=27.4); N1, N2 = 10, 12
NO1, NO2 = (0, 1, 2, 3, 4), (5, 6, 7, None, None, None)
def lights(k):
    with k.at(**face('N', AW, 0)): bulblamp(k, 9.4, 3.05, .02)
    with k.at(**face('W', 0, 0)): bulblamp(k, 1.32, 4.15, .02, .6)
def xua(k):
    ground(k); house(k); stage(k); walls(k); keeper(k); shed(k)
    lights(k)
    with k.at(**face(**R1)): row(k, N1, NO1, 3)
    with k.at(**face(**R2)): row(k, N2, NO2, 9)
    with k.at(**face('W', 0, 0)): pole(k, 6.62, 3.62, 4.9, 'mt#2a6a48')
    with k.at(9.3, FL, -9.55, ry=8): drum(k)
    for x, z, ry in ((-19.4, -8.1, 2), (-12.2, -8.15, -1), (-3.6, -8.1, 3)):
        with k.at(x, 0, z, ry=ry): bench(k)
    for x, z, ry in ((-22.4, 6.8, 92), (-23.6, 16.4, 88), (-10.6, 20.9, 0), (-1.6, 20.7, 4), (7.4, 20.4, -3)):
        with k.at(x, 0, z, ry=ry): stonebench(k)
    with k.at(8.7, 0, -7.6): [k.box(-.35 + .23 * (i % 3) + .02 * (i // 3 % 2), .07 * (i // 6), -.12 + .12 * (i // 3 % 2), -.14 + .23 * (i % 3) + .02 * (i // 3 % 2), .07 * (i // 6) + .065, -.01 + .12 * (i // 3 % 2), 'mt#a5563c', lm=0) for i in range(24)]      # (bricks left at the edge of the yard: his picture of 2005)
    hedges(k)
def hedges(k):
    """clipped green in the two beds by the stage: dark, waist-high over their wall"""
    g = np.random.default_rng(4)
    with k.at(**face('W', 0, 0)):
        for x0, x1 in ((.2, 2.45), (10.25, AD - .2)):
            n = int((x1 - x0) * 150); 
            for i in range(n):
                p = np.array([g.uniform(x0, x1), .50 + .85 * g.random() ** .7, g.uniform(.12, .95)]); s = g.uniform(.07, .14); a = g.uniform(0, 6.3); u = np.array([math.cos(a), g.uniform(-.3, .3), math.sin(a)]) * s; v = nrm(np.cross(u, g.normal(0, 1, 3))) * s; f = nrm(np.cross(u, v)); f = f if f[1] > 0 else -f
                k.add([p - u - v, p + u - v, p + u + v, p - u + v], [nrm(f + [0, .8, .4])] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]], 'mass#b7c79a', None, 0)
def xua_lop(k):
    with k.at(**face(**R1)): furnish(k, N1, 100)
    with k.at(**face(**R2)): furnish(k, N2, 200)
    shed_bikes(k)
def le(y):
    def f(k):
        with k.at(**face('W', 0, 0)):
            pic(k, BX0 + .20, SH + .02, BX1 - .20, 3.36, 'le' + y, BZ + .05, 22); k.cyl((BX0 + .12, 3.39, BZ + .05), (BX1 - .12, 3.39, BZ + .05), .014, 'mt#2a2a2a', n=5); [k.cyl((x, 3.36, BZ + .05), (x, 3.44, BZ + .01), .006, 'mt#2a2a2a', n=3) for x in np.linspace(BX0 + .3, BX1 - .3, 8)]
        for x, z, ry in ((-5.2, 4.2, 90), (-5.2, 8.7, 90)):
            with k.at(x, 0, z, ry=ry): bench(k, 2.6)
    return f

# ── what was built between 2005 and 10/2008: from the air, and from the lane in 9/2018; what the pictures do not reach is guessed ──
TREES2 = [(-2.8, 1.2, 'bang-lang', 7.4), (-3.0, 12.0, 'bang', 9.), (-9.2, 13.4, 'bang-lang', 5.4), (-19.1, 17.6, 'bang-lang', 5.8), (3.4, 20.0, 'phuong', 9.8), (10.6, 17.4, 'xa-cu', 14.5), (17.35, 8.2, 'da', 16.), (17.75, -9.7, 'muong', 12.5), (14.6, 28.6, 'nhan', 9.), (-26.0, 1.4, 'xa-cu', 15.), (-25.4, 12.6, 'xa-cu', 15.5), (-27.6, 21.0, 'xa-cu', 14.),
 (-38.2, -3.2, 'xa-cu', 14.5), (-46.8, -9.6, 'muong', 12.), (-49.2, -1.4, 'xa-cu', 14.), (-48.6, 8.2, 'xa-cu', 15.), (-49.4, 17.6, 'muong', 12.5), (-48.8, 27.2, 'xa-cu', 14.5), (-33.6, 4.6, 'xa-cu', 16.), (-41.6, 5.2, 'muong', 12.5), (-34.4, 13.2, 'xa-cu', 15.), (-42.8, 13.4, 'xa-cu', 16.), (-40.4, 21.8, 'muong', 13.), (-33.0, 23.4, 'bang', 10.), (-42.6, 29.4, 'xa-cu', 15.), (-41.0, 36.4, 'xa-cu', 14.)]
BEDS2 = [t for t in TREES2 if -28 < t[0] < 13]
GR = 'mt#4f7a66'; H3 = 3.55
def stairwell(k, x0, x1, nf, wall_, seed):
    """the stairs of such a block, in a bay of its own open to the gallery on every floor: two flights a storey, up along the right wall, back along the left, a landing before the back wall, a green rail between them. Guessed: the bay is, the rest is as such schools have it"""
    a, c = x0 + .11, x1 - .11; m = (a + c) / 2; top = .35 + nf * H3; n, t = 11, .28; q = H3 / (2 * n); Z0 = -1.15; ZL = Z0 - (n - 1) * t; ZB = ZL - 1.35; step = 'concrete#e6e1d4'
    with k.at(a, 0, 0, ry=90): poly(k, rect(0, .35, -ZB, top), [], wall_, 0, lm=6); foot(k, 0, -ZB, .012, .7, .35, seed)
    with k.at(c, 0, ZB, ry=-90): poly(k, rect(0, .35, -ZB, top), [], wall_, 0, lm=6); foot(k, 0, -ZB, .012, .7, .35, seed + 1)
    with k.at(0, 0, ZB): poly(k, rect(a, .35, c, top), [], wall_, 0, lm=6)
    k.quad((a, .352, 0), (c, .352, 0), (c, .352, ZB), (a, .352, ZB), 'xm#d8d2c4', lm=5); k.quad((c, top - .02, 0), (a, top - .02, 0), (a, top - .02, ZB), (c, top - .02, ZB), 'trang#e9e3d2', lm=3)
    O = [rect(x0 + .3, .35 + f * H3, x1 - .3, .35 + f * H3 + 2.75) for f in range(nf)]; poly(k, rect(a, .35, c, top), O, wall_, -.16, True, lm=4); [reveal(k, h, 0, -.16, wall_, 0) for h in O]
    def rail(x, y, z, d, s, h=.92):
        """along a flight: from its lowest tread's edge, d: which way it climbs"""
        k.cyl((x, y + h, z), (x, y + s * q + h, z + d * (s - 1) * t), .026, GR, n=6); k.cyl((x, y + .12, z), (x, y + s * q + .12, z + d * (s - 1) * t), .013, GR, n=5, caps=False); [k.box(x - .008, y + j * q, z + d * (j - .5) * t - .008, x + .008, y + (j + .4) * q + h, z + d * (j - .5) * t + .008, GR, lm=0, skip='yY') for j in range(1, s)]
    for f in range(nf - 1):
        y = .35 + f * H3; y1 = y + n * q; y2 = y + H3
        prism(k, [(Z0, y)] + [p for j in range(n - 1) for p in ((Z0 - j * t, y + (j + 1) * q), (Z0 - (j + 1) * t, y + (j + 1) * q))] + [(ZL, y1), (ZL, y1 - .30), (Z0 - .42, y)], m + .05, c, step)
        prism(k, [(ZL, y1 - .14), (ZL, y1)] + [p for j in range(n - 1) for p in ((ZL + j * t, y1 + (j + 1) * q), (ZL + (j + 1) * t, y1 + (j + 1) * q))] + [(Z0, y2), (Z0, y2 - .30), (ZL + .38, y1 - .14)], a, m - .05, step)
        if not f:                                                                 # (under the landing on the ground floor: walled up, a low door, where brooms are kept)
            with k.at(a, 0, ZL): poly(k, rect(0, y, m - a, y1 - .14), [], wall_, 0, lm=5); pic(k, .55, y, 1.25, y + 1.45, 'canh#8fbfa6', .02, 8)
        k.box(a, y1 - .14, ZB, c, y1, ZL, step, lm=4, skip='xXz'); k.box(a, y2 - .20, Z0, c, y2, -.16, step, lm=4, skip='xXZ'); rail(m + .02, y, Z0, -1, n); rail(m - .02, y1, ZL, 1, n)
    y = .35 + (nf - 1) * H3; k.box(m, y + .98, Z0 - .02, c, y + 1.03, Z0 + .03, GR, lm=0); k.box(m, y + .10, Z0 - .01, c, y + .13, Z0 + .02, GR, lm=0); [k.box(x - .008, y, Z0 - .008, x + .008, y + 1., Z0 + .008, GR, lm=0, skip='yY') for x in np.arange(m + .06, c, .13)]
def floors3(k, L, D, nf, nb, seed, wall_='vangmoi', gal=2.05, stair=()):
    """a school of the years after 2005: class-rooms behind an open gallery on every floor, a roof of grey-blue sheets; its front looks to z+, the gallery's edge lies at z `gal`"""
    b = L / nb; top = .35 + nf * H3; tr = 'trang#f4efe2'
    k.box(0, 0, 0, L, .35, gal, 'xm#d8d2c4', lm=5, skip='yz'); k.box(b * (nb // 2) - 1.4, 0, gal, b * (nb // 2) + 1.4, .18, gal + .6, 'xm#cfc8ba', lm=4, skip='yz')
    for f in range(nf):
        y = .35 + f * H3; H = []
        for i in range(nb):
            x = i * b
            if i in stair: continue
            H += [(x + .45, y, x + 1.45, y + 2.4), (x + 2.0, y + .95, x + b - .55, y + 2.4)] if i % 2 == 0 else [(x + .55, y + .95, x + b - 2.0, y + 2.4), (x + b - 1.45, y, x + b - .45, y + 2.4)]
        poly(k, rect(0, y, L, y + H3 - .45), [rect(*q) for q in H] + [rect(i * b + .3, y, (i + 1) * b - .3, y + 2.75) for i in stair], wall_, 0, lm=8); k.quad((0, y + H3 - .47, 0), (L, y + H3 - .47, 0), (L, y + H3 - .47, gal), (0, y + H3 - .47, gal), tr, lm=3) if 0 else k.box(0, y + H3 - .45, 0, L, y + H3, gal, tr, lm=5, skip='zxX', mats=dict(Y='xm#cfc9bb'))
        for i in range(1, nb, 4): x = i * b + b / 2; tubelamp(k, x, y + H3 - .46, gal * .45)
        for a, c, d, e in H:
            reveal(k, rect(a, c, d, e), 0, -.12, wall_, 0)
            if c == y: pic(k, a, c, (a + d) / 2, e, 'canh#8fbfa6', -.08, 8); pic(k, (a + d) / 2, c, d, e, 'canh#8fbfa6', -.08, 8)
            else:
                k.quad((a, c, -.12), (d, c, -.12), (d, e, -.12), (a, e, -.12), 'gl#2b3538', lm=5); n = max(2, round((d - a) / .55)); frame(k, a, c, d, e, .05, .05, GR, -.06); [k.box(a + (d - a) * j / n - .025, c, -.11, a + (d - a) * j / n + .025, e, -.06, GR, lm=0) for j in range(1, n)]; k.box(a, c + 1.0, -.11, d, c + 1.05, -.06, GR, lm=0)
                for u in np.arange(a + .14, d - .05, .14): k.box(u - .006, c, -.045, u + .006, e, -.033, 'mt#dfe0d8', lm=0, skip='yYxX')
        if f: k.box(0, y, gal - .14, L, y + .62, gal, 'vangmoi', lm=8, skip='y'); k.box(-.03, y + .62, gal - .17, L + .03, y + .70, gal + .03, tr, lm=4); [k.box(0, y + q, gal - .09, L, y + q + .035, gal - .05, GR, lm=0) for q in (.80, .92, 1.04)]; [k.box(i * b / 2 - .02, y + .70, gal - .09, i * b / 2 + .02, y + 1.06, gal - .05, GR, lm=0) for i in range(2 * nb + 1)]
    for i in stair: stairwell(k, i * b, (i + 1) * b, nf, wall_, seed + i)
    for i in range(nb + 1): x = min(max(i * b, .19), L - .19); k.box(x - .19, 0, gal - .38, x + .19, top, gal + .02, 'vangmoi#fff2cf', lm=6, skip='yY')
    # its ends and its back, windows at the back, the roof
    poly_ = lambda h, w_: rect(0, 0, w_, h)
    with k.at(0, 0, -D, ry=-90): poly(k, poly_(top + .5, D), [], 'trang', 0, lm=6); [run(k, q, q + .6, top - 2.6, top + .4) for q in (.6, D * .6)]
    with k.at(L, 0, 0, ry=90): poly(k, poly_(top + .5, D), [], 'trang', 0, lm=6); [run(k, q, q + .6, top - 2.8, top + .4) for q in (1.2, D * .7)]; foot(k, 0, D, .012, .9, 0, seed)
    with k.at(L, 0, -D, ry=180):
        W = [(i * b + b / 2 - .8, .35 + f * H3 + .95, i * b + b / 2 + .8, .35 + f * H3 + 2.35) for f in range(nf) for i in range(nb)]; poly(k, poly_(top + .5, L), [rect(*q) for q in W], 'trang', 0, lm=4)
        for q in W: k.quad((q[0], q[1], -.12), (q[2], q[1], -.12), (q[2], q[3], -.12), (q[0], q[3], -.12), 'gl#2b3538', lm=3); reveal(k, rect(*q), 0, -.12, 'trang', 0); k.box((q[0] + q[2]) / 2 - .03, q[1], -.11, (q[0] + q[2]) / 2 + .03, q[3], -.06, GR, lm=0)
    k.box(-.15, top, gal - .15, L + .15, top + .5, gal + .15, tr, lm=6, skip=''); k.box(-.15, top, -D - .15, L + .15, top + .5, -D + .1, tr, lm=4); k.box(-.15, top, -D + .1, .1, top + .5, gal - .15, tr, lm=4, skip='zZ'); k.box(L - .1, top, -D + .1, L + .15, top + .5, gal - .15, tr, lm=4, skip='zZ')
    zc = (gal - D) / 2; hw = (gal + D) / 2 + .35; y0, y1 = top + .42, top + .42 + hw * .26
    for s in (1, -1):
        q = [(-.45, y0, zc + s * hw), (L + .45, y0, zc + s * hw), (L + .45, y1, zc), (-.45, y1, zc)]; k.quad(*(q if s > 0 else [q[1], q[0], q[3], q[2]]), SHEET, lm=4)
    for x, s in ((-.45, -1), (L + .45, 1)): p = [(x, y0, zc - hw), (x, y0, zc + hw), (x, y1, zc)]; p = p if s < 0 else p[::-1]; k.add(p, [(s, 0, 0)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]], 'mt#8f9a9e', None, 0)
SHEET = 'tin#7d8f99'
def hiproof(k, x0, z0, x1, z1, y, h, over=.5, mat=SHEET):
    a, b, c, d = x0 - over, z0 - over, x1 + over, z1 + over; m = min(c - a, d - b) / 2; ux0, ux1 = (a + m, c - m) if c - a > d - b else ((a + c) / 2,) * 2; uz0, uz1 = (b + m, d - m) if d - b > c - a else ((b + d) / 2,) * 2
    A, B, C, D_ = (a, y, d), (c, y, d), (c, y, b), (a, y, b); U, V, W_, X_ = (ux0, y + h, uz1), (ux1, y + h, uz1), (ux1, y + h, uz0), (ux0, y + h, uz0)
    k.quad(A, B, V, U, mat, lm=4); k.quad(B, C, W_, V, mat, lm=4); k.quad(C, D_, X_, W_, mat, lm=4); k.quad(D_, A, U, X_, mat, lm=4); k.box(a, y - .12, b, c, y, d, 'mt#c9cdc9', lm=3, skip='Y')
def newgate(k):
    """the way in as it was in 9/2018: a narrow gate in a porch, the school's name over it, boards along the wall"""
    with k.at(**face('E', EX, 0)):
        for i, (a, b) in enumerate([(-SZ, -G2[1]), (-G2[0], .2), (7.2, -NZ)]):
            with k.at(a): oldwall(k, b - a, 2.3, 31 + i, wire_=False, mat='vangmoi')
        a, b = -G2[1], -G2[0]; gatepost(k, a - .02); gatepost(k, b + .02); w = (b - a - .5) / 2
        with k.at(a + .23, 0, -.23): irongate(k, w, 2.35, 'mt#24503c')
        with k.at(b - .23, 0, -.23, ry=180): irongate(k, w, 2.35, 'mt#24503c')
        k.box(3.42, 0, -.24, 4.0, 2.7, 0, 'vangmoi', lm=8, skip='y'); k.box(5.8, 0, -.24, 7.2, 2.7, 0, 'vangmoi', lm=8, skip='y'); k.box(3.4, 2.7, -1.5, 7.3, 2.85, .55, 'trang', lm=6)
        with k.at(4.0, 0, -.12, ry=60): irongate(k, .86, 2.3, 'mt#2c5c46')
        with k.at(5.8, 0, -.12, ry=170): irongate(k, .86, 2.3, 'mt#2c5c46')
        k.box(3.55, 2.95, .1, 7.2, 3.85, .16, 'mt#6a6f70', lm=0); pic(k, 3.6, 2.98, 7.15, 3.82, 'cong', .165, 24)
        for i, x in enumerate((7.35, 8.85)): k.box(x, .55, .02, x + 1.35, 2.15, .06, 'mt#2f5a4a', lm=0); pic(k, x + .04, .59, x + 1.31, 2.11, 'notice', .064, 16)
def nay(k):
    ground(k, BEDS2, 'xm#e6e0d2', 'trang'); house(k, True); lights(k); hiproof(k, 0, 0, AW, AD, TOP + .10, 1.7); newgate(k); keeper(k, 'vangmoi'); shed(k)
    with k.at(**face('N', EX, NZ)): oldwall(k, 2.2, 2.2, 21, mat='vangmoi')
    with k.at(**face('W', WX, NZ)): oldwall(k, SZ2 - NZ, 2.2, 25)
    with k.at(**face('S', WX, SZ2)): oldwall(k, SX - WX, 2.2, 27)
    with k.at(**face('E', SX, SZ2)): oldwall(k, SZ2 - SZ, 2.2, 28)
    with k.at(**face('S', SX, SZ)): oldwall(k, EX - SX, 2.2, 29)
    with k.at(-42.9, 0, -8.6): floors3(k, 57.3, 7.9, 3, 14, 5, stair=(4, 10))
    with k.at(-7.4, 0, 27.3, ry=180): floors3(k, 29.4, 12.8, 2, 7, 6, stair=(6,))
    # the stage under its sheet before the northern house, the pole beside it
    k.box(-17.4, 0, -6.55, -6.2, .55, -3.3, 'terrapink', lm=8, skip='y'); k.box(-17.4, .55, -6.5, -6.2, 3.1, -6.42, 'mt#2a4a8a', lm=8)
    for x in (-17.1, -11.8, -6.5): k.cyl((x, .55, -3.6), (x, 3.55, -3.6), .05, 'mt#e4e6e2', n=7); k.cyl((x, .55, -6.3), (x, 3.9, -6.3), .05, 'mt#e4e6e2', n=6); k.cyl((x, 3.9, -6.3), (x, 3.5, -3.3), .03, 'mt#e4e6e2', n=5)
    k.quad((-17.9, 3.50, -3.0), (-5.7, 3.50, -3.0), (-5.7, 3.96, -6.55), (-17.9, 3.96, -6.55), 'tin#e9e6da', lm=6); k.quad((-5.7, 3.47, -3.0), (-17.9, 3.47, -3.0), (-17.9, 3.93, -6.55), (-5.7, 3.93, -6.55), 'tin#cfccc0', lm=4)
    pole(k, -4.6, -4.2, 8.4, 'mt#d9dcda')
    for x, z, ry in ((-20.6, 6.8, 92), (-20.6, 12.4, 88), (-10.6, 21.4, 0), (-1.6, 21.2, 4), (7.4, 20.8, -3)):
        with k.at(x, 0, z, ry=ry): stonebench(k)
    hedges(k)
    with k.at(**face('W', 0, 0)):
        for x0, x1 in ((.1, 2.55), (10.15, AD - .1)): k.box(x0, 0, .02, x1, .50, 1.15, 'vangmoi', lm=8, skip='zyY'); k.quad((x0, .46, 1.15), (x1, .46, 1.15), (x1, .46, .02), (x0, .46, .02), 'dat', lm=4)

# ── the sign over the mouth of ngõ 210 at Đội Cấn: seen in 4/2017; since when it hung there, and whether one did in his years, no picture says ──
MOUTH = ((63.59, -89.34), (67.49, -89.12))
def bien(k):
    """two steel posts banded red and white, the school's name on a board across them, a small plate with the lane's number"""
    (x0, z0), (x1, z1) = MOUTH; L = math.hypot(x1 - x0, z1 - z0)
    with k.at(x1, 0, z1, ry=math.degrees(math.atan2(z1 - z0, -(x1 - x0)))):          # (its face to the street, to the north: x runs west)
        for x in (0, L):
            k.cyl((x, 0, 0), (x, 4.75, 0), .045, 'mt#c9ccca', n=8); [k.cyl((x, .25 + i * .5, 0), (x, .5 + i * .5, 0), .0475, 'mt#b8352c', n=8, caps=False) for i in range(4)]; k.cyl((x, 0, 0), (x, .03, 0), .12, 'mt#6a6e6c', n=8)
        k.box(-.05, 3.62, .05, L + .05, 4.66, .09, 'mt#6f7676', lm=0); pic(k, -.03, 3.64, L + .03, 4.64, 'cong', .094, 14); [k.box(-.05, y, -.02, L + .05, y + .05, .05, 'mt#7d8482', lm=0) for y in (3.7, 4.5)]
        k.lamp('bulb', 0, (L * .7, 6.8, 3.4), r=.16)                                  # (what the street's lamps give it by night)
        pic(k, L - .30, 2.55, L + .30, 2.95, 'ngo', .062, 20); k.box(L - .31, 2.54, .046, L + .31, 2.96, .06, 'mt#dfe4e6', lm=0)
