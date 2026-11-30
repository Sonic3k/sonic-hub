/* The Vạn Bảo quarter as a place of scenes (engine/cells/app.js): the flat (places/van-bao-507, as it is), the stairs of
   block K4 (stair.js), and the streets (the city's squares, data/city.py → world/, with the block, k4.js, and what the
   two schools add, schools.js). One goes from one to the next by walking through a door — the flat's stair head, the
   foot of the stairs — or by the list ("Đi tới"); a scene is built when it is wanted and let go when the walker is not
   next door to it any more. */
import flat from '../van-bao-507/place.js';
import meta from './meta.js';
import { TURN, GROUND, toWorld, fromWorld } from '../van-bao-507/frame.js';
import { buildK4, k4Floor, ST, FL } from './k4.js';
import { buildStairs, stairFloor } from './stair.js';
import { buildSchools } from './schools.js';
import { streetLight, stairLight } from './sky.js';

const TURN_RAD = TURN * Math.PI / 180;
const FLAT_FRAME = { turn: TURN_RAD, y: GROUND, toWorld };
const WORLD_FRAME = { turn: 0, y: 0, toWorld: (x, z) => [x, z] };
/** is a heading within tol of another (degrees; the walker's heading is a bearing: 0 faces −z, 90 faces +x) */
const facing = (h, to, tol) => Math.abs(((h - to) % 360 + 540) % 360 - 180) < tol;
/** a pose in the block's frame (feet over the ground at y) as a pose in the world */
const worldPose = (x, y, z, h, p) => { const [wx, wz] = toWorld(x, z); return [wx, y, wz, ((h + TURN) % 360 + 360) % 360, p]; };
const clampYear = y => Math.max(2005, Math.min(2012, y));

/* the flat's light, with the haze of the city outside its windows */
const HAZE = { sang: ['#c8cfd6', 80, 520], chieu: ['#dcc3a8', 80, 520], toi: ['#141826', 50, 320] };
const flatLight = { ...flat.light, hours: Object.fromEntries(Object.entries(flat.light.hours).map(([k, h]) => [k, { ...h, fog: HAZE[k] }])) };

/* the poses the doors take the walker to */
const AT_STAIR_HEAD = [-1.0, 1.52, -10.2, 210, -14];                   // stairs scene, fifth-floor landing, looking at the first flight down
const AT_FLAT_GALLERY = [0.95, 1.52, -3.4, 180, -4];                    // flat scene, the gallery, looking at 507's door
const AT_STAIR_FOOT = [-2.27, GROUND + 1.52, -5.3, 0, -2];              // stairs scene, the passage at the bottom, looking in
const AT_STREET = () => worldPose(-2.2, 1.52, -3.0, 180, -4);           // the street, outside the stairs' mouth, looking out along the block

/* the cards of the street's bright dots */
const CARDS = {
  k4: () => ({ title: 'Khu K4, 32 Vạn Bảo', body: [
    ['p', 'Dãy nhà 5 tầng, hành lang chung phía bắc-đông bắc nhìn xuống ngõ 34; căn 507 ở đầu hồi tây-tây bắc của tầng 5.'],
    ['ul', ['Khối nhà: theo đường viền trên bản đồ (11,4 × 72,1 m), khớp với bản vẽ căn hộ tới 0,3 m.', 'Hành lang, lan can nan bê tông, tường vàng chân tường màu đất, cửa chớp đỏ, cầu thang hai vế có dải dắt xe ở giữa: theo clip đi xuống cầu thang năm 2013.', 'Đoán: mặt phía phố (cửa sổ, lồng sắt), đầu hồi phía đông, bể nước trên mái, các cầu thang khác dọc dãy (chưa vẽ).']],
  ] }),
  nbn: () => ({ title: 'Trường tiểu học Nguyễn Bá Ngọc', body: [
    ['p', '18 ngõ 294 Đội Cấn, cạnh đình Kim Mã Thượng.'],
    ['ul', ['Cổng hai cột vàng, biển xanh tên trường ở cuối ngõ: theo ảnh anh chụp năm 2014 (IMG_4963–4970). Hai cột trắng ở đầu ngõ phía Đội Cấn: IMG_4959–4960.', 'Nhà trường: theo đường viền mái trên ảnh vệ tinh (Microsoft vẽ máy) và bản đồ. Cây trong sân: đúng chỗ và độ to của từng tán trên ảnh vệ tinh 13/6/2013; loài (phượng, bằng lăng) là theo thói quen trồng ở trường học Hà Nội, không biết chắc.', 'Đoán: số tầng, cột cờ, tường rào.']],
  ] }),
  tn: () => ({ title: 'Trường THCS Thống Nhất', body: [
    ['p', '42 ngõ 210 Đội Cấn (trên bản đồ năm 2026 ghi là phân hiệu 2 của THCS Ngọc Hà).'],
    ['ul', ['Ba dãy nhà trường và khu đất: theo bản đồ và đường viền mái trên ảnh vệ tinh. Cây trong sân: chỗ và độ to theo ảnh 13/6/2013.', 'Đoán: vị trí cổng trên ngõ, màu cổng và biển, loài cây (phượng, bằng lăng), cột cờ, tường rào. Chưa có ảnh nào của anh ở đây.']],
  ] }),
};

