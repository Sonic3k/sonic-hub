/* What the site needs to know about this place before any of it is built. Data only (the build reads it in Node). */
import { PLAN } from './plan.js';

export default {
  id: 'triple-t-gardena',
  title: 'Triple-T · Gardena',
  sub: 'quán trà và đồ ăn',
  kind: 'Quán ăn',
  where: '15703 Crenshaw Blvd, Gardena, California',
  years: { from: 2022, to: 2022, start: 2022 },
  /* Sonic Hub names moments on Vietnam's clock; California's (PST) stood 15 hours behind in January, and the hub's rule for the region is 14 */
  tz: -14,
  /* a seat: he looks round and does not walk (engine/nav.js). His second spot, before the shop, is reached from the list */
  still: true,
  spots: 'Chỗ đứng',
  hours: [{ id: 'chieu', from: 0, clock: '15:19', label: 'Chiều', name: 'Chiều 14/1/2022, 15:19', say: 'lúc anh ngồi trong quán' }],
  intro: 'Một chỗ ngồi trong quán chiều 14/1/2022, và mặt tiền quán nhìn từ bãi xe. Dựng từ ba tấm ảnh của anh. Chỗ nào ảnh không thấy thì để tối.',
  blurb: 'Chỗ ngồi trong quán Triple-T ở Gardena chiều 14/1/2022: tường gạch đỏ, dãy bàn gỗ, quầy ốp gỗ, cửa sổ nhìn ra bãi xe.',
  aria: 'Một chỗ ngồi trong quán Triple-T ở Gardena chiều 14/1/2022, dựng 3D.',
  plan: PLAN,
};
