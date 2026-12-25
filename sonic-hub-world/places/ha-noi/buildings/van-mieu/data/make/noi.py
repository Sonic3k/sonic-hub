"""What stands in the halls: altars, shrines, statues, vessels, emblems, boards, lanterns, cases; and the steles on their tortoises. Three sets of their own, fetched and drawn only when he is near:
do_ (Đại Bái and Thượng Điện, all the years), hocdo (the academy, from 10/2000), biada (the eighty-two steles). Read off photographs of 2007–2018 and the panoramas of March 2018."""
from temple import *
import hinh
from hoavan2 import CELL
MAT = dict(vm_cham='cham', vm_thung='thung', vm_tuong2='tuong2', vm_bia='bia', vm_dovat='dovat', vm_hoa2='hoa2')
def cel(n, a=0, b=0, c=1, d=1): u0, v0, u1, v1 = CELL[n][1]; return u0 + (u1 - u0) * a, v0 + (v1 - v0) * b, u0 + (u1 - u0) * c, v0 + (v1 - v0) * d
def ve(g, n, a, b, c, d, part=(0, 0, 1, 1), lm=0, two=False, dung=False, tint='', mat=None):
    """a flat piece that wears what is drawn in the cell n; dung: the cell lies on its side (its head to the left)"""
    u0, v0, u1, v1 = cel(n, *part); g.quad(a, b, c, d, (mat or MAT[CELL[n][0]]) + tint, [[u0, v0], [u1, v0], [u1, v1], [u0, v1]] if not dung else [[u1, v0], [u1, v1], [u0, v1], [u0, v0]], lm, two=two)
def mattruoc(g, n, x0, y0, x1, y1, z, **k): ve(g, n, (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), **k)
def hom(g, n, m, x0, y0, z0, x1, y1, z1, part=(0, 0, 1, 1), lm=0, tint='', lung=False):
    """a chest: the cell n before (and behind), m at its two sides"""
    k = dict(part=part, lm=lm, tint=tint); mattruoc(g, n, x0, y0, x1, y1, z1, **k); ve(g, m, (x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), **k); ve(g, m, (x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), **k)
    if lung: ve(g, n, (x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), **k)
# ── carved pieces ──
def dat(g, piece, mat, uv=None): P, T, N = piece; g.add(P, N, uv(P) if uv else np.zeros((len(P), 2)), T, mat, lm=0)
def phang(n, x0, x1, y0, y1): u0, v0, u1, v1 = cel(n); return lambda P: np.stack([u0 + (u1 - u0) * np.clip((P[:, 0] - x0) / (x1 - x0), .02, .98), v0 + (v1 - v0) * np.clip((P[:, 1] - y0) / (y1 - y0), .02, .98)], 1)
def uvao(P, n='ao'): x, y, z = P.T; u0, v0, u1, v1 = cel(n); s = np.clip(x / .08, -1, 1); return np.stack([u0 + (u1 - u0) * np.clip(.5 + (x + s * np.maximum(0, .25 - z) * .8) / 1.7, 0, 1), v0 + (v1 - v0) * np.clip((y - .45 * np.maximum(z, 0) + .27) / 1.43, .004, .996)], 1)
def mot(n): u0, v0, u1, v1 = cel(n, .2, .2, .8, .8); return lambda P: np.stack([u0 + (u1 - u0) * ((P[:, 0] * 3) % 1), v0 + (v1 - v0) * ((P[:, 1] * 3) % 1)], 1)
def tuong(g, kind, x, z, y, s=1., ry=0, dong=None):
    """one who sits; dong: cast in bronze, else painted wood"""
    o = hinh.nguoi(kind); H = 1.335
    with g.at(x, y, z, ry=ry, s=s):
        if dong: [dat(g, o[k], dong) for k in o]; return
        c = 1.14; uv = dict(ao=lambda P: uvao(P, 'aok' if kind == 'khong' else 'ao'), mat=phang('mat', -.1425, .1425, H - .1425, H + .1425), mu=phang('mukhong', -.1425, .1425, H + .04 * c, H + .29 * c) if kind == 'khong' else phang('muchuon', -.28 * c, .28 * c, H - .04 * c, H + .52 * c), tay=mot('tay'), rau=mot('rau'), dai=lambda P: np.stack([cel('dai')[0] + (cel('dai')[2] - cel('dai')[0]) * (np.arctan2(P[:, 0], P[:, 2]) / 6.284 + .5), cel('dai')[1] + (cel('dai')[3] - cel('dai')[1]) * np.clip((P[:, 1] - .705 + .07 * np.cos(np.arctan2(P[:, 0], P[:, 2])) + .03) / .06, .03, .97)], 1), hot=mot('hot'), giay=mot('giay')); [dat(g, o[k], 'tuong2', uv[k]) for k in o]
def hac2(g, x, z, y, s=1., ry=0, go=False):
    """the crane on its tortoise: bronze, or gilded wood with a cream neck and a brown back"""
    o = hinh.hac(); m = dict(than='vangtron', co='mt#c9ae78', buom='vangtron#8a4a20', chan='sonmoi', rua='vangtron') if go else {k: 'dong' for k in o}
    with g.at(x, y, z, ry=ry, s=s): [dat(g, o[k], m[k]) for k in o]
# ── turned things ──
def tien(g, prof, mat, n=14, cell=None, rep=1): 
    """turned on the wheel; cell: what is drawn goes once round it (rep: so often)"""
    if not cell: g.lathe(prof, mat, n); return
    pr = np.array(prof, float); u0, v0, u1, v1 = cel(cell); t = np.linspace(0, 2 * math.pi, n + 1); d = np.r_[0, np.cumsum(np.hypot(*np.diff(pr, axis=0).T))]; d /= d[-1]; P = np.stack([pr[:, :1] * np.sin(t), np.tile(pr[:, 1:], (1, n + 1)), pr[:, :1] * np.cos(t)], 2); U = np.stack(np.broadcast_arrays(u0 + (u1 - u0) * (t / (2 * math.pi))[None], v0 + (v1 - v0) * d[:, None]), 2); g.net(P, mat, 0, uv=U)
def hoa(g, x, z, y, kind='ly', s=1., n=3):
    """a spray of cut flowers, on cards that cross"""
    w, h = (.36, .72) if kind == 'ly' else (.44, .44); u0, v0, u1, v1 = cel(kind); N = [nrm(np.array([0, .5, 1.]))] * 4      # (all of it lit as what faces the door is: cards lit each by its own way would show where they cross)
    for k in range(n):
        a = math.radians(180 / n * k + 11 * x); g.add([(x + s * q * math.cos(a), y + s * t, z - s * q * math.sin(a)) for q, t in ((-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h))], N, [[u0, v0], [u1, v0], [u1, v1], [u0, v1]], [[0, 1, 2], [0, 2, 3]], MAT[CELL[kind][0]], lm=0)
def binh(g, x, z, y, s=1., kind='ly', c='su1'):
    """a vase with flowers"""
    with g.at(x, y, z, s=s): tien(g, [(.055, 0), (.075, .03), (.10, .12), (.095, .19), (.05, .27), (.045, .31), (.07, .345), (.062, .35)], 'dovat', 14, c)
    if kind: hoa(g, x, z, y + (.24 if kind == 'ly' else .27) * s, kind, s * 1.05)
def nen(g, x, z, y, h=.62, c='daydo', on=True):
    """a turned candlestick, red and gold, its candle burning"""
    with g.at(x, y, z): g.lathe([(.085, 0), (.09, .02), (.05, .05), (.028, .10), (.055, .15), (.03, .20), (.024, h * .55), (.05, h * .60), (.026, h * .66), (.03, h * .82), (.095, h * .90), (.10, h * .92), (.02, h * .925)], 'sonmoi', 10); g.lathe([(.056, .145), (.060, .155), (.052, .165)], 'vangtron', 10); g.lathe([(.098, h * .905), (.103, h * .92), (.09, h * .925)], 'vangtron', 10); g.cyl((0, h * .92, 0), (0, h * .92 + .20, 0), .026, 'mt#e0672e', n=8); g.lathe([(.008, h * .92 + .20), (.013, h * .92 + .22), (.002, h * .92 + .26)], 'nen', 6) if on else None
def bathuong(g, x, z, y, r=.17, c='su2', n=9):
    """a bowl of sand with joss sticks"""
    q = np.random.default_rng(int(abs(x * 37 + z * 91) * 10) + 3)
    with g.at(x, y, z): tien(g, [(r * .55, 0), (r * .62, r * .12), (r * .95, r * .5), (r * 1.0, r * .95), (r * .92, r * 1.12), (r * .84, r * 1.1)], 'dovat', 16, c); g.disc(r * .86, r * 1.02, 'mt#8a7f6c', 12); [(lambda a, d, h: (g.cyl((d * math.cos(a) * .5, r, d * math.sin(a) * .5), (d * math.cos(a), r + h, d * math.sin(a)), .0035, 'mt#7a2c22', n=3, caps=False), g.ball(d * math.cos(a), r + h, d * math.sin(a), .006, 'nen', 4, 2)))(q.uniform(0, 6.28), r * q.uniform(.1, .6), q.uniform(.22, .34)) for _ in range(n)]
