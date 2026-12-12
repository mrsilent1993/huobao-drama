# Mông Cổ 1258, tập nhỏ 6: Dân rời kinh thành

**Đăng 12h trưa ngày 27/1/2027 · 4 clip × 10 giây, khoảng 40 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube, Facebook.
- Đi và nói, khung hài 4 nhịp.
- Chỉ Anh Tư nói, nói thẳng với người xem.

**Kỹ thuật riêng của tập: một hơi máy liền.**
- 4 clip nối khung cuối thành một cú máy liền.
- Máy lùi đều trước mặt Anh Tư (Steadicam), **giữ nguyên khoảng cách**, không lia, không zoom.
- Anh Tư cõng cái chạn bát của bà cụ, đi xuyên dòng người rời kinh.
- Đối với tập lớn c6 lúc 19h (máy đứng yên, thành trống): trưa thì người đi, tối thì thành trống.

**Luật nối clip** (theo MV190 trong `../nghien-cuu/ap-dung-kho-205-prompt-muse.md`):
- **Mỗi clip đúng một bối cảnh:** sân nhà bà cụ → ngõ → phố chính → bến sông.
- Cuối mỗi clip, Anh Tư đi **tới ngưỡng** của bối cảnh sau: cổng sân nhìn ra ngõ, đầu ngõ nhìn ra phố, cuối phố nhìn xuống bến. Clip sau bắt đầu ngay ở đó.
- **Tạo lại clip N thì phải tạo lại mọi clip sau nó**, từ khung cuối mới.
- Chỗ nối dùng chuyển mờ 0,4 giây.
- Mọi clip vẫn đính kèm `anh_tu_ref.png` để giữ mặt.

**Làm liên tục:**
- Clip 1 dùng ảnh khung đầu bên dưới.
- Clip 2, 3, 4 lấy khung cuối clip trước: `python3 ../tools/khung_cuoi.py mc1258-n6-dan-roi-kinh-thanh-1.mp4 mc1258-n6-dan-roi-kinh-thanh-2.mp4 mc1258-n6-dan-roi-kinh-thanh-3.mp4`
- `useapi_muse.py` tự làm bước này.

**Gài cho c10:** bà cụ dặn "ra Tết bà về lấy". Ở c10, bà cụ quay về và trả Anh Tư cái nồi bà nhặt được ở bãi sông.

## Xem nhanh: lời (khung hài 4 nhịp)

| Clip | Nhịp | Bối cảnh | Câu của Anh Tư | Gag hình | Số chữ |
|---|---|---|---|---|---|
| 1 | Gieo | Sân nhà bà cụ | Lệnh dời cả kinh thành. Em được giao khuân đồ giúp dân. Bà cụ mang nồi, em mang… cả cái chạn. | Bà cụ xách cái nồi nhỏ, chỉ cái chạn gỗ to bằng người; Anh Tư cõng lên, đầu gối chùng xuống | 21 |
| 2 | Đẩy | Ngõ hẹp | Ngõ thì hẹp, chạn thì to. Em đi ngang như con cua. Cả phố đi xuôi, mình em… đi ngang. | Chạn kẹt giữa hai mái hiên, Anh Tư xoay ngang lách qua; người đi đường lách theo | 20 |
| 3 | Lật | Phố chính | Em tưởng bà đi chậm. Ra đến phố, bà bỏ em một quãng xa, còn quay lại giục: nhanh lên cháu! | Bà cụ nhai trầu đi băng băng phía trước, quay lại vẫy giục | 21 |
| 4 | Chốt | Bến sông | Chạn lên thuyền, thuyền lún một gang. Bà dặn: giữ cẩn thận nhé, ra Tết bà về lấy. | Đặt chạn xuống, mạn thuyền lún sát mặt nước; cẩu lên lộ cả bến và dòng thuyền rời kinh | 18 |

Lời nói từ giây 0.4 đến 9.2, tốc độ 2,0–2,4 chữ/giây.

**Hook:** `Dời cả / kinh thành / em cõng cái chạn`
**Câu cuối trên màn hình:** `Tối nay 19h / Thăng Long bỏ trống →`

**Bà cụ** (chỉ tả bằng lời, không cần ảnh mẫu): người Việt khoảng 70 tuổi, nhỏ người, lưng hơi còng mà đi rất nhanh, răng đen, nhai trầu, khăn mỏ quạ đen, áo nâu, quần đen, chân đất, xách một cái nồi đồng nhỏ. Bà chỉ ra hiệu, **không nói thành lời trên hình**.

