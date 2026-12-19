# Gà Trống Đông Hồ Trốn Tranh · bản 2 (cải thiện 19/12/2026)

**Format:** ngang 16:9, điện ảnh macro, gà tí hon 8 cm, **2 clip × 30 giây = 60 giây**. Giữ đúng nhịp video gốc (vẽ mắt → trốn bàn → cổng trên bình → thác núi tranh → thuyền lá → chợ đêm → mái ngói → giọt nước → bản đồ tranh → chén trà → về tranh → dấu chân vàng).

Bản gốc của anh: `prompt-ga-trong-tron-tranh-2x30s-ban-goc.md`.

## Sửa gì so với bản gốc

| # | Bản gốc | Bản 2 | Vì sao |
|---|---|---|---|
| 1 | Cả prompt dồn một đoạn dài | Chia khối xuống dòng: khóa gà, khóa thế giới, mốc giây, âm thanh, tránh | Muse đọc từng khối rõ hơn, ít bỏ sót nhịp |
| 2 | Chuyển cảnh ghi riêng ở cuối | Gắn thẳng vào đúng giây xảy ra | Muse làm chuyển cảnh đúng lúc, không dồn về cuối |
| 3 | Khóa gà có "never becomes a deer, phoenix, dragon…" | Bỏ khỏi khóa gà, chỉ để trong AVOID | Nhắc tên con vật khác ngay trong mô tả dễ làm model vẽ lẫn |
| 4 | "photoreal" mà lông lại "woodblock texture" (dễ ra lai lai) | Ghi rõ: con gà sống thật, chỉ mép lông còn vân in khắc gỗ mờ và ánh điệp | Hết mâu thuẫn chất liệu |
| 5 | "diep paper" | "điệp paper: dó paper coated with crushed scallop-shell powder that sparkles faintly" | Model không biết giấy điệp; tả cách làm thì ra đúng ánh lấp lánh |
| 6 | Màu "teal" | Màu Đông Hồ thật: đỏ son, vàng hoa hòe, xanh lá, đen than lá tre | Đúng bảng màu dân gian, tránh ra màu pháp lam |
| 7 | Cổng là "xoáy mây vàng" | Bông sen khảm trai trên bình nở ra thành cổng sáng | Mây xoắn dễ ra họa tiết Trung Quốc; sen là biểu tượng Việt |
| 8 | Âm nhạc đàn tranh | Đàn bầu và sáo trúc | Đàn tranh giống cổ tranh Trung Quốc khi nghe; đàn bầu chỉ Việt Nam có |
| 9 | Clip 2 mở thẳng ở quầy chợ, không nối | Clip 2 mở bằng thuyền lá chạm bậc đá bến sông, gà nhảy lên bờ vào chợ; dùng khung cuối clip 1 làm khung đầu | Hai clip liền mạch, không nhảy cảnh |
| 10 | "Hạt vàng" chung chung | Clip 1 mổ hạt thóc vàng, clip 2 mổ hạt ngô | Hạt thóc là chi tiết Việt và có lý cho gà |
| 11 | "16:9" chỉ nằm trong câu đầu | Thêm "in exactly 16:9 horizontal aspect ratio" | Tài liệu Muse khuyên viết đúng cụm này để khóa khung |
| 12 | Không có ảnh mẫu gà | Thêm prompt ảnh mẫu gà `ga_trong_ref.png` (tùy chọn) | Đính kèm ảnh mẫu giữ gà giống nhau giữa hai clip tốt hơn mọi câu chữ |

Độ dài: clip 1 khoảng 3.500 ký tự, clip 2 khoảng 3.600 ký tự, còn chỗ cho phần useapi tự thêm khi đính kèm ảnh (giới hạn 5.000).

## Ảnh mẫu gà (tùy chọn, nên làm): `ga_trong_ref.png`

```text
Horizontal 16:9 photoreal macro product-style shot on a dark wooden desk, soft warm oil-lamp light, shallow depth of field: one living palm-sized rooster only 8 centimetres tall, standing in profile next to a fine calligraphy brush for scale, proud upright chest; vermilion-red comb and wattles, vermilion and golden-orange neck hackles, leaf-green wing with a thin black outline, exactly three long curved tail feathers in black, golden-yellow and leaf-green, small golden-yellow beak, thin golden-yellow legs, dark round eye; every feather edge keeps a faint Vietnamese Đông Hồ woodblock-print grain and a soft pearly shimmer of scallop-shell powder. Behind it, slightly out of focus, a Đông Hồ folk print of a rooster on sparkling điệp paper. No text, no watermark, no other animals.
```

Nếu đính kèm ảnh này: thêm câu `The rooster is exactly the rooster in image_1.` ngay sau dòng đầu của mỗi prompt (clip 2 có khung đầu thì ảnh gà là image_2, viết `image_2`).

---

## CLIP 1 · 30 giây: vẽ mắt, trốn khỏi tranh, cổng sen trên bình sơn mài, thác núi tranh, thuyền lá sông Hoài

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. Cinematic macro film, photoreal, shallow depth of field, warm oil-lamp light. One tiny-creature adventure in five beats. No dialogue, no text.

