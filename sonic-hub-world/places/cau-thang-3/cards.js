/* What this place says: the cards behind its bright dots, and what is real and what is guessed. */

/** the lane before the block, in the world of Hà Nội, at the same hour (a page of its own: places/ha-noi) */
export const OUT = ({ hour }) => `ha-noi?at=2010-09-12T${{ sang: '07:45', chieu: '18:05', toi: '21:00' }[hour] || '21:00'}&to=nha-222c&spot=cau-thang-3`;

export const notes = {
  title: 'Thật và đoán',
  body: [
    ['p', 'Chọn một thời điểm đại diện: tối 12/9/2010, hôm có bánh sinh nhật trên mấy tờ báo trải sàn. Hôm đó có 20 tấm ảnh trong phòng khách.'],
    ['p', 'Kích thước tính ra từ ảnh: chỗ đứng của máy ảnh trong từng tấm được giải cùng lúc với căn phòng, lấy viên gạch lát 30 cm làm thước. Phòng khách rộng 3,5 m, sâu 4,66 m, trần cao 2,79 m; phòng trong cao hơn một bậc 8 cm.'],
    ['p', 'Đồ ảnh tối 12/9 không chụp tới thì lấy theo ảnh gần nhất:'],
    ['ul', [
      'Mảng tường nam, phản và chỗ hai cây đàn: ảnh 2/10/2008 và 30/4/2009.',
      'Phòng trong, tủ lạnh, giường, giá sách: ảnh 2/10/2010.',
      'Vài món trên tường: ảnh 2013.',
    ]],
    ['p', 'Những chỗ còn đoán:'],
    ['ul', [
      'Nhà ở tầng mấy: chưa ảnh nào cho biết. Ở đây cứ vào cầu thang 3 là tới cửa.',
      'Cảnh ngoài lô gia, cửa ra lô gia, và nửa phía tây của lối vào.',
      'Bếp và nhà tắm không có ảnh nào nên không dựng.',
      'Ánh sáng sáng và chiều: tính ra từ hướng cửa sổ; ảnh chỉ có buổi tối, đèn tuýp.',
    ]],
    ['p', 'Giấy khen, tranh và lịch trên tường vẽ lại, không có tên và mặt người.', 'dim'],
  ],
};

/** what opens when a bright dot is touched: { title, body } */
export function card(id, { hour } = {}) {
  const c = {
    'cua-ra': { title: 'Cửa ra cầu thang', body: [['p', 'Cửa sắt mở ra cầu thang 3. Đi tới sát cửa là ra ngõ trước nhà.'], ['a', 'Ra ngõ trước nhà 222C', OUT({ hour }), 'here']] },
    'banh': { title: 'Bánh sinh nhật', body: [['p', 'Bánh sô cô la đã cắt một góc, bày trên báo trải sàn với bim bim, nho, chanh leo và mấy cái đĩa giấy. Bày lại theo ảnh tối 12/9/2010.']] },
    'tivi': { title: 'Tủ tường', body: [['p', 'Tủ gỗ kín mảng tường bắc: tivi bóng hình, đầu đĩa, bộ loa, ngăn bên phải xếp truyện và sách. Bề ngang, bề cao và từng ngăn đo theo ảnh năm 2010.']] },
    'dan': { title: 'Hai cây đàn phím', body: [['p', 'Một cây trên chân chữ X, một cây kê trên ghế, trên nắp để hộp bánh đỏ. Theo ảnh 2/10/2008 và 30/4/2009; tối 12/9/2010 ảnh không chụp góc này.']] },
    'may-tinh': { title: 'Máy tính', body: [['p', 'Màn hình bóng 17 inch quay mặt ra phòng, đặt trên bàn thấp cạnh cửa.']] },
    'ghi-ta': { title: 'Đàn ghi ta', body: [['p', 'Một cây treo tường, một cây trong bao đen treo cạnh. Theo ảnh năm 2010 và 2013.']] },
    'tu-lanh': { title: 'Tủ lạnh', body: [['p', 'Tủ hai cánh màu xám, trên nóc có quả địa cầu. Theo ảnh 2/10/2010.']] },
    'sach': { title: 'Giá sách vở', body: [['p', 'Giá trắng ba tầng để sách vở đi học, trước mặt là ghế học sinh khung thép, mặt xanh. Theo ảnh 2/10/2010.']] },
    'lo-gia': { title: 'Lô gia', body: [['p', 'Qua cửa sổ kéo thấy song sắt, dây phơi và chậu giặt. Ảnh chỉ thấy lờ mờ, nên bên ngoài song là đoán.']] },
  };
  return c[id] || null;
}
