/* What this place says: the cards behind the bright dots and the list of what is real and what is guessed. Everything said here is read off his pictures (their days are those of the
   files) or marked as a guess. No names of people, no numbers read off a screen. */
const DAY = { 2009: '2009-04-28', 2012: '2012-08-28' }, CLOCK = { sang: '07:45', chieu: '18:05', toi: '21:00' };
/** before the porch, in the world of Hà Nội, at the same moment */
export const OUT = ({ phase, year, hour }) => `ha-noi?at=${DAY[phase || (year > 2010 ? 2012 : 2009)]}T${CLOCK[hour] || '07:45'}&to=dai-hoc-fpt-detech&spot=truoc-truong`;

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Dựng theo ảnh anh chụp trong trường: 10/2, 13/2, 4/3, 22/4, 24/4 và 28/4/2009, 4/2/2010, 28/2 và 28/8/2012.'],
    ['p', 'Đo từ ảnh:'],
    ['ul', [
      'Sảnh, bể ca rô, bốn bồn cây, đầu hành lang: tính cùng lúc chỗ đứng của máy ảnh trong 9 tấm ngày 28/4/2009 với kích thước, lấy viên gạch 60 cm làm thước.',
      'Sảnh cầu thang và cầu thang: hai tấm ngày 22/4/2009. Cầu thang nằm trong khối vuông phía sau nhà, ngay sau sảnh: ảnh chụp từ trên cao có khối đó, và hai tấm kia chỉ khớp khi nhìn sang phía tây từ cánh nhà sau.',
      'Căng tin dài 31 m, từ cửa sổ trông ra phố tới cửa kính cạnh cầu thang: hai tấm ngày 28/2/2012, khớp với tấm ngày 13/2/2009.',
      'Màu tường, kiểu gạch, ba sọc trên kính, ghế, bàn, rèm, chỗ treo đồng hồ, màn chiếu, loa: theo ảnh của từng phòng.',
      'Bàn ghế căng tin năm 2009 (kê ngang, nan trắng) và năm 2012 (kê dọc tường, ghế ván nâu đỏ cạnh cửa sổ) khác nhau thật.',
    ]],
    ['p', 'Còn đoán:'],
    ['ul', [
      'Lối từ sảnh sang cầu thang. Ba tấm chụp liền nhau lúc 17:45 ngày 22/4/2009 cho biết đi từ phòng tường kem, qua bức tường vẽ, tới cửa sảnh cầu thang mất chừng nửa phút; hành lang ở đây dài vừa bằng quãng ấy.',
      'Hai nhịp trên của cầu thang: ảnh chỉ thấy nhịp đầu, phần còn lại tính theo chiều cao tầng.',
      'Chỗ của phòng tường xanh. Phòng có buổi bảo vệ đồ án và phòng học ngày 4/2/2010 có đúng là một phòng không: tường, dải xám, đồng hồ, màn chiếu giống nhau nên ở đây coi là một.',
      'Kích thước các phòng học: ước theo ảnh, có thể lệch vài chục phân. Hai đầu hành lang, cửa bếp ở căng tin, trong tủ, sau cửa đóng: không có ảnh.',
      'Tranh treo, tranh tường, bảng tin, số phòng (trừ 225): vẽ mới, không phải tấm thật. Tên trường viết chữ thường, không dùng logo.',
      'Sảnh bày như ngày 28/4/2009 cho cả hai giai đoạn. Ánh sáng tính theo hướng nắng và chỗ đặt đèn, không có ảnh buổi tối để so.',
    ]],
    ['p', 'Ngoài cửa sổ là hình chụp từ chính cảnh ngoài trời đã dựng ở Hà Nội, đúng thời điểm đó.', 'dim'],
  ],
};

