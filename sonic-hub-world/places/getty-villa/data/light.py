"""The sky of 23/8/2015 over the garden: a high grey deck in the morning, thinner towards the sun; by noon it had torn open. The frame is turned with the garden: its long axis runs 34.65° east of north."""
import numpy as np, math
from glowpack import sky
TURN = 34.65
def sundir(az, alt): b, a = math.radians(az - TURN), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
SUN = dict(sang=(116.2, 50.3), trua=(156.9, 65.7))      # (10:34 and 12:19 by the almanac)
def low(S, d, k, e):
    """a sky as a coast has it under a deck: brighter low down than overhead (k), and more on the sun's side (e). Measured: under it the painted wall of the west walk takes some .38 of the light a path takes, the east one's .25 (0578, 0644: the pictures' own exposures); an even sky gives them .15"""
    h, w = S.shape[:2]; el = 90 - (np.arange(h) + .5) / h * 180; az = (np.arange(w) + .5) / w * 2 * np.pi - math.atan2(d[0], -d[2]); st = lambda a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((el - a) / (b - a), 0, 1))[:, None]
    return (S * ((1 + k * st(2, 8) * (1 - st(26, 48))) * (1 + e * np.clip(np.cos(az), 0, 1)[None, :] * st(0, 10) * (1 - st(60, 90))))[..., None]).astype(np.float32)
def hour(id):
    d = sundir(*SUN[id])
    if id == 'sang': return dict(sun=(d, np.array([.22, .21, .20]), .30), sky=low(sky('#b9bfcb', '#c9cdd6', '#d6d8dc', '#7d7768', d, '#fff6e6', clouds=.25, seed=3) * 1.15, d, 2.5, .6))
    return dict(sun=(d, np.array([2.9, 2.75, 2.45]), .022), sky=low(sky('#9fb1c8', '#c3cfdd', '#dfe3e6', '#8a8270', d, '#fff2d8', clouds=.35, seed=5) * 1.10, d, 1.7, .5))
COURT = dict(sang=np.array([.95, .97, 1.]) * .80, trua=np.array([1., .97, .90]) * 1.9)          # the inner court's day, seen through the hall behind the porch's door
def lamps(m, id):
    """[16 numbers] a lamp for the tracer: the hall's far end, open to the inner court"""
    return [[q['kind'], *q['c'], *q['u'], *q['v'], q['r'], q['two'], *[float(x) for x in COURT[id]], 0] for q in m['lamps'] if q['name'] == 'court']
EXPO = dict(sang=.93, trua=.78)
GLOW = dict(sang=dict(court=1.0), trua=dict(court=1.5))
