"""East of the lawns, as seen from the roof (1593) and as the laser survey has it: the beds beside the path, the stair down to the lower terrace between its walls, the roof of sun panels over that terrace, the green cabinet and the bins, the concrete pad where the hill's trail begins."""
import numpy as np
from plan import *
import ground as G
from ground import h, drape, steps
from green import shrub, V
Y = lambda x, z: float(h(x, z))
PAD = [(16.9, -25.4), (19.5, -25.8), (19.5, -21.8), (18.7, -20.8), (17.1, -21.0)]
MULCH = [(14.95, -38.3), (14.6, -36.0), (14.95, -31.5), (15.25, -27.6), (16.9, -27.7), (16.9, -25.4), (19.5, -25.8), (22.4, -25.6), (24.6, -27.6), (22.0, -32.6), (19.25, -32.6), (19.25, -38.2)]
TRAIL = [(19.5, -25.8), (22.4, -25.4), (24.6, -24.2), (27.0, -20.6), (31.0, -19.2), (38.0, -19.4), (44.0, -17.6), (44.0, -13.6), (38.0, -16.4), (31.0, -17.6), (26.0, -17.8), (22.6, -19.4), (19.4, -18.6), (18.0, -19.4), (17.3, -20.8), (18.7, -20.8), (19.5, -21.8)]
HEDGE = [(14.95, -79.0), (14.95, -41.0), (21.4, -40.8), (21.4, -72.0), (18.4, -80.0)]
def mesh(g, pts, y, H=1.07, step=1.7):
    """a railing with a net of wire, black (1593)"""
    import things
    things.rail(g, pts, y=y, H=H, step=step)
def stair(g):
    x0, x1, zn, zs = 16.0, 19.1, -40.35, -38.15; top, mid, low = -.34, -2.4, -4.5
    g.tint = None if not hasattr(g, 'tint') else g.tint
    n = 12; dx, dy = (x1 - x0) / n, (mid - top) / (n + 1)                                       # the first flight, eastward and down
    for k in range(n):
        a, b, y = x0 + k * dx, x0 + (k + 1) * dx, top + (k + 1) * dy; g.quad((a, y, zs), (b, y, zs), (b, y, zn), (a, y, zn), 'step', lm=6); g.quad((a, y, zs), (a, y, zn), (a, y - dy, zn), (a, y - dy, zs), 'step', lm=6)
    g.quad((x1, mid, zs), (x1, mid, zn), (x1, mid - dy, zn), (x1, mid - dy, zs), 'step', lm=6)
    g.panel((x1, mid, -37.4), (1, 0, 0), (0, 0, -1), 21.9 - x1, 40.35 - 37.4, 'paving', lm=6, uv0=(x1, 0)); steps(g, 19.9, 21.9, -34.0, low, -37.4, mid, 12); g.panel((19.9, low, -32.7), (1, 0, 0), (0, 0, -1), 2.0, 1.3, 'paving', lm=6, uv0=(0, 0))
    # its walls: north, south of the first flight, west and south of the second, the long one beside the terrace
    g.box(15.7, -7.0, zn - .3, 21.95, -.22, zn, 'wall', skip='y', lm=8); g.box(x0 + .4, -3.0, zs, 19.55, -.20, zs + .28, 'wall', skip='y', lm=8); g.box(19.55, -5.2, -38.15, 19.9, -.16, -32.4, 'wall', skip='y', lm=8); g.box(19.55, -5.2, -32.7, 21.95, -.16, -32.4, 'wall', skip='y', lm=8); g.box(21.5, -7.0, -60.2, 21.95, -.10, zn - .3, 'wall', skip='y', lm=7)
    mesh(g, [(15.9, zn - .15), (21.6, zn - .15)], -.22); mesh(g, [(16.6, zs + .14), (19.72, zs + .14), (19.72, -32.55), (21.8, -32.55)], -.18)
    for z in (zn + .12, zs - .12): g.tube([(15.9, top + .9, z), (x0, top + .9, z), (x1, mid + .9, z), (x1 + .3, mid + .9, z)], .022, 'rail', 6); [g.cyl((x, y, z), (x, y + .9, z), .018, 'rail', n=6) for x, y in ((15.95, top), ((x0 + x1) / 2, (top + mid) / 2), (x1 + .2, mid))]