def qua(g, x, z, y, r=.17, cao=.10, mau=('#c9a232', '#d8862a', '#b8a83a'), su='su1'):
    """fruit heaped on a footed bowl"""
    with g.at(x, y, z):
        tien(g, [(r * .45, 0), (r * .30, cao * .4), (r * .35, cao * .7), (r * .95, cao * 1.1), (r * 1.05, cao * 1.35), (r * .98, cao * 1.35)], 'dovat', 14, su) if su else g.lathe([(r * .5, 0), (r * .3, cao * .4), (r * .35, cao * .7), (r * .95, cao * 1.1), (r * 1.05, cao * 1.35), (r * .98, cao * 1.35)], 'sonmoi', 14)
        t = cao * 1.3; R = r * .345; [g.ball(r * .60 * math.cos(a), t + R * .8, r * .60 * math.sin(a), R, f'mt{mau[k % len(mau)]}', 8, 5) for k, a in enumerate(np.linspace(0, 2 * math.pi, 6)[:-1])]; [g.ball(r * .30 * math.cos(a), t + R * 2.32, r * .30 * math.sin(a), R * .92, f'mt{mau[(k + 1) % len(mau)]}', 8, 5) for k, a in enumerate((.4, 2.5, 4.6))]
def thapvang(g, x, z, y, s=1.):
    """a tiered tower of gilt paper, as people bring them"""
    with g.at(x, y, z, s=s): [g.lathe([(r, h), (r * 1.12, h + .035), (r * .82, h + .075), (r * .70, h + .085)], 'vangtron#ffd060', 9) for r, h in ((.12, 0), (.11, .085), (.095, .17), (.08, .25), (.062, .325), (.04, .39))]; g.ball(0, .47, 0, .03, 'mt#c8321e', 6, 4)
def dinhnho(g, x, z, y, s=1.):
    """a small bronze burner with a lid, two ears, three feet"""
    with g.at(x, y, z, s=s): [g.tube([(.11 * math.cos(a), 0, .11 * math.sin(a)), (.12 * math.cos(a), .07, .12 * math.sin(a)), (.08 * math.cos(a), .15, .08 * math.sin(a))], [.018, .022, .03], 'dong', 6) for a in (.52, 2.62, 4.71)]; g.lathe([(.06, .12), (.13, .16), (.165, .24), (.15, .31), (.13, .335), (.155, .36)], 'dong', 14); g.lathe([(.15, .36), (.13, .42), (.075, .47), (.03, .485), (.045, .52), (.03, .56), (.004, .58)], 'dong', 12); [g.tube([(sx * .14, .30, 0), (sx * .22, .34, 0), (sx * .23, .43, 0), (sx * .17, .46, 0)], [.018, .016, .015, .012], 'dong', 6) for sx in (-1, 1)]
def baivi(g, x, z, y, i, s=1.):
    """a tablet with a name on its stand"""
    with g.at(x, y, z, s=s): g.box(-.13, 0, -.06, .13, .07, .06, 'sonmoi', r=.01, lm=0); g.box(-.10, .07, -.045, .10, .12, .045, 'vangtron', r=.008, lm=0); g.box(-.085, .12, -.015, .085, .60, .012, 'sonmoi', lm=0); mattruoc(g, f'bv{i}', -.083, .12, .083, .60, .0135); mattruoc(g, 'dinh', -.13, .60, .13, .68, .0, two=False)
# ── tables and shrines ──
def ankin(g, x, z, y, w=2.3, d=.95, h=1.28):
    """an altar closed all round: tiers of gilt panels, a waist of lotus petals"""
    with g.at(x, y, z):
        W, D = w / 2, d / 2; T = lambda a, b, m: hom(g, 'an1', 'an1b', -W + m, h * (1 - b), -D + m, W - m, h * (1 - a), D - m, (0, 1 - b, 1, 1 - a), 10, lung=True)
        g.box(-W - .07, h - .001, -D - .07, W + .07, h + .055, D + .07, 'sonmoi', r=.012, lm=8); T(0, .335, 0); T(.335, .42, .055); T(.42, .89, .03); T(.89, 1., -.02); g.box(-W - .02, h * .108, -D - .02, W + .02, h * .112, D + .02, 'sonmoi', lm=0); g.box(-W, h * .664, -D, W, h * .668, D, 'sonmoi', lm=0)
        for sx in (-1, 1): g.box(sx * (W + .01) - .045, 0, D - .05, sx * (W + .01) + .045, h, D + .035, 'sonmoi', r=.01, skip='y', lm=0); g.box(sx * (W + .01) - .05, .0, D - .055, sx * (W + .01) + .05, .10, D + .05, 'vangtron', r=.012, skip='y', lm=0)
    return y + h + .055
def anchan(g, x, z, y, w=2.2, d=.85, h=1.22, tint='', den=False):
    """an altar table on legs: a frieze in panels, an openwork apron with the guardian's face, claws for feet"""
    S = 'sonmoi' if not den else 'den'
    with g.at(x, y, z):
        W, D = w / 2, d / 2; g.box(-W - .06, h - .05, -D - .06, W + .06, h, D + .06, S, r=.012, lm=8); hom(g, 'xahoa', 'dai', -W + .02, h - .20, -D + .02, W - .02, h - .05, D - .02, lm=0, lung=True, tint=tint); g.box(-W, h - .225, -D, W, h - .20, D, S, r=.006, lm=0)
        a = min(.42, w * .19); mattruoc(g, 'yem', -W + .05, h - .225 - a, W - .05, h - .225, D - .015, two=True, tint=tint)
        for s in (-1, 1): ve(g, 'yem', (s * (W - .02), h - .225 - a, D - .05), (s * (W - .02), h - .225 - a, -D + .05), (s * (W - .02), h - .225, -D + .05), (s * (W - .02), h - .225, D - .05), (.18, 0, .82, 1), two=True, tint=tint)
        for sx in (-1, 1):
            for sz in (-1, 1): g.box(sx * (W - .045) - .045, .10, sz * (D - .045) - .045, sx * (W - .045) + .045, h - .22, sz * (D - .045) + .045, S, r=.012, skip='yY', lm=0); g.box(sx * (W - .045) - .055, 0, sz * (D - .045) - .055, sx * (W - .045) + .055, .11, sz * (D - .045) + .055, 'vangtron' if not den else 'den', r=.02, skip='y', lm=0); g.box(sx * (W - .045) - .018, .14, sz * (D + .0015) - (.002 if sz < 0 else 0), sx * (W - .045) + .018, h - .26, sz * (D + .0015) + (0 if sz < 0 else .002), 'vangtron', lm=0)
        g.box(-W + .08, .16, -D + .08, W - .08, .19, D - .08, S, r=.006, lm=0)
    return y + h
def don(g, x, z, y, h=1.05, w=.46):
    """a tall black carved stand"""
    with g.at(x, y, z): g.box(-w / 2, h - .05, -w / 2, w / 2, h, w / 2, 'den', r=.012, lm=0); g.box(-w * .42, h - .16, -w * .42, w * .42, h - .05, w * .42, 'den', r=.02, lm=0); [g.tube([(sx * w * .36, h - .14, sz * w * .36), (sx * w * .46, h * .72, sz * w * .46), (sx * w * .30, h * .38, sz * w * .30), (sx * w * .42, h * .10, sz * w * .42), (sx * w * .56, .02, sz * w * .56)], [.045, .042, .030, .028, .038], 'den', 6) for sx in (-1, 1) for sz in (-1, 1)]; g.box(-w * .33, h * .32, -w * .33, w * .33, h * .35, w * .33, 'den', r=.008, lm=0)
    return y + h
def kham(g, x, z, y, w=3.3, h=3.0, d=1.9, sau=True, dinh=True, sang=True, tint=''):
    """a shrine: its front an arch of gilt openwork in two depths, red boards with dragons round its back"""
    with g.at(x, y, z):
        W = w / 2; n = max(2, int(round(w / 1.05))); [mattruoc(g, 'lung', -W + w / n * k, 0, -W + w / n * (k + 1), h, -d + .03, lm=8) for k in range(n)] if sau else None
        if sau: g.box(-W - .05, 0, -d - .05, W + .05, h + .02, -d + .02, 'sonden', lm=5)
        for s in (-1, 1): g.box(s * (W + .03) - .03, 0, -d, s * (W + .03) + .03, h, -.02, 'sonmoi', skip='y', lm=6); m = max(1, int(round(d / 1.0))); [ve(g, 'lung', (s * (W - .002), 0, (-d + d / m * k) if s < 0 else (-d + d / m * (k + 1))), (s * (W - .002), 0, (-d + d / m * (k + 1)) if s < 0 else (-d + d / m * k)), (s * (W - .002), h, (-d + d / m * (k + 1)) if s < 0 else (-d + d / m * k)), (s * (W - .002), h, (-d + d / m * k) if s < 0 else (-d + d / m * (k + 1))), lm=6) for k in range(m)]; g.box(s * (W + .05) - .085, 0, -.10, s * (W + .05) + .085, h + .10, .06, 'sonmoi', r=.015, skip='y', lm=6); ve(g, 'dai', (s * (W + .05) - .06, .05, .0625), (s * (W + .05) + .06, .05, .0625), (s * (W + .05) + .06, h, .0625), (s * (W + .05) - .06, h, .0625), dung=True)
        mattruoc(g, 'vong', -W + .02, 0, W - .02, h, .03, two=True, tint=tint); mattruoc(g, 'vong', -W + .02, h * .06, W - .02, h, -.32, two=True, tint=tint or '#c8b090')
        g.box(-W - .16, h, -d - .05, W + .16, h + .07, .10, 'sonmoi', r=.015, lm=6); mattruoc(g, 'dai', -W - .15, h + .07, W + .15, h + .21, .06); g.box(-W - .18, h + .21, -.12, W + .18, h + .26, .13, 'vangtron', r=.012, lm=0)
        if dinh: mattruoc(g, 'dinh', -W * .92, h + .26, W * .92, h + .26 + w * .23, .04, two=True, tint=tint)
        if sang: g.lamp('spot', 0, (0, h - .22, -.42), r=.05)
