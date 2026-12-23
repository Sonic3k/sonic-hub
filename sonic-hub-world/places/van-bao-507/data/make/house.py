"""Household things: lamps, fans, clocks, bottles, books, what lies about. Same conventions as things.py."""
import json; from things import *
HERE = '/home/claude/vb/make'; BOOKS = json.load(open(HERE + '/pic/books.json'))
S_, E_, N_, W_ = 0, 90, 180, -90                                                     # which way a thing looks
def north(k, x, z=0, y=0): return k.at(x, y, z)                                      # stands with its back to the north wall; x runs east
def east(k, x, z=0, y=0): return k.at(x, y, z, ry=-90)                               # back to the east wall; its own x runs south
def south(k, x, z=0, y=0): return k.at(x, y, z, ry=180)                              # back to the south wall; its own x runs west
def west(k, x, z=0, y=0): return k.at(x, y, z, ry=90)                                # back to the west wall; its own x runs north
# ── light and electricity ──
def tubelamp(k, L=1.23, y=0, on='tube'):
    """a tube on its batten, against a wall: from x 0 to L"""
    k.box(0, y, 0, L, y + .045, .038, 'white', r=.004, skip='z'); [k.box(x, y - .012, .008, x + .02, y + .03, .062, 'white', r=.004) for x in (0, L - .02)]; k.cyl((.02, y + .008, .052), (L - .02, y + .008, .052), .0135, on, n=12, caps=False); k.lamp(on, 2, (.02, y + .008, .052), (L - .04, 0, 0), r=.0135)
def downlight(k, y, on='bulb'): k.lathe([(.052, y - .004), (.05, y - .009), (.036, y - .005), (.034, y - .001)], 'grey', 20); k.disc(.034, y - .001, on, 16, up=False); k.lamp('down', 1, (-.03, y - .006, -.03), (.06, 0, 0), (0, 0, .06))
def switch(k, w=.12, h=.075, n=2, y=0):
    k.box(-w / 2, y - h / 2, 0, w / 2, y + h / 2, .009, 'pl#efece0', r=.003, skip='z'); [k.box(-w / 2 + .02 + i * (w - .04) / n, y - .014, .009, -w / 2 + .02 + (i + .82) * (w - .04) / n, y + .014, .0125, 'pl#f8f6ee', r=.002, skip='z', lm=0) for i in range(n)]
def socket(k, y=0): k.box(-.06, y - .037, 0, .06, y + .037, .009, 'pl#efece0', r=.003, skip='z'); [k.box(x - .004, y - .012, .009, x + .004, y + .012, .0095, 'dark', skip='z', lm=0) for x in (-.03, -.014, .014, .03)]
def wire(k, pts, c='1c1c1e', r=.0028, sag=0, n=14):
    P = np.array(pts, float); t = np.linspace(0, len(P) - 1, n * (len(P) - 1) + 1); i = np.clip(t.astype(int), 0, len(P) - 2); f = (t - i)[:, None]; g = lambda j: P[np.clip(j, 0, len(P) - 1)]; q = .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * f + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * f ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * f ** 3); q[:, 1] -= sag * np.sin(np.pi * f[:, 0]); k.tube(q, r, 'mt#' + c, n=5, caps=False)
# ── vessels and small things ──
def bottle(k, h, r, c, cap='d8d8d8', neck=.38, label=None, mat='gl'): 
    k.lathe([(r * .92, 0), (r, .008), (r, h * .62), (r * .9, h * .72), (r * neck, h * .86), (r * neck, h * .9)], f'{mat}#{c}', 14); k.lathe([(r * neck * 1.15, h * .9), (r * neck * 1.15, h * .99), (r * neck, h)], 'pl#' + cap, 12); k.disc(r * neck, h, 'pl#' + cap, 12)
    if label: k.lathe([(r * 1.012, h * .16), (r * 1.012, h * .5)], 'pa#' + label, 14)
