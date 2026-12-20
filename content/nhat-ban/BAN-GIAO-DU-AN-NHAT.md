# Bàn giao: Dự án Nhật Bản (tách riêng, 19/12/2026)

Dự án mới, **chỉ làm lịch sử Nhật Bản**, **nhân vật mới** (không dùng Anh Tư, không dùng cai đội). Chép nguyên **phong cách tập nhỏ hài cảnh thật** của chuỗi Lam Sơn bản 3–4. Mọi file của dự án nằm trong `content/nhat-ban/`; không sửa file của kênh Đại Việt.

## 0. Đoạn dán vào đầu session mới

```
Đây là dự án Nhật Bản tách riêng từ kênh "POV – Một Ngày Ở Đại Việt".
Đọc content/nhat-ban/BAN-GIAO-DU-AN-NHAT.md trước khi làm gì.
Chỉ làm trong content/nhat-ban/. Nhân vật mới, không dùng Anh Tư.
Việc đầu tiên: hỏi anh chọn nhân vật và giai đoạn (mục 4, mục 8), rồi làm lại demo "Bát cà muối" bằng nhân vật mới.
Trả lời tiếng Việt, gọi "anh", xưng "em".
```

## 1. Cách làm việc với anh (giữ như kênh cũ)

- Trả lời **tiếng Việt**, ngắn gọn, có bảng khi so sánh. Gọi "anh", xưng "em".
- Anh nhắn rất ngắn ("ok", "làm tập 2"). Hiểu theo ngữ cảnh gần nhất và **làm luôn**, không hỏi lại việc đã rõ.
- Anh chê thì **viết lại hẳn**, không vá nhẹ.
- Anh thích khung cảnh **điện ảnh, hoành tráng**; hài **nhắm vào chính nhân vật chính**.
- Mỗi việc xong: kiểm tra, xuất Word, đẩy git, **gửi file .md (và .docx) cho anh**, tóm tắt tiếng Việt.
- Nói rõ chỗ chưa chắc về sử liệu (xếp mức A/B), không bịa.

## 2. Luật bảo mật (giữ ở mọi dự án)

- Email và thông tin cá nhân của anh là riêng tư, không đưa ra dịch vụ ngoài.
- Không ghi tên hay mã model AI vào commit, file, bài đăng.
- Chỉ đẩy lên nhánh được giao; không tạo PR nếu anh không bảo; không force-push.
- Không bao giờ bảo anh dán mật khẩu, API key vào chat. Không dùng và không xin cookie YouTube.
- **Muse4AI:** API chỉ chạy localhost, không mở tunnel, không gửi key qua chat.
- **useapi.net:** token chỉ nằm trong biến môi trường `USEAPI_TOKEN`, không truyền qua tham số dòng lệnh, không gửi qua chat; dùng **tài khoản Muse phụ**.
- **Skill, repo GitHub lạ:** chỉ chép file chữ, không chạy code trong repo lạ.
- Commit kết thúc bằng dòng `Co-Authored-By` và `Claude-Session` theo hướng dẫn của session.

## 3. Phong cách chép sang: tập nhỏ hài cảnh thật

**Độ dài và khung:** 4 clip × 10 giây, khoảng 40 giây (30–40 giây), dọc 9:16, **một bản duy nhất** cho TikTok, YouTube Shorts, Facebook. Khung hài 4 nhịp: **gieo, đẩy, lật, chốt**; cả 4 clip đều hài.

**Lời:**
- Mỗi clip **một người nói**, 16–22 chữ, nói từ giây 0.4 đến 9.2.
- Nhân vật chính kể cả 4 clip, nói thẳng vào máy hoặc **giọng nghĩ** (môi không mấp máy) khi cảnh cần im lặng.
- Năm viết bằng chữ trong lời. Hook ≤16 ký tự mỗi dòng, 2 dòng.

**Chữ trên hình:** không phụ đề, không câu cuối màn hình. Chỉ giữ hook, chữ mốc (nơi · năm) ở clip 1, nhãn `AI tái hiện · lời thoại hư cấu`.

**Hình:** cảnh thật, khối `LOOK` Nhật (dưới đây) dán y nguyên cuối mỗi prompt, kèm một dòng `GRADE:` riêng từng clip. Ảnh mẫu nhân vật đính kèm ở mọi clip. Mỗi tập nhỏ có **một kỹ thuật quay hài riêng** (demo: khung tĩnh thấp cân đối, giây 7 đẩy nhanh vào mặt).