def than(r, y0, y1): return lambda y: r * float(np.interp((y - y0) / (y1 - y0), (0, .36, 1), (.97, 1.06, .88)))      # how thick a column (tk.py: cot) is at a height
def cotrong(g, x, z, y0, y1, R, n=16):
    """gilt dragons round a lacquered column"""
    t = np.linspace(0, 2 * math.pi, n + 1); k = np.linspace(0, 1, 7); P = np.array([[(x + math.sin(a) * (R(y0 + (y1 - y0) * q) + .007), y0 + (y1 - y0) * q, z + math.cos(a) * (R(y0 + (y1 - y0) * q) + .007)) for a in t] for q in k]); U = np.array([[(a / (2 * math.pi) * 1.2, (y1 - y0) * q + .1) for a in t] for q in k]); g.net(P, 'cotrong', 0, uv=U)
def caudoi(g, n, x, z, y0, y1, r, ry=0, span=84):
    """a couplet's half: a board bent round a column"""
    u0, v0, u1, v1 = cel(n); a = np.radians(np.linspace(-span / 2, span / 2, 7))
    r = r((y0 + y1) / 2 - .4) + .022
    with g.at(x, 0, z, ry=ry): P = np.array([[(math.sin(q) * r, y, math.cos(q) * r) for q in a] for y in (y0, y1)]); U = np.array([[(e, v0 + (v1 - v0) * t) for t in np.linspace(0, 1, 7)] for e in (u1, u0)]); g.net(P, 'cham', 0, uv=U); [g.box(math.sin(s * math.radians(span / 2)) * r - .012, y0, math.cos(math.radians(span / 2)) * r - .015, math.sin(s * math.radians(span / 2)) * r + .012, y1, math.cos(math.radians(span / 2)) * r + .015, 'vangtron', lm=0) for s in (-1, 1)]
def hoanhphi(g, n, x, z, y, w=2.6, h=.52, tilt=.16, dep=.05):
    """a board with a name, leaning forward under a beam"""
    ve(g, n, (x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y + h, z + tilt), (x - w / 2, y + h, z + tilt), lm=10); g.quad((x + w / 2 + .03, y - .03, z - dep), (x - w / 2 - .03, y - .03, z - dep), (x - w / 2 - .03, y + h + .03, z + tilt - dep), (x + w / 2 + .03, y + h + .03, z + tilt - dep), 'sonden', lm=0)
    for a, b in ((-.03, 0), (h, h + .03)): g.beam([(x - w / 2 - .03, y + (a + b) / 2, z + tilt * (a + b) / 2 / h - dep / 2), (x + w / 2 + .03, y + (a + b) / 2, z + tilt * (a + b) / 2 / h - dep / 2)], dep, .03, 'vangtron')
    for s in (-1, 1): g.beam([(x + s * (w / 2 + .015), y, z - dep / 2), (x + s * (w / 2 + .015), y + h, z + tilt - dep / 2)], .03, dep, 'vangtron')
def cheoxa(g, z, y0, y1, spans, sg=1, gap=.16, tint=''):
    """carved boards between the beams, dragons and flowers by turns"""
    for x0, x1 in spans:
        full, h = x1 - x0 - gap, y1 - y0; n = max(1, int(round((x1 - x0) / (h * 4)))); w = full / n; m = (x0 + x1) / 2; e = (full - h * 4) / 2; z0, z1 = m - full / 2, m + full / 2
        parts = [(z0 + w * k, z0 + w * (k + 1), 'xarong' if (k + n) % 2 else 'xahoa', (0, 0, 1, 1)) for k in range(n)] if n % 2 or e < .3 else [(z0, z0 + e, 'xahoa', (0, 0, e / h / 4, 1)), (z0 + e, z1 - e, 'xarong', (0, 0, 1, 1)), (z1 - e, z1, 'xahoa', (e / h / 4, 0, 0, 1))]
        for a, b, q, pt in parts: a += .015; b -= .015; mattruoc(g, q, a, y0, b, y1, z + .02, lm=8, tint=tint, part=pt); ve(g, q, (b, y0, z - .02), (a, y0, z - .02), (a, y1, z - .02), (b, y1, z - .02), lm=8, tint=tint, part=pt)
        for y in (y0 - .02, y1 + .02): g.box(x0 + .06, y - .02, z - .03, x1 - .06, y + .02, z + .03, 'vangtron' if not tint else 'sonden', lm=0)
def batbuu(g, x, z, y, ry=0, i0=0, n=4, h=2.35, w=1.25):
    """gilt emblems on red poles, in their rack"""
    with g.at(x, y, z, ry=ry):
        for s in (-1, 1): g.box(s * w / 2 - .035, 0, -.22, s * w / 2 + .035, .07, .22, 'sonmoi', r=.02, lm=0); g.box(s * w / 2 - .03, .05, -.03, s * w / 2 + .03, 1.02, .03, 'sonmoi', r=.01, lm=0); g.ball(s * w / 2, 1.05, 0, .04, 'vangtron', 8, 5)
        for y_ in (.16, .94): g.box(-w / 2, y_ - .03, -.025, w / 2, y_ + .03, .025, 'sonmoi', r=.008, lm=0)
        for k in range(n): X = -w / 2 + w * (k + .5) / n; g.cyl((X, .18, .02), (X, h - .30, .02), .016, 'sonmoi', n=7, caps=False); g.lathe if 0 else None; ve(g, f'bb{(i0 + k) % 8}', (X - .15, h - .42, .02), (X + .15, h - .42, .02), (X + .15, h + .18, .02), (X - .15, h + .18, .02), two=True)
def rao_(g, pts, y, h=.92, bar=.17):
    """a red rail of upright bars"""
    for (a, b), (c, d) in zip(pts[:-1], pts[1:]): L = math.hypot(c - a, d - b); n = max(2, int(L / bar)); g.beam([(a, y + h, b), (c, y + h, d)], .055, .05, 'sonmoi'); g.beam([(a, y + .14, b), (c, y + .14, d)], .045, .045, 'sonmoi'); [g.cyl((a + (c - a) * k / n, y + .14, b + (d - b) * k / n), (a + (c - a) * k / n, y + h, b + (d - b) * k / n), .013, 'sonmoi', n=5, caps=False) for k in range(1, n)]; [(g.box(p - .035, y, q - .035, p + .035, y + h + .06, q + .035, 'sonmoi', r=.01, skip='y', lm=0), g.ball(p, y + h + .09, q, .035, 'vangtron', 7, 5)) for p, q in ((a, b), (c, d))]
def denlong(g, x, z, y, s=.20, day=.7, den='den'):
    """a six-sided lantern: glass in a dark frame, a hat with turned-up corners, a red tassel"""
    with g.at(x, y, z):
        t = np.radians(np.arange(6) * 60 + 30); C_ = lambda r, h: [(r * math.sin(a), h, r * math.cos(a)) for a in t]; g.lathe([(s * .74, -s * .95), (s * .74, s * .80)], 'densang', 6, a0=30, a1=390)
        lo, hi = C_(s * .80, -s), C_(s * .80, s * .85); [g.cyl(lo[k], hi[k], s * .055, 'den', n=4, caps=False) for k in range(6)]; [g.beam([q[k], q[(k + 1) % 6]], s * .10, s * .12, 'den') for q in (lo, hi) for k in range(6)]; g.lathe([(s * 1.02, s * .86), (s * .95, s * .98), (s * .45, s * 1.22), (s * .20, s * 1.50), (s * .05, s * 1.56)], 'den', 6, a0=30, a1=390); [g.tube([(q[0] * 1.15, s * .92, q[2] * 1.15), (q[0] * 1.45, s * 1.02, q[2] * 1.45), (q[0] * 1.55, s * 1.24, q[2] * 1.55)], [s * .06, s * .05, s * .02], 'den', 4) for q in C_(s * .80, 0)]
        g.lathe([(s * .60, -s * 1.30), (s * .84, -s * 1.02), (s * .84, -s * .96)], 'den', 6, a0=30, a1=390); g.cyl((0, -s * 1.3, 0), (0, -s * 1.9, 0), .008, 'daydo', n=4, caps=False); g.ball(0, -s * 1.75, 0, s * .12, 'vangtron', 6, 4); g.lathe([(s * .13, -s * 3.3), (s * .10, -s * 1.95), (s * .03, -s * 1.85)], 'daydo', 7); g.cyl((0, s * 1.5, 0), (0, s * 1.5 + day, 0), .007, 'den', n=4, caps=False); g.lamp(den, 0, (0, 0, 0), r=s * .62)
