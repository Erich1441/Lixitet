# Lì Xì Đẹp (site tĩnh cho Cloudflare Pages)

## Cấu trúc
- `data/so-li-xi.json` : dữ liệu 41 con số (sửa nội dung ở đây)
- `assets/` : CSS, JS. `assets/config.js` là chỗ đổi tên miền, bật quảng cáo, điền link affiliate
- `build.py` : sinh toàn bộ trang vào `public/`
- `public/` : thư mục đem đi deploy

## Sửa nội dung rồi build lại
    python3 build.py

## Deploy lên Cloudflare Pages
Cách nhanh: Cloudflare Dashboard > Workers & Pages > Create > Pages > Upload assets > kéo thả thư mục `public`.
Cách qua GitHub: push cả repo, Build command: `python3 build.py`, Output directory: `public`.

## Khi có tên miền
Đổi `SITE_URL` trong build.py và `host` trong assets/config.js, rồi build lại.

## Tag người nhận trong JSON
cha_me, con_chau, nguoi_yeu, ban_be, sep, doi_tac, kinh_doanh. Trường `chuc` là lời chúc theo tag, `doi_tuong` là toàn bộ nhóm đối tượng từ sheet gốc.
