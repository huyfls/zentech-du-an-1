<?php
/**
 * ZenTech CategoryModel
 * Quản lý danh mục sản phẩm (cây đa cấp cha - con)
 */
class CategoryModel extends BaseModel
{
    /**
     * Danh mục đang hoạt động và có sản phẩm (kể cả của danh mục con)
     */
    public function getAll(): array
    {
        $sql = "
            SELECT c.*, parent.name AS parent_name,
                   (SELECT COUNT(*) FROM categories k WHERE k.parent_id = c.id) AS child_count
            FROM categories c
            LEFT JOIN categories parent ON parent.id = c.parent_id
            WHERE c.is_active = 1
              AND EXISTS (SELECT 1 FROM products p
                          LEFT JOIN categories pc ON pc.id = p.category_id
                          WHERE p.is_active = 1 AND (pc.id = c.id OR pc.parent_id = c.id))
            ORDER BY c.sort_order ASC, c.id ASC
        ";
        return $this->rawQuery($sql);
    }

    /**
     * Lấy danh mục kèm số lượng sản phẩm
     */
    public function getWithProductCount(): array
    {
        $sql = "
            SELECT 
                c.id,
                c.name,
                c.slug,
                c.image_url,
                COUNT(p.id) AS product_count
            FROM categories c
            LEFT JOIN products p ON p.category_id = c.id AND p.is_active = 1
            WHERE c.is_active = 1 AND c.parent_id IS NULL
            GROUP BY c.id, c.name, c.slug, c.image_url
            ORDER BY c.sort_order ASC
        ";
        return $this->rawQuery($sql);
    }

    /**
     * Lấy danh mục theo slug
     */
    public function getBySlug(string $slug): ?array
    {
        $sql = "SELECT * FROM categories WHERE slug = ? AND is_active = 1 LIMIT 1";
        return $this->rawQueryOne($sql, [$slug]);
    }

    /**
     * Lấy danh mục theo ID
     */
    public function getById(int $id): ?array
    {
        return $this->findById('categories', $id);
    }

    /**
     * Toàn bộ danh mục cho trang quản trị (kể cả đang ẩn, chưa có sản phẩm), con xếp ngay dưới cha
     */
    public function getTree(): array
    {
        return $this->rawQuery("
            SELECT c.*, parent.name AS parent_name,
                   (SELECT COUNT(*) FROM products p WHERE p.category_id = c.id) AS product_count,
                   (SELECT COUNT(*) FROM categories k WHERE k.parent_id = c.id) AS child_count,
                   (SELECT COUNT(*) FROM coupons cp WHERE cp.category_id = c.id) AS coupon_count
            FROM categories c
            LEFT JOIN categories parent ON parent.id = c.parent_id
            ORDER BY COALESCE(parent.sort_order, c.sort_order), COALESCE(c.parent_id, c.id), c.parent_id IS NOT NULL, c.sort_order, c.id
        ");
    }

    /**
     * Kiểm tra dữ liệu trước khi lưu. Trả về câu báo lỗi, hoặc null nếu hợp lệ
     *
     * @param int|null $id ID danh mục đang sửa, null khi thêm mới
     */
    public function saveError(string $name, ?int $parentId, int $sortOrder, ?int $id = null): ?string
    {
        if (mb_strlen($name) < 2 || mb_strlen($name) > 150) {
            return 'Tên danh mục phải dài 2–150 ký tự.';
        }
        if (!preg_match('/^[\p{L}\p{M}\p{N} &\/().,+\-]+$/u', $name) || !preg_match('/\p{L}/u', $name)) {
            return 'Tên danh mục chỉ gồm chữ, số, khoảng trắng và các dấu & / ( ) . , + -';
        }
        if ($sortOrder < 0 || $sortOrder > 9999) {
            return 'Thứ tự hiển thị phải từ 0 đến 9999.';
        }
        if ($this->rawQueryOne('SELECT id FROM categories WHERE name = ? AND id <> ?', [$name, (int) $id])) {
            return 'Tên danh mục này đã tồn tại.';
        }
        if ($parentId === null) {
            return null;
        }
        // Bộ lọc của khách chỉ hỗ trợ 2 cấp và chỉ hiện cấp cuối, nên danh mục cha không được chứa sản phẩm trực tiếp
        $tree   = array_column($this->getTree(), null, 'id');
        $parent = $tree[$parentId] ?? null;
        if (!$parent || $parentId === $id || $parent['parent_id'] !== null) {
            return 'Danh mục cha không hợp lệ.';
        }
        if ($parent['product_count'] > 0 && ($tree[$id ?? 0]['parent_id'] ?? null) != $parentId) {
            return 'Danh mục "' . $parent['name'] . '" đang có sản phẩm nên không thể làm danh mục cha.';
        }
        return ($tree[$id ?? 0]['child_count'] ?? 0) > 0 ? 'Danh mục đang có danh mục con nên không thể chuyển thành danh mục con.' : null;
    }

    /**
     * Lý do không được xóa danh mục, hoặc null nếu xóa được (khóa ngoại sẽ xóa luôn mã giảm giá nên phải chặn)
     */
    public function deleteError(int $id): ?string
    {
        $c = array_column($this->getTree(), null, 'id')[$id] ?? null;
        return match (true) {
            !$c                      => 'Không tìm thấy danh mục.',
            $c['product_count'] > 0  => "Không thể xóa \"{$c['name']}\": còn {$c['product_count']} sản phẩm (kể cả sản phẩm đã ẩn). Bạn có thể ẩn danh mục này.",
            $c['child_count'] > 0    => "Không thể xóa \"{$c['name']}\": còn {$c['child_count']} danh mục con.",
            $c['coupon_count'] > 0   => "Không thể xóa \"{$c['name']}\": đang có {$c['coupon_count']} mã giảm giá áp dụng.",
            default                  => null,
        };
    }
}
