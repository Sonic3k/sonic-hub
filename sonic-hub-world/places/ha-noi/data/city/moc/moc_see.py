"""python3 moc_see.py out 'place[+set…]: x,y,z,heading,pitch,fov' … : a landmark looked at in its own axes (heading 0: from the street, facing it)"""
import sys; sys.path[:0] = ['/home/claude/moc/make', '/home/claude/sch/make']
import light, cv2; from glowpack import *; import moc, see
from kit import Kit
def ground(y=0.):
    k = Kit(lm=0); k.quad((-300, y - .02, 300), (300, y - .02, 300), (300, y - .02, -300), (-300, y - .02, -300), 'slabs'); return k.done()
def main():
    o = []
    for a in sys.argv[2:]:
        names, v = a.split(':'); names = names.split('+'); light.NORTH = 27.3 - moc.PLACE[moc.SETS[names[0]][0]][2]; pl = Place(moc.SETS[names[0]][1]().done(), moc.M, '/home/claude/moc/tex', 2048, 16384, .2); q = light.hour('sang'); pl.scene(q['sun'], q['sky'], others=[moc.SETS[n][1]().done() for n in names[1:]] + [ground(moc.LOW.get(moc.SETS[names[0]][0], 0.))])
        for w in v.split(';'):
            x, y, z, h, p, f = map(float, w.split(',')); W, H = 900, 640; F = W / 2 / np.tan(np.radians(f / 2)); im, al, n, d = pl.sc.image(np.array([x, y, z]), see.look_((x, y, z), h, p), F, W, H, None, 10, 4); im = denoise(im, al, n); l = im @ [.3, .59, .11]; m = l[d < 200]; o.append(tone(im, .30 / max(1e-5, float(np.percentile(m, 70))))[..., ::-1])
    while len(o) % 2: o.append(np.zeros_like(o[0]))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(o[i:i + 2]) for i in range(0, len(o), 2)]), [1, 88])
if __name__ == '__main__': main()