def thamvien(g, x0, z0, x1, z1, y):
    """a red carpet with a woven border"""
    g.box(x0, y, z0, x1, y + .012, z1, 'thamdo', skip='y', lm=6); u0, v0, u1, v1 = cel('khan'); b = .14
    for s in (-1, 1): X = x0 if s < 0 else x1 - b; ve(g, 'khan', (X, y + .014, z1), (X + b, y + .014, z1), (X + b, y + .014, z0), (X, y + .014, z0), (0, .1, min(1, abs(z1 - z0) / 1.6), 1), dung=True)
def ban(g, x, z, y, w=1.7, d=.55, h=.86):
    """a brown wooden table with a shelf"""
    with g.at(x, y, z): W, D = w / 2, d / 2; g.box(-W, h - .05, -D, W, h, D, 'gocu', r=.01, lm=7); g.box(-W + .06, h - .15, -D + .05, W - .06, h - .05, D - .05, 'gocu', lm=0); [g.box(sx * (W - .08) - .04, 0, sz * (D - .06) - .04, sx * (W - .08) + .04, h - .05, sz * (D - .06) + .04, 'gocu', r=.01, skip='yY', lm=0) for sx in (-1, 1) for sz in (-1, 1)]; g.box(-W + .06, .13, -D + .04, W - .06, .36, D - .04, 'gocu', r=.01, lm=6); mattruoc(g, 'diem', -W + .14, .16, W - .14, .33, D - .038, tint='#7a4a34')
    return y + h
def homcong(g, x, z, y, ry=0):
    """the box for gifts"""
    with g.at(x, y, z, ry=ry): g.box(-.30, .10, -.21, .30, .82, .21, 'sonmoi', r=.012, lm=8); mattruoc(g, 'hom', -.29, .42, .29, .565, .2125); g.box(-.32, .82, -.23, .32, .86, .23, 'sonmoi', r=.01, lm=0); [g.box(sx * .27 - .03, 0, sz * .18 - .03, sx * .27 + .03, .10, sz * .18 + .03, 'vangtron', lm=0) for sx in (-1, 1) for sz in (-1, 1)]
def bang(g, i, x, z, y, ry=0, w=.62, h=.93):
    """a board that tells what one sees, on two feet"""
    with g.at(x, y, z, ry=ry): [g.box(s * (w / 2 - .05) - .02, 0, -.02, s * (w / 2 - .05) + .02, .75, .02, 'go', lm=0) for s in (-1, 1)]; [g.box(s * (w / 2 - .05) - .025, 0, -.18, s * (w / 2 - .05) + .025, .04, .18, 'go', lm=0) for s in (-1, 1)]; g.box(-w / 2 - .03, .70, -.02, w / 2 + .03, .76 + h, .015, 'go', r=.006, lm=0); mattruoc(g, f'bang{i}', -w / 2, .73, w / 2, .73 + h, .0165, lm=0)
def tranh(g, i, x0, y0, x1, y1, z, sg=1):
    """a framed paper on a wall"""
    a, b = (x0, x1) if sg > 0 else (x1, x0); g.box(x0 - .025, y0 - .025, z - .012, x1 + .025, y1 + .025, z + .012, 'go', lm=0); ve(g, f'tranh{i}', (a, y0, z + sg * .0135), (b, y0, z + sg * .0135), (b, y1, z + sg * .0135), (a, y1, z + sg * .0135), (.04, .05, .96, .95))
def tukinh(g, x, z, y, w=1.6, d=.8, h=.86, ry=0, what=0):
    """a glass case on a wooden table: open books, seals, bowls in it on red felt"""
    with g.at(x, y, z, ry=ry):
        W, D = w / 2, d / 2; g.box(-W, h - .16, -D, W, h, D, 'go', r=.012, lm=6); mattruoc(g, 'diem', -W + .05, h - .30, W - .05, h - .16, D - .02, two=True, tint='#7a5238'); [g.box(sx * (W - .05) - .045, 0, sz * (D - .05) - .045, sx * (W - .05) + .045, h - .16, sz * (D - .05) + .045, 'go', r=.012, skip='yY', lm=0) for sx in (-1, 1) for sz in (-1, 1)]; g.box(-W + .04, h, -D + .04, W - .04, h + .03, D - .04, 'nhungdo', skip='y', lm=6); g.box(-W + .03, h + .001, -D + .03, W - .03, h + .36, D - .03, 'kinh', skip='y', lm=0); [g.box(sx * (W - .03) - .01, h, sz * (D - .03) - .01, sx * (W - .03) + .01, h + .37, sz * (D - .03) + .01, 'go', lm=0) for sx in (-1, 1) for sz in (-1, 1)]; [g.box(-W + .02, h + .355, sz * (D - .03) - .01, W - .02, h + .375, sz * (D - .03) + .01, 'go', lm=0) for sz in (-1, 1)]
        n = max(2, int(w / .5))
        for k in range(n):
            X = -W + w * (k + .5) / n; q = (k + what) % 4
            if q == 0: [ve(g, 'tranh1' if s < 0 else 'tranh5', (X + (s - 1) * .085, h + .035 + (.012 if s < 0 else .03), .13), (X + (s + 1) * .085, h + .035 + (.03 if s < 0 else .012), .13), (X + (s + 1) * .085, h + .035 + (.03 if s < 0 else .012), -.11), (X + (s - 1) * .085, h + .035 + (.012 if s < 0 else .03), -.11), (.1, .1, .9, .9)) for s in (-1, 1)]
            elif q == 1: 
                with g.at(X, h + .03, 0): tien(g, [(.05, 0), (.055, .02), (.10, .07), (.11, .13), (.105, .13)], 'dovat', 14, 'su1')
            elif q == 2: g.box(X - .06, h + .03, -.05, X + .06, h + .09, .05, 'mt#7f8a78', r=.01, lm=0); g.box(X - .025, h + .09, -.02, X + .025, h + .15, .02, 'mt#7f8a78', r=.012, lm=0)
            else: ve(g, 'tranh3', (X - .13, h + .036, .12), (X + .13, h + .036, .12), (X + .13, h + .10, -.10), (X - .13, h + .10, -.10), (.1, .1, .9, .9))
def vachtranh(g, x0, x1, y, z, h=2.7, sg=1, seed=0):
    """a bay of the wall made a show-case: red felt in a wooden frame with an arched top, papers in frames on it, a carved band below"""
    c = (x0 + x1) / 2; w = x1 - x0; f = lambda a, b, d, e, m, lm=6, p=0: g.box(a, y + b, z + (sg * p), d, y + e, z + sg * (.10 + p), m, lm=lm)
    f(x0, 0, x1, .16, 'go'); f(x0, .62, x1, .72, 'go', p=.02); f(x0, .10, x0 + .12, h, 'go'); f(x1 - .12, .10, x1, h, 'go'); g.box(x0 + .1, y + .72, z, x1 - .1, y + h - .08, z + sg * .05, 'nhungdo', lm=8); ve(g, 'diem', *([(x0 + .12, y + .16, z + sg * .07), (x1 - .12, y + .16, z + sg * .07), (x1 - .12, y + .62, z + sg * .07), (x0 + .12, y + .62, z + sg * .07)] if sg > 0 else [(x1 - .12, y + .16, z + sg * .07), (x0 + .12, y + .16, z + sg * .07), (x0 + .12, y + .62, z + sg * .07), (x1 - .12, y + .62, z + sg * .07)]), tint='#7a5238'); g.box(x0 + .1, y + .16, z, x1 - .1, y + .62, z + sg * .02, 'den', lm=0)
    a = np.linspace(-1, 1, 11); g.beam([(c + q * (w / 2 - .02), y + h - .02 + .16 * (1 - q * q), z + sg * .05) for q in a], .12, .12, 'go'); n = max(2, int((w - .5) / .72)); r = np.random.default_rng(seed)
    for k in range(n):
        for j in range(2): X = c + (k - (n - 1) / 2) * ((w - .5) / n); Y = y + 1.12 + .62 * j; tranh(g, int(r.integers(0, 6)) if 1 else 0, X - .22, Y, X + .22, Y + .33, z + sg * .07, sg)
