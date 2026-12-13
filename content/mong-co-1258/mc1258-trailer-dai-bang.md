# Mông Cổ 1258 · Trailer "Đại bàng từ phương bắc" (anime chuyển sang cảnh thật)

**4 clip × 10 giây, khoảng 40 giây** · dọc 9:16. Một bản dùng chung TikTok, YouTube Shorts và Facebook (40 giây vừa khung Facebook).

**Ý tưởng (anh đặt):**
- Một tướng Mông Cổ đứng trên đỉnh núi, con đại bàng đậu trên tay. Đại bàng cất cánh, lao xuống núi.
- Nửa đầu vẽ **kiểu anime**. Khi đại bàng lao qua biển mây thì hình **chuyển sang cảnh thật**.
- Đại bàng bay xuống Thăng Long thời Trần, toàn cảnh hoành tráng.
- Kết: con đại bàng lượn trên kinh thành, Anh Tư đứng gác cổng nhỏ xíu ngẩng lên nhìn.

**Ý nghĩa:** đại bàng là con mắt của quân Mông Cổ, bay trước đạo quân.
- Hai bên chưa chạm nhau: quân Mông Cổ ở trên núi phía bắc, kinh thành ở dưới chưa ai biết gì.
- Con chim là sợi dây nối hai thế giới. Hai thế giới cũng khác nhau về hình ảnh: phía bắc vẽ anime, kinh thành là cảnh thật.

**Đăng:** đề xuất **19h, thứ Ba 12/1/2027**, làm trailer chính, ghim đầu trang. Sau đó là 3 video giới thiệu (15, 18, 21/1), rồi loạt bắt đầu 22/1.
- Ngày 12/1 trong lịch đang trống.
- Ngày này em đã ghi vào `../LICH-DANG-CA-CHUOI.md` dưới dạng đề xuất, chưa duyệt.

**Người thật:** vị tướng **không tên**, chỉ thấy từ phía sau hoặc bóng nghiêng ngược sáng, không thấy rõ mặt. Vị tướng thật của trận này là Ngột Lương Hợp Thai, nhưng trailer không gọi tên. Không cờ, không quân đông, không vũ khí giơ lên, không trẻ em.

**Nhãn:** "AI tái hiện · lời thoại hư cấu".

**Dựng:** `python3 ../tools/tiktok.py --chi tiktok mc1258-trailer-dai-bang.plan.txt mc1258-trailer-dai-bang.mp4` (ra `mc1258-trailer-dai-bang-tiktok.mp4`).

## Chỗ chuyển anime sang cảnh thật: cách làm chắc ăn

Muse chưa chắc đổi phong cách mượt **ngay giữa một clip**. Vì vậy em giấu chỗ chuyển **trong biển mây**:
- **Clip 2 (anime):** đại bàng lao vào biển mây, khung cuối **trắng xóa mây**.
- **Clip 3 (cảnh thật):** bắt đầu từ chính khung trắng đó (script tự cắt `mc1258-trailer-dai-bang-2-cuoi.png`). Đại bàng xuyên ra khỏi mây thì đã là cảnh thật.
- Chỗ nối là hai khung trắng, chuyển mờ 0,4 giây. Người xem thấy như con chim xuyên mây là thế giới đổi màu.

**Thử thêm, không bắt buộc:** ở cuối file có prompt **bản B** cho clip 2, đổi phong cách ngay trong clip (anime tan dần thành ảnh thật). Anh tạo thử một lần, nếu đẹp hơn thì dùng bản B rồi tạo lại clip 3–4 nối từ khung cuối của nó.

**Luật nối:** 4 clip nối khung cuối. **Tạo lại clip N thì phải tạo lại mọi clip sau nó.**

## Lời

| Clip | Phong cách | Ai nói | Lời | Số chữ |
|---|---|---|---|---|
| 1 | Anime | Không ai nói (gió, tiếng đại bàng, nhạc) | — | — |
| 2 | Anime | Không ai nói (đại bàng lao xuống, nhạc dồn) | — | — |
| 3 | Cảnh thật | Anh Tư (lồng tiếng) | Mùa đông năm 1257, có tin từ biên giới. Một đạo quân đi đâu thắng đó… đang nhìn về phía nam. | 21 |
| 4 | Cảnh thật | Anh Tư (lồng tiếng) | Kinh thành vẫn đông vui, chưa ai biết gì. Còn em đứng gác cổng… thấy con chim ấy lượn ba vòng. | 21 |

Hai clip anime không có lời, để hình và nhạc tự nói. Lời chỉ bắt đầu khi sang cảnh thật.

