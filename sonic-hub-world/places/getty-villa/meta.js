/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'getty-villa',
  title: 'Getty Villa, Los Angeles',
  sub: 'Los Angeles',
  kind: 'Vườn hồ dài',
  where: 'Pacific Coast Highway, Pacific Palisades, California',
  years: { from: 2015, to: 2015, start: 2015 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it that day (summer time) */
  tz: -14,
  start: '2015-08-23',
  phases: [{ id: '2015-08-23', from: '2015-08-23', to: '2015-08-23', tick: '23/8/2015', label: '23/8/2015', name: 'Getty Villa', say: 'vườn hồ dài sáng chủ nhật', hours: ['sang', 'trua'], why: 'ảnh chụp từ 10:30 tới 12:38', start: 'dau-vuon' }],
  hours: [
    { id: 'sang', from: 5, start: 'dau-vuon', clock: '10:34', label: '10:34', name: 'Sáng', say: 'trời mây xám, hồ cạn' },
    { id: 'trua', from: 12, start: 'hanh-lang', clock: '12:19', label: '12:19', name: 'Trưa', say: 'mây tan, nắng vào hành lang' },
  ],
  intro: 'Vườn hồ dài ở Getty Villa, sáng và trưa chủ nhật 23/8/2015. Hè năm đó hồ cạn vì hạn hán. Đi được khắp vườn, bốn dãy hành lang, thềm nhà bảo tàng và hiên phía nam.',
  blurb: 'Vườn hồ dài ở Getty Villa sáng 23/8/2015, hồ cạn vì hạn.',
  aria: 'Vườn hồ dài của Getty Villa ở Los Angeles, California, ngày 23/8/2015, dựng 3D: hồ cạn sơn xanh, hàng rào cây cắt, cột trắng, giàn nho, tượng đồng, hiên phía nam nhìn xuống rừng cây.',
  plan: null,
};
