---
name: huong-dan-dung-du-an
description: Hướng dẫn cộng sự, chị em lớp Claude tự dựng một dự án cùng Claude theo 7 bước Vy đã làm (tạo dự án, giao việc 4 ý, phương án tự động, triển khai skill, nối thành trợ lý, kết phiên). Dùng khi Vy nói "hướng dẫn dựng dự án", "dạy cộng sự làm Claude", "gửi quy trình dựng dự án".
---

# Hướng dẫn tự dựng dự án cùng Claude

Nguồn: Rachel Vy Pham, quy trình từ dự án thật (18/12/2026). Xưng "tớ", tiếng Việt đơn giản cho người không rành kỹ thuật.

## Tài liệu có sẵn
- Trang artifact để gửi người khác: https://claude.ai/artifact/BCca5wgJH7t5bZHDLCnmxc (Vy tự chia sẻ quyền xem).
- Bản chữ trong repo vy-brain: `3. production/Hướng dẫn tự dựng dự án cùng Claude - khuôn mẫu.md`.

## Cách dùng skill
1. Vy chỉ cần link: đưa link artifact và 1 câu tóm 7 bước.
2. Vy muốn kèm một cộng sự làm thật: đi từng bước một. Mỗi bước đưa câu lệnh, chờ người đó làm xong và kể lại kết quả, rồi mới sang bước sau. Giúp họ điền chỗ trong ngoặc vuông.
3. Vy muốn sửa tài liệu: sửa cả artifact lẫn bản trong repo cho khớp nhau. Mã nguồn dựng trang nằm ở thư mục dự án: huong-dan-du-an/nguon/ (data3.js là nội dung, build3.js dựng HTML và bản Markdown).

## Quy tắc
- Bản cho người khác là khuôn mẫu chung: không đưa thông tin riêng của Vy, khách hàng, người duyệt chuyên môn hay tài liệu nội bộ. Chỉ dùng chỗ trống [TÊN BẠN], [CHỦ ĐỀ], [TRANG ĐĂNG]...
- Không đưa mục rủi ro, an toàn, riêng tư vào bản chia sẻ (Vy chốt 18/12/2026: phần đó dành riêng cho Vy).
- Ví dụ minh họa dùng nhân vật tưởng tượng và ghi rõ là tưởng tượng.
- Chân trang ghi: Nguồn: Rachel Vy Pham · Quy trình từ dự án thật.

## Những từ cần biết (giải thích cho người mới)
- **Dự án**: Căn phòng làm việc riêng cho một việc lớn. Tài liệu và các cuộc trò chuyện của việc đó nằm chung một chỗ.
- **Repo**: Cuốn sổ tay trên GitHub, nơi Claude ghi nhớ lâu dài về bạn: giọng văn, quy tắc, công thức.
- **Hiến chương**: Bản nội quy Claude đọc đầu tiên (tệp CLAUDE.md): xưng hô, giọng văn, điều không bao giờ làm.
- **Artifact**: Trang web Claude làm ra để bạn xem và gửi link cho người khác.
- **Skill**: Công thức nấu ăn: hướng dẫn từng bước cho một việc lặp lại, ví dụ soạn bài mỗi tuần.
- **Lịch chạy**: Đồng hồ hẹn giờ: đến giờ, Claude tự mở công thức ra làm.
- **Agent (trợ lý)**: Người quản gia thuộc hết các công thức. Bạn gọi tên, nó tự chọn công thức hợp với việc hôm nay.

## 7 bước

### 1. Tạo dự án, nối repo và Drive
- Trên Claude, bấm tạo dự án mới.
- Thêm 2 repo: repo của dự án và repo "bộ não thứ hai" (nơi có hiến chương CLAUDE.md: Claude xưng gì, gọi bạn là gì, giọng văn, điều không bao giờ làm).
- Liên kết thư mục Google Drive của dự án (nơi để tài liệu, và nơi Claude lưu bài).
Mẹo: Chưa có hiến chương thì gửi: "Hãy phỏng vấn tớ từng câu để viết hiến chương CLAUDE.md: tớ là ai, khách hàng, mục tiêu, cách nói chuyện, điều không bao giờ làm."

### 2. Giao việc chính
- Câu lệnh cần đủ 4 ý: (1) Tớ là ai, đang ở đâu; (2) Tớ muốn gì; (3) Nguồn tài liệu; (4) Kết quả đầu ra.

