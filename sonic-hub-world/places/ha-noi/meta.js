/* What the site needs to know about this world before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'ha-noi',
  engine: 'world',                      // run by engine/world/app.js; walked on foot only
  title: 'Hà Nội',
  sub: 'Khu tập thể 32 Vạn Bảo và phố xá quanh đó',
  kind: 'Vùng',
  where: 'Hà Nội',
  years: { from: 2000, to: 2018, start: 2013 },
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm từ phía phố Vạn Bảo, hành lang phía tây còn mát' },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng cuối ngày ngay trên nóc dãy nhà tấm lớn, đúng giờ đoạn phim 9/6/2013' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'bóng đèn hành lang, đèn đường và cửa sổ các nhà' },
  ],
  intro: 'Hà Nội tháng 6/2013, bắt đầu ở hành lang tầng 5 trước cửa nhà, khu tập thể 32 Vạn Bảo. Xuống cầu thang, qua sân, ra ngõ 32 là tới phố, rồi đi bộ hay đi nhanh khắp các phố; ngõ thì vào được quanh Vạn Bảo, Đội Cấn, Kim Mã, Giảng Võ, Liễu Giai. Muốn tới thẳng phố nào thì gõ tên ở Đi đâu. Khu tập thể dựng theo hai đoạn phim anh quay ngày 9/6/2013, phố xá theo bản đồ và ảnh chụp từ trên không ngày 13/6/2013; mặt từng nhà ngoài phố là đoán theo kiểu nhà. Riêng Văn Miếu và bốn phố quanh đó dựng theo từng thời kỳ từ 2000 tới 2018: chọn năm ở Lúc khác, vào được từng lớp sân và các nhà bên trong. Bốn phố Phan Đình Phùng, Quán Thánh, Cửa Bắc, Hoàng Diệu cũng dựng từng mặt nhà theo ảnh và đổi theo năm, từ 2000 tới 2017.',
  credit: 'Bản đồ © những người đóng góp OpenStreetMap (ODbL). Nền nhà và độ cao: Google Open Buildings, Microsoft, Overture Maps.',
  blurb: 'Hành lang gạch bông trước cửa 507, cầu thang có dải dắt xe, sân để xe máy, cây xoài; bước ra phố Vạn Bảo là cả thành phố tháng 6/2013: Liễu Giai với tháp Lotte đang xây, hồ Giảng Võ, đường Thanh Niên mùa phượng, phố cổ. Văn Miếu đổi theo từng năm từ 2000 tới 2018, đi được từ cổng vào tới gác Hậu đường. Bốn phố quanh trường Phan Đình Phùng đổi theo năm, 2000 tới 2017.',
  aria: 'Đi bộ trong Hà Nội tháng 6 năm 2013, dựng 3D: khu tập thể 32 Vạn Bảo với hành lang tầng 5, cầu thang, sân, ngõ, và các phố của thành phố quanh đó.',
  plan: null,
};
