# Tự dựng dự án cùng Claude

> Khuôn mẫu 12 bước: từ tạo dự án, viết hiến chương, cài kiến thức, lên kế hoạch marketing, đến trợ lý tự soạn bài, đo lường và rút kinh nghiệm.
> Khuôn mẫu chung để chia sẻ, đã bỏ thông tin riêng. Cập nhật 18/12/2026. Bản trình bày đẹp: artifact "Tự dựng dự án cùng Claude" trên claude.ai.

## Trước khi bắt đầu

Đây là quy trình thật Vy đã đi qua khi dựng một dự án marketing cho chủ đề của mình trên Facebook cá nhân, viết lại thành khuôn mẫu chung để chị em làm theo.

Chỗ nào có chữ trong ngoặc vuông như [TÊN BẠN], [CHỦ ĐỀ], [TRANG ĐĂNG] thì thay bằng thông tin của bạn. Mỗi bước có câu lệnh mẫu: bấm Chép, dán vào Claude, sửa chỗ trống rồi gửi.

Không cần làm hết trong một ngày. Nên đi chậm từng bước: xong một bước, đọc kỹ kết quả, thấy đúng rồi mới qua bước sau.

Câu lệnh mẫu xưng "tớ" và gọi Claude là "cậu". Bạn đổi theo cách mình quen, và dặn cách xưng hô trong hiến chương ở bước 3.

### Chỗ trống cần điền

| Chỗ trống | Điền gì |
|---|---|
| [TÊN BẠN] | Tên bạn muốn Claude gọi, ví dụ: Lan |
| [CHỦ ĐỀ] | Điều bạn muốn lan tỏa: một phương pháp, một sản phẩm, một khóa học |
| [chu-de] | Tên chủ đề viết liền, không dấu, dùng để đặt tên tệp, ví dụ: yoga |
| [TRANG ĐĂNG] | Nơi đăng bài: Facebook cá nhân, fanpage, Zalo OA, nhóm... |
| [GIỌNG VĂN] | Cách bạn viết: ấm áp, gần gũi, ngắn gọn, dí dỏm... |
| [KHÁCH MỤC TIÊU] | Người bạn muốn chạm tới: tuổi, nỗi lo, mong muốn |
| [ten-kho] | Tên kho bộ não thứ hai, ví dụ: lan-brain |

### Cần chuẩn bị

- Tài khoản Claude có Dự án (Projects) và lịch chạy (scheduled tasks). Tên nút có thể khác chút tùy gói và phiên bản. Không thấy ở đâu thì hỏi thẳng Claude: "Tính năng lịch chạy nằm ở đâu?".
- Tài khoản GitHub (miễn phí): nơi cất "bộ não thứ hai" dưới dạng tệp chữ để Claude nhớ lâu dài.
- Một thư mục Google Drive cho dự án, có 2 thư mục con: "1. Tư liệu gốc" (bạn bỏ tài liệu vào) và "2. Claude soạn" (Claude lưu bài vào).
- Kết nối Google Drive với Claude (mục Kết nối / Connectors trong cài đặt).
- Tùy chọn: Claude bản máy tính cùng tiện ích Claude trong Chrome, nếu muốn Claude quét bình luận ngay trên máy bạn.
- Thời gian: khoảng 2-3 buổi để dựng. Sau đó mỗi tuần chủ yếu là đọc, sửa, duyệt bài. Bạn tự bấm giờ 2 tuần đầu để biết con số thật của mình.

## Bốn chặng

| Chặng | Bước | Nội dung |
|---|---|---|
| Nền móng | 1-4 | Kho trí nhớ, dự án, hiến chương, kiến thức về bạn |
| Kế hoạch | 5-6 | Lộ trình marketing và cách tự động an toàn |
| Đồ nghề tự động | 7-9 | Skill, trợ lý điều phối, lịch chạy |
| Vận hành | 10-12 | Vòng tuần, đo lường, rút kinh nghiệm |

## Bước 1. Tạo kho "bộ não thứ hai"

Claude không nhớ gì sau mỗi cuộc trò chuyện. Kho này là trí nhớ dài hạn: giọng văn, câu chuyện, quy tắc của bạn nằm ở đây, mọi dự án sau này dùng chung.

