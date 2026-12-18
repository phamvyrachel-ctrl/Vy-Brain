# Tự dựng dự án cùng Claude

> 7 bước, mỗi bước chỉ cần dán một câu lệnh. Làm theo đúng thứ tự Vy đã làm. Nguồn: Rachel Vy Pham, quy trình từ dự án thật. Cập nhật 18/12/2026. Bản trình bày: artifact "Tự dựng dự án cùng Claude" trên claude.ai.

Làm xong 7 bước, bạn có một trợ lý mỗi tuần tự soạn bài cho bạn duyệt, biết hẹn giờ, quét bình luận và báo cáo kết quả.

## Những từ cần biết

| Từ | Hiểu đơn giản |
|---|---|
| Dự án | Căn phòng làm việc riêng cho một việc lớn. Tài liệu và các cuộc trò chuyện của việc đó nằm chung một chỗ. |
| Repo | Cuốn sổ tay trên GitHub, nơi Claude ghi nhớ lâu dài về bạn: giọng văn, quy tắc, công thức. |
| Hiến chương | Bản nội quy Claude đọc đầu tiên (tệp CLAUDE.md): xưng hô, giọng văn, điều không bao giờ làm. |
| Artifact | Trang web Claude làm ra để bạn xem và gửi link cho người khác. Trang bạn đang đọc là một artifact. |
| Skill | Công thức nấu ăn: hướng dẫn từng bước cho một việc lặp lại, ví dụ soạn bài mỗi tuần. |
| Lịch chạy | Đồng hồ hẹn giờ: đến giờ, Claude tự mở công thức ra làm. |
| Agent (trợ lý) | Người quản gia thuộc hết các công thức. Bạn gọi tên, nó tự chọn công thức hợp với việc hôm nay. |

Chữ tô màu như [CHỦ ĐỀ] là chỗ bạn thay bằng thông tin của mình. Bấm Chép, dán vào Claude, sửa chỗ tô màu rồi gửi. Đọc kết quả xong mới sang bước sau.

## Bước 1. Tạo dự án, nối repo và Drive

- Trên Claude, bấm tạo dự án mới.
- Thêm 2 repo: repo của dự án và repo "bộ não thứ hai" (nơi có hiến chương CLAUDE.md: Claude xưng gì, gọi bạn là gì, giọng văn, điều không bao giờ làm).
- Liên kết thư mục Google Drive của dự án (nơi để tài liệu, và nơi Claude lưu bài).

Ví dụ: dự án tên "Yoga cùng Lan", repo "lan-brain", thư mục Drive "Yoga - tư liệu".


> Chưa có hiến chương thì gửi: "Hãy phỏng vấn tớ từng câu để viết hiến chương CLAUDE.md: tớ là ai, khách hàng, mục tiêu, cách nói chuyện, điều không bao giờ làm."

## Bước 2. Giao việc chính

- Câu lệnh cần đủ 4 ý: (1) Tớ là ai, đang ở đâu; (2) Tớ muốn gì; (3) Nguồn tài liệu; (4) Kết quả đầu ra.

```text
1. Tớ là ai: Tớ đang là [vai trò của bạn] về [CHỦ ĐỀ]. [Tình hình hiện tại, ví dụ: trước giờ tớ làm miễn phí cho người quen, giờ muốn có khách trả phí.]
2. Tớ muốn: lên kế hoạch marketing [CHỦ ĐỀ] trên [TRANG ĐĂNG], tự động đăng bài, content đa dạng (hình ảnh, video, hình cuộn, bài viết ngắn/dài): câu chuyện tớ đến với [CHỦ ĐỀ] và [CHỦ ĐỀ] hữu ích cho ai, đúng trọng tâm tiếp cận [KHÁCH MỤC TIÊU].
3. Nguồn: [link thư mục Drive 1] và [link thư mục Drive 2].
4. Kết quả đầu ra: file artifact rõ lộ trình, sơ đồ, timeline, cách làm, đo lường, rút kinh nghiệm, phương án tự cải thiện.
```

Ví dụ tưởng tượng:

```text
1. Tớ là ai: Tớ là Lan, đang dạy yoga cho các mẹ tại nhà. Trước giờ tớ dạy miễn phí cho bạn bè, giờ muốn mở lớp có phí.
2. Tớ muốn: lên kế hoạch marketing lớp yoga trên Facebook cá nhân, tự động đăng bài, content đa dạng (hình ảnh, video, hình cuộn, bài viết ngắn/dài): câu chuyện tớ đến với yoga và yoga hữu ích cho ai, đúng trọng tâm tiếp cận các mẹ 28-40 tuổi hay đau lưng, thiếu ngủ.
3. Nguồn: https://drive.google.com/... (thư mục Yoga - tư liệu) và https://drive.google.com/... (thư mục Yoga - ảnh lớp học).
4. Kết quả đầu ra: file artifact rõ lộ trình, sơ đồ, timeline, cách làm, đo lường, rút kinh nghiệm, phương án tự cải thiện.
```

