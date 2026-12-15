<?php
/**
 * ZenTech AdminCategoryController
 * Quản lý danh mục sản phẩm: xem, thêm, sửa, ẩn/hiện, xóa.
 */
class AdminCategoryController extends BaseController
{
    private CategoryModel $categoryModel;

    public function __construct()
    {
        parent::__construct();
        $this->requireAdmin();
        $this->categoryModel = new CategoryModel($this->pdo);
    }

    /** Danh sách danh mục; ?edit={id} mở form sửa danh mục đó. */
    public function index(): void
    {
        $categories = $this->categoryModel->getTree();
        $editing    = array_column($categories, null, 'id')[(int) $this->getGet('edit', 0)] ?? null;
        $this->render('admin/categories/index', compact('categories', 'editing'), 'admin');
    }

    /** POST - Thêm danh mục. Đường dẫn (slug) tạo một lần từ tên, đổi tên sau này không làm hỏng link cũ. */
    public function store(): void
    {
        [$data, $err] = $this->input();
        $data['slug'] = $this->createSlug($data['name']);
        if (!$err && $data['slug'] === '') $err = 'Tên danh mục phải có ít nhất một chữ cái Latinh hoặc chữ số.';
        if (!$err && $this->categoryModel->findWhere('categories', ['slug' => $data['slug']])) {
            $err = 'Đã có danh mục dùng đường dẫn "' . $data['slug'] . '", vui lòng đặt tên khác.';
        }
        if (!$err) $this->categoryModel->insert('categories', $data);
        $this->done($err, 'Đã thêm danh mục "' . $data['name'] . '".');
    }

    /** POST - Sửa tên, danh mục cha, thứ tự, ẩn/hiện. */
    public function update(int $id): void
    {
        if (!$this->categoryModel->getById($id)) {
            $this->done('Không tìm thấy danh mục.');
            return;
        }
        [$data, $err] = $this->input($id);
        if (!$err) $this->categoryModel->update('categories', $id, $data);
        $this->done($err, 'Đã cập nhật danh mục "' . $data['name'] . '".', $err ? "?edit=$id" : '');
    }

    /** POST - Xóa danh mục trống. */
    public function delete(int $id): void
    {
        $err = $this->categoryModel->deleteError($id);
        if (!$err) $this->categoryModel->delete('categories', $id);
        $this->done($err, 'Đã xóa danh mục.');
    }

    /** @return array{0: array, 1: ?string} [dữ liệu để lưu, câu báo lỗi] */
    private function input(?int $id = null): array
    {
        $name   = trim(preg_replace('/\s+/u', ' ', (string) $this->getPost('name', '')) ?? '');
        $parent = (int) $this->getPost('parent_id', 0) ?: null;
        $sort   = (int) $this->getPost('sort_order', 0);
        $data   = ['name' => $name, 'parent_id' => $parent, 'sort_order' => $sort, 'is_active' => $this->getPost('is_active') ? 1 : 0];
        return [$data, $this->categoryModel->saveError($name, $parent, $sort, $id)];
    }

    private function done(?string $err, string $ok = '', string $query = ''): void
    {
        $this->setFlash($err ? 'error' : 'success', $err ?: $ok);
        $this->redirect('/admin/categories' . $query);
    }
}
