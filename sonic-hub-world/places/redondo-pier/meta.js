/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'redondo-pier',
  title: 'Redondo Beach Pier',
  sub: 'Redondo Beach',
  kind: 'Cầu tàu',
  where: 'Redondo Beach Pier, Redondo Beach, California',
  years: { from: 2021, to: 2022, start: 2021 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it on both days */
  tz: -14,
  start: '2021-07-31',
  phases: [
    { id: '2021-07-31', from: '2021-07-31', to: '2022-07-14', tick: '31/7/2021', label: '31/7/2021', name: 'Chiều 31/7/2021', say: 'trời trong, vài dải mây mỏng, mặt trời lặn sau đê chắn sóng', hours: ['xe', 'goc', 'lan'], why: 'ảnh chụp từ 19:20 tới 19:49', start: 'goc-cau' },
    { id: '2022-07-15', from: '2022-07-15', to: '2022-07-15', tick: '15/7/2022', label: '15/7/2022', name: 'Chiều 15/7/2022', say: 'trời xám, chim hải âu đầy bãi cát', hours: ['cat'], why: 'clip quay lúc 18:15', start: 'bai-cat' },
  ],
  /* the clock of his own pictures */
  hours: [
    { id: 'xe', from: 0, start: 'bai-xe', clock: '19:20', label: '19:20', name: '19:20', say: 'đứng ở bãi đậu xe tầng trên, nhìn xuống cầu' },
    { id: 'goc', from: 19.4, start: 'goc-cau', clock: '19:26', label: '19:26', name: '19:26', say: 'ra góc cầu, nắng loang trên mặt biển' },
    { id: 'lan', from: 19.7, start: 'goc-cau', clock: '19:49', label: '19:49', name: '19:49', say: 'mặt trời chạm biển sau đê chắn sóng' },
    { id: 'cat', from: 0, clock: '18:15', label: '18:15', name: '18:15', say: 'trên bãi cát cạnh cầu, mây thấp che kín trời' },
  ],
  intro: 'Cầu tàu Redondo Beach: chiều 31/7/2021 anh đứng trên cầu ngắm mặt trời lặn, chiều 15/7/2022 trên bãi cát cạnh cầu. Đi được khắp mặt cầu, bãi đậu xe và bãi cát.',
  blurb: 'Cầu tàu trên biển ở Redondo Beach: chiều 31/7/2021 ngắm mặt trời lặn, chiều 15/7/2022 trên bãi cát đầy chim hải âu.',
  aria: 'Cầu tàu Redondo Beach lúc mặt trời lặn ngày 31/7/2021 và bãi cát cạnh cầu ngày 15/7/2022, dựng 3D.',
  plan: null,
};
