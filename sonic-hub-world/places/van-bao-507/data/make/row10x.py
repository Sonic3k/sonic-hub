"""the fronts of 41, 43 and 45 anew: his own pictures of 13 July 2010, laid over the smaller ones taken out of the film of 2013 (they decide where things sit)"""
import numpy as np, cv2, sys
K = 2.4; F = '/home/claude/vb/full/'
PH = {3834: '2847f0_1600_IMG_3834.jpg', 3833: '7c2b57_1600_IMG_3833.jpg', 3832: '1de7f8_1600_IMG_3832.jpg', 3831: 'ed1ae6_1600_IMG_3831.jpg'}
S = cv2.SIFT_create(9000, contrastThreshold=.012); cl = cv2.createCLAHE(3., (6, 6)); bf = cv2.BFMatcher()
def feat(im, m=None): return S.detectAndCompute(cl.apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)), m)
ph = {n: cv2.imread(F + f) for n, f in PH.items()}; FT = {n: feat(cv2.resize(i, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)) for n, i in ph.items()}
if __name__ == '__main__':
    for n in ('a41u', 'a41l', 'a43u', 'a43l', 'a45u', 'a45l', 'a47', 'a49u', 'a49l'):
        z = np.load(f'pic/{n}.npz'); im = cv2.resize(z['im'], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); m = cv2.resize(z['m'].astype(np.uint8), (im.shape[1], im.shape[0])) * 255; kf, df = feat(im, m)
        for q, (kp, dp) in FT.items():
            g = [a for a, b in bf.knnMatch(df, dp, k=2) if a.distance < .82 * b.distance]
            if len(g) < 8: continue
            a = np.float32([kf[x.queryIdx].pt for x in g]); b = np.float32([kp[x.trainIdx].pt for x in g]) * 2; H, ok = cv2.findHomography(a, b, cv2.USAC_MAGSAC, 8, maxIters=50000, confidence=.9999); print(n, q, len(g), int(ok.sum()) if ok is not None else None)
