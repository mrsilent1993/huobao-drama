# Bàn giao cho phiên viết kịch bản (25/12/2026)

Phiên này lo **kịch bản và prompt**. Phiên cũ ("Ghép và chỉnh video") chỉ còn ghép, thay giọng, sửa clip. Chat cũ không mang sang được; mọi quyết định còn hiệu lực nằm ở đây và ở các file được nhắc tên.

## Cách làm việc với chủ kênh

- Trả lời tiếng Việt, xưng em, gọi anh. Ngắn, dễ hiểu, không thuật ngữ. Đọc trên điện thoại.
- Anh tự tạo clip trên một site nhiều động cơ (Muse 2, Muse 2 Turbo, Veo 3.1, Grok 1.5, Gemini Omni 1.2). Site nhận **file .txt, mỗi dòng một video**, không sửa được clip đã tạo.
- Gửi file bằng công cụ gửi file, tên file ghi đúng **số tập** (ví dụ `Tap-15-...`). Chỉ gửi file cần dùng.
- Đừng nói prompt "chắc chắn đẹp" khi chưa có clip thật.

## Kênh và lịch

- Kênh "POV – Một Ngày Ở Đại Việt": lịch sử Việt Nam kể qua lính Anh Tư. TikTok, YouTube Shorts, Facebook.
- Chuỗi Lam Sơn: trailer 21h 29/12/2026, rồi 30/12/2026 đến 16/1/2027; 18 tập chính (19h), 18 tập nhỏ (12h). Xem `lam-son/LICH-DANG.md`, `lam-son/KE-HOACH-18-TAP-BAN-5.md`.
- **Số trong tên file kém số tập 1 đơn vị:** `ls-c0` là tập 1, `ls-c13` là tập 14, `ls-c14` là tập 15 (Bắn thư thay tên), `ls-c15` là tập 16 (Chi Lăng).

## Tình trạng tập chính

| Tập | Tình trạng |
|---|---|
| 1–7 | Còn kiểu cũ (2 clip × 30 giây, hơi tranh vẽ), chưa viết lại. Tập 1 đăng 30/12, gấp nhất |
| 8–13 | Bản 11: 4 clip × 15 giây, file .txt ở `lam-son/txt/` |
| 14 | Có đủ bản 8, 10, 15, 30 giây. **Anh đã tạo clip thật từ bản 5 clip × 10 giây** (`lam-son/txt-10s/`), kết quả tốt |
| 15 | Bản 5 clip × 10 giây (`lam-son/txt-10s/`, mp3 ở `lam-son/giong/tap-15-10s/`), chưa có clip thật |
| 16 | Bản 7 clip × 10 giây = 70 giây (`lam-son/txt-10s/`, mp3 ở `lam-son/giong/tap-16-70s/`), chưa có clip thật |
| 17 | Bản 7 clip × 10 giây = 70 giây (`lam-son/txt-10s/`, mp3 đủ 7 cảnh ở `lam-son/giong/tap-17-70s/`; câu dẫn dùng bản `-ban-2`) |
| 18 | Bản 7 clip × 10 giây = 70 giây (`lam-son/txt-10s/`), mp3 đủ 7 cảnh ở `lam-son/giong/tap-18-70s/` |
| Trailer | Bản 4 clip × 10 giây = 40 giây (`lam-son/txt-10s/`), chờ anh duyệt; mp3 chưa đọc |

Tập nhỏ: 26/12 anh thấy kiểu đối đáp cai đội và Anh Tư bị gượng, lặp, lệch với tập nhỏ của Như Nguyệt và Mông Cổ. Bản đề nghị mới, **chờ anh duyệt**: `lam-son/18-TAP-NHO-ANH-TU-KE.md`, riêng tập 7–18 theo bản mới hơn `lam-son/TAP-NHO-7-18-BAN-3.md` (**anh chốt 40 giây**, 4 clip × 10 giây, mỗi clip một giọng: clip 1 người dẫn, clip 2–4 Anh Tư; mẫu `tools/mau-prompt/nho-ke-10s.py`; người dẫn một câu, Anh Tư kể một việc đời lính, không nhân vật phụ cố định). Các prompt tập nhỏ 1–8 ở `lam-son/txt-10s/`, `lam-son/txt-20s/` là kiểu cũ.

