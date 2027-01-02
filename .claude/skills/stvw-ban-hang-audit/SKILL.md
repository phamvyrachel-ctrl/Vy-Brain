---
name: stvw-ban-hang-audit
description: Audit độc lập và cải tiến liên tục bài bán hàng hằng tuần trên Facebook cá nhân của Vy. Gọi agent stvw-ban-hang-audit chấm, ghi sổ lỗi, đề xuất cách sửa chờ Vy chọn, lần sau kiểm lại. Dùng khi có người nói "audit bài bán hàng", "sửa lỗi audit số ...", hoặc lịch chạy gọi.
---

# Audit bài bán hàng hằng tuần trên Facebook cá nhân của Vy

Thước đo: [bang-tieu-chi.md](bang-tieu-chi.md). Sổ lỗi: /mnt/project-files/stvw-ban-hang/audit/so-audit-stvw-ban-hang.md. Nhịp: sau khi có báo cáo tuần, trước khi Vy duyệt lô mới.
Agent chấm, Vy quyết, trợ lý sửa.

## 1. Gom nguồn, không nhận xét
- Sản phẩm: 21 bài mỗi tuần, chữ, ảnh, bình luận link ở thư mục lô trong `/mnt/project-files/stvw-ban-hang/`. Lấy kỳ trước (để kiểm việc sau khi duyệt), kỳ này và kỳ kế tiếp.
- Quy tắc: `.claude/skills/stvw-ban-hang-dang-bai/cau-hinh.md`. Mẫu chuẩn: bài mẫu Vy tự viết trong `nhan-hieu/bai-mau/`.
- Skill, agent, lịch chạy của quy trình, và sổ lỗi.

## 2. Gọi agent stvw-ban-hang-audit
Giao đường dẫn của từng tệp, vì agent không tự chạy lệnh tìm được. Không kể mình nghi lỗi gì. Không gọi được theo tên thì giao nguyên nội dung tệp agent cho một agent mới. Không có agent nào thì tự chấm, và ghi "audit không có agent riêng".

## 3. Kiểm lại
Mở bằng chứng của từng lỗi NẶNG và VỪA. Sai thì ghi BÁO SAI vào sổ, không đưa cho Vy.

## 4. Ghi sổ
Mỗi lỗi một dòng, mã A-001, A-002... tăng dần, không dùng lại. Trạng thái: CHỜ CHỌN → ĐÃ CHỌN SỬA → ĐÃ SỬA → ĐÃ HẾT (chỉ lần audit sau mới được ghi). Ngoài ra: BỎ QUA (kèm lý do), TÁI PHÁT, BÁO SAI. Lưu bản audit đầy đủ cạnh sổ, tên `audit-stvw-ban-hang-NĂM-THÁNG-NGÀY.md`.

## 5. Báo Vy
Một tin ngắn: kết luận, việc gấp kèm hạn, tối đa 5 lỗi nặng nhất, gọi bằng số trong mã (A-007 là số 7), mỗi lỗi ghi rõ phần nào Claude tự làm được và phần nào cần Vy. Còn lỗi khác thì thêm một câu "trong sổ còn N lỗi nhẹ hơn". Dặn trả lời "sửa 1, 3" hoặc "bỏ 2". Sạch lỗi thì báo đúng một câu.

## 6. Sửa (chỉ khi Vy đã chọn số, lịch chạy không làm bước này)
Chỉ sửa đúng số được chọn. Không chạm thứ đã duyệt khi chưa được nói rõ. Lỗi do quy tắc thì sửa quy tắc, không chỉ vá một sản phẩm.

## 7. Cải tiến liên tục
- Mỗi kỳ đổi MỘT thứ trong quy trình, ghi cách đo; lần sau trả lời giữ hay bỏ. Chữa lỗi không tính vào hạn này.
- Lỗi cùng loại gặp 2 lần: đưa vào bảng soát của người làm, để chặn từ đầu.
- Vy hai lần bỏ qua cùng loại lỗi: đề xuất sửa hoặc bỏ tiêu chí đó.
- Mỗi 4 lần audit: soát lại chính bảng tiêu chí. Báo sai quá 1/4 số lỗi thì siết cách kiểm.

## Không bao giờ
Không đăng, gửi, duyệt thay. Không để sổ lỗi, thông tin khách hay link riêng ở nơi công khai.
