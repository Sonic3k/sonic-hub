"""Veterans Park, Redondo Beach, 22/8/2021: its numbers. x east, z south, metres from 33.8375 N 118.3895 W; y up from the level the lawn lies about (15.0 m over the height system's zero; the sea that evening about 14 m below).
Where a thing stands: solved from his own pictures of that evening, seven of them together (one lens, a pose each: standpoints.js), beside the laser survey of 2016; the walks, the roads, the houses: OpenStreetMap. EVIDENCE.md says which"""
import os, json, math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as Box
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(HERE, 'land.json')))
HX, HZ, HC = L['x0'], L['z0'], L['c']; HG = np.array(L['y'], float) / 100
def h(x, z):
    """the ground's height (the survey, a net of 1.5 m)"""
    u, v = (np.asarray(x, float) - HX) / HC, (np.asarray(z, float) - HZ) / HC; i = np.clip(np.floor(u).astype(int), 0, HG.shape[1] - 2); j = np.clip(np.floor(v).astype(int), 0, HG.shape[0] - 2); a, b = np.clip(u - i, 0, 1), np.clip(v - j, 0, 1)
    return HG[j, i] * (1 - a) * (1 - b) + HG[j, i + 1] * a * (1 - b) + HG[j + 1, i] * (1 - a) * b + HG[j + 1, i + 1] * a * b
Y = lambda x, z: float(h(x, z))
SEA = -14.0
# ---- the ground
way = lambda n, w, cap=2: LineString(L[n]).buffer(w / 2, cap_style=cap, join_style=1)
PROM = LineString(L['walk'])                                                              # the iron railing's line, along the walk's seaward side (the survey)
WALKS = dict(main=2.1, slant=1.75, south=2.2, toward=2.3, front=2.6, cut=1.9, wcwalk=1.5, mid=5.2, stairs=2.2, paved=3.0)
SHOREWALK, ROADSIDE = LineString(L['shorewalk']), LineString(L['walk'])
# ---- the tables on their slabs: x, z, which way the slab's long side runs (degrees from north), where the bin stands on it (along, across, metres). The slabs: the survey's own light on the ground; the bins: his pictures (None: by the others)
TABLES = [(-7.0, 49.6, 20, (.9, 1.05)), (-16.5, 44.5, 14, (1.45, 1.0)), (-22.3, 37.4, 14, (1.5, 1.0)), (-5.75, 32.0, 5, (1.9, .3)), (-7.2, 63.42, -36, (1.23, 1.14)), (-29.4, 55.9, 2, (-1.85, .1)), (-20.3, 88.9, -20, (1.75, -.2)), (-23.4, 48.7, 5, (1.5, 1.0)), (-16.5, 57.2, 10, (1.2, .6)),
          (-16.5, 73.2, -7, (1.5, 1.0)), (-25.8, 67.3, 0, (1.5, 1.0)), (-9.2, 82.4, 4, (1.5, 1.0)), (-8.6, 91.2, -55, (1.5, 1.0)), (-22.6, 26.1, 17, (1.5, 1.0)), (-31.7, 26.3, 9, (1.5, 1.0))]
SLAB = (3.05, 4.4)
WORN = [(-11.2, 46.9, 1.9, 1.5, 10), (-8.9, 51.2, 1.6, 1.3, 40), (-7.9, 53.8, 1.5, 1.2, 80), (-9.6, 64.9, 2.6, 2.1, 20), (-8.0, 66.6, 2.2, 1.6, 65), (-4.4, 59.4, 2.2, 1.6, 100), (-10.5, 61.3, 1.4, 1.1, 0), (-13.6, 67.5, 1.7, 1.2, 130), (-17.5, 48.6, 1.8, 1.4, 30), (-15.2, 76.0, 1.9, 1.3, 70), (6.5, 66.0, 2.4, 1.7, 15), (12.0, 58.5, 2.2, 1.5, 110)]     # where the lawn is worn to straw: x, z, how wide each way, turned; the first eight from IMG_7873, 7875, 7877, the last four GUESSED
BARE = [(-28.2, 62.7, 2.7, 2.0, 15), (-30.6, 64.6, 1.9, 1.4, 60), (-26.0, 61.7, 1.8, 1.3, 100)]                                    # bare earth under the pruned tree (IMG_7876)
BENCHES = [(-31.5, 64.4, 263), (-21.6, 97.6, 252), (-24.9, 84.5, 252), (-35.2, 39.2, 262), (-37.0, 26.0, 262), (-28.9, 74.0, 258)]                                                  # which way they look: over the walk to the sea; the first three from his pictures, two from the survey
# ---- the palms: x, z, how high the head stands, which way and how far it leans, [m]; from the survey, five years on
FAN = [(6.2, 49.0, 20.4), (3.1, 50.7, 20.0), (3.4, 57.0, 21.4), (2.0, 63.1, 21.0), (1.7, 69.1, 18.0), (1.9, 70.6, 20.3), (1.9, 77.2, 18.9), (1.3, 83.7, 18.0), (.8, 90.3, 19.8), (8.7, 96.6, 20.2), (12.4, 93.6, 20.1), (3.6, 100.9, 19.5), (17.5, 89.8, 18.4), (22.0, 85.0, 19.6), (27.8, 81.4, 19.6), (32.6, 77.2, 20.1), (-.1, 97.8, 19.6),
       (11.7, 52.6, 20.4), (17.6, 56.1, 18.4), (24.0, 58.9, 20.0), (29.2, 62.1, 20.0), (34.9, 65.0, 20.0), (38.8, 68.4, 20.6), (38.7, 73.0, 20.1), (41.1, 79.2, 20.0), (25.5, 89.8, 20.1)]
