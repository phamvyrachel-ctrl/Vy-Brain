# Tự dựng dự án cùng Claude

> 7 bước, mỗi bước chỉ cần dán một câu lệnh. Làm theo đúng thứ tự Vy đã làm. Khuôn mẫu chung để chia sẻ, đã bỏ thông tin riêng. Cập nhật 18/12/2026. Bản trình bày: artifact "Tự dựng dự án cùng Claude" trên claude.ai.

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

**Sẽ thấy:** Claude làm từng bước, mỗi bước báo tên skill, nằm ở đâu, lịch chạy giờ nào. Cuối cùng ghi hướng dẫn nhân bản.

## Bước 6. Thêm skill đăng bài (tùy chọn)

```text
cậu xây skill tự động đăng bài luôn đi, sau này tớ duyệt bài thì cứ auto đăng
```

**Sẽ thấy:** Skill chỉ hẹn giờ bài bạn đã ghi "ĐÃ DUYỆT", có công tắc BẬT/TẮT.

> Có rủi ro cho tài khoản Facebook cá nhân, đọc mục Rủi ro trước khi làm.

## Bước 7. Nối tất cả thành một trợ lý

```text
tạo 1 agent nối tất cả các skill này lại, sau này tớ chỉ cần nhắc tên agent đó là được
```

**Sẽ thấy:** Một cái tên, ví dụ "Trợ lý [CHỦ ĐỀ]". Gọi tên là trợ lý tự biết hôm nay cần soạn bài, hẹn giờ, quét bình luận hay báo cáo.

## Sau khi dựng xong

- Nếu Claude mở "PR" trên GitHub, bấm Merge để skill vào repo chính.
- Mỗi tuần: Claude soạn lô bài, bạn đọc, sửa, đổi "CHỜ DUYỆT" thành "ĐÃ DUYỆT".
- Cuối mỗi buổi làm việc, gõ "kết phiên" để Claude lưu điều mới học.

## Rủi ro khi tự đăng lên Facebook cá nhân

- Trang cá nhân chỉ hẹn giờ được khi bật chế độ chuyên nghiệp. ([Meta Help](https://www.meta.com/help/subscriptions/1978812524283985/))
- Công cụ bên ngoài không được tự đăng thẳng lên trang cá nhân. ([SocialBee Help](https://help.socialbee.com/hc/en-us/articles/38690492097943-How-to-schedule-posts-on-a-Facebook-personal-account))
- Meta cấm dùng phương tiện tự động khi chưa được phép. Tài khoản có thể bị xác minh, hạn chế hoặc khóa. ([Meta](https://developers.facebook.com/docs/development/terms-and-policies/automated-data-collection/))

## Cách an toàn

- An toàn nhất: Claude soạn bài, bạn tự bấm hẹn giờ.
- Nếu cho Claude hẹn giờ: chỉ bài ĐÃ DUYỆT, mỗi tuần một lần, trên máy bạn, bạn ngồi xem.
- Không đưa mật khẩu cho Claude hay dịch vụ ngoài. Gặp CAPTCHA, cảnh báo thì dừng.
- Muốn dừng: nói "tắt đăng bài". Bài đã hẹn giờ thì hủy trong Facebook.

## Giữ riêng tư

Để repo ở chế độ riêng tư. Không ghi email, số điện thoại, tên khách hay chuyện riêng vào repo. Cảm nhận, ảnh của khách chỉ đăng khi đã xin phép.