const notes = { title: 'Chỗ nào là đoán', body: [
  ['p', 'Theo dấu vết thật:'],
  ['ul', [
    'Đường, ngõ, nhà có trên bản đồ OpenStreetMap (bản đồ của năm 2026); nhà xây sau 2012 bị bỏ đi.',
    'Hướng của khu K4 và căn 507: đường viền khối nhà trên bản đồ + hai video năm 2013. Nắng từng giờ tính theo vị trí Mặt Trời ngày 15/6 ở Hà Nội.',
    'Cầu thang, hành lang: clip đi từ tầng 5 xuống đất năm 2013.',
    'Ảnh vệ tinh cũ nhất có được là ngày 20/8/2002 (Esri Wayback, 1 m một điểm ảnh), rồi 13/6/2013 (0,5 m): đủ để biết khối nhà, mép đường, dải phân cách, từng tán cây; chưa đủ để thấy cửa sổ.',
    'Nhà: đường viền mái do Microsoft cho máy vẽ từ ảnh chụp từ trên cao (Global ML Building Footprints, © Microsoft, ODbL), chỗ bản đồ chưa vẽ; mái chìa ra ngõ được cắt về mép ngõ.',
    'Cây: mỗi cây là một tán đếm được trên ảnh 13/6/2013 (khoảng 11.000 tán), đúng chỗ và độ to. Loài theo phố có nguồn: Kim Mã xà cừ giữa dải phân cách, bằng lăng hai bên (Tiền Phong; Hanoi Times); Đội Cấn xà cừ (VnExpress). Liễu Giai bằng lăng là suy từ Văn Cao liền trục (VnExpress chụp Văn Cao tím hoa), chưa có nguồn riêng. Tháng 6 bằng lăng đang nở.',
    'Đường như trước 2013, đo trên hai ảnh vệ tinh: Liễu Giai dải phân cách 11,5 m, mỗi bên 14,5 m (năm 2021 mới xén còn 4 m; VietnamNet); chưa có cầu vượt Kim Mã – Nguyễn Chí Thanh (khởi công 6/2/2013, thông xe 10/2013); Kim Mã đoạn Liễu Giai – Vạn Bảo là một lòng đường hai chiều 19 m, phía bắc là một dải cây lớn (nay là công trường metro và đường Đào Tấn nối dài); Đào Tấn đoạn đó là ngõ 9 m.',
    'Cổng trường Nguyễn Bá Ngọc và ngõ dẫn vào: ảnh năm 2014 của anh.',
  ]],
  ['p', 'Đoán:'],
  ['ul', [
    'Nhà: chỗ đứng theo ảnh, nhưng số tầng, mặt tiền, biển hiệu là bốc thăm theo kiểu nhà phố Hà Nội (khoảng 11.000 căn); đường viền là của mái những năm gần đây, nhà nào xây lại sau 2012 thì chưa biết.',
    'Dãy biệt thự mái ngói đỏ bên kia ngõ 34: theo clip năm 2013 nhìn từ hành lang, nhưng từng căn là dựng thêm.',
    'Nhà không ghi năm xây trên bản đồ được coi là đã có từ trước 2000.',
    'Lotte Center: chỉ ghi được mốc, không có ảnh từng năm — khởi công 10/2009; 2010–2011 còn là hố móng với cần cẩu; đầu tháng 6/2012 lên tầng 19 (VIR 13/6/2012); 9/2012 tầng 30; cất nóc 7/2013; khai trương 2/9/2014. Khối đang xây vẽ theo các mốc đó, hình dạng giàn giáo là phỏng.',
    'Trước 2005 căn hộ hiện như năm 2005. Căn nhà trước đợt sửa hè 2004 (có vài ảnh scan 1990–1996) chưa dựng.',
    'Cầu thang: trong clip có chỗ gợi ý đầu cầu thang ở sát cửa 507 hơn; căn hộ đang vẽ nó cách cửa khoảng 8 m, và cảnh cầu thang giữ đúng chỗ đó để hai cảnh khớp nhau.',
  ]],
] };

