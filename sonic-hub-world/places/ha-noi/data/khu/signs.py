"""python3 signs.py : every word and board that stands in the quarters → ../../world/khu/signs.webp, signs.json (name → where on the sheet, its width to its height). Set in open fonts; the shops' names are made up,
the public ones are what stood there (EVIDENCE.md); no firm's mark is copied."""
import json, os, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
G = '/usr/share/fonts/truetype/google-fonts/'; F = dict(anton=(G + 'ofl/anton/Anton-Regular.ttf', None), mont=(G + 'ofl/montserrat/Montserrat[wght].ttf', 'Black'), fira=(G + 'ofl/firasans/FiraSans-ExtraBold.ttf', None), arial=('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', None), times=('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', None), inter=('/usr/share/fonts/opentype/inter/Inter-Black.otf', None))
def font(n, s):
    f = ImageFont.truetype(F[n][0], s)
    if F[n][1]:
        try: f.set_variation_by_name(F[n][1])
        except Exception: pass
    return f
out = []
def text(d, xy, s, f, fill, w=None, **k):
    """a line centred on x, squeezed into w if it is too long"""
    b = d.textbbox((0, 0), s, font=f); d.text((xy[0] - (b[2] + b[0]) / 2, xy[1] - (b[3] + b[1]) / 2), s, font=f, fill=fill, **k)
def letters(name, s, fnt, h, fill, edge=None, ew=0, space=0):
    """letters that stand by themselves"""
    f = font(fnt, int(h * 1.12)); im = Image.new('RGBA', (60 * len(s) * h // 60 + 80, h * 2), (*[int(fill[i:i + 2], 16) for i in (1, 3, 5)], 0)); d = ImageDraw.Draw(im); x = 20
    for c in s: d.text((x, h * .25), c, font=f, fill=fill, stroke_width=ew, stroke_fill=edge or fill); x += d.textlength(c, font=f) + space
    a = np.asarray(im)[..., 3]; ys, xs = np.where(a > 8); im = im.crop((xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)); out.append((name, im))
def board(name, w, h, bg, lines, frame=None, more=None):
    """a board w by h; lines: (text, font, size, colour, x, y) in shares of the board"""
    im = Image.new('RGBA', (w, h), bg); d = ImageDraw.Draw(im)
    if more: more(d, im)
    if frame: d.rectangle([0, 0, w - 1, h - 1], outline=frame[0], width=frame[1])
    for s, fnt, z, c, x, y in lines:
        f = font(fnt, int(z * h))
        while d.textlength(s, font=f) > w * .92 and f.size > 6: f = font(fnt, int(f.size * .95))
        text(d, (x * w, y * h), s, f, c)
    out.append((name, im))
letters('cvtn', 'CÔNG VIÊN THỐNG NHẤT', 'arial', 96, '#c8261e', '#f3efe4', 5, 6); letters('cvln', 'CÔNG VIÊN LÊ-NIN', 'arial', 96, '#c8261e', '#f3efe4', 5, 6); letters('gahn', 'GA HÀ NỘI', 'arial', 150, '#c3231c', '#7e1712', 4, 16)
letters('cvtn2', 'CÔNG VIÊN THỐNG NHẤT', 'arial', 70, '#d8d2c2', '#8a8476', 2, 5); letters('xiec', 'RẠP XIẾC TRUNG ƯƠNG', 'mont', 80, '#d9a520', '#8a1c14', 4, 4); letters('circus', 'CIRCUS', 'mont', 110, '#e8c64a', '#a31d15', 6, 10)
letters('nikko', 'HOTEL NIKKO HANOI', 'times', 70, '#465672', None, 0, 5); letters('cungtn', 'CUNG THANH NIÊN HÀ NỘI', 'arial', 64, '#b8261c', '#f0e8d4', 3, 4); letters('dsvnw', 'ĐƯỜNG SẮT VIỆT NAM', 'arial', 44, '#f2efe6', None, 0, 3); letters('doimoi', 'ĐỔI MỚI', 'arial', 60, '#d9261c', '#f4e9c0', 3, 8)
board('gakinh', 1024, 120, '#efe3c0', [('GA HÀ NỘI KÍNH CHÀO QUÝ KHÁCH', 'arial', .46, '#c0241c', .5, .34), ('WELCOME TO HANOI RAILWAY STATION', 'arial', .24, '#5c2a1e', .5, .76)], ('#a5281f', 6))
def sea(d, im):
    w, h = im.size
    for y in range(h): t = y / h; d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * min(1, t * 1.6)) for a, b in zip((168, 205, 226), (58, 134, 178))))
    d.polygon([(0, h * .52), (w * .2, h * .30), (w * .34, h * .42), (w * .5, h * .26), (w * .66, h * .44), (w, h * .34), (w, h * .58), (0, h * .58)], fill='#5f8f86'); d.polygon([(0, h), (0, h * .74), (w * .45, h * .60), (w, h * .70), (w, h)], fill='#d9cda6'); d.polygon([(w * .02, h * .86), (w * .52, h * .62), (w * .56, h * .66), (w * .10, h * .97)], fill='#27508c'); d.polygon([(w * .04, h * .88), (w * .52, h * .645), (w * .53, h * .655), (w * .06, h * .915)], fill='#e9e4d2')
