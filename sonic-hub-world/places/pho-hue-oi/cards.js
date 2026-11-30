/* What this place says: the cards behind the bright dots, and the list of what is real and what is guessed.
   Everything here is read off his pictures or the map (and says so), or marked as a guess. */

const WHEN = 'chiều thứ bảy 14/8/2021, từ 14:36 đến 14:40';

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', `Phòng ăn dựng từ 27 tấm ảnh anh chụp ${WHEN} (album “2021.08.14 dynosaur – phở Huế ơi”, IMG_7750 tới IMG_7781), tất cả từ một chỗ ngồi: phía tây của hai chiếc bàn ghép, nhìn sang bức tường gỗ có tên quán.`],
    ['p', 'Theo ảnh: bức tường phía đông ốp ván gỗ cũ nhiều màu, mỗi hàng ván cao chừng 14 cm; tên quán gắn chữ đỏ trên tường; băng ghế đỏ dài có gờ đen phía trên, đầu bắc là một tấm gỗ sẫm; bàn mặt vân gỗ xám, hai bàn ghép được với nhau; ghế kim loại đen lưng thang; khay tương ớt, chai tương đỏ nắp xanh, chai tương đen, rổ thìa đỏ và đũa bọc giấy; đĩa giá, húng quế, chanh; bát con màu men ngọc; cốc nước đá màu xanh lam; cốc trà Thái. Dãy kính phía nam: hai ô phía đông là kính liền, có một thanh ngang ở tầm đầu cửa. Ngoài kính: trụ ốp đá, hai chiếc ô đỏ đang gập, bãi xe, cửa hàng thú cưng bên kia bãi.'],
    ['p', 'Theo bản đồ (OpenStreetMap, © những người đóng góp, giấy phép ODbL): quán là căn 101, đầu phía tây của dãy nhà 4051 Inglewood Ave, rộng 9,4 m. Theo Street View tháng 3/2022 (chỉ xem, không lưu): mặt trước dãy nhà là một hàng hiên có trụ xây gạch đá, dãy kính lùi vào trong hiên chừng 2,4 m; kính của quán chạy từ góc tây tới tường giáp căn bên cạnh, có một cánh cửa kính duy nhất ở phía tây giữa (bên trên có chữ OPEN neon đỏ và số 101), các ô kính rộng chừng 0,4 – 1,4 – [cửa] – 1,4 – 1,3 – 1,6 m. Theo tờ cho thuê mặt bằng của khu: căn này rộng 1.314 bộ vuông (122 m²). Tên các món trên bảng là tên món quán công bố trong thực đơn.'],
    ['p', 'Những chỗ đoán:'],
    ['ul', [
      'Chiều sâu phòng ăn (8,3 m từ kính vào) và chiều cao trần (3,3 m): không tấm ảnh nào chụp tới cuối phòng hay trần; cả căn sâu chừng 13 m theo diện tích trên tờ cho thuê, phần sau là bếp và nhà vệ sinh.',
      'Trần sẫm màu, đèn chụp đen treo trên dãy bàn sát tường gỗ và trên quầy, dãy đèn rọi vào tường gỗ: đoán theo kiểu quán, chưa có ảnh.',
      'Sàn bê tông mài xám: ảnh chỉ lộ một góc sàn sáng màu cạnh cửa kính.',
      'Cánh cửa mở về phía nào (bản lề bên tây) và tấm biển “please wait to be seated” đứng ngay trong cửa là theo Street View, nhưng kiểu chân biển là đoán.',
      'Tường phía tây là tường kín, sơn sáng: không tấm ảnh nào của anh nhìn về phía ấy. Ngoài tường ấy có một mái bạt đỏ trên lối đi, có thể che một cửa phụ; ở đây không dựng cửa nào.',
      'Cả đầu bắc của phòng: quầy tính tiền và quầy pha nước phía sau, ba tấm bảng món, ô ra món của bếp có hai tô phở đang chờ, cửa bếp, lối vào nhà vệ sinh.',
      'Cách xếp bàn ngoài dãy sát băng ghế: hai dãy bàn bốn chỗ chạy dọc phòng và mấy bàn hai chỗ sát tường tây. Bàn sát cửa kính, hai bàn ghép của anh và hai chiếc ghế ngay sau đầu băng ghế là theo ảnh.',
      'Đồ trên hai bàn ghép đúng loại và gần đúng chỗ như trong ảnh, không đúng từng li. Lúc anh chụp phở chưa ra, nên trên bàn chưa có tô phở nào.',
      'Tên quán trên tường viết bằng chữ thường; hình vẽ treo phía trên tên quán không dựng lại (trang này không vẽ biểu trưng của hãng nào). Cốc và bao đũa để trơn vì cùng lý do.',
      'Ngoài cửa kính: hàng hiên, các trụ, hai chiếc ô đỏ gập, bàn ghế ngoài hiên, hàng chỗ đỗ xe, các đảo cây trong bãi dựng theo Street View, ảnh vệ tinh và ảnh của anh, ở mức nhìn từ trong ra; xe trong bãi, cây và khối nhà bên kia bãi là đặt cho có.',
      'Giờ: 14:40 là lúc anh ngồi đây; 11:00 và 20:00 là giờ đặt. Hướng nắng tính theo ngày 14/8 ở Redondo Beach; mái hiên che hết nắng trực tiếp ở cả ba giờ.',
    ]],
  ],
};

