/* What the bright dots of the hall say in each of its phases, and the list of what is real and what is guessed */
const p = (t, k) => (k ? ['p', t, k] : ['p', t]);
const BOARD = {
  k2008: 'Biển hộp chữ «Kem Tràng Tiền», mỗi chữ một màu, cột ốp đá đen.',
  k2010: 'Mặt tiền sơn sọc vàng xanh, chữ cam.',
  k2013: 'Biển xanh lá chữ đỏ sẫm, cột dán tranh kem.',
  k2017: 'Biển xanh lá chữ đỏ, trên mép mái hiên thêm một dải biển đỏ.',
};
const FROM = { k2008: 'Theo ảnh chụp ngoài phố năm 2008 và 2009.', k2010: 'Theo ảnh năm 2010 và 2011.', k2013: 'Theo ảnh anh chụp ở đây hôm quay phim tháng 3/2012 và ảnh năm 2013–2015.', k2017: 'Theo ảnh năm 2016–2018.' };
const C = {
  'cua': () => ['Ra phố Tràng Tiền', [p('Vỉa hè dưới mái hiên, xe máy dựng hai bên lối vào.')]],
  'bien': ph => ['Biển hiệu', [p(BOARD[ph]), p(FROM[ph], 'dim'), p('Biển ở đây chỉ kẻ chữ thường, không chép hình nhãn hiệu.', 'dim')]],
  'bien-lon': () => ['Biển lớn trên mái hiên', [p('Tấm biển xanh lá treo trên mái hiên, chữ đỏ nổi, hai đầu kẻ vạch trắng.'), p('Theo ảnh anh chụp tháng 3/2012.', 'dim')]],
  'quay': ph => ['Quầy kem que', [p(ph === 'k2008' ? 'Biển hộp «Kem đặc biệt Tràng Tiền» sáng đèn, dưới là quầy inox, sau lưng là kệ kính khung xanh xếp hộp kem. Trước quầy có rào sắt để xếp hàng.' : ph === 'k2010' ? 'Quầy vẫn như mấy năm trước, biển hộp chữ nhiều màu, kệ kính khung xanh.' : 'Biển xanh trắng vẽ kem que và ốc quế, kệ sau quầy xếp kín hộp kem màu xanh lá, dưới biển là hàng đèn tuýp.'), p('Bảng giá chỉ ghi tên kem, không ghi giá vì trong ảnh không đọc được đủ.', 'dim')]],
  'oc-que': ph => ['Quầy kem ốc quế', [p(ph === 'k2010' ? 'Quầy bán ốc quế mở bên hông, tường sơn sọc vàng xanh.' : 'Quầy bán ốc quế bên hông, tường xanh lá, trên xà có dây leo rủ xuống.'), p('Chỗ đặt quầy theo ảnh khoảng 2014, độ dài của quầy là đoán.', 'dim')]],
  'phong-ngoi': () => ['Phòng ngồi', [p('Bên hông có phòng kê bàn ghế, ngăn với chỗ để xe bằng song sắt uốn sơn trắng và cột ốp đá đen.'), p('Theo một tấm ảnh năm 2008. Phía trong phòng là đoán.', 'dim')]],
  'xe': () => ['Chỗ để xe', [p('Khách đi xe máy vào tận trong, dựng xe dọc tường, nhiều người ngồi luôn trên yên ăn kem.'), p('Theo ảnh chụp trong nhà năm 2008–2010 và khoảng 2014. Biển số xe để trống.', 'dim')]],
  'mai': ph => ['Mái tôn', [p(`Vì kèo sắt, mái tôn trắng, xen mấy tấm lợp trong lấy ánh sáng${ph <= 'k2010' ? ', giữa nhà treo đèn lồng đỏ' : ''}.`)]],
  'ap-phich': () => ['Áp phích', [p('Tấm áp phích vàng và mấy bức ảnh phong cảnh treo trên tường tôn.'), p('Theo ảnh năm 2010, hình bên trong vẽ lại cho giống màu.', 'dim')]],
  'doi-dien': () => ['Bên kia phố', [p('Dãy nhà đối diện dựng sơ lược theo kiểu nhà của phố, để có ánh sáng và cảnh nhìn ra. Muốn xem phố thì đi ra ngoài.', 'dim')]],
};
export function card(id, { phase } = {}) { const c = C[id]; if (!c) return null; const [title, body] = c(phase || 'k2013'); return { title, body }; }

export const notes = {
  title: 'Chỗ nào là thật, chỗ nào là đoán',
  body: [
    p('Dựng theo ảnh anh chụp ở Tràng Tiền năm 2012, 2014, 2015 và ảnh người khác đăng công khai từ 2008 tới 2018. Ảnh chỉ để nhìn mà dựng lại, không tấm nào được đưa vào đây.'),
    ['ul', [
      '2008–2009: biển chữ nhiều màu, tường tôn trắng, cột xanh, đèn lồng, song sắt trắng bên hông.',
      '2010–đầu 2012: mặt tiền sọc vàng xanh, quầy ốc quế bên hông.',
      '3/2012–2015: biển xanh lá, tranh kem trên cột, kệ hộp kem xanh.',
      '2016–2018: biển đỏ và xanh.',
    ]],
    p('Những chỗ còn đoán:'),
    ['ul', [
      'Chiều dài nhà để xe và khoảng cách giữa các cột: ước theo ảnh, chưa có số đo.',
      'Phía trong quầy, phòng ngồi năm 2008, dãy nhà bên kia phố.',
      'Ngày đổi biển: lấy theo tấm ảnh sớm nhất thấy biển mới.',
      'Người và xe đứng đó là vẽ thêm cho đúng không khí, không phải ai cụ thể.',
    ]],
    p('Đợt sửa lại toàn bộ quán là giữa năm 2020, nên không có ở đây.', 'dim'),
  ],
};
