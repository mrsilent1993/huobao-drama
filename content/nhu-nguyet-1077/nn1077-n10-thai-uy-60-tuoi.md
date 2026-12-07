# Như Nguyệt 1077, tập nhỏ 10: Thái úy gần sáu mươi tuổi

**Loạt:** Như Nguyệt 1077, tập nhỏ 10/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n10-thai-uy-60-tuoi-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 10, trước tập cuối "Giảng hòa".
- **Mạch (cả 4 clip Anh Tư đi dọc lũy lúc hoàng hôn vừa nói, nối liền):** "hồi trận Như Nguyệt, Thái úy đã gần sáu mươi tuổi" → "hơn tám mươi tuổi ông vẫn cầm quân đánh Chiêm Thành, làm tướng qua ba đời vua" → leo chòi canh: "gần sáu mươi còn vượt sông đánh đêm, em hai mươi mấy leo cái thang mà chân run như cầy sấy" → "tối nay là tập cuối, các bác muốn Anh Tư đi tiếp trận nào, bình luận nhé".
- Chữ chú thích phe: lũy bờ nam (ô chàm, Lý).

**Lịch sử:**
- **✱ Sử chép (A/B):** Lý Thường Kiệt mất năm 1105, thọ hơn tám mươi (năm sinh thường ghi 1019, có tài liệu khác); làm quan qua ba đời vua Lý Thái Tông, Lý Thánh Tông, Lý Nhân Tông.
- **✱ Sử chép (A/B, đối chiếu trước khi đăng):** năm 1104, khi đã ngoài tám mươi, Lý Thường Kiệt còn cầm quân đánh Chiêm Thành, vua Chiêm phải trả lại đất ba châu (*Toàn thư*).

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre | Anh Tư | Các bác biết không, hồi trận Như Nguyệt, Thái úy Lý Thường Kiệt đã gần sáu mươi tuổi. |
| 2 | LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre | Anh Tư | Hơn tám mươi tuổi, ông vẫn còn cầm quân đánh Chiêm Thành. Làm tướng qua ba đời vua. |
| 3 | LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre | Anh Tư | Gần sáu mươi tuổi còn vượt sông đánh đêm. Em hai mươi mấy leo cái thang mà chân run như cầy sấy. |
| 4 | LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre | Anh Tư | Tối nay là tập cuối rồi. Các bác muốn Anh Tư đi tiếp trận nào nữa, bình luận nhé! |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n10-thai-uy-60-tuoi-1.mp4 nn1077-n10-thai-uy-60-tuoi-2.mp4 nn1077-n10-thai-uy-60-tuoi-3.mp4
```

(ra `nn1077-n10-thai-uy-60-tuoi-1-cuoi.png`, `nn1077-n10-thai-uy-60-tuoi-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre** (clip 1): lưu thành `nn1077-n10-thai-uy-60-tuoi-canh-LH.png`
```
Cinematic golden sunset along the top of a long earth rampart on a river bank with rows of sharpened bamboo fences, a tall bamboo watchtower with a ladder further along, a far army camp soft in the haze across the wide river, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the rampart with a spear on his shoulder, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre
File Muse đặt tên: `nn1077-n10-thai-uy-60-tuoi-1.mp4` · Ảnh khung đầu: `nn1077-n10-thai-uy-60-tuoi-canh-LH.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Các bác biết không, hồi trận Như Nguyệt, Thái úy Lý Thường Kiệt đã gần sáu mươi tuổi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Các bác biết không, hồi trận Như Nguyệt, Thái úy Lý Thường Kiệt đã gần sáu mươi tuổi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, warm golden sunset light, while he walks along the top of the rampart with his spear on his shoulder, the far camp soft in the haze across the river behind him, talking to the camera like telling a friend; he leans toward the camera as if sharing a secret and holds up five fingers and then nearly a sixth, eyes wide with admiration; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. SCENE LH (keep IDENTICAL in every clip of this scene): warm golden sunset on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences; a tall bamboo watchtower with a ladder a little further along the rampart; across the wide river the Song camp far and soft in the haze; a few Lý soldiers resting far away; Anh Tư walks along the rampart with his spear on his shoulder. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1077 and after, about Lý Thường Kiệt. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: evening birds, the river, wind in the bamboo, a far drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư holding up his fingers, eyes wide, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Quân Lý · lũy bờ nam" (ô chàm, Lý) 0.6–4.2s


