"""Trường Thể thao Thiếu niên 10-10, C5A Giảng Võ, in axes of its own: x along the hall's lane side toward the playing field, z toward the lane before its gate, y up from the yard; zero is the hall's corner between yard and lane.
PLACE says where those axes lie in the region. What is measured, seen or guessed: ../README.md.
  nha       what stood there from 2000 on: the hall of two great rooms with four storeys of small ones on its yard side, the pool on its columns, the round tower with its two winding flights, yard, fence, gate, the keeper's house
  trong     what stands in it: the class-room of the chess players, the lobby's few things
  ban, bg(…)   the lower hall laid out for a tournament, and the cloth that hung there, on the days of the three his papers speak of
  dat, co   the playing field: red earth until the autumn of 2013, turf within nets after it
  nhab      the house of two storeys beyond the field (from 2010)"""
import sys, math, numpy as np
sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']
from sk import *; import smats; from xedap import rank, bicycle
M = smats.M; P = smats.P; PIC = smats.PIC; PLACE = (873.0, 393.0, -21.68)
cutm = lambda m, r=.7, **k: dict(map=m, color='#ffffff', tile=[1, 1], clamp=True, rough=r, alpha='blend', **k)
M['glowlop'] = dict(color='#ffffff', rough=.5, emi=(1, 1, 1), lamp='lop')
M.update(vang=P('tt_vang', '#fff0de', 4.2, .93, nmap='lime_n', nk=.35), cot=P('tt_vang', '#f6f1e6', 4.2, .9, nmap='lime_n', nk=.3), kem=P('tt_son', '#f6eec4', 3., .92, nmap='lime_n', nk=.2, even=True), kemr=P('tt_son', '#f7efcf', 3., .92, nmap='lime_n', nk=.2, even=True), trang=P('tt_son', '#f6f2ea', 3., .92, nmap='lime_n', nk=.2, even=True), gach40=P('tt_gachsan', '#ffffff', 2., .24), matban=dict(map='tt_matban', color='#ffffff', tile=[1, 1], clamp=True, rough=.30), cotuong=PIC('tt_cotuong', .4), dongho2=PIC('tt_dongho2', .3), bat=P('tt_bat', '#ffffff', 3.2, .95), hal=dict(color='#ffffff', rough=.4, emi=(1., .97, .88), lamp='hal'), xanhtran=P('tt_son', '#dfe9ed', 3., .9),
 thap=P('tt_thap', '#ffffff', 1.32, .3), san=P('tt_san', '#f7efe1', 4., .94, nmap='concrete_n', nk=.3), da=P('tt_da', '#ffffff', 2.6, .5), datdo=P('tt_datdo', '#ffffff', 6., .98), co=P('tt_co', '#ffffff', 4., .96), xm=P('tn_xm', '#ffffff', 5., .94, nmap='concrete_n', nk=.3), dat=P('tn_dat', '#ffffff', 4., .98, nmap='concrete_n', nk=.8),
 nhom=dict(color='#a8aeb4', rough=.36, metal=.25), kinh=dict(color='#3b7a67', rough=.05, opacity=.50, two=True, shine=1.), kinht=dict(color='#8aa79c', rough=.05, opacity=.20, two=True, shine=.9), go=P('tt_sango', '#ffffff', [2.4, 1.52], .26), sanxanh=dict(color='#2c7360', rough=.42), buoc=P('tt_buoc', '#ffffff', 1.2, .5), bebe=dict(map='tt_gachbe', color='#b4c0cc', tile=[1, 1], rough=.05), bathtile=P('tt_gachnho', '#ffffff', 1., .2), cotbe=P('tt_son', '#f1e298', 3., .9, nmap='lime_n', nk=.2), gachtuong=P('tt_gachtuong', '#ffffff', 1.2, .22), sannuoc=P('tt_sannuoc', '#ffffff', 2.6, .27), tranbe=dict(map='tt_tranbe', color='#ffffff', tile=[3.91, 3.84], rough=.85), tuongbe=P('tt_son', '#f0e2a8', 3., .92, nmap='lime_n', nk=.2), rembe=dict(color='#4d6250', rough=.8, two=True, thin=.12), ro=dict(color='#c4383a', rough=.45, two=True), dongho=PIC('tt_dongho', .3), noiquy=PIC('tt_noiquy', .6), so=PIC('tt_so', .7), moc=cutm('tt_moc', .4), phuhuynh=cutm('tt_phuhuynh', .4), nuoi=PIC('tt_nuoi', .6), gachbon=P('whitetile', '#c9d0d0', .9, .3),
 maihall=P('tin', '#ffffff', .76, .5, nmap='tin_n', nk=.8), maibe=P('tin', '#ffffff', .76, .5, nmap='tin_n', nk=.8), maib=P('tin', '#6f9c94', .76, .5, nmap='tin_n', nk=.8), vong=cutm('tt_vong'), mon=cutm('tt_mon'), bien=PIC('tt_bien', .3), thongbao=PIC('tt_thongbao', .6), banco=PIC('tt_banco', .4), treo=PIC('tt_treo', .8), bangvang=PIC('tt_bangvang', .3), khung=PIC('tt_khung', .3), cua=PIC('tt_cua', .35), bg08=PIC('tt_bg08', .8), bg11=PIC('tt_bg11', .8), bg01=PIC('tt_bg01', .8), den=PIC('tt_baihoc', .6), tin_=PIC('tt_tin', .5),
 vet=dict(map='tt_vet', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), chan=dict(map='tt_chan', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), inox=dict(color='#ffffff', rough=.34), reu=dict(map='tn_reu', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), reud=dict(map='tn_reud', color='#ffffff', tile=[1, 1], clamp=True, rough=.96, alpha='blend'), luoi=dict(map='tt_luoi', color='#22392c', tile=[.24, .24], rough=.8, alpha='blend', two=True), luoit=dict(map='tt_luoi', color='#e4e6e0', tile=[.20, .20], rough=.8, alpha='blend', two=True), man=dict(color='#a98a52', rough=.9, two=True, thin=.2), rem=dict(color='#33443a', rough=.8, two=True), tan=dict(color='#5f7a3c', rough=.7, two=True, thin=.30), bulbg=dict(color='#fff0d8', rough=.5, emi=(1., .80, .52), lamp='bulb'), halo=dict(color='#ffffff', rough=.4, emi=(1., .97, .90), lamp='halo'))
IRON = 'mt#23282a'; ALU = 'pl#e9ecec'; INOX = 'inox#c0c6c9'; STEP = 'buoc'; SOF = 'trang#e6e4da'; PALE = 'trang'; DARK = 'gl#1d2624'
F0, F1, F2, F3 = .30, 3.74, 6.90, 10.05; LX, HX, HZ = 25.5, 27.0, -36.3; EAVE, RIDGE, RX = 13.1, 14.33, 13.5; IN = 6.74      # (IN: the wall between the small rooms and the two halls: its face to them at 6.84, before it pillars that stand out to PIL)
def face(side, x, z): return dict(x=x, z=z, ry={'S': 0, 'W': -90, 'N': 180, 'E': 90}[side])
def foot(k, x0, x1, z=.012, h=.5, y=0., seed=0, w=2.2, mat='chan'):
    """dust along a wall's foot (mat 'reu': the damp of an old one), in pieces that do not come back too soon"""
    n = max(1, round((x1 - x0) / w)); s = (x1 - x0) / n
    for i in range(n): f = (i * 7 + seed) % 3; u = (.0, .5) if f == 0 else (.5, 1.) if f == 1 else (1., .5); pic(k, x0 + i * s, y, x0 + (i + 1) * s, y + h * (.8 + .4 * ((i * 5 + seed) % 4) / 3), mat, z, 6, uv=((u[0], 0), (u[1], 0), (u[1], 1), (u[0], 1)))
def run(k, x0, x1, y0, y1, z=.012, mat='vet'):
    """what the rain drew down a wall from an edge above it"""
    if mat == 'reud': return pic(k, x0, y0, x1, y1, mat, z, 6)
    n = max(1, math.ceil((x1 - x0) / 3.)); s = (x1 - x0) / n
    for i in range(n): w = min(1., s / 3.); a = ((x0 + i * s) * .377 % 1) * (1 - w); a, b = (a, a + w) if i % 2 == 0 else (a + w, a); pic(k, x0 + i * s, y0, x0 + (i + 1) * s, y1, mat, z, 4, uv=((a, 0), (b, 0), (b, 1), (a, 1)))
def bars(k, xs, y0, y1, z, w=.05, d=.06, mat=ALU): [k.box(x - w / 2, y0, z - d, x + w / 2, y1, z, mat, lm=0, skip='yY') for x in xs]
def rows(k, ys, x0, x1, z, w=.05, d=.06, mat=ALU): [k.box(x0, y - w / 2, z - d, x1, y + w / 2, z, mat, lm=0) for y in ys]
def glass(k, x0, y0, x1, y1, z, mat='kinh'): k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), mat, lm=0)
def awning(k, x0, y0, x1, y1, a, z=.0, mat='kinh'):
    """a light hung at its top, pushed out by so many degrees"""
    with k.at((x0 + x1) / 2, y1, z, rx=-a): w, h = (x1 - x0) / 2, y1 - y0; [k.box(q, -h, -.02, q + .05, 0, .025, ALU, lm=0) for q in (-w, w - .05)]; [k.box(-w + .05, q, -.02, w - .05, q + .05, .025, ALU, lm=0) for q in (-h, -.05)]; glass(k, -w + .05, -h + .05, w - .05, -.05, 0, mat)
def slabup(k, x0, z0, x1, z1, y, t, top, under=SOF, edge='vang', lm=5, skip=''): k.box(x0, y - t, z0, x1, y, z1, edge, lm=lm, skip=skip, mats=dict(Y=top, y=under))
def tubelamp(k, x, y, z, ry=0, name='tube'):
    with k.at(x, y, z, ry=ry): k.box(-.62, -.055, -.05, .62, 0, .05, 'pl#e4e5e0', lm=0); k.box(-.58, -.085, -.016, .58, -.055, .016, 'glow' if name == 'tube' else 'glow' + name, lm=0); k.lamp(name, 2, (0, -.09, 0), (.57, 0, 0), (0, 0, 0), .02, 0)
def dome(k, x, y, z, drop=.9, name='halo'):
    """a lamp in a dented tin bell on a rod, as they hang in halls"""
    with k.at(x, y - drop, z): k.cyl((0, .30, 0), (0, drop, 0), .012, 'mt#c9c6b4', n=4, caps=False); k.lathe([(.06, .16), (.07, .30), (.03, .32)], 'mt#6d6a5c', 8); k.lathe([(.24, 0), (.20, .10), (.09, .17), (.06, .16), (.18, .09), (.225, 0)], 'inox#8b8a80', 14); k.ball(0, .07, 0, .055, name, 8, 6); k.lamp(name, 0, (0, -.01, 0), r=.09)
def fan(k, x, y, z, a, drop=.55, col='mt#5f9a86'):
    with k.at(x, y - drop, z, ry=a):
        k.cyl((0, 0, 0), (0, drop, 0), .015, col, n=5, caps=False); k.lathe([(1e-3, -.12), (.10, -.10), (.12, -.03), (.05, .02)], col, 9)
        for q in (0, 120, 240):
            with k.at(0, -.06, 0, ry=q): k.box(.10, -.006, -.065, .74, .006, .065, col, lm=0)
def rail(k, pts, h=.85, step=.14, r=.018, mat=INOX, low=.12, mid=True, ends=True):
    """a rail of steel along points on the floor's edge: a pipe on top, a rod under it, thin uprights, a post at every corner"""
    Q = np.asarray(pts, float); up = np.array([0, h, 0]); k.tube(Q + up, r * 1.35, mat, n=6); k.tube(Q + up * .82, r * .6, mat, n=4, caps=False); k.tube(Q + [0, low, 0], r * .6, mat, n=4, caps=False); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; n = max(1, round(L[-1] / step))
    for i in range(n + 1):
        s = L[-1] * i / n; p = np.array([np.interp(s, L, Q[:, j]) for j in range(3)]); big = i % 7 == 0 or i == n; k.cyl(p + [0, 0 if big else low, 0], p + up * (1 if big else .82), r if big else r * .42, mat, n=5 if big else 4, caps=False)

# ── the hall from outside ──
def shape(z0y=0.): return None
SM = [9.94, 16.09, 22.31]; WW = 1.02; WU, WL = (8.30, 11.26), (1.74, 4.89)
# (the halls' windows: 2.04 m wide, their sills 1.44 m over the floor, 3.15 m high: three photographs of the lower hall and one of the upper, each solved for its camera, agree on that to a pixel or two)
LG = (.48, 6.60); LR = [3.45, 3.70, 4.92, 6.23, 7.45, 8.76, 9.97, 11.22]
def sidewin(k, x0, y0, x1, y1, open_=0, z=-.10, n=3):
    """a window of white aluminium as the halls have them: two rows of panes, three to a row, and under them three lights hung at their top and pushed out; the one toward the field is four panes wide and slides"""
    h = y1 - y0; t, r = y0 + h * .40, y0 + h * .765; w = (x1 - x0) / n; X = [x0 + w * i for i in range(1, n)]; glass(k, x0, t, x1, y1, z - .03, 'kinht'); frame(k, x0, y0, x1, y1, .05, .07, ALU, z); rows(k, (t,), x0 + .05, x1 - .05, z, .10, .08); rows(k, (r,), x0 + .05, x1 - .05, z, .05, .06); bars(k, X, t, y1 - .05, z, .05, .06)
    if n == 3 and open_: bars(k, X, y0 + .05, t, z, .07, .07); [awning(k, a + .03, y0 + .04, a + w - .03, t - .05, open_ * q, z + .02, 'kinht') for a, q in zip([x0] + X, (1., .9, 1.05))]
    else: glass(k, x0, y0, x1, t, z - .03, 'kinht'); bars(k, X if n == 3 else [x0 + w * q for q in (.92, 2.0, 3.08)], y0 + .05, t, z, .08, .07)
def vent(k, x, y):
    """the green tin mouth of a fan high on the wall"""
    k.box(x - .36, y, 0, x + .36, y + .78, .10, 'mt#4c5a50', lm=0, skip='z'); A = [(.10, y + .78), (.62, y + .50), (.62, y + .30), (.10, y + .02)]; prism(k, A, x - .36, x + .36, 'mt#5a6f60', 0)
def laneside(k):
    """its side to the lane: the glazed bay of the stairs, a sunk panel with the black board, a door in steps, three pairs of tall windows on either floor"""
    O = [(0, 0), (3.73, 0), (3.73, 2.72), (3.88, 2.72), (3.88, 2.87), (4.03, 2.87), (4.03, 3.02), (6.32, 3.02), (6.32, 2.87), (6.47, 2.87), (6.47, 2.72), (6.62, 2.72), (6.62, 0), (LX, 0), (LX, 6.26), (HX, 6.26), (HX, EAVE), (RX, RIDGE), (0, EAVE)]; W = [rect(c + s * 1.28 - WW, y0, c + s * 1.28 + WW, y1) for c in SM for s in (-1, 1) for y0, y1 in (WU, WL)]; G = rect(LG[0], LR[0], LG[1], LR[-1]); N = rect(.61, .55, 3.14, 3.02)
    poly(k, O, W + [G, N], 'vang', 0, lm=16); [reveal(k, h, 0, -.22, 'vang', 8) for h in W + [G]]; reveal(k, N, 0, -.07, 'vang', 6); pic(k, .61, .55, 3.14, 3.02, 'vang', -.07, 12, uv=((0, 0), (.6, 0), (.6, .6), (0, .6))); D = [(3.73, 0), (3.73, 2.72), (3.88, 2.72), (3.88, 2.87), (4.03, 2.87), (4.03, 3.02), (6.32, 3.02), (6.32, 2.87), (6.47, 2.87), (6.47, 2.72), (6.62, 2.72), (6.62, 0)]
    for a, b in zip(D[:-1], D[1:]):                                              # the door's jambs and the steps of its head
        a, b = np.array(a), np.array(b); d = b - a; n = np.array([d[1], -d[0]]) / np.hypot(*d); A = [(*a, 0), (*a, -.5), (*b, -.5), (*b, 0)]; k.quad(*(A if np.cross(np.array(A[1]) - A[0], np.array(A[3]) - A[0]) @ np.array([*n, 0]) > 0 else A[::-1]), 'vang', lm=8)
    k.box(.63, .83, -.06, 3.06, 2.09, -.02, 'mt#3a3d3d', skip='z', lm=0); pic(k, .66, .86, 3.03, 2.06, 'thongbao', -.018, 24)
    for c in SM:
        for y, h in ((WU[1] + .15, .13), (WL[1] + .19, .13)): k.box(c - 2.7, y, 0, c + 2.7, y + h, .42, 'trang#e9e0c2', lm=8, skip='z'); run(k, c - 2.6, c - 1.9, y - 1.2, y, .008)
        k.box(c - 2.7, WU[0] - .19, 0, c + 2.7, WU[0] - .10, .16, 'trang#e9e0c2', lm=6, skip='z')
        for s in (-1, 1):
            x = c + s * 1.28; sidewin(k, x - WW, WU[0], x + WW, WU[1], 24 if (int(c) + s) % 3 else 0); sidewin(k, x - WW, WL[0], x + WW, WL[1], 21); k.box(x - WW - .05, WL[0] - .08, -.02, x + WW + .05, WL[0], .07, 'trang#e9e0c2', lm=0)
    [vent(k, x, 12.0) for x in (8.87, 14.2, 16.75, 22.95)]
    # the glazed bay
    x0, x1 = LG; bars(k, [x0 + (x1 - x0) * i / 8 for i in range(9)], LR[0], LR[-1], -.05, .055, .09); bars(k, [(x0 + x1) / 2], LR[0], LR[-1], -.045, .16, .10); rows(k, LR[1:-1], x0, x1, -.05, .055, .09); [rows(k, [y], x0, x1, -.05, .07, .09) for y in (LR[0] + .03, LR[-1] - .03)]; glass(k, x0, LR[0], x1, LR[-1], -.09); k.box(-.0, LR[0] - .12, 0, LG[1] + .25, LR[0], .10, 'trang#e9e0c2', lm=6, skip='z')
    p = (x1 - x0) / 8; [awning(k, x0 + p * i + .03, LR[j] + .03, x0 + p * (i + 1) - .03, LR[j + 1] - .03, 24, .0) for i, j in ((5, 5), (6, 5), (2, 1), (5, 1), (6, 1))]
    k.box(0, 0, 0, 3.73, .36, .035, 'vang#e6dcc0', lm=6, skip='zyx'); k.box(6.62, 0, 0, LX, .36, .035, 'vang#e6dcc0', lm=6, skip='zy'); foot(k, .1, 3.7, .040, .6, 0, 2); foot(k, 6.7, LX - .1, .040, .7, 0, 5); [run(k, x, x + .5, 10.9, EAVE - .1) for x in (.02, 6.8, 12.6, 19.2, 24.4)]; [run(k, x, x + .42, 4.9, 7.9) for x in (7.0, 13.0, 19.2)]; k.cyl((LX - .16, 0, .06), (LX - .16, 6.26, .06), .05, 'pl#d8d2b4', n=7, caps=False)
    prism(k, [(0, -.02), (.26, -.02), (.26, .14), (0, .14)], 0, 1, 'vang', 0) if 0 else None
def cupola(z, A=1.15, zc=-17.9, w=13.): t = np.clip((np.asarray(z, float) - zc) / w, -1, 1); return A * (1 + np.cos(math.pi * t)) / 2
"""(how far the face toward the field swells out at z: from the air, 2002 and 2013: about 1.2 m in its middle)"""
def swell(k, z0, z1, x, y0, y1, mat, out=0., n=36, lm=6, inside=False):
    """an upright skin that follows that swelling, x + out from the axis; seen from the field (or, inside, from the hall)"""
    z = np.linspace(z0, z1, n + 1); X = x + out + cupola(z); L = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(z)))]; nx = np.gradient(z); nz = -np.gradient(X); q = np.hypot(nx, nz); N = np.stack([nx / q, 0 * nx, nz / q], 1) * (1 if z1 > z0 else -1); N = -N if inside else N
    Pt = np.r_[np.c_[X, np.full(n + 1, y0), z], np.c_[X, np.full(n + 1, y1), z]]; T = np.array([t for i in range(n) for t in ([i, i + 1, n + 2 + i], [i, n + 2 + i, n + 1 + i])]); a, b, c = Pt[T[0]]; T = T if np.cross(b - a, c - a) @ N[0] > 0 else T[:, ::-1]; Lt = np.r_[np.c_[L, np.zeros(n + 1)], np.c_[L, np.full(n + 1, y1 - y0)]]; k.add(Pt, np.r_[N, N], Lt + k.rng.random(2) * 3, T, mat, Lt, lm)
def swellflat(k, z0, z1, xa, xb, y, mat, up=True, oa=0., ob=0., bend=(0, 1), n=36, lm=6):
    """a flat piece from x = xa to xb, either edge of which may follow the swelling"""
    z = np.linspace(z0, z1, n + 1); A = xa + oa + bend[0] * cupola(z); B = xb + ob + bend[1] * cupola(z); Pt = np.r_[np.c_[A, np.full(n + 1, y), z], np.c_[B, np.full(n + 1, y), z]]; T = np.array([t for i in range(n) for t in ([i, n + 1 + i, n + 2 + i], [i, n + 2 + i, i + 1])]); a, b, c = Pt[T[0]]; s = np.cross(b - a, c - a)[1]; T = T if (s > 0) == up else T[:, ::-1]; Lt = Pt[:, [0, 2]]; k.add(Pt, np.tile([0, 1. if up else -1., 0], (len(Pt), 1)), Lt, T, mat, Lt, lm)
BAYF = [3.70, 9.3, 15.1, 20.95, 26.8, 32.35]; TALL, TH = 1.93, 4.5; EW = (1.46, 1.72, 4.96)      # (toward the field: from the floor up, 3.86 m wide; the two at the ends no more than windows)
def tallwin(k, c, y, h=TH, op=False, z=-.10):
    """a window from the floor up: two rows of three panes; under them a glass door of two leaves between lights that slide, glass below those too"""
    x0, x1 = c - TALL, c + TALL; d = .66; glass(k, x0, y + 2.63, x1, y + h, z - .03, 'kinht'); frame(k, x0, y, x1, y + h, .06, .08, ALU, z, bottom=False); rows(k, (y + 2.63,), x0, x1, z, .10, .08); rows(k, (y + 3.92,), x0, x1, z, .05, .06); bars(k, (c - d, c + d), y, y + h, z, .07, .08)
    for a, b in ((x0, c - d), (c + d, x1)): glass(k, a, y, b, y + 2.63, z - .03, 'kinht'); rows(k, (y + 1.28,), a, b, z, .07, .07); rows(k, (y + .03,), a, b, z, .06, .07); bars(k, ((a + b) / 2,), y + 1.28, y + 2.6, z, .08, .06)
    for s in (-1, 1):
        with k.at(c + s * (d - .03), 0, z - .03, ry=(0 if s < 0 else 180) + (0 if not op else (100 if s < 0 else -96))): w = .62; [k.box(a, y + .02, -.02, a + .07, y + 2.55, .02, ALU, lm=0) for a in (0, w - .07)]; [k.box(.07, y + b, -.02, w - .07, y + b + .07, .02, ALU, lm=0) for b in (.02, .86, 1.66, 2.48)]; glass(k, .07, y + .09, w - .07, y + 2.48, 0, 'kinht')
