# Mông Cổ 1258 · Trailer "Đại bàng từ phương bắc" (tranh sơn dầu sử thi chuyển sang cảnh thật)

**Bản 2 (13/12/2026).** **4 clip × 10 giây + khung kết 2,4 giây, khoảng 41 giây** · dọc 9:16. Một bản dùng chung TikTok, YouTube Shorts và Facebook (40 giây vừa khung Facebook).

**Ý tưởng (anh đặt):**
- Một tướng Mông Cổ đứng trên đỉnh núi, con đại bàng đậu trên tay. Đại bàng cất cánh, lao xuống núi.
- Nửa đầu là **tranh sơn dầu sử thi chuyển động**. Anh chọn ngày 13/12, theo ảnh mẫu anh gửi; trước đó đã thử anime rồi tranh truyền thống Mông Cổ.
- Khi đại bàng lao qua biển mây thì hình **chuyển sang cảnh thật**.
- Đại bàng bay xuống Thăng Long thời Trần, toàn cảnh hoành tráng.
- Kết: con đại bàng lượn trên kinh thành, Anh Tư đứng gác cổng nhỏ xíu ngẩng lên nhìn.

**Ý nghĩa:** đại bàng là con mắt của quân Mông Cổ, bay trước đạo quân.
- Hai bên chưa chạm nhau: quân Mông Cổ ở trên núi phía bắc, kinh thành ở dưới chưa ai biết gì.
- Phía bắc là **bức tranh treo bảo tàng**: oai, xa, như truyền thuyết. Xuyên mây xuống đất Đại Việt thì thành **phim thật**: chuyện sắp xảy ra là thật.

**Phong cách sơn dầu** (theo ảnh mẫu, tả bằng đặc điểm trong mọi prompt):
- nét cọ dày, thấy vệt dao bay;
- trời vàng đất hổ phách, mặt trời thấp bên phải;
- núi xếp lớp mờ dần trong sương, biển mây trắng kem;
- áo lam trầm, giáp lá đồng nâu, lông thú nâu vẽ phóng tay;
- sáng tối đậm, thấy vân vải toan.

Nhân vật chuyển động mượt nhưng vẫn giữ nét cọ như tranh.

**Bản 2 thêm 6 kỹ thuật** (theo `../phong-cach-la/THU-VIEN-PHONG-CACH-KENH.md`):

| # | Kỹ thuật | Ở đâu |
|---|---|---|
| 1 | **A3 tọa độ:** chữ mốc clip 1 là `22.5° N · 104° E · mùa đông 1257` (chỗ sông Thao vào đất Việt, đường quân Mông Cổ sắp đi) | Clip 1 |
| 2 | **Cắt khớp con mắt:** mắt đại bàng nhìn xuống → cắt thẳng sang mắt Anh Tư ngẩng lên, cùng vị trí trong khung | Cuối clip 3 → đầu clip 4 |
| 3 | **A4 dựng cảnh trống trước:** ảnh Thăng Long và cổng thành không người (`-canh4.png`), sửa mái cho đúng kiểu Việt trên ảnh tĩnh, rồi mới tạo clip 4 có Anh Tư | Clip 4 |
| 4 | **A12 tách lớp làm parallax** từ ảnh `k1`: không tốn lượt Muse | Bản dự phòng clip 1, ảnh bìa động |
| 5 | **B7 phơi sáng kép:** bóng đại bàng sải cánh, bên trong là Thăng Long lúc hoàng hôn | Khung kết 2,4 giây (clip 5) |
| 6 | **A13 poster chuyển động** từ khung kết | Bài ghim đầu trang Facebook |

**Ảnh khung đầu:** dùng luôn ảnh mẫu anh gửi, lưu thành `mc1258-trailer-dai-bang-k1.png`. Bên dưới vẫn có prompt nếu anh muốn tạo lại.

**Đăng:** đề xuất **21h thứ Bảy 19/12/2026**, sau nx8 (chờ anh chốt; lịch cũ 12/1/2027 không còn dùng). Làm trailer chính, ghim đầu trang.
- Tập 1 lên lúc 12h trưa Chủ Nhật 20/12/2026.
- Ngày này em đã ghi vào `../LICH-DANG-CA-CHUOI.md` dưới dạng đề xuất, chưa duyệt.

