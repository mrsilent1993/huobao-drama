# Bàn giao session (07/12/2026)

File này gom những gì Claude đã học khi làm với anh trong session kênh **POV – Một Ngày Ở Đại Việt**. Dùng để mở một session mới, cùng dự án này hoặc dự án khác, mà không phải dặn lại từ đầu.

Nhánh git: `claude/focused-hypatia-lm855k` của repo `mrsilent1993/huobao-drama`, thư mục `content/`.

---

## 0. Đoạn dán vào đầu session mới

**Nếu session mới vẫn mở repo này** (chọn đúng nhánh trên):

```
Đọc content/BAN-GIAO-SESSION.md trước, rồi content/TIEU-CHUAN-KICH-BAN.md và content/NGU-PHAP-MAY-QUAY-MUSE.md.
Làm việc với anh bằng tiếng Việt, giọng Bắc, gọi "anh", xưng "em". Giữ đúng các luật trong 3 file đó.
Dự án lần này: <anh ghi dự án mới ở đây>.
```

**Nếu session mới là repo khác hoặc không có repo:** tải file này lên (hoặc dán nội dung), kèm câu:

```
Đây là file bàn giao từ session trước. Áp dụng phần "Cách làm việc với anh", "Luật bảo mật" và các luật chung phù hợp. Dự án mới: <...>.
```

---

## 1. Cách làm việc với anh

- Trả lời **tiếng Việt**, ngắn gọn, có bảng khi so sánh. Gọi "anh", xưng "em".
- Anh nhắn rất ngắn ("ok", "làm tập 9", "chưa hay, viết lại"). Hiểu theo ngữ cảnh gần nhất và **làm luôn**, không hỏi lại những việc đã rõ.
- Khi anh chê ("chưa hay", "chưa hoành tráng"), **viết lại hẳn**, đừng vá nhẹ.
- Anh thích **hình hoành tráng, điện ảnh**, và hài **nhắm vào chính nhân vật Anh Tư**.
- Mỗi tập xong: kiểm tra, xuất Word/PDF/prompt, đẩy git, **gửi file cho anh**, rồi tóm tắt bằng tiếng Việt.
- **Cách gửi (anh dặn 09/12):** mỗi ngày gửi **2 file .md riêng**, một tập lớn và một tập nhỏ. Không gửi zip, không gửi kèm PDF.
- Nói rõ chỗ chưa chắc (ngày tháng, sử liệu xếp A/B), không bịa.
- Trước khi gợi ý chủ đề mới: **rà kho `content/` xem đã làm chưa** (ví dụ Quang Trung, Tây Sơn, Tết Kỷ Dậu đã làm rồi).

## 2. Luật bảo mật (giữ nguyên ở mọi dự án)

- Email và thông tin cá nhân của anh là riêng tư, không đưa ra dịch vụ ngoài.
- Không ghi tên hay mã model AI vào commit, file, bài đăng.
- Chỉ đẩy lên nhánh được giao; không tạo PR nếu anh không bảo.
- Không bao giờ bảo anh dán mật khẩu, API key vào khung chat. Không dùng và không xin cookie YouTube.
- Muse4AI: API chỉ chạy localhost, không mở tunnel, không gửi key qua chat.
- Cài skill từ GitHub: chỉ chép file chữ, không chạy code trong repo lạ.

## 3. Kênh và nhân vật

- Kênh **POV – Một Ngày Ở Đại Việt**: lịch sử Việt qua mắt lính thường **Anh Tư**. Anh Tư xưng "em"; cai đội gọi "mày", xưng "tao".
- Giọng **Bắc**, thuần Việt. Hài nhắm vào Anh Tư. Câu hài lấy từ `kho-cau-hai-anh-tu.md`, không lặp câu giữa các tập.
- Tướng thật chỉ xuất hiện **quay lưng hoặc ở xa**. Vua ở xa, mờ. Nhân vật triều Tống không tên, hư cấu, thể hiện tôn trọng.
- **Không có:** cờ, máu, cảnh chết, số người chết, trẻ em lộ mặt hoặc gần cảnh chiến. Quân phục phải đúng thời.

