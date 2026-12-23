/* What changes with the year: the machines. Their dates are the ones kept in Sonic Hub's desk (/api/desk/at, read for
   15 June of each year): the big office tower with Windows XP until autumn 2005, the Fujitsu FMV from 10/2005 to
   9/2008 (the old tower still in the house), the HP Pavilion after that — Vista, then Windows 7 from 2010 —
   and a Nokia from 2006. Where the old tower stood once the Fujitsu came, and when the flat TV replaced the tube,
   nobody wrote down: those two are guesses, and the page says so.
   The rooms themselves are kept as sets (dist/world/van-bao-507/flat-<set>.glow), each drawn after the pictures of its
   time: the television crew's of April 2008, his own of 2009, of September 2012 and of June 2013. A year without
   pictures of its own is shown in the nearest set. What is on the screens is drawn here, year by year. */
import { canvasTex, rng } from '../../engine/tex.js';
import { BUS27 } from './photos.js';

const XP = { os: 'Windows XP', web: 'Internet Explorer 6' };
export const YEARS = {
  2005: { pc: { key: 'xp', name: 'PC Win XP', model: 'thùng máy to kiểu văn phòng, màn hình CRT', ...XP, ym: 'Yahoo! Messenger 8', used: '2004 – 9/2008' }, phone: null, tv: 'crt' },
  2006: { pc: { key: 'fmv', name: 'Fujitsu FMV', model: 'màn hình 15 inch', ...XP, ym: 'Yahoo! Messenger 8', used: '10/2005 – 9/2008' }, phone: 'a', tv: 'crt' },
  2007: { pc: { key: 'fmv', name: 'Fujitsu FMV', model: 'màn hình 15 inch', ...XP, ym: 'Yahoo! Messenger 8', used: '10/2005 – 9/2008' }, phone: 'a', tv: 'crt' },
  2008: { pc: { key: 'fmv', name: 'Fujitsu FMV', model: 'màn hình 15 inch', ...XP, ym: 'Yahoo! Messenger 8', used: '10/2005 – 9/2008' }, phone: 'a', tv: 'crt' },
  2009: { pc: { key: 'hp', name: 'HP Pavilion', model: 'laptop', os: 'Windows Vista', web: 'Firefox', ym: 'Yahoo! Messenger 9', used: '9/2008 – 2014' }, phone: 'b', tv: 'crt' },
  2010: { pc: { key: 'hp', name: 'HP Pavilion', model: 'laptop', os: 'Windows 7', web: 'Firefox', ym: 'Yahoo! Messenger 9', used: '9/2008 – 2014' }, phone: 'b', tv: 'lcd' },
  2011: { pc: { key: 'hp', name: 'HP Pavilion', model: 'laptop', os: 'Windows 7', web: 'Firefox', ym: 'Yahoo! Messenger 10', used: '9/2008 – 2014' }, phone: 'b', tv: 'lcd' },
  2012: { pc: { key: 'hp', name: 'HP Pavilion', model: 'laptop', os: 'Windows 7', web: 'Chrome', ym: 'Yahoo! Messenger 11', used: '9/2008 – 2014' }, phone: 'b', tv: 'lcd' },
  2013: { pc: { key: 'hp', name: 'HP Pavilion', model: 'laptop', os: 'Windows 7', web: 'Chrome', ym: 'Yahoo! Messenger 11', used: '9/2008 – 2014' }, phone: 'b', tv: 'lcd' },
};
/** the set of rooms each year is shown in, what is laid over it that year, and what each set was drawn after */
export const SET = { 2005: '2008', 2006: '2008', 2007: '2008', 2008: '2008', 2009: '2009', 2010: '2012', 2011: '2012', 2012: '2012', 2013: '2013' };
export const OVER = { 2005: ['desk-2005'] };          // the machine he had before the Fujitsu (the set's own steps aside: a part of kind `only`, life.js)
export const AFTER = { 2008: 'phóng sự 23/4/2008', 2009: 'ảnh Tết và tháng 9/2009', 2012: 'ảnh 22/9/2012', 2013: 'phim 9/6/2013' };
/** the wallpaper the hub's desk records for 15 June of the year, and whether the screen here shows it or a stand-in */
export const WALL = {
  2005: 'ảnh Stonehenge có sẵn của Windows XP', 2006: 'đồi cỏ Bliss của Windows XP', 2007: 'nền trò Bejeweled 2 (trái đất nhìn từ quỹ đạo)', 2008: 'ảnh vịnh hẹp Geiranger',
  2009: 'rừng cây có sẵn của Windows Vista', 2010: 'nền mặc định của Windows 7', 2011: 'ảnh xe buýt 27 tự chụp', 2012: 'ảnh xe buýt 27 tự chụp', 2013: 'nền mặc định của Windows 7',
};
/** the moment a card's links to the hub open on: 15 June of the year, at the hour being shown */
export const PIANO_FROM = 2009;      // the first year the piano stands in the big room
export const atOf = (year, hour) => `${year}-06-15T${hour === 'toi' ? '21:00' : '18:05'}`;