THE ROOSTER, identical every second: one living palm-sized rooster that has stepped out of a Vietnamese Đông Hồ folk painting, only 8 centimetres tall, always tiny next to brushes, bowls and roofs. Vermilion-red comb and wattles; vermilion and golden-orange neck hackles; leaf-green wing with a thin black outline; exactly three long curved tail feathers, black, golden-yellow and leaf-green; small golden-yellow beak; two thin golden-yellow legs; dark round eye. A real living bird, but every feather edge keeps a faint woodblock-print grain and the soft pearly shimmer of scallop-shell powder. Proud upright chest. It struts, runs, hops and flutters low; it never flies high and never grows.

THE WORLD, Vietnamese only: điệp paper (dó paper coated with crushed scallop-shell powder that sparkles faintly) printed in Đông Hồ folk colours: vermilion, pagoda-tree yellow, leaf green, charcoal black; a dark wooden artist desk; black-and-gold Vietnamese lacquer inlaid with mother-of-pearl; the Hoài River in Hội An with yellow old-town walls, silk lanterns and moss-dark tiled roofs.

0-5s, extreme macro, slow push-in: a fine brush paints the last dark dot of the eye on the flat printed rooster on điệp paper, a bowl of vermilion pigment beside it; the painted eye blinks and, in a match cut, becomes a real wet eye; paper fibres lift like dry grass.
5-10s, low tracking camera at foot height: the rooster peels itself off the paper, shakes shimmering shell dust from its comb, flutters once, then struts and runs across the giant desk past a brush as big as a tree trunk, an ink stone and pigment bowls; tiny glowing golden three-toed footprints appear behind it.
10-15s: it reaches a huge black-and-gold lacquer vase; a mother-of-pearl lotus inlaid on the vase glows and opens into a slowly turning golden light; the rooster hops and flutters into it, tail feathers streaming; the camera follows through a light-flare wipe.
15-22s, sweeping side tracking shot: inside the painting world it runs and hops across painted leaf-green mountains; a turquoise waterfall pours out of the painting as real splashing water; painted clouds drift at foot level; it pecks one glowing golden rice grain from a rock; waterfall spray wipes to night.
22-30s, gentle forward dolly, wide frame: night on the Hoài River; the rooster steps onto a single golden leaf floating like a tiny boat, wings half open for balance; silk-lantern reflections ripple around it; yellow walls and tiled roofs soft far behind; tiny in the frame, it looks toward the warm lights of a night market as the leaf glides on.

AUDIO: soft brush strokes, tiny claw taps and feather rustles on wood, one very soft distant crow at 8s, a faint bell-like chime at the lotus portal, waterfall hush, gentle river water and a far night-market murmur; one slow, bending note of a Vietnamese đàn bầu monochord at the end. No voices, no lyrics.

AVOID: vertical framing, a big rooster filling the frame, poster composition, Chinese architecture or characters, cloisonné enamel, cloud-scroll patterns, Tang-style market, deer, phoenix, dragon, peacock, hen, chicks, cartoon, anime, video-game CGI, text, watermark, logo, deformed beak, extra legs, extra tail feathers, comb changing colour, modern city, cars, neon.
```

### Nhịp và máy quay clip 1

| Giây | Cảnh | Máy quay / chuyển cảnh |
|---|---|---|
| 0–5 | Cọ chấm mắt cuối trên giấy điệp, mắt chớp | Macro đẩy chậm; match cut mắt vẽ → mắt thật |
| 5–10 | Bóc mình khỏi tranh, chạy qua bàn vẽ khổng lồ | Tracking thấp ngang chân; dấu chân vàng |
| 10–15 | Bông sen khảm trai nở thành cổng sáng | Đuổi theo cú nhảy; flare sáng làm wipe |
| 15–22 | Núi tranh, thác đổ thành nước thật, mổ hạt thóc | Tracking ngang quét; bọt thác wipe sang đêm |
| 22–30 | Thuyền lá trên sông Hoài, đèn lồng | Dolly tiến nhẹ, gà nhỏ trong khung rộng |

---

## CLIP 2 · 30 giây: lên bến, chợ đêm, mái ngói âm dương, giọt nước xanh, bản đồ tranh, chén trà, về tranh

**Khung đầu:** khung cuối clip 1 (cắt bằng `ffmpeg -sseof -0.1 -i clip1.mp4 -frames:v 1 khung-cuoi-1.png`), đính kèm làm image_1.

```text
Horizontal 16:9 video, 30 seconds, in exactly 16:9 horizontal aspect ratio. The video starts exactly on image_1 and continues. Cinematic macro film, photoreal, shallow depth of field, warm lantern light turning to dawn. One tiny-creature adventure in six beats. No dialogue, no text.

THE ROOSTER, identical every second: one living palm-sized rooster that has stepped out of a Vietnamese Đông Hồ folk painting, only 8 centimetres tall, always tiny next to baskets, roofs and cups. Vermilion-red comb and wattles; vermilion and golden-orange neck hackles; leaf-green wing with a thin black outline; exactly three long curved tail feathers, black, golden-yellow and leaf-green; small golden-yellow beak; two thin golden-yellow legs; dark round eye. A real living bird, but every feather edge keeps a faint woodblock-print grain and the soft pearly shimmer of scallop-shell powder. Proud upright chest. It struts, runs, hops and flutters low; it never flies high and never grows.

