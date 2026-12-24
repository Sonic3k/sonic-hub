"""Sun, sky and lamps at the three hours the city knows (engine: ha-noi), in the plan's own axes. The school burns its tubes all day; so his pictures have it."""
import base, numpy as np
from glowpack import sky
from plan import NORTH, L as HA, E as EA, T as ST, R1, R2, U, Z0, Z1, X0, X1
def sundir(az, alt): b = np.radians(az - NORTH); a = np.radians(alt); return np.array([np.sin(b) * np.cos(a), np.sin(a), -np.cos(b) * np.cos(a)])
def hour(id):
    if id == 'sang': d = sundir(75.5, 32); return dict(sun=(d, np.array([5.2, 4.6, 3.6]), .006), sky=sky('#6f9fd2', '#a9c6df', '#e6e2d4', '#8f8a7c', d, '#ffe9c0') * 1.05)
    if id == 'chieu': d = sundir(292.5, 5.6); return dict(sun=(d, np.array([3.3, 2.6, 1.75]), .012), sky=sky('#6f98cf', '#b0c8e4', '#ece9e1', '#8f8a82', d, '#d8b07a') * .5)
    return dict(sun=None, sky=sky('#0b1020', '#151a2a', '#3a3038', '#15130f') * .16)
W_ = np.array([.90, 1.0, .99]); P = dict(panel=W_ * .52, opal=W_ * .085, spot=np.array([1., .97, .88]) * 7., slide=np.array([.55, .8, 1.]) * .05)
LAMPS = dict(sang=P, chieu=P, toi=P); EXPO = dict(sang=25., chieu=27., toi=28.)
# how strongly what glows shows itself on the page (engine/glow.js: lamps)
GLOW = {h: dict(panel=3.4, opal=1.9, spot=5., exit=1.5, slide=1.0, lap=.8) for h in ('sang', 'chieu', 'toi')}
def portal(c, u, v): return [*c, *u, *v]
def ground():
    """the openings daylight comes in by, on the ground floor: corner, u, v"""
    z = Z1 + .5; q = lambda a, b, y0, y1: portal((a, y0, z), (b - a, 0, 0), (0, y1 - y0, 0)); return [portal((-2.6, -.5, 14.6), (5.2, 0, 0), (0, 3.9, 0)), q(-14.65, -9.95, .2, 3.), q(-8.65, -4.55, .2, 3.), q(4.55, 8.9, .2, 3.), q(16.35, 21.05, .2, 3.), q(12.4, 13.5, 1., 2.9), q(23.05, 27.25, .2, 3.), q(30.7, 32., 1., 2.9), portal((X0 - .5, 1., -6.9), (0, 0, 1.6), (0, 1.6, 0)), portal((X1 + .5, 4.85, 8.95), (0, 0, 1.25), (0, 2., 0))]
def portals(name):
    """the same for each set of rooms (rooms.py)"""
    N = lambda c, a, b, y0, y1: portal((a, y0, c - .28), (b - a, 0, 0), (0, y1 - y0, 0)); S = lambda c, a, b, y0, y1: portal((a, y0, c + .28), (b - a, 0, 0), (0, y1 - y0, 0)); y = 4.0
    if name == 'sanh': return ground()
    if name == 'phong': return [N(R1.Z[0], R1.X[0] + .95, R1.X[0] + 3.55, 1., 2.9)]
    if name in ('lop-2010', 'bao-ve-2012'): return [N(R2.Z[0], R2.X[0] + a, R2.X[0] + b, 1.1, 2.95) for a, b in ((1.35, 4.85), (5.3, 7.55))]
    if name == 'tren': x = U.A[0]; return [S(U.A[3], x + a, x + b, y + 1.1, y + 2.85) for a, b in ((1., 4.4), (5., 8.4))] + [S(U.HEAD[3], 23.05, 27.25, y + 1., y + 2.75), portal((U.COR[0] - .28, y + .85, U.COR[1] + .3), (0, 0, 1.8), (0, 1.85, 0))]
    x = U.CAN[0]; return [S(U.CAN[3], x + a, x + b, y + .95, y + 2.8) for a, b in ((.9, 6.3), (7.5, 13.3))]
