/* What the site needs to know about this world before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'ha-noi',
  engine: 'world',                      // run by engine/world/app.js; walked on foot only
  title: 'Hà Nội',
  sub: 'Khu tập thể 32 Vạn Bảo, Bờ Hồ và các phố',
  kind: 'Vùng',
  where: 'Hà Nội',
  years: { from: 1993, to: 2023, start: 2013 },      // (the city is that of June 2013; the Nguyễn Bá Ngọc school with Liễu Giai, Hồ Gươm and the streets round it, Nàng Hương with its lane, Văn Miếu, FPT at toà Detech, four streets, the park with its two lakes, the station and Kim Liên know the other years: buildings/, bo-ho/, data/city/drawn, khu/)
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm từ phía phố Vạn Bảo, hành lang phía tây còn mát' },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng cuối ngày ngay trên nóc dãy nhà tấm lớn, đúng giờ đoạn phim 9/6/2013' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'bóng đèn hành lang, đèn đường và cửa sổ các nhà' },
  ],
  intro: 'Bắt đầu ở hành lang tầng 5 trước cửa nhà, khu tập thể 32 Vạn Bảo, tháng 6/2013. Xuống cầu thang, qua sân, ra ngõ 32 là tới phố, rồi đi bộ hay đi nhanh khắp thành phố; ngõ thì vào được quanh Vạn Bảo, Đội Cấn, Kim Mã, Giảng Võ, Liễu Giai. Muốn tới thẳng phố nào thì gõ tên ở Đi đâu. Khu tập thể dựng theo hai đoạn phim anh quay ngày 9/6/2013, phố xá theo bản đồ và ảnh chụp từ trên không ngày 13/6/2013; mặt từng nhà ngoài phố phần nhiều là đoán. Những chỗ sau đổi theo từng năm, tới nơi rồi chọn năm ở mép dưới màn hình hoặc trong Lúc khác: Bờ Hồ, vào được nhà bà ngoại, Cung Thiếu nhi và kem Tràng Tiền (2000–2018); công viên Thống Nhất, hồ Thiền Quang, ga Hà Nội (1998–2018); Văn Miếu (2000–2018); Trường Nguyễn Bá Ngọc với đình làng Kim Mã Thượng trong sân, Đội Cấn, Liễu Giai (1996–2014); Phan Đình Phùng, Quán Thánh, Cửa Bắc, Hoàng Diệu (2000–2017); ngõ 583 Nguyễn Trãi và Nàng Hương (2013–2023).',
  credit: 'Bản đồ © những người đóng góp OpenStreetMap (ODbL). Nền nhà và độ cao: Google Open Buildings, Microsoft, Overture Maps.',
  blurb: 'Hành lang gạch bông trước cửa 507, cầu thang có dải dắt xe, sân để xe máy, cây xoài; bước ra phố Vạn Bảo là cả thành phố tháng 6/2013: ngõ 294 vào Trường Tiểu học Nguyễn Bá Ngọc, Liễu Giai từ hồi chưa thông Văn Cao tới lúc có cầu vượt, hồ Giảng Võ, đường Thanh Niên mùa phượng, phố cổ. Ra Bờ Hồ thì chọn được thời: Tết 2002, phố hoa đầu năm 2010, phố đi bộ cuối tuần. Công viên Thống Nhất, hồ Thiền Quang và ga Hà Nội đổi theo từng năm từ 1998 tới 2018. Văn Miếu đổi theo từng năm từ 2000 tới 2018, đi được từ cổng vào tới gác Hậu đường. Bốn phố quanh trường Phan Đình Phùng đổi theo năm, 2000 tới 2017.',
  aria: 'Đi bộ trong Hà Nội dựng 3D: khu tập thể 32 Vạn Bảo tháng 6 năm 2013 với hành lang tầng 5, cầu thang, sân, ngõ và các phố quanh đó; Bờ Hồ, Văn Miếu, công viên Thống Nhất, ga Hà Nội và mấy phố khác đổi theo từng năm.',
  plan: null,
};