THE WORLD, Vietnamese only: a Hội An riverside night market with steaming bamboo baskets, clay pots and low wooden stools; a curved roof ridge of interlocking yin-yang clay tiles; a painted map of leaf-green mountains and golden rivers on sparkling điệp paper; a dark wooden artist desk; a plain glazed Vietnamese tea cup; the edge of a Đông Hồ folk print.

0-7s, fast low tracking camera: the golden leaf bumps against the stone steps of the river bank; the rooster hops up onto the bank and runs past a giant food stall, steaming bamboo baskets and clay pots towering over it; it dodges a falling green herb leaf and pecks one golden corn kernel; people far above stay blurred and out of focus; warm lantern bokeh wipes to the roof.
7-12s, the camera tilts up and holds wide, the roof filling the lower frame: in short fluttering hops it reaches the curved yin-yang tile ridge, a tiny proud silhouette against a deep blue night sky, its three tail feathers lifting in the wind; it crows softly toward the moon.
12-15s, slow motion, macro: one glowing blue water drop falls past the rooster on the ridge; it tilts its head and watches; everything else is still.
15-20s, the camera pulls high: in a match cut the falling drop becomes a golden river on a painted map on điệp paper, leaf-green mountains and a tiny glowing town; a trail of tiny golden three-toed footprints draws the way home across the map; curling steam wipes to the desk.
20-25s, dawn, slow macro orbit: on the artist desk the rooster stands on a golden leaf floating on tea inside a giant tea cup; ripples spread, steam curls around its red comb; it dips its beak once.
25-30s, slow push-in as the lamp light fades: it hops out of the cup and crosses the desk, leaving glowing golden footprints, reaches the Đông Hồ print, flattens back into it in its original proud pose and freezes; only the golden footprints and one red feather outside the paper prove it ever left.

AUDIO: night-market murmur and sizzling steam, tiny claw taps on roof tiles, one soft crow at 10s, one clear water-drop chime at 13s, soft wind over the map, tea ripples, a faint brush stroke at the end; a gentle Vietnamese đàn bầu and soft bamboo flute. No voices, no lyrics.

AVOID: vertical framing, a big rooster filling the frame, poster composition, Chinese architecture or characters, cloisonné enamel, Tang-style market, deer, phoenix, dragon, peacock, hen, chicks, cartoon, anime, video-game CGI, text, watermark, logo, deformed beak, extra legs, extra tail feathers, comb changing colour, modern city, cars, neon, close-up human faces.
```

### Nhịp và máy quay clip 2

| Giây | Cảnh | Máy quay / chuyển cảnh |
|---|---|---|
| 0–7 | Thuyền lá chạm bậc đá, gà lên bờ, chạy qua quầy chợ, mổ hạt ngô | Tracking thấp nhanh; bokeh đèn lồng wipe |
| 7–12 | Nhảy lên nóc mái ngói âm dương, gáy khẽ | Tilt lên, giữ khung rộng |
| 12–15 | Giọt nước xanh rơi chậm, gà nghiêng đầu | Macro, quay chậm |
| 15–20 | Giọt nước thành sông trên bản đồ tranh, dấu chân vàng | Kéo máy cao; match cut; hơi trà wipe |
| 20–25 | Đứng trên lá vàng trong chén trà lúc bình minh | Orbit macro chậm |
| 25–30 | Về tranh nằm im, chỉ còn dấu chân vàng và một lông đỏ | Đẩy chậm, đèn tắt dần |

---

## Checklist giữ bản

- [ ] Gà luôn tí hon so với cọ, bình, quầy, mái, chén; không cảnh nào gà to như poster.
- [ ] Mào đỏ son, cổ đỏ vàng, cánh xanh lá, đúng 3 lông đuôi đen, vàng, xanh lá, chân vàng, giống nhau ở hai clip.
- [ ] Gà chỉ chạy, nhảy, vỗ cánh thấp; không bay cao, không thành phượng, công, gà mái.
- [ ] Cổng trên bình là bông sen khảm trai, không phải mây xoắn; không kiến trúc, chữ, men pháp lam kiểu Trung Quốc.
- [ ] Nhạc đàn bầu, sáo trúc; không giọng người.
- [ ] Clip 2 mở đúng khung cuối clip 1 (thuyền lá), nối liền.
- [ ] Khung cuối: gà nằm im trong tranh, ngoài giấy còn dấu chân vàng ba ngón và một lông đỏ.

**Lưu ý nhỏ:** tranh Đông Hồ là của làng Đông Hồ (Bắc Ninh), sông Hoài ở Hội An (Quảng Nam). Gà "đi chơi" từ tranh miền Bắc vào phố cổ miền Trung vẫn hợp vì là chuyến phiêu lưu trong tranh. Nếu anh muốn trọn một vùng, em đổi cảnh sông Hoài và chợ đêm thành bến sông Đuống và phiên chợ tranh Đông Hồ ngày Tết.
