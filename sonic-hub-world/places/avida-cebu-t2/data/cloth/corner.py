"""The corner of his bed by the wall, on the morning of 22/11/2020: the left pillow, a hemmed corner of the top sheet that lies there by itself, and his towel, folded. Only IMG_4539 shows them whole, so
how high each point of them lies cannot be found as the crumpled sheet's was (heap.py). But where a thing meets the bed, the line of sight meets the bed; the pillow is one of 51 × 66 cm in a case whose hem is a
hand wide, and with its edges put on their lines of sight at the heights below its mouth comes out 51 cm wide, its side 65 cm long and its hem 10 cm deep all along; and cloth between its edges bends no more
than it must. What the picture shows is then laid on them, as on the crumpled sheet, and on what is to be seen of the third pillow, behind, whose shape is scenes.py's.

    python3 corner.py <folder with the photographs> <cams.json>     → build/corner.npz: for each its points, `…_seen`, what the photograph shows on it, `…_ok`, where it shows it at all, `…_square`, how squarely it looked at it

Run after scenes.py and before heap.py, whose sheet has its left end on this pillow. GUESSED: the sides that look away from him (towards the wall, the window, and down)."""
import json, os, sys
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator, RBFInterpolator
from heap import BED, BUILD, NAMES, View, fine, on, own
from scenes import BACK, laid, load

# points of IMG_4539 (the lens taken out), and how high over the bed each lies
MOUTH = [(243, 1151.6, .004), (255, 1153, .006), (275, 1156, .006), (295, 1159.2, .006), (315, 1162.4, .006), (335, 1166, .006), (355, 1168.2, .006), (375, 1168.2, .007)]          # the case's open end, from the wall to the room
SEAM = [(255, 1123, .082), (262, 1118.6, .09), (269, 1117, .095), (281, 1117.6, .097), (295, 1119.6, .098), (315, 1121, .1), (327, 1124, .1), (339, 1128, .097), (355, 1136, .09), (375, 1140.6, .08)]          # where its hem starts
WALL = [(255, 1123, .082), (269, 1115, .102), (289, 1106.2, .112), (315, 1096, .127), (335, 1087, .139), (355, 1077.2, .152), (375, 1072.6, .153), (383.4, 1067.2, .156)]          # its outline along the wall, to the corner that stands up
WALL_ = [(.182, 1.617), (.178, 1.59), (.183, 1.52), (.195, 1.42), (.214, 1.325), (.238, 1.235), (.263, 1.16), (.281, 1.112)]          # (and its edge there, on the bed's plan)
FAR = [(383.4, 1067.2, .156), (396, 1071, .149), (415, 1078, .134), (435, 1085, .118)]                      # its closed end, as far as the crumpled sheet leaves it to be seen …
FAR_ = [(.281, 1.112), (.336, 1.13), (.409, 1.153), (.482, 1.168), (.60, 1.196), (.655, 1.21)]              # (… and beyond that)
SIDE = [(375, 1140.6, .08), (389, 1146.4, .055), (403, 1151.2, .033), (415, 1153.6, .018), (423.4, 1149.6, .012)]          # its side towards the room: from the hem's end to a small ear of the case,
SIDE_ = [(.677, 1.545, .012), (.670, 1.49, .012), (.660, 1.43, .012), (.650, 1.36, .02), (.650, 1.28, .035), (.655, 1.21, .055)]                   # then along the bed
PILLOW = [(243, 1152), (255, 1122.5), (262, 1118), (269, 1114.5), (289, 1105.5), (315, 1095.5), (335, 1086.5), (355, 1076.5), (375, 1072.5), (378, 1069.5), (383, 1067), (396, 1070.5), (415, 1077.5), (435, 1084.5), (426, 1092), (423.5, 1101), (429, 1114), (440, 1122.5), (450, 1127),
          (447, 1138), (439, 1143), (431, 1147), (424, 1152), (423, 1155), (414, 1160), (400, 1157), (389, 1161), (378, 1167), (374, 1168), (355, 1168), (315, 1162.5), (275, 1156)]          # what is to be seen of it
