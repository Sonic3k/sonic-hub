"""python3 ground.py <picture>: a plan of what lies on the ground in each time of the school, every surface that is flat between -0.35 and 0.75 m in its set's colour, what one cannot walk through grey.
What is left white has no ground at all: fine under a house, a hole where one can look at it"""
import sys, numpy as np, cv2, sets
X0, X1, Z0, Z1, S = -14., 96., -16., 113., 8
INK = dict(chung=(170, 200, 170), cay=(150, 150, 200), xua=(200, 190, 120), cu=(140, 200, 230), dang=(120, 160, 220), moi=(210, 160, 200), trong=(220, 220, 150))
made = {n: sets.ALL[n]().done() for n in INK}; R = []
at = lambda v: tuple(int(q) for q in (np.asarray(v, float) - [X0, Z0]) * S)
for p in ('k07', 'k08', 'k10'):
    im = np.full((int((Z1 - Z0) * S), int((X1 - X0) * S), 3), 255, np.uint8)
    for n in sets.TIMES[p]:
        if n not in made: continue
        m = made[n]; Q = m['P'][np.asarray(m['T']).reshape(-1, 3)]; N = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]); flat = N[:, 1] / (np.linalg.norm(N, axis=1) + 1e-12) > .8; e = flat & (Q[:, :, 1].max(1) < .75) & (Q[:, :, 1].min(1) > -.35)
        for t in Q[e]: cv2.fillPoly(im, [np.round((t[:, [0, 2]] - [X0, Z0]) * S * 16).astype(np.int32)], INK[n], cv2.LINE_8, 4)
    for n in sets.TIMES[p]:
        for s in (made[n]['solids'] if n in made else ()):
            if s[4] > 1.9 and s[1] < 1: cv2.rectangle(im, at((s[0], s[2])), at((s[3], s[5])), (90, 90, 90), -1)
    for x in range(-10, 96, 10): cv2.putText(im, str(x), (at((x, 0))[0], 12), 0, .4, (0, 0, 255), 1)
    for z in range(-10, 113, 10): cv2.putText(im, str(z), (2, at((0, z))[1]), 0, .4, (0, 0, 255), 1)
    cv2.putText(im, p, (400, 40), 0, 1, (0, 0, 0), 2); R.append(im)
cv2.imwrite(sys.argv[1], np.hstack(R), [1, 88])
