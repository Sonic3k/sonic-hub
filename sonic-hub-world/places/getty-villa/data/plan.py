"""Where things stand in the garden, metres: x to the right hand of one who looks up to the house, z down the garden, y up from its paths; the origin is the garden's middle (34.04494 N, 118.56522 W, its long axis 34.65° east of north).
From the map (OpenStreetMap: the paths, the pool, the arbours, the benches), the aerial picture (USGS/NAIP 2022, public domain) and eight of his pictures solved together against them (EVIDENCE.md): the columns stand 3.92 m apart, 14.4 m to each side; along the garden good to some .2 m."""
import math, numpy as np
B, ZN, XC = 90.26 / 22, -45.6, 14.40                       # a bay; the line of the house's columns; the walks' columns to each side
NB = 22; ZS = ZN + B * NB                             # (the south walk's columns towards the garden: 44.66)
WALK_Y, SOUTH_Y, PORCH_Y = .25, 0., 1.24              # the floors: the two long walks; the south walk, level with the garden's paths; the house's porch
XW = 18.65                                            # the long walks' back wall
COL_D, COL_H, ENT = .50, 3.86, .84                    # a walk's column; what lies on it
SB, SN, SD, SR, GAP = 3.2, 9, 4.5, 1.86, .88          # the south walk (0617-0619, 0632, 0635, 0636, 0639-0641 solved together): a bay, how many, from its white columns to its stone ones, from these to the railing, half the way through its bench
cz = lambda k: ZN + B * k
POOL = dict(x=4.02, z0=-31.75, z1=31.45, coping=.60, y=.35, deep=-.49, apse=2.62, tip=1.95)
CROSS = (-26.95, -10.45, 10.2, 26.7); CW = .85        # the cross paths, half their width
SIDE = 18.65                                          # where a path goes out to the pool's rim, in the south half
LONG = (5.60, 7.22)                                   # the long paths beside the pool
ARB = dict(x0=4.95, x1=8.2, z0=-20.75, z1=-16.75)            # (its outer posts: 0584, 0610, 0620)
EX = (6.68, -41.4, 2.58)                              # the round benches: middle, the paving's radius
PALMS = ((-9.20, -4.10, 6.3, 5.0), (-9.10, 4.10, 5.0, 4.6), (9.10, -4.20, 3.9, 4.4), (9.15, 4.20, 6.0, 4.8))          # (where: the laser survey of 2016, two and two about the garden's middle, and 0594, 0610, 0620, 0647, 0650; how tall: 0594, 0646, 0578)
PIPES = (-18.75, -.15, 18.45); SLOT = 6.2               # the pool's three stubs, and its slots, one at its middle and one every so far (0605, 0608, 0610)
LAURELS = [(s * (11.42 + .36 * (-1 if z == 2.6 else (-1) ** i)), z) for s in (-1, 1) for i, z in enumerate((-31.0, -22.9, -18.7, -14.4, -6.4, -2.1, 2.6, 6.5, 14.6, 18.8, 23.1, 31.0))]
def wavy(s, z): return s * 11.40 + .36 * math.sin(2 * math.pi * (z - .2) / 4.25)
