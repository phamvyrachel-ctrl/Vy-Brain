---
name: ket-phien
description: >-
  Chạy cuối phiên làm việc ở BẤT KỲ dự án nào của Vy: soát tri thức mới để lưu lại, ghi nhật ký
  phiên, rồi tự commit và push lên GitHub repo của dự án đó. Dùng khi Vy gõ "kết phiên",
  "khép phiên", "chốt phiên", "xong rồi", "done".
---

# Kết phiên: lưu tri thức rồi đẩy lên GitHub

Người dùng: **Vy** (Rachel Vy Pham). Gọi "Vy", xưng "tớ", trả lời tiếng Việt, ngắn gọn,
không dùng thuật ngữ kỹ thuật khi báo lại.

Skill dùng chung cho mọi dự án (mọi thư mục) Vy làm việc với Claude. Một phiên làm việc thường
sinh ra những điều đáng nhớ hơn chính sản phẩm của phiên: một cách làm mới, một điều Vy vừa chia
sẻ, một quyết định vừa chốt. Không chốt lại thì chúng kẹt trong hội thoại và mất khi đóng cửa sổ.
Skill gồm **5 câu hỏi tự soát tri thức + 1 bước ghi nhật ký + 1 bước tự commit và push**.

Vy chỉ cần gõ **"kết phiên"**. Không hỏi lại Vy có muốn commit hay push không: cứ làm, rồi báo
1-2 câu. Chỉ dừng lại hỏi khi gặp đúng các trường hợp ở Bước 7.

> Nguồn gốc: chuyển thể từ skill `khep-phien-tri-thuc-stvw` của repo Siêu thị Vietwise
> (07/12/2026), bỏ các phần riêng của Vietwise. Vy chốt 07/12/2026: dùng cho tất cả dự án.

## Bước 0: Hiểu dự án đang mở

- Thư mục gốc dự án = thư mục chứa `.git`, hoặc nếu chưa có thì thư mục chứa `CLAUDE.md`/`AGENTS.md`,
  hoặc thư mục Claude đang làm việc.
- Đọc `CLAUDE.md` (hoặc `AGENTS.md`) của dự án nếu có: luật ở đó **thắng** skill này về chuyện
  lưu tri thức ở đâu, thư mục nào chỉ đọc, ghi nhật ký vào file nào, có skill kết phiên riêng không.
  - Dự án đã có skill kết phiên/khép phiên riêng (ví dụ repo Siêu thị Vietwise có
    `khep-phien-tri-thuc-stvw`) → **chạy skill riêng đó**, không chạy skill này.
- Không có `CLAUDE.md` → dùng mặc định: tri thức ghi vào file `.md` sẵn có hợp chủ đề, nhật ký
  ghi vào `log.md` ở thư mục gốc.

## Cách kích hoạt

- Vy gõ "kết phiên", hoặc câu cùng ý: "khép phiên", "chốt phiên", "xong rồi nhé", "vậy là xong",
  "done". Đoán ý theo ngữ cảnh.
- Một hội thoại có thể kết phiên nhiều lần. Mỗi lần chỉ chốt phần việc từ lần trước tới giờ.
- Phiên chỉ hỏi 1 câu ngắn, không đổi file nào → bỏ Bước 1-6, nhưng vẫn chạy Bước 7 nếu còn
  thay đổi chưa đẩy lên (do phiên trước để lại).

## Nguyên tắc lõi

- Bước 1-5 là **câu hỏi**, không phải việc bắt buộc. Trả lời thật "có, vì…" hoặc "không cần,
  vì…". Nhiều phiên chỉ cần làm 1-2 bước; đừng nặn nội dung cho đủ.
- Thư mục nguồn thô mà `CLAUDE.md` ghi là chỉ đọc (ví dụ `1. raw/`) → không sửa, không xoá.
- Tìm trước khi viết: có trang/file nói cùng chuyện thì làm dày file đó, không tạo file trùng.
  Dự án có mục lục (`index.md`) thì cập nhật mục lục khi tạo/sửa trang.
