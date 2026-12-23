"""the row across the street in his pictures of 13 July 2010: matched against the film of 2013 from the same cage, so that both stand in the flat's axes"""
import sys; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/geo')
import numpy as np, cv2, svfit, around as ar
from scipy.optimize import least_squares
A, B, w, P = svfit.eyes(); RF = svfit.Rf(w)
def filmray(t, x, y): c = ar.STR.cam(t); _, r = ar.STR.ray(t, x, y); return np.asarray(c, float), RF @ np.asarray(r, float)
if __name__ == '__main__':
    print('A', np.round(A.c, 2), 'B', np.round(B.c, 2), 'w', np.round(w, 2)); [print(n, np.round(v, 2)) for n, v in P.items()]
    for t in (249, 252, 255, 256, 258, 260, 262, 264, 266, 268):
        try: print(t, np.round(ar.STR.cam(t), 2))
        except Exception as e: print(t, 'no', str(e)[:80])
