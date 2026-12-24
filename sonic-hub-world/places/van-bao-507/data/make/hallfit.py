"""The halls of the third and the second floor: cameras of film 3110 found from the stair and the uprights, which are the same storey under storey (block32.py), then whatever is seen in them read off where it lies. Heights from each hall's own floor. → sfm/s/halls.json"""
import sys, json; sys.path.insert(0, '/home/claude/vb/sfm'); sys.path.insert(0, '/home/claude/vb/make')
from sfit import *; import block32 as B
s = SFit(); P = s.P; c = lambda x, y, z: (lambda q, p=(x, y, z): p); CH = .165; ye = B.line((B.ES, -.635 + B.ST), (B.LN, .957)); yo = B.line((B.MS, -.52 + B.ST), (B.LN, .965))
P(lFn=c(B.M2, 0, B.LN), lLn=c(B.M2, yo(B.LN), B.LN), lTn=c(B.M2 - .06, yo(B.LN) + CH, B.LN), eFn=c(B.E1, 0, B.LN), eLn=c(B.E1, ye(B.LN), B.LN), eTn=c(B.E1 + .1, ye(B.LN) + CH, B.LN), mFn=c(B.M0, 0, B.LN), eLs=c(B.E1, ye(B.ES), B.ES), lLs=c(B.M2, yo(B.MS), B.MS), eTs=c(B.E1 + .1, ye(B.ES) + CH, B.ES), lTs=c(B.M2 - .06, yo(B.MS) + CH, B.MS))
for n, x, z in (('c3no', B.XO, B.P3[1]), ('c3so', B.XO, B.P3[0]), ('c3si', B.XI, B.P3[0]), ('c4no', B.XO, B.P4[1]), ('c4so', B.XO, B.P4[0]), ('c4si', B.XI, B.P4[0]), ('hni', B.FX, -13.66), ('hno', B.FO, -13.66), ('hsi', B.FX, B.HS), ('hso', B.FO, B.HS)):
    for t, y in (('0', 0.), ('1', 2.2), ('m', .92)): P(**{n + t: c(x, y, z)})
for j in range(1, 13):
    for t, x in (('m', B.M2), ('e', B.E1)): P(**{f'd{j}{t}': c(x, B.ST - B.LAND - (j - 1) * B.R2, B.ZD - (j - 1) * B.TD)})
S, L = s.see, s.line
def go(t, guess=None, v=1):
    keep = s.ob; s.ob = [o for o in keep if o[0] == t]
    if guess is None: s.pnp(t)
    else: s.cam[t] = np.array(guess, float)
    cm = s.cam; s.cam = {t: cm[t]}; co = s.solve(it=80, loss=3., free=[], verbose=False); cm[t] = s.cam[t]; e = np.hypot(*(s.r / s.w[:, None]).T)
    if v: print(t, 'cost', round(float(co), 1), 'at', s.pos(t).round(3), 'miss', *(f'{o[1]}{"/" + o[2] if o[2] else ""} {x:.1f}' for o, x in zip(s.uo, e)))
    s.cam = cm; s.ob = keep; return cm[t]
def ray(t, uv):
    u = np.asarray(uv, float).reshape(-1, 2).copy(); cm = s.cam[t]
    if len(cm) > 6: u -= np.asarray(cm[6:8]) * ((u[:, 1:2] - 360) / 360)
    d = np.c_[und(u), np.ones(len(u))]; R, tt = s.rt(cm); return -R.T @ tt, d @ R
def on(t, uv, ax, v):
    """where the frame's point lies on the plane x|y|z = v"""
    o, d = ray(t, uv); i = 'xyz'.index(ax); k = (v - o[i]) / d[:, i]; return (o + d * k[:, None]).round(3)
if __name__ == '__main__':
    A = 169.2
    S(A, 2.5, lLn=(438.4, 240), d12m=(474, 463), d11m=(466.4, 489.6), d10m=(461.6, 518.4), d9m=(453.6, 557.6), d8m=(434.4, 605.6), d7m=(406.4, 668), d12e=(820, 458), d11e=(849.6, 486.4), d10e=(880, 516.8), d9e=(913.6, 560), d8e=(957.6, 612.8), d7e=(1022.4, 678.4)); S(A, 4., lTn=(422, 198.4))
    S(A, 3., c4so0=(733.6, 189.6), c4no0=(722.4, 160))
    L(A, 'c3no0', 'c3no1', [(830.4, 0), (824, 170)], 3.); L(A, 'c3so0', 'c3so1', [(861.6, 0), (859.2, 170)], 2.5); L(A, 'c3si0', 'c3si1', [(948.8, 0), (936, 174)], 3.); L(A, 'c4so0', 'c4so1', [(735.2, 60)], 2.5)
    L(A, 'eLs', 'eLn', [(1272, 306), (1050, 262), (880, 222)], 3.); L(A, 'lLs', 'lLn', [(0, 537), (200, 398), (320, 318)], 3.)
    go(A)
    print('north wall foot (floor)', on(A, [(300, 115), (400, 106), (555, 98), (585, 96), (720, 82)], 'y', 0.))
    print('parapet E end', on(A, [(797.6, 436.8), (808, 436)], 'y', 0.), on(A, [(797.6, 436.8), (820, 216)], 'x', B.E1), on(A, [(797.6, 436.8), (820, 216)], 'x', B.XO))
