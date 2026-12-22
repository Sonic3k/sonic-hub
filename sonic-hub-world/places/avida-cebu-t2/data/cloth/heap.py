"""What lay on his bed on the morning of 22/11/2020, out of the three photographs of that one minute (IMG_4537, IMG_4538, IMG_4539): the top sheet as he had crumpled it, and the pillow behind it. Nobody
touched them in between, so every fold is in all three. From the nearest, IMG_4537, a line of sight goes through each point of the cloth; how high over the bed it meets it is where the other two show the
same piece of cloth (heap.c: patches compared at every height; the heights of neighbours held together, less where the picture has an edge; then once more, finer, close to what was found).

    python3 heap.py <folder with the photographs> <cams.json>     → build/heap.npz: `heap` and `pillow`, their points, `heap_seen`, `pillow_seen`, what the photographs show on them, and `heap_square`, `pillow_square`, how squarely IMG_4537 looked at each point (light, not yet
                                                                   cloth: ../light/pack.py takes the room's light off it once that is known → ../../world/heap.webp)

(After corner.py: the sheet's left end lies on the pillow that makes.)

The rows of each go from its crest, as IMG_4537 sees it, down to its foot on the bed, its columns from the left to the right. What IMG_4537 does not have: the sheet's left end, a hand's breadth and a half,
comes from IMG_4539, its outline and its colour; the far side of both, which no picture shows, goes on from the crest down to the bed in a plain curve (GUESSED), and so does what of the
pillow the sheet hides. The photographs are not in the repository."""
import ctypes, json, os, subprocess, sys, time
import cv2, numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy import ndimage as nd
from scipy.interpolate import LinearNDInterpolator

HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.join(HERE, 'build'); os.makedirs(BUILD, exist_ok=True); BED, EDGE = .5345, .716; NAMES = '4537', '4538', '4539'
# their outlines in each picture (the lens taken out), read off enlargements of them
M37 = np.array([(0, 107), (20, 104), (50, 97.5), (58, 95), (75, 88), (95, 82), (115, 77.5), (156, 78.2), (203, 80), (241, 83), (291, 89.4), (318, 95.3), (326.5, 104), (340, 105.5), (370, 109), (395, 113), (412, 117.5), (422, 121.5), (430, 120), (440, 117.5), (470, 118), (504.5, 116.4), (556, 114), (587, 111.2), (615, 114), (642, 119.8), (658, 123.3), (677, 125.3), (704, 125.3), (732, 127.8), (763, 134), (780, 129.5), (815, 124.3), (860, 119.8), (880, 117.8), (894, 114), (929, 108), (935.5, 106.4), (953, 111.5), (966.5, 113), (980, 126), (994, 135), (1008, 146.7), (1017, 154.3), (1023, 166), (1024, 172), (1008, 175), (987, 177.8), (963, 195), (953, 207), (928.6, 210), (927, 222.6), (915, 239.8), (897.6, 248.4), (877, 256.4), (849, 260.5), (828.6, 263), (801, 258.8), (780, 253.6), (739, 241.6), (711, 231), (690.7, 220.9), (671.7, 211.6), (649, 216.4), (615, 227.8), (573, 240.5), (568, 246.7), (553, 257), (547.6, 252), (521.7, 250), (504.5, 252), (487, 260.5), (459, 266), (412, 279), (406, 286.5), (403, 295), (394, 304), (360, 324.7), (335, 327.6), (312, 326), (288, 329), (269, 335), (266, 341), (241, 352.6), (191, 363), (131, 370.3), (97, 366), (73.5, 357), (62, 346), (0, 347)], float) + [0, 1130]
M38 = np.array([(0, 1010), (25, 1006), (33, 1000.5), (50, 1003), (60, 1006), (75, 1007), (90, 1004), (110, 1001.5), (140, 1000.5), (160, 1000.5), (180, 1002.5), (200, 1004.5), (215, 1008.5), (225, 1012), (232, 1020), (240, 1028), (252, 1030.5), (262, 1031.5), (275, 1032.3), (284, 1036), (290, 1035), (300, 1034.6), (320, 1035.5), (350, 1037), (383, 1039), (395, 1042), (407, 1046), (420, 1048.5), (440, 1049.5), (465, 1050), (480, 1051.5), (500, 1056.5), (520, 1056), (545, 1056), (572, 1057), (585, 1055), (600, 1054.5), (612, 1057), (626, 1059), (632, 1063), (640, 1070), (646, 1075), (652, 1081), (655, 1088), (655, 1093), (632, 1091.5), (612, 1098), (600, 1100), (574, 1104), (557, 1112), (531, 1117), (500, 1114), (462, 1104), (437, 1097.5), (419, 1090.5), (388, 1098), (350, 1104), (312, 1104.5), (275, 1112), (256, 1116), (231, 1122), (188, 1123), (150, 1125), (100, 1129), (75, 1129), (56, 1115), (28, 1104), (0, 1091)], float)
M39 = np.array([(425, 1101), (428, 1093), (436, 1087), (446, 1081), (471, 1070.5), (500, 1066), (540, 1066), (560, 1064), (580, 1063), (600, 1064), (612, 1065), (625, 1069), (633, 1071), (637, 1077), (645, 1083), (650, 1085.5), (677, 1088), (690, 1091), (720, 1091), (750, 1091.5), (770, 1097), (783, 1100.5), (800, 1100.5), (818, 1101), (826, 1104), (836, 1108.5), (870, 1109), (900, 1108), (921, 1105), (930, 1107), (940, 1108.5), (958, 1110), (967, 1117), (973, 1123), (979, 1131), (981, 1138), (958, 1143.5), (926, 1146.5), (901, 1151.5), (876, 1155.5), (845, 1154), (814, 1146.5), (789, 1137.5), (770, 1140), (739, 1143), (701, 1146.5), (658, 1154), (620, 1159), (583, 1163), (533, 1162.5), (514, 1147), (489, 1134), (461, 1134), (436, 1124.5)], float)
P37 = np.array([(233, 79.5), (238, 70), (252, 60), (277.5, 48), (302.5, 38), (327.5, 28.6), (350, 22.6), (370, 19.4), (395, 16.6), (420, 15), (440, 14.4), (457.5, 15.2), (473.8, 18.6), (495, 19.6), (525, 21), (555, 23.5), (577.5, 26.6), (600, 33), (620, 40), (645, 48), (667.5, 57.6), (683, 66), (680, 85), (674.5, 88.8), (667, 102.5), (655, 119), (642, 119), (615, 113.5), (587, 110.7), (556, 113.5), (504.5, 115.9), (470, 117.5), (440, 117), (430, 119.5), (422, 121), (412, 117), (395, 112.5), (370, 108.5), (340, 105), (326, 103.5), (318, 95), (291, 89), (241, 82.5)], float) + [0, 1130]          # (the pillow, as far as the sheet leaves it to be seen)
P38 = np.array([(212, 1006), (230, 1001), (250, 998), (270, 993.4), (290, 991), (310, 990.4), (330, 992), (350, 993.4), (370, 996), (390, 1000), (410, 1005), (428, 1011), (448, 1020), (460, 1027), (474.4, 1033), (473, 1048.6), (456, 1049), (430, 1048.5), (410, 1046), (390, 1040), (380, 1037), (350, 1037), (320, 1035.5), (290, 1035), (276, 1032), (240, 1028), (230, 1019), (216, 1008)], float)
P39 = np.array([(630, 1066.7), (645, 1063.3), (665, 1060), (675, 1057), (700, 1055.3), (720, 1056.3), (745, 1058.3), (766.7, 1060.8), (786.7, 1066.7), (803, 1074), (820, 1082.5), (832.5, 1089), (832, 1101.7), (811.7, 1101), (786.7, 1100.5), (770, 1097), (755, 1091.5), (728, 1091.3), (700, 1091), (686.7, 1090.8), (676.7, 1088), (648, 1085.8), (638, 1077)], float)
# its left end, out of IMG_4537's frame, as IMG_4539 has it: its upper line and its lower one, from the tip that lies on the left pillow's flank to where IMG_4537 takes over (the last stretch of the lower one is behind the folded corner)
TIP = np.array([(425, 1101), (428, 1093), (436, 1087), (446, 1081), (471, 1070.5), (495, 1067)], float), np.array([(425, 1101), (430, 1114.4), (436, 1122.4), (445, 1126.8), (455, 1131.4), (463, 1135.6), (475, 1144.4), (487.4, 1153.2)], float)
BACK, STEP = 9, 4.5                                                     # rows behind the crest; points of the picture a column