/* ── screens, drawn ──────────────────────────────────────────────────── */
function icons(g, x, y, n, R, size = 22, gap = 46) {
  const cols = ['#f2c23a', '#3a8fd8', '#e8e8ee', '#6fbf4a', '#e8663a', '#9a7fd0', '#f0f0f0', '#3ab0c0'];
  for (let i = 0; i < n; i++) {
    g.fillStyle = cols[(R() * cols.length) | 0]; g.fillRect(x, y + i * gap, size, size); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x, y + i * gap, size, size * 0.35);
    g.fillStyle = 'rgba(255,255,255,0.85)'; g.fillRect(x - 6, y + i * gap + size + 4, size + 12, 3); if (R() < 0.6) g.fillRect(x - 2, y + i * gap + size + 9, size + 4, 3);
  }
}
function chatWindow(g, x, y, w, h, bar) {
  g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(x + 3, y + 3, w, h);
  g.fillStyle = '#f3f2f7'; g.fillRect(x, y, w, h); const gr = g.createLinearGradient(0, y, 0, y + 20); gr.addColorStop(0, bar[0]); gr.addColorStop(1, bar[1]); g.fillStyle = gr; g.fillRect(x, y, w, 20);
  g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillRect(x + 8, y + 8, w * 0.45, 4); g.fillStyle = '#e25a4a'; g.fillRect(x + w - 16, y + 5, 11, 10);
  g.fillStyle = '#e4e2ee'; g.fillRect(x + 4, y + 24, w - 8, 26); g.fillStyle = '#f2c62e'; g.beginPath(); g.arc(x + 20, y + 37, 9, 0, 7); g.fill(); g.fillStyle = '#6a6880'; g.fillRect(x + 36, y + 31, w * 0.4, 4); g.fillRect(x + 36, y + 40, w * 0.3, 3);
  for (let i = 0; i < 8; i++) { const yy = y + 60 + i * 19; g.fillStyle = i < 5 ? '#f2c62e' : '#c9c9d2'; g.beginPath(); g.arc(x + 14, yy + 5, 5, 0, 7); g.fill(); g.fillStyle = i < 5 ? '#3a3a55' : '#a9a9b6'; g.fillRect(x + 26, yy + 2, w * (0.3 + ((i * 37) % 30) / 100), 5); }
}
function xpScreen(wall, time) {
  return canvasTex(512, 384, (g, w, h) => {
    const R = rng(wall.length * 7 + 3);
    if (wall === 'space') {                // the wallpaper on his photo of the Fujitsu: the earth's rim from orbit
      const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#04050c'); bg.addColorStop(1, '#0a1836'); g.fillStyle = bg; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(255,255,255,${0.3 + R() * 0.7})`; g.fillRect(R() * w, R() * h * 0.75, 1 + R(), 1 + R()); }
      const neb = g.createRadialGradient(w * 0.75, h * 0.35, 5, w * 0.75, h * 0.35, 120); neb.addColorStop(0, 'rgba(60,110,220,0.5)'); neb.addColorStop(1, 'rgba(60,110,220,0)'); g.fillStyle = neb; g.fillRect(0, 0, w, h);
      const cx = w * 0.18, cy = h * 2.05, r = h * 1.5, rim = g.createRadialGradient(cx, cy, r - 46, cx, cy, r + 10); rim.addColorStop(0, '#0c2c66'); rim.addColorStop(0.72, '#3f8fe0'); rim.addColorStop(0.9, '#dff2ff'); rim.addColorStop(1, 'rgba(160,210,255,0)');
      g.fillStyle = rim; g.beginPath(); g.arc(cx, cy, r + 10, 0, 7); g.fill(); g.fillStyle = '#0a2452'; g.beginPath(); g.arc(cx, cy, r - 46, 0, 7); g.fill();
    } else {                               // a plain field for the old tower
      const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#3f6fa8'); bg.addColorStop(0.6, '#7fa6c8'); bg.addColorStop(0.61, '#6f8a4a'); bg.addColorStop(1, '#4a6a34'); g.fillStyle = bg; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 6; i++) { g.fillStyle = '#8a8f8a'; g.fillRect(150 + i * 44, h * 0.6 - 46 - (i % 2) * 8, 16, 48 + (i % 2) * 8); } g.fillStyle = '#7a7f7a'; g.fillRect(146, h * 0.6 - 58, 150, 10);
    }
    icons(g, 16, 14, 6, R); icons(g, 70, 14, 3, R);
    chatWindow(g, w - 178, 28, 158, 232, ['#5a2fa0', '#8a5fd0']);
    const tb = g.createLinearGradient(0, h - 30, 0, h); tb.addColorStop(0, '#3a80f0'); tb.addColorStop(0.12, '#245edb'); tb.addColorStop(1, '#1941a5'); g.fillStyle = tb; g.fillRect(0, h - 30, w, 30);
    const sb = g.createLinearGradient(0, h - 30, 0, h); sb.addColorStop(0, '#5fbf5a'); sb.addColorStop(1, '#2f8a2f'); g.fillStyle = sb; g.beginPath(); g.moveTo(0, h - 30); g.lineTo(82, h - 30); g.quadraticCurveTo(100, h - 15, 82, h); g.lineTo(0, h); g.fill();
    g.fillStyle = '#ffffff'; g.font = 'italic 700 15px Arial, sans-serif'; g.textBaseline = 'middle'; g.fillText('start', 30, h - 14);
    g.fillStyle = '#3a78e8'; g.fillRect(108, h - 26, 120, 22); g.fillStyle = 'rgba(255,255,255,0.85)'; g.fillRect(132, h - 17, 70, 4); g.fillStyle = '#f2c62e'; g.beginPath(); g.arc(120, h - 15, 6, 0, 7); g.fill();
    g.fillStyle = '#0f8fe8'; g.fillRect(w - 92, h - 30, 92, 30); g.fillStyle = '#fff'; g.font = '12px Arial, sans-serif'; g.textAlign = 'right'; g.fillText(time, w - 10, h - 14);
  }, { repeat: false });
}
function sevenScreen(vista, time, browser, photo) {
  /* with `photo` (a picture of his own, as a data: address) the desktop wears it as its wallpaper, the way the hub's
     desk records it, and the browser window stays shut so that it can be seen */
  const draw = (g, w, h, img) => {
    const R = rng(vista ? 5 : 9);
    g.textAlign = 'left';
    if (img) { const k = Math.max(w / img.width, h / img.height), iw = img.width * k, ih = img.height * k; g.drawImage(img, (w - iw) / 2, (h - ih) / 2, iw, ih); for (let i = 0; i < 7; i++) R(); }
    else {
      const bg = g.createLinearGradient(0, 0, w, h);
      if (vista) { bg.addColorStop(0, '#0d3a34'); bg.addColorStop(0.5, '#1f7a5a'); bg.addColorStop(1, '#0a2a3a'); } else { bg.addColorStop(0, '#1560b8'); bg.addColorStop(0.55, '#3f9fe8'); bg.addColorStop(1, '#1a6fc8'); }
      g.fillStyle = bg; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 7; i++) { g.strokeStyle = `rgba(255,255,255,${0.05 + R() * 0.1})`; g.lineWidth = 8 + R() * 26; g.beginPath(); g.arc(w * (0.2 + R() * 0.7), h * 1.5, h * (0.9 + R() * 0.6), 3.6 + R() * 0.5, 5.6 + R() * 0.4); g.stroke(); }
    }
    icons(g, 18, 16, 6, R, 24, 50); icons(g, 80, 16, 4, R, 24, 50);
    if (!photo) {
      // a browser window, the social page of those years suggested by its blocks
      const x = 190, y = 22, ww = 410, hh = 300;
      g.fillStyle = 'rgba(0,0,0,0.3)'; g.fillRect(x + 4, y + 4, ww, hh); g.fillStyle = vista ? 'rgba(190,215,225,0.95)' : 'rgba(200,222,245,0.95)'; g.fillRect(x, y, ww, hh);
      g.fillStyle = '#fff'; g.fillRect(x + 6, y + 46, ww - 12, hh - 52); g.fillStyle = '#f4f4f6'; g.fillRect(x + 6, y + 24, ww - 12, 22); g.fillStyle = '#fff'; g.fillRect(x + 70, y + 27, ww - 150, 16);
      g.fillStyle = browser === 'Chrome' ? '#dfe3ea' : '#e9e2d2'; g.fillRect(x + 8, y + 5, 120, 18); g.fillStyle = '#e25a4a'; g.fillRect(x + ww - 40, y + 4, 32, 14);
      g.fillStyle = '#3b5a9a'; g.fillRect(x + 6, y + 46, ww - 12, 26); g.fillStyle = '#fff'; g.fillRect(x + 16, y + 55, 70, 8);
      for (let i = 0; i < 4; i++) { const yy = y + 84 + i * 52; g.fillStyle = '#c9d2e6'; g.fillRect(x + 96, yy, 34, 34); g.fillStyle = '#3b5a9a'; g.fillRect(x + 138, yy + 2, 90 + (i * 23) % 60, 6); g.fillStyle = '#8a8f9a'; g.fillRect(x + 138, yy + 14, 200 - (i * 31) % 70, 5); g.fillRect(x + 138, yy + 24, 150 + (i * 17) % 50, 5); }
      g.fillStyle = '#eef0f5'; g.fillRect(x + 12, y + 80, 72, hh - 92); for (let i = 0; i < 7; i++) { g.fillStyle = '#6a7a9a'; g.fillRect(x + 18, y + 90 + i * 18, 40 + (i * 13) % 20, 5); }
      chatWindow(g, 30, h - 300, 130, 220, vista ? ['#5a2fa0', '#8a5fd0'] : ['#4a2a90', '#7a55c8']);
    } else chatWindow(g, 150, h - 290, 128, 214, ['#4a2a90', '#7a55c8']);
    // taskbar
    g.fillStyle = vista ? 'rgba(10,18,24,0.88)' : 'rgba(40,70,110,0.82)'; g.fillRect(0, h - 36, w, 36); g.fillStyle = 'rgba(255,255,255,0.14)'; g.fillRect(0, h - 36, w, 14);
    const orb = g.createRadialGradient(22, h - 20, 2, 22, h - 18, 17); orb.addColorStop(0, '#cfeaff'); orb.addColorStop(0.5, '#3a8fe0'); orb.addColorStop(1, '#0d3f8a'); g.fillStyle = orb; g.beginPath(); g.arc(22, h - 18, 16, 0, 7); g.fill();
    const tc = ['#f29a3a', '#3a8fd8', '#f2c62e', '#8a5fd0']; for (let i = 0; i < 4; i++) { g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(52 + i * 52, h - 33, 46, 30); g.fillStyle = tc[i]; g.fillRect(64 + i * 52, h - 28, 22, 20); }
    g.fillStyle = '#fff'; g.font = '12px Arial, sans-serif'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillText(time, w - 12, h - 24); g.fillText('15/6', w - 12, h - 10);
  };
  const tex = canvasTex(640, 400, (g, w, h) => draw(g, w, h, null), { repeat: false });
  if (photo) {
    const im = new Image();
    im.onload = () => { const c = tex.image; draw(c.getContext('2d'), c.width, c.height, im); tex.needsUpdate = true; };
    im.src = photo;
  }
  return tex;
}
function tvScreen() {
  return canvasTex(320, 240, (g, w, h) => {
    const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#2a5fa8'); bg.addColorStop(1, '#0f2f6a'); g.fillStyle = bg; g.fillRect(0, 0, w, h);
    g.fillStyle = '#7fb0e0'; g.fillRect(20, 24, 150, 110); g.fillStyle = '#d9b89a'; g.beginPath(); g.arc(95, 70, 24, 0, 7); g.fill(); g.fillStyle = '#2a3a5a'; g.fillRect(58, 96, 74, 38);
    g.fillStyle = '#e8eef8'; for (let i = 0; i < 5; i++) g.fillRect(186, 34 + i * 20, 110 - (i * 23) % 40, 8);
    g.fillStyle = '#c9342c'; g.fillRect(0, h - 62, w, 6); g.fillStyle = '#12244a'; g.fillRect(0, h - 56, w, 34); g.fillStyle = '#fff'; g.fillRect(16, h - 46, 200, 8); g.fillRect(16, h - 34, 140, 5);
    g.fillStyle = '#e8c23a'; g.fillRect(0, h - 22, w, 22); g.fillStyle = '#12244a'; for (let i = 0; i < 5; i++) g.fillRect(12 + i * 64, h - 14, 46, 6);
    g.fillStyle = 'rgba(255,255,255,0.85)'; g.font = '700 14px Arial, sans-serif'; g.textAlign = 'right'; g.fillText('19:00', w - 12, 18);
  }, { repeat: false });
}
function calendarTex(year) {
  return canvasTex(384, 512, (g, w, h) => {
    g.fillStyle = '#1c2a24'; g.fillRect(0, 0, w, h);
    // a picture on top: hills at dusk
    const sky = g.createLinearGradient(0, 0, 0, 190); sky.addColorStop(0, '#e9b06a'); sky.addColorStop(1, '#f2dcc0'); g.fillStyle = sky; g.fillRect(14, 14, w - 28, 180);
    g.fillStyle = '#7a8a7a'; g.beginPath(); g.moveTo(14, 150); g.lineTo(110, 92); g.lineTo(190, 140); g.lineTo(270, 80); g.lineTo(w - 14, 136); g.lineTo(w - 14, 194); g.lineTo(14, 194); g.fill();
    g.fillStyle = '#4a5f4a'; g.beginPath(); g.moveTo(14, 176); g.lineTo(150, 128); g.lineTo(250, 170); g.lineTo(w - 14, 150); g.lineTo(w - 14, 194); g.lineTo(14, 194); g.fill();
    g.fillStyle = '#e9c46a'; g.font = '700 46px Georgia, serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(year), w / 2, 226);
    const month = (m, x0) => {
      g.fillStyle = '#f2efe6'; g.font = '700 15px Arial, sans-serif'; g.textAlign = 'center'; g.fillText('THÁNG ' + m, x0 + 84, 262);
      const first = new Date(year, m - 1, 1).getDay(), days = new Date(year, m, 0).getDate(), names = ['CN', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'];
      g.font = '10px Arial, sans-serif'; names.forEach((n, i) => { g.fillStyle = i === 0 ? '#f26a5a' : '#b9c2b6'; g.fillText(n, x0 + 12 + i * 24, 284); });
      g.font = '13px Arial, sans-serif';
      for (let d = 1; d <= days; d++) { const k = first + d - 1, c = k % 7, r = (k / 7) | 0; g.fillStyle = c === 0 ? '#f26a5a' : '#f2efe6'; g.fillText(String(d), x0 + 12 + c * 24, 306 + r * 22); }
    };
    month(6, 14); month(7, 200);
    g.fillStyle = '#f2efe6'; g.fillRect(14, h - 62, w - 28, 46); g.fillStyle = '#c9342c'; g.fillRect(14, h - 62, w - 28, 5); g.fillStyle = '#5a6a5f'; g.fillRect(40, h - 44, 190, 7); g.fillRect(40, h - 30, 130, 5); g.fillStyle = '#e9a53a'; g.fillRect(w - 84, h - 48, 46, 22);
  }, { repeat: false });
}

/* ── what each screen in a set shows ─────────────────────────────────── */
const made = new Map(), once = (key, make) => { let t = made.get(key); if (!t) made.set(key, t = make()); return t; };
/** pictures for the glowing faces of a set: { material's name: texture } */
export function screensOf(year) {
  const Y = YEARS[year] || YEARS[2013], o = {};
  o.screen = Y.pc.key === 'xp' ? once('xp-plain', () => xpScreen('plain', '9:00 PM')) : Y.pc.key === 'fmv' ? once('xp-space', () => xpScreen('space', '9:00 PM'))
    : Y.pc.os === 'Windows Vista' ? once('vista', () => sevenScreen(true, '9:00 PM', 'Firefox')) : year === 2011 || year === 2012 ? once('seven-bus', () => sevenScreen(false, '9:00 PM', 'Chrome', BUS27)) : year >= 2013 ? null : once('seven', () => sevenScreen(false, '9:00 PM', 'Firefox'));
  o.screenpar = year <= 2008 ? once('xp-plain', () => xpScreen('plain', '9:00 PM')) : once('seven-par', () => sevenScreen(false, '9:00 PM', 'Chrome'));
  o.calendar = once('cal' + year, () => calendarTex(year)); o.tv = once('tv', tvScreen);
  return o;
}
