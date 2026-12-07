# Như Nguyệt 1077, tập nhỏ 7: Nhặt đá giặc ném

**Loạt:** Như Nguyệt 1077, tập nhỏ 7/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n7-nhat-da-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 7, trước tập chính "Đêm quân Tống vượt sông".
- **Mạch (cả 4 clip Anh Tư vừa đi nhặt đá sau lũy vừa nói):** cai đội dúi sọt, "nhặt bằng hết" → "đá to bằng cái cối, định mang về xây chuồng lợn" (gieo) → kho câu hài #1: "đá không đáng sợ, đáng sợ là nhặt hết trước bữa cơm" (đá rơi xa phía sau, không trúng ai) → kho câu hài #4: "đời em như vở chèo… em đóng vai người gánh đạo cụ", đổ cả sọt đá lấp chỗ lũy hở (callback chuồng lợn).

**Lịch sử:**
- **Sử chép (A):** quân Tống dùng máy bắn đá ở Như Nguyệt.
- **Hư cấu:** nhặt đá đắp lũy, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | ND · Bãi sau lũy, nhặt đá giặc ném | Anh Tư | Cai đội dúi em cái sọt. Đá giặc ném sang phải nhặt bằng hết, không để vướng chân lính. |
| 2 | ND · Bãi sau lũy, nhặt đá giặc ném | Anh Tư | Đá này to bằng cái cối. Em nhặt mãi… định mang về nhà xây cái chuồng lợn. |
| 3 | ND · Bãi sau lũy, nhặt đá giặc ném | Anh Tư | Đá giặc ném không đáng sợ. Đáng sợ là cai đội bắt em nhặt hết… trước bữa cơm. |
| 4 | ND · Bãi sau lũy, nhặt đá giặc ném | Anh Tư | Đời em như một vở chèo. Tiếc là em không đóng vai chính… em đóng vai người gánh đạo cụ. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n7-nhat-da-1.mp4 nn1077-n7-nhat-da-2.mp4 nn1077-n7-nhat-da-3.mp4
```

(ra `nn1077-n7-nhat-da-1-cuoi.png`, `nn1077-n7-nhat-da-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh ND · Bãi sau lũy, nhặt đá giặc ném** (clip 1): lưu thành `nn1077-n7-nhat-da-canh-ND.png`
```
Cinematic hazy-daylight shot of trampled muddy ground behind a long earth rampart with bamboo fences, big round grey stones the size of a rice mortar scattered in the mud and in shallow craters, a few soldiers carrying baskets of earth far away, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking with a big bamboo basket on his back, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh ND · Bãi sau lũy, nhặt đá giặc ném
File Muse đặt tên: `nn1077-n7-nhat-da-1.mp4` · Ảnh khung đầu: `nn1077-n7-nhat-da-canh-ND.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Cai đội dúi em cái sọt. Đá giặc ném sang phải nhặt bằng hết, không để vướng chân lính."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội dúi em cái sọt. Đá giặc ném sang phải nhặt bằng hết, không để vướng chân lính." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: the squad leader shoves the big empty bamboo basket onto Anh Tư's back and points at the stones scattered across the ground without a word; Anh Tư sets off; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, hazy daylight, while he walks across the muddy ground behind the rampart with the big bamboo basket on his back, picking up stones as he goes and talking to the camera like telling a friend; he heaves the first heavy stone into the basket and staggers under the weight; only Anh Tư speaks, the squad leader never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. SCENE ND (keep IDENTICAL in every clip of this scene): the open trampled ground just behind the earth rampart of the Như Nguyệt in early 1077, bright hazy daylight; big round grey stones the size of a rice mortar lie scattered in the mud and in shallow craters; the back of the rampart with its bamboo fences on one side; a few Lý soldiers carry baskets of earth in the distance; Anh Tư walks with a big bamboo basket on his back; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Như Nguyệt front under bombardment. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: far thuds across the river, mud squelching, wind, a crow; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư staggering under the first stone, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh ND · Bãi sau lũy, nhặt đá giặc ném · nối liền clip trước
File Muse đặt tên: `nn1077-n7-nhat-da-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n7-nhat-da-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đá này to bằng cái cối. Em nhặt mãi… định mang về nhà xây cái chuồng lợn."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đá này to bằng cái cối. Em nhặt mãi, định mang về nhà xây cái chuồng lợn." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, hazy daylight, while he walks across the muddy ground behind the rampart with the big bamboo basket on his back, picking up stones as he goes and talking to the camera like telling a friend; he weighs a round stone in both hands like a buyer at a market, turns it over admiringly, then mimes stacking stones into a little pen with his hands and smiles dreamily; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the open trampled ground just behind the earth rampart of the Như Nguyệt in early 1077, bright hazy daylight; big round grey stones the size of a rice mortar lie scattered in the mud and in shallow craters; the back of the rampart with its bamboo fences on one side; a few Lý soldiers carry baskets of earth in the distance; Anh Tư walks with a big bamboo basket on his back; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư staggering under the first stone; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Như Nguyệt front under bombardment. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: far thuds across the river, mud squelching, wind, a crow; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư admiring a round stone dreamily, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh ND · Bãi sau lũy, nhặt đá giặc ném · nối liền clip trước
File Muse đặt tên: `nn1077-n7-nhat-da-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n7-nhat-da-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đá giặc ném không đáng sợ. Đáng sợ là cai đội bắt em nhặt hết… trước bữa cơm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đá giặc ném không đáng sợ. Đáng sợ là cai đội bắt em nhặt hết, trước bữa cơm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, hazy daylight, while he walks across the muddy ground behind the rampart with the big bamboo basket on his back, picking up stones as he goes and talking to the camera like telling a friend; far behind him a new stone lands in the empty mud with a dull thud and a splash of mud, far from anyone; Anh Tư barely glances back, then looks worriedly at the sun and at the many stones still on the ground, and speeds up; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the open trampled ground just behind the earth rampart of the Như Nguyệt in early 1077, bright hazy daylight; big round grey stones the size of a rice mortar lie scattered in the mud and in shallow craters; the back of the rampart with its bamboo fences on one side; a few Lý soldiers carry baskets of earth in the distance; Anh Tư walks with a big bamboo basket on his back; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư admiring a round stone dreamily; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Như Nguyệt front under bombardment. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: far thuds across the river, mud squelching, wind, a crow; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư hurrying, many stones still on the ground, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh ND · Bãi sau lũy, nhặt đá giặc ném · nối liền clip trước
File Muse đặt tên: `nn1077-n7-nhat-da-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n7-nhat-da-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đời em như một vở chèo. Tiếc là em không đóng vai chính… em đóng vai người gánh đạo cụ."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đời em như một vở chèo. Tiếc là em không đóng vai chính, em đóng vai người gánh đạo cụ." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, hazy daylight, while he walks across the muddy ground behind the rampart with the big bamboo basket on his back, picking up stones as he goes and talking to the camera like telling a friend; he reaches a gap in the rampart where the squad leader stands pointing at it; Anh Tư sighs, tips the whole basket of stones into the gap to fill the rampart, looks at his dream pen gone, then at the camera; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the open trampled ground just behind the earth rampart of the Như Nguyệt in early 1077, bright hazy daylight; big round grey stones the size of a rice mortar lie scattered in the mud and in shallow craters; the back of the rampart with its bamboo fences on one side; a few Lý soldiers carry baskets of earth in the distance; Anh Tư walks with a big bamboo basket on his back; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư hurrying, many stones still on the ground; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Như Nguyệt front under bombardment. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: far thuds across the river, mud squelching, wind, a crow; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư with the empty basket beside the filled gap, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Giặc ném đá sang / bạn nhặt về / xây chuồng lợn
```