**Người thật:** vị tướng **không tên**, chỉ thấy từ phía sau hoặc bóng nghiêng, không thấy rõ mặt. Vị tướng thật của trận này là Ngột Lương Hợp Thai, nhưng trailer không gọi tên. Không cờ, không quân đông, không vũ khí giơ lên, không trẻ em.

**Nhãn:** "AI tái hiện · lời thoại hư cấu".

**Dựng:**
1. Khung kết: `ffmpeg -sseof -3 -i mc1258-trailer-dai-bang-4.mp4 -vn mc1258-trailer-dai-bang-4-duoi.wav`, rồi `python3 ../tools/anh_thanh_clip.py tinh mc1258-trailer-dai-bang-ket.png mc1258-trailer-dai-bang-5-ket.mp4 --giay 2.4 --day 0.04 --am mc1258-trailer-dai-bang-4-duoi.wav` (nốt nhạc cuối clip 4 ngân tiếp rồi nhỏ dần).
2. Ghép: `python3 ../tools/tiktok.py --chi tiktok mc1258-trailer-dai-bang.plan.txt mc1258-trailer-dai-bang.mp4` (ra `mc1258-trailer-dai-bang-tiktok.mp4`).

## Chỗ chuyển tranh sang cảnh thật: hai cách

**Cách A, chắc ăn (bản chính):** giấu chỗ chuyển **trong biển mây**.
- **Clip 2 (tranh):** đại bàng lao vào biển mây sơn dầu. Mây vẽ dày dần đến khi cả khung là **một màu trắng kem**.
- **Clip 3 (cảnh thật):** bắt đầu từ chính khung trắng đó (script tự cắt `mc1258-trailer-dai-bang-2-cuoi.png`). Đại bàng xuyên ra khỏi mây thật.
- Chỗ nối là hai khung trắng, chuyển mờ 0,4 giây.

**Cách B, đẹp hơn nếu Muse làm được:** ở cuối file có prompt **bản B** cho clip 2, cho nét cọ mịn dần thành ảnh thật ngay trong clip.
- Tranh sơn dầu này vốn đã gần thật (ánh sáng, khối, phối cảnh đều thật), nên khả năng Muse chuyển mượt **cao hơn hẳn** so với anime hay tranh phẳng.
- Anh nên tạo thử bản B một lần. Nếu đẹp thì dùng bản B rồi tạo lại clip 3 nối từ khung cuối của nó (clip 4 giữ nguyên).

**Luật nối:** clip 1 → 2 → 3 nối khung cuối: **tạo lại clip 1 hoặc 2 thì phải tạo lại các clip sau nó trong nhóm này.** Clip 4 **không** nối khung cuối nữa (mở bằng cú cắt khớp con mắt), nên tạo lại clip 4 bao nhiêu lần cũng không phải làm lại clip 3, và ngược lại.

## Lời

| Clip | Phong cách | Ai nói | Lời | Số chữ |
|---|---|---|---|---|
| 1 | Tranh sơn dầu | Không ai nói (gió, tiếng đại bàng, nhạc) | — | — |
| 2 | Tranh sơn dầu | Không ai nói (đại bàng lao xuống, nhạc dồn) | — | — |
| 3 | Cảnh thật | Anh Tư (lồng tiếng) | Mùa đông năm 1257, có tin từ biên giới. Một đạo quân đi đâu thắng đó… đang nhìn về phía nam. | 21 |
| 4 | Cảnh thật | Anh Tư (lồng tiếng) | Kinh thành vẫn đông vui, chưa ai biết gì. Còn em đứng gác cổng… thấy con chim ấy lượn ba vòng. | 21 |

Hai clip tranh không có lời, để hình và nhạc tự nói. Lời chỉ bắt đầu khi sang cảnh thật.

**Chữ hậu kỳ:**
- Clip 1: "22.5° N · 104° E · mùa đông 1257", mốc thời gian 3 giây đầu (nằm trên, không đè hook).
- Clip 2: "Quân Mông Cổ", 1.0–3.6s, màu phe tống.
- Clip 3: "Đại Việt", 3.0–5.6s.
- Clip 4: "Thăng Long", 0.6–3.2s.

**Hook:** `Đại bàng / từ phương bắc`

**Câu cuối màn hình:** `20/12 · 19h / Mông Cổ 1258`, hiện 2 giây trên khung kết phơi sáng kép.

## Ảnh khung đầu clip 1: `mc1258-trailer-dai-bang-k1.png` (dùng ảnh mẫu anh gửi; prompt để tạo lại nếu cần)