- Không bao giờ dùng hay đưa lên GitHub thư mục giấy tờ cá nhân mà Vy đã yêu cầu loại khỏi nguồn.

## Bước 1: Skill có cần cập nhật không?

Phiên có phát hiện cách làm mới, lỗi, hay quyết định Vy chốt làm một skill (trong
`.claude/skills/` của dự án) bị cũ không?

- Có → sửa đúng file của skill đó, ghi kèm **ngày + tình huống gốc**. Rà cả skill khác có nhắc
  cùng điều cũ (tìm theo từ khóa của cách cũ).
- Phiên làm tay từ 3 bước trở lên cho một việc sẽ lặp lại, hoặc Vy nói "lần sau", "mỗi ngày",
  "từ nay" → **đề xuất** skill mới (tên + mô tả 1 dòng), chờ Vy duyệt rồi mới tạo.
- Không có → "không cần, vì …".

## Bước 2: Hiểu biết về Vy có cần làm dày không?

Phiên này Vy có sửa bài do Claude soạn không? Có → so bản nháp với bản Vy sửa, thêm dòng vào bảng trong `nhan-hieu/giong-van.md` của vy-brain.

Phiên này Vy có chia sẻ thêm về bản thân: giá trị sống, câu chuyện, mục tiêu, cách làm việc,
giọng văn, nhân hiệu?

- Có trang hồ sơ về Vy trong dự án → thêm vào đó. Không có → ghi vào nhật ký phiên (Bước 6),
  không tự tạo hồ sơ cá nhân trong dự án công việc.
- Chỉ ghi điều Vy nói hoặc xác nhận, không suy diễn.

## Bước 3: Hồ sơ người, dự án, đối tác có cần làm dày không?

Phiên có thông tin mới về một dự án, đối tác, khách hàng, học viên…?

- Thêm vào trang đã có, không tạo trang trùng.
- **Không ghi số điện thoại, địa chỉ, số tài khoản, giấy tờ tùy thân** của bất kỳ ai: các file
  này sẽ được đẩy lên GitHub.

## Bước 4: Có khái niệm mới cần lưu không?

Phiên có hiểu biết, mô hình, khung tư duy đủ tổng quát để dùng lại? Có → tạo/cập nhật trang ở
đúng chỗ dự án quy định (ví dụ `2. wiki/Khái niệm/`), liên kết với trang liên quan. Chỉ là ví dụ
cho điều đã có → thêm vào trang cũ.

## Bước 5: Có quy trình hay tiến độ công việc cần ghi không?

- Cách làm từng bước mới sẽ làm lại → ghi thành trang quy trình (hoặc đề xuất skill, Bước 1).
- Việc đã xong, đang làm, bị vướng → cập nhật trang theo dõi công việc của dự án (xong thì kèm
  bằng chứng: tên file, link).

## Bước 6: Ghi nhật ký phiên

Thêm (append, không sửa mục cũ) vào file nhật ký của dự án (`CLAUDE.md` chỉ định; mặc định
`log.md` ở thư mục gốc, chưa có thì tạo). Dự án đã có định dạng nhật ký thì theo đúng định dạng đó;
không có thì dùng:

```
## [YYYY-MM-DD] ket-phien | <tên ngắn của việc chính>
- Việc đã làm: <gạch đầu dòng ngắn>
- File đã sửa/tạo: <đường dẫn>
- Quyết định Vy chốt: <nếu có>
- Việc còn lại: <nếu có>
```

Không dán số liệu tài chính, thông tin cá nhân nhạy cảm vào nhật ký.

## Bước 7: Tự commit và push lên GitHub

Chạy trong thư mục gốc dự án. Đường dẫn có dấu cách hoặc dấu nháy thì luôn đặt trong nháy kép.

### 7a. Tìm repo GitHub của dự án

1. Đã có `.git` và `git remote get-url origin` ra địa chỉ → dùng địa chỉ đó, sang 7c.
2. Chưa có `.git` → tìm địa chỉ repo trong `CLAUDE.md` (dòng kiểu "Repo GitHub: https://github.com/…").
3. Vẫn không có → **hỏi Vy một lần**: "Dự án này đẩy lên repo GitHub nào?" (hoặc có muốn tớ tạo
   repo riêng tư mới không). Có câu trả lời thì ghi dòng `Repo GitHub: <địa chỉ>` vào `CLAUDE.md`
   để lần sau khỏi hỏi.

