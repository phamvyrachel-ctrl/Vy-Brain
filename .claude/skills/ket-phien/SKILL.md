---
name: ket-phien
description: >-
  Chạy cuối phiên làm việc trong bộ não của Vy: soát tri thức mới để lưu vào 2. wiki/, ghi nhật ký
  phiên, rồi tự commit và push lên GitHub repo Vy-Pham-5P. Dùng khi Vy gõ "kết phiên", "khép phiên",
  "chốt phiên", "xong rồi", "done".
---

# Kết phiên: lưu tri thức rồi đẩy lên GitHub

Người dùng: **Vy** (Rachel Vy Pham). Gọi "Vy", xưng "mình", trả lời tiếng Việt, ngắn gọn,
không dùng thuật ngữ kỹ thuật khi báo lại.

Một phiên làm việc thường sinh ra những điều đáng nhớ hơn chính sản phẩm của phiên: một cách
làm mới, một điều Vy vừa chia sẻ về bản thân, một khái niệm đáng có trang riêng. Không chốt lại
thì những thứ đó kẹt trong hội thoại và mất khi đóng cửa sổ. Skill này gồm **5 câu hỏi tự soát
tri thức + 1 bước ghi nhật ký + 1 bước tự commit và push** lên
`https://github.com/phamvyrachel-ctrl/Vy-Pham-5P`.

Vy chỉ cần gõ **"kết phiên"**. Không hỏi lại Vy có muốn commit hay push không: cứ làm, rồi báo
1-2 câu. Chỉ dừng lại hỏi khi gặp đúng các trường hợp nguy hiểm ở Bước 7.

> Nguồn gốc: chuyển thể từ skill `khep-phien-tri-thuc-stvw` của repo Siêu thị Vietwise
> (07/12/2026). Đã bỏ các phần riêng của Vietwise (mini-ERP, lộ trình, tiến độ team, bản
> sao `.agents/`, phân tầng hỏi/tự làm) và đổi theo cấu trúc 3 lớp của bộ não này
> (`1. raw/` → `2. wiki/` → `3. production/`, xem `CLAUDE.md`).

## Cách kích hoạt

- Vy gõ "kết phiên", hoặc câu tự nhiên cùng ý: "khép phiên", "chốt phiên", "xong rồi nhé",
  "vậy là xong", "done". Đoán ý theo ngữ cảnh, không bắt Vy nhớ đúng lệnh.
- Một hội thoại có thể kết phiên nhiều lần (Vy làm nhiều việc trên cùng cửa sổ). Mỗi lần chỉ
  chốt phần việc từ lần kết phiên trước tới giờ.
- Phiên chỉ hỏi 1 câu ngắn, không đổi file nào → bỏ Bước 1-6, nhưng vẫn chạy Bước 7 nếu
  `git status` còn thay đổi chưa đẩy lên (do phiên trước để lại).

## Nguyên tắc lõi

- Bước 1-5 là **câu hỏi**, không phải việc bắt buộc. Trả lời thật "có, vì…" hoặc "không cần,
  vì…". Nhiều phiên chỉ cần làm 1-2 bước; đừng nặn nội dung cho đủ.
- **`1. raw/` chỉ đọc**: không sửa, không xoá, kể cả khi kết phiên. Tri thức mới ghi vào
  `2. wiki/`.
- Trước khi tạo trang mới, đọc `2. wiki/index.md` để tìm trang đã có. Ưu tiên làm dày trang cũ.
  Tạo hay sửa trang nào thì cập nhật `index.md` (link + tóm tắt 1 dòng, đúng nhóm).
- Không bao giờ dùng hay đưa lên GitHub thư mục giấy tờ cá nhân mà Vy đã yêu cầu loại khỏi nguồn.

## Bước 1: Skill có cần cập nhật không?

Phiên này có phát hiện cách làm mới, lỗi, hay quyết định Vy chốt làm một skill trong
`.claude/skills/` bị cũ không?

- Có → sửa đúng file của skill đó, ghi kèm **ngày + tình huống gốc** để lần sau biết vì sao
  quy tắc tồn tại. Rà cả các skill khác có nhắc cùng điều cũ (tìm theo từ khóa của cách cũ).
- Phiên làm tay từ 3 bước trở lên cho một việc sẽ lặp lại, hoặc Vy nói "lần sau", "mỗi ngày",
  "từ nay" → **đề xuất** skill mới (tên + mô tả 1 dòng), chờ Vy duyệt rồi mới tạo.
- Không có → "không cần, vì …".

## Bước 2: "Vy là ai" có cần làm dày không?

Phiên này Vy có chia sẻ thêm điều gì về bản thân: giá trị sống, câu chuyện, mục tiêu, cách
làm việc, giọng văn, sở thích, nhân hiệu?

- Hồ sơ này **làm dày dần qua nhiều phiên**. Nguồn gốc nằm ở `1. raw/1.  Rachel Vy Pham là ai/`
  (chỉ đọc). Điều mới thì ghi vào trang wiki về Vy trong `2. wiki/` (tìm qua `index.md`; chưa có
  thì tạo trong `2. wiki/Khái niệm/`).
- Chỉ ghi điều Vy nói hoặc xác nhận, không tự suy diễn.
- Không có → "không cần".

## Bước 3: Hồ sơ người, dự án, đối tác có cần làm dày không?

Phiên có thông tin mới về một dự án hay đối tác Vy đang làm (Siêu thị Vietwise, VIBA, TRE,
Life AI, học viên mentor, khách hàng…)?

