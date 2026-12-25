"""python3 groundpics.py : the asphalt and the cement without the clouds that repeat with every tile → tex/asph2.webp, conc2.webp (ship.py puts them in the place of asphalt and of pave's concrete)"""
import cv2, numpy as np
def flat(im, s, keep):
    f = im.astype(np.float32); t = np.tile(f, (3, 3, 1)); H, W = f.shape[:2]; q = cv2.GaussianBlur(cv2.resize(t, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), s / 4); L = cv2.resize(q, (W * 3, H * 3), interpolation=cv2.INTER_CUBIC)[H:2 * H, W:2 * W]; return f * (f.mean((0, 1)) / L) ** (1 - keep)
def grey(o, bgr, tint): o = o.mean(2, keepdims=True) * (1 - tint) + o * tint; return (o * (np.array(bgr) / o.mean((0, 1)))).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    cv2.imwrite('tex/asph2.webp', grey(flat(cv2.imread('tex/asphalt.webp'), 24, .22), (111, 110, 108), .4), [cv2.IMWRITE_WEBP_QUALITY, 82]); c = cv2.imread('tex/concrete.webp'); cv2.imwrite('tex/conc2.webp', grey(flat(c, 40, .28), c.mean((0, 1)), .6), [cv2.IMWRITE_WEBP_QUALITY, 82])
