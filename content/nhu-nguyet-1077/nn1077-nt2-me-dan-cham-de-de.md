# Như Nguyệt 1077, ngoại truyện 2: Mẹ dặn chấm dè dè

**Loạt:** Như Nguyệt 1077, ngoại truyện 2/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt2-me-dan-cham-de-de-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 2/6, có gắn link: **Muối tiêu lá chanh Tây Ninh (~14%)**.
- **Mạch (Anh Tư vừa đi dọc lũy giờ cơm vừa nói):** mẹ gói ống muối vừng, dặn chấm dè dè đủ cả mùa trận (gieo) → "dè dè… đến tối thì hết ống" → đi xin khắp đội: người cho nhúm muối, người cho cái lườm → kho câu hài #19 (biến thể): muối cai đội vơi một nửa, "ai lấy? em không biết. mà cơm em… mặn mặn"; callback n9 (nắm cơm).
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** "Muối vừng của mẹ Anh Tư → hũ muối nhà mình bây giờ": hũ muối thật, chấm một quả trứng luộc bóc vỏ hoặc nắm cơm.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ. **Đúng thời:** trong clip là muối vừng (vừng rang giã muối), món dân dã lâu đời; không đưa hồ tiêu hay lá chanh vào clip vì chưa chắc thời Lý đã phổ biến.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT2 · Dọc lũy bờ nam giờ cơm trưa | Anh Tư | Hôm đi lính, mẹ em gói cho một ống muối vừng rang. Mẹ dặn: chấm dè dè, đủ ăn cả mùa trận. |
| 2 | NT2 · Dọc lũy bờ nam giờ cơm trưa | Anh Tư | Ngày đầu, em chấm dè dè thật. Dè dè… đến tối thì hết ống. Muối vừng mẹ rang thơm quá thể. |
| 3 | NT2 · Dọc lũy bờ nam giờ cơm trưa | Anh Tư | Hôm sau, em cầm cơm đi xin khắp đội. Đứa thì cho một nhúm muối. Đứa thì cho… một cái lườm. |
| 4 | NT2 · Dọc lũy bờ nam giờ cơm trưa | Anh Tư | Hôm qua muối của cai đội tự nhiên vơi một nửa. Ai lấy? Em không biết. Mà cơm em… mặn mặn. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt2-me-dan-cham-de-de-1.mp4 nn1077-nt2-me-dan-cham-de-de-2.mp4 nn1077-nt2-me-dan-cham-de-de-3.mp4
```

(ra `nn1077-nt2-me-dan-cham-de-de-1-cuoi.png`, `nn1077-nt2-me-dan-cham-de-de-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT2 · Dọc lũy bờ nam giờ cơm trưa** (clip 1): lưu thành `nn1077-nt2-me-dan-cham-de-de-canh-NT2.png`
```
Cinematic midday shot along the top of a long earth rampart on a misty river bank with rows of sharpened bamboo fences, soldiers sitting in small groups eating rice balls from banana leaves, a gruff squad leader eating at the far end, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the rampart holding a small bamboo tube and a rice ball, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT2 · Dọc lũy bờ nam giờ cơm trưa
File Muse đặt tên: `nn1077-nt2-me-dan-cham-de-de-1.mp4` · Ảnh khung đầu: `nn1077-nt2-me-dan-cham-de-de-canh-NT2.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hôm đi lính, mẹ em gói cho một ống muối vừng rang. Mẹ dặn: chấm dè dè, đủ ăn cả mùa trận."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hôm đi lính, mẹ em gói cho một ống muối vừng rang. Mẹ dặn: chấm dè dè, đủ ăn cả mùa trận." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, soft midday light, while he walks along the rampart past the soldiers eating, talking to the camera like telling a friend; in the background soldiers pass rice balls, one mends a fence, steam rises from a small rice pot; medium shot, 50mm; he holds up the small bamboo tube of sesame salt with both hands like a treasure, then hugs it to his chest; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. SCENE NT2 (keep IDENTICAL in every clip of this scene): the top of the long earth rampart on the south bank of the Như Nguyệt river in winter 1076-1077 at midday, soft grey-white light, rows of sharpened bamboo fences; Lý soldiers sit in small groups along the rampart eating rice balls wrapped in banana leaves; the far bank is only pale mist; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet sits eating at the far end; Anh Tư walks along the rampart holding a small bamboo tube of roasted sesame salt and a rice ball. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1076-1077, the Lý defence line on the south bank of the Như Nguyệt river, a quiet midday. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: soldiers chatting softly, chewing, the river, wind in the bamboo; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư hugging the bamboo tube to his chest, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT2 · Dọc lũy bờ nam giờ cơm trưa · nối liền clip trước
File Muse đặt tên: `nn1077-nt2-me-dan-cham-de-de-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt2-me-dan-cham-de-de-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ngày đầu, em chấm dè dè thật. Dè dè… đến tối thì hết ống. Muối vừng mẹ rang thơm quá thể."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ngày đầu, em chấm dè dè thật. Dè dè, đến tối thì hết ống. Muối vừng mẹ rang thơm quá thể." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, soft midday light, while he walks along the rampart past the soldiers eating, talking to the camera like telling a friend; in the background soldiers pass rice balls, one mends a fence, steam rises from a small rice pot; he dabs the rice ball into the tube very carefully, takes a bite, then another dab, then tips the tube upside down over the rice and taps its bottom, empty, and sniffs the tube with a blissful face; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in winter 1076-1077 at midday, soft grey-white light, rows of sharpened bamboo fences; Lý soldiers sit in small groups along the rampart eating rice balls wrapped in banana leaves; the far bank is only pale mist; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet sits eating at the far end; Anh Tư walks along the rampart holding a small bamboo tube of roasted sesame salt and a rice ball. The previous clip ended on: Anh Tư hugging the bamboo tube to his chest; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1076-1077, the Lý defence line on the south bank of the Như Nguyệt river, a quiet midday. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: soldiers chatting softly, chewing, the river, wind in the bamboo; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư sniffing the empty tube blissfully, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT2 · Dọc lũy bờ nam giờ cơm trưa · nối liền clip trước
File Muse đặt tên: `nn1077-nt2-me-dan-cham-de-de-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt2-me-dan-cham-de-de-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hôm sau, em cầm cơm đi xin khắp đội. Đứa thì cho một nhúm muối. Đứa thì cho… một cái lườm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hôm sau, em cầm cơm đi xin khắp đội. Đứa thì cho một nhúm muối. Đứa thì cho, một cái lườm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, soft midday light, while he walks along the rampart past the soldiers eating, talking to the camera like telling a friend; in the background soldiers pass rice balls, one mends a fence, steam rises from a small rice pot; he holds out his plain rice ball to each seated soldier in turn as he walks: one sprinkles a tiny pinch of salt on it, the next only gives him a long flat stare; only Anh Tư speaks, the soldiers never speak. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in winter 1076-1077 at midday, soft grey-white light, rows of sharpened bamboo fences; Lý soldiers sit in small groups along the rampart eating rice balls wrapped in banana leaves; the far bank is only pale mist; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet sits eating at the far end; Anh Tư walks along the rampart holding a small bamboo tube of roasted sesame salt and a rice ball. The previous clip ended on: Anh Tư sniffing the empty tube blissfully; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1076-1077, the Lý defence line on the south bank of the Như Nguyệt river, a quiet midday. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: soldiers chatting softly, chewing, the river, wind in the bamboo; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư backing away from a soldier's flat stare, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT2 · Dọc lũy bờ nam giờ cơm trưa · nối liền clip trước
File Muse đặt tên: `nn1077-nt2-me-dan-cham-de-de-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt2-me-dan-cham-de-de-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hôm qua muối của cai đội tự nhiên vơi một nửa. Ai lấy? Em không biết. Mà cơm em… mặn mặn."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hôm qua muối của cai đội tự nhiên vơi một nửa. Ai lấy? Em không biết. Mà cơm em, mặn mặn." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, soft midday light, while he walks along the rampart past the soldiers eating, talking to the camera like telling a friend; in the background soldiers pass rice balls, one mends a fence, steam rises from a small rice pot; behind him, softly out of focus, the squad leader frowns and shakes his own salt tube, half empty; Anh Tư in the foreground keeps walking, chewing his rice ball with a perfectly innocent face, then glances at the camera; focus racks from the squad leader to Anh Tư; only Anh Tư speaks, the squad leader never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from one named plane to the other, one plane going soft as the other comes sharp; nothing morphs. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in winter 1076-1077 at midday, soft grey-white light, rows of sharpened bamboo fences; Lý soldiers sit in small groups along the rampart eating rice balls wrapped in banana leaves; the far bank is only pale mist; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet sits eating at the far end; Anh Tư walks along the rampart holding a small bamboo tube of roasted sesame salt and a rice ball. The previous clip ended on: Anh Tư backing away from a soldier's flat stare; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1076-1077, the Lý defence line on the south bank of the Như Nguyệt river, a quiet midday. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: soldiers chatting softly, chewing, the river, wind in the bamboo; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư chewing with an innocent face, the squad leader blurred behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Mẹ dặn chấm dè dè… / em dè đến tối
```

