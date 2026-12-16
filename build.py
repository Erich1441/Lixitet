#!/usr/bin/env python3
"""Sinh toàn bộ site tĩnh vào thư mục public/.  Chạy: python3 build.py"""
import json, shutil, html, pathlib, datetime, os, re

SITE_URL = os.environ.get('SITE_URL', 'https://lixidep.pages.dev')   # đổi khi có tên miền thật (nhớ đổi cả assets/config.js)
BASE = os.environ.get('BASE_PATH', '').rstrip('/')   # GitHub Pages dạng ten.github.io/repo cần BASE_PATH=/repo
SITE_NAME = 'Lì Xì Đẹp'
CONTACT_EMAIL = 'email-cua-du@gmail.com'
VER = '6'

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / 'public'
DATA = json.loads((ROOT / 'data' / 'so-li-xi.json').read_text(encoding='utf-8'))
TODAY = datetime.date.today().isoformat()

TAGS = [('cha_me', 'Ba mẹ, ông bà'), ('con_chau', 'Con cháu, em nhỏ'), ('nguoi_yeu', 'Người yêu, vợ chồng'),
        ('ban_be', 'Bạn bè, đồng nghiệp'), ('sep', 'Sếp, cấp trên'), ('doi_tac', 'Đối tác, khách hàng'),
        ('kinh_doanh', 'Người làm kinh doanh')]
e = html.escape


def money(k): return f"{k*1000:,}".replace(',', '.') + 'đ'
def short(k): return f"{k}k" if k < 1000 else money(k)


def page(path, title, desc, body, ld=None, scripts=(), nav=''):
    url = SITE_URL + path
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    js = ''.join(f'<script src="/assets/{s}?v={VER}" defer></script>' for s in scripts)
    def cur(p): return ' aria-current="page"' if nav == p else ''
    return f'''<!doctype html>
<html lang="vi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="{SITE_NAME}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta name="theme-color" content="#6b0f12">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23a4161a'/%3E%3Ctext x='32' y='43' font-size='30' text-anchor='middle' fill='%23e9b949' font-family='Arial' font-weight='700'%3ELX%3C/text%3E%3C/svg%3E">
<link rel="preload" href="/assets/fonts/be-vietnam-pro-vietnamese-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/playfair-display-vietnamese-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={VER}">
<script>window.BASE="{BASE}"</script><script src="/assets/config.js?v={VER}"></script>
<script src="/assets/common.js?v={VER}" defer></script><script src="/assets/fx.js?v={VER}" defer></script>{js}{lds}
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="/">Lì Xì Đẹp</a>
<nav class="nav"><a href="/"{cur('/')}>Đếm ngược Tết</a><a href="/li-xi/"{cur('/li-xi/')}>Lì xì bao nhiêu</a></nav>
</div></header>
{body}
<footer><div class="wrap">
<a href="/gioi-thieu/">Giới thiệu</a><a href="/lien-he/">Liên hệ</a><a href="/chinh-sach-bao-mat/">Chính sách bảo mật</a><a href="/dieu-khoan/">Điều khoản</a>
<p>Ý nghĩa các con số mang tính tham khảo theo quan niệm dân gian. © 2026 {SITE_NAME}</p>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
</body></html>'''


def write(path, content):
    if BASE:
        content = re.sub(r'(\s(?:href|src)=")/(?!/)', r'\1' + BASE + '/', content)
        content = content.replace(SITE_URL + '/', SITE_URL + BASE + '/')
    f = OUT / path.strip('/') / 'index.html' if not path.endswith('.html') else OUT / path.strip('/')
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding='utf-8')


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def faq_html(items):
    return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)


LANTERN = '<img src="/assets/icons/red-paper-lantern.svg" alt="" width="64" height="64">'

