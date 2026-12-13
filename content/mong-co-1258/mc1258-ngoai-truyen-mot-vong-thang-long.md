# Mông Cổ 1258 · Ngoại truyện lớn: Một vòng Thăng Long (toàn cảnh, máy bay xuyên phố)

**6 clip × 10 giây, khoảng 60 giây** · dọc 9:16.
- YouTube và TikTok đăng bản đủ. Facebook đăng bản 40 giây (clip 1, 3, 4, 6).

**Ý tưởng:** một **cú máy bay liền mạch** (kiểu flycam FPV) cất lên từ sau vai Anh Tư ở cổng thành, rồi lượn qua cả Thăng Long mùa xuân năm 1257:
- sà xuống phố phường, lướt dọc sông Tô Lịch, chui dưới cầu gỗ;
- xoắn lên quanh tháp Báo Thiên;
- bay qua cổng Văn Miếu, qua chùa Một Cột;
- vút lên cao thấy toàn kinh thành, rồi quay về đúng cổng thành chỗ Anh Tư đứng gác.

**Xương sống nghịch lý:** kinh thành đẹp nhất, đông nhất… chỉ ít lâu sau đã phải **bỏ trống**.
- Đây là tiền truyện của c6 "Thăng Long bỏ trống". Xem tập này rồi xem c6 thì cảnh phố trống mới đau.

**Đăng:** đề xuất **12/1/2027**, mở màn trước 3 video quảng bá (15, 18, 21/1). Hoặc đăng lại 27/1 ngay trước c6. Anh chọn.

**Kỹ thuật** (theo `AP-DUNG-KY-THUAT-QUAY.md` và luật nối clip MV190 trong `../nghien-cuu/ap-dung-kho-205-prompt-muse.md`):
- 6 clip **nối khung cuối** thành một cú bay liền. Chỗ nối dùng chuyển mờ 0,4 giây.
- **Mỗi clip một khu:**
  1. cổng thành;
  2. phố phường;
  3. sông Tô Lịch;
  4. tháp Báo Thiên;
  5. Văn Miếu;
  6. chùa Một Cột và toàn cảnh.
- **Cuối mỗi clip, máy đã nhìn thấy cái mốc của clip sau ở phía trước.** Clip sau bắt đầu đúng từ khung đó, nên Muse không phải tự "dịch chuyển" sang nơi mới.
- Tốc độ bay đều, độ cao đổi êm. Không lia ngang đột ngột, không zoom.
- **Tạo lại clip N thì phải tạo lại mọi clip sau nó.**
- Cả chuyến bay là **một buổi sáng vàng**, ánh sáng không đổi giữa các clip.

**Người thật:** không có. Hoàng thành chỉ thấy từ xa. Không cờ, không trẻ em. Học trò Văn Miếu là người lớn.

**Nhãn:** "AI tái hiện · lời thoại hư cấu".

**Dựng:** `python3 ../tools/tiktok.py mc1258-ngoai-truyen-mot-vong-thang-long.plan.txt mc1258-nt-mot-vong-thang-long.mp4`

## Lời (chỉ Anh Tư nói, giọng Bắc, xưng "em", lồng tiếng suốt chuyến bay)

| Clip | Khu | Lời | Số chữ |
|---|---|---|---|
| 1 | Cổng thành | Mùa xuân năm 1257, Thăng Long còn đông vui thế này. Em đi gác cổng, mà mắt… cứ nhìn ra phố. | 21 |
| 2 | Phố phường | Mỗi phường một nghề. Phường rèn, phường dệt, phường làm nón. Đi hết một vòng… là đủ đồ cưới vợ. | 21 |
| 3 | Sông Tô Lịch | Sông Tô Lịch chảy giữa phố. Thuyền buôn đậu kín hai bờ, chợ họp ngay… trên mạn thuyền. | 18 |
| 4 | Tháp Báo Thiên | Tháp Báo Thiên cao mười hai tầng. Đứng ở đâu trong kinh, ngẩng lên cũng thấy. Lạc đường thì… cứ nhìn tháp. | 22 |
| 5 | Văn Miếu | Qua Văn Miếu, nghe tiếng học trò đọc sách. Em không biết chữ… nhưng nghe đọc cũng thấy mình sang. | 21 |
| 6 | Chùa Một Cột, toàn cảnh | Thăng Long đẹp thế đấy. Ít lâu sau, cả kinh thành phải bỏ trống… mà em vẫn nhớ từng con đường. | 21 |

Lời nói từ giây 0.4 đến 9.2, tốc độ 2,0–2,5 chữ/giây.