**Làm gì**

- Nếu Claude báo chưa kết nối GitHub, bấm theo đường link nó đưa để kết nối.
- Chọn kho RIÊNG TƯ (private). Kho công khai thì ai cũng đọc được.
- Ảnh, video, PDF và tài liệu gốc để ở Drive. Kho chỉ chứa tệp chữ.

**Câu lệnh mẫu**

```text
Tớ muốn tạo một kho "bộ não thứ hai" trên GitHub tên [ten-kho] để cậu nhớ về tớ lâu dài. Hãy tạo kho RIÊNG TƯ và dựng sẵn cấu trúc:
- 00-ban-do.md (việc nào thì đọc tệp nào)
- CLAUDE.md (hiến chương, viết ở bước sau)
- nhan-hieu/, nao-bo/, ho-so/, tai-nguyen/, nhat-ky/
- 2. wiki/ có 4 thư mục Khái niệm, Quy trình, Công việc, Sản phẩm và tệp index.md
- 3. production/ (bài đã soạn xong để đăng)
- .claude/skills/ (nơi để các skill)
Tệp nào chưa có nội dung thì ghi một dòng "Còn thiếu". Giải thích từng thư mục cho tớ bằng một câu đơn giản.
```

**Kết quả cần thấy**

- Một kho riêng tư trên GitHub với đủ các thư mục trên.
- Claude giải thích mỗi thư mục dùng làm gì, bằng lời dễ hiểu.

> Nếu Claude mở một "PR" (đề xuất thay đổi) thay vì ghi thẳng, bạn mở link, bấm Merge để thay đổi vào kho chính.

## Bước 2. Tạo dự án, nối kho và thư mục Drive

Dự án là "phòng làm việc" riêng cho một chủ đề. Nối kho và Drive vào đây để mỗi lần làm việc Claude có sẵn tài liệu, không phải gửi lại.

**Làm gì**

- Tạo dự án mới, đặt tên kiểu "[CHỦ ĐỀ] cùng [TÊN BẠN]".
- Ở phần nguồn/kho của dự án, thêm kho [ten-kho]. Nếu có kho tham khảo của tổ chức, thêm vào nhưng dặn chỉ đọc.
- Dán đoạn dưới vào ô Hướng dẫn dự án (project instructions), rồi gửi tin đầu tiên để kiểm tra.

**Câu lệnh mẫu**

```text
Hướng dẫn dự án:
- Đọc CLAUDE.md trong kho [ten-kho] trước mỗi việc, rồi đọc 00-ban-do.md và chỉ mở đúng tệp cần.
- Thư mục Drive của dự án: [link thư mục Drive]. Chỉ mở thư mục này; thư mục khác phải hỏi tớ từng lần.
- Tài liệu cậu soạn lưu vào thư mục con "2. Claude soạn".
- Kho tham khảo [tên kho tham khảo, nếu có] chỉ đọc, không ghi gì vào đó.

Tin nhắn đầu tiên:
Kiểm tra giúp tớ cậu đã đọc được kho [ten-kho] và thư mục Drive chưa. Liệt kê những gì cậu thấy. Chỗ nào chưa đọc được thì chỉ tớ cách cấp quyền.
```

**Kết quả cần thấy**

- Claude liệt kê được các tệp trong kho và trong thư mục Drive.
- Nếu thiếu quyền, Claude chỉ đúng chỗ cần bấm để kết nối.

## Bước 3. Viết hiến chương CLAUDE.md

Hiến chương là "luật chơi" Claude đọc đầu tiên: bạn là ai, nói chuyện thế nào, ưu tiên gì và những điều không bao giờ được làm. Viết một lần, dùng cho mọi dự án.

**Làm gì**

- Để Claude phỏng vấn bạn từng câu một, dễ hơn tự viết.
- Khung hiến chương gồm 2 phần, xem bảng ngay dưới câu lệnh.

**Câu lệnh mẫu**

