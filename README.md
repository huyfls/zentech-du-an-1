# ZenTech: website bán gaming gear và đồ công nghệ

Đồ án môn Dự án 1 – Lập trình website, Nhóm 1. Giảng viên hướng dẫn: Trương Công Kiên.

**Công nghệ:** PHP 8.2.4 (tự xây dựng mô hình MVC, không dùng framework), MariaDB 10.4.28 qua PDO, Tailwind CSS 3.4.0, JavaScript thuần.

## Chức năng

**Khách hàng**
- Danh sách sản phẩm có bộ lọc (loại, thương hiệu, khoảng giá), sắp xếp, tìm kiếm nhanh `Ctrl + K`, so sánh, yêu thích.
- Trang sản phẩm: chọn màu và phiên bản, giá, ảnh và tồn kho đổi ngay; thông số kỹ thuật; đánh giá của người đã mua.
- Giỏ hàng lưu theo tài khoản. Thanh toán COD, online (mô phỏng), chuyển khoản QR qua SePay, ví ZenTech.
- Đặt hàng không cần đăng nhập bằng số điện thoại; nhân viên gọi xác nhận; tra cứu đơn bằng mã đơn và số điện thoại.
- Theo dõi đơn qua 7 bước, trang đơn tự cập nhật; hủy đơn; trả hàng trong 7 ngày kèm ảnh minh chứng.
- Trợ lý ZenBot gợi ý sản phẩm (dùng Gemini khi có khóa API, nếu không thì trả lời theo bộ câu mẫu).

**Quản trị** – ba vai trò, mỗi vai trò chỉ vào được khu vực của mình
- Tổng quan doanh thu và đơn hàng theo thời gian.
- Đơn hàng theo luồng trạng thái một chiều, gọi xác nhận đơn, ghi giao thất bại hoặc giao thành công, duyệt trả hàng.
- Danh mục, sản phẩm, biến thể (giá, tồn kho), mã giảm giá theo phạm vi, quản lý khách hàng.

**An toàn dữ liệu:** đặt hàng trong một giao dịch có khóa dòng (`SELECT ... FOR UPDATE`); đơn COD chỉ trừ kho khi nhân viên xác nhận; chống CSRF, SQL injection, XSS; mật khẩu băm bcrypt; giới hạn đăng nhập sai.

## Cấu trúc thư mục

```
app/        core (Router, Acl, Csrf, BaseController, BaseModel), controllers, models, views
config/     app.php (cấu hình), database.php (kết nối PDO)
database/   zentech_full_dump.sql (dữ liệu đầy đủ), zentech_schema.sql (28 bảng, dữ liệu mẫu nhỏ), migrations/, seeds/
public/     index.php (điểm vào duy nhất), assets/, uploads/, api/ai-assistant.php
windows/    file cài đặt và chạy trên Windows
scratch/    bộ kiểm thử tự động
docs/       báo cáo Dự án 1, bảng ca kiểm thử, bản mẫu giao diện (index.html, chạy trên GitHub Pages)
```

## Chạy trên macOS

1. Bật MySQL trong XAMPP, tạo database `zentech_db` (utf8mb4) rồi nạp `database/zentech_full_dump.sql`.
2. Chạy web:
   ```bash
   /Applications/XAMPP/xamppfiles/bin/php -S localhost:8001 -t public/
   ```
3. Mở `http://localhost:8001` (trang quản trị: `/admin`).

## Chạy trên Windows

1. Cài XAMPP bản PHP 8.2 vào `C:\xampp`, mở XAMPP Control Panel và **Start MySQL**.
2. Tải code (Code → Download ZIP) và giải nén vào thư mục không dấu, không khoảng trắng, ví dụ `D:\zentech`.
3. Bấm đúp `windows\1_cai_dat.bat` (lần đầu): nạp database và tải ảnh sản phẩm Apple. Chạy lại file này sẽ ghi đè database bằng dữ liệu gốc.
4. Bấm đúp `windows\2_chay_web.bat`, trình duyệt tự mở `http://localhost:8001`.