```
Vertical 9:16, an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture. A lone 13th-century Mongol general seen from behind, face not visible, standing on a jagged rocky summit above a sea of clouds at dawn; a round riveted iron helmet with a thick brown fur brim, bronze-brown lamellar armour over a long deep-blue robe, a brown fur cloak and fur strips blowing in the wind, his right arm raised to the side in a thick leather glove; a huge golden eagle perched on the glove, wings half open, looking right toward the low sun; below and beyond, endless mountain ridges fading into golden haze. No flags, no other soldiers, no weapons raised, no text, no watermark.
```

## Clip 1 · Đỉnh núi, đại bàng trên tay (tranh sơn dầu)

File Muse: `mc1258-trailer-dai-bang-1.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-k1.png`

```
Vertical 9:16 video, 10 seconds, an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture, now moving like a living painting. The video starts exactly on image_1. Same painted look for the whole clip.

RHYTHM: stillness, then one huge release. If the image turns into a photograph, anime, cartoon or 3D render, or the general's face is shown, it is wrong.
PAINTING RULE - VERY IMPORTANT: every frame stays an oil painting with visible thick brushstrokes, exactly like image_1; only the things in it move: clouds drift, fur and cloth ripple, the eagle moves.
CAMERA RULE - VERY IMPORTANT: one slow push in toward the general's back, then a smooth follow of the eagle as it launches; no cut.

0-4s, starting on image_1: the camera pushes in slowly; painted clouds drift across the golden sky; the fur strips and the blue robe ripple in the wind; the eagle on the glove ruffles its feathers and turns its head south; the general's face stays hidden. Avoid: his face; other soldiers; flags.
4-7s, the general lifts his arm in one strong motion; the eagle spreads enormous wings, golden light through its feathers, and launches off the glove. Avoid: the eagle changing size or species.
7-10s, the camera follows behind the eagle as it soars out over the summit; the painted sea of clouds and the hazy golden ridges open up beneath it; the clip ends behind the eagle, wings wide, beginning to tilt downward. Avoid: any cut; the style changing.

Audio: no speech at all. Howling high-altitude wind, the flap of a fur cloak, one long piercing eagle cry at 4.5s, a deep Mongolian throat-singing drone and a horsehead fiddle building under it, a huge drum hit as the eagle launches.

Style: an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture; smooth movement like a living painting, the brushstrokes stay visible. The general: 13th-century Mongol, deep-blue robe, bronze-brown lamellar armour, riveted iron helmet with fur brim, fur cloak, leather glove. NO photograph in this clip, NO anime, NO cartoon, NO 3D render, NO Japanese samurai armour, NO Chinese armour, no flags or banners, no other soldiers, no weapons raised, no blood, no text, no watermark.
```

## Clip 2 · Đại bàng lao xuống núi, vào biển mây (tranh sơn dầu)

File Muse: `mc1258-trailer-dai-bang-2.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-1-cuoi.png`

```
Vertical 9:16 video, 10 seconds, an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture, moving like a living painting. The video starts exactly on image_1 and continues the same flight. Same painted look for the whole clip.

RHYTHM: one long dive that keeps accelerating, ending swallowed by white cloud. If the image turns into a photograph, anime or 3D, or the clip ends on anything but plain creamy white, it is wrong.
ENDING RULE - VERY IMPORTANT: from 8s the whole frame is plain soft creamy white cloud, nothing else visible.

0-3s, behind the eagle: it folds its wings and tips into a steep dive down the painted rocky mountain face, jagged rocks in thick dark brushstrokes sweeping past. Avoid: any cut; the eagle changing.
3-6s, the camera dives alongside it, its golden eye and hooked beak sharp in the foreground, golden light on its feathers; below, through gaps in the cloud sea, painted valleys and a thin river run south. Avoid: soldiers; flags; any city.
6-10s, the eagle plunges into the sea of clouds; the painted clouds swell around the camera in thick creamy strokes until, at 8s, the frame is completely plain soft creamy white and stays white to the end. Avoid: the eagle reappearing; gold or any colour after 8s.

Audio: no speech at all. Rising roar of wind, feathers whistling, the throat-singing drone climbing, horsehead fiddle racing, drums accelerating, then a sudden muffled whoosh and near-silence from 8s.

Style: an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture; smooth movement like a living painting, the brushstrokes stay visible. NO photograph in this clip, NO anime, NO cartoon, NO 3D render, no flags or banners, no soldiers, no blood, no text, no watermark.
```

