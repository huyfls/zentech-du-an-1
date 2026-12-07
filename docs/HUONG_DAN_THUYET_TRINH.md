# Hướng dẫn báo cáo và thuyết trình ZenTech

*Viết cho người chưa từng thuyết trình một dự án web. Đọc từ trên xuống, làm đúng thứ tự là được.*

---

## Phần 0. Hiểu đúng việc mình sắp làm

Buổi báo cáo không phải để chứng minh bạn biết code. Thầy chỉ cần thấy 3 điều:

1. **Nhóm làm ra cái gì** – một website bán đồ công nghệ chạy được thật.
2. **Vì sao làm như vậy** – có khảo sát, có lý do cho từng quyết định.
3. **Nhóm có hiểu cái mình làm không** – trả lời được câu hỏi bằng lời của mình.

Hãy nhớ một câu để giữ bình tĩnh: **"Mình đang kể lại một câu chuyện mà mình đã sống cùng nó mấy tuần."**

---

## Phần 1. Giải thích dự án trong 30 giây (thuộc lòng đoạn này)

> "ZenTech là website bán gaming gear và đồ công nghệ. Khách vào xem sản phẩm, chọn màu và phiên bản, bỏ vào giỏ, đặt hàng, theo dõi đơn và có thể trả hàng. Phía cửa hàng có trang quản trị để quản lý sản phẩm, xử lý đơn, duyệt trả hàng và tạo mã giảm giá. Mỗi nhân viên đăng nhập bằng tài khoản riêng và chỉ làm phần việc của mình."

Nếu chỉ được nói một câu: **"Một cửa hàng online thu nhỏ, có cả phía người mua lẫn phía người bán."**

---

## Phần 2. Từ điển cho người không biết gì

Khi thầy hỏi một từ chuyên môn, dùng cách giải thích bên phải. Đừng học thuộc định nghĩa, hãy hiểu ví dụ.

| Từ chuyên môn | Giải thích bằng đời thường |
|---|---|
| Website / giao diện (front-end) | Mặt tiền cửa hàng: thứ khách nhìn thấy và bấm vào |
| Máy chủ (back-end, PHP) | Nhân viên trong kho: nhận yêu cầu, tra sổ, trả kết quả |
| Cơ sở dữ liệu (MySQL) | Cuốn sổ cái của cửa hàng: ghi sản phẩm, khách, đơn hàng |
| Bảng (table) | Một trang trong sổ: trang sản phẩm, trang đơn hàng... ZenTech có 28 bảng |
| Khóa ngoại | Mũi tên nối hai trang sổ: dòng đơn hàng trỏ tới đúng khách đã mua |
| MVC | Chia việc 3 người: **Model** giữ sổ, **View** trình bày, **Controller** điều phối |
| Biến thể | Cùng 1 iPhone nhưng khác màu, khác dung lượng: mỗi tổ hợp là một biến thể có giá và tồn kho riêng |
| Giao dịch (transaction) | "Làm hết hoặc không làm gì": trừ kho, tạo đơn, ghi lịch sử; lỗi ở bước nào thì quay lại như chưa có gì |
| Khóa dòng (FOR UPDATE) | Hai người cùng mua chiếc cuối cùng: người đến trước giữ chiếc đó, người sau phải chờ và được báo hết hàng |
| Băm mật khẩu (bcrypt) | Cửa hàng không giữ mật khẩu thật, chỉ giữ "dấu vân tay" của nó; lộ sổ cũng không đọc ra mật khẩu |
| SQL injection | Kẻ xấu gõ lệnh vào ô tìm kiếm để phá sổ. Chặn bằng cách luôn tách "lệnh" và "dữ liệu" (PDO có tham số) |
| CSRF | Trang lạ lừa trình duyệt bấm hộ bạn. Chặn bằng một mã bí mật đi kèm mỗi form |
| Phân quyền | Thu ngân không vào được kho, thủ kho không vào được két tiền |
| Kiểm thử tự động | Một "robot" tự đăng ký, mua hàng, hủy đơn... rồi kiểm tra kết quả. ZenTech có 211 bài kiểm tra, đều đạt |

---

## Phần 3. Bố cục bài thuyết trình (12–15 phút)

Chia đúng 6 phần, mỗi phần một người nói, theo `docs/PHAN_CONG_NHOM.md`. Phần 6 do 2 bạn chia nhau; Lê Đình Đức bấm máy khi demo.

