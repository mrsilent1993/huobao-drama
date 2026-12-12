# Áp dụng kho 205 prompt Muse Video cho kênh (12/12/2026)

**Nguồn:** `kho-205-prompt-muse-video.md`, là bản lưu nguyên của https://github.com/apimodels/muse-video-prompts (giấy phép CC-BY-4.0, mỗi prompt ghi tác giả và link gốc). Chỉ chép chữ, không chạy code của repo.

Kho có 205 prompt, chia 13 nhóm. Phần lớn là chân dung gái xinh, bạn trai POV, nhảy và thời trang, **không dùng cho kênh**. Các prompt đáng học nằm ở 5 nhóm:
- Multi-shot beat cut.
- Chinese period and historical.
- Documentary and landscape.
- Long-form and multi-clip.
- Các khuôn "Muse Video Prompt" của @sandmrk.

---

## 1. Bảy điều rút ra, xếp theo mức hữu ích

### 1.1. Muse yếu ở chi tiết lịch sử. Phải tả kỹ và cấm nhầm triều đại (MV149, MV147)

- **MV149** (@zhu185178) cảnh báo: Muse tạo video từ chữ rất mạnh, nhưng **kiến trúc và chi tiết lịch sử dễ sai** nếu dữ liệu huấn luyện không có. Vì vậy video Muse lan truyền phần lớn là thời giả tưởng hoặc phong cảnh.
- **MV147** (@PixelAigc) chữa bằng cách vừa tả trang phục từng lớp vải, vừa **cấm rõ các triều đại dễ nhầm**: `NO Tang/Ming/Qing costumes`.
- **Áp cho kênh:** dòng Style của Mông Cổ và Như Nguyệt thêm câu cấm nhầm:
  ```
  NO Chinese Song, Ming or Qing costumes, NO Japanese samurai armour, NO Korean hanbok, NO fantasy wuxia ribbons, NO Forbidden-City palace roofs.
  ```
  Ghi kèm cái Đại Việt có: búi tóc, răng đen, chân đất, áo nâu chàm, nhà sàn hoặc nhà tranh vách đất, mái ngói mũi hài. Đã có trong luật chuỗi, chỉ cần đưa vào prompt đầy đủ.

### 1.2. Muse có thể **bám ảnh mẫu rất kém**. Phải thử trước khi tin (MV149)

- MV149 viết: Muse không có khả năng tham chiếu nhiều ảnh mạnh như Seedance 2.5 hay MiniMax H3, "thử nhiều lần, gần như không có khả năng tham chiếu".
- Các prompt khác (MV001, MV190) vẫn đính kèm character sheet và báo là được. Tức là **ý kiến trái nhau**.
- Cả quy trình của kênh dựa vào đính kèm `anh_tu_ref.png`, nên **phải thử một lần cho chắc**. Cùng một clip, tạo 2 bản:
  - (a) có ảnh mẫu, prompt mở bằng "image_1 is…";
  - (b) không ảnh mẫu, chỉ tả mặt bằng chữ.

  So mặt Anh Tư ở hai bản.
- Nếu (a) không hơn (b), chuyển sang **ảnh khung đầu** (Animate image_1), vì kiểu này Muse giữ tốt hơn. Tả mặt bằng chữ thật kỹ, cố định một câu tả dùng lại ở mọi clip.

### 1.3. Khuôn "Muse Video Prompt" của @sandmrk: luật "nếu… là sai" và Avoid từng shot (MV148, MV150, MV191)

Đây là khuôn chặt nhất trong kho. Các khối:
- **Format lock:** khóa tỉ lệ khung ở dòng đầu.
- **Identity lock / Props lock:** khóa mặt, đồ, đạo cụ, ghi rõ đạo cụ xuất hiện ở clip nào.
- **World & scenes:** cảnh đặt tên A, B, C… để các clip gọi lại.
- **THE RHYTHM & FORCE:** một câu nói nhịp của clip, kết bằng **"If X, it is wrong."** Ví dụ: "If the framing widens or the pace hurries, it is wrong."
- **EMOTION ARC:** cảm xúc đi từ đâu đến đâu trong clip.
- **Avoid: …** ngay sau **từng shot**, không gom cuối prompt.
- **Scale law (never broken):** luật bất biến của cả phim.

**Áp cho kênh:** thêm 2 dòng vào khuôn 3 nhịp hiện tại, không đổi cấu trúc.
```
RHYTHM: [một câu về nhịp]. If [điều hay hỏng nhất], it is wrong.
Shot 2, 3-7s, ...: ... Avoid: [2–3 lỗi riêng của shot này].
```

Ví dụ cho c8 Mông Cổ clip 1:
```
RHYTHM: one empty street, one thin horse, nothing else moves but the wind. If any person or soldier appears in the street, it is wrong.
```

### 1.4. Luật "RẤT QUAN TRỌNG" viết hoa cho hành vi then chốt (MV147)

- MV147 viết riêng các khối `DRAGONFLY RULE - VERY IMPORTANT`, `DOOR RULE - VERY IMPORTANT`, `EXPRESSION RULE - VERY IMPORTANT` cho đúng những thứ model hay làm sai.
- **Áp cho kênh:** mỗi clip tối đa 1–2 luật, cho đúng chỗ hay hỏng:
  - `POT RULE - VERY IMPORTANT: the dented bronze pot stays tied on Anh Tư's back the whole clip.`
  - `SIDES RULE - VERY IMPORTANT: the two armies never touch; arrows only as distant streaks; nobody falls.`
  - `REAL PEOPLE RULE - VERY IMPORTANT: the king is only seen from behind, far away.`