export default {
  meta,
  world: { data: '../world/ba-dinh/' },
  start: { cell: 'nha', view: 'phong-khach' },
  far: 900,
  notes,
  sayYear(y, cell) {
    if (cell === 'nha') return y < 2005 ? (y < 2004 ? 'trước hè 2004 nhà chưa sửa (chưa dựng): đang hiện như năm 2005' : 'căn hộ như năm 2005') : flat.sayYear ? flat.sayYear(y) : '';
    const school = y <= 2001 ? 'những năm học tiểu học Nguyễn Bá Ngọc (khoảng 1996–2001)' : y <= 2005 ? 'những năm học cấp 2 Thống Nhất (khoảng 2001–2005)' : '';
    const lotte = y >= 2012 ? 'Lotte Center đang lên: tầng 19 vào tháng 6/2012' : y >= 2010 ? 'Lotte Center: hố móng và cần cẩu (khởi công 10/2009)' : '';
    const sat = y < 2002 ? 'trước ảnh vệ tinh cũ nhất (8/2002): phố theo bản đồ, là đoán' : '';
    return [school, lotte, sat].filter(Boolean).join(' · ');
  },
  cells: {
    nha: {
      name: 'Căn 507',
      frame: FLAT_FRAME, keep: 1,
      light: flatLight,
      views: flat.views,
      bounds: flat.bounds, floor: flat.floor, speed: flat.speed, tapRange: flat.tapRange, tour: flat.tour,
      card: (id, s) => flat.card(id, { ...s, year: clampYear(s.year) }),
      build(w) {
        const live = flat.build({ scene: w.scene, shared: w.shared, ctx: w.ctx, renderer: w.renderer, outside: false });
        const setYear = live.setYear;
        return { ...live, setYear: y => setYear(clampYear(y)) };
      },
      portals: [{ to: 'cau-thang', test: (p, feet, h) => p.x < 0.34 && p.z > -11.3 && p.z < -8.7 && facing(h, 270, 80), pose: AT_STAIR_HEAD }],
      neighbours: ['cau-thang'],
    },
    'cau-thang': {
      name: 'Cầu thang K4',
      frame: FLAT_FRAME, keep: 1,
      light: stairLight(),
      views: {
        'tang-5': { name: 'Cầu thang · tầng 5', pose: AT_STAIR_HEAD },
        'tang-3': { name: 'Cầu thang · tầng 3', pose: [-1.0, FL(3) + GROUND + 1.52, -10.2, 210, -14] },
        'chan': { name: 'Cầu thang · chân cầu thang', pose: AT_STAIR_FOOT },
      },
      bounds: { x0: -5, x1: 2, z0: -22, z1: 0 },
      floor: stairFloor,
      build: buildStairs,
      portals: [
        { to: 'nha', test: (p, feet) => feet > -0.5 && p.z > -3.0 && p.x > -0.1, pose: AT_FLAT_GALLERY },
        { to: 'pho', test: (p, feet) => feet < GROUND + 0.3 && p.z > ST.zS + 0.45, pose: AT_STREET,
          near: (p, feet) => feet < GROUND + 4, prefetch: w => w.city.setKeep(2) },
      ],
      neighbours: ['nha', 'pho'],
    },
    pho: {
      name: 'Phố',
      frame: WORLD_FRAME, keep: 2, bike: true,
      light: streetLight(),
      views(w) {
        const P = w.index.points, at = ([x, z, b], name) => ({ name, pose: [x, 1.52, z, b, -3] });
        return {
          san: { name: 'Sân dưới · chân cầu thang K4', pose: AT_STREET() },
          ngo34: at(P.ngo34, 'Ngõ 34 Vạn Bảo, dưới hành lang'),
          vanbao: at(P.vanbao, 'Phố Vạn Bảo'),
          kimma: at(P.kimma, 'Phố Kim Mã'),
          lieugiai: at(P.lieugiai, 'Phố Liễu Giai'),
          doican: at(P.doican, 'Phố Đội Cấn'),
          'nbn-ngo': { name: 'Ngõ 294 Đội Cấn, đầu ngõ', pose: [-311.4, 1.52, -409.5, 186.6, -2] },
          nbn: { name: 'Trường tiểu học Nguyễn Bá Ngọc', pose: [-324.5, 1.52, -362.2, 270, 2] },
          tn: { name: 'Trường THCS Thống Nhất', pose: [498.6, 1.52, 8.0, 350, 0] },
        };
      },
      build(w) {
        const k4 = buildK4(); k4.rotation.y = -TURN_RAD; k4.updateMatrixWorld(true); w.scene.add(k4);
        const sc = buildSchools(w.sites); w.scene.add(sc.group); w.schools = sc;
        const [kx, kz] = toWorld(-2.27, -4.0);
        w.ctx.hot.push({ id: 'k4', pos: [kx, 2.4, kz], r: 0.7, far: 30 });
        for (const key of ['nbn', 'tn']) { const g = w.sites[key] && w.sites[key].gate; if (g) w.ctx.hot.push({ id: key, pos: [g.at[0] + g.face[0] * 1.2, 2.2, g.at[1] + g.face[1] * 1.2], r: 0.7, far: 30 }); }
        return {};
      },
      card: id => (CARDS[id] ? CARDS[id]() : null),
      floor(x, z, y, w) {
        const [mx, mz] = fromWorld(x, z);
        const k = k4Floor(mx, mz); if (k !== null) return k;
        if (w.schools) { const s = w.schools.floor(x, z); if (s !== null) return s; }
        return w.city.floor(x, z);
      },
      portals: [{
        to: 'cau-thang', pose: AT_STAIR_FOOT,
        test: (p, feet, h) => { const [mx, mz] = fromWorld(p.x, p.z); return feet < 0.4 && mx > ST.xo + 0.1 && mx < ST.xa - 0.1 && mz > ST.zS + 0.2 && mz < ST.zS + 0.75 && facing(h - TURN, 0, 70); },
      }],
      neighbours: ['cau-thang'],
    },
  },
};
