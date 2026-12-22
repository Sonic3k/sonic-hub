/* What the bright dots of the studio open, in each stretch of his stay (meta.js: phases), what of it is real and what is guessed, and the words for its years. A picture is named by its day, as he
   would look for it. */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);
const OUT = 'Cảnh ngoài cửa sổ ghép từ chính ảnh và phim anh chụp từ đây: buổi sáng là ảnh trưa 22/11/2020, buổi chiều là ảnh 24/11 có mẩu cầu vồng, ban đêm là ảnh và phim tối 19/11 hôm mới tới; chỗ mấy tấm đó không tới thì lấy từ phim góc rộng chiều 24/11, phim Giáng sinh và phim đêm giao thừa, chỉnh màu theo giờ. Ở kiểu hoạt hình thì ngoài cửa sổ là thành phố dựng từ bản đồ OpenStreetMap.';

const WINDOW = {
  'toi-dau': 'Chụp xong căn phòng, 18:59 tối 19/11/2020 anh ra cửa sổ chụp thành phố lên đèn rồi quay thêm một đoạn phim.',
  'ngay-dau': 'Những ngày đầu anh đứng đây chụp nhiều lần: Avida Riala với hai cần cẩu (trưa 22/11/2020), mây chiều và mẩu cầu vồng (24/11), mưa lúc chập tối (25/11).',
  'nam-moi': 'Đêm Giáng sinh (0:10 ngày 25/12) và đêm giao thừa anh quay phim từ đây: 0:04 ngày 1/1/2021 pháo hoa nổ khắp trời Cebu.',
  cuoi: 'Áo quần phơi trên móc treo ngay thanh rèm, như đêm 28/1, rạng sáng 25/2 (5:39) và chập tối 26/2/2021.',
};
const TABLE = {
  'toi-dau': [p('Chiếc bàn bầu dục mặt gỗ tối kê sát tường phải, tối mới tới còn trống, chỉ có hai cuộn giấy. Cái ghế nhựa đẩy vào đầu bàn phía cửa sổ; đầu kia là một ghế gấp đen, vali anh vừa kéo vào dựng tựa mặt ghế.'),
    p('Theo ảnh 18:58 tới 19:01 tối 19/11/2020. Balô xanh rêu anh dựng giữa ghế nhựa và bàn trắng.', 'small')],
  'ngay-dau': [p('Chiếc bàn bầu dục mặt gỗ tối, hai đầu tròn, kê sát tường phải trên chân ống bạc; ngay dưới mặt bàn có mấy thanh ngang đặt cái hộp xám. Hai loa đứng màu đen hai bên laptop, chuột xanh trên tấm lót, ghế gấp đen kéo ra trước bàn.'),
    p('Ban ngày là chiếc ThinkPad với tờ hoá đơn và chai trà xanh, như trưa 22/11/2020. Buổi tối là chiếc Lenovo phím sáng xanh với túi giấy, cái thìa nhựa và tờ hoá đơn: ảnh thật chụp 10:38 sáng 23/11, đặt sang buổi tối để hai chiếc máy thay nhau.', 'small')],
  coffee: [p('Tối thứ bảy 12/12/2020, 20:05: ly cà phê đá Bánh Mì Kitchen đặt trước chiếc Lenovo đang khoá màn hình. Cạnh ly là cái vòng nước nó để lại.'),
    p('Chạm vào bàn lần nữa là sang 2 giờ sáng 18/1/2021.', 'small')],
  chess: [p('2 giờ sáng 18/1/2021: chiếc ThinkPad mở bàn cờ, trắng tới lượt đi, bạn bè trong mấy ô nhỏ bên cạnh. Từng quân đứng đúng ô như trong ảnh; người trong ô chỉ vẽ dáng, không mặt không tên.'),
    p('Chạm vào bàn lần nữa là về lại ly cà phê tối 12/12.', 'small')],
  day: [p('Ban ngày trên bàn là chiếc ThinkPad giữa hai loa, chuột xanh trên tấm lót. Buổi tối chạm vào bàn: có hôm là ly cà phê đá trước laptop (12/12), có hôm là ván cờ lúc 2 giờ sáng (18/1).')],
  cuoi: [p('3 giờ rưỡi sáng 3/3/2021: chiếc Lenovo mở trang trắng, điện thoại dựng vào loa đang gọi video, hai ổ cứng cắm dây, kéo, thước nhựa trong, bút, dây nhợ sau loa. Bàn đã xê ra xa cửa sổ hai mươi phân so với hồi tháng 11.'),
    p('Mỗi món đặt đúng chỗ đường nhìn của tấm ảnh chạm mặt bàn. Tất vắt trên lưng ghế nhựa; balô xanh rêu quay mặt trước ra; thùng rác nằm ở đầu bàn phía bếp, túi tuột khỏi một bên vành. Người trong cuộc gọi chỉ là một dáng mờ.', 'small')],
};
const DESK = {
  'toi-dau': [p('Tối mới tới bàn trắng còn trống: cái router wifi, điều khiển tivi, ổ cắm và chiếc khẩu trang anh vừa tháo ra (ảnh 19/11/2020). Balô có dây xanh dương dựng ở đầu bàn phía cửa sổ.'),
    p('Kệ đen trong góc chưa có gì. Gầm bàn để trống là đoán: tối đó không tấm nào nhìn thấy gầm bàn.', 'small')],
  'ngay-dau': [p('Tivi màn phẳng viền xám trên tay treo ngắn ở tường phải, hở tường chừng mười phân, đối diện giường. Ban ngày màn tắt soi cả cửa sổ: thấy mép rèm, thanh ngang và mấy mái nhà ngoài kia, đúng như trong ảnh trưa 22/11/2020.'),
    p('Trên bàn trắng: túi nilon trắng đục có cái hộp bên trong, chai nước, gói vàng, router, máy Switch cắm trong dock với hai tay cầm xanh đỏ, cục sạc và dây nhợ. Dưới bàn, trên tấm ván sát sàn: bao nilon trong to và cái giỏ mây đẩy vào sát tường, có cái hộp xanh dựng bên trong (ảnh 20/11). Trong góc cạnh rèm là kệ đen để hai quyển sách.')],
  'nam-moi': [p('Tivi trên tay treo ở tường phải, bàn trắng thấp bên dưới với router, túi nilon, máy Switch và dây nhợ.'),
    p('Từ tháng 12 tới hết tháng 1 không tấm nào chụp góc này, nên ở đây để như những ngày cuối tháng 11.', 'small')],
  cuoi: [p('Đầu tháng 3 bàn trắng đầy đồ: túi nilon xám và túi trong, khẩu trang, khăn giấy, tấm thẻ vàng, máy Switch với hai tay cầm gắn vào, dây sạc trắng quấn ngang (ảnh 3:33 sáng 3/3/2021). Giỏ mây kéo ra tới mép ván, trên vành vắt một cuộn dây đen.'),
    p('Tivi hôm đó được kéo ra khỏi tường thêm vài phân.', 'small')],
};
const BED_ = {
  'toi-dau': [p('Giường trải sẵn đón khách: ga xanh phủ kín, thả xuống quanh chân giường, bốn gối cùng màu chồng hai lớp, trước gối là hai khăn tắm trắng ngà, một chiếc gấp ba, một chiếc cuộn tròn. Giường 1,37 × 1,9 m, đầu quay về tường trái, không có thành giường.'),
    p('Theo ba tấm ảnh tối 19/11/2020. Nếp gấp còn hằn trên ga đọc từ chính tấm ảnh chụp dọc mặt giường.', 'small')],
  'ngay-dau': [p('Giường đệm 1,37 × 1,9 m, đầu quay về tường trái, không có thành giường: đệm trên bệ bọc vải kem chần ô, bên dưới có giường kéo; ga và vỏ gối xanh nhạt. Ở khe giữa giường và tủ quần áo có chiếc ghế gấp đen thứ hai gập lại, dựng tựa vào hông tủ. Giữa giường và cửa sổ là cái kệ gỗ hai ngăn chèn chéo cạnh cột và vali xanh đen của anh; cặp laptop đen dựng dưới sàn, trước giường.'),
    p('Ga trên bị hất về phía cửa sổ, phồng lên cạnh gối rồi dồn thành một dải dọc giường, khăn gấp để ở mép giường, như trưa 22/11/2020. Ga, gối, khăn, rèm và quần áo phơi là vải thả rơi bằng mô phỏng theo dáng trong ảnh; nếp nhăn trên mặt ga và ở phía chân giường đọc từ chính ánh sáng trong ba tấm ảnh hôm đó.', 'small')],
  'nam-moi': [p('Chiều 21/12/2020, 15:29, anh trải giấy tờ ra giường và ra mặt ghế gấp đen để chụp lại: một tờ kê gấp ba, mấy phiếu, một tờ đơn điền tay.'),
    p('Ở đây chỉ dựng là có giấy tờ nằm đó, thứ gì viết trên đó đều bỏ đi. Ga gối cả mùa này không tấm nào chụp rõ nên để như cuối tháng 11.', 'small')],
  cuoi: [p('Những tuần cuối giường thay ga nhạt màu. Tối 4/3/2021 anh trải chiếc áo thun đỏ ra xem, cạnh đó là máy chơi game cầm tay màu xanh trong hộp đựng.'),
    p('Mấy tấm 4/3 chụp sát nên chỗ đặt áo và hộp trên giường, cả đầu giường bên gối, là đoán.', 'small')],
};
const KITCHEN_ = {
  'toi-dau': [p('Bếp chữ L tủ trắng mặt đen ở cuối phòng, tối mới tới chưa có gì: chậu rửa ở góc, giá úp bát xanh, hộp dao và thớt xanh lá, ấm đun và nồi cơm điện, tủ lạnh nhỏ hai cửa, lò vi sóng trên kệ hở. Bếp từ để riêng ở đầu quầy sát tủ quần áo, dây quấn lại trên mặt kính. Tấm bàn gập màu đen ở đầu quầy còn buông xuống.'),
    p('Theo ảnh 18:59 tối 19/11/2020 chụp ngược từ cửa sổ về phía cửa, cửa ra vẫn còn hé.', 'small')],
  'ngay-dau': [p('Bếp chữ L tủ trắng mặt đen ở cuối phòng: chậu rửa ở góc, giá úp bát xanh, hộp dao và thớt xanh lá, ấm đun và nồi cơm điện, bếp từ dưới máy hút mùi; tủ lạnh nhỏ hai cửa màu xám đậm, lò vi sóng trên kệ hở phía trên. Tấm bàn gập màu đen ở đầu bàn bếp: ban ngày dựng lên thành bàn như trưa 22/11/2020, buổi tối buông xuống như tối anh mới đến.'),
    p('Cạnh chậu rửa là bữa trưa mua về ngày 23/11: hộp xốp cơm trứng, ly canh. Ly sinh tố xoài là tối thứ bảy 21/11.', 'small')],
  'nam-moi': [p('Tối 6/12/2020, 19:39: hộp quesadilla mua về để cạnh chậu rửa.'),
    p('Hộp mở ra sao và dưới nó là gì thì tấm ảnh không cho thấy hết: đoán. Phần còn lại của bếp như tháng 11.', 'small')],
  cuoi: [p('Tối 15/2/2021 là bát cháo gà trứng mua về, còn đặt trên chiếc túi đựng. Tối 4/3 là cốc mì cay chưa bóc trên tấm bàn gập, cạnh ổ cứng đỏ đang cắm dây.'),
    p('Vỏ hộp vẽ lại cho giống màu, không vẽ nhãn hiệu.', 'small')],
};