def fieldside(k):
    """its face to the field: below a wall with windows from the floor up, set back under a ledge; over it a wall of glass, gently swollen, its ends in steps"""
    with k.at(**face('E', LX, 0)):
        L = -HZ; H = [rect(c - EW[0], EW[1], c + EW[0], EW[2]) for c in (BAYF[0], BAYF[-1])] + [rect(c - TALL, F0, c + TALL, F0 + TH) for c in BAYF[1:-1]]; poly(k, rect(0, 0, L, 6.26), H, 'vang', 0, lm=14); [reveal(k, h, 0, -.22, 'vang', 6) for h in H]
        for c in (BAYF[0], BAYF[-1]): sidewin(k, c - EW[0], EW[1], c + EW[0], EW[2], 0, n=4); k.box(c - EW[0] - .06, EW[1] - .08, -.02, c + EW[0] + .06, EW[1], .08, 'trang#e9e0c2', lm=0)
        for c in BAYF[1:-1]: tallwin(k, c, F0, op=True)      # (all four stand open: one goes out to the field by them)
        e = [0] + [c + s * TALL for c in BAYF[1:-1] for s in (-1, 1)] + [L]; [foot(k, a, b, .012, .55, F0, 7 + a) for a, b in zip(e[::2], e[1::2])]; [run(k, x, x + .5, 3.4, 6.2) for x in (.1, 6.2, 12.0, 17.9, 23.8, 29.6, 35.5)]
    # the ledge the glass stands on: its white underside, its grey edge
    swellflat(k, HZ, 0, LX, HX, 6.26, SOF, False, 0, .02); swell(k, HZ, 0, HX, 6.26, F2, 'nhom', .02); X = lambda z: HX + float(cupola(z))
    # the glass, in three rows, each shorter than the one below it; what is left of the wall beside it
    Y = [F2, 8.82, 10.40, 12.20]; E0 = [2.9, 4.0, 5.15]
    for j in range(3):
        a, b = -E0[j], HZ + E0[j]; swell(k, b, a, HX, Y[j], Y[j + 1], 'kinh', -.05, 30, 0); n = round((a - b) / 1.05); zz = np.linspace(b, a, n + 1)
        for i, z in enumerate(zz): x = X(z); k.box(x - .09, Y[j], z - .03, x, Y[j + 1], z + .03, ALU, lm=0, skip='yY')
        for y in ([Y[j] + .03] if not j else []) + [Y[j + 1] - (.03 if j == 2 else 0)]:
            for z0, z1 in zip(zz[:-1], zz[1:]): m = (z0 + z1) / 2; h = math.degrees(math.atan2(X(z1) - X(z0), z1 - z0)); L = math.hypot(z1 - z0, X(z1) - X(z0)) / 2 + .01; k_ = k.at(X(m), y, m, ry=h); k_.__enter__(); k.box(-.09, -.03, -L, 0, .03, L, ALU, lm=0, skip='zZ'); k_.__exit__(None, None, None)
        swell(k, a, 0, HX, Y[j], Y[j + 1], 'vang', 0., 6, 12); swell(k, HZ, b, HX, Y[j], Y[j + 1], 'vang', 0., 6, 12)
        for i in ((3, 9, 15, 21) if j == 1 else ()):
            m = (zz[i] + zz[i + 1]) / 2
            with k.at(X(m), 0, m, ry=90 + math.degrees(math.atan2(X(zz[i + 1]) - X(zz[i]), zz[i + 1] - zz[i]))): awning(k, -.49, Y[1] + .04, .49, Y[2] - .04, 20, .02)
    swell(k, HZ - .1, .1, HX, 12.20, EAVE, 'nhom', .62); swellflat(k, HZ - .1, .1, HX - .3, HX, 12.20, 'nhom', False, 0, .62); swellflat(k, HZ - .1, .1, HX - .6, HX, EAVE, 'nhom#d9dde0', True, 0, .62)
    for z, s in ((.1, 1), (HZ - .1, -1)): q = [(HX - .3, 12.2, z), (HX + .62, 12.2, z), (HX + .62, EAVE, z), (HX - .3, EAVE, z)]; k.quad(*(q if s > 0 else q[::-1]), 'nhom', lm=0)
def farwin(k, x0, y0, x1, y1, z=-.10):
    """the tall one among them, as a picture of an evening in the hall has it: three lights by two over a door of glass between two narrow lights, down to the floor"""
    m = y0 + 2.62; d = .34; c = (x0 + x1) / 2; glass(k, x0, y0, x1, y1, z - .03, 'kinht'); frame(k, x0, y0, x1, y1, .06, .08, ALU, z, bottom=False); rows(k, (m, (m + y1) / 2 + .1), x0, x1, z, .08, .08); bars(k, (c - d, c + d), y0, y1, z, .06, .08); rows(k, (y0 + .05, y0 + .95), c - d, c + d, z + .02, .08, .06); rows(k, (y0 + .9,), x0, c - d, z, .06, .06); rows(k, (y0 + .9,), c + d, x1, z, .06, .06)
def backside(k):
    """its narrow side to the north-east: nobody goes there; the lower hall's windows (a picture taken inside shows them), three more over them (guessed)"""
    with k.at(**face('N', HX, HZ)):
        T = lambda x: HX - x; O = [(0, 6.26), (HX - LX, 6.26), (HX - LX, 0), (HX, 0), (HX, EAVE), (HX - RX, RIDGE), (0, EAVE)]; W = [rect(T(c) - 1.4, 8.4, T(c) + 1.4, 10.4) for c in (10., 16.2, 22.4)]; B = [(T(b), y, T(a), h) for a, y, b, h in FAR]; poly(k, O, W + [rect(*h) for h in B], 'vang', 0, lm=8); [reveal(k, h, 0, -.2, 'vang', 4) for h in W]; [reveal(k, rect(*h), 0, -.22, 'vang', 4) for h in B]; [sidewin(k, *h, 21 if i % 2 else 0) for i, h in enumerate(B) if i != 2]; farwin(k, *B[2]); [(glass(k, h[0][0], h[0][1], h[1][0], h[2][1], -.13, 'kinht'), frame(k, h[0][0], h[0][1], h[1][0], h[2][1], .05, .06, ALU, -.1), bars(k, [h[0][0] + .93, h[0][0] + 1.86], h[0][1], h[2][1], -.1)) for h in W]; foot(k, 1.6, HX, .012, .9, 0, 3); [run(k, x, x + .6, 9.4, EAVE - .1) for x in (.1, 6., 13., 20., 26.2)]
SG = 6.82; YR = [3.78, 4.66, 6.28, 7.81, 9.43, 10.82, 12.21]; PW = 1.056; DR = (7.58, 12.39)
def yardside(k):
    """its long face to the yard: a yellow end with the round relief, then glass to the far corner, a silver ledge under the roof; at its foot the way in under a flat canopy"""
    L = -HZ; U = lambda s: L - s                                                 # (the wall's own frame: x runs toward the lane; s: how far from the corner)
    with k.at(**face('W', 0, HZ)):
        poly(k, rect(U(SG), 0, L, EAVE), [], 'vang', 0, lm=16); D = [rect(U(DR[1]), F0, U(DR[0]), 2.76)]; poly(k, rect(0, 0, U(SG), YR[0]), D + [rect(U(23.5), 3.71, U(21.4), YR[0] - .002)] * 0, 'vang', 0, lm=12); reveal(k, D[0], 0, -.2, 'vang', 6)
        pic(k, U(3.40) - 1.08, 8.49 - 1.08, U(3.40) + 1.08, 8.49 + 1.08, 'vong', .03, 24); k.box(U(SG), 3.45, 0, L, 3.57, .05, 'trang#e6dcb8', lm=4, skip='z')
        foot(k, U(SG) + .1, L - .05, .012, .6, 0, 4); [run(k, U(s), U(s) + .55, 10.6, EAVE - .05) for s in (1.0, 4.2, 6.6)]; k.box(0, YR[0] - .10, 0, U(SG), YR[0], .06, 'trang#e6dcb8', lm=4, skip='z')
        # the glass: a light every metre, a stout upright every fourth
        n = int((SG + PW * 2 - L) / -PW) + 1; S = [SG + PW * i for i in range(int((L - SG) / PW) + 1)] + [L]; door = (21.4, 23.5); door2 = (17.3, 18.5)
        for s0, s1 in zip(S[:-1], S[1:]):
            for j in range(6):
                cut = (j == 0 or YR[j + 1] <= 6.29) and s1 > door[0] + .05 and s0 < door[1] - .05; cut2 = F2 - .1 < YR[j + 1] and YR[j] < 9.26 and s1 > door2[0] + .05 and s0 < door2[1] - .05
                if cut or cut2: continue
                glass(k, U(s1), YR[j], U(s0), YR[j + 1], -.09)
        for i, s in enumerate(S):
            y0 = 6.28 if door[0] + .05 < s < door[1] - .05 else YR[0]; seg = [(y0, YR[-1])] if not door2[0] + .05 < s < door2[1] - .05 else [(y0, F2), (9.26, YR[-1])]; st = i % 4 == 2
            for a, b in seg: k.box(U(s) - (.075 if st else .03), a, -.14 if st else -.09, U(s) + (.075 if st else .03), b, .03 if st else 0, ALU, lm=0, skip='yY')
        for j, y in enumerate(YR):
            for a, b in ([(SG, L)] if j not in (0, 1) else [(SG, door[0]), (door[1], L)]) if not (F2 < y < 9.2) else [(SG, door2[0]), (door2[1], L)]: k.box(U(b), y - (.045 if j in (0, 6) else .03), -.09, U(a), y + (.045 if j in (0, 6) else .03), .005, ALU, lm=0)
        for (a, b), y0, y1, lv in ((door, 3.71, 6.25, 1), (door2, F2, 9.26, 2)):   # the two doors to the winding stairs: leaves that stand open, a light over them
            [k.box(U(q) - .04, y0, -.10, U(q) + .04, y1, .01, ALU, lm=0) for q in (a, b)]; k.box(U(b), y0 + 2.12, -.10, U(a), y0 + 2.2, .01, ALU, lm=0); glass(k, U(b), y0 + 2.2, U(a), y1, -.06); w = (b - a) / 2 - .05
            with k.at(U(b) + .05, 0, -.10, ry=100): leaf2(k, w, y0, 2.1)
            with k.at(U(a) - .05, 0, -.10, ry=180 - 96): leaf2(k, w, y0, 2.1)
        for i, j in ((3, 1), (4, 1), (7, 1), (8, 1), (3, 3), (4, 3), (6, 3), (7, 3), (9, 3), (10, 3), (12, 3), (5, 5), (6, 5), (9, 5), (10, 5), (13, 5), (16, 5), (17, 5), (20, 5), (13, 1), (20, 3)): awning(k, U(S[i + 1]) + .03, YR[j] + .03, U(S[i]) - .03, YR[j + 1] - .03, 23, .02)
        A = [(0, 12.21), (.50, 12.30), (.69, 12.55), (.69, EAVE), (0, EAVE)]; prism(k, A, 0 - .1, L + .1, 'nhom', 8); [k.box(x - .006, 12.3, .5, x + .006, EAVE, .694, 'mt#7f868c', lm=0) for x in np.arange(1.2, L, 1.2)]
        # the way in: leaves of white aluminium and brown glass, one pair open; the round pier; the canopy
        y0, y1 = F0, 2.76; X = [U(DR[1]) + (DR[1] - DR[0]) * i / 6 for i in range(7)]; op = 2; bars(k, X, y0, y1, -.06, .07, .09); rows(k, (y1 - .03,), X[0], X[-1], -.06, .07, .09)
        for i in range(6):
            if i in (op, op + 1): continue
            glass(k, X[i], y0, X[i + 1], y1, -.10, 'kinht'); rows(k, (y0 + 1.05, y0 + .04), X[i], X[i + 1], -.06, .07, .08)
        for x, a in ((X[op] + .04, 98), (X[op + 2] - .04, 82)):
            with k.at(x, 0, -.12, ry=a): leaf2(k, .74, y0, 2.36)
        k.cyl((U(12.78), 0, .06), (U(12.78), 2.8, .06), .24, 'cot', n=16, lm=0); k.lamp('bulb', 0, (U(10.), 2.66, 1.0), r=.06); k.box(U(10.) - .16, 2.70, .84, U(10.) + .16, 2.78, 1.16, 'bulbg', lm=0)
    pl = [(0, -6.65), (0, -13.3), (-1.97, -13.3), (-1.97, -7.30)]; k.extrude(pl, 2.78, 3.31, 'nhom', 8, True, True); [k.box(-1.976, 2.79, z - .006, -1.97, 3.30, z + .006, 'mt#7f868c', lm=0) for z in (-8.5, -9.7, -10.9, -12.1)]
    k.box(-1.75, 0, -13.25, 0, F0, -6.75, STEP, lm=8, skip='yX', mats=dict(Y='gach40#efe6d4')); k.box(-2.10, 0, -13.25, -1.75, .15, -6.75, STEP, lm=8, skip='yX')
def leaf2(k, w, y, h, z=0., bot=.95):
    """a leaf of white aluminium from its hinge along x: glass over a plain foot"""
    [k.box(a, y + .02, z - .022, a + .08, y + h, z + .022, ALU, lm=0) for a in (0, w - .08)]; [k.box(.08, y + b, z - .022, w - .08, y + b + .08, z + .022, ALU, lm=0) for b in (.02, bot, h - .08)]; glass(k, .08, y + bot + .08, w - .08, y + h - .08, z, 'kinht'); k.quad((.08, y + .10, z), (w - .08, y + .10, z), (w - .08, y + bot, z), (.08, y + bot, z), 'pl#dfe3e2', lm=0, two=True); k.box(w - .07, y + .98, z - .05, w - .03, y + 1.12, z + .05, 'inox#9a9ea0', lm=0)
def roof(k):
    """two slopes of sheets, once dark red, laid anew in blue-green in 2013"""
    x0, x1 = -.45, HX + .1; ya, yr = EAVE + .06, RIDGE + .20; z0, z1 = HZ - .28, .28
    k.quad((x0, ya, z0), (x0, ya, z1), (RX, yr, z1), (RX, yr, z0), 'maihall', lm=6); n = 24; swz = np.linspace(z0, z1, n + 1); E = x1 + cupola(swz) + .25
    for i in range(n): a, b = swz[i], swz[i + 1]; k.quad((E[i + 1], ya - .02, b), (E[i], ya - .02, a), (RX, yr, a), (RX, yr, b), 'maihall', lm=6)
    for z, s in ((z1, 1), (z0, -1)):
        for (xa, y_a), (xb, y_b) in (((x0, ya), (RX, yr)), ((RX, yr), (x1 + .25, ya))): d = np.array([xb - xa, y_b - y_a]); q = [(xa, y_a - .16, z), (xb, y_b - .16, z), (xb, y_b + .02, z), (xa, y_a + .02, z)]; k.quad(*(q if s > 0 else [q[1], q[0], q[3], q[2]]), 'mt#5f8580', lm=0)
    k.box(RX - .16, yr - .02, z0, RX + .16, yr + .05, z1, 'maihall', lm=4, skip='y')

# ── the pool on its columns, the round tower, the two winding flights ──
WX, WZ, DK, WB = -29.25, -19.55, 4.78, -35.75; CX = [WX + 1.78 + 3.91 * i for i in range(7)]; CZ = [-21.38, -25.22, -29.06, -32.9]; TC, TR, TO = (-3.93, -17.6), 1.41, 2.9
POOL = (-27.2, -32.65, -4.62, -21.65); CT, WAT, DEEP, LANE = DK + .06, DK - .06, (1.0, 1.35), (-23.03, -25.75, -28.43, -31.15); XE, SO, CE, BH = -1.42, 8.23, 8.46, 8.34
"""(the basin, x and z of its corners; the top of its rim, the water, how deep it is under the pillars at the far end and at the blocks (red marks on the pillars: 1m, 1m20, 1m30), the middles of its four lanes; the wall at its end; the soffit outside the pillars, the ceiling inside them, the beams' underside. All of it reckoned from three pictures taken on the deck, their places solved from the pillars, the lanes seen through the water: ../README.md)"""
PIT = (-3.02, -23.7, -1.20, -22.1)                                               # (the steps up to the deck: x of their head, z of their far side, x of their foot on the landing, z of their near side)
def column(k, x, z, y0, y1, r=.25, low=None):
    ys = np.linspace(y0, y1, 6)
    if low: k.lathe([(r + .006, y) for y in (y0, (y0 + low) / 2, low)], 'bathtile', 14); ys = np.linspace(low, y1, 5)
    with k.at(0, 0, 0): pass
    k_ = k.at(x, 0, z); k_.__enter__(); k.lathe([(r, y) for y in ys], 'cot', 14); k_.__exit__(None, None, None)
def pt(a, r): t = math.radians(a); return TC[0] + r * math.cos(t), TC[1] + r * math.sin(t)
def sector(k, r0, r1, a0, a1, y, h, mat, n=3):
    """a winding step: its tread at y, its riser h under the tread's near edge at a0"""
    A = np.linspace(a0, a1, n + 1); I = [pt(a, r0) for a in A]; O = [pt(a, r1) for a in A]; Pt = np.array([(x, y, z) for x, z in I] + [(x, y, z) for x, z in O]); T = []
    for i in range(n): T += [[i, n + 1 + i, n + 2 + i], [i, n + 2 + i, i + 1]]
    T = np.array(T); a, b, c = Pt[T[0]]; T = T if np.cross(b - a, c - a)[1] > 0 else T[:, ::-1]; k.add(Pt, np.tile([0, 1., 0], (len(Pt), 1)), Pt[:, [0, 2]], T, mat, None, 0); a, b = np.array([I[0][0], 0, I[0][1]]), np.array([O[0][0], 0, O[0][1]]); q = [a + [0, y - h, 0], b + [0, y - h, 0], b + [0, y, 0], a + [0, y, 0]]; t = np.array(pt(a0 + (a0 - a1), 2.)) - pt(a0, 2.); nn = np.cross(q[1] - q[0], q[3] - q[0]); k.quad(*(q if nn[0] * t[0] + nn[2] * t[1] > 0 else [q[1], q[0], q[3], q[2]]), mat, lm=0)
def winding(k, A, Y, r0, r1, mat, soff, up=.10, dn=.42, t=.10):
    """the band that carries a winding flight: along the angles A at the heights Y; its outer face, its top, its inner face, and the smooth underside from r0 to r1"""
    n = len(A); A = np.asarray(A, float); Y = np.asarray(Y, float); c, s = np.cos(np.radians(A)), np.sin(np.radians(A)); C3 = lambda r, y: np.stack([TC[0] + r * c, y, TC[1] + r * s], 1); No = np.stack([c, 0 * c, s], 1)
    def strip(Pa, Pb, N, m, lm=8):
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Pb, axis=0), axis=1))]; h = np.linalg.norm(Pb - Pa, axis=1); Pt = np.r_[Pa, Pb]; T = np.array([q for i in range(n - 1) for q in ([i, i + 1, n + 1 + i], [i, n + 1 + i, n + i])]); a, b, d = Pt[T[0]]; T = T if np.cross(b - a, d - a) @ N[0] > 0 else T[:, ::-1]; Lt = np.r_[np.c_[L, np.zeros(n)], np.c_[L, h]]; k.add(Pt, np.r_[N, N], Lt + k.rng.random(2) * 3, T, m, Lt, lm)
    U = np.tile([0, 1., 0], (n, 1)); strip(C3(r1, Y - dn), C3(r1, Y + up), No, mat, 14); strip(C3(r1 - t, Y - .05), C3(r1 - t, Y + up), -No, mat, 0); strip(C3(r1 - t, Y + up), C3(r1, Y + up), U, 'trang#e9e2c6', 0); strip(C3(r0, Y - dn), C3(r1, Y - dn), -U, soff, 8)
LA = lambda: [(192 - 8.5 * i, 192 - 8.5 * (i + 1)) for i in range(12)]; UA = lambda: [(180 - 165 / 13 * i, 180 - 165 / 13 * (i + 1)) for i in range(13)]; L1 = 1.92; RL, RU = L1 / 12, (F2 - DK) / 13
def tower(k):
    """round, clad in pale tiles, its top cut aslant; two narrow windows with round heads, a bowl of plants under each"""
    n = 40; a = np.linspace(0, 2 * math.pi, n + 1); x, z = TC[0] + TR * np.cos(a), TC[1] + TR * np.sin(a); top = 7.67 + .47 * TR * np.cos(a); Ys = [np.full(n + 1, y) for y in (0, 1.5, 3., 4.5, 6.)] + [top]; Pt = np.concatenate([np.stack([x, y, z], 1) for y in Ys]); N = np.tile(np.stack([np.cos(a), 0 * a, np.sin(a)], 1), (6, 1)); L = np.concatenate([np.stack([a * TR, y], 1) for y in Ys]); T = np.array([q for j in range(5) for i in range(n) for q in ([j * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1], [j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1])]); A_, B_, C_ = Pt[T[0]]; T = T if np.cross(B_ - A_, C_ - A_) @ N[0] > 0 else T[:, ::-1]; k.add(Pt, N, L, T, 'thap', L, 14)
    Q = np.stack([x[:-1], top[:-1] - .02, z[:-1]], 1); k.add(np.r_[[Q.mean(0)], Q], np.tile(nrm(np.array([-.47, 1., 0])), (n + 1, 1)), np.r_[[[0, 0]], Q[:, [0, 2]]], [[0, 1 + (i + 1) % n, 1 + i] for i in range(n)], 'xm#c9c6ba', None, 0)
    for th, y0, y1 in ((88, 3.79, 5.02), (167, 2.75, 3.95)):
        with k.at(*[pt(th, TR + .008)[0], 0, pt(th, TR + .008)[1]], ry=90 - th):
            w = .23; A = arch(-w, w, y0, y1 - w, y1, 10); poly(k, A, [], DARK, .012, lm=0); band(k, [(-w, y0), (-w, y1 - w)] + arcpts(-w, w, y1 - w, y1, 10)[1:-1] + [(w, y1 - w), (w, y0)], .05, .05, 'thap', .0)
            with k.at(0, y0 - .32, 0): k.lathe([(.20, 0), (.36, .06), (.40, .30), (.40, .34), (.34, .34), (.33, .24)], 'mt#cf8f3a', 14, a0=180, a1=360); trail(k, int(th))
def words(k):
    """what stands on the tower's tiles beside the stairs, in red: parents are asked not to go up to the pool (pictures of 2014 and 2015)"""
    a = np.radians(np.linspace(114, 70, 13)); r = TR + .006; n = len(a); P_ = np.array([(TC[0] + r * math.cos(q), y, TC[1] + r * math.sin(q)) for y in (3.02, 3.35) for q in a]); N_ = np.array([(math.cos(q), 0, math.sin(q)) for q in a] * 2); t = np.linspace(0, 1, n); k.add(P_, N_, np.r_[np.c_[t, 0 * t], np.c_[t, 0 * t + 1]], [q for i in range(n - 1) for q in ([i, i + 1, n + i + 1], [i, n + i + 1, n + i])], 'phuhuynh', None, 0)
def trail(k, seed):
    """purple leaves that spill over a bowl's rim and hang below it"""
    g = np.random.default_rng(seed)
    for i in range(170):
        a = g.uniform(math.pi * 1.02, math.pi * 1.98); q = g.random(); r = .30 + .17 * q + g.uniform(-.05, .05); y = .40 + .10 * math.sin(q * 5) - .62 * max(0., q - .35) + g.uniform(-.04, .04); p = np.array([r * math.cos(a), y, -r * math.sin(a)]); d = nrm(np.array([math.cos(a) * .9, .5 - 1.5 * q + g.uniform(-.35, .35), -math.sin(a) * .9]) + g.normal(0, .30, 3)); s = nrm(np.cross(d, g.normal(0, 1, 3))) * g.uniform(.020, .030); l = d * g.uniform(.10, .17); m = p + l * .45; n = nrm(np.cross(s, l)); n = n if n[1] > 0 else -n; k.add([p, m - s, p + l, m + s], [n] * 4, [(0, 0), (0, 1), (1, 1), (1, 0)], [[0, 1, 2], [0, 2, 3]], ('leafy#8d5f8b', 'leafy#74507a', 'leafy#7f9450')[int(g.integers(3))], None, 0)
