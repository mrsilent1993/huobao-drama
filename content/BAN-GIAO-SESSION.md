# Bàn giao toàn bộ session (15/11 → 16/12/2026)

File này gom **mọi thứ** Claude đã làm và học cùng anh trong session kênh **POV – Một Ngày Ở Đại Việt**: cách làm việc, luật, dữ liệu, phong cách, kỹ thuật quay, skill, công cụ, quy trình, lịch đăng và việc còn dở. Dùng để mở session mới (cùng repo hoặc khác) mà không phải dặn lại từ đầu.

- **Repo:** `mrsilent1993/huobao-drama`, nhánh `claude/focused-hypatia-lm855k`, thư mục `content/`.
- **Quy mô:** 376 commit trong session, khoảng 30 loạt và thư mục nội dung.
- Bản trước của file này (07/12/2026) nằm trong lịch sử git; bản này thay thế và bổ sung đến 16/12/2026.

---

## 0. Đoạn dán vào đầu session mới

**Session mới vẫn mở repo này** (chọn đúng nhánh trên):

```
Đọc content/BAN-GIAO-SESSION.md trước, rồi content/TIEU-CHUAN-KICH-BAN.md, content/NGU-PHAP-MAY-QUAY-MUSE.md và content/phong-cach-la/HOC-TU-THU-VIEN-224.md.
Làm việc với anh bằng tiếng Việt, giọng Bắc, gọi "anh", xưng "em". Giữ đúng các luật trong các file đó; luật mới nhất nằm ở mục 5 file bàn giao.
Việc đang làm: chuỗi Lam Sơn bản 3 (content/lam-son/BAN-GIAO-LAM-SON-NGAY-1-3.md). Việc tiếp theo: <anh ghi>.
```

**Session mới là repo khác hoặc không có repo:** tải file này lên kèm câu:

```
Đây là file bàn giao từ session trước. Áp dụng phần "Cách làm việc với anh", "Luật bảo mật" và các luật kịch bản phù hợp. Dự án mới: <...>.
```

---

## 1. Cách làm việc với anh

- Trả lời **tiếng Việt**, ngắn gọn, có bảng khi so sánh. Gọi "anh", xưng "em".
- Anh nhắn rất ngắn ("ok", "làm tập 9", "lafm taajp 6", "chưa hay, viết lại"). Hiểu theo ngữ cảnh gần nhất và **làm luôn**, không hỏi lại việc đã rõ.
- Anh chê ("chưa hay", "chưa hoành tráng", "chưa ưng ra video cái nào") thì **viết lại hẳn**, không vá nhẹ; nếu được, hỏi anh chỗ nào chưa ưng.
- Anh thích **khung cảnh hoành tráng, điện ảnh**; hài **nhắm vào chính Anh Tư**.
- Mỗi việc xong: kiểm tra, xuất Word, đẩy git, **gửi file cho anh**, rồi tóm tắt bằng tiếng Việt.
- **Cách gửi:** gửi file **.md riêng** cho từng tập (thêm .docx khi anh cần đọc); gửi zip khi anh xin bàn giao. Không gửi PDF trừ khi anh xin.
- Nói rõ chỗ chưa chắc (ngày tháng, sử liệu xếp mức A/B), không bịa.
- Trước khi gợi ý đề tài mới: **rà kho `content/`** xem đã làm chưa.
- Anh hay gửi file đính kèm không kèm chữ (prompt mẫu, thư viện phong cách, bản thoại mới): đọc, lưu vào repo, rồi áp dụng theo ngữ cảnh gần nhất.

## 2. Luật bảo mật (giữ ở mọi dự án)