## 4. Chuẩn kịch bản (chi tiết ở `TIEU-CHUAN-KICH-BAN.md`)

- **Mỗi clip 10 giây, một người nói, 16–22 chữ.** Phụ đề mỗi dòng ≤25 ký tự, tối đa 6 dòng (tính cả tên người nói), tốc độ 1,9–3,0 chữ/giây.
- **Tập lớn**: 8 clip, khoảng 78 giây, đăng 19h. **Tập nhỏ**: 4 clip, khoảng 40 giây, đăng 12h. Tập nhỏ dựng kiểu **đi và nói liền mạch** (`lien_tuc=True`).
- **Cảnh trận an toàn cho Muse:**
  - Một chuyển động máy liền.
  - Đánh nhau chỉ nghe tiếng, không thấy.
  - Tối đa 3 người rõ mặt; đám đông ở xa, mờ trong khói.
  - Hai bên không chạm nhau.
  - **Không dùng sa bàn** (anh đã bỏ).
- **Chữ chú thích phe** (dòng `chu:` trong `.plan.txt`): ô đỏ sẫm là Tống, ô chàm là Lý, ≤25 ký tự. Trong prompt thêm luật màu áo và bờ sông cho mỗi phe (`RO_PHE`).
- **Ngữ pháp máy quay** (`NGU-PHAP-MAY-QUAY-MUSE.md`, code ở `tools/may_quay.py`):
  - Mỗi clip một công thức: 1 cỡ cảnh, 1 chuyển động, 1 góc, 1 ánh sáng.
  - Hoành tráng bằng tầm vóc: cẩu máy có vật mốc, bay cao, time-lapse.
  - Thứ gì cũng phải có nguồn (khói, tia sáng, ánh lửa).

## 5. Quy trình một tập (seri Như Nguyệt)

1. Sửa bộ sinh: `nhu-nguyet-1077/_tap_chinh.py` (tập lớn) hoặc `_nguon.py` (tập nhỏ).
2. Dựng: `python3 _tap_chinh.py c3`, hoặc `python3 _nguon.py n3`.
3. Kiểm tra: `python3 content/tools/chk_tc.py`, phải ra `bad 0`.
4. PDF: trong `content/xuat`, chạy `soffice --headless --convert-to pdf --outdir pdf word/<tên>.docx`.
5. Cập nhật gói `xuat/nhu-nguyet-1077-20-tap.zip` (file đặt ở gốc gói; `00-lich-dang-va-nguon.md` chép từ README của seri).
6. Sửa dòng tương ứng trong `nhu-nguyet-1077/README.md`.
7. Commit, push, gửi file (md, docx, pdf, zip prompt) cho anh.

Các công cụ khác trong `tools/`:
- `tiktok.py`: hậu kỳ chữ, chuyển cảnh `cat`, `fade`, `fadeblack`.
- `series.py`.
- `xuat_word.py`, `xuat_txt.py`.

## 6. Tiếp thị liên kết Shopee (luật em đặt ra, anh đã đồng ý)

- Anh phải **đã dùng thật** sản phẩm trước khi gắn link (Luật Quảng cáo sửa đổi 2025).
- Bài đăng ghi **"Tiếp thị liên kết · Video AI tái hiện"**.
- **Đồ thời xưa ở trong clip, sản phẩm bây giờ ở đuôi:** clip Muse không có bao bì hay logo; sản phẩm thật chỉ xuất hiện 5 giây cuối, anh tự quay.
- Không nói công dụng sức khỏe ("đỡ ho", "tiêu hóa"…). Nhân vật không chê sản phẩm.
- Danh sách 23 sản phẩm anh tra, kèm % hoa hồng ước tính, có trong lịch sử chat. Các món hợp kênh nhất:

