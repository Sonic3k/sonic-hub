"""python3 boards.py : the boards over the shops: plain words of a trade, no shop's name, no telephone → ../kit/boards.webp (2048 square), ../kit/boards.json (or the folder the variable KIT names)
512 x 96 each, four a row. boards.json: each one's place in the sheet, and which ones a trade may hang out (a part's tag `trade` in mods.py, a street's `boards` in rows.js)"""
import json, os, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
G = '/usr/share/fonts/truetype/google-fonts/'; F = dict(anton=(G + 'ofl/anton/Anton-Regular.ttf', None), mont=(G + 'ofl/montserrat/Montserrat[wght].ttf', 'Black'), fira=(G + 'ofl/firasans/FiraSans-ExtraBold.ttf', None), arial=('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', None), times=('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', None), lora=(G + 'Lora-Variable.ttf', 'Bold'), bitter=(G + 'ofl/bitter/Bitter[wght].ttf', 'ExtraBold'), inter=('/usr/share/fonts/opentype/inter/Inter-Black.otf', None))
def font(n, s):
    f = ImageFont.truetype(F[n][0], s)
    if F[n][1]: f.set_variation_by_name(F[n][1])
    return f
# (trades, words, small words, ground, ink, ink of the small words, letters, what is painted at its end)
W = [
 ('pho', 'PHỞ BÒ', 'Tái · Chín · Nạm · Gầu', '#c4161c', '#ffe45c', '#ffffff', 'arial', 'bowl'), ('pho kiosk', 'BÚN CHẢ', 'NEM RÁN · BÚN NEM', '#ffffff', '#c4161c', '#1c4fa0', 'arial', 'bowl'), ('pho', 'CƠM BÌNH DÂN', 'Cơm rang · Phở xào', '#f3d21f', '#c4161c', '#1c3f8a', 'arial', ''), ('pho', 'PHỞ GÀ', 'MIẾN GÀ · XÔI GÀ', '#1d5f34', '#ffffff', '#ffe45c', 'fira', 'bowl'),
 ('kiosk pho', 'BÁNH CUỐN NÓNG', '', '#f4efe2', '#b3121b', '#333333', 'times', ''), ('pho', 'BÚN RIÊU · BÚN ỐC', '', '#c4161c', '#ffffff', '#ffe45c', 'arial', ''), ('pho', 'LẨU · NƯỚNG', 'Bia hơi Hà Nội', '#8f1218', '#ffd23f', '#ffffff', 'anton', 'bowl'), ('pho', 'CHÁO SƯỜN', 'Sụn · Quẩy', '#ffffff', '#1d6a3a', '#c4161c', 'fira', ''),
 ('pho', 'BIA HƠI', 'Đồ nhậu · Lạc luộc', '#f3c51f', '#17407f', '#c4161c', 'arial', 'mug'), ('pho', 'NGAN · VỊT', 'Bún · Miến · Tiết canh', '#f2ead2', '#a3161b', '#1d5f34', 'arial', 'bowl'),
 ('cafe', 'CÀ PHÊ', 'Sinh tố · Trà đá', '#3a2216', '#f1d9a8', '#f1d9a8', 'lora', 'cup'), ('cafe', 'Cafe', 'WIFI MIỄN PHÍ', '#1f1a17', '#ffffff', '#e8a13a', 'bitter', 'cup'), ('kiosk cafe', 'TRÀ CHANH', 'Hướng dương · Nước mía', '#2f7d3b', '#fff36b', '#ffffff', 'arial', ''), ('cafe', 'KEM · CHÈ', 'Sữa chua · Caramen', '#f4b5c6', '#a3154a', '#a3154a', 'mont', ''),
 ('kiosk shop', 'TẠP HÓA', 'Bia · Rượu · Thuốc lá · Bánh kẹo', '#1c4fa0', '#ffffff', '#ffe45c', 'arial', 'packs'), ('shop', 'BÁNH MỲ', 'PATÊ · TRỨNG · XÚC XÍCH', '#f3c51f', '#b3121b', '#1c3f8a', 'arial', 'loaf'), ('shop', 'VĂN PHÒNG PHẨM', 'Photocopy · In ấn · Đóng sách', '#ffffff', '#1c4fa0', '#c4161c', 'arial', ''), ('shop', 'HOA TƯƠI', 'Điện hoa · Hoa cưới', '#f7dfe6', '#c21f5b', '#2f7d3b', 'lora', 'flower'),
 ('kiosk shop', 'NHÀ THUỐC', 'THUỐC TÂN DƯỢC', '#ffffff', '#118a43', '#118a43', 'arial', 'cross'), ('shop', 'ĐIỆN NƯỚC', 'Dây điện · Ống nhựa · Bóng đèn', '#c4161c', '#ffffff', '#ffe45c', 'arial', ''), ('shop', 'ĐỒ GIA DỤNG', 'Nồi cơm · Quạt điện', '#1c4fa0', '#ffe45c', '#ffffff', 'arial', 'packs'), ('kiosk shop', 'HOA QUẢ SẠCH', '', '#2f8a3b', '#ffffff', '#ffe45c', 'fira', 'fruit'),
 ('kiosk shop', 'GIẶT LÀ', 'LẤY NGAY', '#2a8fcf', '#ffffff', '#ffe45c', 'mont', ''), ('shop', 'CHĂN GA GỐI ĐỆM', '', '#6b2a86', '#ffffff', '#ffe45c', 'arial', ''), ('cafe', 'SINH TỐ', 'Hoa quả dầm · Nước ép', '#fff6e0', '#d2451e', '#2f7a3a', 'mont', ''), ('kiosk shop', 'GẠO NGON', 'Các loại', '#f4efe2', '#1d5f34', '#b3121b', 'arial', ''),
 ('shop', 'BẾP GAS', 'Đổi gas tại nhà', '#17407f', '#ffffff', '#ffe45c', 'arial', 'flame'), ('shop', 'SỮA · BỈM', 'Đồ sơ sinh', '#e9f2f8', '#d6307a', '#1c4fa0', 'mont', 'packs'),
 ('glass', 'THỜI TRANG', 'Quần áo nam nữ', '#1b1b1d', '#ffffff', '#d8d8d8', 'lora', ''), ('glass', 'ĐIỆN THOẠI', 'Sim · Thẻ · Sửa chữa', '#c4161c', '#ffffff', '#ffe45c', 'arial', 'phone'), ('glass', 'KÍNH MẮT', 'Đo mắt miễn phí', '#ffffff', '#1c4fa0', '#c4161c', 'bitter', ''), ('glass', 'VÀNG BẠC', 'ĐÁ QUÝ', '#a3161b', '#ffd65a', '#ffd65a', 'times', ''),
 ('glass', 'GIÀY DÉP', 'TÚI XÁCH', '#e8427c', '#ffffff', '#ffffff', 'mont', ''), ('glass', 'ÁO CƯỚI', 'Studio · Ảnh viện', '#f6eee6', '#9a3b52', '#9a3b52', 'lora', 'flower'), ('glass', 'MÁY TÍNH', 'Linh kiện · Laptop', '#17407f', '#ffffff', '#8fd3ff', 'inter', ''), ('glass', 'MỸ PHẨM', 'SPA · Chăm sóc da', '#f3cfd8', '#8a2f55', '#8a2f55', 'lora', 'flower'),
 ('glass', 'NGÂN HÀNG', 'ATM', '#0f6b3c', '#ffffff', '#ffffff', 'inter', ''), ('glass', 'DU LỊCH', 'Vé máy bay · Visa · Khách sạn', '#1378b8', '#ffffff', '#ffe45c', 'inter', ''), ('glass', 'NHÀ SÁCH', '', '#b3121b', '#ffffff', '#ffffff', 'times', ''), ('glass', 'ĐIỆN MÁY', 'Tivi · Tủ lạnh · Điều hòa', '#f3d21f', '#b3121b', '#1c3f8a', 'arial', ''),
 ('glass', 'GẠCH MEN', 'Thiết bị vệ sinh', '#f4f4f0', '#17407f', '#c4161c', 'arial', ''), ('glass', 'TÓC ĐẸP', 'Uốn · Ép · Nhuộm', '#241a2a', '#f0b8d8', '#ffffff', 'mont', ''),
 ('work', 'SỬA XE MÁY', 'Rửa xe · Thay dầu · Vá săm', '#ffffff', '#c4161c', '#1c4fa0', 'arial', ''), ('kiosk work', 'CẮT TÓC NAM', 'Gội đầu', '#1c4fa0', '#ffffff', '#ffffff', 'arial', ''), ('work', 'MAY ĐO', 'Sửa chữa quần áo', '#f4efe2', '#4a2f7a', '#4a2f7a', 'times', ''), ('work', 'HÀN XÌ', 'Cửa sắt · Hoa sắt · Inox', '#8a8f94', '#1b1b1d', '#b3121b', 'arial', ''),
 ('work', 'NHÔM KÍNH', 'Cửa cuốn · Vách ngăn', '#1378b8', '#ffffff', '#ffffff', 'arial', ''), ('kiosk work', 'SỬA KHÓA', 'Đánh chìa khóa', '#f3d21f', '#1b1b1d', '#c4161c', 'arial', ''), ('work', 'ĐỒ GỖ NỘI THẤT', '', '#5a3216', '#f1d9a8', '#f1d9a8', 'bitter', ''), ('work', 'SƠN · BỘT BẢ', 'Vật liệu xây dựng', '#1c4fa0', '#ffe45c', '#ffffff', 'arial', ''),
 ('work', 'INTERNET', 'GAME ONLINE', '#101820', '#5fe07a', '#ffffff', 'inter', ''), ('work', 'KARAOKE', '', '#3a0f4a', '#ff7ad0', '#ffffff', 'mont', ''), ('work', 'QUẢNG CÁO', 'In bạt · Biển hiệu · Card', '#f4f2ea', '#c4161c', '#1c4fa0', 'inter', ''), ('work', 'ĐIỆN TỬ', 'Sửa tivi · Loa đài', '#e9e4d6', '#1c4fa0', '#c4161c', 'arial', ''),
 ('hotel', 'KHÁCH SẠN', 'HOTEL', '#4a1f1a', '#f0c96a', '#f0c96a', 'lora', ''), ('hotel', 'MINI HOTEL', 'Phòng nghỉ · Điều hòa', '#8f1218', '#ffd23f', '#ffffff', 'times', ''), ('hotel work', 'NHÀ NGHỈ', 'Phòng khép kín · Điều hòa', '#c4161c', '#ffffff', '#ffe45c', 'arial', ''),
 ('silk quarter', 'TƠ LỤA', 'SILK', '#6e1420', '#f0c96a', '#f0c96a', 'lora', ''), ('silk', 'ÁO DÀI', 'May nhanh lấy ngay', '#f4e6d8', '#8a1f3a', '#8a1f3a', 'lora', 'flower'), ('silk', 'KHĂN · TÚI LỤA', 'SCARVES · BAGS', '#1f1a17', '#f0c96a', '#ffffff', 'lora', ''), ('silk', 'QUẦN ÁO TRẺ EM', 'Bán buôn · Bán lẻ', '#2a8fcf', '#ffffff', '#ffe45c', 'mont', ''), ('silk', 'VẢI · RÈM', 'Mành · Đệm', '#e9e4d6', '#1d5f34', '#b3121b', 'arial', ''),
 ('fete quarter', 'HÀNG MÃ', 'Đồ trang trí · Đèn lồng', '#c4161c', '#ffe45c', '#ffffff', 'arial', 'lantern'), ('fete', 'ĐÈN LỒNG', 'Pháo giấy · Dây trang trí', '#8f1218', '#ffd23f', '#ffffff', 'arial', 'lantern'), ('fete', 'ĐỒ CHƠI', 'Mặt nạ · Trống · Đèn ông sao', '#f3d21f', '#c4161c', '#1c3f8a', 'mont', ''), ('fete', 'ĐỒ THỜ CÚNG', 'Hương · Nến · Tượng', '#a3161b', '#ffd65a', '#ffd65a', 'times', ''),
 ('herb quarter', 'THUỐC BẮC', 'Gia truyền', '#7a1d18', '#f0d28a', '#f0d28a', 'times', ''), ('herb quarter', 'Ô MAI', 'Mứt · Bánh cốm', '#f3d21f', '#b3121b', '#1d5f34', 'times', 'fruit'), ('herb', 'BÁNH KẸO · RƯỢU', 'Mứt · Chè · Thuốc lá', '#1c4fa0', '#ffffff', '#ffe45c', 'arial', 'packs'), ('herb', 'GẠO · ĐỖ · LẠC', 'Bán buôn · Bán lẻ', '#1d5f34', '#ffffff', '#ffe45c', 'arial', ''),
 ('tin', 'TÔN · THIẾC', 'Gò hàn theo yêu cầu', '#b9bcbe', '#17407f', '#b3121b', 'arial', ''), ('tin', 'ĐỒ NHỰA', 'Xô · Chậu · Thùng', '#1c4fa0', '#ffffff', '#ffe45c', 'arial', ''), ('tin', 'KIM KHÍ', 'Khóa · Bản lề · Đinh vít', '#c4161c', '#ffffff', '#ffe45c', 'arial', ''), ('tin', 'CHIẾU · MÀNH', 'Chổi · Thừng · Tre trúc', '#e2cf9a', '#5a3216', '#1d5f34', 'times', ''),
 ('quarter', 'ĐỒ ĐỒNG', 'Lư · Đỉnh · Tranh đồng', '#3a2216', '#e8b04a', '#e8b04a', 'times', ''), ('quarter', 'TRANH THÊU', 'Quà lưu niệm · Souvenirs', '#f4efe2', '#6e1420', '#333333', 'lora', ''), ('quarter', 'NHẠC CỤ', 'Đàn · Sáo · Trống', '#5a3216', '#ffffff', '#f1d9a8', 'bitter', ''), ('quarter', 'KHẮC DẤU', 'Thư pháp · Giấy dó', '#f4efe2', '#1b1b1d', '#b3121b', 'times', ''),
 ('kiosk cafe', 'NƯỚC MÍA', 'Trà đá · Nhân trần', '#2f8a3b', '#ffffff', '#ffe45c', 'arial', ''), ('cafe', 'TRÀ SỮA', 'Trân châu · Thạch', '#7a3f8f', '#ffffff', '#ffe45c', 'mont', ''), ('kiosk', 'XÔI · BÁNH MỲ', '', '#f3d21f', '#c4161c', '#c4161c', 'arial', 'loaf'), ('cafe', 'Cà Phê', 'Đen · Nâu · Trà đá', '#2f2018', '#f0d9a8', '#d9b87a', 'lora', ''),
 ('glass state', 'TRUNG TÂM TIẾNG ANH', 'Tuyển sinh', '#c4161c', '#ffffff', '#ffe45c', 'inter', ''), ('glass state', 'PHÒNG KHÁM', 'Răng · Hàm · Mặt', '#ffffff', '#1378b8', '#1378b8', 'arial', 'cross'),
]
S, Cw, Ch = 2048, 512, 96
def fit(d, t, n, w, h):
    s = 200
    while s > 8:
        f = font(n, s); b = d.textbbox((0, 0), t, font=f)
        if b[2] - b[0] <= w and b[3] - b[1] <= h: return f, b
        s -= 2
    return f, b