| # | Phần | Thời gian | Ai nói | Ý chính phải nói được |
|---|---|---|---|---|
| 1 | Mở đầu và giới thiệu nhóm | 1 phút | Lê Thành Huy | Tên dự án, thành viên, nói trước sẽ trình bày gì |
| 2 | Vì sao chọn đề tài (khảo sát) | 2 phút | Vũ Thị Kim Oanh | 139 phản hồi; người mua khó hiểu thông số và khó so sánh phiên bản |
| 3 | Thiết kế giao diện | 1,5 phút | Nguyễn Văn Phong | Tối giản, sáng, một màu nhấn xanh; 19 màn hình |
| 4 | Cơ sở dữ liệu | 2 phút | Lê Thanh Sơn | 28 bảng; sản phẩm → biến thể; đặt hàng trong một giao dịch |
| 5 | **Demo trực tiếp** | 6 phút | Lê Thành Huy nói, Lê Đình Đức bấm máy | Đi theo kịch bản ở Phần 4 |
| 6 | Kiểm thử, hạn chế, kết luận | 2 phút | Hoàng Bách Khoa (kiểm thử), Trịnh Đức Duy (hạn chế, kết luận) | 211/211 đạt; nói thật phần chưa làm; hướng phát triển |

**Mẹo chia vai:** người nói và người bấm máy tách riêng. Người nói nhìn thầy, không nhìn màn hình. Người bấm chỉ bấm theo lời người nói.

### Lời dẫn mẫu cho từng phần

**Phần 1 – Mở đầu**
> "Em chào thầy. Em là Lê Thành Huy, trưởng nhóm 1. Nhóm em gồm 7 bạn: [đọc tên]. Hôm nay nhóm em báo cáo dự án ZenTech, một website bán gaming gear và đồ công nghệ. Bài gồm 6 phần: lý do chọn đề tài, giao diện, cơ sở dữ liệu, demo, kiểm thử và kết luận."

**Phần 2 – Khảo sát**
> "Trước khi làm, nhóm khảo sát bằng Google Form và thu được 139 phản hồi, hơn yêu cầu 100. Phần lớn người mua từ 18 đến 22 tuổi, ngân sách dưới 1 triệu. Khó khăn lớn nhất là không biết thông số có hợp nhu cầu không và khó so sánh các phiên bản. Vì vậy website tập trung vào: hiển thị thông số rõ ràng, chọn màu và phiên bản ngay trên trang, và có chức năng so sánh sản phẩm."

**Phần 3 – Giao diện**
> "Giao diện theo phong cách tối giản: nền sáng, chữ lớn, một màu nhấn xanh dương để khách biết chỗ nào bấm được. Nhóm thiết kế 19 màn hình cho cả khách hàng và quản trị, chạy được trên máy tính và điện thoại."

**Phần 4 – Cơ sở dữ liệu**
> "Dữ liệu nằm trong MySQL với 28 bảng. Có thể hình dung như cuốn sổ có 28 trang. Quan trọng nhất là: sản phẩm có nhiều biến thể, ví dụ iPhone 18 Pro có 4 màu nhân 4 dung lượng. Mỗi biến thể có giá và tồn kho riêng. Khi đặt hàng, hệ thống trừ kho, tạo đơn và ghi lịch sử trong một giao dịch: lỗi ở đâu thì quay lại hết, không bao giờ có chuyện trừ kho mà không có đơn."

**Phần 6 – Kết luận**
> "Nhóm viết 211 bài kiểm tra tự động, gồm đăng nhập, giỏ hàng, đặt hàng, trả hàng, phân quyền và bảo mật; tất cả đều đạt. Những phần chưa làm: thanh toán online mới là giả lập; chuyển khoản SePay mới thử bằng thông báo giả lập, chưa chạy với tài khoản ngân hàng thật; tồn kho sản phẩm Apple là số mặc định. Hướng tiếp theo là chạy SePay với tài khoản thật, nối cổng thanh toán và gửi email thông báo đơn hàng. Em cảm ơn thầy đã lắng nghe."

---

## Phần 4. Kịch bản demo từng cú bấm

Demo là phần ghi điểm nhất. **Tập đúng kịch bản này ít nhất 3 lần.** Mở sẵn các tab trước khi lên, đăng nhập sẵn để không mất thời gian gõ.

