/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'long-beach',
  title: 'Long Beach',
  sub: 'Shoreline Aquatic Park',
  kind: 'Công viên ven nước',
  where: 'Shoreline Aquatic Park, Long Beach, California',
  years: { from: 2015, to: 2020, start: 2020 },
  spots: 'Chỗ đứng',
  /* his two nights there: the same ground, other lights (place.js) */
  start: '2020-01-01',
  phases: [
    { id: '2015-09-12', from: '2015-09-12', to: '2015-09-12', tick: '2015', label: '9/2015', name: '12/9/2015' },
    { id: '2020-01-01', from: '2019-12-31', to: '2020-01-01', tick: '2020', label: '1/2020', name: '1/1/2020' },
  ],
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  hours: [{ id: 'dem', from: 0, label: 'Đêm', name: 'Đêm', say: 'giờ anh chụp ảnh: khoảng 20:00 hôm 12/9/2015, sau nửa đêm hôm 1/1/2020' }],
  intro: 'Bờ nước Shoreline Aquatic Park ở Long Beach: đêm giao thừa 1/1/2020 có pháo hoa, và tối 12/9/2015.',
  blurb: 'Pháo hoa đêm giao thừa 2020 bên con tàu Queen Mary, nhìn từ công viên ven nước ở Long Beach; và tối 12/9/2015.',
  aria: 'Bờ nước Shoreline Aquatic Park ở Long Beach, California, đêm 1/1/2020 và tối 12/9/2015, dựng 3D.',
  plan: null,
};
