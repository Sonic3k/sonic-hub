"""python3 pics_things.py : what is painted or written on the things along the lake (furniture.py, events.py): iron hoops, banners, sample photographs, a bed of flowers, the glaze of a jar. All drawn here"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_square import *
Y, R = 'ffe45c', 'c4161c'
def hoops():
    s, c = surf(512, 200); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.set_source_rgb(*hx('eef0ea')); c.set_line_width(13); c.set_line_cap(1)
    for i in range(-1, 3): x = i * 256; [(c.move_to(x + d, 200), c.line_to(x + d, 100), c.curve_to(x + d, -30, x + d + 300, -30, x + d + 300, 100), c.line_to(x + d + 300, 200), c.stroke()) for d in (0,)]
    c.set_line_width(8); c.move_to(0, 128); c.line_to(512, 128); c.stroke(); save('t_hoop', arr(s, True), 88)
WORDS = [(R, 'CHÀO NĂM MỚI 2010 · PHỐ HOA HÀ NỘI', Y), (R, '1000 NĂM THĂNG LONG – HÀ NỘI', Y), (R, 'MỪNG ĐẤT NƯỚC · MỪNG ĐẢNG · MỪNG XUÂN', Y), ('1c4fa0', 'TUYẾN PHỐ ĐI BỘ · WALKING STREET', 'ffffff'), ('f4f4ee', 'CHỤP ẢNH LẤY NGAY', '1c4fa0'), ('1c4fa0', 'XE BUÝT · BỜ HỒ', 'ffffff'), ('1f7a4a', 'XE ĐIỆN DU LỊCH', 'ffffff'), ('f4efe2', 'KÝ HOẠ CHÂN DUNG', '6e1420')]
def words():
    s, c = surf(1024, 1024); h = 1024 / len(WORDS)
    for i, (bg, t, ink) in enumerate(WORDS): rect(c, 0, i * h, 1024, h, bg); text(c, t, 512, i * h + h * .68, h * .56, ink, fit=960, sx=1.0)
    save('t_words', arr(s), 90)
def cube():
    s, c = surf(256, 256); rect(c, 0, 0, 256, 256, 'b9b5a8'); q = np.random.default_rng(3); [rect(c, q.uniform(0, 256), q.uniform(0, 256), q.uniform(2, 26), q.uniform(1, 5), ('a8a498', 'c6c2b6', '9c988c')[i % 3], .5) for i in range(160)]
    text(c, 'BH', 128, 98, 62, '2a2a28'); rect(c, 78, 112, 100, 5, '2a2a28'); text(c, 'MN–11', 128, 182, 58, '2a2a28', fit=220); save('t_cube', arr(s), 88)
def emblem():
    s, c = surf(256, 256); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.set_source_rgb(*hx('dfe4e8')); c.set_line_width(9); c.arc(128, 128, 118, 0, 7); c.stroke(); c.set_line_width(7)
    L = lambda *p: (c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]], c.stroke()); L((52, 212), (52, 150), (204, 150), (204, 212)); L((40, 150), (216, 150)); L((62, 150), (70, 110), (186, 110), (194, 150)); L((44, 112), (212, 112)); L((44, 112), (70, 92), (186, 92), (212, 112)); L((74, 92), (74, 70), (182, 70), (182, 92)); L((60, 70), (196, 70)); L((60, 70), (92, 48), (164, 48), (196, 70)); c.arc(128, 131, 15, 0, 7); c.stroke(); save('t_emblem', arr(s, True), 88)
def photos():
    s, c = surf(512, 512); rect(c, 0, 0, 512, 512, 'f2efe4'); q = np.random.default_rng(8)
    for j in range(5):
        for i in range(4):
            x, y = 14 + i * 124, 14 + j * 99; rect(c, x, y, 112, 88, 'ffffff'); X, Y_, W_, H = x + 4, y + 4, 104, 80; k = (i + j * 3) % 4; rect(c, X, Y_, W_, H * .5, ('9fc4dc', 'c8d8dc', 'e0c8a0', 'a8c8b8')[k]); rect(c, X, Y_ + H * .42, W_, H * .16, '3f6a42'); rect(c, X, Y_ + H * .56, W_, H * .44, ('5f8a7a', '6a8f86')[k % 2])
            if k == 0: rect(c, X + 44, Y_ + 22, 16, 28, 'a89a86'); rect(c, X + 47, Y_ + 14, 10, 10, 'a89a86')
            elif k == 1: c.set_source_rgb(*hx('c02a20')); c.set_line_width(5); c.move_to(X, Y_ + 46); c.curve_to(X + 34, Y_ + 30, X + 70, Y_ + 30, X + 104, Y_ + 46); c.stroke()
            u = X + q.uniform(24, 80); col = ('c8324a', 'f0ece0', '2a4a8a', 'e8c23a')[int(q.integers(4))]; c.arc(u, Y_ + 44, 7, 0, 7); c.set_source_rgb(*hx('c69a76')); c.fill(); rect(c, u - 9, Y_ + 51, 18, 29, col)
    save('t_photos', arr(s), 86)
def bed(name, flowers, leaf=('3f7a35', '2f6a2c', '5a9440'), n=1500, seed=1, size=(5, 11)):
    s, c = surf(512, 512); rect(c, 0, 0, 512, 512, leaf[1]); q = np.random.default_rng(seed)
    for i in range(2600): x, y, a, l = q.uniform(0, 512), q.uniform(0, 512), q.uniform(-.5, .5), q.uniform(8, 24); c.set_source_rgba(*hx(leaf[i % 3]), .9); c.set_line_width(q.uniform(2, 4.5)); c.move_to(x, y); c.line_to(x + a * l, y - l); c.stroke()
    for i in range(n):
        x, y, r = q.uniform(0, 512), q.uniform(0, 512), q.uniform(*size); col = flowers[int(q.integers(len(flowers)))]
        for dx in (-512, 0, 512):
            for dy in (-512, 0, 512):
                if -20 < x + dx < 532 and -20 < y + dy < 532: c.arc(x + dx, y + dy, r, 0, 7); c.set_source_rgb(*hx(col)); c.fill(); c.arc(x + dx - r * .25, y + dy - r * .3, r * .45, 0, 7); c.set_source_rgba(1, 1, 1, .22); c.fill()
    save(name, arr(s), 82)
def jar():
    s, c = surf(512, 256); rect(c, 0, 0, 512, 256, '5a3226'); q = np.random.default_rng(5)
    for i in range(500): rect(c, q.uniform(0, 512), q.uniform(0, 256), q.uniform(4, 40), q.uniform(1, 4), ('6a3c2c', '4a281e', '7a4836')[i % 3], .5)
    for x in (0, 256): 
        c.set_source_rgb(*hx('a8783a')); c.set_line_width(13); c.set_line_cap(1); c.move_to(x + 26, 150); c.curve_to(x + 60, 70, x + 96, 80, x + 116, 130); c.curve_to(x + 136, 182, x + 172, 180, x + 190, 128); c.curve_to(x + 204, 92, x + 226, 90, x + 236, 112); c.stroke(); c.set_line_width(5); [(c.move_to(x + 40 + k * 22, 128 + 22 * np.sin(k)), c.line_to(x + 34 + k * 22, 106 + 22 * np.sin(k)), c.stroke()) for k in range(9)]; c.arc(x + 238, 112, 12, 0, 7); c.fill()
    for y in (22, 34, 226, 238): rect(c, 0, y, 512, 4, '8a5a38')
    save('t_jar', arr(s), 86)
def panel():
    s, c = surf(512, 384); rect(c, 0, 0, 512, 384, '1f4a8a'); [rect(c, 14 + i * 28, 10, 18, 18, '7fc0e8') or rect(c, 14 + i * 28, 356, 18, 18, '7fc0e8') for i in range(18)]; [rect(c, 10, 38 + i * 28, 18, 18, '7fc0e8') or rect(c, 484, 38 + i * 28, 18, 18, '7fc0e8') for i in range(11)]; rect(c, 44, 44, 424, 296, 'b81c20')
    text(c, 'HƯỚNG TỚI', 256, 106, 40, Y); text(c, '1000 NĂM', 256, 196, 84, Y, fit=390); text(c, 'THĂNG LONG', 256, 256, 46, Y, fit=390); text(c, 'HÀ NỘI', 256, 312, 46, Y, fit=390); save('t_panel', arr(s), 88)
def backdrop():
    s, c = surf(1024, 400); g = cairo.LinearGradient(0, 0, 0, 400); g.add_color_stop_rgb(0, *hx('8a0f18')); g.add_color_stop_rgb(1, *hx('d8281e')); c.rectangle(0, 0, 1024, 400); c.set_source(g); c.fill()
    for i in range(24): a = np.pi * (i + .5) / 24; c.move_to(512, 420); c.line_to(512 + 900 * np.cos(np.pi + a - .03), 420 + 900 * np.sin(np.pi + a - .03)); c.line_to(512 + 900 * np.cos(np.pi + a + .03), 420 + 900 * np.sin(np.pi + a + .03)); c.close_path(); c.set_source_rgba(*hx('ffb02a'), .20); c.fill()
    for k in (-2, -1, 0, 1, 2): c.save(); c.translate(512 + k * 62, 372); c.rotate(k * .42); c.move_to(0, 0); c.curve_to(-46, -40, -34, -104, 0, -140); c.curve_to(34, -104, 46, -40, 0, 0); c.set_source_rgb(*hx('f6a8b8' if k % 2 else 'f8c8d0')); c.fill(); c.restore()
    text(c, '1000 NĂM THĂNG LONG – HÀ NỘI', 512, 120, 78, 'ffe45c', fit=940); text(c, '10 – 10 – 2010', 512, 196, 50, 'ffffff'); save('t_stage', arr(s), 86)
def edict():
    """an unrolled scroll in red and gold: lines of brush marks (no words), a seal"""
    s, c = surf(1024, 420); rect(c, 0, 0, 1024, 420, 'a5141c'); rect(c, 34, 26, 956, 368, 'e0a62c'); rect(c, 46, 38, 932, 344, 'f3dfa4'); r = np.random.default_rng(12)
    for y in (52, 356): [(c.arc(66 + i * 31, y + 6, 7, 0, 6.3), c.set_source_rgb(*hx('c98a1e')), c.fill()) for i in range(30)]
    c.set_line_cap(1); c.set_source_rgb(*hx('3a1c12'))
    for k in range(19):
        x = 104 + k * 43
        for j in range(8 if k % 5 != 4 else 5):
            y = 96 + j * 31
            for _ in range(5): c.set_line_width(r.uniform(2, 5)); a = r.choice([0, 1.57, .8, 2.3]) + r.uniform(-.2, .2); l = r.uniform(5, 11); u, v = x + r.uniform(-7, 7), y + r.uniform(-7, 7); c.move_to(u - l * np.cos(a), v - l * np.sin(a)); c.line_to(u + l * np.cos(a), v + l * np.sin(a)); c.stroke()
    rect(c, 116, 290, 54, 54, 'b81c20'); c.set_source_rgb(*hx('f3dfa4')); c.set_line_width(4); [(c.move_to(126, 302 + 10 * i), c.line_to(160, 302 + 10 * i), c.stroke()) for i in range(4)]
    for x in (0, 990): rect(c, x, 0, 34, 420, 'c98a1e'); rect(c, x + 8, 0, 8, 420, 'f0c860')
    save('t_edict', arr(s), 86)
def book():
    s, c = surf(512, 256); rect(c, 0, 0, 512, 256, 'f8f5ea'); [rect(c, 28 + (i // 11) * 256, 34 + (i % 11) * 18, 200 if i % 11 != 10 else 120, 5, '8a8478', .8) for i in range(22)]; rect(c, 252, 0, 8, 256, 'd8d2c0'); save('t_book', arr(s), 86)
def lessons():
    """the board with the lessons at the way into the children's palace"""
    s, c = surf(768, 448); rect(c, 0, 0, 768, 448, '2a5a3a'); rect(c, 14, 14, 740, 420, 'f6f3e6'); text(c, 'LỊCH HỌC', 384, 66, 44, 'b8242a'); H = ['LỚP', 'HAI', 'BA', 'TƯ', 'NĂM', 'SÁU', 'BẢY', 'CN']; W = [150] + [82] * 7; q = np.random.default_rng(5)
    for i, n in enumerate(['', 'Vẽ', 'Bóng bàn', 'Cờ vua', 'Đàn organ', 'Múa', 'Hát', 'Võ']):
        y = 92 + i * 41; rect(c, 24, y, 720, 1.5, '8a8a7a'); x = 24
        for k, w in enumerate(W):
            if i == 0: text(c, H[k], x + w / 2, y + 28, 21, '1f4fa8')
            elif k == 0: text(c, n, x + w / 2, y + 28, 22, '2a2a2a', fit=140)
            elif q.random() < .45: rect(c, x + 12, y + 10, w - 24, 22, ('f0c8c8', 'c8dcf0', 'f4e4a8')[i % 3]); rect(c, x + 22, y + 18, w - 44, 5, '5a5a5a')
            x += w
    save('t_lich', arr(s), 88)
