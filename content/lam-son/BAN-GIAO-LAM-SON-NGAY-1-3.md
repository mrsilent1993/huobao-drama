# Bàn giao · Lam Sơn bản 3 · ngày 1–3 (16/12/2026)

> **Cập nhật 19/12/2026:** tập 1–3 đã chuyển sang bản 5 (clip 30 giây, Chính 2 làm lại theo luật tập trận hào hùng). Danh sách ảnh mới xem trong từng file tập và `LUAT-BAN-5.md`; phần dưới đây là bàn giao bản 3–4.

Tài liệu này gom mọi thứ anh cần để tự làm 6 tập đầu chuỗi Lam Sơn (3 tập nhỏ, 3 tập lớn): danh sách file, ảnh phải tạo, các bước chạy, luật đã chốt và việc còn chờ.

Tất cả nằm trong thư mục `content/lam-son/`, nhánh `claude/focused-hypatia-lm855k`.

## 1. Tình trạng

| Ngày đăng | Giờ | Tập | File kịch bản | Tình trạng |
|---|---|---|---|---|
| Thứ Ba 29/12 | 21h | Trailer "Mười chín người" | `ls-trailer-muoi-chin-nguoi.md` | ✅ viết xong (phong cách PC224), chờ tạo |
| Thứ Tư 30/12 | 12h | Nhỏ 1 · Tóc em cũng bị quản | `ls-n1-toc-em-cung-bi-quan.md` | ✅ bản 4, chờ ảnh |
| | 19h | Chính 1 · Mười chín bát cơm | `ls-c1-muoi-chin-bat-com.md` | ✅ bản 4, chờ ảnh |
| Thứ Năm 31/12 | 12h | Nhỏ 2 · Mùng hai Tết đi lính | `ls-n2-mung-hai-tet-di-linh.md` | ✅ bản 4, chờ ảnh |
| | 19h | Chính 2 · Trận đầu Lạc Thủy | `ls-c2-tran-dau-lac-thuy.md` | ✅ bản 4 (clip 6 thoại cái mũ), chờ ảnh; chờ duyệt tiếng trống |
| Thứ Sáu 1/1 | 12h | Nhỏ 3 · Đào củ trên Chí Linh | `ls-n3-dao-cu-tren-chi-linh.md` | ✅ bản 4, chờ ảnh |
| | 19h | Chính 3 · Lương hết trên núi Chí Linh | `ls-c3-luong-het-tren-nui-chi-linh.md` | ✅ bản 3, chờ ảnh |
| Thứ Bảy 2/1 | 19h | Chính 4 · Người mặc áo bào | `ls-c4-nguoi-mac-ao-bao.md` | 🧪 tập thử PC224, chờ anh xem kết quả |

Mỗi tập có 3 file cùng tên: `.md` (kịch bản đầy đủ, có prompt), `.docx` (bản Word để đọc), `.plan.txt` (file dựng video).

**Độ dài:** tập lớn 6 clip × 10 giây (khoảng 60 giây), tập nhỏ 4 clip × 10 giây (khoảng 40 giây). Mỗi tập **một bản duy nhất** dùng chung TikTok, YouTube Shorts, Facebook.

## 2. File tham khảo đi kèm

| File | Dùng để |
|---|---|
| `KE-HOACH-12-TAP-BAN-3.md` | Kế hoạch cả 24 tập: nội dung, thoại hài, cảnh hoành tráng, vật son, kỹ thuật quay |
| `PROMPT-HINH-TAP-NHO-BAN-3.md` | Prompt hình khung đầu 12 tập nhỏ (cảnh thật cùng phong cách tập lớn) |
| `TRANG-PHUC-2-BEN.md` | Khối khóa trang phục hai bên và prompt 3 ảnh mẫu trang phục |
| `LICH-DANG.md` | Lịch đăng chi tiết chuỗi Lam Sơn |
| `../LICH-DANG-CA-CHUOI.md` | Lịch đăng cả kênh |
| `../phong-cach-la/TAT-CA-PHONG-CACH-VIDEO.md` | Thư viện 224 phong cách (mã PC) |

## 3. Ảnh anh cần tạo (theo thứ tự)

Lưu đúng tên file vào thư mục `content/lam-son/`. Prompt của từng ảnh nằm ở chỗ ghi trong cột cuối.

### 3a. Ảnh mẫu dùng chung (tạo một lần, dùng cho cả chuỗi)

