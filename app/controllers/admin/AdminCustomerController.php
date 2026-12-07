<?php
/**
 * ZenTech AdminCustomerController
 * Quản lý tài khoản khách hàng: danh sách, tìm kiếm, số đơn, tổng chi tiêu, khóa / mở khóa.
 */
class AdminCustomerController extends BaseController
{
    public function __construct()
    {
        parent::__construct();
        $this->requireAdmin();
    }

    public function index(): void
    {
        $search = trim($this->getGet('q', ''));
        $where = "r.name = 'customer'"; $params = [];
        if ($search !== '') {
            $where .= ' AND (u.full_name LIKE :kw OR u.email LIKE :kw OR u.phone LIKE :kw)';
            $params[':kw'] = '%' . $search . '%';
        }
        $sql = "SELECT u.id, u.full_name, u.email, u.phone, u.is_active, u.wallet_balance, u.created_at,
                       COUNT(o.id) AS order_count,
                       COALESCE(SUM(CASE WHEN o.status IN ('delivered', 'completed') THEN o.total_amount END), 0) AS spent
                FROM users u JOIN roles r ON r.id = u.role_id LEFT JOIN orders o ON o.user_id = u.id
                WHERE $where GROUP BY u.id ORDER BY u.created_at DESC";
        $result = (new UserModel($this->pdo))->paginate($sql, $params, max(1, (int) $this->getGet('page', 1)), 15);
        $this->render('admin/customers/index', ['customers' => $result['items'], 'page' => $result['current_page'], 'pages' => $result['total_pages'],
            'total' => $result['total'], 'search' => $search], 'admin');
    }

    /** POST - Khóa / mở khóa tài khoản khách (không áp dụng cho tài khoản quản trị). Tài khoản bị khóa bị đăng xuất ở lần tải trang kế tiếp. */
    public function toggle(int $id): void
    {
        $st = $this->pdo->prepare("UPDATE users u JOIN roles r ON r.id = u.role_id SET u.is_active = 1 - u.is_active WHERE u.id = ? AND r.name = 'customer'");
        $st->execute([$id]);
        $this->setFlash($st->rowCount() ? 'success' : 'error', $st->rowCount() ? 'Đã cập nhật trạng thái tài khoản.' : 'Không tìm thấy tài khoản khách hàng.');
        $this->redirect('/admin/customers' . ($this->getPost('q', '') !== '' ? '?q=' . urlencode($this->getPost('q')) : ''));
    }
}
