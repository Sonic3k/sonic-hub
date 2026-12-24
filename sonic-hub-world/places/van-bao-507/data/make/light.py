"""Sun, sky and lamps of the hours, in the flat's own axes (its north is 28° east of true north: the four panes of evening sun on the living room's east wall on 9/6/2013 (3109:124) say so, and the block's outline on the map, 27.3°)."""
import numpy as np
from glowpack import sky, lin
NORTH = 28.
def sundir(az, alt): b = np.radians(az - NORTH); a = np.radians(alt); return np.array([np.sin(b) * np.cos(a), np.sin(a), -np.cos(b) * np.cos(a)])
# lamp: [kind, x, y, z, …]: see glow.c; here lamps are the glowing faces themselves and what is added below
def west(sk, d, broad=1.5, near=1.5, c=(1., .80, .56)):
    """the evening's sky brighter and warmer round the sun: what the plaster, the steps and the houses across the yard ask for when the drawn light is laid beside the film (strefit.py: without it the houses came out twice too bright beside the stair, and every paint of the stair half too dark). For the sides that look west: fifth, lower, home"""
    h, w = sk.shape[:2]; th = (np.arange(h) + .5) / h * np.pi; ph = (np.arange(w) + .5) / w * 2 * np.pi; y = np.cos(th)[:, None] * np.ones(w); s = np.clip(np.sin(th)[:, None] * np.sin(ph) * d[0] + y * d[1] - np.sin(th)[:, None] * np.cos(ph) * d[2], 0, None); return sk + (np.array(c) * ((broad * s ** 2 + near * s ** 8) * (y > -.02))[..., None]).astype(sk.dtype)
def hour(id, looks_west=False):
    if looks_west and id == 'chieu': q = hour(id); return dict(q, sky=west(q['sky'], q['sun'][0]))
    if id == 'sang': d = sundir(75.5, 32); return dict(sun=(d, np.array([5.2, 4.6, 3.6]), .006), sky=sky('#6f9fd2', '#a9c6df', '#e6e2d4', '#8f8a7c', d, '#ffe9c0') * 1.05)
    if id == 'chieu': d = sundir(292.5, 5.6); return dict(sun=(d, np.array([3.3, 2.6, 1.75]), .012), sky=sky('#6f98cf', '#b0c8e4', '#ece9e1', '#8f8a82', d, '#d8b07a') * .84)          # 18:08; the bars of sun on the gallery's wall end 1.2 and 1.95 m up at 18:11 (3110:37)
    if id == 'toi': d = sundir(300, -20); return dict(sun=None, sky=sky('#0b1020', '#151a2a', '#3a3038', '#15130f') * .16)
