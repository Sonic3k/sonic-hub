"""the ground each set has for its own (the frame's metres): the city leaves its houses, trees and poles out there"""
import numpy as np, school
def loc(P): c, s = np.cos(np.radians(school.RY)), np.sin(np.radians(school.RY)); P = np.array(P, float); return np.round(np.stack([school.OX + P[:, 0] * c + P[:, 1] * s, school.OZ - P[:, 0] * s + P[:, 1] * c], 1), 2)
NBN = loc([(-10.4, -1.3), (-1.0, -1.3), (-1.0, -13.8), (15.0, -13.8), (15.0, -11.8), (22.4, -12.0), (38.7, -12.0), (39.6, -25.), (40.6, -31.5), (45.6, -32.2), (46.2, -37.0), (61.7, -35.8), (67.4, -33.6), (69.6, -21.6), (69.4, -17.6), (62.8, -18.4), (61.0, .9), (59.2, 4.8), (59.2, 12.2), (48.0, 12.2), (48.0, 14.8), (26.7, 14.8), (26.7, 28.6), (24.9, 28.6), (24.9, 31), (17.8, 31), (17.8, 38.2), (13.2, 38.2), (13.2, 50.), (-.4, 50.), (-.4, 38.2), (-5.2, 38.2), (-5.2, 30.2), (-10.4, 30.2)])
# Đội Cấn's ends flush with the lane's
EXT = [(-558, -181), (-556, -190), (-470, -192), (-438, -190), (-388.5, -190), (-388.5, -134), (-436, -134), (-452, -140), (-476, -141), (-507, -143.5), (-522, -140.5), (-531, -141.8), (-543.8, -137.5), (-551, -143), (-560, -148)]
def _dc():
    from shapely.geometry import Polygon
    q = Polygon(EXT).difference(Polygon(NBN).buffer(.02)); q = max(q.geoms, key=lambda g: g.area) if q.geom_type == 'MultiPolygon' else q
    return np.array(q.simplify(.03).exterior.coords)[:-1]
DC = _dc()
