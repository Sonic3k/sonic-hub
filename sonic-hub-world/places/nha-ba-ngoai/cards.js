/* What the bright dots of the house say in each of its phases, and the list of what is real and what is guessed. A picture is named by its time, never by a file or a person. */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);

const SAN = {
  early: [p('Khoảng sân hở giữa nhà ngoài phố và phòng khách. Ánh sáng ban ngày của cả căn nhà xuống từ đây.'), p('Ảnh những năm này không có tấm nào chụp rõ sân: nền xi măng, vòi nước và mấy chậu cây là đoán.', 'dim')],
  tall: [p('Khoảng sân hở giữa nhà ngoài phố và phòng khách. Ngồi trong phòng nhìn qua kính cửa là thấy cây.'), p('Khóm cây cao sát cửa có trong ảnh Tết 2012. Chỗ đặt mấy chậu còn lại là đoán.', 'dim')],
  rock: [p('Góc sân đầy cây: chậu đỗ quyên, hòn non bộ trong bể đá, cây quất nhỏ, khóm trúc mây trong chậu men, mấy chậu treo trên tường. Trên hòn non bộ có tháp bảy tầng, chiếc cầu, ông tiên, hai người đánh cờ và ông câu cá.'), p('Theo ba tấm ảnh sáng mùng 1 Tết 5/2/2019. Chỗ của từng chậu và bề rộng sân đo theo mạch gạch nền.', 'dim')],
};
const C = {
  'cua': () => ['Lối vào', [p('Lối đi rộng chừng một mét, chạy dọc bên cửa hàng ngoài mặt phố vào tới sân.'), p('Ảnh gia đình không có tấm nào chụp trọn lối đi này. Bề rộng tính từ ảnh chụp ngoài sân; chiều dài, cánh cổng, công tơ điện và giá giày là đoán.', 'dim')]],
  'san': ph => ['Sân trời', ph === 'g2018' ? SAN.rock : ph === 'e2010' || ph === 'f2013' ? SAN.tall : SAN.early],
  'sofa': ph => ['Bộ sofa vải', ph === 'a1995' ? [p('Sofa vải xanh đen kê vòng góc phòng, lưng ghế may hai đường chỉ nổi. Trên chiếc bàn sơn đen có hộp trà, bình cúc trắng, khay kẹo đỏ, mấy chiếc tách.'), p('Theo bốn tấm ảnh chụp cùng một buổi, ngày 3/3/1996.', 'dim')]
    : [p('Vẫn bộ sofa xanh đen, hôm tiệc mừng thọ đẩy ra gần cửa lấy chỗ kê bàn. Bàn nước đã đổi sang chiếc mặt khảm ô trám nhỏ, có tầng dưới để khay chén.'), p('Theo hai tấm ảnh năm 2002. Bức tranh hai con hạc trên tường có trong ảnh từ năm 1998.', 'dim')]],
  'hoa': () => ['Bàn hoa', [p('Bàn mặt trắng chân thép uốn, thu ngắn rồi đẩy sát lưng ghế để bày hoa: bình sứ hai quai cắm phi yến, hoa rum và hoa hồng, lọ tulip, lọ cẩm chướng buộc ren trắng.'), p('Từng bông đặt theo chỗ của nó trong ảnh ngày 3/3/1996. Bữa cơm ngày 23/4/1995 cũng chiếc bàn này kéo dài ra ở nửa trong của phòng.', 'dim')]],
  'ghe': ph => ['Bộ ghế gỗ', {
    c2004: [p('Trường kỷ gỗ sẫm ba ô lưng chạm chữ Thọ kê dọc tường, hai ghế đơn ở hai đầu, bàn kính trải tấm ren.'), p('Theo một tấm ảnh năm 2005; chỗ kê lấy theo ảnh năm 2008 và 2009.', 'dim')],
    d2008: [p('Trường kỷ gỗ sẫm ba ô lưng chạm chữ Thọ kê dọc tường, hai ghế đơn ở hai đầu, đệm đỏ dệt hoa. Bàn kính trải tấm ren, dưới là giá để báo.'), p('Cách kê đo từ ảnh ngày 24/2 và 15/4/2008, 14/2/2009.', 'dim')],
    f2013: [p('Trường kỷ và một ghế đơn kê dọc tường, ghế đơn thứ hai quay lưng ra cửa. Bên kia bàn là hai chiếc đôn da đen, cạnh bàn có chiếc đôn tròn phủ ren móc.'), p('Cách kê đo từ ảnh Tết 23/1/2012 và mấy tấm năm 2013.', 'dim')],
    g2018: [p('Trường kỷ và một ghế đơn kê dọc tường, ghế đơn thứ hai quay lưng ra cửa. Cạnh bàn có chiếc đôn tròn phủ ren móc, trên để hộp gỗ đỏ.'), p('Cách kê đo từ bốn tấm ảnh ngày 11/8/2013. Sau 2013 không có ảnh nào chụp phòng khách nên để nguyên như vậy.', 'dim')],
  }[ph] || [p('Sau đợt sửa nhà, bộ ghế chuyển sang kê sát bức tường trước đó là tranh vườn hoa, gần chỗ để tivi.'), p('Theo ảnh ngày 1/1/2010: trên bàn là tờ áp phích đỏ vừa mở, trên tủ còn mấy chai rượu.', 'dim')]],
  'tranh': ph => ['Tranh vườn hoa', [p('Tấm ảnh lớn chụp một vườn tulip dưới rừng cây, dán kín mảng tường từ cột tới cuối phòng: dài bốn mét, cao gần hai mét rưỡi. Cả nhà hay đứng trước đây chụp ảnh.'), ph === 'b1999' ? p('Có trong ảnh từ tháng 10/1998.') : p('Tường dưới chân tranh đã ố và bong vôi. Sau đợt sửa nhà cuối 2009 thì không còn tranh.'), p('Tranh ở đây là một khu vườn dựng 3D rồi vẽ ra cho giống, không chép ảnh.', 'dim')]],
  'guong': ph => ['Gương lớn', [p('Gương khung gỗ chạm treo nghiêng ở tường bên trái khi bước vào, trên đỉnh chạm chùm hoa quả. Gương treo nguyên chỗ này qua mọi năm có ảnh.'), p(ph === 'f2013' ? 'Tết 2012 cây đào rừng đứng ngay trước gương.' : ph === 'g2018' ? 'Tường dưới chân gương bong từng mảng vôi, như trong ảnh tháng 9/2013.' : ph === 'e2010' ? 'Cạnh gương là chiếc ghế thép mặt đỏ, theo ảnh ngày 11/4/2010.' : 'Cạnh gương là chiếc đôn gỗ năm chân đặt bình hoa.')]],
  'ban-tho': ph => ph === 'a1995' ? ['Tủ gỗ cuối phòng', [p('Chiếc tủ gỗ sẫm cao hơn mét rưỡi kê ở góc trong cùng, trên nóc bày mâm quả và lọ hoa.'), p('Theo ảnh ngày 23/4/1995. Không vẽ ảnh thờ.', 'dim')]] : ['Tủ chè', [p('Tủ gỗ đen chạm lộng dài gần hai mét ở cuối phòng, trên bày giỏ quà bọc giấy bóng, mâm ngũ quả, lọ phi yến và hai chai rượu trong quai mây.'), p('Theo ảnh Tết 1999 và tiệc mừng thọ năm 2002. Năm 2004 không thấy tủ trong ảnh nữa. Không vẽ ảnh thờ.', 'dim')]],
  'lich': ph => ['Tường cuối phòng', [p('Tủ chè đã chuyển đi, tường chỉ còn tờ lịch bloc treo giữa và ô thoáng song sắt trên cao. Góc tường giáp tranh bong một mảng vôi.'), p(ph === 'c2004' ? 'Theo ảnh cả nhà chụp ngày 19/10/2004, nên tờ lịch để số 19.' : 'Theo ảnh 2008 và 2009.', 'dim')]],
  'ban-an': () => ['Bàn tiệc', [p('Bàn mặt trắng chân thép uốn kéo dài hết cỡ, mấy chiếc ghế gấp bọc đen kê quanh, ngay trước tủ chè.'), p('Theo ảnh tiệc mừng thọ năm 2002. Món ăn chỉ là phỏng theo.', 'dim')]],
  'may-tinh': () => ['Máy tính đầu tiên', [p('Khoảng 1999–2000 nhà bà có máy tính chạy Windows 98. Hồi đó chơi xếp bài, Line 98 và DYNA Blaster.'), p('Chiếc bàn trắng quay lưng ra phòng, lưng màn hình và chiếc loa đen có trong ảnh tiệc mừng thọ năm 2002. Mặt trước của máy không có ảnh nên là đoán.', 'dim')]],
  'van-phong': () => ['Góc để giấy tờ', [p('Ở nửa trong của phòng có chiếc bàn trắng để hộp trà, túi len với xấp giấy; sát tường là hộp thép đen viền sáng, trên để màn hình, điện thoại và con vật mạ vàng, bên cạnh là thùng máy còn hở khe ổ đĩa.'), p('Theo ba tấm ảnh ngày 19/10/2004.', 'dim')]],
  'quay': () => ['Quầy gỗ', [p('Chiếc quầy sáng màu kê ngay sau lưng ghế, ngăn đôi phòng ở chỗ cột tường, trên nóc xếp mũ bảo hiểm, chai rượu và hộp quà.'), p('Theo ảnh ngày 24/2/2008 và 14/2/2009.', 'dim')]],
  'xe': ph => ['Xe máy', [p(ph === 'd2008' ? 'Chiếc xe số màu xanh sọc cam dựng trước bức tranh. Có tấm ảnh em bé đội mũ bảo hiểm ngồi trên xe.' : ph === 'e2010' ? 'Chiếc xe màu ghi trắng dắt qua sân, dựng sát tường gần cửa.' : 'Chiếc xe xanh dắt qua sân, dựng sát tường gần cửa.'), p('Không ghi biển số.', 'dim')]],
  'cay-tet': ph => ph === 'b1999' ? ['Cây cảnh Tết', [p('Cây thế nhỏ trong chậu sứ xanh trắng đặt cạnh cột tường, cành trơ vừa nhú nụ.'), p('Từng cành vẽ theo ảnh mùng 1 Tết 16/2/1999.', 'dim')]] : ['Cây đào rừng', [p('Cây đào rừng mốc trắng gần như chưa nở, cành lớn vươn ngang trước cửa, quấn dây kim tuyến, treo nơ đỏ, đèn lồng nhỏ và tấm thiệp chúc Tết. Chậu men phủ vải đỏ, đứng trên ghế trải sa tanh vàng.'), p('Các cành lớn dựng theo ảnh mùng 1 Tết 23/1/2012 chụp từ hai phía. Cành nhỏ là tự vẽ thêm.', 'dim')]],
  'tivi': ph => ['Tivi', [p({ e2010: 'Tivi vỏ bạc màn hình dày kê trên tủ gỗ dài, ngay chân cầu thang.', f2013: 'Vẫn chiếc tivi vỏ bạc, ba bình hoa bày quanh: loa kèn, hồng nhỏ trong quả cầu tím và bó hồng đỏ.' }[ph] || 'Vẫn chiếc tivi vỏ bạc trên tủ gỗ dài, bên cạnh là bình men rạn.'), p({ e2010: 'Mảng tường cắt bậc phía sau có từ đợt sửa nhà cuối 2009.', f2013: 'Hoa theo ảnh ngày 16/2/2013.' }[ph] || 'Theo ảnh năm 2013. Những năm sau có đổi tivi hay không thì không rõ.', 'dim')]],
  'thang': ph => ['Cầu thang', [p(ph >= 'e' ? 'Đợt sửa nhà cuối 2009 cắt bức tường che thành ba bậc, từ phòng khách nhìn thấy cầu thang: bậc đá xám, lan can sắt uốn sơn kem, tay vịn gỗ sẫm.' : 'Cầu thang nằm sau bức tường cuối phòng, chỉ thấy qua ô thoáng trên cao.'), p(ph >= 'e' ? 'Ảnh thấy vế dưới, trụ tay vịn và gầm vế trên; độ dốc đo theo tay vịn. Bốn bậc chéo ở chỗ quành và cả vế lên tầng 3 là đoán.' : 'Lan can và bậc thang vẽ theo ảnh từ năm 2010; trước đó không có ảnh.', 'dim')]],
  'phong-an': ph => ['Phòng ăn', ph >= 'e' ? [p('Phòng trong cùng là phòng ăn, một bên tường kê bếp. Bàn gỗ sẫm với ghế lưng nan kê giữa phòng, hàng ghế nữa sát tường. Cửa sổ song sắt trông ra bức tường hồng nhà bên, cánh cửa bên cạnh mở ra khoảng hở phía sau.'), p('Đo từ mười hai tấm ảnh các bữa cơm Tết 9/2 và 16/2/2013, 16/2/2014, lấy viên gạch ốp 25 × 40 cm làm thước. Món ăn bày theo ảnh, số lượng là phỏng theo.', 'dim')]
    : [p('Phòng trong cùng là phòng ăn: tường xanh vàng nhạt, bàn gỗ sẫm, tủ lạnh xanh nhạt cạnh cửa sổ, tủ thấp để lọ thủy tinh xanh với phích nước.'), p('Trước năm 2010 chỉ có ba tấm ảnh ngày 19/10/2004 chụp thoáng qua cửa thấy phòng này. Bàn ghế lấy theo ảnh 2013. Mảng tường phía bếp không ảnh nào thấy nên để trống.', 'dim')]],
  'bep': () => ['Bếp trong phòng ăn', [p('Tủ gỗ thông trên và dưới, mặt đá, tường ốp gạch trắng khổ lớn; bếp ga, lò vi sóng, tủ lạnh màu ghi trên để chiếc chậu inox.'), p('Đo từ ảnh các bữa cơm Tết 2013 và 2014.', 'dim')]],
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
    p('Nhà dựng theo ảnh gia đình. Với mỗi tấm, tìm chỗ đứng của máy ảnh trước, rồi đo tường, cửa và đồ đạc qua tấm ảnh đó. Phòng khách rộng 3,01 m, sâu 8,07 m, tới chân gờ trần 3,05 m; phòng ăn dài 4,9 m. Chỗ của đồ đạc sai chừng 10 cm.'),
    p('Đồ đạc, nền nhà, màu tường bày theo từng thời:'),
    ['ul', [
      '1993–1997: theo bốn tấm ảnh chiều 3/3/1996.',
      '1998–2003: theo ảnh tiệc mừng thọ năm 2002, thêm cây cảnh Tết 1999.',
      '2004–2007: cuối phòng theo ảnh 19/10/2004, bộ ghế gỗ theo ảnh năm 2005.',
      '2008–2009: theo ảnh 24/2 và 15/4/2008, 14/2/2009.',
      '1–10/2010: sau đợt sửa nhà, theo ảnh 1/1 và 11/4/2010.',
      '11/2010–2014: nền gạch trắng, theo ảnh Tết 2012, tháng 2/2013 và Tết 2014.',
      '2015–2018: sân theo ảnh 5/2/2019, phòng ngủ dài theo ảnh 3/1/2016, phòng bà ngoại theo ảnh 15/2/2018, phòng khách giữ như tháng 8 và tháng 9/2013.',
    ]],
    p('Hai tầng trên xếp theo lời kể: tầng 2 rẽ trái là phòng bà ngoại, rẽ phải là phòng ngủ dài; tầng 3 rẽ trái là sân vườn, rẽ phải là một phòng ngủ nhỏ. Kích thước hai phòng tầng 2 tính từ ảnh năm 2003, 2016 và 2018.'),
    p('Những chỗ còn đoán:'),
    ['ul', [
      'Đoạn hành lang giữa phòng khách và phòng ăn: đang để 3,9 m, có thể ngắn hay dài hơn nửa mét. Căn phòng sau cầu thang không có ảnh, đoán là chỗ giặt.',
      'Chiều dài lối vào; sân trước năm 2012; cầu thang từ chỗ quành trở lên.',
      'Phòng ăn trước năm 2004, và mảng tường phía bếp trước năm 2010.',
      'Phòng khách từ 2014 tới 2018: không có ảnh.',
      'Tầng 2 ngoài các năm 2003, 2016 và 2018: bày theo những ảnh gần nhất. Nửa phòng ngủ dài phía cầu thang và bề sâu ban công không có trong ảnh.',
      'Phòng ngủ nhỏ ở tầng 3: chưa có ảnh nào. Sân vườn chỉ có một tấm, chụp khoảng năm 2003.',
      'Ngày đổi từ thời này sang thời kia: chỉ biết nằm giữa hai tấm ảnh gần nhau nhất.',
      'Nắng sáng và đèn tối: tính theo hướng nhà và chỗ treo đèn, không có ảnh chụp đúng giờ.',
    ]],
    p('Một phòng có thể gộp đồ của mấy lần chụp trong cùng một thời, như cây đào Tết 2012 với hoa tháng 2/2013. Trong ảnh Tết 2012 bốn cánh cửa đều khép; ở đây để mở một bên cho dễ đi.'),
    p('Tranh, lịch, khung ảnh trên tường đều vẽ lại, không có tên và mặt người.', 'dim'),
  ],
};
