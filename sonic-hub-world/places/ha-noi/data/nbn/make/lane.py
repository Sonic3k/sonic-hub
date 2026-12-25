"""ngõ 294 Đội Cấn, from the street to the school's gate, in the school's own metres (school.here: x east along the lane, z south, 0 the north-eastern corner of the two-storey block): from the two posts at the street
some forty metres south between the grey house and Café Ngọc to the bend, then west to the gate between z -0.5 and 5.4 (that stretch house by house: row14.py).
era 14: out of his pictures of 1/3/2014, sizes from them, checked on pictures from the air and on the street pictures of 2014 and 2017; era 11: the same, without the festival and the monument; era 98: the same plots, lower and older (no picture is known: guessed)"""
from houses import *; import houses as _h, school, row14; from row14 import leaf, face
# The lane from the bend to the street: where its sides stand, in the school's own metres. His first four pictures of March 2014 solved together, laid on two satellite pictures that lean
# opposite ways and on two street panoramas of 2017. It is no straight passage: 3.7 m wide where the school's lane meets it, 7 m by the café, and it narrows again between two posts at the street
S0, S1 = (48.40, -1.10), (49.30, -17.45)                                       # west: the stone house's front from the bend to its end
N4, N2, NX = (49.75, -17.60), (50.07, -22.20), (50.35, -26.00)                   # no. 4, no. 2, the grey house's beginning
G0_, G1_, C1 = (50.45, -26.00), (50.45, -34.35), (50.30, -40.42)                 # the grey house, 296's long side, its corner on the street
H0, Y1, CF = (52.36, -4.41), (54.87, -14.70), (55.84, -18.70)                    # east: the shop at the bend, the yellow houses, Café Ngọc's corner
CE, OE = (68.60, -17.56), (68.95, -20.46)                                      # the far end of the side way: its south side, its north side
O0, O1 = (56.80, -21.50), (56.90, -31.70)                                      # the old house
FW, FE = (57.60, -31.90), (70.14, -30.65)                                      # the two houses that stand back from the street
PX, PZ, PT, PG, PE = 51.50, -39.30, -2.9, .142, (4.27, .16)                      # the posts at the street: the western one's middle, how they are turned, the ground there; the eastern one from it
def mouth(k): return k.at(PX, PG, PZ, ry=PT)                                   # the posts' own metres: x to the east, −z out to the street
def rise(z): t = np.clip((-30.5 - np.asarray(z, float)) / 7.2, 0, 1); return .003 + (PG - .003) * t * t * (3 - 2 * t)       # the lane goes up a hand's breadth to the street's walk
def along(a, b, d): a, b = np.array(a), np.array(b); return tuple(a + (b - a) * d / np.linalg.norm(b - a))
def nside(k, x0, z): return k.at(x0, 0, z)                                     # houses of the north side look south: x to the east
def sside(k, x1, z): return k.at(x1, 0, z, ry=180)                             # houses of the south side look north: x to the west
def sides(k, W, H, col='greywash#d2c9b8', D=10, z=0, roof=True, which='lr'):
    """what closes a house beside its front: two long walls, the back, the roof"""
    for x, sg, n in ((0, -1, 'l'), (W, 1, 'r')):
        if n in which: skin(k, [(x, 0, z), (x, 0, -D), (x, H, -D), (x, H, z)], None, (x + sg * 9, 3, -3), col, 6)
    skin(k, [(0, 0, -D), (W, 0, -D), (W, H, -D), (0, H, -D)], None, (0, 3, -D - 9), col, 3)
    if roof: k.quad((0, H, z), (W, H, z), (W, H, -D), (0, H, -D), 'concrete#a8a49a', lm=3)
def boards(SG):
    Y, R, B, T_ = '#efbb3c', '#c4262c', '#24407e', '#1f7f78'
    SG.add('gate', 3.28, .75, [('t', 'TRƯỜNG TIỂU HỌC', 'black', '#e9d890', .575, .215, .145, 'c', .44), ('t', 'NGUYỄN BÁ NGỌC', 'black', Y, .575, .545, .285, 'c', .78), ('t', 'UBND QUẬN BA ĐÌNH', 'sans', '#d9cf96', .095, .13, .062, 'c', .16), ('t', 'PHÒNG GD&ĐT', 'sans', '#d9cf96', .095, .225, .062, 'c', .12), ('t', 'ĐC: 18 NGÕ 294 ĐỘI CẤN', 'sans', '#e6d67c', .150, .875, .085, 'c', .27), *[('l', p, Y, .020) for p in ([(.055, .70), (.055, .42), (.075, .36), (.098, .43), (.121, .36), (.141, .42), (.141, .70), (.121, .63), (.098, .71), (.075, .63), (.055, .70)], [(.098, .43), (.098, .71)], [(.112, .60), (.150, .32)], [(.106, .62), (.112, .60)])]], bg='#1f6f63', px=210)
    pl = lambda t, w, u=None: [('f', .05, .03, '#d8dfe8'), ('t', t, 'sans', '#eef2f6', .5, .36 if u else .5, .34 if u else .56)] + ([('t', u, 'sans', '#eef2f6', .5, .74, .20)] if u else [])
    SG.add('n18', .20, .14, pl('18', 0), bg='#1d3f86', px=300); SG.add('n10', .22, .16, pl('10', 0), bg='#33455c', px=300); SG.add('n14', .27, .13, pl('14', 0), bg='#4a6aa8', px=260); SG.add('n8', .22, .16, pl('8', 0), bg='#33455c', px=300); SG.add('n4', .22, .16, pl('4', 0), bg='#2a4a80', px=300); SG.add('n296', .28, .19, pl('296', 0), bg='#1d3f86', px=300)
    SG.add('ngach', .44, .24, pl('NGÁCH 294/8', 0, 'PHỐ ĐỘI CẤN'), bg='#1d2f66', px=300); SG.add('ngo', .46, .28, pl('NGÕ 294', 0, 'PHỐ ĐỘI CẤN'), bg='#1d3f86', px=300)
    SG.add('noiquy', .66, 1.02, [('t', 'NỘI QUY', 'sans', '#e6efe9', .5, .10, .055), ('t', 'TRƯỜNG TIỂU HỌC NGUYỄN BÁ NGỌC', 'sans', '#e6efe9', .5, .18, .030, 'c', .84), ('rows', .10, .27, .92, .90, 12, '#cfe0d8', 4)], bg='#24584e', px=170)
    SG.add('nqth', .84, .94, [('f', .03, .010, '#dfe8e2'), ('t', 'NỘI QUY TRƯỜNG HỌC', 'serif', '#eef3ee', .5, .11, .065, 'c', .8), ('t', 'ĐỐI VỚI KHÁCH VÀ PHỤ HUYNH KHI ĐẾN TRƯỜNG', 'sans', '#e6efe9', .5, .20, .028, 'c', .82), ('rows', .10, .27, .92, .88, 11, '#dfe8e2', 4)], bg='#1f4236', px=190)
    SG.add('gate11', 3.28, .75, [('t', 'TRƯỜNG TIỂU HỌC', 'sans', '#5a6aa8', .54, .16, .15), ('t', 'NGUYỄN BÁ NGỌC', 'sans', '#c2202c', .54, .50, .30, 'c', .74), ('r', 0, .80, 1, 1, '#2a3f8f'), ('t', '18 NGÕ 294 ĐỘI CẤN', 'sans', '#eef0f6', .18, .90, .10), ('e', .085, .36, .19, .19, '#2a3f8f'), ('e', .085, .36, .15, .15, '#f2f2f2'), ('p', [(.070, .42), (.085, .24), (.100, .42)], '#c2202c')], bg='#f1f1ee', px=190)
    SG.add('bia', .34, .42, [('f', .012, .012, '#4a4334'), *[('e', x, y, rx, ry, c) for x, y, rx, ry in ((.10, .10, .062, .050), (.27, .075, .070, .040), (.50, .095, .085, .062), (.73, .075, .070, .040), (.90, .10, .062, .050), (.085, .27, .040, .070), (.085, .45, .040, .070), (.085, .63, .040, .070), (.085, .80, .040, .060), (.915, .27, .040, .070), (.915, .45, .040, .070), (.915, .63, .040, .070), (.915, .80, .040, .060), (.24, .935, .080, .036), (.50, .940, .090, .036), (.76, .935, .080, .036)) for rx, ry, c in ((rx, ry, '#4c4537'), (rx * .62, ry * .62, '#1d1c1c'), (rx * .28, ry * .28, '#4c4537'))], ('r', .165, .175, .835, .875, '#2c2b2d'), ('t', 'ĐÌNH LÀNG', 'sans', '#94804f', .5, .43, .085, 'c', .56), ('t', 'KIM MÃ THƯỢNG', 'sans', '#94804f', .5, .64, .085, 'c', .60)], bg='#1b1a1b', px=330)
    SG.add('khong', .84, 1.02, [('t', 'THỰC HIỆN NẾP SỐNG', 'sans', '#f2e2cc', .5, .10, .055, 'c', .86), ('rows', .10, .15, .90, .23, 2, '#eed8bc', 4), ('t', 'KHÔNG:', 'sans', '#f4ead8', .255, .56, .075, 'c', .35), ('rows', .44, .34, .92, .78, 5, '#eed8bc', 9), ('rows', .10, .87, .90, .93, 1, '#e2b04a', 5)], bg='#a83a22', px=170)
    SG.add('tb1', 1.05, 1.05, [('t', 'KẾ HOẠCH TUẦN', 'sans', '#c0504a', .5, .10, .06), ('rows', .08, .20, .92, .9, 11, '#a9a39a', 6)], bg='#efece4', px=110); SG.add('tb2', 1.05, 1.05, [('t', 'GƯƠNG NGƯỜI TỐT', 'sans', '#c0504a', .5, .09, .055), ('t', 'VIỆC TỐT', 'sans', '#c0504a', .5, .17, .055), ('r', .10, .27, .34, .50, '#b9b2a4'), ('r', .10, .58, .34, .81, '#b9b2a4'), ('rows', .40, .27, .92, .9, 9, '#a9a39a', 8)], bg='#efece4', px=110)
    SG.add('nau', .78, 1.05, [('f', .03, .012, '#e6cfa8'), ('t', 'THÔNG BÁO', 'sans', '#f2e6cc', .5, .13, .075), ('rows', .12, .25, .88, .88, 8, '#e2cba4', 12)], bg='#8e3a22', px=150)
    SG.add('gdtx', 2.02, .92, [('f', .012, .012, '#e6f0ee'), ('t', 'SỞ GD&ĐT HÀ NỘI', 'sans', '#eef4f2', .165, .13, .072, 'c', .25), ('t', 'TRUNG TÂM GDTX BA ĐÌNH', 'anton', '#ffffff', .5, .38, .245, 'c', .92), ('p', [(.30, .67), (.365, .56), (.365, .61), (.62, .61), (.62, .74), (.365, .74), (.365, .79)], '#f4f2ec'), ('t', '10M RẼ TRÁI', 'sans', R, .492, .675, .092, 'c', .24), ('t', 'ĐC: SỐ 1, NGÕ 294 ĐỘI CẤN', 'sans', '#eef4f2', .24, .89, .062, 'c', .40)], bg='#23807f', px=230)
    SG.add('gdtxgate', 3.4, .78, [('t', 'SỞ GIÁO DỤC VÀ ĐÀO TẠO HÀ NỘI', 'sans', '#6a7a9a', .5, .16, .10), ('t', 'TRUNG TÂM GIÁO DỤC THƯỜNG XUYÊN BA ĐÌNH', 'sans', '#d23a3a', .5, .52, .24, 'c', .95), ('t', 'SỐ 1 NGÕ 294 PHỐ ĐỘI CẤN - Q. BA ĐÌNH', 'sans', '#6a7a9a', .5, .86, .10)], bg='#f0f0ea', px=120)
    SG.add('hoi', 4.65, .82, [('r', 0, 0, 1, .02, '#e8e0dc'), ('r', 0, .98, 1, 1, '#e8e0dc'), ('t', 'KÍNH CHÀO QUÝ KHÁCH', 'serif', '#e9d85a', .47, .28, .27, 'c', .60), ('t', 'LỄ HỘI TRUYỀN THỐNG ĐÌNH LÀNG KIM MÃ THƯỢNG', 'serif', '#e9d85a', .5, .70, .30, 'c', .96)], bg='#d2202a', px=190)
    SG.add('dinh', .70, .62, [('f', .035, .010, '#c9a24a'), ('f', .070, .006, '#a8863c'), *[('e', x, y, rx, ry, '#c9a24a') for x, y, rx, ry in ((.50, .115, .035, .035), (.36, .13, .085, .020), (.64, .13, .085, .020), (.28, .165, .050, .016), (.72, .165, .050, .016), (.085, .10, .035, .012), (.915, .10, .035, .012), (.085, .90, .035, .012), (.915, .90, .035, .012))], ('e', .50, .115, .018, .018, '#1c1a18'), ('t', 'DI TÍCH LỊCH SỬ VĂN HOÁ', 'sans', '#d8b45a', .5, .33, .066, 'c', .74), ('t', 'ĐÌNH KIM MÃ THƯỢNG', 'serif', '#e9b84a', .5, .50, .135, 'c', .84), ('t', 'ĐÃ XẾP HẠNG', 'sans', '#d8b45a', .5, .66, .066), ('t', 'NGÀY 28 THÁNG 1 NĂM 2011', 'sans', '#d8b45a', .5, .79, .058, 'c', .66)], bg='#17150f', px=300)
    SG.add('giay', .20, .28, [('r', .08, .08, .92, .24, '#4a5a9a'), ('rows', .10, .32, .90, .92, 7, '#5a5a5a', 11)], bg='#ece9e2', px=130); SG.add('so3', .50, .62, [('t', '3', 'sans', '#1f3f86', .5, .24, .40), ('rows', .10, .52, .90, .92, 4, '#c0504a', 7)], bg='#eef0f2', px=150); SG.add('photo1', 2.9, 1.16, [('t', 'IN', 'serif', '#26368a', .125, .30, .27), ('t', 'PHOTO COPY', 'serif', R, .625, .235, .30, 'c', .70), ('t', 'MÀU', 'serif', '#26368a', .135, .70, .27, 'c', .22), ('t', 'ĐÓNG XÉN SỔ SÁCH, SCAN ẢNH', 'sans', '#3a3a34', .455, .48, .075, 'c', .36), ('t', 'ĐÓNG GÁY XOẮN, ÉP PLASTIC', 'sans', '#3a3a34', .445, .62, .075, 'c', .36), ('t', 'MẠ CHỮ VÀNG', 'sans', '#3a3a34', .40, .76, .075), ('t', 'A0 - A4', 'serif', R, .81, .66, .30, 'c', .32), ('r', 0, .90, 1, 1, '#2a4a9a'), ('t', 'BA ĐÌNH - HÀ NỘI', 'sans', '#e8ecf4', .25, .95, .05)], bg='#e2d27a', px=150)
    SG.add('photo2', .80, 1.87, [('r', 0, 0, 1, .06, '#2a4a9a'), ('t', 'PHOTO', 'serif', R, .5, .13, .075, 'c', .84), ('t', 'COPY', 'serif', R, .5, .24, .075, 'c', .72), ('t', 'IN MÀU', 'serif', '#26368a', .5, .39, .085, 'c', .86), ('t', 'ĐÓNG XÉN', 'sans', '#7aa85a', .5, .53, .050), ('t', 'SỔ SÁCH', 'sans', '#7aa85a', .5, .63, .050), ('t', 'ĐÓNG GÁY XOẮN', 'sans', '#2a3a86', .5, .75, .044, 'c', .92), ('t', 'ÉP PLASTIC', 'sans', '#2a3a86', .5, .85, .044), ('r', 0, .925, 1, 1, '#2a4a9a')], bg='#ecdf8e', px=150);
    SG.add('photo3', .72, 1.92, [('r', 0, 0, 1, .06, '#4a9ad8'), ('t', 'PHOTO', 'sans', R, .5, .115, .052), ('t', 'COPPY', 'sans', R, .5, .19, .052), ('t', 'IN MÀU', 'sans', '#3a8ad0', .5, .265, .050), ('t', 'A0', 'serif', R, .5, .39, .125), ('p', [(.5, .47), (.56, .495), (.52, .495), (.52, .525), (.56, .525), (.5, .55), (.44, .525), (.48, .525), (.48, .495), (.44, .495)], '#3a4a5a'), ('t', 'A4', 'serif', R, .5, .64, .125), ('t', 'ĐÓNG GÁY XOẮN', 'sans', '#3a6ab0', .5, .765, .034, 'c', .9), ('t', 'SCAN ẢNH', 'sans', '#3a6ab0', .5, .835, .036), ('t', 'ĐÓNG XÉN SỔ SÁCH', 'sans', R, .5, .90, .034, 'c', .92), ('r', 0, .94, 1, 1, '#4a9ad8')], bg='#f3e234', px=130)
    SG.add('xoi', .60, .86, [('t', 'Hoà Béo', 'ital', '#3a7ac0', .5, .13, .09), ('t', 'XÔI NÓNG', 'sans', R, .5, .37, .115), ('t', 'BÁNH MỲ', 'sans', R, .5, .59, .115), ('t', 'PATE', 'sans', R, .5, .81, .115)], bg='#f0eeea', px=170)
    SG.add('xoi2', .54, .62, [('e', .42, .10, .23, .068, '#2f3f7e'), ('t', 'HOÀ BÉO', 'sans', '#f0eeea', .42, .10, .062), ('t', 'X', 'serif', R, .13, .30, .17), ('t', 'Ô', 'serif', R, .13, .52, .17), ('t', 'I', 'serif', R, .13, .72, .17), ('r', .235, .22, .25, .80, R), ('t', 'GIÒ CHẢ', 'serif', R, .62, .30, .145, 'c', .66), ('t', 'TRỨNG THỊT', 'serif', '#2f8a4a', .62, .51, .135, 'c', .70), ('t', 'GÀ XÀO', 'serif', '#2a3a86', .61, .71, .145, 'c', .62), ('t', 'BÁNH MỲ PATÊ', 'sans', R, .5, .91, .085, 'c', .92)], bg='#efede6', px=300)
    SG.add('truyen', 2.9, .48, [('t', 'CHO  THUÊ  TRUYỆN', 'serif', '#f0c63e', .42, .47, .54, 'c', .70), ('r', .86, .06, .975, .80, '#dfe6ee'), ('t', 'NGUYÊN LIỆU', 'sans', '#3a5a9a', .918, .20, .10, 'c', .10), ('rows', .87, .36, .965, .74, 3, '#5a6a9a', 6)], bg='#6a5c52', px=170); SG.add('cafe', .72, .60, [('f', .04, .03, '#e8e0d8'), ('t', 'Cafe', 'mont', '#f0e8e0', .36, .30, .26), ('t', 'Ngọc', 'mont', '#f0e8e0', .55, .72, .26), ('e', .78, .32, .11, .06, '#f0e8e0'), ('t', 'Wifi', 'sans', '#e8c23a', .80, .52, .11)], bg='#7a2a32', px=200)
    SG.add('sua', 5.2, .42, [('t', 'NƯỚC MÍA SIÊU SẠCH  -  SỮA NGÔ  -  SỮA CHUA THẠCH', 'black', '#eaf4e4', .53, .64, .36, 'c', .90)], bg='#3f9a55', px=110); SG.add('menu', 1.0, .63, [('r', 0, 0, 1, .34, '#3f9a55'), ('t', 'ĐỒ UỐNG - ĐỒ ĂN NHANH', 'mont', '#f4f8f0', .5, .17, .11), ('rows', .06, .42, .48, .92, 7, '#8a5a4a', 3), ('rows', .54, .42, .94, .92, 7, '#5a7a5a', 5)], bg='#eef0e6', px=130)
    SG.add('vanxuan', .9, .62, [('t', 'VẠN XUÂN', 'black', Y, .5, .36, .26), ('t', 'DỊCH VỤ BẢO VỆ', 'sans', '#f4eee0', .5, .72, .12)], bg='#c2262c', px=140); SG.add('kem', .42, .62, [('t', 'Kem', 'ital', '#2a3a86', .5, .14, .13), ('rows', .1, .28, .9, .92, 7, '#4a5a8a', 9)], bg='#eeeade', px=170)
    SG.add('nuoc', .42, .62, [('r', 0, 0, 1, .60, '#cfe6f3'), ('p', [(.20, .16), (.80, .05), (.84, .23), (.24, .34)], '#2f7fc4'), ('t', 'THẠCH SỮA CHUA', 'black', '#ffd23a', .52, .20, .07, 'c', .5), ('e', .17, .10, .12, .045, '#c62a22'), ('p', [(.14, .42), (.44, .36), (.50, .56), (.22, .62)], '#c8282e'), ('p', [(.56, .38), (.86, .42), (.78, .62), (.52, .56)], '#c8282e'), ('e', .33, .49, .08, .05, '#f3ead8'), ('e', .68, .50, .08, .05, '#f3ead8'), ('r', 0, .62, 1, .77, '#5aa63e'), ('t', 'MÁT LẠNH', 'black', '#f4f6ee', .5, .695, .08), ('r', 0, .77, 1, 1, '#b5301f'), ('rows', .1, .83, .9, .95, 2, '#f0d8c8', 4)], bg='#cfe6f3', px=210); SG.add('hd98', 2.4, .5, [('t', 'TẠP HOÁ', 'serif', '#f0e8c8', .5, .5, .55)], bg='#7a2a24', px=100); SG.add('gate98', 3.1, .62, [('t', 'TRƯỜNG TIỂU HỌC', 'serif', '#b3202a', .5, .26, .24), ('t', 'NGUYỄN BÁ NGỌC', 'serif', '#b3202a', .5, .68, .38)], bg='#eee6cc', px=150)
    boards2(SG)
