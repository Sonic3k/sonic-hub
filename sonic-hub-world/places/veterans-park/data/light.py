"""The light over the park on 22/8/2021, smoke in the air: 18:13, by the car park; 19:02, on the grass while the sun went down.
The sky's colours at each height over the horizon, toward the sun, to its side, away from it: read off his pictures (IMG_7867 at 18:13; 7869, 7870, 7876 toward the sun, 7873 and 7875 beside it, 7877 away from it, 18:59 to 19:05). page.py writes them down for the page (sky.js): the shapes' light and the sky he sees are one"""
import numpy as np, math
SUN = dict(chieu=(273.7, 15.3), lan=(280.3, 5.3))                                              # degrees from north, degrees up, by the almanac
H = [-4, 0, 1, 2, 4, 6, 9, 13, 18, 24, 31, 40, 55, 90]
ROWS = dict(
 lan=['#a99a94 #baa79f #c4b0a5 #cbb6a9 #d9bfa9 #e3cdb1 #e5d8c3 #e2decf #d9dad6 #cbd2d6 #bfcad4 #adbdcd #95aec8 #7f9dc0', '#c3aca4 #d3bdb4 #dccac4 #e2d3d0 #e3dbe4 #e2e2f2 #d6e0f6 #c3d9f8 #aacdf6 #9dc3f0 #93baeb #86afe2 #79a3d8 #6b97d0', '#b9b3b4 #c9c3c6 #cdc8ce #cfccd6 #cfd0de #ced4e3 #cddaea #c5daf4 #b6d5f7 #a5c9f4 #98bfed #8bb3e5 #7ba6da #6b97d0'],
 chieu=['#b9b3a2 #cfc6b0 #d7cfba #dfd6c0 #e2dbc6 #e3dfcf #dcddd1 #d0d9d3 #becdd1 #b0c3cd #a6bdcb #98b3c8 #85a5c4 #6f96c4', '#b3b7b6 #c9cfd0 #d2d8da #d6dee2 #d3dfe8 #cbdcea #bfd5ea #b0cce8 #a0c1e5 #92b7e1 #86addc #7aa3d5 #6e99ce #6391ca', '#aab2b9 #bec8d0 #c4d0da #c5d4e1 #c0d4e6 #b8d0e8 #adcae8 #a0c1e6 #92b7e2 #85addd #7aa4d7 #709bd0 #6894cb #6391ca'])