board('dsvn', 1024, 220, '#7fb6d2', [('ĐƯỜNG SẮT VIỆT NAM', 'arial', .24, '#1f3f7a', .60, .18), ('AN TOÀN GIAO THÔNG LÀ HẠNH PHÚC CỦA MỌI NHÀ', 'arial', .17, '#c0241c', .5, .84)], None, sea)
board('congbac', 640, 72, '#d8a93a', [('CỔNG RA VÀO PHÍA BẮC', 'arial', .56, '#9c1f16', .5, .5)]); board('congnam', 640, 72, '#d8a93a', [('CỔNG RA VÀO PHÍA NAM', 'arial', .56, '#9c1f16', .5, .5)])
board('banve', 512, 96, '#1f4f8f', [('PHÒNG BÁN VÉ', 'arial', .48, '#ffffff', .5, .36), ('TICKET OFFICE', 'arial', .26, '#dfe8f2', .5, .78)]); board('doitau', 512, 96, '#1f4f8f', [('PHÒNG ĐỢI TÀU', 'arial', .48, '#ffffff', .5, .36), ('WAITING ROOM', 'arial', .26, '#dfe8f2', .5, .78)]); board('ratau', 512, 96, '#2c6b46', [('CỬA RA TÀU', 'arial', .48, '#ffffff', .5, .36), ('TO THE TRAINS', 'arial', .26, '#dfe8f2', .5, .78)])
for k in range(1, 6): board(f'cua{k}', 128, 128, '#efe9d8', [('CỬA', 'arial', .26, '#1f3f7a', .5, .22), (str(k), 'arial', .62, '#c0241c', .5, .64)], ('#1f3f7a', 5))
# Trần Nhân Tông: over the circus's arch and on its roof, the painted sheets beside it, what a sports club offers, the board of the holidays
letters('rapxiec', 'RẠP XIẾC TRUNG ƯƠNG', 'arial', 90, '#31405c', '#dfe3e8', 2, 6); letters('mucircus', 'CIRCUS', 'mont', 80, '#8f2b36', '#e9d9c4', 2, 6)
def fair(seed, bg, sky):
    def paint(d, im):
        w, h = im.size; r = np.random.default_rng(seed); cx, cy = w * .5, h * .62
        for k in range(26): a = k * np.pi / 13; d.polygon([(cx, cy), (cx + 1.4 * w * np.cos(a), cy + 1.4 * w * np.sin(a)), (cx + 1.4 * w * np.cos(a + .12), cy + 1.4 * w * np.sin(a + .12))], fill=sky)
        for _ in range(26): x, y, q = r.random() * w, r.random() * h * .6, 3 + r.random() * 8; d.ellipse([x - q, y - q, x + q, y + q], fill=['#ffe27a', '#ffffff', '#7fd0e6', '#ff8fb0'][r.integers(4)])
        for i in range(6):                                                                         # a troupe of clowns and jugglers, a head, a hat, a wide suit
            x, y = w * (.12 + .152 * i) + r.normal(0, 6), h * (.60 + .06 * (i % 2)); c = ['#2f8fd0', '#f1b52e', '#3fae5a', '#8a3fb0', '#e8682a', '#20b0a8'][i]; d.polygon([(x - 26, h * .98), (x - 15, y), (x + 15, y), (x + 26, h * .98)], fill=c); d.line([(x - 13, y + 10), (x - 32, y - 26 + 14 * (i % 3))], fill=c, width=10); d.line([(x + 13, y + 10), (x + 32, y - 20 - 10 * (i % 2))], fill=c, width=10); d.ellipse([x - 14, y - 28, x + 14, y + 2], fill='#f2cfae'); d.ellipse([x - 4, y - 14, x + 4, y - 6], fill='#d8261c'); d.polygon([(x - 13, y - 22), (x + 13, y - 22), (x + r.normal(0, 6), y - 52)], fill=['#d8261c', '#ffffff', '#1f4fa0'][i % 3])
            for j in range(3): u = x - 26 + 26 * j; d.ellipse([u - 6, y - 74 - 12 * (j % 2) - 6, u + 6, y - 74 - 12 * (j % 2) + 6], fill=['#ffe27a', '#ffffff', '#7fd0e6'][j])
    return paint
