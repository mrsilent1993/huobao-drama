# 12 Con Giáp Thuần Việt · Trốn Tranh Đi Chơi · bản 3 (cải thiện 19/12/2026)

**Format:** ngang 16:9, điện ảnh macro, con vật tí hon cỡ lòng bàn tay, **2 clip × 30 giây = 60 giây**, 8 đoạn 7,5 giây (4 đoạn mỗi clip). Không thoại, không chữ.

Bản này dựa trên file 12 con giáp của Anh và bản 2 gà trống (`../ga-trong-dong-ho/prompt-ga-trong-tron-tranh-2x30s-ban-2.md`). **Cả 24 prompt (12 tập × 2 clip) đã ghép sẵn ở cuối file, chép nguyên khối là chạy**, mỗi prompt 3.200–3.900 ký tự, còn chỗ cho phần useapi tự thêm khi đính kèm ảnh (giới hạn 5.000).

## 1. Sửa gì so với bản của Anh

| # | Bản của Anh | Bản 3 | Vì sao |
|---|---|---|---|
| 1 | Mỗi prompt một đoạn liền, chuyển cảnh ghi riêng ở cuối | Chia khối (con vật, thế giới, 4 mốc giây, âm thanh, tránh); chuyển cảnh gắn đúng giây xảy ra | Model đọc từng khối rõ hơn, làm chuyển cảnh đúng lúc |
| 2 | Khóa nhân vật ghi "never becomes a deer, phoenix, dragon…" | Tên loài khác chỉ nằm trong AVOID | Nhắc tên con khác ngay trong mô tả dễ làm model vẽ lẫn |
| 3 | Gà **ngậm** hạt ngô suốt 60 giây | Đạo cụ **đeo trên người** (hạt ngô xâu chỉ đỏ đeo cổ, chuông đeo cổ, dải lụa…); chỉ con nào ngậm tự nhiên mới ngậm | Vật ngậm hay rơi mất giữa clip, lại mâu thuẫn với lúc gà gáy, mổ thóc |
| 4 | Đoạn 4 dồn trống đồng + thác tranh lụa + sông Hoài trong 9 giây | Đoạn 4 chỉ trống đồng → sông: vòng hoa văn trống gợn thành vòng sóng nước | Một đoạn một thế giới; match cut vòng tròn → gợn sóng rất đẹp và dễ ra |
| 5 | Cổng "xoáy mây vàng" | Bông sen khảm trai trên bình nở thành vòng sáng | Mây xoắn dễ ra họa tiết Trung Quốc; sen là biểu tượng Việt |
| 6 | "photoreal" mà lông lại "woodblock texture" | Con vật sống thật, chỉ mép lông/vảy còn vân của tranh | Hết mâu thuẫn, không ra hình lai |
| 7 | "diep paper", màu "teal" | Tả giấy điệp (giấy dó phủ bột vỏ sò lấp lánh); màu Đông Hồ thật: đỏ son, vàng hoa hòe, xanh lá, đen than | Model không biết giấy điệp; teal dễ ra màu pháp lam |
| 8 | Nhạc đàn tranh dẫn | Đàn bầu dẫn, sáo trúc đệm | Đàn tranh nghe giống cổ tranh Trung Quốc; đàn bầu chỉ Việt Nam có |
| 9 | Hổ "vệt trắng hình chữ vương, không chữ viết" | Trán vằn trơn, AVOID ghi "Chinese character on the forehead" | Chữ vương 王 là chữ Hán, model sẽ vẽ chữ |
| 10 | Rồng "viên ngọc xanh" vừa là dấu nhận diện vừa là đạo cụ | Dấu nhận diện là mào lửa và thân uốn khúc đều kiểu rồng Lý, không sừng nai; ngọc là đạo cụ | Rồng Lý Việt khác rồng Trung Quốc; tách hai yếu tố cho rõ |
| 11 | Lợn "đốm đen hình lá sen" | Lợn đen có hai xoáy âm dương trắng trên mình, đúng lợn tranh Đông Hồ; đạo cụ bánh chưng tí hon | Dấu nhận diện lấy từ tranh thật |
| 12 | Clip 2 mở thẳng ở chợ | Clip 2 mở bằng thuyền lá chạm bậc đá; dùng khung cuối clip 1 làm khung đầu | Hai clip liền mạch |
| 13 | Chuyển động ký tên chỉ ghi trong bảng | Ghi vào prompt đúng 3 lần: đoạn 1, đoạn 6 trên mái, đoạn 8 trước khi về tranh | Đúng luật "mở đầu, giữa, kết" của Anh |
| 14 | Không có ảnh mẫu con vật | Mỗi tập có prompt ảnh mẫu `<con>_ref.png`, đính kèm cả hai clip | Ảnh mẫu giữ con vật giống nhau giữa hai clip tốt hơn mọi câu chữ |
| 15 | Mẫu có chỗ trống [ … ] tự điền | Bỏ mẫu điền tay; 12 tập đã điền sẵn từ cùng một khung | Không sót, không lẫn yếu tố của gà sang con khác |

## 2. Luật cả series (giữ của Anh, đã chỉnh)

