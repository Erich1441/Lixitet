# Lì Xì Đẹp (site tĩnh cho Cloudflare Pages)

## Cấu trúc
- `data/so-li-xi.json` : dữ liệu 41 con số (sửa nội dung ở đây)
- `assets/` : CSS, JS. `assets/config.js` là chỗ đổi tên miền, bật quảng cáo, điền link affiliate
- `build.py` : sinh toàn bộ trang vào `public/`
- `public/` : thư mục đem đi deploy

## Sửa nội dung rồi build lại
    python3 build.py

## Xem demo bằng GitHub Pages (chỉ cần GitHub)
1. Đẩy cả thư mục lên repo (gồm cả thư mục `.github`).
2. Repo > Settings > Pages > Source: chọn **GitHub Actions**.
3. Vào tab Actions, đợi "Deploy GitHub Pages" chạy xong (dấu tích xanh). Nếu chưa chạy, bấm Run workflow.
4. Link demo: https://TEN-GITHUB.github.io/TEN-REPO/

## Deploy lên Cloudflare Pages qua GitHub
1. Đưa cả thư mục lên GitHub (thư mục `public/` đã nằm trong .gitignore, không cần đẩy).
2. Cloudflare Dashboard > Workers & Pages > Create > Pages > Connect to Git > chọn repo.
3. Framework preset: None. Build command: `python3 build.py`. Build output directory: `public`.
4. Từ đó mỗi lần sửa file trên GitHub (kể cả sửa data/so-li-xi.json ngay trên web), Cloudflare tự build lại.

Cách dự phòng: Workers & Pages > Create > Pages > Upload assets > kéo thả thư mục `public`.

## Khi có tên miền
Đổi `SITE_URL` trong build.py và `host` trong assets/config.js, rồi build lại.

## Tag người nhận trong JSON
cha_me, con_chau, nguoi_yeu, ban_be, sep, doi_tac, kinh_doanh. Trường `chuc` là lời chúc theo tag, `doi_tuong` là toàn bộ nhóm đối tượng từ sheet gốc.

## Icon
Icon trong assets/icons là Microsoft Fluent Emoji, giấy phép MIT (xem LICENSE-fluent-emoji.txt).