def jar(k, h, r, c, cap, label=None): k.lathe([(r * .95, 0), (r, .006), (r, h * .8), (r * .92, h * .84)], 'gl#' + c, 18); k.lathe([(r * 1.03, h * .82), (r * 1.03, h * .985), (r * .96, h)], 'pl#' + cap, 18); k.disc(r * .96, h, 'pl#' + cap, 18); label and k.lathe([(r * 1.012, h * .12), (r * 1.012, h * .72)], 'pa#' + label, 18)
def bowl(k, r, h, c='f2f1ec', mat='gl', foot=.5): k.lathe([(r * foot, 0), (r * foot * 1.02, .004), (r * .8, h * .38), (r * .97, h * .85), (r, h), (r * .97, h), (r * .93, h * .85), (r * .74, h * .4), (r * .4, h * .16), (1e-4, h * .14)], f'{mat}#{c}', 22)
def plate(k, r, c='f4f3ee', mat='gl'): k.lathe([(r * .55, 0), (r * .6, .003), (r, .018), (r * .985, .02), (r * .62, .007), (1e-4, .006)], f'{mat}#{c}', 24)
def cup(k, r, h, c='f2f1ec'): k.lathe([(r * .8, 0), (r, h * .3), (r, h), (r * .93, h), (r * .92, h * .3), (1e-4, h * .1)], 'gl#' + c, 16)
def basin(k, w, d, h, c, mat='pl', t=.006, slot=None):
    """an oblong washing-up basin, a little wider above"""
    def ring(a, b, y, n=6):
        r = min(a, b) * .32; t_ = np.linspace(0, math.pi / 2, n + 1); return np.array([(sx * (a - r) + r * math.cos(u + o), y, -(sy * (b - r) + r * math.sin(u + o))) for sx, sy, o in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for u in t_])
    a, b = w / 2, d / 2; rows = [ring(a * .8, b * .78, 0), ring(a * .84, b * .82, .006), ring(a * .96, b * .95, h - .006), ring(a, b, h - .004), ring(a, b, h), ring(a * .94, b * .92, h), ring(a * .82, b * .8, .012)]; P = np.array(rows); d1 = np.roll(P, -1, 1) - np.roll(P, 1, 1); d0 = np.gradient(P, axis=0); N = nrm(np.cross(d1, d0)); k.ring(P, N, f'{mat}#{c}', lm=0); q = rows[-1]; k.add(np.r_[[[0, .012, 0]], q], np.tile([0, 1, 0], (len(q) + 1, 1)), np.r_[[[0, 0]], q[:, [0, 2]]], [[0, 1 + i, 1 + (i + 1) % len(q)] for i in range(len(q))], f'{mat}#{c}', lm=0)
def box(k, w, h, d, c, r=.003, mat='pa', y=0): k.box(-w / 2, y, -d / 2, w / 2, y + h, d / 2, f'{mat}#{c}', r=r)
def papers(k, w, d, h, n=5, seed=1, cs=('f3f1ea', 'e8eef2', 'f0e8d8', 'dfe8f0')):
    r = R(seed); y = 0
    for i in range(n):
        with k.at(r.normal(0, .012), y, r.normal(0, .012), ry=r.normal(0, 7)): t = h / n; k.box(-w / 2, 0, -d / 2, w / 2, t * .92, d / 2, 'pa#' + cs[i % len(cs)], lm=0)
        y += h / n