| Gặp lỗi | Cách xử lý |
|---|---|
| Không tìm thấy XAMPP | Mở 2 file `.bat` bằng Notepad, sửa `set "XAMPP=C:\xampp"` cho đúng thư mục |
| MySQL không chạy hoặc cổng 3306 bị chiếm | Start MySQL trong XAMPP; tắt MySQL khác trên máy |
| Thiếu extension | Trong `C:\xampp\php\php.ini`, bỏ dấu `;` trước `extension=pdo_mysql`, `mbstring`, `fileinfo` |
| Cổng 8001 đang dùng | Trong `2_chay_web.bat`, đổi `set "PORT=8001"` thành `8002` |
| Sản phẩm Apple không có ảnh | Tải `apple_images.zip` ở [Releases](https://github.com/huyfls/zentech-du-an-1/releases/tag/anh-apple-v1), giải nén vào `public\uploads\products\` |

## Tài khoản demo

| Vai trò | Email | Mật khẩu |
|---|---|---|
| Quản trị viên (toàn quyền) | `quantri@zentech.vn` | `Zentech@123` |
| Nhân viên bán hàng (tổng quan, đơn hàng, hoàn hàng) | `donhang@zentech.vn` | `Zentech@123` |
| Quản lý sản phẩm (tổng quan, danh mục, sản phẩm, biến thể, mã giảm giá) | `sanpham@zentech.vn` | `Zentech@123` |
| Khách hàng | `nguyenvanan@gmail.com` | `Password@123` |
| Khách hàng | `tranthibinh@gmail.com` | `Password@123` |

Mã giảm giá để thử: `ZENTECH10`, `GAMING200K`, `NEWUSER50K`.

## Cấu hình

Mặc định theo XAMPP (MySQL `root`, không mật khẩu). Khi mở trực tiếp trên máy, web chạy ở chế độ phát triển (hiện lỗi chi tiết, hiện liên kết đặt lại mật khẩu vì chưa gửi email); truy cập qua tunnel hoặc máy chủ thật luôn ở chế độ production. Trên máy chủ thật đặt biến môi trường `APP_URL`, `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASS`, `GEMINI_API_KEY` và dùng tài khoản MySQL riêng.

**Chuyển khoản qua SePay:** đặt `SEPAY_BANK` (ví dụ `SeABank`), `SEPAY_ACCOUNT`, `SEPAY_NAME`, `SEPAY_API_KEY`; trên [my.sepay.vn](https://my.sepay.vn) thêm webhook *Có tiền vào* tới `https://<địa chỉ web>/webhook/sepay`, xác thực *API Key*. Chưa đặt khóa thì webhook từ chối mọi yêu cầu, nhân viên vẫn bấm "Đã nhận tiền" được.

## Kiểm thử

Khi web đang chạy ở `localhost:8001`:

```bash
python3 scratch/e2e_test.py          # trang, bảo mật, đơn hàng, quản trị, SePay, đặt hàng không đăng nhập
python3 scratch/flow_tests.py        # luồng nghiệp vụ và các lỗi đã sửa
node scratch/variant_picker_test.js  # logic bộ chọn biến thể
```

Các script tự tạo dữ liệu thử và xóa sau khi chạy. Danh sách đầy đủ các ca: `docs/ZenTech_Ca_Kiem_Thu.xlsx`.

## Dữ liệu sản phẩm

403 sản phẩm, 1.255 biến thể, 34 thương hiệu. Tên, giá và ảnh lấy từ trang công khai của CellphoneS làm dữ liệu mẫu, chỉ dùng cho học tập; tồn kho, lượt bán, lượt xem là số giả lập. Ảnh 73 dòng máy Apple (~1,6 GB) không nằm trong repo mà ở mục [Releases](https://github.com/huyfls/zentech-du-an-1/releases/tag/anh-apple-v1).