def flights(k):
    """from the yard round the tower to a landing, straight on along the glass to the first floor's door; from the pool round the tower once more to the second floor's"""
    for i, (a, b) in enumerate(LA()): sector(k, TR, TO - .10, a, b, (i + 1) * RL, RL, STEP)
    A = np.linspace(192, 90, 25); winding(k, A, np.maximum((192 - A) / 102 * L1, .0) + .0, TR, TO, 'vang', SOF); q = [pt(192, TR), pt(192, TO)]
    lp = [(-3.93, -14.70), (-.05, -14.70), (-.05, -16.4), (-3.1, -16.4), (-3.5, -16.27), (-3.93, -16.19)]; k.extrude(lp, L1 - .18, L1, STEP, 8, True, False); k.extrude(lp, L1 - .42, L1 - .18, SOF, 6, False, True, side='vang'); k.box(-3.93, L1 - .42, -14.72, -.05, L1 + .10, -14.62, 'vang', lm=14)
    n = 11; h = (3.71 - L1) / n; prism(k, [(-16.4, L1 - .3), (-16.4, L1)] + [p for j in range(n) for p in ((-16.4 - .30 * j, L1 + (j + 1) * h), (-16.4 - .30 * (j + 1), L1 + (j + 1) * h))] + [(-19.7, 3.45), (-19.4, 3.45)], -2.35, -.05, STEP); k.box(-2.35, 3.51, PIT[1], -.05, 3.71, -19.7, STEP, lm=8, skip='', mats=dict(Y='gach40#efe6d4', y=SOF))
    m = 7; h2 = (DK - 3.71) / m; r = (PIT[2] - PIT[0]) / m; prism_x(k, [(PIT[2], 3.45), (PIT[2], 3.71)] + [p for j in range(m) for p in ((PIT[2] - r * j, 3.71 + (j + 1) * h2), (PIT[2] - r * (j + 1), 3.71 + (j + 1) * h2))] + [(PIT[0], 4.4)], PIT[1], PIT[3], STEP)
    e = -.05; rail(k, [(*pt(a, TO - .05)[:1], max((192 - a) / 102 * L1, 0) + .08, pt(a, TO - .05)[1]) for a in np.linspace(190, 90, 22)] + [(e, L1 + .08, -14.66)], .82); rail(k, [(-2.30, L1 + .02, -16.55), (-2.30, 3.73, -19.52)], .84, .16)
    # the upper one
    for i, (a, b) in enumerate(UA()): sector(k, TR, TO - .10, a, b, DK + (i + 1) * RU, RU, STEP)
    A = np.linspace(222, 15, 42); Yu = DK + np.maximum(180 - A, 0) / 165 * (F2 - DK); winding(k, A, Yu, TR, TO, 'vang', SOF); s0 = [pt(a, r) for a, r in ((222, TO), (212, TO), (201, TO), (190, TO), (180, TO), (180, TR), (195, TR), (210, TR), (222, TR))]; k.extrude(s0 + [(-4.9, WZ), (-6.08, WZ)][0:1], DK - .02, DK, STEP, 6)
    pf = [pt(15, TO), (-.05, -16.85), (-.05, -19.3), (-2.3, -19.3), (-3.02, -18.68), (-2.57, -17.96), (-2.52, -17.6), (-2.57, -17.24)]; k.extrude(pf, F2 - .16, F2, STEP, 8, True, False); k.extrude(pf, F2 - .42, F2 - .16, SOF, 6, False, True, side='vang'); k.box(pt(15, TO)[0], F2 - .42, -16.87, -.05, F2 + .10, -16.77, 'vang', lm=10)
    rail(k, [(pt(a, TO - .05)[0], DK + max(180 - a, 0) / 165 * (F2 - DK) + .08, pt(a, TO - .05)[1]) for a in np.linspace(220, 15, 40)] + [(-.06, F2 + .08, -16.82)], .82); rail(k, [(-.06, F2, -19.24), (-2.3, F2, -19.24), (-3.0, F2, -18.66)], .9)
def prism_x(k, pts, z0, z1, mat):
    """an outline in (x, y) run along z"""
    with k.at(0, 0, z1, ry=90): prism(k, [(x, y) for x, y in pts], 0, z1 - z0, mat, 0)
def medallions(k): [pic(k, WX + 3.71 + 3.91 * i - .46, 4.36, WX + 3.71 + 3.91 * i + .46, 5.28, 'mon', WZ + .022, 20, uv=((i / 5, 0), ((i + 1) / 5, 0), ((i + 1) / 5, 1), (i / 5, 1))) for i in range(5)]
def deckcolumn(k, x, z):
    """a pillar on the pool's rim: small pale tiles as high as a child, yellow paint over them; a neck of its own into the beam"""
    with k.at(x, 0, z): k.lathe([(.212, y) for y in (DK, DK + .6, DK + 1.25)], 'bathtile', 16); k.lathe([(.205, y) for y in np.linspace(DK + 1.25, SO + .01, 5)], 'cotbe', 16); k.disc(.205, SO + .01, 'cotbe', 16); k.box(-.10, SO, -.10, .10, CE, .10, 'cotbe', lm=0, skip='yY')
def onpillar(k, x, z, a, y0, y1, w, mat, u0, u1, r=.2145, n=7):
    """a picture bent round a pillar, its middle toward a (degrees: 0 toward the field, 90 toward the lane)"""
    A = np.radians(a) + np.linspace(1, -1, n) * w / 2 / r; c, s = np.cos(A), np.sin(A); P_ = np.array([[(x + r * c[i], y, z + r * s[i]) for i in range(n)] for y in (y0, y1)]); N_ = np.array([(c[i], 0, s[i]) for i in range(n)] * 2); t = np.linspace(0, 1, n); U_ = np.r_[np.c_[u0 + (u1 - u0) * t, np.zeros(n)], np.c_[u0 + (u1 - u0) * t, np.ones(n)]]; T = np.array([q for i in range(n - 1) for q in ([i, i + 1, n + i + 1], [i, n + i + 1, n + i])]); k.add(P_.reshape(-1, 3), N_, U_, T, mat, None, 0)
def basket(k, col='ro', y=0., w=.19, d=.135, h=.15, fill=None):
    """a red plastic basket for one child's clothes, its rim wider than its foot"""
    a, b = .82, 1.; q = [(-w, -d), (w, -d), (w, d), (-w, d)]
    for i in range(4): (x0, z0), (x1, z1) = q[i], q[(i + 1) % 4]; k.quad((x1 * a, y, z1 * a), (x0 * a, y, z0 * a), (x0 * b, y + h, z0 * b), (x1 * b, y + h, z1 * b), col, lm=0)
    k.quad((-w * a, y + .012, d * a), (w * a, y + .012, d * a), (w * a, y + .012, -d * a), (-w * a, y + .012, -d * a), col + '#9a9a9a' if '#' not in col else col, lm=0)
    if fill: k.quad((-w * .92, y + h * .72, d * .92), (w * .92, y + h * .72, d * .92), (w * .92, y + h * .84, -d * .92), (-w * .92, y + h * .60, -d * .92), fill, lm=0)
RACKS = [(-32.35, -29.76), (-28.57, -25.65)]; SHELF = (.31, .565, .84, 1.12, 1.41)
def shelfspots(seed=77):
    """where a basket stands on the racks: (the rack, the shelf, z), one in six missing"""
    g = np.random.default_rng(seed); return [(i, j, a + .24 + q * (b - a - .48) / 6 + g.normal(0, .012)) for i, (a, b) in enumerate(RACKS) for j in range(5) for q in range(7) if g.random() > .17]
def racks(k):
    """two racks of painted steel along the wall at the pool's end, five shelves of red baskets: here the pupils leave their clothes (picture of a swimming test, 2016)"""
    c = 'mt#ded193'; X0, X1 = XE - .43, XE - .03
    for a, b in RACKS:
        for z in (a, (a + b) / 2, b): [k.box(x - .018, DK, z - .018, x + .018, DK + SHELF[-1] + .03, z + .018, c, lm=0, skip='yY') for x in (X0 + .018, X1 - .018)]
        for y in SHELF: k.box(X0, DK + y - .035, a, X0 + .02, DK + y, b, c, lm=0); k.box(X1 - .02, DK + y - .035, a, X1, DK + y, b, c, lm=0); [k.box(x, DK + y - .012, a, x + .045, DK + y, b, c, lm=0, skip='zZ') for x in (X0 + .07, X0 + .175, X0 + .28)]
    g = np.random.default_rng(5)
    for i, j, z in shelfspots():
        with k.at((X0 + X1) / 2 - .02 + g.normal(0, .01), DK + SHELF[j], z, ry=90 + g.normal(0, 5)): basket(k, ('ro', 'ro', 'ro#e8dcd8', 'ro#d8d0e0')[int(g.integers(4))])
    k.tube([(X0 + .12, DK + SHELF[-1] + .07, -28.3), (X0 + .16, DK + SHELF[-1] + .50, -27.86)], .055, 'mt#76838a', n=7); k.box(X0 + .05, DK + SHELF[-1], -28.52, X1 - .05, DK + SHELF[-1] + .13, -28.18, 'mt#4f9a92', lm=0)      # (a mat rolled up, a basin)
def endwall(k):
    """the wall at the pool's end: yellow, three square pillars before it, small windows of a room behind it close under the ceiling, a clock, two sheets of paper, the racks"""
    z0 = WB + .14; z1 = PIT[1] - .02; L = z1 - z0; U = lambda z: z - z0; W = [(-31.54, -30.50), (-29.62, -28.58), (-26.10, -25.06)]
    with k.at(**face('W', XE, z0)):
        H = [rect(U(a), 7.76, U(b), 8.21) for a, b in W]; poly(k, rect(0, DK, L, CE), H, 'tuongbe', 0, lm=10); [reveal(k, h, 0, -.12, 'tuongbe', 0) for h in H]
        for a, b in W: a, b = U(a), U(b); k.quad((a, 7.76, -.10), (b, 7.76, -.10), (b, 8.21, -.10), (a, 8.21, -.10), 'gl#2b3436', lm=0); frame(k, a, 7.76, b, 8.21, .045, .05, ALU, -.03); [k.box(q - .02, 7.80, -.085, q + .02, 8.17, -.035, ALU, lm=0) for q in ((a + b) / 2, a + (b - a) * .28)]
        for c in CZ[1:]: k.box(U(c) - .225, DK, 0, U(c) + .225, SO, .16, 'cotbe', lm=8, skip='zyY')
        c = U(-27.1); y = DK + 2.31
        with k.at(c, y, .0, rx=90): k.lathe([(.235, 0), (.235, .045), (.225, .055), (.205, .050), (.205, .030)], 'mt#c9ccd0', 24)
        A = np.linspace(0, 2 * np.pi, 25)[:-1]; P_ = np.r_[[[c, y, .032]], np.c_[c + .207 * np.sin(A), y + .207 * np.cos(A), np.full(24, .032)]]; k.add(P_, np.tile([0, 0, 1.], (25, 1)), np.r_[[[.5, .5]], np.c_[.5 + .48 * np.sin(A), .5 + .48 * np.cos(A)]], [[0, 1 + (i + 1) % 24, 1 + i] for i in range(24)], 'dongho', None, 0)
        pic(k, U(-27.44), DK + 1.70, U(-26.66), DK + 2.09, 'noiquy', .012, 24)
        k.tube([(U(-29.9), 8.03, .10), (U(-28.2), 7.97, .11), (U(-26.4), 7.99, .10), (U(-24.4), 8.05, .10)], .050, 'mt#3560a8', n=7); k.tube([(U(-29.9), 7.975, .12), (U(-28.2), 7.915, .13), (U(-26.4), 7.935, .12), (U(-24.4), 7.995, .12)], .022, 'mt#e8ecf0', n=5)
    with k.at(**face('E', XE + .16, z1)): poly(k, rect(0, 3.5, L, SO), [], 'vang', 0, lm=3)
    k.quad((XE, DK, z1), (XE + .16, DK, z1), (XE + .16, SO, z1), (XE, SO, z1), 'vang', lm=0)
    with k.at(**face('S', XE, z1)): poly(k, rect(0, 3.5, -.05 - XE, SO), [], 'vang', 0, lm=6)
    racks(k)
def ladder(k, x, z, s):
    """two bent pipes over the rim and steps between them; s: which way the deck lies"""
    for q in (-.25, .25): k.tube([(x + q, DK, z + s * .44), (x + q, DK + .62, z + s * .43), (x + q, DK + .84, z + s * .30), (x + q, DK + .88, z + s * .12), (x + q, DK + .74, z - s * .05), (x + q, DK + .40, z - s * .10), (x + q, WAT - .10, z - s * .10)], .019, INOX, n=7); k.cyl((x + q, DK, z + s * .44), (x + q, DK + .015, z + s * .44), .045, INOX, n=8)
    k.box(x - .25, WAT + .035, z - s * .10 - .035, x + .25, WAT + .055, z - s * .10 + .035, INOX, lm=0)
def startblock(k, z, n):
    """a block they start from: a blue slab, a little aslant, on a post of cement with its number in red, a pipe below its edge to hold on to"""
    k.box(-4.32, DK, z - .12, -4.06, DK + .52, z + .12, 'xm#8e9290', lm=0, skip='yY'); k.quad((-4.055, DK + .14, z + .10), (-4.055, DK + .14, z - .10), (-4.055, DK + .34, z - .10), (-4.055, DK + .34, z + .10), 'so', [(n / 4, 0), (n / 4 + .25, 0), (n / 4 + .25, 1), (n / 4, 1)], 0)
    with k.at(-4.33, DK + .585, z, rz=4): k.box(-.27, -.065, -.25, .27, .065, .25, 'mt#24569a', r=.012, lm=0)
    k.tube([(-4.56, DK + .50, z - .20), (-4.60, DK + .36, z - .20), (-4.60, DK + .34, z), (-4.60, DK + .36, z + .20), (-4.56, DK + .50, z + .20)], .015, INOX, n=6)
def buoy(k, x, y, z):
    """a ring to throw, leaning on the wall"""
    with k.at(x, y, z, rx=78):
        a = np.linspace(0, 2 * np.pi, 25); k.tube(np.c_[.29 * np.cos(a), 0 * a, .29 * np.sin(a)][:-1], .062, 'mt#e8e6dc', n=8, closed=True)
        for q in range(4): b = np.linspace(-.16, .16, 4) + q * np.pi / 2 + .5; k.tube(np.c_[.29 * np.cos(b), 0 * b, .29 * np.sin(b)], .066, 'mt#b8302f', n=8, caps=False)
def chairlow(k, col, back=True, w=.20, h=.40):
    """a chair (or a stool) of moulded plastic"""
    k.box(-w, h - .025, -w, w, h, w, col, r=.01, lm=0); [k.box(x - .02, 0, z - .02, x + .02, h - .02, z + .02, col, lm=0, skip='yY') for x in (-w + .03, w - .03) for z in (-w + .03, w - .03)]
    if back: k.box(-w, h, -w, w, h + .40, -w + .025, col, r=.008, lm=0)
FOAM = ('mt#e2c53a', 'mt#d8578c', 'mt#e8e8e4', 'mt#7a5ab0', 'mt#3f8fd0', 'mt#e0742e')
def foamboard(k, x, y, z, a, col):
    """a board of foam they kick behind, round at one end"""
    with k.at(x, y, z, ry=a): t = np.linspace(-np.pi / 2, np.pi / 2, 7); k.extrude([(-.21, .13), (-.21, -.13)] + [(.08 + .13 * np.cos(q), .13 * np.sin(q)) for q in t], 0, .032, col, lm=0, top=True, bottom=False)
def under(k, x3):
    """the pool's own belly over the open floor: a box of concrete that hangs lower than the walk round it, its underside in squares between beams"""
    a, b, c, d = -27.42, x3, -32.85, -21.5; y0, y1 = 3.25, 3.42; w = SOF
    for q in (((WX, 4.2, d), (-2.35, 4.2, d), (-2.35, 4.2, WZ), (WX, 4.2, WZ)), ((WX, 4.2, c), (a, 4.2, c), (a, 4.2, d), (WX, 4.2, d)), ((WX, 4.2, WB), (b, 4.2, WB), (b, 4.2, c), (WX, 4.2, c))): k.quad(*q, w, lm=6)
    k.quad((a, y0, d), (b, y0, d), (b, 4.2, d), (a, 4.2, d), 'kemr', lm=7); k.quad((a, y0, c), (a, y0, d), (a, 4.2, d), (a, 4.2, c), 'kemr', lm=5); k.quad((b, y0, c), (a, y0, c), (a, 4.2, c), (b, 4.2, c), 'kemr', lm=4); k.quad((a, y1, c), (b, y1, c), (b, y1, d), (a, y1, d), w, lm=7)
    X = sorted(CX[:4] + [(p + q) / 2 for p, q in zip(CX[:3], CX[1:4])]); Z = sorted(CZ + [(p + q) / 2 for p, q in zip(CZ[:-1], CZ[1:])]); h = lambda v, L: .14 if any(abs(v - q) < .01 for q in L) else .10
    for z in Z: e = h(z, CZ); [k.box(p + .02, y0, max(z - e, c), min(q, b) - .02, y1, min(z + e, d), w, lm=0, skip='YxX') for p, q in zip(X[:-1], X[1:])]
    for x in X: e = h(x, CX); [k.box(x - e, y0 - .004, p, min(x + e, b), y1, q, w, lm=0, skip='YzZ') for p, q in zip(Z[:-1], Z[1:])]
    k.tube([(-28.7, 3.80, -20.92), (-17., 3.83, -20.92), (-5.6, 3.86, -20.92)], .050, 'pl#dcdacb', n=8); [k.box(x - .012, 3.72, -20.99, x + .012, 4.2, -20.86, 'mt#5c5a50', lm=0) for x in np.arange(-27.6, -6, 1.955)]
    for x, z in ((CX[2] + .98, CZ[2] + .96), (CX[0] + .98, CZ[2] + .96), (CX[2] + .98, CZ[1] + .96), (CX[0] + .98, CZ[3] + .96), (CX[2] + .98, CZ[3] + .96)): tubelamp(k, x, y1, z)
    for x in (-12., -20.): tubelamp(k, x, 4.19, -20.5)
def overpool(k):
    """over the pool: a white soffit from the pillars out, with small round lamps; inside it, a hand higher, square boards painted pale blue between beams from pillar to pillar"""
    a, b, c, d = CX[0], XE - .32, CZ[3], CZ[0]; w = 'trang#eef0ea'; bl = 'xanhtran'
    for x0, z0, x1, z1 in ((WX, WB, XE, c), (WX, d, -.05, WZ), (WX, c, a, d), (b, c, XE, d), (XE, PIT[1] - .02, -.05, d)): k.quad((x0, SO, z0), (x1, SO, z0), (x1, SO, z1), (x0, SO, z1), w, lm=6)
    k.quad((a, SO, c), (b, SO, c), (b, CE, c), (a, CE, c), w, lm=0); k.quad((b, SO, d), (a, SO, d), (a, CE, d), (b, CE, d), w, lm=0); k.quad((a, SO, d), (a, SO, c), (a, CE, c), (a, CE, d), w, lm=0); k.quad((b, SO, c), (b, SO, d), (b, CE, d), (b, CE, c), w, lm=0)
    k.quad((a, CE, c), (b, CE, c), (b, CE, d), (a, CE, d), 'tranbe', [(0, 0), (b - a, 0), (b - a, d - c), (0, d - c)], 7); X = CX + [b]
    for z in CZ[1:3]: [k.box(p + .10, BH, z - .10, q - .10, CE, z + .10, bl, lm=6, skip='YxX') for p, q in zip(X[:-1], X[1:])]
    for x in CX[1:]: [k.box(x - .10, BH - .004, p + (.10 if i in (0,) else 0), x + .10, CE, q, bl, lm=6, skip='YzZ') for i, (p, q) in enumerate(zip(sorted(CZ)[:-1], sorted(CZ)[1:]))]
    R = [(x + 1.955, z) for x in CX[:6] for z in (-34.3, -20.45)] + [(-28.4, (p + q) / 2) for p, q in zip(CZ[:-1], CZ[1:])]
    for i, (x, z) in enumerate(R):
        with k.at(x, SO, z): k.lathe([(.12, 0), (.12, -.05), (.10, -.085)], 'pl#d9d8d0', 14); k.lathe([(.10, -.085), (1e-3, -.088)], 'halo', 14); k.lamp('halo', 0, (0, -.10, 0), r=.09) if i % 4 in (0, 3) or x < -28 else None
    for x, z, h in ((CX[6], CZ[3], 35), (CX[6], CZ[0], 145), (CX[0], CZ[3], -35), (CX[0], CZ[0], 215)):      # (a floodlight at each corner pillar)
        with k.at(x, 7.86, z, ry=-h - 90):
            with k.at(0, 0, .27, rx=24): k.box(-.15, -.12, -.06, .15, .12, .05, 'mt#1c1f21', lm=0); k.box(-.125, -.095, .05, .125, .095, .054, 'gl#8f999c', lm=0)
def basin(k):
    """what one would stand on in the water, for the net he walks on alone (engine/city/pool.js draws the basin): its floor, one metre deep at the far end, 1.35 at the blocks; its sides; steps down beside two of the ladders"""
    x0, z0, x1, z1 = POOL; f = lambda x: WAT - DEEP[0] - (DEEP[1] - DEEP[0]) * (x - x0) / (x1 - x0); k.quad((x0, f(x0), z1), (x1, f(x1), z1), (x1, f(x1), z0), (x0, f(x0), z0), 'da', lm=0); [k.quad(*q, 'bathtile', lm=0) for q in (((x0, 3.2, z0), (x1, 3.2, z0), (x1, CT, z0), (x0, CT, z0)), ((x1, 3.2, z1), (x0, 3.2, z1), (x0, CT, z1), (x1, CT, z1)), ((x0, 3.2, z1), (x0, 3.2, z0), (x0, CT, z0), (x0, CT, z1)), ((x1, 3.2, z0), (x1, 3.2, z1), (x1, CT, z1), (x1, CT, z0)))]
    for x, z, s in LADDER[:2]:
        for i in range(4): y = CT - .28 * (i + 1); a, b = z - s * .32 * i, z - s * .32 * (i + 1); k.box(x + .42, f(x) - .05, min(a, b), x + 1.42, y, max(a, b), 'da', lm=0)