def _flowers():
    pts = [(70,52,13),(126,40,16),(190,74,14),(246,58,12),(150,96,11),(222,118,13),(300,96,15),(98,88,9),(276,140,10),(330,60,9)]
    out = []
    for x, y, r in pts:
        petals = ''.join(f'<ellipse cx="{x}" cy="{y-r*0.55:.1f}" rx="{r*0.42:.1f}" ry="{r*0.6:.1f}" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 72))
        out.append(f'<g class="flw"><g fill="#f6c343">{petals}</g><circle cx="{x}" cy="{y}" r="{r*0.24:.1f}" fill="#fff1c4"/><circle cx="{x}" cy="{y}" r="{r*0.1:.1f}" fill="#c8902a"/></g>')
    return ''.join(out)
BRANCH = ('<svg class="branch" viewBox="0 0 360 200" aria-hidden="true"><g fill="none" stroke="#3b130b" stroke-linecap="round">'
          '<path d="M360 190C300 170 250 130 190 110S90 70 40 40" stroke-width="7"/><path d="M190 110c20-30 50-40 80-36M240 140c20 0 50-10 70-40M120 80c-10-20 0-40 20-44" stroke-width="4"/></g>'
          + _flowers() + '<g fill="#8fbf4a"><ellipse cx="160" cy="100" rx="9" ry="4" transform="rotate(-30 160 100)"/><ellipse cx="260" cy="130" rx="9" ry="4" transform="rotate(20 260 130)"/></g></svg>')

def hero(inner, fireworks=False):
    fw = ' data-fireworks' if fireworks else ''
    return f'<div class="hero"{fw}><div class="lantern l">{LANTERN}</div><div class="lantern r">{LANTERN}</div>{BRANCH}<div class="wrap">{inner}</div></div>'

AFF = '''<section id="aff" hidden><div class="card"><h2 class="ic"><img src="/assets/icons/wrapped-gift.svg" alt="" width="28" height="28">Chuẩn bị lì xì</h2><div class="aff"></div>
<p class="note">Một số liên kết là liên kết tiếp thị, site có thể nhận hoa hồng nhỏ mà bạn không mất thêm phí.</p></div></section>'''

# ---------------------------------------------------------------- trang chủ
MOC = [('23 tháng Chạp', 'Cúng ông Công ông Táo', 'Thứ Bảy, 30/1/2027', 'fish'),
       ('29 tháng Chạp', 'Tất niên, đêm giao thừa (tháng Chạp thiếu, không có ngày 30)', 'Thứ Sáu, 5/2/2027', 'fireworks'),
       ('Mùng 1 Tết', 'Tết Nguyên đán Đinh Mùi', 'Thứ Bảy, 6/2/2027', 'firecracker'),
       ('Mùng 2 Tết', '', 'Chủ nhật, 7/2/2027', 'red-envelope'),
       ('Mùng 3 Tết', '', 'Thứ Hai, 8/2/2027', 'tangerine'),
       ('Mùng 10', 'Vía Thần Tài', 'Thứ Hai, 15/2/2027', 'money-bag'),
       ('Rằm tháng Giêng', 'Tết Nguyên tiêu', 'Thứ Bảy, 20/2/2027', 'full-moon')]
HOME_FAQ = [
    ('Tết Nguyên đán 2027 là ngày nào?', 'Mùng 1 Tết Đinh Mùi 2027 rơi vào thứ Bảy, ngày 6/2/2027 dương lịch. Đêm giao thừa là tối thứ Sáu 5/2/2027.'),
    ('Năm 2027 là năm con gì?', 'Năm 2027 là năm Đinh Mùi, tức năm con Dê.'),
    ('Tết 2027 có ngày 30 tháng Chạp không?', 'Không. Tháng Chạp năm Bính Ngọ là tháng thiếu (29 ngày), nên tất niên và giao thừa diễn ra vào ngày 29 tháng Chạp.'),
]
moc_rows = ''.join(f'<li><img src="/assets/icons/{ic}.svg" alt="" width="34" height="34" loading="lazy"><div><b>{a}</b>{"<small>"+b+"</small>" if b else ""}</div><time>{c}</time></li>' for a, b, c, ic in MOC)
home = hero('''<span class="eyebrow">Xuân Đinh Mùi 2027</span>
<h1>Còn bao nhiêu ngày nữa đến Tết 2027?</h1>
<p>Mùng 1 Tết Nguyên đán rơi vào thứ Bảy, 6/2/2027.</p>
<div class="cd" id="cd" aria-live="off"><div><b id="cd-d">--</b><span>ngày</span></div><div><b id="cd-h">--</b><span>giờ</span></div><div><b id="cd-m">--</b><span>phút</span></div><div><b id="cd-s">--</b><span>giây</span></div></div>''', fireworks=True) + f'''
<main class="wrap">
<section><div class="tools">
<a class="tool" href="/li-xi/"><div class="ico"><img src="/assets/icons/red-envelope.svg" alt="" width="34" height="34"></div><h3>Lì xì bao nhiêu cho đẹp?</h3><p>Số tiền ý nghĩa theo người nhận, tạo thẻ lì xì gửi kèm chuyển khoản.</p><span class="go">Thử ngay →</span></a>
<div class="tool soon"><div class="ico"><img src="/assets/icons/goat.svg" alt="" width="34" height="34"></div><h3>Vận 2027 theo tuổi</h3><p>Màu, số may mắn năm Đinh Mùi.</p><span class="go">Sắp có</span></div>
<div class="tool soon"><div class="ico"><img src="/assets/icons/house-with-garden.svg" alt="" width="34" height="34"></div><h3>Xem tuổi xông đất</h3><p>Chọn tuổi xông nhà hợp gia chủ.</p><span class="go">Sắp có</span></div>
</div></section>
<div class="ad-slot" data-slot=""></div>
<section><div class="card"><h2 class="ic"><img src="/assets/icons/tear-off-calendar.svg" alt="" width="28" height="28">Lịch các mốc Tết 2027</h2>
<ul class="moc">{moc_rows}</ul></div></section>
<section class="prose"><h2 class="ic"><img src="/assets/icons/light-bulb.svg" alt="" width="28" height="28">Hỏi nhanh về Tết 2027</h2>{faq_html(HOME_FAQ)}</section>
</main>
<script>
(function(){{var T=Date.UTC(2027,1,5,17,0,0);function p(n){{return n<10?'0'+n:n}}
function t(){{var s=Math.max(0,Math.floor((T-Date.now())/1000));
document.getElementById('cd-d').textContent=Math.floor(s/86400);
document.getElementById('cd-h').textContent=p(Math.floor(s%86400/3600));
document.getElementById('cd-m').textContent=p(Math.floor(s%3600/60));
var e=document.getElementById('cd-s');e.textContent=p(s%60);e.classList.remove('tick');void e.offsetWidth;e.classList.add('tick');}}t();setInterval(t,1000);}})();
</script>'''

# ---------------------------------------------------------------- tool lì xì
LIXI_FAQ = [
    ('Lì xì bao nhiêu là đủ?', 'Không có con số chuẩn. Số tiền tùy khả năng của mình và mối quan hệ với người nhận. Chọn một con số có ý nghĩa đẹp thường được trân trọng hơn là cố cho nhiều.'),
    ('Có nên lì xì số có chữ số 4?', 'Một số người kiêng số 4 vì đọc gần với "tử". Ngược lại, có quan niệm xem 4 là tứ quý, tứ phương, tượng trưng cho sự vững chãi. Nếu người nhận lớn tuổi hoặc kỹ tính, nên chọn số khác cho an toàn.'),
    ('Lì xì chuyển khoản có bị xem là thiếu tình cảm không?', 'Lì xì chuyển khoản ngày càng phổ biến, nhất là với người ở xa. Gửi kèm một thẻ lì xì có lời chúc riêng sẽ giúp món quà ấm áp hơn.'),
    ('Danh sách lì xì của tôi có bị lưu lên mạng không?', 'Không. Danh sách chỉ lưu trong trình duyệt trên máy bạn. Site không có máy chủ lưu dữ liệu này.'),
    ('Ý nghĩa các con số lấy từ đâu?', 'Tổng hợp theo cách đọc Hán Việt và quan niệm dân gian quen thuộc (ví dụ 6 là Lộc, 8 là Phát, 9 là Cửu). Đây là nội dung tham khảo, mỗi vùng miền có thể hiểu khác nhau.'),
]
bang = ''.join(f'<tr><td><a href="/y-nghia-so/{it["so"]}/">{money(it["so"])}</a></td><td>{e(it["ten"])}</td><td>{e(it["y_nghia"])}</td></tr>' for it in DATA)
lixi = hero('''<span class="eyebrow">Mừng tuổi Tết 2027</span>
<h1>Lì xì bao nhiêu cho đẹp?</h1>
<p>Chọn người nhận và tầm tiền, xem con số ý nghĩa kèm lời chúc. Tạo thẻ lì xì gửi kèm chuyển khoản trong vài giây.</p>''') + f'''
<main class="wrap">
<section class="card lift">
<div class="step"><span class="label" id="l-ai"><b>1</b>Lì xì cho ai?</span><div class="chips" id="chip-ai" role="group" aria-labelledby="l-ai"></div></div>
<div class="step"><span class="label" id="l-gia"><b>2</b>Tầm tiền khoảng bao nhiêu?</span><div class="chips" id="chip-gia" role="group" aria-labelledby="l-gia"></div></div>
<p class="hint" id="goi-y-hint"><img src="/assets/icons/red-envelope.svg" alt="" width="56" height="56">Chọn người nhận và tầm tiền để mở bao lì xì gợi ý.</p>
<div class="res" id="ket-qua" aria-live="polite"></div>
</section>
<div class="ad-slot" data-slot=""></div>
{AFF}
<section id="the" hidden><div class="card"><h2 class="ic"><img src="/assets/icons/sparkles.svg" alt="" width="28" height="28">Tạo thẻ lì xì</h2>
<div class="maker"><div>
<div class="field"><label for="t-to">Gửi ai</label><input type="text" id="t-to" maxlength="40" placeholder="Ví dụ: Ba mẹ, bé Na"></div>
<div class="field"><label for="t-from">Người gửi</label><input type="text" id="t-from" maxlength="40" placeholder="Tên của bạn"></div>
<div class="field"><label for="t-so">Số tiền (nghìn đồng)</label><input type="number" id="t-so" min="1" max="99999" inputmode="numeric"></div>
<div class="field"><label for="t-loi">Lời chúc</label><textarea id="t-loi" maxlength="260"></textarea></div>
<div class="row"><button class="btn btn-vang" id="t-chia" type="button">Chia sẻ ảnh</button><button class="btn btn-vien" id="t-tai" type="button">Tải ảnh xuống</button></div>
<p class="note">Ảnh dọc 9:16, gửi qua Zalo, Messenger hoặc đăng Story đều đẹp.</p>
</div><div class="preview"><canvas id="canvas" width="1080" height="1920" aria-label="Xem trước thẻ lì xì"></canvas></div></div>
</div></section>
<section id="danh-sach"><div class="card"><h2 class="ic"><img src="/assets/icons/clipboard.svg" alt="" width="28" height="28">Danh sách lì xì cả nhà</h2>
<table><thead><tr><th>Người nhận</th><th class="num">Số tiền</th><th></th></tr></thead>
<tbody id="ds-body"></tbody><tfoot><tr class="tong"><td>Tổng</td><td class="num" id="ds-tong">0đ</td><td></td></tr></tfoot></table>
<form id="ds-form" class="add" autocomplete="off">
<label class="sr" for="ds-ten">Tên người nhận</label><input type="text" id="ds-ten" placeholder="Tên người nhận" maxlength="60">
<label class="sr" for="ds-so">Số tiền (nghìn)</label><input type="number" id="ds-so" placeholder="Số nghìn" min="1" inputmode="numeric">
<button class="btn btn-do" type="submit">Thêm</button></form>
<div id="doi-tien"></div>
<p class="row" style="margin-top:12px"><button class="btn btn-vien btn-sm" id="ds-xoa-het" type="button">Xóa cả danh sách</button></p>
<p class="note">Danh sách chỉ lưu trên trình duyệt của bạn.</p>
</div></section>
<section class="prose"><h2 class="ic"><img src="/assets/icons/coin-flat.svg" alt="" width="28" height="28">Cách chọn số tiền lì xì có ý nghĩa</h2>
<p>Người Việt hay chọn số tiền lì xì theo cách đọc Hán Việt của từng chữ số. Vài quy ước thường gặp:</p>
<ul><li><b>1</b> là Nhất (khởi đầu, đứng đầu), <b>2</b> là Mãi (mãi mãi), <b>3</b> là Tài, <b>6</b> là Lộc, <b>8</b> là Phát, <b>9</b> là Cửu (lâu dài).</li>
<li>Dãy số tăng dần như 1234, 1368, 678, 789 gọi là sảnh tiến, mang ý đi lên.</li>
<li>Ba chữ số giống nhau như 111, 555, 888 gọi là tam hoa.</li></ul>
<p>Với ba mẹ, ông bà nên chọn số thiên về sức khỏe, trường thọ (999, 1368). Với con cháu chọn số chúc học hành tiến tới (1234, 234). Với đối tác, khách hàng chọn số thiên về hợp tác, phát đạt (168, 868).</p>
</section>
<div class="ad-slot" data-slot=""></div>
<section><h2 class="ic"><img src="/assets/icons/money-bag-flat.svg" alt="" width="28" height="28">Bảng ý nghĩa {len(DATA)} con số lì xì</h2><div class="card" style="overflow-x:auto">
<table><thead><tr><th>Số tiền</th><th>Tên gọi</th><th>Ý nghĩa</th></tr></thead><tbody>{bang}</tbody></table></div></section>
<section class="prose"><h2 class="ic"><img src="/assets/icons/light-bulb.svg" alt="" width="28" height="28">Câu hỏi thường gặp</h2>{faq_html(LIXI_FAQ)}</section>
</main>
<script src="/data/so-li-xi.js?v={VER}"></script>'''
lixi_ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Gợi ý số tiền lì xì ý nghĩa",
            "url": SITE_URL + '/li-xi/', "applicationCategory": "LifestyleApplication", "operatingSystem": "Web",
            "inLanguage": "vi", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"}}, faq_ld(LIXI_FAQ)]

# ---------------------------------------------------------------- trang từng con số
def so_page(i, it):
    so = it['so']
    hop = ''.join(f'<li><b>{e(x["h"])}:</b> {e(x["b"])}</li>' for x in it.get('doi_tuong', []))
    if 'cha_me' in it['chuc'] and not any('cha mẹ' in x['h'].lower() for x in it.get('doi_tuong', [])):
        hop = f'<li><b>Ba mẹ, ông bà:</b> {e(it["chuc"]["cha_me"])}</li>' + hop
    near = [x for x in DATA if x['so'] != so]
    near = sorted(near, key=lambda x: abs(x['so'] - so))[:6]
    near_html = ''.join(f'<a class="chip" href="/y-nghia-so/{x["so"]}/">{short(x["so"])} · {e(x["ten"])}</a>' for x in near)
    mo = f'<p>{e(it["mo_rong"])}</p>' if it['mo_rong'] else ''
    title = f'Lì xì {short(so)} ý nghĩa gì? {it["ten"]}'
    desc = f'Lì xì {money(so)} mang ý nghĩa {it["ten"]}: {it["y_nghia"]} Hợp lì xì cho ai, lời chúc đi kèm và tạo thẻ lì xì miễn phí.'
    body = hero(f'''<p class="crumb"><a href="/li-xi/">Lì xì bao nhiêu</a> › {short(so)}</p>
<span class="eyebrow">Ý nghĩa con số</span><h1>Lì xì {money(so)}: {e(it["ten"])}</h1><p>{e(it["y_nghia"])}</p>''')+f'''
<main class="wrap">
<section class="card lift"><h2>Ý nghĩa con số {so}</h2><p>{e(it["y_nghia"])}</p>{mo}
<p class="row"><a class="btn btn-do" href="/li-xi/?so={so}#the">Tạo thẻ lì xì {short(so)}</a><a class="btn btn-vien" href="/li-xi/">Xem số khác</a></p></section>
<div class="ad-slot" data-slot=""></div>
{"<section class='prose'><h2>Lì xì "+short(so)+" hợp cho ai?</h2><ul>"+hop+"</ul></section>" if hop else ""}
{AFF}
<section><h2>Con số gần giá</h2><div class="chips">{near_html}</div></section>
</main>'''
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Lì xì bao nhiêu", "item": SITE_URL + '/li-xi/'},
        {"@type": "ListItem", "position": 2, "name": short(so), "item": f'{SITE_URL}/y-nghia-so/{so}/'}]}]
    return page(f'/y-nghia-so/{so}/', title, desc, body, ld, nav='/li-xi/')

