"""python3 tn_see.py <out> <hour> <spp> <set+set…> "x,y,z,heading,pitch,fov" … : quick looks at what is modelled, path-traced, in the school's own axes (heading 0: its north, 90: its east)"""
import sys; sys.path[:0] = ['/home/claude/tn/make', '/home/claude/sch/make']
import light, cv2; from glowpack import *; import tn, tn_crown, see
from kit import Kit
SETS = dict(xua=tn.xua, lop=tn.xua_lop, le02=tn.le('02'), le03=tn.le('03'), le05=tn.le('05'))
if hasattr(tn, 'nay'): SETS['nay'] = tn.nay
def done(f, lm=10): k = Kit(lm=lm); f(k); return k.done()
def main():
    out, hour, spp, names = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split('+'); light.NORTH = 27.3 - tn.PLACE[2]; ms = [done(SETS[n]) for n in names if n in SETS]
    if 'cay' in names: ms.append(done(lambda k: tn_crown.crowns(k, tn.TREES if 'xua' in names else tn.TREES2)))
    pl = Place(ms[0], tn.M, '/home/claude/tn/tex', 2048, 16384, .2); q = light.hour(hour); pl.scene(q['sun'], q['sky'], lampsof(ms[0], dict(tube=(.54, .58, .60), bulb=(1.7, 1.28, .76))) if hour == 'toi' else [], others=ms[1:]); o = []
    for w in sys.argv[5:]:
        x, y, z, h, p, f = map(float, w.split(',')); W, H = 960, 600; F = W / 2 / np.tan(np.radians(f / 2)); im, al, n, d = pl.sc.image(np.array([x, y, z]), see.look_((x, y, z), h, p), F, W, H, None, spp, 4); im = denoise(im, al, n); l = im @ [.3, .59, .11]; m = l[(d < 200) & (d > 0)]; v = np.exp(np.log(np.maximum(m, 1e-4)).mean()) if len(m) else .2; o.append(see.tone(im, .30 / v ** .9)[..., ::-1] if hasattr(see, 'tone') else tone(im, .30 / v ** .9))
    while len(o) % 2: o.append(np.zeros_like(o[0]))
    cv2.imwrite(out, np.vstack([np.hstack(o[i:i + 2]) for i in range(0, len(o), 2)]), [1, 88])
if __name__ == '__main__': main()
