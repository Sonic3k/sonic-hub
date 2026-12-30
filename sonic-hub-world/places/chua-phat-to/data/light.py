"""The sky of the two moments and what burns: 1/2/2022, the sun down at 17:23."""
import numpy as np, math
from glowpack import sky
def sundir(az, alt): b, a = math.radians(az), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
def hour(id):
    if id == 'toi': d = sundir(252.8, 1.5); return dict(sun=None, sky=sky('#3f4f96', '#7f83bd', '#e2bfc6', '#5b5452', d, '#f0b6a6') * .42 * np.array([1.16, 1.0, .80]))
    d = sundir(243.1, 8.5); return dict(sun=(d, np.array([6.0, 4.1, 2.25]), .006), sky=sky('#4f86cf', '#a5c3e2', '#f0e4cf', '#8b8474', d, '#ffd9a0') * .95 * np.array([1.34, 1.02, .73]))
FLAME = np.array([1., .56, .20])
def lamps(m, id):
    """[16 numbers] a lamp for the tracer: every group of flames by how many burn in it, the lamps under the eaves, the hall's, the cloth lanterns' small bulbs"""
    n = id == 'toi'; o = []; K = dict(cloth=np.array([1., .62, .30]) * (26. if n else 5.), down=np.array([1., .74, .40]) * (190. if n else 60.), win=np.array([1., .90, .74]) * 2.2, hall=np.array([1., .93, .82]) * 9., flood=np.array([1., .95, .80]) * (760. if n else 0.), spill=np.array([1., .95, .80]) * (260. if n else 0.), yard=np.array([1., .80, .50]) * (420. if n else 0.))
    for l in m['lamps']:
        c = FLAME * .021 * l['n'] if 'n' in l else K.get(l['name'])
        if c is not None and np.max(c) > 0: o.append([l['kind'], *l['c'], *l['u'], *l['v'], l['r'], l['two'], *[float(x) for x in c], 0])
    return o
EXPO = dict(toi=3.2, chieu=3.3)
GLOW = dict(toi=dict(hall=1.5, down=3.2, pool=2.6, wax=1.2, flood=5., leds=2.4, home=.9, embers=1.4), chieu=dict(hall=.8, down=1.6, pool=1.1, wax=.35, flood=0., leds=0., home=0., embers=1.2))      # (how bright what burns is seen itself)
