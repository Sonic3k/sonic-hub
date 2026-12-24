"""python3 allnets.py [name …] : the nets of the streets' plots (the school's: nets.py)"""
import sys, numpy as np, rings, stsets, crossing, bake, nets, time
import lieugiai as L
from stsets import rings_
g = lambda u, v, y=0.: (lambda q: (q[0], y, q[1]))(L.LGF.pt(u, v))
def lg(a, b): return [g(u, v, y) for v in np.linspace(a + 6, b - 6, 7) for u, y in ((-23, .13), (-12.5, 0.), (-12.5, .02), (0, .17), (12.5, 0.), (22.5, .13))]
dc = [(-470, 0., -163), (-470, .02, -164), (-500, 0., -166), (-430, 0., -160), (-470, .13, -155), (-470, .13, -172)]
x = [g(u, v, y) for u, v in ((0, 0), (-12.5, 25), (12.5, 25), (-30, 0), (30, 3), (-10, -20), (10, -20), (-23, 30), (23, 30)) for y in (0., .13)]
N = {'dc98': (['dc98'], [rings.DC], dc), 'dc14': (['dc14'], [rings.DC], dc)}
for e in ('98', '10', '14'): N['x' + e] = (['x' + e], rings_('X'), x)
N['l198'] = (['f198', 'm198'], rings_('1W', '1E', '1M'), lg(36, 157)); N['l110'] = (['f110', 'm110'], rings_('1W', '1E', '1M'), lg(36, 157)); N['l114'] = (['f110', 'm114'], rings_('1W', '1E', '1M'), lg(36, 157))
N['l298'] = (['f298', 'm298'], rings_('2W', '2E', '2M'), lg(176, 368)); N['l210'] = (['f210', 'm210'], rings_('2W', '2E', '2M'), lg(176, 368))
N['l398'] = (['f398', 'm398'], rings_('3W', '3E', '3M'), lg(368, 540)); N['l310'] = (['f310', 'm310'], rings_('3W', '3E', '3M'), lg(368, 540)); N['l313'] = (['f310'], rings_('3W', '3E'), lg(368, 540))
N['l314'] = (['f310', 'm314'], rings_('3W', '3E', '3M14'), lg(368, 540)); N['fly14'] = (['fly14'], rings_('FLY'), [g(u, v, y) for v in (500, 520, 560, 600, 640, 660, 700) for u in (-15, -12, 0, 12, 15) for y in (0., .13)])
if __name__ == '__main__':
    for n in sys.argv[1:] or N:
        t = time.time(); s, r, sd = N[n]; low, up, at = nets.make(n, s, r, sd, .2); np.savez_compressed(f'/tmp/{n}.npz', low=low, up=up, at=np.array(at)); print('   ', n, round(time.time() - t, 1), 's', flush=True)
