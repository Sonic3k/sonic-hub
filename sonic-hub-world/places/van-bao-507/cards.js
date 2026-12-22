/* What this place says: the cards behind the bright dots, the word that goes with a year, and the list of what is
   real and what is guessed. Everything said here is either read off the archive (and says where), or marked as a guess. */
import { YEARS, WALL, SET, AFTER, atOf, PIANO_FROM } from './era.js';
import { pcAt, phoneAt } from '../../engine/hub.js';

/** the gallery before the gate, in the world of the estate, at the same moment (a page of its own: places/ha-noi) */
export const OUT = ({ year, hour }) => `ha-noi?at=${year}-06-09T${{ sang: '07:45', chieu: '18:05', toi: '21:00' }[hour] || '18:05'}&to=van-bao-507&spot=cua-507`;

/** the set of rooms a year is shown in, as a number: what stands about in them is of that time */
const of = year => +SET[year], many = new Set(Object.values(SET)).size > 1;

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Căn nhà dựng theo hai đoạn phim anh quay chiều 9/6/2013 (MVI_3109 trong nhà, MVI_3110 ngoài hành lang) và ảnh chụp ở nhà từ 2008 tới 2014. Chỗ đứng của máy quay trong từng khung hình được tính cùng lúc với kích thước các phòng, rồi cảnh dựng được đặt cạnh chính khung hình đó để so.'],
    ...(!many ? [['p', 'Đồ đạc bày theo tháng 6/2013 cho mọi năm; kéo thanh năm thì đổi máy tính, điện thoại và tháp Lotte.']] : [['p', 'Đồ đạc bày theo từng thời, kéo thanh năm để đổi:'],
    ['ul', [
      '2005–2008: theo phóng sự truyền hình về onthi.com, quay ở nhà ngày 23/4/2008. Ba năm đầu không có ảnh trong nhà nên bày như 2008. Máy Fujitsu theo ảnh chụp tháng 1/2011.',
      '2009: theo ảnh Tết (27/1) và ảnh ngày 20/9.',
      '2010–2012: theo ảnh 22/9/2012.',
      '2013: theo hai đoạn phim 9/6 và ảnh 25/5.',
    ]],
    ['p', 'Món nào ảnh của thời ấy không chụp tới thì để như năm 2013.']]),
    ['p', 'Tường, gạch, cửa, vải, mặt đồ gỗ phần lớn cắt từ chính các khung hình và ảnh ấy. Ánh sáng tính theo đường đi thật của nắng 9/6 ở Hà Nội, phản từ tường này sang tường kia, nên góc nào tối trong phim thì ở đây cũng tối.'],
    ['p', 'Đã sửa so với bản cũ:'],
    ['ul', [
      'Dãy phòng phía nam (phòng lớn, bếp) sâu 3,1 m, không phải 4,4 m.',
      'Nhà quay chếch 28° so với hướng bắc: đo theo bốn ô nắng cửa ban công in lên tường tivi lúc 18:05, khớp với hình dãy nhà trên bản đồ.',
      'Dãy nhà là khu tập thể 32 Vạn Bảo; bản cũ đặt nhầm sang nhà khác.',
      'Cảnh ngoài cửa sổ là đúng những căn nhà quanh đó, dựng một lần theo năm 2013 (riêng tháp Lotte cao dần theo năm). Đi qua cửa 507 là ra hành lang, xuống được sân và phố.',
    ]],
    ['p', 'Những chỗ còn đoán:'],
    ['ul', [
      'Chỗ phim không quay tới: gầm bàn, trong tủ, sau cánh cửa, góc trong cùng của nhà tắm.',
      'Kích thước còn lệch vài phân; riêng nhà tắm và chỗ giặt có thể lệch tới 10–15 cm.',
      'Cửa phòng lớn trong phim đang khép; ở đây để mở cho đi lại được.',
      'Đèn buổi tối và nắng buổi sáng: không có ảnh chụp đúng giờ đó, tính ra từ chỗ đặt đèn và hướng nắng.',
      ...(many ? ['Năm đổi tivi sang màn phẳng (ở đây: 2010), năm đổi tủ lạnh (ở đây: 2013), năm tượng Di Lặc chuyển từ bàn góc sang kệ tivi (ở đây: 2013).',
        'Chiếc máy Win XP năm 2005 không có ảnh nào: vẽ theo kiểu máy văn phòng thời đó. Từ 2006 nó để đâu cũng không rõ.'] : []),
      'Màn hình máy tính, tivi, điện thoại là hình vẽ phỏng theo; riêng 2011–2012 là đúng tấm ảnh xe buýt 27 đặt làm hình nền.',
    ]],
    ['p', 'Ngày tháng của máy tính và điện thoại lấy từ mục Máy tính của Sonic Hub.', 'dim'],
  ],
};