```text
Hãy phỏng vấn tớ, mỗi lần một câu (tối đa 10 câu), để viết hiến chương CLAUDE.md cho kho [ten-kho]. Gồm 2 phần:
PHẦN A. Hiến chương trợ lý: 1. Tớ là ai; 2. Khách hàng của tớ; 3. Mục tiêu hiện tại; 4. Việc tớ hay nhờ; 5. Cách làm việc; 6. Cách nói chuyện; 7. Không bao giờ.
PHẦN B. Luật kho kiến thức: thư mục nào chỉ đọc, thư mục nào cậu được sửa, bài xuất bản để ở đâu, luôn đọc 00-ban-do.md trước.
Viết xong thì đọc lại cho tớ duyệt rồi mới lưu.
```

| Mục | Điền gì (ví dụ) |
|---|---|
| 1. Tôi là ai | [TÊN BẠN], vai trò, các mảng việc đang làm |
| 2. Khách hàng | [KHÁCH MỤC TIÊU]: họ cần gì, sợ gì, muốn gì |
| 3. Mục tiêu hiện tại | Tối đa 3 mục tiêu, xếp theo thứ tự |
| 4. Việc hay nhờ | Viết bài, lên kế hoạch, báo cáo, quản lý việc |
| 5. Cách làm việc | Thứ tự ưu tiên các mảng; trình bày bảng có phương án và lý do; thiếu thông tin thì hỏi lại; nói gì cũng có nguồn |
| 6. Cách nói chuyện | Claude xưng gì, gọi bạn là gì; [GIỌNG VĂN]; tiếng Việt đơn giản |
| 7. Không bao giờ | Bịa chuyện; tâng bốc; gửi email khi chưa hỏi; đăng bài chưa duyệt; ghi thông tin khách hay đời tư vào kho; mở thư mục Drive ngoài phạm vi |

**Kết quả cần thấy**

- Tệp CLAUDE.md trong kho, có đủ 7 mục phần A và luật phần B.
- Ngay câu trả lời sau, Claude đã xưng hô đúng như bạn dặn.

## Bước 4. Cài kiến thức nền về bạn và chủ đề

Muốn Claude viết giống bạn thì phải cho nó đọc bài thật của bạn. Muốn nó nói đúng về chủ đề thì phải cho nó tài liệu gốc. Quy tắc vàng: chỉ ghi điều có nguồn, thiếu thì hỏi.

**Làm gì**

- Gom vào thư mục Drive "1. Tư liệu gốc": 3-6 bài viết bạn ưng nhất, câu chuyện của bạn, hồ sơ giới thiệu, màu và phông nếu có, tài liệu chính thống về [CHỦ ĐỀ].
- Gửi câu lệnh thứ nhất để dựng "lớp nhân dạng" (bạn là ai, viết thế nào).
- Gửi câu lệnh thứ hai để tóm tài liệu chủ đề thành trang wiki.

**Câu lệnh mẫu**

```text
Câu lệnh 1:
Đọc thư mục Drive "1. Tư liệu gốc" và các bài mẫu tớ dán dưới đây. Viết vào kho [ten-kho] các tệp:
- nhan-hieu/giong-van.md: cấu trúc bài, câu mở, câu chốt, chất giọng
- nhan-hieu/tu-ngu.md: từ hay dùng, từ tránh, emoji hay dùng
- nhan-hieu/bang-mau.md: màu, phông chữ
- nhan-hieu/cau-chuyen.md: câu chuyện của tớ với [CHỦ ĐỀ]
- nhan-hieu/bai-mau/: chép 3 bài mẫu
- nao-bo/dieu-khong-lam.md, ho-so/khach-hang.md
- 00-ban-do.md: bảng "việc nào đọc tệp nào"
Mỗi ý phải gắn mã nguồn, và ghi bảng mã nguồn ở tai-nguyen/nguon.md. Ý nào không có nguồn thì ghi "Còn thiếu" và hỏi tớ, không tự đoán.

Câu lệnh 2:
Đọc tài liệu [tên tài liệu về CHỦ ĐỀ] trong Drive. Tóm thành trang wiki trong "2. wiki/" đúng nhóm (Khái niệm hoặc Quy trình), viết lại bằng lời đơn giản, không chép dài. Cập nhật 2. wiki/index.md. Điều gì tài liệu không nói thì ghi "cần hỏi [người phụ trách chuyên môn]".
```