fp = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_float)); own = lambda a, t=np.float32: np.ascontiguousarray(np.asarray(a).astype(t)); real = lambda *v: [ctypes.c_float(q) for q in v]
turn = lambda q: (lambda x, y, z, s: np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * s), 2 * (x * z + y * s)], [2 * (x * y + z * s), 1 - 2 * (x * x + z * z), 2 * (y * z - x * s)], [2 * (x * z - y * s), 2 * (y * z + x * s), 1 - 2 * (x * x + y * y)]]))(*q)
class Cam(ctypes.Structure): _fields_ = [('R', ctypes.c_float * 9), ('p', ctypes.c_float * 3), ('f', ctypes.c_float), ('w', ctypes.c_int), ('h', ctypes.c_int), ('im', ctypes.POINTER(ctypes.c_float))]


class View:
    """a photograph with its lens taken out, and where it was taken"""
    def __init__(s, folder, c, n):
        im = cv2.imread(os.path.join(folder, f'IMG_{n}.jpg')); s.h, s.w = im.shape[:2]; s.f = s.h / 2 / np.tan(np.radians(c['fov']) / 2); s.R, s.p = turn(c['quat']), np.array(c['pos']); v, u = np.mgrid[0:s.h, 0:s.w].astype(np.float32); x, y = (u + .5 - s.w / 2) / s.f, (v + .5 - s.h / 2) / s.f; g = 1 + c.get('kd', 0) * (x * x + y * y)
        s.im = cv2.remap(im, (s.w / 2 + s.f * x * g - .5).astype(np.float32), (s.h / 2 + s.f * y * g - .5).astype(np.float32), cv2.INTER_LANCZOS4); s.grey = own(s.im.astype(np.float32) @ np.array([.2, .5, .3], np.float32) / 255)
    def at(s, X): q = (X - s.p) @ s.R; z = -q[..., 2]; return s.w / 2 + s.f * q[..., 0] / z - .5, s.h / 2 - s.f * q[..., 1] / z - .5
    def rays(s, u, v): d = np.stack([(u + .5 - s.w / 2) / s.f, -(v + .5 - s.h / 2) / s.f, -np.ones_like(u, float)], -1) @ s.R.T; return d / np.linalg.norm(d, axis=-1, keepdims=True)
    def cam(s, blur): s.g = own(cv2.GaussianBlur(s.grey, (0, 0), blur)); c = Cam(); c.R[:] = s.R.ravel().tolist(); c.p[:] = s.p.tolist(); c.f, c.w, c.h, c.im = s.f, s.w, s.h, fp(s.g); return c


def on(view, D, e): t = (BED + e - view.p[1]) / D[..., 1]; return view.p + D * t[..., None]          # (the point of each line of sight at the height e over the bed)
def outline(p, shape):
    m = np.zeros(shape, np.uint8); q = p.copy(); q[q[:, 0] <= 1, 0] = -400; cv2.fillPoly(m, [np.round(q * 16).astype(int)], 255, cv2.LINE_AA, 4); return m


def frames():
    out = []                                                            # (the ways a patch may lie: flat, leaning to him, upright, leaning to either side, leaning away)
    for n in ((0, 1, .1), (0, 1, .8), (0, .4, 1), (.8, 1, .3), (-.8, 1, .3), (.3, 1, -.5)): n = np.array(n, float); n /= np.linalg.norm(n); a = np.array([1, 0, 0]) - n * n[0]; a /= np.linalg.norm(a); out += [*a, *np.cross(n, a)]
    return own(out)