**Hook:** `Thăng Long / trước ngày / bỏ trống`

**Câu cuối màn hình:** `22/1 · Mông Cổ 1258 / bắt đầu →`

## Ảnh khung đầu clip 1: lưu thành `mc1258-nt-tl-canh.png` (kèm `anh_tu_ref.png`)

```
Vertical 9:16, photorealistic cinematic historical film still, Thăng Long, capital of Đại Việt, spring 1257, golden morning light with thin mist. Over-the-shoulder view from just behind Anh Tư (the same man as the attached reference photo: a lean Vietnamese man around 30, small topknot under a faded brown headband, thin mustache, blackened teeth, thin scar near his eyebrow, dark-brown cotton tunic with a brown sash, barefoot, holding a spear upright, a rattan shield on his back) standing guard on top of a city gate of brick and wood with a curved tiled roof; beyond his shoulder the capital spreads out below: a wide street full of people, rows of one-storey wooden houses with red-brown curved tile roofs and upturned eave tips, a canal with boats, and in the distance a tall many-storeyed brick stupa tower above the roofs. Đại Việt architecture of the Lý–Trần period: red-brown terracotta roof tiles, terracotta dragon and lotus ornaments on the ridges, ironwood pillars on carved stone lotus bases, brick and earthen walls. Shot on Arri Alexa 35, 35mm lens, fine film grain, slightly desaturated warm palette. NO Forbidden-City roofs, NO Chinese Song, Ming or Qing architecture or costumes, NO Japanese pagodas, no flags or banners, no children, no text, no watermark.
```

## Clip 1 · Cất cánh từ cổng thành

File Muse: `mc1258-nt-tl-1.mp4` · Ảnh khung đầu: `mc1258-nt-tl-canh.png` · Đính kèm: `anh_tu_ref.png` · **Chữ hậu kỳ:** "Thăng Long · mùa xuân 1257" 0.6–3.6s

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, Thăng Long, capital of Đại Việt, spring 1257, golden morning light with thin mist. The video starts exactly on image_1. One continuous FPV drone flight, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, small topknot under a faded brown headband, thin mustache, blackened teeth, dark-brown cotton tunic, barefoot, spear and rattan shield.

RHYTHM: one smooth take-off from a guard's shoulder into a whole living capital. If the camera cuts, jumps to another place or spins, it is wrong.
FLIGHT RULE - VERY IMPORTANT: one continuous forward flight at a steady speed, smooth banking only, no sudden turns, no zoom.

0-3s, over-the-shoulder, starting on image_1: Anh Tư stands guard on the gate, leaning slightly on his spear, looking out at the city; the camera lifts gently off from just behind his shoulder. Avoid: his face toward the camera; him moving away.
3-7s, the FPV drone glides forward over the gate roof and dips down toward the wide main street, the morning crowd below growing larger: shoulder poles, conical hats, ox carts, people bowing to each other. Avoid: flying into people; fast spinning.
7-10s, the drone flies low along the street at roof height, between rows of red-brown curved tile roofs; ahead, the street opens into a lane of craft workshops with smoke from forges and dyed cloth hanging to dry; the clip ends looking straight down that lane. Avoid: arriving in the lane; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Mùa xuân năm một nghìn hai trăm năm mươi bảy, Thăng Long còn đông vui thế này. Em đi gác cổng, mà mắt… cứ nhìn ra phố." His voice: a warm, slightly husky male voice around 30, medium-low pitch, natural Northern (Hà Nội) accent, warm and proud, voice-over. Nobody else speaks. Under it: rushing air, the city waking (voices, carts, a temple bell), a soaring theme of đàn bầu, bamboo flute and strings rising under the voice.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight with gentle banking, natural highlight roll-off, warm golden morning, slightly desaturated palette of terracotta red-brown, rice green and misty blue. Đại Việt townspeople: buns and cloth turbans, black peaked headscarves, brown, indigo and undyed cotton, bare feet, conical hats. Đại Việt Lý–Trần architecture: red-brown curved tile roofs with upturned eave tips, terracotta dragon and lotus ridge ornaments, ironwood pillars on stone lotus bases. No glossy CGI, no game render, no heavy HDR, NO Forbidden-City roofs, NO Chinese Song, Ming or Qing architecture or costumes, NO Japanese pagodas, no flags or banners, no children, no text, no watermark.
```

## Clip 2 · Phố phường

File Muse: `mc1258-nt-tl-2.mp4` · Ảnh khung đầu: `mc1258-nt-tl-1-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, the craft wards of Thăng Long, spring 1257, the same golden morning light with thin mist. The video starts exactly on image_1 and continues the same flight. One continuous FPV drone flight, no cut.