- Email và thông tin cá nhân của anh là riêng tư, không đưa ra dịch vụ ngoài.
- Không ghi tên hay mã model AI vào commit, file, bài đăng.
- Chỉ đẩy lên nhánh được giao; không tạo PR nếu anh không bảo; không force-push.
- Không bao giờ bảo anh dán mật khẩu, API key vào chat. Không dùng và không xin cookie YouTube.
- **Muse4AI:** API chỉ chạy localhost, không mở tunnel, không gửi key qua chat.
- **useapi.net:** token chỉ nằm trong biến môi trường `USEAPI_TOKEN`, không truyền qua tham số dòng lệnh, không gửi qua chat; dùng **tài khoản Muse phụ**.
- **Skill, repo GitHub lạ:** chỉ chép file chữ, không chạy code trong repo lạ. Cài `explainer-video` (doorlessai) cần anh cho phép rõ ràng.

## 3. Kênh và nhân vật

- Kênh **POV – Một Ngày Ở Đại Việt** (TikTok, YouTube Shorts, Facebook): lịch sử Việt qua mắt lính thường **Anh Tư**.
- **Anh Tư** (ảnh mẫu `content/nhan-vat/anh_tu_ref.png`): `lean Vietnamese man around 30, deeply tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, blackened teeth, dark-brown cotton tunic with a brown sash, barefoot`. Xưng "em". Giọng: ấm, hơi khàn, khoảng 30 tuổi, giọng Bắc, tỉnh bơ.
- **Cai đội:** `stocky Vietnamese man around 45, weathered face, deep frown lines, short greying beard, small topknot under a dark indigo headband, blackened teeth, indigo cotton tunic`. Gọi "mày", xưng "tao". Giọng trầm, thô, giọng Bắc. Ảnh mẫu `cai_doi_sheet.png` **chưa có trong repo**.
- **Dẫn chuyện:** `a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary tone`.
- **Anh Tư và cai đội là nhân vật xuyên không**, đi qua mọi triều đại, **không già đi**.
- Câu hài lấy từ `kho-cau-hai-anh-tu.md` hoặc anh gửi; không lặp câu giữa các tập.

## 4. Lịch đăng cả kênh

| Giai đoạn | Thời gian | Tình trạng |
|---|---|---|
| Như Nguyệt 1077 | 5/12 → 15/12/2026, trailer + 20 tập | ✅ đã có đủ kịch bản |
| Ngoại truyện Như Nguyệt nx1–nx8 | 16/12 → 19/12/2026 | ✅ kịch bản; lịch đề xuất |
| Trailer Mông Cổ "Đại bàng từ phương bắc" | 21h 19/12/2026 | ✅ bản 3 theo PC224 |
| Mông Cổ 1258 | 20/12 → 29/12/2026, 20 tập | ✅ bản 2 |
| Trailer Lam Sơn "Mười chín người" | 21h 29/12/2026 | ✅ PC224 |
| **Lam Sơn 1416–1428** | 30/12/2026 → 10/1/2027, 12 lớn + 12 nhỏ | 🔁 **bản 3 đang làm**: ngày 1–3 xong; tập 4 thử PC224 |
| Sau Lam Sơn | từ 11/1/2027 | chờ |

Mỗi ngày: tập nhỏ 12h trưa, tập chính 19h tối. Chi tiết: `LICH-DANG-CA-CHUOI.md` và `LICH-DANG.md` của từng loạt.

---

## 5. Luật kịch bản hiện hành (mới nhất, 16/12/2026)

Luật đầy đủ theo ngày ở `TIEU-CHUAN-KICH-BAN.md`. Khi hai luật vênh nhau, **luật mới hơn thắng**. Dưới đây là bộ đang dùng cho Lam Sơn bản 3.

### 5a. Độ dài (anh chốt 16/12)
- **Tập lớn 50–60 giây (6 clip × 10 giây). Tập nhỏ 30–40 giây (4 clip × 10 giây).**
- **Một kịch bản, một bản duy nhất** cho cả ba nền tảng. **Không** làm thêm bản cắt 40 giây cho tập lớn.

