/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'doris-way',
  title: 'Doris Way',
  sub: 'Đêm Halloween',
  kind: 'Khu phố',
  where: 'Avenue H và Doris Way, Redondo Beach – Torrance, California',
  years: { from: 2021, to: 2021, start: 2021 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; the page reads California's 14 hours behind it on that night */
  tz: -14,
  start: '2021-10-31',
  phases: [{ id: '2021-10-31', from: '2021-10-31', to: '2021-10-31', tick: '31/10', label: '31/10/2021', name: '31/10/2021', say: 'đi xem nhà trang trí Halloween', hours: ['toi'], why: 'ảnh chụp từ 19:56 tới 20:15', start: 'dau-pho' }],
  /* the clock of his own pictures */
  hours: [{ id: 'toi', from: 0, clock: '19:56', label: '19:56', name: '19:56', say: 'trời tối, nhà nào cũng treo đèn' }],
  intro: 'Tối Halloween 31/10/2021: đi bộ từ đầu Avenue H sang Doris Way, xem nhà treo đèn, bí ngô và bộ xương.',
  blurb: 'Tối Halloween 31/10/2021 trên Avenue H và Doris Way: nhà treo đèn, bí ngô, bộ xương.',
  aria: 'Avenue H và Doris Way, giữa Redondo Beach và Torrance, California, tối Halloween 31/10/2021, dựng 3D.',
  plan: null,
};
