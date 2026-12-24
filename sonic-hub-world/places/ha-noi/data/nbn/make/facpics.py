"""the great fronts along Liễu Giai, one bay by one floor at a time, and what burns in them by night: python3 facpics.py"""
from pics import *
R = np.random.default_rng(77); rgb = lambda c, k=1.: tuple(int(max(0, min(255, int(c[i:i + 2], 16) * k))) for i in (0, 2, 4))
LIT = ['ffdf9c', 'fff0cc', 'e9f0ff', 'ffd27a', 'f4f6ff']
def sheet(name, nx, ny, cw, ch, cell, W=1024, dirty=.10, lit=.32, soft=3):
    """nx by ny cells of cw x ch metres; cell(d, e, x, y, w, h, i, j, on) draws one, by day on d and by night on e"""
    k = W * 2 / (nx * cw); w, h = cw * k, ch * k; S = (int(nx * w), int(ny * h)); a, b = Image.new('RGB', S, '#888'), Image.new('RGB', S, '#000'); d, e = ImageDraw.Draw(a), ImageDraw.Draw(b)
    for j in range(ny):
        for i in range(nx): cell(d, e, i * w, j * h, w, h, i, j, R.random() < lit, k)
    a, b = [np.asarray(q.resize((W, int(round(ny * ch / (nx * cw) * W))), Image.LANCZOS), np.float32) for q in (a, b)]; H = a.shape[0]; f = fbm(H, W, 5, len(name)); g = fbm(H, W, 40, len(name) + 5); save(name, a * (1 - dirty + 2 * dirty * f)[..., None] * (.97 + .06 * g)[..., None] + grain(H, W, 3, soft)[..., None], 82); cv2.imwrite(f'{T}{name}_e.webp', cv2.resize(b, (W // 2, H // 2), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 78])
def glass(d, e, x0, y0, x1, y1, on, base='2e3c42', cur=.5):
    v = R.uniform(.75, 1.25); d.rectangle([x0, y0, x1, y1], fill=rgb(base, v)); d.polygon([(x0, y0), (x0 + (x1 - x0) * .7, y0), (x0, y0 + (y1 - y0) * .8)], fill=rgb(base, v * 1.35))
    if R.random() < cur: c = ['cfc8b8', 'b8a888', '8fa0a0', 'd8d2c4'][R.integers(4)]; q = R.uniform(.25, 1); d.rectangle([x0, y0, x1, y0 + (y1 - y0) * q], fill=rgb(c, .8)) if R.random() < .5 else d.rectangle([x0, y0, x0 + (x1 - x0) * q * .5, y1], fill=rgb(c, .8))
    if on: e.rectangle([x0, y0, x1, y1], fill=rgb(LIT[R.integers(5)], R.uniform(.25, .95)))
def acad(d, e, x, y, w, h, i, j, on, k):         # cream, small square windows in white frames, a shadowed line under each floor
    d.rectangle([x, y, x + w, y + h], fill=rgb('d9caa4')); d.rectangle([x, y + h * .95, x + w, y + h], fill=rgb('c2b28c')); a, b = x + w * .24, x + w * .76; t, u = y + h * .22, y + h * .70; d.rectangle([a - .10 * k, t - .10 * k, b + .10 * k, u + .16 * k], fill=rgb('eae2cc')); glass(d, e, a, t, b, u, on); d.rectangle([(a + b) / 2 - .03 * k, t, (a + b) / 2 + .03 * k, u], fill=rgb('e6e2d6'))
def teal(d, e, x, y, w, h, i, j, on, k):         # sea-green glass from floor to floor
    v = R.uniform(.82, 1.15); d.rectangle([x, y, x + w, y + h], fill=rgb('4f8a86', v)); R.random() < .3 and d.polygon([(x, y), (x + w, y), (x, y + h)], fill=rgb('58938f', v)); d.rectangle([x, y + h * .74, x + w, y + h], fill=rgb('3c6f6c', v)); on and e.rectangle([x, y, x + w, y + h * .72], fill=rgb(LIT[R.integers(5)], R.uniform(.2, .7))); d.rectangle([x, y, x + .06 * k, y + h], fill=rgb('8fb4b0')); d.rectangle([x, y + h * .72, x + w, y + h * .72 + .06 * k], fill=rgb('8fb4b0')); d.rectangle([x, y, x + w, y + .06 * k], fill=rgb('8fb4b0'))
def dark(d, e, x, y, w, h, i, j, on, k):         # dark glass, thin bright lines
    v = R.uniform(.8, 1.25); d.rectangle([x, y, x + w, y + h], fill=rgb('3a4850', v)); R.random() < .3 and d.polygon([(x, y), (x + w, y), (x + w * .2, y + h)], fill=rgb('44545d', v)); on and e.rectangle([x, y, x + w, y + h * .75], fill=rgb(LIT[R.integers(5)], R.uniform(.2, .7))); d.rectangle([x, y, x + .05 * k, y + h], fill=rgb('8a969c')); d.rectangle([x, y, x + w, y + .08 * k], fill=rgb('6d7a80')); d.rectangle([x, y + h * .78, x + w, y + h * .78 + .04 * k], fill=rgb('57646a'))
def fins(d, e, x, y, w, h, i, j, on, k):         # white piers from ground to roof, blue glass between
    d.rectangle([x, y, x + w, y + h], fill=rgb('e2e4e2')); a, b = x + w * .30, x + w; glass(d, e, a, y, b, y + h * .66, on, '3c5a78', .25); d.rectangle([a, y + h * .66, b, y + h], fill=rgb('6f8296')); d.rectangle([x + w * .24, y, x + w * .30, y + h], fill=rgb('b9bdbd')); d.rectangle([a, y + h * .33, b, y + h * .33 + .05 * k], fill=rgb('c8ccd0'))
def junior(d, e, x, y, w, h, i, j, on, k):       # pale blue glass in bands
    v = R.uniform(.9, 1.1); d.rectangle([x, y, x + w, y + h], fill=rgb('6fb4d6', v)); d.rectangle([x, y + h * .62, x + w, y + h], fill=rgb('4f93bc', v)); on and e.rectangle([x, y, x + w, y + h * .6], fill=rgb(LIT[R.integers(5)], R.uniform(.2, .7))); d.rectangle([x, y, x + .05 * k, y + h], fill=rgb('bfe0ee')); d.rectangle([x, y + h * .60, x + w, y + h * .64], fill=rgb('d6ecf4'))
def redwhite(d, e, x, y, w, h, i, j, on, k):     # bands of glass between bands of red and of white by turns
    glass(d, e, x, y, x + w, y + h * .60, on, '46606a', .3); d.rectangle([x, y + h * .60, x + w, y + h], fill=rgb('c23a34' if j % 2 else 'e6e2da')); d.rectangle([x, y, x + .05 * k, y + h * .6], fill=rgb('c9d0d0')); d.rectangle([x, y + h * .28, x + w, y + h * .28 + .04 * k], fill=rgb('c9d0d0'))
def ktt(d, e, x, y, w, h, i, j, on, k):          # an old block of flats: a loggia to each room, no two alike after forty years
    wall = ['cfa95e', 'c79d55', 'd3b272', 'b99a66'][R.integers(4)]; d.rectangle([x, y, x + w, y + h], fill=rgb(wall)); d.rectangle([x, y + h * .93, x + w, y + h], fill=rgb('9c8a68')); d.rectangle([x, y, x + .12 * k, y + h], fill=rgb('b08f52')); a, b, t, u = x + .3 * k, x + w - .18 * k, y + .35 * k, y + h * .92; m = R.choice(4, p=[.3, .35, .2, .15])
    if m == 0: d.rectangle([a, t, b, u], fill=rgb('4a4236')); d.rectangle([a, u - .95 * k, b, u], fill=rgb(wall, .92)); d.rectangle([a + .5 * k, t + .15 * k, a + 1.3 * k, u - .95 * k], fill=rgb('6a4a34')); 
    elif m == 1:                                 # a cage standing out, with a sheet over it
        d.rectangle([a - .1 * k, t, b + .1 * k, u], fill=rgb('50483c')); c = ['8a9a90', '6a7a74', '9a9488', '4f6f8a'][R.integers(4)]; [d.line([(q, t), (q, u)], fill=rgb(c), width=max(1, int(.03 * k))) for q in np.arange(a - .1 * k, b + .1 * k, .14 * k)]; [d.line([(a - .1 * k, q), (b + .1 * k, q)], fill=rgb(c), width=max(1, int(.035 * k))) for q in np.arange(t, u, .5 * k)]; d.rectangle([a - .2 * k, t - .1 * k, b + .2 * k, t + .16 * k], fill=rgb(['8a4a3c', '4f7f8a', '7a8a84'][R.integers(3)])); [d.rectangle([q, u - R.uniform(.7, 1.1) * k, q + .35 * k, u - .1 * k], fill=rgb(['b8433a', 'd8d4c8', '3a5a8a', '6a8a4a', 'c8a83a'][R.integers(5)], .8)) for q in np.arange(a, b - .4 * k, .5 * k) if R.random() < .5]
    elif m == 2: c = ['a8b8b4', 'd6d2c4', '8aa8b8'][R.integers(3)]; d.rectangle([a, t, b, u], fill=rgb(c)); [glass(d, e, a + q * (b - a) / 3 + .06 * k, t + .1 * k, a + (q + 1) * (b - a) / 3 - .06 * k, t + 1.35 * k, on) for q in range(3)]
    else: d.rectangle([a, t, b, u], fill=rgb('5a5044')); d.rectangle([a, u - 1. * k, b, u], fill=rgb('8a8478')); [d.ellipse([q - .22 * k, u - 1.35 * k, q + .22 * k, u - .92 * k], fill=rgb(['4a6a2e', '5f7f38', '3f5a28'][R.integers(3)])) for q in np.arange(a + .25 * k, b, .42 * k)]
    if on and m != 2: e.rectangle([a, t, b, u - .95 * k], fill=rgb(LIT[R.integers(5)], R.uniform(.25, .8)))
def white(d, e, x, y, w, h, i, j, on, k):        # a white hotel or office: a window with a sill to each bay
    d.rectangle([x, y, x + w, y + h], fill=rgb('dcd9cf')); a, b, t, u = x + w * .20, x + w * .80, y + h * .18, y + h * .74; d.rectangle([a - .06 * k, t - .06 * k, b + .06 * k, u + .1 * k], fill=rgb('f0eee6')); glass(d, e, a, t, b, u, on, '33434a'); d.rectangle([(a + b) / 2 - .03 * k, t, (a + b) / 2 + .03 * k, u], fill=rgb('eceae2')); d.rectangle([x, y + h * .96, x + w, y + h], fill=rgb('bdb9ac'))
def brownstone(d, e, x, y, w, h, i, j, on, k):   # pink-brown granite, tall windows
    d.rectangle([x, y, x + w, y + h], fill=rgb('b78873')); a, b = x + w * .25, x + w * .75; glass(d, e, a, y + h * .12, b, y + h * .78, on, '3a4a50'); d.rectangle([a - .05 * k, y + h * .78, b + .05 * k, y + h * .84], fill=rgb('d8c0b0')); d.rectangle([x, y + h * .95, x + w, y + h], fill=rgb('9a6e5c'))
def concrete3(d, e, x, y, w, h, i, j, on, k):    # the long grey house with pale blue balconies
    d.rectangle([x, y, x + w, y + h], fill=rgb('8f938f')); glass(d, e, x + .1 * k, y + h * .14, x + w - .1 * k, y + h * .60, on, '4a4a42', .4); d.rectangle([x, y + h * .60, x + w, y + h * .95], fill=rgb('a8c4ce', R.uniform(.95, 1.05))); d.rectangle([x, y + h * .95, x + w, y + h], fill=rgb('6f7674')); d.rectangle([x, y, x + .22 * k, y + h * .6], fill=rgb('b9beba'))
def slot():                                      # the embassy's wall: pale slabs, a narrow slot in each
    S = 512; im = Image.new('RGB', (S * 2, S * 2), '#bdb9b0'); d = ImageDraw.Draw(im); n = 4; w = S * 2 / n
    for i in range(n): d.rectangle([i * w, 0, i * w + 8, S * 2], fill='#8f8b83'); d.rectangle([i * w + w * .44, S * .30, i * w + w * .56, S * 1.72], fill='#7d7a73'); d.rectangle([i * w + w * .44, S * .30, i * w + w * .47, S * 1.72], fill='#5f5c56')
    d.rectangle([0, 0, S * 2, 40], fill='#cfcbc2'); d.rectangle([0, 40, S * 2, 50], fill='#8f8b83'); a = np.asarray(im.resize((S, S), Image.LANCZOS), np.float32); f = fbm(S, S, 4, 5); save('slot', a * (.86 + .24 * f)[..., None] + grain(S, S, 5, 3)[..., None])
def bed():                                       # low plants in red and green, clipped level; 2 m
    S = 512; im = np.zeros((S, S, 3), np.uint8); im[:] = (40, 34, 30)
    for q in range(7000):
        x, y = R.integers(0, S, 2); c = np.array((128, 44, 62) if (np.sin(x / S * 6.283 + 1) + np.sin(y / S * 6.283) > .1) else (74, 104, 42)) * R.uniform(.55, 1.25); r = R.uniform(3, 7)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -9 < x + ox < S + 9 and -9 < y + oy < S + 9: cv2.ellipse(im, (int(x + ox), int(y + oy)), (int(r), int(r * .6)), R.uniform(0, 180), 0, 360, tuple(int(v) for v in np.clip(c, 0, 255)), -1, cv2.LINE_AA)
    save('bed', im.astype(np.float32), 80)
def hoard():                                     # corrugated sheet hoarding, green paint over dents; 1 m by 2.4
    S = 256; x = np.arange(S) / S * 8; v = .80 + .24 * np.sin(x * 2 * np.pi); f = fbm(S * 2, S, 3, 8); a = v[None, :, None] * hx('ffffff')[None, None] * (.80 + .30 * f)[..., None] * .92; save('hoard', a + grain(S * 2, S, 3, 3)[..., None])
if __name__ == '__main__':
    sheet('acad', 6, 6, 3.2, 3.35, acad); sheet('teal', 10, 6, 1.25, 3.35, teal); sheet('darkgl', 10, 6, 1.3, 3.5, dark); sheet('fins', 8, 5, 1.7, 3.5, fins, lit=.22); sheet('junior', 8, 4, 1.4, 3.4, junior, lit=.2); sheet('redwhite', 8, 4, 1.4, 3.4, redwhite, lit=.2); sheet('ktt', 8, 5, 3.5, 3.05, ktt, lit=.5); sheet('whiteb', 6, 5, 3., 3.3, white, lit=.4); sheet('brownst', 5, 5, 2.6, 3.4, brownstone, lit=.25); sheet('conc3', 6, 3, 3.6, 3.5, concrete3, lit=.2); slot(); bed(); hoard()
    N = ['acad', 'teal', 'darkgl', 'fins', 'junior', 'redwhite', 'ktt', 'whiteb', 'brownst', 'conc3', 'slot', 'bed']; q = [cv2.resize(cv2.imread(f'{T}{n}.webp'), (320, 320)) for n in N]; cv2.imwrite('/home/claude/nbn/shots/fac.jpg', np.vstack([np.hstack(q[:6]), np.hstack(q[6:])]))
