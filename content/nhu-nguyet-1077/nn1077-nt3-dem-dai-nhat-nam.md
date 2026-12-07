# Như Nguyệt 1077, ngoại truyện 3: Đêm dài nhất năm

**Loạt:** Như Nguyệt 1077, ngoại truyện 3/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt3-dem-dai-nhat-nam-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 3/6, có gắn link: **Khô gà (anh kiểm tra % trong app)**.
- **Mạch (một đêm gác bên lửa, máy trôi quanh Anh Tư, nói liền mạch):** đêm dài nhất năm, gác một bằng hai, mang theo miếng thịt khô (gieo) → nướng thơm cả bờ sông, "sợ hổ… à không, sợ cai đội ngửi thấy" → lật: tiếng ho sau lưng, "hổ không biết ho, cai đội thì ho rất to" → kho câu hài #6 (biến thể) "hạnh phúc đơn giản lắm: miếng thịt nướng, không ai giành", và em được đúng một nửa; callback n8 (gác lũy).
- Bối cảnh tháng Chạp 1076, khi đắp lũy, **bên kia sông còn vắng** (chưa có trại Tống), nên không có chữ chú thích phe.
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** "Thịt khô của lính năm 1077 → khô gà bây giờ": đĩa khô gà thật, tay anh xé một sợi, bên cạnh ấm trà nóng.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ. **Lịch:** Đông chí là đêm dài nhất năm ở Bắc bán cầu; quân Tống đến bờ bắc Như Nguyệt khoảng đầu năm 1077, nên đêm Đông chí 1076 lũy còn yên.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng | Anh Tư | Đêm nay là đêm dài nhất năm. Gác một đêm bằng gác hai đêm. Em mang theo một miếng thịt khô. |
| 2 | NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng | Anh Tư | Nướng lên thơm cả bờ sông. Em sợ hổ ngửi thấy… à không, em sợ cai đội ngửi thấy. |
| 3 | NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng | Anh Tư | Vừa cắn miếng đầu, có tiếng ho sau lưng. Hổ thì không biết ho. Cai đội… thì ho rất to. |
| 4 | NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng | Anh Tư | Hạnh phúc đơn giản lắm: miếng thịt nướng, không ai giành. Đêm dài nhất năm… em được đúng một nửa. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt3-dem-dai-nhat-nam-1.mp4 nn1077-nt3-dem-dai-nhat-nam-2.mp4 nn1077-nt3-dem-dai-nhat-nam-3.mp4
```

(ra `nn1077-nt3-dem-dai-nhat-nam-1-cuoi.png`, `nn1077-nt3-dem-dai-nhat-nam-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng** (clip 1): lưu thành `nn1077-nt3-dem-dai-nhat-nam-canh-NT3.png`
```
Cinematic night shot on top of a long earth rampart by a dark empty river, reeds and a starry cold sky on the far bank, a small guard fire in a ring of stones beside a bamboo fence, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, on watch alone beside the fire with a spear leaning next to him, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng
File Muse đặt tên: `nn1077-nt3-dem-dai-nhat-nam-1.mp4` · Ảnh khung đầu: `nn1077-nt3-dem-dai-nhat-nam-canh-NT3.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đêm nay là đêm dài nhất năm. Gác một đêm bằng gác hai đêm. Em mang theo một miếng thịt khô."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đêm nay là đêm dài nhất năm. Gác một đêm bằng gác hai đêm. Em mang theo một miếng thịt khô." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around him at night, 35mm, low-key firelight from the small guard fire as the one warm pool of light, deep shadow around, while he talks to the camera in a hushed voice like sharing a secret; medium shot, 50mm; he glances left and right into the dark, then slowly pulls a strip of dried meat out of his jacket and shows it to the camera with a sly grin; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. SCENE NT3 (keep IDENTICAL in every clip of this scene): night on top of the newly built earth rampart on the south bank of the Như Nguyệt river in the last month of 1076, before any enemy has come: the far bank is dark and EMPTY, only reeds and a cold sky with stars; a small guard fire in a ring of stones beside a bamboo fence; Anh Tư on watch alone with a spear leaning beside him. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, the last month of 1076, the winter solstice night, the Lý rampart on the Như Nguyệt river before the Song army arrived. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, crickets, the river, a cold wind, an owl far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư showing the strip of dried meat with a sly grin, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng · nối liền clip trước
File Muse đặt tên: `nn1077-nt3-dem-dai-nhat-nam-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt3-dem-dai-nhat-nam-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nướng lên thơm cả bờ sông. Em sợ hổ ngửi thấy… à không, em sợ cai đội ngửi thấy."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nướng lên thơm cả bờ sông. Em sợ hổ ngửi thấy, à không, em sợ cai đội ngửi thấy." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around him at night, 35mm, low-key firelight from the small guard fire as the one warm pool of light, deep shadow around, while he talks to the camera in a hushed voice like sharing a secret; he crouches and holds the meat on a bamboo skewer over the fire, a thin smoke rising, small embers; then he waves the smoke away with his free hand toward the river, glancing nervously behind him; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): night on top of the newly built earth rampart on the south bank of the Như Nguyệt river in the last month of 1076, before any enemy has come: the far bank is dark and EMPTY, only reeds and a cold sky with stars; a small guard fire in a ring of stones beside a bamboo fence; Anh Tư on watch alone with a spear leaning beside him. The previous clip ended on: Anh Tư showing the strip of dried meat with a sly grin; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, the last month of 1076, the winter solstice night, the Lý rampart on the Như Nguyệt river before the Song army arrived. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, crickets, the river, a cold wind, an owl far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư crouched by the fire, waving the smoke away, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng · nối liền clip trước
File Muse đặt tên: `nn1077-nt3-dem-dai-nhat-nam-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt3-dem-dai-nhat-nam-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Vừa cắn miếng đầu, có tiếng ho sau lưng. Hổ thì không biết ho. Cai đội… thì ho rất to."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Vừa cắn miếng đầu, có tiếng ho sau lưng. Hổ thì không biết ho. Cai đội, thì ho rất to." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around him at night, 35mm, low-key firelight from the small guard fire as the one warm pool of light, deep shadow around, while he talks to the camera in a hushed voice like sharing a secret; he takes the first bite and freezes mid-chew, eyes wide; behind him the squad leader steps into the firelight, arms crossed, and clears his throat loudly; Anh Tư does not turn round, only his eyes move; only Anh Tư speaks, the squad leader never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): night on top of the newly built earth rampart on the south bank of the Như Nguyệt river in the last month of 1076, before any enemy has come: the far bank is dark and EMPTY, only reeds and a cold sky with stars; a small guard fire in a ring of stones beside a bamboo fence; Anh Tư on watch alone with a spear leaning beside him. The previous clip ended on: Anh Tư crouched by the fire, waving the smoke away; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, the last month of 1076, the winter solstice night, the Lý rampart on the Như Nguyệt river before the Song army arrived. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, crickets, the river, a cold wind, an owl far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư frozen mid-bite, the squad leader arms crossed behind him, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT3 · Đêm gác trên lũy tháng Chạp, bên sông còn vắng · nối liền clip trước
File Muse đặt tên: `nn1077-nt3-dem-dai-nhat-nam-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt3-dem-dai-nhat-nam-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hạnh phúc đơn giản lắm: miếng thịt nướng, không ai giành. Đêm dài nhất năm… em được đúng một nửa."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hạnh phúc đơn giản lắm: miếng thịt nướng, không ai giành. Đêm dài nhất năm, em được đúng một nửa." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around him at night, 35mm, low-key firelight from the small guard fire as the one warm pool of light, deep shadow around, while he talks to the camera in a hushed voice like sharing a secret; the two sit side by side by the small fire, the squad leader chewing contentedly on the bigger half; Anh Tư holds up his tiny half to the camera with a resigned smile; slow push-in; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): night on top of the newly built earth rampart on the south bank of the Như Nguyệt river in the last month of 1076, before any enemy has come: the far bank is dark and EMPTY, only reeds and a cold sky with stars; a small guard fire in a ring of stones beside a bamboo fence; Anh Tư on watch alone with a spear leaning beside him. The previous clip ended on: Anh Tư frozen mid-bite, the squad leader arms crossed behind him; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, the last month of 1076, the winter solstice night, the Lý rampart on the Như Nguyệt river before the Song army arrived. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, crickets, the river, a cold wind, an owl far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư holding up the tiny half by the fire, the squad leader chewing beside him, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Đêm dài nhất năm / và miếng thịt khô
```

