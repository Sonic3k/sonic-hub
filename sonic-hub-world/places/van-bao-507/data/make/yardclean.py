"""the straight-on pictures of the yard, the roofs under our balcony and the villa's wall (sfm/yardpics.py), made fit to be worn: what stood before them taken out, the missing corners filled (pic/yard.pkl)"""
import pickle, cv2, numpy as np
P = pickle.load(open('pic/yard_raw.pkl', 'rb')); O = {}
def lin(a): a = a.astype(np.float32) / 255; return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def fill(im, hole, r=5): return cv2.inpaint(im, (hole > 0).astype(np.uint8), r, cv2.INPAINT_TELEA)
def poly(im, pts): m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.round(np.array(pts, float)).astype(np.int32)], 255); return m
def put(n, im, m=None, of=None): p = dict(P[of or n]); p['im'] = im; p['m'] = np.ones(im.shape[:2], bool) if m is None else m; O[n] = p
def paste(im, src, dst, k=6):
    """dst (x0, y0, x1, y1) takes the look of src, tiled and mirrored, with soft edges"""
    x0, y0, x1, y1 = dst; a, b, c, d = src; s = im[b:d, a:c]; w, h = x1 - x0, y1 - y0; t = np.hstack([s, s[:, ::-1]]); t = np.vstack([t, t[::-1]]); t = np.tile(t, (h // t.shape[0] + 1, w // t.shape[1] + 1, 1))[:h, :w].astype(np.float32)
    m = np.zeros(im.shape[:2], np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), k)[..., None]; f = im.astype(np.float32); g = f.copy(); g[y0:y1, x0:x1] = t; return (f * (1 - m) + g * m).clip(0, 255).astype(np.uint8)
t = P['Tank']['im']; put('Tank', fill(t, ~P['Tank']['m']))
r = P['R307b']['im'].copy(); m = cv2.dilate((~P['R307b']['m']).astype(np.uint8), np.ones((9, 9))) > 0; q = cv2.resize(r, (r.shape[1] // 4, r.shape[0] // 4), interpolation=cv2.INTER_AREA); q = cv2.resize(fill(q, cv2.resize(m.astype(np.uint8), (q.shape[1], q.shape[0]), interpolation=cv2.INTER_NEAREST), 4), (r.shape[1], r.shape[0]), interpolation=cv2.INTER_CUBIC); r = np.where(m[..., None], q, r)
r[int(2.35 * 90):] = r[int(2.35 * 90) - (r.shape[0] - int(2.35 * 90)):int(2.35 * 90)][::-1]; put('R307b', r)
v = P['V_north']['im'].copy(); h, w = v.shape[:2]; X = lambda x: int(round((.55 - x) * 50)); Y = lambda y: int(round((-2.3 - y) * 50)); put('V_north', v)
s = P['W_strip']['im']; put('W_blind', cv2.resize(s[int((2.9 + .95) * 60):int((2.9 + 2.3) * 60), int(.62 * 60):int(2.02 * 60)], None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC), of='W_strip')
for n in ('T1', 'R207', 'ShedS', 'Sheds', 'Back'): put(n, P[n]['im'])
q = P['W_strip']['im'][:int(6.7 * 60), int(2.2 * 60):int(3.36 * 60)]; put('W_wall', q, of='W_strip')
pickle.dump(O, open('pic/yard.pkl', 'wb'))
H = max(o['im'].shape[0] for o in O.values()); S = np.hstack([cv2.copyMakeBorder(o['im'], 0, H - o['im'].shape[0], 0, 6, cv2.BORDER_CONSTANT) for o in O.values()]); cv2.imwrite('../sheets/yc.jpg', S, [1, 92]); print({n: o['im'].shape[:2] for n, o in O.items()}, S.shape); print({n: (lin(o['im'][..., ::-1]).reshape(-1, 3).mean(0)).round(2).tolist() for n, o in O.items()})