- Con vật luôn tí hon (khoảng 8 cm; rắn, rồng tính theo chiều dài), nhỏ hơn cọ, bát, bình, quầy, mái, chén. Không cảnh nào to như poster.
- Đoạn 1 mở bằng nét cọ chấm mắt cuối. Đoạn 8 con vật về tranh đúng tư thế cũ, mắt thật nhắm thành mắt vẽ; ngoài giấy chỉ còn dấu chân vàng và đạo cụ.
- Mỗi đoạn một thế giới chất liệu Việt, chuyển bằng match cut hình dạng, động tác hoặc màu.
- Người chỉ mờ, xa, không rõ mặt. Không thoại, không chữ, không logo, không watermark.
- Âm thanh: tiếng chất liệu (cọ, giấy, sơn mài, đồng, gốm, ngói, trà), một âm thanh ký tên của con vật, đàn bầu và sáo trúc. Không giọng người.
- **Cố định cả series:** cổng sen khảm trai (đoạn 3) và mặt trống đồng (đoạn 4) là "chữ ký" của chuỗi, khán giả xem tập nào cũng nhận ra. **Đổi theo tập:** tranh gốc, bến sông và chợ (6 nơi, mỗi nơi 2 tập), âm thanh ký tên.

## 3. Phân cảnh 8 đoạn

| Đoạn | Clip · giây | Thế giới | Con vật làm gì | Match cut sang đoạn sau |
|---|---|---|---|---|
| 1 | 1 · 0–7,5 | Tranh gốc trên bàn | Cọ chấm mắt, mắt chớp, bóc khỏi tranh, **chuyển động ký tên lần 1** | Mắt vẽ → mắt thật (trong đoạn) |
| 2 | 1 · 7,5–15 | Bàn vẽ khổng lồ | Chạy qua cọ, nghiên, bát màu; dấu chân vàng | Vệt vàng chạy lên bình |
| 3 | 1 · 15–22,5 | Bình sơn mài khảm trai | Sen khảm trai nở thành vòng sáng, nhảy vào | Vòng sáng → mặt trống đồng |
| 4 | 1 · 22,5–30 | Mặt trống Đông Sơn → sông đêm | Chạy theo vòng chim Lạc, bước chân gợn vòng | Vòng trống → gợn sóng; lên thuyền lá |
| 5 | 2 · 0–7,5 | Bến sông, gốm Chu Đậu, chợ | Lên bờ, chạy qua bát gốm, quầy chợ | Miệng bát → vầng trăng |
| 6 | 2 · 7,5–15 | Mái ngói âm dương | **Chuyển động ký tên lần 2**, giọt nước xanh rơi chậm | Giọt nước → dòng sông trên bản đồ |
| 7 | 2 · 15–22,5 | Bản đồ tranh lụa | Dấu chân vàng vẽ đường về | Đường vàng → gợn trà |
| 8 | 2 · 22,5–30 | Chén trà, bàn vẽ, tranh gốc | Đặt đạo cụ cạnh giấy, **chuyển động ký tên lần 3**, về tranh | Mắt thật → mắt vẽ, khép vòng |

## 4. Bảng 12 tập

Thứ tự sản xuất giữ như Anh đề xuất: gà, mèo, trâu, rồng, lợn, chuột, ngựa, dê, khỉ, chó, rắn, hổ. Mão là **mèo**.

| Tập | Con | Dấu nhận diện | Đạo cụ (mang suốt) | Tranh gốc | Chuyển động ký tên | Bến sông, chợ |
|---|---|---|---|---|---|---|
| 01 | Gà trống | Mào đỏ son, đúng 3 lông đuôi đen/vàng/xanh lá | Hạt ngô xâu chỉ đỏ đeo cổ | Đông Hồ, giấy điệp | Ưỡn ngực, nghiêng đầu hai nhịp, vỗ cánh thấp, nhảy | Sông Hoài, Hội An |
| 02 | Mèo | Một tai đen một tai trắng, vệt son trên trán | Chuông đồng dây đỏ đeo cổ | Hàng Trống | Cong lưng, rón ba bước, vẫy đuôi một vòng | Hồ phố cổ Hà Nội, cầu gỗ đỏ |
| 03 | Trâu | Sừng cong đối xứng, đốm trăng khuyết trên trán | Chuông tre buộc dây rơm vàng | Tranh lụa nâu, vàng nghệ | Lắc đầu chậm, dậm chân trước hai nhịp, quẫy đuôi | Sông Tam Cốc, núi đá vôi |
| 04 | Rồng | Mào lửa, thân uốn khúc đều kiểu rồng Lý, không sừng nai | Ngọc xanh ngậm miệng | Sơn mài đen vàng khảm trai | Uốn chữ S, ngẩng đầu, quẫy đuôi tạo vòng sương | Sông Hương, Huế |
| 05 | Lợn | Lợn đen, hai xoáy âm dương trắng trên mình | Bánh chưng tí hon ngậm miệng | Đông Hồ, giấy điệp | Lắc mông hai nhịp, ủi mũi, chạy lon ton | Bến sông Đuống, chợ Tết |
| 06 | Chuột | Tai tròn viền vàng, đuôi móc câu | Đồng xu lỗ vuông trơn, không chữ | Mực đen, vàng lá trên giấy dó | Đứng hai chân ngửi, vuốt râu, lao ba bước | Chợ nổi miền Tây |
| 07 | Ngựa | Bờm đỏ son dựng, tất trắng chân trước trái | Dải lụa đỏ buộc cổ | Hàng Trống | Gõ móng ba nhịp, hất bờm, chồm thấp | Hồ phố cổ Hà Nội |
| 08 | Dê | Sừng xoắn, chòm râu trắng, vệt vàng giữa trán | Vòng cỏ tết đeo cổ | Tranh lụa ngọc, ngà | Nhún bốn chân, lắc đầu, đá hai chân sau | Sông Tam Cốc |
| 09 | Khỉ | Mặt vàng nghệ, đuôi cuộn vòng tròn | Quả chuối tí hon cầm tay | Đông Hồ, giấy điệp | Gãi đầu, lộn một vòng thấp, vẫy đuôi | Sông Hoài, Hội An |
| 10 | Chó | Một tai dựng một tai cụp, đốm nâu quanh mắt trái | Khúc xương ngậm miệng | Nâu đất, đỏ son trên giấy dó | Vẫy đuôi nhanh, cúi ngửi, chồm vui | Chợ nổi miền Tây |
| 11 | Rắn | Vảy xanh ngọc, một vảy vàng trên đỉnh đầu | Hạt sen quấn ở chóp đuôi | Sơn mài xanh đen khảm trai | Uốn sóng, ngẩng đầu, thè lưỡi hai nhịp | Sông Hương, Huế |
| 12 | Hổ | Vằn đen như nét cọ, trán vằn trơn không chữ | Lá bồ đề vàng ngậm miệng | Hàng Trống vàng nghệ, đen mực | Hạ vai, rình ba bước, quất đuôi | Bến sông Đuống, chợ Tết |