## Clip 3 · Xuyên mây ra cảnh thật, đất Đại Việt, kết ở mắt đại bàng (cảnh thật)

File Muse: `mc1258-trailer-dai-bang-3.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-2-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, northern Đại Việt, winter 1257, golden morning light with thin mist. The video starts exactly on image_1, which is pure white cloud. One continuous flight, then ONE hard cut at 8.6s to an extreme close-up of the eagle's eye.

RHYTHM: the eagle bursts out of the cloud into a real world, glides toward the capital, then everything stops on its eye. If the image is drawn, animated or cartoon-like after 1.5s, it is wrong.
STYLE RULE - VERY IMPORTANT: from the moment the cloud clears, everything is photorealistic live-action film: real feathers, real landscape, real light.
EYE RULE - VERY IMPORTANT: the last shot is a locked extreme close-up of ONE golden eagle eye, the head in profile facing frame-left, the eye placed in the upper third of the frame, slightly left of centre, looking DOWN; it must stay still and sharp until the end, so it can cut to a man's eye in the same place.

0-2s, starting on white cloud: the cloud thins and tears apart; a real golden eagle bursts out of it, wings spread, the camera right behind it. Avoid: any drawn or anime look.
2-6s, below the eagle spreads northern Đại Việt in the golden morning: misty limestone hills, terraced rice fields, a wide brown river winding south, small villages under bamboo groves with smoke from cooking fires. Avoid: soldiers; flags; any modern thing.
6-8.6s, the eagle glides along the river, descending; far ahead, on the river's bank in the mist, a great walled city appears with red-brown roofs and a tall slender brick tower. Avoid: reaching the city.
8.6-10s, hard cut, extreme close-up macro, locked: the eagle's golden eye with its dark pupil and the edge of its hooked beak, the eye in the upper third slightly left of centre, the pupil turning down as if it has seen something below; golden light on the feathers around it; the background is soft blurred mist. Avoid: camera movement; a second eagle; the eye moving out of place.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Mùa đông năm một nghìn hai trăm năm mươi bảy, có tin từ biên giới. Một đạo quân đi đâu thắng đó… đang nhìn về phía nam." His voice: a warm, slightly husky male voice around 30, medium-low pitch, natural Northern (Hà Nội) accent, quiet and serious, voice-over. Nobody else speaks. Under it: wind over wings, a distant eagle cry, the music turning from throat-singing into đàn bầu and strings; at 8.6s the wind drops away and only one held low note remains.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth aerial follow, natural highlight roll-off, warm golden winter morning with thin mist, slightly desaturated palette of indigo, mud-brown and misty blue-green; the final close-up with a macro lens, razor-thin focus. NO painting, NO anime, NO cartoon, NO painterly look, NO Chinese Song, Ming or Qing architecture, NO Japanese pagodas, no flags or banners, no soldiers, no children, no text, no watermark.
```

## Ảnh cảnh trống cho clip 4 (kỹ thuật A4): `mc1258-trailer-dai-bang-canh4.png`

Tạo ảnh này **trước**, soát kỹ mái ngói (phải là mái cong kiểu Việt, ngói đỏ nâu, không có mái vàng kiểu Tử Cấm Thành), sửa đến khi đúng rồi mới tạo clip 4. Ảnh không có người trên cổng, để Muse ghép Anh Tư vào.

```
Vertical 9:16, photorealistic cinematic still, Thăng Long, capital of Đại Việt under the Trần dynasty, winter 1257, golden morning light with thin mist, shot on Arri Alexa 35, anamorphic 35mm, fine film grain. High three-quarter view from above and behind a city gate in a tall earthen rampart: the gate has a small wooden gate-tower with a red-brown curved tile roof and upturned eave tips, ironwood pillars; the gate-tower floor is empty, no people on it. Beyond the gate the city spreads out in golden mist: red-brown curved tile roofs, a crowded morning market seen tiny far below, boats on a canal, a tall slender twelve-storey brick tower, the Red River with many sails, rice fields to the horizon. Đại Việt Lý–Trần architecture: terracotta dragon and lotus ridge ornaments, earthen ramparts. NO Forbidden-City roofs, NO yellow glazed tiles, NO Chinese Song, Ming or Qing architecture, NO Japanese pagodas, no flags or banners, no text, no watermark.
```

## Clip 4 · Mắt Anh Tư ngẩng lên, đại bàng lượn trên Thăng Long (cảnh thật, kết)

