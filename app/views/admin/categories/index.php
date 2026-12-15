<?php
/** VIEW: Admin - Danh mục sản phẩm. Biến: $categories (cha rồi tới con), $editing (danh mục đang sửa hoặc null) */
$in  = 'w-full bg-zinc-950 border border-zinc-700 focus:border-accent-400 rounded-xl px-3 py-2 text-xs text-white outline-none';
$lbl = 'block text-[11px] font-semibold text-zinc-300 mb-1';
?>
<div class="space-y-6">
    <div>
        <h1 class="text-2xl font-black text-white tracking-tight">Quản Lý Danh Mục</h1>
        <p class="text-xs text-zinc-400 mt-1">Thêm, sửa, ẩn hoặc xóa danh mục. Danh mục mới hiện ở bộ lọc của khách khi đã có sản phẩm.</p>
    </div>

    <form action="/admin/categories/<?= $editing ? 'update/' . (int) $editing['id'] : 'create' ?>" method="POST" class="bg-zinc-900 border border-zinc-800 rounded-2xl p-5 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 items-end">
        <?= Csrf::field() ?>
        <h2 class="sm:col-span-2 lg:col-span-4 text-sm font-bold text-white"><?= $editing ? 'Sửa danh mục: ' . e($editing['name']) : 'Thêm danh mục' ?></h2>
        <div><label for="cat-name" class="<?= $lbl ?>">Tên danh mục *</label>
            <input id="cat-name" name="name" required minlength="2" maxlength="150" value="<?= e($editing['name'] ?? '') ?>" placeholder="VD: Màn Hình" class="<?= $in ?>"></div>
        <div><label for="cat-parent" class="<?= $lbl ?>">Danh mục cha</label>
            <select id="cat-parent" name="parent_id" class="<?= $in ?>"><option value="">Không có (danh mục gốc)</option>
            <?php foreach ($categories as $c): if ($c['parent_id'] || $c['id'] == ($editing['id'] ?? 0) || ($c['product_count'] > 0 && $c['id'] != ($editing['parent_id'] ?? 0))) continue; // chỉ 2 cấp, cha không chứa sản phẩm trực tiếp ?>
                <option value="<?= (int) $c['id'] ?>" <?= $c['id'] == ($editing['parent_id'] ?? 0) ? 'selected' : '' ?>><?= e($c['name']) ?></option>
            <?php endforeach; ?></select></div>
        <div><label for="cat-sort" class="<?= $lbl ?>">Thứ tự hiển thị</label>
            <input id="cat-sort" name="sort_order" type="number" min="0" max="9999" value="<?= (int) ($editing['sort_order'] ?? 0) ?>" class="<?= $in ?>"></div>
        <label class="flex items-center gap-2 text-xs text-zinc-300 py-2"><input type="checkbox" name="is_active" value="1" <?= ($editing['is_active'] ?? 1) ? 'checked' : '' ?> class="w-4 h-4"> Hiển thị với khách</label>
        <div class="sm:col-span-2 lg:col-span-4 flex items-center gap-4">
            <button class="px-5 py-2.5 rounded-xl bg-accent-500 text-on text-xs font-bold"><?= $editing ? 'Lưu thay đổi' : '+ Thêm danh mục' ?></button>
            <?php if ($editing): ?><a href="/admin/categories" class="text-xs text-zinc-400 hover:underline">Hủy</a><?php endif; ?>
        </div>
    </form>

    <div class="bg-zinc-900 border border-zinc-800 rounded-2xl overflow-x-auto">
        <table class="w-full text-xs">
            <thead><tr class="text-left text-[11px] uppercase text-zinc-500">
                <th class="px-5 py-3">Danh mục</th><th class="px-3">Đường dẫn</th><th class="px-3">Sản phẩm</th><th class="px-3">Thứ tự</th><th class="px-3">Trạng thái</th><th class="px-5"></th>
            </tr></thead>
            <tbody>
            <?php foreach ($categories as $c): ?>
                <tr class="border-t border-zinc-800">
                    <td class="px-5 py-3 <?= $c['parent_id'] ? 'pl-10 text-zinc-300' : 'font-bold text-white' ?>"><?= e($c['name']) ?></td>
                    <td class="px-3 text-zinc-500"><?= e($c['slug']) ?></td>
                    <td class="px-3"><?= (int) $c['product_count'] ?><?= $c['child_count'] ? ' <span class="text-zinc-500">(' . (int) $c['child_count'] . ' danh mục con)</span>' : '' ?></td>
                    <td class="px-3"><?= (int) $c['sort_order'] ?></td>
                    <td class="px-3"><?= $c['is_active'] ? '<span class="text-green-500 font-semibold">Đang hiện</span>' : '<span class="text-zinc-500">Đang ẩn</span>' ?></td>
                    <td class="px-5">
                        <div class="flex justify-end gap-4">
                            <a href="/admin/categories?edit=<?= (int) $c['id'] ?>" aria-label="Sửa <?= e($c['name']) ?>" class="text-accent-400 font-semibold hover:underline">Sửa</a>
                            <form action="/admin/categories/delete/<?= (int) $c['id'] ?>" method="POST" onsubmit="return confirm('Xóa danh mục này?')"><?= Csrf::field() ?><button aria-label="Xóa <?= e($c['name']) ?>" class="text-red-400 font-semibold hover:underline">Xóa</button></form>
                        </div>
                    </td>
                </tr>
            <?php endforeach; ?>
            </tbody>
        </table>
    </div>
</div>
