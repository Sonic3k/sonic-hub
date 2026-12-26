/* What this place says: the cards behind the bright dots, and the list of what is real and what is guessed. Everything said here
   is read off the photographs of those years or the pictures from the air (EVIDENCE.md), or marked as a guess. */
/** the pavement before the gate, in the world of Hà Nội, on a day of the same stretch */
const DAY = { k05: '2006-05-12', k07: '2007-05-12', k08: '2008-05-12', k10: '2011-05-12' };
export const OUT = ({ phase, hour }) => `ha-noi?at=${DAY[phase] || DAY.k07}T${{ sang: '07:45', chieu: '18:05', toi: '21:00' }[hour] || '07:45'}&to=truong-phan-dinh-phung`;

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    ['p', 'Trường dựng theo ảnh chụp ở trường từ 3/2005 tới 11/2008, một tấm ảnh toàn cảnh chụp giữa sân tháng 6/2021 để đo tường và cây, ảnh đi đường tháng 1/2017 cho tường rào và nhà thể chất, và ảnh từ trên không các năm 2002, 2004, 2008, 2009, 2010, 2012 để biết năm nào có nhà nào.'],
    ['p', 'Theo ảnh:'],
    ['ul', [
      'Dãy nhà chính: vòm, đầu cột, băng gạch đỏ, tay đỡ mái, cửa sổ, lan can hoa sắt, gạch hiên và gạch hành lang.',
      'Hành lang tầng hai: cửa lớp cao ngang mép trên cửa sổ, vòm ở giữa nhà, cửa kính đóng ở đầu phía đông, ghế băng dưới cửa sổ phía tây.',
      'Phòng 14: bảng, bục, bàn giáo viên, cửa sổ hai lớp cánh, quạt trần, sàn gỗ, bàn ghế, tủ điện sắt và hai chiếc loa trên hai trụ tường.',
      'Dãy lớp mái ngói, bức tường vàng có lỗ thông gió, dãy nhà dọc Cửa Bắc với mảng ngói xô, hàng quà, mái vòm xanh cạnh cổng, tượng và cột cờ, tôn quây và bảng luật giao thông năm 2008.',
      'Cầu thang đầu nhà phía tây: 33 bậc, song sắt, cửa song tròn ra sân, cửa xếp khóa dưới chân nhịp trên.',
      'Chỗ để xe đạp: tường gạch bong vữa, biển từng lớp, xe, nhà vệ sinh cạnh đó.',
    ]],
    ['p', 'Đo từ ảnh toàn cảnh 2021: bề rộng từng gian, chiều cao các tầng. Rồi tính lại chỗ đứng của máy ảnh trong mười chín tấm chụp từ 2005 tới 2008, đặt ảnh dựng cạnh từng tấm để sửa chỗ của cây, dãy lớp mái ngói, bức tường vàng, dãy nhà dọc Cửa Bắc, từng bậc cầu thang và từng gian hành lang. Sân bóng rổ đúng cỡ chuẩn 28 × 15 m nên vạch của nó cho tỉ lệ cả nửa phía nam sân.'],
    ['p', 'Còn đoán:'],
    ['ul', [
      'Ngày phá dãy lớp phía nam. Ảnh 5/9/2007 còn nguyên, ảnh 2/5/2008 đã thấy gạch vụn sau bức tường; ở đây lấy mốc đầu tháng 4/2008.',
      'Lúc đã quây tôn năm 2008 thì đi lối nào vào chỗ để xe: ở đây chừa một cửa giữa tôn xanh và bức tường vàng, rồi một lối kẹp giữa hai lớp tôn.',
      'Trong sân sau 2009: không có ảnh chụp từ mặt đất trong những năm đó, nên nhà mới, nhà thể chất và tầng bốn của dãy phía đông theo hình dáng năm 2021 và 2017, năm có mặt theo ảnh từ trên không.',
      'Các phòng khác trên tầng hai chỉ có tường trống; tầng ba, tầng trệt không vào được.',
      'Chỗ để xe đạp nằm phía nào là theo trí nhớ của người học ở đó; khoảng trống sau dãy lớp có trong ảnh từ trên không. Các bức tường chạy tới đâu, cánh cửa sắt ở cuối sân và nhà của trường Sư phạm Mẫu giáo bên kia tường là đoán.',
      'Tường rào hai phố và cổng phía Phan Đình Phùng dựng theo ảnh tháng 1/2017. Bảng tên trường ở cổng này chỉ có từ cuối 2009; tháng mở cổng thì chưa rõ.',
      'Cổng phía Cửa Bắc trước 2009, mặt sau dãy nhà chính ở tầng một và tầng ba, nhà dân quanh trường.',
      'Phòng 14 nằm ở gian thứ sáu và thứ bảy tính từ đầu phía tây: suy từ góc nhìn xuống sân bóng qua cửa sổ hành lang.',
    ]],
    ['p', 'Nắng tính theo hướng thật của dãy nhà vào một ngày đầu tháng 6.'],
  ],
};

