# Mông Cổ 1258, tập nhỏ 3: Xa nhà ba tuần

**Loạt:** Mông Cổ 1258, tập nhỏ 3/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `mc1258-n3-xa-nha-ba-tuan-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 24/1. Đi và nói, khung hài 4 nhịp:
- 1. Gieo: lên biên giới ba tuần, khóc hai lần: "một lần nhớ mẹ, một lần nhớ… nồi cơm".
- 2. Đẩy: lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời (Anh Tư đếm hết ngón tay).
- 3. Lật: "em mới ba tuần đã khóc hai lần, họ mà như em thì thảo nguyên ngập nước mắt rồi" (lính đưa giẻ lau mắt rồi lấy lại lau vung nồi).
- 4. Chốt: cai đội: "nhớ nhà thì giữ nhà cho chặt", rồi giao gác thêm hai đêm; cẩu lên lộ thung lũng.
- Lính Mông Cổ chỉ được nhắc tới, dựng thông cảm (người lính xa nhà); cái cười nhắm vào Anh Tư.

**Lịch sử:**
- **Sử chép (A/B):** đạo quân Ngột Lương Hợp Thai đánh Đại Lý (Vân Nam) từ năm 1253 rồi mới xuống Đại Việt cuối năm 1257, nên lính đã xa thảo nguyên nhiều năm.
- **Hư cấu:** toàn bộ lời Anh Tư.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Lên biên giới được ba tuần, em nhớ nhà khóc hai lần. Một lần nhớ mẹ, một lần nhớ… nồi cơm. |
| 2 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Nghe người buôn kể: lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời. |
| 3 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Mấy năm… em mới ba tuần đã khóc hai lần. Họ mà như em thì thảo nguyên ngập nước mắt rồi. |
| 4 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Cai đội bảo: nhớ nhà là tốt, nhớ nhà thì giữ nhà cho chặt. Rồi giao em gác thêm hai đêm. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-n3-xa-nha-ba-tuan-1.mp4 mc1258-n3-xa-nha-ba-tuan-2.mp4 mc1258-n3-xa-nha-ba-tuan-3.mp4
```

