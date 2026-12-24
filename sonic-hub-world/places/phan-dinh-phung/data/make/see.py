"""a quick look at shapes from given spots: python3 see.py <out> <what> '<x,y,z,heading,pitch,fov;…>' [spp] [w h]"""
import sys; sys.path.insert(0, '/home/claude/sch/make')
from glowpack import *; import light, smats, cv2, time
light.NORTH = 12.2
def look_(eye, h, p): a, b = np.radians(h), np.radians(p); return look(np.array(eye, float), np.array(eye, float) + [np.sin(a) * np.cos(b), np.sin(b), -np.cos(a) * np.cos(b)])
class Eye:
    def __init__(s, ms, hour='sang', lamps=()):
        s.pl = Place(ms[0], smats.M, '/home/claude/sch/tex', 4096, 16384, .3); q = light.hour(hour); s.pl.scene(q['sun'], q['sky'], lamps, others=ms[1:]); s.ex = dict(sang=.62, chieu=1., toi=9.)[hour]
    def __call__(s, eye, h, p, fov, w=760, h_=540, spp=8, ex=None, dn=True):
        f = w / 2 / np.tan(np.radians(fov / 2)); im, a, n, z = s.pl.sc.image(np.array(eye, float), look_(eye, h, p), f, w, h_, None, spp, 4)
        if dn: im = denoise(im, a, n)
        l = im @ [.3, .59, .11]; m = l[z < 200]; ex = ex or .30 / max(1e-5, float(np.exp(np.log(m.clip(1e-5)).mean()) * .55 + np.percentile(m, 75) * .45)); return tone(im, ex)[..., ::-1]
