# the floors of the galleries, drawn after the straight-on picture of them (3110:1, 52, 130, 172, 199): one repeat = 2 × 2 tiles of 20 cm
from tex import *
S = 1024
def canvas(bg): a = np.zeros((S, S, 3), np.uint8); a[:] = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]; return a
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
def wrap(f):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1): f(dx, dy)
def poly(a, P, c): cv2.fillPoly(a, [np.round(np.array(P) * S * 16).astype(np.int32)], c, cv2.LINE_AA, 4)
def leafp(cx, cy, ang, L, w, n=24): t = np.linspace(0, 2 * np.pi, n, endpoint=False); x = np.cos(t) * L / 2; y = np.sin(t) * w / 2 * (1 - .18 * np.abs(np.cos(t))); c, s = np.cos(ang), np.sin(ang); return [(cx + x_ * c - y_ * s, cy + x_ * s + y_ * c) for x_, y_ in zip(x, y)]
def star(cx, cy, r0, r1, n=8, rot=0): return [(cx + r * np.cos(a), cy + r * np.sin(a)) for i in range(2 * n) for r, a in [((r1 if i % 2 else r0), rot + np.pi * i / n)]]
def bar(cx, cy, ang, L, w): c, s = np.cos(ang), np.sin(ang); return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-L, -w), (L, -w), (L, w), (-L, w))]
def aged(name, a, seed, dirt='#5a4d42', k=.5, joint='#3f342e', dust=None):
    im = a.astype(np.float32); im = im if dust is None else mix(im, hexc(dust[0]), np.full((S, S), dust[1], np.float32)); d = np.zeros((S, S), np.float32)
    for q in (0, S // 2): d[max(0, q - 2):q + 3] = 1; d[:, max(0, q - 2):q + 3] = 1
    d[-2:] = 1; d[:, -2:] = 1; im = mix(im, hexc(joint), cv2.GaussianBlur(d, (0, 0), 1.) * .75); f = fbm(S, S, 5, 5, seed, 5); g = fbm(S, S, 40, 40, seed + 5, 3); im = mix(im, hexc(dirt), np.clip((f - .42) * 1.7, 0, 1) * k); im = im * (.88 + .22 * g[..., None]); save(name, cv2.resize(im, (768, 768), interpolation=cv2.INTER_AREA), 84)
def red():
    a = canvas('#83544a'); cr, dk = hx('#bfb196'), hx('#5f3932')
    def f(dx, dy):
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): poly(a, leafp(dx + .262 * sx, dy + .262 * sy, np.arctan2(sy, sx), .33, .185), dk)
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): poly(a, leafp(dx + .262 * sx, dy + .262 * sy, np.arctan2(sy, sx), .29, .15), cr)
        for cx, cy in ((.5, 0), (0, .5)):
            for q in (np.pi / 4, -np.pi / 4): poly(a, bar(dx + cx, dy + cy, q, .165, .019), cr)
        poly(a, star(dx, dy, .245, .205, 8, np.pi / 8), dk); poly(a, star(dx, dy, .232, .19, 8, np.pi / 8), cr); poly(a, star(dx, dy, .125, .038, 8, 0), hx('#6f2f2a')); poly(a, star(dx, dy, .03, .03, 8, 0), cr); poly(a, bar(dx + .5, dy + .5, 0, .046, .046), dk); poly(a, bar(dx + .5, dy + .5, 0, .036, .036), cr)
    wrap(f); aged('gtile5', a, 3, '#857a6e', .95, dust=('#958a7e', .26))
def green():
    a = canvas('#7f957a'); cr, br = hx('#cdb58a'), hx('#7a3f34')
    def f(dx, dy):
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): poly(a, leafp(dx + .262 * sx, dy + .262 * sy, np.arctan2(sy, sx), .37, .235), br)
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): poly(a, leafp(dx + .262 * sx, dy + .262 * sy, np.arctan2(sy, sx), .345, .205), cr)
        for cx, cy in ((.5, 0), (0, .5)):
            for q in (np.pi / 4, -np.pi / 4): poly(a, bar(dx + cx, dy + cy, q, .13, .016), hx('#a9ad8c'))
        poly(a, star(dx, dy, .262, .175, 8, 0), br); poly(a, star(dx, dy, .243, .16, 8, 0), cr)
        for i in range(8): q = i * np.pi / 4; poly(a, bar(dx + .07 * np.cos(q), dy + .07 * np.sin(q), q, .06, .009), br)
        for i in range(4): q = i * np.pi / 2; cv2.ellipse(a, (int((dx + .5) * S), int((dy + .5) * S)), (int(.20 * S), int(.20 * S)), 0, 90 * i + 10, 90 * i + 80, br, 7, cv2.LINE_AA)
    wrap(f); aged('gtile3', a, 13, '#7a7264', .75, dust=('#958f82', .2))
def scroll():
    a = canvas('#8c5653'); cr = hx('#d0c2a2')
    def f(dx, dy):
        for q in range(4):
            c = np.array([dx + .5, dy + .5]); r = np.array([[np.cos(q * np.pi / 2), -np.sin(q * np.pi / 2)], [np.sin(q * np.pi / 2), np.cos(q * np.pi / 2)]]); P = lambda x, y: tuple(c + r @ np.array([x, y]))
            for k_ in range(26): t = k_ / 25; th = t * 4.2; rr = .20 * (1 - t * .72); x, y = .24 + rr * np.cos(th - 1.2), .20 + rr * np.sin(th - 1.2); w = .026 * (1 - .45 * t); u, v = P(x, y); cv2.circle(a, (int(u * S), int(v * S)), int(w * S), cr, -1, cv2.LINE_AA)
            for x, y, an, L, w in ((.12, .02, .3, .20, .085), (.36, .08, -1., .16, .07), (.40, .36, .8, .17, .08), (.08, .34, 1.6, .18, .075), (.22, .20, .8, .10, .06)): u, v = P(x, y); poly(a, leafp(u, v, an + q * np.pi / 2, L, w), cr)
        poly(a, star(dx + .5, dy + .5, .09, .05, 6), cr); poly(a, star(dx, dy, .10, .055, 6), cr)
    wrap(f); aged('gtileC', a, 23, '#6f635b', .6, dust=('#958a7e', .14))
red(); green(); scroll()
