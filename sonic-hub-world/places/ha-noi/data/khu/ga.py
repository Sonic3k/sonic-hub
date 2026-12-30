"""python3 ga.py : Hà Nội station, its forecourt, its yard and the line up to Cửa Nam and down to Khâm Thiên → ../../world/khu/ga.json

Read from: the open map (outlines of the station's parts, all its tracks, the platforms' edges of today), the aerial pictures of 30/3/2000, 5/11/2002, 24/5/2004, 13/10/2008, 22/6 and 5/12/2009, 9/2/2010, 19/6/2012, 3/11/2013
and April 2015 turned so that the tracks run level (EVIDENCE.md): where the roofs on the old platforms stood, how the forecourt was parked, when the long roof over platform one, the raised platforms and the two covered walkways came."""
import sys; from lay import *
S_, F_ = np.array([.4463, .8949]), np.array([.8949, -.4463]); O = np.array([2744.4, -136.])               # along the tracks to the south, out toward the street, the middle of the front
at = lambda u, v: O + S_ * u + F_ * v; q = lambda *p: ring(*[c for u, v in zip(p[::2], p[1::2]) for c in at(u, v)]); rc = lambda u0, v0, u1, v1: q(u0, v0, u1, v0, u1, v1, u0, v1)
uv = lambda p: np.stack([(np.asarray(p, float) - O) @ S_, (np.asarray(p, float) - O) @ F_], -1)
E_ = lambda u: float(np.interp(u, [-58, -13, 0, 17, 23, 62, 80], [22.4, 21.9, 21.5, 21.5, 21.2, 20.3, 20.3]))      # where the forecourt ends, over the street: the kerb of the city's roadway. Nothing of the station's stands beyond (places/ha-noi/checks-ground.mjs)
LIFT = 2014.72                                                                                            # autumn 2014: the platforms raised (street picture of 26/9/2014: the front still old; aerial of 24/9/2014: dug up)
MOMENTS = [(1998, 1999), (2010, 2012.5), (LIFT, 2016)]
# ── the piece of the city that is the quarter's ──
road = unary_union([g for i in range(11, 16) for j in range(-4, 4) if f'{i}_{j}' in SQ for ty, _, g in city(f'{i}_{j}') if ty == 0]).buffer(.05)
RAILS = [i for i, (n, t) in W.items() if t.get('railway') == 'rail' and len(n) > 1 and (lambda p: p[:, 0].min() < 600 and p[:, 0].max() > -500 and np.abs(p[:, 1]).max() < 132)(uv(way(i)))]
MAIN = q(-150, -4.6, -97, -4.6, -97, 28, 80, 28, 80, -4, 131, -4, 131, -24, 200, -27.5, 262, -27.5, 330, -31, 403, -32, 403, -39.5, 330, -43, 262, -52, 216, -68, 165, -86, 110, -102, 60, -114, 20, -121, -200, -121, -226, -102, -262, -70, -290, -52, -330, -37, -385, -18, -395, -14, -385, -5, -330, -22, -290, -27, -200, -26, -186, -24, -150, -22)
LINE = unary_union([LineString(way(i)).buffer(4.6, cap_style=2) for i in RAILS]).intersection(unary_union([q(-505, -60, -380, -60, -380, 120, -505, 120), q(395, -60, 600, -60, 600, 10, 395, 10)]))
own = solid(solid(unary_union([MAIN, LINE.buffer(.3)]).difference(road), 30).buffer(.09, join_style=2), 30); own = max(parts(own), key=lambda g: g.area) if len(parts(own)) == 1 else own
G = Ground(); G.add(own, 7, 7, 2, net=2)
# the forecourt: asphalt; from 2015 pale slabs. Before the wings a strip of green till the front was done up
G.add(rc(-97, -4.6, 80, 28), 0, 0, 0, net=2); G.add(rc(-58, 4.6, 78, 26), 6, 24, 1, net=2, frm=LIFT + .4)
for a, b in ((-56, -17), (17, 48)): G.add(rc(a, 2.8, b, 5.0), 5, 17, 14, net=0, to=LIFT)
G.add(rc(-57.6, -6.2, 57, 2.4), 6, 21, 40, net=2); G.add(rc(-15.5, 2.3, 15.5, 6.2), 6, 21, 40, net=2)                                # the way under the canopy, three steps up
G.add(rc(-149.3, -19.8, -57.4, -4.7), 6, 8, 40, net=2); G.add(rc(-57.4, -19.4, 126.4, -2.9), 6, 8, 39, net=2); G.add(rc(-14, -25, 14, 0), 6, 28, 40, net=2)     # what lies under the houses
# platforms: low ones of patterned tiles; raised in the autumn of 2014, a dark surface, joined across the tracks at both ends
ISL = [(-42.2, -48.1, -178, 116), (-55.5, -61.3, -178, 116), (-67.6, -73.8, -168, 116), (-80.9, -87.4, -152, 100)]; H0, H1 = 36, 98
G.add(rc(-178, -31.5, 116, -18.6), 6, 23, 40, net=2, to=LIFT); G.add(rc(-178, -26.4, 116, -18.6), 6, 23, 40, net=2, frm=LIFT).add(rc(-159.6, -31.6, 94.3, -26.4), 6, 24, H1, net=2, frm=LIFT)
for v1, v0, a, b in ISL: G.add(rc(a, v0, b, v1), 6, 23, H0, net=2, to=LIFT).add(rc(-181, v0, 117, v1), 6, 24, 13, net=2, frm=LIFT).add(rc(-159.6, v0, 94.3, v1), 6, 24, H1, net=2, frm=LIFT)      # (they slope down at both ends: khu/ga/san.js)
for a, b in ((-188, -180), (117.5, 125.5)): G.add(rc(a, -96, b, -26), 6, 30, 9, net=2, to=LIFT).add(rc(a + (3 if a < 0 else -2.5), -91, b + (3 if a < 0 else -2.5), -26), 6, 24, 13, net=2, frm=LIFT)
for v1, v0 in ((-31.5, -42.2), (-48.1, -55.5), (-61.3, -67.6), (-73.8, -80.9)): G.add(rc(9, v0, 19, v1), 6, 8, 10, net=2, to=LIFT)                             # slabs between the rails before the hall's doors: one crossed on foot
G.add(rc(-223, -97.4, 71, -94.7), 6, 30, 30, net=2)                                                                                 # the narrow platform by track eleven
G.add(unary_union([q(-240, -121, -160, -121, -170, -112, -235, -112), q(40, -119, 110, -103, 118, -96, 60, -107)]), 5, 17, 6, net=2)
def stone(h, l): return (30, 0, 26, 30) if h[2] - l[2] >= 20 else (9, 1, 14, 9) if h[2] - l[2] >= 7 else None
seed = lambda *a: float(np.modf(abs(math.sin(sum(v * k for v, k in zip(a, (12.9898, 78.233, 37.719)))) * 43758.5453))[0])
def trees():
    """rows [x, z, sort, height, throw, from, to]"""
    out = []; add = lambda u, v, k, h, a=0, b=9999: out.append([*np.round(at(u, v), 1).tolist(), k, h, round(seed(u, v), 2), a, b])
    for u in np.arange(-54, -18, 5.4): add(u, 3.9, 9 if int(u) % 2 else 8, 3.4 + 1.4 * seed(u), 0, LIFT)
    for u in np.arange(19, 48, 5.4): add(u, 3.9, 9 if int(u) % 2 else 8, 3.2 + 1.4 * seed(u), 0, LIFT)
    add(-70, 7.5, 1, 12.5, 2005); add(-90, 15, 1, 12); add(74, 3, 2, 8, 0, 2009)
    for u, v in ((-232, -116), (-221, -119), (-208, -114), (-196, -118), (-184, -116), (-173, -119), (46.7, -115.6), (60, -112), (74, -109), (88, -106), (101, -101)): add(u, v, [1, 5, 2][int(seed(u) * 3)], 8 + 5 * seed(v))
    add(-152, -24, 5, 9); add(121, -21, 1, 10)
    add(7.7, 56.8, 11, 14.5, 0, 2015.5); return out          # the banyan before the northern corner of Trần Hưng Đạo: there in September 2014, gone by January 2017