### 5b. Lời
- Mỗi clip **một người nói, 16–22 chữ**. Dẫn chuyện nói từ giây 0.8 đến 9.2; nhân vật từ 0.4 đến 9.2.
- **Năm đọc thành chữ** ("năm một nghìn bốn trăm mười sáu").
- Giọng Bắc, thuần Việt, không từ lạc thời ("vùng giải phóng" → "đất Nghệ"; "năm phút" → "một lát").
- Lời trong đầu: ghi "inner voice-over", môi không động.
- **Hook** mỗi dòng ≤16 ký tự.

### 5c. Chữ trên video
- **Không phụ đề, không câu cuối màn hình** (anh dặn "đừng làm chữ chèn màn hình nữa").
- Giữ: hook, chữ mốc (nơi · năm), ô chú thích phe (`chu:`: chàm = ta, đỏ sẫm = giặc) và nhãn `AI tái hiện · lời thoại hư cấu`.
- Không dòng `sub:`; tập thường không có dòng `end:`.

### 5d. Cấu trúc
- **Tập lớn:** cao trào ở clip 5. Clip cuối cẩu lên từ vật mốc tiền cảnh (≤1/3 khung, ra khỏi khung trong 0,8 giây), Anh Tư nhỏ dần. Có 1–2 cảnh hài trước hoặc sau trận; clip trận nghiêm túc.
- **Tập nhỏ:** 4 nhịp **gieo, đẩy, lật, chốt**, hài cả 4 clip.
- Mỗi clip một cú máy liền (tối đa 2 cảnh); tối đa 4 dòng `RULE - VERY IMPORTANT` mỗi clip.

### 5e. Nội dung cấm
- Không máu, không cảnh chết trên hình, không số quân, không số người chết, không trẻ em.
- **Không cờ** (đang giữ, chờ anh chốt).
- Vua, tướng thật chỉ thấy xa hoặc sau lưng, **không nói**.
- Giặc không nêu tên, có cảnh nhìn họ bằng con mắt cảm thông; không làm trò cười.
- Không time-lapse, không thương hiệu, không biển hiệu chữ. **Phía Việt không được giống Trung Quốc** (kiến trúc, áo, mũ).

### 5f. Đếm
- **Không đếm bằng ngón tay.** Đếm bằng gõ vào đồ vật (muôi gõ bát, que gõ mũi thuyền); hàng đồ vật tràn khung; prompt không ghi con số cụ thể.

### 5g. Âm thanh
- **Không nhạc nền** (`No music.`).
- Clip trận: trống, tù và, tiếng hô làm âm thanh hiện trường, kết bằng `No music score.` *(chờ anh duyệt)*.

### 5h. Máy quay
- Không lia vòng quanh hai người; whip pan chỉ một lần, một hướng.
- Tracking ngang chỉ ở chỗ trống ("strict 90-degree side profile").

### 5i. Trang phục
- Clip có quân: dán **y nguyên** khối khóa trang phục và đính ảnh mẫu trang phục (`lam-son/TRANG-PHUC-2-BEN.md`; Mông Cổ có khối riêng trong loạt). Clip vẽ mực không cần.

---

## 6. Phong cách

### 6a. Thư viện 224 phong cách
- `phong-cach-la/TAT-CA-PHONG-CACH-VIDEO.md`: thư viện anh gửi 16/12, **224 phong cách** có mã PC001–PC224, kèm prompt mẫu.
- `phong-cach-la/CHI-MUC-PHONG-CACH-KY-THUAT.md`: chỉ mục hợp nhất anh gửi 20/12: PC001–226, LD-01–15, 50 cú máy, 25 kỹ thuật theo thể loại, PT01–40, 28 mẫu phim ngắn, 22 phong cách đạo diễn; cuối file có danh sách file nguồn còn thiếu và 6 luật áp dụng.
- `phong-cach-la/HOC-TU-THU-VIEN-224.md`: bản em học lại: nhóm phong cách, luật dùng, đối chiếu từng tập, kỹ thuật trận, đề xuất.
- Phong cách Trung Quốc, Nhật phải **Việt hóa**: giấy dó, điệp, sơn mài, chàm; không chữ đọc được, không mái kiểu Tử Cấm Thành.
- Thư viện cũ: `phong-cach-la/THU-VIEN-PHONG-CACH-KENH.md`, `THU-VIEN-VAN-KINH.md`, `style-ngoai-truyen-nhu-nguyet.md`, `style-trailer-dai-bang.md`, `nghien-cuu/thu-vien-13-phong-cach-ai-video.md`.

