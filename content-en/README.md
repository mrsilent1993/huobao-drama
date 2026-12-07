# Dự án X: kênh POV lịch sử tiếng Anh trên X

Short video tiếng Anh. Mỗi tập thả người xem vào một ngày ở một thời đại nổi tiếng, kể ở ngôi thứ hai ("you"), không có hội thoại.

## Chuẩn một tập

| Mục | Chuẩn | Bộ dựng tự kiểm |
|---|---|---|
| Độ dài | 6 clip × 10 giây = 60 giây | |
| Tỷ lệ khung | **16:9** (đổi được bằng `"aspect"` trong `ep.py`) | ✔ (có trong prompt) |
| Lời đọc | Giọng AI tiếng Anh (Gemini TTS, giọng Charon), ngôi thứ hai, 16–22 từ mỗi clip; giọng thật phải ≤9,5 giây mỗi clip | ✔ (`voice.py` đo giọng thật, lố dưới 12% thì tăng tốc nhẹ, lố hơn thì báo lỗi) |
| Phụ đề | Mỗi dòng ≤42 ký tự (khung 9:16 là 32), mỗi thẻ ≤2 dòng, ngắt theo câu, canh theo giọng thật | ✔ |
| 2 giây đầu | Chữ to: "POV: You're …" và năm | |
| Cuối | Cú chốt bằng con số, rồi chữ "Which era next? 👇" | |
| Sử liệu | Mỗi clip xếp A/B/C. Câu mức B, C phải có chữ rào ("around", "probably", "legend says") | ✔ (bắt buộc có mức) |
| An toàn | Không máu, không chết, không roi vọt, không mặt trẻ em, không cờ, không chữ đọc được | ✔ (chèn vào mọi prompt) |
| Nhãn | Bài đăng ghi "AI-generated historical reconstruction" | |
| Máy quay | Theo `NGU-PHAP-MAY-QUAY-EN.md`; mỗi clip một công thức Melies | ✔ (chèn luật) |

## Cách làm một tập

1. Chép `ep01-great-pyramid/ep.py` sang thư mục tập mới rồi sửa nội dung. Muốn thêm bản khung khác thì làm như `ep_9x16.py`: kế thừa `ep.py`, chỉ đổi `aspect`, bố cục và máy, đặt `vo_from` để dùng chung giọng đọc.
2. Dựng: `python3 content-en/tools/build.py content-en/<tập>/ep.py`. Phải ra `bad 0`. Bộ dựng tạo ra 4 file:
   - `<slug>.md`: bảng kịch bản cho anh duyệt
   - `<slug>-prompts.txt`: ảnh khung đầu và prompt video cho Muse
   - `<slug>.srt`: phụ đề theo thời lượng ước tính
   - `<slug>-post.txt`: bài đăng X
3. Giọng đọc: `python3 content-en/tools/voice.py content-en/<tập>/ep.py`. Lệnh này tạo `vo/<slug>-vo.wav` (đúng 60 giây, câu nào cũng vào ở giây 0,3 của clip mình) và `vo/<slug>-vo.srt` (phụ đề canh theo giọng thật, dùng file này khi ghép).
4. Phim nháp: `python3 content-en/tools/animatic.py content-en/<tập>/ep.py`. Lệnh này tạo `<slug>-animatic-16x9.mp4` để duyệt nhịp, chữ và bố cục. Nếu có ảnh `frames/<slug>-scene-<K>.png`, phim nháp dùng ảnh đó làm nền và đẩy máy chậm vào.
5. Muse đặt tên file `<slug>-1..6.mp4`. Ghép 6 clip, đặt `vo.wav` lên, đốt phụ đề `vo.srt`, rồi đăng.

> Ảnh khung đầu: mô hình ảnh Gemini trên key hiện tại đang ở gói miễn phí, hạn mức 0, nên chưa tạo được. Anh tạo trong Muse từ `-prompts.txt` (phần "Start frames"), hoặc nâng gói Gemini rồi em tạo được.

## Danh sách tập

| # | Thời đại | Trạng thái |
|---|---|---|
| 1 | Xây Đại Kim tự tháp, khoảng 2560 TCN | Có hai bản: 16:9 (`ep.py`) và 9:16 (`ep_9x16.py`, dùng chung giọng đọc). Mỗi bản có kịch bản, prompt, phim nháp. Chờ anh duyệt và tạo clip Muse |
| 2 | La Mã, Colosseum khai trương năm 80 | Gợi ý |
| 3 | Đế quốc Mông Cổ, trạm ngựa Yam | Gợi ý |
| 4 | Viking | Gợi ý |
| 5 | Nhật Bản thời Edo | Gợi ý |
| 6 | Venice thời Phục Hưng | Gợi ý |
| 7 | Con đường tơ lụa | Gợi ý |
| 8 | Aztec ở Tenochtitlan | Gợi ý |
| 9 | London thời Victoria | Gợi ý |
| 10 | Đại Việt thời Lý | Gợi ý |