def rows():
    """[thing, x, over the street, z, angle, size, tone, from, to]"""
    out = []; ang = lambda du, dv: round(float(math.atan2(*(lambda d: (-d[0], d[1]))(S_ * du + F_ * dv))), 3)
    add = lambda k, u, v, y=0., du=0, dv=1, a=0, b=9999, s=1.: out.append([k, *(lambda p: (round(float(p[0]), 2), y, round(float(p[1]), 2)))(at(u, v)), ang(du, dv), s, 0, a, b])
    for u in (-64, -22.6, 24, 66): add('cot3', u, 19.5, 0)
    for u in (-64, -22, 24, 66): add('cot3', u, 3.4 if abs(u) > 60 else 7.6, 0, b=LIFT) if abs(u) > 60 else None
    for v, us in ((-45.2, range(-165, 120, 34)), (-58.4, range(-150, 120, 34)), (-70.7, range(-160, 120, 38)), (-84.1, range(-140, 100, 38))):
        for u in us: add('cotsan', u, v, .36, b=LIFT); u % 2 == 0 and add('ghesan', u + 9, v, .36, 0, 1, b=LIFT); add('ghesan', u + 12, v, .98, 0, 1, a=LIFT); add('thung', u + 5, v + 1.8, .36, b=LIFT); add('thung', u + 5, v + 1.6, .98, a=LIFT)
    for u in range(-215, 140, 52): add('cotcao', u, -98.8 if u < 60 else -96, .02)
    for u in range(-52, 57, 9): add('cocdo', u, 7.0, 0, a=2005, b=LIFT) if abs(u) > 16 else None
    for u in np.arange(-15, 15.5, 2.5): add('cocda', u, 7.4, 0, a=LIFT + .4)
    for u in np.arange(-56, 78, 3.4): add('cocda', u, E_(u) - .4, .01, a=LIFT + .4) if abs(u) > 17 else None
    # the waiting hall and the hall of tickets: rows of steel seats
    for v in (-16.6, -14.9, -12.1, -10.4): [add('ghesat', u, v, .4, 0, 1 if v in (-16.6, -12.1) else -1) for u in np.arange(-46, -20, 2.35)]
    for u in np.arange(19.5, 46, 2.35): add('ghesat', u, -7.1, .4, 0, -1)
    for u in (-5.6, -3.2, 3.4, 5.8): add('ghesat', u, -14.6, .4, 0, 1)
    for u, v, du in ((-30, -22.8, 1), (-33, -23.1, 1), (30, -22.6, -1), (61, -22.8, 1), (64.5, -22.4, 1), (-72, -23.2, 1)): add('xekeo', u, v, .4, du, .12)
    for u, v in ((-90, -23.4), (-86.4, -23.2), (-93.6, -23.5), (-82, -23.3), (84, -22.8), (88, -23)): add('thungxe', u, v, .4, 1, .04, b=2018)
    # cyclos drawn up before the forecourt, fewer from year to year; bicycles against the wall of the wings
    for k, (u, v, du, dv) in enumerate(((-13.5, -1.7, .3, 1), (-11.9, -1.4, .25, 1), (-10.2, -1.8, .4, 1), (9.8, -1.5, -.2, 1), (11.5, -1.9, -.35, 1), (13.1, -1.4, -.3, 1), (-8.4, -1.4, .3, 1), (15.0, -1.7, -.3, 1), (-54, 8.6, 1, .3), (-51.2, 8.9, 1, .2), (52, 9.2, -1, .3))): add('xichlo', u, v if v > 0 else E_(u) + v, 0, du, dv, b=[2008.5, 2005, 2003, 2008.5, 2004, 2002][k % 6])
    return out