LADDER = [(-22.6, -21.65, 1), (-25.6, -32.65, -1), (-6.6, -32.65, -1), (-9.9, -21.65, 1)]
def wing(k):
    """below an open floor on columns and, toward the hall, rooms; above it the pool under a flat roof, open on three sides"""
    x3 = CX[3] + .14; zw = -21.55; T = 'gach40#f3e7cf'
    k.quad((WX, .44, -19.3), (-.05, .44, -19.3), (-.05, .44, zw), (WX, .44, zw), T, lm=9); k.quad((WX, .44, zw), (x3, .44, zw), (x3, .44, WB), (WX, .44, WB), T, lm=9); k.quad((WX, 0, WB), (WX, 0, -19.3), (WX, .44, -19.3), (WX, .44, WB), 'vang', lm=5); k.quad((x3, 0, WB), (WX, 0, WB), (WX, .44, WB), (x3, .44, WB), 'vang', lm=4)
    for j in range(2): k.box(WX, .44 - .147 * (j + 1), -19.3 + .30 * j, -6.6, .44 - .147 * j, -19.3 + .30 * (j + 1) + .001, STEP, lm=8, skip='yz')
    k.quad((WX, .0, -18.70), (-6.6, .0, -18.70), (-6.6, .147, -18.70), (WX, .147, -18.70), STEP, lm=6); k.quad((-6.6, 0, -19.3), (-.05, 0, -19.3), (-.05, .44, -19.3), (-6.6, .44, -19.3), STEP, lm=6); k.quad((-6.6, 0, -18.70), (-6.6, 0, -19.3), (-6.6, .30, -19.3), (-6.6, .30, -18.70), STEP, lm=0)
    [column(k, x, z, .44, 4.2 if j == 0 else 3.30) for i, x in enumerate(CX) for j, z in enumerate(CZ) if i <= 3 or j == 0]; under(k, x3); onpillar(k, CX[3], CZ[0], 118, 1.92, 2.22, .21, 'pl#efeee6', 0, 1, .262)
    # the rooms' walls: two doors, a counter behind blinds; on the open side three windows and the lockers
    D = [(-13.15, -12.10), (-11.43, -10.40)]
    with k.at(**face('S', x3 - .1, zw)):
        O = x3 - .1; H = [rect(a - O, .44, b - O, 2.71) for a, b in D] + [rect(-9.1 - O, 1.42, -5.47 - O, 4.0)]; L = -.05 - O; poly(k, rect(0, .44, L, 4.2), H, 'kemr', 0, lm=10); [reveal(k, h, 0, -.18, 'kemr', 4) for h in H]
        for h in H[:2]: k.quad((h[0][0], .44, -.16), (h[1][0], .44, -.16), (h[1][0], 2.71, -.16), (h[0][0], 2.71, -.16), DARK, lm=2); k_leaf(k, h[0][0] + .02, .44, .50, 104)
        h = H[2]; k.quad((h[0][0], 1.42, -.17), (h[1][0], 1.42, -.17), (h[1][0], 4., -.17), (h[0][0], 4., -.17), DARK, lm=2); [k.box(h[0][0] - .05, y, .10, h[1][0] + .05, y + .052, .108, 'rem', lm=0) for y in np.arange(2.12, 4.18, .068)]; k.box(h[0][0] - .1, 1.36, -.2, h[1][0] + .1, 1.43, .16, 'buoc', lm=6); [k.box(q - .008, 2.1, .108, q + .008, 4.18, .114, 'mt#20281f', lm=0) for q in np.linspace(h[0][0] + .4, h[1][0] - .4, 4)]
        k.box(L - 5.3, .44, -.0, L - 4.6, 2.0, .05, 'mt#7a1f1c', lm=0); foot(k, 0, L, .012, .4, .44, 3); k.box(.45, 1.55, 0, 1.0, 2.25, .035, 'mt#5a2a20', lm=0, skip='z'); k.quad((.49, 1.59, .037), (.96, 1.59, .037), (.96, 2.21, .037), (.49, 2.21, .037), 'pl#e9e8df', lm=0); k.box(.30, .75, 0, 1.15, 1.32, .16, 'mt#8c2622', lm=0, skip='z')      # (a notice in a frame, the red box of the fire hose)
    with k.at(**face('W', x3 - .1, WB + .2)):
        L = -(WB + .2) + zw; H = [rect(a, 1.35, a + 1.7, 2.95) for a in (1.6, 6.1, 10.6)]; poly(k, rect(0, .44, L, 3.45), H, 'kemr', 0, lm=8); [reveal(k, h, 0, -.16, 'kemr', 4) for h in H]; [(glass(k, h[0][0], h[0][1], h[1][0], h[2][1], -.10, 'kinht'), k.quad((h[0][0], h[0][1], -.15), (h[1][0], h[0][1], -.15), (h[1][0], h[2][1], -.15), (h[0][0], h[2][1], -.15), DARK, lm=2), frame(k, h[0][0], h[0][1], h[1][0], h[2][1], .05, .06, ALU, -.07), bars(k, [h[0][0] + .85], h[0][1], h[2][1], -.07), rows(k, [h[0][1] + 1.10], h[0][0], h[1][0], -.07)) for h in H]
        for a, w, c in ((3.6, 1.05, 'mt#5a4438'), (4.75, .95, 'mt#4b4f4a'), (8.0, 1.0, 'mt#565047'), (9.1, 1.05, 'mt#5a4438')): k.box(a, .44, .03, a + w, 2.35, .52, c, lm=5); k.box(a + w / 2 - .008, .55, .52, a + w / 2 + .008, 2.25, .525, 'mt#241c18', lm=0); k.box(a + w / 2 - .10, 1.35, .52, a + w / 2 + .10, 1.45, .54, 'inox#8d8f90', lm=0)
    with k.at(**face('N', -.05, WB + .2)): poly(k, rect(0, 0, -x3 + .05, DK), [], 'vang', 0, lm=4)
    # round the deck: the band before it, low walls on the other sides, tiled inside, rails of steel on them
    gt = 'gachtuong'; k.box(WX, 4.20, WZ - .14, -6.02, 5.43, WZ, 'vang', lm=16, skip='', mats=dict(Y='trang#e6dcb8', z=gt)); k.box(-4.55, 4.20, WZ - .14, -2.35, 5.43, WZ, 'vang', lm=10, mats=dict(Y='trang#e6dcb8', z=gt)); k.box(-6.02, 4.20, WZ - .14, -4.55, DK, WZ, 'vang', lm=6, mats=dict(Y='sannuoc'))
    k.box(WX, 4.20, WB, WX + .14, 5.53, WZ - .14, 'vang', lm=10, mats=dict(Y='trang#e6dcb8', X=gt)); k.box(WX + .14, 4.20, WB, XE, 5.53, WB + .14, 'trang#f1efe6', lm=9, mats=dict(Y='trang#e6dcb8', Z=gt)); k.box(XE, 4.20, WB, -.05, 5.53, WB + .14, 'trang#f1efe6', lm=5); medallions(k); run(k, WX + .02, -6.04, 4.30, 5.42, WZ + .008); run(k, -4.53, -2.37, 4.40, 5.42, WZ + .008)
    rail(k, [(WX + .07, 5.43, WZ - .07), (-6.10, 5.43, WZ - .07)], .34, .13, .016, low=.05); rail(k, [(-4.5, 5.43, WZ - .07), (-2.40, 5.43, WZ - .07)], .34, .13, .016, low=.05); rail(k, [(WX + .07, 5.53, WZ - .2), (WX + .07, 5.53, WB + .1)], .34, .16, .016, low=.05); rail(k, [(WX + .1, 5.53, WB + .07), (XE - .05, 5.53, WB + .07)], .34, .16, .016, low=.05)
    # the deck, painted turquoise; the rim, tiled; the water
    x0, z0, x1, z1 = POOL; o, e = .45, .32; W0, W1, N0, S1 = WX + .14, -2.35, WB + .14, WZ - .14
    for a, b, c, d in ((W0, N0, XE, z0 - o), (W0, z1 + o, x1 + e, S1), (W0, z0 - o, x0 - o, z1 + o), (x1 + e, z0 - o, XE, PIT[1]), (x1 + e, PIT[1], PIT[0], S1), (PIT[0], PIT[3], W1, S1)): k.quad((a, DK, d), (c, DK, d), (c, DK, b), (a, DK, b), 'sannuoc', lm=8)
    for a, b, c, d, t in ((x0 - o, z0 - o, x1 + e, z0, 'bathtile'), (x0 - o, z1, x1 + e, z1 + o, 'bathtile'), (x0 - o, z0, x0, z1, 'bathtile'), (x1, z0, x1 + e, z1, 'da')): k.box(a, DK - .02, b, c, CT, d, 'bathtile', lm=6, skip='y', mats=dict(Y=t))
    for q in (((x0, z0), (x1, z0)), ((x1, z0), (x1, z1)), ((x1, z1), (x0, z1)), ((x0, z1), (x0, z0))): (a, b), (c, d) = q; k.quad((a, WAT - .20, b), (c, WAT - .20, d), (c, DK - .015, d), (a, DK - .015, b), 'bathtile', lm=6)
    k.quad((x0, WAT, z1), (x1, WAT, z1), (x1, WAT, z0), (x0, WAT, z0), 'bebe', [(0, 0), (1, 0), (1, 1), (0, 1)], 5)
    # the steps up from the landing, between their walls
    for q in (((W1, 3.6, S1 + .14), (W1, 3.6, PIT[3]), (W1, DK, PIT[3]), (W1, DK, S1 + .14)), ((W1, 3.6, PIT[3]), (PIT[0], 3.6, PIT[3]), (PIT[0], DK, PIT[3]), (W1, DK, PIT[3])), ((PIT[0], 3.5, PIT[1]), (XE, 3.5, PIT[1]), (XE, DK, PIT[1]), (PIT[0], DK, PIT[1]))): k.quad(*q, gt, lm=5)
    rail(k, [(W1 - .05, DK, S1 - .16), (W1 - .05, DK, PIT[3] + .05), (PIT[0], DK, PIT[3] + .05)], .92, .15); rail(k, [(PIT[0], DK, PIT[1] - .05), (XE - .04, DK, PIT[1] - .05)], .92, .15)
    [deckcolumn(k, x, z) for x in CX for z in (CZ[0], CZ[3])]; [deckcolumn(k, CX[0], z) for z in (CZ[1], CZ[2])]
    for i, q in ((0, 0), (3, 1), (5, 2)):                                        # how deep it is, on the pillars: toward the water and away from it
        for z, a in ((CZ[0], (-62, 118)), (CZ[3], (62, 242))): [onpillar(k, CX[i], z, b, DK + 1.01, DK + 1.19, .36, 'moc', q / 3, (q + 1) / 3) for b in a]
    [startblock(k, z, i) for i, z in enumerate(LANE)]; [ladder(k, *q) for q in LADDER]; endwall(k); overpool(k); buoy(k, -8.9, DK + .33, WB + .26); buoy(k, -24.6, DK + .33, S1 - .13)
    for x, z, a, c, b in ((-28.6, -24.3, 90, 'mt#b4302e', True), (-28.55, -26.6, 84, 'mt#b4302e', True), (-28.5, -29.9, 98, 'mt#2c4c9c', False), (-13.6, -34.9, 8, 'mt#2c4c9c', False)):
        with k.at(x, DK, z, ry=a): chairlow(k, c, b, .20 if b else .16, .42 if b else .26)
    with k.at(-28.5, DK, -25.45, ry=90): k.box(-.36, .66, -.25, .36, .69, .25, 'mt#b4302e', r=.008, lm=0); [k.box(x - .02, 0, z - .02, x + .02, .66, z + .02, 'mt#a02a28', lm=0, skip='yY') for x in (-.31, .31) for z in (-.20, .20)]
    for i in range(9): foamboard(k, -2.16 + .01 * (i % 3), DK + .034 * i, -24.72 + .012 * ((i * 5) % 4), 90 + (i * 37) % 9 - 4, FOAM[(i * 5) % 6])
    for i in range(6): foamboard(k, -2.20 - .01 * (i % 2), DK + .034 * i, -24.32 + .01 * (i % 3), 90 + (i * 23) % 11 - 5, FOAM[(i * 7 + 2) % 6])
    # the roof over it
    k.box(WX - .02, SO, WZ - .3, -.02, 8.78, WZ + .02, 'vang', lm=14, mats=dict(Y='trang#e6e2d4', y=SOF)); k.box(WX - .02, SO, WB - .02, WX + .3, 8.78, WZ - .3, 'vang', lm=8, mats=dict(Y='trang#e6e2d4', y=SOF)); k.box(WX + .3, SO, WB - .02, -.02, 8.78, WB + .3, 'vang', lm=5, mats=dict(Y='trang#e6e2d4', y=SOF)); run(k, WX, -.05, 8.24, 8.77, WZ + .028)
    zc = (WB + WZ) / 2; k.quad((WX + .28, 8.66, WZ - .28), (-.05, 8.66, WZ - .28), (-.05, 9.0, zc), (WX + .28, 9.0, zc), 'maibe', lm=5); k.quad((-.05, 8.66, WB + .28), (WX + .28, 8.66, WB + .28), (WX + .28, 9.0, zc), (-.05, 9.0, zc), 'maibe', lm=5)
    [k.box(WX + .2, y, a, WX + .222, y + .085, b, 'rembe', lm=0) for a, b, lo in ((-24.9, -21.3, 5.9), (-28.7, -25.1, 5.98), (-32.6, -28.9, 5.9)) for y in np.arange(lo, SO, .125)]; [k.box(WX + .223, 5.9, z - .012, WX + .227, SO, z + .012, 'mt#2a3428', lm=0) for z in (-24.2, -22.0, -28.0, -25.8, -31.9, -29.6)]      # (blinds of slats at the end the afternoon sun comes in)
def k_leaf(k, x, y, w, a):
    with k.at(x, 0, -.02, ry=a): leaf2(k, w, y, 2.2)

# ── yard, terrace toward the field, fence, gate, the keeper's house ──
X0, X1, Z0, Z1 = -31.7, 75.7, -41.2, 8.05; TA = 1.55                             # (its ground; TA: how far the terrace on the field side goes out from the glass's foot)
def ground(k):
    for x0, z0, x1, z1, m, lm in ((X0, -18.70, -6.6, Z1, 'san', 9), (-6.6, -19.3, 0, Z1, 'san', 9), (X0, WB, WX, -18.70, 'san', 6), (0, 0, 31.4, Z1, 'san', 9), (X0, Z0, HX + 4.4, WB, 'xm', 5), (LX, HZ + (WB - HZ), 31.4, 0, 'pave', 8)):
        if x1 > x0 and z1 > z0: k.quad((x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0), m, [(x0, -z1), (x1, -z1), (x1, -z0), (x0, -z0)], lm)
    # the terrace before the hall's windows: a floor of pale tiles and two steps that swell with the glass above them
    a, b = -37.6, 0.; swellflat(k, a, b, LX, HX, F0, 'gach40#ece4d4', True, 0, TA - .75, lm=9); swell(k, a, b, HX, .15, F0, 'buoc', TA - .75, 30, 0); swellflat(k, a, b, HX, HX, .15, 'buoc', True, TA - .75, TA - .37, (1, 1), 30, 0); swell(k, a, b, HX, 0, .15, 'buoc', TA - .37, 30, 0)
    for q in (.06, .12): swellflat(k, a, b, HX, HX, F0 + .002, 'mt#3a3833', True, TA - .75 - q - .015, TA - .75 - q, (1, 1), 30, 0)
    c = [(22.4, 0), (22.4, 1.9), (23.6, 2.7), (LX + .4, 3.0), (HX + .2, 2.4), (HX + TA - .75, 0)]; k.extrude(c, 0, F0, 'buoc', 6, False); k.extrude(c, F0 - .01, F0, 'gach40#ece4d4', 8); c2 = [(21.9, 0), (21.9, 2.1), (23.4, 3.1), (LX + .4, 3.42), (HX + .5, 2.8), (HX + TA - .37, 0)]; k.extrude(c2, 0, .15, 'buoc', 6)
def grid_iron(k, x0, x1, y0, y1, z, mat=IRON):
    """a panel of the fence: a rod every hand and a half, between them short ones that carry a square spiral stood on its corner"""
    k.box(x0, y1 - .03, z - .012, x1, y1, z + .012, mat, lm=0); k.box(x0, y1 - .20, z - .010, x1, y1 - .176, z + .010, mat, lm=0); k.box(x0, y0, z - .012, x1, y0 + .03, z + .012, mat, lm=0); n = max(2, round((x1 - x0) / .27)); s = (x1 - x0) / n; ym = y0 + (y1 - y0) * .64
    for i in range(n + 1): x = x0 + s * i; k.cyl((x, y0, z), (x, y1, z), .0085, mat, n=4, caps=False) if 0 < i < n else None
    for i in range(n):
        x = x0 + s * (i + .5); r = .095; k.cyl((x, y0, z), (x, ym - r, z), .007, mat, n=4, caps=False); k.cyl((x, ym + r, z), (x, y1 - .18, z), .007, mat, n=4, caps=False); Q = [(x, ym - r), (x + r, ym), (x, ym + r), (x - r, ym), (x - r * .14, ym - r * .72), (x + r * .46, ym - r * .14), (x, ym + r * .34), (x - r * .32, ym + .0)]; k.tube([(a, b, z) for a, b in Q], .008, mat, n=4, caps=False); [k.box(a, ym - .008, z - .006, b, ym + .008, z + .006, mat, lm=0) for a, b in ((x - s / 2, x - r), (x + r, x + s / 2))]
def fence(k, x0, x1, z=7.86, post=2.55, seed=1):
    """the fence to the lane: a foot of stone, cream posts with a sunk round-headed panel, a beam from post to post, iron between; seen from both sides"""
    n = max(1, round((x1 - x0) / post)); s = (x1 - x0) / n; k.box(x0, 0, z - .11, x1, .42, z + .11, 'grey#c6b89a', lm=8, skip='y'); k.box(x0, .42, z - .14, x1, .48, z + .14, 'concrete#b9ae97', lm=5); k.box(x0, 2.14, z - .10, x1, 2.46, z + .10, 'kem#e3d3a4', lm=8, skip=''); k.box(x0, 2.46, z - .15, x1, 2.55, z + .15, 'concrete#a99e86', lm=5)
    for i in range(n + 1):
        x = min(max(x0 + s * i, x0 + .18), x1 - .18); k.box(x - .18, .40, z - .15, x + .18, 2.47, z + .15, 'kem#e9dbb2', lm=8, skip='yY')
        for w, ry in ((1, 0), (-1, 180)):
            with k.at(x, 0, z + w * .152, ry=ry): poly(k, arch(-.115, .115, .5, 2.18, 2.30, 7), [], 'trang#dcdcd6', .004, lm=8); foot(k, -.18, .18, .008, .5, .42, seed + i)
        if i < n: a, b = x0 + s * i + (.36 if i == 0 else .18), x0 + s * (i + 1) - (.36 if i == n - 1 else .18); grid_iron(k, a, b, .50, 2.12, z)
    with k.at(0, 0, z + .115): foot(k, x0, x1, 0, .34, 0, seed, 2.6)
    with k.at(x1, 0, z - .115, ry=180): foot(k, 0, x1 - x0, 0, .34, 0, seed + 1, 2.6)
def gate(k):
    """two thick posts with caps and a globe on each, iron leaves thrown back into the yard; beside them the school's name in stone on a low wall, a rail before it"""
    for x in (-1.73, 4.62):
        k.box(x - .45, 0, 7.25, x + .45, 2.46, 8.05, 'vang', lm=12, skip='yY', r=.02); k.box(x - .54, 0, 7.16, x + .54, .34, 8.14, 'vang#e6dcc0', lm=6, skip='y'); k.box(x - .54, 2.10, 7.16, x + .54, 2.20, 8.14, 'trang#e9e0c2', lm=5); k.box(x - .60, 2.46, 7.10, x + .60, 2.60, 8.20, 'trang#e3d9bd', lm=6); k.box(x - .40, 2.60, 7.30, x + .40, 2.70, 8.0, 'trang#e3d9bd', lm=4)
        with k.at(x, 2.70, 7.65): k.lathe([(.10, 0), (.10, .05), (.06, .07)], 'mt#5a5d5c', 10); k.ball(0, .23, 0, .19, 'bulbg', 14, 9)
        k.lamp('bulb', 0, (x, 2.93, 7.65), r=.19); run(k, x - .45, x - .1, 1.2, 2.1, 8.058); foot(k, x - .54, x + .54, 8.148, .3, 0, int(x) + 9)
    for x, w, a in ((-1.25, 2.6, 96), (4.14, 2.6, 180 - 98)):
        with k.at(x, 0, 7.6, ry=a): k.box(0, .10, -.02, .05, 2.1, .03, IRON, lm=0); k.box(w - .05, .10, -.02, w, 2.1, .03, IRON, lm=0); [k.box(0, y, -.02, w, y + .045, .025, IRON, lm=0) for y in (.10, .95, 2.05)]; k.box(.05, .14, -.004, w - .05, .95, .004, IRON, lm=4); [k.cyl((.05 + (w - .1) * i / 17, .98, 0), (.05 + (w - .1) * i / 17, 2.06, 0), .009, IRON, n=4, caps=False) for i in range(1, 17)]; [k.cyl((x_, .03, .0), (x_, .11, .0), .045, 'mt#2a2a2a', n=8) for x_ in (.2, w - .2)]
    k.box(-6.19, 0, 7.55, -2.22, .33, 8.05, 'concrete#b9ae97', lm=8, skip='y'); k.box(-6.19, .33, 7.68, -2.22, 1.81, 7.92, 'mt#6d3a33', lm=6, skip='y'); pic(k, -6.15, .36, -2.26, 1.78, 'bien', 7.925, 26); k.box(-6.22, 1.81, 7.62, -2.19, 1.88, 7.98, 'mt#7a4a40', lm=4); k.quad((-2.22, .33, 7.672), (-6.19, .33, 7.672), (-6.19, 1.81, 7.672), (-2.22, 1.81, 7.672), 'vang', lm=6)
    k.box(-6.3, .52, 8.28, -2.2, .57, 8.33, 'mt#7a3a2c', lm=0); [k.box(x, 0, 8.28, x + .05, .52, 8.33, 'mt#7a3a2c', lm=0) for x in (-6.2, -4.3, -2.35)]
KX, KZ = (5.05, 8.75), (4.15, 7.95)
def keeper(k):
    """the keeper's house behind the gate's right post: flat eaves, a small red gable over them, a door to the gate, windows to the lane and the yard"""
    x0, x1 = KX; z0, z1 = KZ; h = 2.72; w = 'kemr#e9e6da'
    with k.at(**face('S', x0, z1)): H = [rect(1.55, 1.0, 2.55, 2.12)]; wall(k, rect(0, 0, x1 - x0, h), H, w, .16, None, 12); win2(k, H[0]); foot(k, 0, x1 - x0, .012, .8, 0, 2)
    with k.at(**face('W', x0, z0)): H = [rect(.55, 1.0, 1.6, 2.12), rect(2.15, .05, 3.0, 2.2)]; wall(k, rect(0, 0, z1 - z0, h), H, w, .16, None, 12); win2(k, H[0]); k.quad((2.15, .05, -.6), (3.0, .05, -.6), (3.0, 2.2, -.6), (2.15, 2.2, -.6), DARK, lm=2); k_leaf(k, 2.17, .05, .8, 78); foot(k, 0, z1 - z0, .012, .6, 0, 4)
    with k.at(**face('E', x1, z1)): poly(k, rect(0, 0, z1 - z0, h), [], w, 0, lm=8); foot(k, 0, z1 - z0, .012, .6, 0, 6)
    with k.at(**face('N', x1, z0)): H = [rect(1.2, 1.0, 2.3, 2.12)]; wall(k, rect(0, 0, x1 - x0, h), H, w, .16, None, 8); win2(k, H[0])
    k.box(x0 - .55, h, z0 - .5, x1 + .5, h + .24, z1 + .45, 'concrete#cfc8b6', lm=8); run(k, x0, x0 + 1.2, h + .02, h + .24, z1 + .458); run(k, x0 + 2.2, x1, h + .02, h + .24, z1 + .458); zc = (z0 + z1) / 2; y = h + .24
    k.quad((x0 + .2, y, z1 - .1), (x1 - .2, y, z1 - .1), (x1 - .2, y + .85, zc), (x0 + .2, y + .85, zc), 'roofred', lm=6); k.quad((x1 - .2, y, z0 + .1), (x0 + .2, y, z0 + .1), (x0 + .2, y + .85, zc), (x1 - .2, y + .85, zc), 'roofred', lm=5)
    for x, s in ((x0 + .32, -1), (x1 - .32, 1)): p = [(x, y, z0 + .3), (x, y, z1 - .3), (x, y + .72, zc)]; p = p if s < 0 else p[::-1]; k.add(p, [(s, 0, 0)] * 3, [(0, 0), (1, 0), (.5, 1)], [[0, 1, 2]], 'kemr#e9e6da', None, 0)
    k.lamp('bulb', 0, (x0 - .3, 2.5, (z0 + z1) / 2), r=.06)
def win2(k, h):
    x0, y0, x1, y1 = h[0][0], h[0][1], h[1][0], h[2][1]; k.quad((x0, y0, -.14), (x1, y0, -.14), (x1, y1, -.14), (x0, y1, -.14), 'gl#3a4645', lm=2); frame(k, x0, y0, x1, y1, .05, .06, ALU, -.06); m = (x0 + x1) / 2; bars(k, (m,), y0, y1, -.06, .05, .06); [k.box(x0, y0 + q * (y1 - y0), -.045, x1, y0 + q * (y1 - y0) + .012, -.035, 'pl#dadeda', lm=0) for q in np.linspace(.12, .88, 6)]