def boards2(SG):
    SG.add('tonghop', 5.2, .95, [('t', 'CÔNG TY CỔ PHẦN TỔNG HỢP', 'black', '#1d3f86', .54, .40, .30, 'c', .84), ('t', 'NHÀ PHÂN PHỐI CHÍNH THỨC', 'sans', '#2a4f96', .54, .78, .15), ('e', .07, .45, .045, .26, '#2a5fa8')], bg='#a9cfe4', px=130)
    SG.add('tpl', 6.2, 1.0, [('t', 'VĂN PHÒNG THỪA PHÁT LẠI', 'black', '#f3c83a', .52, .38, .36, 'c', .9), ('r', 0, .80, 1, 1, '#24407e')], bg='#c4262c', px=120)
def lane_floor(k, era, m):
    """the lane's own floor from the bend to the street, between its two sides; before the posts it goes up to the street's walk and out over it to the kerb"""
    L, R = [(48.0, -.95), (48.9, -17.5), (49.35, -17.6), (50.0, -26.0), (50.1, -30.5)], [(54.6, -.35), (52.9, -4.6), (55.3, -14.7), (56.3, -18.4), (69.1, -17.25), (69.1, -20.8), (57.15, -21.85), (57.3, -30.5)]
    H = [(50.35, -5.6), (51.7, -13.4), (53.3, -24.6)]; flat(k, L[::-1] + R, .003, m, lm=10, holes=[[(x - .28, z - .28), (x + .28, z - .28), (x + .28, z + .28), (x - .28, z + .28)] for x, z in H]); [k.box(x - .3, .001, z - .3, x + .3, .010, z + .3, 'concrete#8e8a80', lm=0) for x, z in H]
    xl, xr = (lambda z: np.interp(-z, [0, 1.1, 17.4, 26., 34.], [48.3, 48.4, 49.3, 50.4, 50.45])), (lambda z: np.interp(-z, [0, 4.4, 14.7, 18.7, 21.6, 31.], [53.2, 52.4, 54.9, 55.9, 56.8, 56.9]))
    for z in np.arange(-3., -30., -3.2): k.quad((xl(z), .0045, z + .012), (xr(z), .0045, z + .012 + .02), (xr(z), .0045, z - .012 + .02), (xl(z), .0045, z - .012), 'mt#5e5a52', lm=0)
    # … up to the street's walk: the part between the houses, then the strip of cement that runs out between the posts to the kerb, tiles on either side of it
    zs = np.linspace(-30.5, -37.7, 9); W = lambda z: np.interp(-z, [30.5, 34.4, 37.7], [50.1, 50.15, 50.1]); E = lambda z: np.interp(-z, [30.5, 31.7, 32., 37.7], [57.3, 57.3, 57.15, 57.15])
    P = np.array([[(W(z) + (E(z) - W(z)) * u, float(rise(z)), z) for u in np.linspace(0, 1, 7)] for z in zs]); k.net(P, m, 10, uv=np.stack([P[..., 0], -P[..., 2]], -1)); tl = 'hexpave' if era != '98' else 'pave#b9b0a0'
    flat(k, [(51.95, -37.7), (56.0, -37.7), (56.0, -43.35), (51.95, -43.3)], PG, m, lm=12); flat(k, [(50.1, -37.7), (51.95, -37.7), (51.95, -43.3), (50.4, -43.1), (45.6, -42.7), (45.6, -40.0), (50.1, -40.0)], PG, tl, lm=12); flat(k, [(56.0, -37.7), (58.25, -37.7), (58.25, -41.0), (56.0, -43.35)], PG, tl, lm=10)
    F = [(57.15, -31.95), (70.2, -30.7), (70.2, -31.6), (67.7, -31.9), (67.4, -33.6), (61.7, -35.9), (58.25, -36.2), (58.25, -37.7), (57.15, -37.7)]; flat(k, F, .13, tl, lm=9)
    for a, b in zip(zs[:-1], zs[1:]):
        if a <= -31.4: skin(k, [(57.15, float(rise(a)), a), (57.15, .13, a), (57.15, .13, b), (57.15, float(rise(b)), b)], None, (0, .1, -34), 'concrete#b4ada0', 4)
def ground14(k, era):
    """the lane's floor: grey cement laid in slabs, drains with lids, wet in places"""
    m = 'lanecem' if era != '98' else 'lanecem#cfc3ae'; A = [(26.95, -.38), (29.76, -.26), (32.55, -.26), (35.4, -.14), (39.2, -.14), (39.2, -.84), (43.2, -1.18), (47.3, -1.18), (47.6, -1.25), (54.2, -.4), (62, 1.6), (62, 4.6), (50.8, 4.9), (50.8, 12), (47.8, 12), (47.6, 4.24), (44.0, 4.24), (44.0, 4.34), (40.5, 4.30), (26.95, 4.30)]
    if era == '98': flat(k, A, .0, m, lm=10)
    else: flat(k, A[:7] + [(47.3, -1.18), (47.3, 4.24)] + A[-4:], .0, 'nenngo', lm=12, off=(-26.95, 4.51)); flat(k, [(47.3, -1.18)] + A[8:16] + [(47.3, 4.24)], .0, m, lm=10)
    corner(k, era)
    lane_floor(k, era, m)
    if era == '98': [k.box(x - .003, .001, .3, x + .003, .003, 3.9, 'mt#55524b', lm=0) for x in np.arange(29., 47., 3.1)]; k.box(27.2, .001, 1.96, 47., .003, 1.966, 'mt#55524b', lm=0)
def gate_at(k): return k.at(26.33, 0, 3.70, ry=90)                             # the gate's own metres, seen from the lane: x to the right, 0 the left pillar's inner corner … 2.30 … 2.80 the right pillar; z out toward the lane. It stands square with the lane (four pictures of the board over it say so to a degree)
def skin_cap(k, x, z, m):
    """the blunt pyramid of plaster on a pillar, as it was before the sign of 2014 was put up"""
    with k.at(x, 2.21, z):
        for r in range(4):
            with k.at(ry=90 * r): k.quad((-.175, 0, .175), (.175, 0, .175), (.115, .27, .115), (-.115, .27, .115), m, lm=8)
        k.quad((-.115, .27, .115), (.115, .27, .115), (.115, .27, -.115), (-.115, .27, -.115), m, lm=6)
def gate(k, SG, era):
    """the school's gate: two square pillars, the board over them on two iron stands, two leaves of green sheet swung in, spikes on top of them"""
    y_ = {'98': 'stucco#e9dcb8', '11': 'stucco#e0ba7a', '14': 'stucco#e2be80'}[era]; g = {'98': 'mt#3a6a58', '11': 'mt#1f4236', '14': 'mt#24483e'}[era]
    with gate_at(k):
        for x0, x1 in ((-.48, 0), (2.30, 2.80)): k.box(x0, 0, -.48, x1, 2.17, 0, y_, lm=22, skip='y'); k.box(x0 - .02, 2.17, -.50, x1 + .02, 2.215, .02, 'mt#8a7a5a', lm=6); m_ = (x0 + x1) / 2; era == '14' or skin_cap(k, m_, -.24, y_)
        for x in (-.24, 2.55): k.box(x - .03, 2.2, -.27, x + .03, 3.3, -.21, 'mt#4a3a30', lm=0); k.box(x - .10, 2.21, -.34, x + .10, 2.26, -.14, 'mt#6a5a48', lm=0)
        with k.at(-.36, 2.62 if era != '11' else 2.47, -.17): SG.put(k, {'98': 'gate98', '11': 'gate11', '14': 'gate'}[era], .0, 0, 0, w=3.28, h=.75, lm=26, thick=.05, side='mt#4a5a54')
        with k.at(2.48, 1.74, .004): SG.put(k, 'n18', 0, 0, 0, lm=0, thick=.005)
        if era != '98':
            with k.at(2.40, 1.265, .004): SG.put(k, 'bia', 0, 0, 0, w=.318, h=.392, lm=0, thick=.014, side='mt#23211f')
        if era == '14':
            with k.at(-.44, 1.86, .004): SG.put(k, 'ngach', 0, 0, 0, w=.40, h=.22, lm=0, thick=.005)
            with k.at(-.45, .88, .004): SG.put(k, 'nuoc', 0, 0, 0, w=.42, h=.62, lm=0, thick=.005)
        # the leaves: sheet in a frame, a band of small rings two thirds down, iron spikes bent inward along the top
        for hx, an, w, side in ((2.27, -84, 1.14, 1), (.03, 112, 1.12, -1)):
            with k.at(hx, 0, -.24, ry=(180 + an) if side > 0 else an):         # x from the hinge along the leaf; its outer face to −z·side
                k.box(0, .08, -.02, w, .74, .02, g, lm=14); k.box(0, .86, -.02, w, 1.86, .02, g, lm=14); [k.box(*q, g, lm=0) for q in ((0, .06, -.028, .05, 1.90, .028), (w - .05, .06, -.028, w, 1.90, .028), (0, .72, -.028, w, .76, .028), (0, .84, -.028, w, .88, .028), (0, 1.86, -.028, w, 1.90, .028), (0, .05, -.028, w, .09, .028))]
                a_ = np.linspace(0, 2 * np.pi, 9, endpoint=False); [k.tube([(.13 + i * .125 + .042 * np.cos(q), .80 + .036 * np.sin(q), 0) for q in a_], .006, g, n=4, closed=True, caps=False) for i in range(8)]
                for i in range(9): t = np.linspace(0, 1, 6); k.tube([(.08 + i * (w - .16) / 8, 1.90 + 1.0 * q, side * (-.52 * q * q) * -1) for q in t], .009, g, n=4, caps=False)
                for q in (.25, .62): z_ = side * .52 * q * q; k.box(.04, 1.90 + 1.0 * q, z_ - .01, w - .04, 1.93 + 1.0 * q, z_ + .01, g, lm=0)
                if side > 0 and era != '98':
                    with k.at(w, 0, 0, ry=180): SG.put(k, 'noiquy' if era == '14' else 'nqth', .16, .90, .022, w=.84, h=.94, lm=14, thick=0)
        k.box(-.94, -.12, -.48, -.48, 1.95, -.30, y_, lm=8, skip='y')
    notices(k, SG, era)
def notices(k, SG, era):
    """inside the gate, on the right: a low wall with framed notices under a little roof, wire in coils along its top; behind it the corner where votive paper is burnt"""
    w = {'98': 'stucco#ddd6c2', '11': 'stucco#e2bd72', '14': 'stucco#e0b863'}[era]; x0, x1, z = 21.55, 25.86, 1.30; Y = -school.GATE
    k.box(x0, Y, z - .16, x1, 2.02, z, w, lm=12, skip='y'); k.box(x0 - .06, 2.02, z - .22, x1 + .04, 2.10, z + .06, 'mt#d8c9a2', lm=6)
    if era == '98': return
    for i, s in enumerate(('tb1', 'tb2', 'tb1')):
        with k.at(22.0 + i * 1.18, .62, z + .012): SG.put(k, s, 0, 0, .02, lm=14, thick=.02); frame(k, -.04, -.04, 1.09, 1.09, .05, .05, 'pl#d8d8d2', d=.05)
    slope(k, [(21.42, 1.72, 2.07), (25.7, 1.72, 2.07), (25.7, 1.99, z), (21.42, 1.99, z)], 'tin#9a5a4a', 10); [k.tube([(x_, 1.42, z + .01), (x_, 1.74, 1.95)], .022, 'mt#6a4a38', n=4) for x_ in (21.6, 23.5, 25.5)]; k.box(21.42, 1.68, 2.0, 25.7, 1.71, 2.05, 'mt#6a4a38', lm=0)
    if era == '14':
        for i in range(19): xx = 21.7 + i * .23; k.tube([(xx + .1 * np.sin(a + i), 2.36 + .27 * np.sin(a), z - .08 + .27 * np.cos(a)) for a in np.linspace(0, 6.283, 9)], .005, 'mt#5a4a40', n=3, caps=False)      # wire in coils over the wall
        with k.at(20.75, Y, 3.02, ry=80): SG.put(k, 'khong', -.42, .30, 0, w=.84, h=1.02, lm=16, thick=.03, side='mt#6a2a1a'); [k.box(q - .02, 0, -.05, q + .02, 1.36, -.02, 'mt#6a2a1a', lm=0) for q in (-.40, .40)]
        # the grey round-topped wall across the corner, its iron gate, a small tree before it
        tree(k, 23.55, -.25, Y, 2.75, .62, 260, 'long', .50, seed=5, trunk=.04, bare=.30)
        with k.at(26.90, 0, 1.74): bucket(k)
        with k.at(27.02, 0, 1.42, ry=30): k.box(-.09, 0, -.08, .09, .20, .08, 'cl#e6d2d2', r=.05, lm=0)
        with k.at(23.55, Y, -.25): k.lathe([(1e-3, 0), (.15, 0), (.20, .30), (.215, .30), (.19, .27), (1e-3, .26)], 'concrete#a8a59c', 14)
    else:
        with k.at(21.25, Y, 2.55, ry=84): SG.put(k, 'khong', -.42, .30, 0, w=.84, h=1.02, lm=16, thick=.03, side='mt#6a2a1a'); [k.box(q - .02, 0, -.05, q + .02, 1.36, -.02, 'mt#6a2a1a', lm=0) for q in (-.40, .40)]
