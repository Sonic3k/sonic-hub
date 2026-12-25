"""Sun, sky and lamps of the hours in the flat's own axes (-z looks to 55.8 degrees), the openings the sky comes in by"""
import numpy as np
from glowpack import sky, lin
from nhplan import *
def sundir(az, alt): b = np.radians(az - NORTH); a = np.radians(alt); return np.array([np.sin(b) * np.cos(a), np.sin(a), -np.cos(b) * np.cos(a)])
def west(sk, d, broad=1.1, near=1.3, c=(1., .80, .56)):
    """the evening's sky brighter and warmer round the sun"""
    h, w = sk.shape[:2]; th = (np.arange(h) + .5) / h * np.pi; ph = (np.arange(w) + .5) / w * 2 * np.pi; y = np.cos(th)[:, None] * np.ones(w); s = np.clip(np.sin(th)[:, None] * np.sin(ph) * d[0] + y * d[1] - np.sin(th)[:, None] * np.cos(ph) * d[2], 0, None); return sk + (np.array(c) * ((broad * s ** 2 + near * s ** 8) * (y > -.02))[..., None]).astype(sk.dtype)
def hour(id):
    """the same three hours as the city's (van-bao-507/data/make/light.py), turned to this house"""
    if id == 'sang': d = sundir(75.5, 32); return dict(sun=(d, np.array([5.2, 4.6, 3.6]), .006), sky=sky('#6f9fd2', '#a9c6df', '#e6e2d4', '#77786c', d, '#ffe9c0') * 1.05)
    if id == 'chieu': d = sundir(292.5, 5.6); return dict(sun=(d, np.array([3.3, 2.6, 1.75]), .012), sky=west(sky('#6f98cf', '#b0c8e4', '#ece9e1', '#77746a', d, '#d8b07a') * .84, d))
    if id == 'toi': return dict(sun=None, sky=sky('#0b1020', '#151a2a', '#3a3038', '#1d1a14') * .10)
def portals():
    """corner, u, v (looking in)"""
    o = []; q = lambda c, u, v: o.append([*c, *u, *v]); X = -.2
    for g in (D.GD, D.GL): q((X, D.SILL, g[1]), (0, 0, g[0] - g[1]), (0, g[3] - D.SILL, 0))
    for w in (D.WCR, D.WSR): q((w[0], w[2], D.CR[1] - .16), (w[1] - w[0], 0, 0), (0, w[3] - w[2], 0))
    w = D.WPR; q((w[1], w[2], D.PR[3] + .16), (w[0] - w[1], 0, 0), (0, w[3] - w[2], 0))
    return o
W_ = np.array([.96, 1.0, .97]); WARM = np.array([1.0, .80, .54]); T = np.array([.93, 1.0, 1.03]); LED = np.array([.86, 1.0, 1.6])      # LED: the small spots of kitchen and passage, much whiter than the hidden tubes (4/7/2014, 10/3/2015)
def lamps(ph, id):
    """how strongly each kind of lamp gives light: {name: colour}"""
    if id == 'sang': return dict(frost=np.array([.72, .93, 1.]) * .55)                                  # (the frosted door in the closet passage lets in the light of the window behind it)
    if id == 'chieu': return dict(frost=np.array([.86, .92, .92]) * .40, **(dict(screen=np.array([.5, .75, 1.]) * .05, lapt=np.array([.5, .75, 1.]) * .05) if ph not in ('trong', 'n23') else {}))
    if ph == 'trong': return dict(covef=WARM * 7, chand=WARM * 9, bulb=WARM * 6)
    if ph == 'n23': return dict(spot=LED * 8, bulb=T * 12, covep=W_ * 22, wc=WARM * 6)
    c = WARM * np.array([1., 1.05, 1.0]) if ph == 'n19' else W_
    return dict(coved=c * 22, covel=c * 22, covep=W_ * 45, spot=LED * 26, hood=np.array([1., .62, .25]) * (60 if ph != 'n16' else 0), screen=np.array([.6, .55, 1.]) * 2.4, lapt=np.array([.75, .82, 1.]) * .45, bulb=T * 20, fairy=np.array([.35, .3, 1.]) * .5, altar=np.array([1., .3, .1]) * .3, down=WARM * 5, wc=WARM * 0)