FARPALM = [(-3.4, -255.7, 21.7), (106.5, -248.4, 29.2), (106.2, -241.2, 30.1), (108.3, -235.0, 31.7), (108.8, -225.1, 28.6), (140.0, -214.1, 28.1), (142.8, -163.1, 32.3), (77.7, -143.4, 22.5), (70.0, -139.7, 22.6), (147.2, -111.6, 25.8), (45.9, -99.0, 17.5), (52.6, -95.8, 19.1), (203.9, -79.9, 26.2), (198.5, -79.9, 25.5), (159.0, -64.2, 21.6), (8.6, -58.7, 24.7), (154.8, -56.8, 21.7), (97.9, -55.8, 22.6), (117.6, -39.1, 21.2), (-7.9, -38.5, 19.4), (82.2, -36.3, 19.9), (117.4, -35.4, 22.9), (98.8, -27.5, 23.1), (119.1, 11.7, 21.7), (124.0, 17.8, 26.0), (79.7, 60.6, 24.0), (81.0, 66.2, 20.9), (74.2, 66.0, 22.4), (72.4, 71.0, 21.8), (79.3, 74.2, 22.6), (75.7, 76.0, 23.0), (133.8, 82.5, 27.4), (67.5, 85.0, 18.6), (64.0, 88.4, 20.2), (117.2, 116.8, 24.4), (109.8, 124.0, 24.4), (105.1, 129.9, 21.6), (163.0, 135.6, 28.2), (145.6, 139.3, 25.0), (97.3, 139.8, 21.9), (163.4, 146.9, 26.5), (164.1, 164.7, 27.2), (145.4, 166.3, 30.9), (147.9, 191.9, 28.1), (166.1, 196.1, 22.2)]                                                                    # beyond the park: thin tall heads of the survey
DATE = [(7.4, 87.4, 8.2), (26.2, 69.8, 9.0)]
LAMPS = [(-57.5, -12.8, 6.7), (-54.0, 17.4, 6.7), (-49.8, 47.5, 7.2), (-46.0, 77.6, 7.2), (-36.6, 106.0, 7.0)]                      # along the lower road, an arm over it: their feet from the survey, how high from three pictures
POSTS = [(8.2, 30.2, 6.7), (12.6, -4.7, 6.3), (27.4, 59.0, 6.3), (43.5, 40.5, 6.3), (58.4, 25.2, 6.3)]                                    # the walks' lamps, a white acorn on a slim post: the first from two pictures, the rest from the survey and IMG_7877
TWIN = [(35.9, 93.5, 9.4), (.2, 106.0, 9.4), (67.8, 91.8, 9.5)]                                                                   # the car park's lamps, two arms each (IMG_7867; the survey)
GULLS = [(-14.6, 59.8, 160), (-15.1, 61.6, 110), (-14.4, 62.2, 95), (-13.3, 61.9, 200), (-12.5, 63.5, 80), (-11.0, 60.9, 95), (-11.1, 62.0, 80), (-9.5, 64.7, 70), (-7.9, 55.6, 260), (-5.6, 53.4, 285), (-5.3, 56.2, 20)]                     # on the grass (IMG_7873, 7875): x, z, which way they look
FENCE = [(-20.6, 21.4), (-17.7, 22.4), (4.9, 22.2), (6.9, 21.0)]                                                                    # round the old fig: flat iron pickets on posts 3 m apart
