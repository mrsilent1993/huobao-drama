# Mông Cổ 1258, tập nhỏ 2: Ngựa Mông Cổ

**Loạt:** Mông Cổ 1258, tập nhỏ 2/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `mc1258-n2-ngua-mong-co-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 23/1. Nối tập 1 ("mai ra biên giới canh tiếp"): Anh Tư đã lên chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao.
- **Mạch (Anh Tư đi dọc lối mòn trên núi, nói liền mạch):** nghe người buôn kể lính Mông Cổ mỗi người dắt mấy con ngựa → "mệt thì đổi con khác, em có mỗi đôi chân không đổi được" → "họ sống trên lưng ngựa còn nhiều hơn em sống trên mặt đất" → cai đội: "ngựa nhanh mấy cũng phải lội sông; sông này người mình bơi từ bé…" → "trừ em" (gọi lại chuyện Anh Tư không biết bơi ở loạt Như Nguyệt), cẩu lên lộ cả thung lũng.

**Lịch sử:**
- **Sử và hiểu biết chung (B):** kỵ binh Mông Cổ thường mang nhiều ngựa dự bị mỗi người để thay đổi khi hành quân xa.
- **Truyền tụng (C):** "ăn, nghỉ trên lưng ngựa" là lời kể, Anh Tư nói lại như chuyện nghe đồn.
- **Hư cấu:** người buôn, lời Anh Tư.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao | Anh Tư | Ra biên giới rồi. Nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa. |
| 2 | BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao | Anh Tư | Một con cưỡi, một con thồ, mệt thì đổi con khác. Em thì có mỗi đôi chân… không đổi được. |
| 3 | BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao | Anh Tư | Ăn trên lưng ngựa, nghỉ trên lưng ngựa. Họ sống trên lưng ngựa còn nhiều hơn em sống trên mặt đất. |
| 4 | BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao | Anh Tư | Cai đội bảo: ngựa nhanh mấy cũng phải lội sông. Sông này, người mình bơi từ bé… trừ em. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-n2-ngua-mong-co-1.mp4 mc1258-n2-ngua-mong-co-2.mp4 mc1258-n2-ngua-mong-co-3.mp4
```

