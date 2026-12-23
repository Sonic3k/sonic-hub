/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'point-vicente',
  title: 'Point Vicente',
  sub: 'Rancho Palos Verdes',
  kind: 'Công viên ven biển',
  where: 'Point Vicente, Rancho Palos Verdes, California',
  years: { from: 2019, to: 2021, start: 2019 },
  spots: 'Chỗ đứng',
  /* his two days there: the same ground, another sky (place.js: lightOf) */
  start: '2019-12-28',
  phases: [
    { id: '2019-12-28', from: '2019-12-28', to: '2019-12-28', tick: '2019', label: '12/2019', name: '28/12/2019' },
    { id: '2021-07-03', from: '2021-07-03', to: '2021-07-03', tick: '2021', label: '7/2021', name: '3/7/2021' },
  ],
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  hours: [
    { id: 'chieu', from: 0, label: 'Chiều', name: 'Chiều', say: 'giờ anh chụp ảnh: 15:38 hôm 28/12/2019, 18:42 hôm 3/7/2021' },
    { id: 'hoang-hon', from: 19, label: 'Hoàng hôn', name: 'Hoàng hôn', say: 'mặt trời sắp lặn xuống biển' },
  ],
  intro: 'Nơi anh ngắm hải đăng Point Vicente ngày 28/12/2019 và 3/7/2021. Đi được từ sân đá tới cuối lối mòn.',
  blurb: 'Hải đăng trắng giữa hàng cọ, vách đá, biển và đảo Catalina, ngày 28/12/2019 và 3/7/2021.',
  aria: 'Point Vicente ngày 28/12/2019 và 3/7/2021, dựng 3D: hải đăng, vách đá và biển.',
  plan: null,
};
