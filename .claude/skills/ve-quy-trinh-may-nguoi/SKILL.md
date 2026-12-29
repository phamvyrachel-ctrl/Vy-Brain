---
name: ve-quy-trinh-may-nguoi
description: Vẽ hoặc cập nhật sơ đồ quy trình kiểu Vy đưa mẫu, xanh máy làm, cam người làm, tím nơi lưu. Dùng khi Vy nói vẽ quy trình như mẫu, vẽ quy trình cho dự án, quy trình máy với người, cập nhật sơ đồ TRE, sơ đồ Tivishow.
---

# Vẽ quy trình "máy làm, người làm, nơi lưu"

Mẫu Vy chốt ngày 29/12/2026. Xưng "tớ", gọi "Vy" (Vy xưng "chị" thì xưng "em"). Sơ đồ đã có thì sửa đúng artifact cũ, không tạo trang mới.

## Khuôn

- Đầu trang: chú giải Em làm (Claude), Người làm, Nơi lưu. Việc của một mình Vy thì ghi "Chị làm".
- Hàng đầu: khối xám, việc bắt đầu từ đâu (kế hoạch, form, bảng, tin nhắn).
- Thân đọc từ trên xuống. Bước máy: ô xanh bo góc (nền #E1F4EE, viền #0F6E56), đánh số 1, 2a, 2b. Bước người: ô cam tròn hai đầu (#FAEEDA, #85530F), ghi đúng tên người, không đánh số. Việc do phần mềm khác tự làm (Facebook tự đăng): ô xám.
- Việc song song xếp cùng hàng; mũi tên xám #888 vuông góc, tách rồi gộp.
- Gần cuối: 2 đến 3 ô tím nơi lưu (#EEEDFD, #534AB7).
- Khối cuối xám (#F0F0F0): lịch chạy theo giờ Việt Nam, điều kiện, chỗ chưa chạy thật.
- Chữ Nunito, rộng 1054px, ảnh xuất gấp đôi trở lên.
- Mỗi ô: tiêu đề là động từ, một dòng phụ ngắn.

## Làm

1. **Đọc nguồn thật trước khi vẽ:** skill vận hành, lịch chạy đang bật (lấy giờ từ lịch, không lấy từ trí nhớ), ghi nhớ dự án, sổ audit nếu có. Thiếu thì ghi THIẾU. Bước chưa chạy thử, hoặc chỉ chạy khi có người gọi, thì ghi thẳng trên hình.
2. **Trả lời 4 câu rồi mới xếp ô:** việc bắt đầu từ đâu; bước nào máy làm, lúc mấy giờ; chỗ nào phải chờ người quyết; kết quả nằm ở đâu.
3. **Vẽ:**
   - Repo vy-brain: sửa `so-do/<ten>.json` rồi chạy `python3 .claude/skills/ve-quy-trinh-may-nguoi/ve.py <json> <thư mục ra>`. Ra .html, .svg, .png; chữ tràn ô thì báo lỗi kèm câu cần rút ngắn. Sơ đồ mới: chép một tệp JSON có sẵn. `loai` là may, nguoi, luu hoặc xam; mỗi dòng trong `hang` là một hàng, nhiều ô là song song.
   - Repo vietwise-ai-agents: sửa `config/quy-trinh/so-do-may-nguoi/<ten>.json` rồi chạy `ve.py` của repo đó. Hai repo dùng hai khuôn JSON khác nhau, không chép qua lại.
   - Không có repo: tự dựng HTML với SVG theo khuôn trên.
4. **Mở ảnh xem:** chữ không tràn ô, dấu đúng, đường nối không cắt ô.
5. **Đăng .html vào link cũ** ở bảng dưới, sửa ngày `cap_nhat`. Sơ đồ mới thì tạo artifact rồi thêm một dòng vào bảng. Gửi Vy link và ảnh PNG.
6. **Lưu:** JSON vào repo; PNG và SVG có ngày trong tên vào thư mục dự án, và một bản sao lên Drive theo hiến chương (`ket-qua-agent/so-do-quy-trinh-<ten>/`).

Không đưa link Zoom, link Drive, số tiền, dữ liệu khách vào sơ đồ hay JSON (vy-brain là repo công khai).

## Sơ đồ đang dùng

| Sơ đồ | Artifact | Nguồn |
|---|---|---|
| Quy trình TRE trên Facebook | https://claude.ai/artifact/BYpdj2LSniaXV3ZMxRPHbG | vy-brain, `so-do/tre-facebook.json` |
| Quy trình một buổi Tivishow | https://claude.ai/artifact/9FXcikdJ7oTcgTQ1uZ7Amm | vietwise-ai-agents |

Lịch chạy, skill hoặc người phụ trách đổi thì sửa sơ đồ tương ứng ngay trong lần đó.
