"""python3 giveway.py : what of the estate's surroundings (places/ha-noi, set `far`) stays when the city's own streets stand round it, and what gives way to them → ../out/estate.pkl:
ring: middles of the triangles that give way (they become a part of their own, `ring`: refit.py); keep: a plan of half metres, 1 where something of the estate stands or lies; hold: its outline, where the city has no ground and no houses of its own"""
import sys; sys.argv = ['x']; sys.path.insert(0, '/home/claude/vb/make')
import numpy as np, cv2, pickle, shapely; from shapely.geometry import Polygon; import block32 as B
Z1 = 47.                                                                             # (south of this the film saw nothing of the street: from here on it is the map's)
def main():
    m = B.outside_all(2013).done(); P = m['P'][m['T']]; tag = np.array([str(x) for x in m['tag']]); c = P.mean(1); n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); up = np.abs(n[:, 1]) > .9 * np.linalg.norm(n, axis=1); node = m['D']
    hotel = (c[:, 0] > -16.5) & (c[:, 0] < 14.5) & (c[:, 2] > -57) & (c[:, 2] < -30.5) & (P[:, :, 0].max(1) - P[:, :, 0].min(1) < 60); ring = (tag == 'skyline') | ((tag == 'houses') & ~hotel) | (np.isin(tag, ['vanbao', 'garden', 'street', 'tall', 'south']) & (c[:, 2] > Z1)); ring |= (tag == 'tall') & (c[:, 0] > 62); ring &= node < 0; print(len(P), 'triangles,', ring.sum(), 'give way'); k = ~ring & (node < 0)
    R = .5; x0, z0, x1, z1 = -110, -110, 110, 110; W, H = int((x1 - x0) / R), int((z1 - z0) / R); f = lambda p: np.round((p[:, [0, 2]] - [x0, z0]) / R * 16 - 8).astype(np.int32); high, low = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)
    for p, t in zip(P[k], tag[k]):
        y = p[:, 1].max(); (cv2.fillPoly(high, [f(p)], 1, cv2.LINE_8, 4) if y > -10.4 and t not in ('garden',) else None); cv2.fillPoly(low, [f(p)], 1, cv2.LINE_8, 4) if y > -13.6 and t != 'bikes' else None
    all_ = cv2.morphologyEx(cv2.copyMakeBorder(low, 20, 20, 20, 20, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))[20:-20, 20:-20]; all_ = cv2.morphologyEx(all_, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); cn, hi = cv2.findContours(all_, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); pol = []
    for i, q in enumerate(cn):
        if hi[0][i][3] >= 0 or cv2.contourArea(q) < 200: continue
        pol.append(Polygon(cv2.approxPolyDP(q, 1.0, True)[:, 0] * R + [x0 + R / 2, z0 + R / 2]).buffer(0))
    hold = shapely.unary_union(pol); print('hold', round(hold.area), 'm2', [round(v) for v in hold.bounds]); pickle.dump(dict(ring=c[ring].astype(np.float32), high=high, low=low, box=(x0, z0, x1, z1), R=R, hold=hold), open('/home/claude/vb/out/estate.pkl', 'wb'), 4)
    im = np.dstack([high * 120, all_ * 70, low * 60]).astype(np.uint8)
    for g in getattr(hold, 'geoms', [hold]): cv2.polylines(im, [np.round((np.array(g.exterior.coords) - [x0, z0]) / R).astype(np.int32)], True, (255, 255, 255), 1)
    cv2.imwrite('/tmp/hold.png', cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
if __name__ == '__main__': main()
