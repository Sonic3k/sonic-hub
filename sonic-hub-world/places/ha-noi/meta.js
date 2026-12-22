/* What the site needs to know about this world before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'ha-noi',
  engine: 'world',                      // run by engine/world/app.js; walked on foot only
  title: 'Hà Nội',
  sub: 'Khu tập thể 32 Vạn Bảo',
  kind: 'Vùng',
  where: 'Vạn Bảo, Ba Đình, Hà Nội',
  years: { from: 2005, to: 2013, start: 2013 },
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng sớm từ phía phố Vạn Bảo, hành lang phía tây còn mát' },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng cuối ngày ngay trên nóc dãy nhà tấm lớn, đúng giờ đoạn phim 9/6/2013' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'bóng đèn hành lang, đèn đường và cửa sổ các nhà' },
  ],
  intro: 'Khu tập thể 32 Vạn Bảo tháng 6/2013: hành lang tầng 5 trước cửa nhà, cầu thang dắt xe đi xuống bốn tầng, sân, ngõ 32 và đoạn phố Vạn Bảo trước mặt. Vị trí, kích thước và mặt các ngôi nhà lấy từ hai đoạn phim anh quay ngày 9/6/2013, đối chiếu với bản đồ và ảnh vệ tinh. Chạm chấm sáng ở cửa 507 để vào nhà.',
  blurb: 'Hành lang gạch bông trước cửa 507, lan can chấn song bê tông, cầu thang thoai thoải có dải dắt xe, sân để xe máy, cây xoài, các biệt thự mái đỏ phía nam, dãy nhà ống bên kia phố Vạn Bảo.',
  aria: 'Đi bộ trong khu tập thể 32 Vạn Bảo, Ba Đình, Hà Nội, dựng 3D theo hai đoạn phim tháng 6 năm 2013: hành lang tầng 5, cầu thang, sân, ngõ và phố Vạn Bảo.',
  plan: null,
};
