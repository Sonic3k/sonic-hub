"""the cameras of the film in the third and the second floor's halls, in the block's own measure: every point of the film's model is carried onto the drawing (tiles' measure north of the last upright, 3.50 → 3.30 m between it and the one before, the flight's 1.90 → 1.82 m of height), the camera then found from where the frame shows them. → sfm/s/hallcams.json {"3": {second: rvec, tvec}, "2": …}, metres of the block, heights from the fifth floor"""
import sys, json, os; sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/sfm')
def halls_():
    from halllat import hall
    return {3: (hall(3), -6.4), 2: (hall(2), -9.6)}
def carry(X):
    import numpy as np
    Z = X[:, 2]; z = np.where(Z < -13.02, Z, -13.02 + .943 * (Z + 13.02)); y = np.where(Z > -9.9, X[:, 1] * .958, X[:, 1]); return np.stack([X[:, 0], y, z], 1)
if __name__ == '__main__':
    import numpy as np, cv2; from sfit import K, D; O = {}
    for n, (h, y0) in halls_().items():
        O[str(n)] = {}; e_ = []
        for f, (R, t, im) in sorted(h.F.items()):
            q = [(h.X[p.point3D_id], p.xy) for p in im.points2D if p.has_point3D() and p.point3D_id in h.X]
            if len(q) < 30: continue
            P = carry(h.w(np.array([a for a, _ in q]))); P[:, 1] += y0; U = np.array([b for _, b in q], float); ok, r, tv, inl = cv2.solvePnPRansac(P, U, K, D, reprojectionError=14, iterationsCount=400, flags=cv2.SOLVEPNP_EPNP)
            if not ok: continue
            r, tv = cv2.solvePnPRefineLM(P[inl[:, 0]], U[inl[:, 0]], K, D, r, tv); e = np.hypot(*(cv2.projectPoints(P, r, tv, K, D)[0].reshape(-1, 2) - U).T); O[str(n)][f'{f / 29.97:.3f}'] = [float(v) for v in (*r.ravel(), *tv.ravel())]; e_.append(np.median(e))
        print(n, len(O[str(n)]), 'frames, middle miss %.1f px, worst %.1f' % (np.median(e_), max(e_)))
    json.dump(O, open('/home/claude/vb/sfm/s/hallcams.json', 'w'))
