/* Hiệu ứng Tết: hoa mai/đào rơi + pháo hoa. Một canvas, nhẹ, dừng khi ẩn tab */
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cv, ctx, W, H, dpr, petals = [], sparks = [], running = false;
  var COLORS = ['#f6c343', '#f2b632', '#ffd66b', '#f7a1b5', '#f48aa3'];

  function size() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function petal(top) {
    return { x: Math.random() * W, y: top ? -20 - Math.random() * H : Math.random() * H, r: 5 + Math.random() * 6,
      vy: 0.35 + Math.random() * 0.7, vx: -0.3 + Math.random() * 0.6, a: Math.random() * 6.28, va: -0.02 + Math.random() * 0.04,
      sw: Math.random() * 6.28, c: COLORS[(Math.random() * COLORS.length) | 0], f: Math.random() < 0.55 };
  }
  function drawFlower(p) {
    ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillStyle = p.c; ctx.globalAlpha = 0.7;
    if (p.f) {
      for (var i = 0; i < 5; i++) { ctx.rotate(1.2566); ctx.beginPath(); ctx.ellipse(0, -p.r * 0.55, p.r * 0.4, p.r * 0.6, 0, 0, 6.28); ctx.fill(); }
      ctx.fillStyle = '#fff3c4'; ctx.beginPath(); ctx.arc(0, 0, p.r * 0.22, 0, 6.28); ctx.fill();
    } else { ctx.beginPath(); ctx.ellipse(0, 0, p.r * 0.45, p.r * 0.8, 0, 0, 6.28); ctx.fill(); }
    ctx.restore();
  }
  function tick() {
    if (!running) return;
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i < petals.length; i++) {
      var p = petals[i]; p.sw += 0.02; p.y += p.vy; p.x += p.vx + Math.sin(p.sw) * 0.5; p.a += p.va;
      if (p.y > H + 20) petals[i] = petal(true);
      drawFlower(p);
    }
    for (var j = sparks.length - 1; j >= 0; j--) {
      var s = sparks[j]; s.vx *= 0.985; s.vy = s.vy * 0.985 + 0.045; s.x += s.vx; s.y += s.vy; s.life -= 0.012;
      if (s.life <= 0) { sparks.splice(j, 1); continue; }
      ctx.globalAlpha = Math.max(0, s.life); ctx.fillStyle = s.c;
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r * (0.6 + s.life * 0.6), 0, 6.28); ctx.fill();
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(tick);
  }
  function start() { if (!running) { running = true; requestAnimationFrame(tick); } }

  window.fxBurst = function (x, y, n) {
    if (reduce || !cv) return;
    var pal = [['#ffd66b', '#fff1b8', '#f6c343'], ['#ff5a5f', '#ffd66b', '#fff'], ['#f7a1b5', '#ffd66b', '#fff4d6']][(Math.random() * 3) | 0];
    n = n || 70;
    for (var i = 0; i < n; i++) {
      var ang = Math.random() * 6.28, sp = 1.5 + Math.random() * 3.8;
      sparks.push({ x: x, y: y, vx: Math.cos(ang) * sp, vy: Math.sin(ang) * sp, r: 1.6 + Math.random() * 1.8, life: 0.8 + Math.random() * 0.4, c: pal[i % 3] });
    }
    start();
  };
  window.fxBurstAt = function (el) {
    if (!el) return; var r = el.getBoundingClientRect();
    window.fxBurst(r.left + r.width / 2, r.top + Math.min(r.height / 2, 120), 90);
  };

  if (reduce) return;
  document.addEventListener('DOMContentLoaded', function () {
    cv = document.createElement('canvas'); cv.className = 'fx'; cv.setAttribute('aria-hidden', 'true');
    document.body.appendChild(cv); ctx = cv.getContext('2d'); size();
    var n = W < 600 ? 12 : 24;
    for (var i = 0; i < n; i++) petals.push(petal(false));
    start();
    addEventListener('resize', size);
    document.addEventListener('visibilitychange', function () { if (document.hidden) running = false; else start(); });

    // Pháo hoa ở hero trang chủ, chỉ khi hero còn trên màn hình
    var hero = document.querySelector('.hero[data-fireworks]');
    if (hero) {
      var shoot = function () {
        var r = hero.getBoundingClientRect();
        if (r.bottom > 0 && !document.hidden) window.fxBurst(r.left + r.width * (0.15 + Math.random() * 0.7), r.top + 40 + Math.random() * r.height * 0.4);
      };
      setTimeout(shoot, 600); setTimeout(shoot, 1300);
      setInterval(shoot, 2600);
    }
  });
})();
