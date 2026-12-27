"""python3 boards.py : the boards over the shops: plain words of a trade, no shop's name, no telephone → ../kit/boards.webp (2048 wide), ../kit/boards.json (or the folder the variable KIT names)
512 x 96 each, four a row; after the city's own of 2013 those of about 2000, painted by hand (OLD), which only the houses known by the day hang out (data/bo-ho/make/fronts_by_day.py), those of the streets round Hồ Gươm (LAKE) and of the streets round the station (KHU); at the end more of 2000 to 2005 (PUPIL), which with OLD hang in every street of the city in those years. boards.json: each one's place in the sheet, and which ones a trade may hang out (a part's tag `trade` in mods.py, a street's `boards` in rows.js)"""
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
 ('glass', 'THỜI TRANG', 'Quần áo nam nữ', '#1b1b1d', '#ffffff', '#d8d8d8', 'lora', ''), ('glass', 'ĐIỆN THOẠI', 'Sim · Thẻ · Sửa chữa', '#c4161c', '#ffffff', '#ffe45c', 'arial', 'phone'), ('glass kinh', 'KÍNH MẮT', 'Đo mắt miễn phí', '#ffffff', '#1c4fa0', '#c4161c', 'bitter', ''), ('glass', 'VÀNG BẠC', 'ĐÁ QUÝ', '#a3161b', '#ffd65a', '#ffd65a', 'times', ''),
 ('glass', 'GIÀY DÉP', 'TÚI XÁCH', '#e8427c', '#ffffff', '#ffffff', 'mont', ''), ('glass', 'ÁO CƯỚI', 'Studio · Ảnh viện', '#f6eee6', '#9a3b52', '#9a3b52', 'lora', 'flower'), ('glass', 'MÁY TÍNH', 'Linh kiện · Laptop', '#17407f', '#ffffff', '#8fd3ff', 'inter', ''), ('glass', 'MỸ PHẨM', 'SPA · Chăm sóc da', '#f3cfd8', '#8a2f55', '#8a2f55', 'lora', 'flower'),
 ('glass', 'NGÂN HÀNG', 'ATM', '#0f6b3c', '#ffffff', '#ffffff', 'inter', ''), ('glass', 'DU LỊCH', 'Vé máy bay · Visa · Khách sạn', '#1378b8', '#ffffff', '#ffe45c', 'inter', ''), ('glass', 'NHÀ SÁCH', '', '#b3121b', '#ffffff', '#ffffff', 'times', ''), ('glass', 'ĐIỆN MÁY', 'Tivi · Tủ lạnh · Điều hòa', '#f3d21f', '#b3121b', '#1c3f8a', 'arial', ''),
 ('glass', 'GẠCH MEN', 'Thiết bị vệ sinh', '#f4f4f0', '#17407f', '#c4161c', 'arial', ''), ('glass', 'TÓC ĐẸP', 'Uốn · Ép · Nhuộm', '#241a2a', '#f0b8d8', '#ffffff', 'mont', ''),
 ('work', 'SỬA XE MÁY', 'Rửa xe · Thay dầu · Vá săm', '#ffffff', '#c4161c', '#1c4fa0', 'arial', ''), ('kiosk work', 'CẮT TÓC NAM', 'Gội đầu', '#1c4fa0', '#ffffff', '#ffffff', 'arial', ''), ('work', 'MAY ĐO', 'Sửa chữa quần áo', '#f4efe2', '#4a2f7a', '#4a2f7a', 'times', ''), ('work', 'HÀN XÌ', 'Cửa sắt · Hoa sắt · Inox', '#8a8f94', '#1b1b1d', '#b3121b', 'arial', ''),
 ('work', 'NHÔM KÍNH', 'Cửa cuốn · Vách ngăn', '#1378b8', '#ffffff', '#ffffff', 'arial', ''), ('kiosk work', 'SỬA KHÓA', 'Đánh chìa khóa', '#f3d21f', '#1b1b1d', '#c4161c', 'arial', ''), ('work go', 'ĐỒ GỖ NỘI THẤT', '', '#5a3216', '#f1d9a8', '#f1d9a8', 'bitter', ''), ('work', 'SƠN · BỘT BẢ', 'Vật liệu xây dựng', '#1c4fa0', '#ffe45c', '#ffffff', 'arial', ''),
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
# of about 2000: letters by the brush, a shadow under them, few colours (the last: the shadow's)
OLD = [
 ('xua-glass', 'GIẦY DÉP', 'Da · Vải · Nhựa', '#f2efe4', '#1f4f9a', '#b3202a', 'arial', '#c9b24a'), ('xua-glass', 'TÚI XÁCH', 'Cặp · Ví da', '#8fbcd8', '#ffffff', '#1c2f6a', 'arial', '#1c2f6a'), ('xua-glass', 'THỜI TRANG', 'Quần áo may sẵn', '#f2efe4', '#b3202a', '#1f4f9a', 'times', '#d8c9a0'), ('xua-glass', 'MŨ NÓN', '', '#1f4f8a', '#f4e27a', '#ffffff', 'arial', '#10284a'),
 ('xua-glass', 'ĐỒNG HỒ', 'Bán · Sửa chữa', '#f4efdc', '#1d2a3a', '#b3202a', 'times', '#c8bea0'), ('xua-glass', 'ẢNH MÀU', 'Ảnh thẻ lấy ngay', '#e8d25a', '#b3202a', '#1f4f9a', 'arial', '#ffffff'), ('xua-glass', 'KÍNH THUỐC', 'Đo mắt · Mài kính', '#f2efe4', '#1f4f9a', '#1f4f9a', 'arial', '#b9c8d8'), ('xua-glass', 'HIỆU SÁCH', 'Sách giáo khoa · Truyện', '#a8262a', '#f6f0dc', '#f4e27a', 'times', '#5a1216'),
 ('xua-glass', 'BĂNG NHẠC · CD', 'Bán và cho thuê', '#1c2f6a', '#ffffff', '#f4e27a', 'arial', '#0c1636'), ('xua-silk', 'TƠ TẰM', 'SILK · TAILOR', '#7a1c28', '#f0d28a', '#f0d28a', 'times', '#3a0c12'), ('xua-silk', 'THÊU REN', 'EMBROIDERY', '#f2ead6', '#7a1c28', '#7a1c28', 'times', '#d8c8a8'), ('xua-silk quarter', 'MAY ĐO', 'Âu phục · Áo dài', '#f2efe4', '#1f4f9a', '#b3202a', 'arial', '#c8c2ae'),
 ('xua-quarter', 'ĐỒ DA', 'Cặp · Vali · Thắt lưng', '#5a3420', '#f0d8a0', '#f0d8a0', 'arial', '#2a160c'), ('xua-quarter', 'TRUYỀN THẦN', 'Vẽ ảnh', '#f2efe4', '#22262c', '#22262c', 'times', '#c8c2ae'), ('xua-quarter', 'TRANH', 'ART GALLERY', '#22443a', '#f2ead6', '#f0d28a', 'times', '#0e221c'), ('xua-pho', 'PHỞ', 'Bò · Gà', '#f2efe4', '#b3202a', '#1f4f9a', 'arial', '#d8c9a0'),
 ('xua-pho', 'BÚN · MIẾN', 'Lươn · Ngan', '#e8d25a', '#b3202a', '#1f4f9a', 'arial', '#ffffff'), ('xua-pho', 'BIA HƠI', '', '#1f4f8a', '#ffffff', '#ffffff', 'arial', '#10284a'), ('xua-cafe', 'CÀ PHÊ', 'Giải khát', '#4a2a1c', '#f0d8a0', '#ffffff', 'times', '#22120a'), ('xua-cafe', 'INTERNET', 'Chat · Email · Game', '#f2efe4', '#1f4f9a', '#b3202a', 'arial', '#b9c8d8'),
 ('xua-cafe', 'KEM · GIẢI KHÁT', '', '#8fbcd8', '#b3202a', '#ffffff', 'arial', '#ffffff'), ('xua-hotel', 'MINI HOTEL', 'Air-con · Hot water', '#22443a', '#f4e27a', '#ffffff', 'arial', '#0e221c'), ('xua-shop', 'TẠP HÓA', 'Thẻ điện thoại · Bia · Thuốc lá', '#1f4f9a', '#ffffff', '#f4e27a', 'arial', '#10284a'), ('xua-shop', 'PHOTOCOPY', 'Đánh máy vi tính · Đóng sách', '#f4efdc', '#a8262a', '#1d2a3a', 'arial', '#c8bea0'),
]
# what the streets round Hồ Gươm hang out more of than others (also only for the houses known by the day); written as the city's own
LAKE = [
 ('ho-shoes', 'GIÀY DÉP', 'Nam · Nữ · Trẻ em', '#c4161c', '#ffffff', '#ffe45c', 'arial', ''), ('ho-shoes', 'GIÀY THỂ THAO', '', '#17407f', '#ffffff', '#ffffff', 'mont', ''), ('ho-shoes', 'GIÀY DA', 'Bảo hành 1 năm', '#1b1b1d', '#f0c96a', '#f0c96a', 'times', ''), ('ho-shoes', 'DÉP · SANDAL', 'Bán buôn · Bán lẻ', '#f3d21f', '#c4161c', '#1c3f8a', 'arial', ''),
 ('ho-shoes', 'GIÀY NỮ', 'Cao gót · Búp bê', '#ffffff', '#d6307a', '#d6307a', 'mont', ''), ('ho-hair', 'PHỤ KIỆN TÓC', 'Bờm · Kẹp · Dây buộc', '#e8427c', '#ffffff', '#ffffff', 'mont', 'flower'), ('ho-hair', 'TRANG SỨC', 'Khuyên tai · Vòng', '#ffffff', '#7a3f8f', '#7a3f8f', 'lora', ''), ('ho-hair', 'TÚI XÁCH · VÍ', '', '#c4161c', '#ffe45c', '#ffffff', 'arial', ''),
 ('ho-cafe', 'CÀ PHÊ TRỨNG', 'EGG COFFEE', '#3a2216', '#f1d9a8', '#f1d9a8', 'lora', 'cup'), ('ho-cafe', 'COFFEE', 'Trà · Sinh tố · Bánh', '#1f3a30', '#ffffff', '#e8c98a', 'bitter', 'cup'), ('ho-cafe', 'Trà & Cà phê', '', '#f4efe2', '#3a2216', '#3a2216', 'lora', 'cup'), ('ho-tour', 'BOOKING OFFICE', 'Hạ Long · Sa Pa · Open bus', '#1378b8', '#ffe45c', '#ffffff', 'arial', ''),
 ('ho-tour', 'TRAVEL', 'Visa · Train · Bus ticket', '#2f8a3b', '#ffffff', '#ffe45c', 'inter', ''), ('ho-spa', 'SPA · MASSAGE', 'Foot · Body', '#5a1f2a', '#f0c96a', '#f0c96a', 'lora', 'flower'), ('ho-mart', 'MINI MART', '24H', '#d3202a', '#ffffff', '#ffffff', 'inter', ''), ('ho-gift', 'SOUVENIR', 'Quà lưu niệm · Thủ công', '#8a4a1c', '#f7e6c0', '#f7e6c0', 'bitter', ''),
 ('ho-gift', 'HANDICRAFT', 'Sơn mài · Gốm · Lụa', '#f4efe2', '#8a2a1c', '#333333', 'lora', ''), ('ho-book', 'HIỆU SÁCH', 'Sách · Văn phòng phẩm', '#17407f', '#ffffff', '#ffe45c', 'times', ''), ('ho-book', 'BOOKSHOP', 'Sách ngoại văn · Bản đồ', '#0f6b3c', '#ffffff', '#ffffff', 'times', ''), ('ho-art', 'ART GALLERY', 'Tranh sơn dầu · Sơn mài', '#22262c', '#f0e6d0', '#f0c96a', 'lora', ''),
]
# Lê Duẩn from the station on: spectacles on the one side, carved furniture and lamps behind the railway on the other (khu/pho.js); last, so that the numbers before them, which fronts.json uses, stay as they are
KHU = [
 ('kinh', 'KÍNH THUỐC', 'Đo mắt miễn phí', '#1c4fa0', '#ffffff', '#ffe45c', 'arial', 'specs'), ('kinh', 'KÍNH MẮT', 'Cận · Viễn · Loạn', '#c4161c', '#ffffff', '#ffe45c', 'arial', 'specs'), ('kinh', 'MẮT KÍNH', 'Gọng kính · Kính áp tròng', '#f3d21f', '#17407f', '#c4161c', 'inter', ''), ('kinh', 'KÍNH THỜI TRANG', 'Đo mắt bằng máy', '#1b1b1d', '#ffffff', '#8fd3ff', 'mont', ''),
 ('kinh', 'KÍNH MẮT', 'Cắt kính lấy ngay', '#118a43', '#ffffff', '#ffe45c', 'fira', 'specs'), ('kinh', 'KÍNH THUỐC', 'Thử kính bằng máy', '#ffffff', '#c4161c', '#1c4fa0', 'arial', 'specs'), ('kinh', 'KÍNH MẮT', 'Bán buôn · Bán lẻ', '#2a8fcf', '#ffffff', '#ffffff', 'arial', ''), ('go', 'ĐỒ GỖ MỸ NGHỆ', 'Sập gụ · Tủ chè', '#7a1d18', '#f0d28a', '#f0d28a', 'times', ''),
 ('go', 'BÀN GHẾ · GIƯỜNG TỦ', 'Đồ gỗ các loại', '#f3c51f', '#7a1d18', '#1d5f34', 'arial', ''), ('go', 'NỘI THẤT', 'Bàn ghế · Kệ · Sofa', '#1d5f34', '#ffffff', '#ffe45c', 'bitter', ''), ('den', 'ĐÈN TRANG TRÍ', 'Đèn chùm · Đèn pha lê', '#1b1b1d', '#ffd23f', '#ffffff', 'lora', 'lamp'), ('den', 'ĐÈN · QUẠT', 'Thiết bị điện', '#ffffff', '#c4161c', '#1c4fa0', 'arial', 'lamp'),
]
# the florists of Kim Mã, one beside the other before the crossing with Liễu Giai (data/city/drawn/kim-ma.txt)
FLOWER = [
 ('flower', 'HOA TƯƠI', 'Hoa cưới · Hoa sự kiện · Điện hoa', '#e9edf0', '#c22a5a', '#2f7a45', 'lora', 'flower'), ('flower', 'SHOP HOA', 'Hoa hội nghị · Khai trương · Sinh nhật', '#d9622c', '#ffffff', '#ffffff', 'arial', ''),
 ('flower', 'Hoa Cưới', 'Xe hoa · Cổng hoa · Bó hoa', '#4d6fb5', '#ffffff', '#ffe9a0', 'lora', 'flower'), ('flower', 'ĐIỆN HOA', 'Giao tận nơi trong 60 phút', '#5a2348', '#ffd9e8', '#ffffff', 'mont', 'flower'),
]
# more of about 2000 to 2005, for every street of the city in those years (engine/city/work.js: byHand): what a pupil passed on his way then; last, so that the numbers before them stay
PUPIL = [
 ('xua-shop', 'TẠP HOÁ', 'Bánh kẹo · Rượu · Thuốc lá', '#e8d25a', '#b3202a', '#1f4f9a', 'arial', '#ffffff'), ('xua-shop', 'VĂN PHÒNG PHẨM', 'Sách vở · Bút mực', '#f4efdc', '#1f4f9a', '#b3202a', 'arial', '#c8bea0'), ('xua-shop xua-work', 'PHOTOCOPY', 'Đóng sách · Ép plastic', '#ffffff', '#b3202a', '#1f4f9a', 'arial', '#d8d2bc'), ('xua-shop', 'BÁNH MỲ', 'Patê · Trứng', '#c9402c', '#f4e27a', '#ffffff', 'arial', '#5a1410'),
 ('xua-shop', 'THUỐC TÂN DƯỢC', '', '#f2efe4', '#1c7a42', '#1c7a42', 'arial', '#c8c2ae'), ('xua-shop', 'GẠO · MỲ', 'Đỗ · Lạc · Vừng', '#8fbcd8', '#1c2f6a', '#b3202a', 'arial', '#ffffff'), ('xua-shop', 'ĐIỆN NƯỚC', 'Bóng đèn · Dây · Ống', '#1f4f9a', '#ffffff', '#f4e27a', 'arial', '#10284a'), ('xua-shop', 'HOA TƯƠI', 'Hoa cưới · Vòng hoa', '#f2e4dc', '#a8285a', '#1c7a42', 'times', '#d0b8ac'),
 ('xua-work', 'SỬA CHỮA XE MÁY', 'Rửa xe · Bơm vá', '#1f4f9a', '#f4e27a', '#ffffff', 'arial', '#10284a'), ('xua-work', 'CẮT TÓC', 'Nam · Nữ', '#f4efdc', '#b3202a', '#1f4f9a', 'arial', '#c8bea0'), ('xua-work', 'UỐN TÓC', 'Gội đầu · Sấy', '#d9a8b8', '#6a1c3c', '#6a1c3c', 'times', '#f4e4e8'), ('xua-work', 'MAY ĐO', 'Âu phục · Áo dài', '#22443a', '#f0d28a', '#f0d28a', 'times', '#0e221c'),
 ('xua-work', 'HÀN XÌ', 'Cửa sắt · Hoa sắt', '#a8aca8', '#22262c', '#b3202a', 'arial', '#e4e6e2'), ('xua-work', 'SỬA CHỮA TI VI', 'Đầu video · Cát-sét', '#f2efe4', '#1f4f9a', '#b3202a', 'arial', '#c9b24a'), ('xua-work', 'GIẶT LÀ', 'Giặt khô · Là hơi', '#8fbcd8', '#ffffff', '#1c2f6a', 'arial', '#1c2f6a'), ('xua-work xua-glass', 'INTERNET', 'Chat · Thư điện tử', '#1c2f6a', '#f4e27a', '#ffffff', 'arial', '#0c1636'),
 ('xua-work', 'CHO THUÊ TRUYỆN', 'Truyện tranh · Kiếm hiệp', '#e8d25a', '#1f4f9a', '#b3202a', 'arial', '#ffffff'), ('xua-work', 'ĐIỆN TỬ', 'Trò chơi · Băng · Đĩa', '#5a1c4a', '#f4e27a', '#ffffff', 'arial', '#2a0c22'), ('xua-work', 'KARAOKE', 'Phòng lạnh', '#22262c', '#d9486a', '#f4e27a', 'times', '#000000'), ('xua-glass', 'THỜI TRANG', 'Nam · Nữ · Trẻ em', '#f2efe4', '#7a1c28', '#22262c', 'times', '#c8c2ae'),
 ('xua-glass', 'ĐIỆN THOẠI', 'Máy nhắn tin · Thẻ cào', '#b3202a', '#ffffff', '#f4e27a', 'arial', '#5a1014'), ('xua-glass', 'VÀNG BẠC', 'Mua · Bán', '#7a1c28', '#f0d28a', '#f0d28a', 'times', '#3a0c12'), ('xua-cafe', 'CAFE · KEM', 'Sữa chua · Nước ngọt', '#5a3420', '#f0d8a0', '#f0d8a0', 'times', '#2a160c'), ('xua-pho', 'PHỞ', 'Bò · Gà', '#c9402c', '#ffffff', '#f4e27a', 'arial', '#5a1410'),
]
S, Cw, Ch = 2048, 512, 96
def painted(k, a, b, bg, ink, ink2, fn, sh):
    """a board by the brush: every letter a little off its line, its shadow beside it, a frame of one stroke"""
    w, h = 2 * Cw, 2 * Ch; im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im); r = np.random.default_rng(900 + k); d.rectangle([9, 9, w - 10, h - 10], outline=ink2, width=6)
    def line(t, y, hh, col, shadow=None):
        f, q = fit(d, t, fn, w - 150, hh); L = [(c, d.textlength(c, font=f) * 1.06) for c in t]; x = (w - sum(l for _, l in L)) / 2
        for c, l in L:
            m = Image.new('L', (int(l) + 60, h + 60), 0); ImageDraw.Draw(m).text((30, 30 - q[1]), c, font=f, fill=255); m = m.rotate(r.normal(0, 1.1), Image.BICUBIC); o = (int(x) - 30, int(y + r.normal(0, 2.)) - 30)
            if shadow: im.paste(shadow, (o[0] + 6, o[1] + 6), m)
            im.paste(col, o, m); x += l
    line(a, 24 if b else 42, (h - 40) * (.58 if b else .66), ink, sh)
    if b: line(b, h - 62, 38, ink2)
    return im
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
    elif what == 'specs': [d.ellipse([x + a * r, y - .42 * r, x + (a + .92) * r, y + .5 * r], outline='#1b1b1d', width=max(3, int(r * .13)), fill='#dff0fa') for a in (-1.02, .1)]; d.line([x - .12 * r, y - .06 * r, x + .12 * r, y - .06 * r], fill='#1b1b1d', width=max(3, int(r * .12)))
    elif what == 'lamp': q(-.05, -1, .05, -.5, '#c9a23a'); d.pieslice([x - .8 * r, y - .55 * r, x + .8 * r, y + .75 * r], 180, 360, fill='#e8b04a'); e(-.3, -.05, .3, .5, '#fff6d0')
    elif what == 'lantern': e(-.62, -.62, .62, .62, '#e8401c'); q(-.3, -.78, .3, -.55, '#ffd23f'); q(-.3, .55, .3, .78, '#ffd23f'); q(-.05, .78, .05, 1.1, '#ffd23f')
