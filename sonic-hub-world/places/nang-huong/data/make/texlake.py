"""the landscape over the sofa from 2017, painted anew after the like of it: a lake between green hills, a peak behind, a peach tree in blossom before it"""
from tex import *
def strokes(im, n, L, w, seed, ang, jit=.05, mask=None):
    """short touches of the brush, each in the colour that lies under it"""
    H, W = im.shape[:2]; rs = np.random.default_rng(seed); o = im.copy(); X, Y = rs.integers(0, W, n), rs.integers(0, H, n)
    for x, y in zip(X, Y):
        if mask is not None and mask[y, x] < .5: continue
        a = ang(x / W, y / H) + rs.normal(0, .22); l = L * rs.uniform(.5, 1.2); c = im[y, x] * (1 + rs.normal(0, jit)) + rs.normal(0, 255 * jit * .35, 3); d = np.array([math.cos(a), math.sin(a)]) * l / 2; cv2.line(o, (int(x - d[0]), int(y - d[1])), (int(x + d[0]), int(y + d[1])), tuple(float(v) for v in np.clip(c, 0, 255)), max(1, int(w * rs.uniform(.6, 1.3))), cv2.LINE_AA)
    return o
def lake(W=1024, H=580):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W, y / H; F = lambda a, b, s, o=5: fbm(H, W, a, b, s, o, .55); C = lambda c: np.array(hexc(c), np.float32); on = lambda im, m, c: im * (1 - m[..., None]) + c * m[..., None]; soft = lambda d, e: np.clip(d / e + .5, 0, 1)
    # the sky: blue, long torn clouds drawn up to the left
    s = v * 1.0 + .30 * (u - .5); c1 = F(4, 3, 1); wv = np.sin((s * 7.5 + c1 * 3.2 + u * 1.3) * 2.2) * .5 + .5; cl = np.clip(wv * 1.25 - .42 + (v - .14) * 1.6 + (c1 - .5) * .7, 0, 1); im = mix(C('4c8fb4'), C('86bccf'), np.clip(v * 2.4, 0, 1)); im = on(im, cl * .92, mix(C('dfe6e2'), C('f3ecd9'), F(6, 8, 2)))
    line = lambda pts: np.interp(u, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)
    # far ranges, the peak, the wooded hill on the right
    h = line([(0, .36), (.10, .33), (.22, .39), (.34, .37), (.46, .42), (.60, .40), (1, .38)]) + (F(3, 14, 3) - .5) * .05; im = on(im, soft(v - h, .02), mix(C('7f9aa6'), C('a9bcc0'), np.clip((v - h) * 7, 0, 1)))
    h = line([(.0, .30), (.06, .36), (.14, .44), (.25, .47), (.33, .40), (.40, .39), (.46, .45), (.52, .50), (1, .52)]) + (F(6, 22, 4) - .5) * .045; g = F(26, 40, 5); im = on(im, soft(v - h, .012), mix(C('3e6a45'), C('86a63c'), np.clip(g * 1.7 - .45 + (.46 - v) * 2, 0, 1)))
    h = line([(.44, .60), (.50, .47), (.53, .30), (.555, .19), (.585, .165), (.62, .20), (.655, .28), (.70, .275), (.75, .38), (.82, .45), (1, .46)]) + (F(5, 40, 6) - .5) * .06; g = F(9, 60, 7); q = np.clip((u - .565) * 7 + (g - .5) * 2.2, 0, 1); m = soft(v - h, .010) * (u > .42); im = on(im, m, mix(mix(C('2c4638'), C('5f7d45'), g), mix(C('5d7a48'), C('a9b45a'), g), q)); im = on(im, m * np.clip((v - .44) * 9, 0, 1) * .55, C('8fa9a4'))
    h = line([(.60, .62), (.66, .50), (.74, .45), (.84, .40), (.92, .33), (1.0, .27)]) + (F(8, 30, 8) - .5) * .05; g = F(30, 34, 9); lit = np.clip(g * 1.9 - .55 + (u - .72) * .8 - (v - .48) * 2.2, 0, 1); m = soft(v - h, .010) * (u > .56); im = on(im, m, mix(C('2f5a2e'), C('a3b83e'), lit)); r = np.clip((F(5, 60, 10) - .46) * 6, 0, 1) * soft(.10 - np.abs(v - h - .055), .05); im = on(im, m * r * .6, C('6a7376'))
    # the lake, light where the sky lies in it, green by the banks
    b0 = line([(0, .66), (.20, .63), (.30, .565), (.42, .545), (.58, .555), (.68, .60), (.80, .66), (.92, .735), (1, .77)]); m = soft(v - b0, .008); sh = np.clip(1 - np.abs(u - .50 + (v - .55) * .10) * 3.4, 0, 1) * np.clip(1 - (v - .55) * 1.9, 0, 1); rp = F(120, 10, 11, 3); wa = mix(C('2f7f96'), C('5fb0c0'), np.clip(rp * 1.5 - .25, 0, 1)); wa = on(wa, sh * (.55 + .45 * rp), C('e4eadb')); bank = np.clip(1 - (v - b0) * 9, 0, 1) * np.clip((u - .60) * 5, 0, 1); wa = on(wa, bank * .75, C('2b5a3a')); im = on(im, m, wa)
    # terraces on the left, one above the other
    h = line([(0, .42), (.07, .46), (.16, .52), (.25, .60), (.34, .70), (.42, .84), (.47, 1.0), (1, 1.2)]) + (F(5, 12, 12) - .5) * .03; m = soft(v - h, .010); t = (v * 1.05 + .16 * np.sin(u * 7 + 1.1) * u + .05 * (F(3, 5, 13) - .5)) * 15; k = t % 1; g = F(40, 60, 14); te = mix(C('5f8a2c'), C('cfd04a'), np.clip(k * 1.5 - .2 + (g - .5) * .5, 0, 1)); te = on(te, np.clip(1 - k / .20, 0, 1), C('33552a')); im = on(im, m, te); d = np.clip((v - .80) * 4.5, 0, 1) * m; im = on(im, d * .8, mix(C('1d2f22'), C('4c5a2a'), F(24, 40, 15)))
    im = np.clip(im, 0, 255).astype(np.float32); a = lambda p, q: (-.32 + .5 * math.sin(p * 5) if q < .38 else (0. if (.55 < q and p > .3 + (q - .55) * .9) else (-.6 if p > .55 else .5)))
    for i, (n, L, w) in enumerate(((6500, 24, 6), (15000, 13, 3.4), (24000, 8, 2))): im = strokes(im, n, L, w, 20 + i, a, .045)
    # the peach tree: dark boughs, then the flowers
    rs = np.random.default_rng(31); P = []
    def bough(p, a, l, w, k):
        p = np.array(p, float); tone = rs.uniform(.8, 1.25)
        for i in range(int(l / 6)):
            q = p + 6 * np.array([math.cos(a), math.sin(a)]); cv2.line(im, tuple(int(c) for c in p), tuple(int(c) for c in q), tuple(float(c) for c in C('46321f') * tone), max(1, int(w * (1 - i * 6 / l * .6))), cv2.LINE_AA); w > 4 and cv2.line(im, (int(p[0]), int(p[1] - w * .22)), (int(q[0]), int(q[1] - w * .22)), tuple(float(c) for c in C('94754c')), max(1, int(w * .18)), cv2.LINE_AA); p = q; a += rs.normal(0, .16); P.append((*p, k))
            if k < 3 and rs.random() < .105: bough(p, a + rs.choice((-1, 1)) * rs.uniform(.4, .95), l * rs.uniform(.35, .6), max(1, w * .6), k + 1)
    bough((-10, H * .84), .10, 470, 13, 0); bough((W * .26, H * .88), -.62, 300, 9, 1); bough((W * .30, H * .93), -.10, 330, 8, 1); bough((W * .04, H * .82), -.85, 210, 7, 1)
    pk = [C(c) for c in ('f0a9b4', 'e88a9e', 'f7ccd0', 'd9607e', 'fbe6e2')]
    for x_, y_, k in P:
        for _ in range((0, 1, 1, 2)[k]):
            if rs.random() < (.0, .16, .50, .62)[k]: q = (int(x_ + rs.normal(0, 7)), int(y_ + rs.normal(0, 7))); r = rs.uniform(1.5, 4.6); c = pk[rs.integers(5)]; [cv2.circle(im, (int(q[0] + r * .8 * math.cos(b)), int(q[1] + r * .8 * math.sin(b))), max(1, int(r * .62)), tuple(float(v_) for v_ in np.clip(c * rs.uniform(.9, 1.08), 0, 255)), -1, cv2.LINE_AA) for b in np.arange(5) * 1.257 + rs.uniform(0, 1)]; r > 3.4 and cv2.circle(im, q, 1, tuple(float(v_) for v_ in C('b23a52')), -1, cv2.LINE_AA)
    # reeds and small white flowers at the lake's edge
    for _ in range(64):
        x_ = rs.normal(.72, .09) * W; a_ = -1.57 + rs.normal(0, .22); l = rs.uniform(40, 130); p = np.array([x_, H + 4.]); q = p + l * np.array([math.cos(a_), math.sin(a_)]); cv2.line(im, tuple(int(c) for c in p), tuple(int(c) for c in q), tuple(float(c) for c in mix(C('3f5a2c'), C('93a24a'), np.float32(rs.random()))), 1 + int(rs.random() < .3), cv2.LINE_AA)
        if rs.random() < .6: cv2.circle(im, tuple(int(c) for c in q), int(rs.uniform(2, 4.4)), tuple(float(c) for c in C('eef0dc')), -1, cv2.LINE_AA)
    save('lakepic', np.clip(im * (.965 + .07 * noise(H, W, 260, 190, 40)[..., None]), 0, 255), 90)
if __name__ == '__main__': lake()