### Chuẩn bị trước buổi báo cáo (làm ở nhà)

- [ ] Bật XAMPP → Start MySQL → chạy `windows\2_chay_web.bat` (hoặc lệnh `php -S localhost:8001 -t public` trên Mac).
- [ ] Mở 3 cửa sổ trình duyệt, mỗi cửa sổ đăng nhập một người (dùng cửa sổ ẩn danh để không lẫn phiên):
  - **Cửa sổ A – Khách hàng:** `nguyenvanan@gmail.com` / `Password@123`
  - **Cửa sổ B – Nhân viên bán hàng:** `donhang@zentech.vn` / `Zentech@123`
  - **Cửa sổ C – Quản lý sản phẩm:** `sanpham@zentech.vn` / `Zentech@123`
- [ ] Phóng to chữ trình duyệt lên 125% để thầy nhìn rõ (Ctrl và dấu +).
- [ ] Tắt thông báo Zalo, Messenger trên máy.
- [ ] Nạp lại database gốc trước buổi báo cáo (`windows\1_cai_dat.bat`) để dữ liệu sạch.

### Kịch bản 6 phút

| Bước | Bấm gì | Nói gì |
|---|---|---|
| 1 | Cửa sổ A: trang chủ, cuộn xuống "Mua theo loại" | "Đây là trang chủ. Sản phẩm nổi bật tự đổi mỗi 4 giây, bên dưới là các loại sản phẩm." |
| 2 | Bấm **Điện Thoại** → **iPhone 18 Pro** | "Khách vào trang sản phẩm. Dữ liệu 73 dòng máy Apple nhóm lấy từ CellphoneS." |
| 3 | Bấm đổi màu, đổi dung lượng 512GB | "Chọn màu và dung lượng, giá và ảnh đổi theo ngay. Tổ hợp nào hết hàng sẽ bị gạch." |
| 4 | Bấm **Thêm vào giỏ** với số lượng 12 | "Mỗi sản phẩm chỉ mua tối đa 10 cái, hệ thống tự chỉnh và báo cho khách." |
| 5 | Mở giỏ hàng → **Thanh toán** | "Thông tin giao hàng tự điền từ địa chỉ mặc định. Có 4 cách thanh toán: tiền mặt khi nhận, online, chuyển khoản SePay bằng mã QR và ví ZenTech." |
| 6 | Chọn COD → **Đặt hàng** | "Đặt hàng xong, kho bị trừ ngay trong cùng một giao dịch." |
| 7 | Cửa sổ B (nhân viên bán hàng): **Quản lý đơn hàng** → đơn vừa đặt | "Đây là nhân viên bán hàng. Menu chỉ có Đơn hàng và Hoàn hàng, không thấy phần Sản phẩm." |
| 8 | Bấm lần lượt: Đã xác nhận → Đang đóng gói → Giao đơn vị vận chuyển → Shipper đang giao | "Trạng thái chỉ đi một chiều, không quay lại được. Đã giao cho đơn vị vận chuyển thì không hủy được nữa." |
| 9 | Bấm **Giao thất bại** 1 lần | "Shipper giao không được thì ghi lần 1. Đủ 3 lần, đơn tự hủy và hàng về kho." |
| 10 | Cửa sổ A: vào đơn hàng → **Đã nhận hàng** | "Khách xác nhận đã nhận hàng; nếu đơn vị vận chuyển báo giao thành công thì nhân viên cũng ghi được. Sau đó khách được đánh giá và có 7 ngày để trả hàng." |
| 11 | Mở phần **Yêu cầu trả hàng**, chỉ cho xem form (không cần gửi) | "Trả hàng phải chọn lý do, mô tả và tải ảnh minh chứng; tiền hoàn về ví hoặc tài khoản ngân hàng." |
| 12 | Cửa sổ C (quản lý sản phẩm): gõ thẳng `localhost:8001/admin/orders` | "Quản lý sản phẩm cố vào trang đơn hàng thì bị chặn: mỗi người chỉ làm việc của mình." |
| 13 | Cửa sổ C: **Mã giảm giá** → chọn "Áp dụng cho: Một danh mục" | "Mã giảm giá có thể áp dụng cho cả cửa hàng, một danh mục hoặc một sản phẩm." |
| 14 | Đăng nhập admin, trang **Tổng quan** → đổi bộ lọc "7 ngày qua" | "Quản trị viên xem doanh thu, số đơn, khách mới theo khoảng thời gian." |