def folk(RW):
    """[who or what, x, z, the way it looks, over the street, when, from, to, more]"""
    out = []; me = lambda du, dv: round(float(math.atan2(*(lambda d: (d[0], -d[1]))(S_ * du + F_ * dv))), 3)
    add = lambda what, u, v, du, dv, y=0., w=7, a=0, b=9999, **k: out.append([what, *np.round(at(u, v), 2).tolist(), me(du, dv), round(y, 2), w, a, b, *([k] if k else [])])
    sit = ['s_phone', 's_old', 's_back', 's_tea', 's_phone', 's_eat']; stand = ['t_wait', 't_call', 't_hip', 't_wait', 't_wait']
    for v, d in ((-16.6, 1), (-14.9, -1), (-12.1, 1), (-10.4, -1)):
        for u in np.arange(-46.9, -20, .59):
            if seed(u, v) < .34: add(sit[int(seed(v, u) * 5)], u, v, 0, d, .42, w=[7, 6, 4, 3, 7][int(seed(u + 1, v) * 5)])
    for u in np.arange(18.6, 46, .59):
        if seed(u, 7) < .42: add(sit[int(seed(u, 8) * 5)], u, -7.1, 0, -1, .42, w=[7, 6, 3, 7][int(seed(u, 9) * 4)])
    for u in (22, 26.4, 30.8, 35.2, 39.6): [add(stand[int(seed(u, k) * 5)], u + .25 * math.sin(k * 3), -14.6 + k * .85, 0, -1, .4, w=7 if k < 2 else 3) for k in range(1 + int(seed(u, 3) * 4))]
    for u, v, du, dv in ((-6, -7, 1, -.4), (-5, -6.4, -1, .3), (2.5, -10, 0, 1), (8, -5.6, -.5, -1), (7.2, -6.3, .8, .8), (-9.6, -17, .2, 1), (4.1, -19.2, 0, -1), (-1.4, 3.6, .3, 1), (6.4, 4.3, -.4, 1), (-8.8, 4.6, .9, .6), (11.2, 3.2, -.2, 1), (-28, .6, 0, 1), (33, .8, .3, 1)): add(stand[int(seed(u, v) * 5)], u, v, du, dv, .4)
    # on the platforms, waiting with their bags; on a low platform some sit on theirs
    for v, n in ((-28.6, 26), (-45, 15), (-58.6, 12), (-70.6, 7)):
        for k in range(n):
            u = -120 + 220 * seed(k, v); y = lambda t: (.4 if v > -31 else .36) if t < LIFT else (.98 if v < -26.4 else .4)
            for a, b in ((0, LIFT), (LIFT, 9999)): add(stand[int(seed(k, v, 2) * 5)], u, v + 1.6 * (seed(v, k) - .5), seed(k) - .5, 1 if seed(k, 5) < .5 else -1, y(a), w=[7, 4, 6, 3][int(seed(k, 6) * 4)], a=a, b=b)
            if seed(k, v, 9) < .3: add(sit[int(seed(k, 4) * 5)], u + 1.2, v, 1, .2, .38, w=6, b=LIFT); add('stool', u + 1.2, v, 0, 1, .36, w=6, b=LIFT)
    # tea and bread by the canopy, those who carry one off by motorbike, sellers with a pole
    for u, v, du, dv in ((-60.5, 9, 0, 1), (71, 6.5, .2, 1), (-24, E_(-24) - 1.4, 0, -1), (47.4, E_(47) - 1.4, 0, -1)):      # (the last two in a gap between the cars, at the kerb: stalls)
        d = np.array([du, dv]) / math.hypot(du, dv); e = np.array([-d[1], d[0]]); p = lambda a, b: (u + e[0] * a + d[0] * b, v + e[1] * a + d[1] * b); add('tea', *p(0, 0), *d, .01, w=7); add('parasol', *p(.1, -.35), 0, 1, .01, w=3); add('s_seller', *p(0, -.62), *d, .01); add('stool', *p(0, -.62), 0, 1, .01)
        for a, b in ((-.8, .7), (.05, .95), (.85, .65)): add('stool', *p(a, b), 0, 1, .01); seed(u, a) < .8 and add(sit[int(seed(a, u) * 6)], *p(a, b), *-(e * a + d * b), .01)
    for u, v, du, dv, b in ((-12.7, -2.9, .4, 1, 2008.5), (-9.4, -3, -.5, 1, 2005), (10.7, -3.1, .3, 1, 2008.5), (12.3, -2.7, -.6, .6, 2004), (-52.6, 7.4, 1, .6, 2004)): add(stand[int(seed(u) * 5)], u, v if v > 0 else E_(u) + v, du, dv, .01, w=7, b=b)
    for u in np.arange(-47, -20, 1.7): seed(u, 11) < .5 and add('bike', u, 6.6, .1, 1, .01, w=7, b=[2001, 2004][int(seed(u, 12) * 2)])
    for u in np.arange(21, 47, 1.7): seed(u, 11) < .4 and add('bike', u, 6.6, -.1, 1, .01, w=7, b=[2001, 2003][int(seed(u, 12) * 2)])
    return out
