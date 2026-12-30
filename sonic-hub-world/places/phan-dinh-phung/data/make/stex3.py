"""Once more, closer still: the surfaces one stands nearest to, each held beside a cut-out of the photograph that shows it (the yard's slabs on 5/9/2006, the ball court and the wall behind the bicycles on 12/5/2008, the roofs on
19/3/2005 and 5/9/2007, the hall's tiles and the steps on 19/5/2008, the boards of room 14 on 12/5/2008, the khaya's bark on 19/3/2005). Run after stex2.py: what has the same name takes its place."""
import sys; sys.path.insert(0, '/home/claude/sch/make')
from stex2 import *; import stex2, cv2
stex2.SIZE.update(yardcon=2048, tileold=1024, tilered=1024, barebrick=2048, bark=1024, tile30=1024)
def tracks(H, W, n, seed, L=(.2, .9), turn=.10, fork=.12, w=1.1):
    """hair cracks as cement has them: nearly straight, a little ragged, now and then one leaves another (periodic across the picture)"""
    r = np.random.default_rng(seed); im = np.zeros((H, W), np.uint8)
    def go(p, a, l, deep):
        q = [p]; b = a
        for i in range(max(2, int(l / 7))):
            b = a + (b - a) * .86 + r.normal(0, turn * 1.6); p = p + 7 * np.array([math.cos(b), math.sin(b)]) + r.normal(0, .7, 2); q.append(p)
            if deep < 2 and r.random() < fork * 7 / 60: go(p, b + r.choice((-1, 1)) * r.uniform(.5, 1.2), l * r.uniform(.2, .55), deep + 1)
        q = np.array(q)
        for dx in (-W, 0, W):
            for dy in (-H, 0, H): cv2.polylines(im, [np.round((q + [dx, dy]) * 8).astype(np.int32)], False, 255, 1, cv2.LINE_AA, 3)
    for _ in range(n): go(r.random(2) * [W, H], r.random() * 6.28, r.uniform(*L) * W, 0)
    return cv2.GaussianBlur(im.astype(np.float32) / 255, (0, 0), w * .5)
def grains(H, W, n, seed, R=(1, 3), per=True):
    """small stones thrown on a picture: how strongly each dot is covered, and by a stone of what shade (0..1)"""
    r = np.random.default_rng(seed); a, s = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
    for x, y, q, v in zip(r.random(n) * W, r.random(n) * H, r.uniform(*R, n), r.random(n)):
        c = (int(x * 8), int(y * 8)); ax = (max(1, int(q * 8 * r.uniform(.7, 1.1))), max(1, int(q * 8 * r.uniform(.6, 1.)))); t = r.uniform(0, 180); cv2.ellipse(a, c, ax, t, 0, 360, 1., -1, cv2.LINE_AA, 3); cv2.ellipse(s, c, ax, t, 0, 360, float(v), -1, cv2.LINE_AA, 3)
    return a, s
