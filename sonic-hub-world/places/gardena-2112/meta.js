/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'gardena-2112',
  title: 'Phòng ở 2112 W 157th St',
  sub: 'phòng của anh · Gardena · 2022',
  kind: 'Nhà',
  where: '2112 W 157th St, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  /* the South Bay world's three hours, same ids and hours; the afternoon is that of his photographs of 30/5/2022 */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 9:45', name: 'Sáng, 9:45', say: 'cửa sổ quay hướng tây, sáng chưa có nắng vào' },
    { id: 'chieu', from: 16, label: 'Chiều 15:05', name: 'Chiều, 15:05', say: 'nắng tây rọi một vệt lên giường' },
    { id: 'toi', from: 20, label: 'Tối 21:30', name: 'Tối, 21:30', say: 'đèn cây, đèn quạt trần' },
  ],
  intro: 'Phòng của anh ở 2112 W 157th St, Gardena, từ 30/3 tới 29/12/2022. Dựng từ ảnh và mấy đoạn anh quay trong phòng: thảm cũ lúc mới dọn tới, sàn ván trơ hôm 9/4, sàn gỗ mới, rồi bàn máy tính, đàn piano và chiếc giường từ cuối tháng 5. Chỉ có căn phòng này, phần còn lại của nhà không dựng.',
  blurb: 'Phòng ngủ có cửa sổ hướng tây: đàn piano và bàn máy tính dọc một bức tường, giường ga chấm bi, bàn đỏ thấp, thảm tập xanh, quạt trần có dây kéo.',
  aria: 'Phòng của anh ở 2112 W 157th St, Gardena, năm 2022, dựng 3D.',
  plan: ROOMS,
};