def luhuongto(g, x, z, y, s=1.):
    """the great bronze burner: three lion's legs on a round foot, dragons for ears, a pierced lid with a beast on it"""
    with g.at(x, y, z, s=s):
        g.lathe([(.50, 0), (.52, .05), (.46, .09), (.40, .12)], 'dong', 22); g.disc(.42, .12, 'dong', 20); [g.tube([(.36 * math.sin(a), .10, .36 * math.cos(a)), (.40 * math.sin(a), .20, .40 * math.cos(a)), (.30 * math.sin(a), .34, .30 * math.cos(a)), (.40 * math.sin(a), .52, .40 * math.cos(a)), (.36 * math.sin(a), .64, .36 * math.cos(a))], [.055, .05, .055, .085, .09], 'dong', 8) for a in (0, 2.094, 4.189)]
        g.lathe([(.16, .56), (.36, .62), (.50, .74), (.555, .90), (.53, 1.06), (.46, 1.15), (.47, 1.19), (.54, 1.23), (.55, 1.27), (.47, 1.27)], 'dong', 26); [g.lathe([(r, h_), (r + .016, h_ + .014), (r, h_ + .028)], 'dong', 26) for r, h_ in ((.545, .84), (.538, .98))]; [g.ball(.548 * math.sin(a), .92, .548 * math.cos(a), .036, 'dong', 6, 4) for a in np.linspace(0, 2 * math.pi, 17)[:-1]]
        for sx in (-1, 1): g.tube([(sx * .50, .92, 0), (sx * .66, .96, .02), (sx * .74, 1.10, .0), (sx * .70, 1.28, -.02), (sx * .76, 1.42, .0), (sx * .88, 1.46, .02)], [.055, .06, .06, .055, .065, .035], 'dong', 8); g.tube([(sx * .75, 1.46, 0), (sx * .68, 1.56, .03), (sx * .60, 1.58, .05)], [.022, .018, .006], 'dong', 5); g.tube([(sx * .75, 1.46, 0), (sx * .68, 1.56, -.03), (sx * .60, 1.58, -.05)], [.022, .018, .006], 'dong', 5)
        g.lathe([(.48, 1.27), (.47, 1.36), (.38, 1.50), (.24, 1.60), (.12, 1.64), (.10, 1.68), (.14, 1.70), (.02, 1.71)], 'dong', 22); [g.ball(.40 * math.sin(a), 1.47, .40 * math.cos(a), .035, 'den', 6, 4) for a in np.linspace(0, 2 * math.pi, 13)[:-1]]; g.ball(0, 1.80, -.02, .10, 'dong', 9, 7, 1.0); g.ball(0, 1.92, .06, .075, 'dong', 8, 6); g.box(-.03, 1.87, .10, .03, 1.93, .16, 'dong', r=.012, lm=0); [g.cyl((sx * .05, 1.70, .06), (sx * .05, 1.82, .03), .025, 'dong', n=6) for sx in (-1, 1)]
def dothu(g, x, z, y, w, hoa1='ly', hoa2='cuc', bv=None, giau=False, seed=0):
    """what stands on an altar, from the middle outwards: incense, a burner or a tablet behind it, candles, flowers, fruit, towers of gilt paper"""
    a = w * .5; dinhnho(g, x, z - .16, y, .9) if bv is None else baivi(g, x, z - .20, y, bv, 1.05); bathuong(g, x, z + .12, y, .14 if giau else .12, 'su2' if seed % 2 else 'su1')
    for s in (-1, 1):
        nen(g, x + s * a * .34, z + .10, y, .52); binh(g, x + s * a * .80, z - .10, y, 1.0, hoa1 if (s > 0) != bool(seed % 2) else hoa2, 'su1' if s > 0 else 'su2'); qua(g, x + s * a * .55, z + .16, y, .13, .09, su='su1' if seed % 3 else None)
        if giau: thapvang(g, x + s * a * .56, z - .18, y, .95); bathuong(g, x + s * a * .20, z + .20, y, .085, 'su1', 5)
def gia(g, w=1.5, h=2.15):
    """a red frame to hang something in"""
    for sx in (-1, 1): g.box(sx * w / 2 - .06, .08, -.06, sx * w / 2 + .06, h, .06, 'sonmoi', r=.012, skip='y', lm=0); g.box(sx * w / 2 - .07, 0, -.42, sx * w / 2 + .07, .10, .42, 'sonmoi', r=.02, skip='y', lm=0); [g.beam([(sx * w / 2, .10, sz * .36), (sx * w / 2, .52, sz * .06)], .05, .05, 'sonmoi') for sz in (-1, 1)]; g.ball(sx * (w / 2 + .10), h + .02, 0, .06, 'vangtron', 8, 5)
    g.box(-w / 2 - .12, h - .06, -.065, w / 2 + .12, h + .08, .065, 'sonmoi', r=.015, lm=0); mattruoc(g, 'dai', -w / 2 + .06, h - .24, w / 2 - .06, h - .06, .02, two=True); [mattruoc(g, 'goc', *((-w / 2 + .06, h - .52, -w / 2 + .34, h - .24) if sx < 0 else (w / 2 - .06, h - .52, w / 2 - .34, h - .24)), .01, two=True) for sx in (-1, 1)]
def chuong(g, x, z, y, ry=0):
    """the bell of 1768: a metre nine high, fifty-six centimetres across its mouth, two dragons' heads for its loop, a lip of lotus petals"""
    with g.at(x, y, z, ry=ry):
        gia(g, 1.35, 2.05)
        with g.at(0, .66, 0): g.lathe([(.255, .02), (.28, 0), (.278, .03), (.236, .11), (.224, .22), (.216, .55), (.204, .74), (.165, .84), (.09, .885), (.004, .89)], 'dong', 24); [g.lathe([(r, h), (r + .010, h + .012), (r, h + .024)], 'dong', 24) for r, h in ((.2255, .17), (.2215, .40), (.2145, .60))]; [g.box(.214 * math.sin(a) - .006 if 0 else -.006, .19, .212, .006, .60, .228, 'dong', lm=0) if 0 else g.cyl((.223 * math.sin(a), .19, .223 * math.cos(a)), (.213 * math.sin(a), .60, .213 * math.cos(a)), .008, 'dong', n=5, caps=False) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]; [g.ball(.268 * math.sin(a), .055, .268 * math.cos(a), .026, 'dong', 5, 4) for a in np.linspace(0, 2 * math.pi, 17)[:-1]]; g.tube([(-.13, .85, 0), (-.15, .94, 0), (-.07, 1.03, 0), (0, 1.07, 0), (.07, 1.03, 0), (.15, .94, 0), (.13, .85, 0)], [.035, .032, .030, .034, .030, .032, .035], 'dong', 7); g.cyl((0, 1.09, 0), (0, 1.36, 0), .018, 'den', n=6)
        g.cyl((.62, .95, .30), (-.10, .98, .42), .045, 'go', n=8)
def khanh(g, x, z, y, ry=0):
    """the chime of stone, cut like a spread bat's wing"""
    with g.at(x, y, z, ry=ry):
        gia(g, 1.95, 2.15); o = [(0, .50), (.12, .56), (.30, .52), (.50, .60), (.70, .52), (.74, .36), (.64, .22), (.50, .10), (.30, .04), (.14, .12)]; o = o + [(0, .16)] + [(-a, b) for a, b in o[:0:-1]]
        with g.at(0, .92, 0): g.face(o, [], 'dabia', .05, lm=9); g.face(o, [], 'dabia', -.05, True, lm=9); g.reveal(o[::-1], .05, -.05, 'dabia', lm=0, foot=True); g.quad((-.36, .18, .052), (.36, .18, .052), (.36, .46, .052), (-.36, .46, .052), 'dabia#d8d6cc', lm=0); [g.tube([(sx * .30, .50, 0), (sx * .33, .74, .0), (sx * .36, .98, 0)], .013, 'den', 5) for sx in (-1, 1)]
def tran(g, x0, z0, x1, z1, y, n, m):
    """a ceiling of red lacquered coffers"""
    g.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), 'sonmoi#9a8f8c', lm=6)
    for i in range(n + 1): X = x0 + (x1 - x0) * i / n; g.box(X - .035, y - .07, z0, X + .035, y, z1, 'sonmoi', skip='Y', lm=0)
    for j in range(m + 1): Z = z0 + (z1 - z0) * j / m; g.box(x0, y - .055, Z - .03, x1, y, Z + .03, 'sonmoi', skip='Y', lm=0)
# ── the two halls ──
def ke(g, x, y, zb, w, seed=0, h=2.05, d=.36):
    """a shelf of what a temple's shop sells: books, bowls and vases, straw hats, lacquer boxes, small pictures"""
    q = np.random.default_rng(seed); W = w / 2; n = 4; S = ('#7a2a22', '#c9b27a', '#2f4a5c', '#4f6a48', '#b8883a', '#5a3a5c', '#d8d0bc', '#8a4a2c'); g.box(x - W, y, zb, x + W, y + h, zb + .02, 'gocu', lm=5)
    for sx in (-1, 1): g.box(x + sx * W - .02, y, zb, x + sx * W + .02, y + h, zb + d, 'gocu', lm=0)
    for k in range(n + 1): Y = y + .10 + (h - .12) * k / n; g.box(x - W, Y - .02, zb, x + W, Y, zb + d, 'gocu', lm=0)
    for k in range(n):
        Y = y + .10 + (h - .12) * k / n; t = x - W + .06
        while t < x + W - .30:
            c = int(q.integers(0, 5))
            if c <= 1:
                for _ in range(int(q.integers(6, 11))):
                    e = q.uniform(.022, .05); H = q.uniform(.20, .30); 
                    if t + e > x + W - .05: break
                    g.box(t, Y, zb + .06, t + e * .94, Y + H, zb + q.uniform(.22, .28), 'mt' + S[int(q.integers(0, 8))], skip='yz', lm=0); t += e
                t += .06
            elif c == 2:
                with g.at(t + .10, Y, zb + d * .55, s=q.uniform(.55, .85)): tien(g, [(.055, 0), (.075, .03), (.10, .12), (.095, .19), (.05, .27), (.045, .31), (.07, .345), (.062, .35)] if q.random() < .5 else [(.05, 0), (.06, .02), (.11, .08), (.125, .15), (.118, .15)], 'dovat', 9, 'su1' if q.random() < .6 else 'su2')
                t += .23
            elif c == 3:
                for j in range(int(q.integers(2, 5))): g.box(t, Y + .055 * j, zb + .08, t + .19, Y + .055 * j + .05, zb + .26, ('sonmoi', 'den', 'vangtron', 'mt#6a2a1c')[int(q.integers(0, 4))], skip='y', lm=0)
                t += .24
            elif c == 4: i = int(q.integers(0, 6)); g.box(t, Y, zb + .10, t + .27, Y + .21, zb + .115, 'go', lm=0); ve(g, f'tranh{i}', (t + .015, Y + .015, zb + .117), (t + .255, Y + .015, zb + .117), (t + .255, Y + .195, zb + .117), (t + .015, Y + .195, zb + .117), (.04, .05, .96, .95)); t += .32