board('apphich1', 460, 380, '#d2264a', [('XIẾC', 'mont', .20, '#ffe27a', .5, .13), ('BIỂU DIỄN TỐI THỨ BẢY · CHỦ NHẬT', 'arial', .055, '#ffffff', .5, .28)], ('#f1c33a', 9), fair(3, '#d2264a', '#e2463a')); board('apphich2', 460, 380, '#e07a1e', [('VUI TẾT CÙNG XIẾC', 'mont', .13, '#ffffff', .5, .12), ('DÀNH CHO CÁC EM THIẾU NHI', 'arial', .06, '#7a1610', .5, .25)], ('#c8261e', 9), fair(8, '#e07a1e', '#f0a02e'))
board('bangdai', 1024, 92, '#d2324a', [(s, 'mont', .36, c, x, .5) for s, c, x in (('XIẾC', '#ffe27a', .10), ('ĐÊM HỘI THIẾU NHI', '#ffffff', .30), ('XIẾC', '#ffe27a', .50), ('ĐÊM HỘI THIẾU NHI', '#ffffff', .70), ('XIẾC', '#ffe27a', .90))], None, lambda d, im: [d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=c) for i, x in enumerate(range(18, 1024, 34)) for y, c in ((12, ['#ffe27a', '#7fd0e6', '#ffffff'][i % 3]), (80, ['#ffffff', '#ffe27a', '#ff8fb0'][i % 3]))])
board('monthe', 1024, 40, '#1f4a3a', [(s, 'arial', .62, '#d9b03a', x, .5) for s, x in (('AEROBIC', .11), ('YOGA', .572), ('FITNESS', .737), ('TENNIS', .919))]); board('clb', 460, 128, '#22483f', [('CÂU LẠC BỘ', 'arial', .20, '#e9e6da', .5, .18), ('THỂ THAO', 'arial', .40, '#e0b43c', .5, .52), ('BI-A · TENNIS · YOGA', 'arial', .15, '#e9e6da', .5, .84)], ('#cfd3c8', 4))
board('sanvuon', 512, 84, '#1d2326', [('QUÁN SÂN VƯỜN', 'arial', .50, '#35d27a', .56, .40), ('CƠM · LẨU · BIA HƠI', 'arial', .20, '#e8564a', .56, .80)], ('#3a4144', 4), lambda d, im: [d.ellipse([22 + 26 * i, 20, 62 + 26 * i, 60], outline=c, width=6) for i, c in enumerate(('#35d27a', '#e8564a'))])
def day_(d, im):
    w, h = im.size; d.rectangle([0, 0, w, h * .82], fill='#c8261e'); d.polygon([(w * .52, 0), (w, 0), (w, h * .82), (w * .40, h * .82)], fill='#2f6fb8'); star_ = [(w * .085 + (h * .17 if i % 2 == 0 else h * .065) * np.sin(i * np.pi / 5), h * .34 - (h * .17 if i % 2 == 0 else h * .065) * np.cos(i * np.pi / 5)) for i in range(10)]; d.polygon(star_, fill='#f6e02a')
    for k in range(9): x = w * (.60 + .045 * k); d.rectangle([x, h * (.62 - .05 * ((k * 5) % 7)), x + w * .030, h * .82], fill='#dfe8f2' if k % 2 else '#a9c4e4')
    for k in range(3): x, y = w * (.66 + .11 * k), h * (.18 + .05 * (k % 2)); d.polygon([(x - 26, y), (x, y - 10), (x + 26, y - 18), (x + 6, y + 8)], fill='#ffffff')