## 5. Cách chạy mỗi tập

1. Tạo **ảnh mẫu** `<con>_ref.png` bằng prompt ảnh của tập, chọn tấm đẹp nhất.
2. **Clip 1:** đính kèm ảnh mẫu (image_1), chạy prompt clip 1.
3. Cắt khung cuối clip 1: `ffmpeg -sseof -0.1 -i clip1.mp4 -frames:v 1 khung-cuoi-1.png`.
4. **Clip 2:** khung đầu `khung-cuoi-1.png` (image_1) + ảnh mẫu (image_2), chạy prompt clip 2.
5. Nối thẳng hai clip, hoặc chồng mờ 6 khung qua ánh đèn trên mặt nước. Muốn đăng loop thì nối khung cuối (mắt vẽ) sang khung đầu (cọ chấm mắt).
6. Hỏng một đoạn thì chỉ tạo lại clip có đoạn đó, không làm lại cả 60 giây.

## 6. Checklist nghiệm thu

- [ ] Con vật tí hon mọi cảnh; không to dần, không đổi loài, không bay cao (trừ rồng lượn thấp).
- [ ] Dấu nhận diện và đạo cụ thấy rõ ở đoạn 1, đoạn 6, đoạn 8; đạo cụ không rơi mất giữa chừng.
- [ ] Chuyển động ký tên đủ 3 lần.
- [ ] Đoạn 1 chấm mắt, đoạn 8 về tranh; ngoài giấy chỉ còn dấu chân vàng và đạo cụ.
- [ ] Cổng là bông sen khảm trai; mặt trống có vòng chim Lạc, không họa tiết rồng mây.
- [ ] Không kiến trúc, chữ, trang phục, men pháp lam kiểu Trung Quốc; hổ không có chữ trên trán; rồng không có sừng nai.
- [ ] Đàn bầu, sáo trúc; không giọng người, không chữ, không logo.

## 7. Caption gợi ý (đổi tên con vật theo tập)

```text
Chú gà rời bức tranh Đông Hồ lúc nửa đêm. Đến sáng, chỉ còn lại dấu chân vàng. 🐓✨
Truyện dân gian do AI tạo. Con giáp nào trốn tranh tiếp theo?
#DongHo #TranhDanGian #12ConGiap #TinyWorld #AIvideo
```

Bản tiếng Anh: `The rooster left the Đông Hồ painting at midnight. By dawn, only golden footprints remained. 🐓✨ AI-generated folk tale. Which zodiac animal escapes next?`

Khi đăng: bật nhãn nội dung AI.

---

# 24 prompt chép là chạy

## Tập 01 · Dậu · Gà trống

Tranh: Đông Hồ trên giấy điệp · ảnh mẫu `ga-trong_ref.png` · file `01-ga-trong-1.mp4`, `01-ga-trong-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized rooster, only 8 centimetres tall. Vermilion-red comb and wattles; vermilion and golden-orange neck hackles; leaf-green wing with a thin black outline; exactly three long curved tail feathers, black, golden-yellow and leaf-green; small golden-yellow beak; two thin golden-yellow legs; dark round eye, standing in profile next to a fine calligraphy brush for scale; it wears or carries a single golden corn kernel threaded on a short vermilion thread tied around its neck; the edges of its feathers keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in vermilion, pagoda-tree yellow, leaf green and charcoal black showing the same rooster. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE ROOSTER, exactly the rooster in image_1, identical every second: one living palm-sized rooster, only 8 centimetres tall. Vermilion-red comb and wattles; vermilion and golden-orange neck hackles; leaf-green wing with a thin black outline; exactly three long curved tail feathers, black, golden-yellow and leaf-green; small golden-yellow beak; two thin golden-yellow legs; dark round eye. A real living animal, but the edges of its feathers keep a faint grain of the painting it came from. It always wears or carries a single golden corn kernel threaded on a short vermilion thread tied around its neck. It struts, runs, hops and flutters low; it never flies high, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in vermilion, pagoda-tree yellow, leaf green and charcoal black; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the Hoài River in Hội An, yellow old-town walls, silk lanterns and moss-dark tiled roofs.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat rooster in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the rooster peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it puffs out its chest, tilts its head left then right in two beats, gives one low wing flap, then hops.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the rooster leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, one soft crow when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big rooster filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, hen, chicks, phoenix, peacock, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the corn kernel, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE ROOSTER, exactly the rooster in image_2, identical every second: one living palm-sized rooster, only 8 centimetres tall. Vermilion-red comb and wattles; vermilion and golden-orange neck hackles; leaf-green wing with a thin black outline; exactly three long curved tail feathers, black, golden-yellow and leaf-green; small golden-yellow beak; two thin golden-yellow legs; dark round eye. A real living animal, but the edges of its feathers keep a faint grain of the painting it came from. It always wears or carries a single golden corn kernel threaded on a short vermilion thread tied around its neck. It struts, runs, hops and flutters low; it never flies high, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the Hoài River in Hội An, yellow old-town walls, silk lanterns and moss-dark tiled roofs; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the rooster jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it puffs out its chest, tilts its head left then right in two beats, gives one low wing flap, then hops; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the corn kernel on its thread beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the corn kernel outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, one soft crow on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big rooster filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, hen, chicks, phoenix, peacock, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the corn kernel, modern city, cars, neon, close-up human faces.
```