(ra `mc1258-n2-ngua-mong-co-1-cuoi.png`, `mc1258-n2-ngua-mong-co-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao** (clip 1): lưu thành `mc1258-n2-ngua-mong-co-canh-BG.png`
```
Cinematic misty-morning shot of a border watch post on a high ridge above a wide river valley, a tall bamboo watchtower with a big war drum, a sharpened bamboo palisade, a thatched hut, layers of mist in the valley and blue mountain ridges, a few soldiers on guard, a trader with a laden pack horse on the trail, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the ridge trail, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao
File Muse đặt tên: `mc1258-n2-ngua-mong-co-1.mp4` · Ảnh khung đầu: `mc1258-n2-ngua-mong-co-canh-BG.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ra biên giới rồi. Nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ra biên giới rồi. Nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm; walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning on the ridge; in the background soldiers sharpen bamboo stakes, the trader leads his pack horse along the trail, mist rolls in the valley below; he walks beside the trader's laden pack horse, pats its neck, then counts on his fingers one, two, three with wide eyes; the trader never speaks; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE BG (keep IDENTICAL in every clip of this scene): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư counting three fingers beside the pack horse, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Chòi canh quân Trần" (ô chàm, Trần) 0.6–4s


## Clip 2 · cảnh BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ngua-mong-co-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-n2-ngua-mong-co-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Một con cưỡi, một con thồ, mệt thì đổi con khác. Em thì có mỗi đôi chân… không đổi được."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Một con cưỡi, một con thồ, mệt thì đổi con khác. Em thì có mỗi đôi chân, không đổi được." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning on the ridge; in the background soldiers sharpen bamboo stakes, the trader leads his pack horse along the trail, mist rolls in the valley below; he mimes riding, then carrying, then swapping, hopping from one foot to the other; then looks down at his own bare muddy feet and lifts one of them sadly; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. The previous clip ended on: Anh Tư counting three fingers beside the pack horse; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư looking down at his bare muddy feet, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ngua-mong-co-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-n2-ngua-mong-co-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ăn trên lưng ngựa, nghỉ trên lưng ngựa. Họ sống trên lưng ngựa còn nhiều hơn em sống trên mặt đất."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ăn trên lưng ngựa, nghỉ trên lưng ngựa. Họ sống trên lưng ngựa còn nhiều hơn em sống trên mặt đất." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning on the ridge; in the background soldiers sharpen bamboo stakes, the trader leads his pack horse along the trail, mist rolls in the valley below; he passes the pack horse again and eyes its back as if measuring it for a bed, then stamps the ground with his foot to test it; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. The previous clip ended on: Anh Tư looking down at his bare muddy feet; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư stamping the ground with his foot, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh BG · Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ngua-mong-co-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `mc1258-n2-ngua-mong-co-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cai đội bảo: ngựa nhanh mấy cũng phải lội sông. Sông này, người mình bơi từ bé… trừ em."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo: ngựa nhanh mấy cũng phải lội sông. Sông này, người mình bơi từ bé, trừ em." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: one continuous shot: medium, 50mm, Anh Tư stops at the edge of the ridge and points down at the river with confidence, then remembers, drops his hand and admits it to the camera with a sheepish face; then a slow crane up and backward, the bamboo watchtower as the foreground anchor, reveals the vast Thao river valley, the silver river winding between the ridges in layers of mist, Anh Tư tiny on the ridge; only Anh Tư speaks. Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. The previous clip ended on: Anh Tư stamping the ground with his foot; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the vast misty river valley, Anh Tư tiny on the ridge, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Mỗi lính Mông Cổ / dắt theo mấy con ngựa
```

Hook dự phòng:
```
Em có mỗi đôi chân / không đổi được
```

**Tiêu đề:**
```
Ngựa Mông Cổ | Mông Cổ 1258 tập nhỏ 2/10
```

**Mô tả và hashtag:**
```
Ra biên giới, Anh Tư nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa 🐎 Một con cưỡi, một con thồ, mệt thì đổi. Anh Tư có mỗi đôi chân, không đổi được. Cai đội bảo: ngựa nhanh mấy cũng phải lội sông… mà sông này người mình bơi từ bé. Trừ Anh Tư. Đây là tập nhỏ 2/10 của loạt Mông Cổ 1258. Bạn có biết ngựa Mông Cổ khác ngựa thường thế nào không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Tối nay 19h: tập 2 "Sửa khí giới cả nước" ⚒️
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi ngựa) "Kỵ binh Mông Cổ hay mang nhiều ngựa dự bị để thay khi đi xa; con số mỗi người mấy con thì sách ghi khác nhau."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Ngựa Mông Cổ | Mông Cổ 1258 tập nhỏ 2/10 #Shorts
```

**Mô tả:**
```
Ra biên giới, Anh Tư nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa 🐎 Một con cưỡi, một con thồ, mệt thì đổi. Anh Tư có mỗi đôi chân, không đổi được. Cai đội bảo: ngựa nhanh mấy cũng phải lội sông… mà sông này người mình bơi từ bé. Trừ Anh Tư. Tập nhỏ của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
ngựa mông cổ, kỵ binh mông cổ, biên giới nhà trần, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Mông Cổ 1258: ngựa mông cổ 🐎

Ra biên giới, Anh Tư nghe người buôn kể: lính Mông Cổ mỗi người dắt theo mấy con ngựa 🐎 Một con cưỡi, một con thồ, mệt thì đổi. Anh Tư có mỗi đôi chân, không đổi được. Cai đội bảo: ngựa nhanh mấy cũng phải lội sông… mà sông này người mình bơi từ bé. Trừ Anh Tư.

Bạn có biết ngựa Mông Cổ khác ngựa thường thế nào không? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-n2-ngua-mong-co.plan.txt mc1258-n2-ngua-mong-co.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Mỗi lính Mông Cổ / dắt theo mấy con ngựa
end: Tối nay 19h / Sửa khí giới cả nước →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-n2-ngua-mong-co-1.mp4 | Biên giới · cuối năm 1257
clip: mc1258-n2-ngua-mong-co-2.mp4 |  | chuyen=cat
clip: mc1258-n2-ngua-mong-co-3.mp4 |  | chuyen=cat
clip: mc1258-n2-ngua-mong-co-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Ra biên giới rồi. / Nghe người buôn kể: / lính Mông Cổ / mỗi người / dắt theo mấy con ngựa.
sub: 2 | 0.4-9.2 | Một con cưỡi, / một con thồ, / mệt thì đổi con khác. / Em thì có / mỗi đôi chân… / không đổi được.
sub: 3 | 0.4-9.2 | Ăn trên lưng ngựa, / nghỉ trên lưng ngựa. / Họ sống trên lưng ngựa / còn nhiều hơn / em sống / trên mặt đất.
sub: 4 | 0.4-9.2 | Cai đội bảo: / ngựa nhanh mấy / cũng phải lội sông. / Sông này, / người mình bơi từ bé… / trừ em.

chu: 1 | 0.6-4.0 | Chòi canh quân Trần | ly
```