def aged(im, k):
    a = np.asarray(im).astype(np.float32) / 255; h, w = a.shape[:2]; r = np.random.default_rng(k); n = cv2.resize(r.normal(size=(max(2, h // 24), max(2, w // 24))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); s = cv2.resize(r.random((1, max(2, w // 5))).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR); y = np.linspace(0, 1, h)[:, None]; dirt = np.clip(.05 * n + .13 * (s > .8) * y + .06 * y, 0, .4)[..., None]; fade = r.uniform(.03, .24); a = a * (1 - fade) + fade * .62; return Image.fromarray((np.clip(a * (1 - dirt) + dirt * .32, 0, 1) * 255).astype(np.uint8))
def main():
    N = len(W) + len(OLD) + len(LAKE) + len(KHU) + len(FLOWER) + len(PUPIL); Sh = -(-N // 4) * Ch; sh = Image.new('RGB', (S, Sh), '#808080'); cells, wide = [], {}; put = lambda i, im: (sh.paste(im, (i % 4 * Cw, i // 4 * Ch)), cells.append([(i % 4 * Cw + 1) / S, ((i // 4 + 1) * Ch - 1) / Sh, ((i % 4 + 1) * Cw - 1) / S, (i // 4 * Ch + 1) / Sh]))
    def print_(i, cat, a, b, bg, ink, ink2, fn, what):
        w, h = Cw, Ch; im = Image.new('RGB', (w * 2, h * 2), bg); d = ImageDraw.Draw(im); m = 28; x0 = 170 if what else 0
        if i % 3 == 1: d.rectangle([8, 8, w * 2 - 9, h * 2 - 9], outline=ink, width=5)
        if what: sign(d, what, 98, h, 66)
        hh = (h * 2 - 40) * (.62 if b else .82); f, q = fit(d, a, fn, w * 2 - 2 * m - 20 - x0, hh); x = x0 + (w * 2 - x0 - (q[2] - q[0])) / 2 - q[0]; y = (18 if b else (h * 2 - (q[3] - q[1])) / 2) - q[1]; d.text((x, y), a, font=f, fill=ink)
        if b: f2, q2 = fit(d, b, 'arial' if fn != 'lora' else 'lora', w * 2 - 90 - x0, h * 2 * .20); d.text((x0 + (w * 2 - x0 - (q2[2] - q2[0])) / 2 - q2[0], h * 2 - 20 - (q2[3] - q2[1]) - q2[1]), b, font=f2, fill=ink2)
        put(i, aged(im.resize((w, h), Image.LANCZOS), i)); [wide.setdefault(t, []).append(i) for t in cat.split()]
    [print_(i, *q) for i, q in enumerate(W)]
    def brushed(L, i0, k0):
        for k, (cat, *q) in enumerate(L): i = i0 + k; put(i, aged(painted(k0 + k, *q).resize((Cw, Ch), Image.LANCZOS), i)); [wide.setdefault(t if t.startswith('xua') else 'xua-' + t, []).append(i) for t in cat.split()]
    brushed(OLD, len(W), 0)
    [print_(len(W) + len(OLD) + i, *q) for i, q in enumerate([*LAKE, *KHU, *FLOWER])]
    brushed(PUPIL, N - len(PUPIL), 40)
    O = os.environ.get('KIT', '/home/claude/hn/kit').rstrip('/') + '/'; sh.save(O + 'boards.webp', quality=65, method=6); json.dump(dict(cells=[[round(v, 5) for v in c] for c in cells], wide=wide, tall=[], any=[i for i, w in enumerate(W) if set(w[0].split()) & {'shop', 'glass', 'work'}]), open(O + 'boards.json', 'w'), separators=(',', ':')); sh.resize((1230, 1230 * Sh // S), Image.LANCZOS).save('/tmp/boards_fr.jpg', quality=88); print(N, 'boards', {k: len(v) for k, v in wide.items()}, os.path.getsize(O + 'boards.webp'))
if __name__ == '__main__': main()
