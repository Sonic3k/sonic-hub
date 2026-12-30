"""Sun, sky and lamps of the hours for the office (its -z is north: the tower stands square to the winds)"""
import numpy as np, math
from glowpack import sky
from office import L_, W_, SILL, HEAD, AT
def sundir(az, alt): b, a = math.radians(az), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
TINT = np.array([.62, .68, .70])                                                    # (what the tower's dark glass lets through)
def hour(id):
    if id == 'sang': d = sundir(118, 34); return dict(sun=(d, np.array([5.4, 4.9, 4.0]) * TINT, .006), sky=sky('#5f93d0', '#9fc0de', '#dfe3e0', '#8f8b80', d, '#ffe9c0') * 1.15 * TINT)
    if id == 'chieu': d = sundir(262, 17); return dict(sun=(d, np.array([4.6, 3.6, 2.4]) * TINT, .008), sky=sky('#6a98d2', '#b4cbe4', '#efe4d2', '#8d877a', d, '#e8c08a') * 1.0 * TINT)
    if id == 'toi': return dict(sun=None, sky=sky('#0a0f1e', '#141a2b', '#3a2f36', '#241f1a') * .12 * TINT)
def portals():
    """corner, u, v (looking in)"""
    h = HEAD - SILL; o = [[0, SILL, W_ + .05, L_, 0, 0, 0, h, 0], [L_, SILL, -.05, -L_, 0, 0, 0, h, 0], [-.05, SILL, 0, 0, 0, W_, 0, h, 0], [L_ + .05, SILL, W_, 0, 0, -W_, 0, h, 0]]
    q = []
    for c in o:                                                                      # (u × v must look in; long ones in pieces)
        n = 6 if abs(c[3]) > 40 else 3; c = np.array(c, float); [q.append([*(c[:3] + c[3:6] * k / n + np.array(AT)), *(c[3:6] / n), *c[6:]]) for k in range(n)]
    return [[float(x) for x in a] for a in q]
WARM = np.array([1., .87, .67])
def lamps(id):
    if id == 'toi': return dict(strip=WARM * 13, down=WARM * 60, moon=WARM * 9, violet=np.array([.30, .11, 1.]) * 22, exit=np.array([.05, .9, .3]) * 1.5)
    return dict(strip=WARM * 15, down=WARM * 60, moon=WARM * 13, violet=np.array([.30, .11, 1.]) * 22, exit=np.array([.05, .9, .3]) * 1.5)
EXPO = dict(sang=4.6, chieu=4.6, toi=3.2)
GLOW = dict(sang=dict(strip=2.2, down=2.6, moon=2.0, violet=2.0, exit=1.5), chieu=dict(strip=2.2, down=2.6, moon=2.0, violet=2.0, exit=1.5), toi=dict(strip=2.6, down=3., moon=2.2, violet=2.4, exit=1.6))      # (how bright the lamps themselves are seen)
