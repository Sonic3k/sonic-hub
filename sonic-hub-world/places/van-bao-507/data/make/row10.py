"""the fronts of 41, 43 and 45 out of his own pictures of 13 July 2010, taken from the cage in the rain (IMG_3833, IMG_3834): each plane laid straight, set by things it shares with the smaller pictures out of the film of 2013"""
import numpy as np, cv2, json
F = '/home/claude/vb/full/'; P34, P33, P32, P31 = [cv2.imread(F + f) for f in ('2847f0_0_IMG_3834.jpg', '7c2b57_0_IMG_3833.jpg', '1de7f8_1600_IMG_3832.jpg', 'ed1ae6_1600_IMG_3831.jpg')]
K34 = P34.shape[1] / 1600; U = 125                                 # the new pictures: so many points to the row's own unit (1.12 m)
EXT = dict(a41u=(-5.9, -1.9, -4.6, 8.), a41l=(-5.9, -1.9, -12.6, -3.), a43u=(-2.0, 2.2, -4.2, 3.), a43l=(-2.0, 2.2, -12.6, -3.), a45u=(2.0, 6.1, -5., 2.), a45l=(2.0, 6.1, -12.6, -3.), a47=(5.9, 9.8, -12.6, -2.), a49u=(9.6, 15.2, -8., 1.5))
film = {n: np.load(f'/home/claude/vb/make/pic/{n}.npz')['im'] for n in EXT}
def zy(n, px, py): a, b, c, e = EXT[n]; h, w = film[n].shape[:2]; return a + px * (b - a) / w, e - py * (e - c) / h
def rect(ph, n, pairs, z0, y0, z1, y1, show=True):
    """the part z0…z1, y0…y1 of a plane out of a photograph; pairs: (x, y in the film's picture n) -> (x, y in the photograph, 1600 wide)"""
    k = ph.shape[1] / 1600; a = np.array([zy(n, *p) if n else p for p, q in pairs], np.float64); b = np.array([q for p, q in pairs], np.float64) * k
    H, ok = cv2.findHomography(a, b, 0); e = cv2.perspectiveTransform(a[None], H)[0] - b; print(n, 'misses by', np.round(np.linalg.norm(e, axis=1) / k, 1).tolist())
    W, Hh = int(round((z1 - z0) * U)), int(round((y1 - y0) * U)); S = np.array([[(z1 - z0) / W, 0, z0], [0, -(y1 - y0) / Hh, y1], [0, 0, 1.]]); sc = 2
    big = cv2.warpPerspective(ph, np.array([[sc, 0, 0], [0, sc, 0], [0, 0, 1.]]) @ np.linalg.inv(H @ S), (W * sc, Hh * sc), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 0, 255)); return cv2.resize(big, (W, Hh), interpolation=cv2.INTER_AREA)
