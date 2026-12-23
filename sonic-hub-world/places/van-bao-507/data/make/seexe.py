import sys; from view import *; from flatall import *; import light, mats, xe
k = Kit(); n = 0; q0 = xe
for i, r in enumerate(xe.RIDES):
    with k.at(0, 0, i * 1.7, ry=0): r[1](k)
k.box(-9, -.05, -6, 9, 0, 16, 'mt#77777a', lm=4)
m = k.done(); print(len(m['T']), 'triangles'); q = light.hour('chieu'); L = Look(m, mats.M, sun=q['sun'], sk=q['sky'], lamps=[], portals=(), pshare=0); L.auto = True; ims = []
for e, t in (((4.2, 1.6, 1.2), (0, .75, 2.4)), ((4.2, 1.6, 7.2), (0, .75, 5.8)), ((-3.6, 1.7, -1.6), (0, .8, 2.2)), ((.6, 1.4, 12.4), (-.1, .8, 7.6))):
    e, t = np.array(e), np.array(t); d = nrm(t - e); s = nrm(np.cross(d, [0, 1, 0])); ims.append(L.pic(eye=e, R=np.stack([s, np.cross(d, s) * 1., d]), f=900 / 2 / np.tan(np.radians(27)), W=900, H=620, spp=14, ex=1., depth=4))
cv2.imwrite('/home/claude/vb/sheets/xe.jpg', np.vstack([np.hstack(ims[:2]), np.hstack(ims[2:])]), [1, 90])