## Tập 02 · Mão · Mèo

Tranh: Hàng Trống · ảnh mẫu `meo_ref.png` · file `02-meo-1.mp4`, `02-meo-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized Vietnamese house cat, only 8 centimetres tall. Short cream coat with ginger patches; one black ear and one white ear; a small vermilion mark on the forehead; bright round amber eyes; long thin ginger-ringed tail, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny bronze bell on a vermilion cord around its neck; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded vermilion, indigo and leaf green showing the same cat. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE CAT, exactly the cat in image_1, identical every second: one living palm-sized Vietnamese house cat, only 8 centimetres tall. Short cream coat with ginger patches; one black ear and one white ear; a small vermilion mark on the forehead; bright round amber eyes; long thin ginger-ringed tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny bronze bell on a vermilion cord around its neck. It walks, trots and makes short leaps; it never stands on two legs, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded vermilion, indigo and leaf green; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a lake in old Hà Nội with a curved red wooden bridge, low tiled shophouses and paper lanterns.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat cat in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the cat peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it arches its back, tiptoes three steps, then sweeps its tail in one full circle.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the cat leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, one tiny bronze bell tinkle when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big cat filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, rabbit, tiger, lion, dog, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bronze bell, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE CAT, exactly the cat in image_2, identical every second: one living palm-sized Vietnamese house cat, only 8 centimetres tall. Short cream coat with ginger patches; one black ear and one white ear; a small vermilion mark on the forehead; bright round amber eyes; long thin ginger-ringed tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny bronze bell on a vermilion cord around its neck. It walks, trots and makes short leaps; it never stands on two legs, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a lake in old Hà Nội with a curved red wooden bridge, low tiled shophouses and paper lanterns; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the cat jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it arches its back, tiptoes three steps, then sweeps its tail in one full circle; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the bronze bell on its cord beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the bronze bell outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, one tiny bronze bell tinkle on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big cat filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, rabbit, tiger, lion, dog, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bronze bell, modern city, cars, neon, close-up human faces.
```

## Tập 03 · Sửu · Trâu

Tranh: tranh lụa · ảnh mẫu `trau_ref.png` · file `03-trau-1.mp4`, `03-trau-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized Vietnamese water buffalo, only 8 centimetres tall. Slate-grey hide; two wide, symmetrical swept-back horns; a small white crescent mark on the forehead; gentle dark eyes; thin tufted tail, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny bamboo bell tied with a golden straw rope around its neck; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese silk painting: soft brown ink and turmeric-yellow washes on pale silk with a visible weave showing the same water buffalo. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE WATER BUFFALO, exactly the water buffalo in image_1, identical every second: one living palm-sized Vietnamese water buffalo, only 8 centimetres tall. Slate-grey hide; two wide, symmetrical swept-back horns; a small white crescent mark on the forehead; gentle dark eyes; thin tufted tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny bamboo bell tied with a golden straw rope around its neck. It walks, trots and wades; it never gallops wildly or rears up, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese silk painting: soft brown ink and turmeric-yellow washes on pale silk with a visible weave; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the river at Tam Cốc winding between limestone karsts and golden rice fields, a village market on the bank.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat water buffalo in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the water buffalo peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it shakes its head slowly, stamps its front hooves twice, then flicks its tail.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the water buffalo leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, one hollow bamboo-bell clonk when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big water buffalo filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, cow, ox with a hump, bull, yak, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bamboo bell, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE WATER BUFFALO, exactly the water buffalo in image_2, identical every second: one living palm-sized Vietnamese water buffalo, only 8 centimetres tall. Slate-grey hide; two wide, symmetrical swept-back horns; a small white crescent mark on the forehead; gentle dark eyes; thin tufted tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny bamboo bell tied with a golden straw rope around its neck. It walks, trots and wades; it never gallops wildly or rears up, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the river at Tam Cốc winding between limestone karsts and golden rice fields, a village market on the bank; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the water buffalo jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it shakes its head slowly, stamps its front hooves twice, then flicks its tail; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the bamboo bell on its straw rope beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the bamboo bell outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, one hollow bamboo-bell clonk on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big water buffalo filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, cow, ox with a hump, bull, yak, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bamboo bell, modern city, cars, neon, close-up human faces.
```

## Tập 04 · Thìn · Rồng