Hook dự phòng:
```
Chấm dè dè… / đến tối thì hết ống
```

**Tiêu đề:**
```
Mẹ dặn chấm dè dè | Như Nguyệt 1077 ngoại truyện 2/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Đi lính, mẹ gói cho Anh Tư một ống muối vừng rang, dặn chấm dè dè đủ cả mùa trận 🧂 Ngày đầu chấm dè dè thật… dè đến tối thì hết ống. Hôm sau muối của cai đội tự nhiên vơi một nửa. Muối vừng của mẹ Anh Tư, hũ muối nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 2/6 của loạt Như Nguyệt 1077. Món chấm "thần thánh" của mẹ bạn là món gì? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi thời Lý có muối tiêu không) "Trong video Anh Tư dùng muối vừng cho chắc đúng thời; muối tiêu lá chanh là món nhà mình bây giờ ở đoạn cuối."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Mẹ dặn chấm dè dè | Như Nguyệt 1077 ngoại truyện 2/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Đi lính, mẹ gói cho Anh Tư một ống muối vừng rang, dặn chấm dè dè đủ cả mùa trận 🧂 Ngày đầu chấm dè dè thật… dè đến tối thì hết ống. Hôm sau muối của cai đội tự nhiên vơi một nửa. Muối vừng của mẹ Anh Tư, hũ muối nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
muối tiêu lá chanh, muối tây ninh, muối vừng, món chấm, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: mẹ dặn chấm dè dè 🧂

Tiếp thị liên kết · Video AI tái hiện. Đi lính, mẹ gói cho Anh Tư một ống muối vừng rang, dặn chấm dè dè đủ cả mùa trận 🧂 Ngày đầu chấm dè dè thật… dè đến tối thì hết ống. Hôm sau muối của cai đội tự nhiên vơi một nửa. Muối vừng của mẹ Anh Tư, hũ muối nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Món chấm "thần thánh" của mẹ bạn là món gì? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt2-me-dan-cham-de-de.plan.txt nn1077-nt2-me-dan-cham-de-de.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Mẹ dặn chấm dè dè… / em dè đến tối
end: Tập sau: / Đêm dài nhất năm →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt2-me-dan-cham-de-de-1.mp4 | Lũy Như Nguyệt · mùa đông 1076
clip: nn1077-nt2-me-dan-cham-de-de-2.mp4 |  | chuyen=cat
clip: nn1077-nt2-me-dan-cham-de-de-3.mp4 |  | chuyen=cat
clip: nn1077-nt2-me-dan-cham-de-de-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Hôm đi lính, / mẹ em gói cho / một ống muối vừng rang. / Mẹ dặn: chấm dè dè, / đủ ăn / cả mùa trận.
sub: 2 | 0.4-9.2 | Ngày đầu, / em chấm dè dè thật. / Dè dè… / đến tối thì hết ống. / Muối vừng mẹ rang / thơm quá thể.
sub: 3 | 0.4-9.2 | Hôm sau, em cầm cơm / đi xin khắp đội. / Đứa thì cho / một nhúm muối. / Đứa thì cho… / một cái lườm.
sub: 4 | 0.4-9.2 | Hôm qua / muối của cai đội / tự nhiên vơi một nửa. / Ai lấy? / Em không biết. / Mà cơm em… mặn mặn.
```

