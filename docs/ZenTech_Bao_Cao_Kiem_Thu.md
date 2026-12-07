# Báo Cáo Kiểm Thử Hệ Thống ZenTech

> **Ngày kiểm thử:** 07/12/2026  
> **Môi trường:** PHP 8.2.4 (máy chủ tích hợp), MariaDB 10.4.28 (XAMPP), Chrome; chạy tại `localhost:8001`  
> **Kết quả tự động:** 211 trên 211 ca đạt

---

## 1. Tổng quan

| Chỉ số | Kết quả |
|---|---|
| Ca kiểm thử tự động: kiểm tra trang, bảo mật, đơn hàng, quản trị | 109 / 109 đạt |
| Ca kiểm thử tự động: luồng nghiệp vụ (đăng ký, đặt hàng, lọc, admin) | 101 / 101 đạt |
| Kiểm thử logic JavaScript: bộ chọn biến thể (Node, `scratch/variant_picker_test.js`) | 1 / 1 đạt |
| Kiểm thử thủ công trên trình duyệt | Máy tính (khoảng 800px) và điện thoại giả lập (375px); không có thanh cuộn ngang |
| Rà soát theo checklist thiết kế | 8 checklist: giỏ hàng, thanh toán, đăng nhập, đăng ký, tìm kiếm, 404, báo lỗi nhập liệu, gửi biểu mẫu |
| Kiểm tra schema | File SQL nạp sạch vào database trống: 28 bảng, 35 khóa ngoại, khớp database đang chạy |

### Dữ liệu trong hệ thống khi kiểm thử

| Bảng | Số dòng |
|---|---|
| Sản phẩm | 403 |
| Biến thể (màu, phiên bản, giá, tồn kho) | 1255 |
| Hình ảnh sản phẩm | 2709 |
| Thông số kỹ thuật (EAV) | 1834 |
| Thương hiệu | 34 |
| Người dùng | 5 |
| Đơn hàng | 10 |

Dữ liệu sản phẩm lấy từ các trang công khai của CellphoneS làm dữ liệu mẫu. Tồn kho, lượt bán và lượt xem là số giả lập.

---

## 2. Kết quả kiểm thử tự động

### 2.1 Trang, bảo mật, đơn hàng, quản trị (109 ca)