board('codong', 900, 330, '#d9b45a', [('MỪNG ĐẢNG · MỪNG XUÂN', 'arial', .10, '#ffe27a', .345, .32), ('MỪNG ĐẤT NƯỚC ĐỔI MỚI', 'arial', .075, '#ffffff', .30, .60), ('PHƯỜNG NGUYỄN DU', 'arial', .07, '#7a1610', .5, .91)], ('#e9e6da', 8), day_)
rows = [('SE1', 'SÀI GÒN', '19:30', '1'), ('SE3', 'SÀI GÒN', '23:00', '1'), ('SP1', 'LÀO CAI', '21:10', '3'), ('NA1', 'VINH', '21:55', '4'), ('LP3', 'HẢI PHÒNG', '09:20', '2'), ('TN1', 'SÀI GÒN', '10:05', '1'), ('HĐ3', 'ĐỒNG ĐĂNG', '06:00', '3')]
def led(d, im): f = font('arial', 30); [d.text((x, 62 + i * 38), t, font=f, fill='#ff4a2e') for i, r in enumerate(rows) for x, t in zip((14, 110, 330, 460), r)]; [d.text((x, 18), t, font=font('arial', 24), fill='#f1c04a') for x, t in zip((14, 110, 330, 440), ('TÀU', 'GA ĐẾN', 'GIỜ', 'ĐƯỜNG'))]
board('gio', 540, 336, '#1b1512', [], ('#5a5650', 6), led)
board('dungtau', 256, 96, '#f0ece0', [('DỪNG LẠI', 'arial', .42, '#c0241c', .5, .30), ('KHI CÓ TÀU', 'arial', .32, '#22211e', .5, .74)], ('#c0241c', 5)); board('chuy', 420, 80, '#f4f1e6', [('CHÚ Ý TÀU HỎA', 'arial', .56, '#22211e', .5, .5)], ('#22211e', 4))
board('ve', 300, 240, '#f2ead2', [('GIÁ VÉ VÀO CỬA', 'arial', .14, '#a5281f', .5, .14), ('NGƯỜI LỚN  4.000đ', 'arial', .12, '#22211e', .5, .40), ('TRẺ EM  2.000đ', 'arial', .12, '#22211e', .5, .60), ('MỞ CỬA 5h – 22h', 'arial', .10, '#1f4f8f', .5, .84)], ('#2c6b46', 6))
board('noiquy', 320, 420, '#2c6b46', [('NỘI QUY CÔNG VIÊN', 'arial', .075, '#f3efe4', .5, .08)], ('#e4dfcc', 6), lambda d, im: [d.rectangle([30, 74 + i * 24, 30 + (250 if i % 4 != 3 else 150), 82 + i * 24], fill='#d9e2d2') for i in range(13)])
board('soatve', 256, 72, '#f2ead2', [('SOÁT VÉ', 'arial', .56, '#a5281f', .5, .5)], ('#a5281f', 4)); board('gaxe', 300, 72, '#1f4f8f', [('TRÔNG GIỮ XE', 'arial', .50, '#ffffff', .5, .5)])
board('dapvit', 420, 150, '#e9d25a', [('BẾN ĐẠP VỊT', 'arial', .38, '#b1241b', .5, .30), ('30.000đ / 60 phút', 'arial', .24, '#1f4f8f', .5, .72)], ('#b1241b', 6)); board('tautn', 420, 150, '#d7422c', [('TÀU HỎA THIẾU NHI', 'arial', .28, '#ffe27a', .5, .32), ('VÉ 1 VÒNG HỒ', 'arial', .24, '#ffffff', .5, .72)], ('#ffe27a', 6))
board('kem', 256, 110, '#f4f1ea', [('KEM · SỮA CHUA', 'arial', .30, '#b1241b', .5, .30), ('NƯỚC GIẢI KHÁT', 'arial', .24, '#1f4f8f', .5, .72)], ('#1f4f8f', 4)); board('duquay', 360, 110, '#f1c33a', [('ĐU QUAY · TÀU LƯỢN', 'arial', .32, '#a31d15', .5, .5)], ('#a31d15', 6)); board('nhahang', 420, 110, '#7c1f18', [('NHÀ HÀNG THỐNG NHẤT', 'arial', .32, '#f0cf6a', .5, .36), ('CÀ PHÊ · GIẢI KHÁT', 'arial', .22, '#f0e8d4', .5, .76)]); board('dao', 420, 110, '#2c6b46', [('ĐẢO THỐNG NHẤT', 'arial', .42, '#f3efe4', .5, .5)], ('#f3efe4', 4)); board('dao2', 420, 110, '#2c6b46', [('ĐẢO HÒA BÌNH', 'arial', .42, '#f3efe4', .5, .5)], ('#f3efe4', 4))
board('quanghoa', 420, 96, '#8c1f17', [('CHÙA QUANG HOA', 'times', .56, '#f0cf6a', .5, .5)], ('#f0cf6a', 4)); board('thienquang', 420, 96, '#8c1f17', [('CHÙA THIỀN QUANG', 'times', .56, '#f0cf6a', .5, .5)], ('#f0cf6a', 4)); board('phaphoa', 420, 96, '#8c1f17', [('CHÙA PHÁP HOA', 'times', .56, '#f0cf6a', .5, .5)], ('#f0cf6a', 4))
board('hamkl', 900, 160, '#1f6f4a', [('DỰ ÁN PHÁT TRIỂN HẠ TẦNG GIAO THÔNG ĐÔ THỊ', 'arial', .20, '#ffffff', .5, .28), ('NÚT GIAO THÔNG KIM LIÊN', 'arial', .28, '#ffe27a', .5, .68)]); board('congtruong', 420, 120, '#e9e6dc', [('CÔNG TRƯỜNG', 'arial', .36, '#c0241c', .5, .32), ('KHÔNG PHẬN SỰ MIỄN VÀO', 'arial', .20, '#22211e', .5, .74)], ('#c0241c', 5))
def star(d, im): w, h = im.size; r = h * .30; p = []; [p.append((w / 2 + (r if i % 2 == 0 else r * .382) * np.sin(i * np.pi / 5), h / 2 - (r if i % 2 == 0 else r * .382) * np.cos(i * np.pi / 5))) for i in range(10)]; d.polygon(p, fill='#f6e02a')
board('co', 300, 200, '#d0201a', [], None, star)
ads = [('ad1', '#1d5fa8', 'SƠN HẢI ÂU', 'BỀN MÀU VỚI THỜI GIAN', '#ffffff', '#ffe27a'), ('ad2', '#c9372c', 'BÁNH KẸO HƯƠNG SEN', 'NGỌT NGÀO TÌNH THÂN', '#ffffff', '#ffe9b0'), ('ad3', '#e9e6dc', 'ĐIỆN TỬ SAO BIỂN', 'TIVI · TỦ LẠNH · MÁY GIẶT', '#1f3f7a', '#c0241c'), ('ad4', '#2f7f5a', 'TRÀ SEN HỒ TÂY', 'HƯƠNG VỊ HÀ NỘI', '#f4efd9', '#f0cf6a'), ('ad5', '#243a5e', 'NGÂN HÀNG THĂNG LONG', 'TIẾT KIỆM LÃI SUẤT CAO', '#f1c04a', '#ffffff')]
for n, bg, a, b, c1, c2 in ads: board(n, 900, 170, bg, [(a, 'mont', .44, c1, .5, .36), (b, 'arial', .20, c2, .5, .78)], None, lambda d, im: [d.polygon([(x, 170), (x + 60, 170), (x + 150, 0), (x + 90, 0)], fill=(255, 255, 255, 255) if False else tuple(min(255, int(v * 1.18) + 8) for v in im.getpixel((2, 2))[:3])) for x in range(-100, 900, 260)])
for n, s, bg, fg in (('b_vietin', 'NGÂN HÀNG CÔNG THƯƠNG', '#f2f2ef', '#1d5fa8'), ('b_ksan', 'KHÁCH SẠN', '#1f6f4a', '#ffffff'), ('b_bca', 'BỘ CÔNG AN', '#c0241c', '#f6e02a'), ('b_capital', 'CAPITAL TOWER', '#30363b', '#e6e3da'), ('b_mari', 'MARITIME BANK', '#f4f3ef', '#b8262c'), ('b_tnr', 'TNR TOWER', '#f4f3ef', '#1f5fa8'), ('b_viet2', 'VIETINBANK', '#f2f2ef', '#1d5fa8'), ('b_prime', 'PRIME CENTRE', '#4a4d50', '#e6e3da'), ('b_vincom', 'VINCOM CITY TOWERS', '#8f1d18', '#f4e3a0'), ('b_gelex', 'GELEX TOWER', '#20304a', '#e9e6dc'), ('b_dulich', 'CÔNG TY DU LỊCH ĐƯỜNG SẮT', '#1f4f8f', '#ffffff')): board(n, 640, 76, bg, [(s, 'arial', .56, fg, .5, .5)])
letters('dsvny', 'ĐƯỜNG SẮT VIỆT NAM', 'arial', 44, '#e8b93a', None, 0, 3); letters('b_truong', 'TRƯỜNG ĐẠI HỌC BÁCH KHOA HÀ NỘI', 'arial', 44, '#5b4632', None, 0, 4)
board('chay', 1024, 60, '#17120f', [('KÍNH CHÀO QUÝ KHÁCH · GA HÀ NỘI', 'arial', .62, '#ff3a26', .5, .5)], ('#3a332c', 3)); board('dhtg', 620, 110, '#1c2a55', [], ('#c9ccd4', 4), lambda d, im: [(d.ellipse([x - 28, 14, x + 28, 70], fill='#f4f2ea', outline='#8f9298', width=3), d.line([(x, 42), (x + 18 * np.cos(q), 42 + 18 * np.sin(q))], fill='#22211e', width=4), d.line([(x, 42), (x, 20)], fill='#22211e', width=2), text(d, (x, 88), s, font('arial', 13), '#e6e3da')) for x, s, q in zip(range(62, 620, 100), ('HÀ NỘI', 'TOKYO', 'BẮC KINH', 'MOSCOW', 'PARIS', 'NEW YORK'), (-2.2, -1.2, -1.7, 2.6, 1.6, .5))])
board('tet', 150, 520, '#c4261c', [(s, 'times', .062, '#f6d24a', .5, .16 + i * .115) for i, s in enumerate(('CHÚC', 'MỪNG', 'NĂM', 'MỚI', '✿', 'AN', 'KHANG'))], ('#f0c13a', 5)); board('lienvan', 560, 84, '#f0e6cd', [('PHÒNG KHÁCH ĐỢI TÀU LIÊN VẬN QUỐC TẾ', 'arial', .30, '#a5281f', .5, .34), ('WAITING HALL FOR INTERNATIONAL TRAIN', 'arial', .20, '#5c2a1e', .5, .72)], ('#a5281f', 3))
board('garan', 420, 70, '#c0241c', [('GÀ RÁN SAO MAI', 'mont', .52, '#ffffff', .5, .5)], None, lambda d, im: d.rectangle([0, 60, 420, 70], fill='#ffffff')); board('tcxemay', 420, 84, '#f2f2ef', [('GỬI HÀNG · XE MÁY THEO TÀU', 'arial', .34, '#1f4f8f', .5, .5)], ('#1f4f8f', 4)); board('ngunghut', 200, 84, '#f2f2ef', [('KHÔNG HÚT THUỐC', 'arial', .24, '#c0241c', .5, .5)], ('#c0241c', 5))
for n, s, bg in (('d19e', 'D19E-906', '#1f3f7a'), ('d12e', 'D12E-647', '#8c1f17'), ('d11h', 'D11H-321', '#8c1f17'), ('d9e', 'D9E-228', '#2f5a43')): board(n, 260, 64, bg, [(s, 'arial', .66, '#f4f1e6', .5, .5)], ('#f4f1e6', 4))
board('mung10', 150, 520, '#c4261c', [(s, 'times', .062 if len(s) > 3 else .10, '#f6d24a', .5, y) for s, y in (('10 - 10', .12), ('CHÀO', .30), ('MỪNG', .39), ('NGÀY', .48), ('GIẢI', .57), ('PHÓNG', .66), ('THỦ', .77), ('ĐÔ', .88))], ('#f0c13a', 5)); letters('mungxuan', 'MỪNG ĐẢNG MỪNG XUÂN', 'arial', 96, '#6e2622', '#d9d6cd', 7, 8); board('thudo', 1100, 108, '#b3231d', [('NHIỆT LIỆT CHÀO MỪNG KỶ NIỆM', 'times', .34, '#f3d25a', .5, .29), ('NGÀY GIẢI PHÓNG THỦ ĐÔ 10 - 10', 'times', .34, '#f3d25a', .5, .71)], ('#e8dcc0', 3))
def rays(d, im):
    w, h = im.size; cx, cy = w * .78, h * .20
    for k in range(36): a = k * np.pi / 18; d.polygon([(cx, cy), (cx + 2 * w * np.cos(a), cy + 2 * w * np.sin(a)), (cx + 2 * w * np.cos(a + .085), cy + 2 * w * np.sin(a + .085))], fill='#e9eef2')
    d.ellipse([cx - h * .15, cy - h * .15, cx + h * .15, cy + h * .15], fill='#c8261e', outline='#f0c83a', width=6); d.polygon([(cx + (h * .10 if i % 2 == 0 else h * .04) * np.sin(i * np.pi / 5), cy - (h * .10 if i % 2 == 0 else h * .04) * np.cos(i * np.pi / 5)) for i in range(10)], fill='#f6e02a')
    r = np.random.default_rng(31); [d.rectangle([w * (.30 + .042 * k), h * (.62 - .30 * r.random()), w * (.30 + .042 * k) + w * .032, h * .84], fill='#f4f3ee', outline='#7f97b8') for k in range(12)]
    for k, c in enumerate(('#8a3f2f', '#2f6f4a', '#31406f', '#b9822e')): x, y = w * (.06 + .065 * k), h * (.52 + .06 * (k % 2)); d.ellipse([x - h * .07, y - h * .09, x + h * .07, y + h * .07], fill='#e2b996'); d.polygon([(x - h * .13, h * .84), (x - h * .09, y + h * .08), (x + h * .09, y + h * .08), (x + h * .13, h * .84)], fill=c)
    d.rectangle([0, h * .84, w, h], fill='#8f1c17')