def dovu(g, seed=0, L=24.2, D=7.2, y=.40):
    """the side halls: a shop along the wall, glass counters before it, straw hats on a stand"""
    a, b = L / 2, D / 2; xs = np.linspace(-a + .30, a - .30, 10)
    for i in range(2, 7):
        x = (xs[i] + xs[i + 1]) / 2; w = (xs[i + 1] - xs[i]) - .34; ke(g, x, y, -b + .36, w, seed * 10 + i); tukinh(g, x, -b + 1.75, y, w * .86, .55, .84, 0, (i + seed) % 4) if i % 2 == seed % 2 else None
    for x in (xs[3], xs[6]):
        with g.at(x + .55, y, .15): g.cyl((0, 0, 0), (0, .82, 0), .02, 'gocu', n=6); g.cyl((0, 0, 0), (0, .03, 0), .22, 'gocu', n=10); g.cyl((0, .80, 0), (0, .82, 0), .13, 'gocu', n=10); [g.lathe([(.207, .84 + .036 * k), (.198, .853 + .036 * k), (.10, .945 + .036 * k), (.006, 1.035 + .036 * k)], ('mt#d8c48e', 'mt#cdb67c', 'mt#dfcc9a')[k % 3], 16) for k in range(9)]; [g.tube([(.15 * math.cos(q), .90, .15 * math.sin(q)), (.20 * math.cos(q), .74, .20 * math.sin(q)), (.17 * math.cos(q + .5), .60, .17 * math.sin(q + .5)), (.19 * math.cos(q + 1.), .76, .19 * math.sin(q + 1.))], [.006] * 4, c, 4) for q, c in ((.4, 'mt#b8507e'), (2.5, 'mt#7a4a9a'), (4.6, 'mt#c84a4a'))]      # (nón lá, one over the other as they are sold, their ribbons hanging)
    [denlong(g, xs[i], -.35, 2.55, .15, .35) for i in (3, 5, 7)]
def kin_(g, r, b, tg, he, hr, sag, mat='sonden'):
    """what shuts the chink between the foot of a roof's small gable and the end slope under it (tk.py: roof, the same measures): one sees it from within only"""
    y1 = hr - (hr - he) * ((1 + sag) * tg - sag * tg * tg); z = b * tg - .02
    for s in (-1, 1): a, c = sorted((s * (r - .36), s * (r + .01))); g.box(a, y1 - .30, -z, c, y1 - .05, z, mat, lm=0)
def do_(g):
    with g.uv(19.5, 176.6, ry=-90): dovu(g, 0)
    with g.uv(-20.0, 177.0, ry=90): dovu(g, 1)
    with g.uv(AX['db'], 194.2): dodaibai(g); kin_(g, 12.4, 5.95, .36, 3.18, 7.0, .16)
    with g.uv(AX['db'], 208.0): dothuong(g); kin_(g, 12.2, 7.45, .38, 3.30, 8.1, .16)
def dodaibai(g):
    y = .56; xs = [-14.1, -11.1, -8.05, -5.0, -1.9, 1.9, 5.0, 8.05, 11.1, 14.1]
    R = than(.185 * 1.18, y + .12, slope(3.18, 7.0, 5.95, .16)(1.75) - .10)
    for x in (-1.9, 1.9):
        for z in (-1.75, 1.75): cotrong(g, x, z, y + .56, 3.56, R); cotrong(g, x, z, 4.06, 5.0, R) if z > 0 else None
    caudoi(g, 'cd2', 1.9, 1.75, y + .30, y + 2.76, R); caudoi(g, 'cd1', -1.9, 1.75, y + .30, y + 2.76, R)
    cheoxa(g, 1.75, 3.36, 3.92, ((-5.0, -1.9), (-1.9, 1.9), (1.9, 5.0)), tint='#a08070'); cheoxa(g, -1.75, 3.36, 3.92, ((-5.0, -1.9), (-1.9, 1.9), (1.9, 5.0)), tint='#a08070'); [mattruoc(g, 'yem', x0 + .2, 3.0, x1 - .2, 3.36, 1.75, two=True, tint='#a07060') for x0, x1 in ((-5.0, -1.9), (-1.9, 1.9), (1.9, 5.0))]; hoanhphi(g, 'vtsb', 0, 1.52, 4.02, 3.1, .82, .24)
    thamvien(g, -1.15, -.55, 1.15, 3.9, y); t = ankin(g, 0, -1.35, y, 2.35, .98, 1.26); dothu(g, 0, -1.35, t, 2.3, 'ly', 'cuc', None, True, 1); t2 = ban(g, 0, -.30, y, 1.75, .56, .86); bathuong(g, 0, -.30, t2, .13, 'su2', 14); qua(g, .42, -.28, t2, .14, .08); qua(g, -.42, -.28, t2, .14, .08, ('#b8342a', '#c9a232', '#c04a30')); homcong(g, -1.52, -.72, y)
    for s in (-1, 1):
        hac2(g, s * 2.72, 2.05, y, 1.09, ry=0); batbuu(g, s * 3.45, -1.75, y, 0, 0 if s < 0 else 4); [denlong(g, s * x, z, 3.35, .19, .55) for x, z in ((3.45, 0.0), (6.5, 0.0), (9.6, 0))]; mattruoc(g, 'vong', s * 3.45 - 1.36, y + .02, s * 3.45 + 1.36, y + 3.0, 1.74, two=True) if 0 else None
        t = anchan(g, s * 6.52, -1.75, y, 1.7, .62, 1.0); binh(g, s * 6.52 - .5, -1.75, t, 1.1, 'cuc'); binh(g, s * 6.52 + .5, -1.75, t, 1.1, 'hong', 'su2'); dinhnho(g, s * 6.52, -1.75, t, 1.1); bang(g, 2, s * 5.75, 3.55, y, -14 * s) if s > 0 else None
    chuong(g, 12.45, -.2, y, -90); khanh(g, -12.45, -.2, y, 90); hoanhphi(g, 'cknn', 6.52, 1.52, 3.62, 2.5, .34, .10); hoanhphi(g, 'cknn', -6.52, 1.52, 3.62, 2.5, .34, .10) if 0 else None
    denlong(g, 0, .6, 3.55, .24, .6); luhuongto(g, 0, 6.9, 0, .92)                                                                       # (the burner stands before the steps, in the court)