BEHIND = [(396, 1071), (403, 1068), (415, 1062), (423, 1056), (430, 1052), (437, 1050.4), (455, 1051), (475, 1052), (495, 1053.4), (515, 1054.6), (537, 1056), (552, 1059), (560, 1063.4), (540, 1065.4), (500, 1065.4), (471, 1070), (446, 1080.4), (436, 1085.6), (415, 1077.4)]          # and of the one behind it
# the hemmed corner: round at its closed end, its mouth open towards the room: over it (a line of sight for each step), its lip, and the far lip of the mouth with the tucks of the hem inside
CUFF = dict(top=[(440, 1150), (445, 1141), (453, 1135), (463, 1132), (473, 1133), (481, 1136), (488.6, 1141)], foot=[(440, 1150), (443, 1152.5), (451, 1157), (457.4, 1158), (463, 1153), (471, 1151), (477, 1146), (483, 1142.2), (488.6, 1141)],
            e=[(440, 1150, .012), (445, 1141, .036), (453, 1135, .046), (463, 1132, .05), (473, 1133, .05), (481, 1136, .047), (488.6, 1141, .04), (443, 1152.5, .004), (451, 1157, .003), (457.4, 1158, .003), (463, 1153, .013), (471, 1151, .021), (477, 1146, .032), (483, 1142.2, .037), (458, 1146, .036), (468, 1142, .044)])
CUFF_IN = dict(top=[(456, 1158), (463, 1152), (471, 1150), (477, 1145), (483, 1141.4), (488.6, 1140.4)], foot=[(456, 1158.4), (462, 1160.4), (475, 1160.6), (487, 1156.6), (488.6, 1150)],
            e=[(456, 1158.2, .003), (463, 1152, .006), (471, 1150, .008), (477, 1145, .012), (483, 1141.4, .016), (488.6, 1140.4, .02), (462, 1160.4, .003), (475, 1160.6, .003), (487, 1156.6, .008), (488.6, 1150, .014)])
TOWEL = dict(top=[(339, 1176), (342, 1171), (347, 1169), (363, 1167.6), (375, 1168), (380, 1163), (388, 1159), (396, 1157), (402, 1159), (415, 1162), (435, 1163), (455, 1164), (473, 1166), (483, 1169), (487.4, 1174), (489, 1178), (495, 1180.6), (501, 1186), (502.6, 1191)],
             foot=[(339, 1176), (343, 1184), (351, 1189), (371, 1195), (395, 1201), (415, 1205), (427, 1206), (435, 1204), (451, 1200.6), (475, 1197.4), (490, 1195.6), (500, 1195), (502.6, 1191)],
             e=[(339, 1176, .016), (343, 1184, .001), (351, 1189, .001), (371, 1195, .001), (395, 1201, .001), (415, 1205, .001), (427, 1206, .001), (435, 1204, .001), (451, 1200.6, .001), (475, 1197.4, .001), (490, 1195.6, .001), (500, 1195, .001), (502.6, 1191, .008),
                (343, 1173, .028), (355, 1179, .029), (370, 1183, .031), (385, 1186, .033), (400, 1188, .035), (415, 1190, .036), (424, 1191, .037), (347, 1169, .031), (363, 1167.6, .030), (375, 1168, .028), (380, 1163, .041), (388, 1159, .048), (396, 1157, .052), (402, 1159, .051), (415, 1162, .047), (435, 1163, .046), (455, 1164, .046), (473, 1166, .047), (483, 1169, .044), (487.4, 1174, .039),
                (370, 1175, .036), (388, 1168, .048), (390, 1178, .042), (410, 1172, .048), (410, 1181, .043), (430, 1170, .048), (430, 1180, .044), (450, 1169, .048), (437, 1184, .042), (445, 1181, .043), (454, 1176, .046), (470, 1174, .046), (484, 1177, .038), (432, 1193, .024), (445, 1192, .017), (460, 1190, .017), (475, 1189, .018), (490, 1187, .018), (500, 1186, .017), (450, 1184, .031), (470, 1181, .033), (486, 1180.6, .031)])
NS, HEM, BODY, BELLY = 61, 9, 37, .045                                              # points across the pillow, along its hem, along the rest; how far it bellies up
LEFT = np.s_[4:, 4:4 + NS]                                                   # (of the pillow's grid: its upper side alone)
ease = lambda x: (lambda c: c * c * (3 - 2 * c))(np.clip(x, 0, 1)); A = lambda *q: np.array(q, float)


def along(P, n):
    """a smooth line through points of the room, n points evenly along it"""
    P = np.asarray(P, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); c = PchipInterpolator(d / d[-1], P, axis=0); q = c(np.linspace(0, 1, 2001)); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); return c(np.interp(np.linspace(0, 1, n) * L[-1], L, np.linspace(0, 1, 2001)))


