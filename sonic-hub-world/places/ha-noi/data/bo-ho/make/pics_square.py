"""python3 pics_square.py : shop fronts, letters and railings for the houses made by hand round the lake. A board says what is sold, no name and no telephone; all drawn here"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pics_lake import *
def rect(c, x, y, w, h, col, a=1.): c.rectangle(x, y, w, h); c.set_source_rgba(*hx(col), a); c.fill()
def glow(c, x, y, w, h, a='3a3128', b='15120f'):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *hx(a)); g.add_color_stop_rgb(1, *hx(b)); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def goods(c, x, y, w, h, q, cols, rows, n, kind='box'):
    """shelves of things"""
    for r in range(rows):
        Y = y + h * (r + 1) / rows; rect(c, x, Y - 3, w, 3, 'cfc6b4'); X = x + 2
        while X < x + w - 6:
            k = cols[q.integers(len(cols))]; d = w / n * q.uniform(.6, 1.2); t = h / rows * q.uniform(.45, .82)
            if kind == 'shoe': c.move_to(X, Y - 4); c.curve_to(X + d * .2, Y - 4 - t * .8, X + d * .45, Y - 4 - t * .55, X + d * .9, Y - 4 - t * .22); c.line_to(X + d * .9, Y - 4); c.close_path(); c.set_source_rgb(*hx(k)); c.fill()
            elif kind == 'bag': c.arc(X + d / 2, Y - 4 - t * .7, d * .28, 3.14, 6.28); c.set_source_rgb(*hx(k)); c.set_line_width(2); c.stroke(); rect(c, X, Y - 4 - t * .7, d * .92, t * .7, k)
            else: rect(c, X, Y - 4 - t, d * .9, t, k); rect(c, X + d * .1, Y - 4 - t * .75, d * .6, t * .2, 'f4efe2', .5)
            X += d
def dress_(c, x, y, h, col, skin='d9c2a8'):
    c.arc(x, y, h * .07, 0, 7); c.set_source_rgb(*hx(skin)); c.fill(); c.move_to(x - h * .12, y + h * .1); c.line_to(x + h * .12, y + h * .1); c.line_to(x + h * .08, y + h * .4); c.line_to(x + h * .2, y + h * .86); c.line_to(x - h * .2, y + h * .86); c.line_to(x - h * .08, y + h * .4); c.close_path(); c.set_source_rgb(*hx(col)); c.fill()
def unit(c, x, y, w, h, kind, q):
    """one shop's front, w x h pixels = 4 m x 3.4 m: a board on top, glass or an open front under it"""
    b = h * .22; B = dict(photo=('f2f0ea', '1f4fa8', 'MÁY ẢNH · KỸ THUẬT SỐ'), silk=('5a1f26', 'f0d890', 'LỤA TƠ TẰM'), bank=('eef2f0', 'b8242a', 'NGÂN HÀNG'), cafe=('2c1d14', 'e8cf9a', 'CÀ PHÊ'), gift=('1f5a4a', 'f2e6b0', 'QUÀ LƯU NIỆM'), fast=('c4201c', 'ffffff', 'GÀ RÁN'), drug=('f4f7f4', '1f7a4a', 'NHÀ THUỐC'), shoe=('f4f4f2', '1a1a1a', 'GIÀY DÉP'), roll=('d8d2c4', '4a4a48', 'CHO THUÊ'), tour=('2a6fb0', 'ffffff', 'DU LỊCH · VÉ MÁY BAY'), clock=('151515', 'd8c078', 'ĐỒNG HỒ'), book=('d8cfa8', '8a1f1a', 'SÁCH BÁO'), eat=('b5542a', 'fff2d0', 'NHÀ HÀNG'), ice=('6aa83a', 'ffffff', 'KEM · GIẢI KHÁT'), suit=('27406a', 'f4f4f4', 'MAY ĐO VESTON'), gold=('9a1f1a', 'f4d060', 'VÀNG BẠC'))[kind]
    rect(c, x, y, w, h, 'b8b2a4'); rect(c, x, y, w, b, B[0]); text(c, B[2], x + w / 2, y + b * .72, b * .56, B[1], fit=w * .88, sx=1.05); X, Y, W_, H = x + w * .03, y + b + h * .02, w * .94, h * .76 - h * .02
    if kind == 'roll':
        rect(c, X, Y, W_, H, '8f959a'); [rect(c, X, Y + k * H / 26, W_, 2, '6d7276') for k in range(26)]; rect(c, X, Y + H * .95, W_, H * .05, '5c6063'); return
    glow(c, X, Y, W_, H, '8a765a' if kind in ('cafe', 'eat', 'silk', 'gold', 'clock') else '9a9a92', '3a332b'); [c.arc(X + W_ * k, Y + H * .08, 4, 0, 7) or c.set_source_rgb(*hx('fff4d8')) or c.fill() for k in (.15, .38, .62, .85)]
    P = dict(photo=(['1c1c1e', '3a3a3e', 'b8bcc0', 'c4a020'], 3, 9, 'box'), silk=(['c02a3a', 'd8a030', '2a7a6a', '7a3a8a', 'e8c0b0', '3a4a9a'], 1, 8, 'box'), gift=(['c8382a', 'e0a030', '2a6a5a', 'd8c8a0', '6a3a2a', '3a6a9a'], 4, 12, 'box'), drug=(['f4f4f0', '7ab88a', 'd86a5a', '6a9ac8', 'f0d070'], 5, 18, 'box'), shoe=(['1a1a1a', '7a4a2a', 'c8b8a0', 'a82a2a', 'e8e4da'], 4, 9, 'shoe'), clock=(['d8c078', 'c0c4c8', '1a1a1a'], 3, 14, 'box'), book=(['c83a2a', '2a5a9a', 'e8d8a0', '3a7a4a', 'f0ece0', 'd8902a'], 4, 16, 'box'), gold=(['f0c840', 'd8a830', 'f4e0a0'], 3, 16, 'box'), ice=(['f4b0c0', 'f0e0a0', 'a8d8a0', '8a5a3a'], 2, 10, 'box')).get(kind)
    if P: goods(c, X + W_ * .04, Y + H * .16, W_ * .92, H * .62, q, *P)
    if kind == 'silk' or kind == 'suit': [dress_(c, X + W_ * k, Y + H * .3, H * .62, ['c02a3a', '2a6a7a', 'e0b040', '1f2430', '4a4a52', '2a2a30'][i + (3 if kind == 'suit' else 0)]) for i, k in enumerate((.2, .5, .8))]
    if kind in ('cafe', 'eat', 'fast'):
        for k in (.16, .4, .64, .87): rect(c, X + W_ * (k - .07), Y + H * .62, W_ * .14, 5, 'c89a5a'); rect(c, X + W_ * k - 3, Y + H * .62, 6, H * .24, '5a3a22'); [rect(c, X + W_ * (k + d) - 4, Y + H * .5, 8, H * .34, '3a2418') for d in (-.09, .09)]; c.arc(X + W_ * k, Y + H * .24, 9, 0, 7); c.set_source_rgb(*hx('ffd890')); c.fill()
        if kind == 'fast': rect(c, X + W_ * .1, Y + H * .3, W_ * .8, H * .16, 'e8e0d0'); [rect(c, X + W_ * (.13 + .13 * k), Y + H * .32, W_ * .1, H * .12, ['c83a1a', 'e8a040', '8a4a1a'][k % 3]) for k in range(6)]
    if kind in ('bank', 'tour'): rect(c, X, Y + H * .55, W_, H * .2, 'd8d4c8'); [rect(c, X + W_ * k, Y + H * .2, W_ * .2, H * .28, v) for k, v in ((.08, '6aa0c8'), (.4, 'd8b06a'), (.72, '7ab08a'))]; [(c.arc(X + W_ * k, Y + H * .47, 9, 0, 7), c.set_source_rgb(*hx('4a3a30')), c.fill()) for k in (.2, .5, .8)]
    for k in (0, .25, .5, .75, 1): rect(c, X + (W_ - 4) * k, Y, 4, H, 'd4d6d6' if kind not in ('cafe', 'silk', 'eat') else '4a2c1c')
    rect(c, X, Y + H - 6, W_, 6, '8f8a80'); g = cairo.LinearGradient(X, Y, X + W_, Y + H); [g.add_color_stop_rgba(t, 1, 1, 1, a) for t, a in ((0, .16), (.35, .03), (.5, .14), (.62, .02), (1, .08))]; c.rectangle(X, Y, W_, H); c.set_source(g); c.fill()
