"""python3 pics_lake.py : what the lake's banks and buildings wear: paving of each time, lawn, beds, old plaster, tiles of clay, red lacquer. All drawn here"""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', 'kem-trang-tien', 'data', 'make')); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', 'nha-ba-ngoai', 'data', 'make')); from pics_kem import *
def wear(a, seed, mott=9, fine=6): S = a.shape[0]; return (a.astype(np.float32) + (cloud(S, S / 14, seed) * mott + cloud(S, 1.6, seed + 1) * fine)[..., None]).clip(0, 255).astype(np.uint8)
def paving(name, S, f, joint, seed, q=84, **k): s, c = surf(S, S, joint); f(c, S, np.random.default_rng(seed)); save(name, wear(arr(s), seed, **k), q)
def hexes(c, S, q, cols=('b98f80', 'c49a8a', 'ad8576', 'c2a292', 'b7988c')):
    """six-sided blocks, eight across"""
    n = 6; r = S / n / math.sqrt(3); w = S / n; h = 1.5 * r; m = int(round(S / h)); h = S / m
    C = {}
    for j in range(-1, m + 1):
        for i in range(-1, n + 1):
            key = (i % n, j % m); C.setdefault(key, cols[q.integers(len(cols))]); x, y = (i + .5 * (j % 2)) * w, j * h; c.new_path(); [c.line_to(x + math.sin(a) * r * .955, y + math.cos(a) * r * .955) for a in np.arange(6) * math.pi / 3]; c.close_path(); c.set_source_rgb(*hx(C[key])); c.fill()
def zig(c, S, q, cols=('b4695a', 'bd7564', 'a85f50', 'c08270', 'b07868')):
    """the block with a wavering edge that locks into its neighbours, red"""
    n, m = 8, 16; a, b = S / n, S / m
    for j in range(-1, m + 1):
        for i in range(-1, n + 1):
            x, y = (i + .5 * (j % 2)) * a, j * b; e = b * .16; c.new_path(); [c.line_to(x + u * a, y + v * b + w * e) for u, v, w in ((.02, .04, 0), (.25, .04, 1), (.5, .04, 0), (.75, .04, -1), (.98, .04, 0), (.98, .96, 0), (.75, .96, -1), (.5, .96, 0), (.25, .96, 1), (.02, .96, 0))]; c.close_path(); c.set_source_rgb(*hx(cols[((i % n) * 7 + (j % m) * 5) % len(cols)])); c.fill()
def slabs(c, S, q, cols, n=4, m=6):
    for j in range(m):
        for i in range(-1, n + 1): x = (i + (.5 if j % 2 else 0)) * S / n; c.rectangle(x + 2, j * S / m + 2, S / n - 4, S / m - 4); c.set_source_rgb(*hx(cols[((i % n) * 3 + j * 5) % len(cols)])); c.fill()
def fans(c, S, q):
    """grey blocks laid in fans, as before Hàng Khay about 2012"""
    c.set_source_rgb(*hx('9d9e98')); c.paint(); n = 2; R = S / n / 2
    for j in range(6, -3, -1):
        for i in range(-1, n + 2):
            x, y = (i + .5 * (j % 2)) * 2 * R, j * R / 1.0; c.arc(x, y, R, 0, 7); c.set_source_rgb(*hx('8f908b')); c.fill()
            for k in range(1, 6):
                r = R * k / 5.4; c.arc(x, y, r, 0, 7); c.set_source_rgb(*hx('6f706c')); c.set_line_width(3); c.stroke(); m = 5 + 4 * k
                for a in np.arange(m) / m * 6.283 + k * .3: c.move_to(x + math.cos(a) * R * (k - 1) / 5.4, y + math.sin(a) * R * (k - 1) / 5.4); c.line_to(x + math.cos(a) * r, y + math.sin(a) * r); c.stroke()
def lawn_(c, S, q):
    c.set_source_rgb(*hx('55733a')); c.paint()
    for _ in range(15000): x, y, a = q.random() * S, q.random() * S, q.normal(0, .6); l = q.uniform(5, 15); c.set_source_rgba(*hx(['6d8c45', '486331', '7c9a50', '3f5a2c', '8a9a56'][q.integers(5)]), .75); c.set_line_width(q.uniform(1, 2.4)); [(c.move_to(x + d, y + e), c.line_to(x + d + math.sin(a) * l, y + e - math.cos(a) * l), c.stroke()) for d in (0, -S if x > S - 16 else 0) for e in (0, S if y < 16 else 0)]
