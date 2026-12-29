/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
export default {
  id: 'lax-terminal-6',
  title: 'Sân bay LAX, nhà ga 6',
  sub: 'Los Angeles',
  kind: 'Trong xe',
  where: 'World Way, tầng dưới, sân bay Los Angeles, California',
  years: { from: 2022, to: 2022, start: 2022 },
  spots: 'Hướng nhìn',
  /* a seat: he looks round and does not walk (engine/nav.js) */
  still: true,
  /* nothing to touch here: the page's hint says only that he can look round */
  dots: false,
  /* Sonic Hub names moments on Vietnam's clock; the page reads California's, 14 hours behind it in summer */
  tz: -14,
  start: '2022-03-30',
  phases: [{ id: '2022-03-30', from: '2022-03-30', to: '2022-03-30', tick: '30/3', label: '30/3/2022', name: '30/3/2022', say: 'trong dòng xe ở tầng đón khách, sân bay LAX', hours: ['toi'], why: 'ảnh chụp lúc 22:31', start: 'nhu-anh' }],
  hours: [{ id: 'toi', from: 0, clock: '22:31', label: '22:31', name: '22:31', say: 'kẹt xe trước nhà ga 6, đèn phanh đỏ' }],
  intro: 'Sân bay Los Angeles, tầng dưới của World Way, 22:31 ngày 30/3/2022: anh ngồi trong xe giữa dòng xe đón khách trước nhà ga 6. Bên phải là gầm đường tầng trên với hàng số 6 sáng, bên trái là hàng cọ.',
  blurb: 'Trong xe, giữa dòng xe đón khách trước nhà ga 6 sân bay LAX, 22:31 ngày 30/3/2022.',
  aria: 'Trong xe ở tầng đón khách trước nhà ga 6, sân bay Los Angeles, đêm 30/3/2022, dựng 3D.',
  plan: null,
};
