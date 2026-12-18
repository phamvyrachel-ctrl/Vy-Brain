# Rachel Vy Pham's Brain — Vault Rules

Đây là một "wiki cá nhân" (personal knowledge wiki) do AI duy trì, gồm 3 lớp:

## 1. `1. raw/` — Nguồn thô (chỉ đọc)
- Chứa tài liệu gốc: bài viết, ghi chú, ảnh, dữ liệu, file nguồn.
- **Bất biến**: AI chỉ được đọc, KHÔNG được sửa hoặc xoá bất cứ file nào trong đây.
- Đây là nguồn sự thật (source of truth) cho mọi thông tin trong wiki.

### Nguồn raw trên Google Drive (chỉ đọc, đọc khi cần)
Ngoài `1. raw/`, các thư mục Drive dưới đây cũng là nguồn thô của bộ não. Không chép hết về máy: khi cần dữ liệu thì mở Drive đọc trực tiếp, chỉ lấy đúng phần cần dùng. Chỉ đọc, không sửa/xoá/di chuyển gì trên Drive.
- **1. HÌNH ẢNH MEMORY** — ảnh gia đình, Kem, chân dung Vy, du lịch, khai trương kho miền Nam STVW, khai xuân 2026, ảnh dự thi lịch VIBA 2026, Tết 2023: https://drive.google.com/drive/folders/16Um3vLM6pGvDfo2xZP-rMOEiqGHR8L-q
- **2. HỌC TẬP PTBT** — tài chính cá nhân, coach cùng c Tuyền 2024: https://drive.google.com/drive/folders/18K1UZY5wNKt32w3x371rGUkK7mEOvESA
- **3. VY NHÂN HIỆU** — nhật ký sinh linh, content Vườn Game Học, gene Vy, marketing online, portfolio 2023, skill Vy, kho quote: https://drive.google.com/drive/folders/1PQSh8N15ktsF-qPIt9XfhCFJqWS4uZL8
- **4. GOAL - BỨC TRANH CUỘC ĐỜI** — mục tiêu cuộc đời 2026, bản đồ tọa độ 2026, gợi ý vision board 2026: https://drive.google.com/drive/folders/1AqSOibr13pjqNzgWw1e_nNxG7R7iVPNs
- **5. WORK** — Siêu thị Vietwise, VIBA, TRE, Life AI, Nay bán online mai du học, sách Solo Model, Techfest: https://drive.google.com/drive/folders/143ly08Id_g8mbNM0dbt3jfTYtZUNyz-K

Bản sao cả bộ não (upload 1 lần ngày 07/12/2026, không tự đồng bộ): https://drive.google.com/drive/folders/1I9N3XHy92AhGgRfGJipBiZEYQUyWE13Z

## 2. `2. wiki/` — Do AI tạo và duy trì
AI sở hữu hoàn toàn lớp này: tạo trang, cập nhật khi có nguồn mới, giữ liên kết chéo (cross-reference) nhất quán.

Wiki được chia thành 4 nhóm chính (tạo thư mục con tương ứng khi cần):
- **Khái niệm/** — các khái niệm, định nghĩa, ý tưởng trừu tượng.
- **Quy trình/** — các quy trình, workflow, cách làm việc từng bước.
- **Công việc/** — công việc đang làm, dự án, task, trạng thái tiến độ.
- **Sản phẩm/** — sản phẩm, tính năng, thông tin liên quan đến sản phẩm cụ thể.

Mỗi khi ingest một nguồn mới, AI có thể cần cập nhật nhiều trang cùng lúc (trang tổng hợp, trang thực thể liên quan, index, log).

### File điều hướng đặc biệt trong `2. wiki/`
- `index.md` — mục lục nội dung: liệt kê tất cả trang, kèm link + tóm tắt 1 dòng, phân theo 4 nhóm trên. Cập nhật mỗi lần ingest.
- `log.md` — nhật ký theo thời gian, append-only. Mỗi mục bắt đầu bằng prefix nhất quán, ví dụ:
  `## [YYYY-MM-DD] ingest | Tên nguồn` hoặc `## [YYYY-MM-DD] query | Câu hỏi ngắn`

## 3. `3. production/` — Nội dung xuất bản ra bên ngoài
- Chứa bài viết, blog, sách, tài liệu chia sẻ ra ngoài, trang bán hàng, bài quảng cáo, kịch bản video.
- Đây là sản phẩm cuối được biên soạn TỪ wiki (lớp 2), không phải nguồn thô.
- AI có thể tạo/sửa file trong đây khi được yêu cầu soạn nội dung xuất bản.

## Lớp "nhân dạng" (thêm 17/12/2026)
Trả lời "Vy là ai, nói thế nào, nghĩ thế nào": `nhan-hieu/`, `nao-bo/`, `ho-so/`, `tai-nguyen/`, `nhat-ky/`.
Đọc `00-ban-do.md` trước để biết việc nào mở tệp nào. Bản gốc nằm trên Drive "Rachel Vy Pham 's Brain".

## Quy trình làm việc (Operations)

**Ingest** — Khi có nguồn mới vào `1. raw/`:
1. Đọc nguồn.
2. Thảo luận điểm chính với user (nếu ingest từng nguồn một, có sự tham gia của user).
3. Viết/cập nhật trang tóm tắt trong `2. wiki/` (đúng nhóm: Khái niệm/Quy trình/Công việc/Sản phẩm).
4. Cập nhật `index.md` và các trang liên quan bị ảnh hưởng.
5. Ghi lại vào `log.md`.

**Query** — Khi user hỏi:
1. Đọc `index.md` trước để tìm trang liên quan.
2. Đọc sâu các trang đó, tổng hợp câu trả lời kèm trích dẫn nguồn.
3. Nếu câu trả lời có giá trị lâu dài (so sánh, phân tích, kết nối mới phát hiện), đề xuất lưu lại thành trang mới trong wiki thay vì để mất trong lịch sử chat.

**Lint** — Định kỳ kiểm tra sức khỏe wiki:
- Mâu thuẫn giữa các trang.
- Thông tin cũ đã bị nguồn mới thay thế.
- Trang mồ côi (không có link nào trỏ tới).
- Khái niệm quan trọng được nhắc tới nhưng chưa có trang riêng.
- Thiếu liên kết chéo.
- Khoảng trống dữ liệu có thể lấp bằng tìm kiếm web.

## Nguyên tắc chung
- `1. raw/` chỉ đọc, không xoá, không sửa — luôn luôn.
- `2. wiki/` do AI toàn quyền tạo/sửa, tổ chức theo 4 nhóm: Khái niệm, Quy trình, Công việc, Sản phẩm.
- `3. production/` chỉ chứa nội dung đã sẵn sàng xuất bản ra bên ngoài, biên soạn từ wiki.
- File này (`CLAUDE.md`) là "luật chơi" — được cập nhật liên tục trong quá trình làm việc với AI khi có quy tắc mới hoặc thay đổi.

## GitHub
Repo GitHub: https://github.com/phamvyrachel-ctrl/Vy-Brain (repo công khai, Vy đã chốt giữ công khai ngày 07/12/2026 nên không cần hỏi lại; skill "kết phiên" tự đẩy wiki, bài viết, skill lên đây; ảnh, video, slide, PDF và `1. raw/` ở lại Google Drive, xem `.gitignore`).
