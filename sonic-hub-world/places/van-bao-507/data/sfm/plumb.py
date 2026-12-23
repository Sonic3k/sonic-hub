"""is a view upright: where the most line segments that run up and down meet, as a lean of the plumb line toward east and toward south (degrees)"""
import sys; import around as A, yar2, cv2, numpy as np
A.L5, A.Y2 = yar2.L5, yar2.Y2; lsd = cv2.createLineSegmentDetector()
def plumb(view, t, half=9, minlen=34):
    im = cv2.cvtColor(A.shot(view, t), cv2.COLOR_BGR2GRAY); S = lsd.detect(im)[0].reshape(-1, 4); S = S[np.hypot(S[:, 2]-S[:, 0], S[:, 3]-S[:, 1]) > minlen]; N, L = [], []
    for x0, y0, x1, y1 in S:
        n = np.cross(view.ray(t, x0, y0)[1], view.ray(t, x1, y1)[1]); n /= np.linalg.norm(n); 
        if abs(n[1]) < .25: N.append(n); L.append(min(200, np.hypot(x1-x0, y1-y0)))
    if len(N) < 5: return None
    N, L = np.array(N), np.array(L); g = np.arange(-half, half+.01, .5); a, b = np.meshgrid(g, g); D = np.stack([np.tan(np.radians(a)), np.ones_like(a), np.tan(np.radians(b))], -1); D /= np.linalg.norm(D, axis=-1, keepdims=True); s = np.degrees(np.arcsin(np.abs(np.einsum('ijk,nk->ijn', D, N)).clip(0, 1))); w = (L*np.exp(-(s/.6)**2)).sum(-1); i, j = np.unravel_index(w.argmax(), w.shape); return round(float(a[i, j]), 1), round(float(b[i, j]), 1), round(float(w.max()/L.sum()), 2), len(N)
if __name__ == '__main__':
    for n, T in (('LAN', (66, 69, 72, 76, 78, 81, 84.5, 86, 88.7)), ('LOG', (170.5, 172, 173.5, 175, 176, 177, 178, 181, 184)), ('GAL', (1.2, 3, 4.6, 8, 12, 18.3, 30, 36.8)), ('YAR', (89, 91, 93, 96, 98, 101)), ('Y2', (89, 90, 91, 92, 93)), ('STR', (256, 258, 262, 264, 268, 269, 271, 272, 274, 276))):
        for t in T:
            try: print(n, t, 'plumb leans east, south (deg):', plumb(getattr(A, n), t))
            except Exception as e: print(n, t, 'no', e)
