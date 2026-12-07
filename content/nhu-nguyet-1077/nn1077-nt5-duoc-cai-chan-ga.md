# Như Nguyệt 1077, ngoại truyện 5: Giữ sông cả mùa, được cái chân gà

**Loạt:** Như Nguyệt 1077, ngoại truyện 5/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt5-duoc-cai-chan-ga-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 5/6, có gắn link: **Chân gà Bà Tuyết (~11%)**.
- **Mạch (cỗ mừng ở sân đình, máy đẩy chậm, nói liền mạch):** chia phần theo công lao, "giữ sông cả mùa chắc phải được cái đùi gà" (gieo) → đũa gắp đầu, đùi, cánh đi qua trước mặt → lật: cả làng im lặng, một cái chân gà, "cụ bảo: chân chạy giỏi" (callback c7 chạy lùi, c8 "chuồng gà") → kho câu hài #18 "đúng thì em nhận, sai thì em cãi… cãi không lại cả làng thì em gặm chân gà", mà ngon thật.
- Chỉ người lớn ở mâm cỗ, không có trẻ em.
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** "Chân gà Anh Tư năm 1077 → chân gà bây giờ": bát chân gà thật trên bàn, tay anh gắp một cái, gật gù.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ. **Lịch sử:** quân Tống rút khỏi bờ bắc Như Nguyệt khoảng tháng 3/1077 sau khi giảng hòa; làng mở cỗ mừng là chi tiết dựng.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT5 · Cỗ mừng ở sân đình | Anh Tư | Giặc rút, làng làm cỗ mừng, chia phần theo công lao. Em giữ sông cả mùa… chắc phải được cái đùi gà. |
| 2 | NT5 · Cỗ mừng ở sân đình | Anh Tư | Cụ già nhất làng được cái đầu. Bác thợ cả được cái đùi to nhất. Bà hàng xóm được cánh. |
| 3 | NT5 · Cỗ mừng ở sân đình | Anh Tư | Đến lượt em, cả làng im lặng. Cụ gắp đặt vào bát em… một cái chân gà. Cụ bảo: chân chạy giỏi. |
| 4 | NT5 · Cỗ mừng ở sân đình | Anh Tư | Đúng thì em nhận. Sai thì em cãi. Cãi không lại cả làng… thì em gặm chân gà. Mà… ngon thật. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt5-duoc-cai-chan-ga-1.mp4 nn1077-nt5-duoc-cai-chan-ga-2.mp4 nn1077-nt5-duoc-cai-chan-ga-3.mp4
```

(ra `nn1077-nt5-duoc-cai-chan-ga-1-cuoi.png`, `nn1077-nt5-duoc-cai-chan-ga-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT5 · Cỗ mừng ở sân đình** (clip 1): lưu thành `nn1077-nt5-duoc-cai-chan-ga-canh-NT5.png`
```
Cinematic warm midday shot of the brick courtyard of a village communal hall with a curved tiled roof, adult villagers sitting on long straw mats around low wooden trays of a feast with whole boiled chickens, sticky rice and steaming soup, a white-bearded elder holding chopsticks, adults only, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, sitting down at the end of a tray, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT5 · Cỗ mừng ở sân đình
File Muse đặt tên: `nn1077-nt5-duoc-cai-chan-ga-1.mp4` · Ảnh khung đầu: `nn1077-nt5-duoc-cai-chan-ga-canh-NT5.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Giặc rút, làng làm cỗ mừng, chia phần theo công lao. Em giữ sông cả mùa… chắc phải được cái đùi gà."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Giặc rút, làng làm cỗ mừng, chia phần theo công lao. Em giữ sông cả mùa, chắc phải được cái đùi gà." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: slow push-in along the feast tray toward Anh Tư, 50mm, warm midday light, steam from the soup bowls, he talks to the camera like telling a friend; in the background villagers pour drinks, pass rice, laugh quietly; he sits down cross-legged at the tray rubbing his hands together, eyeing the big chicken leg with confidence; only Anh Tư speaks. Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. SCENE NT5 (keep IDENTICAL in every clip of this scene): the brick courtyard of a village communal hall (đình) with a curved tiled roof in spring 1077, warm midday light; adult villagers sit cross-legged on long straw mats around low wooden trays of a celebration feast: a whole boiled chicken on each tray, sticky rice, bowls of soup steaming; a white-bearded village elder in a brown robe holds chopsticks to share out the chicken; Anh Tư sits down at the end of one tray. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the Song army withdrew, a village celebration feast. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village chatter, laughter, chopsticks on bowls, a light folk tune; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư rubbing his hands, eyeing the chicken, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT5 · Cỗ mừng ở sân đình · nối liền clip trước
File Muse đặt tên: `nn1077-nt5-duoc-cai-chan-ga-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt5-duoc-cai-chan-ga-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cụ già nhất làng được cái đầu. Bác thợ cả được cái đùi to nhất. Bà hàng xóm được cánh."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cụ già nhất làng được cái đầu. Bác thợ cả được cái đùi to nhất. Bà hàng xóm được cánh." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: slow push-in along the feast tray toward Anh Tư, 50mm, warm midday light, steam from the soup bowls, he talks to the camera like telling a friend; in the background villagers pour drinks, pass rice, laugh quietly; the elder's chopsticks lift piece after piece and carry them past in front of Anh Tư to other bowls; his eyes follow every piece, his head turning a little more each time; only Anh Tư speaks, nobody else speaks. Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the brick courtyard of a village communal hall (đình) with a curved tiled roof in spring 1077, warm midday light; adult villagers sit cross-legged on long straw mats around low wooden trays of a celebration feast: a whole boiled chicken on each tray, sticky rice, bowls of soup steaming; a white-bearded village elder in a brown robe holds chopsticks to share out the chicken; Anh Tư sits down at the end of one tray. The previous clip ended on: Anh Tư rubbing his hands, eyeing the chicken; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the Song army withdrew, a village celebration feast. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village chatter, laughter, chopsticks on bowls, a light folk tune; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư's eyes following a chicken wing to another bowl, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT5 · Cỗ mừng ở sân đình · nối liền clip trước
File Muse đặt tên: `nn1077-nt5-duoc-cai-chan-ga-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt5-duoc-cai-chan-ga-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đến lượt em, cả làng im lặng. Cụ gắp đặt vào bát em… một cái chân gà. Cụ bảo: chân chạy giỏi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đến lượt em, cả làng im lặng. Cụ gắp đặt vào bát em, một cái chân gà. Cụ bảo: chân chạy giỏi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, warm light, one continuous shot: the whole tray falls silent and watches; the elder places one chicken foot into Anh Tư's bowl; insert: extreme close-up of the single chicken foot lying in the middle of the bowl; the villagers press their lips together holding in their laughter; only Anh Tư speaks. Insert, done right: a tight, real-scale close view of the one object that matters, sharp, everything else soft; the object keeps its shape, nothing morphs. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the brick courtyard of a village communal hall (đình) with a curved tiled roof in spring 1077, warm midday light; adult villagers sit cross-legged on long straw mats around low wooden trays of a celebration feast: a whole boiled chicken on each tray, sticky rice, bowls of soup steaming; a white-bearded village elder in a brown robe holds chopsticks to share out the chicken; Anh Tư sits down at the end of one tray. The previous clip ended on: Anh Tư's eyes following a chicken wing to another bowl; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the Song army withdrew, a village celebration feast. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village chatter, laughter, chopsticks on bowls, a light folk tune; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the villagers holding in laughter, Anh Tư staring into his bowl, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT5 · Cỗ mừng ở sân đình · nối liền clip trước
File Muse đặt tên: `nn1077-nt5-duoc-cai-chan-ga-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt5-duoc-cai-chan-ga-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đúng thì em nhận. Sai thì em cãi. Cãi không lại cả làng… thì em gặm chân gà. Mà… ngon thật."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đúng thì em nhận. Sai thì em cãi. Cãi không lại cả làng, thì em gặm chân gà. Mà, ngon thật." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium close-up, 50mm, warm light, one continuous shot: Anh Tư picks up the chicken foot with a sulky face, bites it, chews, and his sulk melts into pure delight; he nods to the camera; the villagers burst out laughing behind him; only Anh Tư speaks. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the brick courtyard of a village communal hall (đình) with a curved tiled roof in spring 1077, warm midday light; adult villagers sit cross-legged on long straw mats around low wooden trays of a celebration feast: a whole boiled chicken on each tray, sticky rice, bowls of soup steaming; a white-bearded village elder in a brown robe holds chopsticks to share out the chicken; Anh Tư sits down at the end of one tray. The previous clip ended on: the villagers holding in laughter, Anh Tư staring into his bowl; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the Song army withdrew, a village celebration feast. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village chatter, laughter, chopsticks on bowls, a light folk tune; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư chewing the chicken foot with delight, villagers laughing, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Giữ sông cả mùa / được… một cái chân gà
```