RHYTHM: one lane, one flight through work and life. If the scene jumps to another place, it is wrong.
FLIGHT RULE - VERY IMPORTANT: the drone keeps the same steady forward speed and height as before, a little above head height, smooth banking only.

0-3s, the drone glides into the lane of workshops: on the left a blacksmith's forge with sparks and a bellows, on the right a dyer's yard where long strips of indigo and brown cloth hang to dry and sway as the drone passes between them. Avoid: touching people; sparks becoming fire.
3-7s, the drone continues past a row of open-fronted shops: women weaving on wooden looms, a man stacking fresh conical hats into tall towers, buyers bargaining, a dog trotting across. Avoid: anyone looking at the lens; children.
7-10s, the lane ends at a stone bank; the drone sweeps out over it, and ahead a calm canal opens up, lined on both banks with moored wooden boats and a humped wooden bridge in the distance; the clip ends looking along the canal. Avoid: reaching the bridge; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Mỗi phường một nghề. Phường rèn, phường dệt, phường làm nón. Đi hết một vòng… là đủ đồ cưới vợ." The same warm, slightly husky Northern voice, playful, voice-over. Nobody else speaks. Under it: hammer on anvil, looms clacking, cloth flapping, bargaining voices, the soaring theme continuing.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight, natural highlight roll-off, warm golden morning, slightly desaturated palette of indigo, terracotta red-brown and misty blue. Đại Việt townspeople: buns and cloth turbans, black peaked headscarves, brown and indigo cotton, bare feet, conical hats. Đại Việt Lý–Trần architecture: one-storey wooden houses, red-brown curved tile roofs, brick and earthen walls. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing architecture or costumes, no flags or banners, no children, no text, no watermark.
```

## Clip 3 · Dọc sông Tô Lịch, chui dưới cầu

File Muse: `mc1258-nt-tl-3.mp4` · Ảnh khung đầu: `mc1258-nt-tl-2-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, the Tô Lịch river flowing through Thăng Long, spring 1257, the same golden morning light with thin mist on the water. The video starts exactly on image_1 and continues the same flight. One continuous FPV drone flight, no cut.

RHYTHM: skimming the water through a floating market, then rising toward the tower. If the scene jumps to another place, it is wrong.
FLIGHT RULE - VERY IMPORTANT: the same steady speed; the drone flies low, about a metre above the water, then climbs smoothly at the end.

0-3.5s, the drone skims low along the canal between two rows of moored wooden boats piled with rice, fruit, pottery and fish; traders hand goods from boat to boat; the water ripples under the drone. Avoid: boats crashing; people falling into the water.
3.5-7s, the drone flies straight under the humped wooden bridge, the dark underside rushing overhead for a moment, people walking across above, then out into the light again. Avoid: hitting the bridge; any cut.
7-10s, beyond the bridge the drone climbs smoothly; ahead, above the roofs, rises a tall slender many-storeyed brick stupa tower with tiered eaves and a pointed top, glowing in the sun; the clip ends flying toward it. Avoid: reaching the tower; the tower looking Chinese or Japanese.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Sông Tô Lịch chảy giữa phố. Thuyền buôn đậu kín hai bờ, chợ họp ngay… trên mạn thuyền." The same warm, slightly husky Northern voice, voice-over. Nobody else speaks. Under it: water lapping, boats knocking, traders calling, the echo under the bridge, the theme lifting.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight, natural highlight roll-off, warm golden morning reflected on water, slightly desaturated palette of river brown, terracotta and misty blue. Đại Việt townspeople: buns and cloth turbans, black peaked headscarves, brown and indigo cotton, conical hats. No glossy CGI, no heavy HDR, no modern boats, NO Chinese Song, Ming or Qing architecture or costumes, NO Japanese pagodas, no flags or banners, no children, no text, no watermark.
```

## Clip 4 · Xoắn lên quanh tháp Báo Thiên

File Muse: `mc1258-nt-tl-4.mp4` · Ảnh khung đầu: `mc1258-nt-tl-3-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, Báo Thiên tower in Thăng Long, spring 1257, the same golden morning light. The video starts exactly on image_1 and continues the same flight. One continuous FPV drone flight, no cut.

The tower: a tall slender brick stupa tower of twelve storeys, square in plan, each storey with a small tiled eave and terracotta ornaments, a pointed bronze finial on top, standing in a temple courtyard with a large lake beside it.

