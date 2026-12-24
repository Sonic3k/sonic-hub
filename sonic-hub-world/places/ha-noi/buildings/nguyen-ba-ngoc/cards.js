/* What the dots at the school say, by year: what stands there, which picture shows it, what is a guess. (No name and no face of anybody.) */
const OLD = 2002, src = t => ['p', t, 'src'], p = t => ['p', t];
export const DOTS = [
  { id: 'nbn-dau-ngo', pos: [-535.76, -11.8, -141.9], r: 0.6, card: y => (y <= OLD
    ? { title: 'Đầu ngõ 294 Đội Cấn', body: [p('Hai trụ vôi ở đầu ngõ, đi vào hơn ba chục mét rồi rẽ phải là tới cổng trường.'), src('Chưa có tấm ảnh nào chụp ngõ những năm này. Lối đi và từng thửa nhà giữ đúng chỗ, mái lấy theo ảnh từ trên không năm 2000 và 2002; mặt nhà là đoán.')] }
    : { title: 'Đầu ngõ 294 Đội Cấn', body: [p('Hai trụ vôi căng băng rôn hội đình làng Kim Mã Thượng, biển xanh của Trung tâm GDTX, hàng photocopy ở góc, hàng xôi kê sát tường. Đi vào hơn ba chục mét rồi rẽ phải là tới cổng trường.'), src('Theo ảnh anh chụp ngày 1/3/2014. Hai căn nhà lùi vào phía bên trái, cái cây và quán tạp hoá theo ảnh chụp dọc phố tháng 10/2014. Chữ trên biển viết lại, bỏ số điện thoại và nhãn hiệu.')] }) },
  { id: 'nbn-hang-quan', pos: [-542.55, -11.7, -100.42], r: 0.5, card: y => (y <= OLD
    ? { title: 'Dãy nhà trước cổng trường', body: [p('Mấy căn nhà ngay trước cổng, thấp và cũ hơn năm 2014.'), src('Chưa có ảnh nào của đoạn này trước 2003: chỗ đứng và bề ngang từng nhà theo ảnh năm 2014, còn lại là đoán.')] }
    : { title: 'Hàng quà trước cổng trường', body: [p('Số 10 mở cửa bán đồ chơi, bim bim, truyện; bên cạnh là cánh cửa sắt xanh, số 8, rồi căn nhà hồng cửa xếp. Bậc thềm cao hơn mặt ngõ một gang.'), src('Theo ảnh anh chụp ngày 1/3/2014.')] }) },
  { id: 'nbn-cong', pos: [-545.75, -11.7, -92.52], r: 0.5, card: y => (y <= OLD
    ? { title: 'Cổng trường', body: [p('Cổng những năm anh còn học ở đây, cuối ngõ 294.'), src('Chưa có tấm ảnh nào chụp cổng thời này. Cổng đứng đúng chỗ và đúng khổ của cổng năm 2014; màu vôi và tấm biển là đoán.')] }
    : { title: 'Cổng trường, 18 ngõ 294 Đội Cấn', body: [p('Hai trụ vôi vàng, tấm biển xanh chữ vàng bắc ngang, cánh cổng đẩy sát tường. Nhìn qua cổng là sân gạch đỏ, mái che sân khấu và dãy nhà hai tầng.'), src('Theo ảnh anh chụp ngày 1/3/2014; kích thước tính lại từ chính các tấm ảnh ấy.')] }) },
  { id: 'nbn-san', pos: [-557.74, -12.05, -74.31], r: 0.6, card: y => (y <= OLD
    ? { title: 'Sân trường', body: [p('Sân xi măng kẻ ô, hai cây bàng, bồn cây viền xi măng ở cuối sân, hai chiếc ghế băng để cả lớp đứng lên chụp ảnh.'), src('Theo ảnh lớp các năm 1997 tới 2001.')] }
    : { title: 'Sân trường', body: [p('Sân lát gạch đỏ, cây bàng lớn giữa sân, chậu hoa xếp dọc dãy nhà phía đông.'), src(y < 2008 ? 'Theo ảnh nhìn qua cổng ngày 1/3/2014 và ảnh từ trên không từ 2008 trở đi. Quãng 2003 tới 2007 không có ảnh, lúc nào sân đổi như thế này thì không rõ.' : 'Theo ảnh nhìn qua cổng ngày 1/3/2014 và ảnh từ trên không các năm 2008 tới 2014. Góc sân khuất sau cổng là đoán.')] }) },
  { id: 'nbn-san-khau', pos: [-565.89, -12.2, -83.18], r: 0.5, card: y => (y <= OLD
    ? { title: 'Sân khấu', body: [p('Bục sân khấu xây liền trước dãy nhà, trang trí như hôm 20/11/2001.'), src('Theo ảnh ngày 20/11/2001. Chữ trên phông viết lại.')] }
    : { title: 'Sân khấu', body: [p('Bục sân khấu vẫn ở chỗ cũ trước dãy nhà, nay có mái tôn nhẹ che phía trên.'), src('Theo ảnh ngày 1/3/2014.')] }) },
  { id: 'nbn-day-nha', pos: [-564.65, -10.05, -70.52], r: 0.6, card: y => (y <= OLD
    ? { title: 'Dãy nhà hai tầng', body: [p('Lan can sắt xanh uốn vòm, hành lang lát gạch xi măng, cửa lớp hai cánh. Cầu thang ở đầu phía nam: lên được tầng 2, vào được lớp.'), src('Theo ảnh lớp 1997 tới 2001 và ảnh ngày 20/11/2001. Bàn ghế và bảng trong lớp là đoán.')] }
    : { title: 'Dãy nhà hai tầng', body: [p('Vẫn dãy nhà cũ, tường quét vàng, lan can sơn lại. Cầu thang ở đầu phía nam: lên được tầng 2, vào được lớp.'), src('Theo ảnh ngày 1/3/2014; phần khuất và bên trong lớp là đoán.')] }) },
];
