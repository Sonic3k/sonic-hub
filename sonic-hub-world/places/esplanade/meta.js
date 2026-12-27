/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'esplanade',
  title: 'Esplanade',
  sub: 'Redondo Beach',
  kind: 'Bờ biển',
  where: 'Esplanade, Redondo Beach, California',
  years: { from: 2019, to: 2022, start: 2022 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it on both days */
  tz: -14,
  /* two evenings, three years apart, each at its own spot */
  start: '2022-10-29',
  phases: [
    { id: '2019-09-28', from: '2019-09-28', to: '2022-10-28', tick: '28/9/2019', label: '28/9/2019', name: 'Chiều 28/9/2019', say: 'trời đầy mây, mặt trời lọt qua khe hẹp sát mặt biển', hours: ['khe', 'bien'], why: 'ảnh chụp từ 18:35 tới 18:41', start: 'dau-doc' },
    { id: '2022-10-29', from: '2022-10-29', to: '2022-10-29', tick: '29/10/2022', label: '29/10/2022', name: 'Chiều 29/10/2022', say: 'trời quang, vài dải mây mỏng', hours: ['thang', 'ngoi'], why: 'ảnh chụp từ 17:26 tới 17:58', start: 'ngoi' },
  ],
  /* the clock of his own pictures */
  hours: [
    { id: 'thang', from: 0, clock: '17:26', label: '17:26', name: '17:26', say: 'đứng đầu bậc thang, nắng còn trên bãi cát' },
    { id: 'ngoi', from: 17.7, clock: '17:56', label: '17:56', name: '17:56', say: 'ngồi trên bờ tường, mặt trời sát mặt biển' },
    { id: 'khe', from: 0, clock: '18:36', label: '18:36', name: '18:36', say: 'mặt trời sau mây, khe sáng sát mặt biển' },
    { id: 'bien', from: 18.65, clock: '18:40', label: '18:40', name: '18:40', say: 'mặt trời chạm mặt biển' },
  ],
  intro: 'Bờ biển Redondo Beach, hai buổi chiều anh ngắm mặt trời lặn: 28/9/2019 và 29/10/2022. Đi được dọc bờ, xuống bậc thang và ra bãi cát.',
  blurb: 'Mặt trời lặn ở Redondo Beach: chiều 28/9/2019 trời đầy mây, chiều 29/10/2022 ngồi trên bờ tường nhìn ra biển.',
  aria: 'Bờ biển Esplanade ở Redondo Beach lúc mặt trời lặn, ngày 28/9/2019 và 29/10/2022, dựng 3D.',
  plan: null,
};
