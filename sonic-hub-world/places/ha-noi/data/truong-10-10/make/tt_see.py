"""python3 tt_see.py <out> <hour> <spp> <set+set…> "x,y,z,heading,pitch,fov" … : quick looks at what is modelled, path-traced, in the school's own axes (heading 0: away from the lane, 90: toward the field)"""
import sys; sys.path[:0] = ['/home/claude/tt/make', '/home/claude/sch/make']
import light, cv2; from glowpack import *; import tt, tt_boi, see
from kit import Kit
def sets(): return {n: getattr(tt, n) for n in ('nha', 'trong', 'dat_', 'co_', 'nhab', 'sau') if hasattr(tt, n)} | dict(ban=tt_boi.ban, bg08=tt.bg('bg08'), bg11=tt.bg('bg11'), bg01=tt.bg('bg01'), boi=tt_boi.boi) | dict(ngoai=lambda k: [f(k) for f in (tt.laneside, tt.fieldside, tt.backside, tt.yardside, tt.roof, tt.wing, tt.tower, tt.flights)])
def done(f, lm=10): k = Kit(lm=lm); f(k); return k.done()
POWER = dict(lop=(7.4/60, 7.9/60, 8.2/60), hal=(17./60, 16.2/60, 13.6/60), tube=(7.4/60, 7.9/60, 8.2/60), bulb=(9./60, 6.6/60, 3.7/60), halo=(17./60, 16.4/60, 14./60), pha=(240./60, 236./60, 220./60))      # (tt_bake.py: LAMP, over its GAIN)
def main():
    out, hour, spp, names = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split('+'); light.NORTH = 27.3 - tt.PLACE[2]; Q = sets(); ms = [done(Q[n]) for n in names if n in Q]; W, H = (int(v) for v in (sys.argv[-1][2:].split('x') if sys.argv[-1][:2] == '--' else (960, 600)))
    if 'cay' in names: import tt_crown; ms.append(done(lambda k: tt_crown.crowns(k, tt.TREES)))
    pl = Place(ms[0], tt.M, '/home/claude/tt/tex', 2048, 16384, .2); q = light.hour(hour); pl.scene(q['sun'], q['sky'], sum((lampsof(m, POWER) for m in ms), []) if hour == 'toi' else [], others=ms[1:]); o = []
    for w in sys.argv[5:]:
        if w[:2] == '--': continue
        x, y, z, h, p, f = map(float, w.split(',')); F = W / 2 / np.tan(np.radians(f / 2)); im, al, n, d = pl.sc.image(np.array([x, y, z]), see.look_((x, y, z), h, p), F, W, H, None, spp, 4); im = denoise(im, al, n); l = im @ [.3, .59, .11]; m = l[(d < 200) & (d > 0)]; v = np.exp(np.log(np.maximum(m, 1e-4)).mean()) if len(m) else .2; o.append(tone(im, .30 / v ** .9)[..., ::-1])
    while len(o) % 2 and len(o) > 1: o.append(np.zeros_like(o[0]))
    c = 2 if len(o) > 1 else 1; cv2.imwrite(out, np.vstack([np.hstack(o[i:i + c]) for i in range(0, len(o), c)]), [1, 88])
if __name__ == '__main__': main()