### 6b. Phong cách đang dùng cho Lam Sơn bản 3

**Tập lớn: phim thật kiểu concept art điện ảnh (PC123) + khử vẻ AI (PC120), có chữ ký mực PC224.**

Khối khóa dán y nguyên:

```
EPIC LOCK: Cinematic historical epic in the look of film concept art: painterly but realistic, volumetric god rays through mist and smoke, vast scale with layered depth, fine film grain, slight motion blur on fast action, imperfect handheld framing in battle; Vietnam 15th century. No glossy video-game look, no flags, no blood, no text, no watermark.
```

```
INK LOCK: Traditional Vietnamese ink-wash painting on warm ivory dó paper with visible fibres, five ink tones from pale grey wash to deep black, dry-brush strokes, wet ink bleeding like roots, large blank paper areas; one vermilion accent only: <vật son>. Not Chinese shan-shui, not Japanese sumi-e, no calligraphy, no seals, no text, no watermark.
```

- **Chữ ký chuỗi:** clip 1 mở trên trang tranh mực giấy dó, máy xuyên qua mặt giấy vào cảnh thật; clip 6 cảnh thật khô lại thành tranh mực trên bàn gỗ.
- **Mỗi tập một vật màu son** đi suốt tập; trên trang tranh kết chỉ vật son còn màu. Cái bát son tập 1 trở lại ở tập 12.
- **Mỗi tập một "cảnh đinh"** lấy từ thư viện: bóng ngược sáng PC203, FPV PC126, đen trắng điểm đỏ PC204, thủy mặc PC224, đồng mức PC136, mực giấy dó PC044, phơi sáng kép PC108, cùng chỗ hai thời PC208.
- **Tập thử PC224** (Chính 4): cảnh người quay thật, cảnh trận vẽ mực. Chờ anh xem kết quả.

**Tập nhỏ: cảnh thật cùng nền hình tập lớn** (anh chốt 16/12, sau khi chê các chất liệu thủ công). Khối `LOOK`:

```
LOOK: Cinematic historical film in the look of film concept art: realistic but slightly painterly, volumetric light through mist or smoke, layered depth, fine film grain, natural skin texture, imperfect handheld framing. Vietnam, early 15th century; Vietnamese, not Chinese or Japanese, clothing and architecture. No text, no letters, no signs, no flags, no logos, no watermark, no modern objects, no glossy video-game look, no children.
```

Mỗi tập nhỏ khác nhau ở **một kỹ thuật quay hài**.

### 6c. Phong cách đã thử và anh không ưng
- Tập nhỏ bằng chất liệu thủ công (rối bóng, Đông Hồ, cắt giấy, sơn mài, tranh cát, rối nước, gạch đồ chơi, đồ chơi gỗ, thêu): nhân vật không diễn được nét mặt, hài không bật.
- Lam Sơn bản 1 (tập 1–5) và bản 2: anh chưa ưng ra video cái nào. Nguyên nhân em đoán: mỗi clip nhét 4 cảnh cắt cứng, prompt 3–5 nghìn ký tự.
- Sa bàn trong cảnh trận (anh bỏ từ Như Nguyệt).
- Câu trending, hook kiểu viral-hooks (03/12): anh bảo "làm lại như bình thường".

---

## 7. Kỹ thuật quay

Sổ tay đầy đủ: `NGU-PHAP-MAY-QUAY-MUSE.md` (code `tools/may_quay.py`); nghiên cứu ở `nghien-cuu/ap-dung-ky-thuat-quay-2026-12.md`, `bao-cao-x-…`, `bao-cao-reddit-…`, `bao-cao-github-quay-phim-2026-12-12.md`, `mong-co-1258/AP-DUNG-KY-THUAT-QUAY.md`.

