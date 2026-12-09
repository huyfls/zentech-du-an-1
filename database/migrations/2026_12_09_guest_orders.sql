-- Đặt hàng không cần đăng nhập: orders.user_id = NULL, nhân viên gọi điện xác nhận rồi mới trừ kho
--   stock_held : 1 = đơn đang giữ hàng (đã trừ kho), 0 = chưa trừ hoặc đã trả về kho
--   call_count : số lần gọi xác nhận mà không liên lạc được
ALTER TABLE orders
  ADD COLUMN IF NOT EXISTS stock_held TINYINT(1) NOT NULL DEFAULT 1 AFTER delivered_at,
  ADD COLUMN IF NOT EXISTS call_count TINYINT UNSIGNED NOT NULL DEFAULT 0 AFTER stock_held;
-- Khách không đăng nhập cũng gửi được yêu cầu trả hàng (user_id = NULL, hoàn tiền qua ngân hàng)
ALTER TABLE order_returns MODIFY user_id INT UNSIGNED NULL;
