"""python3 gridf.py t[:x0,y0,x1,y1[,zoom]] …: a frame of film 3110 (or a part of it, enlarged) with its pixels numbered along the edges, to read places off it → sheets/h/g_<t>.jpg"""
import sys; sys.path.insert(0, '/home/claude/vb/make'); from see import vframe; import cv2, numpy as np
for a in sys.argv[1:]:
    t, _, r = a.partition(':'); f = vframe(3110, float(t)); q = [float(x) for x in r.split(',')] if r else [0, 0, 1280, 720]; x0, y0, x1, y1 = [int(v) for v in q[:4]]; z = q[4] if len(q) > 4 else 1600 / (x1 - x0)
    c = cv2.resize(f[y0:y1, x0:x1], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); st = 100 if x1 - x0 > 700 else 50 if x1 - x0 > 350 else 20; l = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).mean()
    c = cv2.convertScaleAbs(c, alpha=min(2.2, 115 / max(l, 20)))
    for x in range((x0 // st + 1) * st, x1, st): u = int((x - x0) * z); cv2.line(c, (u, 0), (u, c.shape[0]), (0, 255, 255), 1); cv2.putText(c, str(x), (u + 2, 12), 0, .42, (0, 0, 255), 1, cv2.LINE_AA)
    for y in range((y0 // st + 1) * st, y1, st): v = int((y - y0) * z); cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1); cv2.putText(c, str(y), (2, v - 2), 0, .42, (0, 0, 255), 1, cv2.LINE_AA)
    cv2.imwrite(f'/home/claude/vb/sheets/h/g_{t}.jpg', c, [1, 90])