**Kết quả cần thấy**

- 00-ban-do.md có bảng: viết bài thì đọc tệp nào, làm ảnh thì đọc tệp nào...
- Một danh sách "Còn thiếu" để bạn bổ sung dần.
- Trang wiki về [CHỦ ĐỀ] có ghi nguồn, và index.md đã có dòng trỏ tới nó.

## Bước 5. Lên kế hoạch marketing

Kế hoạch là bản đồ cho cả quý. Các skill ở bước sau sẽ đọc timeline trong kế hoạch này để biết mỗi tuần viết gì.

**Làm gì**

- Gửi câu lệnh, rồi trả lời những câu Claude hỏi lại (quyền giới thiệu, phí, lịch, nơi tổ chức...).
- Nếu chủ đề thuộc một tổ chức hay phương pháp có chứng nhận, hỏi người phụ trách trước về: được giới thiệu không, được nhận phí không, dùng logo, đăng video thế nào. Có câu trả lời rồi thì bảo Claude ghi vào kho để lần sau không hỏi lại.
- Gợi ý 4 chặng: Bám rễ (bạn là ai) → Kể chuyện (vì sao bạn đến với chủ đề) → Hữu ích cho ai → Mời tham gia.

**Câu lệnh mẫu**

```text
Tớ là [vai trò của bạn] về [CHỦ ĐỀ]. Tớ muốn lên kế hoạch marketing [CHỦ ĐỀ] trên [TRANG ĐĂNG] trong [13 tuần, từ dd/mm/yyyy đến dd/mm/yyyy], [3] bài mỗi tuần, nội dung đa dạng: bài dài, bài ngắn, ảnh, hình cuộn, reel.
Khách mục tiêu: [KHÁCH MỤC TIÊU]. Mục tiêu: [ví dụ: có người đăng ký tham gia trả phí].
Nguồn: thư mục Drive của dự án và kho [ten-kho] (đọc giọng văn, câu chuyện).
Đầu ra: một artifact có lộ trình theo chặng, sơ đồ, timeline từng tuần, cách làm, đo lường, rút kinh nghiệm, luật tự cải thiện, và bài mẫu tuần 1.
Điều gì chưa chắc (quyền, phí, quy định của tổ chức) thì liệt kê câu hỏi cho tớ trước, đừng tự đoán. Thông tin nào cũng phải có nguồn.
```

**Kết quả cần thấy**

- Một trang kế hoạch (artifact) có timeline từng tuần, mỗi bài có ngày, giờ, thể loại, ý chính.
- Một danh sách câu hỏi Claude cần bạn trả lời. Trả lời xong, Claude sửa kế hoạch.
- Bài mẫu tuần 1 đúng giọng bạn để duyệt thử.

## Bước 6. Chọn cách tự động hóa an toàn

"Tự động" có nhiều mức. Mức càng cao thì càng ít việc nhưng rủi ro cho tài khoản càng lớn. So sánh trước rồi mới chọn.

**Làm gì**

- Gửi câu lệnh để Claude lập bảng so sánh có dẫn nguồn.
- Với Facebook cá nhân, nên chọn gói: Claude soạn, bạn duyệt, bạn bấm hẹn giờ. Đọc mục Rủi ro ở cuối trang trước khi chọn mức cao hơn.

**Câu lệnh mẫu**

```text
Đề xuất các phương án tự động hóa cho kế hoạch này và lập bảng so sánh theo: khâu nào được tự động, mức độ tự động, công sức mỗi tuần của tớ, chi phí, rủi ro với tài khoản [TRANG ĐĂNG], độ ổn định. Ghép thành 3 gói (an toàn, cân bằng, tối đa), khuyên tớ 1 gói và nói rõ lý do, có dẫn nguồn chính sách của nền tảng.
```

**Kết quả cần thấy**

- Bảng so sánh các phương án và 3 gói ghép sẵn.
- Một lời khuyên rõ ràng kèm lý do và nguồn.

## Bước 7. Tạo skill, từng cái một

Skill giống một công thức nấu ăn: tệp hướng dẫn nằm trong kho ở .claude/skills/[tên-skill]/. Mỗi skill có thêm tệp cau-hinh.md chứa mọi thông tin riêng, nên sau này nhân bản chỉ cần sửa tệp đó.