board('khauhieu', 860, 390, '#2f5fae', [('TẤT CẢ VÌ MỤC TIÊU DÂN GIÀU, NƯỚC MẠNH, XÃ HỘI DÂN CHỦ, CÔNG BẰNG, VĂN MINH', 'arial', .075, '#f6e02a', .5, .92)], ('#d9d4c6', 5), rays); board('thoatnuoc', 760, 106, '#274b93', [('DỰ ÁN THOÁT NƯỚC HÀ NỘI · GIAI ĐOẠN II', 'arial', .24, '#ffffff', .5, .24), ('TRẠM XỬ LÝ NƯỚC THẢI HỒ BẢY MẪU', 'arial', .27, '#ffffff', .5, .52)], None, lambda d, im: d.rectangle([0, 76, 760, 106], fill='#4d8f3a'))
# the park's main gate since the letters went, and the bus stand beside it as it was in 2010: its board, what the buses have over their windscreens
board('kinhchao', 1500, 94, '#2b84cf', [('CÔNG VIÊN THỐNG NHẤT KÍNH CHÀO QUÝ KHÁCH', 'anton', .52, '#eef4f8', .5, .5)])
def small(d, im):
    w, h = im.size; r = np.random.default_rng(12); d.rectangle([10, 10, 62, 62], fill='#1f4f9f'); d.text((22, 12), 'P', font=font('arial', 44), fill='#ffffff')
    for i in range(4):
        x = 16 + i * (w - 24) // 4; d.rectangle([x, 128, x + (w - 60) // 4, 330], outline='#b9871f', width=2); text(d, (x + (w - 60) / 8, 112), f'TUYẾN SỐ {(11, 40, 43, 52)[i]}', font('arial', 19), '#1f3f7a')
        for j in range(9): d.rectangle([x + 10, 142 + j * 20, x + 10 + int(r.uniform(.55, .92) * (w - 60) / 4), 147 + j * 20], fill='#b3591f' if j % 4 == 0 else '#8a6a24')