# ---------------------------------------------------------------- trang pháp lý
def simple(path, h1, inner):
    return page(path, f'{h1} | {SITE_NAME}', f'{h1} của {SITE_NAME}.',
                hero(f'<h1>{h1}</h1>') + f'<main class="wrap"><section class="card lift prose">{inner}</section></main>')

LEGAL = {
    '/gioi-thieu/': ('Giới thiệu', f'<p>{SITE_NAME} là bộ công cụ nhỏ, miễn phí cho dịp Tết: đếm ngược Tết, gợi ý số tiền lì xì có ý nghĩa, tạo thẻ lì xì và tính tiền cần đổi.</p><p>Nội dung về ý nghĩa con số được biên soạn theo cách đọc Hán Việt và quan niệm dân gian, mang tính tham khảo.</p>'),
    '/lien-he/': ('Liên hệ', f'<p>Góp ý, báo lỗi hoặc hợp tác: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>'),
    '/chinh-sach-bao-mat/': ('Chính sách bảo mật', '<p>Site không yêu cầu đăng ký và không có máy chủ lưu thông tin bạn nhập.</p><ul><li><b>Danh sách lì xì, tên trên thẻ:</b> chỉ xử lý và lưu trong trình duyệt của bạn (localStorage). Bạn có thể xóa bất cứ lúc nào bằng nút "Xóa cả danh sách" hoặc xóa dữ liệu trình duyệt.</li><li><b>Quảng cáo:</b> khi bật, site dùng Google AdSense. Google và đối tác có thể dùng cookie để hiển thị quảng cáo dựa trên lượt truy cập của bạn vào site này và các site khác. Bạn có thể tắt quảng cáo cá nhân hóa tại trang Cài đặt quảng cáo của Google.</li><li><b>Liên kết tiếp thị:</b> một số liên kết dẫn tới sàn thương mại điện tử có gắn mã theo dõi của chương trình tiếp thị liên kết.</li><li><b>Thống kê:</b> site có thể dùng công cụ thống kê ẩn danh để đếm lượt truy cập.</li></ul>'),
    '/dieu-khoan/': ('Điều khoản sử dụng', '<p>Các công cụ trên site được cung cấp miễn phí, như hiện có. Ý nghĩa con số và lời chúc chỉ mang tính tham khảo theo quan niệm dân gian, không phải lời khuyên tài chính.</p><p>Bạn tự chịu trách nhiệm về nội dung mình nhập vào thẻ lì xì và cách sử dụng ảnh tạo ra.</p>'),
}

