/* What the bright dots of the palace say, and the list of what is real and what is guessed */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);
const C = {
  'cua': ['Ra sân thượng tầng 2', [p('Cửa mở ra khoảng sân tầng 2 đầu nhà, có băng đá uốn cong. Từ đó xuống sân bằng cầu thang ngoài trời.')]],
  'thang': ['Cầu thang', [p('Bậc granito sẫm, lan can thanh sắt dẹt sơn trắng, tay vịn gỗ, một bên tường là khung cửa thép nhìn ra tấm chắn nắng.'), p('Theo ảnh chụp cầu thang năm 2026, phần này giữ nguyên từ khi xây.', 'dim')]],
  'man': ['Tấm chắn nắng', [p('Mảng hoa bê tông chạy suốt ba tầng trên của mặt nhà, lỗ hình lục giác kéo dài xếp so le. Nắng sớm và nắng cuối ngày lọt qua thành từng đốm trên sàn.'), p('Nhà do kiến trúc sư Lê Văn Lân thiết kế năm 1974, xong năm 1976.', 'dim')]],
  'bien': ['Khoa Mỹ thuật', [p('Biển xanh chữ trắng trên cửa. Lớp vẽ nằm dọc hành lang tầng 3.'), p('Biển kẻ theo ảnh năm 2026; vị trí lớp thời 1999 lấy theo lời kể trên báo, phòng nào chính xác thì chưa rõ.', 'dim')]],
  've': ['Bài vẽ tĩnh vật', [p('Bình hoa, khối thạch cao và mấy quả táo bày trên bục, giá vẽ quây quanh.'), p('Hè 1999 anh học vẽ ở đây rồi sau chuyển sang bóng bàn, theo bài anh viết về 25 năm qua. Đồ đạc trong lớp là đoán.', 'dim')]],
  'dan-tuong': ['Tranh dán tường', [p('Tranh sáp màu của lớp dán kín một mảng tường.'), p('Tranh vẽ mới cho giống tranh trẻ con, không chép tranh của ai.', 'dim')]],
  'tranh': ['Tranh treo hành lang', [p('Tranh thiếu nhi đóng khung treo dọc hành lang.'), p('Hành lang treo tranh theo ảnh trên báo, từng bức là vẽ mới.', 'dim')]],
  'thong-bao': ['Bảng thông báo', [p('Bảng xanh ghim lịch học, nội quy.'), p('Bảng này là đoán, chữ trên giấy không ghi gì.', 'dim')]],
  'bong-ban': ['Phòng bóng bàn', [p('Mấy bàn bóng kê ngang phòng, cửa sổ lớn phía nam.'), p('Có học bóng bàn ở đây là thật, còn phòng nằm chỗ nào và kê ra sao thì đoán.', 'dim')]],
  'cup': ['Cúp', [p('Mấy chiếc cúp để trên nóc tủ.'), p('Đoán.', 'dim')]],
  'lop-khac': ['Các lớp khác', [p('Dọc hành lang còn lớp múa, lớp đàn, lớp cờ. Cửa mấy phòng này đóng vì chưa có ảnh nào chụp bên trong thời đó.')]],
};
export function card(id) { const c = C[id]; return c ? { title: c[0], body: c[1] } : null; }

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    p('Khung nhà theo bản vẽ mặt bằng và mặt cắt của công trình đăng trên Tạp chí Kiến trúc, chiều dài và chiều sâu khối nhà theo bản đồ. Cầu thang, tấm chắn nắng, hành lang, biển Khoa Mỹ thuật theo ảnh báo chí chụp những năm sau này.'),
    p('Đợt sửa lớn bắt đầu giữa tháng 11/2015, nên ở đây dựng một trạng thái cho cả quãng 1999–2014.'),
    p('Những chỗ còn đoán:'),
    ['ul', [
      'Màu sơn, cửa gỗ và nền granito của hành lang trước năm 2015.',
      'Đồ đạc trong lớp vẽ và phòng bóng bàn, và hai phòng ấy nằm ở đoạn nào của hành lang.',
      'Lối từ sảnh tầng 2 ra sân: vị trí theo bản vẽ, kích thước ước chừng.',
    ]],
    p('Tranh thiếu nhi, bảng thông báo đều vẽ mới, không có tên và mặt người.', 'dim'),
  ],
};