def crowd():
    """those who wait for the train that calls, by its side on platform one, and those who have just come before the doors, their luggage beside them: striped bags in the early years, cases on wheels later → rows, folk"""
    W, F = [], []; ang = lambda du, dv: round(float(math.atan2(*(lambda d: (-d[0], d[1]))(S_ * du + F_ * dv))), 3); me = lambda du, dv: round(float(math.atan2(*(lambda d: (d[0], -d[1]))(S_ * du + F_ * dv))), 3); stand = ['t_wait', 't_call', 't_hip', 't_wait', 't_wait', 't_wait']; P2 = lambda u, v: [round(float(c), 2) for c in at(u, v)]
    def one(u, v, du, dv, eras, w):
        F_k = stand[int(seed(u, v, 1) * 6)]; bag = seed(u, v, 2) < .72; e = np.array([-dv, du]) / math.hypot(du, dv)
        for a, b, y in eras:
            F.append([F_k, *P2(u, v), me(du, dv), round(y, 2), w, a, b])
            if bag:
                x, z = P2(u + e[0] * .52 + du * .12, v + e[1] * .52 + dv * .12); n = seed(u, v, 3)
                for k, p, q in ((('tuidua', a, min(b, 2006)), ('vali', max(a, 2006), b)) if n < .8 else (('vali', a, b),)): p < q and W.append([k, x, round(y, 2), z, ang(du + .3 * (n - .5), dv), 1, ['#2f4f7a', '#7a2f33', '#3a3d40', '#4a6a4c', '#6a4f3a'][int(seed(u, v, 4) * 5)] if k == 'vali' else 0, p, q])
    for k in range(38):
        u = -66 + 3.55 * k + 1.7 * seed(k, 31); v = -30.2 + 2.6 * seed(k, 32) ** 2; side = seed(k, 33)
        one(u, v, *((0, -1) if side < .62 else (1, -.3) if side < .82 else (-1, -.2)), ((0, LIFT, .4), (LIFT, 9999, .98)), [7, 7, 3, 5, 6, 7][int(seed(k, 34) * 6)])
        if side > .7: one(u + 1.1, v + .3, -.9, -.5, ((0, LIFT, .4), (LIFT, 9999, .98)), 7)
    for k in range(16):
        u = -13 + 27 * seed(k, 41); v = 7.4 + 5.5 * seed(k, 42); one(u, v, seed(k, 43) - .5, -1 if seed(k, 44) < .6 else 1, ((0, 9999, .01),), [7, 5, 3, 7, 6][int(seed(k, 45) * 5)])
    return W, F