```text
1. Tớ là ai: Tớ đang là [vai trò của bạn] về [CHỦ ĐỀ]. [Tình hình hiện tại, ví dụ: trước giờ tớ làm miễn phí cho người quen, giờ muốn có khách trả phí.]
2. Tớ muốn: lên kế hoạch marketing [CHỦ ĐỀ] trên [TRANG ĐĂNG], tự động đăng bài, content đa dạng (hình ảnh, video, hình cuộn, bài viết ngắn/dài): câu chuyện tớ đến với [CHỦ ĐỀ] và [CHỦ ĐỀ] hữu ích cho ai, đúng trọng tâm tiếp cận [KHÁCH MỤC TIÊU].
3. Nguồn: [link thư mục Drive 1] và [link thư mục Drive 2].
4. Kết quả đầu ra: file artifact rõ lộ trình, sơ đồ, timeline, cách làm, đo lường, rút kinh nghiệm, phương án tự cải thiện.
```
Sẽ thấy: Một trang kế hoạch có lộ trình, timeline từng tuần và bài mẫu tuần đầu.

### 3. Trả lời câu Claude hỏi lại
- Claude sẽ hỏi những điều chưa chắc (nhận phí, quyền giới thiệu, ai duyệt bài...). Trả lời ngắn, đánh số theo câu hỏi.

```text
1. [trả lời câu 1]
2. [trả lời câu 2]
3. [trả lời câu 3]
```
Sẽ thấy: Claude sửa kế hoạch theo câu trả lời, không hỏi lại nữa.

### 4. Hỏi phương án tự động

```text
Hãy đề xuất các phương án tối ưu tự động hóa, lập bảng phân tích các phương án đó
```
Sẽ thấy: Bảng so sánh các phương án (công sức, chi phí, rủi ro tài khoản, độ ổn định) và một gói Claude khuyên dùng.

### 5. Triển khai, từng bước một

```text
triển khai đi. Làm chậm từng bước cho tớ biết skill agent tên gì ở đâu, sau này tớ nhân bản như thế nào?
```
Sẽ thấy: Claude làm từng bước, mỗi bước báo tên skill, nằm ở đâu, lịch chạy giờ nào. Cuối cùng ghi hướng dẫn nhân bản.

Gộp nhanh: bước 5, 6, 7 có thể gộp thành 1 lệnh (nhanh hơn, nhưng người mới nên làm từng bước để kịp hiểu):

```text
triển khai đi. Làm chậm từng bước cho tớ biết skill agent tên gì ở đâu, sau này tớ nhân bản như thế nào? Xây luôn skill tự động đăng bài, sau này tớ duyệt bài thì cứ auto đăng. Cuối cùng tạo 1 agent nối tất cả các skill này lại, sau này tớ chỉ cần nhắc tên agent đó là được.
```

### 6. Thêm skill đăng bài (tùy chọn)

```text
cậu xây skill tự động đăng bài luôn đi, sau này tớ duyệt bài thì cứ auto đăng
```
Sẽ thấy: Skill chỉ hẹn giờ bài bạn đã ghi "ĐÃ DUYỆT", có công tắc BẬT/TẮT.

### 7. Nối tất cả thành một trợ lý

```text
tạo 1 agent nối tất cả các skill này lại, sau này tớ chỉ cần nhắc tên agent đó là được
```
Sẽ thấy: Một cái tên, ví dụ "Trợ lý [CHỦ ĐỀ]". Gọi tên là trợ lý tự biết hôm nay cần soạn bài, hẹn giờ, quét bình luận hay báo cáo.

### Sau khi dựng xong: báo kết phiên
Dựng xong (và cuối mỗi buổi làm việc sau này), gõ "kết phiên". Claude sẽ lưu lại những gì vừa làm và vừa học vào repo bộ não thứ hai, để lần sau không phải nói lại.

```text
kết phiên
```
Lần đầu, nếu Claude chưa biết "kết phiên" là gì, gửi câu này một lần: "Tạo skill ket-phien: khi tớ gõ 'kết phiên', cậu soát xem có skill nào cần sửa, có điều mới về tớ hay kiến thức mới cần lưu không, ghi nhật ký phiên rồi lưu lên repo bộ não thứ hai."