Tranh: sơn mài · ảnh mẫu `rong_ref.png` · file `04-rong-1.mp4`, `04-rong-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one small Vietnamese Lý-dynasty dragon that fits in a palm, its body only about 10 centimetres long. A slender round body like a snake curving in even regular loops; fine gold and dark-green scales; a small flame-shaped crest on its head; two long thin whiskers; four small clawed legs; no antlers, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny glowing green pearl held in its mouth; the edges of its scales keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese lacquer painting: black-and-gold lacquer with mother-of-pearl inlay and crackled eggshell texture showing the same dragon. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE DRAGON, exactly the dragon in image_1, identical every second: one small Vietnamese Lý-dynasty dragon that fits in a palm, its body only about 10 centimetres long. A slender round body like a snake curving in even regular loops; fine gold and dark-green scales; a small flame-shaped crest on its head; two long thin whiskers; four small clawed legs; no antlers. A real living animal, but the edges of its scales keep a faint grain of the painting it came from. It always wears or carries a tiny glowing green pearl held in its mouth. It slithers and glides low just above surfaces in loops; it never soars into the sky and never grows, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese lacquer painting: black-and-gold lacquer with mother-of-pearl inlay and crackled eggshell texture; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the Hương River in Huế at night, wooden boats with lanterns and a pine-covered hill.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat dragon in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the dragon peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it curls its body into an S, lifts its head, then flicks its tail leaving a small ring of mist.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the dragon leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, one deep soft bronze-drum hum when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big dragon filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, Chinese imperial dragon, deer antlers, five-clawed dragon, wings, western dragon, giant dragon, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the green pearl, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE DRAGON, exactly the dragon in image_2, identical every second: one small Vietnamese Lý-dynasty dragon that fits in a palm, its body only about 10 centimetres long. A slender round body like a snake curving in even regular loops; fine gold and dark-green scales; a small flame-shaped crest on its head; two long thin whiskers; four small clawed legs; no antlers. A real living animal, but the edges of its scales keep a faint grain of the painting it came from. It always wears or carries a tiny glowing green pearl held in its mouth. It slithers and glides low just above surfaces in loops; it never soars into the sky and never grows, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the Hương River in Huế at night, wooden boats with lanterns and a pine-covered hill; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the dragon jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it curls its body into an S, lifts its head, then flicks its tail leaving a small ring of mist; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the green pearl beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the green pearl outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, one deep soft bronze-drum hum on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big dragon filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, Chinese imperial dragon, deer antlers, five-clawed dragon, wings, western dragon, giant dragon, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the green pearl, modern city, cars, neon, close-up human faces.
```

## Tập 05 · Hợi · Lợn

Tranh: Đông Hồ trên giấy điệp · ảnh mẫu `lon_ref.png` · file `05-lon-1.mp4`, `05-lon-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized Vietnamese black pig, only 8 centimetres tall. Round black body; drooping ears; two small white swirls like the yin-yang marks of Đông Hồ pig prints on its flank; short curly tail; small bright eyes, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny square rice cake wrapped in a green dong leaf and tied with string, carried in its mouth; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in pink-vermilion, leaf green and charcoal black showing the same pig. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE PIG, exactly the pig in image_1, identical every second: one living palm-sized Vietnamese black pig, only 8 centimetres tall. Round black body; drooping ears; two small white swirls like the yin-yang marks of Đông Hồ pig prints on its flank; short curly tail; small bright eyes. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny square rice cake wrapped in a green dong leaf and tied with string, carried in its mouth. It trots, waddles and hops on short legs; it never stands on two legs, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in pink-vermilion, leaf green and charcoal black; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a ferry landing on the Đuống River at a Tết village market, peach blossoms and folk prints hung on bamboo racks.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat pig in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the pig peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it wiggles its rump twice, snuffles the ground, then trots off.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the pig leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, soft snuffling grunts when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big pig filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, pink farm pig, boar tusks, piglets, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the rice cake, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE PIG, exactly the pig in image_2, identical every second: one living palm-sized Vietnamese black pig, only 8 centimetres tall. Round black body; drooping ears; two small white swirls like the yin-yang marks of Đông Hồ pig prints on its flank; short curly tail; small bright eyes. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny square rice cake wrapped in a green dong leaf and tied with string, carried in its mouth. It trots, waddles and hops on short legs; it never stands on two legs, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a ferry landing on the Đuống River at a Tết village market, peach blossoms and folk prints hung on bamboo racks; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the pig jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it wiggles its rump twice, snuffles the ground, then trots off; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the rice cake beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the rice cake outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, soft snuffling grunts on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big pig filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, pink farm pig, boar tusks, piglets, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the rice cake, modern city, cars, neon, close-up human faces.
```

## Tập 06 · Tý · Chuột

Tranh: giấy dó, mực đen vàng kim · ảnh mẫu `chuot_ref.png` · file `06-chuot-1.mp4`, `06-chuot-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized grey mouse, its body only 6 centimetres long. Soft grey fur; round ears rimmed with a thin gold line; long tail curled like a hook at the tip; bright black eyes; pink paws, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny plain bronze coin with a square hole and no characters, carried in its mouth; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese ink drawing on dó paper: black ink brush lines with touches of gold leaf showing the same mouse. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE MOUSE, exactly the mouse in image_1, identical every second: one living palm-sized grey mouse, its body only 6 centimetres long. Soft grey fur; round ears rimmed with a thin gold line; long tail curled like a hook at the tip; bright black eyes; pink paws. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny plain bronze coin with a square hole and no characters, carried in its mouth. It scurries, dashes and stands up briefly on its hind legs; it never walks upright for long, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese ink drawing on dó paper: black ink brush lines with touches of gold leaf; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a floating market on a Mekong river at night, wooden boats loaded with fruit and oil lamps.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat mouse in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the mouse peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it stands on its hind legs sniffing, strokes its whiskers with its front paws, then dashes three quick steps.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the mouse leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, a tiny whisker swish and one squeak when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big mouse filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, rat swarm, cartoon mouse, hamster, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the coin, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE MOUSE, exactly the mouse in image_2, identical every second: one living palm-sized grey mouse, its body only 6 centimetres long. Soft grey fur; round ears rimmed with a thin gold line; long tail curled like a hook at the tip; bright black eyes; pink paws. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny plain bronze coin with a square hole and no characters, carried in its mouth. It scurries, dashes and stands up briefly on its hind legs; it never walks upright for long, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a floating market on a Mekong river at night, wooden boats loaded with fruit and oil lamps; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the mouse jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it stands on its hind legs sniffing, strokes its whiskers with its front paws, then dashes three quick steps; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the coin beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the coin outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, a tiny whisker swish and one squeak on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big mouse filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, rat swarm, cartoon mouse, hamster, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the coin, modern city, cars, neon, close-up human faces.
```