def stalls():
    """[car or not, x, z, the way it looks, when, from, to]: what stands in the forecourt, as the aerial pictures have it: a few cars and many motorbikes in 2000, two full rows of cars from 2008, the middle kept free from 2015"""
    out = []; ang = lambda du, dv: round(float(math.atan2(*(lambda d: (d[1], d[0]))(S_ * du + F_ * dv))), 3); add = lambda c, u, v, du, dv, a=0, b=9999: out.append([c, *np.round(at(u, v), 2).tolist(), ang(du, dv), 7, a, b])
    for u in np.arange(-57, 66, 2.75):
        r = seed(u, 1); mid = -15 < u < 17
        if not mid:
            r < .22 and add(1, u, 13.2, 0, 1, 0, 2003); r < .5 and add(1, u, 13.2 + .3 * r, 0, 1, 2003, 2007); r < .88 and u not in (-24, 47.5) and add(1, u, 17.6 + .4 * r, 0, 1 if r < .5 else -1, 2007); seed(u, 2) < .62 and add(1, u, 9.6 + .3 * r, 0, 1, 2007)
    for v in (9.0, 11.4, 16.0, 18.4, 22.2):
        for u in np.arange(67.5, 78, .72): seed(u, v) < .8 and add(0, u, v, .1, 1 if v in (9.0, 16.0, 22.2) else -1)
    for v in (11.8, 17.0):
        for u in np.arange(-74, -61, .72): seed(u, v) < .75 and add(0, u, v, .1, 1)
    for u in np.arange(-50, -18, .75): seed(u, 4) < .5 and add(0, u, 8.6, .05, 1, 0, 2006)
    for u in np.arange(20, 50, .75): seed(u, 5) < .45 and add(0, u, 8.8, -.05, 1, 0, 2006)
    for u in np.arange(-7, 6, .8): seed(u, 6) < .35 and add(0, u, 24.6, 1, .5)
    return [r for r in out if own.contains(Point(r[1], r[2]).buffer(.6))]