def drawings():
    """what children painted, pinned up in a row"""
    s, c = surf(1536, 256); rect(c, 0, 0, 1536, 256, 'd8cfb8'); q = np.random.default_rng(9); dot = lambda x, y, r, k: (c.arc(x, y, r, 0, 7), c.set_source_rgb(*hx(k)), c.fill())
    for i in range(6):
        x, y = 18 + i * 254, 20; rect(c, x, y, 226, 214, 'ffffff'); X, Y_, W, H = x + 8, y + 8, 210, 198; rect(c, X, Y_, W, H, ('a8d8f0', 'f8e0a0', 'c8e8f8', 'f0c8d8', 'b0e0c8', 'a0c8f0')[i]); rect(c, X, Y_ + H * .68, W, H * .32, ('6ab04a', '8ac05a', '4a90c8', '7ab85a', 'e8b84a', '5aa84a')[i]); dot(X + 172, Y_ + 34, 20, 'f0502a')
        [(c.move_to(X + 172 + 24 * np.cos(t), Y_ + 34 + 24 * np.sin(t)), c.line_to(X + 172 + 36 * np.cos(t), Y_ + 34 + 36 * np.sin(t)), c.set_line_width(4), c.stroke()) for t in np.arange(9) * .7]
        if i % 3 == 0: rect(c, X + 40, Y_ + 82, 74, 66, 'e88a3a'); c.move_to(X + 28, Y_ + 84); c.line_to(X + 77, Y_ + 40); c.line_to(X + 126, Y_ + 84); c.close_path(); c.set_source_rgb(*hx('c02a2a')); c.fill(); rect(c, X + 66, Y_ + 108, 22, 40, '6a4a2a')
        elif i % 3 == 1: [(dot(X + 30 + k * 34, Y_ + 118, 8, 'f0d02a'), [dot(X + 30 + k * 34 + 12 * np.cos(t), Y_ + 118 + 12 * np.sin(t), 7, ('e83a6a', '8a4ac8', 'f07a2a')[k % 3]) for t in np.arange(5) * 1.257], rect(c, X + 28 + k * 34, Y_ + 130, 4, 34, '2a7a2a')) for k in range(5)]
        else: c.move_to(X + 30, Y_ + 138); c.line_to(X + 150, Y_ + 138); c.line_to(X + 126, Y_ + 166); c.line_to(X + 52, Y_ + 166); c.close_path(); c.set_source_rgb(*hx('b8562a')); c.fill(); c.move_to(X + 88, Y_ + 134); c.line_to(X + 88, Y_ + 50); c.line_to(X + 142, Y_ + 124); c.close_path(); c.set_source_rgb(*hx('ffffff')); c.fill()
    save('t_be', arr(s), 84)
if __name__ == '__main__':
    lessons(); drawings(); hoops(); words(); cube(); emblem(); photos(); jar(); panel(); backdrop(); edict(); book(); bed('t_red', ['c81e28', 'd8303a', 'b0141e', 'c81e28', 'd8303a', 'e84a54', 'f4e6e0'], n=1150, seed=2); bed('t_poin', ['d01a22', 'b8121a', 'e02a30'], n=2100, seed=4, size=(8, 16)); bed('t_mix', ['f0b41e', 'f0b41e', 'd8286e', 'c2207a', 'f0701e', 'f0d85a', 'f4f0e6'], n=950, seed=6, size=(6, 12))