File Muse: `mc1258-trailer-dai-bang-4.mp4` · Không có ảnh khung đầu (mở bằng cú cắt khớp con mắt) · Đính kèm: `mc1258-trailer-dai-bang-canh4.png`, `anh_tu_ref.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, Thăng Long, capital of Đại Việt under the Trần dynasty, winter 1257, golden morning light with thin mist. Three shots: an extreme close-up, a hard cut to a wide shot on the gate, then one continuous grand crane-up.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, small topknot under a faded brown headband, a thin scar across the left eyebrow, thin mustache, blackened teeth, dark-brown cotton tunic with a brown sash, barefoot, spear in hand, rattan shield on his back. The city gate and the city are exactly as image_1.

RHYTHM: one man's eye answers the eagle's eye; the eagle circles over a living city that does not know. If the city shows any fire, soldiers fighting or panic, it is wrong.
EYE RULE - VERY IMPORTANT: the first shot is a locked extreme close-up of Anh Tư's LEFT eye and the scar on his left eyebrow, his head in profile facing frame-left, the eye placed in the upper third of the frame, slightly left of centre, looking UP; it sits exactly where the eagle's eye sat in the shot before, facing the same way.
ENDING RULE - VERY IMPORTANT: the clip ends high above the whole city, the eagle a dark shape circling in the foreground, Anh Tư a tiny figure on the gate-tower looking up.

Shot 1, 0-2s, extreme close-up macro, locked: Anh Tư's left eye and scarred eyebrow in profile, sun-browned skin, the eye in the upper third slightly left of centre; the pupil lifts slowly upward; a dark bird-shadow passes across his face. Avoid: camera movement; the whole face; a smile.
Shot 2, 2-5s, hard cut, wide shot from above and behind the gate-tower, matching image_1: Anh Tư stands on the gate-tower, seen from behind, spear in hand, head tilted up; the eagle's shadow slides across the red-brown roofs below; the market far below goes on, nobody else looks up. Avoid: his face toward the camera; people pointing; panic.
Shot 3, 5-10s, the camera rises straight up and back past the circling eagle: the whole of Thăng Long spreads out in the golden mist, the Red River with many sails, rice fields to the horizon, the walled royal citadel far in the centre; on the gate, Anh Tư is a tiny figure looking up; the eagle circles a third time in the foreground. Avoid: the royal citadel close up; flags; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Kinh thành vẫn đông vui, chưa ai biết gì. Còn em đứng gác cổng… thấy con chim ấy lượn ba vòng." The same warm, slightly husky Northern voice, low and uneasy, voice-over. Nobody else speaks. Under it: the held low note continuing from before, then the hum of the city far below, one eagle cry at 6s, the music swelling to its grandest wide orchestral peak with đàn bầu and deep drums, and the throat-singing drone returning faintly underneath, holding one long note to the end.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, the first shot with a macro lens and razor-thin focus, then a perfectly smooth grand crane-up, natural highlight roll-off, warm golden winter morning with thin mist, slightly desaturated palette of terracotta red-brown, indigo and misty blue-green. Đại Việt townspeople: buns and cloth turbans, brown and indigo cotton, bare feet, conical hats. Đại Việt Lý–Trần architecture: red-brown curved tile roofs with upturned eave tips, terracotta dragon and lotus ridge ornaments, ironwood pillars on stone lotus bases, earthen ramparts. NO painting, NO anime, NO cartoon, NO Forbidden-City roofs, NO Chinese Song, Ming or Qing architecture or costumes, NO Japanese pagodas, NO Korean hanbok, no flags or banners, no children, no text, no watermark.
```

**Nếu hai con mắt không khớp vị trí hoặc nhìn ngược phía:** tạo lại clip 4. Clip 4 đứng riêng nên không phải làm lại gì khác. Không lật ngang hình, vì sẹo sẽ chạy sang mày phải.

## Khung kết · phơi sáng kép (kỹ thuật B7): `mc1258-trailer-dai-bang-ket.png`

Ảnh tĩnh, tạo bằng ảnh (không tốn lượt video). Dựng thành clip 5 dài 2,4 giây bằng `anh_thanh_clip.py tinh` (xem mục Dựng ở đầu file). Dòng chữ kết `20/12 · 19h / Mông Cổ 1258` hiện ở giữa, nên giữa ảnh để thoáng.

