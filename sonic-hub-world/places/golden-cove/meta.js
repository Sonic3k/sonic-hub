/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'golden-cove',
  title: 'Golden Cove',
  sub: 'Rancho Palos Verdes',
  kind: 'Bãi cỏ trên vách đá',
  where: 'Calle Entradero, Rancho Palos Verdes, California',
  years: { from: 2019, to: 2019, start: 2019 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it in summer (15 in winter) */
  tz: -14,
  /* one afternoon, three minutes of it: the clock of his pictures */
  hours: [
    { id: 'som', from: 0, label: '16:29', name: '16:29', say: 'vừa tới nơi, nắng còn trên vách đá' },
    { id: 'chieu', from: 17, label: '16:37', name: '16:37', say: 'mặt trời xuống gần biển' },
    { id: 'lan', from: 18, label: '16:50', name: '16:50', say: 'mặt trời chạm mặt biển' },
  ],
  intro: 'Bãi cỏ trên vách đá nơi anh ngắm mặt trời lặn ngày 28/12/2019. Đi được từ chỗ đậu xe ra tới mép vách.',
  blurb: 'Mặt trời lặn xuống biển, đảo Catalina và vách đá, chiều 28/12/2019.',
  aria: 'Bãi cỏ trên vách đá Golden Cove lúc mặt trời lặn ngày 28/12/2019, dựng 3D.',
  plan: null,
};