## Tập 07 · Ngọ · Ngựa

Tranh: Hàng Trống · ảnh mẫu `ngua_ref.png` · file `07-ngua-1.mp4`, `07-ngua-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized horse, only 8 centimetres tall. Glossy chestnut-brown coat; an upright vermilion mane; one white sock on the front left leg; dark eyes; long dark tail, standing in profile next to a fine calligraphy brush for scale; it wears or carries a short vermilion silk ribbon tied around its neck, streaming in the wind; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded vermilion and indigo blue showing the same horse. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE HORSE, exactly the horse in image_1, identical every second: one living palm-sized horse, only 8 centimetres tall. Glossy chestnut-brown coat; an upright vermilion mane; one white sock on the front left leg; dark eyes; long dark tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a short vermilion silk ribbon tied around its neck, streaming in the wind. It walks, trots, gallops and makes low hops; it has no wings and never flies, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded vermilion and indigo blue; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a lake in old Hà Nội with a curved red wooden bridge, low tiled shophouses and paper lanterns.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat horse in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the horse peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it taps a front hoof three times, tosses its mane, then makes a low rearing hop.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the horse leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, tiny clicking hoofbeats when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big horse filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, unicorn, pegasus, wings, saddle, rider, zebra, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the red ribbon, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE HORSE, exactly the horse in image_2, identical every second: one living palm-sized horse, only 8 centimetres tall. Glossy chestnut-brown coat; an upright vermilion mane; one white sock on the front left leg; dark eyes; long dark tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a short vermilion silk ribbon tied around its neck, streaming in the wind. It walks, trots, gallops and makes low hops; it has no wings and never flies, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a lake in old Hà Nội with a curved red wooden bridge, low tiled shophouses and paper lanterns; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the horse jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it taps a front hoof three times, tosses its mane, then makes a low rearing hop; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the red ribbon beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the red ribbon outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, tiny clicking hoofbeats on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big horse filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, unicorn, pegasus, wings, saddle, rider, zebra, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the red ribbon, modern city, cars, neon, close-up human faces.
```

## Tập 08 · Mùi · Dê

Tranh: tranh lụa · ảnh mẫu `de_ref.png` · file `08-de-1.mp4`, `08-de-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized goat, only 8 centimetres tall. Ivory-white coat; two small spiral horns; a white chin beard; a golden stripe down the middle of the forehead; amber eyes, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny ring of braided green grass around its neck; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese silk painting: jade-green and ivory washes on pale silk with a visible weave showing the same goat. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE GOAT, exactly the goat in image_1, identical every second: one living palm-sized goat, only 8 centimetres tall. Ivory-white coat; two small spiral horns; a white chin beard; a golden stripe down the middle of the forehead; amber eyes. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny ring of braided green grass around its neck. It walks, bounces and hops on rocks; it never stands on two legs, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese silk painting: jade-green and ivory washes on pale silk with a visible weave; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the river at Tam Cốc winding between limestone karsts and golden rice fields, a village market on the bank.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat goat in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the goat peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it bounces on all four legs, shakes its head, then kicks up both hind legs.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the goat leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, one tiny bleat and a grass rustle when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big goat filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, sheep, ram with curled big horns, deer, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the grass ring, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE GOAT, exactly the goat in image_2, identical every second: one living palm-sized goat, only 8 centimetres tall. Ivory-white coat; two small spiral horns; a white chin beard; a golden stripe down the middle of the forehead; amber eyes. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny ring of braided green grass around its neck. It walks, bounces and hops on rocks; it never stands on two legs, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the river at Tam Cốc winding between limestone karsts and golden rice fields, a village market on the bank; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the goat jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it bounces on all four legs, shakes its head, then kicks up both hind legs; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the grass ring beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the grass ring outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, one tiny bleat and a grass rustle on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big goat filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, sheep, ram with curled big horns, deer, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the grass ring, modern city, cars, neon, close-up human faces.
```

## Tập 09 · Thân · Khỉ

