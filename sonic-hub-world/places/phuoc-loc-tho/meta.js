/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'phuoc-loc-tho',
  title: 'Phước Lộc Thọ',
  sub: 'Little Saigon, Westminster',
  kind: 'Trung tâm mua sắm',
  where: '9200 Bolsa Ave, Westminster, California',
  years: { from: 2015, to: 2022, start: 2022 },
  spots: 'Chỗ đứng',
  /* his two days there: the same ground, the car park full of cars and the flower market on it (place.js) */
  start: '2022-01-30',
  phases: [
    { id: '2015-08-29', from: '2015-08-29', to: '2015-08-29', tick: '2015', label: '8/2015', name: '29/8/2015' },
    { id: '2022-01-30', from: '2022-01-30', to: '2022-01-30', tick: '2022', label: '1/2022', name: '30/1/2022' },
  ],
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  hours: [{ id: 'ngay', from: 0, label: 'Ban ngày', name: 'Ban ngày', say: 'giờ anh chụp ảnh: 10:43 hôm 29/8/2015, 13:57 hôm 30/1/2022' }],
  intro: 'Sân trước Phước Lộc Thọ: bãi xe sáng 29/8/2015, chợ hoa Tết trưa 30/1/2022.',
  blurb: 'Sân trước khu Phước Lộc Thọ ở Little Saigon: bãi xe ngày 29/8/2015 và chợ hoa Tết ngày 30/1/2022.',
  aria: 'Sân trước Phước Lộc Thọ ở Westminster, California, ngày 29/8/2015 và 30/1/2022, dựng 3D.',
  plan: null,
};