**Anh chốt 25/12: mỗi tập chính 5 clip × 10 giây = 50 giây. Riêng tập 16, 17 (trận lớn) và 18 (tập cuối) 7 clip = 70 giây;** tập trận lớn khác thì hỏi anh. Mẫu tập trận: `tools/mau-prompt/tap16-10s.py`. Mẫu tập không có trận: `tools/mau-prompt/tap15-10s.py`.

## Luật viết prompt

Đọc hết `lam-son/LUAT-BAN-5.md`, quan trọng nhất là mục 6 đến 12. Mẫu mới nhất: `tools/mau-prompt/tap14-10s.py`. Tóm tắt từ 5 clip thật của tập 14:

- **Giữ:** đầu prompt ghi `WITH A CLEAR, LOUD VIETNAMESE VOICE-OVER`, cuối prompt có khối `VOICE-OVER - REQUIRED`. Muse đọc đúng tiếng Việt. Clip nào cũng phải có lời; đừng ghi "không có giọng".
- **Giữ:** khối `SCALE` cho cảnh trận: quân rất đông, hoành tráng. Không dùng cho cảnh tháo chạy.
- **Giữ:** khối `NOT A PARADE` và `PLACES` (ai ở đâu, ai không được có mặt). Clip 5 viết lại theo cách này đẹp hẳn.
- **Lỗi đã gặp, phải viết rõ để tránh:**
  - Pháo hiệu của ta lại do lính áo đỏ bắn. Ghi rõ phe nào cầm.
  - Cờ hiện hình ngôi sao vàng trên nền đỏ và chữ Hán. Ghi cờ vải trơn, cấm ngôi sao và mọi biểu tượng.
  - Cổng đang đóng lại tự mở ra. Ghi rõ "đóng, và đóng nguyên đến hết cảnh".
  - Con đỉa trong prompt không hiện. Đừng đặt câu thoại hay hook vào một chi tiết quá nhỏ.
  - Clip 3 rất tối. Ghi độ sáng ban ngày, trời xám sáng.
- Tả đúng nghĩa đen, không ẩn dụ. Hình tả đủ trước, lời để riêng ở cuối.
- Mỗi tập phải rõ: vì sao đánh, đánh thế nào, **ai thắng ai thua**.
- Vua, tướng có thật chỉ thấy từ sau lưng hoặc rất xa. Không trẻ em. Không giống Trung Hoa. Lính Minh búi tóc, không đuôi sam. Không giễu kẻ địch. Không cháy nổ, không người bay.

## Lời dẫn

- Lời 10 giây khoảng 13–21 từ; người dẫn đọc khoảng 2,7–3 từ mỗi giây.
- Đọc giọng: `python3 tools/giong_doc.py <tập>.loi.txt`, nghe kiểm bằng `--kiem` với `NGHE_MODEL=gemini-3.5-flash-lite`. Hạn mức miễn phí khoảng 10 lượt/ngày mỗi mô hình. Anh chê giọng Muse "chán", thích giọng của `giong_doc.py`, nên **luôn làm kèm mp3 cho từng clip**: phiên ghép video cần chúng.
- Đặt mp3 vào `lam-son/giong/tap-XX-10s/Canh-N.mp3`, đẩy lên git để phiên ghép video lấy.

## Lịch sử

Luôn tra nguồn trước khi viết, ghi nguồn trong file tập. Chỗ nào hư cấu phải ghi rõ. Khi đăng luôn bật nhãn AI.

## Ngoại truyện gắn link

`ngoai-truyen-co-link/`: đã có Nồi cơm cháy, Mắc võng, Con muỗi. Đang chờ anh duyệt ý tưởng mùa Tết (6/2/2027): Khay mứt, Dọn trại, Bao lì xì. Chỉ gắn sản phẩm anh dùng thật, ghi "Tiếp thị liên kết", không hứa công dụng sức khỏe, không gắn ở tập trận lớn.

## An toàn và git

- Không hỏi, không nhận mật khẩu, OTP, cookie trong chat. Không đưa thông tin cá nhân của chủ kênh ra dịch vụ ngoài. Các file `acc-*.xlsx`, `*cookie*.xlsx` là bí mật: không mở, không đưa lên git.
- Làm trên nhánh `claude/focused-hypatia-lm855k`, xong thì commit và push. Phiên ghép video cũng dùng nhánh này: bị từ chối push thì `git fetch origin claude/focused-hypatia-lm855k && git merge --no-edit FETCH_HEAD` rồi push lại, **không force-push**. Không tạo pull request khi anh chưa yêu cầu.
