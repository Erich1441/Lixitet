(function () {
  var D = window.SO_LI_XI || [];
  var B = window.BASE || '';
  var TAGS = [
    ['cha_me', 'Ba mẹ, ông bà', 'old-woman-flat'], ['con_chau', 'Con cháu, em nhỏ', 'child-flat'], ['nguoi_yeu', 'Người yêu, vợ chồng', 'two-hearts-flat'],
    ['ban_be', 'Bạn bè, đồng nghiệp', 'handshake-flat'], ['sep', 'Sếp, cấp trên', 'office-worker-flat'], ['doi_tac', 'Đối tác, khách hàng', 'briefcase-flat'],
    ['kinh_doanh', 'Người làm kinh doanh', 'money-bag-flat']
  ];
  var RANGES = [['r1', 'Dưới 200k', 0, 200, 'coin-flat'], ['r2', '200k - 500k', 200, 500, 'coin-flat'], ['r3', '500k - 1 triệu', 500, 1000, 'money-bag-flat'], ['r4', 'Trên 1 triệu', 1000, 1e9, 'money-bag-flat']];
  var DENOM = [500, 200, 100, 50, 20, 10, 5, 2, 1];
  var KEY = 'lixi-danh-sach';
  var st = { tag: null, range: null };
  var $ = function (s) { return document.querySelector(s); };

  function money(k) { return (k * 1000).toLocaleString('vi-VN') + 'đ'; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function toast(t) { var el = $('#toast'); el.textContent = t; el.classList.add('show'); setTimeout(function () { el.classList.remove('show'); }, 1800); }
  function tagLabel(k) { for (var i = 0; i < TAGS.length; i++) if (TAGS[i][0] === k) return TAGS[i][1]; return ''; }
  function wishFor(it, tag) { return (tag && it.chuc[tag]) || ('Chúc năm mới ' + it.y_nghia.charAt(0).toLowerCase() + it.y_nghia.slice(1)); }

  /* ---------- chips ---------- */
  function chips(el, list, key) {
    el.innerHTML = list.map(function (x) { return '<button type="button" class="chip" aria-pressed="false" data-v="' + x[0] + '">' + (typeof x[x.length - 1] === 'string' && /flat$/.test(x[x.length - 1]) ? '<img src="' + B + '/assets/icons/' + x[x.length - 1] + '.svg" alt="" width="20" height="20">' : '') + x[1] + '</button>'; }).join('');
    el.addEventListener('click', function (e) {
      var b = e.target.closest('.chip'); if (!b) return;
      st[key] = st[key] === b.dataset.v ? null : b.dataset.v;
      el.querySelectorAll('.chip').forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.v === st[key]); });
      suggest();
    });
  }

  /* ---------- gợi ý ---------- */
  function suggest() {
    var out = $('#ket-qua'), hint = $('#goi-y-hint');
    if (!st.tag && !st.range) { out.innerHTML = ''; hint.hidden = false; return; }
    hint.hidden = true;
    var r = null; RANGES.forEach(function (x) { if (x[0] === st.range) r = x; });
    var pool = D.filter(function (it) { return !r || (it.so >= r[2] && it.so < r[3]); });
    var hit = st.tag ? pool.filter(function (it) { return it.chuc[st.tag]; }) : pool;
    var extra = [];
    if (st.tag && hit.length < 2) extra = pool.filter(function (it) { return !it.chuc[st.tag]; }).slice(0, 3 - hit.length);
    var list = hit.slice(0, st.tag ? 5 : 8).concat(extra);
    if (!list.length) { out.innerHTML = '<p class="empty">Chưa có con số phù hợp, thử chọn tầm giá khác nhé.</p>'; return; }
    out.innerHTML = list.map(function (it) {
      var exact = !st.tag || it.chuc[st.tag];
      return '<article class="so"><span class="seal">Lộc</span>' +
        (exact ? '' : '<span class="tag">Số đẹp trong tầm giá</span>') +
        '<span class="so-tien">' + money(it.so) + '</span>' +
        '<div class="so-ten">' + esc(it.ten) + '</div>' +
        '<p>' + esc(it.y_nghia) + '</p>' +
        '<p class="chuc">"' + esc(wishFor(it, st.tag)) + '"</p>' +
        '<div class="row"><button class="btn btn-vang btn-sm" data-the="' + it.so + '">Tạo thẻ lì xì</button>' +
        '<button class="btn btn-trong btn-sm" data-them="' + it.so + '">Thêm vào danh sách</button>' +
        '<a class="btn btn-trong btn-sm" href="' + B + '/y-nghia-so/' + it.so + '/">Ý nghĩa</a></div>' +
        '</article>';
    }).join('');
    if (st.tag && st.range && window.fxBurstAt) setTimeout(function () { window.fxBurstAt(out.querySelector('.so')); }, 250);
  }

  /* ---------- thẻ lì xì ---------- */
  var cur = null;
  function find(so) { for (var i = 0; i < D.length; i++) if (D[i].so === so) return D[i]; return null; }
  function openMaker(so) {
    cur = find(so); if (!cur) return;
    $('#t-so').value = cur.so;
    $('#t-loi').value = wishFor(cur, st.tag);
    $('#the').hidden = false;
    redraw();
    $('#the').scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(function () { if (window.fxBurstAt) window.fxBurstAt($('#canvas')); }, 700);
  }
  var IMGS = {};
  ['red-paper-lantern'].forEach(function (n) { var im = new Image(); im.onload = function () { IMGS[n] = im; if (!$('#the').hidden) redraw(); }; im.src = B + '/assets/icons/' + n + '.svg'; });
  function redraw() {
    var so = parseInt($('#t-so').value, 10) || (cur && cur.so) || 168;
    var it = find(so);
    var draw = function () {
      window.drawLixiCard($('#canvas'), { to: $('#t-to').value, from: $('#t-from').value, amountK: so, ten: it ? it.ten : '', wish: $('#t-loi').value, imgs: IMGS });
    };
    if (document.fonts && document.fonts.load) {
      Promise.all([document.fonts.load('italic 700 60px "Playfair Display"'), document.fonts.load('800 100px "Be Vietnam Pro"'), document.fonts.load('700 40px "Be Vietnam Pro"'), document.fonts.load('italic 400 40px "Be Vietnam Pro"')])
        .then(draw, draw);
    } else draw();
  }
  function blob() { return new Promise(function (res) { $('#canvas').toBlob(res, 'image/png'); }); }
  function fileName() { return 'li-xi-' + ($('#t-so').value || '') + 'k.png'; }
  function download() {
    blob().then(function (b) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = fileName();
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    });
  }
  function share() {
    blob().then(function (b) {
      var f = new File([b], fileName(), { type: 'image/png' });
      if (navigator.canShare && navigator.canShare({ files: [f] })) {
        navigator.share({ files: [f], title: 'Thẻ lì xì', text: 'Lì xì đầu năm nè!' }).catch(function () {});
      } else { download(); toast('Máy chưa hỗ trợ chia sẻ ảnh, đã tải ảnh xuống'); }
    });
  }

  /* ---------- danh sách ---------- */
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function save(ds) { try { localStorage.setItem(KEY, JSON.stringify(ds)); } catch (e) {} }
  var ds = load();
  function renderList() {
    var body = $('#ds-body');
    if (!ds.length) { body.innerHTML = '<tr><td colspan="3" class="empty">Chưa có ai. Thêm người nhận ở dưới, hoặc bấm "Thêm vào danh sách" ở phần gợi ý.</td></tr>'; $('#doi-tien').innerHTML = ''; $('#ds-tong').textContent = '0đ'; return; }
    var total = 0, cnt = {};
    body.innerHTML = ds.map(function (x, i) {
      total += x.so;
      var rest = x.so;
      DENOM.forEach(function (d) { var n = Math.floor(rest / d); if (n) { cnt[d] = (cnt[d] || 0) + n; rest -= n * d; } });
      return '<tr><td>' + esc(x.ten) + '</td><td class="num">' + money(x.so) + '</td><td class="num"><button class="xoa" aria-label="Xóa ' + esc(x.ten) + '" data-xoa="' + i + '">×</button></td></tr>';
    }).join('');
    $('#ds-tong').textContent = money(total);
    var rows = DENOM.filter(function (d) { return cnt[d]; }).map(function (d) {
      return '<tr><td>Tờ ' + money(d) + '</td><td class="num">' + cnt[d] + ' tờ</td><td class="num">' + money(cnt[d] * d) + '</td></tr>';
    }).join('');
    $('#doi-tien').innerHTML = '<div class="doi"><h3>Cần đổi tiền mới</h3><p class="note">Tính sẵn cho từng bao, dùng ít tờ nhất. Mang bảng này ra ngân hàng là xong.</p>' +
      '<table><thead><tr><th>Mệnh giá</th><th class="num">Số tờ</th><th class="num">Thành tiền</th></tr></thead><tbody>' + rows +
      '<tr class="tong"><td>Tổng</td><td></td><td class="num">' + money(total) + '</td></tr></tbody></table></div>';
  }
  function addItem(ten, so) {
    ten = (ten || '').trim(); so = parseInt(so, 10);
    if (!ten) { $('#ds-ten').focus(); toast('Nhập tên người nhận nhé'); return; }
    if (!(so > 0)) { $('#ds-so').focus(); toast('Nhập số tiền (đơn vị nghìn)'); return; }
    ds.push({ ten: ten.slice(0, 60), so: so }); save(ds); renderList();
    if (window.fxBurstAt) window.fxBurstAt($('#ds-tong'));
    $('#ds-ten').value = ''; $('#ds-ten').focus();
  }

  /* ---------- gắn sự kiện ---------- */
  document.addEventListener('DOMContentLoaded', function () {
    chips($('#chip-ai'), TAGS, 'tag');
    chips($('#chip-gia'), RANGES, 'range');
    renderList();

    document.addEventListener('click', function (e) {
      var t = e.target.closest('[data-the],[data-them],[data-xoa]'); if (!t) return;
      if (t.dataset.the) openMaker(parseInt(t.dataset.the, 10));
      if (t.dataset.them) {
        $('#ds-so').value = t.dataset.them;
        $('#danh-sach').scrollIntoView({ behavior: 'smooth', block: 'start' });
        setTimeout(function () { $('#ds-ten').focus(); }, 400);
        toast('Nhập tên người nhận rồi bấm Thêm');
      }
      if (t.dataset.xoa !== undefined) { ds.splice(parseInt(t.dataset.xoa, 10), 1); save(ds); renderList(); }
    });
    ['#t-to', '#t-from', '#t-loi', '#t-so'].forEach(function (s) { $(s).addEventListener('input', redraw); });
    $('#t-tai').addEventListener('click', download);
    $('#t-chia').addEventListener('click', share);
    $('#ds-form').addEventListener('submit', function (e) { e.preventDefault(); addItem($('#ds-ten').value, $('#ds-so').value); });
    $('#ds-xoa-het').addEventListener('click', function () { ds = []; save(ds); renderList(); toast('Đã xóa danh sách'); });

    var q = new URLSearchParams(location.search).get('so');
    if (q && find(parseInt(q, 10))) openMaker(parseInt(q, 10));
  });
})();
