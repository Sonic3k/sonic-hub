"""python3 pack.py <phase>: build/<phase>/light.npz into what the page fetches, all of it in ../../world/<phase>/: light.json (where everything lies), light-<layer>.webp, one picture a layer, and
light-colour.webp for all of them; and open.bin, for all that is neither flat nor cloth.

In a layer's picture, from the top: the charts; the sheets of cloth, point by point, with their back face beside the front (the fitted sheet has
only the one); the grid in the air, layer upon layer of it — how much light comes there from all round and, below, where most of it comes from
(x, y, z as red, green, blue).

What changes slowly from place to place — how bright the light is round about, and what colour — a photograph's packing would turn into steps and stains.
It is kept apart, in light-colour.webp, at every twelfth texel of a chart (`step`: every fourth point of cloth, every fourth of the air's grid along each
of its ways), layer after layer, piece after piece, row after row: how red (the red byte) and how blue (the green one) it is beside its brightness, as logarithms
from `tone`'s [lo, hi, lo, hi], and its brightness (the blue byte), as a logarithm from [lo2, hi2]. The layer's picture has, in grey, how much brighter or darker each texel
is than those points round it say, as a logarithm from [lo, hi]: light.json's `range` has [lo, hi, lo2, hi2] for each layer and each piece (the charts, the
sheets, the air, in the order they are listed). A byte stands for 2^r, r between lo and hi and 0 — as light as what is round it, which most of a wall is — somewhere
between them, its steps finest there (`byte`; lit.js: read).

open.bin: the page lights a chair or a cup by the grid in the air, which knows nothing of what is nearer than its points lie apart. For every point of every such
thing (`things`: its name in lit.js: pieces, and the first of its points) it has a byte for each hour, b: 2 (b / 255)² times as much light as the grid says comes to it. The three
hours one after the other, each byte the step from the last, deflated."""
import json, os, sys, zlib
import cv2, numpy as np
from PIL import Image
from scipy import ndimage as nd
from charts import B, HOURS, PHASE, burn, room

W, Q, STEP = 1024, 93, (12, 4, 24, 4); WORLD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'world'); OUT = os.path.join(WORLD, PHASE); os.makedirs(OUT, exist_ok=True)
LAYERS = ['sang', 'chieu', 'den-may', 'den-tron', 'hanh-lang', 'dem']; z = np.load(os.path.join(B, 'light.npz')); NL = len(LAYERS); C3 = NL * 3
D_, G_, DV, GV = [z[k].astype(np.float32) for k in ('D', 'G', 'DV', 'GV')]; at, ch, bad, badV, sh, names, H = z['at'], z['ch'], z['bad'], z['badV'], z['sh'], [str(n) for n in z['names']], int(z['H']); VN = (42, 32, 89)
lum = lambda e: e @ np.array([.3, .5, .2], np.float32)


def calm(e, ok, rounds=3, sr=.16):
    """the grain of the sampling taken out, edges of shadows left: a filter that only mixes points about as bright; e (h, w, 3), ok (h, w)"""
    e = np.where(ok[..., None], e, 0); w0 = ok.astype(np.float32)
    for k in range(rounds):
        s = 2 ** k; l = np.log(lum(cv2.GaussianBlur(e, (0, 0), .8) if min(e.shape[:2]) > 4 else e) + 1e-6); S = e * w0[..., None] * .4; Wt = w0 * .4
        for dy, dx, g in ((0, 1, .25), (0, -1, .25), (1, 0, .25), (-1, 0, .25), (1, 1, .12), (1, -1, .12), (-1, 1, .12), (-1, -1, .12)):
            M = np.float32([[1, 0, dx * s], [0, 1, dy * s]]); sz = (e.shape[1], e.shape[0]); mv = lambda a: cv2.warpAffine(a, M, sz, flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT); q, ql, qw = mv(e), mv(l), mv(w0); r = g * qw * np.exp(-((ql - l) / sr) ** 2); S += q * r[..., None]; Wt += r
        e = np.where(Wt[..., None] > 0, S / np.maximum(Wt, 1e-9)[..., None], e)
    return e