def corner(k, era):
    """the ground inside the gate, a hand's breadth higher than the yard, and the strip beside the notices up to the walls that close it"""
    m = 'sancu#eee6da' if era == '98' else 'yardtile'; Y = -school.GATE; n = 9; z = np.linspace(-.86, 4.62, n + 1); X = (24.2, 24.73, 25.25, 25.78, 26.3, 26.95)
    P = np.array([[(x, Y * max(0, 1 - (x - 24.2) / 2.1), z[j]) for x in X] for j in range(n, -1, -1)]); k.net(P, m, 9, uv=np.stack([P[..., 0], -P[..., 2]], -1)); flat(k, [(21.9, -3.05), (24.13, -3.05), (24.13, -.86), (24.2, -.86), (24.2, .22), (21.9, .22)], Y, m, lm=8)
    g = 'greywash#bfbfbd' if era == '14' else 'greywash#cfc4a8' if era == '11' else 'limewhite#d2cab8'
    k.box(21.8, Y, -3.2, 24.2, 2.5, -3.05, g, lm=8, skip='y'); k.box(*((22.02, Y, -3.1, 22.18, 1.9) if era == '14' else (21.75, Y, -3.1, 21.9, 2.2)), -2.5, g, lm=6, skip='y')
    if era == '98': k.box(21.75, Y, -2.5, 21.9, 1.8, 1.14, g, lm=8, skip='y'); return
    if era == '11': k.box(21.95, Y, -2.5, 22.05, 1.5, -.2, 'stucco#e2b96c', lm=8, skip='y'); return
    with k.at(22.20, Y, -.08, ry=90):                                           # the round-topped wall faces the lane
        W, H, S = 2.34, 2.82, 2.28; u = np.linspace(-1, 1, 17); Q = [(-W / 2, 0), (W / 2, 0), (W / 2, S), *[(-q * (W / 2 - .06), S + .04 + (H - S) * (1 - abs(q) ** 2.4)) for q in u], (-W / 2, S)]; [skin(k, [(x, y, d) for x, y in Q], None, (0, 1, 60 if d == 0 else -60), 'greywash#c2c2c0', 12 if d == 0 else 5) for d in (0, -.16)]
        [_beam(k, (*p, -.08), (*q, -.08), .24, .05, 'stucco#d4d2cc', 6) for p, q in zip(Q[2:-1], Q[3:])]; [skin(k, [(x, 0, 0), (x, 0, -.16), (x, S, -.16), (x, S, 0)], None, (x * 40, 1, -.08), 'greywash#c2c2c0', 6) for x in (-W / 2, W / 2)]; k.box(-W / 2 - .05, 0, -.2, W / 2 + .05, .14, .12, 'concrete#8f8b83', lm=6, skip='y')
    with k.at(22.12, Y, -1.25, ry=90): [k.cyl((x, .1, 0), (x, 1.86, 0), .009, 'mt#2c2a28', r1=.007, n=5) for x in np.linspace(.04, 1.22, 10)]; [k.box(0, y, -.012, 1.26, y + .03, .012, 'mt#2c2a28', lm=0) for y in (.12, .95, 1.55)]; [k.lathe if 0 else k.cyl((x, 1.86, 0), (x, 1.98, 0), .013, 'mt#2c2a28', r1=.001, n=5) for x in np.linspace(.04, 1.22, 10)]
def _beam(*a): import dinh; dinh.beam(*a)
def drum(k, x, y, z, r):
    """the school's drum hanging on its side, its skin to the front"""
    with k.at(x, y, z, rx=90): k.lathe([(r * .86, -.36), (r, -.18), (r * 1.04, 0), (r, .18), (r * .86, .36)], 'mt#7a3a24', 24); k.disc(r * .86, .361, 'mt#d8b98a', 24); k.disc(r * .86, -.361, 'mt#d8b98a', 24, up=False); [k.lathe([(r * .885, q - .02), (r * .90, q), (r * .885, q + .02)], 'mt#3a2018', 24) for q in (.33, -.33)]
    for s in (-1, 1): k.cyl((x + s * r * .5, y + r * .86, z), (x + s * r * .4, y + r * 1.6, z), .008, 'mt#5a4a3a', n=4)
def bucket(k): k.lathe([(1e-3, 0), (.14, 0), (.142, .02), (.147, .07), (.158, .19), (.17, .32), (.175, .33), (.16, .32), (.15, .20), (.13, .04), (1e-3, .04)], 'pl#e4e2da', 14); k.box(-.12, .28, -.10, .12, .38, .10, 'cl#d8d8d8', r=.04, lm=0)
def snacks(k, x0, x1, y0, y1, z, seed, n=46): snackwall(k, x0, x1, y0, y1, z, np.random.default_rng(seed), max(1, int((x1 - x0) / .45)))
def table_goods(k, w, seed):
    g = np.random.default_rng(seed); table(k, w, .55, .72, 'mt#6a4a34', 'mt#5a3e2c')
    for i, (a, b) in enumerate(((-.42, -.16), (-.14, .14), (.16, .42))):
        x0, x1 = a * w, b * w; o = g.random(2); k.box(x0, .72, -.22, x1, .80, .20, 'pl#d8d2c4', lm=0, skip='y'); k.quad((x0, .84, .20), (x1, .84, .20), (x1, .90, -.22), (x0, .90, -.22), 'packs', [[o[0], o[1]], [o[0] + .3, o[1]], [o[0] + .3, o[1] + .35], [o[0], o[1] + .35]], lm=0); k.quad((x0, .74, .205), (x1, .74, .205), (x1, .88, .205), (x0, .88, .205), 'packs', [[o[1], o[0]], [o[1] + .3, o[0]], [o[1] + .3, o[0] + .12], [o[1], o[0] + .12]], lm=0)
def corner14(k, SG):
    """the corner house: beige stone below, carved bronze gates; two storeys flush with the lane, three more that stand out over it"""
    st, wd, tr = 'travert', 'mt#6a1f22', 'stucco#d9c6ae'; up = 'stucco#d4c4ae'; F = 16.9; Y = (4.1, 7.3, 10.5, 13.7)
    with face(k, (43.2, -1.15), S0):                                               # toward the school's lane
        W = float(np.hypot(S0[0] - 43.2, S0[1] + 1.15)); a, b = 1.80, 4.55
        k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, Y[0], 'stucco#e6e3db', [(.06, .06, .88, 2.66), (a, 1.22, b, 2.74)], lm=14); shield(k, .06, .06, .88, 2.66, 1); shutter4(k, a, 1.22, b, 2.74, wd); k.box(a - .12, 1.10, 0, b + .14, 1.20, .16, 'stucco#dcd8ce', lm=8); k.box(a - .12, 2.76, 0, b + .14, 2.86, .18, 'stucco#dcd8ce', lm=8); [k.box(0, y, 0, W, y + .06, .05, 'mt#b48a78', lm=0) for y in (3.42, 4.16)]; k.box(W - .07, 0, 0, W + .02, F, .03, 'mt#17181a', lm=0)
        for i, y in enumerate(Y): k.panel((0, y, .0), (1, 0, 0), (0, 1, 0), W, 3.2, 'stucco#e2ddd2', [(1.9, .75, 4.3, 2.35)], lm=8); shutter4(k, 1.9, y + .75, 4.3, y + 2.35, wd); [skin(k, [(x, y + .75, 0), (x, y + .75, -.14), (x, y + 2.35, -.14), (x, y + 2.35, 0)], None, (x + q * 9, y, 0), 'stucco#d2ccc0', 4) for x, q in ((1.9, 1), (4.3, -1))]; i and k.box(0, y - .1, 0, W, y + .08, .12, tr, lm=6); k.box(1.75, y + .60, 0, 4.45, y + .70, .14, tr, lm=4); k.box(1.75, y + 2.4, 0, 4.45, y + 2.52, .14, tr, lm=4)
        k.box(-.1, F, -7.4, W + .1, F + .9, .1, up, lm=5, skip='y', mats={'Y': 'concrete#c08a78'}); sides(k, W, F, 'stucco#cfc0aa', 7.4, roof=False, which='l')
    with face(k, S0, S1):
        L = float(np.hypot(S1[0] - S0[0], S1[1] - S0[1])); ov = 7.25
        H = [(.8, .05, 4.1, 3.10), (7.8, .28, 10.1, 3.05), (13.5, 1.22, 15.0, 3.0), (.9, 4.95, 4.0, 6.65), (6.5, 4.95, 11.3, 6.75), (13.2, 4.95, 14.0, 6.8)]
        wall(k, L, 3.42, st, [q for q in H if q[1] < 3], lm=14, depth=.14); wall(k, L, ov, 'stucco#dccbb6', [q for q in H if q[1] > 3], lm=12, depth=.14, y0=3.42)
        shield(k, .8, .05, 4.1, 3.10, 4); roll(k, 7.8, .28, 10.1, 3.05, -.12, '#8f8278', box=0); k.box(7.6, 0, 0, 10.3, .28, .25, 'granite#c86a62', lm=8, skip='yz')
        for x, sg, an in ((7.77, -1, 14), (10.13, 1, 14)):
            with k.at(x, .30, .06, ry=180 + an if sg < 0 else -an): k.quad((0, 0, 0), (1.2, 0, 0), (1.2, 2.76, 0), (0, 2.76, 0), 'carved', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10); k.quad((1.2, 0, -.04), (0, 0, -.04), (0, 2.76, -.04), (1.2, 2.76, -.04), 'mt#2a2018', lm=0)
        shutter4(k, 13.5, 1.22, 15.0, 3.0, wd, 2); k.box(13.35, 1.08, 0, 15.15, 1.20, .16, tr, lm=6); k.box(13.35, 3.02, 0, 15.15, 3.12, .12, tr, lm=0); k.box(6.1, 1.9, 0, 6.35, 2.2, .02, 'me#8a6a3a', lm=0)
        [k.box(0, y, 0, L, y + .018, .004, 'mt#7a6a5c', lm=0) for y in (1.30, 3.36)]; k.box(0, 3.40, 0, L, 3.46, .03, tr, lm=0)
        shutter4(k, .9, 4.95, 4.0, 6.65, wd); shutter4(k, 6.5, 4.95, 11.3, 6.75, wd, 6); shutter4(k, 13.2, 4.95, 14.0, 6.8, wd, 1); [k.box(a - .15, y, 0, b + .15, y + .10, .13, tr, lm=4) for a, b, c in ((.9, 4.0, 6.65), (6.5, 11.3, 6.75), (13.2, 14.0, 6.8)) for y in (4.82, c + .05)]
        for x in (.35, 5.6, 12.6): ell(k, (x, 3.05, .16), (.10, .05, .10), 'me#a8a49c', 8, 5); k.cyl((x, 2.75, .14), (x, 3.02, .14), .05, 'gl#cfccc0', n=8)
        k.box(0, ov - .12, 0, L, ov, .95, tr, lm=10, skip='z'); [ell(k, (x, ov - .125, .5), (.17, .02, .17), 'pl#e8e8e2', 10, 4) for x in (3.5, 8., 12.5)]
        for i, y in enumerate((7.25, 10.5, 13.7)):
            h = (10.5, 13.7, F)[i] - y; W = [(1.0, 2.9), (4.9, 6.8), (8.8, 10.7), (12.2, 13.8)]; k.panel((0, y, .95), (1, 0, 0), (0, 1, 0), L, h, up, [(a, .8, b, 2.45) for a, b in W] + [(14.65, .5, 15.35, h)], lm=9)
            for a, b in W: [skin(k, [(x, y + .8, .95), (x, y + .8, .81), (x, y + 2.45, .81), (x, y + 2.45, .95)], None, (x + q * 9, y, .9), 'stucco#c4b49e', 3) for x, q in ((a, 1), (b, -1))]; shutter4(k, a, y + .8, b, y + 2.45, wd, z=.95, dark=i == 1); k.box(a - .16, y + .66, .95, b + .16, y + .77, 1.10, tr, lm=4); k.box(a - .16, y + 2.5, .95, b + .16, y + 2.64, 1.12, tr, lm=4)
            k.quad((14.65, y + .5, .60), (15.35, y + .5, .60), (15.35, y + h, .60), (14.65, y + h, .60), 'mt#4e3f34', lm=6); [skin(k, [(x, y + .5, .95), (x, y + .5, .60), (x, y + h, .60), (x, y + h, .95)], None, (x + q * 9, y, .8), 'stucco#b8a890', 4) for x, q in ((14.65, 1), (15.35, -1))]; k.box(14.5, y + .38, .95, 15.5, y + .5, 1.12, tr, lm=0)
            k.box(0, y + h - .15, .95, L, y + h, 1.07, tr, lm=6); [k.box(a, y, .95, a + .30, y + h - .15, 1.0, tr, lm=6) for a in (3.7, 7.6, 11.4)]
            for x, q in ((0, -9), (L, 99)): skin(k, [(x, y, 0), (x, y, .95), (x, y + h, .95), (x, y + h, 0)], None, (q, y, 0), up, 8)
        k.box(0, F, -8, L, F + .9, 1.05, up, lm=5, skip='y', mats={'Y': 'concrete#c08a78'}); skin(k, [(L, 0, 0), (L, 0, -8), (L, F, -8), (L, F, 0)], None, (99, 5, -4), 'greywash#d8d0c0', 4)