## Ảnh khung đầu clip 1: lưu thành `mc1258-n6-canh.png` (kèm `anh_tu_ref.png`)

```
Vertical 9:16, photorealistic cinematic historical film still, Thăng Long, capital of Đại Việt, winter 1257–1258, the small earthen courtyard of an old woman's house in a back lane, soft misty morning light. A one-storey wooden house with a tiled roof and a bamboo porch; on the porch stands a tall dark wooden kitchen cupboard (chạn bát) with slatted doors, as tall as a man, full of bowls. Anh Tư (the same man as the attached reference photo: a lean Vietnamese man around 30, small topknot above a faded brown cloth headband, thin mustache, blackened teeth, thin scar near his eyebrow, dark-brown cotton tunic with a brown sash, loose black trousers, barefoot) stands in the yard facing the camera with rope straps over his shoulders. Beside him a tiny old Vietnamese woman around 70 (black peaked headscarf, brown blouse, black trousers, barefoot, blackened teeth, chewing betel) holds a small bronze pot and points at the cupboard. Through the open courtyard gate behind them, people with shoulder poles stream past in the lane. Shot on Arri Alexa 35, 35mm lens, fine film grain, slightly desaturated earthy palette. NO Chinese Song, Ming or Qing costumes, NO Japanese or Korean clothes, no flags, no children, no text, no watermark.
```

## Clip 1 · Gieo: cả cái chạn

File Muse: `mc1258-n6-dan-roi-kinh-thanh-1.mp4` · Ảnh khung đầu: `mc1258-n6-canh.png` · Đính kèm: `anh_tu_ref.png` · **Chữ hậu kỳ:** "Thăng Long · tháng Chạp 1257" 0.6–3.6s

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic AI historical film, Thăng Long, winter 1257–1258, the small earthen courtyard of an old woman's house, soft misty morning light. The video starts exactly on image_1. One continuous shot, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, small topknot under a faded brown headband, thin mustache, blackened teeth, thin scar near his eyebrow, dark-brown cotton tunic, barefoot. The old woman: tiny, around 70, black peaked headscarf, brown blouse, blackened teeth, chewing betel, holding a small bronze pot; she never speaks.

RHYTHM: one location only, the courtyard; the clip ends at the open gate. If the scene jumps to another place, it is wrong.
CAMERA RULE - VERY IMPORTANT: Steadicam at a constant distance in front of Anh Tư, eye level, no pan, no zoom, no cut.

0-3s, medium shot, Steadicam: Anh Tư talks to the camera; the old woman lifts her small pot proudly, then points firmly at the tall wooden cupboard on the porch. Avoid: her talking; the camera moving around.
3-7s, the same shot: he crouches, takes the cupboard on his back with rope straps, stands up; his knees bend under the weight, bowls clink inside; his face stays dry and flat. Avoid: the cupboard breaking; grinning.
7-10s, the Steadicam glides backward as he walks, bent under the cupboard, toward the open courtyard gate; behind him the old woman trots along with her pot; the clip ends with Anh Tư standing in the gateway, the narrow lane full of people visible behind the camera's shoulder. Avoid: leaving the courtyard; the camera turning.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Lệnh dời cả kinh thành. Em được giao khuân đồ giúp dân. Bà cụ mang nồi, em mang… cả cái chạn." His voice: a warm, slightly husky male voice around 30, medium-low pitch, natural Northern (Hà Nội) accent, relaxed, gentle dry humor, never shouting. Everyone else keeps their mouth closed. Under it: bowls clinking, his strained breath, footsteps and voices from the lane, a light playful bamboo-flute tune.

Style: shot on Arri Alexa 35 with a 35mm lens, fine 35mm film grain, slight natural Steadicam float, real skin texture with sweat, natural fabric wrinkles, slightly desaturated earthy palette of indigo, mud brown and misty blue-green. Natural small reactions, no grinning, no winking. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing costumes, NO Japanese or Korean clothes, no flags, no blood, no children, no text, no watermark.
```

## Clip 2 · Đẩy: đi ngang như cua

File Muse: `mc1258-n6-dan-roi-kinh-thanh-2.mp4` · Ảnh khung đầu: `mc1258-n6-dan-roi-kinh-thanh-1-cuoi.png` · Đính kèm: `anh_tu_ref.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic AI historical film, Thăng Long, winter 1257–1258, a narrow back lane between earthen walls and low tiled eaves, soft misty morning light. The video starts exactly on image_1 and continues the same moment. One continuous shot, no cut.

