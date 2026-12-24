/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { ROOMS } from './plan.js';

export default {
  id: 'anza-20606',
  title: 'Căn 19, 20606 Anza Ave',
  sub: 'nhà hai tầng · Torrance · 2019–2022',
  kind: 'Nhà',
  where: '20606 Anza Ave, Torrance, California',
  /* 28 April 2019 (his picture of the empty room) to 31 March 2022, the night it was emptied */
  years: { from: 2019, to: 2022, start: 2021 },
  /* the stretches of days between which his room changed much (20 things or more came or went: things.js), a button each. Their names are their days. What changed less inside one is
     shown on its own day all the same (place.js: dayIn). `start`: the one the page opens on without a moment */
  start: '2021-12-15',
  phases: [
    { id: '2019-04-28', from: '2019-04-28', to: '2019-05-11', tick: '4/19', label: '4–5/2019', name: '28/4–11/5/2019' },
    { id: '2019-05-12', from: '2019-05-12', to: '2021-04-24', tick: '5/19', label: '5/2019–4/2021', name: '12/5/2019–24/4/2021' },
    { id: '2021-04-25', from: '2021-04-25', to: '2021-05-22', tick: '4/21', label: '4–5/2021', name: '25/4–22/5/2021' },
    { id: '2021-05-23', from: '2021-05-23', to: '2021-07-11', tick: '5/21', label: '5–7/2021', name: '23/5–11/7/2021' },
    { id: '2021-07-12', from: '2021-07-12', to: '2021-12-14', tick: '7/21', label: '7–12/2021', name: '12/7–14/12/2021' },
    { id: '2021-12-15', from: '2021-12-15', to: '2022-03-12', tick: '12/21', label: '12/2021–3/2022', name: '15/12/2021–12/3/2022' },
    { id: '2022-03-13', from: '2022-03-13', to: '2022-03-30', tick: '3/22', label: '3/2022', name: '13–30/3/2022' },
    { id: '2022-03-31', from: '2022-03-31', to: '2022-03-31', tick: '31/3', label: '3/2022', name: '31/3/2022' },
  ],
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  /* the South Bay world's three hours, same ids and hours (he walks in from that world with its hour) */
  hours: [
    { id: 'sang', from: 5, label: 'Sáng 9:45', name: 'Sáng, 9:45', say: 'nắng đông-nam rọi vào cửa kính sau nhà' },
    { id: 'chieu', from: 16, label: 'Chiều 18:20', name: 'Chiều, 18:20', say: 'đi làm về, nắng xuống thấp phía tây' },
    { id: 'toi', from: 20, label: 'Tối 21:30', name: 'Tối, 21:30', say: 'đèn trần, quạt trần, đèn cây trên phòng' },
  ],
  intro: 'Căn số 19 của dãy Anza Townhomes ở Torrance, nơi anh ở từ 28/4/2019 tới 30/3/2022: phòng khách, cầu thang, bàn ăn, bếp ở tầng dưới; phòng anh ở tầng trên, có bàn máy tính và từ tháng 5/2021 có đàn piano. Dựng lại từ ảnh anh chụp trong nhà, kích thước suy ra từ ảnh; bàn máy tính và bàn đỏ thấp theo số anh tự đo.',
  blurb: 'Nhà phố hai tầng quay ra sân bể bơi: phòng khách có tivi và sofa dưới cửa sổ, cầu thang thảm xám, bàn ăn gỗ thông dưới quạt trần, bể cá ở góc bếp; trên lầu là phòng anh với bàn máy tính và đàn piano.',
  aria: 'Căn nhà ở 20606 Anza Ave, Torrance, những năm 2019–2022, dựng 3D.',
  /* its rooms as rectangles on the ground (metres; x east, z south), drawn as the plan on its card */
  plan: ROOMS,
};
