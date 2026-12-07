# Như Nguyệt 1077, ngoại truyện 4: Bơi như rái cá

**Loạt:** Như Nguyệt 1077, ngoại truyện 4/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt4-boi-nhu-rai-ca-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 4/6, có gắn link: **Sốt Làng Chài Xưa (~15%)**.
- **Mạch (Anh Tư đi dọc bến tới bếp cá, nói liền mạch):** gặp lại ông chài dạy bơi, cá nướng thơm cả bến (gieo) → khoe "giờ em bơi như rái cá, không còn như trâu nữa" (callback n2 học bơi, c9 "bơi như trâu") → lật: nhảy từ mũi thuyền, "tõm một cái, ướt cả bếp cá" → kho câu hài #10 (biến thể) "bạn tốt là người kéo em dậy… sau khi cười đủ lâu", bị bắt nướng lại.
- Clip 3, 4 khung đầu là khung cuối clip trước nhưng máy đổi sang góc đứng yên trên bờ (cú nhảy và cú kéo cần máy khóa), nếu Muse giữ máy lùi thì vẫn dùng được.
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** Cá nướng hoặc đĩa mì trộn, tay anh rưới sốt, chấm một miếng; chỉ khen thơm ngon.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ. Không nói công dụng của sốt; chỉ khen thơm, ngon.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT4 · Bến làng chài, bếp than nướng cá | Anh Tư | Về qua làng chài, gặp lại ông chài dạy em bơi hồi trước. Ông đang nướng cá, thơm lừng cả bến. |
| 2 | NT4 · Bến làng chài, bếp than nướng cá | Anh Tư | Ông hỏi: bơi được chưa? Em bảo: được rồi, giờ em bơi như rái cá. Không còn như trâu nữa. |
| 3 | NT4 · Bến làng chài, bếp than nướng cá | Anh Tư | Để chứng minh, em nhảy từ mũi thuyền. Rái cá thì lặn êm. Em thì… tõm một cái, ướt cả bếp cá. |
| 4 | NT4 · Bến làng chài, bếp than nướng cá | Anh Tư | Bạn tốt là người kéo em dậy… sau khi cười đủ lâu. Ông chài cười xong, kéo em lên, bắt nướng lại. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt4-boi-nhu-rai-ca-1.mp4 nn1077-nt4-boi-nhu-rai-ca-2.mp4 nn1077-nt4-boi-nhu-rai-ca-3.mp4
```

(ra `nn1077-nt4-boi-nhu-rai-ca-1-cuoi.png`, `nn1077-nt4-boi-nhu-rai-ca-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT4 · Bến làng chài, bếp than nướng cá** (clip 1): lưu thành `nn1077-nt4-boi-nhu-rai-ca-canh-NT4.png`
```
Cinematic warm late-afternoon shot of a small fishing wharf on a calm river, wooden boats tied to bamboo posts, nets drying on poles, an old white-haired fisherman grilling fish over a clay charcoal stove with fragrant smoke, adults only, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking down the bank toward him, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT4 · Bến làng chài, bếp than nướng cá
File Muse đặt tên: `nn1077-nt4-boi-nhu-rai-ca-1.mp4` · Ảnh khung đầu: `nn1077-nt4-boi-nhu-rai-ca-canh-NT4.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Về qua làng chài, gặp lại ông chài dạy em bơi hồi trước. Ông đang nướng cá, thơm lừng cả bến."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Về qua làng chài, gặp lại ông chài dạy em bơi hồi trước. Ông đang nướng cá, thơm lừng cả bến." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, warm late-afternoon light, while he walks along the wharf toward the old fisherman, talking to the camera like telling a friend; in the background a woman mends a net, a boat drifts by, smoke curls from the grill; medium shot, 50mm; he waves happily toward the old fisherman at the grill, then sniffs the smoke with closed eyes; only Anh Tư speaks, the fisherman never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. SCENE NT4 (keep IDENTICAL in every clip of this scene): a small fishing wharf on a calm river in spring 1077, warm late-afternoon light; wooden fishing boats tied to bamboo posts, nets drying on poles; on the bank an old fisherman with white hair, a brown shirt and rolled trousers grills fish on a bamboo grill over a clay charcoal stove, fragrant smoke rising; Anh Tư walks down the bank toward him. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the war, a fishing village on the river. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: lapping water, sizzling fish, a few birds, wooden boats knocking softly; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư sniffing the grill smoke, the fisherman behind him, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT4 · Bến làng chài, bếp than nướng cá · nối liền clip trước
File Muse đặt tên: `nn1077-nt4-boi-nhu-rai-ca-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt4-boi-nhu-rai-ca-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ông hỏi: bơi được chưa? Em bảo: được rồi, giờ em bơi như rái cá. Không còn như trâu nữa."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ông hỏi: bơi được chưa? Em bảo: được rồi, giờ em bơi như rái cá. Không còn như trâu nữa." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, warm late-afternoon light, while he walks along the wharf toward the old fisherman, talking to the camera like telling a friend; in the background a woman mends a net, a boat drifts by, smoke curls from the grill; he stops beside the fisherman, who looks him up and down; Anh Tư puffs out his chest and mimes a proud front-crawl swimming stroke on dry land; only Anh Tư speaks, the fisherman never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a small fishing wharf on a calm river in spring 1077, warm late-afternoon light; wooden fishing boats tied to bamboo posts, nets drying on poles; on the bank an old fisherman with white hair, a brown shirt and rolled trousers grills fish on a bamboo grill over a clay charcoal stove, fragrant smoke rising; Anh Tư walks down the bank toward him. The previous clip ended on: Anh Tư sniffing the grill smoke, the fisherman behind him; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the war, a fishing village on the river. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: lapping water, sizzling fish, a few birds, wooden boats knocking softly; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư miming a proud swimming stroke, chest out, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT4 · Bến làng chài, bếp than nướng cá · nối liền clip trước
File Muse đặt tên: `nn1077-nt4-boi-nhu-rai-ca-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt4-boi-nhu-rai-ca-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Để chứng minh, em nhảy từ mũi thuyền. Rái cá thì lặn êm. Em thì… tõm một cái, ướt cả bếp cá."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Để chứng minh, em nhảy từ mũi thuyền. Rái cá thì lặn êm. Em thì, tõm một cái, ướt cả bếp cá." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium-wide shot, 35mm, warm light, one continuous shot, locked camera on the bank: Anh Tư runs along a moored boat and jumps from its bow in a clumsy belly-flop; a big splash of water sweeps over the bank, the charcoal stove hisses into a puff of white steam and the old fisherman stands there soaked, still holding the grill; only Anh Tư speaks, his voice heard over the scene. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a small fishing wharf on a calm river in spring 1077, warm late-afternoon light; wooden fishing boats tied to bamboo posts, nets drying on poles; on the bank an old fisherman with white hair, a brown shirt and rolled trousers grills fish on a bamboo grill over a clay charcoal stove, fragrant smoke rising; Anh Tư walks down the bank toward him. The previous clip ended on: Anh Tư miming a proud swimming stroke, chest out; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the war, a fishing village on the river. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: lapping water, sizzling fish, a few birds, wooden boats knocking softly; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the soaked fisherman holding the grill, white steam over the stove, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT4 · Bến làng chài, bếp than nướng cá · nối liền clip trước
File Muse đặt tên: `nn1077-nt4-boi-nhu-rai-ca-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt4-boi-nhu-rai-ca-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Bạn tốt là người kéo em dậy… sau khi cười đủ lâu. Ông chài cười xong, kéo em lên, bắt nướng lại."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Bạn tốt là người kéo em dậy, sau khi cười đủ lâu. Ông chài cười xong, kéo em lên, bắt nướng lại." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, warm light, one continuous shot: the old fisherman bends over laughing silently, holding his belly, then holds out an oar; Anh Tư, dripping wet in the water by the bank, grabs it and is pulled up; the fisherman pushes the bamboo grill of fish into his hands; Anh Tư, wet and sheepish, looks at the camera; only Anh Tư speaks, the fisherman never speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a small fishing wharf on a calm river in spring 1077, warm late-afternoon light; wooden fishing boats tied to bamboo posts, nets drying on poles; on the bank an old fisherman with white hair, a brown shirt and rolled trousers grills fish on a bamboo grill over a clay charcoal stove, fragrant smoke rising; Anh Tư walks down the bank toward him. The previous clip ended on: the soaked fisherman holding the grill, white steam over the stove; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, spring 1077, after the war, a fishing village on the river. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: lapping water, sizzling fish, a few birds, wooden boats knocking softly; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: dripping Anh Tư holding the bamboo grill of fish, sheepish, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Giờ em bơi / như rái cá rồi!
```