def coaches():
    """[track's number, u of its middle, sort, from, to]: what stands on the tracks. Rows of coaches as long as the pictures show, other places every few years"""
    V = {1: -33.3, 2: -36.6, 3: -40.4, 4: -50.1, 5: -53.8, 6: -63.2, 7: -66.4, 8: -75.6, 9: -79.4, 10: -89.6, 11: -93.2, 12: -100.4, 13: -105.6, 14: -110.2, 15: -117.0}; out = []
    ERA = [(1998, 2003, ['c98', 'c98', 'c98', 'c03']), (2003, 2007, ['c98', 'c03', 'c03', 'c09']), (2007, 2011, ['c03', 'c09', 'c09', 'c13']), (2011, LIFT, ['c13', 'c13', 'c09', 'c13']), (LIFT, 2016, ['c13', 'c13', 'c15']), (2016, 9999, ['c15', 'c13', 'c15'])]
    END = {8: (-165, 112), 9: (-150, 108), 10: (-140, 78), 11: (-150, 70), 12: (-190, 48), 13: (-190, 30), 14: (-190, 20), 15: (-190, 0)}
    for e, (a, b, kinds) in enumerate(ERA):
        for t, v in V.items():
            lo, hi = END.get(t, (-172, 110)); u = lo + 30 * seed(t, e)
            while u < hi - 21:
                n = 3 + int(seed(t, e, u) * 8); k = kinds[int(seed(e, t, u + 1) * len(kinds))]
                for _ in range(n):
                    if u > hi - 21: break
                    if not (t < 9 and u < 21 and u + 20.4 > 7) and t not in ((1, 3) if e % 2 else (2, 6)): out.append([t, round(u + 10.2, 1), k, a, b])
                    u += 20.9
                u += 18 + 46 * seed(u, t)
    return out, V
def tracks():
    L = []
    for i in RAILS:
        p = uv(np.array(LineString(way(i)).simplify(.03).coords)); l = LineString([at(u, v) for u, v in p]).intersection(own.buffer(.2)); l = l if l.geom_type == 'LineString' else None if l.is_empty else l
        for g in (l.geoms if hasattr(l, 'geoms') else [l] if l else []): g.geom_type == 'LineString' and g.length > 2 and L.append([round(float(c), 2) for p_ in g.coords for c in p_])
    return L
