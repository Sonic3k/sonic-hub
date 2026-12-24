/* What this place says: the cards behind the bright dots and the list of what is real and what is guessed. Everything said here is read off the photographs (and says of when), or marked as a guess. */
import meta from './meta.js';

/** the lifts at the foot of the tower, in the world of Hà Nội, at the same moment (a page of its own: places/ha-noi) */
export const OUT = ({ phase, hour }) => `ha-noi?at=${(meta.phases.find(p => p.id === phase) || meta.phases[1]).from}T${{ sang: '07:45', chieu: '18:05', toi: '21:00' }[hour] || '18:05'}&to=nang-huong&spot=sanh-ct1`;

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Căn hộ dựng theo ảnh chụp trong nhà từ 5/2013 tới 2/2023. Vị trí máy ảnh, tường, cửa và đồ đạc được tính từ các đường thẳng và những điểm thấy trong nhiều tấm cùng lúc, cỡ thật lấy theo bản vẽ mặt bằng của chủ đầu tư; dựng xong đặt cạnh chính tấm ảnh từ cùng chỗ đứng để so.'],
    ['p', 'Sáu thời điểm, mỗi thời điểm bày theo ảnh của đúng những ngày đó:'],
    ['ul', [
      '20/8/2013: nhà trống lúc nhận.',
      '19/11/2013 tới Tết 2014: tường vừa sơn xanh, sofa mới, cây đào giăng đèn.',
      '4/7 tới 12/9/2014: đủ các phòng, ban công hoa dừa cạn.',
      '3/2015 tới 9/2016: tượng Di Lặc trên quầy bar; mâm cơm trải giữa nhà là bữa 25/9/2016.',
      '1/2017 tới 3/2019: vách tivi đóng mới, hai tấm gỗ đục hoa sen, bàn thờ mới, tranh phong cảnh.',
      '12 và 25/2/2023: lúc dọn đi.',
    ]],
    ['p', 'Những chỗ còn đoán:'],
    ['ul', [
      'Nhà vệ sinh, hốc tủ trong phòng ngủ lớn và ban công phơi: ít ảnh, bày theo kiểu nhà chung cư cùng thời.',
      'Hai phòng ngủ sau năm 2014 và trong đợt dọn đi: không có ảnh, để như lần chụp gần nhất hoặc để trống bớt.',
      'Hành lang trước cửa chính: chỉ thấy một góc trong ảnh 2/2023.',
      'Ảnh treo tường, tranh, chương trình trên tivi là hình vẽ phỏng theo, không phải tấm thật.',
      'Ánh sáng ba buổi tính theo hướng nhà, hướng nắng và chỗ đặt đèn; ảnh chụp chỉ có vài buổi trùng giờ.',
      'Cảnh ngoài cửa sổ là các phố dựng trong bản đồ Hà Nội, theo bốn mốc 2013, hè 2014, 2016 và 2019; dãy nhà sát ngõ và sân khu nhà dựng riêng. Ban đêm, đèn ở xa đặt phỏng theo ảnh ngày 14/7/2014.',
    ]],
    ['p', 'Trang này công khai nên không ghi số căn hộ.'],
  ],
};