def oldwall(k, L, h=2.2, seed=1, mat='vang#e2cf9c'):
    k.box(0, 0, -.22, L, h, 0, mat, lm=6, skip='yY'); k.box(0, h, -.28, L, h + .09, .06, 'concrete#97917f', lm=4); foot(k, 0, L, .012, .85, 0, seed, 2.8, 'reu'); g = np.random.default_rng(seed); [run(k, x, x + g.uniform(.4, .75), h - g.uniform(.8, 1.6), h, mat='reud') for x in g.uniform(0, max(.1, L - .7), int(L / 3.4))]; [k.box(q - .16, 0, -.29, q + .16, h + .12, .07, mat, lm=4, skip='y') for q in np.linspace(.17, L - .17, max(2, int(L / 3.4) + 1))]
    with k.at(L, 0, -.22, ry=180): foot(k, 0, L, .012, .85, 0, seed + 2, 2.8, 'reu')
def bush(k, x, z, r, h, seed, y0=0., n=900):
    """a shrub clipped round"""
    g = np.random.default_rng(seed); c = np.array([x, y0 + h - r * .92, z])
    for i in range(n):
        d = nrm(g.normal(0, 1, 3)); d = d if d[1] > -.75 else d * [1, -.5, 1]; p = c + d * r * [1, .92, 1] * g.uniform(.86, 1.02); s = g.uniform(.09, .15); u = nrm(np.cross(d, g.normal(0, 1, 3))) * s; v = nrm(np.cross(d, u) + d * g.uniform(-.5, .5)) * s; k.add([p - u - v, p + u - v, p + u + v, p - u + v], [nrm(d + [0, .35, 0])] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]], 'mass#d3e6b2', None, 0)
    k.ball(*c, r * .82, 'mt#22301a', 12, 8)
def potted(k, x, z, h, seed, r=.24, col='mt#8a5a44', y=0.):
    """leaves in a glazed pot"""
    g = np.random.default_rng(seed + 40)
    with k.at(x, y, z):
        k.lathe([(r * .62, 0), (r * .92, .10), (r, .34), (r * .9, .42), (r * 1.04, .46), (r * .86, .46), (r * .80, .38)], col, 12); k.disc(r * .84, .40, 'mt#3a2c20', 12)
        for _ in range(int(12 + h * 9)):
            a = g.uniform(0, 6.3); l = h * g.uniform(.55, 1.); q = np.linspace(0, 1, 5); d = np.array([math.cos(a), 0, math.sin(a)]); s = np.cross(d, [0, 1, 0]); c = np.array([[d * (l * .62 * u ** 1.3) + [0, .40 + l * (.95 * u - .52 * u * u), 0] + s * w * .045 * math.sin(math.pi * min(.97, u + .10)) for w in (-1, 1)] for u in q]); k.net(c, 'leafy#55783a', two=False, lm=0)
TILB = 'gachbon'                                                       # (the pale blue-grey tiles every bed in the yard is clad in)
def kerb(k, P, h=.20, w=.10):
    """a low kerb of tiles from point to point"""
    for (ax, az), (bx, bz) in zip(P[:-1], P[1:]):
        with k.at(ax, 0, az, ry=math.degrees(math.atan2(-(bz - az), bx - ax))): k.box(-w / 2, 0, -w / 2, math.hypot(bx - ax, bz - az) + w / 2, h, w / 2, TILB, lm=6, skip='y')
def low(k, n, x0, z0, x1, z1, y, seed, inside=None):
    """ground cover in a bed"""
    g = np.random.default_rng(seed)
    for _ in range(n):
        x, z = g.uniform(x0, x1), g.uniform(z0, z1)
        if inside and not inside(x, z): continue
        d = nrm(g.normal(0, 1, 3) * [1, .5, 1]); s = g.uniform(.05, .11); u = nrm(np.cross(d, [.1, 1, 0])) * s; v = nrm(np.cross(d, u) + [0, .3, 0]) * s; p = np.array([x, y + g.uniform(.03, .13), z]); k.add([p - u - v, p + u - v, p + u + v, p - u + v], [(0, 1, 0)] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)], [[0, 1, 2], [0, 2, 3]], 'mass#9fbb76', None, 0)
def fanpalm(k, x, z, h, seed):
    """a young fan palm: a short rough trunk, leaves on long stalks, each a wheel of blades whose tips hang"""
    g = np.random.default_rng(seed); t = h * .46; k.cyl((x, .1, z), (x + .03, t, z), .085, 'mt#5b4b38', r1=.06, n=8)
    for i in range(12):
        a = i * 2.4 + g.uniform(-.2, .2); up = 1.30 - 1.30 * (i / 11) + g.uniform(-.12, .12); l = h * g.uniform(.27, .36); d = np.array([math.cos(a) * math.cos(up), math.sin(up), math.sin(a) * math.cos(up)]); o = np.array([x + .03, t - .02, z]); m = o + d * l * .55 + [0, .03, 0]; e = o + d * l - [0, l * .10, 0]; k.tube([o, m, e], .008, 'mt#5d7a3c', n=4, caps=False); s = nrm(np.cross(d, [0, 1, .01])); w = nrm(d - [0, .35, 0]); r = h * g.uniform(.24, .29)
        for q in np.linspace(-2.0, 2.0, 15): c = nrm(w * math.cos(q) + s * math.sin(q)); f = nrm(np.cross(s, w)); n = nrm(np.cross(c, f)); p1 = e + c * r * .62 + f * .012; p2 = e + c * r + np.array([0, -r * .22, 0]); b = .020 + r * .035; k.add([e, p1 - n * b, p2, p1 + n * b], [nrm(f + [0, .4, 0])] * 4, [(0, 0), (.4, .5), (1, 1), (.6, .5)], [[0, 1, 2], [0, 2, 3]], 'blade#8db566', None, 0)
def stand(k):
    """what stands in the yard: two round shrubs in beds clad in tiles by the way in, a bed along the west wall, one behind the school's sign with two young fan palms, pots along the terrace's steps, two lids over the drains (the beds, the palms and the lids: all-round picture of the yard, September 2015)"""
    for x0, z0, x1, z1, x, z, r, h in ((-2.92, -6.28, -1.95, -4.30, -2.20, -5.32, 1.10, 2.35), (-2.92, -15.25, -1.95, -13.42, -2.35, -14.3, .98, 2.2)):
        k.box(x0, 0, z0, x1, .42, z1, TILB, lm=8, skip='yY'); k.box(x0 + .08, .30, z0 + .08, x1 - .08, .36, z1 - .08, 'dat', lm=4, skip='yxXzZ'); [k.box(*q, TILB, lm=0) for q in ((x0, .36, z0, x0 + .08, .425, z1), (x1 - .08, .36, z0, x1, .425, z1), (x0, .36, z0, x1, .425, z0 + .08), (x0, .36, z1 - .08, x1, .425, z1))]
        bush(k, x, z, r, h, int(x * 7 + z * 3) % 97 + 100, .12)
    kerb(k, [(X0 + .3, -17.3), (-29.72, -17.3), (-29.72, 3.9), (X0 + .3, 3.9)]); k.quad((X0 + .22, .15, 3.9), (-29.76, .15, 3.9), (-29.76, .15, -17.3), (X0 + .22, .15, -17.3), 'dat', lm=5); low(k, 420, X0 + .4, -17.1, -29.9, 3.7, .13, 5)
    B = [(-6.30, 7.50), (-6.30, 4.35), (-5.40, 4.35), (-1.56, 6.35), (-1.56, 7.15)]; kerb(k, B); k.extrude(B + [(-2.2, 7.5)], .02, .15, 'dat', 5); low(k, 520, -6.2, 4.4, -1.6, 7.4, .13, 6, lambda x, z: z > 4.45 and z - 4.35 > (x + 5.40) * .52 + .06); fanpalm(k, -4.75, 5.95, 2.05, 4); fanpalm(k, -3.05, 6.55, 2.35, 9)
    for x, z in ((-4.80, -2.30), (-4.35, .85)): k.box(x - .52, -.01, z - .30, x + .52, .010, z + .30, 'concrete#aaa188', lm=0); [k.box(*q, 'mt#6e6a5c', lm=0) for q in ((x - .54, 0, z - .32, x + .54, .007, z - .30), (x - .54, 0, z + .30, x + .54, .007, z + .32), (x - .54, 0, z - .32, x - .52, .007, z + .32), (x + .52, 0, z - .32, x + .54, .007, z + .32))]
    for i, x in enumerate((-27.9, -25.4, -23.0, -20.4, -17.6, -14.6, -9.2, -7.6)): potted(k, x, -18.05 + .12 * (i % 3), (1.0, .8, 1.3, .7, 1.15, .9, 1.4, 1.0)[i], i, .20 + .05 * (i % 3), ('mt#8a5a44', 'mt#5b4a3c', 'mt#a9a08c')[i % 3])
def bulblamp(k, x, y, z, arm=.45):
    k.cyl((x, y + .10, z), (x, y + .16, z + arm), .018, 'mt#6d7472', n=6)
    with k.at(x, y, z + arm): k.lathe([(.02, .16), (.035, .13), (.14, .04), (.145, .03), (.12, .045), (.02, .10)], 'mt#9aa5a0', 12); k.ball(0, .015, 0, .042, 'bulbg', 8, 6); k.lamp('bulb', 0, (0, .01, 0), r=.05)
def walls(k):
    fence(k, X0 + .1, -6.35, seed=3); fence(k, KX[1] + .1, X1 - .1, seed=11)
    with k.at(**face('E', X0 + .22, Z1)): oldwall(k, Z1 - Z0, 2.3, 21)
    with k.at(**face('S', X0, Z0 + .22)): oldwall(k, X1 - X0, 2.3, 23)
def lamps(k):
    with k.at(**face('W', 0, HZ)): bulblamp(k, -HZ - .55, 3.62, .02, .5)
    with k.at(**face('S', 0, 0)): bulblamp(k, 6.9, 3.6, .02, .5); bulblamp(k, 19.0, 5.6, .02, .5)
def nha(k): ground(k); laneside(k); fieldside(k); backside(k); yardside(k); roof(k); wing(k); tower(k); words(k); flights(k); walls(k); gate(k); keeper(k); stand(k); lamps(k); inside(k)

# ── inside: the storeys of small rooms along the yard, the two halls behind them ──
HL = (IN + .10, HZ + .22, LX - .22, -.22)                                          # (the halls: x0, z0, x1, z1)
CR = (2.2, -12.15, IN - .10, -6.78); CRD = (-11.70, -10.50)                                                # (the class-room of the chess players: on the top floor, behind the row of eight small windows over the upper hall)
PASS = (-23.6, -21.2); PASS2 = (-19.75, -17.05); LOB = (-13.3, -6.9); CO = 2.1     # (the ways in from the two winding flights; the lobby; the corridor's inner wall)
# the lower hall by four pictures solved together (three of the games of 2019, one of the empty hall) and a fifth of its far half: heights over its floor
PIL = 7.45; ZG = (-6.5, -12.3, -18.0, -23.9, -29.7); SB = (9.83, 13.02, 16.14, 19.21, 22.32); GY, SY = F0 + 4.93, F0 + 5.88      # (the pillars' front; the five girders and their underside; the five smaller beams between them and theirs)
ENT = (-11.22, -7.33, 2.55)                                                        # (the way in from the lobby: folding leaves of glass, thirteen feet wide)
LOWW = ((-5.22, -2.24, .85, 2.47, 4), (-14.32, -13.15, .97, 2.60, 2), (-17.06, -15.96, 1.03, 2.60, 2), (-27.96, -26.70, 1.61, 2.30, 2), (-32.95, -31.70, 1.71, 2.40, 2))      # (low windows in the wall toward the yard: the first looks into the stairs' hall)
HIGH = ((-10.90, -8.61, 5.20, 5.87, 4), (-14.25, -13.14, 5.21, 5.88, 2), (-17.03, -15.98, 5.20, 5.87, 2), (-27.62, -25.20, 5.12, 5.79, 4), (-34.19, -31.61, 5.08, 5.75, 4))      # (small ones under the ceiling)
SHUT = ((-25.10, -24.20, 2.26, 1), (-35.10, -34.00, 2.45, 2))                      # (shut doors: from, to, how high, leaves)
# the upper hall's, by a picture of a badminton tournament of 2015 and three more: over its floor
UPR = ((-5.40, -.79, 6), (-12.08, -6.84, 8), (-17.78, -12.52, 8), (-23.68, -18.22, 8), (-25.6, -24.3, 2), (-28.6, -27.3, 2)); UPY = (4.86, 5.55); UPL = ((-10.79, -8.21, 1.57, 2.27, 4), (-17.0, -14.6, 1.57, 2.27, 4))      # (the row under the roof: six, eight, eight and eight panes, then two pairs; the lower ones)
UPD = (-19.55, -18.35); UPS = (-5.16, -1.07, -3.21, -2.01, .82, 2.33)              # (its door from the winding stair; the door between two windows from the inner stairs)
def iw(k, side, x, z, L, y0, y1, holes=(), mat='kem', lm=6):
    """a wall's one face, seen from inside: its own x runs to the right as one faces it"""
    with k.at(**face(side, x, z)): poly(k, rect(0, y0, L, y1) if not callable(y1) else [(0, y0), (L, y0)] + [(q, y1(q)) for q in np.linspace(L, 0, 9)], [rect(*h) for h in holes], mat, 0, lm=lm)
def skirt(k, side, x, z, a, b, y, h=.12, mat='mt#6b4526'):
    with k.at(**face(side, x, z)): k.box(a, y, 0, b, y + h, .018, mat, lm=0, skip='z')
def small(k, n, w, h):
    """a row of low windows high in a wall, n of them in a row from x 0"""
    for i in range(n): a = i * (w + .06); frame(k, a, 0, a + w, h, .045, .05, ALU, .02); k.box(a + w / 2 - .02, .045, -.03, a + w / 2 + .02, h - .045, .02, ALU, lm=0); glass(k, a, 0, a + w, h, -.01, 'kinht')
def doorpic(k, x0, x1, y, h=2.15, n=1, dark=True):
    """a shut door of white aluminium in a wall"""
    w = (x1 - x0) / n; [pic(k, x0 + i * w, y, x0 + (i + 1) * w, y + h, 'cua', .03, 12, uv=((0, 0), (1, 0), (1, 1), (0, 1)) if i % 2 == 0 else ((1, 0), (0, 0), (0, 1), (1, 1))) for i in range(n)]; [k.box(q - .04, y, 0, q + .04, y + h + .05, .05, ALU, lm=0) for q in (x0, x1)]; k.box(x0 - .04, y + h, 0, x1 + .04, y + h + .08, .05, ALU, lm=0)
STEEL = 'mt#dcc88e'
def girder(k, x0, x1, z, y0, y1, at=(), w=.305):
    """a girder of steel plates, painted: an upright web, a flange under it, plates on both its sides where a smaller beam meets it"""
    k.box(x0, y0 + .022, z - .008, x1, y1, z + .008, STEEL, lm=5, skip='xXyY'); k.box(x0, y0, z - w / 2, x1, y0 + .022, z + w / 2, STEEL, lm=5, skip='xX')
    for x in at: k.box(x - .007, y0 + .022, z - w / 2 + .012, x + .007, y1, z + w / 2 - .012, STEEL, lm=0, skip='yY')
def joist(k, x, z0, z1, y0, y1, w=.20):
    """a smaller beam of the same make between two girders, bolted on by a plate at either end"""
    k.box(x - .005, y0 + .014, z0, x + .005, y1, z1, STEEL, lm=4, skip='yYzZ'); k.box(x - w / 2, y0, z0, x + w / 2, y0 + .014, z1, STEEL, lm=4, skip='zZ')
    for z, s in ((z0, 1), (z1, -1)): a, b = sorted((z, z + s * .014)); k.box(x - w / 2, y0 + .014, a, x + w / 2, y1, b, STEEL, lm=0, skip='yY'); [k.cyl((x + q * .055, y0 + h, z + s * .014), (x + q * .055, y0 + h, z + s * .032), .014, 'mt#b7a677', n=5) for q in (-1, 1) for h in (.11, .27)]
def panes(k, x0, y0, x1, y1, n, z=-.07, col='gl#39463f', top=None):
    """a low window of white aluminium of n lights (top: how much of it is a row of lights above the sliding ones), what lies behind it a dark room (col None: one sees through)"""
    glass(k, x0, y0, x1, y1, z - .03, 'kinht') if col is None else k.quad((x0, y0, z - .03), (x1, y0, z - .03), (x1, y1, z - .03), (x0, y1, z - .03), col, lm=0); frame(k, x0, y0, x1, y1, .055, .06, ALU, z + .03); m = y1 - top if top else y1
    if top: rows(k, (m,), x0, x1, z + .03, .06, .06); bars(k, ((x0 + x1) / 2,), m, y1, z + .03, .05, .06)
    bars(k, [x0 + (x1 - x0) * i / n for i in range(1, n)], y0, m, z + .03, .075 if not top else .06, .06)
def entrance(k, u0, u1, y, h):
    """the way in between the lobby and the lower hall as it stands on a picture of 2019: white aluminium from floor to a man's reach, first a fixed light with a blue board behind it, then four leaves that fold, shut, then the last yard of it open. In the wall's own frame, x running away from the lane"""
    W = u1 - u0; f, o = .70, .96; w = (W - f - o - .14) / 4; k.box(u0 - .05, y + h - .07, -.14, u1 + .05, y + h, .0, ALU, lm=0); [k.box(q - .05, y, -.14, q + .05, y + h, .0, ALU, lm=0) for q in (u0 + .03, u0 + f + .05, u1 - o - .05, u1 - .03)]; k.box(u0, y, -.12, u1 - o, y + .035, -.02, ALU, lm=0)
    k.box(u0 + .08, y + .04, -.09, u0 + f, y + 1.86, -.07, 'mt#21407c', lm=0); glass(k, u0 + .08, y + 1.86, u0 + f, y + h - .07, -.08, 'kinht')
    for i in range(4):
        with k.at(u0 + f + .10 + i * w, 0, -.07): leaf2(k, w - .012, y, h - .09, bot=.12)
def lowerhall(k, bare=True):
    """the lower hall: a floor of boards, walls of cream between pillars, deep girders and smaller beams of painted steel under a white ceiling, bell lamps and green fans, brown curtains; low windows, small ones under the ceiling and a wide way in along the yard's side, tall windows to the field, windows in both short walls"""
    x0, z0, x1, z1 = HL; L, D = x1 - x0, z1 - z0; top = 6.60; U = lambda z: z1 - z
    k.quad((x0, F0, z1), (x1, F0, z1), (x1, F0, z0), (x0, F0, z0), 'go', [(z1 * 1., x0), (z1 * 1., x1), (z0 * 1., x1), (z0 * 1., x0)], 7); k.quad((x0, top, z0), (x1, top, z0), (x1, top, z1), (x0, top, z1), 'trang#f4f1ec', lm=4)
    iw(k, 'N', x1, z1, L, F0, top, [(x1 - (c + s * 1.28 + WW), WL[0], x1 - (c + s * 1.28 - WW), WL[1]) for c in SM for s in (-1, 1)]); iw(k, 'W', x1, z0, D, F0, top, [(-z0 - c - EW[0], EW[1], -z0 - c + EW[0], EW[2]) for c in (BAYF[0], BAYF[-1])] + [(-z0 - c - TALL, F0, -z0 - c + TALL, F0 + TH) for c in BAYF[1:-1]]); iw(k, 'S', x0, z0, L, F0, top, [(a - x0, y, b - x0, h) for a, y, b, h in FAR])
    low = [(U(b), F0 + y0, U(a), F0 + y1, n) for a, b, y0, y1, n in LOWW]; high = [(U(b), F0 + y0, U(a), F0 + y1, n) for a, b, y0, y1, n in HIGH]; e0, e1 = U(ENT[1]), U(ENT[0]); iw(k, 'E', x0, z1, D, F0, top, [(e0, F0, e1, F0 + ENT[2])] + [q[:4] for q in low + high])
    with k.at(**face('E', x0, z1)):
        reveal(k, rect(e0, F0, e1, F0 + ENT[2]), 0, -.2, 'kem', 0); entrance(k, e0, e1, F0, ENT[2]); [reveal(k, rect(*q[:4]), 0, -.2 if i == 0 else -.10, 'kem', 0) for i, q in enumerate(low + high)]
        a, y, b, h, n = low[0]; frame(k, a, y, b, h, .06, .07, ALU, -.06); rows(k, (h - .38,), a, b, -.06, .06, .07); bars(k, ((a + b) / 2,), h - .38, h, -.06, .05, .07); bars(k, [a + (b - a) * i / n for i in range(1, n)], y, h - .38, -.06, .07, .07); glass(k, a, y, b, h, -.10, 'kinht')      # (through it parents look in from the foot of the stairs)
        for i, (a, y, b, h, n) in enumerate(low[1:]): panes(k, a, y, b, h, n, col=('gl#8fa39b', 'gl#4c5a54', 'gl#7d95a2', 'gl#4a3c34')[i], top=.42 if i < 2 else None)
        for i in (1,): a, y, b, h, n = low[i]; [k.box(a + (b - a) * q / 7 - .006, y, -.096, a + (b - a) * q / 7 + .006, h, -.088, 'mt#e4e6e2', lm=0) for q in range(1, 7)]      # (the bars behind the second one)
        for i, (a, y, b, h, n) in enumerate(high): panes(k, a, y, b, h, n, col='gl#8b9b90' if i == 2 else 'gl#39463f')
        for a, b, h, n in SHUT: doorpic(k, U(b), U(a), F0, h, n)
        for a, b in ((0, U(ZG[0]) - .2), (U(ZG[0]) + .2, U(ZG[1]) - .2), (U(ZG[1]) + .2, U(ZG[2]) - .2), (U(ZG[2]) + .2, U(ZG[3]) - .2), (U(ZG[3]) + .2, U(ZG[4]) - .2), (U(ZG[4]) + .2, D)): k.box(a, F0 + 4.84, 0, b, F0 + 4.88, .025, 'mt#d9d3b0', lm=0, skip='z')
    with k.at(**face('S', x0, z0)): k.box(.02, F0 + 4.84, 0, L - .02, F0 + 4.88, .025, 'mt#d9d3b0', lm=0, skip='z'); [k.tube([(p, F0 + y, .05), (q, F0 + y, .05)], .024, 'inox#c9cac4', n=6) for y in (.85, .23) for p, q in ((.6, FAR[2][0] - x0 - .2), (FAR[2][2] - x0 + .2, L - .3))]
    for z in ZG:
        girder(k, x0, x1, z, GY, top, SB); k.box(x1 - .34, F0, z - .24, x1, GY, z + .24, 'kem', lm=5, skip='yYX'); k.box(x1 - .37, GY - .10, z - .27, x1, GY, z + .27, 'kem', lm=0, skip='YX'); k.box(x0, F0, z - .20, PIL, GY, z + .20, 'kem', lm=5, skip='yYx')
    zz = [z1, *ZG, z0]
    for a, b in zip(zz[1:], zz[:-1]): [joist(k, x, a + (.012 if a in ZG else 0), b - (.012 if b in ZG else 0), SY, top) for x in SB]
    for i, (a, b) in enumerate(zip(zz[1:], zz[:-1])):
        m = (a + b) / 2; Q = [(PIL + .1, top - .015, m)]
        for x in SB: Q += [(x - .24, top - .015, m), (x - .13, SY - .015, m), (x + .13, SY - .015, m), (x + .24, top - .015, m)]
        k.tube(Q + [(x1 - .1, top - .015, m)], .011, 'mt#c9bd9a', n=4, caps=False)      # (the pipe their wires run in, from lamp to fan along the ceiling and under each beam)
        [dome(k, x, top, m, .95, 'hal') for x in ((11.4, 17.7, 23.8) if i % 2 == 0 else (8.3, 14.6, 20.8))]; [fan(k, x, SY, m, 23 * i + 40 * j, .55) for j, x in enumerate((SB[0], SB[2], SB[4]) if i % 2 == 0 else (SB[1], SB[3]))]
    for s, x, z, a, b in (('N', x1, z1, 0, L), ('S', x0, z0, 0, FAR[2][0] - x0), ('S', x0, z0, FAR[2][2] - x0, L), ('E', x0, z1, 0, e0), ('E', x0, z1, e1, D)): skirt(k, s, x, z, a, b, F0)
    for i, z in enumerate((-12.3, -18.0, -23.9)):                                 # brown curtains to part the hall with, gathered at the pillars, on a wire from wall to wall (pictures of 2019 and later)
        curtain(k, x1 - .16, z - .56, F0 + .06, F0 + 4.78, .46, 71 + i); curtain(k, PIL + .06, z + .42, F0 + .06, F0 + 4.78, .42, 81 + i); k.tube([(PIL, F0 + 4.83, z + .42), ((PIL + x1) / 2, F0 + 4.74, z), (x1 - .1, F0 + 4.83, z - .5)], .007, 'mt#4c4a42', n=3, caps=False)
    for x, z, h in ((PIL - .22, -12.05, 0), (PIL - .22, -23.65, 0), (x1 - .16, -12.2, -90), (x1 - .16, -23.9, -90)):
        with k.at(x, F0 + 3.95, z, ry=h, rx=0):
            with k.at(0, 0, .10, rx=14): k.box(-.17, -.26, -.12, .17, .26, .12, 'mt#1b1d1f', r=.01, lm=0); k.quad((-.15, -.24, .122), (.15, -.24, .122), (.15, .24, .122), (-.15, .24, .122), 'mt#2c2f31', lm=0)
    with k.at(**face('N', x1, z1)): [k.tube([(.2, F0 + y, .05), (L * .5, F0 + y - .01, .05), (L - .3, F0 + y, .05)], .024, 'inox#c9cac4', n=6) for y in (.85, .23)]; k.box(.02, F0 + 4.84, 0, L - .02, F0 + 4.88, .025, 'mt#d9d3b0', lm=0, skip='z')      # (two pipes along its foot, a cable's cover over the windows)
    for a, b in ((x0 + 3.2, x1 - 2.6),): [k.quad((a, F0 + .003, z + .025), (b, F0 + .003, z + .025), (b, F0 + .003, z - .025), (a, F0 + .003, z - .025), 'pl#e8e4d6', lm=0) for z in (z1 - 2.4, z0 + 2.4)]; [k.quad((x - .025, F0 + .003, z1 - 2.4), (x + .025, F0 + .003, z1 - 2.4), (x + .025, F0 + .003, z0 + 2.4), (x - .025, F0 + .003, z0 + 2.4), 'pl#e8e4d6', lm=0) for x in (a, b)]
