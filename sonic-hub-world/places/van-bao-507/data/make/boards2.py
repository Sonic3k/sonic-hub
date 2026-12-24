"""more boards of the street, drawn afresh: the trade and nothing of anyone's name or number: tex/boards2.webp, and where each lies on it (boards2.json)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, os, glob, numpy as np
W = 1024; FT = {}; files = {os.path.basename(p): p for p in glob.glob('/usr/share/fonts/**/*.[to]tf', recursive=True)}
def F(n, s): return ImageFont.truetype(files[n], s)
BLK, BOLD, IT, SER, SCR, ANT = 'Inter-ExtraBold.otf', 'Inter-Bold.otf', 'Inter-BoldItalic.otf', 'CrimsonText-Bold.ttf', 'CrimsonText-BoldItalic.ttf', 'Anton-Regular.ttf'
SS = 2; got = []
def fit(d, t, cx, cy, w, h, c, f=BLK, stroke=0, sc='#ffffff', anchor='mm'):
    s = int(h * SS * 1.25)
    while s > 6:
        b = d.textbbox((0, 0), t, font=F(f, s), stroke_width=int(stroke * SS))
        if b[2] - b[0] <= w * SS and b[3] - b[1] <= h * SS * 1.15: break
        s -= 1
    d.text((cx * SS, cy * SS), t, font=F(f, s), fill=c, anchor=anchor, stroke_width=int(stroke * SS), stroke_fill=sc)
def B(n, w, h, bg, bg2=None):
    im = Image.new('RGB', (w * SS, h * SS), bg)
    if bg2:
        a, b = (np.array([int(q[i:i + 2], 16) for i in (1, 3, 5)], float) for q in (bg, bg2)); t = np.linspace(0, 1, h * SS)[:, None, None]; im = Image.fromarray(np.broadcast_to(a + (b - a) * t, (h * SS, w * SS, 3)).astype(np.uint8))
    got.append((n, w, h, im)); return ImageDraw.Draw(im)
def R(d, x0, y0, x1, y1, c, r=0, **k): d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], r * SS, fill=c, **k)
def E(d, x, y, r, c, r2=None): r2 = r2 or r; d.ellipse([(x - r) * SS, (y - r2) * SS, (x + r) * SS, (y + r2) * SS], fill=c)
def fruit(d, x0, x1, y, r, seed, cols=('#c4301f', '#e08a1a', '#5a9a2a', '#7a2a6a', '#e0c32a', '#3f7a2a')):
    g = np.random.default_rng(seed); x = x0
    while x < x1: q = r * g.uniform(.7, 1.15); c = cols[g.integers(len(cols))]; E(d, x, y - g.uniform(0, r * .4), q, c); E(d, x - q * .3, y - q * .45, q * .22, '#f4e9d0'); x += q * g.uniform(1.2, 1.7)
# ── east
d = B('vemaybay', 300, 92, '#e9f1f8', '#bcd6ec'); R(d, 0, 74, 300, 92, '#1f4f9c'); fit(d, 'ĐẠI LÝ BÁN VÉ MÁY BAY', 176, 26, 230, 22, '#1b3f8a'); [R(d, 74 + i * 37, 48, 106 + i * 37, 66, c, 2) for i, c in enumerate(('#c9252b', '#e8e8ea', '#c9252b', '#1f4f9c', '#e0b21f', '#5a2a7a'))]; fit(d, 'TRONG NƯỚC · QUỐC TẾ', 150, 83, 200, 10, '#ffffff'); d.polygon([(q[0] * SS, q[1] * SS) for q in ((6, 58), (58, 30), (66, 33), (48, 46), (54, 62), (47, 62), (38, 52), (12, 62))], fill='#2f6fc0')
d = B('bvdoc', 46, 150, '#2f63b5', '#234c94'); [fit(d, t, 23, 24 + i * 34, 40, 22, '#ffffff') for i, t in enumerate(('BÁN', 'VÉ', 'MÁY', 'BAY'))]
d = B('sach', 330, 60, '#8cc63a', '#6fae2c'); fit(d, 'THỰC PHẨM SẠCH', 190, 32, 260, 34, '#c81f1f', stroke=1.4); E(d, 28, 30, 18, '#ffffff'); E(d, 28, 30, 13, '#3f8f2f')
d = B('rau', 40, 210, '#7fbf3a', '#5fa52c'); [fit(d, t, 20, 18 + i * 25, 36, 15, '#ffffff') for i, t in enumerate(('RAU', 'HỮU', 'CƠ', '', 'RAU', 'AN', 'TOÀN'))]; E(d, 20, 194, 11, '#c4301f')
d = B('thuoc', 240, 90, '#f2f4f4'); R(d, 0, 62, 240, 90, '#1f4f9c'); fit(d, 'NHÀ THUỐC', 130, 32, 190, 38, '#1f3f96'); R(d, 12, 24, 30, 42, '#2f9a4a'); R(d, 18, 18, 24, 48, '#2f9a4a'); fit(d, 'BÁN THUỐC THEO ĐƠN', 120, 76, 200, 12, '#ffffff')
d = B('thuocdoc', 96, 160, '#f0f4f0'); R(d, 0, 42, 96, 160, '#3f9a45'); fit(d, 'NHÀ THUỐC', 48, 21, 88, 16, '#1f3f96'); R(d, 30, 58, 66, 122, '#9a5a24', 5); R(d, 34, 48, 62, 60, '#e9e9e2', 3); R(d, 30, 78, 66, 106, '#2f7f3a'); E(d, 72, 128, 6, '#f0efe6'); E(d, 82, 132, 6, '#f0efe6')
d = B('dulich', 400, 116, '#e4e6e4', '#d6dad8'); E(d, 58, 44, 27, '#d4574a'); E(d, 60, 44, 15, '#e4e6e4'); d.arc([14 * SS, 30 * SS, 100 * SS, 130 * SS], 200, 330, fill='#3a7fb0', width=13 * SS); fit(d, 'DU LỊCH', 236, 40, 200, 40, '#2f7fb8', SER); fit(d, 'TRAVEL & TOURS', 236, 82, 240, 20, '#c43a3a', SER)
d = B('ngo27', 84, 44, '#2a4f9a'); fit(d, 'NGÕ 27', 42, 16, 70, 17, '#eef0f4'); fit(d, 'PHỐ VẠN BẢO', 42, 34, 70, 9, '#eef0f4')
d = B('tham', 110, 230, '#8a4a7c', '#76396a'); fit(d, 'Spa', 54, 62, 92, 54, '#f0dfe9', SCR); fit(d, 'THẨM MỸ', 55, 122, 92, 20, '#f0dfe9'); [fit(d, t, 55, 158 + i * 22, 92, 12, '#e7cfe0', BOLD) for i, t in enumerate(('CHĂM SÓC DA', 'MASSAGE MẶT', 'TÓC · MÓNG'))]
d = B('salon', 390, 124, '#33242b', '#291c22'); fit(d, 'Beauty Salon', 214, 58, 250, 58, '#d6bd84', SCR); fit(d, 'LÀM ĐẸP · TẠO MẪU TÓC', 214, 100, 200, 13, '#cbb98f', BOLD); d.arc([26 * SS, 18 * SS, 84 * SS, 104 * SS], 60, 300, fill='#d6bd84', width=4 * SS)
d = B('n31', 104, 78, '#8f9391', '#7d8280'); R(d, 12, 50, 32, 66, '#c9252b'); fit(d, '31', 22, 58, 16, 11, '#ffffff'); fit(d, 'VẠN BẢO', 66, 58, 58, 11, '#f0f0ee', BOLD)
d = B('tui', 250, 92, '#2c2628', '#241f21'); R(d, 0, 74, 250, 92, '#a8232c'); fit(d, 'TÚI XÁCH', 122, 30, 200, 36, '#d8d2cf', ANT); fit(d, 'PHỤ KIỆN · THỜI TRANG', 126, 60, 210, 14, '#cfc8c6', BOLD); fit(d, 'HÀNG MỚI VỀ', 122, 83, 160, 10, '#ffffff')
d = B('chao2', 290, 70, '#c3cccd', '#b2bdbf'); fit(d, 'CHÁO LÒNG', 160, 42, 220, 34, '#bf2f28', stroke=1.2, sc='#e9ecec'); E(d, 30, 40, 20, '#5f8f9a'); E(d, 30, 40, 13, '#c9d6d8')
d = B('chaodoc', 84, 120, '#d5d2c6'); fit(d, 'CHÁO', 42, 38, 74, 24, '#bf3a45'); fit(d, 'LÒNG', 42, 70, 74, 24, '#bf3a45'); fit(d, 'TIẾT CANH', 42, 100, 70, 10, '#5f6a6a', BOLD)
d = B('rausach', 300, 96, '#6fae5a', '#5f9f4e'); R(d, 0, 84, 300, 96, '#b8352f'); fit(d, 'RAU CỦ QUẢ', 152, 22, 190, 22, '#b02a6a', stroke=1, sc='#e9f0d9'); fit(d, 'THỰC PHẨM SẠCH', 152, 46, 220, 20, '#b02a6a', stroke=1, sc='#e9f0d9'); fruit(d, 14, 288, 76, 9, 4)
d = B('nhahang', 300, 70, '#211d1c'); fit(d, 'NHÀ HÀNG', 150, 36, 270, 44, '#e6e4de', SER)
d = B('thoitrang', 150, 72, '#c99a55', '#b98843'); fit(d, 'THỜI TRANG', 75, 28, 130, 21, '#4a2a1a', SER); fit(d, 'TRẺ EM', 75, 54, 90, 13, '#5a3a24', BOLD)
d = B('suado', 118, 92, '#e4e6e6'); R(d, 0, 70, 118, 92, '#2a4f9a'); fit(d, 'SỬA ĐỒ', 59, 34, 104, 26, '#2a4f9a'); fit(d, 'LẤY NGAY', 59, 81, 90, 12, '#ffffff')
d = B('nhac', 960, 162, '#86bfdd', '#a5d2e6'); d.polygon([(q[0] * SS, q[1] * SS) for q in ((545, 109), (720, 96), (960, 61), (960, 88), (742, 113), (545, 118))], fill='#ead36a'); [d.line([(135 * SS, 96 * SS), ((135 + 74 * np.cos(q)) * SS, (96 - 74 * np.sin(q)) * SS)], fill='#e9b53a', width=8 * SS) for q in np.linspace(.12, 3.02, 11)]; E(d, 135, 96, 37, '#f0c23c'); R(d, 0, 98, 525, 116, '#94c8e0'); fit(d, 'LỚP NHẠC', 460, 39, 420, 58, '#f4d43c', stroke=3.2, sc='#5a6a4a'); fit(d, 'DÀNH CHO TRẺ EM', 460, 91, 420, 27, '#24405a'); R(d, 0, 116, 960, 162, '#f1f2ee'); [R(d, 9 + i * 24, 116, 22 + i * 24, 147, '#1d1e22') for i in range(40) if i % 7 not in (2, 6)]; [R(d, 3 + i * 24, 116, 4.5 + i * 24, 162, '#b9bab6') for i in range(40)]
d = B('banh', 320, 34, '#d9dcd8'); fit(d, 'BÁNH NGỌT · CÀ PHÊ', 160, 17, 280, 20, '#3a3230', SER)
# ── west
d = B('bimsua', 126, 296, '#2f8fcf', '#4fb0e2'); fit(d, 'BỈM · SỮA', 63, 52, 114, 26, '#ffffff', stroke=1.6, sc='#c4252b'); fit(d, 'CHO BÉ', 63, 86, 96, 18, '#f7e04a', stroke=1, sc='#1f5f9c'); E(d, 63, 205, 34, '#f0a32a'); E(d, 63, 208, 24, '#f7d59a'); E(d, 54, 203, 3.2, '#3a2a1a'); E(d, 72, 203, 3.2, '#3a2a1a'); d.arc([53 * SS, 206 * SS, 73 * SS, 222 * SS], 20, 160, fill='#8a3a1a', width=3 * SS); E(d, 30, 262, 9, '#ffffff'); E(d, 96, 258, 12, '#ffffff'); fit(d, 'TÃ GIẤY', 63, 128, 100, 18, '#ffffff', stroke=1, sc='#1f5f9c')
d = B('bimngang', 300, 40, '#3f93c4', '#357fae'); [fit(d, t, x, 20, 82, 17, '#c93a3a', stroke=1.2) for t, x in (('BỈM', 48), ('SỮA', 146), ('TÃ GIẤY', 246))]
d = B('banthan', 150, 226, '#2f9fbf', '#48b3cb'); R(d, 6, 40, 144, 66, '#d8ecf0', 4); fit(d, 'ĐỒ DÙNG CHO BÉ', 75, 53, 130, 14, '#c43a2f'); fit(d, 'Bạn đồng hành', 75, 92, 130, 17, '#ffffff', IT); fit(d, 'của mẹ', 75, 112, 80, 15, '#ffffff', IT); [R(d, 14 + i * 32, 136, 40 + i * 32, 182, c, 3) for i, c in enumerate(('#e6d9a8', '#cfe3c4', '#e4c9b0', '#d9e6ec'))]; R(d, 0, 204, 150, 226, '#1f7f9c')
d = B('khachsan', 170, 190, '#e9e9e4', '#dcdcd6'); fit(d, 'KHÁCH SẠN', 86, 28, 130, 18, '#3a3a3c', BOLD); fit(d, 'HOTEL', 86, 104, 150, 52, '#17181a', SER); fit(d, 'NGÕ 34', 86, 160, 90, 17, '#4a4a4a', BOLD); R(d, 60, 48, 112, 70, '#b9bab4', 3)
d = B('truso', 230, 142, '#a3262d', '#97222a'); R(d, 6, 6, 224, 136, None, 2, outline='#e2c04a', width=2 * SS); fit(d, 'TRỤ SỞ', 115, 38, 150, 22, '#f0d25a'); fit(d, 'BẢO VỆ TUẦN TRA', 115, 74, 196, 30, '#f0d25a'); fit(d, 'ĐĂNG KÝ TẠM TRÚ, TẠM VẮNG', 115, 112, 196, 13, '#f0d25a')
d = B('caphedoc', 66, 260, '#22242a', '#1b1c21'); fit(d, 'Cà', 33, 66, 54, 30, '#e4e2dc', SCR); fit(d, 'phê', 33, 104, 58, 32, '#e4e2dc', SCR); fit(d, 'NÓNG · ĐÁ', 33, 160, 58, 10, '#cfcac0', BOLD); E(d, 33, 206, 17, '#cfcac0'); E(d, 33, 203, 12, '#3a2a22')
d = B('khaitruong', 140, 170, '#dfe3dd'); fit(d, 'SẮP', 70, 34, 60, 22, '#3a5a4a', SER); fit(d, 'KHAI TRƯƠNG', 70, 66, 124, 22, '#3a5a4a', SER); R(d, 14, 96, 126, 154, '#8fa38c', 4); E(d, 96, 124, 22, '#e6ebe2')
d = B('raucu', 84, 50, '#b22f35'); fit(d, 'RAU', 42, 16, 60, 16, '#f0e3d0'); fit(d, 'CỦ QUẢ', 42, 36, 70, 14, '#f0e3d0')
d = B('n34ngo', 84, 44, '#2a4f9a'); fit(d, 'NGÕ 34', 42, 16, 70, 17, '#eef0f4'); fit(d, 'PHỐ VẠN BẢO', 42, 34, 70, 9, '#eef0f4')
d = B('khoan', 190, 70, '#c9c3b4'); fit(d, 'KHOAN CẮT BÊ TÔNG', 95, 24, 170, 17, '#4a5a8a', ANT); fit(d, 'NHẬN PHÁ DỠ', 95, 50, 110, 15, '#8a3a34', ANT)
d = B('giay', 60, 80, '#d6d8d4'); [R(d, 7, 10 + i * 9, 52 - (i * 17) % 20, 13 + i * 9, '#7a7d7c') for i in range(7)]
for i, (a, b) in enumerate((('16', '#1f3a86'), ('14', '#1f3a86'), ('12', '#1f3a86'), ('10', '#1f3a86'), ('28', '#1f3a86'), ('26', '#1f3a86'), ('24', '#1f3a86'), ('22', '#1f3a86'), ('27', '#1f3a86'), ('25', '#1f3a86'))): d = B('s' + a, 34, 24, b); fit(d, a, 17, 12, 28, 14, '#f2f2ee')
d = B('kho222', 180, 66, '#2a55a5', '#234a92'); fit(d, 'NHÀ 222C', 90, 25, 150, 28, '#eef2f8'); fit(d, 'KHU TẬP THỂ', 90, 52, 120, 12, '#dfe8f4', BOLD)
d = B('giuxe', 120, 60, '#e3dfcf'); fit(d, 'TRÔNG GIỮ XE', 60, 22, 106, 16, '#b02a2a'); fit(d, 'ĐẠP · XE MÁY', 60, 43, 96, 12, '#2a3f8a')
d = B('mamnon', 260, 62, '#f2ecd2'); [fit(d, t, 34 + i * 27.5, 32, 25, 32, c, 'Inter-ExtraBold.otf') for i, (t, c) in enumerate(zip('MẦM NON', ('#d0342f', '#e58a1f', '#2f8f45', '#ffffff', '#2f6fc0', '#8a3a9a', '#d0342f', '#2f8f45')))]
# ── laid on one page
got.sort(key=lambda q: -q[2]); x = y = sh = 0; at = {}; pos = []
for n, w, h, im in got:
    if x + w + 3 > W: x = 0; y += sh + 3; sh = 0
    pos.append((n, x, y, w, h, im)); x += w + 3; sh = max(sh, h)
H = int(np.ceil((y + sh) / 64) * 64); O = Image.new('RGB', (W, H), '#777')
for n, x, y, w, h, im in pos: O.paste(im.resize((w, h), Image.LANCZOS), (x, y)); at[n] = [(x + .5) / W, 1 - (y + h - .5) / H, (x + w - .5) / W, 1 - (y + .5) / H]
a = np.asarray(O).astype(float); r = np.random.default_rng(4); f = lambda s: np.asarray(Image.fromarray((r.random((H // s, W // s)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255; a = a * (.82 + .14 * f(24) + .08 * f(5))[..., None] * .96 + np.array([4, 3, 2]); Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.35)).save('tex/boards2.webp', quality=84); json.dump({k: [round(q, 5) for q in v] for k, v in at.items()}, open('boards2.json', 'w')); print(W, H, os.path.getsize('tex/boards2.webp'), len(at))