# ---------------------------------------------------------------- build
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
shutil.copytree(ROOT / 'assets', OUT / 'assets')
(OUT / 'data').mkdir()
(OUT / 'data' / 'so-li-xi.js').write_text('window.SO_LI_XI=' + json.dumps(DATA, ensure_ascii=False, separators=(',', ':')) + ';', encoding='utf-8')

write('/', page('/', 'Còn bao nhiêu ngày nữa đến Tết 2027? Đếm ngược Tết Đinh Mùi',
                'Đếm ngược Tết Nguyên đán Đinh Mùi 2027 (thứ Bảy 6/2/2027), lịch ông Táo, giao thừa, vía Thần Tài, rằm tháng Giêng.',
                home, [faq_ld(HOME_FAQ)], nav='/'))
write('/li-xi/', page('/li-xi/', 'Lì xì bao nhiêu cho đẹp? Gợi ý số tiền lì xì ý nghĩa Tết 2027',
                      'Gợi ý số tiền lì xì ý nghĩa cho ba mẹ, con cháu, người yêu, sếp, đối tác. Tạo thẻ lì xì gửi kèm chuyển khoản, tính tiền mới cần đổi. Miễn phí.',
                      lixi, lixi_ld, scripts=('card.js', 'lixi.js'), nav='/li-xi/'))
for i, it in enumerate(DATA):
    write(f'/y-nghia-so/{it["so"]}/', so_page(i, it))
for p, (h, inner) in LEGAL.items():
    write(p, simple(p, h, inner))
write('/404.html', page('/404.html', 'Không tìm thấy trang', 'Trang không tồn tại.',
       hero('<h1>Không tìm thấy trang</h1><p><a style="color:#f0c24b" href="/">Về trang chủ</a></p>') + '<main></main>'))

urls = ['/', '/li-xi/'] + [f'/y-nghia-so/{it["so"]}/' for it in DATA] + list(LEGAL)
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
    ''.join(f'<url><loc>{SITE_URL}{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls) + '</urlset>\n', encoding='utf-8')
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}{BASE}/sitemap.xml\n', encoding='utf-8')
(OUT / '_headers').write_text('/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/data/*\n  Cache-Control: public, max-age=31536000, immutable\n', encoding='utf-8')
print('OK', len(urls), 'trang ->', OUT)
