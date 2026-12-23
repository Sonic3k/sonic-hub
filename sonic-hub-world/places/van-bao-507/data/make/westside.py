"""python3 westside.py: two things put right on the quarter's sheet after the page was laid beside the film (pairs.py, 3110: 4.6 s). The white and blue block's picture had our own stair's parapets over its lower right: they are painted
out with what stands above them. And the towers beyond the block of panels, till then plain boxes in the wrong places: their pictures out of the film, with where they stand as seen from the gallery's end (az, el in degrees)"""
import sys, json, numpy as np, cv2; sys.path.insert(0, '/home/claude/vb/sfm'); import around as A
BAK = '/home/claude/vb/bak/quarter.before-west.webp'; S = cv2.imread(BAK); E = cv2.imread('/home/claude/vb/bak/quarter_e.before-west.webp'); Q = json.load(open('/home/claude/vb/bak/quarter.before-west.json')); print(S.shape, E.shape)
x0, y0, w, h = Q['at']['H_south']; P = S[y0:y0 + h, x0:x0 + w].astype(np.float32).copy(); k = 1.9; p = lambda *q: np.int32([[(a - 17) / k, (b - 7) / k] for a, b in q])      # (corners read off a picture of it 1.9 times as large)
def fill(poly, dx, dy, feather=3):
    m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [p(*poly)], 1); m = cv2.GaussianBlur(m, (0, 0), feather); s = cv2.warpAffine(P, np.float32([[1, 0, dx / k], [0, 1, dy / k]]), (w, h), borderMode=cv2.BORDER_REPLICATE); P[:] = P * (1 - m[..., None]) + s * m[..., None]
fill([(1138, 560), (1300, 560), (1300, 880), (1138, 880)], 0, 292); fill([(1138, 850), (1300, 850), (1300, 1118), (1138, 1118)], 0, 292)                              # the block's own wall, floor under floor
fill([(785, 905), (1146, 845), (1146, 1118), (785, 1118)], 0, 266)                                                                                                        # the annexe's caged balcony, once more below
c = np.median(P[int(960 / k):int(985 / k), int(690 / k):int(740 / k)].reshape(-1, 3), 0); m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [p((500, 1118), (500, 1085), (640, 1040), (800, 975), (800, 1118))], 1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; P[:] = P * (1 - m) + c * (.97 + .03 * np.sin(np.arange(w) / 9))[None, :, None] * m
S[y0:y0 + h, x0:x0 + w] = P.clip(0, 255); cv2.imwrite('/home/claude/vb/sheets/H2.png', cv2.resize(P.astype(np.uint8), None, fx=1.9, fy=1.9))
# the towers: straightened out of the frame each is clearest in; the haze of the evening left on them, for it is what tells how far they are
T = dict(W_A=(4.6, 273.2, 282.45, 3.9, 11.45), W_B=(4.6, 283.0, 290.9, 3.9, 9.6), W_C=(6.5, 293.1, 301.4, 5.2, 11.15), W_0=(5.5, 268.1, 272.95, 6.25, 9.35), W_R=(5.5, 269.4, 289.0, .8, 6.8)); at = dict(W_A=(1786, 6), W_B=(1786, 176), W_C=(1786, 306), W_0=(1786, 446), W_R=(700, 2720)); info = {}
t0 = 5.5; F = A.shot(A.GAL, t0); f0 = np.median(F[300:330, 60:200].reshape(-1, 3), 0); a0 = np.array(Q['at']['F_east']); fa = np.median(S[int(a0[1] + .05 * a0[3]):int(a0[1] + .12 * a0[3]), int(a0[0] + .55 * a0[2]):int(a0[0] + .8 * a0[2])].reshape(-1, 3), 0); print('block of panels: film', f0, 'sheet', fa)
for n, (t, a, b, e0, e1) in T.items():
    ppd = 22; W, H = int((b - a) * ppd), int((e1 - e0) * ppd); az, el = np.meshgrid(np.radians(np.linspace(a, b, W)), np.radians(np.linspace(e1, e0, H))); d = np.stack([np.sin(az) * np.cos(el), np.sin(el), -np.cos(az) * np.cos(el)], -1); X = np.ravel(A.GAL.cam(t)) + d * 300; im, ok = A.rect(A.GAL, t, X); print(n, im.shape, ok.mean().round(2)); X_, Y_ = at[n]
    S[Y_ - 2:Y_ + H + 2, X_ - 2:X_ + W + 2] = cv2.copyMakeBorder(im, 2, 2, 2, 2, cv2.BORDER_REPLICATE); Q['at'][n] = [X_, Y_, W, H]; info[n] = im
# by night some of their windows are lit
rng = np.random.default_rng(8); LIT = dict(W_A=([.42, .53, .65], [(.52, .57), (.585, .645), (.70, .79), (.815, .84)]), W_B=([.42, .555, .69], [(.285, .32), (.38, .415), (.465, .50), (.545, .58)]), W_C=([.055 + .155 * i for i in range(6)], [(.04, .08), (.11, .16), (.32, .40), (.43, .51), (.55, .585), (.695, .73), (.775, .845), (.875, .945)])); ex, ey = E.shape[1] / S.shape[1], E.shape[0] / S.shape[0]
for n, (rows, cols) in LIT.items():
    X_, Y_, W, H = Q['at'][n]
    for v in rows:
        for u0, u1 in cols:
            if rng.random() < .42: a, b_, c, d_ = (X_ + u0 * W) * ex, (Y_ + v * H) * ey, (X_ + u1 * W) * ex, (Y_ + (v + .055) * H) * ey; cv2.rectangle(E, (int(round(a)), int(round(b_))), (int(round(c)), int(round(d_))), tuple(float(q) for q in np.array([(150, 205, 235), (190, 225, 240), (120, 180, 225)][rng.integers(3)]) * rng.uniform(.55, 1)), -1)
X_, Y_, W, H = Q['at']['W_B']; E[int((Y_ + .1 * H) * ey):int((Y_ + .88 * H) * ey), int((X_ + .66 * W) * ex):int((X_ + .82 * W) * ex)] = (70, 90, 55); cv2.imwrite('/home/claude/vb/make/tex/quarter_e.webp', E, [cv2.IMWRITE_WEBP_QUALITY, 86])
Q['towers'] = {n: v for n, v in T.items()}; json.dump(Q, open('/home/claude/vb/make/pic/quarter.json', 'w')); cv2.imwrite('/home/claude/vb/make/tex/quarter.webp', S, [cv2.IMWRITE_WEBP_QUALITY, 86])
hh = max(i.shape[0] for i in info.values()); cv2.imwrite('/home/claude/vb/sheets/tw.png', cv2.resize(np.hstack([cv2.copyMakeBorder(i, 0, hh - i.shape[0], 0, 8, cv2.BORDER_CONSTANT) for i in info.values()]), None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC))
