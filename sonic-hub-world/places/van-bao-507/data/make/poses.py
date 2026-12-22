import sys; sys.path.insert(0,'/home/claude/vb/sfm')
from fit import euler
# where the camera was in frames and photographs of the living room (fit_liv.py)
POSE = dict(P=((.42, 1.48, 1.54), (88.2, -7.43, 1.1), 1036, (1280, 960)), A=((5.3, 1.5, 2.6), (305.2, -2.94, .15), 1075, (1280, 720)), B=((2.47, 1.5, 1.93), (73.28, -4.91, -.33), 1075, (1280, 720)), E=((5.39, 1.3, 2.16), (269.66, -7.73, .74), 1075, (1280, 720)), G=((2.86, 1.3, 2.0), (89.8, -13.7, 2.3), 1075, (1280, 720)), C=((4.06, 1.25, 2.4), (302.8, -20.6, 2.5), 1075, (1280, 720)))
def cam(n, k): e, h, f, (w, H) = POSE[n]; return dict(eye=e, R=euler(*h), f=f * k, W=int(w * k), H=int(H * k))
