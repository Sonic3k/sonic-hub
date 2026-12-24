"""python3 bake_kem.py out phase,phase… hours [spp]   ·   python3 bake_kem.py --look out.jpg phase hour "x,y,z,tx,ty,tz,fov" …"""
import sys; from kem import *; import bakeset, view
T3 = np.array([.93, 1., 1.03]); WARM = np.array([1., .80, .52]); S0 = np.array([1., .98, .86])
LAMPS = dict(sang=dict(tubek=T3 * 2.4, tubec=T3 * 2.4, sign=S0 * .10), chieu=dict(tubef=T3 * 2.4, tubeh=T3 * 2.8, tubek=T3 * 2.8, tubec=T3 * 2.8, sign=S0 * .12, lantern=np.array([.4, .06, .03])), toi=dict(tubef=T3 * .9, tubeh=T3 * .9, tubek=T3 * .9, tubec=T3 * .8, sign=S0 * .05, post=WARM * .22))
GLOW = dict(sang=dict(tubek=5, tubec=5, sign=.55, lantern=.05), chieu=dict(tubef=5, tubeh=5, tubek=5, tubec=5, sign=.8, lantern=.35, post=.3), toi=dict(tubef=6, tubeh=6, tubek=6, tubec=6, sign=1.15, lantern=.9, post=3.5))
EXPO = dict(sang=10., chieu=16., toi=34.); NORTH = 16.7
Z = [('pho', -14.5, -.3, -20.5, 14.5, 12, 0, (0, 1.5, -2.4)), ('loi-vao', -4.6, -.1, 0, 4.6, 3.7, 8, (0, 1.5, 4)), ('quay', -5.6, -.1, 24.5, 5.2, 6.4, 34.2, (-.2, 1.5, 26.2)), ('nha', -11.8, -.1, 8, 5.2, 6.4, 24.5, (-.2, 1.5, 16))]
if __name__ == '__main__':
    if sys.argv[1] == '--look': m = made(sys.argv[3]); print(len(m['T']), 'triangles', len(m['P']), 'corners'); bakeset.pictures(m, M, view, LAMPS, portals, sys.argv[4], NORTH, sys.argv[2], sys.argv[5:])
    else: bakeset.run(sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(','), int(sys.argv[4]) if len(sys.argv) > 4 else 56, made, M, Z, LAMPS, GLOW, EXPO, portals, NORTH, maxH=1536)
