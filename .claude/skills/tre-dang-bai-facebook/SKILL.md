---
name: tre-dang-bai-facebook
description: Tự hẹn giờ (hoặc đăng) các bài TRE™ Vy đã đánh dấu "ĐÃ DUYỆT" trong lô bài tuần lên Facebook cá nhân của Vy, bằng Claude trong Chrome trên máy Vy. Dùng khi Vy nói "hẹn giờ lô bài", "đăng lô bài TRE", "duyệt rồi, đăng đi", hoặc khi lịch chạy gọi.
---

# Hẹn giờ và đăng bài TRE™ đã duyệt lên Facebook cá nhân

Người dùng: Vy. Xưng "tớ", gọi "Vy". Thông tin riêng (trang, lịch, thư mục) đọc ở [../tre-lo-bai-tuan/cau-hinh.md](../tre-lo-bai-tuan/cau-hinh.md) và [cau-hinh.md](cau-hinh.md).

Skill này đăng nhân danh Vy lên tài khoản cá nhân thật. Mỗi quy tắc dưới đây để giữ an toàn cho tài khoản, không bỏ bước nào.

## 0. Công tắc và điều kiện
- `cau-hinh.md` ghi TẮT: dừng, báo Vy một câu.
- Cần Claude trong Chrome (công cụ `mcp__claude-in-chrome__*`) trên máy Vy. Không có: dừng, báo Vy mở Claude trên máy có Chrome đã đăng nhập Facebook.
- Kiểm tra danh tính đúng như skill tuong-tac-facebook, mục "Chọn đúng trình duyệt & kiểm tra danh tính". Thấy trang đăng nhập, mã xác minh, CAPTCHA, cảnh báo "hoạt động bất thường" hay "tạm khóa": DỪNG NGAY, không thử lại, chuyển công tắc sang TẮT và báo Vy. Không tự nhập mật khẩu, không giải CAPTCHA.

## 1. Lấy bài đã duyệt
- Mở Google Doc lô bài của tuần (thư mục Drive trong cấu hình).
- Chỉ lấy mục có dòng `Trạng thái: ĐÃ DUYỆT`. Bỏ qua CHỜ DUYỆT, ĐÃ HẸN GIỜ, ĐÃ ĐĂNG.
- Chép nguyên văn phần caption Vy đã duyệt: không sửa chữ, không thêm bớt, giữ emoji và xuống dòng.
- Vy có ghi chú sửa chưa xử lý, hoặc còn câu hỏi về an toàn Vy chưa trả lời: chưa hẹn giờ bài đó. Còn dưới 12 tiếng tới giờ đăng thì nhắn Vy ngay.
- Bài reel/video: KHÔNG tự tải video. Gửi Vy link bản cuối và caption vào tối hôm trước, và ghi link đó vào Doc.
- Bài có ảnh: tìm ảnh cùng tên trong thư mục Drive. Không có ảnh: bỏ qua bài đó, báo Vy.

## 2. Chế độ A (mặc định): hẹn giờ bằng tính năng của Facebook
Facebook tự đăng đúng giờ, máy Vy không cần mở lúc đăng.
1. Mở trang cá nhân trong cấu hình, bấm ô "Bạn đang nghĩ gì?".
2. Dán caption. Chụp màn hình kiểm dấu tiếng Việt và emoji. Sai: bôi đen, dán lại.
3. Ảnh (cách này chạy được 22/12/2026, sang 23/12 thì dán không ra ảnh, chưa rõ vì sao; thử với một ảnh trước khi làm cả lô): mở `https://drive.google.com/thumbnail?id=<id ảnh>&sz=w1080` ở tab riêng, vẽ ảnh ra canvas rồi chép vào bộ nhớ tạm bằng `navigator.clipboard.write`, quay lại ô viết bài và nhấn Ctrl+V. Không được thì dùng công cụ tải tệp. Cả hai đều hỏng: không hẹn bài thiếu ảnh, gửi Vy link tải ảnh, caption và giờ để Vy tự hẹn. Kiểm bản xem trước: đúng ảnh, không bị cắt.
4. Bấm "Lên lịch" → chọn ngày, gõ giờ trong lô bài (giờ Việt Nam) → "Xong". Nút xanh phải đổi thành "Lên lịch đăng bài" và hiện đúng ngày giờ; nếu còn ghi "Đăng" thì KHÔNG bấm. Không thấy tùy chọn lên lịch: chế độ chuyên nghiệp chưa bật, DỪNG và báo Vy.
5. Bấm "Lên lịch đăng bài". Mở mục quản lý bài viết đã lên lịch, xác nhận bài có đúng ngày giờ.
6. Sửa dòng trạng thái trong Doc thành `Trạng thái: ĐÃ HẸN GIỜ dd/mm hh:mm` (đủ ngày giờ), rồi sửa cả bảng tóm tắt đầu Doc cho khớp.

## 3. Chế độ B (chỉ khi cấu hình ghi "Chế độ: B"): đăng ngay đúng giờ
Dùng khi không bật được chế độ chuyên nghiệp. Lịch chạy gọi skill vào giờ đăng, máy Vy phải mở.
- Mỗi lần chạy đăng tối đa 1 bài: bài ĐÃ DUYỆT có giờ đăng gần nhất trong vòng 30 phút qua. Không có: không làm gì.
- Các bước như chế độ A nhưng bấm "Đăng" thay vì lên lịch. Mở lại trang cá nhân xác nhận bài đã lên.
- Sửa trạng thái thành `Trạng thái: ĐÃ ĐĂNG dd/mm hh:mm`.

## 4. Nhịp như người thật
- Làm từng bài một, nghỉ 1-2 phút giữa hai bài. Mỗi lần chạy tối đa 3 bài.
- Không đăng quá 1 bài TRE™ trong cùng 3 giờ. Không đăng ngoài khung 07:00-22:00.
- Không bấm lặp khi trang chậm: chờ, chụp màn hình, rồi mới làm tiếp.

## 5. Không bao giờ
- Không đăng bài chưa có ĐÃ DUYỆT, kể cả khi lô bài có vẻ ổn.
- Không sửa, xóa, ẩn bài cũ; không đổi quyền riêng tư; không gắn thẻ người khác; không đăng vào nhóm hay trang khác.
- Không đổi cài đặt tài khoản, không đọc hay trả lời Messenger.
- Không đăng thay trên tài khoản người khác.

## 6. Báo Vy sau mỗi lần chạy
Bài nào đã hẹn giờ hoặc đã đăng (ngày giờ, tiêu đề), bài nào bỏ qua và vì sao, reel nào Vy cần tự đăng (kèm caption), và có cảnh báo gì từ Facebook không.
