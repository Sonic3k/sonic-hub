/* The quarter round the Vạn Bảo flat, as a place of scenes (engine/cells): the flat, the stairs of its block, and the
   streets out to his two schools. Data only. */
import flat from '../van-bao-507/meta.js';

export default {
  id: 'ba-dinh',
  engine: 'cells',
  title: 'Vạn Bảo – Ba Đình',
  sub: 'K4 · cầu thang · phố · trường',
  kind: 'Khu phố',
  where: 'Vạn Bảo, Kim Mã, Liễu Giai, Đội Cấn — Ba Đình, Hà Nội',
  /* the years: from his first year at primary school (about 1996, counted back from the albums of grades 8 and 9,
     2003–04 and 2004–05) to the last of the flat's; before 2005 the flat shows 2005 */
  years: { from: 1996, to: 2012, start: 2007 },
  hours: flat.hours, hour: flat.hour,
  intro: 'Từ căn 507 xuống cầu thang khu K4, ra ngõ 34, phố Vạn Bảo, Kim Mã, Liễu Giai, Đội Cấn, tới trường tiểu học Nguyễn Bá Ngọc và trường cấp 2 Thống Nhất. Mỗi cảnh chỉ dựng khi tới cửa của nó. Phố lấy từ bản đồ OpenStreetMap; nhà không có trên bản đồ là nhà dựng thêm cho đủ dãy phố.',
  blurb: 'Khu phố quanh nhà Vạn Bảo: căn hộ, cầu thang khu tập thể K4, ngõ, các phố lớn và hai trường. Đi bộ hoặc đạp xe; mỗi cảnh chỉ tải khi tới gần.',
  aria: 'Khu phố Vạn Bảo dựng 3D: căn hộ, cầu thang, phố và trường.',
};