def slabs(S=2048, n=8):
    """the yard: slabs of cement half a metre square, hardly two alike in tone, trodden smooth, dirt along their edges; their joints two fingers wide, trodden earth with small pale stones in it, so that from a man's height they show as dotted lines (4 m)"""
    t = S / n; dx = (fbm(S, S, 22, 22, 71, 4) - .5) * 9; dy = (fbm(S, S, 22, 22, 72, 4) - .5) * 9; k, e, r, u, v = tiles(S, S, n, n, 7, 3); e = warp(e.astype(np.float32), dx, dy); rr = warp(r[..., 0].astype(np.float32), dx, dy); rq = warp(r[..., 1].astype(np.float32), dx, dy)
    f = fbm(S, S, 5, 5, 5, 7, .60); m = fbm(S, S, 44, 44, 19, 4, .7); g = noise(S, S, 820, 820, 9); g2 = noise(S, S, 360, 360, 10); tro = fbm(S, S, 18, 60, 27, 3, .6)
    c = mix(hexc('#8a8477'), hexc('#aea798'), np.clip(.50 + (f - .5) * .70 + (rr - .5) * .42 + (m - .5) * .42 + (tro - .5) * .16 + (g - .5) * .34 + (g2 - .5) * .16, 0, 1)); c = mix(c, c * np.array([1.045, .995, .945]), np.clip((rq - .5) * 1.6, 0, .8)); c = mix(c, c * np.array([.955, .985, 1.0]), np.clip((.45 - rq) * 1.4, 0, .6))
    st = np.clip((fbm(S, S, 4, 4, 12, 6, .6) - .54) * 4.2, 0, 1); c = c * (1 - .16 * st[..., None]); c = mix(c, hexc('#6f6654'), np.clip(1 - e / 26, 0, 1) ** 1.5 * .34 * (.5 + m))                                   # (dirt lies where the brooms do not reach)
    a, s = grains(S, S, 9000, 77, (.7, 1.8)); c = mix(c, hexc('#5f594d') + (hexc('#c9c2b2') - hexc('#5f594d')) * (s > .62)[..., None], a * .30)
    chip = np.clip((fbm(S, S, 90, 90, 61, 3, .6) - .62) * 9, 0, 1) * np.clip(1 - e / 12, 0, 1); j = np.clip((1.6 - e) / 2.4 + chip, 0, 1); earth_ = mix(hexc('#5e5545'), hexc('#7d735f'), m); c = c * (1 - j[..., None]) + earth_ * j[..., None]
    rs = np.random.default_rng(8); P = np.zeros((S, S), np.float32); V = np.zeros((S, S), np.float32); q = np.argwhere((e < .4) & (rs.random((S, S)) < .030))
    for y, x in q[rs.permutation(len(q))[:11500]]: z = float(rs.uniform(1.0, 3.4)); val = float(rs.uniform(.45, 1.)); cv2.circle(P, (int(x), int(y)), int(round(z)), 1., -1, cv2.LINE_AA); cv2.circle(V, (int(x), int(y)), int(round(z)), val, -1, cv2.LINE_AA)
    c = c * (1 - (P * .90)[..., None]) + (hexc('#8d8472') + (hexc('#d2cab9') - hexc('#8d8472')) * V[..., None]) * (P * .90)[..., None]
    h = tracks(S, S, 9, 4, (.05, .16)); c = c * (1 - .40 * h[..., None] * (e > 3)[..., None]); stex2.save('slabs', c, 84); hm = np.clip(e, 0, 7) * .55 + m * 1.3 + g2 * .5 + P * 2.4 - h * 1.5 - chip * 2; stex2.save('slabs_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.), .85), 80)
def court(S=2048):
    """the ball court: one skin of cement, grey with a little red in it, worn even by feet, faint clouds, few long hair cracks (6 m)"""
    f = fbm(S, S, 4, 4, 25, 6, .58); m = fbm(S, S, 34, 34, 29, 5, .66); g = noise(S, S, 860, 860, 39); g2 = noise(S, S, 330, 330, 40); br = fbm(S, S, 10, 46, 33, 4, .6)
    c = mix(hexc('#8b857d'), hexc('#a9a39a'), np.clip(.5 + (f - .5) * .72 + (m - .5) * .40 + (g - .5) * .36 + (g2 - .5) * .20 + (br - .5) * .18, 0, 1)); st = np.clip((fbm(S, S, 5, 5, 51, 6, .6) - .58) * 4, 0, 1); c = c * (1 - .11 * st[..., None]); w = np.clip((fbm(S, S, 3, 3, 57, 5, .6) - .58) * 4, 0, 1); c = mix(c, c * 1.05 + 2, w)
    a, s = grains(S, S, 15000, 78, (.6, 1.7)); c = mix(c, hexc('#625c54') + (hexc('#cbc4b8') - hexc('#625c54')) * (s > .55)[..., None], a * .32); h = tracks(S, S, 7, 14, (.14, .5), .07, .10); c = c * (1 - .46 * h[..., None]); c = np.repeat((c @ np.array([.3, .59, .11], np.float32))[..., None], 3, 2)      # (no colour of its own, that is the material's: so faint a one comes out of the file in patches of red and green)
    stex2.save('yardcon', c, 80); stex2.save('yardcon_n', normal(cv2.GaussianBlur((m * 2.0 + g2 * .8 - h * 2.4 - a * .8).astype(np.float32), (0, 0), 1.0), .8), 76)
def bark(W=1024, H=1024):
    """an old khaya's bark: brown under its dust, broken into thumb-wide scales longer than broad, furrows that run up it, dark where the rain runs down, pale flecks all over (1.2 m round, 1.2 m up)"""
    dx = (fbm(H, W, 6, 7, 91, 5, .6) - .5) * 60; dy = (fbm(H, W, 7, 6, 92, 5, .6) - .5) * 40; a, b, i = worley(H, W, 34, 62, 5, .98, .60); e = warp((b - a).astype(np.float32), dx, dy); f = fbm(H, W, 6, 8, 9, 7, .68); fine = fbm(H, W, 80, 120, 23, 4, .78); mid = fbm(H, W, 22, 40, 29, 5, .72); r = warp(np.random.default_rng(3).random(34 * 62)[i].astype(np.float32), dx, dy); r = cv2.GaussianBlur(r, (0, 0), 1.6); g = noise(H, W, 420, 520, 19)
    crack = np.clip(1 - e / .11, 0, 1) * np.clip((mid - .36) * 5, 0, 1); v = fbm(H, W, 3, 24, 51, 5, .64); fur = np.clip((v - .57) * 6, 0, 1); k = np.clip(.45 + (f - .5) * .8 + (mid - .5) * .85 + (r - .5) * .22 + (fine - .5) * .95 + (g - .5) * .2 - (v - .5) * .6, 0, 1); c = mix(hexc('#3f3225'), hexc('#8f7c67'), k)
    c = mix(c, hexc('#1f1710'), np.clip(crack * .46 + fur * .36, 0, .85)); al = fbm(H, W, 34, 60, 31, 3, .6); li = np.clip((al - .60) * 9, 0, 1) * np.clip(fine * 1.7 - .25, 0, 1); c = mix(c, hexc('#b9a78c'), li * .60); rust = np.clip((fbm(H, W, 26, 44, 37, 3, .6) - .66) * 9, 0, 1); c = mix(c, hexc('#77492f'), rust * .42)
    run = np.clip((fbm(H, W, 1, 6, 53, 5, .6) - .53) * 4.2, 0, 1); c = c * (1 - .42 * run[..., None]); lic = np.clip((fbm(H, W, 6, 7, 61, 6, .66) - .60) * 6, 0, 1); c = mix(c, hexc('#aeb09c'), lic * .32 * np.clip(fine * 2 - .4, 0, 1)); m = np.clip((fbm(H, W, 3, 4, 67, 5, .6) - .62) * 5, 0, 1); c = mix(c, hexc('#5d6442'), m * .26)
    stex2.save('bark', c, 82); hm = np.minimum(e, .3) * 20 + mid * 4 + fine * 3.4 - fur * 4 + li * 1.6; stex2.save('bark_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.0), 1.), 78)
def roof(name, cols, moss, dirt, seed, S=2048, nx=16, ny=18, W=2.56, Hm=2.52):
    """small flat clay tiles laid like scales, sixteen centimetres wide, fourteen of each showing, their feet a little rounded; none lies quite as its neighbour does: under each a black gap, on the lip of each the light (2.56 m across, 2.52 m up the slope)"""
    r = np.random.default_rng(seed); y, x = np.mgrid[0:S, 0:S].astype(np.float32); sag = (fbm(S, S, 2, 3, seed + 3, 3) - .5) * 26; ty, tx = S / ny, S / nx; jr = r.normal(0, 1, (ny, nx, 6)).astype(np.float32); ur = r.random((ny, nx, 4)).astype(np.float32); C = np.zeros((S, S, 3), np.float32); Hh = np.zeros((S, S), np.float32); D = np.full((S, S), -9., np.float32); Id = np.zeros((S, S), np.int32); Low = np.zeros((S, S), np.float32); Up = np.zeros((S, S), np.float32)
    ys = y + sag
    for d in (0, 1):                                                      # each row lies over the next one down: where a foot is short, broken or crooked, the one beneath it shows
        row = np.floor(ys / ty).astype(int) - d; sh = (row % 2) * .5 * tx; i = np.floor((x - sh) / tx).astype(int); rj, ri = row % ny, i % nx; q = jr[rj, ri]; uu = ((x - sh) - (i + .5) * tx) / tx + q[..., 0] * .018; vv = (ys - row * ty) / ty; tilt = q[..., 1] * .045 * uu; foot = 1. + .13 * (1 - (2 * uu) ** 2) - .06 + q[..., 2] * .045 + tilt - np.where(ur[rj, ri, 3] > .955, np.clip((uu * np.where(ur[rj, ri, 2] > .5, 1, -1) - .02) * .85, 0, .42), 0); on = (vv < foot) & (np.abs(uu) < .482 + q[..., 3] * .006) & (D < -5)
        D = np.where(on, foot - vv, D); Id = np.where(on, rj * nx + ri, Id); Low = np.where(on, vv / np.maximum(foot, .1), Low); Up = np.where(on, uu, Up)
    gap = D < -5; R = ur.reshape(-1, 4)[Id]; J = jr.reshape(-1, 6)[Id]; f = fbm(S, S, 7, 7, seed + 1, 6, .62); fine = fbm(S, S, 80, 80, seed + 7, 4, .72); g = noise(S, S, 700, 700, seed + 2); base = [hexc(c) for c in cols]; w = R[..., 0]; c = mix(base[0], base[1], np.clip(w * 2, 0, 1)); c = mix(c, base[2], np.clip(w * 2 - 1, 0, 1)); c = mix(c, base[3], (R[..., 1] > .88) * .8); c = c * (1 + J[..., 4] * .07 + (f - .5) * .5 + (fine - .5) * .55 + (g - .5) * .25)[..., None]
    di = np.clip((fbm(S, S, 5, 5, seed + 11, 6, .62) - .5) * 3.4 + .35, 0, 1) * dirt; c = mix(c, hexc('#38322a'), di * (.35 + .5 * np.clip(fine * 1.6 - .3, 0, 1))); mo = np.clip((fbm(S, S, 4, 4, seed + 13, 6, .62) - .5) * 4 + .1, 0, 1) * moss * np.clip(fine * 1.7 - .25, 0, 1); c = mix(c, hexc('#5f673a'), np.clip(mo * (.5 + .9 * Low ** 3), 0, .85))
    li = np.clip((fine - .66) * 9, 0, 1) * (R[..., 2] > .55); c = mix(c, hexc('#b9b5a4'), li * .40)
    shade_ = np.clip(1 - Low / .20, 0, 1) ** 1.2; c = c * (1 - .62 * shade_[..., None]); side = np.clip((np.abs(Up) - .455) / .03, 0, 1); c = c * (1 - .55 * side[..., None]); lip = np.clip(1 - np.abs(D * ty - 5) / 4.5, 0, 1); c = c * (1 + .42 * lip[..., None]) + lip[..., None] * 14; under = np.clip(1 - np.abs(D * ty) / 2.2, 0, 1); c = c * (1 - .7 * under[..., None]); c[gap] = hexc('#17130f')
    stex2.save(name, c, 82); hm = np.where(gap, -8, Low * 17 + J[..., 5] * 1.6 + fine * 2.4 - side * 7); stex2.save(name + '_n', normal(cv2.GaussianBlur(hm.astype(np.float32), (0, 0), 1.3), .55), 78)
def brickwall(W=2048, H=940, wm=6.0, hm_=2.75):
    """the wall where the bicycles leaned, from its foot to its top: old grey plaster, black with rain, still holds on its upper third; below that soft hollow bricks laid any way, orange, with the holes of their ends in some courses and thick poor mortar; a foot of dark cement (6 m by 2.75 m; it repeats along)"""
    r = np.random.default_rng(21); px = W / wm; y, x = np.mgrid[0:H, 0:W].astype(np.float32); f = fbm(H, W, 5, 11, 5, 6, .62); fine = fbm(H, W, 70, 150, 7, 4, .74); g = noise(H, W, 420, 900, 9); mort = mix(hexc('#8f8472'), hexc('#b9ad98'), np.clip(.5 + (fine - .5) * 1.3 + (f - .5) * .8, 0, 1)); c = mort.copy(); hgt = fine * 3
    ch = .064 * px; n = int(H / ch) + 1; bw = .215 * px
    for j in range(n):
        y0 = H - (j + 1) * ch; heads = r.random() < .30; w0 = (.108 if heads else .215) * px; m = int(round(W / w0)); w0 = W / m; off = r.uniform(0, w0)
        for i in range(m):
            wi = w0 * r.uniform(.90, .97); hh = ch * r.uniform(.70, .84); cx = off + i * w0 + w0 / 2 + r.normal(0, w0 * .015); cy = y0 + ch / 2 + r.normal(0, ch * .06); an = r.normal(0, .012); col = hexc(('#c06a42', '#b85f3a', '#cc7a50', '#a85236', '#d08a60', '#b9684a')[int(r.integers(6))]) * r.uniform(.86, 1.10)
            for sx in (-W, 0, W):
                if cx + sx + wi < 0 or cx + sx - wi > W: continue
                u = np.linspace(-1, 1, 7); top = np.stack([u * wi / 2, -hh / 2 + r.normal(0, .9, 7)], 1); bot = np.stack([u[::-1] * wi / 2, hh / 2 + r.normal(0, .9, 7)], 1); p = np.r_[top, bot]; q = p @ np.array([[math.cos(an), math.sin(an)], [-math.sin(an), math.cos(an)]]) + [cx + sx, cy]; k = np.zeros((H, W), np.uint8) if False else None
                a0, b0 = np.floor(q.min(0)).astype(int) - 2; a1, b1 = np.ceil(q.max(0)).astype(int) + 3; a0, b0, a1, b1 = max(0, a0), max(0, b0), min(W, a1), min(H, b1)
                if a1 <= a0 or b1 <= b0: continue
                z = np.zeros((b1 - b0, a1 - a0), np.uint8); cv2.fillPoly(z, [np.round((q - [a0, b0]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); z = z.astype(np.float32)[..., None] / 255; tone = (1 + (fine[b0:b1, a0:a1] - .5) * .9 + (g[b0:b1, a0:a1] - .5) * .35)[..., None]; c[b0:b1, a0:a1] = c[b0:b1, a0:a1] * (1 - z) + col * tone * z; hgt[b0:b1, a0:a1] += z[..., 0] * 7
                if heads and r.random() < .72:                           # a brick's end with its holes, two and two
                    for hx in (-.24, .24):
                        for hy in ((-.19, .19) if r.random() < .8 else (0,)): cv2.circle(c, (int((cx + sx + hx * wi) * 8), int((cy + hy * hh) * 8)), int(.0092 * px * 8), tuple(float(v) for v in (52, 34, 26)), -1, cv2.LINE_AA, 3); cv2.circle(hgt, (int(cx + sx + hx * wi), int(cy + hy * hh)), 3, 0., -1)
    smear = np.clip((fbm(H, W, 16, 34, 31, 5, .66) - .60) * 7, 0, 1); c = mix(c, mort * .97, smear * .72)                                                        # mortar squeezed out and never wiped
    edge = .985 - .40 + (fbm(H, W, 1, 5, 41, 6, .60)[0][None] - .5) * .62; up = 1 - y / H; lowe = fbm(H, W, 9, 22, 43, 5, .62); pl = np.clip((up - edge + (lowe - .5) * .42) * 26, 0, 1); fl = np.clip((fbm(H, W, 5, 12, 47, 6, .62) - .71) * 22, 0, 1); pl = np.maximum(pl, fl); pc = mix(hexc('#87806f'), hexc('#b7ae99'), np.clip(.5 + (f - .5) * 1.0 + (fine - .5) * .7, 0, 1)); lime_ = np.clip((fbm(H, W, 6, 14, 53, 5, .62) - .62) * 9, 0, 1); pc = mix(pc, hexc('#cdb878'), lime_ * .42)
    blk = np.clip((fbm(H, W, 2, 60, 59, 5, .62) - .44) * 3.4, 0, 1) * np.clip((up - .58) * 2.8, 0, 1); pc = pc * (1 - .66 * blk[..., None]); rim = np.clip(1 - np.abs(cv2.GaussianBlur(pl, (0, 0), 2.4) - .5) * 3.4, 0, 1); c = mix(c, pc, pl); c = c * (1 - .34 * rim[..., None]); hgt = hgt * (1 - pl) + pl * (12 + fine * 2)
    drip = np.clip((fbm(H, W, 1, 40, 63, 5, .6) - .52) * 3, 0, 1); c = c * (1 - .20 * drip[..., None]); foot = np.clip((.115 + (fbm(H, W, 1, 9, 71, 5, .6)[0][None] - .5) * .10 - up) * 24, 0, 1); fc = mix(hexc('#5e5a50'), hexc('#8b8577'), np.clip(.5 + (fine - .5) + (f - .5), 0, 1)); c = mix(c, fc, foot * .92); hgt = hgt * (1 - foot) + foot * 12; gr = np.clip((.30 - up) * 3, 0, 1) * np.clip((fbm(H, W, 6, 20, 73, 5, .6) - .52) * 4, 0, 1); c = mix(c, hexc('#5c6040'), gr * .30)
    stex2.save('barebrick', c, 82); stex2.save('barebrick_n', normal(cv2.GaussianBlur(hgt.astype(np.float32), (0, 0), 1.1), .6), 78)
def hallfloor(S=1024, n=5):
    """the stairs' hall: white tiles of forty centimetres, thin dark joints, scuffed grey where one walks, crumbs of dirt (2 m)"""
    k, e, r, u, v = tiles(S, S, n, n, 1.6, 27); f = fbm(S, S, 4, 4, 7, 6, .62); fine = fbm(S, S, 60, 60, 9, 4, .72); c = mix(hexc('#cfccc2'), hexc('#eceae2'), np.clip(.55 + (r[..., 0] - .5) * .30 + (f - .5) * .8, 0, 1)); s = np.clip((fbm(S, S, 9, 9, 13, 6, .66) - .56) * 4.4, 0, 1) * np.clip(fine * 1.8 - .3, 0, 1); c = c * (1 - .20 * s[..., None]); c = mix(c, hexc('#8f8675'), np.clip(1 - e / 10, 0, 1) * .20 * (.4 + fine)); c = mix(c, hexc('#5c564a'), np.clip(1.2 - e, 0, 1) * .85)
    a, q = grains(S, S, 850, 5, (.5, 1.5)); c = mix(c, hexc('#5a4e3c'), a * (q > .45) * .55); stex2.save('tile30', c, 86)
def steps(W=1536, H=272):
    """a step's face and tread of ground stone: brown, close and fine in its grain, a joint a hand's breadth in from either end, its edge polished by feet"""
    f = fbm(H, W, 3, 14, 5, 6, .6); g = noise(H, W, H / 2, W / 2, 7); g2 = noise(H, W, H / 3.6, W / 3.6, 8); g3 = noise(H, W, H / 1.6, W / 1.6, 9); c = mix(hexc('#7b6049'), hexc('#a58668'), np.clip(.5 + (f - .5) * .7, 0, 1)); c = mix(c, hexc('#d6c3a4'), np.clip((g - .64) * 5, 0, 1) * .62); c = mix(c, hexc('#3c2e24'), np.clip((g2 - .62) * 5, 0, 1) * .60); c = c * (.90 + .20 * g3[..., None]); y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for q in (.170, .828): c = mix(c, hexc('#3e3026'), np.clip(1.6 - np.abs(x - q * W), 0, 1) * .8)
    wear = np.exp(-((x / W - .5) / .26) ** 2); c = c * (1 + .10 * wear[..., None]); lip = np.clip(1 - np.abs(y - H * .40) / 6, 0, 1); c = c * (1 + .16 * lip[..., None]); d = np.clip((fbm(H, W, 4, 20, 15, 5, .62) - .55) * 4, 0, 1); c = c * (1 - .18 * d[..., None]); stex2.save('steppic', c, 84)
def plank(H=1024, W=2048, m=(4., 2.), b=.143):
    """the floor of room 14: boards of a dark hard wood a hand and a half wide, their soft grain worn hollow and grey, the hard left standing nearly black, arches of it where a board was cut flat; their seams full of dust, white scuffs (4 m along, 2 m across)"""
    n = round(m[1] / b); th = H / n; r = np.random.default_rng(6); C = np.zeros((H, W, 3), np.float32); hh = np.zeros((H, W), np.float32); y, x = np.mgrid[0:H, 0:W].astype(np.float32); sc = fbm(H, W, 6, 5, 3, 5, .62)
    for j in range(n):
        y0, y1 = int(round(j * th)), int(round((j + 1) * th)); cuts = [0] + sorted((np.array([.26, .71]) + r.uniform(-.14, .14, 2)) * W) + [W]; off = int(r.integers(W))
        for a, z in zip(cuts[:-1], cuts[1:]):
            a, z = int(a), int(z); L, w = z - a, y1 - y0; yy, xx = np.mgrid[0:w, 0:L].astype(np.float32); cx, cy = r.uniform(-.2, 1.2) * L, r.uniform(-.6, 1.6) * w; bend = (noise(w, L, 2, max(2, L // 90), int(r.integers(1e6))) - .5) * 9; rad = np.sqrt(((xx - cx) / 11.) ** 2 + (yy - cy + bend) ** 2 + 4); ring = .5 + .5 * np.sin(rad * r.uniform(.95, 1.35) + 1.6 * noise(w, L, 6, max(2, L // 60), int(r.integers(1e6)))); fib = noise(w, L, w / 1.7, max(3, L / 34), int(r.integers(1e6))); fib2 = noise(w, L, w / 3.4, max(3, L / 80), int(r.integers(1e6)))
            k = np.clip(ring ** 1.2 * (.16 + .30 * fib2) + fib * .62 + fib2 * .34 - .24, 0, 1); t = r.uniform(.84, 1.14); c = mix(hexc('#33271f'), hexc('#7d6a5c'), k) * t * np.array([1 + r.normal(0, .02), 1, 1 + r.normal(0, .02)]); X = (np.arange(a, z) + off) % W; C[y0:y1, X] = c; hh[y0:y1, X] = k * 3 + r.uniform(-.8, .8); C[y0:y1, X[:2]] *= .35; hh[y0:y1, X[:2]] -= 4
        C[y0:y0 + 2] = C[y0:y0 + 2] * .30 + hexc('#241c16') * .5; hh[y0:y0 + 2] -= 5; C[y0 + 2:y0 + 4] = C[y0 + 2:y0 + 4] * .8 + hexc('#8a7c68') * .12
    w = np.clip((sc - .48) * 3.0, 0, 1); C = mix(C, hexc('#93877c'), w * .34); du = np.clip((fbm(H, W, 12, 10, 13, 5, .64) - .60) * 5, 0, 1); C = mix(C, hexc('#a89e92'), du * .24); a, q = grains(H, W, 260, 9, (.8, 2.6)); C = mix(C, hexc('#d9d5cb'), a * (q > .5) * .75); ln = tracks(H, W, 16, 22, (.02, .07), .05, 0); C = mix(C, hexc('#b8aea2'), ln * .35)
    stex2.save('plank', C, 82); stex2.save('plank_n', normal(cv2.GaussianBlur(hh.astype(np.float32), (0, 0), .9), .8), 78)
def mould(W=1024, H=192):
    """what the rain leaves under a ledge: black mould in runs of all lengths, thickest at the top (4 m along, .75 m down; it repeats along; cut soft)"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); L = fbm(1, W, 1, 26, 5, 5, .72)[0] + .06; L2 = fbm(1, W, 1, 150, 6, 3, .7)[0]; big = np.clip((fbm(1, W, 1, 5, 7, 4, .6)[0] - .36) * 2.6, 0, 1); ln = (.08 + .92 * np.clip((L - .36) * 2.6, 0, 1) * (.45 + .9 * L2)) * big; fine = fbm(H, W, 24, 130, 9, 4, .72); v = y / H; a = np.clip(1 - v / np.maximum(ln[None], .03), 0, 1) ** .75 * np.clip(fine * 2.1 - .30, 0, 1); a = np.maximum(a, np.clip(1 - v / .10, 0, 1) * big[None] * np.clip(fine * 2.4 - .5, 0, 1) * .8); a = a * np.clip(1.02 - v, 0, 1); c = mix(hexc('#2b2a22'), hexc('#57523f'), fine); stex2.save('mould', np.dstack([c, np.clip(a * 215, 0, 255)]), 84)
def tileedge(W=1024, H=48):
    """the feet of the lowest row of tiles, seen from below the eaves: rounded, each with its thickness, dark between (2.56 m; cut out)"""
    r = np.random.default_rng(3); im = np.zeros((H, W, 4), np.float32); im[..., :3] = hexc('#4a3f35'); n = 16; t = W / n
    for i in range(n): x0 = (i + .5) * t; u = np.linspace(-.47, .47, 13); d = r.normal(0, 3); P = [(x0 + q * t, 4) for q in u] + [(x0 + q * t, H * .74 + d + 7 * (1 - (2 * q) ** 2) + r.normal(0, .5)) for q in u[::-1]]; c = hexc(('#8c7566', '#a08674', '#7a6759', '#937f6d')[int(r.integers(4))]); cv2.fillPoly(im, [np.round(np.array(P) * 16).astype(np.int32)], (*[float(v) for v in c], 255.), cv2.LINE_AA, 4); Q = np.array(P[13:]); cv2.polylines(im, [np.round(Q * 16).astype(np.int32)], False, (*[float(v) for v in np.minimum(255, c * 1.3)], 255.), 3, cv2.LINE_AA, 4)
    im[:7, :, 3] = 255; im[:7, :, :3] = hexc('#1c1712'); stex2.save('tileedge', im, 86)
def pit(S=768):
    """the ground round a trunk where the slabs leave off: dark trodden earth with an uneven rim, crumbs of brick and stone in it, dead leaves (cut soft; four of them side by side)"""
    out = np.zeros((2 * S // 2 * 2 // 2, 2 * S // 2 * 2 // 2, 4), np.float32); s = S // 2
    for q in range(4):
        r = np.random.default_rng(60 + q); y, x = np.mgrid[0:s, 0:s].astype(np.float32); dx, dy = x - s / 2, y - s / 2; a = np.arctan2(dy, dx); d = np.hypot(dx, dy) / (s / 2); ring = noise(1, 720, 1, 11, 7 + q)[0] * .5 + noise(1, 720, 1, 27, 17 + q)[0] * .32 + noise(1, 720, 1, 80, 27 + q)[0] * .18; R = .60 + .34 * ring[((a / (2 * np.pi) + .5) * 719).astype(int)]; f = fbm(s, s, 7, 7, 31 + q, 5, .66); fine = fbm(s, s, 60, 60, 41 + q, 3, .7); al = np.clip((R - d + (f - .5) * .10) * 13, 0, 1); c = mix(hexc('#3b3024'), hexc('#7d6b52'), np.clip(.45 + (f - .5) * 1.4 + (fine - .5) * .9, 0, 1)); c = mix(c, hexc('#8f8672'), np.clip((d - R * .72) * 5, 0, 1) * .5)
        for _ in range(150):
            t = r.uniform(0, 6.28); e = np.interp((t + np.pi) % 6.283, np.linspace(0, 6.283, 720), .60 + .34 * ring) * r.uniform(.35, 1.02); px, py = s / 2 + math.cos(t) * e * s / 2, s / 2 + math.sin(t) * e * s / 2; z = r.uniform(.8, 4.2) * (1.4 if e > .5 else .8); col = hexc(('#9a9282', '#b1a896', '#8a6a55', '#a4583e', '#77705f', '#c3bba8')[int(r.integers(6))]) * r.uniform(.8, 1.1); w = np.linspace(0, 6.28, 7)[:-1] + r.uniform(0, 1); P = np.stack([px + np.cos(w) * z * r.uniform(.7, 1.2, 6), py + np.sin(w) * z * r.uniform(.6, 1.1, 6)], 1); k = np.zeros((s, s), np.uint8); cv2.fillPoly(k, [np.round((P + [1.2, 1.6]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); c = c * (1 - .45 * k[..., None].astype(np.float32) / 255); k[:] = 0; cv2.fillPoly(k, [np.round(P * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = k.astype(np.float32) / 255; c = mix(c, col, m); al = np.maximum(al, m * (d < 1))
        j, i = divmod(q, 2); out[j * s:(j + 1) * s, i * s:(i + 1) * s] = np.dstack([c, al * 255])
    stex2.save('pit', out, 84)
def courtl(W=2048, H=32):
    """white paint on cement, walked on for years: thin, broken, gone in places (5 m along; soft at its edges)"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); f = fbm(H, W, 2, 60, 5, 5, .7); big = fbm(1, W, 1, 9, 7, 4, .6)[0][None]; g = noise(H, W, 16, 1000, 9); a = np.clip((f - .30 + (big - .5) * .55) * 3.2, 0, 1) * np.clip(g * 1.7 - .1, 0, 1); e = np.clip(np.minimum(y, H - 1 - y) / 5 - .3 + (f - .5), 0, 1); c = np.full((H, W, 3), 206, np.float32) * (.92 + .16 * g[..., None]); stex2.save('courtl', np.dstack([c, np.clip(a * e * 190 + 12 * e, 0, 235)]), 84)
def vendpic(W=256, H=512):
    """the picture on the machine's door: a blue sky over a town, a pink board flying, cheerful letters"""
    im = Image.new('RGB', (W * 2, H * 2), '#2aa7d8'); d = ImageDraw.Draw(im); [d.line([(0, q), (W * 2, q)], fill=tuple(int(a + (b - a) * q / 620) for a, b in zip((24, 140, 205), (168, 222, 240)))) for q in range(620)]
    r = np.random.default_rng(4); [d.ellipse([x, y, x + w, y + w * .4], fill='#f2fafc') for x, y, w in zip(r.uniform(-40, 480, 16), r.uniform(60, 380, 16), r.uniform(60, 170, 16))]; x = -10
    while x < 520: w = r.uniform(22, 56); h = r.uniform(60, 190); d.rectangle([x, 620 - h, x + w, 640], fill=('#8fb9c9', '#7aa8bd', '#a5c6d2')[int(r.integers(3))]); x += w
    d.polygon([(150, 470), (400, 392), (420, 416), (168, 500)], fill='#e0468f'); [d.ellipse([a, b, a + 26, b + 26], fill='#f4c430') for a, b in ((196, 486), (236, 474), (346, 440), (384, 428))]; d.rectangle([0, 640, 512, 1024], fill='#1c9cc0'); d.polygon([(0, 640), (512, 600), (512, 690), (0, 720)], fill='#f6f3ea')
    T = lambda p, t, z, c, f='BeVietnamPro-Bold': d.text(p, t, font=font(FD + f + '.ttf', z), fill=c, anchor='mm'); T((256, 664), 'nhẹ nhàng mỗi ngày', 58, '#d8407f', 'PatrickHand-Regular'); T((170, 800), '1.000đ', 86, '#ffffff'); [d.rectangle([40, y, 40 + w, y + 9], fill='#bfe3ee') for y, w in zip(range(870, 990, 22), (400, 360, 420, 300, 380, 340))]; d.rectangle([0, 0, 512, 78], fill='#e0468f'); T((256, 38), 'KHĂN GIẤY', 54, '#ffffff'); return np.asarray(im.resize((W, H), Image.LANCZOS))
class Front:
    """fronts of houses drawn side by side on one sheet, forty-eight dots a metre; x from the left of each, y up from its foot"""
    K = 48
    def __init__(s, W=2048, H=1024): s.W, s.H = W, H; s.im = Image.new('RGB', (W, H), '#b8b0a0'); s.d = ImageDraw.Draw(s.im); s.r = np.random.default_rng(15); s.x0 = 0
    def b(s, x0, y0, x1, y1, c): K = s.K; a, b = s.x0 + x0 * K, s.H - y1 * K; s.d.rectangle([a, b, max(a, s.x0 + x1 * K - 1), max(b, s.H - y0 * K - 1)], fill=c)
    def wall(s, w, h, c): s.w = w; s.b(0, 0, w, h, c)
    def window(s, x, y, w, h, frame='#6d5a48', glass='#3c4648', n=2, shut=None, bars=False):
        s.b(x - .06, y - .06, x + w + .06, y + h + .06, frame); s.b(x, y, x + w, y + h, glass); s.b(x, y + h * .66, x + w, y + h, tuple(int(v * 1.25) for v in rgb(glass)))
        for i in range(1, n): s.b(x + w * i / n - .02, y, x + w * i / n + .02, y + h, frame)
        s.b(x, y + h * .72, x + w, y + h * .75, frame)
        if shut:
            for q in (-1, 1): a = x - w * .5 - .04 if q < 0 else x + w + .04; s.b(a, y, a + w * .5, y + h, shut); [s.b(a + .04, y + .06 + j * .09, a + w * .5 - .04, y + .09 + j * .09, tuple(int(v * .72) for v in rgb(shut))) for j in range(int(h / .09) - 1)]
        if bars: [s.b(x + j * .14, y, x + j * .14 + .02, y + h, '#c9c6ba') for j in range(int(w / .14) + 1)]
        s.b(x - .12, y - .16, x + w + .12, y - .06, '#e4dfd0')
    def rail(s, x, y, w, h=.95, c='#e9e5d8', posts=.16, under='#8f887a'):
        s.b(x, y, x + w, y + h, under); s.b(x, y + h - .10, x + w, y + h, c); s.b(x, y, x + w, y + .10, c); [s.b(x + j * posts, y, x + j * posts + posts * .52, y + h, c) for j in range(int(w / posts))]; s.b(x - .1, y - .22, x + w + .1, y, '#d8d2c2')
    def door(s, x, y, w, h, c='#4c3a2e', glass='#39434a'): s.b(x, y, x + w, y + h, c); [s.b(x + .06 + q * w / 2, y + .5, x - .06 + (q + 1) * w / 2, y + h - .08, glass) for q in (0, 1)]
    def ac(s, x, y): s.b(x, y, x + .8, y + .55, '#dcdad2'); K = s.K; s.d.ellipse([s.x0 + (x + .10) * K, s.H - (y + .50) * K, s.x0 + (x + .52) * K, s.H - (y + .07) * K], fill='#6d6f70')
    def round_(s, x, y, r, ring='#2f8f8c', glass='#4a5a5e'): K = s.K; [s.d.ellipse([s.x0 + (x - q) * K, s.H - (y + q) * K, s.x0 + (x + q) * K, s.H - (y - q) * K], fill=c) for q, c in ((r, ring), (r * .68, '#efe8d2'), (r * .60, glass))]; s.b(x - r * .6, y - .02, x + r * .6, y + .02, '#d9d4c4')
    def sign(s, x, y, w, h, c, t, tc='#ffffff', up=False):
        s.b(x, y, x + w, y + h, c); K = s.K; f = font(FD + 'BeVietnamPro-ExtraBold.ttf', int((w if up else h) * K * (.62 if not up else .7)))
        if up: q = list(t); [s.d.text((s.x0 + (x + w / 2) * K, s.H - (y + h - (i + .62) * h / len(q)) * K), a, font=font(FD + 'BeVietnamPro-ExtraBold.ttf', int(h / len(q) * K * .84)), fill=tc, anchor='mm') for i, a in enumerate(q)]
        else:
            while f.getlength(t) > w * K * .94: f = font(FD + 'BeVietnamPro-ExtraBold.ttf', f.size - 1)
            s.d.text((s.x0 + (x + w / 2) * K, s.H - (y + h / 2) * K), t, font=f, fill=tc, anchor='mm')
    def next(s): s.x0 += int(round(s.w * s.K))
def across(W=2048, H=1024):
    """the houses over the way on Cửa Bắc as they show above the row's roof on 5/9/2007 and out of the window by the stairs on 19/5/2008: an old yellow one with green shutters, a tall cream one with round windows at its corner, white and beige ones with balconies. The words on the boards say only what is sold"""
    F = Front(W, H); at = {}
    def begin(n, w, h, c): at[n] = (F.x0 / W, w * F.K / W, h * F.K / H, w, h); F.wall(w, h, c)
    begin('old', 8., 9.4, '#dcb45c'); F.b(0, 8.9, 8., 9.4, '#c49a48'); [F.window(x, 6.2, 1.1, 1.9, '#2f5f52', '#33453f', 2, '#4f9484') for x in (1.3, 5.2)]; F.ac(3.3, 7.3); F.ac(3.3, 6.6); F.rail(.2, 4.6, 7.6, .9, '#e2c06a', .22, '#a98a48'); F.sign(.3, 3.4, 3.6, .95, '#c8261f', 'ĐÁ QUÝ', '#f8e04a'); F.sign(4.1, 3.4, 3.6, .95, '#b8231d', 'VÀNG MÃ', '#f8e04a'); F.b(.3, .1, 3.9, 3.2, '#2b2422'); F.b(4.1, .1, 7.7, 3.2, '#332a26'); [F.b(x, .3, x + .5, 1.4, c) for x, c in ((.5, '#b03028'), (1.2, '#d8b040'), (2.2, '#8a8a88'), (4.5, '#b84038'), (5.6, '#4a7aa0'), (6.6, '#d0a050'))]; F.next()
    begin('round', 10.5, 15.3, '#ece0bd'); [F.b(0, y, 10.5, y + .22, '#d9c99c') for y in (4.0, 7.6, 11.2, 14.9)]
    for f, y in enumerate((4.6, 8.2, 11.8)): F.window(1.2, y, 1.3, 1.9, '#8a6a4a', '#46565a', 2); F.rail(3.2, y - .35, 3.9, 1.0, '#f4f0e4', .17, '#b9ae96'); F.door(4.2, y - .3, 1.8, 2.5, '#6d5038'); F.round_(9.3, y + 1.0, .52)
    F.sign(8.15, 4.3, .75, 5.2, '#c5241f', 'GIA SƯ', '#ffffff', True); F.sign(.3, 3.1, 7.4, .85, '#2458a8', 'MÁY TÍNH · ĐIỆN THOẠI'); F.b(.4, .1, 7.4, 3.0, '#3a3a3c'); F.b(7.9, .1, 10.2, 2.9, '#8f8a80'); F.next()
    begin('perg', 6., 14.6, '#efe4c6'); [F.b(0, y, 6., y + .2, '#d8c8a0') for y in (3.9, 7.2, 10.5, 14.2)]
    for y in (4.2, 7.5, 10.9): F.rail(.3, y, 5.4, 1.0, '#f7f3e8', .19, '#c0b49a'); F.door(1.6, y + .1, 2.6, 2.5, '#6a4a34'); 
    F.b(.2, 13.4, 5.8, 14.0, '#a83a30'); F.sign(.3, 2.9, 5.4, .9, '#1f7a4a', 'NHÀ THUỐC'); F.b(.4, .1, 5.6, 2.8, '#4a4640'); F.next()
    begin('beige', 5.2, 15.4, '#dfd0a6'); 
    for y in (4.3, 7.8, 11.3): F.rail(.2, y, 4.8, 1.0, '#5a6a6a', .14, '#a89c7c'); F.window(.8, y + 1.1, 1.4, 1.5, '#5a6058', '#40504e', 2); F.door(2.9, y + .1, 1.3, 2.5, '#5a6058')
    F.sign(.2, 10.4, 4.8, .85, '#c22a24', 'KARAOKE', '#ffe14a'); F.b(.2, 6.9, 5., 7.7, '#2f6f70'); F.b(.3, .1, 4.9, 3.1, '#3f3a36'); F.sign(.2, 3.2, 4.8, .8, '#e0a021', 'BÚN CHẢ', '#7a1a12'); F.next()
    begin('white', 5.6, 13.6, '#eeece4'); [F.window(x, y, 1.2, 1.5, '#8c9296', '#56666e', 2, None, True) for y in (4.5, 7.7, 10.9) for x in (.7, 3.4)]; [F.b(0, y, 5.6, y + .16, '#d2cfc4') for y in (3.9, 7.1, 10.3, 13.4)]; F.b(.3, .1, 5.3, 3.0, '#56504a'); F.sign(.2, 3.05, 5.2, .8, '#d8d4c8', 'PHOTO · IN ẤN', '#1f3f8f'); F.next()
    begin('tower', 5.6, 20., '#f0eee8')
    for y in (4.4, 7.7, 11.0, 14.3): [F.window(x, y, .95, 1.6, '#c9ccca', '#5c666a', 2) for x in (.5, 2.35, 4.2)]; F.rail(0, y - .55, 5.6, .42, '#fbfaf5', .15, '#c9c6bc')
    F.b(0, 17.2, 5.6, 17.6, '#fbfaf5'); F.next()
    # rain and years: darker under every ledge and toward the foot
    a = np.asarray(F.im).astype(np.float32); y, x = np.mgrid[0:H, 0:W].astype(np.float32); st = np.clip((fbm(H, W, 3, 70, 5, 5, .62) - .50) * 2.6, 0, 1); a = a * (1 - .20 * st[..., None]); a = a * (1 + (fbm(H, W, 12, 24, 9, 5, .6) - .5)[..., None] * .22); a = a * (1 - .22 * np.clip((y - (H - 3.4 * 48)) / 160, 0, 1)[..., None]); save('across', a, 86); return at
def packet(w, h, c, r, s=3, clear=False, oval=True):
    """one crimped bag of w by h dots seen from its front: a lit fold down one side, creases, a pale burst and blobs of what is in it (nobody's name)"""
    W, H = w * s, h * s; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); b = max(3, int(H * .035)); n = max(8, W // 14); e = lambda y, q: [(W * i / n, y + (q if i % 2 else 0)) for i in range(n + 1)]
    m = W * .05; P = e(0, b) + [(W - m * r.uniform(.2, 1), H * .12), (W - 1, H * .5), (W - m * r.uniform(.2, 1), H * .88)] + e(H - b, b)[::-1] + [(m * r.uniform(.2, 1), H * .88), (0, H * .5), (m * r.uniform(.2, 1), H * .12)]; col = rgb(c); d.polygon(P, fill=(*col, 170 if clear else 255)); d2 = lambda q: tuple(int(max(0, min(255, v * q))) for v in col)
    if clear:                                                           # a clear bag of bread or cakes: loaves one over the other in it
        for i in range(int(r.integers(3, 6))): y = H * (.16 + .17 * i); d.rounded_rectangle([W * .10, y, W * .90, y + H * .17], int(H * .07), fill=(*[int(v * r.uniform(.9, 1.08)) for v in rgb('#c9853a')], 255)); d.rounded_rectangle([W * .14, y + H * .01, W * .86, y + H * .07], int(H * .03), fill=(*rgb('#e3ab62'), 255))
        d.rectangle([W * .22, H * .40, W * .78, H * .60], fill=(*rgb(('#d8433a', '#e8b63c', '#f2ead8')[int(r.integers(3))]), 235)); d.line([(W * .30, H * .50), (W * .70, H * .50)], fill=(250, 246, 236, 255), width=max(2, int(H * .03)))
    else:
        if oval: d.ellipse([W * .10, H * .16, W * .90, H * .44], fill=(*rgb(('#f7efd8', '#f4d23c', '#ffffff')[int(r.integers(3))]), 255)); d.line([(W * .24, H * .31), (W * .76, H * .29)], fill=(*rgb(('#c8281e', '#1f4f9a', '#1f7a3f')[int(r.integers(3))]), 255), width=max(3, int(H * .07)))
        for i in range(int(r.integers(4, 9))): x, y, q = r.uniform(.12, .74) * W, r.uniform(.50, .80) * H, r.uniform(.10, .20) * W; d.ellipse([x, y, x + q * 1.3, y + q], fill=(*rgb(('#e9a23a', '#f4cf7a', '#b9522a', '#f7e6b4', '#8fb84a')[int(r.integers(5))]), 255))
        d.rectangle([W * .06, H * .90, W * .94, H * .94], fill=(*d2(.62), 255))
    a = np.asarray(im).astype(np.float32); y, x = np.mgrid[0:H, 0:W].astype(np.float32); cr = cv2.resize(r.standard_normal((9, 7)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); g = np.abs(cv2.Sobel(cr, cv2.CV_32F, 1, 1, ksize=5)); g = g / (g.max() + 1e-6); li = 1.06 - .34 * np.abs(x / W - .42) ** 1.4 * 1.8 + .16 * cr * .5; a[..., :3] = np.clip(a[..., :3] * li[..., None] + 120 * (np.clip(g - .42, 0, 1) ** 1.2)[..., None] * (1.3 if clear else 1), 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA')
def packs(W=2048, H=1024):
    """what lay in the stall's glass case and hung on its wall, 1 m by .25 to a strip, two across and four down: bags of crisps, clear bags of bread, buns, boxes of milk and sweets; bunches of small packets (colours and kinds as on 12/5/2008, no maker's name)"""
    r = np.random.default_rng(33); A = Image.new('RGBA', (W, H), (150, 120, 80, 0)); K = W // 2
    def put(im, x, y, a=0., z=1.):
        q = im.rotate(a, expand=True, resample=Image.BICUBIC); q = q.resize((max(2, int(q.width / 3 * z)), max(2, int(q.height / 3 * z))), Image.LANCZOS); A.alpha_composite(q, (int(np.clip(x - q.width / 2, 0, W - q.width)), int(np.clip(y - q.height, 0, H - q.height))))
    HOT = ['#e2b423', '#d8392b', '#3f9a3f', '#e87f1e', '#e6c12a', '#c9302c', '#2f6fb8', '#e0a01c', '#d85a8f']
    for c, row in ((0, 0), (1, 0)):                                      # the lowest shelf: crisps, standing and leaning
        for lay in range(3):
            x = c * K + 60
            while x < c * K + K - 60: w = int(r.integers(86, 128)); h = int(w * r.uniform(1.18, 1.42)); put(packet(w, h, HOT[int(r.integers(len(HOT)))], r), x, row * 256 + 254 - (2 - lay) * 22, r.uniform(-22, 22) if lay < 2 else r.uniform(-34, 34), (.98, .95, .90)[lay]); x += w * r.uniform(.72, 1.0)
    for c, row in ((0, 1), (1, 1)):                                      # the middle one: long bags of biscuits, bread in clear bags, sausages in orange
        for lay in range(2):
            x = c * K + 50
            while x < c * K + K - 50:
                k = r.random(); w = int(r.integers(70, 100)); h = int(r.integers(130, 180)); cl = k < .62; put(packet(w, h, ('#e8d9b4', '#d9a55a', '#e2c088')[int(r.integers(3))] if cl else ('#e0672a', '#d8452b', '#e9b23a')[int(r.integers(3))], r, clear=cl, oval=not cl), x, (row + 1) * 256 - 3 - (1 - lay) * 16, r.uniform(-9, 9) if k < .8 else 90 + r.uniform(-6, 6)); x += w * r.uniform(.86, 1.08)
    d = ImageDraw.Draw(A)
    for c, row in ((0, 2), (1, 2)):                                      # the top one: buns heaped on a tray at one side, white cartons and little green bags at the other
        x0 = c * K; yb = (row + 1) * 256 - 4
        for i in range(26):
            f = i / 26; x = x0 + r.uniform(20, 560) if c == 0 else x0 + r.uniform(10, 330); y = yb - 12 - r.uniform(0, 78) * (1 - f) * 1.0; q = r.uniform(74, 104); col = np.array(rgb(('#c98a3e', '#d79c4a', '#b87830', '#dcae62')[int(r.integers(4))]), float)
            for j in range(9): g = j / 8; d.ellipse([x + q * .5 * g * .55, y - q * .56 + q * .20 * g * .6, x + q - q * .5 * g * .75, y - q * .30 * g], fill=(*np.clip(col * (.62 + .62 * g), 0, 255).astype(int).tolist(), 255))
        if c == 0:
            x = 600
            while x < K - 90: w = int(r.integers(74, 96)); put(packet(w, int(w * 1.7), '#efe6cf', r, clear=True), x + 40, yb, r.uniform(-5, 5)); x += w * .95
        else:
            x = x0 + 420
            while x < x0 + 700: d.rectangle([x, yb - 128, x + 44, yb], fill=(238, 240, 240, 255)); d.rectangle([x + 4, yb - 96, x + 40, yb - 52], fill=(*rgb(('#d8433a', '#2f6fb8')[int(r.integers(2))]), 255)); d.line([(x + 44, yb - 128), (x + 44, yb)], fill=(150, 154, 158, 255), width=3); d.line([(x, yb - 128), (x + 44, yb - 128)], fill=(200, 204, 206, 255), width=5); x += 47
            for i in range(9): put(packet(72, 92, ('#3f9a8a', '#2f8f4a', '#58b0a8')[i % 3], r), x0 + 740 + i * 32, yb - (i % 2) * 22, r.uniform(-20, 20))
    for c, C in ((0, ['#2f9a4f', '#4fae52', '#d8b02a', '#c9302c', '#3f8f48']), (1, ['#c93a86', '#d85a9f', '#7a3f9a', '#c8302c', '#d8902a'])):      # hung up: a bunch of small ones, each over the next
        for i in range(150): x, y = c * K + r.uniform(40, K - 40), 3 * 256 + r.uniform(50, 254); w = int(r.integers(40, 62)); put(packet(w, int(w * 1.35), C[int(r.integers(len(C)))], r, oval=r.random() < .5), x, y, r.uniform(-60, 60))
    a = np.asarray(A).astype(np.float32); save('packs', np.dstack([a[..., :3], np.where(a[..., 3] > 110, 255, a[..., 3])]), 72)
def soil(S=1024):
    """bare ground beaten hard by feet, where the builders had been and the grass had not come back: grey-brown earth, dust lying pale on it, small stones, crumbs of brick and mortar, bits of leaf (2.4 m)"""
    f = fbm(S, S, 4, 4, 5, 7, .62); m = fbm(S, S, 26, 26, 6, 5, .66); fine = fbm(S, S, 110, 110, 7, 3, .7); g = noise(S, S, 480, 480, 8); r = np.random.default_rng(12); k = np.clip(.46 + (f - .5) * .75 + (m - .5) * .55 + (fine - .5) * .55 + (g - .5) * .30, 0, 1); c = mix(hexc('#6b5d4a'), hexc('#a6957c'), k); du = np.clip((fbm(S, S, 5, 5, 15, 6, .6) - .54) * 4, 0, 1); c = mix(c, hexc('#bdae96'), du * .42 * np.clip(fine * 1.5 - .1, 0, 1)); we = np.clip((fbm(S, S, 3, 4, 19, 6, .6) - .58) * 4, 0, 1); c = c * (1 - .20 * we[..., None])
    hm = m * 3 + fine * 3.5; hue = [hexc(q) for q in ('#8d8577', '#b3aa99', '#6f675a', '#cbc3b2', '#9a5b45', '#a9705a')]
    for n, lo, hi, dark in ((7000, .6, 1.5, .10), (1500, 1.5, 3.0, .30), (170, 3.0, 6.5, .42)):      # each stone a shade under it first, then itself, its upper left paler
        for x, y, q in zip(r.random(n) * S, r.random(n) * S, r.uniform(lo, hi, n)):
            col = hue[int(r.choice(6, p=(.28, .22, .22, .12, .09, .07)))] * r.uniform(.82, 1.12); ax = (max(1, int(q * 8 * r.uniform(.75, 1.15))), max(1, int(q * 8 * r.uniform(.55, .95)))); t = r.uniform(0, 180); b = int(q * 2 + 4); x0, y0 = int(x) - b, int(y) - b
            if x0 < 0 or y0 < 0 or x0 + 2 * b >= S or y0 + 2 * b >= S: continue
            w = np.zeros((2 * b, 2 * b), np.float32); sh = w.copy(); p = (int((x - x0) * 8), int((y - y0) * 8)); cv2.ellipse(sh, (p[0] + int(q * 3.4), p[1] + int(q * 4.4)), ax, t, 0, 360, 1., -1, cv2.LINE_AA, 3); cv2.ellipse(w, p, ax, t, 0, 360, 1., -1, cv2.LINE_AA, 3); sl = (slice(y0, y0 + 2 * b), slice(x0, x0 + 2 * b)); c[sl] *= (1 - dark * sh)[..., None]; yy, xx = np.mgrid[0:2 * b, 0:2 * b]; li = 1 + .20 * np.clip(-((xx - x + x0) + (yy - y + y0) * 1.3) / max(1., q * 1.6), -1, 1) * (q > 1.4); c[sl] = c[sl] * (1 - w * .92)[..., None] + (col * li[..., None]) * (w * .92)[..., None]
    for x, y in zip(r.random(130) * S, r.random(130) * S):                # bits of leaf, dry, and a few straws
        t = r.uniform(0, 6.28); L = r.uniform(6, 15); w = L * r.uniform(.18, .34) if r.random() < .75 else 1.; d = np.array([math.cos(t), math.sin(t)]); o = np.array([-d[1], d[0]]); u = np.linspace(-1, 1, 7); P = np.r_[np.array([x, y]) + np.outer(u, d) * L + np.outer(w * (1 - u ** 2), o), (np.array([x, y]) + np.outer(u, d) * L - np.outer(w * (1 - u ** 2), o))[::-1]]; col = hexc(('#8a6a35', '#a5823f', '#6d5230', '#b79a55')[int(r.integers(4))]) * r.uniform(.8, 1.1); A = np.zeros((S, S), np.uint8); cv2.fillPoly(A, [np.round((P + [2, 3]) * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); c = c * (1 - .3 * (A / 255.)[..., None]); A[:] = 0; cv2.fillPoly(A, [np.round(P * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); c = c * (1 - (A / 255.)[..., None]) + col * (A / 255.)[..., None]
    li = lambda q: np.where(q <= .04045, q / 12.92, ((q + .055) / 1.055) ** 2.4); now = li(np.clip(c / 255., 0, 1)).reshape(-1, 3).mean(0); old = li(cv2.imread(TEXD + 'oldcement.webp')[..., ::-1] / 255.).reshape(-1, 3).mean(0) * li(np.array([0xd9, 0xc7, 0xa2]) / 255.); w = np.array([.3, .59, .11]); stex2.save('soil', c * ((old @ w) / (now @ w)) ** (1 / 2.2), 80)      # (as light as what lay there before: the light on the houses round it stays right)
TEXD = '/home/claude/sch/tex/'
def stallbits(W=1024, H=512):
    """the small flat things of the stall, on one sheet: two kinds of little flag, the clock, the front of the oven, of the cold box, a newspaper, the steel of the case with the yard and passing legs in it"""
    s = 2; im = Image.new('RGBA', (W * s, H * s), (120, 110, 100, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(8); T = lambda p, t, z, c, f='PatrickHand-Regular', a='mm': d.text((p[0] * s, p[1] * s), t, font=font(FD + f + '.ttf', z * s), fill=c, anchor=a); R = lambda x0, y0, x1, y1, c, q=0: d.rounded_rectangle([x0 * s, y0 * s, x1 * s, y1 * s], q * s, fill=c)
    for x, c, e in ((0, '#d2222a', 1), (192, '#efece4', 0)):
        R(x + 6, 0, x + 186, 234, c, 44); R(x + 6, 0, x + 186, 60, c)
        if e:
            for i in range(130): a, q = r.uniform(-1.1, 1.1), r.uniform(4, 104); px, py = x + 96 + math.sin(a) * q * .8, 128 - math.cos(a) * q; z = r.uniform(3, 9); d.ellipse([(px - z) * s, (py - z) * s, (px + z) * s, (py + z) * s], fill=('#f4d03a', '#f7f3e8', '#3f9ad8', '#e87f1e', '#4fae52')[int(r.integers(5))])
            d.polygon([(q * s, y * s) for q, y in ((x + 88, 120), (x + 104, 120), (x + 106, 150), (x + 116, 172), (x + 112, 206), (x + 80, 206), (x + 76, 172), (x + 86, 150))], fill='#3a1410'); T((x + 96, 220), 'mát lạnh', 26, '#f6ece4')
        else: T((x + 96, 96), 'Giải khát', 50, '#c8282c'); d.arc([(x + 30) * s, 90 * s, (x + 166) * s, 140 * s], 20, 160, fill='#c8282c', width=4 * s)
    d.ellipse([390 * s, 6 * s, 634 * s, 250 * s], fill='#17171a'); d.ellipse([402 * s, 18 * s, 622 * s, 238 * s], outline='#4a463c', width=3 * s)
    for i in range(12): a = i * math.pi / 6; T((512 + 92 * math.sin(a), 128 - 92 * math.cos(a)), str(i or 12), 26, '#cdb878', 'BeVietnamPro-Bold')
    for a, q, w in ((math.radians(236), 52, 8), (math.radians(330), 80, 6)): d.line([(512 * s, 128 * s), ((512 + q * math.sin(a)) * s, (128 - q * math.cos(a)) * s)], fill='#d8c890', width=w * s)
    R(640, 0, 1024, 250, '#dedad0'); R(662, 22, 906, 228, '#c9c5ba', 6); R(676, 36, 892, 214, '#1b1d20', 4); [d.line([((690 + i * 9) * s, 60 * s), ((690 + i * 9) * s, 190 * s)], fill='#2c2f33', width=3 * s) for i in range(22)]; [d.ellipse([(938) * s, y * s, 988 * s, (y + 50) * s], fill='#b5b1a6') for y in (60, 140)]
    R(0, 256, 384, 512, '#c21f24'); d.polygon([(q * s, y * s) for q, y in ((0, 452), (150, 424), (384, 372), (384, 408), (150, 462), (0, 476))], fill='#f2ece2'); d.polygon([(q * s, y * s) for q, y in ((286, 290), (306, 286), (316, 330), (344, 372), (344, 470), (296, 484), (278, 384), (290, 334))], fill='#4a1812'); R(290, 390, 338, 440, '#d2222a'); [d.ellipse([x * s, y * s, (x + 26) * s, (y + 22) * s], fill='#dfe9ec') for x, y in zip(r.uniform(150, 280, 14), r.uniform(430, 480, 14))]; T((132, 330), 'NƯỚC NGỌT', 40, '#fdf6ec', 'BeVietnamPro-ExtraBold'); T((120, 382), 'mát lạnh', 52, '#fdf6ec')
    R(384, 256, 640, 512, '#dcd8cc'); [R(394 + 62 * c, 300 + 9 * i, 394 + 62 * c + int(r.integers(38, 56)), 303 + 9 * i, '#8c8982') for c in range(4) for i in range(22) if not (c in (1, 2) and 5 < i < 15)]; R(456, 346, 572, 428, '#77736a'); R(394, 266, 630, 290, '#3f3d3a')
    # the steel: ground below, a paler sky above, dents, two pairs of legs gone by
    a = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32).copy(); h, w = 256, 384; y, x = np.mgrid[0:h, 0:w].astype(np.float32); b = fbm(h, w, 3, 4, 14, 4, .55); x2 = x + (b - .5) * 70; y2 = y + (fbm(h, w, 4, 5, 15, 4, .55) - .5) * 60; g = np.clip(y2 / h, 0, 1)[..., None]; c = np.array(rgb('#d3cbc0'), np.float32) * (1 - g) + np.array(rgb('#9b9086'), np.float32) * g
    for px, q in ((96, 20), (142, 22), (268, 15), (300, 16)): leg = np.clip(1.4 - np.abs(x2 - px - (y2 - 40) * .22 * (1 if px < 200 else -1)) / q, 0, 1) * np.clip((150 - y2) / 26, 0, 1); c = c * (1 - .74 * leg[..., None]) + np.array(rgb('#2b303c'), np.float32) * .74 * leg[..., None]
    n = fbm(h, w, 60, 3, 16, 3, .6)[..., None]; c = c * (.90 + .20 * n) * (.86 + .28 * b[..., None]); a[256:512, 640:1024, :3] = c; a[256:512, 640:1024, 3] = 255
    # below them two boards of the row's (stex2.py), the door of the paper machine, the flags' holder, NAM in red by the men's door
    b = np.zeros((1024, 1024, 4), np.float32); b[..., :3] = (120, 110, 100); b[:512] = a; b[512:896, :512, :3] = np.asarray(Image.open(TEXD + 'signvpp.webp').convert('RGB')); b[512:896, :512, 3] = 255; b[896:1008, :320, :3] = np.asarray(Image.open(TEXD + 'signtc.webp').convert('RGB')); b[896:1008, :320, 3] = 255; b[512:, 512:768, :3] = vendpic(); b[512:, 512:768, 3] = 255; b[512:704, 768:960, :3] = flagcup(); b[512:704, 768:960, 3] = 255
    im = Image.new('RGB', (512, 206), rgb('#b9b0a0')); ImageDraw.Draw(im).text((256, 100), 'NAM', font=font(FD + 'BeVietnamPro-Bold.ttf', 148), fill=rgb('#a8302a'), anchor='mm'); q = np.asarray(im.resize((256, 103), Image.LANCZOS)).astype(np.float32); al = (np.abs(q - np.array(rgb('#b9b0a0'))).sum(2) > 90) * 255.; f = fbm(103, 256, 8, 20, 3, 4); b[712:815, 768:1024, :3] = np.where(al[..., None] > 0, np.array(rgb('#a8302a'), np.float32) * (.8 + .3 * f[..., None]), np.array(rgb('#a8302a'), np.float32)); b[712:815, 768:1024, 3] = al * (f > .28); save('stallbits', b, 84)
def awning(W=512, H=512):
    """the awning's cloth, 1 m by 1 m: white with narrow bands of peach and blue-grey, dirt along its lower edge, washed by rain"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = np.full((H, W, 3), 236, np.float32); u = (x / W * 4) % 1
    for a, b, q in ((.04, .20, '#e8c39a'), (.27, .31, '#9aa3b4'), (.36, .40, '#9aa3b4'), (.46, .60, '#dcd7d0'), (.68, .72, '#8b94a6'), (.78, .90, '#eccfae')): m = np.clip(np.minimum(u - a, b - u) * W / 4 + .5, 0, 1)[..., None]; c = c * (1 - m) + np.array(rgb(q), np.float32) * m
    f = fbm(H, W, 3, 9, 21, 5, .6)[..., None]; g = fbm(H, W, 12, 12, 22, 4, .6)[..., None]; save('awning', c * (.80 + .26 * f) * (.93 + .12 * g), 84)
def flagcup(W=192, H=192):
    """the little flags' holder: a white plate, red capitals, a green badge in a wreath"""
    s = 3; im = Image.new('RGB', (W * s, H * s), '#ecebe4'); d = ImageDraw.Draw(im); F = lambda z: font(FD + 'BeVietnamPro-ExtraBold.ttf', z * s); [d.text((50 * s, (38 + i * 34) * s), t, font=F(21), fill='#d2372c', anchor='mm') for i, t in enumerate(('PHAN', 'ĐÌNH', 'PHÙNG'))]; d.ellipse([106 * s, 26 * s, 164 * s, 84 * s], fill='#1f8a6a'); d.ellipse([116 * s, 36 * s, 154 * s, 74 * s], outline='#ecebe4', width=4 * s)
    for i in range(9): a = math.radians(20 + i * 15); [d.ellipse([(135 + q * 46 * math.cos(a) - 6) * s, (62 + 62 * math.sin(a) - 4) * s, (135 + q * 46 * math.cos(a) + 6) * s, (62 + 62 * math.sin(a) + 4) * s], fill='#2f9a72') for q in (-1, 1)]
    return np.asarray(im.resize((W, H), Image.LANCZOS))
def main():
    courtl(); across(); packs(); awning(); stallbits()
    slabs(); court(); bark(); roof('tileold', ('#6d5a4e', '#8a7263', '#a38a78', '#b9a592'), .55, .85, 5); roof('tilered', ('#8a4a3c', '#a2584a', '#b7705e', '#c9988a'), .30, .62, 8); brickwall(); hallfloor(); steps(); plank(); mould(); tileedge(); pit(); soil()
if __name__ == '__main__': main() if len(sys.argv) < 2 else [globals()[n]() for n in sys.argv[1:]]; print({f: os.path.getsize(f'/home/claude/sch/tex/{f}.webp') // 1000 for f in ('slabs', 'yardcon', 'bark', 'tileold', 'tilered', 'barebrick', 'tile30', 'steppic', 'plank', 'mould', 'tileedge', 'pit') if os.path.exists(f'/home/claude/sch/tex/{f}.webp')})