**Chữ hậu kỳ:**
- Clip 1: "Biên giới phía bắc · mùa đông 1257", 1.0–4.0s.
- Clip 2: "Quân Mông Cổ", 1.0–3.6s, màu phe tống.
- Clip 3: "Đại Việt", 3.0–5.6s.
- Clip 4: "Thăng Long", 0.6–3.2s.

**Hook:** `Đại bàng / từ phương bắc`

**Câu cuối màn hình:** `22/1 · 19h / Mông Cổ 1258`

## Ảnh khung đầu clip 1 (anime): lưu thành `mc1258-trailer-dai-bang-k1.png`

```
Vertical 9:16, high-budget 2D hand-drawn anime feature film still, cel-shaded characters, richly painted watercolor-and-gouache backgrounds, dramatic sky, epic scale. A lone Mongol general of the 13th century, seen from behind and slightly to the side (face not visible), stands on the narrow rocky summit of a jagged mountain peak above a sea of clouds at dawn; he wears a long dark-blue deel robe under lamellar leather armour, a fur-trimmed round iron helmet with a short plume, a heavy fur cloak blowing in the wind, a thick leather falconry glove on his raised left forearm; a huge golden eagle with dark-brown and gold feathers perches on the glove, wings half open, looking south. Below, an endless sea of clouds glowing pink and gold, jagged mountain ridges fading into the distance toward the south, the rising sun at the edge of the frame. Strong rim light, wind-swept fur and feathers, sense of height and silence. NO Japanese samurai armour, NO Chinese armour, no flags or banners, no other soldiers, no weapons raised, no text, no watermark.
```

## Clip 1 · Đỉnh núi, đại bàng trên tay (anime)

File Muse: `mc1258-trailer-dai-bang-1.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-k1.png`

```
Vertical 9:16 video, 10 seconds, high-budget 2D hand-drawn anime feature film, cel-shaded characters, richly painted backgrounds, epic scale, dawn above a sea of clouds. The video starts exactly on image_1. Same style for the whole clip.

RHYTHM: stillness, then one huge release. If the style turns photographic, or the general's face is shown, it is wrong.
CAMERA RULE - VERY IMPORTANT: one slow arc from behind the general around to his side, then a fast follow of the eagle as it launches; no cut.

0-4s, starting on image_1: the camera arcs slowly from behind the general; wind tears at his fur cloak; the golden eagle on his gloved forearm ruffles its feathers and turns its head south; the general's face stays hidden by the helmet and the angle. Avoid: his face; other soldiers; flags.
4-7s, the general lifts his arm in one strong motion; the eagle spreads enormous wings, feathers catching the sunrise, and launches off the glove. Avoid: the eagle changing size or species.
7-10s, the camera whips around and follows behind the eagle as it soars out over the edge of the summit; the sea of clouds and the jagged southern ridges open up beneath it; the clip ends behind the eagle, wings wide, beginning to tilt downward. Avoid: any cut; the style changing.

Audio: no speech at all. Howling high-altitude wind, the flap of a fur cloak, one long piercing eagle cry at 4.5s, a deep Mongolian throat-singing drone and a horsehead fiddle building under it, a huge drum hit as the eagle launches.

Style: high-budget 2D hand-drawn anime feature film, clean cel shading on characters, painterly watercolor-and-gouache backgrounds, dramatic volumetric dawn light, rim light on fur and feathers, cinematic composition, smooth animation at film frame rate. The general: 13th-century Mongol, dark-blue deel robe, lamellar leather armour, fur-trimmed round iron helmet, fur cloak, leather falconry glove. NO photorealism in this clip, NO Japanese samurai armour, NO Chinese armour, no flags or banners, no other soldiers, no weapons raised, no blood, no text, no watermark.
```

## Clip 2 · Đại bàng lao xuống núi, vào biển mây (anime)

File Muse: `mc1258-trailer-dai-bang-2.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-1-cuoi.png`

