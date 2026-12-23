import sys; from view import *; from flatall import *; from poses import *; import light
def looker(k, h='chieu', y='2013'):
    m = k.done(); q = light.hour(h); L = Look(m, M, sun=q['sun'], sk=q['sky'], lamps=lampsof(m, LAMPS[h]), portals=portals(), pshare=.6); return L
def beside(ims, frames, cols, path):
    o = []
    for im, f in zip(ims, frames): o.append(np.concatenate([im, cv2.resize(f, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_AREA)], 0))
    sheet(o, cols, path)
def vframe(v, t): c = cv2.VideoCapture(f'/home/claude/vb/vid/MVI_{v}.MOV'); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); return c.read()[1]
if __name__ == '__main__':
    t = time.time(); k = flat(); L = looker(k); print('built', round(time.time() - t, 1)); ims = []
    for n in ('B', 'A', 'E'): ims.append(L.pic(**cam(n, .5), spp=int(sys.argv[1]) if len(sys.argv) > 1 else 24, ex=EXPO['chieu'], depth=6)); print(n, round(time.time() - t, 1), flush=True)
    beside(ims, [vframe(3109, 122.6), vframe(3109, 110.6), vframe(3109, 291.6)], 3, '/home/claude/vb/sheets/s1.jpg')