def compare(V, D, use, half, like, e0, de, ne, blur, mid=None):
    """how unlike the pictures are at each height, for each point: patches `2 half` wide, of which what is as light as their middle (`like`) counts most"""
    cams = (Cam * 3)(*[v.cam(b) for v, b in zip(V, blur)]); ny, nx = use.shape; cost = np.zeros((ny, nx, ne), np.float32); fr = frames(); u, d, w, mid = own(use, np.uint8), own(D), own([0, 1, 1]), own(np.zeros(use.shape) if mid is None else mid)
    LIB.volume3(cams, 3, nx, ny, ne, fp(d), *real(e0, de, BED, half), fp(fr), len(fr) // 6, fp(w), ctypes.c_float(like), u.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)), fp(mid), fp(cost)); return cost


def choose(cost, p1, p2, g):
    """a height for each point that its neighbours can live with (semi-global matching), between two steps where it lies between"""
    s = np.zeros_like(cost); ny, nx, ne = cost.shape; LIB.sgm3(fp(cost), nx, ny, ne, *real(p1, p2), fp(own(g)), fp(s)); k = s.argmin(2); K = np.clip(k, 1, ne - 2); J, I = np.indices(k.shape); a, b, c = (s[J, I, K + o] for o in (-1, 0, 1))
    return K + np.clip((a - c) / (2 * (a - 2 * b + c) + 1e-6), -.5, .5), np.take_along_axis(cost, np.clip(k, 0, ne - 1)[..., None], 2)[..., 0]


def smooth(e, w, g, l1, l2, use):
    """the heights nearest to e, each as sure as w, that step (l1) and bend (l2) little, more freely where the picture has an edge"""
    ny, nx = e.shape; N = ny * nx; ix = np.arange(N).reshape(ny, nx); w = np.where(use, w, 1e-4); A = sp.diags(w.ravel()); b = (w * e).ravel(); least = lambda *a: np.minimum.reduce(a)
    def add(i, co, wt): n = i[0].size; M = sp.csr_matrix((np.tile(co, n), (np.repeat(np.arange(n), len(i)), np.stack([q.ravel() for q in i], 1).ravel())), shape=(n, N)); return M.T @ sp.diags(wt.ravel()) @ M
    A = A + add((ix[:, 1:], ix[:, :-1]), [1, -1], l1 * least(g[:, 1:], g[:, :-1])) + add((ix[1:], ix[:-1]), [1, -1], l1 * .5 * least(g[1:], g[:-1]))
    A = A + add((ix[:, 2:], ix[:, 1:-1], ix[:, :-2]), [1, -2, 1], l2 * least(g[:, 2:], g[:, :-2], g[:, 1:-1])) + add((ix[2:], ix[1:-1], ix[:-2]), [1, -2, 1], l2 * least(g[2:], g[:-2], g[1:-1])) + add((ix[:-1, :-1], ix[:-1, 1:], ix[1:, :-1], ix[1:, 1:]), [1, -1, -1, 1], l2 * least(g[1:, 1:], g[:-1, :-1], g[1:, :-1], g[:-1, 1:]))
    return spl.spsolve(A.tocsc(), b).reshape(ny, nx)


def heights(V, own_, others, box, most_=.276, right=None):
    """how high the cloth inside those outlines lies along every fourth line of sight of IMG_4537"""
    U, W = np.arange(box[0], box[1], 4.), np.arange(box[2], box[3], 4.); u, v = np.meshgrid(U, W); D = V[0].rays(u, v); m = outline(own_, V[0].grey.shape)[np.ix_(W.astype(int), U.astype(int))] > 127; near = nd.binary_dilation(m, iterations=3); de = .003; ne = int(round(most_ / de))
    lab = cv2.GaussianBlur(V[0].im, (0, 0), 1.5).astype(np.float32); edge = np.hypot(*(np.linalg.norm(cv2.Sobel(lab, cv2.CV_32F, *q, scale=.125), axis=2) for q in ((1, 0), (0, 1)))); g = np.clip(nd.minimum_filter(np.exp(-edge / 14)[np.ix_(W.astype(int), U.astype(int))], 3), .12, 1)
    cost = .45 * compare(V, D, near, .036, .12, 0., de, ne, (2., 1., .9)) + .55 * compare(V, D, near, .019, .10, 0., de, ne, (1.2, .6, .5))
    out = [cv2.distanceTransform((outline(p, w.grey.shape) < 128).astype(np.uint8), cv2.DIST_L2, 5).astype(np.float32) for p, w in zip(others, V[1:])]          # (a height at which one of the others would see it outside its outline is none)
    for k in range(ne):
        P = on(V[0], D, np.full(m.shape, k * de))
        for o, w in zip(out, V[1:]): a, b = w.at(P); s = cv2.remap(o, own(a), own(b), cv2.INTER_LINEAR, borderValue=0); cost[..., k] += .35 * np.clip((np.where(a < 0, 0, s) - 2) / 4, 0, 1) * near
    k, c = choose(cost, .05, .6, g); e = k * de; mid = lambda q, size: nd.generic_filter(np.where(m, q, np.nan), lambda a: np.nanmedian(a) if np.isfinite(a).any() else np.nan, size=size, mode='nearest')
    M = mid(e, (13, 17)); bad = (np.abs(e - M) > .03) | ~m; e = smooth(np.nan_to_num(np.where(bad, M, e)), np.clip(1.1 - c, .02, 1) ** 2 * ~bad, np.clip(g, .15, 1), .02, .8, m)
    # along the crest the cloth is seen edge on, and what the pictures say of it there jumps: its height is the most that IMG_4538 allows (higher, and it would stand out of the outline it has there), and below it the cloth takes ten points to go over into what was found
    P = on(V[0], D[:, :, None], np.arange(0, most_, .002)[None, None]) ; first = np.where(m.any(0), m.argmax(0), 0); a, b_ = V[1].at(P[first, np.arange(len(U))]); inside = np.where(a < 0, 0, cv2.remap(out[0], own(a), own(b_), cv2.INTER_LINEAR, borderValue=9)) < .7; most = np.where(inside.any(1), inside.shape[1] - 1 - inside[:, ::-1].argmax(1), 0) * .002
    some = np.flatnonzero(m.any(0) & (most > .01)); most = np.interp(np.arange(len(U)), some, most[some])
    if right: most = np.minimum(most, np.interp(U, right, [most_, .012]))
    most = nd.gaussian_filter1d(nd.median_filter(most, 9, mode='nearest'), 3.5, mode='nearest') - .004; below = np.arange(len(W))[:, None] - first[None]; crest = m & (below < 3); near_ = m & (below < 14); t = np.clip((below - 2) / 12, 0, 1); w = np.where(crest, 4., np.where(near_, t * t, 1.)) * m; print('the crest', most[4::24].round(3)); G = np.where(near_, .7, np.clip(g, .2, 1))
    e = smooth(np.where(crest, most[None], e), w + 1e-4, G, .02, 1.6, m)
    fine, n = .0015, 31; c = compare(V, D, nd.binary_dilation(m, iterations=2), .0135, .09, -(n // 2) * fine, fine, n, (.9, .45, .4), e) + .004 * np.abs(np.arange(n) - n // 2); k, cc = choose(c, .03, .3, g); d = (k - n // 2) * fine; M = nd.median_filter(d, 7); stray = np.abs(d - M) > .007
    e = smooth(e + np.where(near_, 0, np.where(stray, M, d)), np.where(near_, 1., np.clip(1.05 - cc, .02, 1) ** 2 * ~stray) * m, np.where(near_, .8, np.clip(g, .45, 1)), .012, .9, m); print('heights: %.0f cm at most; the last round moved them by %.1f mm' % (e[m].max() * 100, np.abs(d[m]).mean() * 1000)); return U, W, e


def edges(p):
    """an outline's upper and lower line, from its left end to its right"""
    i, j = p[:, 0].argmin(), p[:, 0].argmax(); q = np.roll(p, -i, 0); j = (j - i) % len(p); low = q[j:] if q[-1, 0] == q[0, 0] else np.concatenate([q[j:], q[:1]]); return q[:j + 1], low[::-1]          # (where the picture's own edge cuts it, the two do not meet)


def tip(V, P0, n, C):
    """the end of the sheet that IMG_4537 cuts off, in n columns up to the first one it has (P0). Its upper line is where the lines of sight through it in IMG_4539 meet the upright plane from the top of P0 to the tip, which lies on the left pillow's flank (corner.py), its
    lower line where they meet the one from the tip to P0's foot; between the two the cloth goes as it does in P0, the smaller the nearer the tip, and nowhere into the pillow"""
    line = lambda q: (lambda L: lambda t: np.stack([np.interp(t * L[-1], L, q[:, k]) for k in (0, 1)], -1))(np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])); ends = [np.stack(V[2].at(P0[k]), -1) for k in (0, -1)]; f = np.linspace(0, 1, n, endpoint=False) ** .85
    q = C['left'][4:, 4:-3].astype(float); uv = np.stack(V[2].at(q), -1); from_ = LinearNDInterpolator(uv.reshape(-1, 2), (q[..., 1] - BED).ravel(), fill_value=0); w = TIP[0][0]; point = on(V[2], V[2].rays(w[:1], w[1:]), from_(w[None]) + .006)[0]
    def cut(q, z, a, b): p = line(np.concatenate([q[:-1], [z]]))(f); d = V[2].rays(p[:, 0], p[:, 1]); m = np.array([(b - a)[2], 0, (a - b)[0]]); return V[2].p + d * (((a - V[2].p) @ m) / (d @ m))[:, None]
    c, b = cut(TIP[0], ends[0], point, P0[0]), cut(TIP[1], ends[1], point, P0[-1]); print('its left end: the tip at', point.round(3), 'its upper line', (c[::7, 1] - BED).round(3), 'its lower', (b[::7, 1] - BED).round(3)); t = np.linspace(0, 1, len(P0))[:, None]; own_ = P0 - (P0[0] + (P0[-1] - P0[0]) * t)
    P = c + (b - c) * t[..., None] + own_[:, None] * (np.linalg.norm(b - c, axis=1) / np.linalg.norm(P0[-1] - P0[0]))[None, :, None]; at_ = np.stack(V[2].at(P), -1); e = np.maximum(P[..., 1] - BED, np.maximum(np.nan_to_num(from_(at_)) + .004, .002)); e = np.maximum(nd.gaussian_filter(e, (1, 1), mode='nearest'), e); return on(V[2], V[2].rays(at_[..., 0], at_[..., 1]), e)


def sheet(V, U, W, e, shape, rows, corner=None, lies=True):
    """the heights as a sheet: columns from its left end to its right, rows down from behind the crest to under its foot; and where in IMG_4537 each point is seen (left of 0: not at all). corner: what lies by its left end, on which it goes on out of the picture;
    lies: its foot is on the bed (the pillow's is behind the sheet's crest: it goes on down behind that)"""
    a, b = edges(shape); x0, x1 = a[0, 0], a[-1, 0] - 1; us = np.linspace(x0, x1, int((x1 - x0) / STEP) + 1); t = np.linspace(0, 1, rows + 1); s = lambda x: x * x * (3 - 2 * x)
    top, foot = np.interp(us, a[:, 0], a[:, 1]), np.interp(us, b[:, 0], b[:, 1])
    # (a point inside its outline, so that nothing of what is behind it comes along)
    top, foot = np.minimum(top + 1.5, foot), np.maximum(foot - .8, np.minimum(top + 1.5, foot)); v = top + (foot - top) * t[:, None]; u = np.broadcast_to(us, v.shape); h = nd.map_coordinates(e, [np.interp(v, W, np.arange(len(W))), np.interp(np.maximum(u, x0), U, np.arange(len(U)))], order=1, mode='nearest')
    if lies: h = h - np.maximum(h[-1] - .003, 0) * s(np.clip((t[:, None] - .55) / .45, 0, 1))
    P = on(V[0], V[0].rays(u, v), np.maximum(h, .002)); more = 0
    if corner is not None: more = 38; P = np.concatenate([tip(V, P[:, 0], more, corner), P], 1); P[:, more - 6:more + 6] = nd.gaussian_filter1d(P, 1.5, axis=1)[:, more - 6:more + 6]; us = np.concatenate([np.arange(-more, 0) * STEP, us]); v = np.concatenate([np.repeat(v[:, :1], more, 1), v], 1)
    away = P[0] - V[0].p; away[:, 1] = 0; away /= np.linalg.norm(away, axis=1, keepdims=True); back = []; f = np.linspace(1, 0, BACK, endpoint=False)[:, None, None]
    H = P[0, :, 1] - BED + .004; far = .035 + (.5 if lies else .8) * H; far = np.minimum(far, np.maximum(.02, (P[0, :, 2] - EDGE) / np.maximum(-away[:, 2], .3)))          # (no farther than the mattress goes)
    if more: far[:more] *= np.linspace(.35, 1, more)
    for q in f[:, 0, 0]: back.append(P[0] + away * (far * np.sin(q * np.pi / 2))[:, None] - np.array([0, 1, 0]) * (H * (1 - np.cos(q * np.pi / 2)))[:, None])
    back = np.array(back); back = nd.gaussian_filter1d(back, 2.0, axis=1) * f + back * (1 - f); under = P[-1] + (away * .018 if lies else np.where(us > x1 - 45, 1, 0)[:, None] * [-.07, 0, .01] + np.where(us > x1 - 45, 0, 1)[:, None] * away * -.05); under[:, 1] = BED - .007
    if more: under[:more] = P[-1, :more] + away[:more] * .03 - np.array([0, .012, 0])          # (it lies on the pillow there, not on the bed)
    return np.concatenate([back, P, under[None]]), us, v


def fine(a, k=4):
    """a grid's own values at every point of its picture, k a cell each way, from its first point to its last"""
    return nd.zoom(a, ((a.shape[0] - 1) * k / a.shape[0], (a.shape[1] - 1) * k / a.shape[1], *[1] * (a.ndim - 2)), order=1, mode='nearest', grid_mode=False)


def seen(V, Q, us, v, before=None, k=4):
    """what the photographs show on the sheet, k points a cell each way, as light: IMG_4537, at its left end IMG_4539 made as light as it (less what stands `before` it there: that takes what is beside it); behind the crest what is before it, turned round"""
    lin = lambda im: np.where(im <= 10.31, im / 255 / 12.92, ((np.maximum(im, 0) / 255 + .055) / 1.055) ** 2.4)
    P = fine(Q[BACK:-1]); u, w = fine(np.broadcast_to(us, v.shape).copy()), fine(v); near = lin(cv2.remap(V[0].im, own(u), own(w), cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float64)); a, b = V[2].at(P); far = lin(cv2.remap(V[2].im, own(a), own(b), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float64))
    q = near
    if before is not None:
        m = np.zeros(V[2].grey.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(q) * 16).astype(int) for q in before], 255, cv2.LINE_AA, 4); m = cv2.dilate(m, np.ones((5, 5), np.uint8)); hid = cv2.remap(m, own(a), own(b), cv2.INTER_LINEAR) > 20; far = far[tuple(nd.distance_transform_edt(hid, sampling=(1, 3), return_indices=True)[1])]; w = cv2.GaussianBlur(hid.astype(np.float64), (0, 0), 2)[..., None]; far = far * (1 - w) + cv2.GaussianBlur(far, (0, 0), 7) * w
    if us[0] < 0: both = (u > 8) & (u < 190); gain = np.median(near[both], 0) / np.median(far[both], 0); print('IMG_4539 beside IMG_4537:', gain.round(2)); t = np.clip((u - 3) / 30, 0, 1)[..., None]; q = near * t + far * gain * (1 - t)
    n = BACK * k; back = q[1:n + 1][::-1]; mean = q.mean((0, 1)); f = np.linspace(1, 0, n, endpoint=False)[:, None, None] ** .7; back = cv2.GaussianBlur(back, (0, 0), 2) * (1 - f) + mean * f; return np.concatenate([back, q, np.repeat(q[-1:], k, 0)]), n