| File | Prompt ở đâu |
|---|---|
| `anh_tu_ref.png` | ✅ đã có ở `content/nhan-vat/`, công cụ tự tìm thấy |
| `cai_doi_sheet.png` | ⚠️ chưa có trong repo: anh tạo ảnh mẫu cai đội (mô tả ngay dưới bảng) hoặc chép ảnh cũ vào `content/nhan-vat/` |
| `lam_son_quan_sheet.png` | `TRANG-PHUC-2-BEN.md` mục 3 |
| `minh_quan_sheet.png` | `TRANG-PHUC-2-BEN.md` mục 3 |
| `voi_chien_sheet.png` | `TRANG-PHUC-2-BEN.md` mục 3 |

Công cụ tự tìm ảnh mẫu trong thư mục `content/` nếu không thấy trong `lam-son/`.

**Mô tả cai đội (dùng làm prompt ảnh mẫu):** `stocky Vietnamese man around 45, weathered face, deep frown lines, short greying beard, small topknot under a dark indigo headband, blackened teeth, indigo cotton tunic`, ảnh thật, nền xám nhạt, đứng thẳng, nhìn trước và nhìn nghiêng.

### 3b. Ảnh khung đầu từng tập

| Tập | File ảnh | Prompt ở đâu |
|---|---|---|
| Nhỏ 1 | `ls-n1-k1.png` (clip 1) | `PROMPT-HINH-TAP-NHO-BAN-3.md` · Nhỏ 1 |
| | `ls-n1-canh-don.png` (clip 3) | `ls-n1-toc-em-cung-bi-quan.md` |
| Chính 1 | `ls-c1-canh-tranh-vung-dat.png` (clip 1), `ls-c1-canh-bong-nguoi.png` (clip 5), `ls-c1-canh-ket.png` (clip 6) | `ls-c1-muoi-chin-bat-com.md` |
| Nhỏ 2 | `ls-n2-canh-banh-bep.png` (clip 3) | `PROMPT-HINH-TAP-NHO-BAN-3.md` · Nhỏ 2 |
| Chính 2 | `ls-c2-canh-tranh-thung-lung.png` (clip 1), `ls-c2-canh-khe-nui.png` (clip 4), `ls-c2-canh-tang-da.png` (clip 5), `ls-c2-canh-ket.png` (clip 6) | `ls-c2-tran-dau-lac-thuy.md` |
| Nhỏ 3 | `ls-n3-canh-trong-ho.png` (clip 2) | `PROMPT-HINH-TAP-NHO-BAN-3.md` · Nhỏ 3 |
| Chính 3 | `ls-c3-canh-tranh-song-nui.png` (clip 1), `ls-c3-canh-dem-den-trang.png` (clip 4), `ls-c3-canh-ket.png` (clip 6) | `ls-c3-luong-het-tren-nui-chi-linh.md` |

Ảnh có đuôi `-cuoi.png` (khung cuối clip trước) **không cần tạo**: công cụ tự cắt từ clip trước.

**Khi tạo ảnh:** gắn ảnh mẫu ghi ở dòng "Đính kèm" ngay trên prompt. Mặt Anh Tư ra kiểu Trung Quốc hoặc Nhật thì thêm `Vietnamese face, blackened teeth` lên đầu prompt.

## 4. Các bước tạo và dựng một tập

Chạy trong thư mục `content/lam-son/`.

1. **Kiểm tra trước (không tốn lượt):**
   `USEAPI_TOKEN=x python3 ../tools/useapi_muse.py ls-c1-muoi-chin-bat-com.md --dry-run`
   Dòng nào còn "⚠️ THIẾU" là ảnh chưa có.
2. **Đặt token useapi** (chỉ trong biến môi trường, không gõ vào dòng lệnh, không gửi qua chat; dùng tài khoản Muse phụ):
   `export USEAPI_TOKEN='...'`
3. **Tạo thử 1 clip trước:**
   `python3 ../tools/useapi_muse.py ls-c1-muoi-chin-bat-com.md --clips 1`
   Ưng rồi mới chạy cả tập (bỏ `--clips`).
4. **Tạo lại một clip hỏng:** thêm `--redo N`. Clip nối khung cuối (ghi trong file kịch bản): tạo lại clip N thì phải tạo lại clip nối sau nó.
5. **Dựng video:**
   `python3 ../tools/tiktok.py ls-c1-muoi-chin-bat-com.plan.txt ls-c1-muoi-chin-bat-com.mp4`
   Ra file 1080×1920, kèm ảnh bìa .jpg cùng tên.
