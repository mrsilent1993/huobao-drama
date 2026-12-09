# Mông Cổ 1258, tập nhỏ 1: Anh Tư lính nhà Trần

**Loạt:** Mông Cổ 1258, tập nhỏ 1/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `mc1258-n1-anh-tu-linh-nha-tran-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 22/1, mở loạt. Anh Tư đi dọc sân tập, nói liền mạch, kết bằng cẩu lên lộ cả doanh trại và mái nhà Thăng Long.
- **Mạch:** đổi triều mà vẫn đi lính, áo đổi mà cai đội vẫn thế (gài: Anh Tư lính lâu năm nhất kênh) → nhuộm răng đen, cười một cái cả trại tưởng mất răng → nghe đồn ngựa Mông Cổ nhanh như gió → "em không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn", bị cai đội xoay vai lại.

**Lịch sử:**
- **Đúng thời:** búi tóc, nhuộm răng đen là phong tục người Việt thời ấy; lính Trần phần nhiều không giáp, không mũ sắt.
- **Hư cấu:** toàn bộ lời Anh Tư.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng | Anh Tư | Đổi triều rồi mà em vẫn đi lính. Nhà Lý xong, giờ sang nhà Trần. Áo đổi, cai đội… vẫn thế. |
| 2 | DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng | Anh Tư | Lính nhà Trần búi tóc, nhuộm răng đen. Em nhuộm hôm qua, cười một cái… cả trại tưởng em mất răng. |
| 3 | DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng | Anh Tư | Nghe đồn giặc lần này là quân Mông Cổ, đánh đâu thắng đấy, ngựa chạy nhanh như gió. |
| 4 | DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng | Anh Tư | Ngựa họ chạy nhanh như gió. Em không nhanh bằng ngựa… nhưng chạy về nhà thì em thuộc đường hơn. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-n1-anh-tu-linh-nha-tran-1.mp4 mc1258-n1-anh-tu-linh-nha-tran-2.mp4 mc1258-n1-anh-tu-linh-nha-tran-3.mp4
```

