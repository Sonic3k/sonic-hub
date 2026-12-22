/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'anza-20606',
  title: 'Căn 19, 20606 Anza Ave',
  sub: 'nhà hai tầng · Torrance · 2019–2022',
  kind: 'Nhà',
  where: '20606 Anza Ave, Torrance, California',
  /* about September 2019 to 30 March 2022; it opens on 2021, the year of the piano */
  years: { from: 2019, to: 2022, start: 2021 },
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  /* the South Bay world's three hours, same ids and hours (he walks in from that world with its hour) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 9:45', name: 'Sáng, 9:45', say: 'nắng đông-nam rọi vào cửa kính sau nhà' },
    { id: 'chieu', from: 16, label: 'Chiều 18:20', name: 'Chiều, 18:20', say: 'đi làm về, nắng xuống thấp phía tây' },
    { id: 'toi', from: 20, label: 'Tối 21:30', name: 'Tối, 21:30', say: 'đèn trần, quạt trần, đèn cây trên phòng' },
  ],
  intro: 'Căn số 19 của dãy Anza Townhomes ở Torrance, nơi anh ở từ khoảng tháng 9/2019 tới 30/3/2022: phòng khách, cầu thang, bàn ăn, bếp ở tầng dưới; phòng anh ở tầng trên, có bàn máy tính và từ tháng 5/2021 có đàn piano. Dựng lại từ ảnh anh chụp trong nhà, kích thước suy ra từ ảnh; bàn máy tính và bàn đỏ thấp theo số anh tự đo.',
  blurb: 'Nhà phố hai tầng quay ra sân bể bơi: phòng khách có tivi và sofa dưới cửa sổ, cầu thang thảm xám, bàn ăn gỗ thông dưới quạt trần, bể cá ở góc bếp; trên lầu là phòng anh với bàn máy tính và đàn piano.',
  aria: 'Căn nhà ở 20606 Anza Ave, Torrance, những năm 2019–2022, dựng 3D.',
  /* its rooms as rectangles on the ground (metres; x east, z south), drawn as the plan on its card */
  plan: ROOMS,
};
