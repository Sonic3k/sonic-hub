/* What the bright dots of the house say in each of its phases, and the list of what is real and what is guessed. A picture is named by its time, never by a file or a person. */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);

const SAN = {
  early: [p('Khoảng sân hở giữa nhà ngoài phố và phòng khách. Ánh sáng ban ngày của cả căn nhà xuống từ đây.'), p('Ảnh những năm này không có tấm nào chụp rõ sân: nền xi măng, vòi nước và mấy chậu cây là đoán.', 'dim')],
  tall: [p('Khoảng sân hở giữa nhà ngoài phố và phòng khách. Ngồi trong phòng nhìn qua kính cửa là thấy cây.'), p('Khóm cây cao sát cửa có trong ảnh Tết 2012. Chỗ đặt mấy chậu còn lại là đoán.', 'dim')],
  rock: [p('Góc sân đầy cây: chậu đỗ quyên, hòn non bộ trong bể đá, cây quất nhỏ, khóm cây cao trong chậu men, mấy chậu treo trên tường. Trên hòn non bộ có tháp bảy tầng, chiếc cầu, ông tiên, hai người đánh cờ và ông câu cá.'), p('Theo ảnh mùng 1 Tết 5/2/2019.', 'dim')],
};
const C = {
  'cua': () => ['Lối vào', [p('Lối đi rộng chừng một mét, chạy dọc bên cửa hàng ngoài mặt phố vào tới sân.'), p('Ảnh gia đình không có tấm nào chụp trọn lối đi này. Chiều rộng lấy theo mặt nhà; chiều dài, cánh cổng, công tơ điện và giá giày là đoán.', 'dim')]],
  'san': ph => ['Sân trời', ph === 'g2018' ? SAN.rock : ph === 'e2010' || ph === 'f2013' ? SAN.tall : SAN.early],
  'sofa': ph => ['Bộ sofa vải', [p(ph === 'a1995' ? 'Sofa vải xanh đen kê vòng góc phòng, lưng ghế may hai đường chỉ nổi. Bàn gỗ sơn đen, trên bày ấm chén, hộp trà và lọ cúc.' : 'Vẫn bộ sofa xanh đen. Bàn đã đổi sang chiếc mặt khảm ô trám nhỏ, có tầng dưới để khay chén.'), p(ph === 'a1995' ? 'Theo ảnh từ 1993 tới 1996.' : 'Theo ảnh hè 1998, Tết 1999 và Tết 2002.', 'dim')]],
  'ghe': ph => ['Bộ ghế gỗ', {
    d2008: [p('Trường kỷ gỗ sẫm ba ô lưng chạm chữ Thọ, hai ghế đơn, đệm ngồi đỏ dệt hoa; bàn kính trải tấm ren, dưới là giá để báo.'), p('Cách kê theo ảnh từ tháng 2/2008 tới Tết 2009.', 'dim')],
    f2013: [p('Tết 2012, trường kỷ kê ngang phòng, quay lưng ra cửa để cả nhà ngồi chụp ảnh. Tết 2014 cũng kê như vậy.'), p('Theo ảnh ngày 23/1/2012 và 2/2/2014. Chỗ của hai ghế đơn là đoán.', 'dim')],
    g2018: [p('Bộ ghế kê dọc tường, cạnh đó là chiếc bàn tròn thấp phủ tấm ren móc.'), p('Cách kê theo ảnh tháng 8/2013; sau đó không có ảnh nào chụp cả phòng khách.', 'dim')],
  }[ph] || [p('Sau đợt sửa nhà, bộ ghế chuyển sang kê sát bức tường trước đó là tranh vườn hoa.'), p('Theo ảnh ngày 1/1/2010: trên bàn là tờ áp phích đỏ vừa mở, trên tủ còn mấy chai rượu.', 'dim')]],
  'tranh': ph => ['Tranh vườn hoa', [p('Tấm ảnh lớn chụp một vườn tulip dưới rừng cây, dán kín mảng tường từ cột tới cuối phòng. Cả nhà hay đứng trước đây chụp ảnh.'), ph === 'b1999' ? p('Có trong ảnh từ tháng 10/1998.') : p('Tường dưới chân tranh đã ố và bong vôi. Sau đợt sửa nhà cuối 2009 thì không còn tranh.'), p('Tranh ở đây là một khu vườn dựng 3D rồi vẽ ra cho giống, không chép ảnh.', 'dim')]],
  'guong': ph => ['Gương lớn', [p('Gương khung gỗ chạm treo nghiêng ở tường bên phải lối vào, trên đỉnh chạm chùm hoa quả. Gương treo nguyên chỗ này qua mọi năm có ảnh.'), p(ph === 'f2013' ? 'Tết 2012 cành đào rừng che gần kín gương.' : ph === 'g2018' ? 'Trước gương là cây quất, theo ảnh Tết 2014.' : 'Cạnh gương là chiếc đôn gỗ năm chân đặt bình hoa.')]],
  'ban-tho': ph => ph === 'a1995' ? ['Tủ gỗ cuối phòng', [p('Chiếc tủ gỗ sẫm cao kê ở góc trong cùng, ngày Tết bày mâm quả và lọ hoa bên trên.'), p('Theo ảnh những năm 1995–1996. Không vẽ ảnh thờ.', 'dim')]] : ['Tủ chè', [p('Tủ gỗ đen chạm lộng dài gần hết bức tường cuối phòng, trên bày giỏ quà, mâm ngũ quả, lọ hoa và kệ rượu.'), p('Theo ảnh Tết 1999 và lễ mừng thọ năm 2002. Từ khoảng 2004 không thấy tủ trong ảnh nữa. Không vẽ ảnh thờ.', 'dim')]],
  'lich': ph => ['Tường cuối phòng', [p('Tủ chè đã chuyển đi, tường chỉ còn tờ lịch bloc treo giữa. Góc tường giáp tranh bong một mảng vôi.'), p(ph === 'c2004' ? 'Theo ảnh cả nhà chụp ngày 19/10/2004, nên tờ lịch để số 19.' : 'Theo ảnh 2008 và 2009.', 'dim')]],
  'ban-an': ph => (ph >= 'e' ? ['Bàn ăn', [p('Bàn gỗ sẫm mặt kính, ghế băng bọc da lưng cao kê sát tường. Đông người thì mở thêm mặt bàn đá tròn, ngày thường dựng ở chân cầu thang.'), p('Theo ảnh các bữa cơm Tết 2013. Món ăn bày theo ảnh, số lượng là phỏng theo.', 'dim')]] : ['Bàn ăn', [p(ph === 'a1995' ? 'Bàn mặt trắng chân thép uốn với sáu chiếc ghế gấp bọc giả da mận chín, kê ở nửa trong của phòng.' : 'Bàn mặt trắng với mấy chiếc ghế gấp bọc đen, kê trước tủ chè. Đông người thì cả nhà ăn ở đây.'), p(ph === 'a1995' ? 'Theo ảnh ngày 23/4/1995. Món ăn chỉ là phỏng theo.' : 'Theo ảnh lễ mừng thọ năm 2002. Món ăn chỉ là phỏng theo.', 'dim')]]),
  'may-tinh': () => ['Máy tính đầu tiên', [p('Khoảng 1999–2000 nhà bà có máy tính chạy Windows 98. Hồi đó chơi xếp bài, Line 98 và DYNA Blaster.'), p('Theo bài anh viết về 25 năm chơi máy tính. Không có ảnh chụp chiếc máy nên hình dáng và chỗ kê là đoán.', 'dim')]],
  'van-phong': () => ['Góc văn phòng', [p('Nửa ngoài của phòng thành chỗ làm việc: chiếc bàn mặt trắng để hộp trà với xấp giấy, chiếc hộp thép đen viền sáng để màn hình, điện thoại và con vật mạ vàng, bên cạnh là thùng máy còn hở khe ổ đĩa.'), p('Theo ảnh ngày 19/10/2004. Chiếc bàn sát tường gần cửa là đoán.', 'dim')]],
  'quay': () => ['Quầy gỗ', [p('Chiếc quầy sáng màu ngăn đôi phòng ở chỗ cột tường, trên nóc xếp mũ bảo hiểm, chai rượu và hộp quà.'), p('Theo ảnh tháng 2/2008 và Tết 2009.', 'dim')]],
  'xe': ph => ['Xe máy', [p(ph === 'b1999' ? 'Chiếc xe số màu sẫm có giỏ trước, dắt vào nhà dựng ngay trước bức tranh.' : ph === 'd2008' ? 'Chiếc xe số màu xanh sọc cam dựng trước bức tranh. Có tấm ảnh em bé đội mũ bảo hiểm ngồi trên xe.' : 'Chiếc xe xanh dắt qua sân, dựng sát tường gần cửa.'), p('Không ghi biển số.', 'dim')]],
  'cay-tet': ph => ['Cây ngày Tết', [p({ a1995: 'Cây quất đặt cạnh cột tường, quấn dây kim tuyến.', b1999: 'Cành đào cắm trong bình đặt cạnh cột tường.', g2018: 'Cây quất đặt dưới chân gương.' }[ph] || 'Cành đào rừng mốc trắng gần như chưa nở, uốn vòng qua cửa, quấn dây kim tuyến và treo đèn lồng nhỏ. Trên cột buộc chùm bóng bay.'), p({ a1995: 'Theo ảnh Tết 1995.', b1999: 'Theo ảnh mùng 1 Tết 16/2/1999.', g2018: 'Theo ảnh Tết 2014.' }[ph] || 'Theo ảnh mùng 1 Tết 23/1/2012.', 'dim')]],
  'tivi': ph => ['Tivi', [p({ e2010: 'Tivi vỏ bạc màn hình dày kê trên kệ kính, dưới là tủ gỗ dài, ngay chân cầu thang.', f2013: 'Vẫn chiếc tivi vỏ bạc, ba bình hoa bày quanh: loa kèn, hoa hồng lụa trong quả cầu tím và bó hồng đỏ.' }[ph] || 'Tivi màn hình phẳng trên chiếc tủ gỗ cũ.'), p({ e2010: 'Mảng tường cắt bậc phía sau có từ đợt sửa nhà cuối 2009.', f2013: 'Hoa theo ảnh ngày 16/2/2013.' }[ph] || 'Tivi phẳng ở tầng dưới là đoán theo chiếc ở phòng bà ngoại.', 'dim')]],
  'thang': ph => ['Cầu thang', [p(ph >= 'e' ? 'Đợt sửa nhà cuối 2009 cắt bức tường che thành ba bậc, từ phòng khách nhìn thấy cầu thang: bậc đá xám, lan can sắt uốn sơn kem, tay vịn gỗ sẫm.' : 'Cầu thang nằm sau bức tường cuối phòng, chỉ thấy qua ô thoáng trên cao.'), p(ph >= 'e' ? 'Ảnh thấy vế dưới và gầm vế trên. Bốn bậc chéo ở chỗ quành là suy ra từ chỗ đứng của chiếc tủ trên đầu thang; vế lên tầng 3 là đoán.' : 'Lan can và bậc thang vẽ theo ảnh từ năm 2010; trước đó không có ảnh.', 'dim')]],
  'bep': ph => ['Bếp', ph >= 'e' ? [p('Tủ bếp gỗ thông, mặt đá, tường ốp gạch trắng khổ lớn; bếp ga âm, lò vi sóng, tủ lạnh hai cánh màu ghi trên để chiếc chậu inox. Cửa sổ song sắt trông ra bức tường hồng nhà bên.'), p('Theo ảnh các bữa cơm Tết 2013.', 'dim')] : [p('Bếp cũ ở trong cùng, có bệ xi măng, chạn gỗ và tủ lạnh hai cánh.'), p('Chỉ có vài tấm ảnh chụp thoáng qua góc này, phần lớn ở đây là đoán.', 'dim')]],
  'phong-ba': ph => ['Tầng 2: phòng bà ngoại', ph >= 'e' ? [p('Lên cầu thang rẽ trái. Nền gạch bông xanh, cửa sổ song sắt trông ra phía sau, giường trải tấm hoa anh túc, ghế gỗ uốn đệm sẫm. Trong góc là tủ áo ba cánh, trên nóc chất va li và túi.'), p((ph === 'g2018' ? 'Theo ảnh chiều 30 Tết, 15/2/2018.' : 'Bày theo ảnh ngày 15/2/2018; những năm này không có ảnh chụp trong phòng.') + ' Bức tường bên giường không có trong ảnh, chiếc quạt với tờ lịch treo ở đó là đoán.', 'dim')] : [p('Lên cầu thang rẽ trái. Nền gạch bông xanh, kệ trắng dọc tường cạnh cửa, tủ thấp bày mấy chiếc hộp, tấm phản trải chiếu kê sát tường cho khách ngồi.'), p(ph === 'b1999' ? 'Theo mấy tấm ảnh năm 2003. Chỗ kê giường lớn và tủ gương là đoán.' : 'Bày theo ảnh năm 2003. Chỗ kê giường lớn và tủ gương là đoán.', 'dim')]],
  'tu-kinh': () => ['Tủ kính và tivi', [p('Tủ gỗ thấp nửa kính nửa gỗ, trong bày ly cốc với lọ sứ, gầm tủ để hộp giấy và sách báo. Trên tủ là tivi đang chờ đĩa, trên tường là khung ảnh lớn của gia đình.'), p('Theo ảnh chiều 30 Tết, 15/2/2018. Trong khung chỉ vẽ những nhóm người mờ, không có mặt ai.', 'dim')]],
  'ke-sach': () => ['Kệ trắng cạnh cửa', [p('Kệ chạy dọc tường: ấm bạc, khung ảnh, hộp, sách, trên nóc là chồng giấy. Cánh cửa kính vòm mở ra treo hai tờ lịch, một tờ in cây thông bonsai.'), p('Theo ảnh năm 2003.', 'dim')]],
  'dong-ho': () => ['Đồng hồ cúc cu', [p('Đồng hồ cúc cu gỗ sẫm chạm lá, dưới là hai quả lắc hình quả thông. Cạnh cửa còn tấm bảng nhỏ gắn nhiệt kế và công tắc.'), p('Theo ảnh năm 2003.', 'dim')]],
  'ban-ong': () => ['Bàn làm việc', [p('Bàn gỗ một ngăn kéo: khay ấm chén, lịch để bàn, tầng dưới xếp sách với chai lọ. Bên cạnh là ghế lưng cao, ghế nhựa đỏ, trên tường treo tờ lịch.'), p('Theo một tấm ảnh năm 2000. Ảnh không cho biết là phòng nào, đặt ở đây là đoán.', 'dim')]],
  'tu-den': () => ['Tủ áo đen', [p('Tủ áo gỗ đen đầu vòm đứng ở đầu cầu thang, bên lối đi từ phòng bà ngoại sang phòng ngủ dài. Nóc tủ chất túi, phủ tấm ni lông.'), p('Theo bốn tấm ảnh năm 2003 chụp từ phòng bà ngoại nhìn qua cửa.', 'dim')]],
  'phong-dai': ph => ['Tầng 2: phòng ngủ dài', ph >= 'e' ? [p('Lên cầu thang rẽ phải. Phòng dài bằng cả phòng khách bên dưới, cuối phòng là cửa ra ban công và cửa sổ kính hoa. Giường trải ga đỏ kê trong góc, trước nó là chiếc giường thấp vắt chăn vàng, tấm nệm dựng sát tường, sàn trải thảm xốp in vân gỗ.'), p((ph === 'g2018' ? 'Theo hai tấm ảnh ngày 3/1/2016.' : 'Bày theo hai tấm ảnh ngày 3/1/2016; những năm này không có ảnh.') + ' Tủ áo, tủ thấp và quạt ở nửa phòng gần cầu thang là đoán.', 'dim')] : [p('Lên cầu thang rẽ phải. Phòng dài bằng cả phòng khách bên dưới, cuối phòng là cửa ra ban công và cửa sổ kính hoa. Giường kê trong góc, sát tường dựng một tấm nệm hoa đỏ.'), p((ph === 'b1999' ? 'Theo một tấm ảnh năm 2003.' : 'Bày theo một tấm ảnh năm 2003; những năm này không có ảnh.') + ' Nửa phòng gần cầu thang là đoán.', 'dim')]],
  'chieu': () => ['Thảm và chiếu', [p('Hai tấm thảm xám với chiếc chiếu cói kẻ sọc trải kín giữa phòng làm chỗ cho trẻ con chơi: cây đàn nhựa, mấy khối màu, hộp đồ chơi, chiếc cốc xanh.'), p('Theo ảnh hai em nhỏ ngồi chơi năm 2003.', 'dim')]],
  'tivi-tren': () => ['Tivi của bọn trẻ', [p('Tivi đời cũ kê trên bàn gỗ sẫm, quay chéo ra giữa phòng để cả đám ngồi dưới sàn cùng xem. Trên nóc là hai con mèo sứ.'), p('Theo ảnh ngày 3/1/2016. Phim hoạt hình trên màn hình là tự vẽ.', 'dim')]],
  'ban-cong': ph => ['Cửa ra ban công', [p(ph >= 'e' ? 'Cánh cửa gỗ mở ra ngoài, bên trong là cửa sắt song dọc. Ban công nhìn xuống sân trời: bệ xi măng thấp, lan can sắt sơn kem.' : 'Cánh cửa gỗ mở ra ngoài, bên trong là khung cửa sắt. Ban công nhìn xuống sân trời: bệ xi măng thấp, lan can sắt sơn kem.'), p('Ảnh năm 2003 chỉ thấy khung sắt với một thanh ngang, ảnh năm 2016 đã có song dọc; đổi năm nào thì không rõ. Bề sâu của ban công là đoán.', 'dim')]],
  'san-vuon': () => ['Tầng 3: sân vườn', [p('Lên thêm một tầng, rẽ trái là sân vườn: gạch đỏ đã bạc, trụ xi măng đặt chậu lan, chậu sứ hai cành, thiên môn đông, chân chim, cây lớn dựa cọc tre. Ngoài lan can là bồn nước inox và dãy nhà vàng cửa chớp nâu.'), p('Theo một tấm ảnh chụp khoảng năm 2003, dùng cho mọi thời. Phần sân khuất khỏi ảnh là đoán.', 'dim')]],
  'phong-nho': () => ['Tầng 3: phòng ngủ nhỏ', [p('Lên cầu thang tầng 3 rẽ phải là một phòng ngủ nhỏ.'), p('Chưa có tấm ảnh nào chụp phòng này. Kích thước, cửa sổ, giường, bàn và tủ vải đều là đoán.', 'dim')]],
};
/** what opens when a bright dot is touched */
export function card(id, { phase } = {}) { const c = C[id]; if (!c) return null; const [title, body] = c(phase || 'd2008'); return { title, body }; }

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    p('Phòng khách dựng theo ảnh gia đình. Kích thước tính từ hai tấm ảnh chụp dọc phòng: rộng 3,35 m, sâu 8,2 m, dầm cao 3,12 m.'),
    p('Đồ đạc, nền nhà, màu tường bày theo từng thời:'),
    ['ul', [
      '1993–1997: sofa vải, bàn gỗ sơn đen, bàn ăn gấp, nền đá xám.',
      '1998–2003: thêm tranh vườn hoa và tủ chè chạm.',
      '2004–2007: nửa ngoài làm văn phòng, theo ảnh 19/10/2004.',
      '2008–2009: bộ ghế gỗ chạm, quầy gỗ, xe máy trước tranh.',
      '1–10/2010: sau đợt sửa nhà, tường cắt bậc, theo ảnh 1/1/2010.',
      '11/2010–2014: nền gạch trắng, bếp mới, Tết 2012 và 2013.',
      '2015–2018: sân có hòn non bộ, phòng ngủ dài theo ảnh 3/1/2016, phòng bà ngoại theo ảnh 15/2/2018.',
    ]],
    p('Hai tầng trên xếp theo lời kể: tầng 2 rẽ trái là phòng bà ngoại, rẽ phải là phòng ngủ dài; tầng 3 rẽ trái là sân vườn, rẽ phải là một phòng ngủ nhỏ. Kích thước hai phòng tầng 2 tính từ ảnh năm 2003, 2016 và 2018.'),
    p('Những chỗ còn đoán:'),
    ['ul', [
      'Lối vào, bề sâu của sân, cầu thang từ chỗ quành trở lên: ảnh chỉ thấy từng phần.',
      'Bếp trước năm 2010; sân trước năm 2012.',
      'Phòng khách sau năm 2014: đồ đạc giữ như những ảnh cuối, tivi phẳng là đoán.',
      'Tầng 2 ngoài các năm 2003, 2016 và 2018: bày theo những ảnh gần nhất. Nửa phòng ngủ dài phía cầu thang và bề sâu ban công không có trong ảnh.',
      'Phòng ngủ nhỏ ở tầng 3: chưa có ảnh nào. Sân vườn chỉ có một tấm, chụp khoảng năm 2003.',
      'Ngày đổi từ thời này sang thời kia: chỉ biết nằm giữa hai tấm ảnh gần nhau nhất.',
      'Nắng sáng và đèn tối: tính theo hướng nhà và chỗ treo đèn, không có ảnh chụp đúng giờ.',
    ]],
    p('Một phòng có thể gộp đồ của mấy lần chụp trong cùng một thời, như cành đào Tết 2012 với hoa Tết 2013.'),
    p('Tranh, lịch, khung ảnh trên tường đều vẽ lại, không có tên và mặt người.', 'dim'),
  ],
};
