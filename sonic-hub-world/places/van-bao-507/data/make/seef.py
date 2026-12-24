"""python3 seef.py <out> <spp> A,B,…: the flat with the neighbourhood round it, from where the camera stood, frames under it"""
from see3 import *; import light, block32 as B_
from see2 import POSE
def main():
    out, spp, names = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(','); h = sys.argv[4] if len(sys.argv) > 4 else 'chieu'; T = dict(R1=(3109, 64.4), R2=(3109, 70.9), R3=(3109, 79.0), S1=(3109, 224.6), S2=(3109, 228.4), S3=(3109, 283.6), H1=(3109, 16), H2=(3109, 4)); T.update(B=(3109, 122.6), A=(3109, 110.6), E=(3109, 291.6), K1=(3109, 127.6), K2=(3109, 131.9), K3=(3109, 150.2))
    k = flat('2013'); m = k.done(); pl = Place(m, M, '/home/claude/vb/make/tex', 512, None, .02); oth = [f().done() for f in (B_.outside_all, B_.fifth, B_.lower)]; q = light.hour(h); L = sum((lampsof(x, LAMPS[h]) for x in (m, *oth)), []); sc = pl.scene(q['sun'], q['sky'], L, portals(), .6, others=oth); ims = []
    for n in names:
        c = cam(n, .5); o, a, nn, z = sc.image(np.array(c['eye'], float), np.asarray(c['R']), c['f'], c['W'], c['H'], None, spp, 7); o = denoise(o, a, nn); ex = .21 / max(1e-4, float(np.exp(np.log(np.maximum(o @ [.3, .59, .11], 1e-3)).mean()))) ** .8; x = o * ex * 1.6; x = x * 2.25 * np.maximum(x @ [.3, .5, .2], 1e-6)[..., None] ** .3; x = x / (1 + .8 * x) + .002; im = np.where(x <= .0031308, 12.92 * x, 1.055 * np.clip(x, 0, 1) ** (1 / 2.4) - .055).clip(0, 1); ims.append((im * 255).astype(np.uint8)[..., ::-1])
    c = 3 if len(names) > 4 else 2; F = [cv2.resize(vframe(*T[n]) if n in T else cv2.imread('/home/claude/vb/full/93c8f4_1280_IMG_6917.JPG')[120:840], (640, 360), interpolation=cv2.INTER_AREA) for n in names]; rows = []
    for i in range(0, len(ims), c):
        a, b = [cv2.resize(x, (640, 360)) for x in ims[i:i + c]], F[i:i + c]
        while len(a) < c: a.append(np.zeros_like(a[0])); b.append(np.zeros_like(b[0]))
        rows += [np.hstack(a), np.hstack(b)]
    cv2.imwrite(f'/home/claude/vb/sheets/{out}.jpg', np.vstack(rows), [1, 90])
main()
