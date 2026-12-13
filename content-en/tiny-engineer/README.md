# Tiny Engineer: POV bên trong máy móc (X, tiếng Anh)

Một kỹ sư tí hon chui vào trong đồ vật thường ngày và báo cáo nó chạy thế nào. Hài đến từ tỉ lệ: linh kiện khổng lồ, rắc rối tí hon. Nội dung không lỗi thời, chủ đề là mọi đồ vật trong nhà.

## Nhân vật

Ảnh mẫu: `tiny-engineer-ref.png`. Đính kèm ảnh này vào **mọi** clip Muse.

| Mục | Cố định |
|---|---|
| Mặt | Tròn, má hồng, mắt nâu to sau kính bảo hộ tròn tròng xanh, tóc đen xù |
| Đồ | Áo mưa vàng có mũ, khăn len đỏ, ủng xanh lá |
| Ba lô | Hộp máy xanh đậm có đồng hồ áp suất, ống bạc, hai ăng-ten đầu cánh quạt cam |
| Đạo cụ | Remote xám nút màu (dùng như clipboard: đọc báo cáo, chỉ, đo) |
| Giọng | Cao, chí chóe, nói nhanh, nghiêm túc như báo cáo khẩn, nhấn mạnh câu chốt. Muse tạo trong clip; giọng nháp TTS: Fenrir |
| Phong cách hình | Tranh chì màu và mực kiểu truyện tranh thiếu nhi; trong máy vẽ cùng phong cách |

Khối mô tả tiếng Anh nằm trong `tools/build_explainer.py` (LOOK, STYLE), tự chèn vào mọi prompt.

## Chuẩn một tập

| Mục | Chuẩn | Bộ dựng tự kiểm |
|---|---|---|
| Độ dài | 5–6 clip × 10 giây (50–60 giây) | ✔ |
| Giọng | **Kỹ sư tự nói vào máy trong mọi clip.** Muse tạo giọng và khớp môi theo khối giọng cố định: giọng cậu bé cao, chí chóe, nói nhanh, nghiêm túc như báo cáo khẩn, nhấn mạnh câu chốt | ✔ (chèn vào prompt) |
| Lời mỗi clip | 10–19 từ, nói trong khoảng 0,4–9,2 giây; mỗi câu tối đa 12 từ | ✔ |
| Hài | **Mỗi câu thoại phải có một miếng hài** (ghi ở trường `gag`): kỹ sư lầy, kịch, tự thương mình. Câu đùa hạng C không được có con số | ✔ |
| Hook | Clip 1 bắt đầu bằng "POV:" và có sự thật gây bất ngờ ngay câu đầu | ✔ |
| Nguồn | Mỗi clip xếp hạng A/B/C | ✔ |
| Kết | Clip cuối kết bằng mặt kỹ sư; hậu kỳ giữ thêm 1,5 giây | ✔ |
| Chữ trên hình | Không chữ, số, logo trong hình; chữ do hậu kỳ thêm | (chèn vào prompt) |

## Quy trình

1. Viết `ep.py` (mẫu: `ep01-atm/ep.py`) rồi chạy, phải ra `bad 0`:
   ```bash
   python3 content-en/tools/build_explainer.py content-en/tiny-engineer/ep01-atm/ep.py
   ```
   Lệnh này ra bảng clip `.md`, `-prompts.txt`, `-lines.txt` (lời thoại), `-post.txt` và gói `-muse.zip` (ảnh nhân vật + prompt từng clip).
2. Nghe thử miếng hài trước khi làm clip (1 lượt TTS mỗi tập):
   ```bash
   python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/ep01-atm/ep.py --draft-voice
   ```
3. Làm clip trên Muse: tải `tiny-engineer-ref.png` lên ô ảnh tham chiếu, dán `clip-N.txt`. Đặt tên `<slug>-1.mp4` … vào thư mục `clips/` của tập.
   - Có clip rồi thì kiểm tra trước khi ghép: `python3 content-en/tools/check_clips.py content-en/tiny-engineer/<tập>/ep.py`. Lệnh in kích thước và độ dài từng clip, rồi tạo `<slug>-kiem-tra.jpg`: mỗi hàng một clip, cột đầu là ảnh nhân vật, sau đó là khung ở giây 1, 5, 9. Clip nào mặt hoặc màu áo lệch so với ảnh mẫu thì làm lại clip đó.
4. Hậu kỳ:
   ```bash
   python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/ep01-atm/ep.py
   ```
   - Giữ giọng Muse trong clip.
   - Phụ đề tô vàng đúng chữ đang nói.
   - Chữ to: hook hiện ngay từ đầu, các chữ khác hiện cùng câu chốt, không lộ trước.
   - Cắt shot khoảng 2,5 giây, giữ mặt 1,5 giây cuối.
   - Kết quả: `<slug>-final.mp4`.

## Danh sách tập

