/* What the bright dots of the studio open, what of it is real and what is guessed, and the words for its years. */

export function card(id, { year, hour } = {}) {
  if (id === 'cua-so') return { title: 'Cửa sổ', body: [
    ['p', 'Cửa sổ nhìn ra hướng bắc-đông bắc, từ tầng 23. Bên phải là Avida Riala: ba tháp đã xong sọc xanh, tháp 4 đang cất nóc với hai cần cẩu, ban đêm có đèn đỏ trên đỉnh; tháp 5 mới lên phần đế. Phía dưới là Lahug, Apas dưới tán cây, mái tôn đủ màu; xa nữa là núi Cebu.'],
    ['p', 'Anh chụp từ đây nhiều lần: Avida Riala với hai cần cẩu (trưa 22/11/2020), mây chiều (24/11), mưa lúc chập tối (25/11), cầu vồng, ban đêm với cần cẩu sáng đèn.'],
    ['p', 'Các toà nhà ngoài cửa sổ theo bản đồ OpenStreetMap, núi theo bản đồ độ cao; màu tường, mái tôn và cây trong các vườn là đoán.', 'small'],
  ] };
  if (id === 'ban') return { title: 'Bàn làm việc', body: [
    ['p', 'Chiếc bàn tròn mặt đen chân sắt kê sát tường phải: laptop mở, hai loa đứng màu đen, chuột xanh trên tấm lót, ghế gấp đen. Ảnh anh chụp tháng 11/2020.'],
    ['p', 'Có lúc trong mấy tháng ở đây anh dùng một bàn máy tính khung sắt thay cho bàn tròn (ảnh khác); ở đây dựng như ảnh tháng 11/2020.', 'small'],
  ] };
  if (id === 'tivi') return { title: 'Tivi', body: [
    ['p', 'Tivi màn phẳng treo trên tường phải gần cửa sổ, chiếc bàn nhỏ màu trắng kê dưới để đồ: túi nilon, chai nước, hộp đồ điện.'],
  ] };
  if (id === 'giuong') return { title: 'Giường', body: [
    ['p', 'Giường đôi trên đệm lò xo bọc vải kem, ga và vỏ gối xanh nhạt, dọc tường trái, đầu giường quay về phía cửa sổ; kệ gỗ nhỏ và vali đen nằm sau đầu giường, dưới máy lạnh.'],
  ] };
  return null;
}

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Dựng từ ảnh anh chụp trong căn hộ: tối 19/11/2020 lúc mới tới (từ cửa vào, từ giường nhìn ra bếp và cửa), sáng 20 và 22/11 (cửa sổ, tivi, bàn), và ảnh ngoài cửa sổ ngày và đêm. Không có số đo: căn rộng 3,4 m, sâu 7 m, trần 2,65 m là suy từ những thứ có cỡ biết trước (giường đôi, tivi 32 inch, máy lạnh cửa sổ, cánh cửa) và cỡ thường của căn studio loại này.'],
    ['ul', [
      'Thật theo ảnh: chỗ và dáng giường, kệ, vali, tivi, bàn tròn, ghế gấp, ghế nhựa trắng, tủ quần áo, bếp chữ L tủ trắng với tủ lạnh nhỏ màu đen và lò vi sóng, cửa ra màu trắng, đèn mây tre năm chao, máy lạnh, rèm, khung cửa sổ, dầm trần và trụ cạnh cửa sổ.',
      'Hướng cửa sổ (bắc-đông bắc) theo mặt tháp 2 trên bản đồ và theo nắng trong ảnh; tầng 23 theo lời anh.',
      'Đoán: căn nào trên mặt đó là căn của anh (gần đầu phía đông), chiều cao từng tầng, phòng tắm (không thấy trong ảnh nào: không dựng), kích thước bếp và hốc cửa.',
      'Ngoài cửa sổ: nhà cửa theo OpenStreetMap (như năm 2021: tháp 4 Avida Riala đang lên, tháp 5 mới có đế), núi theo bản đồ độ cao; màu tường, mái và cây trong vườn là đoán.',
    ]],
  ],
};

export function sayYear(year) {
  return year <= 2020 ? 'cuối 2020: mới tới, Avida Riala tháp 4 còn đang lên' : 'đầu 2021: tới tháng 3 thì về';
}