(ra `mc1258-n3-xa-nha-ba-tuan-1-cuoi.png`, `mc1258-n3-xa-nha-ba-tuan-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh BGT · Chòi canh biên giới, con trâu của đồn** (clip 1): lưu thành `mc1258-n3-xa-nha-ba-tuan-canh-BGT.png`
```
Cinematic misty-morning shot of a border watch post on a high ridge above a wide river valley, a tall bamboo watchtower with a big war drum, a sharpened bamboo palisade, a thatched hut, layers of mist in the valley and blue mountain ridges, a few soldiers on guard, a trader with a laden pack horse on the trail, a big sleepy grey water buffalo tied to a post beside a wide mud puddle, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the ridge trail, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh BGT · Chòi canh biên giới, con trâu của đồn
File Muse đặt tên: `mc1258-n3-xa-nha-ba-tuan-1.mp4` · Ảnh khung đầu: `mc1258-n3-xa-nha-ba-tuan-canh-BGT.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Lên biên giới được ba tuần, em nhớ nhà khóc hai lần. Một lần nhớ mẹ, một lần nhớ… nồi cơm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Lên biên giới được ba tuần, em nhớ nhà khóc hai lần. Một lần nhớ mẹ, một lần nhớ, nồi cơm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm; walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; grey misty afternoon on the ridge; in the background the buffalo chews by its post, a soldier mends a sandal, another stirs a rice pot over a small fire; he holds up two fingers, then looks longingly at the rice pot bubbling on the fire as he passes and swallows; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE BGT (keep IDENTICAL in every clip of this scene): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư gazing longingly at the rice pot, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n3-xa-nha-ba-tuan-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-n3-xa-nha-ba-tuan-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe người buôn kể: lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe người buôn kể: lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; grey misty afternoon on the ridge; in the background the buffalo chews by its post, a soldier mends a sandal, another stirs a rice pot over a small fire; he stops, turns to look north-west at the endless blue ridges, and counts on his fingers, then runs out of fingers and stares at his hands; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư gazing longingly at the rice pot; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư staring at his hands, out of fingers, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n3-xa-nha-ba-tuan-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-n3-xa-nha-ba-tuan-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Mấy năm… em mới ba tuần đã khóc hai lần. Họ mà như em thì thảo nguyên ngập nước mắt rồi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Mấy năm, em mới ba tuần đã khóc hai lần. Họ mà như em thì thảo nguyên ngập nước mắt rồi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; grey misty afternoon on the ridge; in the background the buffalo chews by its post, a soldier mends a sandal, another stirs a rice pot over a small fire; his lip trembles, he wipes his eyes dramatically with his sleeve; a soldier behind him silently hands him a rag, then takes it back to wipe the rice pot lid; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư staring at his hands, out of fingers; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư wiping his eyes, a soldier taking the rag back, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n3-xa-nha-ba-tuan-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `mc1258-n3-xa-nha-ba-tuan-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cai đội bảo: nhớ nhà là tốt, nhớ nhà thì giữ nhà cho chặt. Rồi giao em gác thêm hai đêm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo: nhớ nhà là tốt, nhớ nhà thì giữ nhà cho chặt. Rồi giao em gác thêm hai đêm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: one continuous shot: medium, 50mm, the squad leader pats Anh Tư's shoulder kindly, then hands him the spear and points at the watchtower; Anh Tư's face falls and he looks at the camera; then a slow crane up and backward, the watchtower as the foreground anchor, reveals the whole ridge and the vast valley of the Thao river in grey mist, Anh Tư climbing the tower ladder, tiny; only Anh Tư speaks. Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư wiping his eyes, a soldier taking the rag back; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the vast misty valley, Anh Tư tiny climbing the watchtower, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Xa nhà ba tuần / em khóc hai lần
```

Hook dự phòng:
```
Một lần nhớ mẹ / một lần nhớ nồi cơm
```

**Tiêu đề:**
```
Xa nhà ba tuần | Mông Cổ 1258 tập nhỏ 3/10
```

**Mô tả và hashtag:**
```
Lên biên giới ba tuần, Anh Tư nhớ nhà khóc hai lần: một lần nhớ mẹ, một lần nhớ… nồi cơm 🍚 Nghe kể lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời. Họ mà như Anh Tư thì thảo nguyên ngập nước mắt rồi. Cai đội bảo: nhớ nhà thì giữ nhà cho chặt… rồi giao gác thêm hai đêm. Đây là tập nhỏ 3/10 của loạt Mông Cổ 1258. Bạn xa nhà lâu nhất bao lâu? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Tối nay 19h: tập 3 "Từ thượng nguồn sông Thao" 🐎
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi mấy năm) "Đạo quân này đánh Đại Lý từ năm 1253, cuối năm 1257 mới xuống Đại Việt."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Xa nhà ba tuần | Mông Cổ 1258 tập nhỏ 3/10 #Shorts
```

**Mô tả:**
```
Lên biên giới ba tuần, Anh Tư nhớ nhà khóc hai lần: một lần nhớ mẹ, một lần nhớ… nồi cơm 🍚 Nghe kể lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời. Họ mà như Anh Tư thì thảo nguyên ngập nước mắt rồi. Cai đội bảo: nhớ nhà thì giữ nhà cho chặt… rồi giao gác thêm hai đêm. Tập nhỏ của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
lính mông cổ, xa nhà, lính nhà trần, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Mông Cổ 1258: xa nhà ba tuần 🍚

Lên biên giới ba tuần, Anh Tư nhớ nhà khóc hai lần: một lần nhớ mẹ, một lần nhớ… nồi cơm 🍚 Nghe kể lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời. Họ mà như Anh Tư thì thảo nguyên ngập nước mắt rồi. Cai đội bảo: nhớ nhà thì giữ nhà cho chặt… rồi giao gác thêm hai đêm.

Bạn xa nhà lâu nhất bao lâu? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-n3-xa-nha-ba-tuan.plan.txt mc1258-n3-xa-nha-ba-tuan.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Xa nhà ba tuần / em khóc hai lần
end: Tối nay 19h / Từ thượng nguồn →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-n3-xa-nha-ba-tuan-1.mp4 | Biên giới · tháng Chạp 1257
clip: mc1258-n3-xa-nha-ba-tuan-2.mp4 |  | chuyen=cat
clip: mc1258-n3-xa-nha-ba-tuan-3.mp4 |  | chuyen=cat
clip: mc1258-n3-xa-nha-ba-tuan-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Lên biên giới / được ba tuần, / em nhớ nhà / khóc hai lần. / Một lần nhớ mẹ, / một lần nhớ… nồi cơm.
sub: 2 | 0.4-9.2 | Nghe người buôn kể: / lính Mông Cổ / đi từ thảo nguyên / đến đây / mất mấy năm trời.
sub: 3 | 0.4-9.2 | Mấy năm… / em mới ba tuần / đã khóc hai lần. / Họ mà như em / thì thảo nguyên / ngập nước mắt rồi.
sub: 4 | 0.4-9.2 | Cai đội bảo: / nhớ nhà là tốt, / nhớ nhà thì / giữ nhà cho chặt. / Rồi giao em / gác thêm hai đêm.
```