**Cấm:**
- Không máu, không cảnh chết, không số quân, **không trẻ em**.
- Không cờ (hỏi anh về cờ lưng sashimono, mục 8).
- Không chữ, không thư pháp, không triện, không biển hiệu, không thương hiệu, không đồ hiện đại.
- Nhân vật lịch sử thật chỉ ở xa hoặc quay lưng, **không nói**.
- Phe đối địch không tên, đàng hoàng, không bị chế giễu. Người Nhật trong phim luôn được tôn trọng; hài nhắm vào nhân vật chính.
- Không tua nhanh thời gian, không sai niên đại.
- Không đếm bằng ngón tay: đếm bằng cách gõ vào đồ vật, hàng lối chạy ra ngoài khung, prompt không ghi số cụ thể.
- Không chỉ trỏ bằng một ngón tay (dùng cả bàn tay).

**Âm thanh:** không nhạc nền; chỉ tiếng hiện trường. Cuối dòng Audio luôn có `No music.`

**Máy quay:** không xoay vòng quanh hai người; lia nhanh tối đa một lần, một hướng; tối đa 4 dòng `RULE - VERY IMPORTANT` mỗi clip (thường 2).

**Cấu trúc prompt một clip:**
```
Vertical 9:16 video, 10 seconds, <bối cảnh, năm>. <The video starts exactly on image_1.> One continuous ...

<Tên> is the same man as image_N: <khối mô tả nhân vật>.

RHYTHM: <cái hài của clip>. If <lỗi hay gặp>, it is wrong.
<X> RULE - VERY IMPORTANT: ...
ONE VOICE RULE - VERY IMPORTANT: only <tên> speaks.   (hoặc INNER VOICE RULE)

0-3s: ...
3-7s: ...
7-10s: ... Avoid: a cut.

Audio: <tên> speaks in Vietnamese, from 0.4s to 9.2s, exactly: "<câu>" <khối giọng> Under it: <tiếng hiện trường>. No music.

<LOOK> GRADE: ...
```

**Khối `LOOK` Nhật (dán y nguyên):**
```
LOOK: Cinematic historical film in the look of film concept art: realistic but slightly painterly, volumetric light through mist or soft window light, layered depth, fine film grain, natural skin texture. Japan, around 1600; Japanese, not Chinese or Korean, clothing and architecture. No text, no letters, no calligraphy, no signs, no flags, no logos, no watermark, no modern objects, no glossy video-game look, no children.
```
(Đổi năm theo giai đoạn anh chọn. Bản demo có thêm câu về người Việt giữ áo Việt; bỏ câu đó khi dùng nhân vật Nhật.)

## 4. Nhân vật mới: em đề xuất 3 hướng, chờ anh chọn

Tên là tạm đặt, anh đổi tự do. Chọn xong thì: viết khối mô tả tiếng Anh cố định + khối giọng, tạo ảnh mẫu `<ten>_ref.png`, dán khối y nguyên ở mọi clip.

| | Nhân vật | Giai đoạn | Hài kiểu gì |
|---|---|---|---|
| A | **Gon**, lính bộ ashigaru nghèo, khoảng 30 tuổi | Chiến Quốc, khoảng 1560–1600 | Lính quèn đi theo các trận lớn, luôn đói, luôn bị sai vặt, than thở tỉnh bơ (gần Anh Tư nhất) |
| B | **Kiku**, cô chủ quán trà ven đường Tōkaidō, khoảng 25 tuổi | Edo, khoảng 1800 | Nhìn cả nước Nhật đi ngang quán: samurai, sứ giả, khách hành hương; bình luận khô khốc |
| C | **Tarō**, anh phu khiêng kiệu, khoảng 35 tuổi | Edo, khoảng 1700–1850 | Khiêng đủ loại người quyền quý; chuyện lịch sử nhìn từ đôi vai mỏi |

Gợi ý khối mô tả cho A (để sửa):
```
lean Japanese man around 30, sun-darkened skin, untidy short topknot, stubble, a small scar on the chin, patched indigo hemp jacket and short trousers, a battered conical lacquered war hat (jingasa) on his back, straw sandals
```
Giọng gợi ý: `His voice: a dry, slightly nasal male voice around 30, natural Northern Vietnamese (Hà Nội) accent, deadpan.` (nếu anh chọn lồng tiếng Việt, mục 8).

## 5. Demo đã làm (mẫu phong cách)