**Làm gì**

- Làm lần lượt: soạn lô bài, báo cáo tuần, rồi mới đến quét bình luận và hẹn giờ (hai cái sau là tùy chọn).
- Mỗi skill tạo xong thì chạy thử một lần bằng tay và đọc kết quả.
- Skill quét bình luận và hẹn giờ cần chạy trên máy bạn có Claude trong Chrome.

**7a. Soạn lô bài tuần**

```text
Tạo skill [chu-de]-lo-bai-tuan trong .claude/skills/ của kho [ten-kho]. Tách mọi thông tin riêng vào cau-hinh.md: trạng thái BẬT/TẮT, chủ đề, trang đăng, kế hoạch gốc, thời gian chạy, lịch đăng, thư mục Drive nhận lô bài, tên tệp, nguồn kiến thức được dùng, tệp giọng văn, màu và phông, hashtag, câu ký tên, người duyệt, bảng soát riêng của chủ đề.
Skill làm: xác định tuần kế tiếp; lấy chủ đề và các bài của tuần từ timeline kế hoạch; đọc giọng văn; viết bài; dựng ảnh; soát theo bảng soát và điều không làm; lưu thành Google Doc trong thư mục Drive, mỗi bài có dòng "Trạng thái: CHỜ DUYỆT". Skill KHÔNG BAO GIỜ đăng bài.
Tạo xong thì chạy thử cho tuần đầu tiên.
```

**7b. Báo cáo tuần**

```text
Tạo skill [chu-de]-bao-cao-tuan: từ ảnh chụp số liệu tớ gửi, ghi từng bài vào Google Sheet "[CHỦ ĐỀ] - Đo lường" (ngày, thể loại, tiếp cận, bình luận, chia sẻ, lưu, tin nhắn hỏi). Viết báo cáo 5 dòng: bài tốt nhất và vì sao, bài yếu nhất và vì sao, người đọc hỏi gì, giữ một điều và bỏ một điều, thử một điều mới. Kèm 1 điều chỉnh cho lô bài tuần sau, lưu Doc cạnh lô bài để skill soạn bài đọc. Không có số liệu thì không đoán.
```

**7c. Quét bình luận (tùy chọn)**

```text
Tạo skill [chu-de]-tuong-tac: dùng Claude trong Chrome trên máy tớ, mở [TRANG ĐĂNG], kiểm đúng tài khoản của tớ trước. Quét bình luận mới ở các bài [CHỦ ĐỀ], soạn trả lời theo giọng văn của tớ. Người hỏi giá thì mời nhắn riêng. Người kể chuyện nhạy cảm, hỏi về bệnh, sức khỏe thì không trả lời công khai mà báo tớ. Gặp trang đăng nhập, CAPTCHA hay cảnh báo thì dừng ngay.
```

**7d. Hẹn giờ bài đã duyệt (tùy chọn, có rủi ro)**

```text
Tạo skill [chu-de]-dang-bai với cau-hinh.md có công tắc BẬT/TẮT. Chỉ lấy bài có dòng "Trạng thái: ĐÃ DUYỆT", chép nguyên văn, dùng tính năng hẹn giờ có sẵn của [TRANG ĐĂNG] qua Claude trong Chrome trên máy tớ. Tối đa 3 bài mỗi lần, làm từng bài, nghỉ 1-2 phút giữa hai bài, chỉ trong khung 07:00-22:00. Không tự tải video. Gặp trang đăng nhập, mã xác minh, CAPTCHA hay cảnh báo "hoạt động bất thường": dừng ngay, tự chuyển công tắc sang TẮT và báo tớ. Xong thì đổi trạng thái thành "ĐÃ HẸN GIỜ".
```

**Kết quả cần thấy**

- Trong kho có các thư mục .claude/skills/[chu-de]-lo-bai-tuan/ (SKILL.md và cau-hinh.md), [chu-de]-bao-cao-tuan/ và các skill tùy chọn.
- Lô bài tuần đầu nằm trong Drive, mỗi bài ghi "Trạng thái: CHỜ DUYỆT".

