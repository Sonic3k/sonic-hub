from row10 import *
V = cv2.VideoCapture('/home/claude/vb/vid/MVI_3109.MOV')
def frame(t): V.set(cv2.CAP_PROP_POS_MSEC, t * 1000); return V.read()[1]
S = cv2.SIFT_create(6000, contrastThreshold=.02); cl = cv2.createCLAHE(3., (8, 8))
def feat(im, mask=None): g = cl.apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)); return S.detectAndCompute(g, mask)
ph = {n: cv2.imread(f'/home/claude/vb/full/{f}') for n, f in ((3834, '2847f0_1600_IMG_3834.jpg'), (3833, '7c2b57_1600_IMG_3833.jpg'), (3832, '1de7f8_1600_IMG_3832.jpg'), (3831, 'ed1ae6_1600_IMG_3831.jpg'))}
FP = {n: feat(cv2.resize(im, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)) for n, im in ph.items()}
bf = cv2.BFMatcher(); out = {}
for t in np.arange(249, 264, .5):
    im = frame(t); kf, df = feat(im)
    if df is None or len(kf) < 50: continue
    for n, (kp, dp) in FP.items():
        m = [a for a, b in bf.knnMatch(df, dp, k=2) if a.distance < .8 * b.distance]
        if len(m) < 8: continue
        p = np.float32([kf[a.queryIdx].pt for a in m]); q = np.float32([kp[a.trainIdx].pt for a in m]) / .6; Hm, ok = cv2.findHomography(p, q, cv2.USAC_MAGSAC, 6, maxIters=20000, confidence=.999)
        if ok is None: continue
        ok = ok.ravel().astype(bool); print(t, n, len(m), 'inliers', ok.sum())
        if ok.sum() >= 18: out[(float(t), n)] = (p[ok], q[ok])
import pickle; pickle.dump(out, open('row10m.pkl', 'wb')); print(len(out))
