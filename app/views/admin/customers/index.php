<?php
/** VIEW: Admin - Quản lý khách hàng. Biến: $customers, $page, $pages, $total, $search */
$qs = fn(array $o = []) => '/admin/customers?' . http_build_query(array_filter(array_merge(['q' => $search], $o), fn($v) => $v !== '' && $v !== null));
?>
<div class="space-y-6">
    <div>
        <h1 class="text-2xl font-black text-white tracking-tight">Quản Lý Khách Hàng</h1>
        <p class="text-xs text-zinc-400 mt-1"><?= (int) $total ?> tài khoản khách hàng. Tài khoản bị khóa không đăng nhập và đặt hàng được.</p>
    </div>
    <form method="GET" action="/admin/customers" class="bg-zinc-900/60 border border-zinc-800 rounded-2xl p-4 flex items-center gap-3">
        <input type="text" name="q" value="<?= e($search) ?>" placeholder="Tìm theo họ tên, email, số điện thoại..." aria-label="Tìm khách hàng"
               class="flex-1 bg-zinc-950 border border-zinc-700 rounded-xl px-4 py-2.5 text-xs text-white outline-none focus:border-accent-400">
        <button type="submit" class="px-5 py-2.5 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white text-xs font-semibold">Tìm kiếm</button>
        <?php if ($search !== ''): ?><a href="/admin/customers" class="text-xs text-zinc-400 hover:text-white">Đặt lại</a><?php endif; ?>
    </form>
    <div class="bg-zinc-900/60 border border-zinc-800 rounded-3xl overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full text-left text-xs">
                <thead class="bg-zinc-950/60 text-zinc-400 border-b border-zinc-800">
                    <tr>
                        <th class="py-3.5 px-4 font-semibold">KHÁCH HÀNG</th>
                        <th class="py-3.5 px-4 font-semibold">ĐIỆN THOẠI</th>
                        <th class="py-3.5 px-4 font-semibold">NGÀY ĐĂNG KÝ</th>
                        <th class="py-3.5 px-4 font-semibold">SỐ ĐƠN</th>
                        <th class="py-3.5 px-4 font-semibold">ĐÃ MUA (₫)</th>
                        <th class="py-3.5 px-4 font-semibold">VÍ (₫)</th>
                        <th class="py-3.5 px-4 font-semibold">TRẠNG THÁI</th>
                        <th class="py-3.5 px-4 font-semibold text-right">THAO TÁC</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-zinc-800/60">
                <?php if (!$customers): ?>
                    <tr><td colspan="8" class="py-12 text-center text-zinc-500">Không tìm thấy khách hàng nào.</td></tr>
                <?php endif; ?>
                <?php foreach ($customers as $c): ?>
                    <tr class="hover:bg-zinc-800/30">
                        <td class="py-3 px-4"><div class="font-bold text-zinc-100"><?= e($c['full_name']) ?></div><div class="text-[11px] text-zinc-400"><?= e($c['email']) ?></div></td>
                        <td class="py-3 px-4 font-mono text-zinc-300"><?= e($c['phone'] ?: '—') ?></td>
                        <td class="py-3 px-4 text-zinc-400"><?= date('d/m/Y', strtotime($c['created_at'])) ?></td>
                        <td class="py-3 px-4"><a href="/admin/orders?q=<?= e(urlencode($c['email'])) ?>" class="font-bold text-accent-400 hover:underline"><?= (int) $c['order_count'] ?> đơn</a></td>
                        <td class="py-3 px-4 font-bold text-zinc-200"><?= number_format($c['spent'], 0, ',', '.') ?></td>
                        <td class="py-3 px-4 text-zinc-300"><?= number_format($c['wallet_balance'], 0, ',', '.') ?></td>
                        <td class="py-3 px-4">
                            <?php if ($c['is_active']): ?><span class="text-[11px] font-bold px-2 py-0.5 rounded-full bg-green-500/10 text-green-400 border border-green-500/20">Hoạt động</span>
                            <?php else: ?><span class="text-[11px] font-bold px-2 py-0.5 rounded-full bg-red-500/10 text-red-400 border border-red-500/20">Đã khóa</span><?php endif; ?>
                        </td>
                        <td class="py-3 px-4 text-right">
                            <form action="/admin/customers/toggle/<?= (int) $c['id'] ?>" method="POST" onsubmit="return confirm('<?= $c['is_active'] ? 'Khóa tài khoản này? Khách sẽ bị đăng xuất.' : 'Mở khóa tài khoản này?' ?>')">
                                <?= Csrf::field() ?><input type="hidden" name="q" value="<?= e($search) ?>">
                                <button type="submit" class="text-xs font-semibold hover:underline <?= $c['is_active'] ? 'text-red-400' : 'text-green-400' ?>"><?= $c['is_active'] ? 'Khóa' : 'Mở khóa' ?></button>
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