```
Vertical 9:16 video, 10 seconds, high-budget 2D hand-drawn anime feature film, cel-shaded, richly painted backgrounds, epic scale, dawn. The video starts exactly on image_1 and continues the same flight. Same anime style for the whole clip.

RHYTHM: one long dive that keeps accelerating, ending swallowed by white cloud. If the style turns photographic, or the clip ends on anything but white cloud, it is wrong.
ENDING RULE - VERY IMPORTANT: from 8s the whole frame is filled with bright white cloud, nothing else visible.

0-3s, behind the eagle: it folds its wings and tips into a steep dive down the mountain face, jagged rock and wind-bent pines rushing past. Avoid: any cut; the eagle changing.
3-6s, the camera dives with it, alongside, its golden eye and hooked beak sharp in the foreground; far below, through gaps in the cloud sea, a glimpse of dark valleys running south. Avoid: soldiers; flags; any city.
6-10s, the eagle plunges straight into the glowing sea of clouds; the camera follows it in; at 8s the frame turns completely bright white cloud and stays white to the end. Avoid: the eagle reappearing; any colour other than white.

Audio: no speech at all. Rising roar of wind, feathers whistling, the throat-singing drone climbing, horsehead fiddle racing, drums accelerating, then a sudden muffled whoosh of cloud and near-silence from 8s.

Style: high-budget 2D hand-drawn anime feature film, clean cel shading, painterly backgrounds, dramatic dawn light, strong speed lines from motion only (no drawn effects), smooth animation. NO photorealism in this clip, no flags or banners, no soldiers, no blood, no text, no watermark.
```

## Clip 3 · Xuyên mây ra cảnh thật, đất Đại Việt (cảnh thật)

File Muse: `mc1258-trailer-dai-bang-3.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-2-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, northern Đại Việt, winter 1257, golden morning light with thin mist. The video starts exactly on image_1, which is pure white cloud. One continuous flight, no cut.

RHYTHM: the eagle bursts out of the cloud into a real world, then glides toward the capital. If the image is drawn, animated or cartoon-like after 1.5s, it is wrong.
STYLE RULE - VERY IMPORTANT: from the moment the cloud clears, everything is photorealistic live-action film: real feathers, real landscape, real light.

0-2s, starting on white cloud: the cloud thins and tears apart; a real golden eagle bursts out of it, wings spread, the camera right behind it. Avoid: any drawn or anime look.
2-6s, below the eagle spreads northern Đại Việt in the golden morning: misty limestone hills, terraced rice fields, a wide brown river winding south, small villages under bamboo groves with smoke from cooking fires. Avoid: soldiers; flags; any modern thing.
6-10s, the eagle glides along the river, descending; far ahead, on the river's bank in the mist, a great walled city appears with red-brown roofs and a tall slender brick tower; the clip ends flying toward the city. Avoid: reaching the city; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Mùa đông năm một nghìn hai trăm năm mươi bảy, có tin từ biên giới. Một đạo quân đi đâu thắng đó… đang nhìn về phía nam." His voice: a warm, slightly husky male voice around 30, medium-low pitch, natural Northern (Hà Nội) accent, quiet and serious, voice-over. Nobody else speaks. Under it: wind over wings, a distant eagle cry, the music turning from throat-singing into đàn bầu and strings, a slow wide swell.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth aerial follow, natural highlight roll-off, warm golden winter morning with thin mist, slightly desaturated palette of indigo, mud-brown and misty blue-green. NO anime, NO cartoon, NO painterly look, NO Chinese Song, Ming or Qing architecture, NO Japanese pagodas, no flags or banners, no soldiers, no children, no text, no watermark.
```

## Clip 4 · Đại bàng lượn trên Thăng Long, Anh Tư ngẩng nhìn (cảnh thật, kết)

File Muse: `mc1258-trailer-dai-bang-4.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-3-cuoi.png` · Đính kèm: `anh_tu_ref.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, Thăng Long, capital of Đại Việt under the Trần dynasty, winter 1257, golden morning light with thin mist. The video starts exactly on image_1 and continues the same flight. One continuous flight turning into a grand crane-up, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, small topknot under a faded brown headband, thin mustache, blackened teeth, dark-brown cotton tunic with a brown sash, barefoot, spear in hand, rattan shield on his back.

RHYTHM: the eagle circles over a living city that does not know; one guard looks up. If the city shows any fire, soldiers fighting or panic, it is wrong.
ENDING RULE - VERY IMPORTANT: the clip ends high above the whole city, the eagle a dark shape circling in the foreground, Anh Tư a tiny figure on the city gate looking up.

0-4s, the eagle sweeps low over the city: red-brown curved tile roofs with upturned eaves, a crowded morning market, boats on a canal, a tall slender twelve-storey brick tower; nobody looks up. Avoid: people pointing; panic.
4-7s, the eagle begins to circle; its shadow slides across the roofs and over a city gate in a tall earthen rampart, where Anh Tư stands guard; he slowly lifts his head to follow the bird, seen from behind. Avoid: his face toward the camera.
7-10s, the camera rises straight up and back past the circling eagle: the whole of Thăng Long spreads out in the golden mist, the Red River with many sails, rice fields to the horizon, the walled royal citadel far in the centre; on the gate, Anh Tư is a tiny figure looking up; the eagle circles a third time in the foreground. Avoid: the royal citadel close up; flags; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Kinh thành vẫn đông vui, chưa ai biết gì. Còn em đứng gác cổng… thấy con chim ấy lượn ba vòng." The same warm, slightly husky Northern voice, low and uneasy, voice-over. Nobody else speaks. Under it: the hum of the city far below, one eagle cry at 6s, the music swelling to its grandest wide orchestral peak with đàn bầu and deep drums, and the throat-singing drone returning faintly underneath, holding one long note to the end.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth aerial flight turning into a grand crane-up, natural highlight roll-off, warm golden winter morning with thin mist, slightly desaturated palette of terracotta red-brown, indigo and misty blue-green. Đại Việt townspeople: buns and cloth turbans, brown and indigo cotton, bare feet, conical hats. Đại Việt Lý–Trần architecture: red-brown curved tile roofs with upturned eave tips, terracotta dragon and lotus ridge ornaments, ironwood pillars on stone lotus bases, earthen ramparts. NO anime, NO cartoon, NO Forbidden-City roofs, NO Chinese Song, Ming or Qing architecture or costumes, NO Japanese pagodas, NO Korean hanbok, no flags or banners, no children, no text, no watermark.
```

