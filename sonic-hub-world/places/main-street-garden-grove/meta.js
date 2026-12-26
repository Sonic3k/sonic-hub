/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'main-street-garden-grove',
  title: 'Main Street',
  sub: 'Garden Grove',
  kind: 'Phố',
  where: 'Main St, Garden Grove, California',
  years: { from: 2021, to: 2022, start: 2021 },
  spots: 'Chỗ đứng',
  /* his three evenings there: the same block, other lights and other things on the pavement (place.js) */
  start: '2021-12-05',
  phases: [
    { id: '2021-10-09', from: '2021-10-09', to: '2021-10-09', tick: '10/21', label: '10/2021', name: '9/10/2021' },
    { id: '2021-12-05', from: '2021-12-05', to: '2021-12-05', tick: '12/21', label: '12/2021', name: '5/12/2021' },
    { id: '2022-12-23', from: '2022-12-23', to: '2022-12-23', tick: '12/22', label: '12/2022', name: '23/12/2022' },
  ],
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  hours: [{ id: 'toi', from: 0, label: 'Tối', name: 'Buổi tối', say: 'giờ anh chụp ảnh: 18:29 hôm 9/10/2021, 19:18 hôm 5/12/2021, lúc chập tối hôm 23/12/2022' }],
  intro: 'Phố Main Street ở Garden Grove: ba buổi tối 9/10/2021, 5/12/2021 và 23/12/2022.',
  blurb: 'Vỉa hè lát gạch của phố Main Street ở Garden Grove, hàng cây quấn đèn, ba buổi tối năm 2021 và 2022.',
  aria: 'Phố Main Street ở Garden Grove, California, buổi tối các ngày 9/10/2021, 5/12/2021 và 23/12/2022, dựng 3D.',
  plan: null,
};
