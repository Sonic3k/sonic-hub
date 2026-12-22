"""the street film from the parents' balcony, set right: turned and levelled by the cage's own bars and by the street pictures (geo/svfit.py)"""
import sys; sys.path.insert(0, '/home/claude/vb/geo')
import around as A, copy
from svfit import Rf
class View2:
    def __init__(s, w=(-4.1, 4.3, 1.7)): s.p = A.STR.p; s.v = A.STR.v; s.M = Rf(w) @ A.STR.M; s.k = A.STR.k
    def cam(s, t): return A.STR.cam(t) + [.42, 0, 0]          # no bar crosses these frames: the lens was held between two slats of the cage
    def ray(s, t, x, y): c, d, i = s.p.ray(t, x, y); return s.cam(t), s.M @ d
    bearing = A.View.bearing; on = A.View.on; _px = A.View._px
S2 = View2()