| Mã | Nội dung kiểm tra | Kết quả |
|---|---|---|
| E01 | Đăng nhập thiếu CSRF token bị từ chối (419) | Đạt |
| E02 | Trang đăng nhập có CSRF token | Đạt |
| E03 | Đăng ký tài khoản thành công (302) | Đạt |
| E04 | Đổi mã phiên sau khi đăng ký (chống cố định phiên) | Đạt |
| E05 | Tên lưu nguyên bản, không bị mã hóa HTML | Đạt |
| E06 | Đăng xuất bằng GET không còn hiệu lực (404) | Đạt |
| E07 | Đăng xuất thiếu CSRF token bị từ chối (419) | Đạt |
| E08 | Đăng xuất có CSRF token thành công (302) | Đạt |
| E09 | Đăng nhập với mật khẩu chứa ký tự đặc biệt | Đạt |
| E10 | Trang chủ hiển thị khi đã đăng nhập | Đạt |
| E11 | Truy cập / trả về 200 | Đạt |
| E12 | không có cảnh báo PHP tại / | Đạt |
| E13 | Truy cập /san-pham trả về 200 | Đạt |
| E14 | không có cảnh báo PHP tại /san-pham | Đạt |
| E15 | Truy cập /thuong-hieu trả về 200 | Đạt |
| E16 | không có cảnh báo PHP tại /thuong-hieu | Đạt |
| E17 | Truy cập /gio-hang trả về 200 | Đạt |
| E18 | không có cảnh báo PHP tại /gio-hang | Đạt |
| E19 | Truy cập /orders trả về 200 | Đạt |
| E20 | không có cảnh báo PHP tại /orders | Đạt |
| E21 | Truy cập /ve-chung-toi trả về 200 | Đạt |
| E22 | không có cảnh báo PHP tại /ve-chung-toi | Đạt |
| E23 | Truy cập /san-pham/logitech-g-pro-x-superlight-2 trả về 200 | Đạt |
| E24 | không có cảnh báo PHP tại /san-pham/logitech-g-pro-x-superlight-2 | Đạt |
| E25 | Truy cập /403 trả về 403/404 | Đạt |
| E26 | không có cảnh báo PHP tại /403 | Đạt |
| E27 | Truy cập /404 trả về 403/404 | Đạt |
| E28 | không có cảnh báo PHP tại /404 | Đạt |
| E29 | Mã đơn không hợp lệ trả 404 chứ không phải lỗi 500 | Đạt |
| E30 | API tìm kiếm trả JSON | Đạt |
| E31 | API số lượng giỏ hàng trả JSON | Đạt |
| E32 | Thêm giỏ hàng thiếu CSRF token bị từ chối (419) | Đạt |
| E33 | Thêm giỏ hàng có token trong header thành công | Đạt |
| E34 | Đặt hàng thành công | Đạt |
| E35 | Tồn kho giảm đúng 2 | Đạt |
| E36 | Hủy đơn thành công (302) | Đạt |
| E37 | Trạng thái đơn chuyển sang đã hủy | Đạt |
| E38 | Hủy đơn hoàn lại tồn kho | Đạt |
| E39 | Hủy lần hai không cộng kho thêm | Đạt |
| E40 | Quản trị viên đăng nhập | Đạt |
| E41 | Truy cập /admin trả về 200 | Đạt |
| E42 | không có cảnh báo PHP tại /admin | Đạt |
| E43 | Truy cập /admin/products trả về 200 | Đạt |
| E44 | không có cảnh báo PHP tại /admin/products | Đạt |
| E45 | Truy cập /admin/orders trả về 200 | Đạt |
| E46 | không có cảnh báo PHP tại /admin/orders | Đạt |
| E47 | Truy cập /admin/orders/detail/212 trả về 200 | Đạt |
| E48 | không có cảnh báo PHP tại /admin/orders/detail/212 | Đạt |
| E49 | Truy cập /admin/products/create trả về 200 | Đạt |
| E50 | không có cảnh báo PHP tại /admin/products/create | Đạt |
| E51 | Trang đơn hàng admin không có cảnh báo PHP | Đạt |
| E52 | Admin cập nhật đơn thiếu CSRF token bị từ chối (419) | Đạt |
| E53 | Không cho nhảy trạng thái từ chờ xử lý sang đã giao | Đạt |
| E54 | Sau cập nhật chuyển về trang chi tiết đơn | Đạt |
| E55 | Chuỗi trạng thái một chiều đến shipper đang giao | Đạt |
| E56 | Đang giao thì admin không hủy được đơn | Đạt |
| E57 | Ghi nhận giao thất bại lần 1, đơn vẫn đang giao | Đạt |
| E58 | Khách không hủy được đơn đã giao cho vận chuyển | Đạt |
| E59 | Khách bấm Đã nhận hàng: đơn sang đã nhận, COD tính đã thanh toán | Đạt |
| E60 | Đơn đã nhận hàng cho phép khách đánh giá sản phẩm | Đạt |
| E61 | Còn hạn trả hàng thì admin chưa hoàn thành được | Đạt |
| E62 | Trả hàng mô tả quá ngắn bị từ chối | Đạt |
| E63 | Ảnh minh chứng không phải ảnh thật bị từ chối | Đạt |
| E64 | Gửi yêu cầu trả hàng có ảnh minh chứng | Đạt |
| E65 | Tab Hoàn hàng của admin hiện yêu cầu | Đạt |
| E66 | Duyệt trả hàng: đơn đã trả, hàng về kho | Đạt |
| E67 | Duyệt trả hàng: tiền hoàn vào ví ZenTech | Đạt |
| E68 | Thanh toán bằng ví: đơn đã thanh toán, ví bị trừ | Đạt |
| E69 | Giao thất bại 3 lần: đơn hủy, hàng về kho, tiền về ví | Đạt |
| E70 | Thêm 12 cái bị giới hạn còn 10 | Đạt |
| E71 | Trình duyệt thứ hai đăng nhập cùng tài khoản thấy cùng giỏ | Đạt |
| E72 | Mã của danh mục khác bị từ chối | Đạt |
| E73 | Mã đúng danh mục được áp dụng | Đạt |
| E74 | Bộ lọc dashboard chạy, không cảnh báo PHP | Đạt |
| E75 | Bộ lọc dashboard bỏ qua ngày sai | Đạt |
| E76 | Kiểm tra email: báo email đã được dùng | Đạt |
| E77 | Kiểm tra email: báo sai định dạng | Đạt |
| E78 | Thanh toán điền sẵn địa chỉ mặc định | Đạt |
| E79 | Mã của sản phẩm khác bị từ chối | Đạt |
| E80 | Mã đúng sản phẩm được giảm 50.000đ | Đạt |
| E81 | Chống spam: lần thêm giỏ thứ 21 trong 1 phút bị chặn (429) | Đạt |
| E82 | Nhân viên bán hàng chỉ vào đúng khu vực được phân | Đạt |
| E83 | Thanh menu của Nhân viên bán hàng chỉ hiện mục được phép | Đạt |
| E84 | Quản lý sản phẩm chỉ vào đúng khu vực được phân | Đạt |
| E85 | Thanh menu của Quản lý sản phẩm chỉ hiện mục được phép | Đạt |
| E86 | Quản lý sản phẩm không gửi được thao tác đơn hàng (403) | Đạt |
| E87 | Chuyển khoản SePay: đơn chờ thanh toán | Đạt |
| E88 | Trang đơn hiện mã QR SePay, nội dung chuyển khoản là mã đơn | Đạt |
| E89 | API trạng thái đơn trả JSON cho trang tự cập nhật | Đạt |
| E90 | Khách chưa đăng nhập không xem được trạng thái đơn | Đạt |
| E91 | Chưa nhận tiền chuyển khoản thì chưa xác nhận được đơn | Đạt |
| E92 | Webhook SePay thiếu hoặc sai API Key bị từ chối (401) | Đạt |
| E93 | Webhook SePay dữ liệu hỏng trả 400 | Đạt |
| E94 | Webhook SePay bỏ qua tiền ra và nội dung không có mã đơn | Đạt |
| E95 | Chuyển thiếu tiền: đơn vẫn chờ, lịch sử ghi số còn thiếu | Đạt |
| E96 | SePay báo đủ tiền: đơn tự chuyển sang đã thanh toán | Đạt |
| E97 | SePay gửi lại cùng giao dịch: không ghi nhận lần hai | Đạt |
| E98 | Admin xác nhận tay đã nhận tiền chuyển khoản | Đạt |
| E99 | Admin ghi nhận giao thành công theo báo của ĐVVC, bắt đầu tính hạn trả hàng | Đạt |
| E100 | API trạng thái báo đơn đã đổi | Đạt |
| E101 | API báo đơn mới trả mã đơn mới nhất | Đạt |
| E102 | Tab biến thể tìm được theo SKU | Đạt |
| E103 | Tab biến thể: giá khuyến mãi lớn hơn giá gốc bị từ chối | Đạt |
| E104 | Tab biến thể: lưu giá và tồn kho mới | Đạt |
| E105 | Trang khách hàng tìm được theo email | Đạt |
| E106 | Khóa tài khoản khách: khách bị đăng xuất | Đạt |
| E107 | Mở khóa tài khoản khách | Đạt |
| E108 | Không khóa được tài khoản nhân viên từ trang khách hàng | Đạt |
| E109 | Khách hàng không vào được khu quản trị | Đạt |

