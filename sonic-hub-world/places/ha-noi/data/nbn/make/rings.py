"""the ground each set has for its own (the frame's metres): the city leaves its houses, trees and poles out there"""
import numpy as np, school
def loc(P): c, s = np.cos(np.radians(school.RY)), np.sin(np.radians(school.RY)); P = np.array(P, float); return np.round(np.stack([school.OX + P[:, 0] * c + P[:, 1] * s, school.OZ - P[:, 0] * s + P[:, 1] * c], 1), 2)
NBN = loc(school.RING)
NBN03 = loc(school.RING03)
# Đội Cấn's ends flush with the lane's
EXT = [(-558, -181), (-556, -190), (-470, -192), (-438, -190), (-388.5, -190), (-388.5, -134), (-436, -134), (-452, -140), (-476, -141), (-507, -143.5), (-522, -140.5), (-531, -141.8), (-543.8, -137.5), (-551, -143), (-560, -148)]
def _dc():
    from shapely.geometry import Polygon
    q = Polygon(EXT).difference(Polygon(NBN).buffer(.02)); q = max(q.geoms, key=lambda g: g.area) if q.geom_type == 'MultiPolygon' else q
    return np.array(q.simplify(.03).exterior.coords)[:-1]
DC = _dc()