| Kỹ thuật | Dùng khi | Ví dụ đã viết |
|---|---|---|
| Xuyên trang tranh mực vào cảnh thật | mở tập lớn | Lam Sơn C1–C4, trailer Mông Cổ PC224 |
| Cảnh thật khô thành tranh trên bàn gỗ | kết tập lớn | Lam Sơn C1–C4 |
| Flycam rất cao, quy mô tràn khung | toàn cảnh hoành tráng | C1 vùng đất bị chiếm, C2 dòng người đổ về thung lũng |
| FPV bám theo vật (tảng đá, mũi tên) | cao trào | C2 tảng đá, C8 mũi tên thư |
| Bóng đen ngược sáng | lễ thề, hành quân | C1 nâng bát, C3 sống núi |
| Đen trắng, một điểm đỏ | đêm đói, buồn | C3 hòn than |
| Cẩu từ vật mốc tiền cảnh lên cao | clip cuối | mọi tập lớn |
| Quay chậm đúng một nhịp 2–4 giây | cao trào | ghi rõ `SLOW MOTION RULE` |
| Máy sát đất, nhìn từ trong hố | hài tập nhỏ | Nhỏ 3 |
| Phóng sự cầm tay, zoom giật vào mặt | hài tập nhỏ | Nhỏ 1 |
| Cận đồ vật rồi đẩy vào mặt | hài tập nhỏ | Nhỏ 2 |
| Tilt-shift, đối xứng tỉnh bơ, macro theo con vật, quay chậm kiểu phim thiên nhiên | hài tập nhỏ | Nhỏ 7, 9, 10, 12 (kế hoạch) |
| Clip nối khung cuối (`-cuoi.png`) | cảnh liền | tạo lại clip N thì tạo lại clip nối sau |

**Mẫu prompt chuẩn** (Muse):
1. Dòng mở: `Vertical 9:16 video, 10 seconds, …`.
2. Dòng nhân vật: `X is the same man as image_N: …`.
3. Dòng `RHYTHM`, rồi các dòng `RULE - VERY IMPORTANT` (tối đa 4).
4. Các nhịp theo giây, mỗi nhịp kèm `Avoid:`.
5. Dòng `Audio` (lời chính xác trong ngoặc kép, mốc giây, giọng, tiếng nền, `No music.`).
6. Các khối khóa.

**Đánh số ảnh** (`useapi_muse.py`): ảnh khung đầu là image_1, rồi các ảnh đính kèm theo thứ tự. Ảnh `*_sheet.png` được nhận là ảnh mẫu trang phục.

---

## 8. Skill đã cài và nguồn đã học

### 8a. Skill trong repo (`.claude/skills/`, chỉ file chữ)

| Skill | Nguồn, giấy phép | Ngày cài |
|---|---|---|
| `seedance-prompts-skill` | shyman159, MIT | 28/11 |
| 15 skill `seedance-*` (3d-cartoon, car-vehicle, epic-fantasy-scifi, fashion-lookbook, food-asmr, game-ui-livestream, horror-suspense, meme-comedy, pet-animal, production-workflow, prompt-library, retro-dv-home-video, sports-extreme, storyboard-grid-to-video, travel-city-walk) | awesome-seedance (LearnPrompt), MIT | 28/11 |
| `shortfilm-prompt` | jnMetaCode, MIT | 28/11 |
| `cinematic-director-video`, `cinematic-director-image` | smixs/visual-skills, CC BY 4.0 | 30/11 |
| `funny-reels`, `standup-script` | chép file chữ | 03/12 |

Hay dùng nhất cho kênh: `seedance-epic-fantasy-scifi` (quy mô trận), `seedance-meme-comedy` (hài tập nhỏ), `cinematic-director-video`, `seedance-production-workflow`. Các skill phân tích lịch sử (`historian-analyst`) có sẵn ở cấp tài khoản, dùng khi tra sử.

