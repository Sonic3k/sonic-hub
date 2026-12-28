/* What the dots at the school say: what stands there, by which picture, what is a guess. No name and no face of anybody. [id, metres on the school's axes (index.js), over the yard, how wide] */
const p = t => ['p', t], src = t => ['p', t, 'src'], PICS = 'ảnh người khác chụp các năm 2014 tới 2019', AIR = 'ảnh từ trên không các năm 2002, 2004, 2009, 2010, 2012 và 2013';
export const DOTS = [['tt-cong', -1.9, 7.6, 1.5, 0.5], ['tt-thap', -5.6, -13.9, 1.6, 0.55], ['tt-be', -17, -20.6, 5.9, 0.6], ['tt-lop', 5.6, -15.6, 5.2, 0.45], ['tt-hall', 9.2, -10.1, 1.7, 0.5], ['tt-ban-co', 10.2, -9.4, 1.25, 0.35], ['tt-tren', 9.4, -17.9, 8.4, 0.5], ['tt-san', 33.6, -17, 1.4, 0.6], ['tt-nha-b', 62.4, -23.6, 1.5, 0.55], ['tt-bang', 1.85, 0.5, 1.5, 0.4], ['tt-nuoc', -15.74, -21.72, 5.88, 0.36], ['tt-gio', -2.1, -29.15, 6.35, 0.45], ['tt-san-be', -21.6, -20.4, 1.7, 0.5], ['tt-chu', -3.95, -16.05, 3.2, 0.4]];
const ANY = {
  'tt-cong': ['Cổng trường 10-10', p('Vào ngõ khu tập thể Giảng Võ, qua cổng là sân lát gạch, nhà thi đấu ở bên phải, bể bơi trước mặt.'), src('Theo ' + PICS + '. Cổng, biển đá và hàng rào những năm 2004, 2005 chưa có ảnh nào, giữ như sau này. Cơ sở này xây năm 2000 (báo Hànộimới).')],
  'tt-thap': ['Tháp tròn và hai cầu thang vòng', p('Cầu thang dưới đi từ sân lên tầng hai. Cầu thang trên đi từ bể bơi lên tầng ba, vào nhà thi đấu.'), src('Khổ tháp, độ dốc hai cầu thang và ô cửa tò vò đo trên sáu tấm ảnh giải chung với nhau, lệch chừng 3 phần trăm. Mấy bậc nối tầng hai lên bể bơi là đoán.')],
  'tt-be': ['Bể bơi trên cột', p('Bể đặt ở tầng hai, thoáng ba phía, dưới trần phẳng, bốn đường bơi. Hè 2002 và hè 2003 anh học bơi ở đây.'), src('Khổ bể tính từ hai tấm ảnh chụp ngay trên thành bể: dài chừng 22,6 mét, rộng 11 mét. Ảnh chụp từ năm 2016 trở đi, của năm 2002 và 2003 chưa tìm được tấm nào. Kính quây quanh bể là của những năm sau, ở đây để như hồi còn trống. Năm hình tròn trên lan can vẽ lại đơn giản, không chép nguyên mẫu.')],
  'tt-nuoc': ['Vạch độ sâu trên cột', p('Chữ sơn đỏ trên cột: 1m ở đầu xa, 1m20 ở giữa, 1m30 gần bục xuất phát.'), src('Đọc từ ảnh chụp bể năm 2014 và các năm sau. Hồi 2002 đã có đúng những chữ này chưa thì không rõ.')],
  'tt-gio': ['Giá để rổ quần áo', p('Hai giá sắt năm tầng, xếp kín rổ nhựa đỏ để quần áo. Trên tường có đồng hồ và hai tờ giấy dán.'), src('Theo ảnh một buổi thi bơi ở chính bể này năm 2016. Chữ trên hai tờ giấy là đoán, ảnh không đọc được.')],
  'tt-san-be': ['Sàn trống dưới bể', p('Chỗ học sinh tập khởi động trước khi lên bể, cặp và dép để bên cạnh. Sát tường là dãy tủ gỗ, tủ sắt.'), src('Theo ảnh chụp sân năm 2014 và ảnh lớp bơi khởi động ở đây năm 2023. Sau bức tường là phòng gì thì chưa rõ.')],
  'tt-chu': ['Chữ trên tháp', p('Yêu cầu phụ huynh không lên bể bơi.'), src('Chữ sơn đỏ, thấy trong ảnh chụp sân các năm 2014, 2015. Hồi 2002 đã có chưa thì không rõ.')],
  'tt-lop': ['Phòng học cờ', p('Bàn gỗ, ghế dài, bàn cờ nhựa trải ra, trên tường treo bàn cờ mẫu. Thẻ đội tuyển của anh ghi giờ tập: thứ Năm tới Chủ nhật, 19 tới 21 giờ, có giá trị tới 10/1/2005.'), src('Giờ tập theo thẻ của anh. Bàn nâu, bàn xanh, ghế dài, dãy cửa sổ nhỏ sát trần, bảng vàng truyền thống, bàn cờ tướng treo theo bốn tấm ảnh lớp cờ những năm sau. Phòng nằm ở chỗ nào trong nhà thì chưa biết, đặt ở tầng hai là đoán; bàn cờ treo và bảng đen có bài học cũng là đoán.')],
  'tt-hall': ['Hội trường tầng dưới', p('Phòng rộng gần 700 mét vuông: sàn gỗ, dầm sâu, chuông đèn và quạt xanh, cửa kính mở ra sân bóng.'), src('Theo mười tấm ảnh chụp trong phòng này, ba tấm trong đó chụp giải cờ học sinh quận Ba Đình cuối tháng 11 năm 2019. Của năm 2004 chưa có tấm nào, nên sàn, rèm, màu tường hồi đó có như vậy không thì chưa rõ. Diện tích 700 mét vuông mỗi tầng là số báo Hànộimới ghi.')],
  'tt-tren': ['Nhà thi đấu tầng trên', p('Sàn xanh kẻ ba sân cầu lông, kèo thép dưới mái tôn. Ngoài dãy cửa cao là hiên kính nhìn xuống sân bóng.'), src('Theo ảnh chụp trong nhà sau 2015. Mặt kính phía sân bóng phình ra ở giữa chừng 1,2 mét: thấy rõ trong ảnh từ trên không.')],
  'tt-bang': ['Bảng tin trước nhà', p('Bảng đen gắn ở hốc tường cạnh cửa phụ, chỗ trường ghi lịch tập.'), src('Bảng thấy trong ảnh; chữ trên bảng là đoán, trừ giờ tập của lớp cờ.')],
  'tt-nha-b': ['Nhà hai tầng bên kia sân', p('Nhà lớp học bảy gian, nửa trên quét trắng, nửa dưới quét vàng.'), src('Mái có từ ảnh từ trên không ngày 9/2/2010, những ảnh trước chưa có. Mặt nhà theo ảnh ngày 31/5/2014.')],
};
const EARLY = {
  'tt-san': ['Sân bóng đất', p('Sân đất nện, chạy sát thềm nhà thi đấu ra tới hàng cây phía đông.'), src('Theo ' + AIR + ': đất đỏ suốt các năm này. Khung thành, cỏ ven sân và tường phía đông là đoán.')],
  'tt-nha-b': null,
};
const TURF = { 'tt-san': ['Sân cỏ nhân tạo', p('Cỏ nhân tạo, kẻ vạch trắng, lưới xanh quây quanh trên cột sắt.'), src('Ảnh từ trên không ngày 13/6/2013 còn là sân đất, ngày 3/11/2013 đã là cỏ. Vạch, cột, lưới theo ảnh từ 2014.')] };
/* the days of play: what his papers say of each */
const PLAY = [
  ['2004-08-29', '2004-08-29', ['Giải cờ vua truyền thống mở rộng, 29/8/2004', p('Chủ nhật, sáng 7 giờ 30 tới 11 giờ 30, chiều 14 tới 17 giờ. Thư của bộ môn Cờ gửi phụ huynh ngày 15/8 báo giải này để đánh giá ba tháng tập hè.'), src('Giờ, ngày và địa điểm theo lá thư trong kho ảnh của anh. Bàn ghế, bạt trải sàn bày theo ảnh giải cờ ở hội trường này năm 2019; số bàn, tấm phông là đoán, người ngồi chơi chỉ là hình dựng.')]],
  ['2004-11-12', '2004-11-14', ['Giải học sinh quận Ba Đình, 12 tới 14/11/2004', p('Thứ Sáu khai mạc 17 giờ 30, ván 1 lúc 18 giờ, ván 2 lúc 19 giờ 15.'), src('Theo tờ lịch thi đấu của anh. Tờ lịch không ghi chỗ thi đấu; đặt ở đây là đoán, vì giải quận các năm sau tổ chức ở hội trường này và giấy gọi vào đội tuyển cũng hẹn tại trường này.')]],
  ['2005-01-08', '2005-01-09', ['Giải cờ chớp, cờ nhanh truyền thống lần thứ nhất, 8 và 9/1/2005', p('Sáng thứ Bảy đánh cờ chớp, từ chiều thứ Bảy tới hết Chủ nhật đánh cờ nhanh, để tập trước giải thành phố ngày 15/1.'), src('Theo thư của bộ môn Cờ gửi phụ huynh ngày 21/12/2004. Bàn ghế và tấm phông là đoán.')]],
];
/* a day of swimming classes: June to August, morning and afternoon */
const SWIM = d => ['Lớp học bơi, hè ' + d.slice(0, 4), p('Một nhóm bám thành bể tập đạp chân, một nhóm ôm phao, một nhóm đứng quanh thầy, mấy bạn ngồi mép bể chờ tới lượt.' + (/^200[23]/.test(d) ? ' Hè này anh học bơi ở đây.' : '')), src((/^200[23]/.test(d) ? 'Anh kể học bơi ở đây hè 2002 và hè 2003. ' : '') + 'Giờ học, số người, cách chia nhóm là đoán theo ảnh lớp bơi và buổi thi bơi các năm 2014 tới 2023. Người ở đây chỉ là hình dựng, không phải ai có thật.')];
const TABLE = { '2004-11': ['Bàn cờ ván 2', p('Thế cờ lúc ván 2 của anh dừng lại, ngày 12/11/2004, anh cầm quân đen: mỗi bên còn hai tốt, hòa sau 39 nước.'), src('Dựng lại từ biên bản anh ghi ngày hôm đó. Bàn nào trong hội trường thì không rõ.')], else: null };
export const card = (id, { date, hour } = {}) => {
  const d = date || '', summer = d >= '2001' && /^....-0[678]/.test(d) && hour !== 'toi', play = PLAY.find(([a, b]) => a <= d && d <= b);
  if (id === 'tt-hall' && play) return { title: play[2][0], body: play[2].slice(1) };
  if (id === 'tt-be' && summer) { const q = SWIM(d); return { title: q[0], body: q.slice(1) }; }
  if (id === 'tt-ban-co') { const q = play && d.startsWith('2004-11') ? TABLE['2004-11'] : null; return q ? { title: q[0], body: q.slice(1) } : null; }
  const more = d >= '2013-11' ? TURF : EARLY, q = id === 'tt-nha-b' ? (d >= '2010-02' ? ANY[id] : null) : more[id] || ANY[id]; return q ? { title: q[0], body: q.slice(1) } : null;
};