P43 = [((27, 195), (132, 521)), ((198, 195), (497, 531)), ((28.6, 309.5), (149, 731)), ((198, 310), (490, 733)), ((37, 149.5), (142, 437)), ((94.5, 149.5), (277, 439.5)), ((127.4, 149), (346, 441.5)), ((185, 149), (474, 445)), ((5, 26), (56, 172)), ((218, 26), (551, 197))]
P45w = [((72, 87), (681, 322)), ((106.7, 87), (761.5, 326)), ((72, 140.5), (671, 431.8)), ((106.7, 140.5), (748.7, 436)), ((131, 88.6), (805, 331)), ((173, 88.6), (898, 336)), ((131.5, 140.5), (793, 438.5)), ((173, 142), (883, 441))]
P45v = [((52.4, 213.5), (622.6, 566)), ((71.9, 213.5), (658.5, 564.6)), ((107, 213.5), (734, 567)), ((132, 215.5), (777, 569.7)), ((132, 268), (767, 662)), ((52.4, 213.5 + 52), (615, 657))]
P45b = [((65, 160), (654, 469)), ((120, 160), (767.7, 473)), ((204, 158), (936, 474)), ((10, 201), (537, 541)), ((204, 204), (923, 554)), ((65, 190), (650.5, 525)), ((120, 190), (762, 533))]
q6 = lambda x, y: (340 + x / 1.95, 600 + y / 1.95); q7 = lambda x, y: (x / 1.6, y / 1.6); r4 = lambda x, y: (x / 4.2, 60 + y / 4.2); r4b = lambda x, y: ((x - 920) / 4.2, y / 4.2); r5a = lambda x, y: (x / 3.6, 80 + y / 3.6); r5b = lambda x, y: ((x - 749) / 3.6, 300 + y / 3.6)
P43r = [(r4(15, 957), q6(68, 857)), (r4(878, 957), q6(1000, 880)), (r4(88, 985), q6(143, 890)), (r4(88, 1083), q6(143, 1000)), (r4(811, 985), q6(925, 903)), (r4(811, 1083), q6(925, 1008)), (r4(20, 1130), q6(72, 1040)), (r4(880, 1130), q6(990, 1060))]
P43p = [(r4(120, 575), q6(190, 447)), (r4(800, 575), q6(940, 457)), (r4(440, 258), q6(545, 118)), (r4(220, 600), q6(303, 475)), (r4(275, 600), q6(355, 475)), (r4(652, 600), q6(768, 480)), (r4(707, 600), q6(826, 480)), (r4(222, 930), q6(300, 830)), (r4(707, 930), q6(822, 840))]
P45r = [(r4b(1015, 1030), q6(1000, 888)), (r4b(1757, 1030), q6(1790, 888)), (r4b(1757, 1170), q6(1785, 1030)), (r4b(1015, 1170), q6(1000, 1030)), (r4b(1015, 1215), q6(998, 1085)), (r4b(1015, 1290), q6(998, 1147))]
P41 = [((189.7, 357.8), (345.6, 597)), ((189.7, 435), (345, 779)), ((97.2, 376.7), (127, 635.6)), ((97.2, 433.6), (125, 772)), ((121.7, 376.7), (187.5, 635.6)), ((121.7, 433.6), (185.6, 772)), ((191.4, 490.8), (341, 903)), ((191.4, 568.6), (340.6, 1085.6)), ((96.7, 508.3), (123.8, 940.6)), ((96.7, 566.7), (123.8, 1075)), ((120.8, 508.3), (184.4, 940.6)), ((120.8, 566.7), (184.4, 1075))]
P41u = [((68.9, 184.2), (73.1, 187.5)), ((100.8, 184.2), (157.5, 187.5)), ((100.8, 210.6), (157.5, 248.8)), ((68.9, 210.6), (73.1, 248.8)), ((114.4, 210.6), (181.3, 248)), ((147.2, 184.2), (264.4, 187)), ((161.1, 210.6), (287.5, 248)), ((197.2, 184.2), (372.5, 187)), ((197.2, 210.6), (372.5, 249)), ((55.6, 132.8), (42.5, 65.6)), ((200, 129.4), (412, 55)), ((61, 239 + 22), (58, 355)), ((198, 324), (377, 516))]
q8 = lambda x, y: (860 + x / 1.6, y / 1.6); r8 = lambda x, y: ((x - 1184) / 3, 150 + y / 3); r9 = lambda x, y: (x / 3, 60 + y / 3)
P49 = [(r8(1443, 466), q8(910, 568)), (r8(1565, 467), q8(1022, 574)), (r8(1563, 648), q8(972, 745)), (r8(1603, 470), q8(1047, 579)), (r8(1745, 472), q8(1177, 588)), (r8(1603, 648), q8(993, 745)), (r8(1745, 650), q8(1123, 752)), (r8(1277, 870), q8(657, 925)), (r8(1355, 872), q8(733, 928)), (r8(1280, 1025), q8(617, 1062)), (r8(1352, 1025), q8(690, 1062)), (r8(1293, 385), q8(805, 483)), (r8(1500, 862), q8(870, 925)), (r8(1330, 228), q8(882, 322))]
P47 = [((66.7, 264), q8(258, 880)), ((100, 264), q8(338, 890)), ((66.7, 326.7), q8(240, 1055)), ((100, 326.7), q8(322, 1060)), ((137, 267.5), q8(469, 909)), ((115.7, 260), q8(410, 890))]
P47h = [(r9(30, 108), q8(175, 383)), (r9(233, 112), q8(385, 395)), (r9(35, 330), q8(135, 608)), (r9(235, 340), q8(352, 640))]
LIN = np.array([(i / 255 / 12.92 if i / 255 <= .04045 else ((i / 255 + .055) / 1.055) ** 2.4) for i in range(256)], np.float32)
def enc(l): l = np.clip(l, 0, 1); return (np.where(l <= .0031308, l * 12.92, 1.055 * np.power(l, 1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
def dry(im, w=5, t=9):
    """the rain taken off: bright upright threads narrower than w points give way to what lies beside them"""
    g = im.astype(np.float32) @ [.114, .587, .299]; k = np.ones((1, w), np.uint8); o = cv2.morphologyEx(im, cv2.MORPH_OPEN, k); d = g - cv2.morphologyEx(g, cv2.MORPH_OPEN, k); m = np.clip((d - t) / 10, 0, 1); m = cv2.GaussianBlur(m, (3, 3), 0)[..., None]; return (im * (1 - m) + o * m).astype(np.uint8)
def patchup(im, mask, dx, flip=None):
    """what the falling water hides, from the like place dx to the side (or from across the middle line `flip`)"""
    s = np.roll(im, -dx, 1) if flip is None else cv2.warpAffine(im, np.float64([[-1, 0, 2 * flip], [0, 1, 0]]), (im.shape[1], im.shape[0]), borderMode=cv2.BORDER_REFLECT); m = cv2.GaussianBlur(cv2.dilate(mask.astype(np.float32), np.ones((5, 5))), (0, 0), 2.)[..., None]; ring = (cv2.dilate(mask.astype(np.uint8), np.ones((25, 25))) > 0) & (mask == 0); g = np.median(im[ring], 0) / np.maximum(np.median(s[ring], 0), 1); return np.clip(im * (1 - m) + s * np.clip(g, .85, 1.18) * m, 0, 255).astype(np.uint8)
def water(shape, line, w):
    """a mask along the falling water: line of (x, y), w wide"""
    m = np.zeros(shape[:2], np.uint8); cv2.polylines(m, [np.int32(line)], False, 1, w); return m
def light(im, box, c):
    """turned to linear light so that the box (x0, y0, x1, y1) has the colour c"""
    l = LIN[im[..., ::-1]]; x0, y0, x1, y1 = box; g = np.array(c) / np.median(l[y0:y1, x0:x1].reshape(-1, 3), 0); return l, g
def pieces(show=False):
    o = {}; W45 = np.array((.70, .70, .685))
    # 45 and 43 from the picture that looks down (3834)
    w = dry(rect(P34, 'a45l', P45w, 2.0, -6.1, 6.1, -4.0)); l, g34 = light(w, (60, 60, 200, 110), W45); o['t45w'] = ((2.0, -6.1, 6.1, -4.0), l * g34); print('gain 3834', g34.round(2))
    v = dry(rect(P34, 'a45l', P45v, 2.0, -9.0, 6.1, -6.7)); o['t45v'] = ((2.0, -9.0, 6.1, -6.7), LIN[v[..., ::-1]] * g34); b = dry(rect(P34, 'a45l', P45b, 2.0, -7.1, 6.1, -5.7), 3); o['t45b'] = ((2.0, -7.1, 6.1, -5.7), LIN[b[..., ::-1]] * g34)
    a = dry(rect(P34, 'a43l', P43, -2.0, -9.95, 2.2, -3.3)); s = -int(.3 * U); L = [(131, 0), (150, 190), (143, 275), (150, 330), (168, 520), (172, 590), (186, 740), (200, 869)]; L = [(x, y + s) for x, y in L]; m = water(a.shape, L, 46); y = int((-3.3 + 6.55) * U); up, lo = m.copy(), m.copy(); up[y:] = 0; lo[:y] = 0; a = patchup(a, up, 217); a = patchup(a, lo, 204); m = np.zeros(a.shape[:2], np.uint8); [cv2.line(m, p_, q_, 255, w_) for p_, q_, w_ in (((0, 636), (533, 681), 7), ((0, 746), (533, 789), 15), ((0, 768), (533, 800), 6), ((77, 755), (176, 840), 7), ((230, 838), (330, 775), 5))]; a = cv2.inpaint(a, m, 4, cv2.INPAINT_TELEA); o['t43'] = ((-2.0, -9.95, 2.2, -3.3), LIN[a[..., ::-1]] * g34)
    mix = [(zy('a45l', *p), q) for p, q in P45v] + [(zy('a47', *p), q) for p, q in P47]; w7 = dry(rect(P34, None, mix, 6.1, -9.2, 9.75, -5.9)); o['t47'] = ((6.1, -9.2, 9.75, -5.9), LIN[w7[..., ::-1]] * g34); h7 = dry(rect(P34, 'a47', P47h, 6.0, -5.4, 8.3, -3.75)); o['t47h'] = ((6.0, -5.4, 8.3, -3.75), LIN[h7[..., ::-1]] * g34)
    # 49: what the picture has of it; the rest, blurred, from the film, turned to the same yellow
    n9 = dry(rect(P34, 'a49u', P49, 9.6, -8., 15.2, -.9)); out = cv2.dilate(((n9[..., 0] > 150) & (n9[..., 1] < 90) & (n9[..., 2] > 150)).astype(np.uint8), np.ones((9, 9))) > 0; f9 = film['a49u']; f9 = cv2.resize(f9[int(2.4 / 9.5 * len(f9)):], (n9.shape[1], n9.shape[0]), interpolation=cv2.INTER_CUBIC); a, b = LIN[n9[..., ::-1]] * g34, LIN[f9[..., ::-1]]; X = lambda z: int((z - 9.6) * U); Y = lambda y: int((-.9 - y) * U)
    box = (slice(Y(-3.95), Y(-4.2)), slice(X(11.6), X(12.6))); g = np.median(a[box].reshape(-1, 3), 0) / np.median(b[box].reshape(-1, 3), 0); lum = (b * g) @ np.array((.3, .59, .11), np.float32); hue = np.array((1.42, .93, .28), np.float32); b = np.clip(b * g * .25 + lum[..., None] * hue * .85, 0, .86); m = out.astype(np.float32); m[Y(-6.95):, X(11.35):] = 1; m[:Y(-1.45)] = 1; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 5.)[..., None]; c9 = a * (1 - m) + b * m; c9 = c9 * np.array((.98, 1.02, 1.25), np.float32); o['t49'] = ((9.6, -8., 15.2, -.9), c9); print('49 film', g.round(2))
    # the upper storeys from the level one (3833)
    c = dry(rect(P33, 'a45u', P45r, 2.35, -3.93, 6.15, -3.3)); l, g33 = light(c, (40, 48, 330, 72), W45); print('gain 3833', g33.round(2)); o['t45r'] = ((2.35, -3.93, 6.15, -3.3), l * g33)
    r = dry(rect(P33, 'a43u', P43r, -2.0, -3.6, 2.2, -2.3)); m = water(r.shape, [(140, 0), (148, 60), (155, 120), (175, 162)], 44); up, lo = m.copy(), m.copy(); up[112:] = 0; lo[:112] = 0; r = patchup(r, up, 97); r = patchup(r, lo, 150); o['t43r'] = ((-2.0, -3.6, 2.2, -2.3), LIN[r[..., ::-1]] * g33)
    p = dry(rect(P33, 'a43u', P43p, -2.0, -1.0, 2.2, .75)); p = patchup(p, water(p.shape, [(88, -20), (96, 60), (108, 130), (118, 220)], 44), 0, flip=int(2.0 * U) + 1); o['t43p'] = ((-2.0, -1.0, 2.2, .75), LIN[p[..., ::-1]] * g33)
    d = dry(rect(P33, 'a41u', P41, -5.9, -4.42, -1.9, 1.35)); hid = (d == (255, 0, 255)).all(2); hid = cv2.dilate(hid.astype(np.uint8), np.ones((3, 9))) > 0; hid[:, :147] = True; mid = (( -5.9 + 109.4 / 52.) + 5.9) * U; f = cv2.warpAffine(d, np.float64([[-1, 0, 2 * mid], [0, 1, 0]]), (d.shape[1], d.shape[0])); d = np.where(hid[..., None], f, d); edge = 44; d[:, :edge] = d[:, edge:2 * edge][:, ::-1]; e = dry(rect(P33, 'a41u', P41u, -5.22, 1.3, -1.6, 5.95))
    # the band of windows below, twice more: the same again, one storey and two down
    top, st = 1.35, 2.72; n = d.shape[0]; y0 = int((top + 1.27) * U); band = d[y0:int((top + 3.88) * U)]; k = cv2.resize(band, (d.shape[1], int(st * U)), interpolation=cv2.INTER_AREA); full = np.vstack([d[:y0], k, k, k]); wall = lambda y, h, w, x=196: full[y:y + h, x:x + w].copy()
    for y, h, sides in ((222, 100, 'L'), (560, 104, 'L'), (900, 104, 'LR'), (1238, 104, 'LR')):                 # the machines the film no longer shows
        if 'L' in sides: q = wall(y, h, 110); full[y:y + h, 44:154] = q
        if 'R' in sides: q = wall(y, h, 116); full[y:y + h, 382:498] = q
    n_ = full.shape[0]; pl = np.vstack([full[312:342, 200:246]] * (n_ // 30 + 1))[:n_]; full[:, :46] = pl; o['t41'] = ((-5.9, top - full.shape[0] / U, -1.9, top), LIN[full[..., ::-1]] * g33); o['t41u'] = ((-5.22, 1.3, -1.6, 5.95), LIN[e[..., ::-1]] * g33)
    return o
def pack(o, W=2048, pad=4):
    x = y = sh = 0; at = {}; it = sorted(o.items(), key=lambda q: -q[1][1].shape[0])
    # shelves, each filled from the tallest down
    left = it[:]; 
    while left:
        x = 0; sh = left[0][1][1].shape[0] + 2 * pad; row = []; k = 0
        while k < len(left):
            n, (b, l) = left[k]; h, w = l.shape[:2]
            if x + w + 2 * pad <= W:
                yy = y; at[n] = (x + pad, yy + pad, w, h); left.pop(k); below = h + 2 * pad
                # what still goes under it on this shelf
                j = 0
                while j < len(left):
                    m, (b2, l2) = left[j]
                    if l2.shape[1] <= w and below + l2.shape[0] + 2 * pad <= sh: at[m] = (x + pad, yy + below + pad, l2.shape[1], l2.shape[0]); below += l2.shape[0] + 2 * pad; left.pop(j)
                    else: j += 1
                x += w + 2 * pad
            else: k += 1
        y += sh
    H = int(np.ceil(y / 64) * 64); S = np.full((H, W, 3), .35, np.float32)
    for n, (b, l) in o.items(): x, y, w, h = at[n]; S[y - pad:y + h + pad, x - pad:x + w + pad] = cv2.copyMakeBorder(np.clip(l, .003, .86).astype(np.float32), pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    return S, at
def night(S, at, ext):
    """which panes are lit in the evening (row10_e): laid over the dark of the glass"""
    H, W = S.shape[:2]; E = np.zeros((H, W, 3), np.float32); w, c, y = (255, 206, 140), (225, 236, 255), (255, 180, 90); lum = S.mean(2) ** .45
    for n, z0, y0, z1, y1, col in (('t41', -5.3, -.35, -4.7, .75, w), ('t41', -4.65, -2.95, -2.2, -1.5, c), ('t41', -3.0, -8.4, -2.2, -6.9, w), ('t43', -1.4, -8.8, 1.8, -6.55, y), ('t43', .75, -6.05, 1.75, -4.75, w), ('t45w', 4.75, -5.75, 5.6, -4.7, w), ('t45v', 2.2, -8.1, 3.1, -7.1, w)):
        a, b, c1, d = ext[n]; x, yy, w_, h = at[n]; X0, X1 = int(x + (z0 - a) / (c1 - a) * w_), int(x + (z1 - a) / (c1 - a) * w_); Y0, Y1 = int(yy + (d - y1) / (d - b) * h), int(yy + (d - y0) / (d - b) * h); g = lum[Y0:Y1, X0:X1]; k = np.clip((.55 - g) * 3.4, 0, 1); k = cv2.GaussianBlur(k, (0, 0), 1.); t = np.linspace(1, .6, Y1 - Y0)[:, None]; E[Y0:Y1, X0:X1] = np.array(col, np.float32) * (k * t * (.6 + .9 * g))[..., None]
    e = cv2.resize(E, (W // 2, H // 2), interpolation=cv2.INTER_AREA); cv2.imwrite('/home/claude/vb/make/tex/row10_e.webp', np.clip(e, 0, 255)[..., ::-1].astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 78]); return E
if __name__ == '__main__':
    o = pieces(); S, at = pack(o); im = enc(S); cv2.imwrite('/home/claude/vb/make/tex/row10.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 82]); json.dump(dict(size=[S.shape[1], S.shape[0]], at=at, ext={n: b for n, (b, l) in o.items()}), open('/home/claude/vb/make/pic/row10.json', 'w')); import os; print(S.shape, os.path.getsize('/home/claude/vb/make/tex/row10.webp') // 1000, 'kB'); E = night(S, at, {n: b for n, (b, l) in o.items()}); cv2.imwrite('/home/claude/vb/sheets/row10.jpg', np.hstack([im[..., ::-1], np.clip(E[..., ::-1], 0, 255).astype(np.uint8)]), [1, 88])