## Bước 8. Tạo trợ lý điều phối

Có nhiều skill thì khó nhớ tên. Trợ lý điều phối là một cái tên duy nhất: bạn chỉ cần gọi "Trợ lý [CHỦ ĐỀ]", nó tự chọn đúng skill.

**Làm gì**

- Gửi câu lệnh. Claude tạo một skill điều phối và một tệp agent.
- Sau khi bấm Merge, máy bạn cần kéo bản mới của kho về thì Claude trên máy mới nhận ra tên trợ lý.

**Câu lệnh mẫu**

```text
Tạo skill điều phối tro-ly-[chu-de] và tệp agent .claude/agents/tro-ly-[chu-de].md. Khi tớ nói "Trợ lý [CHỦ ĐỀ]", kèm việc hoặc không, nó chọn đúng skill: soạn lô bài, hẹn giờ, quét bình luận, báo cáo tuần. Nếu tớ chỉ gọi tên thì xem hôm nay thứ mấy, lô bài tuần này đang ở trạng thái nào, rồi báo một bảng ngắn và gợi ý việc nên làm. Thứ tự an toàn: soạn → tớ duyệt → hẹn giờ → quét bình luận → báo cáo → điều chỉnh lô sau. Không bao giờ bỏ qua bước tớ duyệt.
```

**Kết quả cần thấy**

- Gõ "Trợ lý [CHỦ ĐỀ]" là Claude báo tình trạng tuần và gợi ý việc tiếp theo.
- Tệp agent chỉ trỏ về skill điều phối, nên sửa một chỗ là đủ.

## Bước 9. Cài lịch chạy

Lịch chạy (scheduled task) giống đồng hồ hẹn giờ: đến giờ, nó mở công thức ra và làm. Nhờ vậy sáng thứ Sáu nào bạn cũng có sẵn lô bài tuần sau.

**Làm gì**

- Chạy thử skill bằng tay ít nhất một lần (đã làm ở bước 7) rồi mới cài lịch.
- Mỗi bộ một lịch riêng, đặt giờ lệch nhau.
- Skill cần Chrome trên máy bạn (quét bình luận, hẹn giờ) không chạy được bằng lịch trên đám mây: những việc đó bạn gọi trợ lý khi mở máy.

**Câu lệnh mẫu**

```text
Tạo lịch chạy tên "[CHỦ ĐỀ] - soạn lô bài thứ Sáu", chạy [8:45] sáng thứ Sáu hằng tuần theo giờ Việt Nam, bắt đầu từ [dd/mm/yyyy], gọi skill [chu-de]-lo-bai-tuan. Cho tớ biết lịch nằm ở đâu và cách tạm dừng.
```

**Kết quả cần thấy**

- Lịch chạy hiện trong dự án, có giờ chạy tiếp theo.
- Bạn biết chỗ tạm dừng lịch khi cần nghỉ.

## Bước 10. Chạy vòng một tuần

Từ đây việc của bạn chủ yếu là đọc, sửa và duyệt. Dòng "Trạng thái" trong mỗi bài là chìa khóa: chỉ bài bạn ghi ĐÃ DUYỆT mới được đi tiếp.

| Khi nào | Việc | Ai làm |
|---|---|---|
| Thứ Sáu sáng | Lịch chạy soạn lô bài tuần sau, lưu vào Drive | Claude |
| Trước trưa thứ Bảy | Đọc, sửa cho đúng giọng mình, đổi "CHỜ DUYỆT" thành "ĐÃ DUYỆT" | Bạn |
| Thứ Bảy | Hẹn giờ trên nền tảng (tự bấm, hoặc gọi trợ lý trên máy có Chrome). Reel tự đăng | Bạn |
| Mỗi tối | Quét bình luận, soạn trả lời để bạn xem | Claude, trên máy bạn |
| Thứ Hai | Gửi ảnh chụp số liệu, nhận báo cáo 5 dòng và 1 điều chỉnh | Bạn và Claude |

**Câu lệnh mẫu**

```text
Trợ lý [CHỦ ĐỀ]
```

**Kết quả cần thấy**

