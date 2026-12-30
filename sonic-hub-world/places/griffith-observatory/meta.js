/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'griffith-observatory',
  title: 'Đài thiên văn Griffith, Los Angeles',
  sub: 'Los Angeles',
  kind: 'Đài thiên văn trên đồi',
  where: '2800 East Observatory Road, Los Angeles, California',
  years: { from: 2015, to: 2015, start: 2015 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it that day (summer time) */
  tz: -14,
  start: '2015-09-19',
  phases: [{ id: '2015-09-19', from: '2015-09-19', to: '2015-09-19', tick: '19/9/2015', label: '19/9/2015', name: 'Đài thiên văn Griffith', say: 'trưa thứ bảy trên đồi', hours: ['trua', 'chieu'], why: 'ảnh chụp từ 11:51 tới 14:28', start: 'dai-ngam' }],
  hours: [
    { id: 'trua', from: 5, start: 'dai-ngam', clock: '11:53', label: '11:53', name: 'Trưa', say: 'nắng trưa, trời trong' },
    { id: 'chieu', from: 13, start: 'mai-dong', clock: '13:36', label: '13:36', name: 'Chiều', say: 'nắng đầu chiều trên mái' },
  ],
  intro: 'Đài thiên văn Griffith trưa thứ bảy 19/9/2015. Đi được từ đài ngắm cạnh bãi xe qua bãi cỏ, hai sân bên, lối quanh vòm lớn, cầu thang quanh hai vòm nhỏ lên tới mái. Bên trong nhà chưa dựng.',
  blurb: 'Đài thiên văn Griffith trên đồi, trưa 19/9/2015.',
  aria: 'Đài thiên văn Griffith ở Los Angeles, California, ngày 19/9/2015, dựng 3D: tòa nhà trắng ba vòm đồng, bãi cỏ và tháp các nhà thiên văn, chữ trên đồi, thành phố trong sương mù khói phía nam.',
  plan: null,
};
