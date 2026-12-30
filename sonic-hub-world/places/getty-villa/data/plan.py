"""Where things stand in the garden, metres: x to the right hand of one who looks up to the house, z down the garden, y up from its paths; the origin is the garden's middle (34.04494 N, 118.56522 W, its long axis 34.65° east of north).
From the map (OpenStreetMap: the paths, the pool, the arbours, the benches), the aerial picture (USGS/NAIP 2022, public domain) and eight of his pictures solved together against them (EVIDENCE.md): the columns stand 3.92 m apart, 14.4 m to each side; along the garden good to some .2 m."""
import math, numpy as np
B, ZN, XC = 3.92, -45.5, 14.40                       # a bay; the line of the house's columns; the walks' columns to each side
NB = 23; ZS = ZN + B * NB                             # (the south walk's columns towards the garden: 44.66)
WALK_Y, SOUTH_Y, PORCH_Y = .45, -.55, 1.05            # the floors: the two long walks, the south walk under the garden, the house's porch
XW = 19.25                                            # the long walks' back wall
COL_D, COL_H, ENT = .64, 4.00, .84                    # a walk's column; what lies on it
cz = lambda k: ZN + B * k
POOL = dict(x=4.02, z0=-31.75, z1=31.45, coping=.60, y=.42, deep=-.42, apse=2.62, tip=1.95)
CROSS = (-26.95, -10.45, 10.2, 26.7); CW = .85        # the cross paths, half their width
SIDE = 18.65                                          # where a path goes out to the pool's rim, in the south half
LONG = (5.60, 7.22)                                   # the long paths beside the pool
ARB = dict(x0=4.95, x1=8.65, z0=-20.75, z1=-16.75)
EX = (6.60, -41.0, 2.46)                              # the round benches: middle, the paving's radius
PALMS = ((-9.10, -6.45, 4.9, 4.2), (-8.85, .45, 3.15, 3.8), (9.15, -6.3, 4.1, 4.0), (9.05, .6, 3.4, 3.8))
LAURELS = [(s * (11.45 + .16 * (-1) ** i), z) for s in (-1, 1) for i, z in enumerate((-31.0, -22.9, -18.7, -14.4, -6.4, -2.1, 2.2, 6.5, 14.6, 18.8, 23.1, 31.0))]
def wavy(s, z): return s * 11.40 + .36 * math.sin(2 * math.pi * (z - .2) / 4.25)
