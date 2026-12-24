/* What the bright dots of the house say in each of its phases, and the list of what is real and what is guessed. A picture is named by its time, never by a file or a person. */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);

const SAN = {
  early: [p('Khoảng sân hở giữa nhà ngoài phố và phòng khách. Ánh sáng ban ngày của cả căn nhà xuống từ đây.'), p('Mấy chậu cây đặt theo ảnh những năm 2003–2005, vị trí là đoán.', 'dim')],
  bamboo: [p('Khóm trúc trồng trong bồn sát cửa, ngồi trong phòng nhìn qua kính là thấy.'), p('Khóm trúc có trong ảnh từ năm 2010; phần sân khuất khỏi ảnh là đoán.', 'dim')],
  rock: [p('Bể hòn non bộ, cây quất và mấy chậu cây treo dọc tường, nền lát gạch trắng.'), p('Theo ảnh chụp ngoài sân sau năm 2015.', 'dim')],
};
const C = {
  'cua': () => ['Lối vào', [p('Lối đi rộng chừng một mét, chạy dọc bên cửa hàng ngoài mặt phố vào tới sân.'), p('Ảnh gia đình không có tấm nào chụp trọn lối đi này. Chiều rộng lấy theo mặt nhà, chiều dài là đoán.', 'dim')]],
  'san': ph => ['Sân trời', ph === 'g2018' ? SAN.rock : ph === 'e2010' || ph === 'f2013' ? SAN.bamboo : SAN.early],
  'sofa': () => ['Bộ sofa vải', [p('Sofa nhung xanh đen kê vòng góc phòng, bàn sơn mài đen khảm trai, trên bày ấm chén và bánh mứt ngày Tết.'), p('Theo ảnh từ 1993 tới 2002.', 'dim')]],
  'ghe': ph => ['Bộ ghế gỗ', ph === 'd2008'
    ? [p('Trường kỷ gỗ sẫm, lưng chạm chữ Thọ, đệm ngồi thêu hoa; bàn kính trải khăn ren.'), p('Bộ ghế có trong ảnh từ khoảng 2005; cách kê ở đây theo ảnh Tết 2008 và 2009.', 'dim')]
    : [p('Vẫn bộ ghế gỗ chạm chữ Thọ, sau đợt sửa nhà chuyển sang kê sát tường bên kia, chỗ trước đó là bức tranh vườn hoa.'), p('Cách kê theo ảnh từ đầu năm 2010.', 'dim')]],
  'tranh': ph => ['Tranh vườn hoa', [p('Bức tranh lớn vẽ vườn tulip dưới hàng cây, dán kín mảng tường từ cột tới cuối phòng.'), ph === 'd2008' ? p('Tường dưới chân tranh đã bong vôi. Sau đợt sửa nhà cuối 2009 thì không còn tranh.') : p('Tranh có trong ảnh từ khoảng 1998 tới 2009.'), p('Tranh ở đây vẽ lại cho giống, không chép ảnh.', 'dim')]],
  'guong': () => ['Gương lớn', [p('Gương khung gỗ chạm treo nghiêng gần cửa, dưới là chiếc đôn gỗ đặt bình hoa. Gương treo nguyên chỗ này qua mọi năm có ảnh.')]],
  'ban-tho': ph => ['Bàn thờ', [p(ph === 'a1995' ? 'Tủ thờ gỗ sẫm kê ở góc trong cùng.' : 'Tủ thờ gỗ đen chạm lộng, kê giữa tường cuối phòng.'), p('Không vẽ ảnh thờ.', 'dim')]],
  'ban-an': ph => (ph >= 'e' ? ['Bàn ăn', [p('Bàn gỗ sẫm kê trong bếp, đủ chỗ cho cả nhà.'), p('Theo ảnh bữa cơm năm 2013. Món ăn chỉ là phỏng theo.', 'dim')]] : ['Bàn ăn', [p('Bàn mặt formica chân thép với mấy chiếc ghế gấp, kê ở nửa trong của phòng, đông người thì ăn ở đây.'), p('Theo ảnh mâm cơm những năm 1990 và đầu 2000. Món ăn chỉ là phỏng theo.', 'dim')]]),
  'may-tinh': () => ['Máy tính đầu tiên', [p('Khoảng 1999–2000 nhà bà có máy tính chạy Windows 98. Hồi đó chơi xếp bài, Line 98 và DYNA Blaster.'), p('Theo bài anh viết về 25 năm chơi máy tính. Không có ảnh chụp chiếc máy nên hình dáng và chỗ kê là đoán.', 'dim')]],
  'van-phong': () => ['Góc văn phòng', [p('Nửa ngoài của phòng kê hai bàn làm việc mặt trắng, hai máy tính màn hình dày, trên trần là quạt xanh.'), p('Theo ảnh năm 2004.', 'dim')]],
  'quay': () => ['Quầy gỗ', [p('Chiếc quầy gỗ sáng màu ngăn đôi phòng ở chỗ cột tường, trên nóc xếp mũ bảo hiểm.'), p('Theo ảnh Tết 2008 và 2009.', 'dim')]],
  'xe': ph => ['Xe máy', [p(ph === 'b1999' ? 'Xe máy dắt vào nhà, dựng ngay trước bức tranh.' : ph === 'd2008' ? 'Chiếc xe ga xanh dựng trước bức tranh.' : 'Xe máy dắt qua sân, dựng trong phòng.'), p('Không ghi biển số.', 'dim')]],
  'cay-tet': ph => ['Cây ngày Tết', [p(ph === 'a1995' || ph === 'g2018' ? 'Cây quất đặt cạnh cột tường.' : ph === 'b1999' ? 'Cành đào cắm cạnh cột tường.' : 'Cành đào cắm gần cửa, trên cao buộc mấy quả bóng bay.'), p(ph === 'f2013' ? 'Theo ảnh mùng 1 Tết 23/1/2012.' : 'Theo ảnh Tết của thời này.', 'dim')]],
  'tivi': ph => ['Tivi', [p(ph === 'g2018' ? 'Tivi màn hình phẳng trên tủ gỗ dưới gầm cầu thang.' : 'Tivi vỏ bạc màn hình dày, kê trên tủ gỗ dưới gầm cầu thang.'), p('Mảng tường cắt bậc phía sau có từ đợt sửa nhà cuối 2009.', 'dim')]],
  'thang': ph => ['Cầu thang', [p(ph >= 'e' ? 'Cầu thang lên tầng trên, lan can sắt uốn sơn kem, tay vịn gỗ.' : 'Cầu thang ở khoảng giữa phòng khách và bếp, lan can sắt uốn, tay vịn gỗ.'), p('Trong ảnh chỉ thấy vế đầu của thang; vế trên và chiếu nghỉ là đoán.', 'dim')]],
  'bep': ph => ['Bếp', ph >= 'e' ? [p('Tủ bếp gỗ sáng màu, tường ốp gạch trắng, bếp ga và tủ lạnh hai cánh.'), p('Theo ảnh năm 2013.', 'dim')] : [p('Bếp cũ ở trong cùng, có chạn gỗ và tủ lạnh hai cánh.'), p('Chỉ có vài tấm ảnh chụp thoáng qua góc này, phần lớn ở đây là đoán.', 'dim')]],
  'giuong': ph => ['Phòng trước, tầng trên', [p('Nền gạch bông xanh, cửa sổ song sắt trông xuống sân, tủ áo và tủ kính gỗ sẫm.'), p(ph >= 'e' ? 'Theo ảnh tháng 2/2018. Trong khung ảnh treo tường chỉ vẽ mảng màu, không vẽ mặt người.' : 'Gạch nền và tủ theo ảnh sau này; giường và cách kê hồi đó là đoán.', 'dim')]],
  'dong-ho': () => ['Đồng hồ cúc cu', [p('Đồng hồ cúc cu treo cạnh cửa, dưới là quả lắc hình quả thông.'), p('Theo ảnh những năm 2000–2005 chụp ở phòng sau.', 'dim')]],
};
/** what opens when a bright dot is touched */
export function card(id, { phase } = {}) { const c = C[id]; if (!c) return null; const [title, body] = c(phase || 'd2008'); return { title, body }; }

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    p('Phòng khách dựng theo ảnh gia đình. Kích thước tính từ hai tấm ảnh chụp dọc phòng: rộng 3,35 m, sâu 8,2 m, dầm cao 3,12 m.'),
    p('Đồ đạc, nền nhà, màu tường bày theo từng thời:'),
    ['ul', [
      '1993–1997: sofa vải, bàn sơn mài, bàn ăn gấp, nền xi măng xám.',
      '1998–2003: thêm bức tranh vườn hoa, tủ thờ chạm.',
      '2004–2007: nửa ngoài làm văn phòng.',
      '2008–2009: bộ ghế gỗ chạm, bàn kính, quầy gỗ.',
      '1–10/2010: sau đợt sửa nhà, có mảng tường cắt bậc dưới cầu thang.',
      '11/2010–2014: nền gạch trắng, bếp mới.',
      '2015–2018: sân có hòn non bộ, phòng tầng trên.',
    ]],
    p('Những chỗ còn đoán:'),
    ['ul', [
      'Lối vào, bề sâu của sân, vế trên của cầu thang: ảnh chỉ thấy từng phần.',
      'Bếp trước năm 2010 và cách kê đồ ở tầng trên trước 2018.',
      'Ngày đổi từ thời này sang thời kia: chỉ biết nằm giữa hai tấm ảnh gần nhau nhất.',
      'Nắng sáng và đèn tối: tính theo hướng nhà và chỗ treo đèn, không có ảnh chụp đúng giờ.',
    ]],
    p('Tranh, lịch, giấy khen trên tường đều vẽ lại, không có tên và mặt người.', 'dim'),
  ],
};
