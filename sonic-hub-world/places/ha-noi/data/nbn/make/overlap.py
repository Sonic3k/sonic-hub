"""which of the city's houses stay and stand in mine: overlap(footprint triangles (n, 3, 2), rings) → [(square metres, centre, height)]"""
import numpy as np, cv2, town
def overlap(tris, rings, S=8, least=1.5):
    lo, hi = tris.min((0, 1)) - 2, tris.max((0, 1)) + 2; W, H = ((hi - lo) * S).astype(int) + 1; o = np.zeros((H, W), np.uint8)
    for t in tris: cv2.fillPoly(o, [((t - lo) * S).astype(np.int32)], 1)
    R = []
    for h, P in town.houses(lo[0] - 30, lo[1] - 30, hi[0] + 30, hi[1] + 30, rings):
        q = np.zeros_like(o); cv2.fillPoly(q, [((P - lo) * S).astype(np.int32)], 1); a = float((q & o).sum()) / S / S
        if a > least: R.append((round(a, 1), P.mean(0).round(1).tolist(), h['h']))
    return sorted(R, reverse=True)