FAR = [(c + s * 1.28 - WW, WL[0], c + s * 1.28 + WW, WL[1]) for c in SM for s in (-1, 1)]; FAR[2] = (FAR[2][0], F0, FAR[2][2], WL[1])      # (the far short wall's windows: as in the lane's wall, but the third a tall one down to the floor with a door in it; x from, height, x to, height)
def curtain(k, x, z, y0, y1, w, seed):
    """a brown cloth drawn together, seen from the hall (it hangs along z)"""
    g = np.random.default_rng(abs(seed)); u = np.linspace(0, 1, 15); ph = g.uniform(0, 6); P_ = np.array([[(x - .05 - .07 * math.sin(q * 25 + ph) * (.6 + .4 * t), y1 - (y1 - y0) * t, z + (q - .5) * w * (1 + .25 * math.sin(t * 3.0))) for q in u] for t in (0, .33, .66, 1.)]); k.net(P_, 'man', two=False, lm=0)
def wallfan(k, x, y, z):
    """a black fan on a wall, its face to z+ and a little down"""
    c = 'mt#1c1d1f'; Q = np.linspace(0, 2 * math.pi, 15)
    with k.at(x, y, z, rx=8):
        k.cyl((0, .05, -.18), (0, .0, .0), .05, c, n=7)
        for r_, h in ((.23, .06), (.15, .12), (.07, .14)): k.tube([(r_ * math.cos(q), r_ * math.sin(q), h) for q in Q], .005, c, n=3, caps=False)
        for q in Q[:-1]: k.tube([(.05 * math.cos(q), .05 * math.sin(q), .14), (.16 * math.cos(q), .16 * math.sin(q), .12), (.23 * math.cos(q), .23 * math.sin(q), .06)], .003, c, n=3, caps=False)
        for q in (0, 120, 240):
            with k.at(0, 0, .06, rz=q): k.quad((.02, -.05, 0), (.20, -.07, .02), (.20, .06, -.01), (.02, .04, 0), 'mt#3a3c40', lm=0, two=True)
def upperhall(k):
    """the upper hall under the roof itself: dark boards with the lines of three courts, steel under the sheets; beyond its tall windows a gallery behind the swollen glass"""
    x0, z0, x1, z1 = HL; L, D = x1 - x0, z1 - z0; ry = lambda x: EAVE - .02 + (RIDGE - EAVE) * (x / RX if x < RX else (HX - x) / (HX - RX))
    k.quad((x0, F2, z1), (x1, F2, z1), (x1, F2, z0), (x0, F2, z0), 'go#6a6b62', [(z1 * 1., x0), (z1 * 1., x1), (z0 * 1., x1), (z0 * 1., x0)], 6)      # (dark boards on a picture of summer 2015; the green skin of the later ones came after)
    iw(k, 'N', x1, z1, L, F2, lambda q: ry(x1 - q), [(x1 - (c + s * 1.28 + WW), WU[0], x1 - (c + s * 1.28 - WW), WU[1]) for c in SM for s in (-1, 1)]); iw(k, 'S', x0, z0, L, F2, lambda q: ry(x0 + q), [(c - 1.4 - x0, 8.4, c + 1.4 - x0, 10.4) for c in (10., 16.2, 22.4)]); H = [(-z0 - c - TALL, F2, -z0 - c + TALL, F2 + TH) for c in BAYF]; iw(k, 'W', x1, z0, D, F2, ry(x1), H)
    U = lambda z: z1 - z; d0, d1 = U(UPD[1]), U(UPD[0]); row = [(U(b), F2 + UPY[0], U(a), F2 + UPY[1], n) for a, b, n in UPR]; low = [(U(b), F2 + y0, U(a), F2 + y1, n) for a, b, y0, y1, n in UPL]; w0, w1, w2, w3, sl, tp = UPS; grp = [(U(w1), F2 + sl, U(w3) - .05, F2 + tp), (U(w3), F2, U(w2), F2 + tp), (U(w2) + .05, F2 + sl, U(w0), F2 + tp)]
    iw(k, 'E', x0, z1, D, F2, ry(x0), [(d0, F2, d1, F2 + 2.35)] + [q[:4] for q in row + low] + grp)
    with k.at(**face('E', x0, z1)):
        reveal(k, rect(d0, F2, d1, F2 + 2.35), 0, -.2, 'kem', 0)
        for i, (a, y, b, h, n) in enumerate(row): reveal(k, rect(a, y, b, h), 0, -.2 if i < 2 else -.10, 'kem', 0); panes(k, a, y, b, h, n, col=None if i < 2 else 'gl#39463f')
        for a, y, b, h, n in low: reveal(k, rect(a, y, b, h), 0, -.10, 'kem', 0); panes(k, a, y, b, h, n, col='gl#5a665e')
        for i, (a, y, b, h) in enumerate(grp):
            reveal(k, rect(a, y, b, h), 0, -.2, 'kem', 0)
            if i != 1: glass(k, a, y, b, h, -.10, 'kinht'); frame(k, a, y, b, h, .06, .07, ALU, -.06); bars(k, [a + (b - a) * q / (2 if i == 0 else 3) for q in range(1, 2 if i == 0 else 3)], y, h, -.06, .06, .07)
        for q in (grp[1][0], grp[1][2]): k.box(q - .05, F2, -.14, q + .05, F2 + tp, .0, ALU, lm=0)
        with k.at(grp[1][2] - .05, 0, -.05, ry=180 + 98): leaf2(k, 1.06, F2, tp - .05)
        for s, a in ((-1, -104), (1, 104)):
            with k.at((d0 + d1) / 2 + s * .58, 0, .02, ry=(0 if s < 0 else 180) + a): leaf2(k, .56, F2, 2.28)
    for z in ZG: k.box(x0, F2, z - .20, x0 + .42, ry(x0) - .5, z + .20, 'kem', lm=5, skip='yYx')
    for z in (-6.12, -11.92, -23.52): wallfan(k, x0 + .24, F2 + 2.45, z)
    # the gallery behind the glass
    with k.at(**face('E', LX, 0)): poly(k, rect(0, F2, -HZ, ry(LX)), [rect(c - TALL, F2, c + TALL, F2 + TH) for c in BAYF], 'kem', 0, lm=5); [reveal(k, rect(c - TALL, F2, c + TALL, F2 + TH), 0, -.22, 'kem', 0) for c in BAYF]; [tallwin(k, c, F2, op=i in (1, 4)) for i, c in enumerate(BAYF)]
    swellflat(k, HZ + .2, -.2, LX, HX, F2, 'gach40#e4dccb', True, 0, -.10, lm=5); a, b = -2.9, HZ + 2.9
    for j, e in enumerate((2.9, 4.0, 5.15)): y0, y1 = (F2, 8.82, 10.40)[j], (8.82, 10.40, 13.0)[j]; swell(k, -e, -.2, HX, y0, y1, 'kem', -.10, 5, 4, True); swell(k, HZ + .2, HZ + e, HX, y0, y1, 'kem', -.10, 5, 4, True)
    swell(k, HZ + 5.15, -5.15, HX, 12.20, 13.0, 'kem', -.10, 26, 3, True); iw(k, 'N', HX, -.2, HX - LX, F2, 13.1, mat='kem', lm=3); iw(k, 'S', LX, HZ + .2, HX - LX, F2, 13.1, mat='kem', lm=3); rail(k, [(HX - .22 + float(cupola(z)), F2, z) for z in np.linspace(HZ + 3.1, -3.1, 26)], 1.0, .5, .02)
    # the roof's underside, its steel
    for xa, xb in ((IN - 7.2, RX), (RX, HX + .3)):
        ya, yb = ry(xa) if xa < RX else RIDGE - .02, ry(xb) if xb <= RX else ry(HX) - .03; q = [(xa, ya, HZ + .1), (xb, yb, HZ + .1), (xb, yb, -.1), (xa, ya, -.1)]; n = 6
        for i in range(n): t0, t1 = i / n, (i + 1) / n; k.quad((xa, ya, HZ + .1 + (-HZ - .2) * t0), (xb, yb, HZ + .1 + (-HZ - .2) * t0), (xb, yb, HZ + .1 + (-HZ - .2) * t1), (xa, ya, HZ + .1 + (-HZ - .2) * t1), 'trang#e4e9e6', lm=4)      # (white boards under the sheets: pictures of 2015 and later)
    zz = [-.45, -6.5, -12.3, -18.0, -23.9, -29.7, HZ + .5]
    for z in zz:
        for xa, xb in ((x0, RX), (RX, x1)): ya, yb = ry(xa) - .16, ry(xb) - .16; prism(k, [(z - .07, 0), (z + .07, 0)], 0, 1, 'kem') if 0 else None; d = np.array([xb - xa, yb - ya, 0]); l = np.linalg.norm(d); e = math.degrees(math.atan2(yb - ya, xb - xa)); k_ = k.at(xa, ya, z, rz=e); k_.__enter__(); k.box(0, -.34, -.012, l, .06, .012, 'mt#e6ddb8', lm=0); k.box(0, -.36, -.09, l, -.34, .09, 'mt#e6ddb8', lm=0); k.box(0, .04, -.09, l, .06, .09, 'mt#e6ddb8', lm=0); k_.__exit__(None, None, None)
    for x in np.arange(x0 + .7, x1, 1.32): y = ry(x) - .02; k.box(x - .03, y - .11, HZ + .2, x + .03, y, -.2, 'mt#ddd5b4', lm=0, skip='Y')
    for i, (a, b) in enumerate(zip(zz[1:], zz[:-1])):
        m = (a + b) / 2; [dome(k, x, ry(x) - .1, m, 1.5) for x in ((11., 19.) if i % 2 else (15., 23.))]
    # three courts, side by side along the hall
    for c in (-6.6, -18.2, -29.8):
        xa, xb = 9.7, 23.1; w = 3.05; W_ = lambda x_0, z_0, x_1, z_1: k.quad((x_0, F2 + .003, z_1), (x_1, F2 + .003, z_1), (x_1, F2 + .003, z_0), (x_0, F2 + .003, z_0), 'pl#a9cf96', lm=0); t = .04
        for z in (c - w, c - w + .46, c + w - .46, c + w): W_(xa, z - t / 2, xb, z + t / 2)
        m = (xa + xb) / 2
        for x in (xa, xa + .76, m - 1.98, m + 1.98, xb - .76, xb): W_(x - t / 2, c - w, x + t / 2, c + w)
        W_(xa, c - t / 2, m - 1.98, c + t / 2); W_(m + 1.98, c - t / 2, xb, c + t / 2)
        for s in (-1, 1): k.cyl((m, F2, c + s * (w + .1)), (m, F2 + 1.55, c + s * (w + .1)), .022, 'mt#2f4f7a', n=7); k.box(m - .16, F2, c + s * (w + .1) - .10, m + .16, F2 + .14, c + s * (w + .1) + .10, 'mt#2f4f7a', lm=0)
        k.quad((m, F2 + .79, c + w + .1), (m, F2 + .79, c - w - .1), (m, F2 + 1.52, c - w - .1), (m, F2 + 1.55, c + w + .1), 'luoit', lm=0); k.box(m - .012, F2 + 1.50, c - w - .1, m + .012, F2 + 1.56, c + w + .1, 'mt#e8e8e2', lm=0)
def storeys(k):
    """floors, corridors and inner walls of the four storeys behind the yard's glass; doors and windows of rooms nobody enters are drawn on their wall"""
    a, b = HZ + .2, -.2; t = 'gach40#ece6d8'
    for f, y in enumerate((F1, F2, F3)):
        for u0, v0, u1, v1 in (((.1, a, CO, -6.65),) + (((CO, PASS[0], IN - .1, PASS[1]),) if f == 0 else ((CO, PASS2[0], IN - .1, PASS2[1]),) if f == 1 else ()) + ((.1, -6.65, IN - .1, -3.55), (4.9, -3.55, IN - .1, b))): k.quad((u0, y, v1), (u1, y, v1), (u1, y, v0), (u0, y, v0), t, lm=5) if u0 != .1 or 1 else None
        k.box(.02, y - .32, a, .16, y, -6.7, 'kem', lm=0); k.box(.02, y, a, .10, y + .10, -6.7, 'kem', lm=0)
        rail(k, [(.16, y, -23.5 + 0), (.16, y, a + .2)] if f == 0 else [(.16, y, -18.6), (.16, y, a + .2)], .95, .6, .016); rail(k, [(.16, y, -6.9), (.16, y, -21.3 if f == 0 else -17.2)], .95, .6, .016)
    for y0, y1, ci in ((F0, F1 - .2, 0), (F1, F2 - .2, 1), (F2, F3 - .2, 2), (F3, 12.75, 3)):
        if ci: k.quad((.1, y1, a), (CO, y1, a), (CO, y1, -6.7), (.1, y1, -6.7), 'trang#eeeadc', lm=3)
        if ci in (1, 2, 3):
            hole = {1: [(PASS[0] - a, y0, PASS[1] - a, y0 + 2.6)], 2: [(PASS2[0] - a, y0, PASS2[1] - a, y0 + 2.6)], 3: []}[ci]; iw(k, 'W', CO, a, -6.75 - a, y0, y1, hole + ([(CRD[0] - a, y0, CRD[1] - a, y0 + 2.2)] if ci == 3 else []), 'kem', 5)
            with k.at(**face('W', CO, a)):
                for z in {1: (-33.6, -29.2, -25.4, -19.6, -15.2, -10.6), 2: (-32.6, -27.6, -22.9, -14.8, -9.6), 3: (-32.2, -26.6, -21.2, -15.8)}[ci]:
                    u = z - a; doorpic(k, u - .46, u + .46, y0); k.quad((u + .75, y0 + .95, .012), (u + 2.35, y0 + .95, .012), (u + 2.35, y0 + 2.15, .012), (u + .75, y0 + 2.15, .012), 'gl#3a4743', lm=0); frame(k, u + .75, y0 + .95, u + 2.35, y0 + 2.15, .05, .05, ALU, .05); k.box(u + 1.52, y0 + 1., 0, u + 1.58, y0 + 2.1, .05, ALU, lm=0)
                if ci == 3:      # the class-room's door: two leaves of white aluminium and glass that open into the corridor
                    u0, u1 = CRD[0] - a, CRD[1] - a; reveal(k, rect(u0, y0, u1, y0 + 2.2), 0, -.1, 'kem', 0); [k.box(q - .045, y0, -.11, q + .045, y0 + 2.24, .03, ALU, lm=0) for q in (u0, u1)]; k.box(u0 - .045, y0 + 2.16, -.11, u1 + .045, y0 + 2.24, .03, ALU, lm=0)
                    for q, t in ((u0 + .05, -112), (u1 - .05, 180 + 98)):
                        with k.at(q, 0, .03, ry=t): leaf2(k, (u1 - u0) / 2 - .06, y0, 2.14)
            for z in ((-30.6, -20.4, -9.6) if ci != 2 else (-29.6, -15.4, -9.6)): tubelamp(k, (.1 + CO) / 2, y1, z, 90)
        iw(k, 'S', .1, a, CO - .1 if ci else IN - .2, y0, y1, mat='kem', lm=3)
    # the two ways in from the winding stairs
    for (z0, z1), y0, y1, f in ((PASS, F1, F2 - .2, 0), (PASS2, F2, F3 - .2, 1)):
        iw(k, 'S', CO, z0, IN - .1 - CO, y0, y1, mat='kem', lm=5); iw(k, 'N', IN - .1, z1, IN - .1 - CO, y0, y1, mat='kem', lm=5)
        k.quad((CO, y1, z0), (IN - .1, y1, z0), (IN - .1, y1, z1), (CO, y1, z1), 'trang#eeeadc', lm=3); tubelamp(k, 4.6, y1, (z0 + z1) / 2)
        if f == 0:
            iw(k, 'W', IN - .1, z0, z1 - z0, y0, y1, mat='kem', lm=4)
            with k.at(**face('W', IN - .1, z0)): doorpic(k, .7, 1.7, y0)
        else: iw(k, 'W', IN - .1, z0, z1 - z0, y0, y1, [(UPD[0] - z0, y0, UPD[1] - z0, y0 + 2.35)], 'kem', 4)
def lobby(k):
    """the way in from the yard: a tiled floor, the hall's doors before one, the stairs to the right, a board with the school's sports, a few benches"""
    z0, z1 = LOB; y1 = F1 - .2; k.quad((-.0, F0, z1), (IN - .1, F0, z1), (IN - .1, F0, z0), (-.0, F0, z0), 'gach40#ece6d8', lm=7); k.quad((.1, y1, z0), (IN - .1, y1, z0), (IN - .1, y1, z1), (.1, y1, z1), 'trang#eeeadc', lm=4)
    m = (z0 + z1) / 2; iw(k, 'W', IN - .1, z0, z1 - z0, F0, y1, [(ENT[0] - z0, F0, ENT[1] - z0, F0 + ENT[2])], 'kemr', 7); iw(k, 'S', .1, z0, IN - .2, F0, y1, mat='kemr', lm=7); iw(k, 'N', IN - .1, z1, IN - .2, F0, y1, [(1.6, F0, 4.2, 2.7)], 'kemr', 6); iw(k, 'E', .1, z1, z1 - z0, F0, YR[0] - .12, [(DR[0] + z1, F0, DR[1] + z1, 2.76)], 'kemr', 5)
    with k.at(**face('S', .1, z0)):
        doorpic(k, 5.3, 6.3, F0); k.box(1.0, 1.25, 0, 3.9, 2.55, .04, 'mt#7a5436', lm=0, skip='z'); pic(k, 1.05, 1.30, 3.85, 2.50, 'tin_', .045, 16); 
    for x in (1.7, 4.6): tubelamp(k, x, y1, m)
    for x, z, ry in ((2.4, z0 + .42, 0), (4.4, z0 + .42, 0)):
        with k.at(x, F0, z, ry=ry): k.box(-.8, .40, -.16, .8, .44, .16, 'mt#7a5436', r=.004, lm=6); [k.box(q - .03, 0, -.13, q + .03, .40, .13, 'mt#5a3c28', lm=0, skip='yY') for q in (-.65, .65)]
def stairhall(k):
    """the stairs in the lane corner, behind the glazed bay: two flights a storey, a rail of steel"""
    x0, x1, z1 = .15, IN - .1, -.2; za, zb, zm = -3.55, -.30, -1.92; n, t = 11, .30; xs = 4.9; xl = xs - (n - 1) * t; step = 'buoc#efe4cf'
    k.quad((x0, F0, z1), (x1, F0, z1), (x1, F0, LOB[1]), (x0, F0, LOB[1]), 'gach40#ece6d8', lm=6)
    iw(k, 'E', .1, z1, -LOB[1] + z1, F0, 12.75, mat='kem', lm=6); V = lambda z: z - LOB[1] - .2; w0, w1, w2, w3, sl, tp = UPS; iw(k, 'W', x1, LOB[1] + .2, -LOB[1] - .4, F0, 12.75, [(V(LOWW[0][0]), F0 + LOWW[0][2], V(LOWW[0][1]), F0 + LOWW[0][3]), (V(w0), F2 + sl, V(w2) - .05, F2 + tp), (V(w2), F2, V(w3), F2 + tp), (V(w3) + .05, F2 + sl, V(w1), F2 + tp), (V(UPR[0][0]), F2 + UPY[0], V(UPR[0][1]), F2 + UPY[1])], 'kem', 6)
    with k.at(**face('S', x0, -6.65)): poly(k, rect(0, F0, x1 - x0, 12.75), [rect(x1 - x0 - 4.2 + .05, F0, x1 - x0 - 1.6 + .05, 2.7)] + [rect(.1, y, CO - x0 - .1, y + 2.5) for y in (F1, F2, F3)], 'kem', 0, lm=5)
    with k.at(**face('N', x1, z1)): poly(k, rect(0, F0, x1 - .1, 12.75), [rect(x1 - LG[1], LR[0], x1 - LG[0], LR[-1]), rect(x1 - 6.62, F0, x1 - 3.73, 3.02)], 'kem', 0, lm=5)
    k.quad((x0, 12.75, LOB[1]), (x1, 12.75, LOB[1]), (x1, 12.75, z1), (x0, 12.75, z1), 'trang#eeeadc', lm=3)
    for (y0, y2) in ((F0, F1), (F1, F2), (F2, F3)):
        q = (y2 - y0) / (2 * n); y1 = y0 + n * q
        for (za_, zb_, s) in ((zm + .06, zb, -1), (za, zm - .06, 1)):
            P_ = ([(xs, y0)] + [p for j in range(n - 1) for p in ((xs - j * t, y0 + (j + 1) * q), (xs - (j + 1) * t, y0 + (j + 1) * q))] + [(xl, y1), (xl, y1 - .28), (xs - .30, y0)]) if s < 0 else ([(xl, y1 - .14), (xl, y1)] + [p for j in range(n - 1) for p in ((xl + j * t, y1 + (j + 1) * q), (xl + (j + 1) * t, y1 + (j + 1) * q))] + [(xs, y2), (xs, y2 - .30), (xl + .38, y1 - .14)]); prism_x(k, P_, za_, zb_, step)
        k.box(x0, y1 - .14, za, xl, y1, zb, step, lm=5, mats=dict(y='trang')); k.box(xs, y2 - .20, za - .0, x1, y2 - .002, zb, 'trang', lm=3, skip='Y'); k.box(x0, y2 - .20, -6.65, x1, y2 - .002, za, 'trang', lm=3, skip='Y')
        rail(k, [(xs, y0 + q, zm + .10), (xl + t, y0 + (n - 1) * q, zm + .10), (xl - .1, y1, zm + .10)], .88, .22, .016); rail(k, [(xl - .1, y1, zm - .10), (xl + t, y1 + q, zm - .10), (xs, y2, zm - .10)], .88, .22, .016)
        rail(k, [(xs + .02, y2, za - .04), (x0 + .05, y2, za - .04)], .92, .22, .016) if 1 else None
    rail(k, [(xs + .04, F3, zm), (xs + .04, F3, zb)], .92, .22, .016)
    [tubelamp(k, 3.6, y - .2, -5.1) for y in (F1, F2, F3)]; tubelamp(k, 3.6, 12.75, -5.1)