const P = (...t) => t.map(q => ['p', q]);
/** what a thing says; where a time says something else, its own words */
const C = {
  'cua-ra': { title: 'Cửa chính', body: P('Cửa gỗ đỏ sẫm hai cánh lệch, cánh lớn mở. Trước cửa lát đá đen. Đi thẳng tới cửa là ra thang máy, xuống sảnh toà CT1.') },
  sofa: { title: 'Sofa chữ L', body: P('Bộ sofa da màu kem có đầu nằm ở phía ban công, thấy lần đầu trong ảnh 19/11/2013. Khung gỗ quanh tường phía sau có sẵn từ chủ cũ.'), n19: P('Vẫn bộ sofa 2013. Từ 2017 mảng tường phía sau treo bức phong cảnh lớn, đồng hồ quả lắc ở đầu khung gỗ, đèn rọi trên dầm.'), n23: P('Tháng 2/2023 sofa còn lại giữa đống túi đồ đã gói, bức phong cảnh vẫn trên tường, rèm bên ban công đã buông một nửa.') },
  ban: { title: 'Bàn thấp mặt kính đen', body: P('Bàn gỗ cong hai đầu, mặt kính đen, bộ ấm chén trắng.'), moi: P('Bàn gỗ cong hai đầu, mặt kính đen. Bày theo ảnh tối mùng 3 Tết (2/2/2014): khay chén trắng, đĩa mứt hồng, đĩa cam nho, ba chiếc đôn da quanh tấm thảm lá to.'), n19: P('Bày theo ảnh tối 13/3/2019, hôm nhà có khách: đĩa hoa quả, cốc nước, thùng giấy để dưới chân bàn.'), n16: P('Ngày 25/9/2016 bàn được đẩy sát về phía ban công, lấy chỗ trải mâm cơm giữa nhà.'), n23: P('Ảnh 25/2/2023: bàn bị đẩy lệch, trên mặt còn chai rượu, hộp giấy, giá nhựa hồng, lọ hoa.') },
  tivi: { title: 'Tivi', body: P('Chạm để bật, tắt. Tivi đặt trên bậc gỗ dưới vách nan, hai loa cây hai bên.'), n19: P('Chạm để bật, tắt. Từ đợt sửa tháng 1/2017 tivi nằm trong vách gỗ mới.') },
  vach: { title: 'Vách nan gỗ', body: P('Dãy nan đứng của chủ cũ, ngăn phòng khách với chỗ ăn. Khi mới nhận nhà (20/8/2013) nhìn xuyên được qua cả dãy; ít lâu sau phần sát ban công được bịt ván vàng ở mặt sau để kê bàn thờ.'), trong: P('Dãy nan đứng của chủ cũ, ngăn phòng khách với chỗ ăn, chụp ngày 20/8/2013 lúc nhà còn trống. Bình nước trên bậc gỗ và chiếc quạt hộp dưới sàn là đồ mang theo hôm đó.'), n19: P('Đợt sửa tháng 1/2017 bỏ vách nan, đóng vách tivi có hốc tủ ở góc, kệ dài, và tấm gỗ đục hoa sen cao kín trần ở đầu vách.'), n23: P('Ảnh 25/2/2023: vách tivi đã dỡ, chỉ còn một thùng gỗ đỏ đứng ở chỗ cũ, tấm vách xám dựa vào cột.') },
  'ban-tho': { title: 'Bàn thờ', body: P('Bàn thờ gỗ vàng kê lưng vào vách nan, quay ra phía bàn ăn.'), n19: P('Ảnh 12/11/2017: bàn thờ chuyển sang góc cạnh cửa chính, khuất sau bức tường mới xây và một tấm hoa sen khác.') },
  'ban-an': { title: 'Bàn ăn', body: P('Bàn gỗ sáng cạnh ban công phơi, tường ốp gỗ có kệ kính của chủ cũ.') },
  'dong-ho': { title: 'Đồng hồ', body: P('Đồng hồ tròn treo giữa hai cửa phòng ngủ. Kim chạy theo giờ của buổi đang chọn.') },
  bar: { title: 'Quầy bar', body: P('Quầy bar vát góc của chủ cũ: mặt đá đen, cột và mái gỗ, giá treo cốc, tủ kính ở đầu.'), n16: P('Từ 2015 trên quầy bar có tượng Di Lặc gỗ, giống bức trong ảnh ở nhà Vạn Bảo; đoán là chuyển từ đó sang.'), n19: P('Quầy bar đã thay bằng tủ cao có hốc ở giữa, tượng Di Lặc đứng trong hốc (ảnh 12/11/2017).') },
  'tu-lanh': { title: 'Tủ lạnh', body: P('Tủ lạnh ở đầu dãy bếp, lưng vào tường nhà vệ sinh. Ảnh 2013–2014 là chiếc màu bạc, từ 2015 là chiếc xám nhiều ngăn.') },
  ke: { title: 'Kệ cạnh cửa', body: P('Hai thanh kệ gỗ cạnh cửa chính bày đồ nhỏ: con cú, chậu cây, ngựa. Dưới là tủ thấp và ghế nhựa.') },
  san: { title: 'Sàn gỗ', body: P('Sàn gỗ nâu đỏ. Màu và vân lấy từ một tấm ảnh chụp thẳng xuống sàn tháng 2/2023, lúc nhà đã dọn.') },
  giuong: { title: 'Phòng góc', body: P('Giường đầu quay vào mảng gỗ ốp có diềm chạm, vốn là chỗ thờ của chủ cũ. Ga trắng hai dải tím chụp ngày 4/7/2014.') },
  'may-tinh': { title: 'Bàn máy tính', body: P('Bàn gỗ kê sát tường gian lớn, laptop đen, ghế tựa nan (ảnh 4/7/2014).') },
  sach: { title: 'Tủ sách', body: P('Tủ kính ở góc phòng, cạnh bàn máy tính.') },
  dan: { title: 'Đàn piano', body: P('Đàn piano đứng kê sát tường ngăn hai phòng (ảnh 19/7/2014), giống cây đàn ở nhà Vạn Bảo; đoán là chuyển từ đó sang. Chạm để nghe một hợp âm.') },
  'giuong-lon': { title: 'Phòng ngủ lớn', body: P('Phòng nhìn xuống sân khu nhà, trần có hắt đèn. Tủ âm sát cửa, bàn dài dọc tường (ảnh 4/7/2014).') },
  'cua-so-lon': { title: 'Cửa sổ nhìn xuống sân', body: P('Cửa sổ song ngang, rèm sọc cùng loại với phòng khách. Bên dưới là sân Nàng Hương với hàng cau vua, đối diện là toà CT2.') },
  'not-nhac': { title: 'Tường đá hình nốt nhạc', body: P('Bức tường cuối ban công ghép đá vàng, đá đen và đá cuội thành hai nốt nhạc, làm sau khi nhận nhà.'), trong: P('Lúc nhận nhà (20/8/2013) tường này còn ốp đá chẻ, ba bậc kệ và hòn non bộ của chủ cũ. Bức hình nốt nhạc làm sau đó.') },
  hoa: { title: 'Hoa ngoài ban công', body: P('Chậu hoa treo dọc lan can, dưới là bồn cây viền gạch cong.'), he14: P('Hoa dừa cạn đỏ và hồng dọc lan can, trầu bà treo từng giỏ, chụp ngày 13/7/2014. Dưới là bồn cây viền gạch cong.') },
  phoi: { title: 'Ban công phơi', body: P('Ban công trước chỗ ăn, để phơi đồ và đặt cục nóng điều hoà. Chỗ này ít ảnh, phần lớn là đoán.') },
  pho: { title: 'Nhìn ra Nguyễn Trãi', body: P('Bên dưới là ngõ 583 chạy ra phố. Đường sắt trên cao đã chạy dọc giữa Nguyễn Trãi. Hàng xà cừ bên kia đường không còn, bị chặt đầu năm 2015 để làm đường sắt.'),
    trong: P('Bên dưới là ngõ 583 chạy ra phố Nguyễn Trãi. Bên kia đường là hàng xà cừ, xa hơn là các nhà cao tầng phía Thanh Xuân, Trung Hoà.'), moi: P('Bên dưới là ngõ 583 chạy ra phố Nguyễn Trãi. Bên kia đường là hàng xà cừ, xa hơn là các nhà cao tầng phía Thanh Xuân, Trung Hoà.'),
    he14: P('Bên dưới là ngõ 583 chạy ra phố. Ảnh ngày 14/7/2014 thấy các trụ đường sắt trên cao đã đứng giữa Nguyễn Trãi, chưa có dầm; tháng 10 năm đó đã gác dầm. Bên kia đường vẫn còn hàng xà cừ.') },
  'binh-hoa': { title: 'Góc bàn ăn', body: P('Chiếc đôn và lọ hoa ở góc cạnh cửa kính, chụp hè 2014.') },
};
export function card(id, { phase, extra } = {}) {
  const c = C[id]; if (!c) return null; const body = c[phase] || c.body; const all = id === 'tivi' && extra !== undefined ? [['p', extra ? 'Tivi đang bật.' : 'Tivi đã tắt.'], ...body] : body;
  return { title: c.title, body: all };
}