### 8b. Nguồn kỹ thuật đã đọc
- Kho 205 prompt Muse (`nghien-cuu/kho-205-prompt-muse-video.md`, áp dụng ở `ap-dung-kho-205-prompt-muse.md`).
- melies.co/cinematic-techniques, thành sổ tay máy quay.
- Báo cáo X, Reddit, GitHub về quay phim AI (12/12).
- `muse-video-prompt-skill`: mẹo đặt luật cấm lên đầu, khai báo phạm vi ảnh mẫu.
- **Chờ anh quyết:** `wyzowl/sfx-kit` (kho tiếng động), `doorlessai/explainer-video` (cách a hoặc b).

### 8c. Skill trong app (backend, không phải kênh)
`backend/workspace/skills/`: script-rewriter, extractor, storyboard-breaker, prompt-generator (dùng cho app Huobao, không dùng cho kịch bản kênh).

---

## 9. Công cụ (`content/tools/`)

| File | Việc |
|---|---|
| `useapi_muse.py` | Tạo video hàng loạt cho một file tập qua useapi.net Muse. `--dry-run`, `--clips 1,3`, `--redo N`. Tự cắt khung cuối cho clip nối. Ghi jobid để không trừ quota hai lần |
| `tiktok.py` | Dựng video 9:16 từ clip Muse theo `.plan.txt`: hook, chữ mốc, ô phe, chuyển cảnh `cat`/`fade`/`fadeblack`, -14 LUFS, ảnh bìa |
| `kiem_tra_clip.py` | Soát clip Muse so với kịch bản: kỹ thuật, lời (Gemini nghe và chép lại), tờ khung hình |
| `khung_cuoi.py`, `khung-cuoi.py` | Cắt khung cuối clip làm khung đầu clip sau |
| `anh_thanh_clip.py` | Biến ảnh tĩnh thành clip 9:16, không tốn lượt Muse |
| `mau_style.py` | Tạo ảnh mẫu nhiều phong cách cho cùng một cảnh, ghép bảng so sánh |
| `may_quay.py` | Luật ngữ pháp máy quay |
| `chk_tc.py` | Kiểm tra số chữ, phụ đề (phải ra `bad 0`) |
| `series.py` | Sinh file prompt và plan cho một loạt POV |
| `xuat_word.py`, `xuat_txt.py`, `xuat_phieu.py` | Xuất Word (có ảnh Anh Tư), xuất prompt ra .txt, phiếu sản xuất |

**Định dạng `.plan.txt`:**

```
hook: Dòng 1 / dòng 2
nhan: AI tái hiện · lời thoại hư cấu
chuyen: fade 0.4            (tập nhỏ: cat)
clip: <file>-1.mp4 | Nơi · năm
clip: <file>-6.mp4 |  | chuyen=fadeblack:0.4
chu: <clip> | a-b | Chữ phe | ly|tong
```

---

## 10. Quy trình một tập (hiện hành)

1. Viết hoặc sửa file `.md` của tập (mẫu mới nhất: `lam-son/ls-c1-muoi-chin-bat-com.md`, `lam-son/ls-n1-toc-em-cung-bi-quan.md`).
2. Kiểm tra số chữ và hook bằng python: mỗi câu 16–22 chữ, hook ≤16 ký tự/dòng, ≤4 RULE/clip.
3. Chạy thử: `USEAPI_TOKEN=x python3 ../tools/useapi_muse.py <file>.md --dry-run` trong thư mục loạt; chỉ được phép báo thiếu ảnh.
4. Viết `.plan.txt`.
5. Xuất Word: `pandoc <file>.md -o <file>.docx`.
6. Cập nhật `LICH-DANG.md` của loạt và `LICH-DANG-CA-CHUOI.md`.
7. Commit (có dòng Co-Authored-By và Claude-Session), push lên nhánh.
8. Gửi file cho anh, tóm tắt bằng tiếng Việt, hỏi việc tiếp theo.