## Bản B cho clip 2 (thử: chuyển phong cách ngay trong clip)

File Muse: `mc1258-trailer-dai-bang-2b.mp4` · Ảnh khung đầu: `mc1258-trailer-dai-bang-1-cuoi.png`

Nếu dùng bản B: đổi tên thành `mc1258-trailer-dai-bang-2.mp4`, rồi tạo lại clip 3 và 4. Khi đó clip 3 không bắt đầu từ mây trắng nữa: bỏ câu "image_1, which is pure white cloud" và đoạn 0–2s, thay bằng "the eagle continues gliding south".

```
Vertical 9:16 video, 10 seconds. The video starts exactly on image_1 and continues the same flight. One continuous dive, no cut.

STYLE TRANSITION RULE - VERY IMPORTANT: from 0s to 4s the image is high-budget 2D hand-drawn anime with cel shading and painted backgrounds; from 4s to 7s, as the eagle dives through a thin layer of cloud, the drawn lines and flat colours gradually dissolve into real photographic texture: real feathers, real rock, real light; from 7s to 10s everything is fully photorealistic live-action film. The eagle keeps the same shape, colours and size the whole time.

0-4s, anime: the eagle folds its wings and dives down the mountain face, jagged rock rushing past. 
4-7s, the eagle passes through a thin veil of glowing cloud; the world turns real around it. 
7-10s, photorealistic: the eagle levels out above misty limestone hills, rice terraces and a wide brown river winding south. Avoid: soldiers; flags; any city yet.

Audio: no speech at all. Wind roaring, feathers whistling, throat-singing drone turning into đàn bầu and strings exactly as the image turns real.

Style: begins as high-budget 2D hand-drawn anime feature film and ends as live-action film shot on Arri Alexa 35, anamorphic 35mm, fine film grain, golden winter morning, slightly desaturated indigo, mud-brown and misty blue-green. No flags or banners, no soldiers, no blood, no text, no watermark.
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
  - Clip 1–2 có thể bị Muse vẽ áo giáp kiểu samurai Nhật. Nếu bị thì tạo lại.
  - Clip 3–4 có thể bị vẽ mái kiểu Tử Cấm Thành. Nếu bị thì tạo lại.

## Đăng

**Tiêu đề:** `Đại bàng từ phương bắc | Trailer Mông Cổ 1258`

**Mô tả:**
```
Mùa đông năm 1257, trên núi phía bắc có một con đại bàng cất cánh 🦅 Kinh thành Thăng Long vẫn đông vui, chưa ai biết gì… Mông Cổ 1258, loạt mới của Anh Tư, bắt đầu 19h ngày 22/1.
#povlichsu #POV #lichsuvietnam #mongco1258 #thanglong #nhatran #anhtu #trailer
```

**Bình luận ghim:** `22/1 · 19h: Mông Cổ 1258 tập 1. Con đại bàng ấy báo tin gì? 🦅`

Khi đăng: bật nhãn nội dung AI (TikTok "Nội dung do AI tạo", YouTube "Thông tin về AI", Facebook nhãn AI). Tiêu đề Shorts: `Đại bàng từ phương bắc · Mông Cổ 1258 #Shorts`.