def sign(d, what, x, y, r):
    """what a board shows at its end, in a few flat shapes, about (x, y), r high"""
    e = lambda a, b, c, h, f: d.ellipse([x + a * r, y + b * r, x + c * r, y + h * r], fill=f); q = lambda a, b, c, h, f: d.rectangle([x + a * r, y + b * r, x + c * r, y + h * r], fill=f)
    if what == 'bowl': d.pieslice([x - r, y - r, x + r, y + r], 0, 180, fill='#f4f4f0'); e(-1, -.28, 1, .28, '#dfe6ea'); e(-.86, -.2, .86, .2, '#d98a3a'); [e(a, b, a + .3, b + .14, c) for a, b, c in ((-.5, -.12, '#7a3a24'), (.1, -.05, '#3f8a3a'), (-.1, -.16, '#f2ead2'), (.35, -.12, '#8a4a30'))]
    elif what == 'cup': q(-.55, -.3, .45, .55, '#f4f0e6'); e(.3, -.15, .85, .4, '#f4f0e6'); e(-.55, -.45, .45, -.12, '#4a2a18'); q(-.8, .6, .75, .7, '#f4f0e6')
    elif what == 'mug': q(-.5, -.5, .4, .75, '#e8a81c'); e(-.65, -.8, .55, -.25, '#fbf8ee'); q(.4, -.25, .7, .45, '#d9d2b8')
    elif what == 'packs': [q(a, b, a + .42, .8, c) for a, b, c in ((-1, -.5, '#d3202a'), (-.55, -.2, '#f2b81c'), (-.1, -.7, '#2f9a48'), (.35, -.35, '#e84a8a'))]
    elif what == 'loaf': e(-1, -.35, 1, .5, '#c9843a'); [d.line([x + a * r, y - .1 * r, x + (a + .22) * r, y + .25 * r], fill='#f0d29a', width=max(2, int(r * .09))) for a in (-.6, -.25, .1, .45)]
    elif what == 'flower': [e(.42 * np.cos(t) - .36, .42 * np.sin(t) - .36, .42 * np.cos(t) + .36, .42 * np.sin(t) + .36, '#e0407a') for t in np.linspace(0, 2 * np.pi, 6)[:-1]]; e(-.25, -.25, .25, .25, '#ffd65a')
    elif what == 'fruit': e(-.9, -.4, .0, .5, '#d3202a'); e(-.2, -.55, .75, .4, '#f28c1e'); e(-.35, .0, .5, .8, '#7fae2a')
    elif what == 'cross': q(-.28, -.85, .28, .85, '#118a43'); q(-.85, -.28, .85, .28, '#118a43')
    elif what == 'phone': q(-.45, -.9, .45, .9, '#1b1b1d'); q(-.36, -.68, .36, .6, '#8fd3ff')
    elif what == 'flame': d.polygon([(x, y - r), (x + .6 * r, y + .3 * r), (x, y + .9 * r), (x - .6 * r, y + .3 * r)], fill='#f28c1e'); d.polygon([(x, y - .2 * r), (x + .3 * r, y + .4 * r), (x, y + .8 * r), (x - .3 * r, y + .4 * r)], fill='#ffe45c')
    elif what == 'lantern': e(-.62, -.62, .62, .62, '#e8401c'); q(-.3, -.78, .3, -.55, '#ffd23f'); q(-.3, .55, .3, .78, '#ffd23f'); q(-.05, .78, .05, 1.1, '#ffd23f')
