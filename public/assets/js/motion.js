/* ZenTech — chuyển động theo cuộn chuột, con trỏ và click. Xem motion.css. */
(function () {
    'use strict';
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var de = document.documentElement, fine = window.matchMedia('(pointer: fine)').matches;
    de.classList.add('zt-js');
    var $ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

    // ---- Thanh tiến độ cuộn + header ----
    var bar = document.createElement('div'); bar.id = 'zt-progress'; document.body.appendChild(bar);
    var header = document.getElementById('main-header');
    var target = 0, cur = 0, mx = 0, my = 0, tmx = 0, tmy = 0, ticking = false;

    function frame(t) {
        cur += (target - cur) * .09; mx += (tmx - mx) * .06; my += (tmy - my) * .06;
        var max = Math.max(1, de.scrollHeight - innerHeight), p = Math.min(1, Math.max(0, cur / max));
        bar.style.transform = 'scaleX(' + (window.scrollY / max).toFixed(4) + ')';
        $('[data-par]').forEach(function (el) {
            var r = el.getBoundingClientRect();
            if (r.bottom < -200 || r.top > innerHeight + 200) return;
            el.style.transform = 'translate3d(0,' + (((r.top + r.height / 2 - innerHeight / 2) * parseFloat(el.dataset.par)) * -1).toFixed(1) + 'px,0)';
        });
        requestAnimationFrame(frame); // trình duyệt tự ngừng khi tab bị ẩn
    }
    addEventListener('scroll', function () { target = window.scrollY; if (header) header.classList.toggle('zt-scrolled', target > 8); }, { passive: true });
    if (fine) addEventListener('pointermove', function (e) { tmx = e.clientX / innerWidth - .5; tmy = e.clientY / innerHeight - .5; }, { passive: true });
    target = cur = window.scrollY; requestAnimationFrame(frame);

    // ---- Hiện dần khi cuộn tới, các thẻ trong cùng hàng vào lần lượt ----
    var rvSel = 'main section > *, main article, main h1, main h2, main table, main form, footer > div';
    var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -6% 0px' });
    function arm(root) {
        $(rvSel, root).forEach(function (el) {
            if (el.classList.contains('zt-rv') || el.closest('[data-no-reveal]') || el.closest('dialog')) return;
            var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
            el.style.setProperty('--d', Math.min(sib, 8) * 70 + 'ms'); el.classList.add('zt-rv'); io.observe(el);
        });
    }
    arm(document);

    // ---- Thẻ sản phẩm nghiêng theo con trỏ ----
    if (fine) {
        document.addEventListener('pointermove', function (e) {
            var st = e.target.closest && e.target.closest('article .stage');
            if (!st) return;
            var r = st.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
            st.classList.add('zt-tilt'); st.style.setProperty('--ry', (x * 10).toFixed(1) + 'deg'); st.style.setProperty('--rx', (-y * 10).toFixed(1) + 'deg');
        }, { passive: true });
        document.addEventListener('pointerout', function (e) {
            var st = e.target.closest && e.target.closest('article .stage');
            if (st && !st.contains(e.relatedTarget)) { st.style.setProperty('--rx', '0deg'); st.style.setProperty('--ry', '0deg'); }
        });
    }

    // ---- Tuyết rơi: hạt mềm màu xanh băng nhạt để thấy được cả trên nền trắng lẫn nền tối ----
    (function () {
        var cv = document.createElement('canvas'), ctx = cv.getContext('2d'), W, H, flakes = [], last = 0;
        cv.id = 'zt-snow'; cv.setAttribute('aria-hidden', 'true'); document.body.appendChild(cv);
        // Vẽ sẵn 2 kiểu hạt (nét và mờ), mỗi khung hình chỉ dán ảnh nên nhẹ
        var sprites = [.6, .15].map(function (core) {
            var c = document.createElement('canvas'), g = c.getContext('2d'), r = g.createRadialGradient(24, 24, 0, 24, 24, 24);
            c.width = c.height = 48;
            r.addColorStop(0, 'rgba(206,221,243,1)'); r.addColorStop(core, 'rgba(190,208,235,.85)'); r.addColorStop(1, 'rgba(180,200,230,0)');
            g.fillStyle = r; g.fillRect(0, 0, 48, 48); return c;
        });
        function make(y) {
            var near = Math.random(); // 0 = xa (nhỏ, chậm), 1 = gần (to, nhanh, mờ)
            return { x: Math.random() * W, y: y, size: 4 + near * near * 16, v: 22 + near * 48, sway: 8 + Math.random() * 22, ph: Math.random() * 6.3, a: .9 - near * .35, img: sprites[near > .7 ? 1 : 0] };
        }
        function resize() {
            cv.width = W = innerWidth; cv.height = H = innerHeight; // hạt mềm nên không cần độ phân giải retina
            var n = Math.min(90, Math.round(W * H / 14000));
            flakes.length = Math.min(flakes.length, n);
            while (flakes.length < n) flakes.push(make(Math.random() * H));
        }
        function fall(t) {
            var dt = Math.min(.05, (t - last) / 1000); last = t;
            ctx.clearRect(0, 0, W, H);
            flakes.forEach(function (f, i) {
                f.y += f.v * dt; f.ph += dt * .8; f.x += Math.sin(f.ph) * f.sway * dt;
                if (f.y > H + 20) f = flakes[i] = make(-20);
                ctx.globalAlpha = f.a; ctx.drawImage(f.img, f.x - f.size / 2, f.y - f.size / 2, f.size, f.size);
            });
            requestAnimationFrame(fall);
        }
        resize(); addEventListener('resize', resize); requestAnimationFrame(fall);
    })();

    // ---- Bay vào giỏ hàng: ztFly(phầnTửẢnh) ----
    window.ztFly = function (src) {
        var cart = document.getElementById('cart-badge'); cart = cart && (cart.closest('a,button') || cart);
        if (!src || !cart) return;
        var a = src.getBoundingClientRect(), c = cart.getBoundingClientRect();
        var im = document.createElement('img'); im.src = src.currentSrc || src.src; im.className = 'zt-fly';
        im.style.cssText += 'left:' + a.left + 'px;top:' + a.top + 'px;width:' + a.width + 'px;height:' + a.height + 'px';
        document.body.appendChild(im);
        var dx = c.left + c.width / 2 - (a.left + a.width / 2), dy = c.top + c.height / 2 - (a.top + a.height / 2);
        var an = im.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 }, { transform: 'translate(' + dx * .55 + 'px,' + (dy * .55 - 90) + 'px) scale(.45)', opacity: 1, offset: .55 }, { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.08)', opacity: .2 }], { duration: 850, easing: 'cubic-bezier(.5,0,.4,1)' });
        an.onfinish = function () { im.remove(); var bd = document.getElementById('cart-badge'); if (bd) { bd.classList.remove('zt-bump'); void bd.offsetWidth; bd.classList.add('zt-bump'); } };
    };
})();
