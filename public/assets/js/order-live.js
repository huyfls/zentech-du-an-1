/* Cập nhật gần thời gian thực (polling): hỏi máy chủ mỗi 8 giây, khi trạng thái khác lúc mở trang thì tải lại.
 * shortcut: polling 8 giây là đủ cho vài chục người xem cùng lúc; nhiều người hơn thì chuyển sang Server-Sent Events/WebSocket. */
(function () {
    var s = document.currentScript, url = s.dataset.url, state = s.dataset.state, busy = false;
    function tick() {
        if (busy || document.hidden) return;
        busy = true;
        fetch(url, { headers: { Accept: 'application/json' }, credentials: 'same-origin' })
            .then(function (r) { return r.ok ? r.json() : null; })
            .then(function (d) {
                if (d && d.state && d.state !== state) {
                    var t = document.createElement('div');
                    t.setAttribute('role', 'status');
                    t.textContent = 'Đơn hàng vừa được cập nhật, đang tải lại…';
                    t.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:9999;background:#111;color:#fff;padding:10px 16px;border-radius:12px;font-size:13px';
                    document.body.appendChild(t);
                    setTimeout(function () { location.reload(); }, 900);
                }
            })
            .catch(function () {})
            .then(function () { busy = false; });
    }
    setInterval(tick, 8000);
    document.addEventListener('visibilitychange', tick);
})();