export const sayYear = y => (y === 2021 ? 'ảnh chụp ngày 14/8' : y === 2019 ? 'năm đầu ở Torrance; sổ chi tiêu của nhà ở Amie Ave có tên quán này' : '');

/** id, { year, hour, extra } → { title, body } | null */
export function card(id, { hour } = {}) {
  switch (id) {
    case 'ra-ngoai': return { title: 'Cửa ra bãi xe', body: [
      ['p', 'Cửa kính mở ra hàng hiên có mái che và trụ xây đá; qua hiên chừng hai bước là bãi xe của khu cửa hàng có Vons, Inglewood Ave, Redondo Beach.'],
      ['p', 'Trong thế giới South Bay, chạm vào đây là ra lại ngoài hiên, chỗ xe đỗ. Ở trang riêng này cánh cửa đóng.'],
      ['p', 'Một cánh cửa kính, ở ô thứ ba tính từ phía tây, như Street View tháng 3/2022 cho thấy. Chữ OPEN neon đỏ trên đầu cửa quay ra bãi xe, nên từ trong nhìn thấy chữ ngược.', 'dim'],
    ] };
    case 'ban': return { title: 'Bàn anh ngồi', body: [
      ['p', `Hai bàn ghép sát băng ghế đỏ, ngay dưới tên quán. Anh ngồi phía ghế rời, ${WHEN}, và chụp 27 tấm trong lúc chờ phở.`],
      ['p', 'Trên bàn lúc ấy: khay tương ớt, rổ thìa đũa, ba đĩa giá – húng quế – chanh, mấy chiếc bát con, nước đá trong cốc nhựa xanh, một cốc trà Thái và mấy cốc có nắp của bọn trẻ. Phở chưa ra.'],
      ['p', hour === 'chieu' ? 'Giờ này là đúng lúc ấy.' : 'Chọn giờ Chiều 14:40 để thấy đúng lúc ấy.'],
    ] };
    case 'gia-vi': return { title: 'Khay gia vị', body: [
      ['p', 'Khay đen đựng hai hũ ớt (ớt sa tế và ớt xay), lọ muối, lọ tiêu; cạnh khay là chai tương ớt đỏ nắp xanh và chai tương đen nắp đỏ. Bên cạnh là rổ mây đựng thìa nhựa đỏ và đũa bọc giấy.'],
      ['p', 'Theo ảnh IMG_7750 và IMG_7751.'],
    ] };
    case 'tuong-go': return { title: 'Tường gỗ và tên quán', body: [
      ['p', 'Cả bức tường phía đông ốp ván gỗ cũ: tấm xám bạc, tấm nâu, tấm gần như đen, dài ngắn không đều, còn nguyên mắt gỗ và vết cưa. Tên quán gắn chữ đỏ, nổi lên khỏi mặt gỗ chừng một đốt tay.'],
      ['p', 'Ở đây tên quán viết bằng chữ thường, và hình vẽ treo phía trên nó không dựng lại.'],
      ['p', 'Theo ảnh IMG_7751, IMG_7752, IMG_7756.'],
    ] };
    case 'bang-ghe': return { title: 'Băng ghế đỏ', body: [
      ['p', 'Băng ghế bọc đỏ chạy dọc tường gỗ từ dãy kính vào chừng 5 m; lưng ghế rời khỏi mặt ngồi một khe tối, phía trên là gờ đen, rồi tới ván gỗ. Đầu bắc của băng ghế là một tấm gỗ sẫm.'],
      ['p', 'Bàn sát cửa kính ở đầu này là bàn bên cạnh trong ảnh của anh (IMG_7779, IMG_7780).'],
    ] };
    case 'cua-kinh': return { title: 'Nhìn ra bãi xe', body: [
      ['p', 'Dãy kính quay về nam, lùi vào dưới mái hiên. Trụ xây đá ngay trước mặt là trụ của hàng hiên, ở chỗ giáp căn bên cạnh; hai chiếc ô đỏ gập dựa sát nó. Bên kia bãi xe là cửa hàng thú cưng, cạnh đó là siêu thị Vons.'],
      ['p', 'Hai tấm IMG_7779 và IMG_7780 chụp về phía này lúc 14:40: nắng tháng tám hắt từ bãi xe vào chói cả góc ảnh.'],
    ] };
    case 'quay': return { title: 'Quầy', body: [
      ['p', 'Quầy tính tiền và nhận món mang về; phía sau là chỗ pha nước: bình trà, máy dập nắp cốc, cốc xếp chồng.'],
      ['p', 'Cả khu quầy là đoán: ảnh của anh không chụp tới cuối phòng.', 'dim'],
    ] };
    case 'thuc-don': return { title: 'Bảng món', body: [
      ['p', 'Tên món lấy từ thực đơn quán công bố: phở, bún và mì tỏi, các món Huế (bún bò Huế, cơm hến, bánh bèo chén, bánh lọc lá, bánh nậm, cơm âm phủ, bánh khoái, nem lụi), cơm đĩa, bánh mì, cà phê sữa đá, trà Thái.'],
      ['p', 'Có bảng treo ở đây hay không là đoán.', 'dim'],
    ] };
    case 'bep': return { title: 'Ô ra món', body: [
      ['p', 'Bếp ở sau bức tường này; tô phở nấu xong đặt lên kệ thép dưới hai chiếc đèn giữ nóng rồi được bưng ra bàn.'],
      ['p', 'Hai tô phở trên kệ là thêm vào; ô ra món và căn bếp phía sau là đoán.', 'dim'],
    ] };
    default: return null;
  }
}