def bookrow(k, L, h=.22, d=.16, seed=1, lean=.06, cs=None, thick=(.01, .03), fill=1.):
    """a row of books from x 0 to L, their spines to +z at z 0: title lines, bands, a publisher's mark"""
    r = R(seed); x = 0; cs = cs or ['8a3a32', '3f5a7a', '4a6f58', 'c4b494', '7a4a62', 'd6d0c0', '34343a', 'a8683a', 'ded8c6', '5a7f96', '9a4238', 'd8b45a', '625680', 'c4c4c2', '3a6262', 'c88a94', 'ece8dc', '7a8a52']
    mixc = lambda c, k_: '%02x%02x%02x' % tuple(int(max(0, min(255, int(c[i:i + 2], 16) * k_ + (1 - k_) * 128))) for i in (0, 2, 4))
    while x < L * fill - .008:
        t = min(r.uniform(*thick) * r.choice([.7, 1, 1, 1.35]), L - x); hh = h * r.choice([.74, .8, .86, .9, .97, 1.]) * r.uniform(.98, 1.02); dd = d * r.uniform(.8, 1); c = mixc(cs[r.integers(len(cs))], r.uniform(.82, 1.08)); tilt = r.random() < lean
        lum = sum(int(c[i:i + 2], 16) for i in (0, 2, 4)) / 3; ink = ('2a2622' if lum > 120 else 'e8dfc6') if r.random() < .7 else ('b83a2a' if lum > 120 else 'e2b84a')
        with k.at(x, 0, -r.uniform(0, .018), rz=-r.uniform(2, 7) if tilt else 0):
            k.box(.0005, 0, -dd, t - .0005, hh, 0, 'pa#' + c, mats={'Y': 'pa#e9e2d0', 'y': 'pa#e9e2d0'}, lm=0); F = lambda a, b0, b_, b1, col: k.quad((a, b0, .0006), (b_, b0, .0006), (b_, b1, .0006), (a, b1, .0006), 'pa#' + col, lm=0)
            if t > .008:
                w = t * r.uniform(.22, .42); m = t / 2; y0 = hh * r.uniform(.28, .4); y1 = hh * r.uniform(.66, .84); q = y0
                while q < y1: s = r.uniform(.006, .022); F(m - w / 2, q, m + w / 2, min(q + s, y1), ink); q += s + r.uniform(.0025, .006)
                if t > .016 and r.random() < .5: q = y0 + .01; [F(m + w * .8, q + i * .02, m + w * 1.0, q + i * .02 + .013, ink) for i in range(3) if m + w < t - .001]
                if r.random() < .45: F(.0006, hh * .06, t - .0006, hh * .06 + .003, ink); F(.0006, hh * .93, t - .0006, hh * .93 + .003, ink)
                if r.random() < .5: F(m - t * .18, hh * .1, m + t * .18, hh * .1 + min(.012, t * .5), ink)
            elif r.random() < .5: F(t * .3, hh * .3, t * .7, hh * .7, ink)
        x += t + (.018 if tilt else 0)
def realbooks(k, name, w=None, d=.17, h=None, uv=None):
    """a row of the books that really stood there: x 0…w, spines at z 0"""
    b = BOOKS[name]; w0, h0 = b['w'], b['h']; w = w or w0; h = h or h0; u0, v0, u1, v1 = b['uv']; q = min(1, w / w0); u1 = u0 + (u1 - u0) * q; k.quad((0, 0, 0), (w, 0, 0), (w, h, 0), (0, h, 0), 'books', uv=[[u0, v0], [u1, v0], [u1, v1], [u0, v1]], lm=70)
    k.box(.004, 0, -d, w - .004, h * .66, -.002, 'pa#b9b0a0', skip='z', lm=0)
def flowers(k, cs, n=12, h=.2, sp=.12, seed=1, leaf='4a7a34', r=.018, y=0, leaves=1.):
    g = R(seed)
    for i in range(n):
        a = i * 2.4 + g.uniform(-.3, .3); e = math.sqrt((i + .5) / n); p = np.array([math.cos(a) * sp * e, y + h * (1.05 - .45 * e * e) * g.uniform(.85, 1.05), math.sin(a) * sp * e]); k.tube([(p[0] * .12, y, p[2] * .12), (p[0] * .5, y + (p[1] - y) * .6, p[2] * .5), p], .0018, 'leafy#' + leaf, n=4, caps=False); c = cs[i % len(cs)]
        with k.at(*p, ry=g.uniform(0, 360), rx=g.uniform(-25, 25), s=r / .018):
            k.lathe([(.003, -.006), (.012, .001), (.017, .012), (.012, .018), (.007, .013), (1e-4, .011)], 'mt#' + c, 9)
            for q in range(5): b = q * 1.2566; P = [[[math.cos(b + s_ * .5 * w_) * r_, y_, math.sin(b + s_ * .5 * w_) * r_] for s_ in (-1, 0, 1)] for r_, y_, w_ in ((.006, .002, .7), (.018, .006, 1.1), (.024, .014, .7))]; k.net(np.array(P), 'leafy#' + c, two=True)
    for i in range(int(n * 1.6 * leaves)):
        a = g.uniform(0, 6.28); e = g.uniform(.4, 1.1) * sp; yy = y + h * g.uniform(.15, .75); L = g.uniform(.04, .08); w = L * .3; c, s = math.cos(a), math.sin(a); P = [[[c * (e * .5 + t * L) - s * q * w * math.sin(math.pi * min(t + .08, 1)), yy + .025 * math.sin(math.pi * t) + abs(q) * .004, s * (e * .5 + t * L) + c * q * w * math.sin(math.pi * min(t + .08, 1))] for q in (-.5, 0, .5)] for t in np.linspace(0, 1, 5)]; k.net(np.array(P), 'leafy#' + ('3f6b2c', '5a8a3a', '4a7a34')[i % 3], two=True)
