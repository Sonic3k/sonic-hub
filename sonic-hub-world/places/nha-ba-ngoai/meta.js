/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'nha-ba-ngoai',
  title: 'Nhà bà ngoại',
  sub: 'phố Cầu Gỗ',
  kind: 'Nhà',
  where: 'Phố Cầu Gỗ, Hoàn Kiếm, Hà Nội',
  years: { from: 1993, to: 2018, start: 2008 },
  /* the pictures fall into seven stretches; a boundary is the first picture that shows the change, or the year's end where none does (EVIDENCE.md) */
  start: 'd2008',
  phases: [
    { id: 'a1995', from: '1993-01-01', to: '1997-12-31', tick: '1996', label: '1993–1997', name: 'Sofa vải, nền đá xám', say: 'bàn hoa sau lưng ghế, theo ảnh chiều 3/3/1996' },
    { id: 'b1999', from: '1998-01-01', to: '2003-12-31', tick: '2002', label: '1998–2003', name: 'Có tranh vườn hoa', say: 'bàn tiệc mừng thọ trước tủ chè, bàn máy tính' },
    { id: 'c2004', from: '2004-01-01', to: '2007-12-31', tick: '2004', label: '2004–2007', name: 'Cuối phòng kê bàn giấy', say: 'bàn trắng, thùng máy, tờ lịch trên tường trống' },
    { id: 'd2008', from: '2008-01-01', to: '2009-12-31', tick: '2008', label: '2008–2009', name: 'Bộ ghế gỗ chạm chữ Thọ', say: 'bàn kính trải tấm ren, quầy xếp mũ bảo hiểm, xe máy trước tranh' },
    { id: 'e2010', from: '2010-01-01', to: '2010-10-31', tick: '2010', label: '1–10/2010', name: 'Vừa sửa nhà', say: 'tường quét xanh vàng nhạt, cắt bậc lộ cầu thang, bộ ghế sang tường kia' },
    { id: 'f2013', from: '2010-11-01', to: '2014-12-31', tick: '2013', label: '11/2010–2014', name: 'Sàn gạch trắng', say: 'cây đào rừng Tết 2012, bữa cơm Tết 2013' },
    { id: 'g2018', from: '2015-01-01', to: '2018-12-31', tick: '2018', label: '2015–2018', name: 'Những năm sau', say: 'góc cây ngoài sân, phòng ngủ dài năm 2016, phòng bà ngoại năm 2018' },
  ],
  hours: [
    { id: 'chieu', from: 15, label: 'Chiều 18:05', name: 'Chiều, 18:05', say: 'trời còn sáng trên sân, trong nhà đã bật đèn', clock: [18, 5] },
    { id: 'toi', from: 19, label: 'Tối 21:00', name: 'Tối, 21:00', say: 'đèn tuýp trên tường', clock: [21, 0] },
    { id: 'sang', from: 5, label: 'Sáng 7:45', name: 'Sáng, 7:45', say: 'ánh sáng xuống từ sân trời', clock: [7, 45] },
  ],
  intro: 'Nhà nằm sau dãy cửa hàng phố Cầu Gỗ: vào bằng lối đi hẹp, qua khoảng sân trời là tới phòng khách dài, rồi cầu thang và phòng ăn ở trong cùng. Tầng 2 có phòng bà ngoại và một phòng ngủ dài, tầng 3 có sân vườn và một phòng ngủ nhỏ. Dựng theo ảnh gia đình từ những năm 1990 tới đầu 2019; bấm từng mốc để xem nhà đổi qua các năm.',
  blurb: 'Căn nhà ống phía sau cửa hàng: lối đi hẹp, sân trời, phòng khách có bức tranh vườn hoa và chiếc gương lớn, cầu thang, phòng ăn, phòng bà ngoại với phòng ngủ dài ở tầng 2, sân vườn ở tầng 3. Đồ đạc, nền nhà và tường đổi theo từng thời, từ bộ sofa vải tới bộ ghế gỗ chạm.',
  aria: 'Nhà bà ngoại ở phố Cầu Gỗ dựng 3D.',
  plan: Object.values(ROOMS),
};