def through():
    """the way of the train that calls at platform one: from Khâm Thiên over track one to the street before Cửa Nam → its corners, where along it its head stands"""
    import heapq; E = {}; one = {685021701, 1217264253}
    for i in RAILS:
        ns = [n for n in W[i][0] if n in N]; p = way(i)
        for a, b, x, y in zip(ns, ns[1:], p, p[1:]): d = float(np.hypot(*(y - x))) * (.02 if i in one else 1); E.setdefault(a, []).append((b, d)); E.setdefault(b, []).append((a, d))
    pos = {n: ll2f(*N[n][:2]) for n in E}; far = lambda c: min(pos, key=lambda n: np.hypot(*(pos[n] - np.array(c)))); s, t = far((3012, 468)), far((2567, -470)); Q, seen, frm = [(0, s, None)], {}, {}
    while Q:
        d, n, p = heapq.heappop(Q)
        if n in seen: continue
        seen[n] = d; frm[n] = p
        if n == t: break
        for m, w in E[n]: m in seen or heapq.heappush(Q, (d + w, m, n))
    L = [t]
    while frm[L[-1]] is not None: L.append(frm[L[-1]])
    l = LineString([pos[n] for n in L[::-1]]).simplify(.05); C = np.array(l.coords); print('through', round(l.length), 'm, turns', round(max(abs(np.degrees(np.diff(np.unwrap(np.arctan2(*np.diff(C, axis=0).T[::-1])))))), 1), 'degrees at most'); return [round(float(v), 2) for c in C for v in c], round(l.project(Point(at(-122, -33.3))), 1)
# what faces the station across the street: outlines on the map; the old house on the southern corner of Trần Hưng Đạo, two wings under tiles, stood till 2007 (pictures of 2000, 2002 and 2004) (khu/ga/doi-dien.js)
NHA = {'tnr': 863234972, 'capital': 456868081, 'vietin': 456868078, 'goc': 1526325696, 'ld141': 710207966}
def across():
    r = lambda g: [round(float(v), 2) for c in np.array(g.exterior.coords)[:-1] for v in c]; o = {k: poly(i).simplify(.25) for k, i in NHA.items()}
    o['cu1'] = ring(2789.6, -128.6, 2851, -138.6, 2852.6, -128.7, 2791.2, -118.7); o['cu2'] = ring(2791.6, -123.5, 2798.8, -127.1, 2808.2, -108.3, 2801, -104.7)
    return {k: r(g) for k, g in o.items()}, {k: [round(v, 1) for v in r(g.buffer(1.2, join_style=2))] for k, g in o.items()}
if __name__ == '__main__':
    import time; t0 = time.time(); T = [m for _, m in MOMENTS]; SQS = squares(own, G, T, stone); TR = trees(); THRU, HEAD = through(); RW = rows(); CR = crowd(); RW += CR[0]; C, V = coaches()
    ring_ = lambda g: [round(float(v), 1) for c in np.array(g.simplify(.3).exterior.coords)[:-1] for v in c]
    D = {'rings': [ring_(g) for g in sorted(parts(own, 60), key=lambda g: -g.area)], 'squares': {k: [[a, b, packed(L)] for a, b, L in spans(MOMENTS, r)] for k, r in SQS.items()}, 'trees': [v for r in TR for v in r], 'rows': RW, 'folk': folk(RW) + CR[1], 'stalls': stalls(), 'walks': [[round(float(c), 2) for u, v in l for c in at(u, v)] for l in ([(-110, -29.5), (100, -29.5)], [(-150, -43.5), (112, -43.5)], [(-55, .4), (55, .4)], [(-60, 24), (-17, 24)], [(-12, 5.4), (12, 5.4)], [(-10, -9), (10, -9)])], 'coaches': C, 'at': V, 'lines': {'ray': tracks(), 'qua': THRU}, 'head': HEAD, **dict(zip(('nha', 'lot'), across()))}
    f = '../../world/khu/ga.json'; json.dump(D, open(f, 'w'), separators=(',', ':')); import gzip; print(len(SQS), 'squares', round(own.area), 'm2', len(D['rings']), 'rings', len(TR), 'trees', len(RW), 'things', len(D['folk']), 'people', len(D['stalls']), 'stand', len(C), 'coaches', len(D['lines']['ray']), 'tracks', os.path.getsize(f) // 1000, 'kB', len(gzip.compress(open(f, 'rb').read())) // 1000, 'kB packed', round(time.time() - t0), 's')
