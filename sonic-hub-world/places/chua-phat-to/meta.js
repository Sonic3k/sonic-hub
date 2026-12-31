/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'chua-phat-to',
  title: 'Chùa Phật Tổ, Long Beach',
  sub: 'Long Beach',
  kind: 'Sân chùa',
  where: 'Orange Avenue, Long Beach, California',
  years: { from: 2022, to: 2022, start: 2022 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 15 hours behind it that day (winter time) */
  tz: -15,
  start: '2022-02-01',
  phases: [{ id: '2022-02-01', from: '2022-02-01', to: '2022-02-01', tick: '1/2/2022', label: '1/2/2022', name: 'Mùng 1 Tết Nhâm Dần', say: 'sân chùa chiều và tối mùng 1', hours: ['chieu', 'toi'], why: 'ảnh chụp từ 16:34 tới 17:49', start: 'ban-nen' }],
  hours: [
    { id: 'chieu', from: 5, start: 'san-ben', clock: '16:35', label: '16:35', name: 'Chiều', say: 'nắng thấp, các quầy ở sân bên' },
    { id: 'toi', from: 17.2, start: 'ban-nen', clock: '17:43', label: '17:43', name: 'Tối', say: 'trời tím, nến cháy kín hai dãy bàn' },
  ],
  intro: 'Sân chùa Phật Tổ ở Long Beach, chiều và tối mùng 1 Tết Nhâm Dần, 1/2/2022: bàn nến trước chánh điện, cây bồ đề treo lồng đèn, sân bên có quầy hàng. Đi được khắp sân, bãi xe và vỉa hè.',
  blurb: 'Bàn nến và cây bồ đề ở sân chùa Phật Tổ, Long Beach, tối mùng 1 Tết 2022.',
  aria: 'Sân trước chùa Phật Tổ ở Long Beach, California, chiều và tối 1/2/2022, dựng 3D: bàn nến, tượng Di Lặc, cây bồ đề treo lồng đèn, bãi xe, sân bên.',
  plan: null,
};