def dothuong(g):
    y = .62; Y = y + 1.2; g.box(-1.90, y, -4.25, 1.90, y + .15, -1.42, 'da', r=.03, skip='y', lm=7); g.box(-1.80, y + .15, -4.2, 1.80, y + .26, -1.50, 'dabac', r=.02, skip='y', lm=7); g.box(-1.70, y + .26, -4.2, 1.70, y + .98, -1.60, 'dabac', r=.02, skip='yY', lm=7); g.box(-1.80, y + .98, -4.2, 1.80, y + 1.07, -1.50, 'dabac', r=.02, lm=7); g.box(-1.90, y + 1.07, -4.25, 1.90, Y, -1.40, 'da', r=.03, lm=7)
    for x in (-1.13, 0, 1.13): [g.box(x - .50, y + a, -1.602, x + .50, y + b, -1.585, 'da', r=.008, lm=0) for a, b in ((.36, .39), (.85, .88))]; [g.box(x + e * .485 - .015, y + .39, -1.602, x + e * .485 + .015, y + .85, -1.585, 'da', lm=0) for e in (-1, 1)]
    g.box(-.72, Y, -3.15, .72, Y + .16, -1.86, 'sonmoi', r=.02, skip='y', lm=7); mattruoc(g, 'dai', -.70, Y + .02, .70, Y + .14, -1.857); tuong(g, 'khong', 0, -2.66, Y + .16, 1.36); kham(g, 0, -3.36, Y, 3.1, 2.62, .84); [binh(g, s * 1.28, -1.78, Y, 1.25, 'cuc' if s > 0 else 'ly', 'su1' if s > 0 else 'su2') for s in (-1, 1)]; [binh(g, s * 1.58, -2.15, Y, 1.7, None, 'su2') for s in (-1, 1)]; g.lamp('spot', 0, (0, y + 3.55, -1.35), r=.045)
    R = than(.19 * 1.18, y + .12, slope(3.30, 8.1, 7.45, .16)(1.6) - .10)
    for s in (-1, 1): [cotrong(g, s * 1.9, z, y + .62, 4.0, R) for z in (-1.6, 1.6)]; [cotrong(g, s * 5.0, z, y + .62, 4.0, R) for z in (-1.6, 1.6)]; caudoi(g, 'cd3' if s > 0 else 'cd4', s * 1.9, -1.6, y + .45, y + 3.0, R); caudoi(g, 'cd2' if s > 0 else 'cd1', s * 1.9, 1.6, y + .45, y + 3.0, R)
    cheoxa(g, 1.6, 3.98, 4.45, ((-5.0, -1.9), (-1.9, 1.9), (1.9, 5.0)), tint='#94766a'); t = anchan(g, 0, -.72, y, 2.35, .95, 1.22); dothu(g, 0, -.72, t, 2.3, 'ly', 'ly', 0, True, 2); t2 = anchan(g, 0, .42, y, 1.7, .62, .96); bathuong(g, 0, .42, t2, .16, 'su2', 16); [(qua(g, s * .42, .44, t2, .15, .09), binh(g, s * .70, .38, t2, .85, 'cuc', 'su2')) for s in (-1, 1)]
    thamvien(g, -1.2, .85, 1.2, 4.0, y); rao_(g, [(-2.35, -.2), (-2.35, 1.02), (-1.25, 1.02)], y); rao_(g, [(1.25, 1.02), (2.35, 1.02), (2.35, -.2)], y)
    tran(g, -4.75, -1.42, 4.75, 1.42, 4.62, 9, 3)
    for s in (-1, 1):
        q = don(g, s * 1.52, -.35, y, .95, .5); hac2(g, s * 1.52, -.40, q, .62, 0, True); batbuu(g, s * 3.35, -2.05, y, 0, 0 if s < 0 else 4, 4, 2.5, 1.05); [denlong(g, s * x, z, 3.75, .20, .7) for x, z in ((3.3, .2), (8.0 if 0 else 8.9, .1))]
        with g.at(0, 0, 0, ry=-90 * s):                             # the four companions sit in pairs either side of the way, looking at one another: Yan Hui and Zisi to the east, Zengzi and Mencius to the west
            for e, i in ((-1, 1 if s > 0 else 4), (1, 3 if s > 0 else 2)):
                x = e * .80; Z = -6.35; g.box(x - .74, y, Z - .72, x + .74, y + .14, Z + 1.00, 'da', r=.02, skip='y', lm=6); g.box(x - .66, y + .14, Z - .68, x + .66, y + .62, Z + .90, 'sonmoi', skip='y', lm=6); hom(g, 'xarong', 'xahoa', x - .665, y + .18, Z - .68, x + .665, y + .58, Z + .905); g.box(x - .73, y + .62, Z - .71, x + .73, y + .70, Z + .97, 'sonmoi', r=.02, lm=6); tuong(g, 'hien', x, Z + .02, y + .70, 1.24, 0)
            t = anchan(g, 0, -4.55, y, 2.75, .72, 1.04); [baivi(g, e * .80, -4.72, t, i, 1.0) for e, i in ((-1, 1 if s > 0 else 4), (1, 3 if s > 0 else 2))]; bathuong(g, 0, -4.42, t, .15, 'su2', 14); [(nen(g, e * .42, -4.42, t, .50), binh(g, e * 1.18, -4.62, t, 1.05, 'ly', 'su1'), qua(g, e * .82, -4.36, t, .13, .09), thapvang(g, 0 + e * .20, -4.74, t, .9)) for e in (-1, 1)]; [g.lamp('spot', 0, (e * .8, y + 3.2, -4.75), r=.035) for e in (-1, 1)]
            for e in (-1, 1): g.box(e * 1.25 - .62, y, -12.9, e * 1.25 + .62, y + .30, -11.0, 'da', r=.02, skip='y', lm=5)            # the ten wise, at either end: tablets in a shrine
            t = anchan(g, 0, -11.35, y + .0, 2.5, .8, 1.12); kham(g, 0, -11.95, y + .9, 2.5, 2.05, .60, True, False, True); [baivi(g, (j - 2) * .44, -11.52, t, 1 + (j % 4), .82) for j in (0, 1, 3, 4)]; bathuong(g, 0, -11.15, t, .13); [(nen(g, e * .62, -11.15, t, .46), binh(g, e * 1.02, -11.30, t, .95, 'cuc' if e > 0 else 'ly'), qua(g, e * .36, -11.10, t, .12, .08)) for e in (-1, 1)]; g.lamp('spot', 0, (0, y + 3.0, -10.6), r=.03)
        g.cyl((s * 9.6, y, -4.6), (s * 9.6, y + .03, -4.6), .24, 'den', n=12); g.cyl((s * 9.6, y, -4.6), (s * 9.6, y + 1.3, -4.6), .018, 'den', n=6)
        with g.at(s * 9.6, y + 1.45, -4.5, ry=-30 * s): [g.tube([(r * math.cos(a), r * math.sin(a), .06 - .3 * r * r) for a in np.linspace(0, 2 * math.pi, 17)], .005, 'den', 4, caps=False) for r in (.30, .22, .14)]; [g.tube([(0, 0, .07), (.30 * math.cos(a), .30 * math.sin(a), .03)], .004, 'den', 3, caps=False) for a in np.linspace(0, 2 * math.pi, 13)[:-1]]; g.ball(0, 0, 0, .05, 'den', 8, 5)
    denlong(g, 0, 1.0, 3.9, .25, .5)
# ── the academy ──
def hocdo(g):
    c = AX['th']
    with g.uv(c, 263.4): dotien(g); kin_(g, 13.1, 7.15, .36, 3.45, 8.55, .16, 'mt#3a2a1e')
    with g.uv(c - .4, 281.6): dohau(g); kin_(g, 11.2, 5.90, .38, 8.15, 11.9, .18, 'mt#3a2a1e')
def dotien(g):
    """the front hall: the way through, a board over it, walls of pictures, cases"""
    y = .72; hoanhphi(g, 'hien', 0, -4.98, 3.05, 3.2, .72, .22)
    for s in (-1, 1):
        g.box(s * 5.65 - 3.05, y, -5.0, s * 5.65 + 3.05, y + 2.5, -4.86, 'mt#e6e2d6', skip='y', lm=8); g.box(s * 5.65 - 3.1, y + 2.5, -5.02, s * 5.65 + 3.1, y + 2.66, -4.82, 'sonmoi', lm=6); g.box(s * 5.65 - 1.75, y + .62, -4.86, s * 5.65 + 1.75, y + 2.25, -4.83, 'nhungdo', lm=8); [tranh(g, k if s > 0 else (k + 3) % 6, s * 5.65 - 1.45 + .75 * k, y + 1.18, s * 5.65 - .90 + .75 * k, y + 1.60, -4.82) for k in range(4)]; [tranh(g, 7 if e * s > 0 else 0, s * 5.65 + e * 2.42 - .42, y + 1.0, s * 5.65 + e * 2.42 + .42, y + 1.63, -4.85) for e in (-1, 1)]
        tukinh(g, s * 5.6, -3.7, y, 2.2, .8, .82, 0, 0 if s > 0 else 2); tukinh(g, s * 9.4, .3, y, 1.7, .85, .82, 90, 1); vachtranh(g, *sorted((s * 9.0, s * 14.6)), y, -5.24, 2.6, 1, 5 + s); [denlong(g, s * x, z, 3.55, .21, .75) for x, z in ((3.6, .2), (6.95, .2), (10.2, .2), (6.95, -3.6))]; bang(g, 3 if s > 0 else 0, s * 3.0, 3.1, y, -12 * s)
        for k in range(3): g.box(s * (11.2 + 1.0 * k) - .24, y, 1.7, s * (11.2 + 1.0 * k) + .24, y + .44, 2.1, 'go', r=.01, skip='y', lm=0)
    denlong(g, 0, -1.2, 3.85, .30, .7)
