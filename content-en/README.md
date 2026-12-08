# Dự án X: kênh POV xuyên không tiếng Anh trên X

> **TẠM DỪNG (08/12/2026):** chuỗi Dave dừng, giữ nguyên file để dùng lại khi cần. Series đang làm: **Tiny Engineer** (`tiny-engineer/README.md`).

Short video tiếng Anh. **Dave**, một anh shipper người Mỹ, đi tắt khi giao đơn rồi tỉnh dậy ở các thời đại nổi tiếng. Mỗi clip một người nói thẳng vào máy, hài nhắm vào chính Dave, kiến thức lịch sử có nguồn. Cách làm giống kênh Anh Tư. Nhân vật xem ở `NHAN-VAT-DAVE.md`, kho câu hài ở `KHO-CAU-HAI-DAVE.md`.

## Chuẩn một tập

| Mục | Chuẩn | Bộ dựng tự kiểm |
|---|---|---|
| Độ dài | 6 clip × 10 giây = 60 giây | |
| Tỷ lệ khung | **9:16** (đổi được bằng `"aspect"` trong `ep.py`) | ✔ (có trong prompt) |
| Lời | Mỗi clip **một người nói** trong khoảng 0,4–9,2 giây, 10–19 từ tiếng Anh. Muse tạo giọng và khớp môi theo khối giọng cố định | ✔ |
| Người nói | Dave nói ít nhất 3 clip; người thời đó (hư cấu, không tên, khai trong `cast`) đáp câu hỏi ngu ngơ của Dave bằng kiến thức có nguồn. **Tập về thời xưa không có người dẫn chuyện**; tập intro tối đa một clip | ✔ |
| Hài | Nhắm vào Dave, lấy từ kho câu hài, không lặp giữa các tập. **Mỗi clip phải có câu hài hoặc một sự thật hạng A/B**; tối đa một clip chỉ để dẫn truyện (`plot`) | ✔ |
| Nhân vật thật | Không nói; chỉ quay lưng hoặc ở xa | |
| Nhịp dựng | `finish.py` cắt mỗi clip thành 3–4 shot bằng zoom số (1,2–3,2 giây/shot); kết bằng mặt Dave giữ 1,5 giây dưới chữ cuối | ✔ (tự động) |
| Phụ đề | Mỗi dòng ≤32 ký tự (16:9 là 42), mỗi thẻ ≤2 dòng | ✔ |
| **Hook giây 0** | Clip 1 là Dave nói câu hài, **đang ở giữa sự việc** (đang kéo đá, đang đứng giữa sa mạc), không kể lại. Chữ to 2 giây đầu dạng "POV: …" | ✔ (clip 1) |
| Cuối | Dave chấm sao, rồi chữ "Where should Dave wake up next? 👇" | |
| Sử liệu | Mỗi clip xếp A/B/C; lời thoại hư cấu ghi C | ✔ |
| An toàn | Không máu, không thương tích, không roi vọt, không cảnh chết, không mặt trẻ em, không cờ, không chữ trên hình; không đồ hiện đại ngoài bộ đồ của Dave | ✔ (chèn vào mọi prompt) |
| Nhãn | Bài đăng ghi "AI-generated historical comedy" | |
| Máy quay | Theo `NGU-PHAP-MAY-QUAY-EN.md`, mỗi clip một công thức Melies | ✔ (chèn luật) |

## Cách làm một tập

1. Tạo `dave_ref.png` **một lần** trong Muse bằng prompt "Dave reference photo" ở đầu file `-prompts.txt`.
2. Chép `ep01-dave-giza/ep.py` sang thư mục tập mới rồi sửa nội dung. Câu hài dùng xong thì ghi tên tập vào kho.
3. Dựng: `python3 content-en/tools/build_pov.py content-en/<tập>/ep.py`. Phải ra `bad 0`. Bộ dựng tạo ra:
   - `<slug>.md`: bảng kịch bản cùng mọi prompt, cho anh duyệt
   - `<slug>-prompts.txt`: prompt cho Muse (ảnh mẫu Dave, ảnh khung đầu, 6 clip)
   - `<slug>.srt`: phụ đề
   - `<slug>-post.txt`: bài đăng X
4. Phim nháp (không bắt buộc): `voice.py` rồi `animatic.py`, cùng tham số. Ra bản nháp có giọng TTS riêng cho từng người, để duyệt nhịp và chữ. Giọng thật là do Muse tạo.
5. Tạo 6 clip trong Muse, đặt tên `<slug>-1.mp4` … `<slug>-6.mp4`. Clip nào có Dave thì đính kèm `dave_ref.png`.
6. **Lồng phụ đề (em làm cho anh, mọi tập):** anh gửi 6 clip vào chat, hoặc bỏ vào `content-en/<tập>/clips/`. Em chạy `python3 content-en/tools/finish.py content-en/<tập>/ep.py`. Lệnh này:
   - nối 6 clip bằng cắt thẳng, giữ nguyên giọng Muse
   - đốt phụ đề, mỗi câu canh theo lúc nhân vật thật sự nói trong clip (dò từ âm thanh của clip; dò không được thì dùng khoảng 0,4–9,2 giây)
   - chèn chữ mở đầu và chữ kết
   - ra `<slug>-final.mp4` để đăng, kèm `<slug>-final.srt` nếu anh muốn tải phụ đề riêng lên X

   Xong em đẩy lên nhánh và gửi file cho anh.

> Ảnh khung đầu: mô hình ảnh Gemini trên key hiện tại đang ở gói miễn phí, hạn mức 0, nên em chưa tạo được. Anh tạo trong Muse.

## Danh sách tập

| # | Thời đại | Trạng thái |
|---|---|---|
| 0 | Intro: Dave là ai, vì sao xuyên không (`ep00-dave-intro`) | Viết lại: mở bằng cảnh sa mạc rồi kể lại, chờ anh duyệt |
| 1 | Ngày 1: kéo đá trên dốc (`ep01-dave-giza`) | Viết lại: hook thang máy, Dave hỏi, người xưa đáp; chờ anh duyệt |
| 2 | Ngày 2: thợ làm bánh (`ep02-dave-bakery`) | Bản nháp 9:16, chờ anh duyệt |
| 3 | Ngày 3: thợ nấu bia (`ep03-dave-brewery`) | Bản nháp 9:16, chờ anh duyệt |
| 4 | Ngày 4: thợ mỏ đá (`ep04-dave-quarry`) | Bản nháp 9:16, chờ anh duyệt |
| 5 | Ngày 5: thổi lửa xưởng đồng (`ep05-dave-copper`) | Bản nháp 9:16, chờ anh duyệt |
| 6 | Ngày 6: thuyền chở đá Tura (`ep06-dave-boat`) | Bản nháp 9:16, chờ anh duyệt |
| 7–12 | Chuỗi 12 ngày, mỗi ngày một việc: mỏ đá, mài đục đồng, thuyền chở đá Tura, dắt bò, trộn vữa, phụ thư lại, đo hướng bắc, đánh bóng đá ốp, ngày cuối. Xem `CHUOI-KIM-TU-THAP.md` | Kế hoạch, chờ anh chốt |
| sau | La Mã, Mông Cổ, Viking, Edo, Venice, Con đường tơ lụa, Aztec, London thời Victoria, Đại Việt thời Lý | Gợi ý |

Bản cũ kiểu dẫn chuyện không nhân vật (`ep01-great-pyramid/`, có bản 16:9 và 9:16) em để lại tham khảo, kênh không dùng nữa. Công cụ của kiểu cũ là `build.py`.