`mau/nb-n1-bat-ca-muoi.md` (+ `.plan.txt`, `.docx`): trà đạo khoảng năm 1600, 4 clip, khung tĩnh + đẩy nhanh, clip 2–4 giọng nghĩ, ảnh mẫu ông chủ trà `nb-chu-tra-ref.png`, khung đầu clip 3 `nb-n1-canh-bat.png`, clip 4 nối khung cuối clip 3. **Demo dùng Anh Tư** nên chỉ là mẫu phong cách; anh không muốn dùng Anh Tư cho dự án này. Việc đầu tiên của session mới: viết lại demo bằng nhân vật mới (ý tưởng bát hoa lam Việt trong trà đạo có thể giữ hoặc bỏ).

## 6. Công cụ (dùng chung `content/tools/`)

Chạy từ `content/nhat-ban/`:
- Chạy thử: `USEAPI_TOKEN=x python3 ../tools/useapi_muse.py <file>.md --dry-run` (chỉ được phép báo thiếu ảnh).
- Tạo thật (phía anh): `useapi_muse.py <file>.md --clips 1` thử trước, rồi cả tập; `--redo N` làm lại một clip.
- Dựng: `python3 ../tools/tiktok.py <file>.plan.txt <file>.mp4`.

Cách `useapi_muse.py` đọc file `.md`: mục `## Clip N`; dòng `File Muse: \`x.mp4\``; `Ảnh khung đầu: \`x.png\`` (thành image_1); `Đính kèm: \`a.png\`, \`b.png\`` (image_2, image_3… theo thứ tự); khối ``` đầu tiên là prompt. Khung đầu `<file>-N-cuoi.png` được cắt tự động từ clip trước.

**`.plan.txt` tập nhỏ:**
```
hook: Dòng 1 / dòng 2
nhan: AI tái hiện · lời thoại hư cấu
chuyen: cat
clip: <file>-1.mp4 | Nơi · năm
clip: <file>-2.mp4 |
clip: <file>-3.mp4 |
clip: <file>-4.mp4 |
```

## 7. Quy trình một tập

1. Viết `.md` theo mẫu `mau/nb-n1-bat-ca-muoi.md`.
2. Python kiểm tra: mỗi câu 16–22 chữ, hook ≤16 ký tự/dòng, ≤4 RULE/clip.
3. Chạy thử `--dry-run`.
4. Viết `.plan.txt`.
5. `pandoc <file>.md -o <file>.docx`.
6. Cập nhật `content/nhat-ban/LICH-DANG.md` (tạo khi có lịch).
7. Commit, push lên nhánh của session.
8. Gửi file cho anh, tóm tắt tiếng Việt.

Skill hữu ích đã có trong `.claude/skills/`: `funny-reels`, `seedance-meme-comedy`, `cinematic-director-video`, `cinematic-director-image`, `seedance-prompt-library`, `standup-script`. Skill sử: `historian-analyst`, `historical-fiction-master`.

## 8. Câu hỏi cần anh trả lời ở session mới

1. Chọn nhân vật A, B, C hay ý khác? Tên?
2. Giai đoạn chính (Chiến Quốc, Edo, khác)?
3. Lồng tiếng **tiếng Việt** (giọng Bắc, khán giả Việt) hay tiếng Nhật kèm…? (Luật hiện tại cấm phụ đề, nên em đề xuất lồng tiếng Việt.)
4. Tên kênh / tên chuỗi?
5. Chỉ làm tập nhỏ 30–40 giây, hay thêm tập lớn 50–60 giây?
6. Cờ lưng (sashimono) là đặc trưng trận Chiến Quốc: giữ luật "không cờ" hay cho phép cờ trơn không chữ, không huy hiệu?

## 9. Anh đã chọn (20/12/2026)

| Câu | Chọn |
|---|---|
| Nhân vật | **A: Gon**, lính bộ ashigaru khoảng 30 tuổi. Ảnh mẫu `gon_ref.png` (prompt ở `nb-n1-bat-tra.md`) |
| Giai đoạn | Theo nhân vật: **Chiến Quốc, khoảng 1560–1600** |
| Lồng tiếng | **Tiếng Anh**, giọng tự nhiên, không giả giọng Nhật. Lời đếm theo từ tiếng Anh, 16–22 từ/clip. Chữ trên hình (hook, mốc, nhãn `AI recreation · fictional dialogue`) cũng tiếng Anh (anh chốt giữ) |
| Cờ lưng | **Cho phép cờ trơn, không chữ, không huy hiệu** ở cảnh trận. Khi đó trong `LOOK` thay `no flags` bằng `only plain unmarked back banners, no crests, no symbols` |
| Tên kênh, tập lớn | Chưa trả lời |

Giọng cố định của Gon: `His voice: a dry, slightly nasal male voice around 30, natural neutral English, deadpan and unhurried.`

Tập 1 (bản viết lại demo): `nb-n1-bat-tra.md` · "Bát trà giá bằng cả làng".
