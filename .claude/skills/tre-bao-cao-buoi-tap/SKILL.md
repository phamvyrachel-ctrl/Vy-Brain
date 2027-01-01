---
name: tre-bao-cao-buoi-tap
description: Gom hồ sơ một buổi tập nhóm TRE™ (cảm nhận, tổng kết 2 mặt, phiếu tự nhận xét, video) và soạn tin báo cáo gửi chị Dung theo mẫu của Vy. Dùng khi Vy nói "báo cáo buổi tập", "báo cáo chị Dung", "tổng kết buổi tập", "Trợ lý TRE, báo cáo buổi tập <ngày>".
---

# Báo cáo buổi tập TRE™ gửi chị Dung

Xưng "tớ", gọi "Vy". Claude chuẩn bị, Vy tự gửi.

## Đầu vào
- Thư mục nhóm của buổi đó trên Drive, trong "2. Tập nhóm" của dự án (tên dạng `ngày Nhóm số Tên`). Vy không nói ngày thì lấy buổi mới nhất và nói rõ đã lấy buổi nào.
- Video Vy tải vào thư mục, tên dạng `số. TRE NHÓM - phần.mov`.
- Câu trả lời form "Cảm nhận sau buổi tập TRE™ cùng Vy" (tab Câu trả lời > Cá nhân).
- "Phiếu tự nhận xét về hướng dẫn nhóm" do Vy điền. Không điền thay Vy.

## Các bước
1. Liệt kê thư mục. Ghi lại phần nào còn thiếu.
2. Mỗi người một Google Doc `Cảm nhận <ngày> - <họ tên>`. Đã có thì không tạo lại.
3. Một tệp PDF tổng quan duy nhất, 2 mặt: mặt 1 tổng quan từng người; mặt 2 biểu đồ rung (hàng là vùng cơ thể từ trên xuống, cột là người, ô ghi "có rung" hoặc "chưa ghi"). Có bản cũ do Claude tạo thì bỏ vào thùng rác, để Drive chỉ còn một link.
4. Vy nhờ thêm phân tích vào phiếu tự nhận xét: dùng BẢNG (Người | Chỗ rung (tự ghi) | Dây thần kinh chi phối vùng đó | Buổi tới để ý), đặt cuối phiếu, không viết đoạn dài.
5. Soạn tin theo mẫu dưới. Lấy link bằng cách tìm đúng tên tệp trên Drive, không gõ lại id. Trước khi đưa Vy: kiểm không có hai dòng trùng link, đủ phần, đúng ngày.

## Mẫu tin (giữ đúng thứ tự)
```
Nhóm tập <số> người - Ngày <d.m.yyyy>
- Giới thiệu: <link>
- Lưu ý trước tập: <link>
- Bài 1: <link>
- Bài 2: <link>
- Bài 3: <link>
- Bài 4: <link>
- Bài 5: <link>
- Bài 6: <link>
- Bài 7 hướng dẫn: <link>
- Bài 7 rung: <link>
- Cảm nhận: <link>
- Phiếu tự nhận xét: <link>
- Tổng quan <số> người tập: <link>
```
Link tệp: `https://drive.google.com/file/d/<id>/view?usp=sharing`. Phiếu: link mở tài liệu.
Phần nào thiếu thì ghi "(chưa có)" và nói với Vy, không đoán.

## Không được
- Không gửi tin, không gửi email, không đổi quyền chia sẻ. Nhắc Vy kiểm chị Dung mở được link.
- Không đưa tên, câu trả lời, link Drive của người tập vào repo (công khai) hay memory.
- Không kết luận bệnh, cảm xúc hay vùng thần kinh từ chỗ rung. Cột dây thần kinh là giải phẫu chung, ghi rõ không phải kiến thức TRE.
- Không đưa số trang sách vào tài liệu của Vy. Tách câu của sách với nhận xét rút từ form.