KINDS = ('photo', 'silk', 'bank', 'cafe', 'gift', 'fast', 'drug', 'shoe', 'roll', 'tour', 'clock', 'book', 'eat', 'ice', 'suit', 'gold')
def sheet_letters(name, rows, w=1024, h=1024, q=86):
    """rows of cut-out letters: [(text, colour, font)], one row each of the same height; what lies round them is not there"""
    s, c = surf(w, h); n = len(rows); H = h / n
    for i, r in enumerate(rows): t, col, f = r[:3]; bg = r[3] if len(r) > 3 else None; bg and rect(c, 0, i * H + 1, w, H - 2, bg); text(c, t, w / 2, (i + .5) * H + H * .27, H * .72, col, f, fit=w * .94, sx=1.15)
    save(name, arr(s, True), q)
if __name__ == '__main__':
    q = np.random.default_rng(77); w, h = 512, 436; s, c = surf(4 * w, 4 * h, 'b8b2a4'); [unit(c, (i % 4) * w, (i // 4) * h, w, h, k, q) for i, k in enumerate(KINDS)]; save('s_shops', grain(arr(s), 4, 1.1, 5), 80)
    s, c = surf(1024, 256, '2a231c'); glow(c, 0, 0, 1024, 256, '5a4630', '1c1713')                                                    # a café's open floor seen from the street: lamps, chairs, plants, people as shadows
    for k in range(15): X = 34 + k * 68; c.arc(X, 46, 9, 0, 7); c.set_source_rgb(*hx('ffcf80')); c.fill(); rect(c, X - 1, 0, 2, 40, '1a1410'); rect(c, X - 24, 168, 48, 5, '9a7a4a'); [rect(c, X + d - 4, 150, 8, 70, '6a4a2c') for d in (-32, 32)]
    for k in range(17): X = q.uniform(10, 1010); c.arc(X, 118, 11, 0, 7); c.set_source_rgb(*hx('1a1512')); c.fill(); rect(c, X - 16, 128, 32, 62, ['3a2a2a', '2a3444', '4a3a28'][k % 3])
    for k in range(70): X = q.uniform(0, 1024); c.arc(X, 226 + q.uniform(-26, 14), q.uniform(6, 15), 0, 7); c.set_source_rgb(*hx(['3c5a2c', '2f4a26', '4f6f38'][k % 3])); c.fill()
    [rect(c, x, 0, 5, 256, '1c1916') for x in range(0, 1024, 128)]; save('s_terrace', grain(arr(s), 4, 1.1, 6), 80)
    sheet_letters('l_jaws', [('CÀ PHÊ NGẮM HỒ', 'e02a1e', 'Fira Sans'), ('LẨU HÀN QUỐC', 'd8281e', 'Montserrat'), ('CÀ PHÊ', '8a1f22', 'Gelasio'), ('Bia hơi', 'e8301e', 'Gelasio'), ('MAY ĐO VESTON CAO CẤP', 'd02a24', 'Fira Sans', 'eceef4'), ('MÌ HÀN QUỐC', 'f2f2ee', 'Fira Sans', 'b02420'), ('BIA · NHÀ HÀNG', 'e8b830', 'Gelasio'), ('GIÀY DÉP', '141414', 'Montserrat', 'f2f2f0'), ('CÀ PHÊ', 'f4f4f0', 'Fira Sans'), ('NHÀ HÀNG · NƯỚC GIẢI KHÁT', 'f4e6a0', 'Fira Sans', '2a5a9a')])
    sheet_letters('l_long', [('MÁY ẢNH · ĐỒNG HỒ · ĐIỆN TỬ', 'f4f4f0', 'Fira Sans', '1f56a0'), ('HƯƠNG VỊ VIỆT NAM · NHÀ HÀNG', 'f4e6a0', 'Fira Sans', '2a6ab0'), ('GÀ RÁN', 'c4201c', 'Montserrat'), ('NHÀ HÀNG', 'b0502a', 'Gelasio'), ('CÀ PHÊ', '2a6a3a', 'Fira Sans'), ('CHÀO MỪNG 1000 NĂM THĂNG LONG – HÀ NỘI', 'f4d040', 'Fira Sans', 'b8201c'), ('CHÀO XUÂN MỚI', 'f4d040', 'Fira Sans', 'b8201c'), ('THỜI TRANG · MỸ PHẨM', '3a3a3a', 'Montserrat', 'efe9da')])
    S = 256; s, c = surf(S, S); c.set_line_width(9); c.set_source_rgb(*hx('ffffff')); [(c.move_to(x, 0), c.line_to(x, S), c.stroke()) for x in range(16, 256, 32)]; [(c.move_to(0, y), c.line_to(S, y), c.stroke()) for y in (14, 74, 240)]; [(c.arc(x, 44, 12, 0, 7), c.set_line_width(5), c.stroke()) for x in range(0, 257, 32)]; save('m_bars', arr(s, True), 88)            # upright bars, white: it takes the colour of what wears it
    s, c = surf(512, 384, 'e9e6de'); W_, H = 512, 384                                                                              # one bay's upper window of the long house, 4.2 m x 3.4 m: none; plain sashes under an arch are shapes. This is what glass shows
    glow(c, 0, 0, W_, H, '55646c', '262c30'); q = np.random.default_rng(8); [rect(c, q.uniform(0, 480), q.uniform(0, 300), q.uniform(20, 90), q.uniform(10, 60), '8a98a0', .18) for _ in range(26)]; [rect(c, x, 0, 12, H, 'e4e2da') for x in (0, 125, 250, 375, 500)]; [rect(c, 0, y, W_, 10, 'e4e2da') for y in (0, 118, 374)]; save('m_sash', grain(arr(s), 3, 1.1, 9), 82)
    s, c = surf(384, 256, 'd0201c'); c.move_to(192, 60); [c.line_to(192 + r * math.sin(a), 128 - r * math.cos(a)) for i in range(10) for a, r in [(i * math.pi / 5, 66 if i % 2 == 0 else 26)]]; c.close_path(); c.set_source_rgb(*hx('f6dc2a')); c.fill(); save('m_flag', arr(s), 88)
    s, c = surf(256, 256); q = np.random.default_rng(10); [rect(c, x, 0, 6, q.uniform(170, 256), ['b8bcc0', '9aa0a4', 'd4d8da'][q.integers(3)]) for x in range(0, 256, 8)]; save('m_fringe', arr(s, True), 86)
    s, c = surf(512, 512, '4a5c66'); q = np.random.default_rng(11)                                    # dark panes, no two alike, with a little of the sky in them
    for j in range(4):
        for i in range(4): k = q.uniform(.75, 1.3); g = cairo.LinearGradient(0, j * 128, 0, j * 128 + 128); g.add_color_stop_rgb(0, .36 * k, .44 * k, .50 * k); g.add_color_stop_rgb(1, .20 * k, .26 * k, .30 * k); c.rectangle(i * 128, j * 128, 128, 128); c.set_source(g); c.fill()
    save('m_pane', grain(arr(s), 3, 1.3, 12), 84); print('drawn')