Hook dự phòng:
```
Đá giặc ném / không đáng sợ
```

**Tiêu đề:**
```
Nhặt đá giặc ném | Như Nguyệt 1077 tập nhỏ 7/10
```

**Mô tả và hashtag:**
```
Giặc ném đá sang bờ nam, cai đội dúi cho Anh Tư cái sọt: nhặt bằng hết 😅 Đá to bằng cái cối, Anh Tư định mang về xây chuồng lợn. Đá giặc ném không đáng sợ, đáng sợ là phải nhặt hết trước bữa cơm… rồi đổ cả sọt lấp chỗ lũy hở. Đây là tập nhỏ 7/10 của loạt Như Nguyệt 1077. Nếu được nhặt đá giặc ném sang, bạn sẽ đem về làm gì? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 7 "Đêm quân Tống vượt sông" 🌙
```

**Mẫu trả lời 60 phút đầu:**
1. (Về máy bắn đá) "Sử chép quân Tống dùng máy bắn đá ở Như Nguyệt; việc nhặt đá đắp lũy là tưởng tượng cho vui."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Nhặt đá giặc ném | Như Nguyệt 1077 tập nhỏ 7/10 #Shorts
```

**Mô tả:**
```
Giặc ném đá sang bờ nam, cai đội dúi cho Anh Tư cái sọt: nhặt bằng hết 😅 Đá to bằng cái cối, Anh Tư định mang về xây chuồng lợn. Đá giặc ném không đáng sợ, đáng sợ là phải nhặt hết trước bữa cơm… rồi đổ cả sọt lấp chỗ lũy hở. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
máy bắn đá, quân tống, như nguyệt, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: nhặt đá giặc ném 🪨

Giặc ném đá sang bờ nam, cai đội dúi cho Anh Tư cái sọt: nhặt bằng hết 😅 Đá to bằng cái cối, Anh Tư định mang về xây chuồng lợn. Đá giặc ném không đáng sợ, đáng sợ là phải nhặt hết trước bữa cơm… rồi đổ cả sọt lấp chỗ lũy hở.

Nếu được nhặt đá giặc ném sang, bạn sẽ đem về làm gì? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n7-nhat-da.plan.txt nn1077-n7-nhat-da.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Giặc ném đá sang / bạn nhặt về / xây chuồng lợn
end: Tối nay 19h / Đêm quân Tống vượt sông →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n7-nhat-da-1.mp4 | Lũy Như Nguyệt · tháng 1 năm 1077
clip: nn1077-n7-nhat-da-2.mp4 |  | chuyen=cat
clip: nn1077-n7-nhat-da-3.mp4 |  | chuyen=cat
clip: nn1077-n7-nhat-da-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Cai đội dúi em / cái sọt. / Đá giặc ném sang / phải nhặt bằng hết, / không để / vướng chân lính.
sub: 2 | 0.4-9.2 | Đá này / to bằng cái cối. / Em nhặt mãi… / định mang về nhà / xây cái chuồng lợn.
sub: 3 | 0.4-9.2 | Đá giặc ném / không đáng sợ. / Đáng sợ là / cai đội bắt em / nhặt hết… / trước bữa cơm.
sub: 4 | 0.4-9.2 | Đời em / như một vở chèo. / Tiếc là em / không đóng vai chính… / em đóng vai / người gánh đạo cụ.
```