Phía anh: tạo ảnh → `useapi_muse.py --clips 1` thử → chạy cả tập → `tiktok.py` dựng → soát → đăng (bật nhãn nội dung AI).

---

## 11. Dữ liệu: các loạt trong `content/`

| Thư mục | Nội dung | Tình trạng |
|---|---|---|
| `lam-son/` | Lam Sơn 1416–1428, 12 lớn + 12 nhỏ + trailer | 🔁 bản 3: ngày 1–3 xong, C4 thử PC224, C5–C6 bản 2, N4–N6 cần viết lại; xem `BAN-GIAO-LAM-SON-NGAY-1-3.md` |
| `mong-co-1258/` | Mông Cổ lần 1, 20 tập + 3 quảng bá + trailer | ✅ bản 2; trailer bản 3 PC224 |
| `nhu-nguyet-1077/` | Như Nguyệt, trailer + 20 tập + 8 ngoại truyện + ngoại truyện có link | ✅ |
| `bach-dang-1288/` | 10 tập + 10 ngoại truyện + "nếu như" | ✅ |
| `bach-dang-938/`, `bach-dang/`, `bach-dang-ngoai-truyen/` | Bạch Đằng 938, ba lần Bạch Đằng | ✅ |
| `quang-trung/`, `tay-son-tung-moc/`, `tet-ky-dau-1789/`, `pov-tay-son/` | Quang Trung 19 tập, Tây Sơn, Tết Kỷ Dậu | ✅ |
| `thang-long/`, `thang-long-ky-truyen/` | Thăng Long nghìn năm, kỳ truyện | ✅ |
| `bac-thuoc/`, `tran-danh-noi-tieng/`, `tu-hao-dai-viet/`, `sgk-khong-ke/`, `chuyen-la-dai-viet/`, `truyen-dai/`, `xua/`, `phia-ben-kia/`, `lang-em-ngay-thuong/`, `pov-nguoi-binh-thuong/`, `pov-30s/`, `pov-ha-noi-1930/`, `pov-thoi-tran/`, `chiem-thanh/`, `co-tich-cctv/`, `tra-loi-binh-luan/` | các loạt và tập lẻ | ✅ đã làm, tránh trùng |
| `phong-cach-la/` | thư viện phong cách | xem mục 6 |
| `nghien-cuu/` | 24 file nghiên cứu: sử liệu, chính sách YouTube/TikTok, số liệu đăng, phản hồi người xem, kỹ thuật quay | tham khảo |
| `nhan-vat/` | ảnh mẫu Anh Tư | dùng chung |
| `xuat/` | gói zip, Word, PDF, txt, phiếu sản xuất, tiêu chuẩn giọng và video | lưu trữ |

**File chung ở gốc `content/`:** `TIEU-CHUAN-KICH-BAN.md`, `NGU-PHAP-MAY-QUAY-MUSE.md`, `README.md`, `MAU-KICH-BAN.md`, `HOOK-VIRAL.md`, `SOAT-MAT-VA-VE-AI.md`, `TO-CHUC-AGENT.md`, `HUONG-DAN-COWORK-MUSE.md`, `kho-cau-hai-anh-tu.md`, `cau-trending-anh-tu.md`, `comment-hai-huoc-loc-cho-anh-tu.md`, `tang-follow.md`, `LICH-DANG-CA-CHUOI.md`.

---

## 12. Việc đang dở, chờ anh

**Lam Sơn (ưu tiên):**
1. Anh tạo ảnh và chạy thử ngày 1–3 (gợi ý chạy Chính 1 trước). Ảnh cần tạo: xem `lam-son/BAN-GIAO-LAM-SON-NGAY-1-3.md` mục 3.
2. Xem kết quả tập thử Chính 4 (PC224): ưng thì chuyển trận tập 2, 5, 7, 10 sang vẽ mực.
3. Viết tiếp ngày 4–12 theo `lam-son/KE-HOACH-12-TAP-BAN-3.md` (thoại hài bản anh gửi 16/12 đã nằm trong kế hoạch).
4. Câu hỏi chờ trả lời:
   - Tiếng trống trận làm âm thanh hiện trường.
   - Cờ.
   - Hook tập 4 có nặng quá không.
   - Tên tập Chính 2, 6, 11.
   - Có cho vài lính tóc ngắn lẫn trong đám đông không.
