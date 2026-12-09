<?php
/** VIEW: Tra cứu đơn đặt không đăng nhập (mã đơn + số điện thoại) */
$flash = $_SESSION['flash'] ?? null;
unset($_SESSION['flash']);
?>
<div class="apple-page max-w-md mx-auto px-4 py-16">
    <h1 class="t-section text-zinc-100 mb-2">Tra cứu đơn.</h1>
    <p class="text-sm text-zinc-400 mb-6">Dành cho đơn đặt không cần đăng nhập. Đơn đặt bằng tài khoản xem ở <a href="/don-hang" class="text-accent-400 hover:underline">Đơn hàng của tôi</a>.</p>
    <?php if (!empty($flash['error'])): ?>
        <div role="alert" class="mb-5 p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-sm text-red-400"><?= e($flash['error']) ?></div>
    <?php endif; ?>
    <form action="/tra-cuu-don" method="POST" class="bg-zinc-900/60 border border-zinc-800 rounded-2xl p-6 space-y-4">
        <?= Csrf::field() ?>
        <label class="block text-sm font-medium text-zinc-300">Mã đơn hàng
            <input name="order_code" required maxlength="30" placeholder="VD: ZT20261209A1B2" autocomplete="off" value="<?= e($flash['old']['order_code'] ?? '') ?>"
                   class="mt-1.5 w-full bg-zinc-950 border border-zinc-700 focus:border-accent-400 rounded-xl px-3.5 py-2.5 text-sm text-white outline-none uppercase"></label>
        <label class="block text-sm font-medium text-zinc-300">Số điện thoại đặt hàng
            <input type="tel" name="receiver_phone" required pattern="0[0-9]{9}" title="10 chữ số, bắt đầu bằng 0" inputmode="numeric" autocomplete="tel" placeholder="VD: 0912345678" value="<?= e($flash['old']['receiver_phone'] ?? '') ?>"
                   class="mt-1.5 w-full bg-zinc-950 border border-zinc-700 focus:border-accent-400 rounded-xl px-3.5 py-2.5 text-sm text-white outline-none"></label>
        <button type="submit" class="w-full py-3 rounded-xl font-bold text-sm bg-accent-500 hover:bg-accent-600 text-on">Xem đơn hàng</button>
    </form>
</div>