Anh Tư is the same man as image_2, carrying the tall wooden kitchen cupboard on his back with rope straps. The tiny old woman with the black peaked headscarf and the small bronze pot walks behind him; she never speaks.

RHYTHM: one location only, the narrow lane; the clip ends where the lane opens onto the main street. If the scene jumps to another place, it is wrong.
CAMERA RULE - VERY IMPORTANT: Steadicam at a constant distance in front of Anh Tư, eye level, gliding backward, no pan, no zoom, no cut.

0-3s, medium shot, Steadicam gliding backward: in the crowded lane everyone with shoulder poles and baskets walks the same way; Anh Tư comes through the gate and the cupboard's top corners catch between two low eaves; it sticks. Avoid: the cupboard breaking the roof; anyone falling.
3-7s, the same shot: he turns his whole body sideways and shuffles sideways like a crab to squeeze through, talking to the camera; the people behind him, in a patient line, also turn sideways and shuffle after him. Avoid: anger; pushing.
7-10s, the same shot: still shuffling sideways, he reaches the end of the lane, where it opens onto a wider main street full of people walking toward the river; the clip ends at that opening. Avoid: entering the main street; the camera turning.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Ngõ thì hẹp, chạn thì to. Em đi ngang như con cua. Cả phố đi xuôi, mình em… đi ngang." The same warm, slightly husky Northern voice, dry humor. Everyone else keeps their mouth closed. Under it: wood scraping on tiles, bowls clinking, shuffling feet, murmuring crowd, the playful flute.

Style: shot on Arri Alexa 35 with a 35mm lens, fine 35mm film grain, slight natural Steadicam float, real skin texture with sweat, natural fabric wrinkles, slightly desaturated earthy palette of indigo, mud brown and misty blue-green. Natural small reactions, no grinning, no winking. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing costumes, NO Japanese or Korean clothes, no flags, no blood, no children, no text, no watermark.
```

## Clip 3 · Lật: bà đi nhanh hơn

File Muse: `mc1258-n6-dan-roi-kinh-thanh-3.mp4` · Ảnh khung đầu: `mc1258-n6-dan-roi-kinh-thanh-2-cuoi.png` · Đính kèm: `anh_tu_ref.png`

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic AI historical film, Thăng Long, winter 1257–1258, the main street of the capital, a slow river of townspeople with shoulder poles, baskets and bundles all walking toward the river, misty late-morning light. The video starts exactly on image_1 and continues the same moment. One continuous shot, no cut.

Anh Tư is the same man as image_2, bent under the tall wooden kitchen cupboard on his back. The tiny old woman with the black peaked headscarf, chewing betel, with the small bronze pot; she never speaks.

RHYTHM: one location only, the main street; the clip ends at the top of the slope down to the river landing. If the scene jumps to another place, it is wrong.
CAMERA RULE - VERY IMPORTANT: Steadicam at a constant distance in front of Anh Tư, eye level, gliding backward, no pan, no zoom, no cut.

0-3s, medium shot, Steadicam gliding backward: Anh Tư steps out into the main street, sweating, talking to the camera; the old woman trots out beside him.
3-7s, the same shot: the old woman, small and bent, overtakes him with quick little steps and pulls ahead through the crowd, farther and farther, still chewing betel; Anh Tư, heavy, cannot keep up. Avoid: her running unnaturally fast; anyone pushing.
7-10s, the same shot: far ahead, at the top of the slope where the street drops down to the river landing, she stops, turns back and waves her hand at him impatiently, hurry up; behind her the river and boats are visible below. Avoid: her face in close-up; her speaking; reaching the landing.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Em tưởng bà đi chậm. Ra đến phố, bà bỏ em một quãng xa, còn quay lại giục: nhanh lên cháu!" The same warm, slightly husky Northern voice, out of breath, dry humor. Everyone else keeps their mouth closed. Under it: the crowd's footsteps, carts, bowls clinking in the cupboard, his heavy breathing, the flute a little faster.

Style: shot on Arri Alexa 35 with a 35mm lens, fine 35mm film grain, slight natural Steadicam float, real skin texture with sweat, natural fabric wrinkles, slightly desaturated earthy palette of indigo, mud brown and misty blue-green. Natural small reactions, no grinning, no winking. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing costumes, NO Japanese or Korean clothes, no flags, no blood, no children, no text, no watermark.
```

## Clip 4 · Chốt: thuyền lún một gang (kết)

