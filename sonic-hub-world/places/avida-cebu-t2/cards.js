/* What the bright dots of the studio open, what of it is real and what is guessed, and the words for its years. */

export function card(id, { year, hour } = {}) {
  if (id === 'cua-so') return { title: 'Cửa sổ', body: [
    ['p', 'Cửa sổ nhìn ra hướng bắc-đông bắc, từ tầng 23. Bên phải là Avida Riala: ba tháp đã xong sọc xanh, tháp 4 đang cất nóc với hai cần cẩu, ban đêm có đèn đỏ trên đỉnh; tháp 5 mới lên phần đế. Phía dưới là Lahug, Apas dưới tán cây, mái tôn đủ màu; xa nữa là núi Cebu.'],
    ['p', 'Anh chụp từ đây nhiều lần: Avida Riala với hai cần cẩu (trưa 22/11/2020), mây chiều (24/11), mưa lúc chập tối (25/11), cầu vồng, ban đêm với cần cẩu sáng đèn. Có những hôm áo phơi trên móc treo ngay thanh rèm (đêm 28/1, rạng sáng 25/2, chập tối 26/2/2021).'],
    ['p', 'Các toà nhà ngoài cửa sổ theo bản đồ OpenStreetMap, núi theo bản đồ độ cao; màu tường, mái tôn và cây trong các vườn là đoán.', 'small'],
  ] };
  if (id === 'ban') return { title: 'Bàn làm việc', body: [
    ['p', 'Chiếc bàn bầu dục mặt gỗ tối, hai đầu tròn, kê dọc tường phải trên chân ống bạc; ngay dưới mặt bàn là tầng lưới đặt cái hộp bạc. Trên bàn: laptop Lenovo mở, hai loa đứng màu đen hai bên, chuột Logitech xanh trên tấm lót, ghế gấp đen kéo sát. Anh làm việc và đánh cờ online ở đây, có đêm tới 2 giờ sáng (ảnh 23/11/2020, 18/1 và 3/3/2021).'],
    ['p', 'Ly cà phê đá Bánh Mì Kitchen (12/12), túi giấy với hoá đơn (23/11), cuộn giấy từ tối mới tới, điện thoại trên giá gọi video (3/3/2021). Thùng rác lót túi đen dưới đầu bàn; ghế nhựa màu kem đứng giữa bàn và bàn trắng.', 'small'],
  ] };
  if (id === 'tivi') return { title: 'Tivi', body: [
    ['p', 'Tivi màn phẳng viền xám trên cánh tay xoay gắn tường phải, quay về phía giường. Dưới nó là cái bàn trắng để đồ linh tinh: túi nilon trong đựng dây nhợ, chai nước, gói snack, router wifi, khẩu trang; gầm bàn có cái giỏ mây, balô dựng ở đầu bàn phía cửa sổ; trong góc cạnh rèm là cái kệ đen nhỏ.'],
  ] };
  if (id === 'giuong') return { title: 'Giường', body: [
    ['p', 'Giường đệm 1,52 × 1,9 m, đầu quay về tường trái, không có thành giường, chân quay về phía tường phải: đệm trên bệ bọc vải kem chần ô, bên dưới có giường kéo; ga và vỏ gối xanh nhạt. Ở khe giữa đầu giường và tường, phía ngoài, có chiếc ghế gấp đen thứ hai gập lại dựng đó. Giữa giường và cửa sổ là cái kệ gỗ hai ngăn và vali xanh đen của anh.'],
    ['p', 'Ga trên bị đẩy dồn thành đống, khăn gấp để ở mép giường, như sáng 22/11/2020.', 'small'],
  ] };
  if (id === 'bep') return { title: 'Bếp', body: [
    ['p', 'Bếp chữ L tủ trắng mặt đen ở cuối phòng: chậu rửa ở góc, giá úp bát xanh, hộp dao và thớt xanh lá, ấm đun và nồi cơm điện, bếp từ dưới máy hút mùi; tủ lạnh nhỏ hai cửa màu xám đậm, lò vi sóng trên kệ hở phía trên. Tấm bàn gập màu đen buông xuống ở đầu bàn bếp, sát tủ quần áo.'],
    ['p', 'Ảnh anh chụp tối 19/11/2020 lúc mới tới; bữa trưa mua về để cạnh chậu rửa ngày 23/11: hộp xốp cơm trứng, ly canh, chai nước rửa chén, miếng rửa bát.', 'small'],
  ] };
  return null;
}

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Dựng từ ảnh anh chụp trong căn hộ: tối 19/11/2020 lúc mới tới (từ cửa vào, từ cửa sổ nhìn ngược ra bếp và cửa), sáng 20 và 22/11 (cửa sổ, tivi, bàn), và những ảnh về sau. Không có số đo nào của căn hộ: từ các đường thẳng trong ảnh tính ra vị trí máy chụp của từng tấm, lấy mặt bếp cao 0,87 m và cánh cửa cao 2,1 m làm thước, rồi đặt các góc nhìn thấy trong nhiều ảnh cho khớp nhau. Phòng rộng 3,2 m, từ cửa sổ tới tường bếp 5,3 m, trần 2,5 m; sai số chừng 10 cm.'],
    ['ul', [
      'Thật theo ảnh: chỗ và dáng giường (đầu quay về tường trái, không có thành), kệ, vali, tủ quần áo, bếp chữ L với tủ lạnh nhỏ và lò vi sóng, tấm bàn gập, bàn trắng và tivi, kệ đen trong góc, bàn bầu dục, hai ghế gấp (một cái gập dựng ở đầu giường), ghế nhựa, ghế đen, thùng rác, giỏ mây, balô, đèn năm chao đan, đèn tròn gần bếp, máy lạnh, rèm, khung cửa sổ, cột và dầm trần, hành lang dẫn ra cửa; đồ trên bàn, trên bếp, trên giường và áo phơi trên thanh rèm, mỗi món theo tấm ảnh có nó.',
      'Hướng cửa sổ (bắc-đông bắc) theo mặt tháp 2 trên bản đồ và theo nắng trong ảnh; tầng 23 theo lời anh.',
      'Đoán: phòng tắm (không thấy trong ảnh nào: chỉ có cánh cửa đóng bên hành lang), căn nào trên mặt tháp là căn của anh, chiều cao từng tầng, đồ ở những chỗ ảnh không rõ, nếp nhăn của ga. Đồ vật lấy từ ảnh của nhiều ngày khác nhau (19/11/2020 tới 3/3/2021) được đặt chung một lúc.',
      'Ngoài cửa sổ: nhà cửa theo OpenStreetMap (như năm 2021: tháp 4 Avida Riala đang lên, tháp 5 mới có đế), núi theo bản đồ độ cao; màu tường, mái và cây trong vườn là đoán.',
    ]],
  ],
};

export function sayYear(year) {
  return year <= 2020 ? 'cuối 2020: mới tới, Avida Riala tháp 4 còn đang lên' : 'đầu 2021: tới 6/3 thì về';
}