def aged(im, k):
    a = np.asarray(im).astype(np.float32) / 255; h, w = a.shape[:2]; r = np.random.default_rng(k); n = cv2.resize(r.normal(size=(max(2, h // 24), max(2, w // 24))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); s = cv2.resize(r.random((1, max(2, w // 5))).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR); y = np.linspace(0, 1, h)[:, None]; dirt = np.clip(.05 * n + .13 * (s > .8) * y + .06 * y, 0, .4)[..., None]; fade = r.uniform(.03, .24); a = a * (1 - fade) + fade * .62; return Image.fromarray((np.clip(a * (1 - dirt) + dirt * .32, 0, 1) * 255).astype(np.uint8))
def main():
    assert len(W) <= 4 * (S // Ch); sh = Image.new('RGB', (S, S), '#808080'); cells, wide = [], {}
    for i, (cat, a, b, bg, ink, ink2, fn, what) in enumerate(W):
        w, h = Cw, Ch; im = Image.new('RGB', (w * 2, h * 2), bg); d = ImageDraw.Draw(im); m = 28; x0 = 170 if what else 0
        if i % 3 == 1: d.rectangle([8, 8, w * 2 - 9, h * 2 - 9], outline=ink, width=5)
        if what: sign(d, what, 98, h, 66)
        hh = (h * 2 - 40) * (.62 if b else .82); f, q = fit(d, a, fn, w * 2 - 2 * m - 20 - x0, hh); x = x0 + (w * 2 - x0 - (q[2] - q[0])) / 2 - q[0]; y = (18 if b else (h * 2 - (q[3] - q[1])) / 2) - q[1]; d.text((x, y), a, font=f, fill=ink)
        if b: f2, q2 = fit(d, b, 'arial' if fn != 'lora' else 'lora', w * 2 - 90 - x0, h * 2 * .20); d.text((x0 + (w * 2 - x0 - (q2[2] - q2[0])) / 2 - q2[0], h * 2 - 20 - (q2[3] - q2[1]) - q2[1]), b, font=f2, fill=ink2)
        im = aged(im.resize((w, h), Image.LANCZOS), i); c, r = i % 4, i // 4; sh.paste(im, (c * w, r * h)); cells.append([(c * w + 1) / S, ((r + 1) * h - 1) / S, ((c + 1) * w - 1) / S, (r * h + 1) / S]); [wide.setdefault(t, []).append(i) for t in cat.split()]
    O = os.environ.get('KIT', '/home/claude/hn/kit').rstrip('/') + '/'; sh.save(O + 'boards.webp', quality=80, method=6); json.dump(dict(cells=[[round(v, 5) for v in c] for c in cells], wide=wide, tall=[], any=[i for i, w in enumerate(W) if set(w[0].split()) & {'shop', 'glass', 'work'}]), open(O + 'boards.json', 'w'), separators=(',', ':')); sh.resize((1230, 1230), Image.LANCZOS).save('/tmp/boards_fr.jpg', quality=88); print(len(W), 'boards', {k: len(v) for k, v in wide.items()}, os.path.getsize(O + 'boards.webp'))
if __name__ == '__main__': main()
