"""python3 pics_temple.py : characters, reliefs and pierced stone for the temple on its island, the pen tower and the gates before the bridge. All drawn here; the words are those cut there in 1865"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_lake import *
F = 'Noto Serif CJK TC'
def han(c, t, x, y, size, col, bold=True, sx=1.):
    """one character about the point (x, y)"""
    c.select_font_face(F, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); e = c.text_extents(t); c.save(); c.translate(x, y); c.scale(sx, 1); c.move_to(-e[2] / 2 - e[0], -e[3] / 2 - e[1]); c.set_source_rgb(*hx(col)); c.show_text(t); c.restore()
def aged(s, seed, k=26, grime=.5):
    a = arr(s).astype(np.float32); h, w = a.shape[:2]; n = max(h, w); m = cloud(n, n / 9, seed)[:h, :w] * k * .5 + cloud(n, 1.7, seed + 1)[:h, :w] * k * .3; a += m[..., None]; y = np.linspace(0, 1, h)[:, None]; a *= (1 - grime * .45 * (np.clip(1 - y * 6, 0, 1) + np.clip(y * 7 - 6, 0, 1)))[..., None]; return a.clip(0, 255).astype(np.uint8)
def board(name, w, h, bg, seed, draw, q=84, **k): s, c = surf(w, h, bg); draw(c); save(name, aged(s, seed, **k), q)
def framed(c, w, h, d, col, lw=5):
    c.rectangle(d, d, w - 2 * d, h - 2 * d); c.set_source_rgb(*hx(col)); c.set_line_width(lw); c.stroke()
def couplet(name, t, w=96, h=960, bg='e6e3da', col='1d1c1a', seed=1):
    def f(c): framed(c, w, h, 6, '8d8b84', 4); n = len(t); [han(c, k, w / 2, h * (i + .5) / n * .97 + h * .015, w * .74, col) for i, k in enumerate(t)]
    board(name, w, h, bg, seed, f, k=16, grime=.6)
def beast(name, kind, seed):
    """a relief in coloured shards, worn: a tiger among bamboo, a dragon in the clouds"""
    S = 384; tiger = kind == 'tiger'; s, c = surf(S, S, '5b8f9c' if tiger else '4a7f96'); q = np.random.default_rng(seed); ink = '2b221a'
    for i in range(34): x, y, r = q.uniform(20, S - 20), q.uniform(10, S * .8), q.uniform(10, 26); c.arc(x, y, r, 3.4, 6.1); c.set_source_rgba(*hx(['c9d6cc', '9ab8b8', '3b6a78'][q.integers(3)]), .8); c.set_line_width(4); c.stroke()
    def stroke(P, lw, col):
        c.move_to(*P[0]); n = len(P)
        for i in range(n - 1): a, b, d, e = np.array(P[max(i - 1, 0)], float), np.array(P[i], float), np.array(P[i + 1], float), np.array(P[min(i + 2, n - 1)], float); c.curve_to(*(b + (d - a) / 6), *(d - (e - b) / 6), *d)
        c.set_line_cap(1); c.set_line_join(1); c.set_line_width(lw); c.set_source_rgb(*hx(col)); c.stroke()
    if tiger:
        for x in (46, 338): stroke([(x, 384), (x + 6, 200), (x - 4, 20)], 12, '4f7040'); [stroke([(x, y), (x + d * 46, y + 20)], 9, '6d8f4c') for y, d in ((70, 1 if x < 200 else -1), (150, 1 if x < 200 else -1), (230, 1 if x < 200 else -1))]
        c.rectangle(0, 330, S, 60); c.set_source_rgb(*hx('6f7a50')); c.fill()
        for col, g in ((ink, 12), ('cf8f3a', 0)):
            [stroke(P, w + g, col) for P, w in (([(108, 230), (84, 170), (110, 120), (92, 84)], 20), ([(118, 332), (112, 270)], 34), ([(158, 336), (166, 270)], 30), ([(232, 336), (232, 270)], 34), ([(272, 332), (262, 262)], 32), ([(122, 238), (190, 226), (252, 232)], 78), ([(262, 210), (288, 160)], 62))]; c.arc(292, 142, 38 + g / 2, 0, 7); c.set_source_rgb(*hx(col)); c.fill(); [(c.arc(292 + d, 112, 11 + g / 2, 0, 7), c.fill()) for d in (-26, 26)]
        for x in range(104, 270, 17): stroke([(x, 200 - (x > 230) * 10), (x + 7, 226), (x - 3, 250)], 7, ink)
        [stroke([(292 + d, 118), (292 + d * .6, 130)], 5, ink) for d in (-14, 0, 14)]; [stroke([(278 + 28 * d, 142), (282 + 22 * d, 146)], 7, ink) for d in (0, 1)]; stroke([(278, 164), (292, 158), (306, 164)], 5, ink); stroke([(286, 172), (298, 172)], 6, '9a3a28')
    else:
        P = [(40, 96), (92, 62), (140, 108), (104, 172), (150, 238), (236, 226), (268, 160), (236, 110), (276, 74)]
        stroke(P, 58, ink); stroke(P, 46, '7fae86'); stroke([(x + 5, y + 6) for x, y in P], 18, 'b9cfa0')
        for k in np.linspace(.2, len(P) - 1.3, 46): i = int(k); a, b = np.array(P[i], float), np.array(P[i + 1], float); x, y = a + (b - a) * (k - i); c.arc(x, y, 8, .2, 2.9); c.set_source_rgb(*hx('3f6e54')); c.set_line_width(3); c.stroke()
        [stroke(Q, 9, ink) for Q in ([(150, 238), (140, 290), (172, 306)], [(236, 226), (262, 276), (236, 300)], [(104, 172), (60, 190), (52, 220)])]; c.arc(292, 70, 34, 0, 7); c.set_source_rgb(*hx(ink)); c.fill(); c.arc(292, 70, 28, 0, 7); c.set_source_rgb(*hx('8fb890')); c.fill(); [stroke([(284 + d, 44), (276 + 3 * d, 14)], 7, 'd9c48a') for d in (0, 16)]; stroke([(312, 82), (344, 74)], 14, '8fb890'); stroke([(314, 92), (340, 98)], 8, '9a3a28'); stroke([(296, 62), (302, 62)], 7, ink); [stroke([(330, 76), (352, 50 + d), (366, 58 + d)], 3, 'd9c48a') for d in (0, 30)]
    framed(c, S, S, 8, 'c4bfae', 14); save(name, aged(s, seed, k=30, grime=.7), 84)
if __name__ == '__main__':
    for n, t, sd in (('c_phuc', '福', 21), ('c_loc', '祿', 22)): board(n, 448, 512, 'e8e4da', sd, lambda c, t=t: (framed(c, 448, 512, 14, 'a9a69c', 8), han(c, t, 224, 262, 380, 'c3271f', sx=.96)), k=18, grime=.55)
    couplet('c_doi1', '臨水登山一路漸入佳境', seed=23); couplet('c_doi2', '尋源訪古此中無限風光', seed=24); couplet('c_doi3', '夜月或過仙是鶴', h=720, seed=25); couplet('c_doi4', '濠梁信樂子非魚', h=720, seed=26)
    board('c_thehuc', 1024, 200, 'b3201a', 27, lambda c: (framed(c, 1024, 200, 10, '8a1612', 10), [han(c, t, 1024 * (.2 + .3 * i), 100, 150, 'e2b23c') for i, t in enumerate('橋旭棲')]), k=8, grime=.25)
    board('c_ta', 160, 420, '8f8d85', 28, lambda c: [han(c, t, 80, 70 + 140 * i, 118, '8f2a1e') for i, t in enumerate('寫青天')], k=30, grime=.6)
    board('c_nghien', 512, 200, 'dedace', 29, lambda c: (framed(c, 512, 200, 10, '9a978c', 7), [han(c, t, 512 * (.17 + .22 * i), 100, 96, '1f1d1a') for i, t in enumerate('臺硯')], [han(c, t, 512 * (.62 + .2 * i), 100, 60, '3a3733', False) for i, t in enumerate('方圓')]), k=18)
    board('c_dacnguyet', 512, 150, '2a2620', 30, lambda c: (framed(c, 512, 150, 8, 'a88a3e', 8), [han(c, t, 512 * (.2 + .3 * i), 76, 104, 'd9b24a') for i, t in enumerate('樓月得')]), k=8, grime=.2)
    beast('c_tiger', 'tiger', 31); beast('c_dragon', 'dragon', 32)
    s, c = surf(512, 512, '5a2018')
    for i in range(4): x = i * 128; c.rectangle(x + 5, 6, 118, 500); c.set_source_rgb(*hx('6e281c')); c.fill(); [(c.rectangle(x + 18, y0, 92, y1 - y0), c.set_source_rgb(*hx(k)), c.fill()) for y0, y1, k in ((22, 70, '4c1a13'), (84, 320, '1f1410'), (336, 384, '4c1a13'), (398, 492, '5a2017'))]; [(c.rectangle(x + 18 + 23 * k - 3, 84, 6, 236), c.set_source_rgb(*hx('7a2e20')), c.fill()) for k in range(1, 4)]; [(c.rectangle(x + 18, 84 + 29.5 * k - 3, 92, 6), c.fill()) for k in range(1, 8)]
    save('c_doors', aged(s, 36, k=12, grime=.4), 84)
    S = 256; a = np.zeros((S, S, 4), np.uint8); s, c = surf(S, S); c.set_source_rgb(*hx('b4b5af')); c.paint(); a = aged(s, 33, k=16, grime=.3); al = np.full((S, S), 255, np.uint8); [cv2.rectangle(al, (x, 66), (x + 34, 196), 0, -1) for x in (26, 82, 138, 194)]; save('m_pierce', np.dstack([a, al]), 88)                      # a stone slab with four slots
    s, c = surf(512, 512, '9a8f82'); q = np.random.default_rng(34)
    for j in range(16):
        for i in range(-1, 5): x = (i + .5 * (j % 2)) * 128; c.rectangle(x + 2, j * 32 + 2, 124, 28); c.set_source_rgb(*hx(['8f4a38', 'a0563f', '7d4030', '96604a', '874234'][q.integers(5)])); c.fill()
    save('m_brick', wear(arr(s), 35, mott=14, fine=8), 84); print('drawn')
