"""python3 ngwalk.py <out.js>: where one may walk in the lane and the compound (outlines with holes), the plot they take from the city, how high the ground lies"""
import sys, json, cv2, numpy as np; from ngplan import *; import ngo, ngsan, ngct; from ngsan import arc
S = 12.; A_, O_ = -98., -34.; W, H = int(145 * S), int(98 * S); px = lambda P: np.round((np.array(P, float) - [A_, O_]) * S * 16).astype(np.int32)
im = np.zeros((H, W), np.uint8); fill = lambda P, v: cv2.fillPoly(im, [px(P)], v, cv2.LINE_8, 4)
L = lambda P: [yard(*p) for p in P]
# open ground: the compound inside its walls, the lane between its fronts, the pavement before the shops
fill([(-38.2, 9.6), (-38.3, -.2), (-38.2, -25.1), (40.2, -25.1), (40.2, 58.5), (-15.2, 58.5), (-15.2, 47.2), (-27.0, 42.9), (-38.0, 27.2), (-43.2, 17.), (-42.0, 10.4)], 255)
fill(L([(-1.5, -HW + .30), (front(-HW) + .3, -HW + .30), (front(HW) + .3, HW - .30), (-1.5, HW - .30)]), 255); fill(L([(front(-17.6) + .32, -17.6), (front(-17.6) + 4.2, -17.6), (front(14.4) + 4.2, 14.4), (front(14.4) + .32, 14.4)]), 255)
r = .24
def off(P, d=r):
    P = np.array(P, float); m = np.zeros_like(im); cv2.fillPoly(m, [px(P)], 255, cv2.LINE_8, 4); n = int(round(d * S)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1, 2 * n + 1))) if n else m; im[m > 0] = 0
disc = lambda a, o, q: off([(a + q * np.cos(t), o + q * np.sin(t)) for t in np.linspace(0, 6.28, 16)])
box = lambda a, o, hx, hz, ry: off([(a + x * np.cos(np.radians(ry)) + z * np.sin(np.radians(ry)), o - x * np.sin(np.radians(ry)) + z * np.cos(np.radians(ry))) for x, z in ((-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz))])
# what stands there
off([(A0, OB), (A1, OB), (A1, OF), (18.75, OF), (18.75, 0), (-18.75, 0), (-18.75, OF), (A0, OF)]); off([(CT2[0], CT2[2]), (CT2[1], CT2[2]), (CT2[1], CT2[3]), (CT2[0], CT2[3])]); off([(PORT[0], 25.2), (PORT[1], 25.2), (PORT[1], 28.4), (PORT[0], 28.4)])
for a0, a1, o0, o1 in (ISL_B, ISL_C): q = (o1 - o0) / 2; m = (o0 + o1) / 2; off([*arc((a1 - q, m), q, -90, 90, 9), *arc((a0 + q, m), q, 90, 270, 9)], .05)
off([(-16.6, 13.95), (-17.3, 12.6), (-18.6, 11.95), (-28.0, 9.6), (-30.4, 9.7), (-31.6, 11.4), (-31.4, 14.6), (-29.6, 17.4), (-28.2, 17.7), (-18.4, 15.8), (-17.0, 15.3)], .05)
for a, o in TREES: disc(a, o, .14)
for a, o, t, c, kd in ngsan.CARS: l, w = dict(sedan=(2.22, .88), hatch=(1.88, .84), suv=(2.33, .92), van=(2.4, .93))[kd]; box(a, o, l, w, -t)
for a in (16.8, 17.5, 18.3): box(a, 3.6, .35, .95, 10)
off([(-38.4, -4.6), (-38.4, -.6), (-39.6, -.6), (-39.6, -4.6)]); off([(-39.0, 24.0), (-35.0, 24.), (-34.6, 28.6), (-38.6, 29.)]); off([(41, -26), (43, -26), (43, 60), (41, 60)])
for p in ((-4.95, 4.5), (4.7, 4.5)): pass
# the lane: gate posts, the guard's kerb, motorbikes, the tea seller, posts
for z in (-3.35, 3.35): box(*yard(0, z), .42, .42, LRY)
off(L([(-1.9, -7.0), (.3, -7.0), (.3, -3.8), (-1.9, -3.8)])); off(L([(1.9, -HW), (2.7, -3.12), (14, -HW + .12), (14, -14), (1.5, -14)]), .28)
bikes = (5.6, 6.6, 10.2, 14.8, 15.9, -19.0, -20.0, 22.6, -27.0, -30.6, -31.6, 33.9, -35.6, 39.8, 41.0)
for x in bikes: s = 1 if x > 0 else -1; box(*yard(abs(x), s * (HW - .72)), .34, .92, LRY)
box(*yard(front(2.6) - .4, 2.55), .8, .6, LRY); box(*yard(40.6, 2.1), 1.0, .5, LRY); disc(*yard(front(3.3) + .75, 3.45), .2); disc(*yard(front(HW - .35) + 1.1, HW - .35), .08); disc(*yard(front(-HW + .1) + 1.1, -HW + .1), .08)
for z in (9.6, 14.6, -8.4, -13.4): disc(*yard(front(z) + 2.6, z), .14)
for x, z in ((16.8, 2.62), (13.3, -2.6), (12.9, -2.55), (25.4, -2.65), (8.5, 2.7), (28.6, 2.65), (37.2, -2.7)): disc(*yard(x, z), .3)
# the residents' way in: over the steps, along the passage to the lifts
fill([(-18.3, .15), (-13.5, .15), (-13.5, 2.4), (-18.3, 2.4)], 255); fill([(-16.83, .4), (-14.89, .4), (-14.89, -6.95), (-16.83, -6.95)], 255)
fill([(-2.8, .4), (2.4, .4), (2.4, -2.5), (-2.8, -2.5)], 255); fill([(-4.4, .12), (4.2, .12), (4.2, 3.2), (-4.4, 3.2)], 255); fill([(11., .12), (17.2, .12), (17.2, 2.2), (11., 2.2)], 255)
n, lab, st, _ = cv2.connectedComponentsWithStats((im > 0).astype(np.uint8), connectivity=4); main = lab[int((8.9 - O_) * S), int((-2. - A_) * S)]; im = np.where(lab == main, 255, 0).astype(np.uint8)
cs, hi = cv2.findContours(im, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); R_ = []
for c in cs:
    if cv2.contourArea(c) < 6: continue
    p = cv2.approxPolyDP(c, .9, True).reshape(-1, 2)
    if len(p) < 3: continue
    R_.append([round(float(v), 2) for a, o in p / S + [A_ + .5 / S, O_ + .5 / S] for v in region(a, o)])