- Claude báo bảng: bài nào CHỜ DUYỆT, ĐÃ DUYỆT, ĐÃ HẸN GIỜ, và việc nên làm hôm nay.

## Bước 11. Đo lường và tự điều chỉnh

Không đo thì không biết bài nào chạm được người đọc. Mỗi tuần chỉ đổi một điều, để biết chắc điều gì tạo ra khác biệt.

**Làm gì**

- Mỗi bài ghi: lượt tiếp cận, bình luận, chia sẻ, lưu. Cộng thêm số tin nhắn hỏi tham gia (gắn nhãn trong hộp thư) và số người đăng ký.
- Tuần đầu là mốc nền: chỉ ghi số, chưa so sánh.
- Luật tự chỉnh gợi ý: thể loại nào 3 tuần liền dưới một nửa mức trung bình thì giảm 1 bài; trên 1,5 lần thì tăng. Câu hỏi lặp lại 2 lần thì thành bài hỏi đáp. Bài kéo nhiều tin nhắn nhất thì làm lại thành reel hoặc hình cuộn.

**Câu lệnh mẫu**

```text
Trợ lý [CHỦ ĐỀ], báo cáo tuần. (Đính kèm ảnh chụp số liệu từng bài và số tin nhắn hỏi tham gia.)
```

**Kết quả cần thấy**

- Báo cáo 5 dòng và 1 điều chỉnh, lưu cạnh lô bài.
- Lô bài thứ Sáu kế tiếp tự áp dụng điều chỉnh đó.

## Bước 12. Rút kinh nghiệm sau mỗi phiên

Mỗi buổi làm việc sinh ra điều đáng nhớ: một quyết định bạn vừa chốt, một câu bạn sửa nhiều lần, một cách làm mới. Không lưu lại thì đóng cửa sổ là mất.

**Làm gì**

- Tạo skill kết phiên một lần, sau đó cuối mỗi buổi chỉ cần gõ "kết phiên".
- Mỗi cuối tháng, nhờ Claude soát sức khỏe kho: trang mâu thuẫn, thông tin cũ, trang không ai trỏ tới.

**Câu lệnh mẫu**

```text
Tạo skill ket-phien trong kho [ten-kho]. Khi tớ gõ "kết phiên", cậu tự trả lời 5 câu: skill nào cần sửa theo điều vừa học; có việc nào lặp lại nên thành skill mới; có điều mới về tớ cần lưu (giọng văn, quyết định, điều không làm); có kiến thức mới cho wiki; có gì lỗi thời cần sửa. Câu nào không cần thì nói "không cần, vì...". Sau đó ghi nhật ký phiên và lưu lên kho. Không ghi thông tin khách hay đời tư vào kho.
```

**Kết quả cần thấy**

- Cuối mỗi buổi, Claude báo 1-2 câu: đã lưu gì, sửa skill nào.
- Các bài sau ngày càng đúng giọng bạn hơn vì kho được làm dày dần.

## Nhân bản cho chủ đề khác

1. Chép thư mục .claude/skills/[chu-de]-lo-bai-tuan/ thành tên mới, ví dụ [chu-de-moi]-lo-bai-tuan/.
2. Trong SKILL.md mới: đổi dòng name: thành tên thư mục mới, sửa dòng description: (chủ đề, câu bạn hay nói để gọi skill).
3. Sửa cau-hinh.md: chủ đề, trang đăng, kế hoạch gốc, lịch đăng, thư mục Drive, nguồn kiến thức, hashtag, bảng soát riêng. Phần còn lại của SKILL.md giữ nguyên.
4. Làm tương tự với skill hẹn giờ, báo cáo và trợ lý điều phối (đổi tên gọi, ví dụ "Trợ lý [CHỦ ĐỀ MỚI]").
5. Nhờ Claude tạo lịch chạy mới gọi skill mới, giờ lệch với lịch cũ.
6. Chạy thử một lần bằng tay, đọc lô bài, rồi mới để lịch tự chạy.

```text
Nhân bản bộ [chu-de] thành bộ mới cho [CHỦ ĐỀ MỚI] trên [TRANG ĐĂNG MỚI]. Chép các skill và trợ lý sang tên mới, chỉ sửa cau-hinh.md và dòng name/description. Liệt kê cho tớ những ô trong cau-hinh.md cần tớ điền, rồi tạo lịch chạy mới lệch giờ với lịch cũ.
```