```
Vertical 9:16, double exposure artwork. The silhouette of a golden eagle with wings spread wide, seen from below, fills the upper two thirds of the frame; INSIDE the silhouette, a photorealistic view of Thăng Long, capital of Đại Việt in 1257, at golden sunset: red-brown curved tile roofs with upturned eave tips, a tall slender twelve-storey brick tower, the Red River with many sails, mist over rice fields, warm amber light. OUTSIDE the silhouette, a plain warm cream background painted with thick oil-paint brushstrokes and faint canvas texture, like the sky of a classical history painting, golden-ochre near the wingtips. The edges of the wings dissolve softly into brushstrokes. The middle band of the image, across the eagle's chest, is calm and low in detail. NO Forbidden-City roofs, NO Chinese or Japanese architecture, no flags or banners, no people visible, no text, no watermark.
```

## Bài ghim Facebook · poster chuyển động (kỹ thuật A13)

Tạo một video 10 giây từ chính ảnh khung kết (Muse, ảnh khung đầu là `mc1258-trailer-dai-bang-ket.png`). Đăng làm bài ghim, chữ ghi ở phần nội dung bài, không ghi lên hình. Mục này không đặt tên "Clip" nên `useapi_muse.py` không tự tạo; anh dán tay trên Muse.

```
Vertical 9:16 video, 10 seconds. The video starts exactly on image_1 and keeps its layout exactly: the eagle silhouette stays fixed in the same place and the same size for the whole clip. Animate this poster gently: inside the silhouette, the sails on the Red River drift slowly, thin smoke rises from roofs, mist moves over the rice fields, the sunset light flickers warmly; outside the silhouette, the oil-paint brushstrokes of the cream sky shimmer very slightly; the feathers at the wingtips stir once as if in wind. The camera pushes in very slowly, almost still. Audio: a low wind, one distant eagle cry at 6s, a single held throat-singing note. NO new objects, NO text, no flags, no people visible, no watermark.
```

## Bản dự phòng clip 1 · tranh tách lớp (kỹ thuật A12)

Dùng khi Muse làm mất nét cọ ở clip 1, hoặc để làm ảnh bìa động. Không tốn lượt Muse. Tách ảnh `k1` thành 3 ảnh bằng công cụ sửa ảnh AI (Gemini, ChatGPT…), mỗi lần một ảnh, dán ảnh `k1` kèm câu dưới đây:

| Lớp | File | Câu yêu cầu |
|---|---|---|
| Nền | `k1-nen.png` | `Remove the general, the eagle and the rocky summit from this painting and fill the space with the same painted sky, distant mountain ridges and sea of clouds; keep the size, the oil-paint style and the light identical.` |
| Giữa | `k1-giua.png` | `Keep ONLY the sea of clouds and the nearer mountain ridges of this painting exactly as they are; replace everything else (the sky, the general, the eagle, the summit) with a flat pure green #00FF00 background; same size.` |
| Trước | `k1-truoc.png` | `Keep ONLY the general, the eagle on his glove and the rocky summit he stands on, exactly as painted; replace everything else with a flat pure green #00FF00 background; same size.` |

Dựng: `python3 ../tools/anh_thanh_clip.py lop k1-nen.png k1-giua.png k1-truoc.png mc1258-trailer-dai-bang-1.mp4 --giay 10 --huong trai`
- Nền trôi 24 điểm ảnh, lớp giữa 70, lớp trước 150: chiều sâu tự hiện ra mà nét cọ vẫn nguyên.
- Bản này đại bàng **không cất cánh**. Nếu dùng làm clip 1 thì clip 2 bắt đầu từ khung cuối của nó (đại bàng còn trên tay): sửa dòng đầu khoảng 0–3s của clip 2 thành "the eagle launches off the glove and folds into a steep dive".
- Đã chạy thử trên máy (13/12): ra 1080x1920, 10 giây, lớp xanh tách sạch.

## Bản B cho clip 2 (nên thử: chuyển phong cách ngay trong clip)

File Muse: `mc1258-trailer-dai-bang-2b.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-1-cuoi.png`

Nếu dùng bản B: đổi tên thành `mc1258-trailer-dai-bang-2.mp4`, rồi tạo lại clip 3 (clip 4 không cần làm lại). Khi đó clip 3 không bắt đầu từ mây trắng nữa: bỏ câu "image_1, which is pure white cloud" và đoạn 0–2s, thay bằng "the eagle continues gliding south".