X = np.concatenate([np.array(r).reshape(-1, 2) for r in R_]); area = dict(rings=R_, box=[round(float(v), 2) for v in (*X.min(0), *X.max(0))]); print(len(R_), 'rings', sum(len(r) // 2 for r in R_), 'corners', area['box']); cv2.imwrite('/home/claude/nh/shots/walk.png', im)
ring = [lane2region(front(15.4) + .12, 15.4), lane2region(front(15.4) + 3.45, 15.4), lane2region(front(-18.2) + 3.45, -18.2), lane2region(front(-18.2) + .1, -18.2), lane2region(35.6, -16.), lane2region(33., -15.4), lane2region(1.2, -15.6), region(-47.5, 18.), region(-47.5, 27.), region(-31., 51.), region(-15.7, 58.), region(-15.7, 60.), region(41.2, 60.), region(54.5, 48.), region(54.5, -21.), region(41.1, -26.2), region(-39.1, -26.2), lane2region(2.8, 14.8), lane2region(33., 14.8), lane2region(36., 15.4)]
P_ = dict(east=[(-27.6, -20.3), (-27.6, 1.4), *arc((-22.6, 1.75), 5., 180, 90, 5), (26.6, KE), *arc((26.6, 2.05), 4.7, 90, 0, 6), (31.3, -21.4), (-27.6, -21.4)], west=[(-9.2, 58), (-9.2, 26.2), *arc((-4.2, KW + 5.), 5., 180, 270, 5), (26.2, KW), *arc((26.2, KW + 5.), 5., 270, 360, 5), (31.2, 58)])
f = lambda P: [round(float(v), 2) for p in P for v in p]; c = region(0, 0); s0 = region(8., 9.0)
open(sys.argv[1], 'w').write('/* Made by data/city/nang-huong/ngwalk.py: the plot taken from the city, where one may walk on it (region metres), the pavements (the compound\'s own metres: a along the tower, o out from it). */\n'
 f'export const RING = {json.dumps(f(ring), separators=(",", ":"))};\nexport const WALK = [[{s0[0] - .5:.2f},{s0[1] - .5:.2f},{s0[0] + .5:.2f},{s0[1] + .5:.2f}], {json.dumps(area, separators=(",", ":"))}];\nexport const EYES = {json.dumps({q: [round(float(v), 2) for v in region(*p)] for q, p in EYES.items()}, separators=(",", ":"))};\nexport const PAVED = {json.dumps([f(p) for p in P_.values()], separators=(",", ":"))};\n')
for n, p in dict(mouth=(front(0) + 5.2, -.6), lane=(26., .3), gate=(-3.5, .2)).items(): print(n, [round(v, 1) for v in lane2region(*p)])
for n, p in dict(court=(-9.5, 18.3), door=(-15.9, 4.6), lift=(-15.85, -6.2), liftdoor=(-16.2, -7.3), door_out=(-15.9, -4.6)).items(): print(n, [round(v, 2) for v in region(*p)])