### 2.2 Luồng nghiệp vụ (101 ca)

| Mã | Khu vực | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| F01 | Đăng ký | Báo lỗi dữ liệu sai (email, mật khẩu ngắn, xác nhận lệch) | Đạt |
| F02 | Đăng ký | Giữ lại tên và số điện thoại đã nhập sau khi báo lỗi | Đạt |
| F03 | Đăng nhập | Sai thông tin: báo lỗi chung, không lộ email có tồn tại hay không | Đạt |
| F04 | Đăng ký | Đăng ký thành công và có thông báo | Đạt |
| F05 | Giỏ hàng | Thêm vào giỏ (AJAX) trả về số lượng | Đạt |
| F06 | Thanh toán | Báo lỗi tên, số điện thoại không hợp lệ | Đạt |
| F07 | Thanh toán | Giữ lại địa chỉ đã nhập sau khi báo lỗi | Đạt |
| F08 | Thanh toán | Đặt hàng thành công, hiện thông báo | Đạt |
| F09 | Thanh toán | Trừ tồn kho đúng số lượng đặt | Đạt |
| F10 | Đơn hàng | Hủy đơn đang chờ: đổi trạng thái và có thông báo | Đạt |
| F11 | Mã giảm giá | Tính đúng: 10% của 1 triệu, giảm cố định, dưới mức tối thiểu bị từ chối | Đạt |
| F12 | Mã giảm giá | Mã sai: báo lỗi, không tạo đơn, giữ giỏ hàng | Đạt |
| F13 | Mã giảm giá | Dùng ZENTECH10: lưu đúng số tiền giảm, tổng = tạm tính + ship - giảm | Đạt |
| F14 | Mã giảm giá | Tăng số lượt đã dùng của mã | Đạt |
| F15 | Mã giảm giá | Trang chi tiết đơn hiện dòng mã giảm giá | Đạt |
| F16 | Mã giảm giá | Hủy đơn trả lại lượt dùng mã | Đạt |
| F17 | Đơn hàng | Hủy đơn hoàn lại tồn kho | Đạt |
| F18 | Đơn hàng | Hủy lần hai không cộng kho thêm | Đạt |
| F19 | Đăng nhập | Đăng xuất có thông báo | Đạt |
| F20 | Bộ lọc | Chọn nhiều thương hiệu cho ra nhiều kết quả hơn một thương hiệu | Đạt |
| F21 | Bộ lọc | Chọn nhiều loại sản phẩm | Đạt |
| F22 | Bộ lọc | Liên kết cũ ?category=slug vẫn dùng được | Đạt |
| F23 | Bộ lọc | Không có kết quả: hiện trạng thái trống có nút đặt lại | Đạt |
| F24 | Bộ lọc | Tham số lạ không gây lỗi PHP | Đạt |
| F25 | Tìm kiếm | API gợi ý trả về kết quả JSON | Đạt |
| F26 | Thương hiệu | Trang riêng của hãng chuyển sang danh sách đã lọc | Đạt |
| F27 | Admin | Thêm sản phẩm thiếu tên: báo lỗi | Đạt |
| F28 | Admin | Từ chối giá bán âm | Đạt |
| F29 | Admin | Từ chối giá khuyến mãi lớn hơn giá gốc | Đạt |
| F30 | Admin | Thêm sản phẩm hợp lệ thành công | Đạt |
| F31 | Admin | Xóa mềm sản phẩm (is_active = 0) | Đạt |
| F32 | Mã giảm giá | Nút Áp dụng: xem trước tiền giảm và tổng | Đạt |
| F33 | Mã giảm giá | Nút Áp dụng: mã sai trả lỗi 422 | Đạt |
| F34 | Mã giảm giá | Trang thanh toán có nút Áp dụng | Đạt |
| F35 | Tài khoản | Cập nhật họ tên, số điện thoại | Đạt |
| F36 | Tài khoản | Từ chối thông tin sai định dạng | Đạt |
| F37 | Tài khoản | Đổi mật khẩu: mật khẩu hiện tại sai bị từ chối | Đạt |
| F38 | Tài khoản | Đổi mật khẩu thành công, đăng nhập được bằng mật khẩu mới | Đạt |
| F39 | Tài khoản | Thêm địa chỉ vào sổ địa chỉ | Đạt |
| F40 | Tài khoản | Trang thanh toán cho chọn nhanh địa chỉ đã lưu | Đạt |
| F41 | Tài khoản | Xóa địa chỉ | Đạt |
| F42 | Đánh giá | Chưa nhận hàng thì không được đánh giá | Đạt |
| F43 | Đánh giá | Đã nhận hàng: trang sản phẩm hiện form đánh giá | Đạt |
| F44 | Đánh giá | Gửi đánh giá thành công và hiện trên trang | Đạt |
| F45 | Đánh giá | Mỗi sản phẩm chỉ đánh giá một lần | Đạt |
| F46 | Quên mật khẩu | Yêu cầu tạo liên kết đặt lại (môi trường thử nghiệm) | Đạt |
| F47 | Quên mật khẩu | Email lạ: thông báo chung, không lộ tài khoản có tồn tại | Đạt |
| F48 | Quên mật khẩu | Trang đặt lại hiện form khi token hợp lệ | Đạt |
| F49 | Quên mật khẩu | Mật khẩu mới ngắn bị từ chối | Đạt |
| F50 | Quên mật khẩu | Đặt lại xong đăng nhập được bằng mật khẩu mới | Đạt |
| F51 | Quên mật khẩu | Token dùng một lần: dùng lại bị từ chối | Đạt |
| F52 | Hết phiên | Khách 117 phút không thao tác vẫn còn đăng nhập | Đạt |
| F53 | Hết phiên | Khách quá 2 giờ không thao tác bị đăng xuất, có thông báo | Đạt |
| F54 | Hết phiên | Admin 28 phút không thao tác vẫn vào được | Đạt |
| F55 | Hết phiên | Admin quá 30 phút không thao tác bị đăng xuất, có thông báo | Đạt |
| F56 | Admin tồn kho | Có banner cảnh báo sản phẩm sắp hết hàng | Đạt |
| F57 | Admin tồn kho | Lọc 'Có biến thể sắp hết': hiện huy hiệu, sản phẩm ít hàng nhất đứng đầu | Đạt |
| F58 | Admin tồn kho | Lọc 'Còn đủ hàng': không có huy hiệu sắp hết/hết hàng | Đạt |
| F59 | Admin tồn kho | Lọc 'Có biến thể hết hàng': số sản phẩm khớp database | Đạt |
| F60 | Admin tồn kho | Tham số lạ không gây lỗi | Đạt |
| F61 | Chuyển động | Trang khách nạp motion.css và motion.js | Đạt |
| F62 | Chuyển động | Tệp motion được phục vụ (200) | Đạt |
| F63 | Chuyển động | Hỗ trợ giảm chuyển động (prefers-reduced-motion) | Đạt |
| F64 | Chuyển động | Trang admin không nạp hiệu ứng nền | Đạt |
| F65 | Thêm nhanh | Chỉ gửi product_id: thêm phiên bản còn hàng rẻ nhất | Đạt |
| F66 | Thêm nhanh | Sản phẩm hết hàng: báo lỗi, không thêm | Đạt |
| F67 | Thêm nhanh | Thẻ sản phẩm có nút thêm vào giỏ kèm nhãn cho trình đọc màn hình | Đạt |
| F68 | Thêm nhanh | Trang chi tiết có thanh mua hàng cho điện thoại | Đạt |
| F69 | Yêu thích | Chưa lưu gì: hiện trạng thái trống có nút xem sản phẩm | Đạt |
| F70 | Yêu thích | Bấm tim: lưu sản phẩm, trả về số lượng | Đạt |
| F71 | Yêu thích | Hai phiên truy cập độc lập không dùng chung danh sách yêu thích | Đạt |
| F72 | Yêu thích | Trang Yêu thích liệt kê sản phẩm đã lưu và hiện số trên header | Đạt |
| F73 | Yêu thích | Thẻ sản phẩm có nút tim kèm nhãn và trạng thái | Đạt |
| F74 | Yêu thích | Bấm lần hai: bỏ khỏi danh sách | Đạt |
| F75 | So sánh | So sánh 3 sản phẩm: có đủ tên cả ba, bảng có tiêu đề cột/hàng | Đạt |
| F76 | So sánh | Hàng khác nhau được đánh dấu, có ô lọc điểm khác biệt | Đạt |
| F77 | So sánh | Quá 3 sản phẩm: chỉ lấy 3 đầu | Đạt |
| F78 | So sánh | Chỉ 1 sản phẩm hoặc id sai: báo cần ít nhất 2, không lỗi | Đạt |
| F79 | So sánh | Thẻ sản phẩm có nút So sánh | Đạt |
| F80 | Tiếp cận | Ô số lượng, ô tìm kiếm, ô ZenBot và nút gửi đều có nhãn | Đạt |
| F81 | Tiếp cận | Trang đăng nhập, đăng ký, quên mật khẩu, 404 có h1 và mô tả meta | Đạt |
| F82 | Giao diện | Trang chủ: tiêu đề lớn căn giữa và ô loại sản phẩm | Đạt |
| F83 | Giao diện | Trang sản phẩm: thanh con cố định có tên, đường tắt và nút Mua | Đạt |
| F84 | Giao diện | Các đích của đường tắt tồn tại (tổng quan, tab, liên quan) | Đạt |
| F85 | Giao diện | Tệp apple.css được nạp và phục vụ | Đạt |
| F86 | Giao diện | Tiêu đề lớn thống nhất ở các trang danh sách, giỏ, yêu thích, đăng nhập, đăng ký, 404 | Đạt |
| F87 | Giao diện | Đã bỏ hiệu ứng vòng tròn khi bấm | Đạt |
| F88 | Giao diện | Trang 404 không bị mã hóa ký tự hai lần | Đạt |
| F89 | Chi tiết | Admin khóa tài khoản khi khách đang đăng nhập: bị đăng xuất ở lần tải trang kế tiếp, có thông báo | Đạt |
| F90 | Chi tiết | Giá đổi sau khi đã bỏ vào giỏ: giỏ hiện giá mới và báo cho khách | Đạt |
| F91 | Chi tiết | Sửa số lượng vượt kho: giảm về đúng số còn và báo lý do | Đạt |
| F92 | Chi tiết | Đăng xuất xóa giỏ hàng (người sau trên cùng máy không thấy) | Đạt |
| F93 | Admin mã giảm giá | Xem danh sách mã | Đạt |
| F94 | Admin mã giảm giá | Tạo mã mới (tự viết hoa) | Đạt |
| F95 | Admin mã giảm giá | Từ chối mã trùng | Đạt |
| F96 | Admin mã giảm giá | Từ chối giảm trên 100% | Đạt |
| F97 | Admin mã giảm giá | Bật/tắt mã | Đạt |
| F98 | Hồi quy | Trường form dạng mảng không làm trang lỗi nghiêm trọng | Đạt |
| F99 | Hồi quy | Tham số URL dạng mảng (?sort[]=x, ?q[]=a) không có cảnh báo PHP | Đạt |
| F100 | Hồi quy | Đăng xuất đổi mã phiên | Đạt |
| F101 | Hồi quy | Phí ship tính theo giá hiện tại trong database, không theo giá cũ trong giỏ | Đạt |

