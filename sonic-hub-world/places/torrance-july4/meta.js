/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'torrance-july4',
  title: 'Torrance Civic Center',
  sub: 'Torrance',
  kind: 'Bãi đậu xe',
  where: 'Madrona Ave, Torrance, California',
  years: { from: 2021, to: 2021, start: 2021 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it that day */
  tz: -14,
  start: '2021-07-04',
  phases: [{ id: '2021-07-04', from: '2021-07-04', to: '2021-07-04', tick: '4/7', label: '4/7/2021', name: 'Tối 4/7/2021', say: 'trải chăn ở mép bãi xe chờ pháo hoa', hours: ['chieu', 'toi', 'dem'], why: 'ảnh chụp từ 20:29 tới 20:41, clip quay lúc 21:18', start: 'phao-hoa' }],
  /* the clock of his own pictures and of the clip; come without a moment, it is the fireworks he comes to */
  opens: 'dem',
  hours: [
    { id: 'chieu', from: 0, start: 'bai-co', clock: '20:29', label: '20:29', name: '20:29', say: 'trời còn sáng, chăn trải ở mép bãi xe' },
    { id: 'toi', from: 20.6, start: 'mep-bai', clock: '20:41', label: '20:41', name: '20:41', say: 'trời sẫm dần, đèn trong bãi đã sáng' },
    { id: 'dem', from: 20.9, start: 'phao-hoa', clock: '21:18', label: '21:18', name: '21:18', say: 'pháo hoa sau ngọn cọ' },
  ],
  intro: 'Bãi xe cạnh Torrance Civic Center tối 4/7/2021: chăn trải ở mép bãi từ lúc trời còn sáng, 21:18 pháo hoa bắn lên sau ngọn cọ. Đi được trong bãi xe và trên dải cỏ.',
  blurb: 'Tối 4/7/2021 ở bãi xe cạnh Torrance Civic Center: trải chăn chờ, rồi xem pháo hoa.',
  aria: 'Bãi xe cạnh Torrance Civic Center, Torrance, California, tối 4/7/2021 có pháo hoa, dựng 3D.',
  plan: null,
};