def byte(r, lo, hi):
    """[lo, hi] on 0…1, its steps finest round 0 and coarse where it is dark or glaring: steps of a hundredth part on a bare wall would be seen"""
    m = np.sqrt(-lo) / (np.sqrt(-lo) + np.sqrt(hi)); return np.where(r < 0, m * (1 - (np.clip(r, lo, 0) / lo) ** .8), m + (1 - m) * (np.clip(r, 0, hi) / hi) ** .8)


def still(e, ok):
    """light handed on has no sharp edges of its own: a point much brighter than those round it is a ray that happened on a lamp's own patch of ceiling"""
    if min(e.shape[:2]) < 5: return e
    l = lum(np.where(ok[..., None], e, 0)).astype(np.float32); m = cv2.medianBlur(l, 5); k = np.where((l > 1.25 * m) & (m > 0), 1.05 * m / np.maximum(l, 1e-12), 1); return e * k[..., None]


def nodes(n, st): return np.minimum(np.arange(-(-(n - 1) // st) + 1) * st, n - 1)


def between(n, st):
    """which two points of the coarse grid each place lies between, and how far along (as lit.js reads them)"""
    x = np.arange(n); g = len(nodes(n, st)); i = np.clip(x // st, 0, max(g - 2, 0)); return i, np.minimum(i + 1, g - 1), ((x - i * st) / np.maximum(1, np.minimum(st, n - 1 - i * st))).astype(np.float32)


def broad(e, ok, st):
    """the light at every `st`-th point, of all the light round about: how bright, how much red and how much blue beside that (logarithms); rows of (w, h) points"""
    h, w = e.shape[:2]; k = ok.astype(np.float32); s = st * .55; b = lambda a: cv2.GaussianBlur(a, (0, 0), s, borderType=cv2.BORDER_REFLECT_101) if min(h, w) > 2 else a; l = np.where(ok, lum(e), 0).astype(np.float32); d = b(l); m = d / np.maximum(b(k), 1e-6); r = np.dstack([b(np.where(ok, e[..., c], 0).astype(np.float32)) for c in (0, 2)]); far = (b(k) < 1e-4) | (d <= 1e-12)
    r = np.where(far[..., None], 1, r / np.where(far, 1, d)[..., None]); q = np.dstack([np.maximum(m, 1e-9), r]); q = grow(q, ~far) if (~far).any() else q; q = q[np.ix_(nodes(h, st), nodes(w, st))]; return np.dstack([np.log2(np.maximum(q[..., 0], 1e-9)), np.log2(np.clip(q[..., 1:], 2 ** -7, 3.3))])


def grow(im, ok):
    """what has no light of its own (inside things, between the pieces) takes the nearest that has"""
    if ok.all() or not ok.any(): return im
    _, ix = nd.distance_transform_edt(~ok, return_indices=True); return im[tuple(ix)]


COTTON, TERRY = (.332, .509, .760), (.913, .767, .687); CLOTH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cloth', 'build'); SEEN = {}
# what is shown as the photographs have it (../cloth/heap.py, ../cloth/corner.py): the cloth's own colour (cloths.js) and how far the photographs have this piece from it (red, green, blue: more is less of it); up to how broad what is drawn on it is a crease and not light (points of the picture)
OWN = dict(heap=(COTTON, (1, 1, 1), 14), pillow=(COTTON, (.86, 1, 1.1), 14), left=(COTTON, (.94, 1, 1.08), 12), cuff=(COTTON, (.96, 1, 1.08), 9), cuff_in=(COTTON, (.96, 1, 1.08), 9), towel=(TERRY, (1, 1, 1), 6), pillow_top2=(COTTON, (.95, 1, 1.1), 12))


def cotton(what, e):
    """a piece of ../../world/heap.webp, the own picture of the bedding that is out of the photographs: what they show on it (`seen`) made light again as it was before the telephone drew it (lit.js: FILM), and
    divided by the light that falls there in the morning, e, point by point. What is left is the cloth with the folds that are finer than its points can carry, and that goes into the picture; what is broad in it is
    light, worked out wrongly where the folds are not quite as they were: given back, as how much more of it comes to each point in the morning than e says"""
    cloth, tint, broad_ = OWN[what]; heap = what in ('heap', 'pillow'); f = np.load(os.path.join(CLOTH, 'heap.npz' if heap else 'corner.npz')); y = np.clip(f[what + '_seen'][..., ::-1].astype(np.float64), 1e-5, .97); n = int(f['back']) if heap else 0; h, w = y.shape[:2]; x = y / (1 - .8 * y); c = x / (2.25 * (np.maximum(lum(x), 1e-9) / 2.25) ** (.3 / 1.3))[..., None]
    on = np.clip((np.arange(h) - n * .4) / (n * .6), 0, 1)[:, None] * np.ones(w) if heap else np.clip(cv2.GaussianBlur(f[what + '_ok'].astype(np.float64), (0, 0), 5 if what == 'pillow_top2' else 2) * 2 - 1, 0, 1); sure = on > .5          # (where nothing was seen, it goes over into plain cloth)
    E = cv2.remap((e * np.array(burn()['sang']['lamps']['sang'], np.float32)).astype(np.float32), *[q.astype(np.float32) for q in np.meshgrid((np.arange(w) + .5) / w * (e.shape[1] - 1), (np.arange(h) + .5) / h * (e.shape[0] - 1))], cv2.INTER_LINEAR); E = np.maximum(E, .15 * np.median(lum(E[sure]))); a = c / E; a /= np.median(a[sure], axis=0) * np.array(tint)
    blur = lambda q, s: cv2.GaussianBlur(q, (0, 0), s, borderType=cv2.BORDER_REPLICATE); soft_ = lambda q, s: blur(q * (on if q.ndim == 2 else on[..., None]), s) / np.maximum(blur(on, s) if q.ndim == 2 else blur(on, s)[..., None], 1e-3); r = np.log(np.maximum(lum(a), 1e-3)); k = np.log(np.maximum(a, 1e-4)) - r[..., None]; lo, klo = soft_(r, broad_), soft_(k, broad_)
    q = f[what + '_square']; t = np.clip((cv2.resize(blur(q, 3.) if q.shape[0] < h else q, (w, h), interpolation=cv2.INTER_LINEAR) - .1) / .28, 0, 1); fine = (r - lo) * on * (.35 + .65 * t * t * (3 - 2 * t))                                                       # (what the telephone saw edge on is drawn out there: from elsewhere little is to be made of it)
    top = np.log(.96 / max(cloth)); fine = np.where(fine > 0, top * np.tanh(fine / top), np.maximum(fine, np.log(.12))); q = np.clip(np.array(cloth) * np.exp(fine)[..., None] * np.exp(np.clip((k - klo) * (on * np.clip(lum(x) / .03, 0, 1))[..., None], -.35, .35)), 0, .96)
    q = np.where(q <= .0031308, q * 12.92, 1.055 * np.maximum(q, 1e-9) ** (1 / 2.4) - .055); SEEN[what] = q; far = np.clip(blur(on, broad_ * .5) * 1.3 - .15, 0, 1); more = np.exp(np.clip(lo * far, *np.log([.22, 2.6])))[..., None] * np.exp(np.clip(klo * far[..., None], -.5, .5)); print('  ', what, w, '×', h, 'from', np.exp(np.percentile(fine[sure], [2, 50, 98])).round(2), 'of its cloth; light', np.percentile(lum(more)[sure], [2, 50, 98]).round(2), 'colour', [(a[sure] / lum(a[sure])[:, None]).mean(0).round(2).tolist()])
    if len(SEEN) == len(OWN) and PHASE == 'ngay-dau':                                         # (one picture for all phases that have this bedding, off the light of the morning it is of)
        at = json.load(open(os.path.join(CLOTH, 'seen.json'))); W_, H_ = at.pop('size'); im, got = np.zeros((H_, W_, 3)), np.zeros((H_, W_), bool)
        for n_, (x0, y0, w_, h_) in at.items(): im[y0:y0 + h_, x0:x0 + w_] = SEEN[n_]; got[y0:y0 + h_, x0:x0 + w_] = True
        o = os.path.join(WORLD, 'heap.webp'); im = np.where((nd.distance_transform_edt(~got) < 5)[..., None], grow(im, got), SEEN['left'].mean((0, 1))); Image.fromarray(np.round(im * 255).astype(np.uint8)).save(o, quality=90, method=6, use_sharp_yuv=True); print('   heap.webp', W_, '×', H_, '·', os.path.getsize(o) // 1024, 'KB')
    return cv2.remap(more.astype(np.float32), *[q.astype(np.float32) for q in np.meshgrid(np.arange(e.shape[1]) / (e.shape[1] - 1) * w - .5, np.arange(e.shape[0]) / (e.shape[0] - 1) * h - .5)], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


FLAT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flat.json')))


def flat(P):
    """how much more light comes to these points of the fitted sheet in the morning than was worked out for them (flat.py: its top, its side towards the room and the one at the foot; the other two go on from its rim)"""
    x0, x1, z0, z1, y0, y1 = FLAT['box']; x, y, z = [np.nan_to_num(P[..., k], nan=v) for k, v in enumerate((1, .53, 1.4))]; w = lambda v, a, b, n: np.clip((v - a) / (b - a), 0, 1) * (n - 1)
    def of(k, a, b): n = FLAT[k]['n']; m = np.array(FLAT[k]['by'], np.float32).reshape(n[1], n[0], 3); return np.stack([nd.map_coordinates(m[..., c], [w(b[0], b[1], b[2], n[1]).ravel(), w(a[0], a[1], a[2], n[0]).ravel()], order=1).reshape(x.shape) for c in range(3)], -1)
    top, front, foot = of('top', (x, x0, x1), (z, z0, z1)), of('front', (x, x0, x1), (y, y0, y1)), of('foot', (z, z0, z1), (y, y0, y1)); t = np.clip((.531 - y) / .012, 0, 1)[..., None]; k = np.clip((x - 2.075) / .02, 0, 1)[..., None]; side = np.where((z > 2.05)[..., None] | (k > 0), front * (1 - k) + foot * k, top); return top * (1 - t) + side * t


# where the sheets lie, under the charts; both their faces, but for the fitted sheet, which shows only one
both = lambda n: n != 'sheet'; place = {}; x = y = row = 0; y0 = H + 2
for n, (o, c, nu, nv) in sorted(zip(names, sh), key=lambda q: -q[1][3]):
    w = (nu + 1) * (2 if both(n) else 1) + (2 if both(n) else 0)
    if x + w + 2 > W: x = 0; y += row; row = 0
    place[n] = (x, y0 + y); x += w + 2 + (x + w) % 2; row = max(row, nv + 3 + (nv + 1) % 2)
y1 = y0 + y + row; y1 += y1 % 2; per = W // (VN[0] + 2); rows = -(-VN[2] // per); th = VN[1] + 2; HT = y1 + rows * th * 2; ok_ = z['ok']; oks = dict(zip(names, np.split(ok_, np.cumsum([c for _, c, _, _ in sh])[:-1])))
meta = dict(size=[W, int(HT)], charts=[[round(float(v), 4) for v in (*c[:9], *c[9:12], c[12], c[13], c[14])] + [int(v) for v in c[15:19]] for c in ch], fine=len(ch) - 1, sheets={n: [*map(int, place[n]), int(nu), int(nv), int(both(n))] for n, (_, _, nu, nv) in zip(names, sh)}, vol=dict(at=[-.04, .03, -.12], h=.08, n=VN, y=int(y1), dy=int(rows * th), per=per), range={})
vok = (badV <= .3).reshape(VN[2], VN[1], VN[0]); tot = 0; TONES = []; AIR = {}
NEED = [n for n in LAYERS if any(n in burn()[h]['lamps'] for h in HOURS)]          # (only the lamps that burn at some hour of this phase)
for L, name in enumerate(LAYERS):
    if name not in NEED: continue
    hues = []; im = np.zeros((HT, W, 3), np.float32); have = np.zeros((HT, W), bool); ranges = []; eD, eG = D_[:, L * 3:L * 3 + 3], G_[:, L * 3:L * 3 + 3]

    def coded(parts, step=STEP[0]):      # [(what, where it is good, x, y)]: what is broad in it to the coarse grid, the rest on one range of their own
        B_ = [broad(q, ok, step) for q, ok, _, _ in parts]; lo2, hi2 = min(b[..., 0].min() for b in B_), max(b[..., 0].max() for b in B_); hi2 = max(hi2, lo2 + .1); R_ = []
        for (q, ok, _, _), b in zip(parts, B_):
            b[..., 0] = lo2 + np.round((b[..., 0] - lo2) / (hi2 - lo2) * 255) / 255 * (hi2 - lo2); (j0, j1, f), (i0, i1, g) = [between(n, step) for n in q.shape[:2]]; m = 2 ** b[..., 0]; m = m[j0] * (1 - f)[:, None] + m[j1] * f[:, None]; R_.append(np.clip(np.log2(np.maximum(lum(q), 1e-12) / (m[:, i0] * (1 - g) + m[:, i1] * g)), -7, 4)); put_nodes(b, lo2, hi2)
        v = np.concatenate([r[ok] for r, (_, ok, _, _) in zip(R_, parts)]) if any(ok.any() for _, ok, _, _ in parts) else np.zeros(1); lo, hi = np.percentile(v, .02), np.percentile(v, 99.98); lo, hi = min(max(round(float(lo), 4), -5.), -.05), max(round(float(hi), 4), .05); ranges.append([lo, hi, *(round(float(t), 4) for t in (lo2, hi2))])
        for r, (q, ok, x, y) in zip(R_, parts): h, w = r.shape; im[y:y + h, x:x + w] = grow(byte(r, lo, hi), ok)[..., None]; have[y:y + h, x:x + w] = True

    def put_nodes(b, lo2, hi2): hues.append(np.concatenate([b[..., 1:], ((b[..., 0] - lo2) / (hi2 - lo2))[..., None]], -1).reshape(-1, 3))
    for i, ((o, w, h), c) in enumerate(zip(at, ch)):                                      # (the last is the top of the fitted sheet: its creases are not grain)
        fine = i == len(ch) - 1
        qD, qG = eD[o:o + w * h].reshape(h, w, 3), eG[o:o + w * h].reshape(h, w, 3); b = bad[o:o + w * h].reshape(h, w); ok = (b >= 0) & (b <= .45); ok = ok if ok.any() else np.ones_like(ok); e = calm(qD, ok, *((1, .07) if fine else (2, .14))) + calm(still(qG, ok), ok, *((3, .1) if fine else (4, .4)))
        if not fine: e = calm(e, ok, 2, .11)          # (where the straight light runs out its last texels are ragged, a twentieth part of what is there: too little to see but on a bare wall)
        if fine and name == 'sang': e = e * flat(np.stack(np.broadcast_arrays(c[0] + np.arange(w) * c[13], c[1], c[2] + np.arange(h)[:, None] * c[14]), -1)).astype(np.float32)
        coded([(e, ok, int(c[15]), int(c[16]))], STEP[2 if fine else 0])
    for n, (o, c, nu, nv) in zip(names, sh):
        x, y = place[n]; parts = []
        for f in range(2 if both(n) else 1):                                          # (cloth that is pressed on something, or tucked into it, takes the light of what is free beside it)
            qD, qG = [k[o + f:o + 2 * c:2].reshape(nv + 1, nu + 1, 3) for k in (eD, eG)]; b = bad[o + f:o + 2 * c:2].reshape(nv + 1, nu + 1); ok = oks[n].reshape(nv + 1, nu + 1) & (b >= 0) & (b <= .45); ok = ok if ok.any() else oks[n].reshape(nv + 1, nu + 1); e = calm(qD, ok, 1, .16) + calm(still(qG, ok), ok, 2, .4)
            if n.startswith('wash'): w = ok.astype(np.float32); e = cv2.GaussianBlur(e * w[..., None], (0, 0), 1.6) / np.maximum(cv2.GaussianBlur(w, (0, 0), 1.6), 1e-3)[..., None]          # (it sways: no sharp shadows on it)
            if n.startswith('curtain') or n in OWN:                                  # (its folds are not shut as tight as its points say: in IMG_4537 the deepest of a curtain is a third as bright as what is round it, and goes over into it softly; the top sheet's, of thinner cotton, half as bright)
                deep, reach = (.46, (14, 6)) if n.startswith('curtain') else (.5, (10, 10))
                w = ok.astype(np.float32); round_ = lambda sx, sy: cv2.GaussianBlur(e * w[..., None], (0, 0), sigmaX=sx, sigmaY=sy) / np.maximum(cv2.GaussianBlur(w, (0, 0), sigmaX=sx, sigmaY=sy), 1e-3)[..., None]; far = round_(*reach); l = lum(e)[..., None]; t = deep * lum(far)[..., None]; e = np.where(l < 2 * t, far / np.maximum(lum(far)[..., None], 1e-9) * (t + l * l / np.maximum(4 * t, 1e-9)), e)
            if n in OWN and name == 'sang' and not f: e = e * cotton(n, e)
            if n == 'sheet' and name == 'sang': e = e * flat(np.load(os.path.join(CLOTH, 'sheet.npz'))['sheet']).astype(np.float32)
            parts.append((e, ok, x + f * (nu + 3), y))
        coded(parts, STEP[1])
    aD, aG = [k[:, L * 12:L * 12 + 12].reshape(VN[2], VN[1], VN[0], 3, 4) for k in (DV, GV)]; l = lum(aG[..., 0]) * vok; m = nd.median_filter(l, 3); a = aD + aG * np.where((l > 1.25 * m) & (m > 0), 1.05 * m / np.maximum(l, 1e-12), 1)[..., None, None]; wv = vok.astype(np.float32); a[~vok] = 0
    k = np.array([1, 2, 1.]) / 4; sm = lambda g: nd.convolve1d(nd.convolve1d(nd.convolve1d(g, k, 0, mode='nearest'), k, 1, mode='nearest'), k, 2, mode='nearest'); wz = sm(wv); a = np.stack([np.stack([sm(a[..., c, d]) for d in range(4)], -1) for c in range(3)], -2) / np.maximum(wz, 1e-3)[..., None, None]; a = grow(a.reshape(*VN[::-1], 12), wz > .12).reshape(*VN[::-1], 3, 4)
    A0, l = a[..., 0], lum(a[..., 0]); D = np.stack([lum(a[..., d]) for d in (1, 2, 3)], -1) / np.maximum(l, 1e-9)[..., None]; AIR[name] = A0, D
    st = STEP[3]; sm2 = lambda g: nd.gaussian_filter(g, st * .5, mode='nearest'); m = np.log2(np.maximum(sm2(l), 1e-12))[np.ix_(*[nodes(k, st) for k in l.shape])]; c = np.log2(np.clip(np.stack([sm2(A0[..., k]) for k in (0, 2)], -1) / np.maximum(sm2(l), 1e-12)[..., None], 2 ** -7, 3.3))[np.ix_(*[nodes(k, st) for k in l.shape])]
    lo2, hi2 = float(m.min()), max(float(m.max()), float(m.min()) + .1); m = lo2 + np.round((m - lo2) / (hi2 - lo2) * 255) / 255 * (hi2 - lo2); q = 2 ** m
    for ax in range(3): i0, i1, f = between(l.shape[ax], st); f = f.reshape([-1 if k == ax else 1 for k in range(3)]); q = np.take(q, i0, ax) * (1 - f) + np.take(q, i1, ax) * f
    r = np.clip(np.log2(np.maximum(l, 1e-12) / q), -7, 4); lo, hi = np.percentile(r, .02), np.percentile(r, 99.98); lo, hi = min(max(round(float(lo), 4), -5.), -.05), max(round(float(hi), 4), .05); ranges.append([lo, hi, *(round(float(t), 4) for t in (lo2, hi2))]); hues.append(np.concatenate([c, ((m - lo2) / (hi2 - lo2))[..., None]], -1).reshape(-1, 3))
    for k in range(VN[2]): x, y = (k % per) * (VN[0] + 2), y1 + k // per * th; im[y:y + VN[1], x:x + VN[0]] = byte(r[k], lo, hi)[..., None]; have[y:y + VN[1], x:x + VN[0]] = True
    TONES.append(np.concatenate(hues))
    im8 = np.round(grow(im, have) * 255).astype(np.uint8)
    dy = rows * th
    for k in range(VN[2]):
        x, y = (k % per) * (VN[0] + 2), y1 + dy + k // per * th; q = np.clip(np.round((D[k] * .5 + .5) * 255), 0, 255).astype(np.uint8); im8[y:y + th, x:x + VN[0] + 2] = cv2.copyMakeBorder(q, 0, 2, 0, 2, cv2.BORDER_REPLICATE)
    f = os.path.join(OUT, f'light-{name}.webp'); Image.fromarray(im8).save(f, quality=Q, method=6, use_sharp_yuv=True); meta['range'][name] = ranges; back_ = cv2.imread(f)[..., ::-1].astype(np.float32) - im8; m_ = back_[:y1][have[:y1]]; lm_ = m_ @ np.array([.3, .5, .2]); print('  read back: brightness off by %.2f steps' % lm_.std(), end=' · '); tot += os.path.getsize(f); print(name, os.path.getsize(f) // 1024, 'KB')
T = np.stack(TONES); lo, hi = np.percentile(T, .1, axis=1), np.percentile(T, 99.9, axis=1); hi = np.maximum(hi, lo + .25); lo[:, 2], hi[:, 2] = 0, 1; t8 = np.round(np.clip((T - lo[:, None]) / (hi - lo)[:, None], 0, 1) * 255).astype(np.uint8); meta['tone'] = {n: [round(float(v), 3) for v in (lo[k, 0], hi[k, 0], lo[k, 1], hi[k, 1])] for k, n in enumerate(NEED)}; meta['step'] = STEP; n = T.shape[1]; CW = 512; hh = -(-n // CW); c8 = np.zeros((len(NEED) * hh, CW, 3), np.uint8)
for k in range(len(NEED)): c8[k * hh:k * hh + hh].reshape(-1, 3)[:n] = t8[k]
f = os.path.join(OUT, 'light-colour.webp'); Image.fromarray(c8).save(f, lossless=True, quality=100, method=6); assert (np.array(Image.open(f).convert('RGB')) == c8).all(); meta['nTone'] = [n, hh]; tot += os.path.getsize(f); print('colours', n, 'points a layer ·', os.path.getsize(f) // 1024, 'KB')

def things():
    """how much more or less light each point of the other things gets than the air's grid says (as lit.js: litBy reads it), at each hour"""
    room(); T = room.things; P, N, I_ = T['P'], T['N'], T['I'].astype(np.int64); n = len(P); BURN = burn()
    q = ((P + N * .045 - np.array(meta['vol']['at'])) / meta['vol']['h'])[:, ::-1].T; at_ = lambda g: nd.map_coordinates(g, q, order=1, mode='nearest'); ok = (z['badT'] >= 0) & (z['badT'] <= .45); e = np.concatenate([I_[:, [0, 1]], I_[:, [1, 2]], I_[:, [2, 0]]]); e = np.unique(np.sort(e, 1), axis=0); e = e[(e[:, 0] != e[:, 1])]; a, b = np.concatenate([e[:, 0], e[:, 1]]), np.concatenate([e[:, 1], e[:, 0]]); like = np.clip(((N[a] * N[b]).sum(1) - .6) / .4, 0, 1); out = []
    for h in ('sang', 'chieu', 'toi'):
        if h not in HOURS: out.append(np.zeros(n, np.uint8)); continue
        E, S, V = np.zeros(n, np.float32), 0, 0
        for L, k in BURN[h]['lamps'].items():
            i = LAYERS.index(L) * 3; k = np.array(k, np.float32); E += lum((z['TD'][:, i:i + 3] + z['TG'][:, i:i + 3]) * k); A0, D = AIR[L]; S = S + A0 * k; V = V + (A0 * k)[..., None] * D[..., None, :]
        g = 0
        for c, w in enumerate((.3, .5, .2)):
            s = at_(S[..., c]); v = np.stack([at_(V[..., c, d]) for d in range(3)], -1); l = np.linalg.norm(v, axis=1); r = np.clip(l / np.maximum(s, 1e-6), 0, .98); t = .5 + .5 * (N * v).sum(1) / np.maximum(l, 1e-6); p = 1 + 2 * r; f = (1 - r) / (1 + r); g = g + w * s * .25 * (f + (1 - f) * (p + 1) * np.maximum(t, 0) ** p)
        r = E / np.maximum(g, 1e-6); good = ok.copy()
        for _ in range(40):                                                                # (what lies inside something takes after what is free beside it)
            if good.all(): break
            m = good[b] & ~good[a]; w = np.bincount(a[m], minlength=n); new = (w > 0) & ~good
            if not new.any(): break
            r[new] = (np.bincount(a[m], r[b[m]], minlength=n)[new] / w[new]); good |= new
        r = np.where(good, np.clip(r, 0, 3), .25)
        for _ in range(2): w = np.bincount(a, like, minlength=n) * .5 + 1; r = (r + .5 * np.bincount(a, like * r[b], minlength=n)) / w                       # (the grain of the sampling)
        out.append(np.round(255 * np.sqrt(np.clip(r, 0, 2) / 2)).astype(np.uint8)); print('  open,', h, ': the middle point gets %.2f of what the grid says, a tenth less than %.2f, a tenth more than %.2f' % tuple(np.percentile(r, [50, 10, 90])))
    raw = np.concatenate([np.concatenate([o[:1], np.diff(o.astype(np.int16)).astype(np.uint8)]) for o in out]).tobytes(); f = os.path.join(OUT, 'open.bin'); open(f, 'wb').write(zlib.compress(raw, 9)); names_ = [t[0] for t in T['names']]; twice = {t for t in names_ if names_.count(t) > 1}
    if twice: print('  two things of one name, left out:', twice)
    meta['things'] = {t[0]: t[1] for t in T['names'] if t[0] not in twice}; print(n, 'points of', len(T['names']), 'things ·', os.path.getsize(f) // 1024, 'KB'); return os.path.getsize(f)


if 'TD' in z.files: tot += things()
js = json.dumps(meta, separators=(',', ':')); open(os.path.join(OUT, 'light.json'), 'w').write(js); print('picture', W, '×', HT, '·', tot // 1024, 'KB and', len(js) // 1024, 'KB of light.json')
