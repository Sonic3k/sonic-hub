"""python3 heights.py [out.bin] : how high the ground of the city lies, every two metres → ../../../world/city/relief.bin (what is in it: pack, at the end; who reads it: engine/city/heights.js)
Streets as they were levelled (../heights/streets.json; the README there says how), lakes level, plots of buildings with a ground of their own level, dykes with their flanks, lanes that climb no steeper than a lane does, and between all of them as smooth a ground as goes through.
Kim Mã's two roads with the wall between them are relief.py's: laid in here as high as the upper one runs. Heights are metres over the ground before his home, which is 0; in streets.json metres over Kim Mã's upper road at Vạn Bảo, 1.2 lower.
Run again after any change to streets.json, to the lines of Kim Mã and Giảng Võ (../drawn), to a building's ring, or when the squares are packed anew. Half a minute."""
import sys, os, json, gzip, struct, heapq, subprocess, tempfile, numpy as np, cv2; from numba import njit, prange; from scipy.ndimage import distance_transform_edt, gaussian_filter1d; from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../../world/city/relief.bin'; TMP = tempfile.mkdtemp(); run = lambda *a: subprocess.run([str(q) for q in a], check=True, stdout=subprocess.DEVNULL)
X0, Z0, X1, Z1, ST = -1800, -3200, 5432, 2200, 2.; W, H = int((X1 - X0) / ST) + 1, int((Z1 - Z0) / ST) + 1; HOME_AT = 1.2                                              # (the box it reaches over; his home's ground over Kim Mã's upper road)
CITY = {}
for v in (run('node', HERE + '/squares.mjs', X0, Z0 - 200, X1 + 400, Z1 + 200, TMP + '/sq.json'), json.load(open(TMP + '/sq.json')))[1].items(): CITY[v[0]] = v[1]
run('node', HERE + '/plots.mjs', TMP + '/plots.json'); RING = {r['id']: np.array(r['ring'], float).reshape(-1, 2) for r in json.load(open(TMP + '/plots.json'))}
MIDDLES = json.load(open(HERE + '/../drawn/middles.json'))
class Mid:
    """a street's measured middle: (metres along it, metres to its right, how far off) of points"""
    def __init__(o, name):
        P = np.array(MIDDLES[name], float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.arange(0, d[-1], .5); o.P = np.stack([np.interp(s, d, P[:, i]) for i in (0, 1)], 1); k = 12; a, b = np.maximum(0, np.arange(len(s)) - k), np.minimum(len(s) - 1, np.arange(len(s)) + k); T = o.P[b] - o.P[a]; o.T = T / np.hypot(*T.T)[:, None]; o.s = s; o.tree = cKDTree(o.P)
    def of(o, X): q, i = o.tree.query(X); v = X - o.P[i]; return o.s[i] + (v * o.T[i]).sum(1), v[:, 1] * o.T[i][:, 0] - v[:, 0] * o.T[i][:, 1], q

# ── a smooth ground through what is fixed: coarse first, then finer ──
@njit(parallel=True, fastmath=True)
def relax(u, fix, n, om):
    h, w = u.shape
    for it in range(n):
        for c in (0, 1):
            for j in prange(1, h - 1):
                for i in range(1 + (j + c) % 2, w - 1, 2):
                    if not fix[j, i]: u[j, i] += om * ((u[j - 1, i] + u[j + 1, i] + u[j, i - 1] + u[j, i + 1]) * .25 - u[j, i])
def solve(v, fix, n=300):
    P = [(np.nan_to_num(v).astype(np.float32), fix)]
    while min(P[-1][0].shape) > 40:
        a, f = P[-1]; hh, ww = (a.shape[0] + 1) // 2, (a.shape[1] + 1) // 2; s, c = np.zeros((hh, ww), np.float32), np.zeros((hh, ww), np.float32)
        for dj in (0, 1):
            for di in (0, 1): q = np.where(f, a, 0)[dj::2, di::2]; m = f[dj::2, di::2]; s[:q.shape[0], :q.shape[1]] += q; c[:q.shape[0], :q.shape[1]] += m
        P.append((np.where(c > 0, s / np.maximum(c, 1), 0).astype(np.float32), c > 0))
    u = None
    for a, f in P[::-1]:
        if u is None: u = np.where(f, a, a[f].mean() if f.any() else 0).astype(np.float32)
        else: u = np.where(f, a, cv2.resize(u, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)[:a.shape[0], :a.shape[1]].astype(np.float32))
        for k, om in ((n, 1.85), (n // 2, 1.2)): u[0], u[-1], u[:, 0], u[:, -1] = u[1], u[-2], u[:, 1], u[:, -2]; relax(u, f, k, om)
    return u
@njit
def gentle(u, on, hold, dyke, most, n):
    """where the asphalt of two streets meets, as on a wide crossing, no step is left between them: neighbours on it differ by `most` at the most, but where a street runs along the foot of a dyke"""
    h, w = u.shape
    for it in range(n):
        for j in range(h - 1):
            for i in range(w - 1):
                if not on[j, i]: continue
                for a, b in ((j, i + 1), (j + 1, i)):
                    if not on[a, b]: continue
                    d = u[a, b] - u[j, i]
                    if abs(d) <= most or (dyke[j, i] != dyke[a, b] and abs(d) > .8): continue
                    c = (abs(d) - most) * (1 if d > 0 else -1); p, q = (0. if hold[j, i] else 1.), (0. if hold[a, b] else 1.)
                    if p + q: u[j, i] += c * p / (p + q); u[a, b] -= c * q / (p + q)
@njit
def soft(u, hold, most, n):
    """the small bends taken out of it, those of less than `most`: no eye sees them, and each costs the page triangles"""
    h, w = u.shape
    for it in range(n):
        v = u.copy()
        for j in range(1, h - 1):
            for i in range(1, w - 1):
                if hold[j, i]: continue
                d = (v[j - 1, i] + v[j + 1, i] + v[j, i - 1] + v[j, i + 1]) * .25 - v[j, i]
                if abs(d) < most: u[j, i] += .6 * d
@njit
def even(u, on, hold, n):
    """what a street's height is carried over to (the rest of its asphalt, its walks, a divider) lies as smooth as goes from kerb to kerb and level out from one kerb alone; over a step of more than sixty centimetres nothing is carried"""
    h, w = u.shape; J, I = np.nonzero(on & ~hold)
    for it in range(n):
        for k in range(len(J)):
            j, i = J[k], I[k]; s, c = 0., 0
            for a, b in ((j - 1, i), (j + 1, i), (j, i - 1), (j, i + 1)):
                if 0 <= a < h and 0 <= b < w and on[a, b] and abs(u[a, b] - u[j, i]) < .6: s += u[a, b]; c += 1
            if c: u[j, i] = s / c
cell = lambda P: np.clip(((np.asarray(P, float) - (X0, Z0)) / ST).round().astype(int), 0, [W - 1, H - 1])
def poly(ring): im = np.zeros((H, W), np.uint8); cv2.fillPoly(im, [np.round((np.asarray(ring, float).reshape(-1, 2) - (X0, Z0)) / ST * 16).astype(np.int32)], 1, shift=4); return im > 0
grown = lambda m, k: cv2.dilate(m.astype(np.uint8), np.ones((k, k), np.uint8)) > 0
def paint(P, S, y, r, only=None):
    """the heights y of the points P, joined two by two (S), on the net as far as r from each piece: a spot takes the piece whose middle is nearest → heights (nan: none near), how far that middle is, how wide that piece"""
    v, d, k = np.full((H, W), np.nan, np.float32), np.full((H, W), 1e9, np.float32), np.zeros((H, W), np.float32)
    for (a, b), R in zip(S, np.broadcast_to(r, len(S))):
        p, q = P[a], P[b]; i0, i1 = int(max(0, (min(p[0], q[0]) - R - X0) // ST)), int(min(W - 1, (max(p[0], q[0]) + R - X0) // ST + 1)); j0, j1 = int(max(0, (min(p[1], q[1]) - R - Z0) // ST)), int(min(H - 1, (max(p[1], q[1]) + R - Z0) // ST + 1))
        if i1 <= i0 or j1 <= j0: continue
        gx, gz = np.meshgrid(X0 + ST * np.arange(i0, i1 + 1), Z0 + ST * np.arange(j0, j1 + 1)); u = q - p; f = np.clip(((gx - p[0]) * u[0] + (gz - p[1]) * u[1]) / ((u ** 2).sum() + 1e-9), 0, 1); e = np.hypot(gx - p[0] - f * u[0], gz - p[1] - f * u[1]); s = np.s_[j0:j1 + 1, i0:i1 + 1]; m = (e <= R) & (e < d[s]); d[s][m] = e[m]; v[s][m] = (y[a] * (1 - f) + y[b] * f)[m]; k[s][m] = R
    return v, d, k

# ── the streets ──
F_ = json.load(open(HERE + '/../heights/streets.json')); P, S, NM, HW, DYKE, key = [], [], [], [], [], {}
for n, w, dy, l in F_['runs']:
    q = np.array(l, float).reshape(-1, 3); k = []
    for x, z, y in q.tolist():
        if (x, z, y) not in key: key[(x, z, y)] = len(P); P.append((x, z, y))
        k.append(key[(x, z, y)])
    S += list(zip(k, k[1:])); NM += [F_['names'][n]] * (len(k) - 1); HW += [w] * (len(k) - 1); DYKE += [bool(dy)] * (len(k) - 1)
P = np.array(P); y = P[:, 2] - HOME_AT; P = P[:, :2]; S, NM, HW, DYKE = np.array(S), np.array(NM), np.array(HW), np.array(DYKE)
# his home's own ground, its piece of Vạn Bảo (places/ha-noi/streets.js: HOLD) and the plot beside it are of one level: the streets that run into it come up to that in fifty metres
HOME = np.zeros((H, W), bool)
for a, b, c, d in ((-14, -62, 40, 46), (-62, -58, 17, 62)): HOME[int(np.ceil((b - Z0) / ST)):int((d - Z0) // ST) + 1, int(np.ceil((a - X0) / ST)):int((c - X0) // ST) + 1] = True
HOME |= grown(poly(RING['ngo-34']), 3); c_ = cell(P)
def level(where, a, y):
    """the streets in there lie at a, all of them, and those that run into it come up (or down) to that in fifty metres"""
    far = (distance_transform_edt(~where) * ST)[c_[:, 1], c_[:, 0]]; in_ = far < .5; dn, jn = cKDTree(P[in_]).query(P); jn = np.flatnonzero(in_)[jn]; return np.where(in_, a, np.where((far < 50) & (dn < 62), y - (y[jn] - a) * np.clip(1 - far / 50, 0, 1) ** 1.4, y))
y = level(HOME, 0., y)
# the quarters that were laid out by hand (places/ha-noi/khu): made for the flat, so each lies on one level. Lê Duẩn lies at -1.85 before the station, at -2.10 by the park; both quarters take the middle of it: they meet at Khâm Thiên, one track runs through both, and at two levels its rails stood a foot over the street there
FLAT = []
for i, a in (('ga', -1.97), ('thong-nhat', -1.97)): q = grown(np.any([poly(r) for r in json.load(open(HERE + '/../../../world/khu/' + i + '.json'))['rings']], axis=0), 7); y = level(q, a, y); FLAT.append((i, q, a))
flat = np.any([q for _, q, _ in FLAT], axis=0)
road, rd, rk = paint(P, S[~DYKE], y, HW[~DYKE] + 2.5); drive = rd <= rk - 1.6                       # (drive: the roadways themselves with their kerbs; no lake reaches in there, however roughly its shore is drawn)

# (all ways but bridges, cut into pieces of four metres)
Q, SG, LW = [], [], []
for w in CITY['ways']:
    if w['kind'] > 7: continue
    p = np.array(w['line'], float); l = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    if l[-1] < .5: continue
    n = max(1, int(round(l[-1] / 4))); t = np.linspace(0, l[-1], n + 1); a = len(Q); Q += list(np.stack([np.interp(t, l, p[:, i]) for i in (0, 1)], 1)); SG += [(a + i, a + i + 1) for i in range(n)]; LW += [w['w']] * n
Q, SG, LW = np.array(Q), np.array(SG), np.array(LW); ways = ~np.isnan(paint(Q, SG, np.zeros(len(Q)), LW + .9)[0]); drive |= ways
# what the finished page lays there (asphalt.mjs)
run('node', HERE + '/asphalt.mjs', X0, Z0, W, H, int(ST), TMP + '/laid.bin'); laid = np.fromfile(TMP + '/laid.bin', np.uint8).reshape(H, W); k = k_ = int(200 / ST); r, c = np.arange(int(-Z0 / ST) % k or k, H - 1, k), np.arange(int(-X0 / ST) % k or k, W - 1, k)      # (a square's rim is what both sides of it are)
rim = lambda a, b: np.where((a > 0) & (b > 0), np.where((a == 4) | (b == 4), np.minimum(a, b), np.maximum(a, b)), 0); laid[r] = rim(laid[r - 1], laid[r + 1]); laid[:, c] = rim(laid[:, c - 1], laid[:, c + 1])
drive |= (laid == 1) | (laid == 2); kerb = grown((laid == 1) | (laid == 2), 3)

# ── lakes: each at the level of the lowest of what runs round it ──
s_ = 4.; im = np.zeros((int((Z1 + 200 - Z0 + 200) / s_), int((X1 + 400 - X0) / s_)), np.uint8)
for g in CITY['ground']:
    if g['ty'] == 4: cv2.fillPoly(im, [np.round((np.array(r) - (X0, Z0 - 200)) / s_ * 16).astype(np.int32) for r in g['rings']], 255, shift=4)
lab = cv2.connectedComponents(cv2.morphologyEx(im, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)))[1]; lab = np.repeat(np.repeat(lab, 2, 0), 2, 1)[int(200 / ST):int(200 / ST) + H, :W]; fix = ~np.isnan(road); low0 = solve(road, fix, 200); LEV = {}
q = distance_transform_edt(lab == 0, return_indices=True)[1]; lab = np.where((laid == 4) & ~flat, lab[q[0], q[1]], 0)      # (which water is one lake is seen on the wide net; its shore is the page's own)
gz_ = (Z0 + ST * np.arange(H))[:, None]; lab[(lab > 0) & (gz_ < np.interp(X0 + ST * np.arange(W), (2300, 2700, 3500, 4000, 4450, 5000, 5432), (-2600, -2420, -2050, -1650, -1350, -800, -400)))] = lab[tuple(cell([(3700, -2500)])[0][::-1])] or lab.max() + 1      # (the Red River: its arms and what the bridges' shadows cut off are one water)
named = {k: int(lab[tuple(cell([p])[0][::-1])]) for k, p in {'Hồ Tây': (-922, -2246), 'Trúc Bạch': (1362, -2146), 'Thủ Lệ': (-742, 858), 'Hồ Gươm': (3538, -1134), 'Sông Hồng': (3700, -2500)}.items()}; assert all(named.values()), named
for i in np.unique(lab)[1:]:
    m = lab == i
    if m.sum() * ST * ST < 700: continue
    ys, xs = np.nonzero(m); b = np.s_[max(0, ys.min() - 14):ys.max() + 15, max(0, xs.min() - 14):xs.max() + 15]
    if distance_transform_edt(m[b]).max() * ST < 9: lab[m] = 0; continue                                # (a canal of the town falls with the lanes along it)
    rim = grown(m[b], 25) & ~m[b]; r = road[b][rim]; r = r[~np.isnan(r)]; LEV[int(i)] = float(np.percentile(r, 12)) if len(r) > 30 else float(np.percentile(low0[b][rim], 8))
for k, lev in (('Hồ Tây', -2.0 - HOME_AT), ('Trúc Bạch', -1.5 - HOME_AT), ('Thủ Lệ', -2.1), ('Hồ Gươm', -.8), ('Sông Hồng', -5.5)): LEV[named[k]] = lev                                              # (their walks stand half a metre to a metre over the water)
v, fixed = road.copy(), fix.copy()
for i, a in LEV.items(): m = lab == i; m = ((grown(m, 5 if i == named['Hồ Gươm'] else 3) & ~fix & ~kerb) | m) & ~drive; v[m] = a; fixed |= m

# ── plots: level, as high as the streets before them, and level a step beyond their walls (or a wall's foot would hang over what falls away behind it) ──
v[HOME] = 0; fixed[HOME] = True; road[HOME] = np.where(np.isnan(road[HOME]), road[HOME], 0.); PLOTS = []
for i in ('lotte-dat', 'truong-phan-dinh-phung', 'cua-bac', 'nha-tho-cua-bac', 'thap-nuoc-hang-dau', 'den-quan-thanh', 'dai-liet-si-bac-son', 'nha-quoc-hoi', 'anh-ngu-kim-ma', 'su-quan-bo-hoang', 'van-mieu', 'ho-van', 'daeha', 'truong-nguyen-ba-ngoc', 'truong-thong-nhat', 'truong-10-10', 'ngo-34'):
    q = poly(RING[i]); q |= grown(q, 3) & (lab == 0); c = road[grown(q, 13) & ~q]; c = c[~np.isnan(c)]; PLOTS.append((q, 0. if i == 'ngo-34' else float(np.median(c)) if len(c) > 12 else float(np.median(low0[q]))))
rz, rx = np.nonzero(~np.isnan(road)); near = cKDTree(np.stack([X0 + ST * rx, Z0 + ST * rz], 1))      # (round Hồ Gươm the houses stand close together on streets that fall toward the lake: each as high as the street is before its middle)
for i in ('nha-tho-lon', 'hoa-phong', 'ca-map', 'long-van', 'so-2', 'dau-luong-van-can', 'bao-viet', 'bao-nhan-dan', 'vua-le', 'van-hoa-viet', 'ha-noi-moi', 'day-18-32', 'khach-san-hang-trong', 'day-34-42', 'so-2-trang-thi', 'thuy-ta', 'mua-roi', 'cam-tu', 'ba-kieu', 'uy-ban', 'ly-thai-to', 'buu-dien', 'trang-tien-plaza', 'rap-cong-nhan', 'sach-trang-tien', 'nha-hat-lon', 'cung-thieu-nhi', 'kem-trang-tien', 'nha-ba-ngoai'):
    q = poly(RING[i]); d, k = near.query(RING[i].mean(0), 24); PLOTS.append((q | (grown(q, 3) & (lab == 0)), float(np.median(road[rz[k], rx[k]]))))
PLOTS.append((poly([-62, -58, 17, -58, 17, 62, -62, 62]), 0.)); PLOTS += [(q, a) for _, q, a in FLAT]
# the way to the temple of Ngọc Sơn, from the gate by the street over the bridge to the island, was built in one piece, and so was the square before Lý Thái Tổ's statue
PLOTS += [(poly([3551, -1372, 3551, -1349, 3530, -1337, 3505, -1334, 3472, -1318, 3476, -1296, 3464, -1276, 3440, -1278, 3422, -1296, 3424, -1316, 3440, -1328, 3458, -1328, 3503, -1348, 3516, -1366]), .2), (poly([3727, -1060, 3752, -1112, 3816, -1112, 3851, -1114, 3851, -1094, 3822, -1076, 3812, -1050, 3752, -1050]), -.3)]
road[flat & ~np.isnan(road)] = np.sum([np.where(q, a, 0) for _, q, a in FLAT], axis=0)[flat & ~np.isnan(road)]; low, lf = v.copy(), fixed.copy()
for q, a in PLOTS: f = q & np.isnan(road); low[f] = a; lf |= f
low = solve(low, lf, 240)

# ── dykes: from the edge of the street on their top the ground runs down one in five to what lies beside it ──
EDGE = np.where(NM == 'Phố Giảng Võ', .2, np.where(NM == 'Đường La Thành', 4.4, 2.5))              # (as wide as the street with its walks; of Giảng Võ only the roadways: its lawn slopes)
half = np.where(NM == 'Phố Giảng Võ', 5., HW) ; dk = np.flatnonzero(DYKE); crest, dc, _ = paint(P, S[dk], y, 78.); wide = np.zeros((H, W), np.float32); own, d_, rr = paint(P, S[dk], y, half[dk] + EDGE[dk])
own[drive & (np.abs(own - road) > .8) & np.isnan(paint(P, S[dk], y, HW[dk] + .9)[0])] = np.nan      # (the edge of a dyke's top does not reach into the roadway of a street that runs under it)
near_, ni = cKDTree((P[S[dk][:, 0]] + P[S[dk][:, 1]]) / 2).query(np.stack(np.meshgrid(X0 + ST * np.arange(W), Z0 + ST * np.arange(H)), -1).reshape(-1, 2), distance_upper_bound=90.); ok = np.isfinite(near_); wide.ravel()[ok] = np.where(NM[dk] == 'Phố Giảng Võ', 14., half[dk] + EDGE[dk])[ni[ok]]      # (Giảng Võ's flanks begin behind its walks, as far off as its fronts)
e = dc - wide; drop = crest - low; fall = np.clip(5. * np.abs(drop), 5, 38); some = (dc < 1e8) & np.isnan(road) & (np.abs(drop) > .5); band = some & (e > fall) & (e < fall + 9); g_, f_ = low.copy(), lf.copy(); f_[some & (e <= fall) & (e > 0)] = False; f_[(lab > 0) & ~drive] = True; g_[band] = low[band]; f_ |= band
# Giảng Võ: its walks lie level with the roadway they go along, as far as the fronts; between the two roadways the lawn runs from the one's height down to the other's, and nothing else is fixed there. Where a side street comes out it climbs through the walk
gv = Mid('giang-vo'); T = [l.split() for l in open(HERE + '/../drawn/giang-vo.txt')]; strip = lambda w: np.array([[float(c) for c in q.split(':')] for q in w[2:]]); walk = strip(next(w for w in T if w[:2] == ['lay', 'walk'])); EA, WE = sorted([strip(w) for w in T if w[:2] == ['lay', 'road']], key=lambda a: a[0, 1])
iz, ix = np.nonzero(dc < 40); C = np.stack([X0 + ST * ix, Z0 + ST * iz], 1); k = (C[:, 0] > 760) & (C[:, 0] < 1240) & (C[:, 1] > -20) & (C[:, 1] < 990); iz, ix, C = iz[k], ix[k], C[k]; s, o, d = gv.of(C); k = (d < 34) & (s > 20) & (s < 968); G = NM == 'Phố Giảng Võ'; up = P[S[:, 1], 1] < P[S[:, 0], 1]; at = lambda A, c: np.interp(s, A[:, 0], A[:, c])
side = paint(P, S[np.isin(NM, ['Phố Núi Trúc', 'Phố Trần Huy Liệu', 'Phố Vũ Thạnh'])], y, 11.)[1][iz, ix] < 11; ea, wa = at(EA, 2), at(WE, 1); fe, fw = np.where(side, np.maximum(at(walk, 1) - .7, at(EA, 1) - 1), at(walk, 1) - .7), np.where(side, np.minimum(at(walk, 2) + .7, at(WE, 2) + 1), at(walk, 2) + .7)
for m, sel in ((k & (o < ea + .4) & (o > fe), G & up), (k & (o > wa - .4) & (o < fw), G & ~up)): a = paint(P, S[sel], y, 26.)[0][iz[m], ix[m]]; n = ~np.isnan(a); own[iz[m][n], ix[m][n]] = a[n]
m = k & (o >= ea + .4) & (o <= wa - .4); lawn = np.zeros((H, W), bool); lawn[iz[m], ix[m]] = True; own[lawn] = np.nan; q = ~np.isnan(own); f_ |= q; both = q & ~np.isnan(road); g_[q & ~both] = own[q & ~both]; g_[both] = np.where(np.abs(own - road)[both] < .6, (own[both] + road[both]) / 2, own[both])
# a street that comes up to a dyke leaves its top's edge as high as the top is there, and is on its own height again fifteen metres on (one that runs along a dyke, metres lower, does not)
off, (r, c) = distance_transform_edt(~q, return_indices=True); off = off * ST; m = ~q & ~np.isnan(road) & (off < 15) & ~np.isnan(road[r, c]) & (np.abs(g_[r, c] - road[r, c]) < .8); g_[m] = (road + (g_[r, c] - road[r, c]) * (1 - off / 15))[m]
for r, a in PLOTS: f = r & np.isnan(road) & ~q; g_[f] = a; f_ |= f
# a roadway is as high all across as its line was noted, however wide the finished page lays it (but where another way runs that nobody levelled), and the walks and dividers along it lie level with it (below, once Kim Mã's two roads are laid): what falls to a lake or a lower street falls behind them
free_ = (lab == 0) & ~HOME & ~np.any([r for r, _ in PLOTS], axis=0)
street = q | ~np.isnan(road); off, (r, c) = distance_transform_edt(~street, return_indices=True); m = (laid == 1) & ~street & ~ways & free_ & (off * ST < 13); g_[m] = g_[r, c][m]; even(g_, street | m, street, 120); street |= m; gentle(g_, street, HOME | flat, q, .2, 80); top_ = q
f_[lawn] = False; ground = solve(g_, f_, 260)

# ── Kim Mã's two roads and the wall between them (relief.py), as high as the upper road runs; the lanes and the ground beside them start from there ──
run(sys.executable, HERE + '/relief.py', TMP + '/km.bin'); b = gzip.decompress(open(TMP + '/km.bin', 'rb').read()); a0, c0, cm, ow, oh, _ = struct.unpack('<6i', b[:24]); q = np.frombuffer(b[24:], np.int16).reshape(3, oh, ow); oU, oL, oD = [np.cumsum(q[k].astype(np.int32), axis=1) * (.001 if k < 2 else .01) for k in range(3)]; sl = np.s_[int((c0 - Z0) / ST):int((c0 - Z0) / ST) + oh, int((a0 - X0) / ST):int((a0 - X0) / ST) + ow]
km = Mid('kim-ma'); s, o, _ = km.of(np.stack(np.meshgrid(a0 + ST * np.arange(ow), c0 + ST * np.arange(oh)), -1).reshape(-1, 2)); s, o = s.reshape(oh, ow), o.reshape(oh, ow); k = np.unique(S[NM == 'Phố Kim Mã']); p, ov, _ = km.of(P[k]); u = (ov < 7) & (p > 600) & (p < 1460); t = np.arange(600, 1460, 10.); up = np.array([np.median(y[k][u & (np.abs(p - q) < 14)]) if (u & (np.abs(p - q) < 14)).any() else np.nan for q in t]); g = ~np.isnan(up); base = np.interp(s, t, gaussian_filter1d(np.interp(t, t[g], up[g]), 1.2))
A = ((s > 700) & (s < 1368) & (o > -24) & (o < 26.5)) | ((s > 956) & (s < 1088) & (o <= -24) & (o > -56) & ((o > -30) | np.isnan(np.where(street, g_, np.nan)[sl]))); e = np.clip(np.minimum((s - 700) / 30, (1368 - s) / 30), 0, 1); there = ground[sl].copy(); OU, OL = [(a + base) * e + there * (1 - e) for a in (oU, oL)]
back = A & (o < -30.8); OU, OL = np.where(back, there, OU), np.where(back, there + (OL - there) * np.clip(-oD / 6, 0, 1), OL)      # (the court before the old flats: behind them it runs out into the ground that lies there)
g_[sl][A] = np.where(oD > 0, OU, OL)[A]; f_[sl][A] = True; street[sl] |= A

# ── the dyke road by the river: its two roadways lie at two heights as well, and a wall of plain concrete stands between them where drawn/ has one (step … cement); the strip at its foot is level with the lower roadway. So does Yên Phụ over the lane at its foot, held by a wall of stone ──
A2, U2, L2, D2, TAIL = np.zeros((H, W), bool), np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W)), np.full((H, W), np.nan); RIVER_ROAD = np.isin(NM, ['Đường Trần Nhật Duật', 'Đường Trần Quang Khải', 'Đường Trần Khánh Dư'])
def walls(f):
    """a text's lines, its street's middle, and its walls: runs of (metres along, metres to the right)"""
    T_ = [l.split() for l in open(HERE + '/../drawn/' + f + '.txt')]; m_ = Mid(f); steps, runs = [(*map(float, w[1].split('-')), *([float(v) for v in w[2][1:].split('-')] * 2)[:2]) for w in T_ if w[:1] == ['step'] and 'h=0' not in w], []
    for a, b, v0, v1 in steps:
        if runs and abs(runs[-1][-1][0] - a) < .02: runs[-1].append((b, v1))
        else: runs.append([(a, v0), (b, v1)])
    return T_, m_, runs
def spot(m_, s, v): n = min(max(int(round(s * 2)), 0), len(m_.s) - 1); return m_.P[n] + np.array([-m_.T[n][1], m_.T[n][0]]) * v
HELD = [(f, those, far) for f, those, far in (('tran-nhat-duat', RIVER_ROAD, 40), ('tran-quang-khai', RIVER_ROAD, 40), ('tran-khanh-du', RIVER_ROAD, 40), ('yen-phu', NM != '', 8)) if os.path.exists(HERE + '/../drawn/' + f + '.txt')]; WALLS = {f: walls(f) for f, _, _ in HELD}; TIPS = [(f, spot(m_, *r[k])) for f, (_, m_, runs) in WALLS.items() for r in runs for k in (0, -1)]
for f, those, far in HELD:
    T_, m_, runs = WALLS[f]
    low_ = np.array(sorted((float(q.split(':')[0]), float(q.split(':')[1])) for w in T_ if w[:1] == ['way'] for q in w[1:] if float(q.split(':')[1]) > 5) or [(0., 5.6)]); k = np.unique(S[those]); s, o, d = m_.of(P[k]); at_ = np.concatenate([np.array(r) for r in runs]); wv = np.interp(s, at_[:, 0], at_[:, 1]); t = np.arange(0, m_.s[-1] + 5, 6.)
    side = lambda on: (lambda g, z: gaussian_filter1d(np.interp(t, t[g], z[g]), 1.5))(*(lambda z: (~np.isnan(z), z))(np.array([np.median(y[k][on & (np.abs(s - q) < 12)]) if (on & (np.abs(s - q) < 12)).any() else np.nan for q in t]))); hu, hl = side((d < 45) & (o < wv) & (o > wv - 20)), side((d < 60) & (o > wv) & (o < wv + far))
    lo_, hi_ = cell([m_.P.min(0) - 60, m_.P.max(0) + 60]); sl_ = np.s_[lo_[1]:hi_[1] + 1, lo_[0]:hi_[0] + 1]; gx_, gz_ = np.meshgrid(X0 + ST * np.arange(lo_[0], hi_[0] + 1), Z0 + ST * np.arange(lo_[1], hi_[1] + 1)); s, o, d = [q.reshape(gx_.shape) for q in m_.of(np.stack([gx_, gz_], -1).reshape(-1, 2))]
    for r in runs:
        r = np.array(r); wv = np.interp(s, r[:, 0], r[:, 1]); a, b = r[0, 0], r[-1, 0]; m = (d < 60) & (s >= a) & (s <= b) & (o > wv - 8) & (o < np.maximum(wv + 3, np.interp(s, low_[:, 0], low_[:, 1]) + 1)) & ~flat[sl_]; on_ = [any(g != f and np.hypot(*(spot(m_, *r[k]) - q)) < 2 for g, q in TIPS) for k in (0, -1)]; e = np.clip(np.minimum(99. if on_[0] else s - a, 99. if on_[1] else b - s) / 8., 0, 1); u_, l_ = np.interp(s, t, hu), np.interp(s, t, hl); l_ = np.minimum(l_, u_); below = o > wv; l_ = np.where(below, l_ * e + np.clip(ground[sl_], l_, u_) * (1 - e), l_ * e + u_ * (1 - e)); u_ = np.where(below, u_ * e + l_ * (1 - e), u_)      # (at its ends the wall runs out: there both nets say the same, and the ground is a slope; but where the next text goes on with it)
        for q, z in ((A2, True), (U2, u_), (L2, l_), (D2, wv - o)): q[sl_][m] = z if z is True else z[m]
        x = (np.abs(np.abs(o) - d) < .5) & ((s < a) & (s > a - 7) | (s > b) & (s < b + 7)) & (np.abs(o - wv) < 9); TAIL[sl_][x] = (wv - o)[x]      # (a few metres past its ends the line it stood on is known still: or the edge between the two nets bent away from the wall's last stones, and the ground stood open there by a hand or two)
    for w in T_:                                                                                   # (climb s:v … half=2.2 top=49: a way that leaves the lower roadway at its first place and comes up, evenly, to the upper one's level at s 49 (left out: at its last), where it stays till it comes out in it; as far as the wall the ground is level with it, to the other side a bank runs down)
        if w[:1] != ['climb']: continue
        q = np.array([[float(v) for v in a.split(':')] for a in w[1:] if ':' in a]); half_, top_at = (next((float(a.split('=')[1]) for a in w if a.startswith(n)), z) for n, z in (('half=', 2.6), ('top=', None))); half_ += .4; n_ = np.clip((q[:, 0] * 2).round().astype(int), 0, len(m_.s) - 1); X_ = m_.P[n_] + np.stack([-m_.T[n_][:, 1], m_.T[n_][:, 0]], 1) * q[:, 1:]; c_ = np.r_[0, np.cumsum(np.hypot(*np.diff(X_, axis=0).T))]; k = np.linspace(0, c_[-1], int(c_[-1] * 2) + 2); X_ = np.stack([np.interp(k, c_, X_[:, i]) for i in (0, 1)], 1)
        off_, i_ = cKDTree(X_).query(np.stack([gx_, gz_], -1).reshape(-1, 2)); off_ = off_.reshape(gx_.shape); top_at = q[-1, 0] if top_at is None else top_at; k = np.clip(k / c_[np.abs(q[:, 0] - top_at).argmin()], 0, 1)[i_].reshape(gx_.shape); lo, up = np.interp(q[0, 0], t, hl), np.interp(top_at, t, hu); h_ = lo + (up - lo) * k * k * (3 - 2 * k); bank = h_ - np.clip(off_ - half_, 0, None) * .6
        by = q[np.argsort(q[:, 0])]; wall_ = o < np.interp(s, by[:, 0], by[:, 1]); near_ = (off_ < 8) & (s > by[0, 0] - 2) & (s < by[-1, 0] + 2); twice = A2[sl_]; in_ = off_ < half_
        m = twice & near_; L2[sl_][m] = np.where(in_ | wall_, h_, np.maximum(L2[sl_], bank))[m]; m = ~twice & in_ | ~twice & near_ & ~wall_ & ~street[sl_] & (bank > lo + .05); g_[sl_][m] = np.where(in_, h_, bank)[m]; f_[sl_][m] = True; street[sl_] |= m
g_[A2] = np.where(D2 > 0, U2, L2)[A2]; f_[A2] = True; street |= A2
off, (r, c) = distance_transform_edt(~street, return_indices=True); m = (laid == 3) & ~street & free_ & (off * ST < 7.5); g_[m] = g_[r, c][m]; walks = street | m; even(g_, walks, street, 160); gentle(g_, walks, HOME | street, top_[r, c] | top_, .3, 60); f_ |= walks; f_[lawn] = False; ground = solve(g_, f_, 160)      # (the walks: level with whatever roadway is nearest)

# ── lanes, and the streets nobody levelled: each runs from street to street, one in eight at the most, and where one was levelled it stays as it is ──
root = np.arange(len(Q))
def find(i):
    while root[i] != i: root[i] = root[root[i]]; i = root[i]
    return i
for a, b in cKDTree(Q).query_pairs(1.3): root[find(a)] = find(b)
kn = np.unique([find(i) for i in range(len(Q))], return_inverse=True)[1]; n = kn.max() + 1; M = np.zeros((n, 2)); np.add.at(M, kn, Q); M /= np.bincount(kn)[:, None]; SG = kn[SG]; LG = np.hypot(*(M[SG[:, 1]] - M[SG[:, 0]]).T) + .01; streets = np.where(street | flat, g_, np.nan); c = cell(M); fr = streets[c[:, 1], c[:, 0]]; on = ~np.isnan(fr); h0 = ground[c[:, 1], c[:, 0]]; nb = [[] for _ in range(n)]
for (a, b), l in zip(SG, LG): nb[a].append((b, l)); nb[b].append((a, l))
def cone(sign, most=.125):
    """how high (or how low) a lane may lie at each of its points, climbing so much a metre at the most from every street it comes out in"""
    v = np.where(on, fr * sign, np.inf); q = [(v[i], i) for i in np.flatnonzero(on)]; heapq.heapify(q)
    while q:
        d, i = heapq.heappop(q)
        if d > v[i] + 1e-9: continue
        for j, l in nb[i]:
            if d + most * l < v[j] - 1e-6: v[j] = d + most * l; heapq.heappush(q, (v[j], j))
    return v * sign
top, bot = cone(1), cone(-1); fin = np.isfinite(top) & np.isfinite(bot); top, bot = np.where(fin, top, 0), np.where(fin, bot, 0); mid = (top + bot) / 2; z = h0.copy(); z[fin] = np.clip(h0[fin], np.where(bot > top, mid, bot)[fin], np.where(bot > top, mid, top)[fin]); z[on] = fr[on]; top, bot = np.where(fin, top, np.inf), np.where(fin, bot, -np.inf)      # (a lane that meets no street lies as the ground does)
for it in range(120):
    a, b = np.zeros(n), np.zeros(n); np.add.at(a, SG[:, 0], z[SG[:, 1]]); np.add.at(a, SG[:, 1], z[SG[:, 0]]); np.add.at(b, SG[:, 0], 1); np.add.at(b, SG[:, 1], 1); m = ~on & (b > 1); z[m] = .6 * z[m] + .4 * (a[m] / b[m]) if it < 60 else np.clip(z[m], bot[m], top[m]) * .999 + .001 * z[m]
lane = paint(M, SG, z, LW + .9)[0]; plots = np.zeros((H, W), bool)
for q, _ in PLOTS: plots |= q
m = ~np.isnan(lane) & np.isnan(streets) & ~plots & ((lab == 0) | drive); g_, f2 = ground.copy(), f_.copy(); g_[m] = lane[m]
off, (r, c) = distance_transform_edt(~m, return_indices=True); k = (laid == 1) & ~m & ~street & ~plots & (lab == 0) & (off * ST < 9); g_[k] = g_[r, c][k]; even(g_, m | k, m, 120); f2 |= m | k; ground = solve(g_, f2, 200)      # (they too as high all across as their line)
# and no asphalt that is left, on an open crossing or where two lanes run together, is steeper than a lane
tar = ((laid == 1) | (laid == 2)) & (lab == 0) & ~plots & ~A2; tar[sl] &= ~A; gentle(ground, tar, HOME | flat, ~np.isnan(own), .25, 80); f2 |= tar
off, (r, c) = distance_transform_edt(~(tar & (laid == 1)), return_indices=True); m = (off < 1.5) & ~tar & ~walks & np.isnan(lane) & (lab == 0) & ~plots & ~HOME & ~A2; m[sl] &= ~A; ground[m] = ground[r, c][m]; f2 |= m; ground = solve(ground, f2, 200)      # (and its edge lies as it does: the bank beside it begins beyond the kerb)

k = HOME | plots | (lab > 0) | A2; k[sl] |= A; soft(ground, grown(k, 3), .02, 6)

# ── on either side of a wall its own ground ──
U, L, D = ground.copy(), ground.copy(), np.full((H, W), 40.); U[sl][A], L[sl][A], D[sl][A] = OU[A], OL[A], oD[A]; U[A2], L[A2], D[A2] = U2[A2], L2[A2], np.clip(D2[A2], -40, 40)
own = A2.copy(); own[sl] |= A; off, (r, c) = distance_transform_edt(~own | (np.abs(U - L) < .004), return_indices=True); D = np.where(own, D, np.where(np.isnan(TAIL), np.where(D[r, c] > 0, 1., -1.) * np.clip(off * ST, 4.5, 40.), TAIL))      # (where both sides are one ground it is counted to the side it lies next to: no edge comes up between them)

# ── the rim: past it the city lies as it did, level with his home; it comes down to that in 260 m. But the great river runs on as low as it is, as far to the north as one sees from Long Biên bridge (NORTH metres more), its banks and the island beside it (rules.js: river, fields) ──
NORTH, HO = 1280, H; soft_ = lambda a: (lambda c: c * c * (3 - 2 * c))(np.clip(a, 0, 1)); Z0 -= NORTH; H += int(NORTH / ST); U, L, D = [np.vstack([np.full((H - HO, W), v), a]) for a, v in ((U, 0.), (L, 0.), (D, 40.))]; gx, gz = np.meshgrid(X0 + ST * np.arange(W), Z0 + ST * np.arange(H))
run('node', HERE + '/asphalt.mjs', X0, Z0, W, int((NORTH + 600) / ST), int(ST), TMP + '/north.bin'); n = np.fromfile(TMP + '/north.bin', np.uint8).reshape(-1, W); r, c = np.arange(int(-Z0 / ST) % k_ or k_, len(n) - 1, k_), np.arange(int(-X0 / ST) % k_ or k_, W - 1, k_); n[r] = np.maximum(n[r - 1], n[r + 1]); n[:, c] = np.maximum(n[:, c - 1], n[:, c + 1]); wet = np.zeros((H, W), bool); wet[:len(n)] = n == 4
RULES = json.loads(subprocess.run(['node', '--input-type=module', '-e', f"const m = await import('{HERE}/../../../rules.js'); console.log(JSON.stringify([m.RULES.river, m.RULES.fields]))"], check=True, capture_output=True, text=True).stdout); wet &= poly(RULES[0]); off = distance_transform_edt(~wet) * ST if wet.any() else np.full((H, W), 1e9); s = soft_(off / 35.); V = (LEV[named['Sông Hồng']] * (1 - s) + np.where(gaussian_filter1d(gaussian_filter1d(poly(RULES[1]).astype(float), 8, 0), 8, 1) > .5, -4., 0.) * s) * soft_((gz - Z0) / 260.) * soft_((X1 - gx) / 260.)
r = soft_(np.minimum.reduce([gx - X0, X1 - gx, gz - Z0 - NORTH, Z1 - gz]) / 260.); U = U * r + V * (1 - r); L = L * r + V * (1 - r)

def step(a):
    """each number as how far it is from what the three before it lead one to expect"""
    d = a.astype(np.int32).copy(); d[1:, 1:] = a[1:, 1:].astype(np.int32) - a[1:, :-1] - a[:-1, 1:] + a[:-1, :-1]; d[0, 1:] = a[0, 1:].astype(np.int32) - a[0, :-1]; d[1:, 0] = a[1:, 0].astype(np.int32) - a[:-1, 0]; assert np.abs(d).max() < 32767; return d.astype(np.int16).tobytes()
def pack(U, L, D, most=.045, unit=.01):
    """relief.bin, gzip: 11 numbers of 32 bits (3 for this format; x0, z0; the wide net's step in cm, its columns and rows; how wide a page is, how many there are each way, how many nets; the unit in 1/100000 m); the wide net of 8 m, 16 bits a number; a table, three numbers of 16 bits a page:
    which net holds its ground (or, where a wall runs through it, the ground on the wall's upper side), which the ground on the lower side, which how far a spot lies from the wall (plus: above it); 0: none; then those nets, 33 by 33, one every two metres; all of these numbers up and down by turns (0, -1, 1, -2 …), first the lower halves of them all, then the upper ones. A page is there only where the wide net would be more than `most` off. A page (and the wide net) without a wall in it holds the ground of the side it lies on"""
    N = 32; ph, pw = (U.shape[0] - 1) // N, (U.shape[1] - 1) // N; U, L, D = [a[:ph * N + 1, :pw * N + 1] for a in (U, L, D)]; V = np.where(D > 0, U, L); q = lambda a: np.round(a / unit).astype(np.int32); B = q(V[::4, ::4]); h, w = B.shape; gx, gy = np.meshgrid(np.arange(U.shape[1]) / 4, np.arange(U.shape[0]) / 4); wide = cv2.remap((B * unit).astype(np.float32), gx.astype(np.float32), gy.astype(np.float32), cv2.INTER_LINEAR)
    page = lambda j, i: np.s_[j * N:j * N + N + 1, i * N:i * N + N + 1]; wall = (np.abs(D) < 4) & (np.abs(U - L) > .02); far_off = np.abs(wide - V); walled = {(j, i) for j in range(ph) for i in range(pw) if wall[page(j, i)].any()}; fine = {(j, i) for j in range(ph) for i in range(pw) if (j, i) in walled or far_off[page(j, i)].max() > most}; plain = np.zeros(U.shape, bool)
    for j in range(ph):
        for i in range(pw):
            if (j, i) not in fine: plain[page(j, i)] = True                                         # (a page's edge beside the wide net is the wide net's own)
    V, U, L, D = np.where(plain, wide, V), np.where(plain, wide, U), np.where(plain, wide, L), np.clip(D, -40, 40); T, nets = np.zeros((ph, pw, 3), np.int16), []
    for j, i in sorted(fine):
        for k, a in enumerate((U, L, D) if (j, i) in walled else (V,)): nets.append(q(a[page(j, i)])); T[j, i, k] = len(nets)
    b = struct.pack('<11i', 3, X0, Z0, 800, w, h, 64, pw, ph, len(nets), int(round(unit * 1e5))) ; d = np.frombuffer(step(B) + T.tobytes() + b''.join(step(f) for f in nets), np.int16).astype(np.int32); d = ((d << 1) ^ (d >> 31)).astype(np.uint16); b += (d & 255).astype(np.uint8).tobytes() + (d >> 8).astype(np.uint8).tobytes(); z = gzip.compress(b, 9, mtime=0); open(OUT, 'wb').write(z); print(f'{w} x {h} every 8 m, {len(fine)} of {pw * ph} pages every 2 m, {len(walled)} with a wall; {len(z) // 1000} kB; lowest {V.min():.2f}, highest {V.max():.2f}')
pack(U, L, D)
print('quarters', [(i, round(a, 2)) for i, _, a in FLAT], 'lakes', {k: round(LEV[i], 2) for k, i in named.items()}, 'plots', [round(a, 2) for _, a in PLOTS])
