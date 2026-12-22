"""pieces of the real walls out of video 3110, set straight and with the light evened out: the grain the old limewash is made from (crop/*.png)"""
import cv2, numpy as np, sys; sys.path.insert(0, '/home/claude/vb/sfm')
cap = cv2.VideoCapture('/home/claude/vb/vid/MVI_3110.MOV'); OUT = '/home/claude/vb/make/crop/'
def fr(t, n=3):
    """the sharpest frame within a tenth of a second"""
    o = []
    for d in np.linspace(-.12, .12, 2 * n + 1): cap.set(cv2.CAP_PROP_POS_MSEC, (t + d) * 1000); im = cap.read()[1]; o.append((cv2.Laplacian(cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1), cv2.CV_32F).var(), im))
    return max(o, key=lambda q: q[0])[1]
def crop(name, t, q, w, h, ppm=520, sig=.30, keep=.35):
    """q: the piece's corners in the frame (top left, top right, bottom right, bottom left); w, h its size in metres; sig: what is wider than this (m) is taken for light and evened out, but for `keep` of it"""
    W, H = int(w * ppm), int(h * ppm); m = cv2.getPerspectiveTransform(np.float32(q), np.float32([[0, 0], [W, 0], [W, H], [0, H]])); im = cv2.warpPerspective(fr(t), m, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255; l = np.where(im <= .04045, im / 12.92, ((im + .055) / 1.055) ** 2.4)
    s = sig * ppm; g = np.log(l + .004); b = cv2.GaussianBlur(g, (0, 0), s, borderType=cv2.BORDER_REFLECT); a = np.exp(g - b * (1 - keep) + np.median(b.reshape(-1, 3), 0) * (1 - keep)) - .004; a = np.clip(a / np.percentile(a.max(2), 99) * .75, 0, 1); o = np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055); cv2.imwrite(OUT + name + '.png', (o * 255).round().astype(np.uint8)); return o
C = dict(
 white1=(95.6, [(700, 110), (900, 90), (905, 380), (705, 380)], .42, .58),
 white2=(40.8, [(20, 540), (600, 505), (640, 560), (20, 630)], 1.05, .15),
 white3=(107.6, [(900, 20), (1270, 60), (1270, 330), (1000, 180)], .9, .55),
 stain1=(98.6, [(20, 330), (330, 300), (300, 690), (60, 690)], .85, .95),
 stain2=(100.4, [(20, 320), (380, 290), (340, 660), (20, 690)], .9, .9),
 beige=(107.6, [(20, 30), (330, 30), (150, 420), (20, 430)], .7, .8),
 ochre1=(47.1, [(930, 260), (1265, 250), (1265, 580), (930, 480)], .75, .62),
 ochre2=(52.8, [(830, 430), (1265, 440), (1265, 715), (800, 715)], .85, .55),
 ochrebase=(47.1, [(870, 470), (1275, 470), (1275, 718), (905, 718)], .95, .55),
 yellow1=(51.9, [(752, 10), (900, 10), (862, 715), (728, 715)], .3, 1.45),
 yellow2=(52.8, [(618, 10), (815, 10), (768, 715), (603, 715)], .3, 1.08),
 yellow3=(72.8, [(300, 215), (690, 205), (560, 470), (330, 640)], .85, .72),
 olive1=(51.9, [(300, 20), (505, 20), (505, 470), (300, 600)], .75, .95),
 olive2=(55.7, [(500, 60), (1000, 60), (1000, 520), (500, 640)], 1.3, 1.15),
 cement1=(72.8, [(760, 330), (960, 330), (1080, 700), (640, 700)], .9, 1.7),
 cement2=(53.0, [(20, 640), (300, 690), (300, 715), (20, 715)], .6, .12),
 cement3=(107.6, [(260, 480), (640, 520), (560, 700), (160, 640)], 1.2, 1.1))
if __name__ == '__main__':
    T = []
    for n, (t, q, w, h) in C.items(): im = crop(n, t, q, w, h); s = 300 / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s); c = np.full((320, 310, 3), 50, np.uint8); c[18:18 + im.shape[0], 5:5 + im.shape[1]] = (im[:300].clip(0, 1) * 255).astype(np.uint8); cv2.putText(c, n, (6, 13), 0, .45, (0, 255, 255), 1); T.append(c)
    while len(T) % 6: T.append(np.zeros_like(T[0]))
    cv2.imwrite('/home/claude/vb/sheets/crops.jpg', np.vstack([np.hstack(T[i:i + 6]) for i in range(0, len(T), 6)]), [1, 92])
