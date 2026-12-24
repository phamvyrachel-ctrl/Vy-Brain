# Bộ tự động hóa nội dung Facebook: cách dùng và nhân bản

> Tạo 18/12/2026 cho kế hoạch "TRE cùng Vy trên Facebook" (21/12/2026 → 21/03/2027).
> Liên quan: [[TRE - Flow 1 Buổi Tập]], skill tuong-tac-facebook.

## Gọi cả bộ bằng một tên: "Trợ lý TRE"
Vy chỉ cần nói **"Trợ lý TRE"** (có thể kèm việc: soạn lô bài, hẹn giờ, quét bình luận, báo cáo tuần). Trợ lý tự chọn skill.
- Skill điều phối: `.claude/skills/tro-ly-tre-facebook/SKILL.md` (dùng được trong Claude desktop, Cowork, Claude Code).
- Bản agent cho Claude Code: `.claude/agents/tro-ly-tre-facebook.md` (gọi bằng "dùng agent tro-ly-tre-facebook"). Agent chỉ trỏ về skill điều phối, nên sửa một chỗ là đủ.

## Bộ gồm những gì

Hai loại "đồ nghề":
- **Skill** = công thức. Tệp hướng dẫn nằm trong repo này, thư mục `.claude/skills/`.
- **Lịch chạy** (scheduled task) = đồng hồ hẹn giờ, đến giờ thì mở công thức ra làm. Lịch nằm trong dự án "TRE cùng Vy" trên claude.ai.

| Tên | Loại | Nằm ở đâu | Làm gì | Chạy ở đâu |
|---|---|---|---|---|
| tre-lo-bai-tuan | Skill | `.claude/skills/tre-lo-bai-tuan/` (SKILL.md + cau-hinh.md) | Soạn bài + ảnh cho tuần sau, bỏ qua ngày đã có bài, lưu Drive, trạng thái CHỜ DUYỆT | Đám mây (lịch thứ Sáu) hoặc bất kỳ phiên Claude nào |
| TRE - soạn lô bài thứ Sáu | Lịch chạy | Dự án TRE cùng Vy | 08:47 thứ Sáu gọi skill trên | Đám mây |
| tre-dang-bai-facebook | Skill | `.claude/skills/tre-dang-bai-facebook/` | Hẹn giờ trên Facebook các bài ĐÃ DUYỆT | Máy Vy, cần Claude trong Chrome |
| tre-bao-cao-tuan | Skill | `.claude/skills/tre-bao-cao-tuan/` | Báo cáo 5 dòng + 1 điều chỉnh từ ảnh số liệu Vy gửi | Bất kỳ phiên Claude nào |
| tuong-tac-facebook | Skill (có từ 06/10) | `.claude/skills/tuong-tac-facebook/` | Quét và trả lời bình luận | Máy Vy, cần Claude trong Chrome |
| tre-audit | Skill + agent (24/12) | `.claude/skills/tre-audit/` (SKILL.md + bang-tieu-chi.md) và `.claude/agents/tre-audit.md` | Chấm độc lập lô bài và cả quy trình, ghi sổ audit, đề xuất cải tiến chờ Vy chọn | Đám mây (lịch thứ Bảy) hoặc bất kỳ phiên Claude nào |
| TRE - audit độc lập thứ Bảy | Lịch chạy | Dự án TRE cùng Vy | 09:41 thứ Bảy gọi skill trên, trước khi Vy duyệt lô | Đám mây |

## Vòng một tuần
1. Thứ Sáu sáng: lịch chạy gọi `tre-lo-bai-tuan`, lô bài vào Drive (TRE › 4. TRE - claude › Facebook cá nhân - Lô bài TRE hằng tuần).
2. Vy đọc, sửa, đổi `Trạng thái: CHỜ DUYỆT` thành `Trạng thái: ĐÃ DUYỆT` ở từng bài. Hạn duyệt theo dòng "Nhịp duyệt" trong `cau-hinh.md`.
3. Vy mở Claude trên máy có Chrome, nói "hẹn giờ lô bài". Skill `tre-dang-bai-facebook` hẹn giờ từng bài bằng tính năng của Facebook.
4. Facebook tự đăng đúng giờ. Reel Vy tự đăng.

