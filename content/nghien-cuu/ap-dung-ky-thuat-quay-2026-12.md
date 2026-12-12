# Áp dụng 3 báo cáo kỹ thuật quay (Reddit, X, GitHub, ngày 12/12/2026) cho kênh

Báo cáo gốc nằm cùng thư mục:
- `bao-cao-reddit-quay-phim-2026-12-12.md`
- `bao-cao-x-quay-phim-2026-12-12.md`
- `bao-cao-github-quay-phim-2026-12-12.md`

Mỗi kỹ thuật bên dưới được đối chiếu với số liệu Page tuần 05–11/12 (`so-lieu-dang-bai.md`).

## 1. Số liệu của mình khớp với các báo cáo ở đâu

| Báo cáo nói | Page mình thấy |
|---|---|
| Reddit #1, phân tích 331 bài: video "trông như phim" có điểm trung vị thấp hơn hẳn. Bài thắng có **tiền đề lặp lại và độ phi lý tăng dần**, cộng thêm **thứ quen thuộc nhận ra ngay**. | Tập nhỏ hài theo 4 nhịp (gieo, đẩy, lật, chốt), có cái nồi, con trâu: xem trung bình 48–55%. Tập lớn kiểu trailer điện ảnh như c5, c6: 26–30%. |
| Bài thắng cắt cảnh khoảng **4 giây một lần**, bài thua giữ một khung 6 giây trở lên. | Tập lớn của mình mỗi clip là một cú máy liền 10 giây. |
| Hook phải là một tiền đề, không phải vẻ đẹp. | c1 "Ngồi yên đợi giặc?" và c3 "42 ngày" vẫn kéo view. c6 "Chi Lăng, đường đến sông" rơi. |

**Kết luận:** việc nên sửa trước tiên là **kịch bản và nhịp cắt của tập lớn**, chưa phải độ đẹp của hình.

## 2. Năm thay đổi nên áp dụng ngay

### 2.1. Tập lớn có lõi là một tiền đề leo thang, không xếp cảnh đẹp theo trình tự

- Mỗi tập lớn chọn **một câu nghịch lý** làm xương sống. Các clip lần lượt đẩy nó lên cao hơn, giống cách tập nhỏ đang làm.
- Ví dụ c10 Giảng hòa có thể đi theo mạch: "Đang thắng → lại xin hòa → giặc tưởng mình yếu → hóa ra là để giữ dân".
- Cái nồi, con trâu, con chó là **thứ quen thuộc**, cài vào cả tập lớn chứ không chỉ tập nhỏ. Bản Ung Châu làm lại có điệu hát chạy xuyên suốt là đúng hướng này.

### 2.2. Cắt nhịp khoảng 3–4 giây

- Clip 10 giây chia 3 nhịp như hiện nay vẫn ổn. Nhưng mỗi nhịp nên là **một cú cắt cứng** (hard cut) đổi góc máy, không phải một cú máy liền.
- Cách viết theo mẫu PJ Ace (X #2): `Multi-shot sequence with hard cuts: Shot 1 0–3s … Shot 2 3–7s … Shot 3 7–10s`.
- **Giữ cú máy liền** cho: cảnh cẩu lên kết tập, cảnh time-lapse, và clip nối khung cuối của tập nhỏ.

### 2.3. Khóa nhân vật bằng character sheet 6 góc

- Hiện mình chỉ có một ảnh `anh_tu_ref.png` chụp chính diện.
- Theo X #4, X #6 và Reddit #4, ảnh mẫu tốt hơn là **sheet 6 góc**: toàn thân trước, ngang, sau và cận mặt trước, ngang, sau.
- Prompt tạo sheet ở mục 3 bên dưới.
- Mỗi clip đính kèm sheet (hoặc ảnh cắt từ sheet) thay cho ảnh đơn.

### 2.4. Không nối khung cuối mãi

- Reddit có cảnh báo: sai số dồn qua từng lần nối, đến clip 3–4 mặt nhân vật sẽ trôi.
- Tập nhỏ 4 clip nối liền vẫn được, nhưng **mỗi clip vẫn phải đính kèm ảnh mẫu Anh Tư** để kéo mặt về đúng. Script `tools/useapi_muse.py` đã làm vậy khi file tập có ghi đính kèm.
- Không nối quá 4 clip liền nhau.

### 2.5. Thêm "lỗi máy quay thật" vào dòng Style

- Thay chữ "cinematic" chung chung bằng: `shot on Arri Alexa 35, 35mm film grain, slight handheld micro-shake, natural highlight roll-off, real skin texture, slightly desaturated` (Reddit, X #5, X #8).
- Không thêm vào tập dùng phong cách tranh dân gian (ví dụ "Về nhà ăn Tết").

## 3. Prompt character sheet Anh Tư

Lưu thành `nhan-vat/anh_tu_sheet.png`. Đính kèm `anh_tu_ref.png` khi tạo để giữ đúng mặt.

```
Character reference sheet, 16:9, six panels on a plain light-grey studio background with even soft light, no shadows on the background. The SAME man as the attached reference photo in every panel, 100% identical face, hair, build and costume: a lean Vietnamese man around 30, deeply tanned, small topknot above a faded brown cloth headband, thin mustache, black-lacquered teeth, thin scar near his eyebrow, coarse dark-brown long-sleeved cotton tunic with a brown sash, loose black trousers, barefoot. Top row: full body front view, full body side view (facing left), full body back view, standing relaxed, arms at his sides. Bottom row: head-and-shoulders close-up front, close-up side profile, close-up back of the head showing the topknot and headband. Photorealistic, real skin texture with pores, natural fabric wrinkles, 35mm film look, neutral color, high resolution, sharp focus. No text, no labels, no watermark, no props, no other people.
```

**Biến thể theo thời:** giữ nguyên câu "SAME man… identical face", chỉ đổi phần trang phục.
- **Tây Sơn:** khăn đỏ quấn đầu, áo vải đỏ sẫm.
- **Lý, Trần:** giữ như prompt trên.

Mỗi thời lưu một sheet riêng, ví dụ `anh_tu_sheet_tay_son.png`.

## 4. Nên đọc thêm (chỉ đọc, không tải hay chạy code)

| Nguồn | Dùng vào việc |
|---|---|
| `showheyohtaki/motion-prompt` (X #1) | Từ điển 192 tên chuyển động máy quay, đối chiếu với `NGU-PHAP-MAY-QUAY-MUSE.md` |
| `ai-boost/awesome-prompts`, file `prompts/video_gen_prompting.txt` | Từ vựng shot, nguyên tắc một chuyển động máy cộng một hành động mỗi shot |
| `JuneYaooo/rea-video` | Ý tưởng phân tích ngược một video viral theo từng shot, có thể tự làm thủ công |
| `jijiutong/ai-visual-director` | 8 phương pháp giữ nhân vật nhất quán, 7 phương pháp giữ bối cảnh nhất quán |

**Không nên áp:**
- Mẹo Veo "dùng dấu hai chấm thay ngoặc kép cho thoại" chỉ đúng với Veo. Muse đang đọc đúng thoại trong ngoặc kép thì giữ nguyên.
- Các banner tài trợ API trong repo: không đăng ký theo.