const SOUTH = {
  k05: ['Dãy lớp mái ngói', 'Chín gian một tầng, hiên có vòm thấp, tường vàng đậm, cứ hai cửa gỗ nâu kẻ chỉ vàng lại một cửa sổ, trước cửa sổ là bồn cây. Cây phượng đứng trong vành xi măng tròn. Bên phải là bức tường vàng, nóc nhà sau tường thấp hơn. Dãy này có trong ảnh từ 19/3/2005 tới 5/9/2007.'],
  k08: ['Quây tôn', 'Tôn xám quây ngang sân từ dãy nhà phía đông, tới gốc cây thì sang tôn xanh, theo ảnh ngày 12/5/2008. Sau lớp tôn là đống gạch của dãy lớp vừa phá. Ảnh từ trên không ngày 13/10/2008 thấy móng nhà mới và móng nhà thể chất.'],
  k10: ['Nhà mới', 'Nhà bốn tầng, tầng trệt để trống làm hiên, xây chỗ dãy lớp mái ngói cũ. Ảnh từ trên không ngày 5/12/2009 đã thấy mái ngói đỏ.'],
};
SOUTH.k07 = SOUTH.k05;

/** what opens when a bright dot is touched: { title, body } — body is a list of ['p', text, class?], ['ul', [items]], ['a', text, address, 'here'?] */
export function card(id, { hour, phase }) {
  const late = phase === 'k10', p = phase || 'k07';
  switch (id) {
    case 'ra-ngoai': return { title: 'Cổng Cửa Bắc', body: [['p', late ? 'Cổng sắt xanh, trên có bảng tên trường và hàng cờ nhỏ.' : 'Số 67 phố Cửa Bắc, cổng của trường những năm ấy. Phía phố Phan Đình Phùng khi đó chưa mở.'], ['a', 'Ra phố Cửa Bắc', OUT({ phase: p, hour }), 'here'], ['p', 'Đi thẳng qua cổng cũng ra được.', 'dim']] };
    case 'san-khau': return { title: 'Sân khấu', body: [
      ['p', p === 'k05' ? 'Bục ba bậc trước cửa chính. Hai bên là hai tấm biển vẽ cuốn sách mở, một xanh một đỏ.' : 'Bục ba bậc trước cửa chính. Hai bên là hai tấm biển hoa hướng dương.'],
      ['p', 'Trong ảnh: sơ khảo hội thi chi đoàn xuất sắc 19/3/2005, lễ khai giảng 5/9/2006 và 5/9/2007.', 'dim']] };
    case 'tuong': return { title: 'Tượng Phan Đình Phùng', body: [['p', 'Tượng bán thân đặt trên bệ đá đen, giữa bồn hoa bên trái sân khấu. Sau lưng là cột cờ.'], ['p', 'Theo ảnh ngày 12/5/2008.', 'dim']] };
    case 'bong-ro': return { title: 'Sân bóng rổ', body: [['p', 'Hai bảng rổ quay vào nhau theo chiều dọc sân, khung ống sắt uốn cong, sơn trắng đã hoen gỉ.'], ['p', 'Theo ảnh ngày 10/9/2006, 5/9/2007, 12/5 và 16/5/2008.', 'dim']] };
    case 'xa-cu': return { title: 'Cây xà cừ', body: [['p', 'Thân xám nâu lốm đốm, rễ nổi, quanh gốc là vành đất và đá. Tán che gần kín sân. Cây to nhất đứng giữa sân, thân chừng một mét rưỡi bề ngang.']] };
    case 'noi-quy': return { title: 'Bảng luật giao thông', body: [['p', 'Tấm biển cao hơn 3 m, treo vào thân cây cạnh sân bóng rổ.'], ['p', 'Theo ảnh ngày 12/5/2008; ảnh ngày 10/9/2006 chưa có. Chữ ở đây viết lại cho giống, không chép.', 'dim']] };
    case 'nha-b': return { title: 'Dãy nhà phía đông', body: [['p', late ? 'Phần phía nam của dãy nhà ở đây có thêm tầng bốn, theo hình dáng năm 2021. Xây năm nào thì chưa rõ.' : 'Ba tầng, vòm viền gạch đỏ, lan can con tiện trắng. Xe máy của thầy cô xếp trước hiên.'], ['p', late ? 'Mái tôn đỏ đã có trong ảnh từ trên không ngày 13/10/2008.' : 'Theo ảnh ngày 19/3/2005.', 'dim']] };
    case 'canteen': return { title: 'Hàng quà', body: [['p', 'Mái che sọc xanh trắng, tủ kính bày bánh kẹo, thùng nước ngọt đỏ. Cạnh đó là chỗ bán văn phòng phẩm và photocopy.'], ['p', 'Theo ảnh ngày 5/9/2007 và 12/5/2008.', 'dim']] };
    case 'xe-dap': return { title: 'Chỗ để xe đạp', body: [['p', 'Khoảnh sân xi măng sau dãy lớp mái ngói, vào bằng lối hẹp chừng một mét giữa đầu hồi dãy lớp và bức tường vàng. Trên mỗi trụ tường là biển của một lớp, dòng trên lớp sáng, dòng dưới lớp chiều.'], ['p', p === 'k08' ? 'Ảnh chụp ở đây lúc 8:04 ngày 12/5/2008, khi dãy lớp phía trước đã phá.' : 'Tường gạch bong vữa, biển lớp, xe và nhà vệ sinh theo ảnh ngày 12/5/2008. Tường chạy tới đâu thì còn đoán.', 'dim']] };
    case 'cua-sau': return { title: 'Phía phố Phan Đình Phùng', body: [['p', 'Bên kia bức tường hồi đó chưa là đất của trường. Mấy dãy nhà ngói và khu vườn ra tới phố Phan Đình Phùng thuộc trường Sư phạm Mẫu giáo.'], ['p', 'Phía ấy về với trường trong quãng 2009–2012, rồi mới có cổng 30 Phan Đình Phùng.'], ['p', 'Cánh cửa sắt ở đây là đoán.', 'dim']] };
    case 'cong-pdp': return { title: 'Cổng 30 Phan Đình Phùng', body: [['p', 'Cổng mới của trường, trên có bảng tên. Đất phía này trước thuộc trường Sư phạm Mẫu giáo.'], ['p', 'Hình cổng theo ảnh đi đường tháng 1/2017. Mở từ tháng nào thì chưa rõ.', 'dim']] };
    case 'phia-nam': { const [t, s] = SOUTH[p]; return { title: t, body: [['p', s]] }; }
    case 'bang': return { title: 'Bảng phòng 14', body: [['p', p === 'k08' ? 'Bảng vẽ kín buổi cuối cùng của 12C2, 19/5/2008: số 2 hình trái tim của lớp ở giữa, bên cạnh là số 2 đội vương miện, chữ C2 như ngọn lửa, con thỏ và con gà đeo kính. Nét phấn ở đây vẽ lại theo ảnh, bỏ tên những người đã ký.' : 'Bảng xanh khung nhôm trên bục lát gạch trắng, phía trên có đường chỉ thạch cao cuốn hai đầu.']] };
    case 'ban-hoc': return { title: 'Bàn ghế', body: [['p', 'Mặt gỗ dán vàng, chân sắt sơn xám, ghế băng rời. Sàn là ván gỗ sẫm.'], ['p', 'Ngày 8/3/2008 cả lớp kê bàn thành vòng quanh phòng, thắp nến và thả bóng bay.', 'dim'], ...(p === 'k08' ? [['p', 'Trên tường cuối lớp có số 2 hình trái tim vẽ bằng bút xanh, theo ảnh ngày 13/5/2008. Vẽ ở quãng nào của bức tường thì đoán.', 'dim']] : [])] };
    case 'cua-so-lop': return { title: 'Cửa sổ phòng 14', body: [['p', 'Ngoài là cánh chớp gỗ nâu, trong là cánh kính. Nhìn thẳng sang tường vàng của trường Nguyễn Tri Phương.']] };
    case 'bien-lop': return { title: '12C2 · 14 · 11D3', body: [['p', 'Biển nhựa trên cửa phòng 14: một phòng chia cho hai lớp.'], ['p', 'Theo ảnh ngày 12/5/2008.', 'dim']] };
    case 'hanh-lang': return { title: 'Hành lang tầng hai', body: [['p', 'Gạch trắng viền đen chạy suốt dãy nhà, chân tường tróc vôi. Cửa sổ phía nam không có cánh, đứng tựa lan can là nhìn thấy cả sân.']] };
    default: return null;
  }
}
