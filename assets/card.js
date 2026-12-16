/* Vẽ thẻ lì xì 1080x1920 (9:16) bằng Canvas API thuần */
(function () {
  var W = 1080, H = 1920;
  var FONT = '"Be Vietnam Pro", system-ui, sans-serif';

  function wrap(ctx, text, maxW) {
    var words = String(text).split(/\s+/), lines = [], line = '';
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + ' ' + words[i] : words[i];
      if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = words[i]; }
      else line = test;
    }
    if (line) lines.push(line);
    return lines;
  }

  function flower(ctx, x, y, r, color) {
    ctx.save(); ctx.translate(x, y); ctx.fillStyle = color;
    for (var i = 0; i < 5; i++) {
      ctx.rotate(Math.PI * 2 / 5);
      ctx.beginPath(); ctx.ellipse(0, -r * 0.55, r * 0.38, r * 0.55, 0, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = '#fff1c9'; ctx.beginPath(); ctx.arc(0, 0, r * 0.22, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function branch(ctx, x, y, s, flip) {
    ctx.save(); ctx.translate(x, y); ctx.scale(flip ? -s : s, s);
    ctx.strokeStyle = '#4a1a0f'; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(80, 40, 160, 20, 260, 90); ctx.stroke();
    ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(120, 32); ctx.bezierCurveTo(150, 90, 140, 130, 180, 170); ctx.stroke();
    var pts = [[60, 18, 30], [150, 30, 36], [255, 88, 32], [182, 170, 28], [118, 70, 22], [215, 52, 20]];
    for (var i = 0; i < pts.length; i++) flower(ctx, pts[i][0], pts[i][1], pts[i][2], '#f2c14e');
    ctx.restore();
  }

  window.drawLixiCard = function (canvas, o) {
    canvas.width = W; canvas.height = H;
    var ctx = canvas.getContext('2d');

    var g = ctx.createRadialGradient(W / 2, H * 0.42, 80, W / 2, H * 0.45, H * 0.75);
    g.addColorStop(0, '#c8232a'); g.addColorStop(1, '#5e0b0f');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);

    // hoa văn tròn mờ
    ctx.save(); ctx.globalAlpha = 0.07; ctx.strokeStyle = '#f6dc95'; ctx.lineWidth = 3;
    for (var y = 0; y < H + 120; y += 120) for (var x = (y / 120) % 2 ? 60 : 0; x < W + 120; x += 120) {
      ctx.beginPath(); ctx.arc(x, y, 48, 0, Math.PI * 2); ctx.stroke();
    }
    ctx.restore();

    // viền vàng đôi
    ctx.strokeStyle = '#e9b949'; ctx.lineWidth = 6; ctx.strokeRect(48, 48, W - 96, H - 96);
    ctx.lineWidth = 2; ctx.strokeRect(68, 68, W - 136, H - 136);

    branch(ctx, 70, 120, 1.25, false);
    var im = o.imgs || {};
    if (im['red-paper-lantern']) { ctx.drawImage(im['red-paper-lantern'], W - 250, 80, 170, 170); ctx.drawImage(im['red-paper-lantern'], W - 380, 60, 110, 110); }
    branch(ctx, W - 70, H - 330, 1.15, true);

    ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';

    ctx.fillStyle = '#e9b949'; ctx.font = '700 40px ' + FONT;
    if ('letterSpacing' in ctx) ctx.letterSpacing = '8px';
    ctx.fillText('CHÚC MỪNG NĂM MỚI', W / 2, 400);
    if ('letterSpacing' in ctx) ctx.letterSpacing = '0px';
    ctx.fillStyle = '#fbe9c6'; ctx.font = '500 36px ' + FONT;
    ctx.fillText('Xuân Đinh Mùi 2027', W / 2, 460);

    // vòng tròn chữ Lộc
    ctx.save();
    ctx.beginPath(); ctx.arc(W / 2, 640, 130, 0, Math.PI * 2);
    ctx.fillStyle = '#e9b949'; ctx.fill();
    ctx.lineWidth = 6; ctx.strokeStyle = '#fff1c9'; ctx.stroke();
    ctx.fillStyle = '#7d1014'; ctx.font = '800 80px "Playfair Display", Georgia, serif';
    ctx.fillText('LỘC', W / 2, 670);
    ctx.restore();

    var to = (o.to || '').trim();
    ctx.fillStyle = '#fbe9c6'; ctx.font = '500 44px ' + FONT;
    ctx.fillText(to ? 'Gửi ' + to : 'Lì xì đầu năm', W / 2, 870);

    var amount = (o.amountK * 1000).toLocaleString('vi-VN') + 'đ';
    var fs = 170; ctx.font = '800 ' + fs + 'px ' + FONT;
    while (ctx.measureText(amount).width > W - 240 && fs > 60) { fs -= 6; ctx.font = '800 ' + fs + 'px ' + FONT; }
    ctx.fillStyle = '#ffd666';
    ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
    ctx.fillText(amount, W / 2, 1060);
    ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;

    if (o.ten) {
      ctx.fillStyle = '#ffffff'; ctx.font = 'italic 700 60px "Playfair Display", Georgia, serif';
      ctx.fillText(o.ten, W / 2, 1150);
    }

    // đường kẻ
    ctx.strokeStyle = 'rgba(233,185,73,.7)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(W / 2 - 140, 1200); ctx.lineTo(W / 2 + 140, 1200); ctx.stroke();

    ctx.fillStyle = '#fff3dd'; ctx.font = 'italic 400 42px ' + FONT;
    var lines = wrap(ctx, o.wish || '', W - 260).slice(0, 7);
    for (var i = 0; i < lines.length; i++) ctx.fillText(lines[i], W / 2, 1275 + i * 60);

    var from = (o.from || '').trim();
    if (from) {
      ctx.fillStyle = '#e9b949'; ctx.font = '600 42px ' + FONT;
      ctx.fillText('Từ ' + from, W / 2, 1275 + lines.length * 60 + 60);
    }

    ctx.fillStyle = 'rgba(251,233,198,.75)'; ctx.font = '500 30px ' + FONT;
    ctx.fillText('Tạo thẻ lì xì tại ' + (window.SITE ? window.SITE.host : ''), W / 2, H - 110);
  };
})();