def sills(k):
    """the floor in the thickness of the walls, under every door that stands open"""
    q = lambda x0, z0, x1, z1, y: k.quad((x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), 'buoc', lm=0)
    q(IN - .1, ENT[0], IN + .1, ENT[1], F0); q(3.73, -.22, 6.62, .02, F0 - .001); q(CO, CRD[0], CR[0], CRD[1], F3); q(IN - .1, UPD[0], IN + .1, UPD[1], F2); q(IN - .1, UPS[2], IN + .1, UPS[3], F2); q(-.06, -23.5, .12, -21.4, F1 - .015); q(-.06, -18.5, .12, -17.3, F2); [q(LX - .22, -c - TALL, LX, -c + TALL, F0) for c in BAYF[1:-1]]; [q(LX - .22, -c - TALL, LX, -c + TALL, F2) for c in BAYF]
    k.box(3.73, 0, 0, 6.62, .15, .36, 'buoc', lm=4, skip='yz'); k.quad((3.73, .15, .0), (6.62, .15, .0), (6.62, F0, .0), (3.73, F0, .0), 'buoc', lm=0)
def inside(k): lowerhall(k); upperhall(k); storeys(k); lobby(k); stairhall(k); chessroom(k); sills(k)
def chessroom(k):
    """the chess players' room, by four pictures of a lesson of some later year: a room as long as the hall's bay, its row of eight small windows under the ceiling giving on the upper hall (its roof of sheets, its bell lamps and the fans on its walls are seen through them), a glass door of two leaves in the corner to the corridor,
    pictures, a clock and the board of honour on the wall beside it. Such a row is there in three bays of the upper hall's wall, nowhere else in the house: the room lay on the top floor, in one of the three; the one next to the inner stairs is taken. The two boards on the wall opposite are guessed"""
    x0, z0, x1, z1 = CR; y0, y1 = F3, 12.98; L, D = x1 - x0, z1 - z0; w = 'kemr'; a, b, n = UPR[1]; r0, r1 = F2 + UPY[0], F2 + UPY[1]; P = 2.52
    k.quad((x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0), 'gach40#f0ead8', lm=9); k.quad((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1), 'trang#f0ede2', lm=5); iw(k, 'S', x0, z0, P, y0, y1, mat=w, lm=10); iw(k, 'S', x0 + P, z0 + .14, L - P, y0, y1, mat=w, lm=10); iw(k, 'E', x0 + P, z0 + .14, .14, y0, y1, mat=w, lm=6) if 0 else k.quad((x0 + P, y0, z0), (x0 + P, y0, z0 + .14), (x0 + P, y1, z0 + .14), (x0 + P, y1, z0), 'mt#e9e2cb', lm=0, two=True)
    iw(k, 'W', x1, z0, D, y0, y1, [(a - z0, r0, b - z0, r1)], w, 9); iw(k, 'N', x1, z1, L, y0, y1, mat=w, lm=9); iw(k, 'E', x0, z1, D, y0, y1, [(z1 - CRD[1], y0, z1 - CRD[0], y0 + 2.2)], w, 9)
    with k.at(**face('W', x1, z0)): reveal(k, rect(a - z0, r0, b - z0, r1), 0, -.1, w, 0); [k.box(a - z0 + (b - a) * (i + .5) / n - .05, r0 + .035, .0, a - z0 + (b - a) * (i + .5) / n + .05, r0 + .05, .03, 'inox#c9cbc9', lm=0) for i in range(n)]      # (each light has its little handle)
    with k.at(**face('E', x0, z1)): u = z1 - CRD[1] - .46; k.box(u - .11, y0 + 1.22, 0, u + .11, y0 + 1.42, .055, 'pl#6fc0a2', lm=0, skip='z'); [k.box(u + q * .05 - .03, y0 + 1.29, .055, u + q * .05 + .03, y0 + 1.37, .062, 'pl#8ad0b4', lm=0) for q in (-1, 1)]; u = z1 - z0 - .24; k.box(u - .04, y0 + 1.30, 0, u + .04, y0 + 1.42, .03, 'pl#55585a', lm=0, skip='z')
    with k.at(**face('S', x0, z0)):
        for i, (q, c) in enumerate(((.78, '#b98a3c'), (1.58, '#7c1f2a'))): k.box(q - .02, y0 + 1.66, 0, q + .44, y0 + 2.06, .022, 'mt' + c, lm=0, skip='z'); pic(k, q, y0 + 1.68, q + .42, y0 + 2.04, 'khung', .024, 20, uv=((i / 3, 0), ((i + 1) / 3, 0), ((i + 1) / 3, 1), (i / 3, 1)))
        k.box(1.86, y0 + 2.22, 0, 2.14, y0 + 2.50, .035, 'mt#b8b0a2', lm=0, skip='z'); pic(k, 1.865, y0 + 2.225, 2.135, y0 + 2.495, 'dongho2', .037, 24)
    with k.at(**face('S', x0 + P, z0 + .14)):
        k.box(.13, y0 + 1.74, 0, .55, y0 + 2.12, .022, 'mt#c29a4a', lm=0, skip='z'); pic(k, .15, y0 + 1.76, .53, y0 + 2.10, 'khung', .024, 20, uv=((2 / 3, 0), (1, 0), (1, 1), (2 / 3, 1)))
        k.box(.66, y0 + .82, .0, 1.86, y0 + 2.40, .025, 'inox#b8bcbe', lm=0, skip='z'); pic(k, .69, y0 + .85, 1.83, y0 + 2.37, 'bangvang', .028, 18)
    with k.at(**face('N', x1, z1)): k.box(.55, y0 + .98, 0, 1.65, y0 + 2.08, .03, 'mt#6b4a30', lm=0, skip='z'); pic(k, .58, y0 + 1.01, 1.62, y0 + 2.05, 'treo', .033, 24); k.box(2.2, y0 + .85, 0, 3.7, y0 + 1.95, .03, 'mt#7a5a40', lm=0, skip='z'); pic(k, 2.24, y0 + .89, 3.66, y0 + 1.91, 'den', .033, 12)
    for i, z in enumerate((z0 + 1.25, z0 + 2.75, z0 + 4.25)): tubelamp(k, (x0 + x1) / 2 - .2, y1, z, 0, 'lop')      # (lit by day too: a room behind a corridor)
    fan(k, (x0 + x1) / 2 - .2, y1, z0 + 3.5, 10, .50, 'pl#dfe0da')
def chesstable(k, L=1.2, W=.5, kind=0, benches=True):
    """a school's table: a varnished top of orange-brown boards (kind 1: its skin gone in places; 2: green in a yellow frame, on green legs, a drawer under it), two dark benches"""
    leg = 'mt#4a2418' if kind < 2 else 'mt#3f9a80'; k.quad((-L / 2, .7555, W / 2), (L / 2, .7555, W / 2), (L / 2, .7555, -W / 2), (-L / 2, .7555, -W / 2), 'matban', [(kind / 4 + .002, 0), (kind / 4 + .002, 1), (kind / 4 + .248, 1), (kind / 4 + .248, 0)], 12); k.box(-L / 2, .725, -W / 2, L / 2, .755, W / 2, 'mt#6a3420' if kind < 2 else 'mt#c79a3c', lm=0, skip='Y'); k.box(-L / 2 + .04, .62, -W / 2 + .03, L / 2 - .04, .725, W / 2 - .03, leg, lm=0, skip='yY'); [k.box(x - .028, 0, z - .028, x + .028, .725, z + .028, leg, lm=0, skip='yY') for x in (-L / 2 + .06, L / 2 - .06) for z in (-W / 2 + .05, W / 2 - .05)]; k.box(-L / 2 + .08, .16, -.018, L / 2 - .08, .20, .018, leg, lm=0)
    if kind == 2: k.box(.06, .632, W / 2 - .03, .48, .712, W / 2 - .012, 'mt#c08a2c', lm=0, skip='z')
    for s in (-1, 1) if benches else (): z = s * (W / 2 + .24); k.box(-L / 2 + .05, .41, z - .12, L / 2 - .05, .445, z + .12, 'mt#4c2a1c', r=.004, lm=5); [k.box(x - .02, 0, z - .10, x + .02, .41, z + .10, 'mt#3c2016', lm=0, skip='yY') for x in (-L / 2 + .18, L / 2 - .18)]; k.box(-L / 2 + .2, .14, z - .015, L / 2 - .2, .18, z + .015, 'mt#3c2016', lm=0)