def roof(g):
    """twelve rows of four panes, white bars between, a thin steel edge, on slim posts; the terrace's floor under it"""
    x0, x1, z0, z1, y = 22.0, 30.7, -58.4, -33.1, -2.2; nx, nz = 4, 12; xs = [22.0, 23.4, 25.75, 28.1, 30.7]; zs = np.linspace(z0, z1, nz + 1)
    g.panel((x0, y, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, 'panes', lm=5, uv0=(0, 0)); g.quad((x0, y - .05, z0), (x1, y - .05, z0), (x1, y - .05, z1), (x0, y - .05, z1), 'panes', lm=0)
    for z in zs: g.box(x0, y - .06, z - .045, x1, y + .03, z + .045, 'white', lm=0)
    for x in xs: g.box(x - .045, y - .06, z0, x + .045, y + .035, z1, 'white', lm=0)
    for x in (23.4, 28.1): [g.cyl((x, -6.8, z), (x, y - .06, z), .07, 'white', n=8) for z in zs[::3]]
    g.panel((21.95, -6.8, -32.4), (1, 0, 0), (0, 0, -1), 9.2, 27.4, 'paving', lm=3, uv0=(0, 0)); g.box(30.75, -9.0, -60.0, 31.0, -5.9, -32.4, 'wall', skip='y', lm=4)
def beds(g):
    from shapely.geometry import Polygon
    drape(g, Polygon(MULCH).buffer(0), 'soild', .09, lm=5); drape(g, Polygon(HEDGE).buffer(0), 'soild', .06, lm=4); drape(g, Polygon(TRAIL).buffer(0), 'trail', .16, lm=4); drape(g, Polygon(PAD).buffer(0), 'paving', .13, lm=6)
    for x, z in ((15.55, -31.2), (15.7, -30.4), (15.8, -29.6), (16.0, -28.7)): y = Y(x, z); g.box(x - .30, y, z - .17, x + .30, y + .07, z + .17, 'step', r=.02, lm=4)
    # the green cabinet, the two bins before it, a low green post by the path
    y = -.42; g.box(15.95, y, -44.6, 17.75, y + 1.42, -43.2, 'cabin', r=.03, lm=7); g.box(15.88, y + 1.42, -44.67, 17.82, y + 1.52, -43.13, 'cabin', r=.02, lm=0); g.box(15.8, y - .02, -44.8, 17.9, y + .06, -41.4, 'step', lm=5)
    g.cyl((15.25, y, -42.6), (15.25, y + 1.0, -42.6), .09, 'green', n=10); g.cyl((21.7, -.1, -45.2), (21.7, 3.0, -45.2), .05, 'blue_', n=8) if False else None
    r = np.random.default_rng(77); V.hedge(g, r, [(15.35, -52.3), (15.35, -47.2)], w=.9, h=1.28, y=-.45, lm=5, solid=False, step=.8); V.hedge(g, r, [(16.6, -51.9), (16.6, -46.2)], w=1.7, h=1.42, y=-.45, lm=5, solid=False, step=.8); V.hedge(g, r, [(15.5, -59.4), (15.5, -55.2)], w=1.2, h=1.0, y=-.5, lm=5, solid=False, step=.9)
    for x0, z0, x1, z1, n, H, t in ((18.0, -53.5, 21.2, -41.6, 42, .95, (.98, 1.06, .70)), (17.6, -71.5, 20.9, -58.6, 40, 1.25, (.80, .92, .66)), (16.0, -79.0, 19.0, -72.0, 14, .7, (.86, .94, .66))):   # low spreading juniper, and the bigger bushes further on
        for i in range(n): x, z = x0 + (x1 - x0) * r.random(), z0 + (z1 - z0) * r.random(); shrub(g, r, x, z, 1.05 + .35 * r.random(), H * (.75 + .5 * r.random()), y=max(Y(x, z), -1.2) - .05, kind='low' if H < 1 else ('sumac', 'sumac2')[int(r.random() * 2)], tint=(.95, 1.02, .90))
    shrub(g, r, 19.0, -57.0, 2.3, 2.5, y=-.7, kind='sumac', tint=(.85, .95, .85))
    for x, z, R, H, t, n in [(15.7, -33.6, .55, .62, (1.12, 1.18, 1.16), 14), (16.4, -33.2, .5, .55, (1.12, 1.18, 1.16), 12), (16.0, -34.4, .5, .5, (1.05, 1.12, 1.08), 12), (17.6, -33.6, .8, .42, (.92, 1.06, .62), 16), (18.5, -33.2, .75, .42, (.92, 1.06, .62), 15), (18.9, -34.6, .5, .4, (.92, 1.06, .62), 10), (17.6, -29.2, .8, .42, (.86, .98, .60), 16), (18.5, -28.9, .85, .45, (.86, .98, .60), 18), (19.9, -28.4, .9, .5, (.72, .86, .52), 20), (20.9, -27.4, .9, .5, (.72, .86, .52), 20), (22.0, -27.0, .9, .6, (.80, .86, .56), 18), (16.4, -36.8, .4, .5, (1.0, .92, .70), 9), (17.4, -37.2, .4, .45, (1.0, .92, .70), 9),
        (19.75, -18.95, 1.15, 1.25, (.62, .72, .50), 60), (20.9, -18.0, .9, .5, (.82, .94, .62), 20), (22.3, -17.9, 1.1, .8, (.74, .84, .60), 32), (24.4, -17.4, .8, .5, (.86, .94, .66), 16), (26.6, -15.6, .8, .5, (.86, .94, .66), 16), (28.6, -13.6, 1.0, .75, (.80, .90, .62), 24), (31.4, -12.2, 1.0, .8, (.80, .90, .62), 24), (24.0, -20.6, .7, .4, (.90, .92, .70), 10)]: shrub(g, r, x, z, R * 1.12, H * 1.05, kind='mound2' if t[2] > 1 else 'mound' if H > .55 else 'low')
def build(g): stair(g); roof(g); beds(g)