def shield(k, x0, y0, x1, y1, n):
    """bronze gates, two leaves (or a pair of pairs) before a dark porch"""
    k.quad((x0, y0, -.5), (x1, y0, -.5), (x1, y1, -.5), (x0, y1, -.5), 'mt#1c1815', lm=0); [skin(k, [(x, y0, 0), (x, y0, -.5), (x, y1, -.5), (x, y1, 0)], None, (x + s * 9, 1, 0), 'travert', 4) for x, s in ((x0, 1), (x1, -1))]; w = (x1 - x0) / max(1, n / 2) if n > 1 else x1 - x0; m = max(1, n // 2)
    for i in range(m): a = x0 + i * (x1 - x0) / m; k.quad((a, y0, -.05), (a + (x1 - x0) / m, y0, -.05), (a + (x1 - x0) / m, y1, -.05), (a, y1, -.05), 'carved', [[0, 0], [1, 0], [1, 1], [0, 1]], lm=10)
    frame(k, x0, y0, x1, y1, -.02, .05, 'mt#5a4226', d=.05)
def shutter4(k, x0, y0, x1, y1, mat, n=4, z=0., dark=False):
    k.quad((x0, y0, z - .12), (x1, y0, z - .12), (x1, y1, z - .12), (x0, y1, z - .12), 'mt#141010', lm=0); w = (x1 - x0) / n
    for i in range(n):
        with k.at(x0 + i * w + .004, y0 + .01, z - .05): leaf(k, w - .008, y1 - y0 - .02, mat, panels=2 if y1 - y0 < 1.2 else 3, lm=10)
def west14(k, SG):
    """the west side from the corner house to the street: no. 4, the snack bar, the grey house with its lodgers' shops, 296's long wall"""
    corner14(k, SG); R = np.random.default_rng
    with face(k, N4, N2):                                                        # no. 4: white and pale blue, red shutters; its floors stand out a little over the lane
        W = float(np.hypot(N2[0] - N4[0], N2[1] - N4[1])); c, t = 'stucco#e8ebeb', 'stucco#a8c4d8'; wall(k, W, 3.8, 'stucco#8a8078', [(.42, 0, 4.05, 2.95)], lm=12, depth=.16); roll(k, .42, 2.5, 4.05, 2.95, -.08, '#7a4a3a', box=0)
        with k.at(0, 0, -.16): inside(k, .42, 4.05, 2.95, 3.4, R(3), 'stucco#e8b45a', 'whitetile#cfc8ba', 'cloth')
        k.box(.48, .16, -.10, .52, 2.45, -.06, 'pl#e4e6e4', lm=0); [k.box(a, .16, -.10, a + .05, 2.47, -.06, 'pl#e4e6e4', lm=0) for a in (1.3, 2.15, 3.0, 3.92)]; k.box(.48, 2.43, -.10, 3.95, 2.49, -.06, 'pl#e4e6e4', lm=0); [k.sheet(lambda u, v, a=a: np.array([a + .75 * u, .2 + 2.2 * v, -.22 + .03 * np.sin(u * 40)]), 24, 1, 'cloth2#e8862a', lm=0) for a in (.5, 3.05)]
        with k.at(4.22, 2.02, .012): SG.put(k, 'n4', 0, 0, 0, lm=0, thick=.006)
        with k.at(0, 0, .70):
            k.box(0, 3.68, -.70, W, 3.8, 0, 'stucco#d8dcdc', lm=8, skip='zy')
            k.quad((0, 3.68, -.70), (W, 3.68, -.70), (W, 3.68, 0), (0, 3.68, 0), 'stucco#d0d2d0', lm=8)
            for i, sp in enumerate((dict(k='shut', n=1, w=2.6, sill=1.0, top=2.6, dc='mt#a03a3c'), dict(k='shut', n=1, w=2.6, sill=1.0, top=2.6, dc='mt#a03a3c'), dict(k='shut', n=1, w=2.6, dc='mt#a03a3c'))): floor_(k, W, 3.8 + i * 3.2, 3.2, sp, R(4 + i), c, t)
            k.box(0, 13.4, -9, W, 14.2, 0, c, lm=4, skip='y'); [skin(k, [(x, 3.8, 0), (x, 3.8, -9.7), (x, 13.4, -9.7), (x, 13.4, 0)], None, (x + q * 9, 6, -4), 'stucco#cdd2d2', 5) for x, q in ((0, -1), (W, 1))]; k.quad((0, 13.4, 0), (W, 13.4, 0), (W, 13.4, -9.7), (0, 13.4, -9.7), 'concrete#a8a49a', lm=3)
        sides(k, W, 3.8, 'stucco#cdd2d2', 9, roof=False); awning(k, -.1, 1.9, 3.75, 1.2, .30, 'cloth2#24513c', z=.02, hem=.06)
    with face(k, S0, S1): awning(k, 11.4, 16.5, 3.78, 1.2, .32, 'cloth2#24513c', z=.02, hem=.06)
    with face(k, N2, NX):                                                        # no. 2: the snack bar under its green awning
        W = float(np.hypot(NX[0] - N2[0], NX[1] - N2[1])); c, t = 'stucco#ecc6bf', 'stucco#d8b078'; wall(k, W, 3.8, c, [(.3, 0, W - .15, 2.7)], lm=12, depth=.12)
        with k.at(0, 0, -.12): inside(k, .3, W - .15, 2.7, 3.2, R(13), 'stucco#57c452', 'whitetile#cfd8c4', 'none')
        k.box(.5, .16, -1.0, 3.3, 1.02, -.5, 'pl#5cc454', lm=8); k.box(.45, 1.02, -1.05, 3.35, 1.07, -.45, 'gl#dfe4dc', lm=0); k.box(.7, 1.07, -.9, 1.6, 1.45, -.55, 'gl#cfe4ea', lm=0); [ell(k, (1.9 + i * .22, 1.14, -.75), (.07, .08, .07), 'gl#' + q, 8, 6) for i, q in enumerate(('e87a2a', '7ac23a', 'e8c23a', 'd23a3a'))]; goods(k, 1.8, 1.4, 3.4, 2.4, -3.28, R(5), rows=2)
        awning(k, -1.35, W + .02, 3.95, 1.32, .55, 'cloth2#6f9a80', z=.03, hem=.0); ell(k, (W + .05, 3.42, 1.36), (.05, .055, .055), 'pl#b8323a', 9, 6); k.sheet(lambda u, v: np.array([W - (W + 1.3) * u, 2.98 - .10 * v + .03 * np.abs(np.sin(u * 60)) * v, 1.37 + 0 * u]), 60, 1, 'cloth2#cdb26a', lm=0)
        with k.at(-1.32, 2.97, 1.385): SG.put(k, 'sua', 0, 0, 0, w=W + 1.32, h=.42, lm=10, thick=0)
        with k.at(0, 0, .70):
            k.quad((0, 3.68, -.70), (W, 3.68, -.70), (W, 3.68, 0), (0, 3.68, 0), 'stucco#d8b8b0', lm=8); k.box(0, 3.62, 0, W, 3.9, .10, 'stucco#e4c088', lm=6)
            for i, sp in enumerate((dict(k='win', n=1, w=1.5, fr='pl#e8eaea', ac=1, acx=.16, acy=.9), dict(k='win', n=1, w=1.5, fr='pl#e8eaea'))): floor_(k, W, 3.8 + i * 3.2, 3.2, sp, R(41 + i), c, t)
            with k.at(2.55, 4.35, .06): SG.put(k, 'vanxuan', 0, 0, 0, lm=10)
            k.box(0, 10.2, -9, W, 11.0, 0, c, lm=4, skip='y'); [skin(k, [(x, 3.8, 0), (x, 3.8, -9.7), (x, 10.2, -9.7), (x, 10.2, 0)], None, (x + q * 9, 6, -4), 'stucco#d8b0a6', 5) for x, q in ((0, -1), (W, 1))]; k.quad((0, 10.2, 0), (W, 10.2, 0), (W, 10.2, -9.7), (0, 10.2, -9.7), 'concrete#a8a49a', lm=3)
        sides(k, W, 3.8, 'stucco#d8b0a6', 9, roof=False)
        with k.at(1.75, 0, 1.05, rx=-6, ry=6): k.box(0, 1.24, -.02, .92, 1.80, .0, 'mt#2c3430', lm=12); frame(k, -.03, 1.21, .95, 1.83, .015, .04, 'mt#8f9290', d=.03); [k.box(q, 0, -.02, q + .03, 1.24, .0, 'mt#7a5a3a', lm=0) for q in (.02, .87)]
    with k.at(51.55, 0, -25.65, ry=186):                                           # its cart, the bill of fare toward the street
        SG.put(k, 'menu', 0, .93, 0, w=1.0, h=.63, lm=16, thick=.05, side='pl#dfe2e0'); [k.box(q, 0, -.62, q + .03, .95, -.59, 'me#a8aaac', lm=0) for q in (.02, .95)]; [k.box(q, 0, -.05, q + .03, .95, -.02, 'me#a8aaac', lm=0) for q in (.02, .95)]; k.box(0, .92, -.65, 1.0, .96, 0, 'me#b8babc', lm=6); k.box(.1, .10, -.55, .9, .42, -.1, 'mt#4a3f36', lm=8)
    with face(k, G0_, G1_):                                                       # grey, three floors, wide steel windows that stand out over the lane; under them two let shops
        W = float(np.hypot(G1_[0] - G0_[0], G1_[1] - G0_[1])); c = 'stucco#9f9e9c'; o = 1.0
        wall(k, W, 3.62, c, [(1.3, 0, 2.9, 2.6), (3.4, 0, 4.9, 2.6), (5.0, 0, 7.2, 2.6)], lm=12, depth=.12); k.box(.62, 0, 0, 1.3, 3.62, .06, 'limewhite#e4e2da', lm=10, skip='yz'); k.box(2.9, 0, 0, 3.4, 2.7, .05, 'limewhite#dcd9d0', lm=8, skip='yz'); roll(k, 1.3, 0, 2.9, 2.6, -.09, '#3c4240', box=0)
        with k.at(0, 0, -.12): inside(k, 3.4, 4.9, 2.6, 3.0, R(21), 'stucco#cfd8c8', 'oldcement#b8b0a4', 'books'); inside(k, 5.0, 7.2, 2.6, 3.4, R(22), 'stucco#8fd894', 'oldcement#b8b0a4', 'none')
        with k.at(5.0, .1, -.04, ry=-62): leaf(k, .62, 2.45, 'mt#5a2422', panels=3, lm=8)
        [k.box(6.05 + j * .085, .1, -.06, 6.11 + j * .085, 2.58, .02, 'mt#4a2420', lm=0) for j in range(13)]; k.box(7.18, 0, 0, 7.32, 2.95, .10, 'stucco#b89a8c', lm=8, skip='yz'); k.box(3.3, 2.62, 0, 7.4, 2.92, .10, 'mt#7a6a5e', lm=6)
        awning(k, 2.75, 7.75, 3.18, 1.25, .60, 'cloth2#b8aaa0', z=.02, hem=.0); k.box(7.7, 3.05, .02, 7.82, 3.2, 1.0, 'mt#2a2622', lm=0)
        with k.at(2.8, 2.09, 1.285): SG.put(k, 'truyen', 0, 0, 0, w=2.9, h=.49, lm=10, thick=0)
        k.sheet(lambda u, v: np.array([7.73 - 2.03 * u, 2.58 - .49 * v - .03 * np.abs(np.sin(u * 28)) * v, 1.285 + 0 * u]), 20, 1, 'cloth2#6a5c52', lm=8); k.sheet(lambda u, v: np.array([5.7 - 2.9 * u, 2.09 - .035 * np.abs(np.sin(u * 40)) * v, 1.284 + 0 * u]), 40, 1, 'cloth2#6a5c52', lm=0)
        awning(k, -.75, 2.72, 3.12, 1.25, .42, 'awn#8a6c5c', z=.02, hem=.0); k.sheet(lambda u, v: np.array([2.72 - 3.47 * u, 2.72 - (.62 + .05 * np.sin(u * 31)) * v, 1.28 + .035 * np.sin(u * 55) * (.3 + v)]), 60, 2, 'socnau', lm=10)
        k.sheet(lambda u, v: np.array([3.8 - 3.7 * u, 3.12 - .42 * v + .47 * (1 - u) + .05 * np.sin(np.pi * u * 2) * v, .15 + 1.42 * v - .35 * (1 - u) * v]), 12, 4, 'cloth2#5a9ad8', lm=10); k.tube([(.1, 2.70, 1.57), (1.4, 2.86, 1.46), (3.8, 3.17, 1.22)], .032, 'cl#e8862a', n=5)
        for i in range(2):
            y = 3.75 + i * 3.3; k.box(0, y - .15, 0, W, y, o, 'stucco#8f8e8a', lm=8, skip='zY'); k.quad((0, y - .15, 0), (W, y - .15, 0), (W, y - .15, o), (0, y - .15, o), 'stucco#807f7c', lm=8)
            k.panel((0, y, o), (1, 0, 0), (0, 1, 0), 4.45, 3.15, c, [(.35, .85, 4.2, 2.80)], lm=10); window(k, .35, y + .85, 4.2, y + 2.80, z=o - .10, n=5, rows=1, mat='pl#a9a89f', glass='gl#5a5148'); k.box(.38, y + 2.12, o - .10, 4.17, y + 2.18, o - .05, 'pl#a9a89f', lm=0); [skin(k, [(x, y - .15, 0), (x, y - .15, o), (x, y + 3.15, o), (x, y + 3.15, 0)], None, (x + q * 9, y, .5), c, 8) for x, q in ((0, -1),)]
            skin(k, [(4.45, y, 0), (4.45, y, o), (4.45, y + 3.15, o), (4.45, y + 3.15, 0)], None, (99, y, .5), c, 8); k.panel((4.45, y, 0), (1, 0, 0), (0, 1, 0), W - 4.45, 3.15, c, [(.5, 0, 2.6, 2.4)], lm=8); k.quad((4.95, y, -.08), (7.05, y, -.08), (7.05, y + 2.4, -.08), (4.95, y + 2.4, -.08), 'mt#3a2f28', lm=4)
            k.quad((4.55, y + .75, o - .16), (5.35, y + .75, o - .16), (5.35, y + 3.1, o - .16), (4.55, y + 3.1, o - .16), 'bamboo#a8643a', lm=8); balus(k, (4.5, o - .08), (W - .5, o - .08), y, .82, 'mt#b0a89e', step=.21, n_=6); balus(k, (W - .5, 0), (W - .5, o - .08), y, .82, 'mt#b0a89e', step=.21, n_=6)
            if i == 0:
                g = R(77)
                for r_, (top, h) in enumerate(((3.12, .66), (2.56, .66), (2.02, .66), (1.48, .62), (.98, .46))):
                    for c_, a in enumerate((4.66, 5.33, 6.04, 6.75, 7.46)):
                        if c_ == 0 and r_ > 0: continue
                        w, s_, dy = .74, g.uniform(0, 6), g.uniform(-.04, .04); k.sheet(lambda u, v, a=a, w=w, s_=s_, dy=dy, top=top, h=h: np.array([a + w * (1 - u) + .015 * np.sin(v * 3 + s_), y + top + dy - h * v + .025 * np.sin(u * 4 + s_) * v, o + .03 + .06 * v + .022 * np.sin(u * 12 + s_) * (.3 + v)]), 6, 2, 'cloth2#' + ('9cc3e4', 'a9cdea', 'b5d5ef', '92bade')[int(g.integers(4))], lm=8)
                k.sheet(lambda u, v: np.array([(8.50 - .85 * u) * (1 - v) + (8.28 - .96 * u) * v, y + (.57 + .46 * u) * (1 - v) + (.24 + .41 * u) * v, o + .13 + .03 * np.sin(u * 9)]), 6, 3, 'cloth2#a3c9e8', lm=8); skin(k, [(7.82, y + 1.36, o + .16), (8.28, y + 1.36, o + .15), (8.36, y + .73, o + .17)], None, (8, y + 1, 9), 'cloth2#dcd9d6', 6)
                k.sheet(lambda u, v: np.array([.95 + (.34 - .12 * v) * (1 - u), y + 2.25 - 2.0 * v, o + .10 + .05 * np.sin(u * 17)]), 14, 3, 'cloth2#dcc27a', lm=0)
        k.box(0, 10.35, -9, W, 11.0, o, c, lm=4, skip='y'); k.quad((0, 10.3, o), (W, 10.3, o), (W, 10.3, -9), (0, 10.3, -9), 'concrete#a8a49a', lm=3); sides(k, W, 10.3, 'stucco#a7a6a2', 9, roof=False)
    with face(k, G1_, C1):                                                       # 296 on the street: its long grey side, the bricked opening with a blackboard, the green board
        W = float(np.hypot(C1[0] - G1_[0], C1[1] - G1_[1])); c = 'stucco#98969a'; F = 7.9; w0 = (4.05, 5.0)
        wall(k, W, F, c, [(1.35, 0, 3.4, 2.26), (3.75, 5.15, 4.75, 6.8), (.15, 5.35, .5, 5.65)], lm=14, depth=.12); k.quad((1.35, 0, -.16), (3.4, 0, -.16), (3.4, 2.26, -.16), (1.35, 2.26, -.16), 'mt#25282a', lm=10); k.box(.92, 0, 0, 1.35, 2.26, .05, 'oldcement#b0a89c', lm=8, skip='yz'); k.box(3.4, 0, 0, 3.72, 2.26, .05, 'oldcement#b0a89c', lm=8, skip='yz'); k.box(.88, 2.26, 0, 3.95, 2.43, .09, 'mt#9a8874', lm=8)
        window(k, 3.75, 5.15, 4.75, 6.8, z=-.08, n=2, mat='pl#eceeee', grille='mt#2f7a4a'); k.quad((.15, 5.35, -.10), (.5, 5.35, -.10), (.5, 5.65, -.10), (.15, 5.65, -.10), 'mt#3a3a38', lm=0); [k.box(.15, y, -.08, .5, y + .03, -.03, 'pl#e8eae8', lm=0) for y in (5.40, 5.49, 5.58)]
        with k.at(1.66, 1.12, -.14): SG.put(k, 'xoi', 0, 0, 0, w=.62, h=.78, lm=12, thick=.005)
        with k.at(4.76, 3.60, .20, ry=-8, rz=1.5): SG.put(k, 'gdtx', 0, 0, 0, w=1.80, h=.82, lm=24, thick=.05, side='pl#dfe4e4')
        [k.box(x, 3.7, .0, x + .03, 3.73, .2, 'mt#5a5a58', lm=0) for x in (4.9, 5.7)]; k.box(4.55, 1.98, .0, 5.7, 2.06, .10, 'pl#eceeee', lm=8)
        with k.at(.42, 0, .27, rx=-7.5): k.box(0, 0, 0, .56, 1.92, .018, 'mt#b7aca0', lm=8)                                                                   # a sheet of plywood, a black jacket, a white bag
        k.sheet(lambda u, v: np.array([1.48 - .30 * u + .03 * np.sin(v * 7), 2.12 - .46 * v - .05 * np.sin(np.pi * u) * (1 - v), .10 + .04 * np.sin(u * 9 + v * 3)]), 6, 5, 'cloth2#1c1c20', lm=0); k.sheet(lambda u, v: np.array([3.30 + (.24 + .04 * v) * (1 - u), 2.02 - .36 * v, .08 + .03 * np.sin(np.pi * u) + 0 * v]), 3, 3, 'cloth2#e6e6e8', lm=0); [k.quad((3.31 + q, 1.67, .125), (3.325 + q, 1.67, .125), (3.325 + q, 2.01, .118), (3.31 + q, 2.01, .118), 'mt#24262c', lm=0) for q in (.10, .15)]
        k.quad((0, F, 0), (W, F, 0), (W, F, -4.2), (0, F, -4.2), 'whitetile#c9b8a8', lm=4)
        # … the room on the roof behind black bars, its tin
        k.box(0, F, -.12, W, F + .95, 0, c, lm=6, skip='y'); [k.cyl((x, F + .95, -.06), (x, F + 3.4, -.06), .010, 'mt#1c1c1e', n=4, caps=False) for x in np.arange(.1, W, .16)]; [k.box(0, y, -.075, W, y + .025, -.045, 'mt#1c1c1e', lm=0) for y in (F + 1.7, F + 2.5, F + 3.35)]; k.box(0, F, -4.3, .12, F + 3.5, 0, c, lm=5, skip='y')
        slope(k, [(-.2, F + 3.45, .5), (W + 1.35, F + 3.45, .5), (W + 1.35, F + 4.1, -2.1), (-.2, F + 4.1, -2.1)], 'tin#8e3a34', 6); slope(k, [(W + 1.35, F + 3.45, -4.7), (-.2, F + 3.45, -4.7), (-.2, F + 4.1, -2.1), (W + 1.35, F + 4.1, -2.1)], 'tin#8e3a34', 6)
        skin(k, [(0, 3.4, 0), (0, 3.4, -4.6), (0, F, -4.6), (0, F, 0)], None, (-9, 5, -2), c, 5)
def stall(k, SG):
    """the sticky-rice stall under a striped cloth"""
    with k.at(0, 0, 0): table(k, 1.5, .6, .68, 'cl#2f6a52', 'mt#4a5a50'); [ell(k, (-.5 + i * .26, .74, .05 * (-1) ** i), (.10, .05, .10), 'gl#' + q, 10, 6) for i, q in enumerate(('e8862a', 'd8c8a0', 'b8421e', 'e8d8b0', '6a9a3a'))]
    with k.at(.2, 0, .75): k.box(-.7, .36, -.14, .7, .41, .14, 'mt#8a5a38', lm=8); [k.box(s * .6 - .03, 0, -.1, s * .6 + .03, .36, .1, 'mt#8a5a38', lm=0) for s in (-1, 1)]
    for x, r, h in ((1.15, .20, .46), (1.55, .15, .30)): 
        with k.at(x, 0, .25): k.lathe([(1e-3, 0), (r, 0), (r, h), (r * 1.06, h), (r * 1.06, h + .02), (r * .5, h + .08), (1e-3, h + .09)], 'steelm', 16, sharp=(1, 2, 3))
def posts(k, iron=True):
    """the two square posts of limewashed brick at the street, a flat cap and a low pyramid on each"""
    for x, z in ((0, 0), PE):
        with k.at(x, 0, z):
            [k.quad((p[0], -.15, p[1]), (q[0], -.15, q[1]), (q[0], 2.09, q[1]), (p[0], 2.09, p[1]), 'cocngo', [[u, 0], [1 - u, 0], [1 - u, 1], [u, 1]], lm=24) for p, q, u in (((.25, -.25), (-.25, -.25), x == 0), ((-.25, .25), (.25, .25), x > 0), ((.25, .25), (.25, -.25), x > 0), ((-.25, -.25), (-.25, .25), x == 0))]; k.box(-.30, 2.09, -.30, .30, 2.19, .30, 'stucco#d6d0c2', lm=14); k.box(-.21, 2.19, -.21, .21, 2.29, .21, 'stucco#c9c2b4', lm=8, skip='y'); q = [(-.21, -.21), (.21, -.21), (.21, .21), (-.21, .21)]; [skin(k, [(a[0], 2.29, a[1]), (b[0], 2.29, b[1]), (0, 2.37, 0)], None, (0, 99, 0), 'stucco#c9c2b4', 6) for a, b in zip(q, q[1:] + q[:1])]
            if iron: k.box(-.04, 2.30, -.04, .04, 4.40, .04, 'mt#5e2c25', lm=6)
def stone(k):
    """the stone of dark red granite that says what the đình is: three steps, a pillar cut aslant, on the cut a plate that leans back, the inscription on black"""
    m, d = 'mt#6b3937', 'mt#8b6a66'
    for a, b, y0, y1, o in ((.535, .385, 0, .20, 0), (.385, .235, .23, .365, 0), (.315, .165, .392, .50, 0)): k.box(-a, y0, -b, a, y1, b, m, lm=18, skip='y')
    for a, b, y0, y1 in ((.595, .445, .20, .232), (.44, .292, .365, .394), (.37, .22, .50, .527)): k.box(-a, y0, -b, a, y1, b, m, lm=18, mats={'Y': d})
    a, c, y0, y1 = .285, .136, .52, 1.02; y2 = y1 + 2 * c / math.tan(math.radians(20)); k.quad((-a, y0, c), (a, y0, c), (a, y1, c), (-a, y1, c), m, lm=18); k.quad((a, y0, -c), (-a, y0, -c), (-a, y2, -c), (a, y2, -c), m, lm=12)
    [skin(k, [(x, y0, c), (x, y0, -c), (x, y2, -c), (x, y1, c)], None, (x * 30, 1, 0), m, 18) for x in (-a, a)]
def mouth14(k, SG, era='14'):
    """the posts at the street, the corner shop; in 2014 the festival's banner on the posts and the stone that says what the đình is (a monument since 28/1/2011)"""
    with mouth(k):
        posts(k)
        if era == '14':
            with k.at(4.47, 3.30, .10, ry=177.9): SG.put(k, 'hoi', 0, 0, 0, w=4.65, h=.82, lm=22, thick=0); k.quad((4.65, 0, -.01), (0, 0, -.01), (0, .82, -.01), (4.65, .82, -.01), 'cloth2#b81f26', lm=8)
        with k.at(.235, 0, -.256, ry=180):
            SG.put(k, 'ngo', -.05, 1.73, 0, w=.52, h=.345, lm=16, thick=.006); arch_(k, .05, 1.33, .28, .40, .004, 'gl#16171a'); k.box(.09, 1.45, .004, .30, 1.53, .009, 'mt#a8853c', lm=0); k.box(.12, 1.58, .004, .27, 1.62, .009, 'mt#a8853c', lm=0)
        with k.at(.065, 1.43, -.40, ry=180): SG.put(k, 'xoi2', 0, 0, 0, w=.55, h=.62, lm=20, thick=.12, side='pl#cfd2ce'); k.box(.0, .62, -.13, .56, .65, .02, 'mt#4a2a22', lm=0)
        if era == '14':
            with k.at(-.76, 0, -.57, ry=180):
                stone(k)
                with k.at(0, .99, .149, rx=-20): k.box(-.42, 0, 0, .42, .83, .045, 'mt#6b3937', lm=18); k.box(-.355, .105, .045, .355, .735, .052, 'gl#16150f', lm=0); SG.put(k, 'dinh', -.35, .11, .0535, w=.70, h=.62, lm=34, thick=0)
        with k.at(4.75, 0, .42): k.cyl((0, 0, 0), (0, .36, 0), .17, 'concrete#8f8a80', n=16); k.cyl((0, .361, 0), (0, .364, 0), .035, 'mt#2a2826', n=8)
    # 296: its front on the street
    with face(k, C1, (C1[0] - 4.095, C1[1] - .207)):
        W = 4.1; c, t = 'stucco#e8d3a2', 'stucco#f0ead8'; wall(k, W, 3.5, 'stucco#a5a29e', [(.86, 0, 2.30, 2.80), (3.30, 0, 3.98, 2.80)], lm=12, depth=.1); R = np.random.default_rng; Y = .34
        with k.at(0, Y - .16, -.1): inside(k, .86, 2.30, 2.62, 3.6, R(31), 'stucco#c3e0bc', 'whitetile#d8dcd0', 'none'); inside(k, 3.30, 3.98, 2.62, 3.0, R(32), 'stucco#d8d8c8', 'whitetile#d8dcd0', 'cloth')
        k.box(.05, 0, 0, 2.45, Y, .60, 'concrete#b2ada4', lm=10, skip='z', r=.0); k.box(1.45, Y, -2.6, 2.2, Y + .8, -1.9, 'pl#e2e4e2', lm=8); k.box(1.5, Y + .8, -2.55, 2.15, Y + .97, -2.0, 'pl#c8cccc', lm=0)
        with k.at(1.90, Y, -.42, ry=-28): k.box(-.26, 0, -.2, .26, .10, .2, 'mt#8a3a20', lm=8); k.box(-.22, .10, -.18, .22, .30, .10, 'mt#a85a2a', lm=8); k.box(-.26, .46, -.2, .26, .50, .16, 'mt#8a3a20', lm=0); k.box(-.30, .56, -.22, .30, .59, .18, 'mt#8a3a20', lm=0); [k.box(q * .20 - .02, .10, .08, q * .20 + .02, .46, .12, 'mt#c98a3a', lm=0) for q in (-1, 1)]; [ell(k, (-.12 + i * .08, .15, .13), (.03, .03, .03), 'gl#' + q, 7, 5) for i, q in enumerate(('e8c23a', 'd23a2a', 'e8c23a', '6aa03a'))]
        with k.at(.06, .74, .03): SG.put(k, 'photo2', 0, 0, 0, w=.79, h=1.87, lm=20, thick=.02)
        [k.box(2.31 + i * .05, Y, -.06, 2.34 + i * .05, 2.80, .04, 'mt#4a4f54', lm=0) for i in range(3)]
        with k.at(2.55, .65, .05, ry=-20): SG.put(k, 'photo3', 0, 0, 0, w=.72, h=1.92, lm=20, thick=.03)
        with k.at(-.02, 2.66, .10, rx=41): SG.put(k, 'photo1', 0, 0, 0, w=2.9, h=1.16, lm=20, thick=.03)
        B_ = 3.10; k.box(-.06, 3.68, 0, B_, 3.86, .90, 'stucco#cfc6b4', lm=12, skip='z', mats={'y': 'concrete#6e675c', 'x': 'concrete#7d766c'}); k.box(-.10, 3.86, 0, B_ + .04, 3.99, .97, 'stucco#e2dac6', lm=12, skip='z', mats={'x': 'concrete#8d867a'}); balus(k, (-.03, .86), (B_ - .03, .86), 3.99, .72, 'mt#eae4d4', n_=7); balus(k, (-.03, 0), (-.03, .86), 3.99, .72, 'mt#eae4d4', n_=7); balus(k, (B_ - .03, 0), (B_ - .03, .86), 3.99, .72, 'mt#eae4d4', n_=7); [k.box(x, 3.99, .76, x + .2, 4.80, .96, t, lm=8) for x in (-.12, B_ - .14)]
        k.tube([(-.05, 3.74, .60), (-.05, 3.60, .52), (-.06, 2.86, .10), (-.06, 2.70, .07), (-.06, .16, .07)], .036, 'pl#b6b8b6', n=8); k.box(3.16, 2.84, 0, W, 11.3, .06, 'stucco#dcc795', lm=8, skip='z'); [window(k, 3.36, y, 3.94, y + 1.4, z=.07, n=1, mat='mt#5a4a3c') for y in (4.6, 8.4)]
        floor_(k, W, 3.5, 4.4, dict(k='balc', out=0, dc='mt#5a4a3c'), R(50), c, t); k.box(-.1, 7.78, 0, B_ + .04, 7.92, .97, 'stucco#d8cfbc', lm=8, skip='z'); balus(k, (-.03, .86), (B_ - .03, .86), 7.92, .80, 'mt#eae4d4', n_=6); balus(k, (-.03, 0), (-.03, .86), 7.92, .80, 'mt#eae4d4', n_=6)
        [k.cyl((x, 7.9, .0), (x, 11.3, .0), .010, 'mt#1c1c1e', n=4, caps=False) for x in np.arange(.1, W, .16)]; [k.box(0, y, -.015, W, y + .025, .015, 'mt#1c1c1e', lm=0) for y in (8.9, 9.8, 10.6, 11.25)]; k.box(W - .12, 0, -4.4, W, 11.3, -.02, c, lm=5, skip='y')
def arch_(k, x, y, w, h, z, mat, n=12):
    """an arched opening's dark, flat on a wall"""
    r = w / 2; P = [(x, y, z), (x + w, y, z)] + [(x + r + r * np.cos(a), y + h - r + r * np.sin(a), z) for a in np.linspace(0, np.pi, n)]; skin(k, P, None, (x, y, z + 9), mat, 0)
def forecourt14(k, SG):
    """the two houses that stand back from the street beside the lane's mouth: a firm's, with four arches, a loggia and a tiled hood; an office's, its gable with a round window"""
    from houses import pot_plant
    with face(k, FE, FW):                                                        # x from the office's east end to the lane
        g = np.random.default_rng(201); W1, W2 = 6.9, 5.7
        # the office: two steel shutters, a black band, the red board; white above
        c, t = 'stucco#e9e7df', 'stucco#f4f1e8'; wall(k, W1, 4.4, c, [(.35, .13, 3.2, 3.2), (3.75, .13, 6.55, 3.2)], lm=12, depth=.12); roll(k, .35, .13, 3.2, 3.2, -.08, '#8f9290', box=0); roll(k, 3.75, .13, 6.55, 3.2, -.08, '#8f9290', box=0); k.box(.05, 3.25, 0, W1 - .05, 3.85, .14, 'gl#23262a', lm=8)
        k.sheet(lambda u, v: np.array([3.28 + .42 * u, 3.1 - 2.4 * v, .05 + .02 * np.sin(v * 5)]), 2, 4, 'cloth2#b8202a', lm=8); k.box(-.05, .0, 0, W1 + .05, .15, .5, 'granite#8a8680', lm=8, skip='z')
        SG.put(k, 'tpl', .3, 3.92, .16, w=6.3, lm=14, thick=.12, side='mt#6a6c6a')
        floor_(k, W1, 4.95, 3.3, dict(k='win', n=2, w=1.7, fr='pl#e8eae8', ac=1), g, c, t); k.box(-.02, 8.2, 0, W1 + .02, 8.42, .16, t, lm=8, skip='z'); floor_(k, W1, 8.4, 3.2, dict(k='balc', rail='balus', out=.9, dc='mt#6a4a34'), g, c, t)
        k.box(-.04, 11.55, -.1, W1 + .04, 11.8, .22, t, lm=8, skip='y'); k.box(0, 11.8, -.12, W1, 12.4, 0, c, lm=6, skip='y')
        with k.at(1.35, 11.6, -1.0):                                             # the room on the roof under its brown gable
            m = 'stucco#a87a4c'; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 4.2, 2.7, 'stucco#efe6cf', [(.5, .75, 1.35, 2.2), (1.68, .75, 2.52, 2.2), (2.85, .75, 3.7, 2.2)], lm=10); [window(k, a, .75, a + .85, 2.2, z=-.08, n=1, mat='mt#6a4a34') for a in (.5, 1.68, 2.85)]
            skin(k, [(-.25, 2.7, .04), (4.45, 2.7, .04), (2.1, 4.5, .04)], None, (2, 3, 9), m, 8); k.lathe if 0 else None
            for r_, z_, q in ((.52, .06, 'stucco#f0ead8'), (.40, .08, 'gl#8a9aa0')): skin(k, [(2.1 + r_ * np.cos(a), 3.32 + r_ * np.sin(a) * .8, z_) for a in np.linspace(0, 2 * np.pi, 21)[:-1]], None, (2, 3, 9), q, 0)
            for a, b in (((-.35, 2.66), (2.1, 4.62)), ((2.1, 4.62), (4.55, 2.66))): k.tube([(a[0], a[1], .1), (b[0], b[1], .1)], .09, 'stucco#7a4a2c', n=4)
            gable(k, 0, -5.4, 4.2, 0, 2.7, 1.8, 'rtile', along='z', over=.22, wall=m, lm=5); [skin(k, [(x, 0, 0), (x, 0, -5.4), (x, 2.7, -5.4), (x, 2.7, 0)], None, (x + s * 9, 1, -2), 'stucco#efe6cf', 5) for x, s in ((0, -1), (4.2, 1))]
        k.quad((0, 11.6, 0), (W1, 11.6, 0), (W1, 11.6, -10.2), (0, 11.6, -10.2), 'concrete#b8b4aa', lm=4)
        # the firm's: a striped cloth over an open front, a pale blue board, four arches, a loggia with plants under a tiled hood
        with k.at(W1, 0, 0):
            c, t = 'stucco#e6dabb', 'stucco#f0e8d2'; wall(k, W2, 4.4, c, [(.4, .13, 5.3, 3.1)], lm=12, depth=.1)
            with k.at(0, 0, -.1): inside(k, .4, 5.3, 3.1, 4.6, g, 'stucco#cfc4a8', 'whitetile#c8c2b2', 'none'); k.box(1.4, .16, -3.4, 3.4, .92, -2.7, 'mt#6a4a30', lm=6); [k.box(a, .16, -2.3, a + .5, .62, -1.85, 'mt#3a2a22', lm=0) for a in (1.6, 2.7)]; k.box(4.2, .16, -4.3, 5.1, 2.1, -3.9, 'mt#8a6a4a', lm=6)
            awning(k, .1, W2 - .1, 3.35, 1.7, .75, 'awn#5f6664', z=.03, hem=.22); SG.put(k, 'tonghop', .15, 3.5, .14, w=5.4, lm=14, thick=.10, side='mt#6a6c6a')
            k.panel((0, 4.4, 0), (1, 0, 0), (0, 1, 0), W2, 5.2, c, lm=10); [k.box(-.02, y, 0, W2 + .02, y + .10, .10, t, lm=6, skip='z') for y in (4.75, 8.95)]
            for i in range(4): x = .42 + i * 1.27; arch_(k, x - .09, 5.5, 1.16, 2.75, .012, t); arch_(k, x, 5.6, .98, 2.55, .03, 'mt#2a211c'); [k.box(x + .98 * q - .012, 5.6, .03, x + .98 * q + .012, 7.9, .05, 'mt#6a4a34', lm=0) for q in (.25, .5, .75)]; k.box(x, 6.6, .03, x + .98, 6.64, .05, 'mt#6a4a34', lm=0)
            y = 9.6; k.box(-.05, y - .2, 0, W2 + .05, y, 1.0, t, lm=8, skip='z'); balus(k, (.02, .9), (W2 - .02, .9), y, .85, 'mt#efe6cf', n_=7); [balus(k, (x, .05), (x, .9), y, .85, 'mt#efe6cf', n_=7) for x in (.04, W2 - .04)]
            k.panel((0, y, -1.5), (1, 0, 0), (0, 1, 0), W2, 3.4, 'stucco#cbbf9e', [(.8, .0, 1.9, 2.3), (3.4, .0, 4.5, 2.3)], lm=8); [k.quad((a, y, -1.58), (a + 1.1, y, -1.58), (a + 1.1, y + 2.3, -1.58), (a, y + 2.3, -1.58), 'mt#5a3a26', lm=0) for a in (.8, 3.4)]; k.quad((0, y + .005, .9), (W2, y + .005, .9), (W2, y + .005, -1.5), (0, y + .005, -1.5), 'redbrick#e0b8a0', lm=6)
            [k.box(x, y, a, x + .3, y + 3.4, a + .3, c, lm=8, skip='y') for x in (.0, W2 - .3) for a in (.6,)]; [skin(k, [(x, y, .6), (x, y, -1.5), (x, y + 3.4, -1.5), (x, y + 3.4, .6)], None, (x + s * 9, y + 1, -1), c, 5) for x, s in ((0, -1), (W2, 1))]
            for x in np.arange(.5, W2 - .3, .62): pot_plant(k, x, y + .02, .62, g)
            Y = y + 3.4; k.box(-.45, Y, -9.6, W2 + .45, Y + .12, 1.35, 'stucco#d8ccaa', lm=5); m = (W2 / 2, Y + 2.3, -4.0); Q = [(-.5, Y + .12, 1.4), (W2 + .5, Y + .12, 1.4), (W2 + .5, Y + .12, -9.6), (-.5, Y + .12, -9.6)]; [skin(k, [a, b, m], None, (m[0], 99, m[2]), 'rtile', 6) for a, b in zip(Q, Q[1:] + Q[:1])]; k.cyl((m[0], m[1] - .1, m[2]), (m[0], m[1] + .9, m[2]), .05, 'mt#7a3a2a', n=7); ell(k, (m[0], m[1] + .35, m[2]), (.13, .16, .13), 'mt#8a3a2a', 9, 7)
            k.box(0, 9.9, -10.2, W2, Y, -1.5, c, lm=4, skip='y')
        skin(k, [(0, 0, 0), (0, 0, -10.2), (0, 11.8, -10.2), (0, 11.8, 0)], None, (-9, 4, -4), 'greywash#cfc8ba', 5)
