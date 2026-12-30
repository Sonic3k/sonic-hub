"""The light of 19/9/2015 over the hill: a clear early-autumn noon, haze over the town. 11:53, on the walk and the lawn; 13:36, on the terraces and the roof"""
import numpy as np, math
from glowpack import sky
SUN = dict(trua=(156.0, 55.0), chieu=(201.9, 55.4))                                            # (by the almanac)
def sundir(az, alt): b, a = math.radians(az), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
SC = np.array([3.28, 3.08, 2.74])                                                              # the sun on a face turned to it, over pi
def dome(d): return sky('#6684b2', '#93aed2', '#ccd5de', '#8f7c64', d, '#fff4dc', clouds=0) * .60          # (paler than the sky the page shows: a camera's white is set by the shade as well as by the sun)
def hour(id): d = sundir(*SUN[id]); return dict(sun=(d, SC, .0085), sky=dome(d))
EXPO = dict(trua=.88, chieu=.88)
AIR = (10500., 8400., 6400.); A0, A1 = (.70, .80, .92), (.38, .54, .77)                      # how far off a thing has a third of its own colour left; the air's colour towards the sun and away from it (as in the rings' pictures)
TOP = 1.25                                                                                     # what the rings' pictures call white
def open_sky(d):
    """what a level face takes from the whole sky, over pi"""
    S = dome(d); h, w = S.shape[:2]; th = (np.arange(h) + .5) / h * np.pi; c = np.cos(th); W = (np.where(c > 0, c, 0) * np.sin(th))[:, None] * np.ones(w); return (S * W[..., None]).sum((0, 1)) / W.sum()
def around(id, m, at):
    """the light on the corners of what lies round the hill (griffith.around): each takes its share of the sun and of the sky, and the air between"""
    import hills
    d = sundir(*SUN[id]); Z = hills.load(); P, N = m['P'], m['N']; so = open_sky(d); V = np.zeros((len(P), 3)); ndl = np.clip(N @ d, 0, 1); a, b, c, e, f = at['net'], at['under'], at['grown'], at['sign'], at['rings']; gl = np.array([.16, .13, .09])          # (gl: what the ground gives back)
    V[a:b] = Z[id][:, None] / 255. * SC + Z['sky'][:, None] / 255. * so; V[b:c] = .30 * SC + .5 * so
    s = slice(c, e); n = N[s]; V[s] = SC * (.16 + .62 * np.clip((n @ d) * .75 + .25, 0, 1)[:, None]) + so * (.30 + .45 * np.clip(n[:, 1:2], 0, 1)) + gl * SC * .3
    s = slice(e, f); V[s] = SC * ndl[s][:, None] + so * (.5 + .5 * N[s][:, 1:2]) + gl * SC * .35
    alb = np.array([.135, .111, .070]); r = np.hypot(P[:, 0] + 1, P[:, 2] - 30); y = P[:, 1] + 346.75; dh = np.where(np.abs(y - 356.) < 2, 2., y - 356.); low = 420. / dh * (math.exp(-256. / 420.) - np.exp(-(y - 100.) / 420.)); t = np.exp(-(r * low)[:, None] / np.array(AIR)) * .975;          # (the haze lies low: `low` its mean thickness along the way there, 1 at a hundred metres over the sea; and a fortieth everywhere, the veil of light in a camera at noon)
    q = (.5 + .5 * ((P[:, 0] + 1) * d[0] + (P[:, 2] - 30) * d[2]) / np.maximum(r, 1) / math.hypot(d[0], d[2])) ** 3; air = np.array(A0) * q[:, None] + np.array(A1) * (1 - q[:, None]); K = np.where((np.arange(len(P)) >= e)[:, None], .8, alb)
    V[a:f] = (V * t + air * (1 - t) / K)[a:f]; V[f:] = TOP; return V.astype(np.float32)