---

## 3. Lỗi phát hiện và đã sửa trong quá trình kiểm thử

| # | Lỗi | Mức độ | Cách xử lý |
|---|---|---|---|
| 1 | Mọi form POST, kể cả của quản trị, không có chống CSRF; đăng xuất dùng GET | Nghiêm trọng | Thêm CSRF token kiểm tra tập trung ở bộ định tuyến; đăng xuất chuyển sang POST |
| 2 | Hủy đơn không hoàn lại tồn kho | Nghiêm trọng | Hủy trong một giao dịch, khóa dòng, hoàn kho, ghi log; chuyển trạng thái đơn theo bảng chuyển hợp lệ |
| 3 | Chọn màu và phiên bản không tồn tại vẫn thêm nhầm biến thể khác vào giỏ | Nghiêm trọng | Tổ hợp không có bị mờ gạch, bấm vào tự chuyển sang biến thể có thật |
| 4 | Chọn biến thể hết hàng làm hỏng toàn bộ bộ chọn (giá, ảnh không cập nhật), nút Mua ngay không bị khóa | Nghiêm trọng | Dựng lại khối tồn kho, khóa cả hai nút mua khi hết hàng |
| 5 | Trang chi tiết sản phẩm lỗi cú pháp và hằng số không tồn tại, dừng giữa trang | Nghiêm trọng | Sửa mã, bỏ cấu trúc HTML lồng nhau, truyền đủ dữ liệu thông số |
| 6 | Dữ liệu nhập bị mã hóa HTML trước khi lưu, làm sai cả mật khẩu chứa ký tự đặc biệt | Cao | Chỉ cắt khoảng trắng khi nhận, mã hóa lúc hiển thị |
| 7 | Không có thông báo sau đăng ký, đặt hàng, hủy đơn, đăng xuất | Cao | Hiển thị thông báo nổi ở mọi trang |
| 8 | Admin lưu được giá bán âm và giá khuyến mãi lớn hơn giá gốc | Cao | Thêm kiểm tra ở máy chủ kèm thông báo chỉ rõ biến thể lỗi |
| 9 | Nút "Thêm vào giỏ" đưa người dùng sang trang JSON thô | Cao | Gửi bằng AJAX, có thông báo và cập nhật số trên giỏ |
| 10 | Phân trang admin đọc sai khóa; liên kết admin dẫn tới trang 404; nhiều đường dẫn không tồn tại (tìm kiếm, số lượng giỏ, yêu thích) | Trung bình | Sửa khóa, sửa liên kết, thêm các đường dẫn thiếu |
| 11 | Gợi ý phím mũi tên và Enter ở ô tìm kiếm có hiển thị nhưng không hoạt động | Trung bình | Làm chức năng chạy thật, thêm tô sáng từ khóa và xem tất cả kết quả |
| 12 | Mất dữ liệu đã nhập khi báo lỗi đăng ký hoặc thanh toán | Trung bình | Giữ lại dữ liệu đã nhập |
| 13 | Trạng thái yêu thích mất khi tải lại trang | Thấp | Lấy trạng thái từ máy chủ |
| 14 | Màu xanh lá chỉ đạt tương phản 4,43:1, dưới chuẩn AA | Thấp | Đổi sang màu đậm hơn (5,4:1) |
| 15 | Trường form hoặc tham số URL dạng mảng (`full_name[]=x`, `?sort[]=x`) làm trang lỗi nghiêm trọng, lộ đường dẫn file | Cao | Hàm đọc dữ liệu bỏ qua giá trị dạng mảng; có test hồi quy |
| 16 | Đăng xuất giữ nguyên mã phiên cũ | Trung bình | Đổi mã phiên sau khi đăng xuất |
| 17 | Phí ship tính theo giá cũ trong giỏ, khác giá thật lấy từ database khi đặt hàng | Trung bình | Tính phí ở `OrderModel` từ tạm tính lấy lại từ database |
| 18 | Tài khoản demo trong README không đăng nhập được (mật khẩu không khớp hash); file schema chứa hash giả | Trung bình | Đặt lại mật khẩu 4 tài khoản demo, sửa hash trong file schema |
| 19 | Điểm cuối ZenBot cho mọi trang web gọi, không giới hạn số tin, đặt khóa API trong URL; câu trả lời mẫu nêu showroom và hotline không có thật | Trung bình | Bỏ CORS, giới hạn 15 tin trong 10 phút mỗi phiên, gửi khóa qua header, sửa nội dung theo chính sách thật |
| 20 | Cấu hình cố định: luôn bật hiển thị lỗi, `root` không mật khẩu | Trung bình | Đọc từ biến môi trường, mặc định chỉ bật hiển thị lỗi khi chạy ở localhost |
| 21 | Website cần internet mới hiển thị đúng (Tailwind, phông chữ, ảnh sản phẩm tải từ máy chủ ngoài) | Trung bình | Tải sẵn Tailwind, phông Be Vietnam Pro và toàn bộ ảnh sản phẩm về `public/` |
| 22 | Mã chết: 2 trang cũ, 1 bản sao API, 1 hàm AJAX không có route, tổng tồn kho bị nhân bội ở 3 truy vấn | Thấp | Xóa |
| 23 | Trang đăng ký hứa "nhận ngay voucher 50.000₫" và trang giới thiệu có showroom, hotline không có thật | Thấp | Gỡ nội dung sai, viết lại theo đúng chính sách thực tế |