def overhang(k, P, y0, y1, mat, lm=10):
    """a slab over the lane, its outline a convex ring (x, z)"""
    c = np.mean(P, 0); skin(k, [(x, y0, z) for x, z in P], None, (c[0], -99, c[1]), mat, lm); skin(k, [(x, y1, z) for x, z in P], None, (c[0], 99, c[1]), mat, 6)
    for a, b in zip(P, P[1:] + P[:1]): m = (np.array(a) + b) / 2; o = m + (m - c) * 9; skin(k, [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], None, (o[0], (y0 + y1) / 2, o[1]), mat, lm)
def pole14(k, SG):
    """the square concrete post by the old house: a cream box and a plate strapped to it, coils of wire, a shelf for the wires"""
    with k.at(55.95, 0, -27.20, ry=6):
        k.box(-.15, 0, -.15, .15, 8.7, .15, 'concrete#75675a', lm=14); k.box(-.40, 2.42, -.20, -.15, 2.90, .05, 'pl#c9b585', r=.01, lm=12); k.box(-.41, 2.90, -.21, -.15, 2.92, .06, 'mt#b8a478', lm=0); k.box(-.32, 2.16, -.10, -.15, 2.39, .03, 'pl#2c2e30', r=.01, lm=0)
        with k.at(-.36, 2.38, .10, ry=-70, rz=-14): k.box(0, 0, -.01, .30, .22, .01, 'pl#a89a84', lm=6)
        [k.box(-.165, y, -.165, .165, y + .035, .165, 'mt#a88a3a', lm=0) for y in (2.55, 3.35)]; k.box(-.52, 1.86, -.16, .02, 1.89, .06, 'mt#4a3a30', lm=6); g = np.random.default_rng(5)
        for y, r_, a in ((1.38, 3, 0), (1.05, -5, 0), (1.22, -2, 90), (.86, 4, 90), (1.62, 2, 180)):
            with k.at(0, 0, 0, ry=a): k.quad((-.10, y, .153), (.10, y + .003 * r_, .153), (.10, y + .28 + .003 * r_, .153), (-.10, y + .28, .153), SG.name, SG.uv('giay'), lm=0)
        for i in range(5): r, x, y = g.uniform(.10, .19), g.uniform(-.40, -.20), g.uniform(1.60, 1.74); k.tube([(x + r * .5 * np.cos(a), y + r * np.sin(a) * 1.2, -.16 + .02 * i) for a in np.linspace(0, 6.283, 14)], .007, 'mt#15161a', n=4, caps=False)
        for i in range(9): x, z = g.uniform(-.17, -.05), g.uniform(-.20, -.16); k.tube([(x, 8.2, z), (x - .02, 5., z - .02), (x + g.uniform(-.2, .02), 1.9, z)], .008, 'mt#15161a', n=4, caps=False)