Tranh: Đông Hồ trên giấy điệp · ảnh mẫu `khi_ref.png` · file `09-khi-1.mp4`, `09-khi-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized monkey, only 8 centimetres tall. Brown fur; a turmeric-yellow face; bright black eyes; long tail that curls into a circle at the tip, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny yellow banana held in one hand; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in turmeric yellow, leaf green and charcoal black showing the same monkey. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE MONKEY, exactly the monkey in image_1, identical every second: one living palm-sized monkey, only 8 centimetres tall. Brown fur; a turmeric-yellow face; bright black eyes; long tail that curls into a circle at the tip. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny yellow banana held in one hand. It runs on all fours, climbs and swings short distances; it never flies, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Đông Hồ woodblock print on điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly), printed in turmeric yellow, leaf green and charcoal black; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the Hoài River in Hội An, yellow old-town walls, silk lanterns and moss-dark tiled roofs.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat monkey in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the monkey peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it scratches its head, rolls one low somersault, then waves its tail.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the monkey leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, a tap on the banana and a soft chitter when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big monkey filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, ape, gorilla, chimpanzee, Monkey King costume, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the banana, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE MONKEY, exactly the monkey in image_2, identical every second: one living palm-sized monkey, only 8 centimetres tall. Brown fur; a turmeric-yellow face; bright black eyes; long tail that curls into a circle at the tip. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny yellow banana held in one hand. It runs on all fours, climbs and swings short distances; it never flies, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the Hoài River in Hội An, yellow old-town walls, silk lanterns and moss-dark tiled roofs; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the monkey jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it scratches its head, rolls one low somersault, then waves its tail; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the banana beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the banana outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, a tap on the banana and a soft chitter on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big monkey filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, ape, gorilla, chimpanzee, Monkey King costume, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the banana, modern city, cars, neon, close-up human faces.
```

## Tập 10 · Tuất · Chó

Tranh: giấy dó, nâu đất đỏ son · ảnh mẫu `cho_ref.png` · file `10-cho-1.mp4`, `10-cho-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized Vietnamese village dog, only 8 centimetres tall. Short yellow-brown coat; one upright ear and one folded ear; a dark brown patch around the left eye; curled tail, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny white bone carried in its mouth; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese folk drawing on dó paper in earth-brown ink with vermilion accents showing the same dog. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE DOG, exactly the dog in image_1, identical every second: one living palm-sized Vietnamese village dog, only 8 centimetres tall. Short yellow-brown coat; one upright ear and one folded ear; a dark brown patch around the left eye; curled tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny white bone carried in its mouth. It trots, runs and bounces; it never stands on two legs, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese folk drawing on dó paper in earth-brown ink with vermilion accents; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a floating market on a Mekong river at night, wooden boats loaded with fruit and oil lamps.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat dog in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the dog peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it wags its tail fast, lowers its head to sniff, then makes one joyful bounce.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the dog leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, a tail brushing paper and one soft yip when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big dog filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, wolf, fox, puppy litter, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bone, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE DOG, exactly the dog in image_2, identical every second: one living palm-sized Vietnamese village dog, only 8 centimetres tall. Short yellow-brown coat; one upright ear and one folded ear; a dark brown patch around the left eye; curled tail. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny white bone carried in its mouth. It trots, runs and bounces; it never stands on two legs, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a floating market on a Mekong river at night, wooden boats loaded with fruit and oil lamps; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the dog jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it wags its tail fast, lowers its head to sniff, then makes one joyful bounce; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the bone beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the bone outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, a tail brushing paper and one soft yip on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big dog filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, wolf, fox, puppy litter, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bone, modern city, cars, neon, close-up human faces.
```

## Tập 11 · Tỵ · Rắn

Tranh: sơn mài · ảnh mẫu `ran_ref.png` · file `11-ran-1.mp4`, `11-ran-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living tiny jade-green snake, about 12 centimetres long and thin as a pencil. Smooth jade-green scales; one golden scale on the top of its head; dark bright eyes, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny white lotus seed held in the coil at the tip of its tail; the edges of its scales keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese lacquer painting: deep blue-green and black lacquer with mother-of-pearl inlay showing the same snake. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE SNAKE, exactly the snake in image_1, identical every second: one living tiny jade-green snake, about 12 centimetres long and thin as a pencil. Smooth jade-green scales; one golden scale on the top of its head; dark bright eyes. A real living animal, but the edges of its scales keep a faint grain of the painting it came from. It always wears or carries a tiny white lotus seed held in the coil at the tip of its tail. It slithers in smooth waves; it has no legs and never flies, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese lacquer painting: deep blue-green and black lacquer with mother-of-pearl inlay; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; the Hương River in Huế at night, wooden boats with lanterns and a pine-covered hill.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat snake in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the snake peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it ripples its body into waves, lifts its head, then flicks its tongue twice.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the snake leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, a silky rustle when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big snake filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, cobra hood, fangs, dragon, legs, many snakes, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the lotus seed, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE SNAKE, exactly the snake in image_2, identical every second: one living tiny jade-green snake, about 12 centimetres long and thin as a pencil. Smooth jade-green scales; one golden scale on the top of its head; dark bright eyes. A real living animal, but the edges of its scales keep a faint grain of the painting it came from. It always wears or carries a tiny white lotus seed held in the coil at the tip of its tail. It slithers in smooth waves; it has no legs and never flies, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: the Hương River in Huế at night, wooden boats with lanterns and a pine-covered hill; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the snake jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it ripples its body into waves, lifts its head, then flicks its tongue twice; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the lotus seed beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the lotus seed outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, a silky rustle on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big snake filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, cobra hood, fangs, dragon, legs, many snakes, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the lotus seed, modern city, cars, neon, close-up human faces.
```

## Tập 12 · Dần · Hổ

Tranh: Hàng Trống · ảnh mẫu `ho_ref.png` · file `12-ho-1.mp4`, `12-ho-2.mp4`

**Ảnh mẫu (tạo trước, đính kèm cả hai clip):**

```text
Horizontal 16:9 photoreal macro shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized tiger, only 8 centimetres tall. Turmeric-orange coat with bold black stripes like brush strokes; white muzzle and belly; big round eyes; long striped tail; a plain striped forehead with no mark or character, standing in profile next to a fine calligraphy brush for scale; it wears or carries a tiny golden bodhi leaf carried in its mouth; the edges of its fur keep a faint grain of the painting it came from. Behind it, slightly out of focus, a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded turmeric yellow and ink black showing the same tiger. No text, no watermark, no other animals.
```

