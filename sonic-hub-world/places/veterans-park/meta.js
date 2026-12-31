/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'veterans-park',
  title: 'Công viên Veterans, Redondo Beach',
  sub: 'Redondo Beach',
  kind: 'Công viên bên biển',
  where: '309 Esplanade, Redondo Beach, California',
  years: { from: 2021, to: 2021, start: 2021 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it that day (summer time) */
  tz: -14,
  start: '2021-08-22',
  phases: [{ id: '2021-08-22', from: '2021-08-22', to: '2021-08-22', tick: '22/8/2021', label: '22/8/2021', name: 'Công viên Veterans', say: 'chiều chủ nhật bên biển', hours: ['chieu', 'lan'], why: 'ảnh chụp từ 18:13 tới 19:05', start: 'goc-cay' }],
  hours: [
    { id: 'chieu', from: 5, start: 'bai-xe', clock: '18:13', label: '18:13', name: 'Chiều', say: 'nắng xiên qua hàng cọ' },
    { id: 'lan', from: 18.6, start: 'goc-cay', clock: '19:02', label: '19:02', name: 'Hoàng hôn', say: 'mặt trời xuống biển trong khói' },
  ],
  intro: 'Công viên Veterans ở Redondo Beach chiều chủ nhật 22/8/2021. Đi được khắp bãi cỏ, dưới hàng cọ, quanh cây cổ thụ, dọc lan can nhìn ra biển và ra bãi xe.',
  blurb: 'Công viên bên biển ở Redondo Beach, hoàng hôn 22/8/2021.',
  aria: 'Công viên Veterans ở Redondo Beach, California, chiều 22/8/2021, dựng 3D: bãi cỏ, hai hàng cọ cao, cây cổ thụ sau thư viện cũ, bàn đá, hải âu, mặt trời lặn xuống biển.',
  plan: null,
};
