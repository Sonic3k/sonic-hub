"""quick looks at what is modelled, path-traced from a spot: L = Look(m, hour); L.pic(x, y, z, heading, pitch, fov) in the frame (y over the street)"""
import light, numpy as np, cv2, sys
from glowpack import *; from common import M, G0
EX = dict(sang=1.0, chieu=1.35, toi=40.)
def film(c, ex=1.):
    """the page's own curve (engine/glow.js: film)"""
    c = np.clip(c * ex, 0, None); x = c * (2.25 * np.maximum((c @ np.array([.3, .5, .2]))[..., None], 1e-6) ** .3); x = x / (1 + .8 * x) + .002; x = np.clip(x, 0, 1); return ((np.where(x <= .0031308, 12.92 * x, 1.055 * x ** (1 / 2.4) - .055)) * 255 + .5).astype(np.uint8)
class Look:
    def __init__(s, m, hour='sang', lamps=(), others=(), sun=True, over=False):
        q = light.hour(hour); s.p = Place.__new__(Place); s.p.m, s.p.mats, s.p.pics, s.p.near = m, M, 'tex', 5e-4; s.p.LM = np.full((len(m['P']), 2), -1.); sk = q['sky']; su = q['sun'] if sun else None
        if over: g = sk.mean((0, 1)); sk = np.full_like(sk, 0) + np.array([.92, .97, 1.03]) * .40 * np.linspace(1.35, .8, sk.shape[0])[:, None, None]; sk[sk.shape[0] // 2 + 2:] *= .35; su = None            # an overcast day, as on 1 March 2014
        s.p.scene(su, sk, lamps, (), 0, others=others); s.sc = s.p.sc
    def pic(s, x, y, z, h, p=0, fov=70, W=960, H=640, spp=12, ex=None, roll=0, depth=4, cx=None, f=None):
        r, q = np.radians(h), np.radians(p); d = np.array([np.sin(r) * np.cos(q), np.sin(q), -np.cos(r) * np.cos(q)]); a = np.array([np.cos(r), 0, np.sin(r)]); R = np.stack([a, np.cross(d, a), d]); rr = np.radians(roll); R = np.array([[np.cos(rr), np.sin(rr), 0], [-np.sin(rr), np.cos(rr), 0], [0, 0, 1]]) @ R
        f = f or W / 2 / np.tan(np.radians(fov / 2)); im, al, n, dep = s.sc.image(np.array([x, y + G0, z], float), R, f, W, H, None, spp, depth); im = denoise(im, al, n); l = im @ [.3, .59, .11]; near = (dep < 300) & (dep > 0); v = np.exp(np.log(np.maximum(l[near if near.mean() > .1 else np.ones_like(near)], 1e-4)).mean()); ex = ex or .30 / v ** .9 if ex is None else ex; return film(im, ex)[..., ::-1].copy()