Hook dự phòng:
```
Hổ thì không biết ho / cai đội thì ho rất to
```

**Tiêu đề:**
```
Đêm dài nhất năm | Như Nguyệt 1077 ngoại truyện 3/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Đêm Đông chí, đêm dài nhất năm: gác một đêm bằng gác hai đêm 🌙 Anh Tư lén nướng miếng thịt khô, sợ hổ ngửi thấy… à không, sợ cai đội ngửi thấy. Vừa cắn miếng đầu thì có tiếng ho sau lưng. Thịt khô của lính năm 1077, khô gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 3/6 của loạt Như Nguyệt 1077. Đêm dài nhất năm, bạn thèm ăn món gì nhất? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi Đông chí) "Năm nay Đông chí rơi vào khoảng 21–22/12, đêm dài nhất năm ở nước mình."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Đêm dài nhất năm | Như Nguyệt 1077 ngoại truyện 3/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Đêm Đông chí, đêm dài nhất năm: gác một đêm bằng gác hai đêm 🌙 Anh Tư lén nướng miếng thịt khô, sợ hổ ngửi thấy… à không, sợ cai đội ngửi thấy. Vừa cắn miếng đầu thì có tiếng ho sau lưng. Thịt khô của lính năm 1077, khô gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
khô gà, đông chí, đêm dài nhất năm, đồ ăn vặt, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: đêm dài nhất năm 🌙

Tiếp thị liên kết · Video AI tái hiện. Đêm Đông chí, đêm dài nhất năm: gác một đêm bằng gác hai đêm 🌙 Anh Tư lén nướng miếng thịt khô, sợ hổ ngửi thấy… à không, sợ cai đội ngửi thấy. Vừa cắn miếng đầu thì có tiếng ho sau lưng. Thịt khô của lính năm 1077, khô gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Đêm dài nhất năm, bạn thèm ăn món gì nhất? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt3-dem-dai-nhat-nam.plan.txt nn1077-nt3-dem-dai-nhat-nam.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Đêm dài nhất năm / và miếng thịt khô
end: Tập sau: / Bơi như rái cá →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt3-dem-dai-nhat-nam-1.mp4 | Lũy Như Nguyệt · đêm Đông chí 1076
clip: nn1077-nt3-dem-dai-nhat-nam-2.mp4 |  | chuyen=cat
clip: nn1077-nt3-dem-dai-nhat-nam-3.mp4 |  | chuyen=cat
clip: nn1077-nt3-dem-dai-nhat-nam-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Đêm nay / là đêm dài nhất năm. / Gác một đêm / bằng gác hai đêm. / Em mang theo / một miếng thịt khô.
sub: 2 | 0.4-9.2 | Nướng lên / thơm cả bờ sông. / Em sợ hổ ngửi thấy… / à không, / em sợ cai đội / ngửi thấy.
sub: 3 | 0.4-9.2 | Vừa cắn miếng đầu, / có tiếng ho sau lưng. / Hổ thì không biết ho. / Cai đội… / thì ho rất to.
sub: 4 | 0.4-9.2 | Hạnh phúc đơn giản lắm: / miếng thịt nướng, / không ai giành. / Đêm dài nhất năm… / em được đúng một nửa.
```