def pillow(V):
    """the pillow's upper side as a grid: rows from down behind its closed end to the mouth of its case, columns from under its side by the wall to under the one towards the room (LEFT: which of them are on top of it)"""
    met = lambda q: [on(V, V.rays(A(u), A(v)), A(e))[0] for u, v, e in q]; laid = lambda q: [A(x, BED + e, z) for x, z, e in q]; mouth, seam, side = along(met(MOUTH), NS), along(met(SEAM), NS), along(met(SIDE) + laid(SIDE_), BODY); hw, hf = [q[2] for q in WALL], [q[2] for q in FAR] + [.09, .055]
    s, t = np.meshgrid(np.linspace(0, 1, NS), np.linspace(0, 1, BODY)); a, b = s[..., None], t[..., None]; near = a ** 5                      # (the ear is its side's alone)
    for turn in range(8):                                              # (what bellies up stands over the edges: they are let down until the outline is the picture's)
        W, F = [along(laid([(*q, h) for q, h in zip(p, hs)]), n) for p, hs, n in ((WALL_, hw, BODY), (FAR_, hf, NS))]; straight = seam[-1] * (1 - b[:, 0]) + F[-1] * b[:, 0]
        P = (1 - b) * seam + b * F + (1 - a) * W[:, None] + a * straight[:, None] + near * (side - straight)[:, None] - ((1 - a) * (1 - b) * seam[0] + a * (1 - b) * seam[-1] + (1 - a) * b * F[0] + a * b * F[-1]); P[..., 1] += BELLY * (4 * s * (1 - s)) ** .6 * (4 * t * (1 - t)) ** .55; q = np.stack(V.at(P), -1).reshape(-1, 2)
        for h, line in ((hw, WALL), (hf, FAR)):
            line = np.array([p[:2] for p in line], float)
            for i in range(1, len(line)):
                j, k = max(i - 1, 0), min(i + 1, len(line) - 1); d = line[k] - line[j]; d /= np.linalg.norm(d); n = A(d[1], -d[0]); r = q - line[i]; h[i] = max(h[i] - .7 * (r @ n)[np.abs(r @ d) < 3].max() / 365 / max(-n[1], .4), .03)
        hf[0] = hw[-1]
    f = np.linspace(0, 1, HEM + 1)[:-1, None, None]; full = np.sin(np.pi * f); hem = mouth * (1 - f) + seam * f + full * (A(-.24, .25, .94) * .012 + A(.034, 0, 0) * ease((s[0] - .8) / .2)[:, None]); P = np.concatenate([hem, P])
    # its side by the wall, down to the bed; under the one towards the room; and behind its closed end, down on the pillow there
    a = (np.arange(4, 0, -1) / 4 * np.pi / 2)[None, :, None]; L = P[:, :1]; left = L + A(-.97, 0, -.23) * .02 * np.sin(a) - A(0, 1, 0) * (np.maximum(L[..., 1:2] - BED - .006, 0) * (1 - np.cos(a)))
    R = P[:, -1:]; a = np.array([.4, .75, 1])[None, :, None]; right = R - A(.055, 0, 0) * a - A(0, 1, 0) * (np.maximum(R[..., 1:2] - BED - .005, 0) * a ** .7); P = np.concatenate([left, P, right], 1)
    E = P[-1:]; a = (np.arange(1, 5) / 4 * np.pi / 2)[:, None, None]; back = E + A(.22, 0, -.975) * .022 * np.sin(a) - A(0, 1, 0) * (np.maximum(np.minimum(E[..., 1:2] - BED - .006, .075), 0) * (1 - np.cos(a))); return np.concatenate([P, back])[::-1]


def relief(V, top, foot, e, nx, ny, back, d):
    """what the picture shows between two lines, as high as the points `e` say: columns from the left to the right, rows from over its crest (`back` of them, down to the bed again within d metres behind it: [(where, how far)]) to its foot"""
    top, foot, e = [np.array(q, float) for q in (top, foot, e)]; us = np.linspace(top[0, 0], top[-1, 0], nx); a, b = [PchipInterpolator(q[:, 0], q[:, 1])(us) for q in (top, foot)]; v = a + (np.maximum(b, a) - a) * np.linspace(0, 1, ny)[:, None]; u = np.broadcast_to(us, v.shape); sc = A(1, 1.6)
    h = np.maximum(RBFInterpolator(e[:, :2] * sc, e[:, 2], kernel='thin_plate_spline', smoothing=.02)(np.stack([u, v], -1).reshape(-1, 2) * sc).reshape(v.shape), .001); P = on(V, V.rays(u, v), h)
    if not back: return P, u, v
    d = np.interp(us, *zip(*d))[:, None]; w = P[0] - V.p; w[:, 1] = 0; w /= np.linalg.norm(w, axis=1, keepdims=True); f = (np.arange(back, 0, -1) / back * np.pi / 2)[:, None, None]; H = np.maximum(P[0, :, 1:2] - BED - .002, 0); return np.concatenate([P[0] + w * (np.minimum(d, .3 * d + H * 2) * np.sin(f)) - A(0, 1, 0) * (H * (1 - np.cos(f))), P]), u, v


