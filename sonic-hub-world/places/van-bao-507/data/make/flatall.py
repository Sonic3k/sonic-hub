"""The whole flat of a year, and its light."""
import time
from shell import *; from living import *; from outside import *; from mats import M
ROOMS = [living]
try:
    from kitchen import kitchen, wet; ROOMS += [kitchen, wet]
except ImportError: pass
try:
    from bedrooms import his, big, parents; ROOMS += [his, big, parents]
except ImportError: pass
def flat(y='2013', rooms=None):
    k = Kit(); wallsolids(k); shell(k, y); [f(k, y) for f in (rooms or ROOMS)]; outsides(k, y); return k
# the openings light comes in by: corner, u, v (looking in)
def portals():
    o = []; w = D.BW; q = lambda c, u, v: o.append([*c, *u, *v])
    q((-1.25, 0, D.BW[1]), (0, 0, D.BW[3] - D.BW[1]), (0, D.H, 0)); q((D.LOG[0], .0, D.LOG[3] + .08), (D.LOG[2] - D.LOG[0], 0, 0), (0, D.H, 0)); q((D.BIG[2] + .5, D.BWIN[2], D.BWIN[0]), (0, 0, D.BWIN[1] - D.BWIN[0]), (0, D.BWIN[3] - D.BWIN[2], 0)); q((D.BE[2] + .06, 0, D.BE[1]), (0, 0, D.BE[3] - D.BE[1]), (0, 2.4, 0))
    [q((w_[0], w_[2], D.BIG[3] + .3), (w_[1] - w_[0], 0, 0), (0, w_[3] - w_[2], 0)) for w_ in (D.SW, D.SE, D.SC)]; q((D.WW[0], D.WW[2], D.WC[3] + .3), (D.WW[1] - D.WW[0], 0, 0), (0, D.WW[3] - D.WW[2], 0)); q((D.BW[0], 0, D.BW[1] - .1), (1., 0, 0), (0, D.H, 0)); return o
T_ = np.array([.93, 1.0, 1.03]); LAMPS = dict(sang={}, chieu=dict(tube=T_ * 3.5, tubeb=T_ * 3.5, tubeg=T_ * 3.5, tubep=T_ * .4, screen=np.array([.5, .75, 1.]) * .02), toi=dict(tube=T_ * .54, tubeb=T_ * .54, tubeg=T_ * .54, tubep=T_ * .54, tubek=T_ * .54, bulb=np.array([1.0, .78, .5]) * 1.6, screen=np.array([.5, .75, 1.]) * .02, altar=np.array([1., .25, .08]) * .05, down=np.array([1.0, .8, .55]) * 1.2, ceiling=np.array([1.0, .78, .5]) * .1, bulbg=T_ * 7, street=np.array([1., .86, .62]) * 9))
EXPO = dict(sang=22., chieu=34., toi=60.)