**Nếu thời gian ít:** chỉ làm bước 2, 3, 5, 6, 8, 10, 12.

### Lỡ có sự cố khi demo

| Sự cố | Nói gì / làm gì |
|---|---|
| Trang trắng hoặc lỗi kết nối database | Bình tĩnh: "Em khởi động lại máy chủ ạ." Kiểm tra MySQL trong XAMPP còn xanh không, chạy lại `2_chay_web.bat` |
| Bấm nhầm trang | "Em quay lại bước trước ạ." – không cần xin lỗi nhiều lần |
| Quên mật khẩu | Dán từ file ghi chú để sẵn trên máy |
| Mất mạng | Website chạy trên máy nên không cần mạng, chỉ cần MySQL đang chạy; riêng ảnh mã QR SePay cần mạng |
| Thầy hỏi giữa chừng | Dừng demo, trả lời, rồi nói "em xin tiếp tục ở bước..." |

---

## Phần 5. Chuẩn bị câu hỏi của thầy

Mỗi câu chỉ cần trả lời 2–3 câu. Nếu không biết, nói: **"Phần này bạn [tên] phụ trách, em xin mời bạn trả lời"** hoặc **"Em chưa chắc, em xin ghi lại và trả lời sau ạ"** – thành thật luôn được điểm hơn đoán bừa.

| Thầy hỏi | Trả lời ngắn |
|---|---|
| Vì sao chọn đề tài này? | Khảo sát 139 người: khó hiểu thông số và khó so sánh phiên bản là hai khó khăn lớn nhất, nên web tập trung vào thông số, chọn biến thể và so sánh. |
| Web viết bằng gì? | PHP 8.2.4 theo mô hình MVC, cơ sở dữ liệu MariaDB 10.4.28 (tương thích MySQL), giao diện HTML với Tailwind CSS 3.4.0. Không dùng framework để hiểu rõ từng phần. |
| Hai người cùng mua món cuối cùng thì sao? | Đặt hàng có khóa dòng: người đến trước mua được, người sau được báo hết hàng. Không bao giờ bán âm kho. |
| Mật khẩu lưu thế nào? | Băm bằng bcrypt, cửa hàng không biết mật khẩu thật của khách. |
| Chống tấn công thế nào? | Truy vấn có tham số chống SQL injection; mã bảo vệ chống CSRF; đăng nhập sai 5 lần khóa 15 phút; tự đăng xuất khi không thao tác (khách 2 giờ, admin 30 phút). |
| Phân quyền làm thế nào? | Mỗi tài khoản có một vai trò. Trước khi vào bất kỳ trang quản trị nào, hệ thống kiểm tra vai trò có được vào mục đó không; không được thì báo lỗi 403. |
| Ai xác nhận đơn đã giao? | Khách bấm "Đã nhận hàng", hoặc nhân viên ghi giao thành công theo báo của đơn vị vận chuyển. Từ lúc đó tính 7 ngày trả hàng. |
| Chuyển khoản SePay hoạt động ra sao? | Mã QR có sẵn số tiền và mã đơn. Tiền về, SePay gửi thông báo tới web; web kiểm tra khóa bí mật, mã đơn, số tiền rồi ghi đã thanh toán. Hiện mới thử bằng thông báo giả lập. |
| Trang đơn tự cập nhật thế nào? | JavaScript hỏi máy chủ mỗi 8 giây, trạng thái đổi thì tự tải lại trang. |
| Trả hàng hoạt động ra sao? | Trong 7 ngày sau khi nhận, khách gửi lý do, mô tả, ảnh. Nhân viên duyệt thì hàng về kho và hoàn tiền; từ chối thì đơn hoàn thành. |
| Giỏ hàng lưu ở đâu? | Lưu trong database theo tài khoản, nên đăng nhập máy khác vẫn thấy cùng giỏ. |
| Dữ liệu sản phẩm lấy từ đâu? | Sản phẩm gaming gear nhập tay; 73 dòng máy Apple lấy từ CellphoneS bằng script, chỉ dùng cho mục đích học tập. |
| Kiểm thử thế nào? | 211 bài kiểm tra tự động chạy trên web thật, cộng kiểm tra giao diện bằng trình duyệt. Tất cả đạt. |
| Phần nào chưa làm được? | Thanh toán online chưa nối cổng thật; SePay chưa chạy với tài khoản thật; chưa gửi email thông báo; tồn kho Apple là số mặc định. |
| Nếu làm tiếp sẽ làm gì? | Nối cổng VNPay/MoMo, gửi email theo dõi đơn, trang thống kê doanh thu theo tháng. |