/** what opens when a bright dot is touched: { title, body } — body is a list of ['p', text, class?], ['ul', [items]], ['a', text, address, 'here'?] */
export function card(id, { phase, hour }) {
  const late = phase === '2012';
  switch (id) {
    case 'cua-truong': return { title: 'Cửa vào', body: [['p', 'Cửa kính trượt, bậc gạch đỏ, hiên ốp cam ra phố Tôn Thất Thuyết.'], ['a', 'Ra ngoài trường', OUT({ phase, hour }), 'here']] };
    case 'hoa-ly': return { title: 'Bể ca rô và bình hoa ly', body: [['p', 'Bể thấp ốp gạch thẻ đen trắng 10 cm, thành rộng hai viên, sinh viên vẫn ngồi lên đó. Giữa bể là bình men xanh cắm hoa ly trắng trên cột thạch cao, bốn góc bốn chậu vạn niên thanh.'], ['p', 'Theo ảnh ngày 28/4/2009, lúc 13:31–13:39, hôm thi.', 'dim']] };
    case 'bang-chao': return { title: 'Tấm bảng chào', body: [['p', 'Bảng trắng 4,8 × 1,9 m trên vách kính xanh, có tên trường và mấy dòng giới thiệu kiểu chữ viết.'], ['p', 'Chữ trên bảng chép theo ảnh; tên trường ở đây viết chữ thường, không dùng logo.', 'dim']] };
    case 'mo-hinh': return { title: 'Mô hình khu trường mới', body: [['p', 'Sa bàn để trong lồng kính sát vách: đường lớn kẻ vạch trắng ở giữa, các dãy nhà trắng, mấy toà tròn, hồ nước, hai sân bóng. Có tờ giấy xin đừng tỳ tay lên kính.'], ['p', 'Chỗ và chiều cao các khối nhà đọc từ ảnh ngày 28/4/2009.', 'dim']] };
    case 'tranh': return { title: 'Bức tường vẽ', body: [['p', 'Mảng tường kem có tranh: những ống màu và vòng tròn, bên cạnh là tấm biển cấm hút thuốc.'], ['p', 'Ảnh 22/4/2009, chụp 17 giây trước tấm ở cửa sảnh cầu thang, nên đặt ở lối này. Hình vẽ mới theo kiểu ấy, không chép bức thật.', 'dim']] };
    case 'quay': return { title: 'Dịch vụ sinh viên', body: [['p', 'Quầy ốp gỗ có ba sọc cam, xanh lá, xanh dương, bàn tròn với ghế ván cong màu gỗ. Nhìn thấy từ sảnh qua vách kính.']] };
    case 'phong-kem': return { title: 'Phòng tường kem', body: [['p', 'Chiều 22/4/2009 lớp thuyết trình ở đây: ghế xanh kê sát ba bức tường, chồng thảm xốp xanh và bàn gấp dồn dưới cửa sổ.'], ['p', 'Cửa vàng của phòng này hiện ra sau vách kính trong ảnh chụp từ sảnh ngày 28/4/2009, nên chỗ của nó là đo được.', 'dim']] };
    case 'phong-xanh': return late
      ? { title: 'Buổi bảo vệ đồ án, 28/8/2012', body: [['p', 'Bục gỗ thấp, phông cam, bục nói có màn hình và micro, bàn hội đồng phủ khăn cam. Tường xanh cốm, dải xám, chân tường xanh lá đậm.'], ['p', 'Hình trên phông vẽ lại đơn giản hơn tấm thật. Bàn hội đồng nhìn thấy một phần trong ảnh, số ghế là đoán.', 'dim']] }
      : { title: 'Lớp học, 4/2/2010', body: [['p', 'Bàn gỗ nâu đỏ có tấm sắt đục lỗ phía trước, ghế xanh chân sắt đen, bảng trắng dài, màn chiếu kéo xuống, rèm lá dọc.'], ['p', 'Đồng hồ, loa, máy lạnh, tấm biển cấm hút thuốc: đúng chỗ trong ảnh.', 'dim']] };
    case 'cau-thang': return { title: 'Sảnh cầu thang', body: [['p', 'Sau cửa kính của trường là sảnh chung của toà nhà: gạch kem và đỏ sẫm lát chéo, cửa hai cánh gỗ nâu, bảng tên các tầng, lối ra sân sau. Chín bậc đá đốm lên chiếu nghỉ có chậu cây cạnh cửa sổ.'], ['p', 'Đo trên hai tấm ngày 22/4/2009: cầu thang ở phía sau nhà, ngay sau sảnh. Hai nhịp trên là đoán.', 'dim']] };
    case 'dau-thang': return { title: 'Đầu cầu thang, tầng 2', body: [['p', 'Cửa kính ba sọc mở vào căng tin, trên cửa có biển EXIT. Phía này là lối dọc cánh nhà sau, có cây cảnh trước cửa sổ, và một hốc tường sơn hồng có cửa.'], ['p', 'Theo ảnh ngày 13/2/2009, nhìn từ trong căng tin ra. Gạch lát ở đây đoán theo tầng dưới.', 'dim']] };
    case 'phong-225': return { title: 'Phòng 225', body: [['p', 'Bục giảng cạnh cửa sổ, màn chiếu, bảng trắng; bàn mặt gỗ chân sắt xám, ghế gấp nệm xanh lá.'], ['p', 'Theo ảnh 10/2, 13/2 và 24/4/2009. Số bàn là đoán.', 'dim']] };
    case 'cang-tin': return late
      ? { title: 'Căng tin, 28/2/2012', body: [['p', 'Bàn kê thành dãy dọc hai bên tường, ghế nan trắng khung sắt xanh; cạnh cửa sổ là ghế ván nâu đỏ. Hôm đó có nhóm lau máy tính xách tay ở giữa phòng: bàn hai tầng, máy thổi bụi vàng cam, bình xịt khí nén, hai chai lau màn hình, khay đồ còn bọc ni lông.'], ['p', 'Dài 31 m, đo trên hai tấm ngày đó. Tranh treo đúng chỗ trong ảnh, hình vẽ mới. Cửa bếp không có ảnh.', 'dim']] }
      : { title: 'Căng tin, 2009', body: [['p', 'Một phòng dài: đầu này là cửa sổ trông ra phố, đầu kia là cửa kính ra cầu thang. Ghế dài nan trắng khung sắt xanh, bàn trắng, tường dưới sơn cam, tranh treo dọc tường.'], ['p', 'Theo ảnh tháng 2 và ngày 22/4/2009; kích thước đo trên ảnh 28/2/2012. Cửa bếp không có ảnh.', 'dim']] };
    case 'hanh-lang': return { title: 'Hành lang lớp học', body: [['p', 'Tường ốp ván nâu đỏ tới ngang lưng, cửa nâu hai ô kính, cuối hành lang là cửa sổ sáng loá.'], ['p', 'Theo ảnh tháng 12/2008, lúc cả lớp ngồi bệt dọc hành lang.', 'dim']] };
    default: return null;
  }
}