5. Sử cần tra:
   - Lạc Thủy: tháng diễn ra trận và địa hình.
   - Danh sách hội thề Lũng Nhai.
   - Tướng ở Khôi Huyện.
   - Thứ tự và tháng các trận Khả Lưu, Bồ Ải, Trà Lân.
   - Đường tiến quân trận Chúc Động.
   - Năm nhà Minh ra lệ về đầu tóc.

**Khác:**
- `explainer-video` (cách a hoặc b), `sfx-kit`: chờ anh quyết.
- File khóa phong cách PC224 anh nhắc (`mau-prompt-thuy-mac-16-12.md`, `mau-prompt-thuy-mac-vao-doi-that-16-12.md`): chưa nhận được.

**Ý tưởng sau Lam Sơn (đã bàn trước):**
- Hai Bà Trưng: dịp 8/3, giỗ mùng 6 tháng 2 âm lịch.
- Bản dài 950 năm Như Nguyệt.
- Giỗ Tổ khoảng 16/4/2027.
- 600 năm Lam Sơn (1427 → 2027); mùng 2 Tết 2027 là 7/2.
- Tết Đinh Mùi 6/2/2027.

Các ngày âm lịch quy đổi mới tính gần đúng, cần tra lại trước khi chốt.

---

## 13. Tiếp thị liên kết Shopee (luật em đặt, anh đã đồng ý)

- Anh phải **đã dùng thật** sản phẩm trước khi gắn link (Luật Quảng cáo sửa đổi 2025).
- Bài đăng ghi **"Tiếp thị liên kết · Video AI tái hiện"**.
- Đồ thời xưa ở trong clip; sản phẩm thật chỉ ở 5 giây cuối, anh tự quay. Clip Muse không có bao bì, logo.
- Không nói công dụng sức khỏe. Nhân vật không chê sản phẩm.
- Món hợp kênh:

| Sản phẩm | Hoa hồng ước tính |
|---|---|
| Heo đất Bát Tràng | ~11% |
| Muối tiêu lá chanh Tây Ninh | ~14% |
| Chân gà Bà Tuyết | ~11% |
| Trà thảo mộc | ~16% |
| Sách Truyện kể Anh Hùng Lịch Sử Việt Nam | ~10% |
| Gạo nếp cái hoa vàng | anh kiểm tra |
| Khô gà | anh kiểm tra |

- Kế hoạch ngoại truyện có link: `nhu-nguyet-1077/NGOAI-TRUYEN-CO-LINK.md`.

---

## 14. Các bài học quan trọng (tóm tắt)

1. **Muse làm tốt cảnh ít người, máy gần, một cú máy liền**; hỏng khi nhét nhiều cảnh cắt cứng vào 10 giây, hoặc đám đông đánh nhau rõ mặt.
2. **Hoành tráng nhờ cú máy và quy mô** (flycam, hàng người tràn khung, bóng ngược sáng), không nhờ cắt nhiều.
3. **Prompt ngắn với khối khóa dán y nguyên** ổn định hơn prompt dài tả kỹ.
4. **Hài cần gương mặt diễn được**: cảnh thật hoặc hoạt hình có mặt; chất liệu thủ công đẹp nhưng không bật cười.
5. **Ngón tay đếm luôn lệch**: đếm bằng gõ đồ vật.
6. **Khóa trang phục bằng cả chữ lẫn ảnh mẫu**, nếu không mỗi clip một kiểu.
7. **Một bản duy nhất mỗi tập**: làm hai bản (60 giây + 40 giây) khiến kịch bản rối.
8. Ghi rõ mức tin cậy sử liệu (A/B/hư cấu) ở mọi tập; dựng hình hợp lý phải nói là dựng.