---

## Phần 6. Báo cáo viết (file Word) – nộp gì, nằm ở đâu

Mọi thứ đã có trong thư mục `NOP_BAI_GIAI_DOAN_2/`:

| File | Dùng khi nào |
|---|---|
| `01_Bao_Cao_Du_An_1_ZenTech.docx` | Báo cáo chính để nộp |
| `02_Huong_Dan_Chay_Tren_Windows.docx` | Gửi thành viên để cài và tập demo |
| `03_Bao_Cao_Kiem_Thu_ZenTech.docx` | Khi thầy hỏi "kiểm thử thế nào", mở file này |
| `04_Slide_Thuyet_Trinh.pptx` | Slide thuyết trình (xem lưu ý bên dưới) |
| `05_Checklist_Cong_Viec_25_11_2026.docx` | Danh sách việc đã làm, để trả lời "nhóm làm được những gì" |
| `06_Huong_Dan_Thuyet_Trinh.docx` | Chính là file này |
| `07_Ca_Kiem_Thu_ZenTech.xlsx` | Danh sách đầy đủ 211 ca kiểm thử |
| `ZenTech_SourceCode.zip` + `2_Database/` | Source code và cơ sở dữ liệu nộp kèm |

> **Slide:** `04_Slide_Thuyet_Trinh.pptx` (29 slide) đi đúng 6 phần ở Phần 3. Mỗi phần mở bằng một slide số lớn ghi "Người trình bày" – đến slide đó là đến lượt bạn. Sửa dòng "Người trình bày: người phụ trách..." thành tên thật trước buổi báo cáo (sửa trong `scratch/make_presentation.py` rồi chạy lại, hoặc sửa thẳng trong PowerPoint).

### Số liệu nên thuộc

| Số | Ý nghĩa |
|---|---|
| 139 | Phản hồi khảo sát |
| 403 | Sản phẩm đang bán (73 dòng máy Apple) |
| 1.255 | Biến thể (màu × phiên bản) |
| 28 | Bảng trong cơ sở dữ liệu |
| 211/211 | Bài kiểm tra tự động đạt |
| 3 | Vai trò quản trị: quản trị viên, nhân viên bán hàng, quản lý sản phẩm |
| 7 ngày | Hạn trả hàng |
| 10 | Số lượng tối đa mỗi sản phẩm trong giỏ |

---

## Phần 7. Lịch tập trước buổi báo cáo

| Khi nào | Làm gì |
|---|---|
| Trước 1 tuần | Phân vai theo bảng Phần 3. Mỗi người đọc phần của mình 3 lần thành tiếng |
| Trước 4 ngày | Cả nhóm cài web trên máy mình theo file hướng dẫn Windows, mỗi người tự đi hết kịch bản demo 1 lần |
| Trước 3 ngày | Tập ghép cả bài, bấm giờ. Quá 15 phút thì cắt bớt lời, không cắt demo |
| Trước 2 ngày | Một bạn đóng vai thầy, hỏi ngẫu nhiên 5 câu ở Phần 5 |
| Trước 1 ngày | Tập lần cuối trên đúng máy sẽ dùng; nạp lại database gốc; sạc đầy pin |
| Sáng hôm báo cáo | Bật web, mở sẵn 3 cửa sổ đã đăng nhập, phóng to chữ, tắt thông báo |

### 5 điều giúp người mới nói tự tin

1. **Nói chậm hơn bạn nghĩ.** Hồi hộp làm ta nói nhanh gấp đôi.
2. **Mỗi slide chỉ một ý.** Đọc tiêu đề slide, rồi giải thích bằng ví dụ.
3. **Nhìn thầy, không nhìn màn hình.** Người bấm máy lo màn hình.
4. **Dùng ví dụ đời thường** ở Phần 2 thay vì từ chuyên môn.
5. **Không biết thì nói không biết.** Rồi hứa trả lời sau – thầy đánh giá cao sự thành thật.