**Sẽ thấy:** Một trang kế hoạch có lộ trình, timeline từng tuần và bài mẫu tuần đầu.

## Bước 3. Trả lời câu Claude hỏi lại

- Claude sẽ hỏi những điều chưa chắc (nhận phí, quyền giới thiệu, ai duyệt bài...). Trả lời ngắn, đánh số theo câu hỏi.

```text
1. [trả lời câu 1]
2. [trả lời câu 2]
3. [trả lời câu 3]
```

Ví dụ tưởng tượng:

```text
1. Có, tớ nhận phí theo buổi, mức phí tớ tự chốt sau.
2. Tớ tự duyệt bài, không cần ai khác.
3. Lớp tối thứ Ba và thứ Năm, tập tại nhà tớ.
```

**Sẽ thấy:** Claude sửa kế hoạch theo câu trả lời, không hỏi lại nữa.

## Bước 4. Hỏi phương án tự động

```text
Hãy đề xuất các phương án tối ưu tự động hóa, lập bảng phân tích các phương án đó
```

**Sẽ thấy:** Bảng so sánh các phương án (công sức, chi phí, rủi ro tài khoản, độ ổn định) và một gói Claude khuyên dùng.

## Bước 5. Triển khai, từng bước một

```text
triển khai đi. Làm chậm từng bước cho tớ biết skill agent tên gì ở đâu, sau này tớ nhân bản như thế nào?
```

**Gộp nhanh:** Bước 5, 6, 7 có thể gộp thành 1 lệnh được không? Được. Dán câu dưới đây thay cho cả 3 bước. Gộp thì nhanh hơn, nhưng người mới nên làm từng bước để kịp hiểu mỗi skill làm gì.

```text
triển khai đi. Làm chậm từng bước cho tớ biết skill agent tên gì ở đâu, sau này tớ nhân bản như thế nào? Xây luôn skill tự động đăng bài, sau này tớ duyệt bài thì cứ auto đăng. Cuối cùng tạo 1 agent nối tất cả các skill này lại, sau này tớ chỉ cần nhắc tên agent đó là được.
```

**Sẽ thấy:** Claude làm từng bước, mỗi bước báo tên skill, nằm ở đâu, lịch chạy giờ nào. Cuối cùng ghi hướng dẫn nhân bản.

## Bước 6. Thêm skill đăng bài (tùy chọn)

```text
cậu xây skill tự động đăng bài luôn đi, sau này tớ duyệt bài thì cứ auto đăng
```

**Sẽ thấy:** Skill chỉ hẹn giờ bài bạn đã ghi "ĐÃ DUYỆT", có công tắc BẬT/TẮT.

## Bước 7. Nối tất cả thành một trợ lý

```text
tạo 1 agent nối tất cả các skill này lại, sau này tớ chỉ cần nhắc tên agent đó là được
```

**Sẽ thấy:** Một cái tên, ví dụ "Trợ lý [CHỦ ĐỀ]". Gọi tên là trợ lý tự biết hôm nay cần soạn bài, hẹn giờ, quét bình luận hay báo cáo.

## Sau khi dựng xong: báo kết phiên

Dựng xong (và cuối mỗi buổi làm việc sau này), gõ "kết phiên". Claude sẽ lưu lại những gì vừa làm và vừa học vào repo bộ não thứ hai, để lần sau không phải nói lại.

```text
kết phiên
```

**Sẽ thấy:** Claude báo 1-2 câu: đã lưu gì, sửa skill nào, đã đẩy lên repo.

> Lần đầu, nếu Claude chưa biết "kết phiên" là gì, gửi câu này một lần: "Tạo skill ket-phien: khi tớ gõ 'kết phiên', cậu soát xem có skill nào cần sửa, có điều mới về tớ hay kiến thức mới cần lưu không, ghi nhật ký phiên rồi lưu lên repo bộ não thứ hai."

**Thêm vài điều**

- Nếu Claude mở "PR" trên GitHub, bấm Merge để skill vào repo chính.
- Mỗi tuần: Claude soạn lô bài, bạn đọc, sửa, đổi "CHỜ DUYỆT" thành "ĐÃ DUYỆT".
