---
name: tuong-tac-facebook
description: Quét và trả lời comment trên Facebook cá nhân của Rachel Vy Pham (profile "Vy Pham (Rachel Phạm)", facebook.com/vy.pham.311), hoặc đi comment tương tác vào một danh sách link bài viết/reel Vy đưa. Dùng khi được yêu cầu "quét comment Facebook", "trả lời comment mới", "vô mấy bài này comment tương tác", hoặc khi thiết lập /loop định kỳ cho việc này. Dùng Claude trong Chrome (trình duyệt thật, đã đăng nhập sẵn) — không dùng Graph API.
---

# Tương tác Facebook cho Rachel Vy Pham — quét comment & comment tương tác theo danh sách link

> Bản điều chỉnh ngày 06/10/2026 từ skill gốc của team (viết cho tài khoản chị Hồng, nằm ở `D:\SIÊU THỊ VIETWISE\TEAM ĐÀO TẠO stvw\tuong-tac-facebook\`). Bản này chỉ dùng cho tài khoản của Vy; bản gốc giữ nguyên.

## Ba chế độ

**Chế độ A — Quét comment mới (định kỳ):** chỉ xử lý những chỗ có người **trả lời / nhắc tên / hỏi Vy** kể từ lần quét trước. Không đào lại backlog cũ đã có phản hồi (kiểm bằng "Xem N phản hồi" ngay dưới comment).

**Chế độ B — Comment tương tác theo danh sách link:** Vy gửi danh sách URL. Mở từng link, đọc nội dung, viết một comment ấm áp, cụ thể theo đúng bài đó (không dùng câu mẫu chung), rồi đăng.

**Chế độ C — Trả lời chuỗi trong một bài:** mở bài, đổi sort sang "Mới nhất", dùng `find` lấy danh sách comment kèm `ref`, bấm "Trả lời" từng comment **chưa có "Xem N phản hồi"** (bỏ qua comment của chính Vy). Đọc đúng nội dung từng người trước khi soạn; xác nhận lại URL/tiêu đề tab trước mỗi loạt reply.

## Tài khoản

- **Profile cá nhân duy nhất:** `https://www.facebook.com/vy.pham.311/` — tên hiển thị "Vy Pham (Rachel Phạm)". Không có Page riêng, không dùng Meta Business Suite.
- Giao diện Facebook của tài khoản này là **tiếng Việt**: nút "Trả lời", sort "Phù hợp nhất" / "Mới nhất", "Xem N phản hồi", trạng thái đang đăng là "Đang viết…", ô soạn ghi "Bình luận dưới tên Vy Pham".

## Chọn đúng trình duyệt & kiểm tra danh tính (bắt buộc trước khi làm)

Máy này có **2 Chrome cùng kết nối** Claude in Chrome. Ngày 06/10/2026: "Browser 1" đăng nhập Vy Pham, "Browser 2" đăng nhập tài khoản khác (Nhất Kỳ Nam). Tên/thứ tự có thể đổi, nên đừng tin tên trình duyệt:

1. `list_connected_browsers`, rồi mở `facebook.com/vy.pham.311/`.
2. Đúng tài khoản khi thấy nút **"Chỉnh sửa" / "Bảng điều khiển"** trên profile. Nếu thấy "Bạn bè" / "Nhắn tin" là đang ở tài khoản khác → `select_browser` sang trình duyệt còn lại và kiểm tra lại.
3. Nếu không trình duyệt nào đăng nhập Vy Pham, hoặc thấy nút "Đăng nhập": **dừng lại, báo Vy tự đăng nhập**. Không tự nhập mật khẩu, không đăng xuất tài khoản khác, không đổi profile sang tài khoản người khác.
4. Trước mỗi lần gõ, nhìn ô soạn phải ghi "Bình luận dưới tên Vy Pham" / avatar Vy.

## Tìm comment mới (Chế độ A)

- **Nguồn chính là trang thông báo** `https://www.facebook.com/notifications` — timeline trang cá nhân hay kẹt ở khung xám không tải thêm bài. Trang thông báo cần chờ ~8–10 giây mới hiện đủ; dùng `read_page` (filter `interactive`) để lấy link từng thông báo.
- Chỉ mở các loại thông báo: `comment_mention` / `mentions_comment` (nhắc tên Vy), `feed_comment_reply` (trả lời bình luận của Vy), bình luận trên bài của chính Vy. Bỏ qua thông báo thả cảm xúc, kỷ niệm, lời mời kết bạn, đăng nhập.
- Thông báo "X đã bày tỏ cảm xúc về bình luận của bạn … · 1 phản hồi" vẫn nên mở — có thể có reply chưa đáp.
- Bài có nhiều comment: đổi sort "Phù hợp nhất" → "Mới nhất" để không bị giấu comment.
- Comment đã có "Xem N phản hồi" bên dưới = đã được đáp, bỏ qua.
- **Không cần trả lời** khi: người bán chỉ xác nhận đơn Vy đã đặt và Vy đã like; bài người khác gắn thẻ Vy nhưng comment không ai hỏi Vy.

## Cách gõ và gửi reply

1. Bấm "Trả lời" bằng `ref` lấy từ `find` — không bấm theo toạ độ gần tên/avatar (dễ bật hover-card hoặc nhảy sang trang cá nhân người ta).
2. Ô reply tự điền sẵn @tên người đó và con trỏ nằm sau tên — gõ tiếp luôn, không xoá tag.
3. Nếu comment bị cắt "Xem thêm", bấm mở ra đọc hết trước khi soạn.
4. Chụp màn hình kiểm tra dấu tiếng Việt trước khi Enter. Nếu sai dấu: bôi đen hết rồi gõ lại toàn bộ.
5. Nhấn `Return`. Dòng "Đang viết…" có thể treo trên màn hình hơn 10 giây dù đã đăng xong — xác nhận bằng cách tải lại trang: số bình luận tăng 1 và comment kia có "Xem 1 phản hồi".

## Lỗi vặt hay gặp

- **Cửa sổ Chrome bị thu nhỏ (0 width):** `screenshot` lỗi → dùng `get_page_text` / `find` / thao tác theo `ref`.
- **`screenshot` báo "timed out… renderer may be frozen"** ngay sau `scroll_to` trong modal bài viết: chờ 3 giây rồi chụp lại, hoặc dùng `find` thay cho hình. Nếu báo "not connected" thì gọi `list_connected_browsers` rồi thử lại.
- **Modal bài viết đè lên newsfeed:** `find` có thể trả cả phần tử của feed phía sau (ví dụ 2 nút sort "Phù hợp nhất") — chọn `ref` nằm cùng dãy số với các article bình luận của bài.
- **Sort bình luận:** chọn "Tất cả bình luận" để thấy đủ; đối chiếu tổng số bình luận của bài với số bình luận gốc + số phản hồi.
- **`get_page_text` trả "No text content found":** trang chưa tải xong, chờ thêm rồi dùng `find` / `read_page`.
- **Hộp thoại "Rời khỏi trang?"** khi còn nháp dở: bấm nút rời trang ngay trên trang.
- **Cửa sổ chat Messenger tự bật:** đóng bằng nút X, không đọc, không trả lời.
- **Reel fullscreen không tải phần comment:** chờ thêm vài giây rồi chụp lại; nếu vẫn không được thì mở bài từ trang profile.
- **Link `share/p/...`, `share/v/...` ra newsfeed:** chờ 1–2 giây, bài đích thường bung ra dạng modal.
- Sau khi đóng/tạo tab hoặc đổi trình duyệt, gọi lại `tabs_context_mcp` lấy `tabId` mới.

## Giọng văn

Đọc `nhan-hieu/giong-van.md` và `nhan-hieu/tu-ngu.md` trước khi viết câu trả lời đầu tiên. Dưới đây là phần thêm riêng cho bình luận. Tham chiếu [[Định vị Nhân hiệu Rachel Vy Pham]] và [[Rachel Vy Pham]] trong `2. wiki/`.

- **Xưng hô theo cách người kia gọi Vy:** họ gọi "chị" xưng "em" → Vy gọi "em" (tránh tự xưng nhiều, khi cần thì "chị" hoặc "Vy"); họ là anh/chị lớn hơn → Vy xưng "em"; không rõ → xưng "Vy", gọi "bạn". Nhóm nhiều người: "cả nhà", "các bạn"; "chị em" chỉ dùng dưới bài dành cho phụ nữ. Không gọi "mọi người ơi".
- Ấm áp, chân thành, ngắn (1–2 câu), giọng miền Nam tự nhiên ("nha", "nhen", "ha"). Tối đa 1 emoji, không bắt buộc.
- Tinh thần: nhìn ra điểm tốt của người viết, khích lệ họ bước tiếp — không rao giảng, không "chữa lành chung chung", không chèn tagline hay lời mời mua hàng nếu họ không hỏi.
- Mỗi comment phải bắt lấy một chi tiết riêng trong lời người đó viết. Không kể chi tiết đời tư/thành tích của Vy mà wiki không có.

*(Quy tắc xưng hô trên là suy ra từ cách Vy viết trên Facebook ngày 06/10/2026, chưa được Vy xác nhận từng điểm — sửa lại khi Vy góp ý.)*

## Ranh giới an toàn

Vy đã đồng ý (06/10/2026) cho **tự đăng thẳng** nhóm an toàn: cảm ơn, khen, đồng cảm, xác nhận thông tin đơn giản. **Dừng lại, không đăng, hỏi Vy trong chat** khi comment:

- công kích, chỉ trích, tin giả nhắm vào Vy, chị Hồng, Vietwise hoặc ViBa;
- hỏi giá, chính sách, tồn kho, công dụng sản phẩm, cơ hội làm đại lý/thu nhập — trừ khi câu trả lời đã có sẵn trong wiki;
- cần quan điểm riêng của Vy mà không có căn cứ để trả lời thay;
- chạm tới tài chính, sức khoẻ/y tế cụ thể, tranh chấp cá nhân.

Không bao giờ tự làm: đặt/chốt/huỷ đơn mua hàng thay Vy, chấp nhận hay xoá lời mời kết bạn, đọc/trả lời Messenger, xoá hay sửa bình luận cũ, đổi cài đặt tài khoản.

## Chạy định kỳ (Chế độ A)

Dùng `/loop 1h <mô tả việc quét + quy tắc giọng văn + ranh giới an toàn ở trên>` — loop chỉ sống trong phiên đang mở. Nếu `CronList` đã có job cũ thì không tạo trùng, chỉ chạy lại nội dung quét ngay trong lượt hiện tại. Cuối mỗi lượt báo: đã trả lời ai (nguyên văn), bỏ qua gì, cái gì đang chờ Vy duyệt.