### 7b. Lần đầu: nối thư mục với repo (chỉ khi chưa có `.git`)

```bash
git init -b main
git remote add origin <địa chỉ repo>
git fetch origin
# Nếu fetch tải về nhánh main (repo đã có sẵn file) → nhận lịch sử đó mà KHÔNG đụng file trên máy:
git reset origin/main
git branch --set-upstream-to=origin/main main
```

- **Trước `git add` lần đầu phải có `.gitignore`.** Repo có sẵn thì lấy về:
  `git checkout origin/main -- .gitignore`. Không có thì tạo file `.gitignore` chỉ cho file chữ
  đi lên (ảnh, video, slide, PDF để ở Google Drive; GitHub không nhận file trên 100 MB):

  ```
  *
  !*/
  !*.md
  !*.txt
  !*.csv
  !*.json
  !*.html
  !*.py
  !.gitignore
  !.claude/**
  .claude/settings.local.json
  .obsidian/
  desktop.ini
  Thumbs.db
  .DS_Store
  ```
  Dự án là code (có `package.json`, `requirements.txt`, thư mục `src/`…) thì đừng dùng mẫu trên,
  dùng `.gitignore` thông thường cho loại code đó và hỏi Vy nếu không chắc.
- Chưa đặt tên người commit (`git config user.name` trống) → đặt riêng cho repo:
  `git config user.name "Rachel Vy Pham"` và
  `git config user.email "phamvyrachel-ctrl@users.noreply.github.com"`.

### 7c. Soát trước khi commit

1. `git status --short` để xem file thay đổi.
2. Dừng lại hỏi Vy (không tự làm) nếu:
   - File có vẻ chứa mật khẩu, mã API, token, `.env`, số tài khoản, giấy tờ tùy thân.
   - Xoá nhiều file mà phiên này không chủ ý xoá.
   - Repo là **công khai** (`gh repo view --json visibility` hoặc trang GitHub) và lần này đẩy lên
     nội dung cá nhân của Vy lần đầu: hỏi Vy có muốn chuyển sang riêng tư trước không.
   - Có file trên 50 MB lọt qua `.gitignore`
     (`git ls-files -mo --exclude-standard | while read -r f; do [ "$(wc -c < "$f")" -gt 50000000 ] && echo "$f"; done`).
     Gặp thì thêm đường dẫn đó vào `.gitignore`, không đẩy lên.
3. Còn lại: tự làm, không hỏi.

### 7d. Commit + push

```bash
git add -A
git commit -m "Kết phiên YYYY-MM-DD: <tên ngắn của việc chính>"
git pull --rebase origin <nhánh hiện tại>
git push -u origin <nhánh hiện tại>
```

- Dự án có luật riêng về nhánh (trong `CLAUDE.md`) → theo luật đó. Không có → đẩy lên nhánh đang đứng
  (thường là `main`).
- Không có gì thay đổi → bỏ qua commit; vẫn kiểm `git status -sb`, còn commit cũ chưa đẩy thì push.
- `git pull --rebase` báo xung đột → `git rebase --abort`, dừng lại, báo Vy bằng lời đơn giản
  ("trên GitHub và trên máy cùng sửa một file, tớ cần Vy xem giúp") và nói file nào.
  Không bao giờ dùng `--force`.
- Push đòi đăng nhập → cửa sổ đăng nhập GitHub sẽ mở ra; nhờ Vy đăng nhập rồi chạy lại lệnh push.

## Cách báo lại cho Vy

Ngắn, không thuật ngữ. Ví dụ:

> Đã kết phiên. Lưu 2 điều mới (trang "Nhân hiệu Vy", trang "Quy trình viết content"), ghi nhật
> ký, và đã đẩy lên GitHub (3 file).

Dừng ở Bước 7 thì nói rõ vì sao và Vy cần làm gì.
