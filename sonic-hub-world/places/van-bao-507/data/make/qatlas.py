"""the neighbours' walls on one sheet: every straight-on picture taken out of the videos, its evening light taken off, packed together (tex/quarter.webp) with where each lies (pic/quarter.json)"""
import numpy as np, cv2, json, pickle, sys
LIN = np.array([(i / 255 / 12.92 if i / 255 <= .04045 else ((i / 255 + .055) / 1.055) ** 2.4) for i in range(256)], np.float32)
def enc(l): l = np.clip(l, 0, 1); return (np.where(l <= .0031308, l * 12.92, 1.055 * np.power(l, 1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
I = {}
for n in ('a37', 'a39u', 'a39l', 'a41u', 'a41l', 'a43u', 'a43l', 'a45u', 'a45l', 'a47', 'a49l', 'a49u', 'b1', 'b2', 'b3'): z = np.load(f'pic/{n}.npz'); I[n] = (z['im'], z['m'], None)
for f in ('south', 'west', 'more', 'yard'):
    try: P = pickle.load(open(f'pic/{f}.pkl', 'rb'))
    except FileNotFoundError: continue
    for n, p in P.items(): I[n] = (p['im'], p['m'], p)
# what a patch of each is known to be (u0, v0, u1, v1 from the upper left; its colour in linear light): the picture is turned so that it is that
REF = dict(Sheds=(.40, .45, .55, .60, (.135, .138, .145)), Back=(.25, .6, .45, .75, (.20, .12, .13)), V_north=(.35, .62, .75, .68, (.70, .56, .44)), Tank=(.3, .15, .7, .22, (.50, .49, .45)), R307b=(.3, .4, .7, .8, (.52, .46, .41)), T1=(.35, .35, .7, .6, (.36, .34, .31)), R207=(.4, .3, .8, .7, (.46, .40, .34)), ShedS=(.4, .1, .8, .5, (.44, .42, .38)), W_wall=(.1, .72, .9, .9, (.40, .36, .30)), W_blind=(.2, .3, .7, .45, (.24, .34, .46)), a37=(.02, .40, .10, .55, (.42, .52, .66)), a39u=(.42, .60, .85, .72, (.62, .44, .16)), a41u=(.2, .66, .8, .72, (.66, .57, .50)), a41l=(.15, .32, .75, .36, (.66, .57, .50)), a43u=(.1, .86, .9, .9, (.72, .69, .62)), a43l=(.1, .355, .9, .375, (.72, .69, .62)),
 a45u=(.2, .93, .8, .99, (.72, .72, .71)), a45l=(.1, .14, .6, .17, (.72, .72, .71)), a47=(.5, .47, .82, .62, (.62, .62, .60)), a49l=(.17, .37, .22, .45, (.70, .56, .32)), a49u=(.58, .59, .8, .70, (.70, .56, .32)),
 S1n=(.45, .1, .58, .6, (.62, .62, .61)), A_north=(.02, .75, .5, .95, (.68, .54, .40)), W_north=(.75, .3, .9, .6, (.70, .70, .69)), C_front=(.02, .5, .3, .9, (.60, .56, .48)), C_roof=(.5, .3, .8, .8, (.34, .09, .05)), D_front=(.15, .3, .45, .55, (.52, .57, .63)), D_side=(.1, .2, .4, .8, (.46, .49, .52)), D_side2=(.1, .15, .45, .6, (.46, .49, .52)),
 F_east=(.55, .05, .85, .6, (.40, .40, .385)), F_east2=(.55, .1, .9, .5, (.40, .40, .385)), H_south=(.17, .55, .2, .85, (.40, .435, .47)), K_east=(.5, .05, .7, .25, (.40, .40, .39)), R_wall=(.2, .2, .8, .6, (.36, .36, .35)), R_wall2=(.3, .2, .7, .6, (.36, .36, .35)), R_roof=(.1, .3, .7, .8, (.30, .085, .05)), E_east=(.4, .1, .6, .3, (.74, .66, .44)),
 N_up=(.15, .50, .5, .58, (.36, .27, .16)), N_low=(.05, .29, .5, .38, (.42, .31, .18)), G_front=(.2, .41, .8, .48, (.68, .68, .67)), G_front2=(.25, .42, .7, .47, (.68, .67, .64)), G_side=(.35, .3, .6, .4, (.55, .55, .54)))
GAIN = dict(a39l=(1.5, 1.4, 1.25), b1=(.92, .9, .86), b2=(1.15, 1.12, 1.05), b3=(1., .97, .9))
def pack(names, W):
    ims = []
    for n in names:
        im, m, p = I[n]; l = LIN[im[..., ::-1]]
        if n in REF: u0, v0, u1, v1, c = REF[n]; h, w = m.shape; r = l[int(v0 * h):max(int(v0 * h) + 1, int(v1 * h)), int(u0 * w):max(int(u0 * w) + 1, int(u1 * w))].reshape(-1, 3); g = np.array(c) / np.maximum(np.median(r, 0), .01); l = l * g.astype(np.float32); l = np.where(l > .7, .7 + (l - .7) * .35, l); l = np.clip(l, .004, .88); print(f'{n:9s} gain', g.round(2))
        if n in GAIN: l = np.clip(l * np.array(GAIN[n], np.float32), .004, .88)
        ims.append((n, l, m))
    ims.sort(key=lambda q: -q[1].shape[0]); x = y = sh = 0; at = {}; pad = 4
    for n, l, m in ims:
        h, w = m.shape
        if x + w + 2 * pad > W: y += sh; x = sh = 0
        at[n] = (x + pad, y + pad, w, h); x += w + 2 * pad; sh = max(sh, h + 2 * pad)
    H = int(np.ceil((y + sh) / 64) * 64); S = np.full((H, W, 3), .3, np.float32)
    for n, l, m in ims: x, y, w, h = at[n]; S[y - pad:y + h + pad, x - pad:x + w + pad] = cv2.copyMakeBorder(l, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    return S, at
S, at = pack([n for n in I if n not in ('D_side', 'G_front', 'A_west')], 2048); im = enc(S); cv2.imwrite('tex/quarter.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 84]); json.dump(dict(size=[2048, S.shape[0]], at=at, poly={n: dict(X=I[n][2]['X'].tolist(), uv=I[n][2]['uv'].tolist(), n=I[n][2]['n'].tolist(), size=list(I[n][2]['size'])) for n in at if I[n][2]}), open('pic/quarter.json', 'w')); import os; print(S.shape, os.path.getsize('tex/quarter.webp') // 1000, 'kB'); cv2.imwrite('../sheets/qat.jpg', cv2.resize(im[..., ::-1], None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA), [1, 88])