| Sản phẩm | Hoa hồng ước tính |
|---|---|
| Heo đất Bát Tràng | ~11% |
| Muối tiêu lá chanh Tây Ninh | ~14% |
| Chân gà Bà Tuyết | ~11% |
| Trà thảo mộc | ~16% |
| Sách Truyện kể Anh Hùng Lịch Sử Việt Nam | ~10% |
| Gạo nếp cái hoa vàng | anh kiểm tra |
| Khô gà | anh kiểm tra |

## 7. Việc đang dở và kế hoạch đã bàn

**Seri Như Nguyệt 1077:**
- Đủ 20 tập (c1–c10, n1–n10). Đăng 2 tập/ngày, xong khoảng 16/12.
- c3 vừa làm lại bản hoành tráng.
- Còn tùy chọn bỏ sa bàn ở c1 (clip SB 6–8) và c6 (clip 5).

**Ngoại truyện "Anh Tư về làng"** (đề xuất, chờ anh duyệt viết):

| Ngày | Tập | Sản phẩm gắn link |
|---|---|---|
| 17/12 | Ống tiền đồng | Heo đất |
| 19/12 | Khoai lùi chấm muối | Muối tiêu |
| 21/12 | Đêm dài nhất năm (Đông chí) | Khô gà |
| 24/12 | Cỗ làng chia phần | Chân gà |
| 27/12 | Ấm chè chiều đông | Trà |
| 30/12 | Kể chuyện bên bếp lửa | Sách sử |
| 2/1 | Chẻ lạt, rửa lá dong | Gạo nếp |

**Tháng 12:**
- 19/12: tròn 80 năm Toàn quốc kháng chiến.
- 22/12: tập "Người lính giữ sông" (Ngày Quân đội), không gắn link.
- 31/12: "Năm 2026 của Anh Tư".
- 1/1: "Người Đại Việt đón năm mới khi nào?".

**Seri sau, chưa làm thành seri:**
- **Mông Cổ lần 1 · 1258**: kết ở Đông Bộ Đầu, ngày 24 tháng Chạp, khoảng 31/1/2027.
- **Lam Sơn · 600 năm** (1427 → 2027). Khởi nghĩa ngày mùng 2 Tết, trùng mùng 2 Tết 2027 (7/2).
- **Hai Bà Trưng**: dịp 8/3 và giỗ ngày mùng 6 tháng 2 âm lịch.
- Bản dài **950 năm Như Nguyệt** sau Tết.
- Giỗ Tổ khoảng 16/4/2027.

Tết Đinh Mùi là 6/2/2027. Các ngày âm lịch quy đổi mới tính gần đúng, cần tra lại trước khi chốt.

**Kênh đã làm rồi, tránh trùng:**
- Quang Trung (19 tập), Tây Sơn từng mốc, Tết Kỷ Dậu 1789.
- Bạch Đằng 938 và 1288, Bắc thuộc, Thăng Long.
- Các tập lẻ trận đánh nổi tiếng.

## 8. File quan trọng

| File | Nội dung |
|---|---|
| `TIEU-CHUAN-KICH-BAN.md` | Toàn bộ luật kịch bản, cập nhật theo ngày |
| `NGU-PHAP-MAY-QUAY-MUSE.md` | Sổ tay máy quay, câu prompt dán Muse |
| `README.md` (content) | Quy trình chung, an toàn trẻ em, độ dài |
| `kho-cau-hai-anh-tu.md` | Kho câu hài, đánh số |
| `HUONG-DAN-COWORK-MUSE.md`, `TO-CHUC-AGENT.md` | Cách chạy Muse, tổ chức agent (Biên kịch…) |
| `nhu-nguyet-1077/README.md` | Lịch đăng, nội dung 20 tập, nguồn sử |
| `tools/may_quay.py`, `tools/chk_tc.py`, `tools/tiktok.py` | Luật máy quay, kiểm tra phụ đề, hậu kỳ |