def vase(k, h, r, c, mat='gl'): k.lathe([(r * .55, 0), (r * .62, .006), (r, h * .42), (r * .82, h * .72), (r * .5, h * .9), (r * .6, h), (r * .54, h), (r * .42, h * .9)], f'{mat}#{c}', 20)
def globe(k, r=.13):
    k.lathe([(r * .75, 0), (r * .72, .012), (r * .2, .03), (.01, .05), (.008, r * .5)], 'gl#2a1a14', 18); 
    with k.at(0, r * 1.5, 0, rz=-23): k.sheet(lambda u, v: np.array([r * np.cos((v - .5) * math.pi) * np.sin(u * 2 * math.pi), r * np.sin((v - .5) * math.pi), r * np.cos((v - .5) * math.pi) * np.cos(u * 2 * math.pi)]), 28, 16, 'globe', uv='unit', lm=0); t = np.radians(np.linspace(-95, 95, 17)); k.tube([(-(r + .014) * math.cos(a), (r + .014) * math.sin(a), 0) for a in t], .005, 'brass', n=6)
def helmet(k, c, s=1.):
    with k.at(s=s): k.lathe([(.125, 0), (.135, .03), (.13, .09), (.1, .15), (.05, .18), (1e-4, .188)], 'gl#' + c, 22); k.lathe([(.115, .002), (.12, .03), (.1, .09), (1e-4, .12)][::-1], 'mt#1a1a1c', 16)