/** the line shown when the year changes */
export const sayYear = year => { const Y = YEARS[year]; return `${Y.pc.name}, ${Y.pc.os}${Y.phone ? ' · Nokia' : ''} · phòng bày theo ${AFTER[SET[year]]}`; };

/** what opens when a bright dot is touched: { title, body } — body is a list of ['p', text, class?], ['ul', [items]], ['a', text, address, 'here'?] */
export function card(id, { year, hour, extra }) {
  const Y = YEARS[year], at = atOf(year, hour), when = `${hour === 'toi' ? '21:00' : '18:05'} ngày 15/6/${year}`;
  switch (id) {
    case 'pc': {
      const b = [['p', `${Y.pc.name} — ${Y.pc.model}.`], ['p', `${Y.pc.os} · ${Y.pc.web} · ${Y.pc.ym}`], ['p', `Dùng: ${Y.pc.used}.`, 'dim'],
        ...(!many || Y.pc.key === 'hp' ? [] : [['p', Y.pc.key === 'fmv' ? 'Vỏ máy vẽ theo ảnh chụp chiếc Fujitsu này tháng 1/2011.' : 'Không có ảnh của máy này: hình dáng ở đây là đoán.', 'dim']]),
        ['p', year >= 2011 && year <= 2012 ? `Hình nền: ${WALL[year]} — trên màn hình ở đây là đúng tấm ảnh đó.` : `Hình nền ghi trong mục Máy tính: ${WALL[year]}. Màn hình ở đây chỉ là hình vẽ phỏng theo.`, 'dim'],
        ['a', `Bật máy tính này lúc ${when}`, pcAt(at)]];
      if (Y.phone) b.push(['p', 'Trên bàn còn chiếc Nokia (Series 40), dùng từ 2006 đến giữa 2015.', 'dim'], ['a', `Bật điện thoại lúc ${when}`, phoneAt(at)]);
      else b.push(['p', 'Năm 2005 chưa có điện thoại riêng.', 'dim']);
      return { title: 'Góc máy tính', body: b };
    }
    case 'tv': return { title: 'Tivi', body: [['p', extra ? 'Đang bật.' : 'Đang tắt.'], ['p', of(year) <= 2009 ? 'Tivi đèn hình vỏ bạc, thấy trong phóng sự quay ở nhà ngày 23/4/2008. Năm đổi sang màn hình phẳng là đoán (ở đây: 2010).' : 'Màn hình phẳng, như trong ảnh 22/9/2012 và phim 9/6/2013.', 'dim']] };
    case 'piano': return of(year) >= PIANO_FROM
      ? { title: 'Đàn piano', body: [['p', 'Đàn đứng Yamaha màu đen, phủ khăn gấm màu kem, kê sát tường phía bắc của phòng lớn.'], ...(of(year) === 2009 ? [['p', 'Năm ấy cạnh cửa sổ còn cây đàn điện trên chân gỗ gập.']] : []), ['p', 'Mỗi lần chạm là một hợp âm. Đàn có trong ảnh từ 20/9/2009; năm đàn về là đoán theo ảnh đó.', 'dim']] }
      : { title: 'Bàn học', body: [['p', 'Trước khi có đàn piano, góc này là bàn học gỗ màu mật ong cạnh cửa sổ, có đèn bàn xám và ba chiếc ghế.'], ['p', 'Phóng sự truyền hình về onthi.com quay ngay tại bàn này ngày 23/4/2008.', 'dim']] };
    case 'fish': return { title: 'Bể cá', body: [['p', 'Bể treo khung gỗ gụ như khung tranh, trên mảng tường ốp đá chồng, sát cửa ban công. Trong ảnh Tết 2009 bể còn trồng cây thuỷ sinh, cạnh cành đào.'], ['p', 'Phim MVI_3109 phút 3:23; ảnh 27/1/2009.', 'dim']] };
    case 'dilac': return { title: 'Tượng Di Lặc', body: [['p', of(year) >= 2013 ? 'Tượng gỗ nâng thỏi vàng qua đầu, đứng cạnh tivi.' : 'Tượng gỗ nâng thỏi vàng qua đầu, đứng trên bàn kính ở góc nhà gần cửa ra vào, cạnh lọ hoa và điện thoại.'], ['p', 'Ở bàn góc theo ảnh Tết 2009, ở kệ tivi theo phim 9/6/2013. Ảnh 22/9/2012 chụp kệ tivi chưa có tượng.', 'dim']] };
    case 'fridge': return { title: 'Tủ lạnh', body: [['p', of(year) >= 2013 ? 'Tủ to màu xám, kê sát tường phía tây của bếp.' : 'Tủ hai cánh màu bạc ở ngay đầu bếp, cánh trên dán nam châm, trên nóc để đồ.'], ['p', of(year) >= 2013 ? 'Theo phim 9/6/2013. Trước đó là chiếc màu bạc ở đầu bếp, còn thấy trong ảnh 22/9/2012.' : 'Theo ảnh 22/9/2012. Tới phim 9/6/2013 đã là chiếc khác, to hơn, kê ở phía đối diện.', 'dim']] };
    case 'door507': return { title: 'Cửa căn 507', body: [['p', 'Cửa gỗ hai cánh, ngoài là cửa sắt kéo song mảnh gắn biển số xanh 507, trên có gương bát quái.'], ['a', 'Ra hành lang tầng 5', OUT({ year, hour }), 'here'], ['p', 'Đi thẳng tới cửa cũng ra được. Ngoài đó là khu tập thể 32 Vạn Bảo: hành lang, cầu thang, sân, ngõ và phố.', 'dim']] };
    case 'globe': return { title: 'Quả địa cầu', body: [['p', 'Đặt trên nóc dãy tủ ngăn đôi phòng lớn, nên đứng bên nào cũng thấy.']] };
    case 'books': return { title: 'Giá sách', body: [['p', 'Giá sách kín tường, từ cửa phòng tới cây đàn.']] };
    case 'window': return { title: 'Cửa sổ phòng lớn', body: [['p', 'Dãy tủ đứng chia đôi ô cửa sổ phía nam: bên góc máy tính thấy hai cánh, bên kia thấy hai cánh nữa.'], ['p', 'Nhìn ra là mấy căn biệt thự mái ngói đỏ phía nam, tháp Lotte phía tây nam từ 2011.', 'dim']] };
    case 'phone': return { title: 'Điện thoại bàn', body: [['p', 'Máy bàn màu kem trên tủ đầu giường.']] };
    case 'altar': return { title: 'Bàn thờ', body: [['p', 'Tấm giá ở góc tường, trên tủ kính, có lọ hoa khô.'], ['p', 'Theo ảnh 22/9/2012 và phim 2013.', 'dim']] };
    case 'wash': return { title: 'Lô gia', body: [['p', 'Quần áo phơi trên dây, cây cảnh đặt dọc lan can; đứng đây thấy mái ngói vảy đỏ của nhà hàng xóm phía nam.'], ['p', 'Phim MVI_3109 phút 2:35–3:00.', 'dim']] };
    case 'street': return { title: 'Phố Vạn Bảo', body: [['p', 'Dãy nhà ống đối diện, từ số 37 tới số 49. Mặt nhà 41 tới 49 nắn thẳng từ mấy tấm ảnh anh chụp qua chính khung sắt này hôm mưa 13/7/2010, số 37 và 39 từ phim 9/6/2013.'], ['p', 'IMG_3831–3834; MVI_3109 phút 4:22–4:34.', 'dim']] };
    default: return null;
  }
}