| # | Đồ vật | Hook | Trạng thái |
|---|---|---|---|
| 1 | ATM | "POV: I live inside an ATM. My job? Checking every bill before you touch it." | Kịch bản + giọng nháp, chờ clip |
| 2 | Tủ lạnh | "POV: I'm inside your fridge. Bad news. It doesn't make cold. It steals heat." | Kịch bản + giọng nháp, chờ clip |
| 3 | Máy giặt | "POV: I'm inside your washing machine. Your clothes drown on purpose. So do I." | Kịch bản + giọng nháp, chờ clip |
| 4 | Lò vi sóng | "POV: I'm inside your microwave. It shakes water molecules billions of times a second." | Kịch bản + giọng nháp, chờ clip |
| 5 | Máy rửa bát | "POV: I'm inside your dishwasher. Bad news. There's no brush in here. Never was." | Kịch bản + giọng nháp, chờ clip |
| 6 | Máy nướng bánh | "POV: I live inside your toaster. Someone just pushed the lever down. Again." | Kịch bản + giọng nháp, chờ clip |
| 7 | Điều hòa | "POV: I'm inside your air conditioner. Plot twist. It's a fridge for your room." | Kịch bản + giọng nháp, chờ clip |
| 8 | Thang máy | "POV: I live on top of your elevator. The view is great. The commute is vertical." | Kịch bản + giọng nháp, chờ clip |
| 9 | Nồi cơm điện | "POV: I'm inside your rice cooker. This rice is about to drink the whole lake." | Kịch bản + giọng nháp, chờ clip |
| 10 | Robot hút bụi | "POV: I'm the pilot of your robot vacuum. It doesn't need a pilot. Nobody hired me." | Kịch bản + giọng nháp, chờ clip |
| 11 | Chuông báo khói | "POV: I live inside your smoke alarm. My job is screaming. I'm very good at it." | Kịch bản + giọng nháp, chờ clip |
| 12+ | Ý tưởng tiếp | Máy pha cà phê, ấm siêu tốc, máy bán hàng tự động, cầu thang cuốn, bóng đèn LED | Ý tưởng |

## Ghi chú

- Tham khảo bài @half_of_snow (13/12/2026, 8 repo skill cho Muse). Chỉ đọc chữ, không cài, không chạy:
  - Lấy từ `masonmosen/muse-video-prompt-skill`: mốc thời gian cho từng câu thoại trong prompt (TIMELINE), luật "không trôi mặt" ghi rõ màu từng món đồ, kiểm tra khung hình sau mỗi clip (`check_clips.py` em tự viết).
  - Lấy từ `peichh/motion-muse`, bảng kiểm "bớt vẻ AI rẻ tiền" trước khi đăng: không shot nào đứng im quá 1 giây (trừ 1,5 giây giữ mặt cuối); độ dài shot khác nhau; chữ đọc được trên điện thoại; xem lại một lượt đủ tiếng, chỗ nào thấy giống mẫu có sẵn thì sửa.
  - Không cài `motion-muse`: nó chạy nhiều script, cài Node/Chrome và gọi dịch vụ ngoài. Các repo còn lại của tài khoản lạ: chưa đọc, không cài.
- Áp dụng tài liệu tham khảo 12/12/2026 (`../tham-khao/`):
  - Phong cách: dòng STYLE viết lại theo cách tách 5 phần của HaileyAILabs (phong cách 01): chất liệu bột màu + chì màu, bảng màu khóa theo đồ của cậu kỹ sư, danh sách cấm. Tập 1–5 chưa làm clip nên đổi lúc này không lệch series.
  - Nhịp cắt 3–4 giây: giữ cú máy liền trong Muse (cậu nói liên tục, cắt cứng trong clip dễ hỏng khẩu hình), `finish_explainer.py` tự punch-in ở đầu mỗi câu, khoảng 2,5 giây một nhịp.
  - Tiền đề leo thang + đồ quen thuộc: series đã dựa trên đồ gia dụng ai cũng có; mỗi tập mới nên cho tình cảnh của cậu tệ dần đến clip cuối.
  - Không áp: "lỗi máy quay thật" (Arri, film grain) chỉ dành cho kênh tả thực; Tiny Engineer là tranh vẽ.
- Bài đăng (theo phân tích Grok bot 12/2026, hạng B/C): không hashtag (tối đa 1), kết bằng một câu hỏi để kéo reply, giữ nhãn "AI-generated". Trả lời bình luận trong 60 phút đầu: reply và thời gian xem là tín hiệu mạnh nhất. `build_explainer.py` tự kiểm hai điều đầu.
- Nên đăng ở tài khoản riêng, tách khỏi Dave: khán giả khác nhau, và hai series cùng mở bằng "POV:" dễ lẫn.
- Giờ đăng 21h giờ Việt Nam là 9h sáng giờ miền Đông Mỹ mùa đông, 10h sáng mùa hè (tháng 3–11).
- Nhân vật là thiết kế riêng, khác Rick the Engineer. Không bắt chước tên, câu cửa miệng hay hình của kênh đó.