def sandal(k, c, s=1): 
    for x in (-.055, .055):
        with k.at(x, 0, 0, ry=x * 90): o = [(.038 * math.cos(a) * (1 + .12 * math.sin(a)), .125 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]; k.extrude(o, 0, .018, 'mt#' + c, lm=0); k.tube([(-.036, .016, -.01), (-.02, .045, -.03), (.02, .045, -.03), (.036, .016, -.01)], .009, 'mt#' + c, n=6)
# ── fans, water, clocks ──
def fanhead(k, r=.21, cage='c8cacb', blade='9fb0b8', hub='c8cacb', wires=48, move=None, blades=3, back='white'):
    """looks to +z, its middle at the origin"""
    for z, rr in ((.055, .0), (.0, .0)): pass
    t = np.linspace(0, 2 * math.pi, wires, endpoint=False); f = lambda q, s: (r * q, s * (.012 + .055 * math.sqrt(max(0, 1 - q ** 2.6))))
    for a in t:
        for s in (1, -1): k.tube([(f(q, s)[0] * math.cos(a + .25 * q), f(q, s)[0] * math.sin(a + .25 * q), f(q, s)[1]) for q in ((.24, .5, .75, .93, 1) if s > 0 else (.4, .75, 1))], .0011, 'me#' + cage, n=3, caps=False)
    for s in (0,): k.tube([(r * math.cos(a), r * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 41)[:-1]], .0055, 'pl#' + cage, n=6, closed=True)
    with k.at(0, 0, 0, rx=90): k.lathe([(.05, .06), (.052, .066), (.03, .072), (1e-4, .073)], 'pl#' + hub, 18); k.lathe([(1e-4, -.17), (.03, -.165), (.05, -.13), (.058, -.07), (.052, -.05)], 'pl#' + (hub if back == 'white' else back), 18)
    def bl():
        with k.at(0, 0, 0, rx=90): k.lathe([(1e-4, -.02), (.034, -.02), (.034, .025), (.026, .033), (1e-4, .035)], 'pl#' + blade, 14)
        for i in range(blades):
            a = i * 2 * math.pi / blades; P = [[[q * math.cos(a + w * (1 + .3 * (q / r))), q * math.sin(a + w * (1 + .3 * (q / r))), -.022 * (w / .62) + .004] for w in np.linspace(-.62, .62, 6)] for q in np.linspace(.03, r * .88, 6)]; k.net(np.array(P), 'pl#' + blade, two=True, thick=.002, lm=0)
    if move:
        with k.moving(move, 0, 0, 0, spin='z', kind='fan'): bl()
    else: bl()
def standfan(k, h=1.05, c='e8e8e6', cage='c8cacb', blade='9fb8c4', r=.2, move=None, yaw=0, tilt=0, base=.17):
    k.lathe([(base, 0), (base * 1.02, .012), (base * .92, .03), (.05, .05), (.03, .07), (.022, .1)], 'pl#' + c, 28); k.cyl((0, .09, 0), (0, h * .62, 0), .017, 'pl#' + c, n=12, caps=False); k.cyl((0, h * .6, 0), (0, h - .1, 0), .0115, 'chrome', n=10, caps=False); k.lathe([(.024, h * .58), (.026, h * .6), (.024, h * .64)], 'pl#' + c, 14); k.box(-.035, h - .22, -.03, .035, h - .06, .03, 'pl#' + c, r=.012)
    with k.at(0, h, .02, ry=yaw, rx=-tilt): fanhead(k, r, cage, blade, c, move=move)
    k.solid((-base, 0, -base), (base, h, base))
def mistfan(k, move=None):
    """the black fan that blows mist: a tall water tank on a round foot, the hose, the fan above (video 1:52-1:58)"""
    k.lathe([(.2, 0), (.205, .012), (.195, .03), (.13, .045), (.115, .05)], 'gl#101012', 30); k.lathe([(.112, .045), (.115, .055), (.11, .56), (.106, .66), (.09, .685), (1e-4, .69)], 'gl#131315', 28, sharp=(3,)); k.box(-.028, .4, .1, .028, .52, .114, 'gl#1c1c20', r=.004); [k.box(x - .003, y, .114, x + .003, y + .006, .1145, 'pl#9adf6a', lm=0, skip='z') for x in (-.012, .012) for y in (.43, .45, .47)]
    k.tube([(.025, .68, 0), (.025, .8, 0), (.025, .9, .0)], .011, 'chrome', n=10); k.tube([(-.05, .68, .02), (-.09, .72, .04), (-.05, .78, .05), (-.085, .84, .05), (-.03, .9, .04)], .013, 'gl#151517', n=8); k.lathe([(.03, .84), (.034, .86), (.028, .92)], 'gl#101012', 14)
    with k.at(.02, 1.02, .05): fanhead(k, .245, '7a7c80', '55585e', '1a1a1d', wires=64, move=move, back='141416')
    k.solid((-.2, 0, -.2), (.2, 1.2, .2))
def towerfan(k): 
    k.lathe([(.14, 0), (.145, .012), (.12, .03), (.05, .04)], 'pl#f0f0ee', 28); o = [(-.095, .08), (-.105, 0), (-.08, -.085), (0, -.105), (.08, -.085), (.105, 0), (.095, .08), (.05, .1), (-.05, .1)]; k.extrude(o, .04, .92, 'pl#f1f1ef', smooth=True, lm=0); k.extrude([(x * .96, z * .96) for x, z in o], .92, .935, 'gl#17181a', lm=0); [k.box(-.05 + i * .02, .22, .098, -.043 + i * .02, .78, .104, 'pl#d4d5d4', lm=0) for i in range(6)]; [k.box(-.06, .22 + i * .02, .096, .06, .2215 + i * .02, .1, 'pl#8a8c8c', lm=0) for i in range(28)]; k.box(-.045, .82, .1, .045, .87, .106, 'gl#101113', r=.004); k.solid((-.13, 0, -.13), (.13, .93, .13))
def bottle20(k, full=.8): k.lathe([(.12, 0), (.134, .01), (.135, .05), (.13, .06), (.135, .07), (.135, .13), (.13, .14), (.135, .15), (.135, .26), (.13, .285), (.095, .325), (.045, .345), (.029, .36), (.029, .385)], 'water', 26); k.lathe([(.132, .09), (.1365, .1), (.1365, .24), (.132, .25)], 'pa#e8eef4', 26, a0=-60, a1=60); k.lathe([(.1372, .15), (.1372, .19)], 'pa#c8322c', 20, a0=-36, a1=36); k.lathe([(.032, .385), (.032, .4), (1e-4, .402)], 'pl#c83a32', 14)
def cooler(k):
    """the hot and cold water stand, a bottle upside down on it"""
    k.box(-.155, .02, -.16, .155, .95, .16, 'pl#eeeeea', r=.014); k.box(-.13, .6, .155, .13, .84, .164, 'pl#d4d6d6', r=.004); k.box(-.125, .56, .15, .125, .585, .22, 'pl#c9cbcb', r=.005); k.box(-.14, .06, .157, .14, .52, .164, 'pl#e6e6e2', r=.003); [(k.box(x - .016, .735, .16, x + .016, .77, .2, 'pl#e9e9e6', r=.004), k.box(x - .013, .772, .17, x + .013, .782, .2, 'pl#' + c, r=.002), k.cyl((x, .7, .188), (x, .74, .188), .008, 'pl#e9e9e6', n=8)) for x, c in ((-.055, 'c8322c'), (.055, '2f6fc8'))]; k.lathe([(.14, .95), (.142, .965), (.12, .985), (.05, .99)], 'pl#e6e6e2', 26)
    with k.at(0, 1.33, 0, rx=180): bottle20(k)
    k.solid((-.16, 0, -.16), (.16, 1.3, .17))
def pendulum(k, faces='face1'):
    """the wall clock with a glazed case under its dial (video 1:50, 1:52)"""
    k.box(-.085, -.44, 0, .085, -.05, .05, 'mahd', r=.006); k.box(-.06, -.4, .05, .06, -.14, .052, 'gl#0e0b0a', lm=0); [k.box(x - .009, -.42, .046, x + .009, -.1, .06, 'mahd', r=.004) for x in (-.075, .075)]; o = [(-.06, -.44), (.06, -.44), (.045, -.475), (0, -.49), (-.045, -.475)]; 
    with k.at(rx=0): field(k, o, [(0, 0), (.0, .045), (.006, .05)], 'mahd')
    with k.at(0, .03, 0, rx=90): k.lathe([(.165, 0), (.168, .03), (.155, .052), (.135, .056), (.128, .045)], 'mahd', 40); 
    with k.at(0, .03, .0475): t = np.linspace(0, 2 * math.pi, 36, endpoint=False); k.add(np.stack([.13 * np.cos(t), .13 * np.sin(t), 0 * t], 1), np.tile([0, 0, 1], (36, 1)), np.stack([.5 + .5 * np.cos(t), .5 + .5 * np.sin(t)], 1), [[0, i, i + 1] for i in range(1, 35)], faces)
    with k.at(0, .03, .049): hands(k, .075, .105)
    with k.moving('pendulum', 0, -.1, .054, swing='z', kind='pendulum'): k.box(-.003, -.24, .053, .003, -.1, .055, 'brass', lm=0); 
    with k.moving('pendulum', 0, -.1, .054, swing='z', kind='pendulum'):
        with k.at(0, -.26, .054, rx=90): k.lathe([(1e-4, -.004), (.028, -.002), (.028, .002), (1e-4, .005)], 'brass', 20)
def hands(k, a, b, c='141414'):
    """a clock's hands, moved by the page: they point up"""
    with k.moving('hour', 0, 0, 0, kind='hand', turn=12): k.box(-.004, -.015, 0, .004, a, .001, 'mt#' + c, lm=0)
    with k.moving('minute', 0, 0, .0012, kind='hand', turn=1): k.box(-.003, -.018, .0012, .003, b, .002, 'mt#' + c, lm=0)
def wallclock(k, r=.15, face='face2', rim='mahd'):
    o = [((r + .035) * (1 + .1 * math.cos(4 * a) ** 2) * math.cos(a), (r + .035) * (1.12 + .1 * math.cos(4 * a) ** 2) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)]; field(k, o, [(0, 0), (0, .02), (.012, .032), (.03, .03), (.036, .02)], rim, lm=0); t = np.linspace(0, 2 * math.pi, 40, endpoint=False); k.add(np.stack([r * np.cos(t), r * np.sin(t), 0 * t + .0215], 1), np.tile([0, 0, 1], (40, 1)), np.stack([.5 + .5 * np.cos(t), .5 + .5 * np.sin(t)], 1), [[0, i, i + 1] for i in range(1, 39)], face)
    with k.at(0, 0, .024): hands(k, r * .55, r * .8)
def frame(k, w, h, pic, mat='mahd', t=.022, d=.018, mount=None): 
    k.box(-w / 2, -h / 2, 0, w / 2, h / 2, .006, mat, skip='zZ', lm=0); [k.box(*q, mat, r=.004, skip='z', lm=0) for q in ((-w / 2, h / 2 - t, 0, w / 2, h / 2, d), (-w / 2, -h / 2, 0, w / 2, -h / 2 + t, d), (-w / 2, -h / 2 + t, 0, -w / 2 + t, h / 2 - t, d), (w / 2 - t, -h / 2 + t, 0, w / 2, h / 2 - t, d))]; a, b = w / 2 - t, h / 2 - t; k.picture((-a, -b, .008), (a, -b, .008), (a, b, .008), (-a, b, .008), pic, lm=60)
def dilac(k, H=.62):
    """the carved Di Lặc: his relief from the photograph of 27/1/2009"""
    z = np.load(HERE + '/pic/dilac.npz'); d, m = z['d'], z['m']; import cv2; h, w = d.shape; gh = 118; gw = int(gh * w / h); D = cv2.resize(cv2.GaussianBlur(d, (0, 0), 4.2), (gw + 1, gh + 1), interpolation=cv2.INTER_AREA); Mk = cv2.resize(m.astype(np.float32), (gw + 1, gh + 1), interpolation=cv2.INTER_AREA); W = H * w / h
    u, v = np.meshgrid(np.linspace(0, 1, gw + 1), np.linspace(1, 0, gh + 1)); P = np.stack([(u - .5) * W, v * H, D + .012], 2); dx = np.gradient(P, axis=1); dy = np.gradient(P, axis=0); N = nrm(np.cross(dy, dx) * -1); N = np.where(N[..., 2:] < 0, -N, N); n = gw + 1; T = []; on = Mk > .42
    for j in range(gh):
        for i in range(gw):
            a, b, c, e = j * n + i, j * n + i + 1, (j + 1) * n + i, (j + 1) * n + i + 1
            if int(on[j, i]) + on[j, i + 1] + on[j + 1, i] + on[j + 1, i + 1] >= 3: T += [[c, e, b], [c, b, a]]
    P2 = P.copy(); P2[~on, 2] = .0; k.add(P2.reshape(-1, 3), N.reshape(-1, 3), np.stack([u, v], 2).reshape(-1, 2), T, 'dilac', lm=0); k.box(-W * .46, 0, -.07, W * .46, .1, .014, 'honey', r=.012, lm=0)
    for y0, y1, w0 in ((.1, .34, .36), (.34, .62, .26)): k.box(-W * w0, y0 * H / .62, -.055, W * w0, y1 * H / .62, .012, 'honey', r=.03, lm=0)
