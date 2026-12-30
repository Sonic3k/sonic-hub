/* The landmarks along Phan Đình Phùng, Quán Thánh and Hoàng Diệu: the citadel's north gate, the church of Cửa Bắc, the water tower
   at Hàng Đậu, the front of the Quán Thánh temple, the monument in Bắc Sơn, and the National Assembly behind the dig, with the hall
   that stood there before it; Nhà thờ Lớn by the lake of Hoàn Kiếm; and at the head of Vạn Bảo the English school on one corner, the embassy nobody moved into on the other. Shapes and light come from data/city/moc (moc.py says how each was read off its photographs, and from
   which day a thing is known); here each gets its ground, its place, and what of it stood when.

   Outlines: OpenStreetMap, the ways named below, in the region's metres. */
const place = (x, z, deg) => ({ at: [x, -13.4, z], turn: deg * Math.PI / 180 });
const site = (id, name, at, reach, ring, glow, stand, more) => ({ id, name, at, reach, ring: ring.flat(), glow, stand, waited: 160, ...more });
/** a corner of a place's own plan → the region's */
const lay = ({ at, turn }, pts) => pts.map(([u, v]) => [at[0] + u * Math.cos(turn) + v * Math.sin(turn), at[2] - u * Math.sin(turn) + v * Math.cos(turn)]);
const BS = place(1912.3, -1178.8, 106.7), QH = place(1745.6, -1230.9, 106.1), NL = place(3240.9, -961.9, 148), AN = place(134.03, 358.94, 35.58), SQ = place(207.4, 313.99, 35.54);
const round = (x, z, r, n = 16) => Array.from({ length: n }, (_, k) => [x + r * Math.cos(k / n * 2 * Math.PI), z + r * Math.sin(k / n * 2 * Math.PI)]);

/* The English school (nhà 2C). Its axes: x to the east along the street, z out to it (data/city/moc/moc.py: km_nha). What stands on its ground: the houses, the shed; its fence, a line one does not go through, with the way in left open */
const AN_HOUSES = [[[-14.4, -13.2], [-14.4, 3.6], [-13.7, 6.6], [-11.7, 8.8], [-3.2, 8.8], [-1.8, 6.9], [-1.5, 4.3], [-1.5, 0.3], [9.5, 0.3], [11.3, -1.9], [11.7, -8.5], [10.4, -12.4]], [[14.8, -14.2], [16.5, -11.3], [23.5, -11.3], [26.6, -13.9], [27.6, -18], [27.6, -36.6], [14.8, -36.6]], [[2.4, -21.3], [14.9, -21.3], [14.9, -29.2], [2.4, -29.2]], [[11.8, -8.4], [14.9, -8.4], [14.9, -14], [11.8, -14]]];
const AN_FENCE = [[[23.1, 17], [27.6, 17.4], [32.2, 16.8], [35.1, 13.2], [38, 9.6], [38.8, 5], [39.3, 0.4], [39.6, -4.2], [39.9, -8.8], [40.2, -13.4], [40.6, -18.4]], [[18.2, 17.2], [13.6, 17.3], [9, 17.5], [4.4, 17.6], [-0.2, 17.6], [-4.8, 17.6], [-9.4, 17.6], [-14, 17.6]]];
/** a line made as wide as two cells of the walking net, so that none of it can be stepped through */
const wide = (P, w = 0.45) => P.slice(1).map((q, i) => { const [a, b] = P[i], dx = q[0] - a, dz = q[1] - b, l = Math.hypot(dx, dz), nx = -dz / l * w, nz = dx / l * w; return [[a + nx, b + nz], [q[0] + nx, q[1] + nz], [q[0] - nx, q[1] - nz], [a - nx, b - nz]]; });
/** motorbikes in two rows under the shed, fewer of an evening, and three cars behind the corner of the fence (30/5/2009) */
const AN_PARKED = (date, hour) => { const o = [], put = (u, v, a, r) => { const [[x, z]] = lay(AN, [[u, v]]); o.push([x, z, a * Math.PI / 180 - AN.turn, r]); }; for (const [u, a] of [[8.5, 8], [12.6, 172]]) for (let k = 0; k < 19; k++) { const d = Math.abs(Math.sin(k * 37.7 + u * 11.3)) * 1e3 % 1; if (d < (hour === 'toi' ? 0.55 : 0.86)) put(u + (d - 0.5) * 0.3, 2.3 + k * 0.72, a + (d - 0.5) * 14, d); } [[31.2, 11, 52, 0.31], [28.6, 7.4, 48, 0.62], [31.4, 3.2, 50, 0.83]].forEach(([u, v, a, r]) => put(u, v, a, 4 + r)); return o; };
/** (how high what stands there is over the street: for the light and the shade beside it) */
const high = (at, L, H) => L.map((p, i) => ({ ring: lay(at, p).flat(), h: H[i] }));
const SQ_HOUSES = [[[-19, 0], [-8, 0], [-8, -17.5], [-19, -17.5]], [[8, 0], [20, 0], [20, -3.6], [26, -3.6], [26, -17.5], [8, -17.5]], [[-8, -11.4], [8, -11.4], [8, -17.5], [-8, -17.5]]];

