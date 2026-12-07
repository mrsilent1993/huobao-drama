# Dự án X: kênh POV lịch sử tiếng Anh trên X

Short video tiếng Anh. Mỗi tập thả người xem vào một ngày ở một thời đại nổi tiếng, kể ở ngôi thứ hai ("you"), không có hội thoại.

## Chuẩn một tập

| Mục | Chuẩn | Bộ dựng tự kiểm |
|---|---|---|
| Độ dài | 6 clip × 10 giây = 60 giây | |
| Tỷ lệ khung | 9:16 | ✔ (có trong prompt) |
| Lời đọc | Giọng AI tiếng Anh, ngôi thứ hai, 18–25 từ mỗi clip, tối đa 2,6 từ/giây | ✔ |
| Phụ đề | Mỗi dòng ≤32 ký tự, mỗi thẻ ≤2 dòng, ngắt theo câu | ✔ |
| 2 giây đầu | Chữ to: "POV: You're …" và năm | |
| Cuối | Cú chốt bằng con số, rồi chữ "Which era next? 👇" | |
| Sử liệu | Mỗi clip xếp A/B/C. Câu mức B, C phải có chữ rào ("around", "probably", "legend says") | ✔ (bắt buộc có mức) |
| An toàn | Không máu, không chết, không roi vọt, không mặt trẻ em, không cờ, không chữ đọc được | ✔ (chèn vào mọi prompt) |
| Nhãn | Bài đăng ghi "AI-generated historical reconstruction" | |
| Máy quay | Theo `NGU-PHAP-MAY-QUAY-EN.md` | ✔ (chèn luật) |

## Cách làm một tập

1. Chép `ep01-great-pyramid/ep.py` sang thư mục tập mới rồi sửa nội dung.
2. Dựng: `python3 content-en/tools/build.py content-en/<tập>/ep.py`. Phải ra `bad 0`.
3. Bộ dựng tạo ra 4 file:
   - `<slug>.md`: bảng kịch bản cho anh duyệt
   - `<slug>-prompts.txt`: ảnh khung đầu và prompt video cho Muse
   - `<slug>.srt`: phụ đề
   - `<slug>-post.txt`: bài đăng X
4. Muse đặt tên file `<slug>-1..6.mp4`. Lồng giọng đọc, ghép phụ đề, rồi đăng.

## Danh sách tập

| # | Thời đại | Trạng thái |
|---|---|---|
| 1 | Xây Đại Kim tự tháp, khoảng 2560 TCN | Bản nháp, chờ anh duyệt |
| 2 | La Mã, Colosseum khai trương năm 80 | Gợi ý |
| 3 | Đế quốc Mông Cổ, trạm ngựa Yam | Gợi ý |
| 4 | Viking | Gợi ý |
| 5 | Nhật Bản thời Edo | Gợi ý |
| 6 | Venice thời Phục Hưng | Gợi ý |
| 7 | Con đường tơ lụa | Gợi ý |
| 8 | Aztec ở Tenochtitlan | Gợi ý |
| 9 | London thời Victoria | Gợi ý |
| 10 | Đại Việt thời Lý | Gợi ý |