def seen(V, P, inside):
    """what the photograph shows on a grid (heap.py: fine), as light (its order of colours, blue first); where it does (0 … 1): inside the outline and turned to him; and how squarely"""
    lin = lambda im: np.where(im <= 10.31, im / 255 / 12.92, ((np.maximum(im, 0) / 255 + .055) / 1.055) ** 2.4)
    Q = fine(P); a, b = V.at(Q); im = lin(cv2.remap(V.im, own(a), own(b), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float64)); N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); D = P - V.p; q = (N * D).sum(-1) / (np.linalg.norm(N, axis=2) * np.linalg.norm(D, axis=2) + 1e-12); q *= np.sign(np.median(q[np.abs(q) > .2]))
    m = np.zeros(V.grey.shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(inside, float) * 16).astype(int)], 255, cv2.LINE_AA, 4); m = cv2.remap(m, own(a), own(b), cv2.INTER_LINEAR) / 255.; ok = np.clip((fine(q) - .02) / .1, 0, 1) * np.clip((m - .5) * 2, 0, 1); return im.astype(np.float32), ok.astype(np.float32), np.clip(fine(np.abs(q)), 0, 1).astype(np.float32)


if __name__ == '__main__':
    C = json.load(open(sys.argv[2])); V = View(sys.argv[1], C['IMG_' + NAMES[2]], NAMES[2]); out = {}; P = pillow(V); w = lambda a: np.linalg.norm(np.diff(a, axis=0), axis=1).sum(); q = P[LEFT][::-1]; n = NS
    print('the pillow: its mouth %.1f cm, its side by the wall %.1f, along its middle %.1f, its hem %.1f; %.1f cm high' % tuple(100 * v for v in (w(q[0]), w(q[:, 0]), w(q[:, n // 2]), w(q[:HEM + 1, n // 2]), q[..., 1].max() - BED)))
    lower = np.array([x for x in ((.150, 1.648), (.30, 1.688), (.46, 1.736), (.60, 1.768), (.641, 1.766), (.663, 1.70), (.690, 1.655), (.668, 1.58), (.655, 1.50))]); s, t = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 9)); front = np.array([np.interp(s[0], np.linspace(0, 1, 5), lower[:5, k]) for k in (0, 1)]).T; edge = np.array([np.interp(t[:, 0], np.linspace(0, 1, 5), lower[4:, k]) for k in (0, 1)]).T
    u = front[None] + (edge - edge[0])[:, None] * s[..., None] ** 2 + A(.05, -.27) * t[..., None] * (1 - s[..., None] ** 2); out['left_under'] = np.stack([u[..., 0], np.full(s.shape, BED + .0035), u[..., 1]], -1).astype(np.float32)
    for name, P, inside in [('left', P, PILLOW)] + [(k, relief(V, q['top'], q['foot'], q['e'], *g)[0], q['top'] + q['foot'][::-1]) for k, q, g in (('cuff', CUFF, (25, 13, 5, [(440, .09), (489, .09)])), ('cuff_in', CUFF_IN, (21, 9, 0, None)), ('towel', TOWEL, (49, 21, 5, [(339, .03), (363, .05), (376, .065), (384, .045), (396, .03), (503, .03)])))]:
        out[name] = P.astype(np.float32); out[name + '_seen'], out[name + '_ok'], out[name + '_square'] = seen(V, P, inside); print(name, P.shape, 'its picture', out[name + '_seen'].shape, 'seen of it: %d %%' % (100 * out[name + '_ok'].mean()))
    out['pillow_top2_seen'], out['pillow_top2_ok'], out['pillow_top2_square'] = seen(V, laid(load('pillows')['top2'] + BACK), BEHIND); print('of the pillow behind them, let fall by scenes.py: %d %%' % (100 * out['pillow_top2_ok'].mean()))
    np.savez_compressed(os.path.join(BUILD, 'corner.npz'), **out)
