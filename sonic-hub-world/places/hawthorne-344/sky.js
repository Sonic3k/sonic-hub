/* The sky over Hawthorne Boulevard on 30/8/2015 at his two moments: its colours at each height read off his pictures (IMG_0922, 0927, 0931 at 18:32; IMG_0936 to 0941 at 19:13), laid down by engine/measuredsky.js; and over it, from the
   west round to the north, the clouds those pictures have: how bright and of what colour the sky is every four degrees round and two and a half up (what stands before it left out), the threads and tatters in between drawn here. */
import { wisps } from '../esplanade/sky.js';
import { fbm } from '../../engine/coast.js';

/* The sun over 33.8328° N, 118.3526° W, bent by the air: 30/8/2015 18:32:04 and 19:13:03 */
export const SUN = { cho: [274.35, 9.51], lan: [279.96, 1.33] };
export const SKY = {
  cho: { sun: SUN.cho, side: 30, disc: [1.1, '#ffffff'], glow: [['#fff6df', 8, 0.35], ['#fffaf0', 5.5, 0.8], ['#ffffff', 2.4, 1]], rows: { '-4': ['#e9e2cc', '#cfd3cc', '#b9c4c8'], 1: ['#fbf3dc', '#e3e1d4', '#c9d5da'], 3: ['#fdf6e4', '#e1e3dc', '#d2dfe3'], 5.5: ['#fdf8ec', '#dbe4e4', '#cbe2ef'], 7: ['#fbf6ea', '#cfe3ee', '#bfe0f5'], 9: ['#f8f3e8', '#c3deef', '#b0dafa'], 11: ['#f1f0e8', '#bad9f0', '#a2d3fb'], 13: ['#e8ecec', '#b2d5f2', '#98cdfb'], 16: ['#d5e5f0', '#a9d0f2', '#8cc5fa'], 19: ['#bfdcf3', '#a3cdf4', '#84bdf7'], 22: ['#abd2f4', '#9bc8f3', '#7cb5f4'], 26: ['#98c7f4', '#8cbef1', '#73adee'], 30: ['#89bcf1', '#80b5ed', '#6aa5ea'], 45: ['#6fa5e0', '#6a9fdd', '#5a94de'], 90: ['#4e86c9', '#4e86c9', '#4e86c9'] } },
  lan: { sun: SUN.lan, side: 34, disc: [0.4, '#fff8d8'], glow: [['#ff9a3c', 9, 0.42], ['#ffc04c', 4.2, 0.8], ['#fff0a0', 1.7, 1]], rows: { '-4': ['#c98a52', '#a68d74', '#9a8f8b'], 1: ['#f7a14a', '#d6a878', '#cbb3a8'], 3: ['#fdb55a', '#dfb88c', '#d8c0b2'], 5.5: ['#fcc682', '#d3bd98', '#dcc5b8'], 7: ['#f6cf9c', '#c9b8a2', '#d3c2ba'], 9: ['#ead0b4', '#bdb7af', '#c0b6b6'], 11: ['#e2d5c4', '#b9b9b6', '#b3b1b9'], 13: ['#d6d5cd', '#b7bcc0', '#a7acb8'], 16: ['#c0cfd8', '#b2bfca', '#9aa6b7'], 19: ['#a6c0d6', '#a6b9cb', '#8c9eb5'], 22: ['#93b4d4', '#98b0c9', '#8198b4'], 26: ['#80a6ce', '#87a5c4', '#738fb0'], 30: ['#769fc8', '#7a9bc0', '#6886ab'], 45: ['#5f87b3', '#5f84ae', '#53759f'], 90: ['#46688f', '#46688f', '#46688f'] } },
};
/** from the west round to the north: [bearing from, to, every], heights, and a row of colours for each height, from the lowest */
const CLOUDS = {
  cho: { az: [268, 356, 4], el: [3, 5, 7, 9.5, 12, 14.5, 17, 20, 23, 26, 29, 32], rows: [
    'fffffffffffffffffffffffffbfbfbfffffffffffffcfcfcf7f7f6f8f8f6e9e9e4e9e9e4e9e9e4e9e9e4e9e9e4e9e4dbe9e4dbe9e4dbe9e4dbe9e4dbe9e4dbe9e4dbb7daee',
    'fffffffffffffffffffffffffbfbfbfffffffffffffcfcfcf7f7f6f8f8f6f8f8f6e9e9e4e9e9e4e9e9e4e9e9e4e9e9e4e9e9e4e9e4dbe9e4dbe9e4dbbbdceeb7daeeb7daee',
    'fffffffffffffffffffffffffbfbfbfffffffffffffcfcfcf7f7f6f8f8f6f8f8f6f8f8f6e9e9e4e9e9e4e9e9e4e9e9e4e9e9e4eeeeebe7e7e6bddceebbdceeb7daeeb7daee',
    'fffffffffffffffffffffffffbfbfbfffffffffffffcfcfcf7f7f6f8f8f6f8f8f6f8f8f6f8f8f6bcd9efbcd9efbcd9efbcd9efeeeeecd7dfe7e2e3e6dde2e6eae9e6e7e6e3',
    'fffffffffffffffffffffffffbfbfbfffffffffffffcfcfcf7f7f6f8f8f6f8f8f6f8f8f6f5f5f3ecebe9ecebe9ecebe9ecebe9ecebe8e1e2e6dee2e6ebeae8e5e4e4e0e2e4',
    'd6e5f1d6e5f1e4edf3eef0f2f1f2f3f9f9f9fffffff9f9f9f8f8f7f6f6f4f5f5f3f5f5f3f5f5f3f5f5f3c0d6edc0d6edc0d6edc3d6ebeeeeedd4dde7efefede1e2e5c3d3e5',
    'cbe2f5cbe2f5f5f5f5f2f3f4fffffffffffffdfdfdf9f9f9fefefef6f6f6f6f6f6e0e6ecccdcebd6dfe9c3d4e8a3c9efa3c9ef9ac5efb1cdeda1c7edc0d3e9c2d3e8cad8e7',
    'a5cff8aad5f8b3daf9b9ddf9b7dcf8c5e0f5d0e2f2e3ebf0eceef0dae4eeecf0f2e0e6ecccdcebd6dfe9c3d4e8accae9aac8e795c0ee9ac1ec9bc1ec8dbaea7eb1e97dafe8',
    '9bcaf4a0cef8a1d1f9a2d2f9a1d1f99fd0f8a1cef7b3d5f3e3eaf2cfe2f4c4daefceddeec8daeea1c6ee9ac3ec8ab8ea78afe887b9ee83b5ec7eb2eb7cafe979ace776a8e6',
    '8dbfef95c7f697caf796caf796caf893c9f790c6f58cc3f48ac0f287beefadd0f2accef2bad4ef9cc4ee94beec86b6ea75ace682b5ee7eb1eb7baee877aae777aae776a8e6',
    '8dbfef95c7f68dc3f58dc3f58bc3f58bc2f488c0f385bcf181b9ef7fb6ed84b7eb77aeea8eb9e77baee578abe478abe475ace682b5ee7eb1eb7baee877aae777aae777aae7',
    '8dc3f58dc3f58dc3f58dc3f58bc3f58bc2f488c0f385bcf181b9ef7fb6ed84b7eb77aeea8eb9e77baee578abe478abe478abe478abe47eb1eb7baee877aae777aae777aae7'] },
  lan: { az: [262, 326, 4], el: [3, 5, 7, 9.5, 12, 14.5, 17, 20, 23, 26, 29, 32], rows: [
    'f0b680f0b680f0b680f0b680ffc77dffed92ffdd82d09a67e9b888e9b888e9b888e9b888e9b888e9b888aab6bbaab6bbaab6bb',
    'dfbe99f0b680f0b680f0b680ffc77dffed92ffdd82d09a67e9b888e9b888e9b888e9b888aab6bbaab6bbaab6bbaab6bbaab6bb',
    'bfcdd4dfbe99dfbe99fbf4eafaf2e5fdd49af9daaae8c19edbb191dbb191dbb191aab6bbaab6bbaab6bbaab6bbaab6bbaab6bb',
    'bfcdd4d3d5d3e9dbc2f4ebc8edd7bff0cca7e3b99bdec7b9d9cabed9cabee4ddc9c8c8c5aab6bbaab6bbaab6bbaab6bba5a8ad',
    'afc7d7b8ccdae5e0d5c6aa9df4f1e9f1e7d1f0dec2d1b79fdfd7ccd0d0d0e4ddc9c8c8c5b2bac0acb4bbacb4bba5a8ada5a8ad',
    'a2c1d7abc6dab4cadbd0d1d5f0ecd9f5f1e6cfb7a3eedfc5f6f3eedbdbd7e5e0d3c6cdd0c5c9ccd0ccc1c3c1bbb1aba4b0a89f',
    '95b7d59abbd7a1c0dac8cfd7d9d8d5c5cbd3b4bbc9d3ccc9d2cfccdad9d3d6d6d0ded8cbe1dac7eadfc4d6cfbdcec8b7b4aba2',
    '8baed290b3d492b5d695b8d89bbbd8a2bad39cb5cfcdcdd0c1c9d2cfd0cfe1dacae4ddc6eee1c6e3d8bad4cab7c2bdb4cdc4b0',
    '81a6cb84aad087add28ab0d492b4d493b4d498b6d2a3b9d0c6c9ceb6c0cbd6d2c9d6d1c7d9d2c4ccc7bda8acb5a7acb4cbc5b7',
    '779ec67aa3c97da6cc80a8ce83a9cf84aacfcdcfd29bb3cdc4c6cac7caccb2bdc896abc392a8c0a7b1bebbbcbfc8c4bfb3b4b8',
    '779ec67aa3c976a1c876a1c87aa3c97aa2c980a5c97fa4c884a5c788a6c495aac39badc192a7be839ebc849db97f99b57f99b5',
    '76a1c876a1c876a1c876a1c87aa3c97aa2c980a5c97fa4c884a5c788a6c495aac39badc192a7be839ebc849db97f99b57f99b5'] },
};
/** the threads that stand out in it, stroke by stroke: [degrees to the right of the sheet's middle, height] …, how wide, how strong, their colour (IMG_0922 and 0931; IMG_0936) */
const S = '#ffffff', C1 = '#fbf1dc', C2 = '#8f7f86', C3 = '#ffd9a0';
const STROKES = { cho: [
  [[[25.4, 20.7], [28.3, 21.2], [31.8, 21.5], [34.8, 21.6], [37.9, 22.2]], 0.55, 0.95, S], [[[19.6, 13.5], [24, 14.2], [28.3, 15.7], [32.4, 16.4], [36.4, 16.7], [40.2, 16.8], [45.5, 16.9]], 1.3, 0.8, S], [[[22.5, 11.7], [28.3, 13.2], [33.7, 14.2], [38.9, 14.8], [46, 15.1]], 1.6, 0.8, S], [[[22.5, 9.2], [28.2, 10], [33.7, 10.1], [38.8, 10.4], [46, 11.2]], 1.0, 0.75, S], [[[18.2, 7.4], [22.5, 7.7], [28.2, 7.3], [32.3, 6.4]], 1.0, 0.7, S],
  [[[-12.1, 23.8], [-10.4, 21.8], [-8.4, 19.9], [-4.4, 18.8]], 0.9, 0.7, S], [[[-4, 25.2], [-1.2, 24], [2.5, 21.2]], 1.0, 0.6, S], [[[12.1, 18.7], [15.8, 20.1], [18.1, 21.8]], 0.9, 0.6, S], [[[9.4, 30], [5.8, 27.8], [3.9, 25.4], [4.4, 23.3], [6.2, 21.3]], 1.5, 0.62, S], [[[14.6, 29.6], [11.4, 27.3], [9.4, 25.4], [7.4, 23.2]], 1.4, 0.45, S], [[[-20.4, 24.4], [-16.7, 23.9], [-12.4, 22.9], [-8.2, 21.9], [-3.9, 21.2]], 0.5, 0.95, S], [[[-16.6, 21.9], [-10.7, 20.5], [-4.8, 19.3], [2, 18]], 0.8, 0.8, S], [[[-1.4, 22.6], [1.9, 23.1], [5.1, 22.3], [9.7, 22.2], [14.1, 22.6], [22, 21.7]], 1.0, 0.75, S], [[[17.9, 14.9], [19.7, 13.1], [22.1, 11.6]], 0.7, 0.6, S], [[[-34.7, 21.1], [-31.1, 22.2]], 0.4, 0.6, S],
], lan: [
  [[[-10.7, 25.9], [-8.2, 26.4], [-5.6, 25.5], [-2.1, 25.9], [3, 26.7]], 0.8, 1, C1], [[[-8.9, 23.8], [-3, 24.5], [4.7, 25.2], [11.5, 25.9], [21, 27.3], [30, 28.4]], 1.0, 0.8, C1], [[[-5.4, 19.4], [1.4, 20.7], [8.1, 23.2], [16.3, 23.7], [23.8, 24.1], [32.5, 24.7]], 1.5, 0.6, C1], [[[8.1, 17.1], [19.2, 17.2], [32.1, 16.6]], 1.3, 0.5, C1], [[[13, 13.8], [23.5, 14.2], [31.9, 13.6]], 1.1, 0.5, C2],
  [[[-24.7, 10.3], [-22.7, 12.4], [-18.3, 14.3], [-12.8, 15.9], [-9.5, 16.1], [-6.5, 13.8], [-4.4, 11.9]], 1.1, 0.9, C2], [[[-20, 11.4], [-16, 12.6], [-11, 13], [-8, 12]], 0.9, 0.8, C3], [[[-32, 9.9], [-27.4, 9.6], [-21.8, 9.6]], 0.5, 0.7, C3], [[[-23.1, 6.6], [-18, 7.7], [-14.1, 7.5]], 0.6, 0.9, '#fff0a8'], [[[-24, 2.6], [-18, 3.1], [-13, 3.2], [-7, 2.4]], 1.2, 1, '#fff2a0'], [[[-22, 1.2], [-14, 1.5], [-6, 1.1]], 0.9, 1, '#ffe27c'], [[[-34, 4.4], [-26, 4.8], [-16, 5.3], [-6, 4.8]], 0.8, 0.8, '#ffb766'],
] };
const sm = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
/** the table as a sheet: between its points the colours go over into each other along tattered edges, drawn out the way the high wind ran (up to the north), finer threads in what is bright */
const spread = ({ az, el, rows }, lean, seed) => (sheet_, W, H, S) => {
  const w = 800, h = 200, small = document.createElement('canvas'); small.width = w; small.height = h; const g = small.getContext('2d');   // (worked out small, laid on the sheet large)
  const nx = Math.round((az[1] - az[0]) / az[2]) + 1, ny = el.length, T = rows.map(r => Array.from({ length: nx }, (_, i) => [0, 2, 4].map(k => parseInt(r.slice(6 * i + k, 6 * i + k + 2), 16)))), im = g.createImageData(w, h), d = im.data, c0 = Math.cos(lean), s0 = Math.sin(lean);
  const at = (a, e) => { const u = Math.max(0, Math.min(nx - 1.001, (a - az[0]) / az[2])); let j = 0; while (j < ny - 2 && el[j + 1] < e) j++; const v = Math.max(0, Math.min(1, (e - el[j]) / (el[j + 1] - el[j]))), i = Math.floor(u), f = u - i, p = f * f * (3 - 2 * f), q = v * v * (3 - 2 * v); return [0, 1, 2].map(k => (T[j][i][k] * (1 - p) + T[j][i + 1][k] * p) * (1 - q) + (T[j + 1][i][k] * (1 - p) + T[j + 1][i + 1][k] * p) * q); };
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const a = S.x0 + (S.x1 - S.x0) * (x + 0.5) / w, e = S.y0 + (S.y1 - S.y0) * (1 - (y + 0.5) / h), A = a + S.about, u = a * c0 + e * s0, v = e * c0 - a * s0;
    const b1 = fbm(u * 0.11 + seed, v * 0.30 + 3, 3) - 0.5, b2 = fbm(u * 0.42 + 9, v * 1.5 + seed, 4) - 0.5, b3 = fbm(u * 0.35 + 31, v * 1.1 + 17, 4) - 0.5, C = at(A + 6 * b1 + 3.4 * b2, e + 2.0 * (fbm(u * 0.13 + 50, v * 0.28 + 5, 3) - 0.5) + 1.7 * b3), thread = fbm(u * 0.55 + 4 * b1 + 70, v * 4.6 + 5 * b2 + seed, 4) - 0.5;
    const white = sm(40, 5, Math.max(...C) - Math.min(...C)) * sm(150, 215, C[1]), k = 1 + thread * (0.05 + 0.10 * white), i = (y * w + x) * 4; for (let q = 0; q < 3; q++) d[i + q] = Math.min(255, C[q] * k); d[i + 3] = 255 * sm(S.x0, S.x0 + 12, a) * sm(S.x1, S.x1 - 24, a) * sm(S.y1, S.y1 - 9, e) * sm(S.y0 - 0.1, S.y0 + 0.5, e); }
  g.putImageData(im, 0, 0); sheet_.imageSmoothingQuality = 'high'; const own = document.createElement('canvas'); own.width = W; own.height = H; own.getContext('2d').drawImage(sheet_.canvas, 0, 0); sheet_.clearRect(0, 0, W, H); for (const [r, a] of [[16, 0.55], [6, 0.35], [2, 0.16]]) { sheet_.filter = `blur(${r}px)`; sheet_.globalAlpha = a; sheet_.drawImage(own, 0, 0); } sheet_.filter = 'none'; sheet_.globalAlpha = 1;   // (soft as cloud: the hairs only just there)
  sheet_.globalCompositeOperation = 'destination-over'; sheet_.drawImage(small, 0, 0, W, H); sheet_.globalCompositeOperation = 'source-over'; };
const sheet = (id, lean, seed) => { const t = CLOUDS[id], plain = o => { o.mesh.traverse(q => { if (q.material) q.material.toneMapped = false; }); return o; }, about = (t.az[0] + t.az[1]) / 2, half = (t.az[1] - t.az[0]) / 2 + 4; return plain(wisps({ strokes: STROKES[id], haze: [], span: { x0: -half, x1: half, y0: -0.4, y1: 33, about }, sun: { [id]: SUN[id] }, about, show: {}, paint: spread(t, lean, seed) })); };
export const clouds = () => [sheet('cho', 0.42, 11), sheet('lan', 0.30, 27)];
