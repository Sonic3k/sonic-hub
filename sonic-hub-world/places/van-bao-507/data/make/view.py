"""look at shapes: quick pictures by the same light that is baked"""
import sys, os, numpy as np, cv2, time
sys.path.insert(0, '/home/claude/vb/make'); sys.path.insert(0, '/home/claude/vb/rt')
from glowpack import *; from kit import Kit
import os
WB = np.array(eval(os.environ.get("WB", "(1., 1., 1.)")))
def filmed(x):
    """the curve the page draws with (engine/glow.js film)"""
    x = np.maximum(x, 0) * WB; x = x * 2.25 * np.maximum(x @ [.3, .5, .2], 1e-6)[..., None] ** .3; x = x / (1 + .8 * x) + .002; return ((np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 0, 1) ** (1 / 2.4) - .055)).clip(0, 1) * 255 + .5).astype(np.uint8)
class Look:
    auto = False
    def __init__(s, m, mats, sun=None, sk=None, lamps=(), portals=(), pshare=.5, pics='/home/claude/vb/make/tex', W=256):
        s.pl = Place(m, mats, pics, W, None, .02); s.pl.scene(sun, sk if sk is not None else sky('#9fb4c8', '#c9d3da', '#e6e6e0', '#8a8378'), lamps, portals, pshare)
    def pic(s, eye, at=None, R=None, f=None, fov=60, W=800, H=450, spp=24, ex=1., c=None, depth=5, name=None):
        R = look(eye, at) if R is None else R; f = f or W / 2 / np.tan(np.radians(fov) / 2); o, a, n, z = s.pl.sc.image(np.array(eye, float), np.asarray(R), f, W, H, c, spp, depth); o = denoise(o, a, n); ex = .21 / max(1e-4, float(np.exp(np.log(np.maximum(o @ [.3, .59, .11], 1e-3)).mean()))) ** .8 * ex if ex < 0 or s.auto else ex; im = filmed(o * abs(ex) * 1.6)[..., ::-1]
        if name: cv2.imwrite(name, im, [1, 90])
        return im
def sheet(ims, cols, path):
    h, w = ims[0].shape[:2]; r = -(-len(ims) // cols); S = np.full((r * (h + 6), cols * (w + 6), 3), 255, np.uint8)
    for i, im in enumerate(ims): y, x = divmod(i, cols); S[y * (h + 6):y * (h + 6) + h, x * (w + 6):x * (w + 6) + w] = im
    cv2.imwrite(path, S, [1, 90])