const NAME = { 'cua-so': 'Cửa sổ', ban: 'Bàn làm việc', tivi: 'Tivi', giuong: 'Giường', bep: 'Bếp' };
export function card(id, { hour, phase, extra } = {}) {
  if (!NAME[id]) return null; const at = BED_[phase] ? phase : 'ngay-dau', title = NAME[id];
  if (id === 'cua-so') return { title, body: [
    p('Cửa sổ nhìn ra hướng bắc-đông bắc, từ tầng 23. Bên phải là Avida Riala: ba tháp đã xong sọc xanh, tháp 4 đang cất nóc với hai cần cẩu, ban đêm có đèn đỏ trên đỉnh; tháp 5 mới lên phần đế. Phía dưới là Lahug, Apas dưới tán cây, mái tôn đủ màu; xa nữa là núi Cebu.'),
    p(WINDOW[at]), p(OUT, 'small'),
  ] };
  if (id === 'ban') return { title, body: at === 'nam-moi' ? (hour === 'toi' ? TABLE[extra === 'chess' ? 'chess' : 'coffee'] : TABLE.day) : TABLE[at] };
  return { title, body: { tivi: DESK, giuong: BED_, bep: KITCHEN_ }[id][at] };
}

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    p('Dựng từ ảnh anh chụp trong căn hộ, chia làm bốn giai đoạn: tối 19/11/2020 lúc mới tới; những ngày đầu (20 tới 30/11); tháng 12 và tháng 1; từ 28/1 tới hôm về 6/3/2021. Mỗi giai đoạn chỉ có đồ mà ảnh của những ngày đó cho thấy; chỗ nào không có ảnh thì để như những ngày đầu.'),
    p('Không có số đo nào của căn hộ: từ các đường thẳng của phòng và hơn ba nghìn điểm mà các ảnh cùng thấy, tính một lượt ra vị trí máy chụp của chín tấm, lấy mặt bếp cao 0,86 m làm thước, rồi đo từng món đồ trong hai, ba tấm có nó. Phòng rộng 3,07 m, từ cửa sổ tới tường bếp 5,4 m, trần 2,5 m; tường và đồ lớn sai chừng 2–3 cm, đồ nhỏ chừng 5 cm.'),
    ['ul', [
      'Thật theo ảnh: chỗ và dáng giường (đầu quay về tường trái, không có thành), kệ, vali, tủ quần áo, bếp chữ L với tủ lạnh nhỏ và lò vi sóng, tấm bàn gập, bàn trắng và tivi, kệ đen trong góc, bàn bầu dục, hai ghế gấp, ghế nhựa, ghế đen, thùng rác, giỏ mây, balô, đèn sáu chao đan, đèn tròn gần bếp, máy lạnh, rèm, khung cửa sổ, cột và dầm trần, hành lang dẫn ra cửa; đồ trên bàn, trên bếp, trên giường và áo phơi, mỗi món theo tấm ảnh có nó.',
      'Bàn ghế, thùng rác, balô của tối 19/11, trưa 22/11 và đêm 3/3 đứng ở ba chỗ khác nhau, đo riêng từ ảnh của từng hôm.',
      'Ảnh trong phòng được dùng làm chính bề mặt: gỗ cửa tủ, nếp ga, gối, khăn, túi nilon trên bàn trắng lấy từ ảnh ngày 22/11; cảnh ngoài cửa sổ từ ảnh và phim của anh.',
      'Bỏ đi: chữ trên giấy tờ, mặt và tên người trong hai cuộc gọi video, số trên nhãn laptop, nhãn hiệu trên vỏ hộp và quần áo.',
      'Đoán: phòng tắm (không thấy trong ảnh nào: chỉ có cánh cửa đóng bên hành lang), căn nào trên mặt tháp là căn của anh, chiều cao từng tầng, đồ ở những chỗ ảnh không rõ, chỗ để áo đỏ và hộp máy game trên giường tháng 3, giỏ mây sâu bao nhiêu, gầm bàn trắng tối mới tới.',
      'Ngoài cửa sổ: đặt đúng hướng máy chụp. Đoán: lá cây của khu rừng bên trái (phim chiều 24/11 chỉ thấy một mảng tối), trời buổi trưa ở nửa trái, và phần quá xa về bên trái. Kiểu hoạt hình thì là thành phố dựng theo OpenStreetMap, màu tường, mái và cây trong vườn là đoán.',
      'Ánh sáng: tính trước riêng cho từng giai đoạn, từ cửa sổ và từng cái đèn rồi dội qua các bức tường. Tối 19/11 chỉ có đèn tròn gần bếp và đèn hành lang; những tối khác thêm đèn chao đan vàng ấm. Ban ngày cân theo ba tấm ảnh trưa 22/11.',
    ]],
  ],
};

export function sayYear(year) {
  return year <= 2020 ? 'cuối 2020: mới tới, Avida Riala tháp 4 còn đang lên' : 'đầu 2021: tới 6/3 thì về';
}
