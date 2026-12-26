/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'phan-dinh-phung',
  title: 'Trường Phan Đình Phùng',
  sub: 'sân trường, phòng 14',
  kind: 'Trường',
  where: '67 Cửa Bắc, Ba Đình, Hà Nội',
  /* what stood round the yard changed three times in those years (EVIDENCE.md says which pictures tell). The atlas has the same stretches as the school's `stages` */
  phases: [
    { id: 'k05', from: '2005-01-01', to: '2006-12-31', tick: '05–06', label: '2005–2006', name: 'Biển hình cuốn sách', say: 'dãy lớp mái ngói phía nam, sau đó là chỗ để xe đạp; hai tấm biển vẽ cuốn sách mở bên sân khấu' },
    { id: 'k07', from: '2007-01-01', to: '2008-03-31', tick: '07–08', label: '2007 – đầu 2008', name: 'Biển hoa hướng dương', say: 'vẫn dãy lớp mái ngói và chỗ để xe phía sau, hai bên sân khấu là biển hoa hướng dương' },
    { id: 'k08', from: '2008-04-01', to: '2009-11-30', tick: '5/08', label: '5/2008 – 2009', name: 'Xây nhà mới', say: 'dãy lớp cũ đã phá, quây tôn, gạch vụn sau bức tường vàng; chỗ để xe vẫn còn' },
    { id: 'k10', from: '2009-12-01', to: '2012-12-31', tick: '10–12', label: '2010–2012', name: 'Nhà mới đã xong', say: 'nhà mới bốn tầng chỗ dãy lớp cũ, nhà thể chất cạnh cổng, sân mở tới cổng phố Phan Đình Phùng' },
  ],
  years: { from: 2005, to: 2012, start: 2007 },
  start: 'k07',
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'nắng lọt qua tán xà cừ xuống sân' },
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'nắng cuối ngày từ phía Cửa Bắc rọi vào dãy nhà chính' },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn sân, đèn hành lang, phòng 14 sáng đèn' },
  ],
  intro: 'Trường cấp 3 Phan Đình Phùng quãng 2005–2012, dựng lại theo ảnh chụp ở trường và ảnh từ trên không. Vào cổng Cửa Bắc là sân rợp bóng xà cừ, trước mặt là dãy nhà chính ba tầng. Đầu nhà phía tây có cầu thang lên tầng hai: đi dọc hành lang gạch trắng viền đen là tới phòng 14 của 12C2. Phía nam sân, sau dãy lớp mái ngói, là chỗ để xe đạp; bên kia tường khi đó còn là trường khác, chưa có cổng ra phố Phan Đình Phùng. Đổi giai đoạn để thấy dãy lớp ấy bị phá, rồi nhà mới và cổng mới.',
  blurb: 'Sân trường dưới bóng xà cừ, sân khấu trước dãy nhà chính vàng ba tầng, hành lang tầng hai gạch trắng viền đen và phòng 14. Phía nam đổi theo năm: dãy lớp mái ngói với chỗ để xe đạp phía sau, công trường quây tôn, rồi nhà mới bốn tầng và cổng phố Phan Đình Phùng.',
  aria: 'Trường THPT Phan Đình Phùng, phố Cửa Bắc, Hà Nội, những năm 2005–2012, dựng 3D: sân trường, hành lang tầng hai, phòng 14.',
  /* the houses round the yard as rectangles on the ground (metres; x along the main building, z into the yard), drawn on its card */
  plan: [
    { x0: 0.8, x1: 82.5, z0: -11.2, z1: 0 }, { x0: 68.3, x1: 76.2, z0: 27, z1: 57 }, { x0: 73.3, x1: 82.4, z0: 0.3, z1: 27 }, { x0: 32.3, x1: 64.9, z0: 54.7, z1: 63.3 }, { x0: -2.8, x1: 4.5, z0: 5.2, z1: 38.7 }, { x0: 4.8, x1: 31.1, z0: 52.5, z1: 57.2 }, { x0: 40, x1: 51.4, z0: 63.9, z1: 72.3 },
  ],
};
