"""python3 look_house.py out.jpg phase hour "x,y,z,tx,ty,tz,fov" … : quick pictures of the house by the light it is baked with"""
import sys; from house_make import *; import light, view; from glowpack import *
light.NORTH = 5.; T3 = np.array([.93, 1., 1.03]); WARM = np.array([1., .78, .5])
LAMPS = dict(sang=dict(tube=T3 * 1.9, tubeb=T3 * 2.6, tubek=T3 * 2.6, tubev=T3 * 2.2, bulb=WARM * 12, day=np.array([1., .97, .9]) * 5), chieu=dict(tube=T3 * 3.0, tubeb=T3 * 3.0, tubek=T3 * 2.6, tubeu=T3 * 2.6, tubev=T3 * 2.4, bulb=WARM * 12, day=np.array([1., .95, .85]) * 2.5), toi=dict(tube=T3 * .54, tubeb=T3 * .54, tubek=T3 * .5, tubeu=T3 * .5, tubev=T3 * .4, bulb=WARM * 1.7, bulbt=WARM * 11, day=np.array([1., .8, .5]) * .02))
def hour(h):
    """the hour's sun and sky as at Vạn Bảo, the blue of its sky thinned by the white haze that hangs over the middle of the town: a yard three metres wide sees nothing but the head of the sky"""
    q = light.hour(h); s = q['sky']; l = (s @ np.array([.3, .59, .11]))[..., None]; return q if h == 'toi' else dict(q, sky=(l + (s - l) * np.where(s[..., 2:3] > s[..., 0:1], .45, 1.)).astype(s.dtype))
if __name__ == '__main__':
    out, p, h = sys.argv[1:4]; m = made(p); print(len(m['T']), 'triangles', len(m['P']), 'corners'); q = hour(h); lk = view.Look(m, M, q['sun'], q['sky'], lampsof(m, LAMPS[h]), portals(), .6); lk.auto = True; ims = []
    for v in sys.argv[4:]:
        e = [float(t) for t in v.split(',')]; ims.append(lk.pic(e[:3], e[3:6], fov=e[6] if len(e) > 6 else 65, W=780, H=585, spp=20))
    view.sheet(ims, 2, out)
