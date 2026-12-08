# Bàn giao: seri POV La Mã trên X (tách từ phiên Dự án X)

Đọc hết file này rồi áp dụng: cách làm việc, luật bảo mật, công cụ, bài học. Repo: `mrsilent1993/huobao-drama`, mọi thứ của Dự án X nằm trong `content-en/`.

## Cách làm việc với anh

- Trả lời bằng tiếng Việt giọng Bắc. Gọi người dùng là "anh", xưng "em". Ngắn gọn; có so sánh thì dùng bảng.
- Anh nhắn ngắn ("ok", "làm tập 3") thì làm luôn, không hỏi lại.
- Anh chê ("chưa hay") thì viết lại hẳn, không vá.
- Anh thích hình hoành tráng, điện ảnh. Hài nhắm vào nhân vật chính, không chế giễu người xưa.
- Xong mỗi tập:
  1. Chạy bộ kiểm tra (phải ra `bad 0`).
  2. Xuất Word/PDF và prompt.
  3. Commit và push (lệnh commit và lệnh push chạy riêng).
  4. Gửi file cho anh.
  5. Tóm tắt bằng tiếng Việt.
- Báo rõ chỗ chưa chắc. Mỗi thông tin lịch sử xếp hạng nguồn: A (chắc), B (có tranh cãi hoặc ước tính), C (hư cấu, đùa).

## Luật bảo mật (nguyên văn)

- "Email và thông tin cá nhân của anh là riêng tư, không đưa ra dịch vụ ngoài."
- "Không ghi tên hay mã model AI vào commit, file, bài đăng."
- "Chỉ đẩy lên nhánh được giao; không tạo PR nếu anh không bảo."
- "Không bao giờ bảo anh dán mật khẩu, API key vào khung chat. Không dùng và không xin cookie YouTube."
- "Muse4AI: API chỉ chạy localhost, không mở tunnel, không gửi key qua chat."
- "Cài skill từ GitHub: chỉ chép file chữ, không chạy code trong repo lạ."

## Giới hạn môi trường (đã gặp)

- Không tạo được video ở đây. Anh tự làm clip trên Muse4AI hoặc Flow; em lo prompt, kiểm tra sử liệu và hậu kỳ.
- Gemini qua proxy: chỉ có giọng đọc TTS, giới hạn **10 lượt/ngày**. Tạo ảnh bị hạn mức 0; không có Veo.
- Muse không đọc được ảnh nằm trong file chữ. Ảnh tham chiếu nhân vật phải tải lên ô ảnh của Muse; mỗi tập nên có gói zip gồm ảnh và prompt từng clip.

## Bài học từ các seri trước (áp cho La Mã)

1. **Hook ở giây 0:** clip 1 vào ngay giữa sự việc, câu đầu là tình huống lạ hoặc sự thật gây sốc, không kể lại.
2. **Nhân vật nói thì phải có miếng hài:** video chỉ có lời dẫn khô thì không giữ được người xem. Mỗi clip một người nói, 10–19 từ trong khoảng 0,4–9,2 giây. Muse tự tạo giọng và khớp môi theo khối giọng cố định.
3. **Người hiện đại hỏi ngu ngơ, người xưa đáp bằng kiến thức có nguồn.** Không có người dẫn chuyện trong các tập về thời xưa.
4. **Nhịp cắt:** khoảng 2,5 giây/shot (`finish.py` tự zoom và cắt). Kết tập bằng khuôn mặt nhân vật. Gài một vật từ đầu, trả ở cuối.
5. **Không để AI viết chữ trong video.** Chữ, phụ đề và nhãn "AI-generated" đều do hậu kỳ chèn.
6. Nhân vật lịch sử thật (Trajan, Caesar…) không nói, chỉ quay lưng hoặc ở xa. Không máu, không cảnh chết, không mặt trẻ em.
7. Đăng 21h giờ Việt Nam (9h sáng miền Đông Mỹ mùa đông). Luôn ghi nhãn AI.
8. Tham khảo cấu trúc kịch bản: 12 kiểu trong `content-en/CHUOI-KIM-TU-THAP.md` và phương pháp so tập thắng/thua của Zohar Vanunu. Cả hai là hạng C, kiểm bằng số liệu thật.

## Công cụ có sẵn (`content-en/tools/`)

| Công cụ | Dùng cho |
|---|---|
| `build_pov.py` + `characters.py` | Format nhân vật nói (như Dave): kiểm tra lời, kho câu hài, hook, xuất prompt Muse |
| `finish.py` | Ghép clip Muse, phụ đề cứng, zoom cắt mỗi 2–3 giây, giữ mặt cuối tập |
| `short20.py` | Video 20 giây chỉ có hình: prompt 2 clip, lấy khung cuối clip 1, ghép kèm chữ và nhãn AI |
| `build_explainer.py` / `finish_explainer.py` | Format Tiny Engineer: phụ đề tô vàng từng chữ, gói zip cho Muse |
| `camera.py` + skill `melies-cinematic` | Ngữ pháp máy quay Melies (cỡ cảnh + chuyển động + góc + ánh sáng) |
| `voice.py`, `animatic.py` | Giọng nháp TTS và phim nháp (tốn lượt TTS) |

Mẫu tham khảo:
- Chuỗi Dave: `content-en/ep01-dave-giza/` … `ep06-dave-boat/`, file `README.md`, `NHAN-VAT-DAVE.md`, `KHO-CAU-HAI-DAVE.md`.
- Video 20 giây: `content-en/shorts/`.

## Điểm xuất phát của seri La Mã

- Đã có `content-en/shorts/roman-101/`: video 20 giây góc nhìn thứ nhất, lính lê dương năm 101 (Trajan hành quân vào Dacia), có prompt 2 clip và nguồn.
- Đã sửa sẵn các lỗi của bản gốc:
  - Centurion đi bộ, không cưỡi ngựa.
  - Ghi "20 dặm La Mã" (khoảng 18 dặm Anh).
  - Hành lý khoảng 20–40 kg (hạng B).
  - Hạn phục vụ 20 năm cộng 5 năm dự bị.
- Tránh chủ đề Thập tự chinh đánh quân Hồi giáo vì bình luận dễ phân cực.
- **Câu hỏi đầu tiên cần anh chốt** (hỏi bằng câu hỏi có lựa chọn):
  1. Format:
     - (a) nhân vật nói, có hài, như Dave;
     - (b) video hình 20 giây không lời;
     - (c) kết hợp: tập chính có nhân vật, xen video 20 giây.
  2. Nếu có nhân vật: người hiện đại xuyên không, hay một người lính La Mã hư cấu kể đời mình?
  3. Đăng tài khoản riêng hay chung với Dave.
- Gợi ý chuỗi: một ngày của lính lê dương (tuyển quân, tập luyện, hành quân, dựng trại, ăn uống, xây đường, lương bằng muối và tiền, giải ngũ), chiến dịch Dacia, xây Đấu trường Colosseum, đường La Mã, Pompeii trước ngày núi lửa.