RHYTHM: one slow spiral climbing the tallest thing in the city. If the tower changes shape or the number of storeys jumps, it is wrong.
FLIGHT RULE - VERY IMPORTANT: one smooth upward spiral around the tower at a steady distance, no sudden moves.

0-3.5s, the drone arrives at the base of the tower and begins to spiral upward around it, close to the brick walls; monks in brown robes sweep the courtyard below; bronze bells hang at the corners of the eaves. Avoid: flying through the tower; monks looking at the lens.
3.5-7s, the spiral continues higher, storey after storey sliding past, a bell swinging and ringing as the drone passes; the city grows wide below. Avoid: the tower becoming a Chinese or Japanese pagoda; extra storeys appearing.
7-10s, the drone clears the top finial and tilts forward; below and ahead lies a large calm lake, and beyond it a walled compound of temple halls with a row of gates; the clip ends gliding down toward those gates. Avoid: reaching the gates; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Tháp Báo Thiên cao mười hai tầng. Đứng ở đâu trong kinh, ngẩng lên cũng thấy. Lạc đường thì… cứ nhìn tháp." The same warm, slightly husky Northern voice, voice-over, a small laugh at the end. Nobody else speaks. Under it: wind around the tower, bronze bells ringing, birds circling, the theme rising with drums.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight, natural highlight roll-off, warm golden morning, slightly desaturated palette of brick red, terracotta and misty blue. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing pagodas, NO Japanese pagodas, NO Forbidden-City roofs, no flags or banners, no children, no text, no watermark.
```

## Clip 5 · Qua cổng Văn Miếu

File Muse: `mc1258-nt-tl-5.mp4` · Ảnh khung đầu: `mc1258-nt-tl-4-cuoi.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, the Temple of Literature (Văn Miếu) in Thăng Long, spring 1257, the same golden morning light with soft mist. The video starts exactly on image_1 and continues the same flight. One continuous FPV drone flight, no cut.

RHYTHM: flying through a line of gates into a quiet world of learning. If the scene jumps to another place, it is wrong.
FLIGHT RULE - VERY IMPORTANT: the drone flies straight through the centre of each gate opening at the same steady speed, smooth and calm.

0-3.5s, the drone glides down and flies straight through the open centre door of the first wooden gate with its tiled roof, into a long courtyard of old trees and a square pond. Avoid: hitting the gate; any cut.
3.5-7s, the drone passes low over the courtyard: under a long tiled roof gallery, adult scholars in plain dark robes and cloth caps sit in rows on mats reading aloud from scrolls, an old teacher walking slowly among them. Avoid: children; anyone looking at the lens.
7-10s, the drone flies through a second gate and out the far side, rising over the wall; ahead lies a lotus pond with a small wooden pagoda standing on a single stone pillar in the middle of the water; the clip ends flying toward it. Avoid: reaching the pagoda; any cut.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Qua Văn Miếu, nghe tiếng học trò đọc sách. Em không biết chữ… nhưng nghe đọc cũng thấy mình sang." The same warm, slightly husky Northern voice, gentle humor, voice-over. Nobody else speaks. Under it: many voices reading aloud in a soft murmur, leaves rustling, a wooden gate creaking, the theme turning calm.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight, natural highlight roll-off, soft golden morning, slightly desaturated palette of old wood, terracotta and green. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing costumes or architecture, NO Forbidden-City roofs, no flags or banners, no children, no text, no watermark.
```

## Clip 6 · Chùa Một Cột, vút lên toàn cảnh, về lại cổng thành (kết)

File Muse: `mc1258-nt-tl-6.mp4` · Ảnh khung đầu: `mc1258-nt-tl-5-cuoi.png` · Đính kèm: `anh_tu_ref.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical film, Thăng Long, spring 1257, the same golden morning light with thin mist. The video starts exactly on image_1 and continues the same flight. One continuous FPV drone flight turning into a grand crane-up, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, small topknot under a faded brown headband, dark-brown cotton tunic, spear and rattan shield, standing guard on the city gate.

RHYTHM: the last circle, then the whole capital at once, ending on one tiny guard. If the camera cuts, or the city shows any fire or soldiers fighting, it is wrong.
ENDING RULE - VERY IMPORTANT: the flight ends very high, the whole city below, and Anh Tư a tiny figure on the gate where the flight began.