def dohau(g):
    """the rear hall: below, Chu Văn An in bronze under his arch, the academy's story along the walls; above, three kings on their thrones"""
    y = .72; F = 4.35; Y = F + .05
    g.box(-1.75, y, -5.75, 1.75, y + .30, -2.75, 'da', r=.02, skip='y', lm=7); g.box(-1.55, y + .30, -5.6, 1.55, y + .92, -2.95, 'sonmoi', skip='yY', lm=6); hom(g, 'xarong', 'xahoa', -1.555, y + .34, -5.6, 1.555, y + .88, -2.945, lm=8); g.box(-1.68, y + .92, -5.7, 1.68, y + 1.02, -2.85, 'sonden', r=.02, lm=6); kham(g, 0, -3.35, y + 1.02, 3.0, 2.30, 2.25, dinh=False); g.lamp('spot', 0, (0, y + 3.2, -2.4), r=.04); hoanhphi(g, 'tkch', 0, -3.20, 3.62, 2.5, .50, .16)
    for s in (-1, 1): caudoi(g, 'cd5' if s > 0 else 'cd6', s * 2.0, -4.0, y + .45, y + 2.95, than(.21, y + .12, 8.4)); batbuu(g, s * 3.55, -4.25, y, 0, 0 if s < 0 else 4, 4, 2.45, 1.2); g.box(s * 1.62 - .36, y, -1.05, s * 1.62 + .36, y + .14, .05, 'da', r=.02, skip='y', lm=6); hac2(g, s * 1.62, -.52, y + .14, .96)
    t = ankin(g, 0, -1.85, y, 2.4, .95, 1.18); dothu(g, 0, -1.85, t, 2.35, 'ly', 'ly', None, True, 1); thamvien(g, -1.05, -.9, 1.05, 5.4, y); homcong(g, 1.42, .75, y, -10)
    for s in (-1, 1):
        vachtranh(g, *sorted((s * 5.75, s * 8.75)), y, -6.38, 2.7, 1, 21 + s); vachtranh(g, *sorted((s * 13.0, s * 15.9)), y, -6.38, 2.7, 1, 31 + s); vachtranh(g, *sorted((s * 5.75, s * 8.75)), y, 6.36, 2.7, -1, 41 + s); vachtranh(g, *sorted((s * 13.0, s * 15.9)), y, 6.36, 2.7, -1, 51 + s)
        tukinh(g, s * 7.2, -5.35, y, 2.0, .75, .82, 0, 1); tukinh(g, s * 7.2, 0, y, 2.4, .95, .82, 0, 0 if s > 0 else 2); tukinh(g, s * 14.4, 0, y, 2.0, .85, .82, 90, 3); [denlong(g, s * x, z, 3.05, .19, .42) for x, z in ((3.7, 2.0), (3.7, -2.0), (7.2, -2.0), (7.2, 2.2), (14.4, -2.4), (14.4, 2.4))]
        for z in (-5.2, 5.2): g.lamp('spot', 0, (s * 7.2, 3.7, z * .80), r=.05); g.lamp('spot', 0, (s * 14.4, 3.7, z * .80), r=.05)
        g.lamp('spot', 0, (s * 1.9, 3.75, 3.2), r=.045)
    mohinh(g, 7.2 if 0 else 0, 3.6, y) if 0 else None
    for x, k, b, cd in ((0, .92, 'qhtc', ('cd5', 'cd6')), (-6.2, .87, 'vgdp', ('cd5', 'cd6')), (6.2, .87, 'hhnh', ('cd5', 'cd6'))):
        g.box(x - 1.35, Y, -3.95, x + 1.35, Y + .62, -2.05, 'sonmoi', r=.02, skip='y', lm=6); hom(g, 'xarong', 'xahoa', x - 1.355, Y + .06, -3.95, x + 1.355, Y + .56, -2.045, lm=8); g.box(x - 1.42, Y + .62, -3.98, x + 1.42, Y + .70, -1.98, 'sonden', r=.02, lm=6); ngai(g, x, -3.10, Y + .70, k); kham(g, x, -2.28, Y + .70, 2.55, 2.0, 1.62, dinh=False, tint=''); hoanhphi(g, b, x, -2.02, Y + 2.98, 2.15, .46, .12); g.lamp('spot', 0, (x, Y + 2.55, -1.55), r=.035)
        t = anchan(g, x, -1.22, Y, 2.0, .72, 1.02); dothu(g, x, -1.22, t, 1.95, 'ly', 'hong', None, x == 0, 1 if x else 2); denlong(g, x, .9, Y + 2.75, .22, .55)
        for s in (-1, 1): X = x + s * 1.62; g.box(X - .10, Y, -2.26, X + .10, Y + 2.72, -2.06, 'sonmoi', r=.015, skip='y', lm=5); mattruoc(g, cd[0] if s > 0 else cd[1], X - .13, Y + .30, X + .13, Y + 2.55, -2.05, dung=True)
    for s in (-1, 1): batbuu(g, s * 3.1, -2.1, Y, 0, 0 if s < 0 else 4, 4, 2.4, 1.05); hac2(g, s * 1.45, -.25, Y, .74); binh(g, s * 2.35, -1.5, don(g, s * 2.35, -1.5, Y, .36, .46), 2.1, None, 'su2'); denlong(g, s * 9.6, .3, Y + 2.75, .22, .55)
def hoctuong(g):
    """the four bronzes cast in Ngũ Xã in 2003: the teacher with his fan below, the three kings above, a metre forty high"""
    with g.uv(AX['th'] - .4, 281.6): tuong(g, 'chu', 0, -4.45, .72 + 1.02, 1.12, 0, 'dong'); [tuong(g, 'vua', x, -3.08, 4.40 + .70 + .10 * k, k, 0, 'dong') for x, k in ((0, .92), (-6.2, .87), (6.2, .87))]
def ngai(g, x, z, y, s=1.):
    """a throne with a dragon back and dragon arms"""
    with g.at(x, y, z, s=s): g.box(-.55, 0, -.42, .55, .10, .62, 'sonden', r=.02, skip='y', lm=0); mattruoc(g, 'lung', -.50, .10, .50, 1.55, -.36, part=(.0, .15, 1, 1)); g.box(-.52, .10, -.42, .52, 1.57, -.365, 'sonmoi', r=.02, lm=0); mattruoc(g, 'dinh', -.56, 1.55, .56, 1.80, -.38, two=True); [(g.tube([(sx * .50, .92, -.36), (sx * .53, .90, .0), (sx * .53, .84, .30), (sx * .55, .92, .46), (sx * .54, 1.0, .54)], [.035, .035, .04, .05, .03], 'vangtron', 7), g.box(sx * .52 - .025, .10, -.34, sx * .52 + .025, .84, .34, 'sonmoi', lm=0), g.tube([(sx * .53, .10, .36), (sx * .53, .86, .32)], .03, 'vangtron', 6)) for sx in (-1, 1)]
# ── the steles ──
def bia(g, x, z, y, ry=0, h=1.5, w=.92, t=.2, k=0, s=1., cu=0):
    """a stele on its tortoise, which looks towards +z; k: which of the four faces it wears"""
    with g.at(x, y, z, ry=ry):
        P, T, N = hinh.ruabia(cu)['rua']; q = s * .86; g.add(P * q, N, np.stack([.5 + P[:, 0] / 1.6, .5 - (P[:, 2] - .04) / 2.4], 1), T, 'mai', lm=0)
        y0 = .345 * q; W = w / 2; g.box(-W * 1.05, y0 - .06, -t / 2 - .16, W * 1.05, y0 + .07, t / 2 - .04, 'dabia', r=.015, skip='y', lm=0); y0 += .07; a = np.linspace(0, math.pi, 11); o = [(-W, 0), (W, 0)] + [(W * .976 * math.cos(q_), h * (.8535 + .137 * max(math.sin(q_), 0) ** .8)) for q_ in a]; o[2] = (W, o[2][1]); o[-1] = (-W, o[-1][1]); u0, v0, u1, v1 = cel(f'bia{k}')
        import mapbox_earcut as E
        for zz, bk in ((t / 2, False), (-t / 2, True)):
            p = np.array(o); T = E.triangulate_float64(p, np.array([len(p)], np.uint32)).reshape(-1, 3).astype(int); A_, B_, C_ = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; sg = (B_[:, 0] - A_[:, 0]) * (C_[:, 1] - A_[:, 1]) - (B_[:, 1] - A_[:, 1]) * (C_[:, 0] - A_[:, 0]); T[sg < 0] = T[sg < 0][:, ::-1]; T = T[:, ::-1] if bk else T
            U = np.stack([u0 + (u1 - u0) * (p[:, 0] / w * (-1 if bk else 1) + .5), v0 + (v1 - v0) * p[:, 1] / h], 1); g.add(np.c_[p[:, 0], p[:, 1] + y0, np.full(len(p), zz - .10)], np.tile([0, 0, -1. if bk else 1.], (len(p), 1)), U, T, 'bia', p * ([-1, 1] if bk else [1, 1]), 12)
        n = len(o); p = np.array(o + [o[0]]); d = np.gradient(p, axis=0); no = nrm(np.stack([d[:, 1], -d[:, 0], np.zeros(n + 1)], 1)); A = np.c_[p[:, 0], p[:, 1] + y0, np.full(n + 1, t / 2 - .10)]; B = np.c_[p[:, 0], p[:, 1] + y0, np.full(n + 1, -t / 2 - .10)]; T = []
        for i in range(1, n): T += [[i, n + 1 + i + 1, i + 1], [i, n + 1 + i, n + 1 + i + 1]]
        g.add(np.concatenate([A, B]), np.concatenate([no, no]), np.concatenate([p, p + [.2, 0]]), T, 'dabia', lm=0)
ROW = [(23.4, 121.5, 1), (29.2, 121.5, 1), (23.8, 145.9, 1), (29.6, 145.9, 1), (-25.2, 122.6, -1), (-31.0, 122.8, -1), (-24.8, 145.2, -1), (-30.4, 145.4, -1)]; NHA = [(24.4, 133.8, 1), (-26.1, 134.5, -1)]
def biada(g):
    """eighty-two of them: ten in each of the eight houses, one in each small house between"""
    for u, v, s in ROW:                                            # (they face the well)
        with g.uv(u, v, ry=-90 * s):
            kin_(g, 6.75, 3.12, .42, 2.62, 4.35, .2, 'mt#2c211a')
            r = np.random.default_rng(int(abs(u) * 10 + v) + (7 if u < 0 else 0))
            for i, x in enumerate(np.linspace(-7.2, 7.2, 10)): e = r.random(4); bia(g, x, .15, .36, r.uniform(-1.2, 1.2), 1.32 + .38 * e[0], .86 + .20 * e[1], .17 + .06 * e[2], int(r.integers(1, 4)), .88 + .10 * e[3], int(r.integers(0, 3)))
    for u, v, s in NHA:
        with g.uv(u, v, ry=-90 * s): kin_(g, 1.75, 3.97, .40, 3.17, 5.1, .2, 'mt#2c211a'); bia(g, 0, -.1, .52, 0, 2.05, 1.32, .26, 0 if s > 0 else 1, 1.18, 0)
