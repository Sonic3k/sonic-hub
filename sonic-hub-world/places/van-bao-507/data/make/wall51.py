"""the blind side of house 51 out of his own photograph of 23 January 2012 (IMG_7995): laid straight, the wires taken off, the lower part that a banner hides left out → tex/wall51.webp"""
import sys; sys.path.insert(0, '/home/claude/vb/geo'); import numpy as np, cv2; from scipy.optimize import least_squares
from PIL import Image
im = cv2.imread('/home/claude/vb/full/082ef1_2560_IMG_7995.JPG'); K = 2560 / 1500; g = -13.4; FL = .994 * 1500
O = [((29.76, g + 2.2, 20.5), (650, 582)), ((29.76, g, 20.5), (650, 800)), ((28.12, g + 1.9, 23.66), (957, 607)), ((28.12, g, 23.66), (957, 772)), ((29.52, g + 2.2, 16.76), (403, 580)), ((29.52, g, 16.76), (403, 850)), ((31.45, -3.35, 24.35), (740, 6)), ((27.86, g, 24.5), (1008, 752))]
def pose(p):
    a, b, r = np.radians(p[3:6]); f = np.array([np.sin(a) * np.cos(b), np.sin(b), -np.cos(a) * np.cos(b)]); s = np.array([np.cos(a), 0, np.sin(a)]); u = np.cross(s, f); return np.array(p[:3]), s * np.cos(r) + u * np.sin(r), u * np.cos(r) - s * np.sin(r), f
def px(P, p): c, s, u, f = pose(p); v = np.array(P, float) - c; z = v @ f; return np.array([750 + FL * (v @ s) / z, 562.5 - FL * (v @ u) / z])
r = least_squares(lambda p: np.concatenate([(px(P, p) - np.array(q)) / 6 for P, q in O] + [[(p[1] + 11.85) / .1]]), [20.3, -11.85, 8.9, 138, 3, 0], loss='soft_l1'); p = r.x; print(np.round(p, 2), [np.round(px(P, p) - np.array(q)).tolist() for P, q in O])
if __name__ == '__main__':
    np.save('/home/claude/vb/geo/p7995.npy', p); X0, X1, Y0, Y1, Z = 31.48, 36.4, -8.2, -3.30, 24.35; q = np.float32([px((x, y, Z), p) * K for x, y in ((X1, Y1), (X0, Y1), (X0, Y0), (X1, Y0))]); print(np.round(q / K)); W = 768; H = np.float32([[0, 0], [W, 0], [W, W], [0, W]])
    o = cv2.warpPerspective(im, cv2.getPerspectiveTransform(q, H), (W, W), flags=cv2.INTER_AREA)
    cv2.imwrite('/home/claude/vb/sheets/w51.jpg', o)
    a = o.astype(np.float32); y_ = cv2.cvtColor(o, cv2.COLOR_BGR2GRAY); bh = cv2.morphologyEx(y_, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
    m = (bh > 34).astype(np.uint8); n, lab, st, _c = cv2.connectedComponentsWithStats(m, connectivity=8); keep = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, h, s = st[i]
        if max(w, h) > 90 and s / (w * h) < .45: keep[lab == i] = 1
    for l in cv2.HoughLinesP(m * 255, 1, np.pi / 360, 60, minLineLength=110, maxLineGap=26).reshape(-1, 4): cv2.line(keep, tuple(int(v) for v in l[:2]), tuple(int(v) for v in l[2:]), 1, 5)
    keep = cv2.dilate(keep, np.ones((7, 5), np.uint8)); keep[700:, 590:] = 1; keep[:210, :22] = 1                       # the wires, a twig, the corner of a window's hood
    f = a.copy(); H_ = W
    for x in range(W):                                          # each gap takes what lies above and below it
        c = np.flatnonzero(keep[:, x]);
        if not len(c): continue
        for r_ in np.split(c, np.flatnonzero(np.diff(c) > 1) + 1):
            y0, y1 = r_[0] - 1, r_[-1] + 1; L = len(r_)
            for j, yy in enumerate(r_):
                up, dn = max(y0 - (yy - y0) + 0, 0) if y0 >= 0 else None, min(y1 + (y1 - yy), H_ - 1) if y1 < H_ else None; t = (j + 1) / (L + 1); u = a[up, x] if up is not None and not keep[up, x] else None; v = a[dn, x] if dn is not None and not keep[dn, x] else None
                f[yy, x] = u * (1 - t) + v * t if u is not None and v is not None else u if u is not None else v if v is not None else a[:, x][keep[:, x] == 0].mean(0)
    b = cv2.GaussianBlur(f, (5, 5), 0); f[keep > 0] = b[keep > 0]
    lo = cv2.GaussianBlur(f, (0, 0), 150); f = f * (lo.mean((0, 1)) / lo) ** .6; f = f * (np.array([190, 196, 200.]) / np.median(f.reshape(-1, 3), 0)); f = np.clip(f, 0, 235).astype(np.uint8); cv2.imwrite('/home/claude/vb/sheets/w51b.jpg', f)
    Image.fromarray(f[..., ::-1]).resize((640, 640), Image.LANCZOS).save('tex/wall51.webp', quality=82); import os; print(os.path.getsize('tex/wall51.webp'))