SIDE, AWAY = 95, 50
DISC = dict(lan=[.30, '#ffd38c', 5], chieu=[.32, '#fffaf0', 60]); GLOW = dict(lan=[['#eebb90', 8.5, .56], ['#ffc987', 3.5, .66], ['#ffdca2', 1.3, .92]], chieu=[['#eee8d2', 21, .5], ['#faf5e3', 9, .7], ['#ffffff', 3.2, .95]])
AUREOLE = dict(lan=(np.array([2.7, 1.55, .78]), 24.), chieu=(np.array([3.6, 3.0, 2.2]), 20.))           # the smoke about the sun, far brighter than a picture can show: how much, and how many degrees wide (the warm west sides of 7873, 7875, 7877, whose shadows have no edge)
HAZE = dict(lan=760., chieu=1350.)                                                              # how far off a thing has a third of its own colour left (IMG_7875: the pier, the towers behind it)
SC = dict(lan=np.array([1.20, .52, .15]), chieu=np.array([2.55, 1.78, 1.02]))                  # the sun on a face turned to it, over pi: by the lit and the shaded side of one bin (IMG_7873)
UP = dict(lan=2.15, chieu=1.95); GREY = .70                                                     # how much more the sky gives than it shows, and how much greyer (a telephone holds the sky back beside the ground, and calls its light on the ground white: the slabs of IMG_7873, 7875)
def lin(h): c = np.array([int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def before(c):
    """the light that the page's curve (engine/glow.js, film) turns into this colour"""
    x = np.maximum(np.asarray(c, float) - .002, 1e-5); x = x / np.maximum(1 - .8 * x, .05); L = ((x * [.3, .5, .2]).sum(-1) / 2.25) ** (1 / 1.3); return x / (2.25 * L ** .3)[..., None]
def sundir(az, alt): b, a = math.radians(az), math.radians(alt); return np.array([math.sin(b) * math.cos(a), math.sin(a), -math.cos(b) * math.cos(a)])
def given(id, c):
    """what the sky lays on the ground where it shows this colour"""
    c = before(c) * UP[id]; return c + ((c * [.3, .5, .2]).sum(-1)[..., None] * np.array([1.06, 1., .98]) - c) * GREY
def shown(id, el, da):
    """the sky's colour (as light on a screen) at a height and an angle from the sun's bearing"""
    T = [np.array([lin(q) for q in r.split()]) for r in ROWS[id]]; el, da = np.asarray(el, float), np.asarray(da, float); at = lambda t: np.stack([np.interp(el, H, t[:, i]) for i in range(3)], -1); s = lambda t: (lambda q: q * q * (3 - 2 * q))(np.clip(t, 0, 1))[..., None]; a, b, c = map(at, T); return np.where((da < SIDE)[..., None], a + (b - a) * s(da / SIDE), b + (c - b) * s((da - SIDE) / AWAY))
def dome(id, h=64, w=128):
    """row 0 overhead, column 0 north, then east; below the horizon what the ground and the sea give back"""
    el = 90 - (np.arange(h) + .5) / h * 180; az = (np.arange(w) + .5) / w * 360; E, A = np.meshgrid(el, az, indexing='ij'); da = np.abs((A - SUN[id][0] + 180) % 360 - 180); c = given(id, shown(id, np.maximum(E, 0), da)); r = np.degrees(np.arccos(np.clip(np.sin(np.radians(E)) * math.sin(math.radians(SUN[id][1])) + np.cos(np.radians(E)) * math.cos(math.radians(SUN[id][1])) * np.cos(np.radians(da)), -1, 1)))
    for g, q, k in GLOW[id][:2]: c = c + (given(id, lin(g)) - c) * (k * np.exp(-r * r / q / q))[..., None]
    c = c + AUREOLE[id][0] * np.exp(-(r / AUREOLE[id][1]) ** 2)[..., None]; low = np.array([.10, .10, .09]) * (1.2 if id == 'chieu' else .8); return np.where((E < -.5)[..., None], low + c * .10, c)
def hour(id): return dict(sun=(sundir(*SUN[id]), SC[id], .012), sky=dome(id))
def level(id):
    """what a level face takes from the whole sky, over pi"""
    S = dome(id); h, w = S.shape[:2]; th = (np.arange(h) + .5) / h * np.pi; c = np.cos(th); W = (np.where(c > 0, c, 0) * np.sin(th))[:, None] * np.ones(w); return (S * W[..., None]).sum((0, 1)) / W.sum()
def reckoned(id, P, N, leaf):
    """the light on the corners of what lies round the park (around.py): its share of the sun and of the sky; nothing there throws a shade on the park, nor is a shade seen on it through the haze"""
    d = sundir(*SUN[id]); so = level(id); n = N @ d; el = np.degrees(np.arcsin(np.clip(N[:, 1], -1, 1))); az = np.degrees(np.arctan2(N[:, 0], -N[:, 2])) % 360; da = np.abs((az - SUN[id][0] + 180) % 360 - 180); side = given(id, shown(id, np.clip(el * .5 + 18, 8, 70), da))
    V = (SC[id] + AUREOLE[id][0] * .19) * np.clip(n, 0, 1)[:, None] + so * (.42 + .42 * N[:, 1:2]) + side * .26 * (1 - np.abs(N[:, 1:2]) * .6) + np.array([.05, .045, .03]); V[leaf] = (SC[id] * np.clip(n * .7 + .3, 0, 1)[:, None] * .6 + so * (.34 + .34 * np.clip(N[:, 1:2], 0, 1)) + side * .2)[leaf]; return V.astype(np.float32)
if __name__ == '__main__':
    hx = lambda c: '#%02x%02x%02x' % tuple(int(round(255 * (12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055))) for v in np.clip(c, 0, 1)); W = np.array([.3, .5, .2]); film = lambda c: (lambda x: x / (1 + .8 * x) + .002)(c * (2.25 * np.maximum((c * W).sum(-1), 1e-6) ** .3))
    for id in SUN: so = level(id); print(id, 'level sky', np.round(so, 2), 'slab', hx(film(lin('#b9b1a4') * (so + SC[id] * math.sin(math.radians(SUN[id][1]))))), 'grass', hx(film(lin('#6d8040') * (so + SC[id] * math.sin(math.radians(SUN[id][1]))))), 'wall to the sun', hx(film(lin('#e2d3b2') * (so * .5 + SC[id] * .95))), 'wall away', hx(film(lin('#e2d3b2') * so * .5)))