def east14(k, SG):
    """the east side: the old grey house with a post before it, the way to the continuing-education centre, Café Ngọc, yellow houses, the shop at the bend"""
    old = 'greywash#c9c2b4'; R = np.random.default_rng
    with face(k, O1, O0):                                                        # x 0 the street's end … 10.2 the side way
        W = float(np.hypot(O1[0] - O0[0], O1[1] - O0[1])); k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 9.9, 'tuongcu', [(4.3, .15, 5.3, 2.35), (.6, 4.2, 1.7, 5.6), (7.3, 6.7, 8.3, 8.1), (3.9, 7.2, 5.0, 8.6)], lm=14)
        with k.at(4.32, .16, -.08): leaf(k, .96, 2.15, 'mt#5a4a3a', panels=3, lm=8)
        k.quad((3.9, -.05, -.14), (5.7, -.05, -.14), (5.7, 2.6, -.14), (3.9, 2.6, -.14), 'mt#1a1715', lm=0)
        [window(k, a, b, a + w_, b + h_, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a, b, w_, h_ in ((.6, 4.2, 1.1, 1.4), (7.3, 6.7, 1., 1.4), (3.9, 7.2, 1.1, 1.4))]; k.box(-.1, 9.9, -5.6, W, 10.1, .12, 'concrete#9a948a', lm=4)
    with face(k, (FW[0] + .02, FW[1] + .02), O1): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), .75, 9.9, 'tuongcu', [], lm=10)
    pole14(k, SG); forecourt14(k, SG)
    with face(k, O1, O0): [k.quad((x, y, .008), (x + .2, y + .01 * q, .008), (x + .2, y + .28 + .01 * q, .008), (x, y + .28, .008), SG.name, SG.uv('giay'), lm=0) for x, y, q in ((8.7, 1.35, 1), (9.05, 1.08, -1), (9.5, 1.42, 0), (9.78, 1.02, 1))]
    with face(k, CE, CF): [k.quad((12.81 - x, y, .008), (12.81 - x + .2, y, .008), (12.81 - x + .2, y + .12, .008), (12.81 - x, y + .12, .008), SG.name, SG.uv('giay'), lm=0) for x, y in ((.55, 1.34), (.85, 1.30), (.62, 1.12), (.92, 1.08), (.38, 1.18), (1.15, 1.22))]
    with face(k, O0, OE):                                                        # the side way: its north side
        W = float(np.hypot(OE[0] - O0[0], OE[1] - O0[1])); k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), W, 9.9, 'tuongcu#c4b7a4', [(1.7, 1.9, 2.3, 2.9), (3.2, 4.6, 4.4, 6.0), (6.4, 4.6, 7.6, 6.0)], lm=9); [window(k, a, 4.6, a + 1.2, 6.0, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a in (3.2, 6.4)]; k.quad((1.7, 1.9, -.12), (2.3, 1.9, -.12), (2.3, 2.9, -.12), (1.7, 2.9, -.12), 'mt#3a2a20', lm=0); k.box(.0, 4.3, 0, W, 4.45, .35, 'concrete#9a948a', lm=4)
        k.quad((.1, .0048, .592), (W - .3, .0048, .592), (W - .3, .0048, .578), (.1, .0048, .578), 'mt#4a463f', lm=0)                                      # the covered drain along it: slabs with an iron loop each
        for i, x in enumerate(np.arange(.42, W - .5, .62)): k.quad((x, .0048, .575), (x + .012, .0048, .575), (x + .012, .0048, .02), (x, .0048, .02), 'mt#4a463f', lm=0); k.tube([(x + .31 + .055 * np.cos(a), .006 + .030 * np.sin(a), .30 + .012 * np.cos(a * 3 + i)) for a in np.linspace(0, np.pi, 6)], .006, 'mt#2a2622', n=4, caps=False)
    with face(k, OE, CE):                                                        # … the centre's gate at its end
        W = float(np.hypot(OE[0] - CE[0], OE[1] - CE[1])); k.box(0, 0, -.2, .32, 2.8, .2, 'stucco#e6d8a8', lm=10); k.box(W - .32, 0, -.2, W, 2.8, .2, 'stucco#e6d8a8', lm=10); k.box(.32, 2.62, -.14, W - .32, 2.8, .12, 'mt#8a8c8a', lm=6); SG.put(k, 'gdtxgate', -.05, 2.82, .14, w=W + .1, h=.70, lm=16); k.box(1.55, .05, -.04, W - .32, 2.5, .0, 'mt#e2d6ae', lm=10); [k.box(1.58 + j * .09, .1, .0, 1.61 + j * .09, 2.45, .02, 'mt#cfc090', lm=0) for j in range(11)]; k.box(1.7, 1.55, .02, 2.2, 1.95, .05, 'mt#6a2f24', lm=0); k.box(1.74, 1.59, .05, 2.16, 1.91, .055, 'cl#eceae2', lm=0); [k.net(np.array([[(.1 + i * .40 + .16 * u, 3.58 + .62 * v - .1 * u, .15 + .03 * np.sin(u * 4 + i)) for u in (0, .5, 1)] for v in (0, .5, 1)]), 'cloth2#' + q, lm=0) for i, q in enumerate(('d2322a', '2a5ab0', 'a83a8a', 'e23a2a', 'e8c22a', '3a9a4a', 'd2322a'))]
    flat(k, [(68.85, -17.4), (69.35, -17.3), (70.85, -20.4), (70.8, -21.3), (68.95, -21.3)], .003, 'lanecem', lm=8)                                    # what one sees through the gate's open half
    with face(k, (70.82, -21.4), (69.45, -17.45)): k.box(0, 0, -.12, 4.18, 2.7, 0, 'stucco#e4d9b4', lm=8, skip='y'); k.box(-.03, 2.7, -.16, 4.2, 2.78, .04, 'stucco#d8cba4', lm=6); k.quad((.5, 0, .004), (1.5, 0, .004), (1.5, 2.1, .004), (.5, 2.1, .004), 'mt#3a6a5a', lm=6)
    tree(k, 70.35, -20.35, 0, 3.3, .72, 90, 'broad', .6, seed=12, trunk=.05)
    # Café Ngọc: white below, a rounded balcony over the corner, yellow above
    with face(k, CF, Y1):
        W = float(np.hypot(CF[0] - Y1[0], CF[1] - Y1[1])); w = 'stucco#d6d3c9'; wall(k, W, 4.1, w, [(.35, 0, 1.75, 2.75), (2.0, 0, 3.9, 2.75)], lm=12, depth=.12)
        with k.at(0, 0, -.12): inside(k, .35, 1.75, 2.75, 3.0, R(60), 'stucco#b8a48c', 'terracotta', 'none'); inside(k, 2.0, 3.9, 2.75, 3.4, R(61), 'stucco#c9a888', 'terracotta', 'eat')
        [k.box(a, .16, -.10, a + .07, 2.75, -.03, 'mt#5a4232', lm=0) for a in (.35, 1.0, 1.68, 2.0, 2.9, 3.83)]; k.box(.35, 2.05, -.10, 1.75, 2.13, -.03, 'mt#5a4232', lm=0)
        a = np.linspace(0, np.pi / 2, 7); P = [(W, 0.), (W, 1.2)] + [(.45 - 1.35 * np.sin(q), -.15 + 1.35 * np.cos(q)) for q in a] + [(-.90, -4.2), (0., -4.2)]; c_ = 'stucco#e4e4e0'
        overhang(k, [(W, 0.), (W, 1.2), (.45, 1.2), (.45, 0.)], 4.1, 4.5, c_, 12); overhang(k, [(.45, 0.)] + P[2:9] + [(-.90, -.5), (.45, -.5)], 4.1, 4.5, c_, 12); overhang(k, [(.0, -.5), (-.90, -.5), (-.90, -4.2), (.0, -4.2)], 4.1, 4.5, c_, 10)
        Q = P[1:10]
        for u, v in zip(Q[:-1], Q[1:]):
            m = (np.array(u) + v) / 2; n = np.array([u[1] - v[1], v[0] - u[0]]); n = n / np.linalg.norm(n); n = n if n @ (m - [2., -2.]) > 0 else -n
            for d, o in ((0, 1), (.1, -1)): skin(k, [(u[0] - n[0] * d, 4.5, u[1] - n[1] * d), (v[0] - n[0] * d, 4.5, v[1] - n[1] * d), (v[0] - n[0] * d, 5.35, v[1] - n[1] * d), (u[0] - n[0] * d, 5.35, u[1] - n[1] * d)], None, (m[0] + n[0] * 9 * o, 5, m[1] + n[1] * 9 * o), 'greywash#c4bfb4', 10)
            skin(k, [(u[0], 5.35, u[1]), (v[0], 5.35, v[1]), (v[0] - n[0] * .1, 5.35, v[1] - n[1] * .1), (u[0] - n[0] * .1, 5.35, u[1] - n[1] * .1)], None, (m[0], 99, m[1]), 'greywash#b9b3a6', 0)
        for i in range(2): floor_(k, W, 4.5 + i * 3.1, 3.1, [dict(k='balc', out=0, dc='mt#3a3a3c'), dict(k='balc', rail='bars', out=.9)][i], R(62 + i), 'stucco#e6bf6a', 'stucco#efe6cc')
        k.box(0, 10.7, -6.5, W, 11.4, 0, 'stucco#e2ba66', lm=4, skip='y'); k.quad((0, 10.7, 0), (W, 10.7, 0), (W, 10.7, -6.5), (0, 10.7, -6.5), 'concrete#a8a49a', lm=3); sides(k, W, 10.7, 'stucco#dcc58a', 6.5, which='r', roof=False)
        with k.at(.32, 1.95, .62, ry=-6): SG.put(k, 'cafe', .0, .0, 0, w=.66, h=.55, lm=20, thick=.09, side='pl#c9c5c0'); k.tube([(.05, .55, -.05), (.05, .62, -.35), (.05, .62, -.62)], .012, 'mt#3a3a3a', n=4)
        for a, b in ((.9, 1.0), (2.7, 1.1)):
            with k.at(a, 0, b): table(k, .6, .6, .68, 'mt#4a3426', 'mt#2a2420')
            for q in (-.55, .55):
                with k.at(a + q, 0, b + .05, ry=90 if q < 0 else -90): chair(k)
        from houses import pot_plant; pot_plant(k, 3.75, 0, .95, R(8)); pot_plant(k, 3.95, 0, .75, R(9))
    with face(k, CE, CF):                                                        # the way's south side: the café's flank with a door and a window, a pale green house, a cream one
        L = float(np.hypot(CE[0] - CF[0], CE[1] - CF[1])); d = L - 9.6
        with k.at(d, 0, 0):
            k.panel((5.1, 0, 0), (1, 0, 0), (0, 1, 0), 4.5, 4.1, 'stucco#d6d3c9', [(2.45, .15, 3.35, 2.45), (.60, .96, 1.46, 2.17), (2.7, 3.05, 3.5, 3.42), (.70, 2.72, 1.0, 3.14)], lm=14); k.box(7.5, 0, 0, 8.5, .15, .25, 'oldcement#a89c90', lm=8, skip='yz')
            k.quad((7.5, .1, -.12), (8.5, .1, -.12), (8.5, 2.5, -.12), (7.5, 2.5, -.12), 'mt#1a1715', lm=0)
            with k.at(7.56, .16, -.06): leaf(k, .88, 2.28, 'mt#cfc4a8', panels=2, glass=1, gmat='gl#2f2a26', lm=12)
            k.quad((7.8, 3.05, -.10), (8.6, 3.05, -.10), (8.6, 3.42, -.10), (7.8, 3.42, -.10), 'mt#1c1a18', lm=0); k.quad((5.8, 2.72, -.05), (6.1, 2.72, -.05), (6.1, 3.14, -.05), (5.8, 3.14, -.05), 'gl#9fb4c4', lm=0); frame(k, 5.77, 2.69, 6.13, 3.17, .015, .035, 'mt#4a4a48', d=.03)
            window(k, 5.7, .96, 6.56, 2.17, z=-.08, n=2, rows=2, mat='pl#d9d4c8'); frame(k, 5.63, .88, 6.63, 2.25, .03, .07, 'pl#cfc9bc', d=.04)
            k.box(5.32, 0, .05, 6.2, .68, .50, 'mt#2c241e', lm=8); [k.box(5.36, y, .50, 6.16, y + .03, .515, 'mt#3f342b', lm=0) for y in (.12, .36, .60)]; [k.lathe([(1e-3, 0), (.13, 0), (.165, .30), (.175, .30), (.175, .33), (.15, .33), (.12, .06), (1e-3, .06)], 'pl#6f7678', 14) if 0 else k.cyl((x, .68, .28), (x, 1.0, .28), .165, 'pl#' + q, n=12) for x, q in ((5.55, '6f7678'), (5.95, '7f8482'))]
            [k.cyl((x, 0, .30), (x, h, .30), .15, 'mt#' + q, n=12) for x, h, q in ((6.62, .40, '3c3a36'), (6.98, .44, '34322e'))]; k.cyl((6.60, .40, .30), (6.60, .52, .30), .11, 'mt#8a7a5a', n=10); k.cyl((5.27, .45, .07), (5.27, 4.0, .07), .05, 'pl#77746e', n=8)
            k.panel((5.1, 4.1, 0), (1, 0, 0), (0, 1, 0), 4.5, 6.6, 'stucco#e2ba66', [(1.7, 1.3, 2.9, 2.7), (1.7, 4.3, 2.9, 5.7)], lm=6); [window(k, 6.8, y, 8.0, y + 1.4, z=-.1, n=2, mat='mt#4a3a30') for y in (5.4, 8.4)]; k.box(8.95, 1.62, .0, 9.35, 1.86, .006, 'cl#b0242c', lm=0)
            [k.quad((x, 0, -.13), (x_, 0, -.13), (x_, 2.55, -.13), (x, 2.55, -.13), 'mt#1a1512', lm=0) for x, x_ in ((2.2, 4.5), (-.95, .85))]
            m = 'stucco#a8cdb8'; k.panel((1.1, 0, 0), (1, 0, 0), (0, 1, 0), 4.0, 6.4, m, [(1.15, 0, 3.35, 2.5)], lm=10); [k.box(1.1 + a, 0, 0, 1.34 + a, 3.6, .08, 'stucco#7ab0b0', lm=8) for a in (.0, 3.76)]; [k.box(1.09 + a, y, .08, 1.35 + a, y + .26, .12, 'stucco#8fc0be', lm=0) for a in (.0, 3.76) for y in np.arange(.5, 3.2, .42)]
            for i in range(4):
                with k.at(2.27 + i * .55, .05, -.06): leaf(k, .53, 2.4, 'mt#4a2626', panels=4, lm=8)
            k.box(1.34, 2.72, 0, 4.86, 2.86, .10, 'stucco#7ab0b0', lm=6)
            # blue and white, over the whole width of the way: high along the café's wall, its outer bar by the old house, lower toward the far end
            with k.at(-d, 0, 0):
                a, z0, z1 = L - 6.2, 2.56, 2.72; P = np.array([(a, 4.00, .03), (L + .5, 4.06, .03), (a, 2.74, z0), (L + .5, 3.22, z1)])
                k.sheet(lambda u, v: np.array([(P[0, i] * (1 - u) + P[1, i] * u) * (1 - v) + (P[2, i] * (1 - u) + P[3, i] * u) * v - (i == 1) * (.06 * np.sin(np.pi * v) + .012 * np.sin(u * 60) * v) for i in range(3)]), 22, 5, 'xanhsoc', lm=14)
                k.cyl(tuple(P[2] - [.05, .02, 0]), tuple(P[3] - [-.05, .02, 0]), .022, 'mt#4a4a44', n=6); k.cyl(tuple(P[0] - [0, .03, 0]), tuple(P[1] - [0, .03, 0]), .018, 'mt#4a4a44', n=5)
                for t_ in (.0, .36, .70, 1.): p, q = P[0] * (1 - t_) + P[1] * t_, P[2] * (1 - t_) + P[3] * t_; k.cyl(tuple(p - [0, .03, 0]), tuple(q - [0, .03, 0]), .018, 'mt#4a4a44', n=5); k.cyl((p[0], p[1] - .95, .03), tuple(p * .28 + q * .72 - [0, .06, 0]), .016, 'mt#4a4a44', n=5)
            k.tube([(1.75, 2.90, .1), (3.10, 3.95, .1), (4.45, 2.90, .1)], .07, 'mt#5a9a98', n=4); skin(k, [(2.85, 3.12, .03), (3.35, 3.12, .03), (3.10, 3.50, .03)], None, (3, 3, 9), 'stucco#5f9a98', 0)
            k.panel((-d, 0, 0), (1, 0, 0), (0, 1, 0), 1.1 + d, 6.4, 'stucco#e8dcc0', [(d - .9, 0, d + .8, 2.4)], lm=8); [_lf(k, -.88 + i * .84, .83, 2.35) for i in range(2)]; k.box(-d + .4, 0, 0, 5.05, .13, .34, 'oldcement#a89c90', lm=8, skip='z', mats={'Z': 'oldcement#8f8478'})
            with k.at(.05, 1.78, .62, ry=90): SG.put(k, 'so3', -.25, 0, 0, w=.50, h=.62, lm=10, thick=.03, side='pl#dfe2e4', two=True)
    with face(k, Y1, H0):                                                        # yellow houses, brown striped cloths, steel doors
        tube(k, 5.3, 7.3, 4, '#e2bd72', '#efe4c6', 'eat', 3.9, 3.2, [dict(k='win', fr='pl#e8e8e4', w=1.4, ac=1), dict(k='balc', rail='bars'), dict(k='win')], seed=8, gq=dict(x0=1.4, x1=4.5, in_='stucco#cfc6b0'), awn=dict(y=3.95, out=1.9, drop=.30, mat='awn#7a4a34', hem=.55))
        ell(k, (.05, 3.65, 1.95), (.05, .06, .06), 'pl#c23a44', 9, 6)
        with k.at(5.3, 0, 0): tube(k, 5.3, 7.3, 4, '#dcb668', '#e9dcb8', 'door', 3.6, 3.2, [dict(k='win', fr='pl#e8e8e4', w=1.5), dict(k='win', fr='pl#e8e8e4', w=1.3)], seed=9, gq=dict(x0=2.1, x1=3.7, dc='me#a8a49a', n=4), top='flat')
    row14.house_far(k, SG)                                                          # the shop at the bend
def pink14(k):
    """the pink and white house across the end: what one sees from the street down the whole length of the lane. A green shop, a window over a band of brick, round balconies one over the other, two arches at the top"""
    pk, wt, ln = 'stucco#e6b2aa', 'stucco#f1e9e4', 'mt#cf8f88'; W = 3.2; H = (5.0, 8.4, 11.9, 15.6)
    with face(k, (50.85, 5.25), (47.65, 5.25)):
        wall(k, W, 4.0, 'stucco#b58a82', [(1.6, 0, 3.0, 2.9)], lm=12, depth=.12)
        with k.at(0, 0, -.12): inside(k, 1.6, 3.0, 2.9, 3.2, np.random.default_rng(77), 'stucco#74d49a', 'whitetile#d8dcd0', 'none')
        [k.box(x, .1, -.08, x + .05, 2.9, -.03, 'mt#b8924a', lm=0) for x in (1.6, 2.28, 2.95)]; k.box(1.45, 2.95, 0, W, 3.75, .10, 'stucco#d9d6d2', lm=6); k.box(1.3, 3.75, 0, W, 4.05, .45, 'stucco#c8807a', lm=8, skip='z'); k.box(0, 4.0, 0, W, 4.7, .06, 'stucco#c98d86', lm=8, skip='z')
        for i, y in enumerate(H[:3]):
            h = H[i + 1] - y; wall(k, W, y + h, wt, [(1.75, y + 1.15, 3.0, y + 2.85), (.55, y + .5, .8, y + 2.4)] if i < 2 else [], lm=10, depth=.1, y0=y)
            q = [(W, 0.), (W, .55), (1.5, .62)] + [(1.5 - 1.55 * np.sin(a), .02 + .60 * np.cos(a)) for a in np.linspace(.3, np.pi / 2, 6)] + [(-.05, -1.2), (.4, -1.2), (.4, 0.)]
            [overhang(k, r, y - .32, y, wt if i else 'stucco#efe6e0', 8) for r in ([(W, 0.), (W, .55), (1.5, .62), (1.5, 0.)], [(1.5, 0.)] + q[2:9] + [(-.05, 0.)])]
            if i < 2:
                window(k, 1.75, y + 1.15, 3.0, y + 2.85, z=-.07, n=2, rows=1, mat='pl#f2f4f2', glass='gl#2f4a46'); k.box(1.75, y + .25, 0, 3.0, y + 1.08, .05, 'redbrick#e6a274', lm=6); k.quad((.55, y + .5, -.09), (.8, y + .5, -.09), (.8, y + 2.4, -.09), (.55, y + 2.4, -.09), 'gl#3f7a70', lm=0); [k.box(.98, y + .2 + j * .33, 0, 1.62, y + .225 + j * .33, .012, ln, lm=0) for j in range(9)]
                with k.at(.62, y + 2.3, .0): acbox(k)
            else:
                [arch_(k, x, y + .0, 1.3, 3.1, .02, 'mt#5a4a48') for x in (.15, 1.75)]; [arch_(k, x - .07, y + .0, 1.44, 3.2, .010, pk) for x in (.15, 1.75)]; bars(k, (0, .5), (W, .5), y + .05, y + .9, .12, 'mt#7a8a90'); [k.box(x, y + 1.0, .12, x + w_, y + 2.0, .14, 'cl#' + c, lm=0) for x, w_, c in ((.4, .3, '5a6a9a'), (.8, .25, 'd8d4dc'), (2.0, .35, 'b85a4a'), (2.5, .28, '3a5a6a'))]
        k.box(-.05, H[3], -6.9, W, H[3] + .5, .1, wt, lm=5, skip='y'); [skin(k, [(x, 0, 0), (x, 0, -6.9), (x, H[3], -6.9), (x, H[3], 0)], None, (x + q * 9, 6, -4), 'stucco#e2cfc6', 5) for x, q in ((0, -1), (W, 1))]; k.quad((0, H[3], 0), (W, H[3], 0), (W, H[3], -6.9), (0, H[3], -6.9), 'concrete#a8a49a', lm=3); skin(k, [(0, 0, -6.9), (W, 0, -6.9), (W, H[3], -6.9), (0, H[3], -6.9)], None, (1, 5, -99), 'stucco#d8c8be', 3)
def _lf(k, x, w, h):
    with k.at(x, .03, -.06): leaf(k, w, h, 'mt#5a2a28', panels=4, lm=8)
def meters_(k):
    for i, y in enumerate((2.3, 2.85, 3.4)): k.box(-.42, y, .14, .42, y + .5, .34, 'pl#d8d2bc', r=.01, lm=8); [k.box(-.36 + j * .27, y + .15, .341, -.16 + j * .27, y + .4, .345, 'gl#3a4448', lm=0) for j in range(3)]
def chair(k): k.box(-.2, .40, -.2, .2, .43, .2, 'mt#c9a050', lm=0); [k.box(a - .015, 0, b - .015, a + .015, .42 if b > 0 else .85, b + .015, 'mt#1c1a18', lm=0) for a in (-.18, .18) for b in (-.18, .18)]; k.box(-.18, .66, -.2, .18, .82, -.18, 'mt#c9a050', lm=0)
def ground_glass(k, x0, x1, y1):
    k.quad((x0, .14, -.12), (x1, .14, -.12), (x1, y1, -.12), (x0, y1, -.12), 'gl#39483f', lm=8); m = 'mt#b8924a'; frame(k, x0, .02, x1, y1, -.06, .07, m); [k.box(x0 + (x1 - x0) * i / 5 - .03, .05, -.12, x0 + (x1 - x0) * i / 5 + .03, y1, -.06, m, lm=0) for i in range(1, 5)]; k.box(x0, 1.0, -.12, x1, 1.05, -.06, m, lm=0); k.box(x0, 2.1, -.12, x1, 2.16, -.06, m, lm=0); k.box(x0 - .1, 0, 0, x1 + .1, .14, .3, 'granite#b98070', lm=8, skip='yz')
def tube_block(k, x0, z0, x1, z1, h, c):
    """a plain neighbour with windows north and west"""
    block(k, x0, z0, x1, z1, 0, h, c, lm=5, par=.7)
    for y in (4.2, 7.3):
        for x in (1.2, 4.4): k.quad((x + 1.5, y, z0 - .01), (x, y, z0 - .01), (x, y + 1.5, z0 - .01), (x + 1.5, y + 1.5, z0 - .01), 'gl#39464c', lm=4); 
        for z in (1.4, 4.4): k.quad((x0 - .01, y, z), (x0 - .01, y, z + 1.4), (x0 - .01, y + 1.5, z + 1.4), (x0 - .01, y + 1.5, z), 'gl#39464c', lm=4)
    k.quad((x0 + 3.2, .05, z0 - .02), (x0 + .4, .05, z0 - .02), (x0 + .4, 2.7, z0 - .02), (x0 + 3.2, 2.7, z0 - .02), 'roller#b8bcba', lm=8)
def foodstall(k):
    table(k, 1.0, .65, .70, 'pl#b5653a', 'mt#4a3a30'); k.box(-.38, .70, -.2, .12, .73, .2, 'steelm', lm=0); g = np.random.default_rng(3); [ell(k, (g.uniform(-.33, .08), .75, g.uniform(-.15, .15)), (.05, .02, .014), 'mt#6a3220', 6, 4) for _ in range(24)]; k.cyl((.30, .70, -.05), (.30, .88, -.05), .035, 'gl#d2501e', n=9); k.cyl((.30, .88, -.05), (.30, .94, -.05), .014, 'gl#c8321e', n=7); k.box(.10, .70, .08, .28, .78, .24, 'pl#e8ecec', lm=0)
    with k.at(.95, 0, -.1): k.lathe([(1e-3, 0), (.24, 0), (.25, .48), (.27, .5), (.22, .5), (1e-3, .42)], 'mt#2f4a40', 16)
def stuff14(k, SG):
    """bikes, stalls, wires, flags: what stood about on 1 March 2014"""
    with here_bikes(k): pass
    # overhead: the bundles of cable from post to post and along the fronts
    A = [(55.75, 6.6, -27.3), (54.3, 6.1, -18.0), (53.0, 6.0, -9.0), (51.55, 6.4, 2.5)]
    for i, (a, b) in enumerate(zip(A[:-1], A[1:])): wires(k, a, b, 13, .55, .013, .36, i + 3)
    wires(k, (55.8, 6.4, -27.4), (56.6, 6.9, -44.5), 9, .7, .013, .30, 8)
    wires(k, (55.85, 7.8, -27.05), (54.55, 4.75, -16.2), 26, .75, .0095, 1.0, 71); wires(k, (54.55, 4.75, -16.2), (53.45, 4.35, -11.2), 18, .35, .0095, .55, 72); wires(k, (53.45, 4.35, -11.2), (52.3, 4.4, -5.2), 12, .35, .0095, .40, 73); wires(k, (55.8, 5.6, -27.2), (55.35, 4.75, -19.4), 7, .5, .008, .5, 74)
    wires(k, (56.6, 6.9, -44.5), (46.9, 4.35, -41.2), 12, .55, .012, .34, 75); [k.tube([(x + r * np.cos(a), y + r * 1.5 * np.sin(a), z - .3 * np.cos(a)) for a in np.linspace(0, 6.283, 13)], .007, 'mt#15161a', n=4, caps=False) for x, y, z, r in ((54.6, 4.55, -16.1, .24), (54.5, 4.4, -15.7, .17), (53.5, 4.1, -11.3, .20))]
    from houses import pot_plant
    pot_plant(k, 58.05, 0, -21.02, np.random.default_rng(21)); [ell(k, (58.05 + x, y, -21.02 + z), (.045, .032, .045), 'cl#d8202a', 8, 5) for x, y, z in ((-.10, .62, .05), (.09, .70, -.04), (.02, .58, .12))]
    for i, (a, b) in enumerate((((55.75, 5.4, -27.3), (50.6, 5.0, -31.)), ((54.3, 5.6, -18.0), (50.0, 5.1, -21.)), ((53.0, 5.3, -9.0), (49.3, 4.9, -5.)))): wires(k, a, b, 4, .4, .009, .15, i + 20)
    flagstaff(k, 54.64, 4.47, -18.8, -.3); slamp(k, 55.95, 7.3, -27.3, -.4, -1); slamp(k, 51.0, 7.0, 2.6, -1, -.25); slamp(k, 53.3, 5.9, -12.0, -1, 0, .7); slamp(k, 36.2, 5.6, 4.1, 0, -1, .7)
    for i, (a, b, n) in enumerate((((51.6, 6.4, 2.4), (44.9, 4.5, 3.15), 13), ((44.9, 4.5, 3.15), (37.6, 3.75, 3.22), 13), ((37.6, 3.75, 3.22), (30.4, 3.66, 3.30), 13), ((30.4, 3.66, 3.30), (27.0, 3.9, 3.9), 6), ((30.4, 3.7, 3.28), (34.7, 4.75, 1.35), 20), ((34.7, 4.75, 1.35), (39.4, 5.7, 1.05), 20), ((39.4, 5.7, 1.05), (51.6, 6.4, 2.4), 14))): wires(k, a, b, n, .28 if i else .5, .0085, .42, i + 40)
    wires(k, (30.4, 3.66, 3.3), (29.8, 4.6, .3), 3, .3, .008, .12, 61); wires(k, (39.4, 5.7, 1.05), (41.0, 4.9, 3.2), 3, .3, .008, .12, 62)
    row14.flags(k)
def flagstaff(k, x, y, z, s, down=False):
    d = np.array([s * .5, .8, 0]); p = np.array([x, y, z]); k.cyl(tuple(p), tuple(p + d * 1.2), .012, 'mt#8a6a4a', n=4); q = p + d * 1.15
    k.net(np.array([[q + [-s * .16 * v + .10 * np.sin(u * 5) * (1 - v), -.95 * u - .1, .55 * v + .07 * np.sin(u * 7 + v * 2)] for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)]), 'flag', lm=8, uv=np.array([[(1 - u, v) for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)]))
def cart(k):
    """a flat hand cart by the wall, a grey cloth over its handle"""
    with k.at(41.6, 0, -.25, ry=4):
        k.box(-.55, .22, -.33, .55, .28, .33, 'mt#7a5e44', lm=8); [k.box(-.55, .28, z, .55, .30, z + .09, 'mt#8a6c50', lm=0) for z in (-.33, -.18, -.03, .12, .24)]; [k.box(x - .07, .0, z - .025, x + .07, .15, z + .025, 'mt#1c1c1c', r=.02, lm=0) for x in (-.42, .42) for z in (-.28, .28)]
        k.tube([(.53, .28, -.30), (.60, .95, -.30), (.60, .95, .30), (.53, .28, .30)], .014, 'mt#3a3a3a', n=5); k.sheet(lambda u, v: np.array([.60 - .10 * np.cos(np.pi * v), .97 - .84 * abs(v - .5) * (1 - .12 * np.sin(u * 9)), -.34 + .68 * u]), 8, 6, 'cloth2#6f7a70', lm=8)
@contextmanager
def here_bikes(k):
    for x, z, a, c, kd in ((29.00, .78, 176, '#2a3a5a', 'wave'), (29.74, .33, 187, '#23252a', 'wave'), (36.7, .62, 6, '#e4e6e4', 'scooter'), (38.4, 3.52, 205, '#c8a028', 'wave'), (42.0, 3.25, 172, '#1c2c5a', 'scooter'), (42.9, -.45, 168, '#23252a', 'scooter')):
        with k.at(x, 0, z, ry=a): moto(k, c, kd)
    for x, z, a, c, kd in ((49.15, -2.0, 92, '#b8242a', 'wave'), (49.55, -4.7, 262, '#8a1a1c', 'wave'), (49.45, -3.3, 268, '#23252a', 'wave'), (52.0, -24.75, 115, '#2c3134', 'scooter'), (55.65, -25.65, 4, '#15388a', 'scooter'), (54.45, -27.5, 286, '#1f3f3a', 'wave'), (55.3, -27.65, 308, '#23252a', 'scooter')):
        with k.at(x, float(rise(z)), z, ry=a): moto(k, c, kd)
    with k.at(55.20, PG, -39.45, ry=94): moto(k, '#ece4cc', 'wave')
    with k.at(52.6, 0, -6.6, ry=80): xe_cycle(k)
    with k.at(56.40, 0, -23.6, ry=96): xe_cycle(k, 'me#a02a24')
    with k.at(34.1, 0, .72, ry=6): xe_cycle(k, 'me#2a5a9a')
    with k.at(44.5, 0, 3.40, ry=168): xe_cycle(k, 'me#d8dad8')
    cart(k)
    with k.at(45.9, 0, -.80, ry=1):                                             # the carpenter's bench under the shutters, his notched blocks on it
        k.box(-1.0, .42, -.24, 1.0, .50, .24, 'mt#4a4642', lm=8); [k.box(q - .03, 0, -.2, q + .03, .42, .2, 'mt#4a4642', lm=0) for q in (-.9, .9)]
        for x, a, b in ((.55, 24, 8), (.86, 80, -4), (.10, 30, -12)):
            with k.at(x, .5, -.02, ry=a, rx=b): row14.plank(k, [(-.14, 0), (.14, 0), (.14, .48), (.0, .34), (-.14, .48)], .06, 'mt#33261f')
    with k.at(51.45, float(rise(-37.0)), -37.0, ry=90): stall(k, None)
    k.cyl((51.75, 3.18, -36.9), (51.75, 2.52, -36.9), .005, 'mt#1c1c1e', n=4, caps=False); ell(k, (51.75, 2.47, -36.9), (.032, .042, .032), 'litb', 8, 6); k.lamp('bulb', 0, (51.75, 2.47, -36.9), r=.05)                       # the bulb the stall has at night
    # a striped sheet over the stall: its high edge along 296's wall and the grey house's balcony, over a cord from the western post's iron, down to the lane; a violet one by the eastern post
    q = (0, .10, .20, .50, .75, 1); N, C, O = (np.array(p) for p in ([(50.42, 4.07, -38.75), (50.47, 4.06, -38.15), (50.55, 4.04, -37.5), (50.90, 3.97, -35.58), (51.47, 4.02, -34.2), (51.52, 4.04, -32.6)], [(50.9, 3.72, -38.9), (51.3, 3.42, -38.6), (51.55, 3.28, -37.85), (51.82, 3.20, -35.73), (51.96, 3.28, -34.28), (51.90, 3.50, -32.66)], [(51.3, 3.33, -39.0), (51.75, 2.98, -38.75), (52.3, 2.72, -38.0), (53.06, 2.53, -35.93), (53.22, 2.62, -34.4), (53.25, 2.88, -32.9)]))
    at = lambda P, u: np.array([np.interp(u, q, P[:, i]) for i in range(3)]); up = lambda u, v: np.array([0 * u, -.035 * np.sin(np.pi * np.clip(v / .45, 0, 1)) - .085 * np.sin(np.pi * np.clip((v - .45) / .55, 0, 1)) + .012 * np.sin(u * 47) * v, 0 * u])
    k.sheet(lambda u, v: np.where(v < .45, at(N, u) * (1 - v / .45) + at(C, u) * (v / .45), at(C, u) * (1 - (v - .45) / .55) + at(O, u) * ((v - .45) / .55)) + up(u, v), 30, 11, 'batsoc', lm=14)
    k.tube([(51.5, 3.62, -39.3)] + [tuple(p - [0, .012, 0]) for p in C[1:]] + [(52.9, 3.6, -31.6)], .006, 'mt#5a2626', n=4); [wire(k, a, b, .05, .006, 6, 'mt#d8d4c8') for a, b in (((51.5, 3.98, -39.3), (54.3, 3.13, -36.2)), ((51.52, 4.04, -32.6), (54.3, 3.13, -36.2)), ((53.25, 2.88, -32.9), (56.85, 3.5, -31.0)))]
    k.net(np.moveaxis((lambda u, v: np.array([54.3 + 3.6 * u + .7 * v - 1.0 * u * v, 3.12 + .22 * u + .12 * v - .22 * np.sin(np.pi * u) * np.sin(np.pi * v), -36.2 + .5 * u + v * (3.5 + .1 * u)]))(*np.meshgrid(np.linspace(0, 1, 10), np.linspace(0, 1, 9))), 0, -1), 'cloth2#332b60', 12, two=True, thick=.008); k.tube([(54.3, 3.13, -36.2), (56.1, 3.21, -35.98), (57.9, 3.35, -35.7)], .022, 'cl#e06a2a', n=5); [wire(k, p, q, .03, .006, 5, 'mt#d8d4c8') for p, q in (((54.3, 3.12, -36.2), (55.76, 3.6, -38.9)), ((57.9, 3.35, -35.7), (55.78, 3.7, -38.9)))]
    for i, (x, z) in enumerate(((56.65, -36.6), (57.0, -35.1), (55.9, -34.9))):
        with k.at(x, float(rise(z)) if x < 57.1 else .13, z): table(k, .75, .5, .5, 'pl#2a62b0', 'pl#2a62b0'); [stool_at(k, a, b, '#b8322a') for a, b in ((-.55, .05), (.5, -.1), (0, .5))]
    yield
from xe import cycle as xe_cycle
def lane14(k, SG, era='14'):
    ground14(k, era); gate(k, SG, era); row14.north_side(k, SG); west14(k, SG); mouth14(k, SG, era); east14(k, SG); row14.south_side(k, SG); stuff14(k, SG)
    with k.at(50.9, 0, 5.0): tube_block(k, 0, 0, 8, 7, 9.8, 'stucco#dcc27e')
    pink14(k)
def lane98(k, SG):
    """the same plots some fifteen years earlier: lower, limewashed, wooden shutters, few boards"""
    ground14(k, '98'); gate(k, SG, '98'); O = dict(top='pitch', tank_=False); W2 = [dict(k='shut', dc='mt#3a6a52'), dict(k='win', fr='mt#8a7a5a', gr='mt#4a4a44')]; B2 = [dict(k='balc', rail='solid', dc='mt#3a6a52'), dict(k='win', fr='mt#8a7a5a')]
    for x0, w, fl, col, gk, z, up, s in ((24.12, 5.62, 2, '#dcc99a', 'door', -.36, W2, 2), (29.76, 2.77, 1, '#d8d2c0', 'goods', -.02, W2, 3), (32.55, 2.83, 2, '#cfd6c8', 'door', -.16, B2, 4), (35.40, 3.78, 2, '#e2c08a', 'door', -.12, W2, 5), (39.20, 3.98, 1, '#d8ceb4', 'door', -.92, W2, 6), (43.20, 4.1, 2, '#e4cf96', 'door', -1.02, B2, 7)):
        with nside(k, x0, z): tube(k, w, 9, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    for x1, w, fl, col, gk, up, s, z in ((31.90, 3.70, 1, '#d8cc9e', 'goods', W2, 11, 4.26), (35.62, 3.70, 1, '#d2ccb4', 'door', W2, 15, 4.26), (40.50, 4.86, 2, '#cdd2c4', 'door', B2, 12, 4.26), (44.0, 3.48, 1, '#dcc6a0', 'door', W2, 13, 4.30), (47.6, 3.58, 2, '#e2b89a', 'goods', B2, 14, 4.20)):
        with sside(k, x1, z): tube(k, w, 9, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=s + 100, wall='limewhite' if s % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if s % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    S = lambda d: along(S0, S1, d)
    for A, B, fl, col, gk, up, q in ((S0, S(7.4), 2, '#e4cf96', 'door', W2, 21), (S(7.4), S1, 2, '#dcd6c0', 'door', B2, 22), (N4, N2, 2, '#d8dcd2', 'door', W2, 23), (N2, NX, 1, '#e0c49a', 'goods', W2, 24), (G0_, G1_, 2, '#b9b6aa', 'door', B2, 25)):
        w = float(np.hypot(B[0] - A[0], B[1] - A[1]))
        with face(k, A, B): tube(k, w, 8, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=q + 100, wall='limewhite' if q % 2 else 'stucco', gq=dict(x0=w * .5 - 1.1, x1=w * .5 + 1.1, dc='mt#3f6a54' if q % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    with face(k, G1_, C1): w = float(np.hypot(C1[0] - G1_[0], C1[1] - G1_[1])); k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), w, 6.8, 'greywash#cfc8b8', [(1.35, 0, 3.4, 2.26)], lm=10); k.quad((1.35, 0, -.16), (3.4, 0, -.16), (3.4, 2.26, -.16), (1.35, 2.26, -.16), 'greywash#a8a090', lm=6); gable(k, 0, -4.6, w, 0, 6.8, 1.1, 'scales', along='x', over=.2, wall='greywash#cfc8b8', lm=5)
    with face(k, C1, (C1[0] - 4.095, C1[1] - .207)): tube(k, 4.1, 5.9, 2, '#d8cda8', '#e8e0cc', 'goods', 3.5, 3.2, B2, seed=131, SG=SG, sign='hd98', **O)
    old = 'greywash#c9c2b4'
    with face(k, O1, O0): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), 10.2, 6.0, old, [(4.3, .15, 5.3, 2.35), (.6, 4.0, 1.7, 5.3), (7.2, 3.9, 8.2, 5.2)], lm=10); [window(k, a, b, a + w_, b + h_, z=-.1, n=2, mat='mt#4a3a30', grille='mt#3a3a36') for a, b, w_, h_ in ((.6, 4.0, 1.1, 1.3), (7.2, 3.9, 1., 1.3))]; _lf(k, 4.32, .96, 2.15); k.quad((3.9, -.05, -.16), (5.7, -.05, -.16), (5.7, 2.6, -.16), (3.9, 2.6, -.16), 'mt#1a1715', lm=0)
    with face(k, (FW[0] + .02, FW[1] + .02), O1): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), .75, 6.0, old, [], lm=10)               # its end on the street's side, a hand's breadth behind the next house's front
    with k.at(55.95, 0, -27.2): k.box(-.13, 0, -.13, .13, 7.6, .13, 'concrete#a29888', lm=10)
    with face(k, FE, FW):
        for a, w, fl, col, gk, up, q in ((0, 6.9, 1, '#d8c69a', 'door', W2, 61), (6.9, 5.7, 2, '#dcd6c0', 'door', B2, 62)):
            with k.at(a, 0, 0): tube(k, w, 7.0, fl, col, '#e8e0cc', gk, 3.4, 3.1, up, seed=q + 100, wall='limewhite', gq=dict(x0=w * .5 - 1.2, x1=w * .5 + 1.2, dc='mt#7a4a30' if q % 2 else 'mt#3f6a54'), par=0, **O)
    with face(k, O0, OE): k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), float(np.hypot(OE[0] - O0[0], OE[1] - O0[1])), 4.2, old, lm=8)
    with face(k, OE, CE):                                                        # the side way's end: a gate of sheet steel between two posts, a tree behind it
        W = float(np.hypot(OE[0] - CE[0], OE[1] - CE[1])); [k.box(x, 0, -.18, x + .34, 2.5, .16, 'limewhite#e2dcc8', lm=10) for x in (0, W - .34)]; k.box(.34, .06, -.03, W - .34, 2.15, .0, 'mt#4a6a5c', lm=10); [k.box(.34 + i * .245, .10, .0, .37 + i * .245, 2.12, .02, 'mt#3f5c50', lm=0) for i in range(1, 9)]
    tree(k, 70.35, -20.35, 0, 3.6, .72, 90, 'broad', .6, seed=12, trunk=.05)
    for A, B, fl, col, gk, up, q in ((CF, Y1, 2, '#e2dccb', 'door', B2, 41), (Y1, along(Y1, H0, 5.3), 2, '#e0c07a', 'door', W2, 42), (along(Y1, H0, 5.3), H0, 1, '#d8c69a', 'door', W2, 43)):
        w = float(np.hypot(B[0] - A[0], B[1] - A[1]))
        with face(k, A, B): tube(k, w, 6.5 if q == 41 else 7.3, fl, col, '#e8e0cc', gk, 3.3, 3.1, up, seed=q + 100, wall='limewhite' if q % 2 else 'stucco', gq=dict(dc='mt#3f6a54' if q % 3 else 'mt#7a4a30'), par=.0 if fl == 1 else .6, **O)
    with face(k, CE, CF): L = float(np.hypot(CE[0] - CF[0], CE[1] - CF[1])); d = L - 9.6; k.panel((0, 0, 0), (1, 0, 0), (0, 1, 0), L, 4.6, 'limewhite#d8d0bc', [(3. + d, 0, 4.6 + d, 2.3), (7.4 + d, 0, 8.4 + d, 2.2)], lm=8); [_lf(k, a + d, b, 2.2) for a, b in ((3.02, .78), (3.8, .78), (7.42, .96))]; k.quad((2.4 + d, -.05, -.16), (9.2 + d, -.05, -.16), (9.2 + d, 2.6, -.16), (2.4 + d, 2.6, -.16), 'mt#1a1715', lm=0)
    with face(k, H0, (52.36, 3.0)): tube(k, 7.4, 8, 2, '#d8c69a', '#e8e0cc', 'goods', 3.3, 3.1, B2, seed=151, SG=SG, gq=dict(x0=1.8, x1=5.6), **O)
    with mouth(k): posts(k, False)
    for i, (a, b) in enumerate((((55.9, 6.2, -27.2), (54.2, 6., -15.4)), ((54.2, 6., -15.4), (51.4, 6., 2.6)))): wires(k, a, b, 4, .6, .010, .25, i + 3)
    with k.at(54.2, 0, -15.4): k.box(-.11, 0, -.11, .11, 7.4, .11, 'concrete#a29888', lm=10)
    with k.at(51.45, 0, 2.6): k.box(-.12, 0, -.12, .12, 7.4, .12, 'concrete#a29888', lm=10)
    slamp(k, 54.2, 6.6, -15.4, -1, 0, .8, old=True); slamp(k, 51.45, 6.6, 2.6, -1, -.2, .9, old=True); slamp(k, 55.9, 6.4, -27.3, -.4, -1, .9, old=True)
    for x, z, a in ((55.6, -23.6, 95), (49.9, -12.6, 262), (52.6, -8.4, 85)):
        with k.at(x, 0, z, ry=a): xe_cycle(k, 'me#3a4a5a')
    with k.at(51.1, 0, -29., ry=265): moto(k, '#7a1c22', 'wave')
    with k.at(50.9, 0, 5.0): tube_block(k, 0, 0, 8, 7, 6.4, 'stucco#dcc99a')
    k.panel((28.2, 0, 4.23), (-1, 0, 0), (0, 1, 0), 2.35, 2.4, 'limewhite#d8d0bc', lm=12); k.box(25.85, 2.4, 4.18, 28.2, 2.47, 4.45, 'oldcement#b0a698', lm=0)
    slamp(k, 32.0, 5.4, 4.1, 0, -1, .7, old=True)
    for x, z, h, r_, s_ in ((44.5, 13., 6.5, 2.6, 3), (36., 12.5, 5.8, 2.2, 8)): tree(k, x, z, 0, h, r_, 240, 'broad', .95, seed=s_, trunk=.13)
    for i, (a, b) in enumerate((((51.6, 6., 2.4), (38.6, 5.2, 3.9)), ((38.6, 5.2, 3.9), (27.2, 4.4, 3.9)))): wires(k, a, b, 4, .5, .010, .2, i + 40)
    with k.at(31.0, 0, .75, ry=14): xe_cycle(k)
    with k.at(29.2, 0, 3.7, ry=170): foodstall(k); stool_at(k, -.6, .5, '#8a5a34'); stool_at(k, .3, .6, '#8a5a34')
def shapes(k, SG, era):
    whole, _h.leaf = _h.leaf, leaf
    with school.here(k): lane98(k, SG) if era == '98' else lane14(k, SG, era)
    _h.leaf = whole