## Rủi ro khi tự đăng lên Facebook cá nhân

**Điều đã kiểm chứng**

| Điều cần biết | Nguồn |
|---|---|
| Trang cá nhân chỉ hẹn giờ được khi bật chế độ chuyên nghiệp. | [Meta Help: "Create and schedule posts on your Page or profile in pro mode"](https://www.meta.com/help/subscriptions/1978812524283985/) |
| Công cụ bên ngoài không tự đăng thẳng lên trang cá nhân; chúng chỉ nhắc để bạn tự bấm đăng. | [SocialBee Help: "Facebook does not allow third-party tools to auto-publish directly to Personal Profiles"](https://help.socialbee.com/hc/en-us/articles/38690492097943-How-to-schedule-posts-on-a-Facebook-personal-account) |
| Meta cấm truy cập hay thu thập dữ liệu bằng phương tiện tự động khi chưa được phép. | [Meta: Automated Data Collection Terms](https://developers.facebook.com/docs/development/terms-and-policies/automated-data-collection/) |

**Có thể xảy ra**

- Tài khoản có thể bị yêu cầu xác minh, bị hạn chế tính năng hoặc bị khóa nếu nền tảng nghi là tài khoản tự động.
- Đăng nhầm bài chưa duyệt, sai chữ, mất dấu tiếng Việt, ảnh bị cắt.
- Lộ thông tin khách (tên, câu chuyện, ảnh) khi chưa xin phép.
- Giao diện Facebook đổi thì trình duyệt tự động có thể bấm nhầm nút.

**Ba mức tự động**

| Mức | Cách làm | Đánh đổi |
|---|---|---|
| An toàn nhất (khuyên dùng) | Claude soạn và dựng ảnh. Bạn tự dán bài và tự bấm hẹn giờ. | Không có rủi ro tự động. Mất vài phút mỗi bài. |
| Cân bằng | Claude hẹn giờ bằng tính năng có sẵn của Facebook, qua Chrome trên máy bạn, mỗi tuần một lần, chỉ bài ĐÃ DUYỆT, bạn ngồi xem. | Vẫn có rủi ro bị nghi tự động. Phải có công tắc TẮT và luật dừng khi có cảnh báo. |
| Không nên | Bot tự đăng từng bài đúng giờ; đăng hàng loạt; tự kết bạn, tự bình luận dạo; đưa mật khẩu cho dịch vụ bên ngoài. | Rủi ro cao cho tài khoản, dễ trái điều khoản. |

**Quy tắc an toàn nếu vẫn muốn Claude hẹn giờ**

- Không bao giờ đưa mật khẩu Facebook cho Claude hay dịch vụ ngoài. Bạn tự đăng nhập trên trình duyệt của mình.
- Claude không tự giải CAPTCHA, không nhập mã xác minh. Gặp là dừng.
- Luôn có công tắc BẬT/TẮT trong cau-hinh.md. Muốn dừng thì nói "tắt đăng bài [CHỦ ĐỀ]".
- Bài đã hẹn giờ vẫn sẽ lên dù đã tắt skill. Muốn hủy: vào Facebook, mục quản lý bài viết đã lên lịch.
- Reel và video: bạn tự đăng.

## Giữ riêng tư

- Để kho ở chế độ riêng tư. Nếu để công khai thì không ghi email, số điện thoại, link Drive riêng, tên khách, kết quả sức khỏe hay giấy tờ cá nhân vào kho.
- Cảm nhận, hình ảnh của khách chỉ dùng khi đã xin phép bằng văn bản cho đúng nơi đăng. Viết tên tắt, không ghi địa chỉ, không cận mặt trẻ em.
- Tài liệu nội bộ của tổ chức: chỉ lấy ý, viết lại bằng lời mình, không chép dài, không đăng ra ngoài.
- Không hứa kết quả chắc chắn (chữa, khỏi, hết...). Thay đổi là cảm nhận của người kể.
- Không cho Claude gửi email hay nhắn tin thay bạn khi chưa hỏi.