- Thêm vào trang đã có trong `2. wiki/Công việc/` hoặc `2. wiki/Sản phẩm/`, không tạo trang trùng.
- **Không ghi số điện thoại, địa chỉ, số tài khoản, giấy tờ tùy thân** của bất kỳ ai vào wiki:
  các file này sẽ được đẩy lên GitHub.
- Không có → "không áp dụng".

## Bước 4: Có khái niệm mới cần đưa vào wiki không?

Phiên có hiểu biết, mô hình, khung tư duy đủ tổng quát để dùng lại sau này?

- Có → tạo/cập nhật trang trong `2. wiki/Khái niệm/`, liên kết chéo với các trang liên quan.
- Nếu đó chỉ là ví dụ minh họa cho điều đã có → thêm vào trang cũ, không tạo trang mới.
- Không có → "không cần", nêu trang đã có ý tương tự để chứng minh đã kiểm tra.

## Bước 5: Có quy trình hay tiến độ công việc cần ghi không?

- Cách làm từng bước mới (Vy hoặc đội của Vy sẽ làm lại) → `2. wiki/Quy trình/`.
- Việc đã xong, đang làm, bị vướng của một dự án → cập nhật trang dự án trong `2. wiki/Công việc/`
  (xong thì kèm bằng chứng: tên file, link).
- Bài viết, kịch bản, tài liệu xuất bản đã hoàn thiện → nằm trong `3. production/`, ghi tên file
  vào nhật ký ở Bước 6.
- Không có → "không".

## Bước 6: Ghi nhật ký phiên

Thêm (append, không sửa mục cũ) vào cuối `2. wiki/log.md` một mục theo đúng định dạng sẵn có:

```
## [YYYY-MM-DD] ket-phien | <tên ngắn của việc chính>
- Việc đã làm: <gạch đầu dòng ngắn>
- File đã sửa/tạo: <đường dẫn, gom theo nhóm>
- Quyết định Vy chốt: <nếu có>
- Việc còn lại: <nếu có>
```

Không dán số liệu tài chính, thông tin cá nhân nhạy cảm vào nhật ký.

## Bước 7: Tự commit và push lên GitHub

Chạy trong thư mục gốc của bộ não (thư mục có `CLAUDE.md`). Đường dẫn có dấu cách và dấu
nháy đơn, nên luôn đặt trong dấu nháy kép khi gõ lệnh.

### 7a. Lần đầu: nối thư mục với repo (chỉ làm khi chưa có `.git`)

```bash
git init -b main
git remote add origin https://github.com/phamvyrachel-ctrl/Vy-Pham-5P.git
git fetch origin
# Repo đã có sẵn lịch sử (ví dụ skill này) → nhận lịch sử đó mà KHÔNG đụng file trên máy:
git reset origin/main        # chỉ chạy nếu lệnh fetch có tải về nhánh main
git branch --set-upstream-to=origin/main main   # như trên
```

- Phải có file `.gitignore` của repo ở thư mục gốc trước khi `git add` lần đầu (nó giữ ảnh, video,
  slide, PDF và `1. raw/` ở lại máy và Drive). Chưa có thì lấy từ repo:
  `git checkout origin/main -- .gitignore`.
- Chưa đặt tên người commit (`git config user.name` trống) → đặt riêng cho repo này:
  `git config user.name "Rachel Vy Pham"` và
  `git config user.email "phamvyrachel-ctrl@users.noreply.github.com"`.

### 7b. Soát trước khi commit

1. `git status --short` để xem file thay đổi.
2. Dừng lại hỏi Vy (không tự làm) nếu có một trong các dấu hiệu sau:
   - File có vẻ chứa mật khẩu, mã API, token, số tài khoản, giấy tờ tùy thân.
   - Xoá nhiều file mà phiên này không hề chủ ý xoá.
   - File nào trên 50 MB lọt qua `.gitignore` (kiểm tra:
     `git ls-files -mo --exclude-standard | while read -r f; do [ "$(wc -c < "$f")" -gt 50000000 ] && echo "$f"; done`).
     Gặp thì thêm đường dẫn đó vào `.gitignore`, không đẩy lên.
3. Còn lại: tự làm, không hỏi.

### 7c. Commit + push

```bash
git add -A
git commit -m "Kết phiên YYYY-MM-DD: <tên ngắn của việc chính>"
git pull --rebase origin main
git push -u origin main
```

- `git add -A` an toàn ở đây vì `.gitignore` đã chặn mọi thứ trừ file chữ.
- Không có gì thay đổi → bỏ qua commit, vẫn kiểm `git status -sb`: còn commit cũ chưa đẩy
  (`ahead`) thì push.
- `git pull --rebase` báo xung đột → `git rebase --abort`, dừng lại, báo Vy bằng lời đơn giản
  ("có một chỗ trên GitHub và trên máy cùng sửa một file, mình cần Vy xem giúp") và nói file nào.
  Không bao giờ dùng `--force`.
- Push đòi đăng nhập → cửa sổ đăng nhập GitHub sẽ mở ra; nhờ Vy đăng nhập tài khoản
  `phamvyrachel-ctrl` rồi chạy lại lệnh push.

## Cách báo lại cho Vy

Ngắn, không thuật ngữ. Ví dụ:

> Đã kết phiên. Lưu 2 điều mới vào wiki (trang "Nhân hiệu Vy", trang "Quy trình viết content"),
> ghi nhật ký, và đã đẩy lên GitHub (3 file).

Nếu dừng ở Bước 7b/7c thì nói rõ vì sao và Vy cần làm gì.