if __name__ == '__main__':
    so = os.path.join(BUILD, 'heap.so'); subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', so, os.path.join(HERE, 'heap.c'), '-lm'], check=True); LIB = ctypes.CDLL(so); t0 = time.time()
    C = json.load(open(sys.argv[2])); V = [View(sys.argv[1], C['IMG_' + n], n) for n in NAMES]; out = {}
    from corner import CUFF, CUFF_IN
    corner = np.load(os.path.join(BUILD, 'corner.npz')); folded = [q['top'] + q['foot'][::-1] for q in (CUFF, CUFF_IN)]
    for name, own_, others, box, most, right, rows in (('heap', M37, (M38, M39), (6, 1030, 1200, 1508), .276, (955, 1021), 64), ('pillow', P37, (P38, P39), (222, 700, 1136, 1262), .24, None, 30)):
        U, W, e = heights(V, own_, others, box, most, right); Q, us, v = sheet(V, U, W, e, own_, rows, corner if name == 'heap' else None, name == 'heap'); T, n = seen(V, Q, us, v, folded if name == 'heap' else None); N = np.cross(np.gradient(Q, axis=1), np.gradient(Q, axis=0)); D = Q - V[0].p; out[name + '_square'] = (np.abs((N * D).sum(-1)) / (np.linalg.norm(N, axis=2) * np.linalg.norm(D, axis=2) + 1e-12)).astype(np.float32); print(name, Q.shape, 'its picture', T.shape, '· %.0f s' % (time.time() - t0)); out[name] = Q.astype(np.float32); out[name + '_seen'] = T.astype(np.float32)
    np.savez_compressed(os.path.join(BUILD, 'heap.npz'), back=np.int32(n), **out)