6. **Kiểm tra** theo mục "Kiểm tra sau khi tạo" cuối mỗi file kịch bản.
7. **Đăng** theo mục "Đăng" (tiêu đề, mô tả, hashtag, bình luận ghim). Bật nhãn nội dung AI trên cả ba nền tảng.

**Gợi ý thứ tự:** chạy thử Chính 1 trước (có đủ kiểu clip: tranh mực mở đầu, cảnh thoại, đếm bát, bóng ngược sáng, kết thành tranh). Ưng thì chạy 5 tập còn lại.

## 5. Cách làm của bản 3 (để anh soát khi xem clip)

**Tập lớn:**
- Mỗi clip một cú máy lớn liền (flycam, cẩu, bay theo vật), không cắt cứng nhiều cảnh.
- Clip 1 mở trên trang tranh mực giấy dó, máy xuyên qua mặt giấy vào cảnh thật. Clip 6 cảnh thật khô lại thành tranh mực trên bàn gỗ.
- Mỗi tập một **vật màu son** đi suốt tập: tập 1 cái bát sơn son, tập 2 cái mũ dạ đỏ, tập 3 hòn than hồng. Trên trang tranh kết, chỉ vật son còn màu.
- Cao trào ở clip 5. Clip 6 cẩu lên từ một vật mốc tiền cảnh (chiếm tối đa 1/3 khung, ra khỏi khung trong 0,8 giây), Anh Tư nhỏ dần.

**Tập nhỏ:**
- Cảnh thật cùng nền hình tập lớn, hài cả 4 clip (gieo, đẩy, lật, chốt).
- Mỗi tập một kỹ thuật quay hài: tập 1 phóng sự cầm tay, tập 2 cận đồ vật rồi đẩy vào mặt, tập 3 máy sát đất nhìn từ trong hố lên.
- Không mở bằng trang tranh mực (để dành cho tập lớn).

**Luật đã chốt:**
- Mỗi clip một người nói, 16–22 chữ; năm đọc thành chữ; giọng Bắc. Anh Tư xưng "em"; cai đội xưng "mày/tao".
- Không phụ đề, không câu cuối màn hình; chỉ giữ hook, chữ mốc, ô chú thích phe và nhãn "AI tái hiện · lời thoại hư cấu".
- Không máu, không cảnh chết trên hình, không số quân, không trẻ em, không cờ, không nhạc nền.
- Vua, tướng thật chỉ thấy xa hoặc sau lưng, không nói. Giặc không nêu tên, có cảnh nhìn họ bằng con mắt cảm thông.
- Không đếm bằng ngón tay: đếm bằng gõ vào đồ vật, hàng đồ vật tràn khung.
- Anh Tư và cai đội xuyên không, không già đi.
- Clip có quân dán nguyên khối khóa trang phục và đính ảnh mẫu trang phục.

## 6. Việc còn chờ anh

1. Xem kết quả tập thử Chính 4 (người thật, trận vẽ mực): ưng thì chuyển thêm trận của tập 2, 5, 7, 10 sang vẽ mực.
2. Trống, tù và, tiếng hô trong cảnh trận làm âm thanh hiện trường (không phải nhạc nền): duyệt hay bỏ.
3. Cờ: giữ luật không cờ?
4. Hook tập 4 `1 tấm áo bào / đổi 1 mạng người` có nặng quá không.
5. Tên tập: Chính 2 "Trận đầu Lạc Thủy", Chính 6 "Lửa trại bỏ không", Chính 11 "Voi trận Xương Giang".
6. Hai câu em sửa trong thoại mới: Chính 2 clip 6 (bản 4 dùng câu cái mũ che mắt, chờ anh duyệt) và Chính 6 clip 6 ("Sáu năm thử việc" thay "Mười năm").

## 7. Sử cần tra trước ngày đăng

- Chính 1: danh sách mười chín người hội thề Lũng Nhai.
- Chính 2: tháng diễn ra trận Lạc Thủy và địa hình cụ thể.
- Nhỏ 1: năm chính xác nhà Minh ra lệ về đầu tóc, áo quần (khoảng 1414–1415).

## 8. Việc tiếp theo

Anh ưng kết quả ngày 1–3 thì em viết tiếp ngày 4–6 theo bản 3. Ba tập cần làm lại theo cảnh thật là Nhỏ 4, Nhỏ 5, Nhỏ 6 (bản rối nước). Chính 5 và Chính 6 hiện là bản 2, sẽ chuyển sang bản 3.
