<?php
/**
 * WebhookController.php
 * Nhận thông báo biến động số dư từ SePay (https://docs.sepay.vn/tich-hop-webhooks.html)
 */
class WebhookController extends BaseController
{
    /** POST (JSON) - SePay gọi khi tài khoản có giao dịch. Xác thực bằng header "Authorization: Apikey ...". */
    public function sepay(): void
    {
        // getallheaders() vì Apache không đưa Authorization vào $_SERVER; chưa cấu hình khóa thì từ chối tất cả
        $auth = array_change_key_case(getallheaders())['authorization'] ?? '';
        if (SEPAY_API_KEY === '' || !hash_equals('Apikey ' . SEPAY_API_KEY, $auth)) {
            $this->renderJson(['success' => false, 'message' => 'Sai API Key'], 401);
            return;
        }
        $d = json_decode((string) file_get_contents('php://input'), true);
        if (!is_array($d) || !is_scalar($d['id'] ?? null) || !is_numeric($d['transferAmount'] ?? null) || !is_string($d['content'] ?? null)) {
            $this->renderJson(['success' => false, 'message' => 'Dữ liệu không hợp lệ'], 400);
            return;
        }
        // Tiền ra hoặc nội dung không có mã đơn: không liên quan tới đơn hàng, vẫn báo đã nhận
        if (($d['transferType'] ?? '') === 'in' && preg_match('/ZT\d{8}[0-9A-F]{4}/i', $d['content'], $m)) {
            $ok = (new OrderModel($this->pdo))->receiveTransfer(strtoupper($m[0]), (int) $d['transferAmount'], (string) $d['id']);
            if (!$ok) { // lỗi CSDL: trả 500 để SePay gửi lại
                $this->renderJson(['success' => false, 'message' => 'Chưa ghi nhận được'], 500);
                return;
            }
        }
        $this->renderJson(['success' => true]);
    }
}