board('diemdo', 780, 470, '#e8b61e', [('SỞ GIAO THÔNG VẬN TẢI HÀ NỘI', 'arial', .050, '#1f4f9f', .54, .065), ('ĐIỂM ĐỖ XE BUÝT CÔNG VIÊN THỐNG NHẤT', 'arial', .066, '#b1241b', .54, .150), ('GIÁ TEM VÉ THÁNG · 1 TUYẾN · LIÊN TUYẾN', 'arial', .045, '#b1241b', .5, .755), ('TIÊU CHÍ PHỤC VỤ', 'arial', .050, '#b1241b', .5, .835), ('XE CHẠY ĐÚNG TUYẾN · ĐÓN TRẢ KHÁCH ĐÚNG ĐIỂM DỪNG', 'arial', .040, '#1f4f9f', .5, .905)], ('#c79a1c', 5), small)
for n, s in ((11, 'CV THỐNG NHẤT - ĐH NÔNG NGHIỆP'), (40, 'CV THỐNG NHẤT - NHƯ QUỲNH'), (43, 'CV THỐNG NHẤT - ĐÔNG ANH'), (52, 'CV THỐNG NHẤT - LỆ CHI')): board(f'bus{n}', 420, 62, '#1f56a8', [(s, 'arial', .42, '#ffffff', .57, .5)], None, lambda d, im, n=n: (d.ellipse([8, 6, 58, 56], fill='#f4f3ee'), text(d, (33, 31), str(n), font('arial', 32), '#c0241c')))
board('caycanh', 640, 92, '#2c6b46', [('HOA · CÂY XANH · CÂY CẢNH', 'arial', .50, '#f2efe0', .5, .5)], ('#d9c98a', 5)); board('trongxe', 520, 52, '#2b5ea6', [('ĐIỂM TRÔNG GIỮ Ô TÔ NGÀY VÀ ĐÊM', 'arial', .56, '#ffffff', .5, .5)])
def lit(d, im): w, h = im.size; d.rectangle([0, 0, w, h * .30], fill='#f0b81e'); d.rounded_rectangle([14, 14, 56, 60], 6, fill='#b1241b'); d.rectangle([20, 22, 50, 40], fill='#f0b81e'); [(d.ellipse([12, h * .37 + i * 27, 28, h * .37 + 16 + i * 27], outline='#ffffff', width=2), d.rectangle([36, h * .37 + 4 + i * 27, 36 + [118, 150, 96, 138, 124, 146][i], h * .37 + 11 + i * 27], fill='#e6f2f8')) for i in range(6)]
board('dungbuyt', 210, 280, '#1f8fc4', [('ĐIỂM DỪNG', 'arial', .105, '#b1241b', .62, .09), ('XE BUÝT', 'arial', .105, '#b1241b', .62, .215)], None, lit)
out = [(n, im.resize((max(2, int(im.size[0] * .72)), max(2, int(im.size[1] * .72))), Image.LANCZOS)) for n, im in out]
# tallest first, each as high up as it finds room
W, H = 2048, 3072; sh = Image.new('RGBA', (W, H), (128, 128, 128, 0)); J = {}; sky = np.full(W, 4)
# two posters for the lit boxes on the walk by the lake (whose they were: not kept; these are made up)
def glass_(d, im): w, h = im.size; d.polygon([(w * .30, h * .42), (w * .70, h * .42), (w * .64, h * .84), (w * .36, h * .84)], fill='#c98a2e'); d.polygon([(w * .30, h * .42), (w * .70, h * .42), (w * .69, h * .50), (w * .31, h * .50)], fill='#f3ead2'); d.line([(w * .56, h * .30), (w * .50, h * .80)], fill='#d9413a', width=6); [d.rounded_rectangle([w * a, h * b, w * a + 30, h * b + 30], 6, fill='#e6c58a') for a, b in ((.38, .55), (.52, .60), (.42, .68))]
def boat(d, im): w, h = im.size; d.rectangle([0, h * .62, w, h], fill='#2f86a8'); [d.ellipse([w * a - r, h * .62 - r * 1.5, w * a + r, h * .62 + r * .6], fill='#3f7a5a') for a, r in ((.10, 44), (.34, 34), (.92, 58))]; d.polygon([(w * .40, h * .72), (w * .80, h * .72), (w * .74, h * .78), (w * .46, h * .78)], fill='#7a4a2c'); [d.polygon([(w * a, h * .70), (w * a, h * b), (w * (a + .13), h * .68)], fill='#c9622e') for a, b in ((.47, .52), (.61, .46))]
board('hop1', 240, 400, '#f0b13c', [('TRÀ ĐÁ', 'mont', .13, '#8c2318', .5, .11), ('mát cả mùa hè', 'arial', .06, '#5a2a14', .5, .22)], None, glass_); board('hop2', 240, 400, '#9fd0e4', [('DU LỊCH', 'mont', .10, '#1d4f7a', .5, .10), ('BIỂN ĐẢO', 'mont', .10, '#1d4f7a', .5, .20), ('khởi hành mỗi tuần', 'arial', .05, '#1d4f7a', .5, .30)], None, boat)
for n, im in sorted(out, key=lambda q: -q[1].size[1]):
    w, h = im.size; X = range(4, W - w - 6, 4); y, x = min((int(sky[x:x + w + 8].max()), x) for x in X)
    if y + h > H - 4: raise SystemExit('the sheet is full')
    sh.paste(im, (x, y)); sky[max(0, x - 4):x + w + 8] = y + h + 8; J[n] = [round(x / W, 5), round(y / H, 5), round((x + w) / W, 5), round((y + h) / H, 5), round(w / h, 4)]
bot = min(H, (int(sky.max()) + 255) // 256 * 256); sh = sh.crop((0, 0, W, bot)); J = {n: [a, round(b * H / bot, 5), c, round(d * H / bot, 5), r] for n, (a, b, c, d, r) in J.items()}
D = '../../world/khu/'; sh.save(D + 'signs.webp', quality=82, method=6, exact=True); json.dump(J, open(D + 'signs.json', 'w')); print(len(J), 'signs', sh.size, os.path.getsize(D + 'signs.webp') // 1000, 'kB'); Image.alpha_composite(Image.new('RGBA', sh.size, '#777777'), sh).convert('RGB').resize((1400, 1400 * bot // W)).save('/tmp/signs.jpg', quality=85)