## Clip 2 · cảnh LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre · nối liền clip trước
File Muse đặt tên: `nn1077-n10-thai-uy-60-tuoi-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n10-thai-uy-60-tuoi-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hơn tám mươi tuổi, ông vẫn còn cầm quân đánh Chiêm Thành. Làm tướng qua ba đời vua."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hơn tám mươi tuổi, ông vẫn còn cầm quân đánh Chiêm Thành. Làm tướng qua ba đời vua." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, warm golden sunset light, while he walks along the top of the rampart with his spear on his shoulder, the far camp soft in the haze across the river behind him, talking to the camera like telling a friend; he counts the three reigns on three fingers, shakes his head in wonder and straightens his own back proudly as he walks; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): warm golden sunset on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences; a tall bamboo watchtower with a ladder a little further along the rampart; across the wide river the Song camp far and soft in the haze; a few Lý soldiers resting far away; Anh Tư walks along the rampart with his spear on his shoulder. The previous clip ended on: Anh Tư holding up his fingers, eyes wide; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1077 and after, about Lý Thường Kiệt. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: evening birds, the river, wind in the bamboo, a far drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking with his back straight, three fingers raised, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre · nối liền clip trước
File Muse đặt tên: `nn1077-n10-thai-uy-60-tuoi-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n10-thai-uy-60-tuoi-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Gần sáu mươi tuổi còn vượt sông đánh đêm. Em hai mươi mấy leo cái thang mà chân run như cầy sấy."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Gần sáu mươi tuổi còn vượt sông đánh đêm. Em hai mươi mấy leo cái thang mà chân run như cầy sấy." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, warm golden sunset light, while he walks along the top of the rampart with his spear on his shoulder, the far camp soft in the haze across the river behind him, talking to the camera like telling a friend; he reaches the bamboo watchtower, puts his foot on the ladder, climbs two rungs, then his knees start to shake; he clings to the ladder and gives the camera an embarrassed grin; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): warm golden sunset on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences; a tall bamboo watchtower with a ladder a little further along the rampart; across the wide river the Song camp far and soft in the haze; a few Lý soldiers resting far away; Anh Tư walks along the rampart with his spear on his shoulder. The previous clip ended on: Anh Tư walking with his back straight, three fingers raised; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1077 and after, about Lý Thường Kiệt. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: evening birds, the river, wind in the bamboo, a far drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư clinging to the ladder with shaking knees, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh LH · Lũy bờ nam lúc hoàng hôn, chòi canh tre · nối liền clip trước
File Muse đặt tên: `nn1077-n10-thai-uy-60-tuoi-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n10-thai-uy-60-tuoi-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Tối nay là tập cuối rồi. Các bác muốn Anh Tư đi tiếp trận nào nữa, bình luận nhé!"

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Tối nay là tập cuối rồi. Các bác muốn Anh Tư đi tiếp trận nào nữa, bình luận nhé!" Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, warm golden sunset, one continuous shot: Anh Tư climbs carefully back down the ladder, stands on the rampart with the sunset behind him, looks at the camera with a warm faint smile, points at the camera, then raises his hand in a small wave; only Anh Tư speaks. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): warm golden sunset on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences; a tall bamboo watchtower with a ladder a little further along the rampart; across the wide river the Song camp far and soft in the haze; a few Lý soldiers resting far away; Anh Tư walks along the rampart with his spear on his shoulder. The previous clip ended on: Anh Tư clinging to the ladder with shaking knees; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1077 and after, about Lý Thường Kiệt. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: evening birds, the river, wind in the bamboo, a far drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư waving at the camera with the sunset behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Gần sáu mươi tuổi / vẫn vượt sông / đánh đêm
```

Hook dự phòng:
```
Hai mươi mấy tuổi / leo thang đã run
```

**Tiêu đề:**
```
Thái úy gần sáu mươi tuổi | Như Nguyệt 1077 tập nhỏ 10/10
```

**Mô tả và hashtag:**
```
Trận Như Nguyệt, Lý Thường Kiệt đã gần sáu mươi tuổi, vẫn đích thân vượt sông đánh đêm 💪 Ông sống đến năm 1105, thọ hơn tám mươi, làm tướng qua ba đời vua. Đây là tập nhỏ 10/10 của loạt Như Nguyệt 1077. Bạn muốn Anh Tư đi tiếp trận nào? Bình luận nhé! 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập cuối "Giảng hòa" 🤝
```

**Mẫu trả lời 60 phút đầu:**
1. (Về tuổi) "Năm sinh của Lý Thường Kiệt thường ghi là 1019 (có tài liệu khác), mất năm 1105."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Thái úy gần sáu mươi tuổi | Như Nguyệt 1077 tập nhỏ 10/10 #Shorts
```

**Mô tả:**
```
Trận Như Nguyệt, Lý Thường Kiệt đã gần sáu mươi tuổi, vẫn đích thân vượt sông đánh đêm 💪 Ông sống đến năm 1105, thọ hơn tám mươi, làm tướng qua ba đời vua. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
lý thường kiệt bao nhiêu tuổi, tiểu sử lý thường kiệt, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: thái úy gần sáu mươi tuổi 💪

Trận Như Nguyệt, Lý Thường Kiệt đã gần sáu mươi tuổi, vẫn đích thân vượt sông đánh đêm 💪 Ông sống đến năm 1105, thọ hơn tám mươi, làm tướng qua ba đời vua.

Bạn muốn Anh Tư đi tiếp trận nào? Bình luận nhé! 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n10-thai-uy-60-tuoi.plan.txt nn1077-n10-thai-uy-60-tuoi.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Gần sáu mươi tuổi / vẫn vượt sông / đánh đêm
end: Tối nay 19h / tập cuối: Giảng hòa →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n10-thai-uy-60-tuoi-1.mp4 | Lũy Như Nguyệt · đầu năm 1077
clip: nn1077-n10-thai-uy-60-tuoi-2.mp4 |  | chuyen=cat
clip: nn1077-n10-thai-uy-60-tuoi-3.mp4 |  | chuyen=cat
clip: nn1077-n10-thai-uy-60-tuoi-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Các bác biết không, / hồi trận Như Nguyệt, / Thái úy Lý Thường Kiệt / đã gần sáu mươi tuổi.
sub: 2 | 0.4-9.2 | Hơn tám mươi tuổi, / ông vẫn còn / cầm quân / đánh Chiêm Thành. / Làm tướng / qua ba đời vua.
sub: 3 | 0.4-9.2 | Gần sáu mươi tuổi / còn vượt sông đánh đêm. / Em hai mươi mấy / leo cái thang / mà chân run / như cầy sấy.
sub: 4 | 0.4-9.2 | Tối nay / là tập cuối rồi. / Các bác muốn / Anh Tư đi tiếp / trận nào nữa, / bình luận nhé!

chu: 1 | 0.6-4.2 | Quân Lý · lũy bờ nam | ly
```