### 1.5. Luật nối clip "không bay cảnh" (MV190)

@Kashiko_AIart rút ra khi nối nhiều clip 10 giây:
- **Mỗi phần một bối cảnh.** Model không có bản đồ nơi chốn: nó giữ ảnh đầu 1–2 giây rồi **dịch chuyển tức thời** đến nơi được tả. Viết "đi dần tới" cũng không chữa được. Muốn sang bối cảnh khác thì bắt đầu clip mới.
- **Thay một clip giữa chuỗi thì phải làm lại mọi clip sau nó**, từ khung cuối mới. Nếu không, chỗ nối tiếp theo sẽ nhảy cảnh.
- Clip nối khung cuối thì **máy giữ cố định khoảng cách**, không lia, không zoom mạnh.
- Chỗ nối dùng **crossfade 0,4–0,5 giây** khi dựng.
- Kiểm tra chỗ nối bằng ảnh ghép 1 khung mỗi giây, không chỉ nhìn một khung.

**Áp cho kênh:**
- Tập nhỏ nối khung cuối (như Ung Châu nhỏ, Về nhà ăn Tết) **không đổi bối cảnh trong cùng một clip**.
- Tập chính dùng cắt cứng thì không bị ảnh hưởng.
- `tools/useapi_muse.py --redo N` cần nhớ: nếu clip N là khung đầu cho clip sau, **phải redo cả các clip sau**. Em sẽ thêm cảnh báo vào script khi anh cần.

### 1.6. Một cú máy liền kết bằng cẩu lên thành "một chấm nhỏ" (MV166)

- MV166 (@yangleiocx3) là một cảnh làng quê ảnh thật, không siêu thực, rất gần khẩu vị kênh:
  - mưa phùn, ruộng lúa, người dắt trâu đội lá sen làm ô, chuông đồng ở cổ trâu;
  - **một cú máy liền 15 giây**, kết bằng máy bay lên cao: người nằm trên lưng trâu thành **một chấm nhỏ giữa cánh đồng vô tận**.
- Đây đúng là cú kết "Anh Tư tí hon" của kênh, viết rất cụ thể. Nên lấy làm **khuôn clip kết**.
- **Áp cho "Làng em ngày thường"** nếu anh làm lại bản ảnh thật, không siêu thực. Đổi nhân vật 16 tuổi trong prompt gốc thành người lớn, vì kênh không có trẻ em.

### 1.7. Kiểu "vlog điện thoại" giữa thời xưa (MV098) và kiểu băng DV (MV095, MV093)

- **MV098:** vlog 20 giây ở hội đèn Thượng Nguyên Trường An thời Đường. Quay tự sướng camera trước, cắt nhảy kiểu vlog, lấy nét tự động lóng ngóng, đèn lồng làm nguồn sáng duy nhất. Prompt cấm hiện điện thoại trong khung.
  - Cách quay này gần với POV của kênh. Có thể thử một **tập lẻ "Anh Tư vlog"**: Anh Tư tự quay đi chợ phiên Thăng Long, không lộ máy.
  - **Rủi ro:** người xem thấy lạ thời đại. Chỉ nên làm một bản thử.
- **MV095:** giả băng MiniDV đầu những năm 2000: màu nhạt, nhiễu số, lấy nét và phơi sáng tự đổi, máy cầm tay không chống rung, "không làm kiểu điện ảnh, không làm kiểu quảng cáo".
  - Hợp với thư mục `co-tich-cctv` và ý "Camera kho lương".
- **MV093:** làm ảnh "tự sướng hỏng" trước, rồi mới làm video từ ảnh đó, để ra vẻ thật.

---

## 2. Thứ không nên học từ kho

- Các nhóm chân dung, bạn trai POV, nhảy, thời trang nhắm tới ngoại hình và gợi cảm, không hợp kênh lịch sử.
- MV148 "Ngày thứ ba làm hoàng hậu": cung đấu bóng bẩy, đi ngược luật người thật ở xa của kênh.
- Prompt chỉ một dòng (MV193–MV204): dựa vào chế độ chat của Muse tự lên kịch bản. Kênh cần kiểm soát lời, phụ đề và luật nội dung, nên không dùng.
- Mẹo "gửi link bài X cho Muse rồi bảo đổi người trong video" (MV197): dễ dính bản quyền, không dùng.

---

## 3. Đã áp vào đâu

| Điều | Áp vào |
|---|---|
| 1.1 Cấm nhầm triều đại | Câu cấm thêm vào dòng Style chuẩn của Mông Cổ (`../mong-co-1258/AP-DUNG-KY-THUAT-QUAY.md`, mục 2.2) |
| 1.2 Thử ảnh mẫu | Việc anh làm trước khi tạo c6. Em ghi vào mục 8 (kiểm tra) của file Mông Cổ |
| 1.3 RHYTHM "if… wrong" và Avoid từng shot | Khuôn prompt mục 2 của file Mông Cổ |
| 1.4 Luật RẤT QUAN TRỌNG | Khuôn prompt mục 2 của file Mông Cổ |
| 1.5 Luật nối clip | Tập nhỏ có nối khung cuối, và cách dùng `--redo` |
| 1.6 Cú kết "chấm nhỏ" | Cú cẩu kết clip 6 c6–c10, và bản ảnh thật của "Làng em ngày thường" nếu làm |
| 1.7 Vlog, DV | Ý tưởng tập lẻ, chờ anh duyệt |