Hook dự phòng:
```
Cụ bảo: / chân chạy giỏi
```

**Tiêu đề:**
```
Giữ sông cả mùa, được cái chân gà | Như Nguyệt 1077 ngoại truyện 5/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Giặc rút, làng làm cỗ mừng chia phần theo công lao 🍗 Anh Tư giữ sông cả mùa, chắc mẩm được cái đùi gà… cả làng im lặng, cụ gắp cho đúng một cái chân gà: "chân chạy giỏi". Chân gà của Anh Tư năm 1077, chân gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 5/6 của loạt Như Nguyệt 1077. Đi cỗ, bạn hay được phần gì: đùi, cánh hay… chân? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi chân chạy giỏi) "Anh Tư từng chạy lùi ở tập 7 loạt Như Nguyệt nhé 😅"

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Giữ sông cả mùa, được cái chân gà | Như Nguyệt 1077 ngoại truyện 5/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Giặc rút, làng làm cỗ mừng chia phần theo công lao 🍗 Anh Tư giữ sông cả mùa, chắc mẩm được cái đùi gà… cả làng im lặng, cụ gắp cho đúng một cái chân gà: "chân chạy giỏi". Chân gà của Anh Tư năm 1077, chân gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
chân gà, chân gà bà tuyết, cỗ làng, đồ ăn vặt, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: giữ sông cả mùa, được cái chân gà 🍗

Tiếp thị liên kết · Video AI tái hiện. Giặc rút, làng làm cỗ mừng chia phần theo công lao 🍗 Anh Tư giữ sông cả mùa, chắc mẩm được cái đùi gà… cả làng im lặng, cụ gắp cho đúng một cái chân gà: "chân chạy giỏi". Chân gà của Anh Tư năm 1077, chân gà bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Đi cỗ, bạn hay được phần gì: đùi, cánh hay… chân? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt5-duoc-cai-chan-ga.plan.txt nn1077-nt5-duoc-cai-chan-ga.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Giữ sông cả mùa / được… một cái chân gà
end: Tập sau: / Kể chuyện bên bếp lửa →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt5-duoc-cai-chan-ga-1.mp4 | Sân đình · mùa xuân 1077
clip: nn1077-nt5-duoc-cai-chan-ga-2.mp4 |  | chuyen=cat
clip: nn1077-nt5-duoc-cai-chan-ga-3.mp4 |  | chuyen=cat
clip: nn1077-nt5-duoc-cai-chan-ga-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Giặc rút, / làng làm cỗ mừng, / chia phần theo công lao. / Em giữ sông cả mùa… / chắc phải được / cái đùi gà.
sub: 2 | 0.4-9.2 | Cụ già nhất làng / được cái đầu. / Bác thợ cả / được cái đùi to nhất. / Bà hàng xóm / được cánh.
sub: 3 | 0.4-9.2 | Đến lượt em, / cả làng im lặng. / Cụ gắp / đặt vào bát em… / một cái chân gà. / Cụ bảo: chân chạy giỏi.
sub: 4 | 0.4-9.2 | Đúng thì em nhận. / Sai thì em cãi. / Cãi không lại cả làng… / thì em gặm / chân gà. / Mà… ngon thật.
```

