/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'hawthorne-344',
  title: 'Hawthorne Blvd & Carson St',
  sub: 'Torrance',
  kind: 'Trạm xe buýt',
  where: 'Hawthorne Blvd & Carson St, Torrance, California',
  years: { from: 2015, to: 2015, start: 2015 },
  spots: 'Chỗ đứng',
  /* Sonic Hub names moments on Vietnam's clock; California's stood 14 hours behind it that day */
  tz: -14,
  start: '2015-08-30',
  phases: [
    { id: '2015-08-30', from: '2015-08-30', to: '2015-08-30', tick: '30/8/2015', label: '30/8/2015', name: 'Chiều 30/8/2015', say: 'chờ xe buýt 344 trên Hawthorne Blvd', hours: ['cho', 'lan'], why: 'ảnh chụp từ 18:31 tới 19:16', start: 'tram-344' },
  ],
  /* the clock of his own pictures */
  hours: [
    { id: 'cho', from: 0, start: 'tram-344', clock: '18:32', label: '18:32', name: '18:32', say: 'đứng chờ ở trạm trước ngân hàng, nắng sau lưng dãy nhà bên kia đường' },
    { id: 'lan', from: 19, start: 'doi-dien-doubletree', clock: '19:13', label: '19:13', name: '19:13', say: 'đi bộ lên góc Del Amo Circle, mặt trời lặn sau khách sạn' },
  ],
  intro: 'Hawthorne Blvd đoạn Carson St, Torrance, chiều 30/8/2015: anh chờ xe buýt 344 ở trạm trước ngân hàng, rồi đi bộ lên góc Del Amo Circle lúc mặt trời lặn. Đi được hai bên vỉa hè, qua các vạch sang đường và bãi cỏ trước dãy nhà tròn.',
  blurb: 'Trạm xe buýt 344 trên Hawthorne Blvd, Torrance, chiều 30/8/2015: chờ xe lúc 18:32, mặt trời lặn lúc 19:13.',
  aria: 'Đại lộ Hawthorne ở góc Carson St, Torrance, chiều 30/8/2015, dựng 3D.',
  plan: null,
};