0-3.5s, the drone circles once, slowly, around the small wooden pagoda standing on a single stone pillar in the lotus pond, pink lotus flowers and wide leaves below, a woman lighting incense on the little bridge. Avoid: the pagoda changing shape; any cut.
3.5-10s, the drone breaks away and soars straight up and back, higher and higher: the whole of Thăng Long spreads out in the golden morning: the lotus pond and the Temple of Literature, the twelve-storey tower, the canal with its boats, the craft lanes with their smoke, the walled royal citadel far in the centre, the wide Red River with many sails, rice fields to the horizon; the drone finishes over the city gate where the flight began, and on top of it Anh Tư stands guard, a tiny figure, looking out over it all. Avoid: the royal citadel close up; any fire; any modern building.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Thăng Long đẹp thế đấy. Ít lâu sau, cả kinh thành phải bỏ trống… mà em vẫn nhớ từng con đường." The same warm, slightly husky Northern voice, quiet and wistful, voice-over. Nobody else speaks. Under it: wind, a distant temple bell, the hum of the whole city far below, the theme swelling into its grandest wide orchestral peak with đàn bầu and drums, then holding one long note to the end.

Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, perfectly smooth FPV drone flight turning into a grand aerial rise, natural highlight roll-off, warm golden morning with thin mist, slightly desaturated palette of terracotta red-brown, rice green and misty blue. Đại Việt Lý–Trần architecture: red-brown curved tile roofs with upturned eave tips, terracotta ornaments, brick and earthen city walls. No glossy CGI, no heavy HDR, NO Forbidden-City roofs, NO Chinese Song, Ming or Qing architecture, NO Japanese pagodas, no flags or banners, no children, no text, no watermark.
```

## Bản 40 giây cho Facebook

Lấy clip 1, 3, 4, 6: cất cánh từ cổng → sông Tô Lịch, chui dưới cầu → xoắn quanh tháp → vút lên toàn cảnh.
- Các chỗ nối bị bỏ clip dùng chuyển mờ 0,4 giây.
- File plan: `mc1258-ngoai-truyen-mot-vong-thang-long-40s.plan.txt`.

## Lịch sử

- **Sử chép (A):**
  - Năm 1230 nhà Trần chia kinh thành làm 61 phường (*Đại Việt sử ký toàn thư*).
  - Tháp Báo Thiên (Đại Thắng Tư Thiên) dựng năm 1057 thời Lý, 12 tầng.
  - Văn Miếu dựng năm 1070.
  - Chùa Một Cột (Diên Hựu) dựng năm 1049.
  - Sông Tô Lịch chảy qua kinh thành.
- **Mức B:**
  - Tên và vị trí các phường nghề rèn, dệt, làm nón.
  - Chợ họp trên thuyền.
  - Hình dáng chính xác của các công trình năm 1257: tranh dựng lại, không phải bản vẽ khảo cổ.
- **Hư cấu:** lộ trình bay, lời Anh Tư.
- **Lưu ý khi xem bản tạo:**
  - Muse hay vẽ nhầm sang kiến trúc Trung Quốc (MV149). Clip nào ra mái cong kiểu Tử Cấm Thành hoặc chùa tháp Nhật thì tạo lại.
  - Nhớ luật: **tạo lại clip N thì tạo lại cả các clip sau nó.**

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Thăng Long / trước ngày / bỏ trống
```

Hook dự phòng:
```
Bay một vòng / Thăng Long / năm 1257
```

**Tiêu đề:**
```
Một vòng Thăng Long năm 1257 | Mông Cổ 1258 ngoại truyện
```

**Mô tả và hashtag:**
```
Bay một vòng Thăng Long mùa xuân năm 1257 cùng Anh Tư 🏯 Phố phường mỗi phường một nghề, sông Tô Lịch thuyền buôn đậu kín hai bờ, tháp Báo Thiên mười hai tầng, tiếng đọc sách ở Văn Miếu, chùa Một Cột giữa hồ sen… Ít lâu sau, cả kinh thành phải bỏ trống. Bạn muốn dừng lại ở con đường nào? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #thanglong #anhtu #hanoixua
```

**Bình luận ghim:** `22/1: Mông Cổ 1258 bắt đầu. Vì sao kinh thành đẹp thế này lại phải bỏ trống? 🏯`

Khi đăng: bật nhãn "Nội dung do AI tạo".

**YouTube Shorts:** tiêu đề `Một vòng Thăng Long năm 1257 #Shorts`; dùng mô tả TikTok, bỏ `#fyp #xuhuong`; bật "Thông tin về AI".

**Facebook:** đăng bản 40 giây; dùng mô tả TikTok, đổi hashtag thành `#MongCo1258 #ThangLong #LichSuVietNam`; bật nhãn nội dung AI.