Hook dự phòng:
```
Rái cá thì lặn êm / em thì… tõm một cái
```

**Tiêu đề:**
```
Bơi như rái cá | Như Nguyệt 1077 ngoại truyện 4/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Về qua làng chài, Anh Tư khoe với ông chài: giờ em bơi như rái cá rồi, không còn như trâu nữa 🐟 Để chứng minh, nhảy từ mũi thuyền… tõm một cái, ướt cả bếp cá. Cá nướng làng chài năm 1077, sốt chấm nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 4/6 của loạt Như Nguyệt 1077. Bạn bơi kiểu gì: rái cá, trâu, hay… cục đá? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi tập học bơi) "Anh Tư học bơi ở tập nhỏ 2 loạt Như Nguyệt 1077 nhé."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Bơi như rái cá | Như Nguyệt 1077 ngoại truyện 4/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Về qua làng chài, Anh Tư khoe với ông chài: giờ em bơi như rái cá rồi, không còn như trâu nữa 🐟 Để chứng minh, nhảy từ mũi thuyền… tõm một cái, ướt cả bếp cá. Cá nướng làng chài năm 1077, sốt chấm nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
sốt làng chài xưa, cá nướng, sốt chấm, làng chài, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: bơi như rái cá 🐟

Tiếp thị liên kết · Video AI tái hiện. Về qua làng chài, Anh Tư khoe với ông chài: giờ em bơi như rái cá rồi, không còn như trâu nữa 🐟 Để chứng minh, nhảy từ mũi thuyền… tõm một cái, ướt cả bếp cá. Cá nướng làng chài năm 1077, sốt chấm nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Bạn bơi kiểu gì: rái cá, trâu, hay… cục đá? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt4-boi-nhu-rai-ca.plan.txt nn1077-nt4-boi-nhu-rai-ca.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Giờ em bơi / như rái cá rồi!
end: Tập sau: / Được cái chân gà →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt4-boi-nhu-rai-ca-1.mp4 | Làng chài · mùa xuân 1077
clip: nn1077-nt4-boi-nhu-rai-ca-2.mp4 |  | chuyen=cat
clip: nn1077-nt4-boi-nhu-rai-ca-3.mp4 |  | chuyen=cat
clip: nn1077-nt4-boi-nhu-rai-ca-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Về qua làng chài, / gặp lại ông chài / dạy em bơi hồi trước. / Ông đang nướng cá, / thơm lừng / cả bến.
sub: 2 | 0.4-9.2 | Ông hỏi: / bơi được chưa? / Em bảo: được rồi, / giờ em bơi / như rái cá. / Không còn như trâu nữa.
sub: 3 | 0.4-9.2 | Để chứng minh, / em nhảy từ mũi thuyền. / Rái cá thì lặn êm. / Em thì… tõm một cái, / ướt cả bếp cá.
sub: 4 | 0.4-9.2 | Bạn tốt / là người kéo em dậy… / sau khi cười đủ lâu. / Ông chài cười xong, / kéo em lên, / bắt nướng lại.
```

