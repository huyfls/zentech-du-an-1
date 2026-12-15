<?php
/**
 * ZenTech Acl — phân quyền trang quản trị theo vai trò (roles.name).
 * Mỗi tài khoản quản trị chỉ vào được các khu vực của vai trò mình; kiểm tra tập trung ở Router.
 */
class Acl
{
    /** vai trò -> [tên hiển thị, các khu vực /admin/<khu vực> được vào] */
    public const ROLES = [
        'admin'           => ['Quản trị viên',      ['dashboard', 'categories', 'products', 'variants', 'orders', 'returns', 'coupons', 'customers']],
        'staff'           => ['Nhân viên bán hàng', ['dashboard', 'orders', 'returns']],
        'product_manager' => ['Quản lý sản phẩm',   ['dashboard', 'categories', 'products', 'variants', 'coupons']],
    ];

    public static function isBackOffice(?string $role): bool
    {
        return $role !== null && isset(self::ROLES[$role]);
    }

    /** Người đang đăng nhập có được vào khu vực $area không. */
    public static function can(string $area): bool
    {
        return in_array($area, self::ROLES[$_SESSION['staff_role'] ?? '-'][1] ?? [], true);
    }

    /** '/admin/orders/detail/5' -> 'orders', '/admin' -> 'dashboard' */
    public static function areaOf(string $path): string
    {
        return preg_match('#^/admin/([a-z]+)#', $path, $m) ? $m[1] : 'dashboard';
    }

    public static function label(): string
    {
        return self::ROLES[$_SESSION['staff_role'] ?? '-'][0] ?? 'Quản trị viên';
    }

    /** Ghi vai trò vào session sau khi đăng nhập / khi vai trò đổi. */
    public static function apply(?string $role): void
    {
        $_SESSION['user_role']  = self::isBackOffice($role) ? 'admin' : 'customer'; // 'admin' = được vào khu quản trị
        $_SESSION['staff_role'] = self::isBackOffice($role) ? $role : null;
    }
}
