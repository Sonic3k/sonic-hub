/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'emerald-park',
  title: 'Emerald St, cạnh công viên',
  sub: 'Torrance',
  kind: 'Trong xe',
  where: 'Emerald St, Torrance, California',
  years: { from: 2022, to: 2022, start: 2022 },
  spots: 'Hướng nhìn',
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  /* Sonic Hub names moments on Vietnam's clock; the page reads California's, 15 hours behind it in winter */
  tz: -15,
  start: '2022-12-14',
  phases: [{ id: '2022-12-14', from: '2022-12-14', to: '2022-12-14', tick: '14/12', label: '14/12/2022', name: '14/12/2022', say: 'đỗ xe cạnh công viên, ngồi nghe nhạc', hours: ['toi'], why: 'ảnh chụp từ 22:38 tới 22:39', start: 'tay-lai' }],
  /* the clock of his own pictures */
  hours: [{ id: 'toi', from: 0, clock: '22:38', label: '22:38', name: '22:38', say: 'đường vắng, đèn đường sáng trên kính xe' }],
  intro: 'Emerald St, Torrance, 22:38 ngày 14/12/2022: anh đỗ xe cạnh công viên, ngồi nghe nhạc. Trước mặt là chiếc bán tải nhỏ, bên phải là bãi cỏ và dãy nhà trên Ladeene Ave, bên trái là kho cho thuê với hàng cây lớn.',
  blurb: 'Trong xe, đỗ cạnh công viên trên Emerald St, Torrance, 22:38 ngày 14/12/2022.',
  aria: 'Trong xe đỗ cạnh công viên trên Emerald St, Torrance, California, đêm 14/12/2022, dựng 3D.',
  plan: null,
};
