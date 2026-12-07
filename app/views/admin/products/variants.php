<?php
/** VIEW: Admin - Quản lý biến thể (tab riêng). Biến: $variants, $page, $pages, $total, $search, $stock */
$qs = fn(array $o = []) => '/admin/variants?' . http_build_query(array_filter(array_merge(['q' => $search, 'stock' => $stock, 'page' => $page > 1 ? $page : ''], $o), fn($v) => $v !== '' && $v !== null));
$back = $qs();
?>
<div class="space-y-6">
    <div>
        <h1 class="text-2xl font-black text-white tracking-tight">Quản Lý Biến Thể</h1>
        <p class="text-xs text-zinc-400 mt-1"><?= number_format($total, 0, ',', '.') ?> biến thể (màu sắc, phiên bản). Sửa nhanh giá, giá khuyến mãi, tồn kho và trạng thái bán của từng biến thể.</p>
    </div>

    <div class="bg-zinc-900/60 border border-zinc-800 rounded-2xl p-4 space-y-3">
        <form method="GET" action="/admin/variants" class="flex items-center gap-3">
            <input type="hidden" name="stock" value="<?= e($stock) ?>">
            <input type="text" name="q" value="<?= e($search) ?>" placeholder="Tìm theo tên sản phẩm, SKU, màu, phiên bản..." aria-label="Tìm biến thể"
                   class="flex-1 bg-zinc-950 border border-zinc-700 rounded-xl px-4 py-2.5 text-xs text-white outline-none focus:border-accent-400">
            <button type="submit" class="px-5 py-2.5 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white text-xs font-semibold">Tìm kiếm</button>
            <?php if ($search !== '' || $stock !== ''): ?><a href="/admin/variants" class="text-xs text-zinc-400 hover:text-white">Đặt lại</a><?php endif; ?>
        </form>
        <div class="flex flex-wrap items-center gap-2 text-xs">
            <span class="text-zinc-500">Tồn kho:</span>
            <?php foreach (['' => 'Tất cả', 'low' => 'Sắp hết (≤ ' . ProductModel::LOW_STOCK . ')', 'out' => 'Hết hàng'] as $k => $l): ?>
                <a href="<?= e($qs(['stock' => $k, 'page' => ''])) ?>" class="px-3 py-1.5 rounded-lg font-semibold <?= $stock === $k ? 'bg-accent-500/20 text-accent-400 border border-accent-500/30' : 'bg-zinc-900 border border-zinc-800 text-zinc-400 hover:text-white' ?>"><?= e($l) ?></a>
            <?php endforeach; ?>
        </div>
    </div>

    <div class="bg-zinc-900/60 border border-zinc-800 rounded-3xl overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left text-xs">
                <thead class="bg-zinc-950/60 text-zinc-400 border-b border-zinc-800">
                    <tr>
                        <th class="py-3.5 px-4 font-semibold">BIẾN THỂ</th>
                        <th class="py-3.5 px-4 font-semibold">SKU</th>
                        <th class="py-3.5 px-4 font-semibold">GIÁ BÁN (₫)</th>
                        <th class="py-3.5 px-4 font-semibold">GIÁ KM (₫)</th>
                        <th class="py-3.5 px-4 font-semibold">TỒN KHO</th>
                        <th class="py-3.5 px-4 font-semibold">ĐANG BÁN</th>
                        <th class="py-3.5 px-4 font-semibold text-right">THAO TÁC</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-zinc-800/60">
                <?php if (!$variants): ?>
                    <tr><td colspan="7" class="py-12 text-center text-zinc-500">Không tìm thấy biến thể nào.</td></tr>
                <?php endif; ?>
                <?php foreach ($variants as $v): $f = 'v' . (int) $v['id']; $in = 'bg-zinc-950 border border-zinc-700 rounded-lg px-2 py-1.5 text-xs text-white outline-none focus:border-accent-400'; ?>
                    <tr class="hover:bg-zinc-800/30">
                        <td class="py-3 px-4">
                            <div class="flex items-center gap-3">
                                <img src="<?= e($v['image_url'] ?: 'https://placehold.co/80x80/18181b/22d3ee') ?>" alt="" class="w-10 h-10 rounded-lg bg-zinc-950 border border-zinc-800 object-contain p-0.5">
                                <div>
                                    <a href="/admin/products/edit/<?= (int) $v['product_id'] ?>" class="font-bold text-zinc-100 hover:text-accent-400"><?= e($v['product_name']) ?></a>
                                    <div class="text-[11px] text-zinc-400"><?= e(trim(($v['color'] ?? '') . ' · ' . ($v['version_spec'] ?? ''), ' ·')) ?: 'Mặc định' ?></div>
                                </div>
                            </div>
                        </td>
                        <td class="py-3 px-4 font-mono text-zinc-400"><?= e($v['sku']) ?></td>
                        <td class="py-3 px-4"><input form="<?= $f ?>" name="price" inputmode="numeric" value="<?= (int) $v['price'] ?>" aria-label="Giá bán <?= e($v['sku']) ?>" class="<?= $in ?> w-28"></td>
                        <td class="py-3 px-4"><input form="<?= $f ?>" name="sale_price" inputmode="numeric" value="<?= $v['sale_price'] !== null ? (int) $v['sale_price'] : '' ?>" placeholder="Không" aria-label="Giá khuyến mãi <?= e($v['sku']) ?>" class="<?= $in ?> w-28"></td>
                        <td class="py-3 px-4"><input form="<?= $f ?>" name="stock_qty" inputmode="numeric" value="<?= (int) $v['stock_qty'] ?>" aria-label="Tồn kho <?= e($v['sku']) ?>" class="<?= $in ?> w-20 <?= (int) $v['stock_qty'] <= ProductModel::LOW_STOCK ? 'text-red-400' : '' ?>"></td>
                        <td class="py-3 px-4"><input form="<?= $f ?>" type="checkbox" name="is_active" value="1" <?= $v['is_active'] ? 'checked' : '' ?> aria-label="Đang bán <?= e($v['sku']) ?>" class="w-4 h-4"></td>
                        <td class="py-3 px-4 text-right">
                            <form id="<?= $f ?>" action="/admin/variants/update/<?= (int) $v['id'] ?>" method="POST">
                                <?= Csrf::field() ?><input type="hidden" name="back" value="<?= e($back) ?>">
                                <button type="submit" class="px-3 py-1.5 rounded-lg bg-accent-500 hover:bg-accent-400 text-black text-xs font-bold">Lưu</button>
                            </form>
                        </td>
                    </tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        </div>
        <?php if ($pages > 1): ?>
        <div class="p-4 border-t border-zinc-800 flex items-center justify-between text-xs text-zinc-400">
            <div>Trang <?= $page ?> trên <?= $pages ?></div>
            <div class="flex gap-2">
                <?php if ($page > 1): ?><a href="<?= e($qs(['page' => $page - 1])) ?>" class="px-3 py-1.5 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-white">&larr; Trước</a><?php endif; ?>
                <?php if ($page < $pages): ?><a href="<?= e($qs(['page' => $page + 1])) ?>" class="px-3 py-1.5 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-white">Sau &rarr;</a><?php endif; ?>
            </div>
        </div>
        <?php endif; ?>
    </div>
</div>