MEN = dict(P=(.046, .013), R=(.054, .015), N=(.062, .015), B=(.070, .014), Q=(.082, .016), K=(.092, .017))
GAMES = ['r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R', 'rnbqkb1r/ppp1pp1p/3p1np1/8/3PP3/2N5/PPP2PPP/R1BQKBNR', 'r2q1rk1/pp2bppp/2n1bn2/3p4/3P4/2NBBN2/PP3PPP/R2Q1RK1', '2r3k1/5ppp/p2p4/1p1Pp3/4P1q1/1P3N2/P4PPP/2R1Q1K1', 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR', '8/5pk1/6p1/3R3p/1p5P/1r4P1/5PK1/8', 'r3k2r/ppqb1ppp/2n1pn2/3p4/3P4/2PB1N2/PP3PPP/R1BQ1RK1']
def men(k, x, y, z, ry, g, s=.40, start=False, fen=None):
    """the men of a game where they stand; s: how wide the squares are together"""
    f = fen or (GAMES[4] if start else GAMES[int(g.integers(len(GAMES)))]); c = s / 8
    with k.at(x, y, z, ry=ry):
        for r, row in enumerate(f.split('/')):
            i = 0
            for q in row:
                if q.isdigit(): i += int(q); continue
                h, w = MEN[q.upper()]; m = 'pl#ece6d2' if q.isupper() else 'pl#1d1b1a'; px, pz = (i - 3.5) * c + g.normal(0, .002), (r - 3.5) * c + g.normal(0, .002); i += 1
                with k.at(px, 0, pz): k.lathe([(w, 0), (w * .46, h * .30), (w * .40, h * .60), (w * .74, h * .76), (1e-3, h)], m, 5)
def boardon(k, x, y, z, ry, g, kind=0, s=.46, start=False, empty=False):
    with k.at(x, y, z, ry=ry): k.quad((-s / 2, .0025, s / 2), (s / 2, .0025, s / 2), (s / 2, .0025, -s / 2), (-s / 2, .0025, -s / 2), 'banco', [(kind / 2, 0), (kind / 2 + .5, 0), (kind / 2 + .5, 1), (kind / 2, 1)], 24)
    if not empty: men(k, x, y + .004, z, ry, g, s * .89, start)
def trong(k):
    """what stands in the class-room of the chess players, as four pictures of a lesson some years later have it: brown tables and benches in two columns, the first of them against the corridor's wall, brown and green ones along the wall with the pictures, a yellow board for Chinese chess on its stand, folding chairs, a cardboard box, notebooks"""
    x0, z0, x1, z1 = CR; g = np.random.default_rng(12); y = F3
    for i, z in enumerate((z0 + 2.22, z0 + 3.47, z0 + 4.72)):
        for j, x in enumerate((x0 + .64, x0 + 2.75)):
            with k.at(x + g.normal(0, .012), y, z + g.normal(0, .015), ry=g.normal(0, .8)):
                chesstable(k, kind=int((i, j) in ((0, 1), (2, 0)))); [boardon(k, a, .757, 0, 90 + g.normal(0, 3) if (i + j) % 2 else g.normal(0, 2), g, int((i + 2 * j) % 3 == 1), start=(i + j) % 3 == 0) for a in (-.30, .30)]
                if (i + j) % 2: k.quad((-.075, .760, .20), (.075, .760, .20), (.075, .760, -.02), (-.075, .760, -.02), 'pl#f1f1ec', lm=0)
    for x, z, kind in ((1.30, .30, 1), (2.60, .46, 0), (3.80, .46, 1), (2.72, 1.02, 2), (3.80, 1.04, 2)):
        with k.at(x0 + x, y, z0 + z, ry=g.normal(0, .8)): chesstable(k, L=1.2 if x < 3.7 else 1.12, kind=kind, benches=False)
    with k.at(x0 + 1.10, y, z0 + .76): k.box(-.42, .41, -.12, .42, .445, .12, 'mt#4c2a1c', r=.004, lm=5); [k.box(q - .02, 0, -.10, q + .02, .41, .10, 'mt#3c2016', lm=0, skip='yY') for q in (-.32, .32)]
    with k.at(x0 + 3.02, y + .757, z0 + .98, ry=9): k.box(-.24, 0, -.17, .24, .30, .17, 'mt#a9814f', lm=5, skip='yY'); k.quad((-.23, .22, .16), (.23, .22, .16), (.23, .20, -.16), (-.23, .20, -.16), 'mt#5f4426', lm=0); [k.quad((-.24, .30, s * .17), (.24, .30, s * .17), (.25, .34, s * .27), (-.25, .34, s * .27), 'mt#b48c58', lm=0, two=True) for s in (-1, 1)]
    k.box(x0 + 2.30, y + .757, z0 + .95, x0 + 2.54, y + .772, z0 + 1.12, 'mt#d8b13a', lm=0); k.box(x0 + 2.33, y + .772, z0 + 1.0, x0 + 2.39, y + .79, z0 + 1.11, 'mt#26282c', lm=0)
    for x, z, a, c in ((4.08, 2.35, 268, 'mt#5a1c22'), (4.05, 2.95, 276, 'mt#2c4f9c'), (4.10, 3.60, 262, 'mt#5a1c22'), (3.95, 1.62, 184, 'mt#5a1c22')):
        with k.at(x0 + x, y, z0 + z, ry=a): folding(k, c)
    with k.at(x0 + 1.80, y, z0 + .86, ry=176): folding(k, 'mt#2c4f9c')
    with k.at(x1 - .16, y, z1 - .62, ry=-90):
        for s in (-1, 1): k.box(s * .40 - .015, 0, -.02, s * .40 + .015, 2.02, .01, 'pl#e2e3e0', lm=0); k.box(s * .40 - .015, 0, -.10, s * .40 + .015, .03, .30, 'pl#e2e3e0', lm=0)
        k.box(-.40, .90, -.012, .40, 1.66, .008, 'mt#a87a20', lm=0); pic(k, -.385, .915, .385, 1.645, 'cotuong', .010, 22)
def folding(k, col='mt#5a1c22'):
    """a folding chair, as the pictures of the tournaments have them close to: one bent tube from foot to foot goes round the back's top; a seat of dark red or brown leatherette, a back of the same whose other side is a bare bronze-brown plate, its corners cut round with the tube; its front to z+"""
    s = 'inox#85837b'; H = [(.20, 0, .24), (.20, .44, -.02), (.20, .745, -.180), (.180, .800, -.209), (.130, .826, -.223)]; k.tube(H + [(-x, y, z) for x, y, z in H[::-1]], .0105, s, n=4, caps=False)
    k.tube([(.184, .43, .14), (.184, .012, -.24), (-.184, .012, -.24), (-.184, .43, .14)], .010, s, n=4, caps=False); k.tube([(-.20, .035, .22), (.20, .035, .22)], .008, s, n=3, caps=False)
    k.box(-.19, .420, -.17, .19, .458, .20, col, r=.014, lm=0); Z = lambda y, d=0: -.125 - (y - .60) * .45 - d; W = ((.188, .60), (.188, .745), (.170, .796), (.122, .818))
    for (a, y), (b, w) in zip(W, W[1:]): k.quad((-a, y, Z(y)), (a, y, Z(y)), (b, w, Z(w)), (-b, w, Z(w)), col, lm=0); k.quad((a, y, Z(y, .006)), (-a, y, Z(y, .006)), (-b, w, Z(w, .006)), (b, w, Z(w, .006)), 'inox#574a33', lm=0)
def longtable(k, L=1.4, W=.62, top='mt#d9d6c8', leg='inox#8f8f8c'):
    k.box(-L / 2, .725, -W / 2, L / 2, .755, W / 2, top, r=.004, lm=7); k.box(-L / 2, .70, -W / 2, L / 2, .725, W / 2, leg, lm=0, skip='yY')
    for x in (-L / 2 + .14, L / 2 - .14): [k.tube([(x, 0, s * (W / 2 - .05)), (x + (.10 if x < 0 else -.10), .70, s * (W / 2 - .08))], .013, leg, n=4, caps=False) for s in (-1, 1)]; k.tube([(x, .10, -W / 2 + .05), (x, .10, W / 2 - .05)], .010, leg, n=4, caps=False)
ROWS = [9.57 + 1.76 * i for i in range(8)]; BLOCKS = [-6.0 - 3.12 * i for i in range(5)]; TL, TW = 1.25, .72
TABLES = [(x, z - TL * (h + .5), b, i, h) for b, z in enumerate(BLOCKS) for i, x in enumerate(ROWS) for h in (0, 1)]; HIS = (0, 0, 1, .31)      # (each table's middle, its block, its row, which half of the row; HIS: block, row, half, which of its two boards)
def ban(k):
    """a day of play in the lower hall. How the tables lie: from three pictures of the district's games of 2019, solved for their cameras together, and one of a summer's games in 2026: folding tables of 1.25 m by 0.72 end to end, two to a row, eight rows square to the wall the cloth hangs on and 1.76 m apart, so that one looks toward the yard and
    the other toward the field; block beside block down the hall with a way of two feet's breadth between them, that leads to the doors of the field (their ends lie 5.8, 8.4, 8.8, 10.9, 11.4, 14.2 and 14.9 m from the cloth's wall; along the yard's wall and along the field's more than two metres are free). On each table two boards, a chair before every side of them; canvas over the floor; the judges' long table under the cloth, a lectern, boxes, loudspeakers. How many blocks there were in 2004 is guessed. It is the hour before play: the men stand set up, nobody sits here"""
    x0, z0, x1, z1 = HL; g = np.random.default_rng(31); n = 0
    a, b, c_, d = x0 + 1.38, x1 - 1.3, z0 + 1.5, z1 - .8; k.quad((a, F0 + .006, d), (b, F0 + .006, d), (b, F0 + .006, c_), (a, F0 + .006, c_), 'bat', lm=7)
    for x, z, b_, i, h in TABLES:
        e = float((b_, i, h) != HIS[:3])
        with k.at(x + e * g.normal(0, .015), F0, z, ry=90 + e * g.normal(0, .5)):      # (its long side along z: x of its own runs away from the lane)
            longtable(k, TL - .01, TW, 'mt#a9b5a2' if (b_ + 2 * i + 3 * h) % 7 in (1, 5) else 'mt#a8713f', 'mt#5a3524')      # (most tops brown, some a speckled grey green; legs of brown paint)
            for a in (-.31, .31):
                if (b_, i, h, a) != (0, 1, 0, -.31): boardon(k, a, .755, 0, 0 if (b_, i, h, a) == HIS else g.normal(0, 2.), g, 0, .48, True, (b_, i, h, a) == HIS)      # (one board gives way to a box)
                for s in (-1, 1): ck(k, a + g.normal(0, .03), s * (.55 + g.uniform(0, .07)), 180 if s > 0 else 0, g, n); n += 1
            for a in (-.31, .31): k.quad((a - .035, .757, .285), (a + .035, .757, .285), (a + .035, .87, .275), (a - .035, .87, .275), 'pl#eceae2', lm=0, two=True)      # (the number of the board on a white card that stands beside it)
    with k.at(16.35, F0, z1 - 1.82):      # (its front edge 2.15 m from the wall, 4.9 m long)
        for q in (-1.62, 0, 1.62):
            with k.at(q, 0, 0): longtable(k, 1.6, .62)
        k.quad((2.45, .07, -.33), (-2.45, .07, -.33), (-2.45, .765, -.33), (2.45, .765, -.33), 'mt#1f5a3c', lm=5); k.box(-2.45, .757, -.33, 2.45, .768, .33, 'mt#1f5a3c', lm=5, skip='y'); [k.quad(*(p if s > 0 else p[::-1]), 'mt#1f5a3c', lm=0) for s, p in ((1, ((2.45, .07, .33), (2.45, .07, -.33), (2.45, .765, -.33), (2.45, .765, .33))), (-1, ((-2.45, .07, .33), (-2.45, .07, -.33), (-2.45, .765, -.33), (-2.45, .765, .33))))]; [ck(k, -2.1 + .6 * q, .62, 180, g, 3) for q in range(8)]
        for q in (-1.2, .2, 1.3): k.box(q - .15, .768, -.12, q + .15, .785, .10, 'pl#f2f1ec', lm=0)
    with k.at(20.55, F0, z1 - 1.90, ry=180): k.box(-.30, 0, -.20, .30, 1.08, .20, 'mt#6a3a20', r=.01, lm=5, skip='y'); k.quad((-.34, 1.09, .26), (.34, 1.09, .26), (.34, 1.20, -.22), (-.34, 1.20, -.22), 'mt#7a4628', lm=0, two=True); k.tube([(.10, 1.16, .0), (.12, 1.34, .05), (.10, 1.44, .14)], .008, 'mt#1c1d1f', n=5)
    with k.at(24.45, F0, -7.05, ry=-70): k.cyl((0, 0, 0), (0, 1.42, 0), .017, 'mt#1c1d1f', n=6); [k.tube([(0, .42, 0), (.36 * math.cos(q), .01, .36 * math.sin(q))], .010, 'mt#1c1d1f', n=4, caps=False) for q in (.5, 2.6, 4.7)]; k.box(-.17, 1.40, -.15, .17, 1.94, .15, 'mt#17191b', r=.01, lm=0)      # (a loudspeaker on its stand, between the first window and the first door)
    for x, z, y, w, h in ((12.6, z1 - .75, 0, .30, .42), (12.55, z1 - .78, .42, .26, .30), (ROWS[1], BLOCKS[0] - .33, .76, .22, .30)):
        with k.at(x, F0 + y, z, ry=float(g.uniform(-12, 12))): k.box(-w, 0, -w * .72, w, h, w * .72, 'mt#ae8752', lm=5, skip='y')
def bg(which):
    """the cloth behind the judges, its words by his papers; and on one board the men as they stood when his second game of 12 November 2004 ended (his own score sheet), at the other two tournaments as they stand before the first move"""
    def f(k):
        with k.at(**face('N', HL[2], HL[3])): m = HL[2] - 16.22; pic(k, m - 3.03, F0 + .87, m + 3.03, F0 + 4.97, which, .11, 16); [k.tube([(m - 3.06, y, .10), (m + 3.06, y, .10)], .018, 'mt#8b8a84', n=5) for y in (F0 + 4.98, F0 + .87)]; [k.tube([(m + q * 3.03, F0 + 4.98, .10), (m + q * 3.02, 5.98, .06)], .006, 'mt#4c4a42', n=3, caps=False) for q in (-1, 1)]      # (6.05 m by 4.10, over the middle pair of windows, hung from the ends of two beams: both photographs of 2019 say so)
        g = np.random.default_rng(5); x, z = next(t[:2] for t in TABLES if t[2:] == HIS[:3])
        with k.at(x, F0 + .759, z - HIS[3], ry=90):      # (black, who he was, on the yard's side)
            men(k, 0, 0, 0, 0, g, .48 * .89, fen='8/8/8/p6p/P4k1K/8/7P/8' if which == 'bg11' else GAMES[4])
            if which == 'bg11':                                                      # the men taken in that game lie at either side
                for i, q_ in enumerate('PPPNNBBRRQ'): h, w = MEN[q_]; [k.cyl((-.215 + .036 * i, w, s * .262), (-.215 + .036 * i + .008, w * .9, s * (.262 + h * .9)), w * .8, 'pl#ece6d2' if s < 0 else 'pl#1d1b1a', r1=w * .45, n=5) for s in (-1, 1)]
    return f
def ck(k, x, z, ry, g, n):
    with k.at(x, 0, z, ry=ry + g.normal(0, 7)): folding(k, ('mt#5a1c22', 'mt#5a1c22', 'mt#a8602c', 'mt#5a1c22', 'mt#5a1c22', 'mt#5a1c22', 'mt#a8602c')[n % 7])
def edge(k): return None

# ── the playing field, what lies round it, and what was built beyond it ──
"""the trees (x, z, kind, height): from their crowns from the air in 2002, 2009 and 2013 and from pictures over the walls; the kinds by those pictures where one sees leaves, else guessed. Those on the walk before the fence are the lane's (data/city/drawn)"""
WEST = [(-33.9, -24.5, 'sau', 11.), (-34.2, -31.0, 'sau', 12.), (-34.2, -39.0, 'xa-cu', 13.)]; BACK = [(-27.4, 7.2), (-24.6, 6.6), (-21.9, 7.4), (-19.2, 6.8), (-16.6, 7.1), (-9.2, 7.3), (-6.4, 6.6), (-3.4, 7.0)]; FORE = [(-26.0, 6.1), (-23.2, 6.6), (-20.5, 5.9), (-17.9, 6.4), (-10.9, 6.2), (-7.8, 6.6), (-5.0, 6.0), (-2.0, 6.3)]
OLDT = WEST + [(x, -38.4 - .5 * (i % 2), 'cau', round(h * 1.08, 1)) for i, (x, h) in enumerate(BACK)] + [(x, -37.3 + .3 * (i % 2), 'cau', h) for i, (x, h) in enumerate(FORE)] + [(-28.9, -39.9, 'nhan', 6.6), (-14.9, -40.0, 'nhan', 7.0), (-0.8, -39.9, 'nhan', 6.8), (-13.0, -38.6, 'lieu', 8.0), (5.0, -39.6, 'cau', 8.5), (12.5, -39.7, 'sau', 8.6), (20.5, -39.8, 'sau', 9.0), (-31.2, -16.2, 'sau', 9.), (-30.5, -12.6, 'nhan', 5.2), (-31.2, -9.2, 'sau', 9.5), (-30.5, -6.2, 'nhan', 4.8), (-31.2, -2.8, 'xa-cu', 9.), (-30.5, .6, 'nhan', 5.4), (-31.1, 4.6, 'sau', 8.5),
 (33.5, -40.2, 'xa-cu', 13.5), (41.0, -40.3, 'sau', 12.), (49.2, -40.2, 'xa-cu', 14.), (57.0, -40.3, 'muong', 12.), (66.8, -38.6, 'xa-cu', 14.5), (73.4, -34.6, 'xa-cu', 14.), (67.4, -29.8, 'sau', 12.), (73.2, -25.2, 'xa-cu', 15.), (67.8, -20.6, 'muong', 11.), (73.0, -15.8, 'sau', 12.), (68.4, -11.4, 'bang', 9.)]
NEWT = [(x, z, q, h * (1.32 if z < -36.9 and x < 0 and q in ('cau', 'lieu') else 1.)) for x, z, q, h in OLDT if x < 62] + [(73.6, -37.6, 'xa-cu', 15.), (74.0, -29.6, 'sau', 13.), (74.0, -21.6, 'xa-cu', 15.5), (74.0, -13.8, 'sau', 12.5)]
LANET = [(x, 9.0, 'muong', h) for x, h in ((-28.0, 9.5), (-21.4, 10.), (-15.0, 9.), (-8.7, 10.5), (15.2, 9.5), (21.2, 10.), (27.4, 9.), (33.7, 10.5), (40.2, 9.5), (46.8, 10.), (53.2, 9.), (59.8, 10.), (66.4, 9.5), (72.4, 9.))]      # (on the walk before the fence: here for the tracer's shade only)
TREES = OLDT
def patch(k, pts, mat, lm=6, y=0., uv=1.):
    """a piece of ground of any outline"""
    k.extrude(pts, y - .01, y, mat, lm)
def eastwall(k, gate_, mat='vang#e2cf9c', seed=31):
    """the wall to ngõ 1 in the east; a gate of iron bars in it, seen on pictures from 2014 on"""
    with k.at(**face('W', X1 - .22, Z0)):
        L = Z1 - Z0; a, b = (-4.6 - Z0, .6 - Z0) if gate_ else (L, L); oldwall(k, a, 2.2, seed, mat)
        if gate_:
            with k.at(b): oldwall(k, L - b, 2.2, seed + 1, mat)
            for q in (a + .02, b - .02): k.box(q - .25, 0, -.42, q + .25, 2.5, .10, mat, lm=6, skip='yY'); k.box(q - .32, 2.5, -.5, q + .32, 2.62, .18, 'concrete#a99e86', lm=4)
            for s, q in ((1, a + .3), (-1, b - .3)): w = (b - a) / 2 - .32; x0, x1 = sorted((q, q + s * w)); [k.box(x0, y, -.17, x1, y + .05, -.13, IRON, lm=0) for y in (.1, 1.0, 2.1)]; [k.cyl((x0 + (x1 - x0) * i / 15, .1, -.15), (x0 + (x1 - x0) * i / 15, 2.3, -.15), .010, IRON, n=4, caps=False) for i in range(16)]
    with k.at(**face('E', X1, Z1)): poly(k, rect(0, 0, Z1 - Z0 - 5.4 if gate_ else Z1 - Z0, 2.2), [], mat, 0, lm=4) if not gate_ else (poly(k, rect(0, 0, Z1 - .6, 2.2), [], mat, 0, lm=4), poly(k, rect(Z1 + 4.6, 0, Z1 - Z0, 2.2), [], mat, 0, lm=4))
def goal(k, x, z, ry, w=3., h=2., d=1., mat='pl#e9ebe8', net_=True):
    with k.at(x, 0, z, ry=ry):
        for s in (-1, 1): k.cyl((s * w / 2, 0, 0), (s * w / 2, h, 0), .045, mat, n=7); k.tube([(s * w / 2, h, 0), (s * w / 2, h * .96, -d * .55), (s * w / 2, .03, -d)], .022, mat, n=4, caps=False); k.cyl((s * w / 2, .03, 0), (s * w / 2, .03, -d), .022, mat, n=4, caps=False)
        k.cyl((-w / 2 - .045, h, 0), (w / 2 + .045, h, 0), .045, mat, n=7); k.cyl((-w / 2, .03, -d), (w / 2, .03, -d), .022, mat, n=4, caps=False)
        if net_: a, b, c = (h, 0), (h * .96, -d * .55), (.03, -d); [k.quad((-w / 2, q[0], q[1]), (w / 2, q[0], q[1]), (w / 2, p[0], p[1]), (-w / 2, p[0], p[1]), 'luoit', lm=0) for p, q in ((a, b), (b, c))]; [k.add([(s * w / 2, h, 0), (s * w / 2, h * .96, -d * .55), (s * w / 2, .03, -d), (s * w / 2, .03, 0)], [(s, 0, 0)] * 4, [(0, h), (.5, h), (1, 0), (0, 0)], [[0, 1, 2], [0, 2, 3]] if s < 0 else [[0, 2, 1], [0, 3, 2]], 'luoit', None, 0) for s in (-1, 1)]
def dat_(k):
    """the field he knew: red earth from the terrace to the trees in the east, trodden bare, grass at its rims only"""
    patch(k, [(31.4, Z0 + .3), (64.8, Z0 + .3), (65.4, -10.6), (72.6, -7.2), (73.6, 7.9), (31.4, 7.9)], 'datdo', 7); patch(k, [(64.8, Z0 + .3), (X1, Z0 + .3), (X1, 8.0), (73.6, 7.9), (72.6, -7.2), (65.4, -10.6)], 'dat', 5); patch(k, [(X0, Z1 - .2), (X0, Z1), (X1, Z1), (X1, 7.9), (31.4, 7.9), (31.4, Z1 - .2)], 'san', 3) if 0 else None
    k.box(31.25, 0, -37.6, 31.40, .10, 3.2, 'concrete#b9ae97', lm=5, skip='y'); goal(k, 47., -36.8, 0, 3., 2., 1., 'pl#d9d8cc', True); goal(k, 47., 4.6, 180, 3., 2., 1., 'pl#d9d8cc', True); eastwall(k, False); g = np.random.default_rng(6)
    for _ in range(620):                                                          # thin tufts along the edges
        e = g.integers(3); x, z = (g.uniform(33, 64), Z0 + .5 + abs(g.normal(0, .5))) if e == 0 else (g.uniform(33, 72), 7.7 - abs(g.normal(0, .5))) if e == 1 else (65.1 + g.normal(0, .5), g.uniform(-40, -11)); h = g.uniform(.08, .22); a = g.uniform(0, 3.1); d = np.array([math.cos(a), 0, math.sin(a)]) * g.uniform(.05, .12); k.add([(x - d[0], 0, z - d[2]), (x + d[0], 0, z + d[2]), (x + d[0] * 1.5 + g.normal(0, .03), h, z + d[2] * 1.5), (x - d[0] * 1.5, h * g.uniform(.6, 1), z - d[2] * 1.5)], [(0, 1, 0)] * 4, np.zeros((4, 2)), [[0, 1, 2], [0, 2, 3]], 'blade#8f9a5a', None, 0)
FC, FR = (46.9, -17.3), (14.6, 19.6)                                               # (the turf's middle, and half of what its lines enclose)
def line(k, x0, z0, x1, z1, w=.10, y=.012):
    d = np.array([x1 - x0, z1 - z0]); d = d / np.hypot(*d); n = np.array([-d[1], d[0]]) * w / 2; p = [(x0 + n[0], y, z0 + n[1]), (x1 + n[0], y, z1 + n[1]), (x1 - n[0], y, z1 - n[1]), (x0 - n[0], y, z0 - n[1])]; k.quad(*(p if np.cross(np.array(p[1]) - p[0], np.array(p[3]) - p[0])[1] > 0 else p[::-1]), 'pl#e9ece6', lm=0)
def arc(k, cx, cz, r, a0, a1, n=26, w=.10):
    A = np.radians(np.linspace(a0, a1, n + 1)); [line(k, cx + r * math.cos(p), cz + r * math.sin(p), cx + r * math.cos(q), cz + r * math.sin(q), w) for p, q in zip(A[:-1], A[1:])]
def netpost(k, x, z, h=6.): k.cyl((x, 0, z), (x, h * .62, z), .055, 'mt#c9ccca', n=7, caps=False); k.cyl((x, h * .62, z), (x, h, z), .040, 'mt#c9ccca', n=6); k.cyl((x, 0, z), (x, .3, z), .10, 'concrete#a9a498', n=8, lm=0)
def co_(k):
    """the turf of the autumn of 2013, its lines, small goals, the nets round it on tall posts, lamps, the paved strip before the house beyond; and over the fence to the lane frames of wire"""
    x0, x1, z0, z1 = 32.2, 62.0, -39.4, 4.6; k.quad((x0, .008, z1), (x1, .008, z1), (x1, .008, z0), (x0, .008, z0), 'co', [(x0, -z1), (x1, -z1), (x1, -z0), (x0, -z0)], 6); k.quad((31.4, 0, 8.05), (X1, 0, 8.05), (X1, 0, Z0), (31.4, 0, Z0), 'san', [(31.4, -8.05), (X1, -8.05), (X1, -Z0), (31.4, -Z0)], 5)
    (cx, cz), (a, b) = FC, FR; [line(k, *q) for q in ((cx - a, cz - b, cx + a, cz - b), (cx - a, cz + b, cx + a, cz + b), (cx - a, cz - b, cx - a, cz + b), (cx + a, cz - b, cx + a, cz + b), (cx - a, cz, cx + a, cz))]; arc(k, cx, cz, 3.4, 0, 360, 40); arc(k, cx, cz - b, 6., 0, 180); arc(k, cx, cz + b, 6., 180, 360); arc(k, cx, cz, .10, 0, 360, 8, .2)
    goal(k, cx, cz - b, 0); goal(k, cx, cz + b, 180); P_ = [(x0 - .25, z) for z in np.linspace(z0, z1, 9)] + [(x1 + .25, z) for z in np.linspace(z0, z1, 9)] + [(x, z0 - .3) for x in np.linspace(x0, x1, 7)[1:-1]] + [(x, z1 + .3) for x in np.linspace(x0, x1, 7)[1:-1]]; [netpost(k, *p) for p in P_]
    for (ax, az), (bx, bz) in (((x0 - .25, z0), (x0 - .25, z1)), ((x1 + .25, z1), (x1 + .25, z0)), ((x1 + .25, z0 - .3), (x0 - .25, z0 - .3)), ((x0 - .25, z1 + .3), (x1 + .25, z1 + .3))):
        L = math.hypot(bx - ax, bz - az); n = 8
        for i in range(n): p, q = (ax + (bx - ax) * i / n, az + (bz - az) * i / n), (ax + (bx - ax) * (i + 1) / n, az + (bz - az) * (i + 1) / n); s = L * i / n; e = L / n; k.quad((p[0], .05, p[1]), (q[0], .05, q[1]), (q[0], 5.9, q[1]), (p[0], 5.9, p[1]), 'luoi', [(s, 0), (s + e, 0), (s + e, 5.85), (s, 5.85)], 0)
        k.cyl((ax, 5.92, az), (bx, 5.92, bz), .006, 'mt#2a2f2a', n=3, caps=False)
    for x, z, ry in ((x0 - .5, -34.6, 90), (x0 - .5, -.8, 90), (x1 + .5, -34.6, -90), (x1 + .5, -.8, -90)):
        with k.at(x, 0, z, ry=ry): k.cyl((0, 0, 0), (0, 9.5, 0), .08, 'mt#b9bdba', r1=.05, n=8); k.box(-.7, 9.3, -.04, .7, 9.38, .04, 'mt#b9bdba', lm=0); [k.box(q - .2, 9.05, .02, q + .2, 9.40, .14, 'mt#3a3d3c', lm=0) for q in (-.45, .45)]; [k.quad((q - .17, 9.08, .145), (q + .17, 9.08, .145), (q + .17, 9.37, .145), (q - .17, 9.37, .145), 'halo', lm=0) for q in (-.45, .45)]; k.lamp('pha', 0, (0, 9.2, .6), r=.2)
    eastwall(k, True, 'vang#efe2ba'); z = 7.86                                       # frames of wire on the fence
    for a_, b_ in ((X0 + .1, -6.35), (KX[1] + .1, X1 - .1)):
        n = round((b_ - a_) / 2.55); s = (b_ - a_) / n
        for i in range(n):
            p, q = a_ + s * i + .06, a_ + s * (i + 1) - .06; [k.box(u, 2.62, z - .02, u + .04, 4.45, z + .02, 'mt#1f3a30', lm=0) for u in (p, q - .04)]; [k.box(p, y, z - .02, q, y + .04, z + .02, 'mt#1f3a30', lm=0) for y in (2.62, 3.5, 4.41)]; k.quad((p, 2.64, z), (q, 2.64, z), (q, 4.43, z), (p, 4.43, z), 'luoi', [(p * 2, 0), (q * 2, 0), (q * 2, 3.6), (p * 2, 3.6)], 0)
BX, BZ = (63.6, 71.6), (-36.0, -11.0)
def nhab(k):
    """the house of two storeys beyond the field, under roof in the picture of February 2010: seven bays, its upper half white, its lower yellow, barred windows, a hipped roof of blue-green sheets"""
    x0, x1 = BX; z0, z1 = BZ; L, D = z1 - z0, x1 - x0; h1, h2 = 3.45, 6.9; s = L / 7; up, lo = 'trang#f0efe9', 'vang#f2d488'
    k.box(x0 - 1.5, 0, z0 - .3, x0, .06, z1 + .4, 'san', lm=5, skip='y')
    for side, x, z, W_ in (('W', x0, z0, L), ('E', x1, z1, L), ('S', x0, z1, D), ('N', x1, z0, D)):
        with k.at(**face(side, x, z)):
            n = 7 if W_ > 10 else 2; q = W_ / n; big = side == 'W'; H1 = [rect(q * i + q / 2 - (1.15 if big and i in (0, 6) else 1.05), 1.15, q * i + q / 2 + (1.15 if big and i in (0, 6) else 1.05), 2.75) for i in range(n)]; H2 = [[(a, y + h1 + .02) for a, y in h] for h in H1]; poly(k, rect(0, 0, W_, h1), H1, lo, 0, lm=8); poly(k, rect(0, h1, W_, h2), H2, up, 0, lm=8); k.box(0, h1 - .06, 0, W_, h1 + .06, .05, up, lm=0)
            for j, h in enumerate(H1 + H2):
                reveal(k, h, 0, -.16, lo if j < n else up, 0); a, b, c, d = h[0][0], h[0][1], h[1][0], h[2][1]; open_ = big and j % n in (0, 6); k.quad((a, b, -.6 if open_ else -.14), (c, b, -.6 if open_ else -.14), (c, d, -.6 if open_ else -.14), (a, d, -.6 if open_ else -.14), DARK if open_ else 'gl#35443f', lm=0)
                if not open_: frame(k, a, b, c, d, .05, .05, ALU, -.08); bars(k, [a + (c - a) / 4 * t for t in (1, 2, 3)], b, d, -.08, .045, .05)
                [k.box(a, b + (d - b) * t, -.035, c, b + (d - b) * t + .014, -.02, 'mt#8d8f88', lm=0, skip='xX') for t in np.linspace(.04, .96, 9)]; [k.box(a + (c - a) * t - .007, b, -.03, a + (c - a) * t + .007, d, -.016, 'mt#8d8f88', lm=0, skip='yY') for t in (.0, .33, .67, 1.)]
                for t in (-.5, 0, .5): m = (a + c) / 2 + t; pic(k, m - .10, b - .42, m + .10, b - .22, 'xvent', .012, 0); k.quad((m - .09, b - .41, .004), (m + .09, b - .41, .004), (m + .09, b - .23, .004), (m - .09, b - .23, .004), DARK, lm=0)
                if j >= n: run(k, a - .1, a + .3, b - .9, b, .008); run(k, c - .35, c + .05, b - .8, b, .008)
            foot(k, 0, W_, .012, .6, 0, ord(side)); [k.cyl((u, .1, .06), (u, h2, .06), .05, 'pl#dcdad0', n=6, caps=False) for u in ((q * 1 + .05, q * 5 - .05) if W_ > 10 else ())]
    o = .65; k.box(x0 - o, h2, z0 - o, x1 + o, h2 + .55, z1 + o, up, lm=6, skip=''); a, b, c, d = x0 - o + .1, z0 - o + .1, x1 + o - .1, z1 + o - .1; m = (c - a) / 2; y = h2 + .5; r = 1.55; A, B, C, E_ = (a, y, d), (c, y, d), (c, y, b), (a, y, b); U, V = ((a + c) / 2, y + r, d - m), ((a + c) / 2, y + r, b + m)
    k.add([A, B, U], [nrm(np.cross(np.array(B) - A, np.array(U) - A))] * 3, [(A[0], 0), (B[0], 0), (U[0], 4)], [[0, 1, 2]], 'maib', None, 0); k.quad(B, C, V, U, 'maib', lm=4); k.add([C, E_, V], [nrm(np.cross(np.array(E_) - C, np.array(V) - C))] * 3, [(C[0], 0), (E_[0], 0), (V[0], 4)], [[0, 1, 2]], 'maib', None, 0); k.quad(E_, A, U, V, 'maib', lm=4)
def sau(k):
    """what came later (the day of either is guessed): four outside parts of air conditioners on the platform by the glass and on the yellow wall (seen in 2014), and along the fence a roof for motorbikes, on one row of posts, its front edge the higher (from the air on 3 November 2013, from the yard in September 2015)"""
    for x, z, ry, y in ((-3.25, -14.45, 0, 5.86), (-2.15, -14.95, 14, 6.22), (-1.05, -16.55, 24, 6.42)):
        with k.at(x, y, z, ry=ry): aircon(k)
    with k.at(-.36, 3.86, -6.2, ry=-90): aircon(k)
    x1, n, s = -6.75, 7, 2.55; x0 = x1 - n * s; zb, zf, yb, yf = 7.12, 4.62, 2.10, 2.72; Y = lambda z: yb + (yf - yb) * (zb - z) / (zb - zf); D = 'mt#262b2d'; T_ = 'tin#b4b7b4'
    k.quad((x0 - .25, Y(zb), zb), (x1 + .25, Y(zb), zb), (x1 + .25, Y(zf), zf), (x0 - .25, Y(zf), zf), T_, [(x0, 0), (x1, 0), (x1, 2.6), (x0, 2.6)], 6); k.quad((x0 - .25, Y(zf) - .012, zf), (x1 + .25, Y(zf) - .012, zf), (x1 + .25, Y(zb) - .012, zb), (x0 - .25, Y(zb) - .012, zb), T_, [(x0, 2.6), (x1, 2.6), (x1, 0), (x0, 0)], 6)
    for i in range(n + 1):
        x = x0 + s * i; k.box(x - .04, 0, 6.86, x + .04, Y(6.9) - .08, 6.94, D, lm=0, skip='yY'); k.box(x - .10, 0, 6.80, x + .10, .16, 7.0, 'concrete#a9a498', lm=0, skip='y')
        for (z_a, y_a), (z_b, y_b), w in (((7.1, Y(7.1) - .09), (4.66, Y(4.66) - .09), .035), ((6.9, 1.42), (5.75, Y(5.75) - .11), .025)): p = [(x - w, y_a - w, z_a), (x + w, y_a - w, z_a), (x + w, y_b - w, z_b), (x - w, y_b - w, z_b)]; q = [(a, y + 2 * w, z) for a, y, z in p]; k.quad(p[3], p[2], p[1], p[0], D, lm=0, two=True); k.quad(p[0], p[3], q[3], q[0], D, lm=0, two=True); k.quad(p[2], p[1], q[1], q[2], D, lm=0, two=True)
    for z in (4.68, 5.5, 6.3, 7.06): k.box(x0 - .22, Y(z) - .07, z - .025, x1 + .22, Y(z) - .02, z + .025, D, lm=0)
    k.quad((x0 - .1, 1.72, zb + .06), (x0 + 3 * s, 1.72, zb + .06), (x0 + 3 * s, 2.08, zb + .04), (x0 - .1, 2.08, zb + .04), 'mt#2e55a8', lm=0, two=True)
def aircon(k):
    k.box(-.385, 0, -.14, .385, .54, .14, 'pl#d9dad4', lm=14)
    with k.at(-.10, .27, .142, rx=90): k.lathe([(.225, 0), (.225, .012), (.205, .014)], 'pl#a9aba6', 18); k.disc(.205, .010, 'pl#4a4d4c', 18); [k.lathe([(r, .013), (r + .006, .016), (r + .012, .013)], 'pl#a9aba6', 16) for r in (.06, .10, .14, .18)]; k.disc(.045, .018, 'pl#c9cbc6', 12)
    [k.box(s * .30 - .02, -.04, -.3, s * .30 + .02, 0, .16, 'mt#6f6d62', lm=0) for s in (-1, 1)]
