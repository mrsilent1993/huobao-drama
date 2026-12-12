# Mông Cổ 1258 · Áp dụng nghiên cứu phong cách và kỹ thuật quay (12/12/2026)

Nguồn: 3 báo cáo Reddit, X, GitHub (`../nghien-cuu/bao-cao-*-quay-phim-2026-12-12.md`), bản tóm tắt áp dụng `../nghien-cuu/ap-dung-ky-thuat-quay-2026-12.md`, thư viện 13 phong cách và số liệu Page tuần 05–11/12.

**Không dùng clip siêu thực** trong chuỗi này (anh đã bỏ). Tập chính và tập nhỏ đều là ảnh thật tái hiện.

---

## 1. Tóm tắt: 8 thay đổi

| # | Thay đổi | Lấy từ | Áp vào |
|---|---|---|---|
| 1 | Mỗi tập chính có **một câu nghịch lý làm xương sống**, các clip đẩy nó lên dần | Reddit #1 (phân tích 331 bài) | c6–c10 viết mới. c1–c5 đổi hook ở bản 40s |
| 2 | **Tập chính 6 clip** (khoảng 60 giây) thay 8 clip. Facebook đăng **bản 40 giây** (4 clip), YouTube đăng bản đủ | Số liệu Page: tập lớn 26–43%, tập nhỏ 48–55% | c6–c10 viết 6 clip. c1–c5 thêm bản 40s (mục 5) |
| 3 | **Cắt cứng 3–4 giây một lần** trong mỗi clip | Reddit #1, PJ Ace (X #2) | Mọi clip, trừ cú cẩu kết và clip nối khung cuối |
| 4 | **Tên chuyển động máy quay viết đầu mỗi shot** | @showheyohtaki (X #1), công thức 6 phần | Mọi prompt |
| 5 | **Ảnh mẫu 6 góc** cho nhân vật lặp lại | X #4, X #6, Reddit #4 | Anh Tư, cai đội, lính Mông Cổ, ngựa Mông Cổ |
| 6 | **Dòng Style mới** có "lỗi máy quay thật" và **danh sách cấm** | Reddit, X #5, X #7, X #8 | Mọi prompt |
| 7 | **Ảnh trước, video sau**: mỗi cảnh lớn tạo khung đầu bằng ảnh, rồi mới làm video | Reddit (85% cảnh dùng một ảnh neo) | Giữ cách c1–c5 đang làm |
| 8 | **Thứ quen thuộc chạy suốt chuỗi: cái nồi** (mất ở c5, tìm lại ở c10, nhưng mất vung) | Reddit #1 | c6–c10, n6–n10, nối với clip "Cái nồi nghìn năm" |

**Bỏ time-lapse** ở c6–c10, đúng như anh đã bỏ ở c4. Chỗ time-lapse cũ thay bằng cảnh flycam hoặc cẩu máy. Ba video quảng bá qb1–qb3 đã làm xong thì giữ nguyên.

---

## 2. Khuôn prompt chuẩn cho chuỗi

Thứ tự bắt buộc trong mỗi shot: **[máy quay] → [chủ thể + một hành động] → [nguồn sáng]**. Mỗi shot chỉ có một chuyển động máy và một hành động.

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic AI historical film, Đại Việt, winter 1257–1258. [Nhân vật] is the same as image_1 in every shot. Multi-shot sequence with hard cuts:

RHYTHM: [một câu về nhịp của clip]. If [lỗi hay gặp nhất], it is wrong.
[TÊN] RULE - VERY IMPORTANT: [tối đa 1–2 luật cho chỗ hay hỏng: cái nồi, hai bên không chạm nhau, người thật chỉ ở xa].

Shot 1, 0-3s, [cỡ cảnh + ống kính + tên chuyển động]: [chủ thể làm một việc], [nguồn sáng]. Avoid: [2–3 lỗi riêng của shot].
Shot 2, 3-7s, hard cut, [cỡ cảnh + ống kính + tên chuyển động]: [...]. Avoid: [...].
Shot 3, 7-10s, hard cut, [cỡ cảnh + ống kính + tên chuyển động]: [...]. Avoid: [...].

Audio: only [người nói] speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "[lời]". [giọng]. Nobody else speaks. Under it: [âm thanh nền cụ thể].

Style: [dòng Style chuẩn ở mục 2.2]
```

Hai dòng RHYTHM, RULE và chữ "Avoid" sau từng shot lấy từ kho 205 prompt Muse (`../nghien-cuu/ap-dung-kho-205-prompt-muse.md`, mục 1.3 và 1.4).

**Ngoại lệ, viết một cú máy liền** (không cắt):
- clip cuối có cú cẩu lên lộ toàn cảnh, Anh Tư tí hon;
- clip nối khung cuối của tập nhỏ;
- shot có lời thoại cận mặt dài trên 5 giây.

### 2.1. Từ điển chuyển động máy dùng cho chuỗi

Đối chiếu với `../NGU-PHAP-MAY-QUAY-MUSE.md`. Mỗi kiểu ghi kèm lúc nên dùng.

| Tên ghi trong prompt | Dùng khi |
|---|---|
| `crane up reveal over a foreground [vật]` | Mở tập, kết tập. Luôn có vật mốc ở tiền cảnh: mái ngói, cọc, mũi thuyền, cành tre |
| `high aerial drone, slow forward drift` | Đoàn quân, đoàn thuyền "như sợi chỉ" |
| `top-down bird's-eye view, locked` | Thuyền rời bến, đội hình, mưa tên chỉ là vệt xa |
| `slow dolly push-in` | Tiến vào một chi tiết: con ngựa gầy, chum gạo trống, chữ nước trên mạn thuyền |
| `lateral tracking shot` | Đi và nói, hàng người chèo, đoàn dân xuôi sông |
| `low-angle silhouette against the [giờ xanh / bình minh]` | Kỵ binh trên đèo, người chèo nhấc mái chèo |
| `rack focus from [tiền] to [hậu]` | Chuyển chú ý giữa Anh Tư và việc lớn phía sau |
| `pull-back reveal` | Câu chốt hài: lùi ra để lộ cái bất ngờ |
| `over-the-shoulder from behind [người thật]` | Vua, Trần Thủ Độ, Trần Nhật Hiệu, Lê Phụ Trần (chỉ quay sau lưng) |
| `static locked-off wide` | Phố trống, mặt sông trống: sự im lặng là nội dung |

### 2.2. Dòng Style chuẩn

```
Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, slight handheld micro-shake on ground shots and perfectly smooth crane and drone moves, natural highlight roll-off, real skin texture with pores, sweat and dirt, natural fabric wrinkles, slightly desaturated earthy palette of indigo, mud brown and misty blue-green, soft motivated light from a visible source. Trần soldiers: topknots, blackened teeth, bare feet, brown and indigo cotton, rattan shields, no metal helmets. Mongol soldiers: brown and grey deel robes with fur trim, fur hats, leather lamellar armour, horn bows, short stocky horses with thick manes. No glossy CGI, no game render, no plastic skin, no beauty filter, no heavy HDR, no anime, no fantasy armour, NO Chinese Song, Ming or Qing costumes, NO Japanese samurai armour, NO Korean hanbok, NO wuxia ribbons, NO Forbidden-City palace roofs, no flags, no blood, no corpses, no children, no text, no watermark.
```

**Lý do có danh sách cấm:** theo X #7, phong cách chỉ giữ được khi prompt ghi rõ thứ cấm. Không cấm thì model trôi về kiểu mặc định: giáp fantasy, da nhựa, HDR.

**Màu chuỗi Mông Cổ:** chàm, nâu bùn, xanh sương. Tập nào cũng đặt cảnh lớn vào giờ xanh, rạng sáng có sương hoặc hoàng hôn vàng, không dùng nắng trưa. Đây là "dấu nhận" của chuỗi, khác với tông vàng bụi của Như Nguyệt.

### 2.3. Hậu kỳ khử vẻ AI (tùy chọn, chạy trước `tiktok.py`)

Theo Reddit: thêm hạt phim 20–40% và giảm bão hòa 10–15%.

```
ffmpeg -i vao.mp4 -vf "noise=alls=10:allf=t,eq=saturation=0.88" -c:a copy ra.mp4
```

Chạy thử trên một clip trước. Nếu thấy bẩn thì hạ `alls` xuống 6.

---

## 3. Ảnh mẫu 6 góc (tạo một lần, dùng cho cả chuỗi)

| File | Nhân vật | Dùng ở |
|---|---|---|
| `../nhan-vat/anh_tu_sheet.png` | Anh Tư, trang phục Trần. Prompt có sẵn ở `../nghien-cuu/ap-dung-ky-thuat-quay-2026-12.md`, mục 3 | Mọi clip có Anh Tư |
| `cai_doi_sheet.png` | Cai đội | Các clip có cai đội |
| `linh_mong_co_sheet.png` | Lính Mông Cổ trẻ không tên | c3, c8, n3, n8 |
| `ngua_mong_co_sheet.png` | Con ngựa gầy | c8, n8, ngoại truyện ảnh thật nếu làm |

**Cai đội:**
```
Character reference sheet, 16:9, six panels on a plain light-grey studio background with even soft light. The SAME man in every panel, 100% identical face, hair, build and costume: a stocky Vietnamese man around 45, weathered dark-tanned face, deep frown lines, a short greying beard, small topknot under a dark indigo cloth headband, blackened teeth, a coarse indigo cotton tunic with a brown sash, loose black trousers, barefoot, a rattan shield on his back. Top row: full body front, side (facing left), back, standing with hands on hips. Bottom row: head-and-shoulders close-up front, side profile, back of the head. Photorealistic, real skin texture with pores, natural fabric wrinkles, 35mm film look, neutral color. No text, no labels, no watermark, no other people.
```

**Lính Mông Cổ không tên:**
```
Character reference sheet, 16:9, six panels on a plain light-grey studio background with even soft light. The SAME young man in every panel, 100% identical face and costume: a Mongol soldier around 20, wind-burned cheeks, narrow tired eyes, chapped lips, thin and hungry-looking, a fur-trimmed brown wool deel robe tied with a cloth belt, a round fur hat with ear flaps, worn leather lamellar vest, soft leather boots, a horn bow case at his hip. He looks homesick, not fierce. Top row: full body front, side, back. Bottom row: head-and-shoulders close-up front, side profile, back of the head. Photorealistic, real skin texture, natural wrinkles in wool and leather, 35mm film look. No weapons drawn, no blood, no text, no watermark, no other people.
```

**Ngựa Mông Cổ:**
```
Character reference sheet, 16:9, three panels (front, side, back) on a plain light-grey studio background with even soft light. The SAME horse in every panel: a short, stocky Mongolian steppe horse, dun-brown coat with a dark dorsal stripe, a big head, a thick shaggy mane and long tail, visibly thin with ribs showing slightly, tired gentle eyes, a worn simple leather bridle, no saddle, no rider. Photorealistic, real hair and coat texture, mud on the legs, 35mm film look. No text, no watermark.
```

**Cách đính kèm:** mỗi clip đính kèm sheet của **những nhân vật có trong clip đó, tối đa 2 sheet**, cộng ảnh khung đầu nếu có. Không nối khung cuối quá 4 clip liền.

---

## 4. Tập chính c6–c10: 6 clip, xương sống nghịch lý

**Khung chung 6 clip:**
- Clip 1: cảnh lớn mở tập, nêu nghịch lý.
- Clip 2 và 3: đẩy nghịch lý lên.
- Clip 4: Anh Tư hoặc cai đội có câu hài (đúng một người nói).
- Clip 5: lật.
- Clip 6: cẩu lên kết tập, Anh Tư tí hon.

Lời trong các bảng dưới là lời nháp; khi viết từng tập sẽ chốt lại cho đủ 16–22 chữ.

Bản 40 giây cho Facebook lấy clip **1, 3, 5, 6**.

### c6 · Thăng Long bỏ trống (27/1)
- **Nghịch lý:** giặc chiếm được kinh thành mà không gặp một ai.
- **Hook:** `Giặc vào kinh thành / không gặp / một ai`

| Clip | Máy | Nội dung |
|---|---|---|
| 1 | Cẩu lên qua mái ngói tiền cảnh, rạng sáng sương | Thăng Long tấp nập, khói bếp khắp phố |
| 2 | Tracking ngang, cắt cứng | Dân khuân thóc, nồi niêu, chum vại xuống thuyền |
| 3 | Flycam cao lướt chậm, hoàng hôn | Đoàn thuyền dân xuôi sông Hồng như sợi chỉ |
| 4 | Đi và nói | Anh Tư (mất nồi từ c5): "Nhà nào cũng mang nồi theo. Riêng em mất nồi rồi… nên em gánh hộ nồi cả phố." |
| 5 | Góc thấp, bóng đen, sương | Kỵ binh Mông Cổ qua cổng thành mở toang, phố trống, cửa đung đưa trong gió |
| 6 | Cẩu lên từ mũi thuyền | Kinh thành trống xa dần trên sông, Anh Tư tí hon ngoái lại |

### c7 · Hai câu trả lời (28/1)
- **Nghịch lý:** cùng một câu hỏi, một người bảo sang Tống, một người bảo đừng lo.
- **Hook:** `Một người bảo / sang Tống / một người bảo / đừng lo`

| Clip | Máy | Nội dung |
|---|---|---|
| 1 | Cẩu lên từ mặt nước, giờ xanh | Bến Thiên Mạc, thuyền các nơi tụ về |
| 2 | Qua vai từ sau lưng, dolly vào chậm | Trần Nhật Hiệu chấm nước viết hai chữ lên mạn thuyền. Chữ tan dần |
| 3 | Đi và nói | Anh Tư: "Em không biết chữ. Nhưng thấy hai chữ tan trên mạn thuyền… em biết chữ ấy không hay." |
| 4 | Qua vai từ sau lưng, chuyển nét | Trần Thủ Độ, câu "Đầu thần chưa rơi xuống đất, xin bệ hạ đừng lo" (mức A) |
| 5 | Cận, cầm tay | Cai đội: "Thằng Tư! Nghe chưa? Đầu còn là còn đánh. Mày còn đầu thì cầm chèo mà chèo!" |
| 6 | Cẩu lên | Thuyền vua neo giữa dòng (xa), Anh Tư tí hon chèo trên thuyền nhỏ |

### c8 · Chín ngày trong thành trống (29/1)
- **Nghịch lý:** chiếm được kinh thành mà không có gì ăn. Kể từ phía bên kia, bằng cảm thông.
- **Hook:** `Chiếm được kinh thành / mà không / có gì ăn`

| Clip | Máy | Nội dung |
|---|---|---|
| 1 | Dolly vào chậm dọc phố vắng, sương | Con ngựa gầy đứng giữa đường (`ngua_mong_co_sheet.png`) |
| 2 | Cận, cắt cứng | Lính Mông Cổ trẻ mở từng chum: trống. Lật nồi: trống |
| 3 | Khung cố định rộng | Bếp trại Mông Cổ, khói thưa dần ngày qua ngày (bằng cắt cứng, không dùng time-lapse) |
| 4 | Qua vai lính Mông Cổ | Thấy sứ giả bị trói (còn sống, không nói chuyện sứ chết) |
| 5 | Đi và nói, ngoài thành | Anh Tư nằm ở bãi sông ngoài thành nhìn khói: "Em đói thật… mà nhìn khói bên kia thưa dần, hóa ra bên trong còn đói hơn." |
| 6 | Cẩu lên | Thành trống lúc hoàng hôn, khói thưa, Anh Tư tí hon trên đê ngoài thành |

### c9 · Đêm trước Đông Bộ Đầu (30/1)
- **Nghịch lý:** đi đánh giặc mà cả đoàn không được phát ra một tiếng.
- **Hook:** `Cả đoàn thuyền / không được / phát ra một tiếng`

| Clip | Máy | Nội dung |
|---|---|---|
| 1 | Flycam cao, đêm sang giờ xanh | Hàng thuyền ngược sông Hồng không đèn |
| 2 | Bóng đen góc thấp | Hàng người chèo, mái chèo nhấc lên đều, nước nhỏ giọt |
| 3 | Cận, thì thầm | Cai đội: "Thằng Tư! Mái chèo mà kêu một tiếng, tao thả mày xuống sông bơi về kinh!" |
| 4 | Cận rồi kéo lùi | Anh Tư: "Cả sông không một tiếng động. Chỉ có cái bụng đói của em… kêu to nhất đoàn." Kéo lùi lộ cả thuyền quay nhìn |
| 5 | Chuyển nét từ mái chèo tiền cảnh | Thuyền vua và Thái tử (xa, mờ sương) |
| 6 | Cẩu lên từ mũi thuyền | Đoàn thuyền trong sương rạng sáng, Anh Tư tí hon |

### c10 · Đông Bộ Đầu (31/1, hoặc ngày đúng 24 tháng Chạp)
- **Nghịch lý:** đánh trận xong vẫn về kịp ăn Tết.
- **Hook:** `Đánh trận / mà về kịp / ăn Tết`

| Clip | Máy | Nội dung |
|---|---|---|
| 1 | Cẩu lên từ mũi thuyền, mặt trời mọc | Thuyền đổ vào bến Đông Bộ Đầu. Trận chỉ nghe tiếng |
| 2 | Tracking ngang, cắt cứng | Quân Trần lên bờ chạy vào kinh. Quân Mông Cổ lên ngựa rút, hai bên không chạm nhau |
| 3 | Flycam xa | Ở Quy Hóa, dân binh chặn đường rút (mức A), chỉ thấy bóng người trên núi và đá lăn xa |
| 4 | Đi và nói | Anh Tư về phố cũ: bà cụ ở n6 trả lại cái nồi trôi dạt. "Bà nhặt được nồi của em ở bãi sông. Nồi còn nguyên… chỉ mất cái vung." |
| 5 | Khung cố định | Khói bếp nhóm lại từng nhà, trước–sau với c6 |
| 6 | Cẩu lên qua mái ngói | Kinh thành sống lại, Anh Tư tí hon ôm nồi. Anh Tư nói: "Cai đội bảo: sắp Tết rồi, ra chợ mua lá dong." |

**Mạch cái nồi:**
- c4: ôm nồi chạy.
- c5: mất nồi trên sông.
- c6: gánh hộ nồi cả phố.
- c10: lấy lại nồi, mất vung.
- Clip "Cái nồi nghìn năm": "cái vung mất từ năm 1258".

Thứ quen thuộc này nối cả kênh.

---

## 5. c1–c5 đã làm: thêm bản 40 giây cho Facebook (không tạo video mới)

Các file `*-40s.plan.txt` nằm cùng thư mục, lấy 4 clip có sẵn và đổi hook sang nghịch lý.

| Tập | Giữ clip | Mạch 40 giây | Hook mới |
|---|---|---|---|
| c1 Sứ giả không về | 1, 4, 6, 8 | Sứ đến đòi hàng → vua giam sứ → Anh Tư canh ngục, không được về ăn cơm → "mai ra biên giới canh tiếp" | `Giặc đòi hàng / vua giam luôn / người đưa thư` |
| c2 Sửa khí giới | 1, 3, 6, 8 | Chiếu vua → kéo bễ lò rèn → nhìn mây tưởng giặc → bụi thật, đánh trống | `Canh cả tháng / chỉ thấy mây… / rồi một sáng` |
| c3 Từ thượng nguồn | 1, 3, 4, 8 | Giặc theo sông Thao xuống → lính Mông Cổ nhớ nhà → lửa hiệu → con trâu nhớ nhà nhất đồn | `Giặc không đến / từ phía bắc` |
| c4 Bình Lệ Nguyên | — | Đã có bản 30 giây trong file tập, dùng bản đó | Giữ nguyên |
| c5 Lê Phụ Trần | 2, 5, 7, 8 | Khuyên vua lui → ván che tên → chèo đêm mưa → mất cái nồi | `Che vua / khỏi mưa tên / bằng… tấm ván` |

Lệnh dựng (chạy trong thư mục có clip):
```
python3 ../tools/tiktok.py mc1258-c1-su-gia-khong-ve-40s.plan.txt mc1258-c1-su-gia-khong-ve-40s.mp4
python3 ../tools/tiktok.py mc1258-c2-sua-khi-gioi-ca-nuoc-40s.plan.txt mc1258-c2-sua-khi-gioi-ca-nuoc-40s.mp4
python3 ../tools/tiktok.py mc1258-c3-tu-thuong-nguon-song-thao-40s.plan.txt mc1258-c3-tu-thuong-nguon-song-thao-40s.mp4
python3 ../tools/tiktok.py mc1258-c5-le-phu-tran-cuu-vua-40s.plan.txt mc1258-c5-le-phu-tran-cuu-vua-40s.mp4
```

c1–c5 không viết lại prompt, vì anh có thể đã tạo video. Nếu clip nào chưa tạo, thay dòng Style cũ bằng dòng Style chuẩn ở mục 2.2 trước khi tạo.

---

## 6. Tập nhỏ n6–n10

Giữ kiểu đi và nói 4 clip, 4 nhịp hài. Thêm:
- Mỗi clip có **một gag hình**, quay ảnh thật, không siêu thực.
- Mỗi clip đính kèm `anh_tu_sheet.png`, kể cả khi nối khung cuối.
- **Thứ quen thuộc của từng tập:**
  - n6: cái chạn bà cụ (bà cụ quay lại ở c10).
  - n7: nắm cơm.
  - n8: con ngựa gầy (gài trước cho ngoại truyện "Con ngựa ở lại").
  - n9: mái chèo.
  - n10: cái nồi.
- **Hook nghịch lý ≤16 ký tự mỗi dòng.** Ví dụ n7: `Chạy giặc / mà em / béo lên`.

---

## 7. Phong cách trong thư viện 13 dùng cho chuỗi này

| Phần | Phong cách |
|---|---|
| Tập chính, tập nhỏ, quảng bá | **Ảnh thật tái hiện** theo dòng Style mục 2.2. Không đổi |
| Ngoại truyện "Con ngựa ở lại" | 02, búp bê len chọc kim (đã viết) |
| Ngoại truyện "Về nhà ăn Tết" | 12, tranh dân gian Việt hóa (bản demo, chờ anh duyệt) |
| Clip ngoài lề "Cái nồi nghìn năm" | 03, đất sét (đã viết) |

**Nguyên tắc:** phong cách lạ chỉ dùng cho ngoại truyện, không chen vào tập chính. Nhờ vậy tập chính giữ được độ tin của phần tái hiện sử.

---

## 8. Kiểm tra trước khi tạo mỗi tập

- [ ] **Một lần trước c6:** thử ảnh mẫu theo `../nghien-cuu/ap-dung-kho-205-prompt-muse.md` mục 1.2 (cùng clip, có và không có ảnh mẫu). Nếu ảnh mẫu không giúp gì, chuyển sang ảnh khung đầu.

- [ ] Có câu nghịch lý làm xương sống; hook mỗi dòng ≤16 ký tự.
- [ ] 6 clip. Clip 1 là cảnh lớn, clip 6 cẩu lên với Anh Tư tí hon.
- [ ] Mỗi shot bắt đầu bằng tên chuyển động máy. Cắt cứng 3–4 giây, trừ các ngoại lệ ở mục 2.
- [ ] Đính kèm đúng sheet nhân vật (tối đa 2) và ảnh khung đầu.
- [ ] Dòng Style chuẩn có danh sách cấm.
- [ ] Lời: một người nói mỗi clip, 16–22 chữ, 1,9–3,0 chữ/giây, phụ đề ≤25 ký tự mỗi dòng, ≤6 dòng.
- [ ] Có cái nồi hoặc thứ quen thuộc của tập.
- [ ] Không cờ, máu, trẻ em, số quân; người thật chỉ ở xa hoặc sau lưng; hai bên không chạm nhau.
- [ ] Có file plan bản đủ và bản 40 giây.
