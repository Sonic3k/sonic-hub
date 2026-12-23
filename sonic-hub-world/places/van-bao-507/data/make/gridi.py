"""python3 gridi.py out img[:x0,y0,x1,y1] …: pictures (or parts, enlarged) with their pixels numbered along the edges → sheets/h/<out>_<i>.jpg"""
import sys, cv2, numpy as np
for i, a in enumerate(sys.argv[2:]):
    p, _, r = a.partition(':'); f = cv2.imread(p); h, w = f.shape[:2]; x0, y0, x1, y1 = [int(float(v)) for v in r.split(',')] if r else (0, 0, w, h); z = min(1600 / (x1 - x0), 1300 / (y1 - y0))
    c = cv2.resize(f[y0:y1, x0:x1], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); st = 100 if x1 - x0 > 700 else 50 if x1 - x0 > 350 else 20 if x1 - x0 > 130 else 10; l = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).mean(); c = cv2.convertScaleAbs(c, alpha=min(2.2, 115 / max(l, 20)))
    for x in range((x0 // st + 1) * st, x1, st): u = int((x - x0) * z); cv2.line(c, (u, 0), (u, c.shape[0]), (0, 255, 255), 1); cv2.putText(c, str(x), (u + 2, 12), 0, .42, (0, 0, 255), 1, cv2.LINE_AA)
    for y in range((y0 // st + 1) * st, y1, st): v = int((y - y0) * z); cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1); cv2.putText(c, str(y), (2, v - 2), 0, .42, (0, 0, 255), 1, cv2.LINE_AA)
    cv2.imwrite(f'/home/claude/vb/sheets/h/{sys.argv[1]}_{i}.jpg', c, [1, 90]); print(i, a, c.shape)