**Clip 1 · 30 giây**

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in four segments. No dialogue, no text.

THE TIGER, exactly the tiger in image_1, identical every second: one living palm-sized tiger, only 8 centimetres tall. Turmeric-orange coat with bold black stripes like brush strokes; white muzzle and belly; big round eyes; long striped tail; a plain striped forehead with no mark or character. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny golden bodhi leaf carried in its mouth. It walks, stalks, runs and pounces low; it never stands on two legs, and it is always tiny next to brushes, bowls and vases.

THE WORLD, Vietnamese only: a Vietnamese Hàng Trống folk painting on dó paper: fine black ink outlines with smooth hand-shaded turmeric yellow and ink black; a dark wooden artist desk with pigment bowls and an ink stone; a black-and-gold Vietnamese lacquer vase inlaid with a mother-of-pearl lotus; the bronze face of a Đông Sơn drum with a sun star and rings of flying birds; a ferry landing on the Đuống River at a Tết village market, peach blossoms and folk prints hung on bamboo racks.

0-7.5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat tiger in the painting; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass; the tiger peels itself off the paper, shakes off a shimmer of pigment dust, and does its signature move: it lowers its shoulders, stalks three steps, then lashes its tail once.
7.5-15s, low tracking camera at foot height: it crosses the giant desk past a brush as big as a tree trunk, the ink stone and pigment bowls; tiny glowing golden footprints appear behind it; the golden trail runs up onto the lacquer vase.
15-22.5s: the mother-of-pearl lotus on the vase glows and opens into a slowly turning ring of golden light; the tiger leaps into it; the camera follows through; in a match cut the round ring becomes the round bronze face of the Đông Sơn drum.
22.5-30s, top-down then low side tracking: it crosses the drum face along the rings of flying birds toward the sun star; each step sends rings rippling outward over the bronze; in a match cut the bronze rings become river ripples at night; it lands on a single golden leaf floating like a tiny boat and keeps its balance; lantern reflections ripple around it; tiny in a wide frame, it glides toward warm market lights.

AUDIO: soft brush strokes, tiny steps on paper and wood, soft padded steps on paper and a low rumble when it escapes, a bell-like chime at the lotus portal, a deep soft bronze-drum hum under its feet, gentle river water and a far market murmur; one slow, bending note of a Vietnamese đàn bầu monochord and a soft bamboo flute at the end. No voices, no lyrics.

AVOID: vertical framing, a big tiger filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, Chinese character on the forehead, lion, leopard, cub, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bodhi leaf, modern city, cars, neon, close-up human faces.
```

**Clip 2 · 30 giây** (khung đầu: khung cuối clip 1)

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in four segments. No dialogue, no text.

THE TIGER, exactly the tiger in image_2, identical every second: one living palm-sized tiger, only 8 centimetres tall. Turmeric-orange coat with bold black stripes like brush strokes; white muzzle and belly; big round eyes; long striped tail; a plain striped forehead with no mark or character. A real living animal, but the edges of its fur keep a faint grain of the painting it came from. It always wears or carries a tiny golden bodhi leaf carried in its mouth. It walks, stalks, runs and pounces low; it never stands on two legs, and it is always tiny next to bowls, baskets, roofs and cups.

THE WORLD, Vietnamese only: a ferry landing on the Đuống River at a Tết village market, peach blossoms and folk prints hung on bamboo racks; blue-and-white Chu Đậu ceramic bowls with lotus patterns, steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of green mountains and golden rivers on silk; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of the painting it came from.

0-7.5s, fast low tracking camera: the golden leaf bumps against the stone steps of the bank; the tiger jumps ashore and runs across giant Chu Đậu bowls and past a market stall, steaming baskets towering over it; it dodges a falling green herb leaf; people far above stay blurred; in a match cut the round rim of a bowl becomes the round moon.
7.5-15s, the camera tilts up and holds wide, the roof filling the lower frame: it climbs onto the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue sky and the moon, and does its signature move: it lowers its shoulders, stalks three steps, then lashes its tail once; then one glowing blue water drop falls past it in slow motion, macro focus on the drop, and it watches.
15-22.5s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted silk map, green mountains and a tiny glowing town; a trail of tiny golden footprints draws the way home across the map; in a match cut the golden route becomes a golden ripple in tea.
22.5-30s, dawn, slow macro: on the artist desk it stands on a golden leaf floating on tea inside a giant tea cup, steam curling around it; it hops out, crosses the desk leaving glowing golden footprints, reaches the painting, sets down the bodhi leaf beside the paper, does its signature move one last time, flattens back into the painting in its original pose and freezes; its real eye closes into the painted eye; only the golden footprints and the bodhi leaf outside the paper prove it ever left; slow push-in as the lamp light fades.

AUDIO: market murmur and sizzling steam, tiny steps on ceramic and roof tiles, soft padded steps on paper and a low rumble on the roof, one clear water-drop chime, soft wind over the silk map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big tiger filling the frame, poster composition, Chinese architecture, Chinese characters or costume, cloisonné enamel, cloud-scroll patterns, Tang-style market, Chinese character on the forehead, lion, leopard, cub, any other animal species, cartoon, anime, video-game CGI, text, watermark, logo, extra legs or limbs, changing colours, losing the bodhi leaf, modern city, cars, neon, close-up human faces.
```
