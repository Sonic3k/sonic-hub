"""the yard's own concrete, grown out of the clean parts of the film's frames laid flat (sfm/yardpics.py): tex/yardcon.webp, 5.12 m a side"""
from gwall import *; import pickle
P = pickle.load(open('pic/yard_raw.pkl', 'rb')); g = P['Ground']['im'].astype(np.float32) / 255; X = lambda x: int(round((x + 9.6) * 50)); Z = lambda z: int(round((z + 1.4) * 50))
cut = lambda x0, z0, x1, z1: cv2.resize(g[Z(z0):Z(z1), X(x0):X(x1)], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
q = [cut(-7.35, .2, -5.25, 7.0), cut(-5.3, 9.4, -1.5, 11.2), cut(-2.35, 6.8, -1.2, 9.6)]
def flat(im, s): l = np.log(lin(im) + .004); b = cv2.GaussianBlur(l, (0, 0), s, borderType=cv2.BORDER_REFLECT); return srgb(np.exp(l - b * .85 + np.median(b.reshape(-1, 3), 0) * .85) - .004).astype(np.float32)
im = quilt(even([flat(p, 50) for p in q]), 512, 130, 52, 21); im = tone_to(im, '#7c7e81', 1.0); im = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_CUBIC); n = fbm(1024, 1024, 180, 180, 5, 3) - .5; im = im * (1 + .16 * n[..., None]); out('yardcon', im, 80); print('yardcon', im.mean((0, 1)))
