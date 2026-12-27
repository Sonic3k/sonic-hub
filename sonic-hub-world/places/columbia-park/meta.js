/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'columbia-park',
  title: 'Columbia Park',
  sub: 'Torrance',
  kind: 'Công viên',
  where: '4045 190th St, Torrance, California',
  years: { from: 2022, to: 2022, start: 2022 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; the page reads California's 14 hours behind it on both days */
  tz: -14,
  start: '2022-02-13',
  phases: [
    { id: '2022-02-13', from: '2022-02-13', to: '2022-03-26', tick: '13/2', label: '13/2/2022', name: '13/2/2022', say: 'dưới gốc thông rồi ra vườn rau lúc mặt trời lặn', hours: ['thong', 'vuon'], why: 'ảnh chụp lúc 15:42 và từ 17:10 tới 17:19', start: 'vuon' },
    { id: '2022-03-27', from: '2022-03-27', to: '2022-03-27', tick: '27/3', label: '27/3/2022', name: '27/3/2022', say: 'nướng thịt, ăn trưa ở bàn cạnh bãi xe', hours: ['nuong', 'an'], why: 'ảnh chụp từ 12:26 tới 13:41', start: 'bep-nuong' },
  ],
  /* the clock of his own pictures */
  hours: [
    { id: 'thong', from: 0, clock: '15:42', label: '15:42', name: '15:42', say: 'dưới gốc thông cạnh chòi, nắng xiên trên bãi cỏ' },
    { id: 'vuon', from: 16.5, clock: '17:11', label: '17:11', name: '17:11', say: 'trong vườn rau, mặt trời xuống sau cột điện' },
    { id: 'nuong', from: 0, clock: '12:26', label: '12:26', name: '12:26', say: 'xiên thịt đang nướng' },
    { id: 'an', from: 13, clock: '13:33', label: '13:33', name: '13:33', say: 'đồ ăn đã bày ra bàn' },
  ],
  intro: 'Columbia Park ở Torrance, hai ngày anh tới: vườn rau cộng đồng lúc mặt trời lặn 13/2/2022 và bữa thịt nướng trưa 27/3/2022.',
  blurb: 'Công viên Columbia Park: vườn rau chiều 13/2/2022, bàn nướng thịt trưa 27/3/2022.',
  aria: 'Columbia Park ở Torrance, California, chiều 13/2/2022 và trưa 27/3/2022, dựng 3D.',
  plan: null,
};