File Muse: `mc1258-n6-dan-roi-kinh-thanh-4.mp4` · Ảnh khung đầu: `mc1258-n6-dan-roi-kinh-thanh-3-cuoi.png` · Đính kèm: `anh_tu_ref.png` · **Chữ cuối:** "Tối nay 19h / Thăng Long bỏ trống →"

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic AI historical film, Thăng Long, winter 1257–1258, the river landing below the city, wooden boats being loaded, the wide Red River in mist, late golden morning light. The video starts exactly on image_1 and continues the same moment. One continuous shot, no cut until the end.

Anh Tư is the same man as image_2, with the tall wooden kitchen cupboard on his back. The tiny old woman with the black peaked headscarf and the small bronze pot; she never speaks.

RHYTHM: one location only, the landing; the joke lands, then the camera rises over a whole city leaving. If the scene jumps to another place, it is wrong.

0-4s, medium shot, Steadicam: at the landing Anh Tư lowers the cupboard into a small wooden boat; the boat sinks with a slow heavy dip until the water almost reaches the rim, and stays there, barely floating; the old woman steps in beside the cupboard, sits, pats it twice and taps his arm firmly, as if to say: take care of it. Avoid: the boat sinking completely; water flooding in; her speaking.
4-10s, crane up reveal over a foreground mooring post: the camera rises smoothly from behind a wooden mooring post, up and back, revealing the whole landing and the wide Red River, where a long thin line of loaded boats drifts downstream into the mist, and the curved tiled roofs of Thăng Long above the bank; Anh Tư stands tiny on the landing, waving to the low boat. Avoid: the camera cutting; any soldiers or enemies.

Audio: only Anh Tư speaks, in Vietnamese, from 0.4s to 9.2s, exactly: "Chạn lên thuyền, thuyền lún một gang. Bà dặn: giữ cẩn thận nhé, ra Tết bà về lấy." The same warm, slightly husky Northern voice, dry and a little tender. Everyone else keeps their mouth closed. Under it: the creak of the boat, water lapping at the rim, oars, distant voices, the flute tune opening into a slow wide orchestral swell under the voice.

Style: shot on Arri Alexa 35 with a 35mm lens, fine 35mm film grain, slight Steadicam float then a perfectly smooth crane move, golden haze over the river, slightly desaturated earthy palette of indigo, mud brown and misty blue-green. No glossy CGI, no heavy HDR, NO Chinese Song, Ming or Qing costumes, NO Japanese or Korean clothes, no flags, no blood, no children, no text, no watermark.
```

## Lịch sử

- **Sử chép (A):** sau trận Bình Lệ Nguyên, nhà Trần lui khỏi kinh thành. Quân Mông Cổ vào Thăng Long thì thấy thành trống.
- **Mức B:** dân kinh thành theo lệnh dời đi, mang theo lương thực.
- **Hư cấu:** bà cụ, cái chạn, lời Anh Tư.

## Đăng TikTok

**Tiêu đề:** Dân rời kinh thành | Mông Cổ 1258 tập nhỏ 6/10

**Mô tả và hashtag:**
```
Lệnh dời cả kinh thành! Bà cụ mang nồi, Anh Tư mang… cả cái chạn 😅 Ngõ hẹp thì đi ngang như cua, ra đến phố thì bị bà bỏ xa một quãng. Đến bến, chạn lên thuyền, thuyền lún một gang, bà dặn: giữ cẩn thận nhé, ra Tết bà về lấy. Đây là tập nhỏ 6/10 của loạt Mông Cổ 1258. Nhà bạn mà phải dời đi, bạn mang theo món gì? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #thanglong
```

**Bình luận ghim:** `Tối nay 19h: tập 6 "Thăng Long bỏ trống": giặc vào kinh thành không gặp một ai 🏯`

**Mẫu trả lời 60 phút đầu:** (Hỏi sao dân phải đi) "Năm 1258 nhà Trần lui khỏi kinh thành để giữ người, giữ lương. Giặc vào thì thành trống, không có gì ăn; tối nay xem tập 6."

Khi đăng: bật nhãn "Nội dung do AI tạo".

**YouTube Shorts:** tiêu đề `Dân rời kinh thành | Mông Cổ 1258 tập nhỏ 6/10 #Shorts`; dùng mô tả TikTok, bỏ `#fyp #xuhuong`; bật "Thông tin về AI".

**Facebook:** dùng mô tả TikTok, đổi hashtag thành `#MongCo1258 #KhangChienChongMongCo #LichSuVietNam`; bật nhãn nội dung AI.