```
Vertical 9:16 video, 10 seconds. The video starts exactly on image_1 and continues the same flight. One continuous dive, no cut.

STYLE TRANSITION RULE - VERY IMPORTANT: from 0s to 4s the image is an epic classical oil painting brought to life, in the manner of a romantic 19th-century history painting: thick impasto brushstrokes and palette-knife texture you can see, warm golden-ochre dawn sky with broken amber clouds, a low sun glowing on the right, layers of misty mountain ridges fading into haze, a sea of creamy white clouds, muted deep-blue cloth, bronze-brown lamellar armour and brown fur painted with loose confident strokes, dramatic chiaroscuro, faint canvas texture; from 4s to 7s, as the eagle dives through a thin veil of cloud, the brushstrokes smooth out and melt away, the painted light becomes real sunlight, and the painted feathers become real feathers; from 7s to 10s everything is fully photorealistic live-action film. The eagle keeps the same shape, colours and size the whole time; the golden dawn light stays the same, so the change feels like the painting coming alive.

0-4s, painting: the eagle folds its wings and dives down the painted rocky mountain face.
4-7s, the eagle passes through a veil of cloud; the painting turns real around it.
7-10s, photorealistic: the eagle levels out above misty limestone hills, rice terraces and a wide brown river winding south. Avoid: soldiers; flags; any city yet.

Audio: no speech at all. Wind roaring, feathers whistling, throat-singing drone turning into đàn bầu and strings exactly as the image turns real.

Style: begins as the oil painting described above and ends as live-action film shot on Arri Alexa 35, anamorphic 35mm, fine film grain, golden winter morning, slightly desaturated indigo, mud-brown and misty blue-green. NO anime, NO cartoon, no flags or banners, no soldiers, no blood, no text, no watermark.
```

## Lịch sử

- **Sử chép (A):**
  - Cuối năm 1257 quân Mông Cổ do Ngột Lương Hợp Thai chỉ huy từ Vân Nam tiến vào Đại Việt theo đường sông Thao (*Đại Việt sử ký toàn thư*, *Nguyên sử*).
  - Thăng Long khi ấy là kinh đô nhà Trần. Tháp Báo Thiên (1057) vẫn đứng.
- **Mức B:**
  - Người Mông Cổ nuôi đại bàng săn mồi là tập tục có thật.
  - Con đại bàng bay trinh sát trước đạo quân là **hình ảnh biểu tượng**, không phải chuyện sử chép.
- **Hư cấu:** vị tướng trên đỉnh núi, đường bay của con chim, lời Anh Tư.
- **Lưu ý khi xem bản tạo:**
  - Clip 1–2 có thể bị Muse làm mất nét cọ (ra ảnh thật hoặc 3D quá sớm), hoặc vẽ áo giáp kiểu samurai Nhật. Nếu bị thì tạo lại.
  - Clip 3–4 có thể bị vẽ mái kiểu Tử Cấm Thành. Nếu bị thì tạo lại (clip 4 đỡ hơn nhờ ảnh cảnh trống).
  - Cú cắt khớp con mắt: hai mắt phải cùng chỗ, cùng hướng nhìn ngang. Soát bằng `python3 ../tools/kiem_tra_clip.py` (ảnh nối `noi-*.jpg`).
- **Tọa độ:** 22.5° N, 104° E là vùng Lào Cai, nơi sông Thao (sông Hồng) chảy từ Vân Nam vào, khớp với đường tiến quân sử chép.

## Đăng

**Tiêu đề:** `Đại bàng từ phương bắc | Trailer Mông Cổ 1258`

**Mô tả:**
```
Mùa đông năm 1257, trên núi phía bắc có một con đại bàng cất cánh 🦅 Kinh thành Thăng Long vẫn đông vui, chưa ai biết gì… Mông Cổ 1258, loạt mới của Anh Tư, bắt đầu 19h ngày 20/12.
#povlichsu #POV #lichsuvietnam #mongco1258 #thanglong #nhatran #anhtu #trailer
```

**Bình luận ghim:** `20/12 · 19h: Mông Cổ 1258 tập 1. Con đại bàng ấy báo tin gì? 🦅`

Khi đăng: bật nhãn nội dung AI (TikTok "Nội dung do AI tạo", YouTube "Thông tin về AI", Facebook nhãn AI). Tiêu đề Shorts: `Đại bàng từ phương bắc · Mông Cổ 1258 #Shorts`.