(ra `mc1258-n1-anh-tu-linh-nha-tran-1-cuoi.png`, `mc1258-n1-anh-tu-linh-nha-tran-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng** (clip 1): lưu thành `mc1258-n1-anh-tu-linh-nha-tran-canh-DTR.png`
```
Cinematic golden-morning shot of an army camp of long thatched barracks and a packed-earth training yard, soldiers practising with crossbows at straw targets and drilling with spears, weapon racks, thin mist, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking across the yard, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng
File Muse đặt tên: `mc1258-n1-anh-tu-linh-nha-tran-1.mp4` · Ảnh khung đầu: `mc1258-n1-anh-tu-linh-nha-tran-canh-DTR.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.2–9.2s):** "Đổi triều rồi mà em vẫn đi lính. Nhà Lý xong, giờ sang nhà Trần. Áo đổi, cai đội… vẫn thế."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.2s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đổi triều rồi mà em vẫn đi lính. Nhà Lý xong, giờ sang nhà Trần. Áo đổi, cai đội, vẫn thế." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first second: the squad leader tosses a rolled brown jacket at Anh Tư's chest and walks off without a word; then walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; soft golden morning light through thin mist; in the background soldiers shoot crossbows at straw targets, a pair drill with spears, a man carries a water jar; Anh Tư pulls the jacket on as he walks, looks back at the squad leader and then at the camera, resigned; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE DTR (keep IDENTICAL in every clip of this scene): a Trần army camp inside Thăng Long in autumn 1257, soft golden morning light through thin mist: long thatched barracks, a packed-earth training yard where soldiers practise with crossbows at straw targets and drill with spears, weapon racks, a stone water jar; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet at the start; Anh Tư walks across the yard. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, autumn 1257, a Trần army camp in Thăng Long. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: crossbow strings, wooden spears clacking, a drill chant, morning birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư in the new jacket, glancing back at the squad leader, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Quân Trần · Thăng Long" (ô chàm, Trần) 1.4–5s


## Clip 2 · cảnh DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng · nối liền clip trước
File Muse đặt tên: `mc1258-n1-anh-tu-linh-nha-tran-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-n1-anh-tu-linh-nha-tran-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Lính nhà Trần búi tóc, nhuộm răng đen. Em nhuộm hôm qua, cười một cái… cả trại tưởng em mất răng."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Lính nhà Trần búi tóc, nhuộm răng đen. Em nhuộm hôm qua, cười một cái, cả trại tưởng em mất răng." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; soft golden morning light through thin mist; in the background soldiers shoot crossbows at straw targets, a pair drill with spears, a man carries a water jar; he taps his topknot, then gives the camera a wide proud grin showing his freshly lacquered black teeth; two soldiers behind him stop and stare; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần army camp inside Thăng Long in autumn 1257, soft golden morning light through thin mist: long thatched barracks, a packed-earth training yard where soldiers practise with crossbows at straw targets and drill with spears, weapon racks, a stone water jar; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet at the start; Anh Tư walks across the yard. The previous clip ended on: Anh Tư in the new jacket, glancing back at the squad leader; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, autumn 1257, a Trần army camp in Thăng Long. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: crossbow strings, wooden spears clacking, a drill chant, morning birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư grinning with black teeth, two soldiers staring, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng · nối liền clip trước
File Muse đặt tên: `mc1258-n1-anh-tu-linh-nha-tran-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-n1-anh-tu-linh-nha-tran-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe đồn giặc lần này là quân Mông Cổ, đánh đâu thắng đấy, ngựa chạy nhanh như gió."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe đồn giặc lần này là quân Mông Cổ, đánh đâu thắng đấy, ngựa chạy nhanh như gió." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; soft golden morning light through thin mist; in the background soldiers shoot crossbows at straw targets, a pair drill with spears, a man carries a water jar; he lowers his voice like telling a secret, then gallops two fingers through the air fast like a horse; a gust of wind blows dust across the yard behind him; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần army camp inside Thăng Long in autumn 1257, soft golden morning light through thin mist: long thatched barracks, a packed-earth training yard where soldiers practise with crossbows at straw targets and drill with spears, weapon racks, a stone water jar; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet at the start; Anh Tư walks across the yard. The previous clip ended on: Anh Tư grinning with black teeth, two soldiers staring; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, autumn 1257, a Trần army camp in Thăng Long. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: crossbow strings, wooden spears clacking, a drill chant, morning birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư's two fingers galloping in the air, dust blowing behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh DTR · Doanh trại nhà Trần trong kinh thành, buổi sáng · nối liền clip trước
File Muse đặt tên: `mc1258-n1-anh-tu-linh-nha-tran-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `mc1258-n1-anh-tu-linh-nha-tran-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ngựa họ chạy nhanh như gió. Em không nhanh bằng ngựa… nhưng chạy về nhà thì em thuộc đường hơn."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ngựa họ chạy nhanh như gió. Em không nhanh bằng ngựa, nhưng chạy về nhà thì em thuộc đường hơn." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; soft golden morning light through thin mist; in the background soldiers shoot crossbows at straw targets, a pair drill with spears, a man carries a water jar; he stops at the camp gate, looks out at the road toward the city with a sly confident smile, taps his temple, then the squad leader's hand lands on his shoulder and turns him back toward the yard; Anh Tư looks at the camera, caught; then the camera cranes up slowly over the gate to reveal the whole camp and the roofs of Thăng Long in the morning mist; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần army camp inside Thăng Long in autumn 1257, soft golden morning light through thin mist: long thatched barracks, a packed-earth training yard where soldiers practise with crossbows at straw targets and drill with spears, weapon racks, a stone water jar; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet at the start; Anh Tư walks across the yard. The previous clip ended on: Anh Tư's two fingers galloping in the air, dust blowing behind; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, autumn 1257, a Trần army camp in Thăng Long. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: crossbow strings, wooden spears clacking, a drill chant, morning birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the whole camp and the roofs of Thăng Long in the morning mist, Anh Tư tiny at the gate, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Đổi triều rồi / mà em vẫn đi lính
```

Hook dự phòng:
```
Áo đổi / cai đội vẫn thế
```

**Tiêu đề:**
```
Anh Tư lính nhà Trần | Mông Cổ 1258 tập nhỏ 1/10
```

**Mô tả và hashtag:**
```
Đổi triều rồi mà Anh Tư vẫn đi lính: nhà Lý xong, giờ sang nhà Trần 😅 Áo đổi, cai đội vẫn thế. Nghe đồn giặc lần này là quân Mông Cổ, ngựa chạy nhanh như gió… Anh Tư không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn. Đây là tập nhỏ 1/10 của loạt Mông Cổ 1258. Bạn có biết vì sao người Việt xưa nhuộm răng đen không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Tối nay 19h: tập 1 "Sứ giả không về" 🐎
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi răng đen) "Nhuộm răng đen là phong tục lâu đời của người Việt, vừa làm đẹp vừa giữ răng theo quan niệm xưa."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Anh Tư lính nhà Trần | Mông Cổ 1258 tập nhỏ 1/10 #Shorts
```

**Mô tả:**
```
Đổi triều rồi mà Anh Tư vẫn đi lính: nhà Lý xong, giờ sang nhà Trần 😅 Áo đổi, cai đội vẫn thế. Nghe đồn giặc lần này là quân Mông Cổ, ngựa chạy nhanh như gió… Anh Tư không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn. Tập nhỏ của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
lính nhà trần, nhuộm răng đen, mông cổ 1258, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Mông Cổ 1258: anh tư lính nhà trần 😅

Đổi triều rồi mà Anh Tư vẫn đi lính: nhà Lý xong, giờ sang nhà Trần 😅 Áo đổi, cai đội vẫn thế. Nghe đồn giặc lần này là quân Mông Cổ, ngựa chạy nhanh như gió… Anh Tư không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn.

Bạn có biết vì sao người Việt xưa nhuộm răng đen không? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-n1-anh-tu-linh-nha-tran.plan.txt mc1258-n1-anh-tu-linh-nha-tran.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Đổi triều rồi / mà em vẫn đi lính
end: Tối nay 19h / Sứ giả không về →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-n1-anh-tu-linh-nha-tran-1.mp4 | Thăng Long · mùa thu năm 1257
clip: mc1258-n1-anh-tu-linh-nha-tran-2.mp4 |  | chuyen=cat
clip: mc1258-n1-anh-tu-linh-nha-tran-3.mp4 |  | chuyen=cat
clip: mc1258-n1-anh-tu-linh-nha-tran-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.2-9.2 | Đổi triều rồi / mà em vẫn đi lính. / Nhà Lý xong, / giờ sang nhà Trần. / Áo đổi, / cai đội… vẫn thế.
sub: 2 | 0.4-9.2 | Lính nhà Trần / búi tóc, nhuộm răng đen. / Em nhuộm hôm qua, / cười một cái… / cả trại tưởng / em mất răng.
sub: 3 | 0.4-9.2 | Nghe đồn / giặc lần này / là quân Mông Cổ, / đánh đâu thắng đấy, / ngựa chạy / nhanh như gió.
sub: 4 | 0.4-9.2 | Ngựa họ / chạy nhanh như gió. / Em không nhanh bằng ngựa… / nhưng chạy về nhà / thì em / thuộc đường hơn.

chu: 1 | 1.4-5.0 | Quân Trần · Thăng Long | ly
```

