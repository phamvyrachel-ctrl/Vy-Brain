---
name: tre-audit
description: Audit độc lập và cải tiến liên tục quy trình marketing TRE™ trên Facebook cá nhân của Vy. Gọi agent tre-audit chấm lô bài và quy trình, ghi sổ audit, đề xuất cải tiến chờ Vy duyệt, lần sau kiểm lại. Dùng khi Vy nói "audit quy trình TRE", "Trợ lý TRE, audit", "đánh giá độc lập", "sửa lỗi audit số ...", hoặc lịch chạy thứ Bảy gọi.
---

# Audit quy trình TRE™

Xưng "tớ", gọi "Vy". Thước đo: [bang-tieu-chi.md](bang-tieu-chi.md). Cấu hình chung: [../tre-lo-bai-tuan/cau-hinh.md](../tre-lo-bai-tuan/cau-hinh.md).

Ba vai tách nhau: agent `tre-audit` chấm, Vy quyết, Trợ lý TRE sửa. Người chấm không tự sửa, người sửa không tự chấm.

Vòng mỗi tuần: thứ Sáu soạn lô → thứ Bảy audit → Vy chọn điều cần sửa → sửa → Chủ nhật Vy duyệt lô → thứ Hai số liệu → audit sau kiểm lại.

## 1. Gom nguồn (chỉ gom, không nhận xét)
- Lô bài tuần này và tuần kế tiếp trong thư mục Drive nhận lô bài. Một tuần có thể nằm ở nhiều Doc, mở hết.
- Các skill và cấu hình của bộ TRE™ trên main, cùng PR đang mở có đụng tới chúng.
- Lịch chạy của dự án: tên, giờ, lần chạy tới, nội dung lệnh, kết nối, kết quả lần trước.
- Kế hoạch 13 tuần, báo cáo thứ Hai gần nhất, bảng đo lường (nếu có).
- Lời Vy dặn trong bộ nhớ dự án và trong thread lô bài. Sách và tài liệu TRE™ gốc.
- Sổ audit: `/mnt/project-files/tre-audit/so-audit.md`. Không có thư mục đó (chạy trên máy Vy) thì dùng tệp "Sổ audit TRE" trong thư mục Drive nhận lô bài.

## 2. Gọi agent tre-audit
- Giao danh sách nguồn kèm chỗ mở. Không kể trước mình nghi lỗi gì, không tóm tắt hộ.
- Không gọi được agent theo tên: mở `.claude/agents/tre-audit.md`, giao nguyên nội dung cho một agent mới. Không có cả hai cách: tự làm trong một phiên mới, không phải phiên đã soạn lô, và ghi "audit không có agent riêng".

## 3. Kiểm lại trước khi báo
Mở bằng chứng của từng lỗi NẶNG và VỪA. Sai thì ghi "báo sai" vào sổ, không đưa cho Vy. Không thêm lỗi của mình vào phần của agent; có thì ghi riêng.

## 4. Ghi sổ
Mỗi lỗi một dòng: mã (A-001...) | ngày | tiêu chí | mức | phát hiện | cách sửa | trạng thái | kiểm lại ngày.
Trạng thái: CHỜ VY → ĐÃ CHỌN SỬA → ĐÃ SỬA → ĐÃ HẾT (chỉ lần audit sau mới được ghi). Ngoài ra: VY BỎ QUA (kèm lý do), TÁI PHÁT, BÁO SAI.
Lưu bản audit đầy đủ cạnh sổ, tên `audit-yyyy-mm-dd.md`.
Backup lên Drive theo hiến chương (CLAUDE.md, mục 5): bản audit và sổ audit của ngày đó, vào `ket-qua-agent/tre-audit/`.

## 5. Báo Vy
Một tin ngắn: kết luận, việc gấp kèm hạn, tối đa 5 lỗi có đánh số, 1 cải tiến nên làm trước. Vy trả lời "sửa 1, 3" hoặc "bỏ 2". Lô sạch lỗi thì báo đúng một câu.

## 6. Sửa sau khi Vy chọn
- Chỉ sửa đúng số Vy chọn. Không chạm bài đã ĐÃ DUYỆT hoặc ĐÃ HẸN GIỜ khi Vy chưa nói rõ.
- Lỗi do quy tắc: sửa ở `cau-hinh.md` hoặc SKILL.md bằng PR, không chỉ vá một bài.

## 7. Cải tiến liên tục
- Mỗi tuần đổi MỘT thứ trong quy trình, ghi cách đo; lần audit sau trả lời giữ hay bỏ. Việc chữa lỗi không tính vào hạn này.
- Lỗi cùng loại gặp 2 lần: đề xuất đưa vào bảng soát của skill gây ra lỗi, để chặn từ lúc soạn.
- Vy hai lần bỏ qua cùng một loại lỗi: đề xuất sửa hoặc bỏ tiêu chí đó. Vy là chuẩn, bảng tiêu chí thì không.
- Mỗi 4 lần audit: soát lại chính bảng tiêu chí. Báo sai quá 1/4 số lỗi thì siết lại cách kiểm; tiêu chí 4 lần liền không bắt được gì thì cân nhắc gộp hoặc bỏ.

## Không bao giờ
- Không đăng, hẹn giờ, duyệt thay, trả lời bình luận hay tin nhắn.
- Không ghi sổ audit, link Drive, số liệu hay tên khách vào repo (repo công khai).