const AN_SOLID = high(AN, AN_HOUSES, [18.5, 17.5, 17, 17]), SQ_SOLID = high(SQ, SQ_HOUSES, [10, 10, 9]);

export default [
  // way 185531691. The pavilion on its terrace is not there on 30/3/2000 and is on 5/11/2002 (from the air)
  site('cua-bac', 'Cửa Bắc (Chính Bắc Môn)', [1897, -1735], 260, [[1902.6, -1748.2], [1908.6, -1726.9], [1892.4, -1722.1], [1886.2, -1743.3]], ['cb', { set: 'cb-lau', from: '2001-07-01' }], place(1894.6, -1744.95, 196.4)),
  // way 698018249, its tower 1286978679, the lantern 698018248
  site('nha-tho-cua-bac', 'Nhà thờ Cửa Bắc', [1804, -1795], 300, [[1778, -1794], [1785.6, -1777.4], [1788.6, -1778.7], [1793, -1768.8], [1804.6, -1774.1], [1800.2, -1783.8], [1809.1, -1787.9], [1811.5, -1782.9], [1825.9, -1789.7], [1823.4, -1795.4], [1827, -1798.4], [1828, -1805.7], [1825.5, -1811], [1820.5, -1821.8], [1814, -1827.4], [1805, -1823.5], [1797.4, -1813], [1801, -1805]], ['nt'], place(1811.4, -1799, 24.9)),
  // way 242518340. Its roof is brown until 9/2/2010, white on 19/6/2012, cream from 3/11/2013 (from the air)
  site('thap-nuoc-hang-dau', 'Tháp nước Hàng Đậu', [2510.7, -1996.7], 320, round(2510.7, -1996.7, 10.9), ['bn', { set: 'bn-nau', to: '2011-06-30' }, { set: 'bn-trang', from: '2011-07-01', to: '2013-06-30' }, { set: 'bn-kem', from: '2013-07-01' }], place(2510.7, -1996.7, 0)),
  // way 1498023654, its walls 698018287 and 698018284: a narrow strip along gate, pillars and wall, the temple's trees stay the city's
  site('den-quan-thanh', 'Đền Quán Thánh', [1318, -1738], 260, [[1303.9, -1768.8], [1309.6, -1750.6], [1303, -1747.6], [1310.2, -1731.2], [1316.4, -1733.9], [1323.4, -1718], [1330, -1720.6], [1353, -1732.2], [1385.8, -1748.4], [1384.4, -1751], [1351.6, -1734.8], [1324.8, -1721.4], [1321.6, -1741.6], [1317, -1751], [1312.6, -1749], [1306.2, -1769.6]], ['qt', 'qt-tuong'], place(1313.65, -1743.6, -66.4)),
  // its place, its steps, its beds and its wall off the pictures from the air (the block it stands on is the map's, and fits them), its face from the street; the same on every day of them
  site('dai-liet-si-bac-son', 'Đài tưởng niệm các anh hùng liệt sĩ', [1915, -1180], 320, lay(BS, [[-17.2, -19.4], [17.2, -19.4], [17.2, 30.8], [8.4, 30.8], [8.4, 46.9], [21.7, 46.9], [21.7, 48.4], [-22, 48.4], [-22, 46.9], [-6.8, 46.9], [-6.8, 30.8], [-17.2, 30.8]]), ['ls'], BS),
  // ways 695966191, 695966192, 695966197. The hall of Ba Đình, which was pulled down in 2008, stands on 24/5/2004; its ground is an open dig on 22/6/2009 and a pit on 9/2/2010; the new house was begun on 12/10/2009 and opened on 20/10/2014, and is raw up to its round roof on 3/11/2013. How far it had come in 2011 and 2012: a guess
  site('nha-quoc-hoi', 'Nhà Quốc hội', [1746, -1231], 480, lay(QH, [[-51.5, -51.5], [51.5, -51.5], [51.5, 51.5], [-51.5, 51.5]]), [{ set: 'qh-cu', to: '2007-12-31' }, { set: 'qh-xay', from: '2012-01-01', to: '2014-02-28' }, { set: 'qh', from: '2014-03-01' }], QH),
  // way 28912942 and, in the square, 30 m before the front, the garden with Our Lady (the map's green there, and a picture of 1/2017); the ring takes in the steps, their railing, the gates on either side. The boxes of flowers along the street are there in 1/2017: since when is a guess
  site('nha-tho-lon', 'Nhà thờ Lớn', [3246, -972], 380, lay(NL, [[-10.5, 2.8], [-10.2, -55.3], [-7.6, -55.4], [-7.1, -60.5], [-3, -65.7], [4.4, -65.3], [7.6, -59.9], [7.8, -54.9], [10.8, -54.8], [10.5, 2.8], [14.2, 2.8], [14.2, 14.4], [5.4, 14.4], [5.4, 30], [4.4, 34.6], [2, 37.2], [-2, 37.2], [-4.2, 34.6], [-5.2, 30], [-5.2, 14.4], [-14.2, 14.4], [-14.2, 2.8]]), ['nl', { set: 'nl-hoa', from: '2014-01-01' }], NL, { shut: [[[-10.4, 0], [10.4, 0], [10.4, 13.7], [-10.4, 13.7]], round(0, 0, 1).map(([x, z]) => [0.1 + x * 4.9, 29.8 + z * 7.4])].map(p => lay(NL, p).flat()) }),
  // the English school at the corner of Kim Mã and Vạn Bảo. White, with pink tile, on 30/5/2009 and from the air on 9/2/2010; orange and grey from the air on 19/6/2012 and from the street on 11/10/2014. In 2011 he went by the old one: made over at the turn of the year here, the day is a guess. The fence's boards change with it; by 4/2017 the pillars were painted one by one and the way in had moved (../../data/city/drawn/kim-ma.txt)
  site('anh-ngu-kim-ma', 'Trung tâm Anh ngữ', lay(AN, [[8, -8]])[0], 300, lay(AN, [[-14.6, -13.4], [-14.6, 3.6], [-13.8, 6.8], [-11.8, 9.0], [-3.1, 9.0], [-1.6, 7.0], [-1.3, 4.3], [-1.3, 0.5], [9.6, 0.5], [11.5, -1.8], [11.9, -8.2], [15.0, -8.2], [16.4, -11.1], [23.6, -11.1], [26.8, -13.8], [27.8, -17.9], [27.8, -36.8], [2.2, -36.8], [2.2, -21.1], [10.6, -21.1], [10.6, -13.4]]), [{ set: 'an-cu', to: '2011-12-31' }, { set: 'an-moi', from: '2012-01-01' }, { set: 'anr-cu', to: '2011-12-31' }, { set: 'anr-moi', from: '2012-01-01', to: '2015-12-31' }], AN,
    { shut: [...AN_HOUSES, ...AN_FENCE.flatMap(P => wide(P))].map(p => lay(AN, p).flat()), solid: () => AN_SOLID, parked: AN_PARKED }),
  // the embassy across from it: raw concrete behind a wall in every picture from the air and from the street, 2002 to 2018
  site('su-quan-bo-hoang', 'Sứ quán bỏ hoang', lay(SQ, [[2, -8]])[0], 260, lay(SQ, [[-19.2, 0.3], [-7.8, 0.3], [-7.8, -3.4], [7.8, -3.4], [7.8, 0.3], [20.2, 0.3], [20.2, -3.4], [26.2, -3.4], [26.2, -17.7], [-19.2, -17.7]]), ['dsq'], SQ, { shut: SQ_HOUSES.map(p => lay(SQ, p).flat()), solid: () => SQ_SOLID }),
];