def bed_(c, S, q, cols=('d8322e', 'e8486a', 'f0b83a', 'f2ede0', 'c22a5a')):
    c.set_source_rgb(*hx('3f5a2c')); c.paint()
    for i in range(5200):
        x, y = q.random() * S, q.random() * S; b = int((x + y * .25) / S * 5) % 5
        if q.random() < .5: c.set_source_rgb(*hx(['4f6f34', '5f8040', '36502a'][q.integers(3)])); r = q.uniform(4, 9)
        else: c.set_source_rgb(*hx(cols[b])); r = q.uniform(4, 8)
        [(c.arc(x + d, y + e, r, 0, 7), c.fill()) for d in (-S, 0, S) for e in (-S, 0, S) if -9 < x + d < S + 9 and -9 < y + e < S + 9]
def ngoi(c, S, q, cols=('8a5f4e', '7d5545', '96695a', '6f4c40', '85685a', '74695a')):
    """a roof of small flat tiles with turned-up tips, row over row, as on the lake's temples: seen down the slope from above, the ridge at the top"""
    n, m = 10, 12; a, b = S / n, S / m; c.set_source_rgb(*hx('3a2822')); c.paint(); C = [[cols[q.integers(len(cols))] for _ in range(n)] for _ in range(m)]
    for j in range(m, -2, -1):
        for i in range(-1, n + 1):
            x, y = (i + .5 * (j % 2)) * a, j * b; k = C[j % m][i % n]; c.move_to(x + a * .04, y - b * .4); c.line_to(x + a * .04, y + b * .72); c.curve_to(x + a * .1, y + b * 1.02, x + a * .36, y + b * 1.05, x + a * .5, y + b * 1.2); c.curve_to(x + a * .64, y + b * 1.05, x + a * .9, y + b * 1.02, x + a * .96, y + b * .72); c.line_to(x + a * .96, y - b * .4); c.close_path()
            g = cairo.LinearGradient(0, y, 0, y + b * 1.2); r_ = hx(k); g.add_color_stop_rgb(0, *[v * .62 for v in r_]); g.add_color_stop_rgb(.45, *[v * .92 for v in r_]); g.add_color_stop_rgb(1, *[min(1, v * 1.12) for v in r_]); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.1, .06, .05, .55); c.set_line_width(1.6); c.stroke()
if __name__ == '__main__':
    paving('g_hex', 1024, hexes, '8a756b', 3); paving('g_zig', 1024, zig, '7a5046', 4); paving('g_blue', 1024, lambda c, S, q: slabs(c, S, q, ('6d767a', '757e81', '656e73', '7c8486')), '565c5e', 5); paving('g_flag', 1024, lambda c, S, q: slabs(c, S, q, ('8f8a7e', '99948a', '857f74', 'a09a8e'), 3, 5), '5f5b52', 6, mott=12)
    paving('g_fan', 1024, fans, '9d9e98', 7); paving('g_lawn', 768, lawn_, '55733a', 8, mott=10, fine=2); paving('g_bed', 768, bed_, '3f5a2c', 9, mott=5, fine=2); paving('g_kerb', 256, lambda c, S, q: slabs(c, S, q, ('b9b4a6', 'b2ada0'), 1, 1), '8f8a7e', 10); paving('m_ngoi', 512, ngoi, '6a483c', 11, mott=9, fine=5)
    S = 1024; a = np.full((S, S, 3), (150, 168, 176), np.float32); st = np.zeros((S, S), np.float32); q = np.random.default_rng(12)                                          # old plaster by the water: grey-cream, black where the rain runs
    for _ in range(120): x = q.integers(0, S); L_ = q.integers(120, 700); y = q.integers(0, S); st[np.arange(y, y + L_) % S, x] += q.uniform(.4, 1.2)
    st = soft(cv2.GaussianBlur(np.pad(st, 24, mode='wrap'), (0, 0), 3.5)[24:-24, 24:-24], 2) * 9; a -= (np.clip(st, 0, 1.1) * 78)[..., None]; a += (cloud(S, 46, 5) * 15 + cloud(S, 9, 6) * 8 + cloud(S, 1.4, 7) * 6)[..., None]; save('m_old', a.clip(24, 235).astype(np.uint8), 84); print('drawn')
