"""The sky of 23/8/2015 over the garden: a high grey deck in the morning, thinner towards the sun; by noon it had torn open. The frame is turned with the garden: its long axis runs 34.65° east of north."""
import numpy as np, math
from glowpack import sky
TURN = 34.65
def sundir(az, alt): b, a = math.radians(az - TURN), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
SUN = dict(sang=(116.2, 50.3), trua=(163.9, 66.5))      # (10:34 and 12:31 by the almanac)
def hour(id):
    d = sundir(*SUN[id])
    if id == 'sang': return dict(sun=(d, np.array([.62, .60, .56]), .22), sky=sky('#b9bfcb', '#c9cdd6', '#d6d8dc', '#7d7768', d, '#fff6e6', clouds=.25, seed=3) * 1.15)
    return dict(sun=(d, np.array([5.4, 5.1, 4.5]), .012), sky=sky('#5f8fc8', '#a9c2dd', '#dfe4e8', '#8a8270', d, '#fff2d8', clouds=.35, seed=5) * .95)
COURT = dict(sang=np.array([.95, .97, 1.]) * .80, trua=np.array([1., .97, .90]) * 1.9)          # the inner court's day, seen through the hall behind the porch's door
def lamps(m, id):
    """[16 numbers] a lamp for the tracer: the hall's far end, open to the inner court"""
    return [[q['kind'], *q['c'], *q['u'], *q['v'], q['r'], q['two'], *[float(x) for x in COURT[id]], 0] for q in m['lamps'] if q['name'] == 'court']
EXPO = dict(sang=1.25, trua=.80)
GLOW = dict(sang=dict(court=1.0), trua=dict(court=1.5))