---

## 4. Tồn đọng và giới hạn

- **Thanh toán:** thanh toán online là giả lập; webhook SePay mới được thử bằng thông báo giả lập đúng định dạng, chưa chạy với tài khoản ngân hàng thật.
- **Email:** chưa gửi email thật; ở môi trường thử, liên kết đặt lại mật khẩu hiện ngay trên trang.
- **ZenBot:** khi chưa có khóa API, trả lời bằng bộ câu mẫu theo chủ đề.
- **Chưa kiểm thử:** tải đồng thời nhiều người đặt cùng một sản phẩm; trình duyệt Safari và Firefox; trình đọc màn hình thật.
- **Ảnh sản phẩm** đã lưu trên máy; 7 sản phẩm mẫu ban đầu không có ảnh nên hiện ảnh thay thế. Giới hạn số tin của ZenBot đếm theo phiên, người xóa cookie sẽ qua mặt được; khi đưa lên mạng cần đếm theo IP.
- **Form thêm, sửa sản phẩm** của quản trị chưa giữ lại dữ liệu đã nhập khi báo lỗi.

## 5. Cách chạy lại kiểm thử

```bash
cd "dự án 1"
/Applications/XAMPP/xamppfiles/bin/php -S localhost:8001 -t public/ &
python3 scratch/e2e_test.py
python3 scratch/flow_tests.py
node scratch/variant_picker_test.js
```

Các script tự tạo dữ liệu thử và xóa sau khi chạy xong.
