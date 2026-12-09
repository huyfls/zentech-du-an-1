<?php
/**
 * Cấu hình ứng dụng ZenTech
 */

// Giờ Việt Nam cho cả PHP và MySQL (XAMPP mặc định Europe/Berlin, lệch 6 tiếng so với giờ của database)
date_default_timezone_set('Asia/Ho_Chi_Minh');

// Môi trường: 'development' | 'production'
// Môi trường: biến APP_ENV nếu có; mặc định 'development' khi chạy trên máy (localhost), còn lại là 'production'
// Chỉ coi là chạy trên máy cá nhân khi truy cập thẳng từ chính máy này. Tunnel Cloudflare chuyển tiếp từ localhost nhưng
// kèm header X-Forwarded-For / CF-Connecting-IP, nên vẫn là production: không hiện lỗi chi tiết và liên kết đặt lại mật khẩu.
$isLocalHost = PHP_SAPI === 'cli' || (in_array($_SERVER['REMOTE_ADDR'] ?? '', ['127.0.0.1', '::1'], true)
    && empty($_SERVER['HTTP_X_FORWARDED_FOR']) && empty($_SERVER['HTTP_CF_CONNECTING_IP']) && empty($_SERVER['HTTP_FORWARDED']));
define('APP_ENV',      getenv('APP_ENV') ?: ($isLocalHost ? 'development' : 'production'));
define('APP_NAME',     'ZenTech');
// Tự động phát hiện APP_URL theo môi trường chạy (PHP dev server hoặc Apache XAMPP)
$baseDir = isset($_SERVER['SCRIPT_NAME']) ? str_replace('\\', '/', dirname($_SERVER['SCRIPT_NAME'])) : '';
$baseDir = ($baseDir === '/' || $baseDir === '.') ? '' : $baseDir;
// Sau tunnel/proxy (Cloudflare) trình duyệt dùng HTTPS nhưng PHP chỉ thấy HTTP nội bộ nên đọc thêm X-Forwarded-Proto
$scheme = ((!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https') ? 'https://' : 'http://';
$httpHost = $_SERVER['HTTP_HOST'] ?? 'localhost:8000';
// Trên máy chủ thật nên đặt biến APP_URL để không phụ thuộc vào header Host do người dùng gửi
define('APP_URL', rtrim(getenv('APP_URL') ?: $scheme . $httpHost . $baseDir, '/'));
define('APP_VERSION',  '1.0.0');

// Đường dẫn thư mục gốc
define('BASE_PATH',    dirname(__DIR__));
define('APP_PATH',     BASE_PATH . '/app');
define('PUBLIC_PATH',  BASE_PATH . '/public');
define('VIEW_PATH',    APP_PATH  . '/views');
define('UPLOAD_PATH',  PUBLIC_PATH . '/uploads');

// Phân trang
define('PER_PAGE', 12);

// Session
define('SESSION_LIFETIME', 86400); // 24 giờ

// AI API (Gemini)
define('GEMINI_API_KEY',  getenv('GEMINI_API_KEY') ?: 'YOUR_GEMINI_API_KEY_HERE');
define('GEMINI_API_URL',  'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent');

// Chuyển khoản qua SePay: khách quét mã QR, SePay gọi POST /webhook/sepay khi tiền về và đơn tự chuyển sang đã thanh toán.
// Đặt các biến môi trường này theo tài khoản đã liên kết trên my.sepay.vn. Không ghi API Key thật vào mã nguồn.
define('SEPAY_BANK',    getenv('SEPAY_BANK') ?: 'SeABank'); // tên ngắn theo https://vietqr.app/banks.json
define('SEPAY_ACCOUNT', getenv('SEPAY_ACCOUNT') ?: '000000000000');
define('SEPAY_NAME',    getenv('SEPAY_NAME') ?: 'CONG TY ZENTECH (DEMO)');
define('SEPAY_API_KEY', getenv('SEPAY_API_KEY') ?: ''); // để trống thì webhook từ chối mọi yêu cầu

// Hiển thị lỗi theo môi trường
if (APP_ENV === 'development') {
    error_reporting(E_ALL);
    ini_set('display_errors', 1);
} else {
    error_reporting(0);
    ini_set('display_errors', 0);
}
