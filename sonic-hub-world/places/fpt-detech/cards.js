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
      'Sảnh, bể ca rô, bốn bồn cây, đầu hành lang: tính cùng lúc chỗ đứng của máy ảnh trong 9 tấm ngày 28/4/2009 với kích thước, lấy viên gạch 60 cm làm thước. Sảnh cầu thang đo trên một tấm ngày 22/4/2009.',
      'Màu tường, kiểu gạch, ba sọc trên kính, ghế, bàn, rèm, chỗ treo đồng hồ, màn chiếu, loa: theo ảnh của từng phòng.',
      'Bộ bàn ghế căng tin năm 2009 (nan trắng) và năm 2012 (ván nâu đỏ) khác nhau thật.',
    ]],
    ['p', 'Còn đoán:'],
    ['ul', [
      'Các phòng nằm chỗ nào trong toà nhà. Chỉ chắc cánh cửa vàng ở hành lang tầng trệt, và phòng 225 ở tầng 2. Phòng tường xanh, căng tin, hành lang lớp học đặt ở đây cho đi lại được.',
      'Phòng có buổi bảo vệ đồ án và phòng học ngày 4/2/2010 có đúng là một phòng không: tường, dải xám, đồng hồ, màn chiếu giống nhau nên ở đây coi là một.',
      'Kích thước các phòng ngoài sảnh: ước theo ảnh, có thể lệch vài chục phân. Đoạn hành lang phía tây, quầy bếp, trong tủ, sau cửa đóng: không có ảnh.',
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
    case 'mo-hinh': return { title: 'Mô hình khu trường mới', body: [['p', 'Sa bàn trắng trên nền cỏ xanh, để trong lồng kính sát vách.'], ['p', 'Ảnh chỉ thấy một góc: các khối nhà ở đây là đoán.', 'dim']] };
    case 'tranh': return { title: 'Bức tường vẽ', body: [['p', 'Mặt sau của vách sảnh có tranh tường: những ống màu và vòng tròn.'], ['p', 'Hình ở đây vẽ mới theo kiểu ấy, không chép bức thật.', 'dim']] };
    case 'quay': return { title: 'Dịch vụ sinh viên', body: [['p', 'Quầy ốp gỗ có ba sọc cam, xanh lá, xanh dương, bàn tròn với ghế ván cong màu gỗ. Nhìn thấy từ sảnh qua vách kính.']] };
    case 'phong-kem': return { title: 'Phòng tường kem', body: [['p', 'Chiều 22/4/2009 lớp thuyết trình ở đây: ghế xanh kê sát ba bức tường, chồng thảm xốp xanh và bàn gấp dồn dưới cửa sổ.'], ['p', 'Cửa vàng của phòng này hiện ra sau vách kính trong ảnh chụp từ sảnh ngày 28/4/2009, nên chỗ của nó là đo được.', 'dim']] };
    case 'phong-xanh': return late
      ? { title: 'Buổi bảo vệ đồ án, 28/8/2012', body: [['p', 'Bục gỗ thấp, phông cam, bục nói có màn hình và micro, bàn hội đồng phủ khăn cam. Tường xanh cốm, dải xám, chân tường xanh lá đậm.'], ['p', 'Hình trên phông vẽ lại đơn giản hơn tấm thật. Bàn hội đồng nhìn thấy một phần trong ảnh, số ghế là đoán.', 'dim']] }
      : { title: 'Lớp học, 4/2/2010', body: [['p', 'Bàn gỗ nâu đỏ có tấm sắt đục lỗ phía trước, ghế xanh chân sắt đen, bảng trắng dài, màn chiếu kéo xuống, rèm lá dọc.'], ['p', 'Đồng hồ, loa, máy lạnh, tấm biển cấm hút thuốc: đúng chỗ trong ảnh.', 'dim']] };
    case 'cau-thang': return { title: 'Sảnh cầu thang', body: [['p', 'Gạch kem và đỏ sẫm lát chéo, cửa hai cánh gỗ nâu, chín bậc đá đốm lên chiếu nghỉ rồi vòng lên tầng 2.'], ['p', 'Sảnh và nhịp dưới đo theo ảnh 22/4/2009. Nhịp trên là đoán.', 'dim']] };
    case 'phong-225': return { title: 'Phòng 225', body: [['p', 'Bục giảng cạnh cửa sổ, màn chiếu, bảng trắng; bàn mặt gỗ chân sắt xám, ghế gấp nệm xanh lá.'], ['p', 'Theo ảnh 10/2, 13/2 và 24/4/2009. Số bàn là đoán.', 'dim']] };
    case 'cang-tin': return late
      ? { title: 'Căng tin, 28/2/2012', body: [['p', 'Hôm đó có nhóm lau máy tính xách tay ở căng tin: bàn hai tầng, máy thổi bụi màu cam, mấy chai xịt.'], ['p', 'Ghế đã thay bằng loại ván nâu đỏ, khung sắt xanh vẫn như cũ.']] }
      : { title: 'Căng tin, 2009', body: [['p', 'Ghế dài nan trắng khung sắt xanh, bàn trắng, tường dưới sơn cam, tranh treo tường, cửa sổ lớn.'], ['p', 'Theo ảnh tháng 2 và ngày 22/4/2009. Quầy bếp không có ảnh: bày theo đoán.', 'dim']] };
    case 'hanh-lang': return { title: 'Hành lang lớp học', body: [['p', 'Tường ốp ván nâu đỏ tới ngang lưng, cửa nâu hai ô kính, cuối hành lang là cửa sổ sáng loá.'], ['p', 'Theo ảnh tháng 12/2008, lúc cả lớp ngồi bệt dọc hành lang.', 'dim']] };
    default: return null;
  }
}
