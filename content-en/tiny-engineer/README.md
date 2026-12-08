# Tiny Engineer: POV bên trong máy móc (X, tiếng Anh)

Một kỹ sư tí hon chui vào trong đồ vật thường ngày và báo cáo nó chạy thế nào. Hài đến từ tỉ lệ: linh kiện khổng lồ, rắc rối tí hon. Nội dung không lỗi thời, chủ đề là mọi đồ vật trong nhà.

## Nhân vật

Ảnh mẫu: `tiny-engineer-ref.webp`. Đính kèm ảnh này vào **mọi** clip Muse.

| Mục | Cố định |
|---|---|
| Mặt | Tròn, má hồng, mắt nâu to sau kính bảo hộ tròn tròng xanh, tóc đen xù |
| Đồ | Áo mưa vàng có mũ, khăn len đỏ, ủng xanh lá |
| Ba lô | Hộp máy xanh đậm có đồng hồ áp suất, ống bạc, hai ăng-ten đầu cánh quạt cam |
| Đạo cụ | Remote xám nút màu (dùng như clipboard: đọc báo cáo, chỉ, đo) |
| Giọng | Đọc nhanh, nghiêm túc như báo cáo khẩn. Giọng TTS mặc định: Fenrir |
| Phong cách hình | Tranh chì màu và mực kiểu truyện tranh thiếu nhi; trong máy vẽ cùng phong cách |

Khối mô tả tiếng Anh nằm trong `tools/build_explainer.py` (LOOK, STYLE), tự chèn vào mọi prompt.

## Chuẩn một tập

| Mục | Chuẩn | Bộ dựng tự kiểm |
|---|---|---|
| Độ dài | 40–50 giây, 130–155 từ, đọc 190 từ/phút | ✔ |
| Câu | Mỗi câu tối đa 12 từ, mỗi câu thêm một thông tin | ✔ (12 từ) |
| Hook | Nhịp 1 bắt đầu bằng "POV:", tối đa 12 từ, kèm một sự thật gây bất ngờ | ✔ |
| Nguồn | Mỗi nhịp xếp hạng A/B/C. Nhịp hạng C (câu đùa) không được có con số: chỉ đùa trên số thật | ✔ |
| Clip Muse | 5 clip **câm** × 10 giây, mỗi clip 2–4 nhịp. Không khớp môi | ✔ |
| Kết | Clip cuối kết bằng mặt kỹ sư | ✔ |
| Chữ trên hình | Không chữ, số, logo trong hình; chữ do hậu kỳ thêm | (chèn vào prompt) |

## Quy trình

1. Viết `ep.py` (mẫu: `ep01-atm/ep.py`) rồi chạy, phải ra `bad 0`:
   ```bash
   python3 content-en/tools/build_explainer.py content-en/tiny-engineer/ep01-atm/ep.py
   ```
   Lệnh này ra file bảng nhịp `.md`, `-prompts.txt` (5 prompt Muse), `-narration.txt`, `-post.txt`.
2. Làm 5 clip trên Muse (đính kèm ảnh mẫu), đặt tên `<slug>-1.mp4` … `-5.mp4` vào thư mục `clips/` của tập.
3. Hậu kỳ:
   ```bash
   python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/ep01-atm/ep.py --ambience
   ```
   - Đọc lời bằng TTS, mỗi tập một lượt, có cache, rồi chỉnh về 190 từ/phút.
   - Mỗi clip được kéo khớp với đoạn lời của nó và cắt thành shot khoảng 2,5 giây.
   - Phụ đề tô vàng từng chữ, chữ to theo nhịp ở trên, giữ mặt 1,5 giây cuối.
   - Kết quả: `<slug>-final.mp4`.

## Danh sách tập

| # | Đồ vật | Hook | Trạng thái |
|---|---|---|---|
| 1 | ATM | "POV: inside an ATM. It checks every bill before you touch it." | Kịch bản + giọng nháp, chờ clip |
| 2 | Tủ lạnh | "POV: inside your fridge. It doesn't make cold." | Kịch bản + giọng nháp, chờ clip |
| 3 | Máy giặt | "POV: inside your washing machine. Your clothes drown on purpose." | Ý tưởng |
| 4 | Lò vi sóng | "…Water molecules flip billions of times a second." (sóng ~2,45 GHz; cách nói đơn giản hóa, B) | Ý tưởng |
| 5 | Máy rửa bát | "POV: inside your dishwasher. There is no brush in here." | Ý tưởng |
| 6 | Máy nướng bánh | Phải ghi rõ độ: dây nhiệt nóng khoảng 600°C (hơn 1.000°F). "600 degrees" sẽ bị hiểu là °F | Ý tưởng |
| 7 | Điều hòa | "POV: inside your air conditioner. It's a fridge for your room." | Ý tưởng |
| 8 | Thang máy | Đối trọng nặng bằng cabin cộng khoảng 40–50% tải | Ý tưởng |
| 9 | Nồi cơm điện | Nam châm mất từ tính khi đáy nồi vượt 100°C lúc hết nước | Ý tưởng |

## Ghi chú

- Nên đăng ở tài khoản riêng, tách khỏi Dave: khán giả khác nhau, và hai series cùng mở bằng "POV:" dễ lẫn.
- Giờ đăng 21h giờ Việt Nam là 9h sáng giờ miền Đông Mỹ mùa đông, 10h sáng mùa hè (tháng 3–11).
- Nhân vật là thiết kế riêng, khác Rick the Engineer. Không bắt chước tên, câu cửa miệng hay hình của kênh đó.
