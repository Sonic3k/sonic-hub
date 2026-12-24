"""python3 see_squares.py folder x0,z0,x1,z1 scale out.jpg : the squares as tiles.py left them, from straight above: ground by kind, houses by height and by the role of each side, walls, trees, poles"""
import sys, numpy as np, cv2, pack
def main(d, box, k, out):
    x0, z0, x1, z1 = [float(v) for v in box.split(',')]; k = float(k); im = np.full((int((z1 - z0) * k), int((x1 - x0) * k), 3), (205, 214, 220), np.uint8); f = lambda p: np.round((np.asarray(p, float) - [x0, z0]) * k * 16).astype(np.int32)
    COL = {0: (110, 110, 110), 1: (185, 200, 215), 2: (140, 160, 175), 3: (110, 185, 120), 4: (220, 180, 120), 5: (150, 210, 160)}; T = list(pack.walk(d, lambda i, j: i * 200 < x1 and i * 200 + 200 > x0 and j * 200 < z1 and j * 200 + 200 > z0))
    for t in T:
        O = np.array([t['i'], t['j']]) * 200.; p = t['gp'].reshape(-1, 2) / 100. + O; at = np.r_[0, np.cumsum(t['gn'].astype(int))]
        k0 = 0
        for a, n in t['gt'].reshape(-1, 2).astype(int):             # (a kind, and how many rings it has: outlines and holes)
            if n: cv2.fillPoly(im, [f(p[at[q]:at[q + 1]]) for q in range(k0, k0 + n)], COL.get(a & 15, (205, 214, 220) if a == 8 else (200, 120, 200)), cv2.LINE_AA, 4)
            k0 += n
    for t in T:
        O = np.array([t['i'], t['j']]) * 200.; p = t['hp'].reshape(-1, 2) / 100. + O; at = np.r_[0, np.cumsum(t['hn'].astype(int))]
        for q in range(len(t['hn'])): P = p[at[q]:at[q + 1]]; v = int(np.clip(90 + t['hh'][q] / 100. * 6, 90, 250)); cv2.fillPoly(im, [f(P)], (v, v - 20, v - 50), cv2.LINE_AA, 4); [cv2.line(im, tuple(int(e) for e in f(P)[a]), tuple(int(e) for e in f(P)[(a + 1) % len(P)]), {0: (90, 90, 90), 1: (60, 60, 60), 2: (0, 0, 230), 3: (0, 140, 255)}[int(t['hr'][at[q] + a])], 1 if t['hr'][at[q] + a] < 2 else 2, cv2.LINE_AA, 4) for a in range(len(P))]
        p = t['fp'].reshape(-1, 2) / 100. + O; at = np.r_[0, np.cumsum(t['fn'].astype(int))]; [cv2.polylines(im, [f(p[at[q]:at[q + 1]])], False, (200, 0, 160), 2, cv2.LINE_AA, 4) for q in range(len(t['fn']))]
        for w, c, r in (('tp', (20, 120, 20), 1.2), ('sp', (30, 30, 200), .5)): [cv2.circle(im, tuple(int(e) for e in f(q)), int(r * k * 16), c, -1, cv2.LINE_AA, 4) for q in t[w].reshape(-1, 2) / 100. + O] if len(t[w]) % 2 == 0 else None
    cv2.imwrite(out, im)
if __name__ == '__main__': main(*sys.argv[1:5])
