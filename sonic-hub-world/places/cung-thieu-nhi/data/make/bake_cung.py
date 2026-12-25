"""python3 bake_cung.py out phase,phase… hours [spp]   ·   python3 bake_cung.py --look out.jpg phase hour "x,y,z,tx,ty,tz,fov" …"""
import sys; from cung import *; import bakeset, view
T3 = np.array([.93, 1., 1.03])
LAMPS = dict(sang=dict(tubec=T3 * 1.6, day=np.array([1., .97, .9]) * 5), chieu=dict(tubec=T3 * 2.6, tuber=T3 * 2.6, tubep=T3 * 2.6, tubes=T3 * 2.6, day=np.array([1., .95, .85]) * 2.5), toi=dict(tubec=T3 * .5, tuber=T3 * .5, tubep=T3 * .5, tubes=T3 * .5, day=np.array([1., .8, .5]) * .02))
GLOW = dict(sang=dict(tubec=5, day=6, view=1.), chieu=dict(tubec=5, tuber=5, tubep=5, tubes=5, day=3, view=.8), toi=dict(tubec=6, tuber=6, tubep=6, tubes=6, day=.05, view=.03))
EXPO = dict(sang=16., chieu=26., toi=60.); NORTH = 8.5
Z = [('hanh-lang', -.3, -.2, -.1, 36, 3.5, 2.7, (18, 1.5, 1.3)), ('phong-ve', 19.8, -.2, -6.5, 33.2, 3.5, -.1, (27.5, 1.5, -2.6)), ('bong-ban', 5.8, -.2, 2.7, 24.2, 3.5, 9.2, (15, 1.5, 6.2)), ('sanh', 36, -.2, -.65, 42.3, 3.5, 2.7, (37.6, 1.5, 1.2)), ('cau-thang', 36, -2.2, -6.5, 42.3, 7, -.65, (37.6, .5, -4.6)), ('duoi', 36, -3.9, -6.5, 42.3, -.2, 2.7, (38.5, -2.1, 1.2))]
def box(n, lo, hi):
    lo = [Z[[z[0] for z in Z].index(n)][1], {'duoi': DOWN, 'cau-thang': -1.8}.get(n, 0.), Z[[z[0] for z in Z].index(n)][3]]; return lo, hi
if __name__ == '__main__':
    if sys.argv[1] == '--look': m = made(sys.argv[3]); print(len(m['T']), 'triangles', len(m['P']), 'corners'); bakeset.pictures(m, M, view, LAMPS, portals, sys.argv[4], NORTH, sys.argv[2], sys.argv[5:])
    else: bakeset.run(sys.argv[1], sys.argv[2].split(','), sys.argv[3].split(','), int(sys.argv[4]) if len(sys.argv) > 4 else 56, made, M, Z, LAMPS, GLOW, EXPO, portals, NORTH, box=box, maxH=1536)