## Audit và cải tiến liên tục (thêm 24/12/2026)
- Ba vai tách nhau: agent `tre-audit` chấm, Vy quyết, Trợ lý TRE sửa. Agent audit không sửa gì.
- Thước đo là `bang-tieu-chi.md`, 6 nhóm: an toàn và sự thật; đúng ý Vy; lịch và duyệt; máy chạy; người đọc và khách; đo và học.
- Vy trả lời "sửa 1, 3" hoặc "bỏ 2". Lần audit sau kiểm lại rồi mới đóng lỗi. Mỗi tuần chỉ đổi một thứ trong quy trình.
- Sổ audit và bản audit để ở kho tệp của dự án, không để trong repo công khai.
- Tắt: tạm dừng lịch chạy thứ Bảy.

## Bật / tắt
- Tắt cả bộ soạn: trong `tre-lo-bai-tuan/cau-hinh.md` sửa Trạng thái thành TẮT, hoặc tạm dừng lịch chạy trong dự án.
- Tắt đăng: trong `tre-dang-bai-facebook/cau-hinh.md` sửa Trạng thái thành TẮT. Bài đã hẹn giờ trên Facebook vẫn lên; hủy trong Facebook › Quản lý bài viết.

## Rủi ro còn lại (đã nói với Vy 18/12/2026)
- Đăng bằng trình duyệt tự động trên tài khoản cá nhân có thể bị Facebook nghi là tài khoản tự động. Skill giảm rủi ro bằng: hẹn giờ một lần mỗi tuần thay vì đăng từng bài, làm chậm từng bài, dừng ngay khi có cảnh báo.
- Giao diện Facebook đổi thì skill có thể bấm hụt. Skill chụp màn hình kiểm từng bước và dừng khi không thấy đúng nút.

## Nhân bản cho chủ đề khác (ví dụ Siêu thị Vietwise, Viba)
1. Chép thư mục `.claude/skills/tre-lo-bai-tuan/` thành tên mới, ví dụ `stvw-lo-bai-tuan/`.
2. Trong SKILL.md mới: đổi `name:` thành tên thư mục mới, sửa `description:` (chủ đề, câu Vy hay nói để gọi skill).
3. Sửa `cau-hinh.md`: chủ đề, trang đăng, kế hoạch gốc, lịch đăng, thư mục Drive, nguồn kiến thức, hashtag (bộ STVW/Viba trong nhan-hieu/chan-trang-hashtag-emoji.md), quy tắc riêng của chủ đề. Không cần sửa phần còn lại của SKILL.md.
4. Skill đăng bài: chép `tre-dang-bai-facebook/` thành tên mới, đổi đường dẫn cấu hình ở đầu SKILL.md sang thư mục lô bài mới.
5. Nhờ Claude: "tạo lịch chạy thứ Sáu gọi skill stvw-lo-bai-tuan". Mỗi bộ một lịch riêng, đặt giờ lệch nhau.
6. Trợ lý mới: chép `.claude/skills/tro-ly-tre-facebook/` và `.claude/agents/tro-ly-tre-facebook.md` thành tên mới (ví dụ `tro-ly-stvw-facebook`), đổi tên gọi ("Trợ lý STVW") và tên 4 skill trong bảng.
7. Chạy thử một lần bằng tay, đọc lô bài, rồi mới để lịch tự chạy.

Nhân bản cho người khác (ví dụ một thành viên Rachel Team): làm như trên nhưng thay luôn phần giọng văn, câu chuyện, bộ màu bằng tệp của người đó; skill đăng bài phải kiểm danh tính đúng tài khoản người đó.
