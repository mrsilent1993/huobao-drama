# Như Nguyệt 1077, ngoại truyện 1: Đi lính để xây chuồng lợn

**Loạt:** Như Nguyệt 1077, ngoại truyện 1/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt1-di-linh-xay-chuong-lon-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 1/6, có gắn link: **Heo đất Bát Tràng (~11%)**.
- **Mạch (Anh Tư đi dọc đường làng ra chợ Tết, nói liền mạch):** được thưởng mấy đồng, bỏ ống tre để dành xây chuồng lợn (gieo) → kho câu hài #3 "đi lính vì đam mê… đam mê nuôi lợn", nhìn chuồng lợn hàng xóm như nhìn cung điện; callback n7 nhặt đá về xây chuồng → nhịn quà, nhịn bánh đa, lắc ống tre cho đỡ thèm → lật: chẻ ống chỉ đủ mua một con lợn đất nung, "không ăn cám mà ăn hết tiền em".
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** "Lợn đất của Anh Tư năm 1077 → lợn đất nhà mình bây giờ": heo đất Bát Tràng thật trên bàn, tay anh thả một đồng xu vào, nghe keng.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ chuyện Anh Tư. **Đúng thời:** đồ đất nung thời Lý phổ biến; ống tre để dành tiền là đồ dân gian; tiền đồng thời Lý có lưu hành. Trong clip là lợn đất nung mộc, không phải heo đất kiểu bây giờ.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT1 · Đường làng cuối năm dẫn ra chợ Tết | Anh Tư | Giặc rút rồi, em được thưởng mấy đồng tiền. Em bỏ cả vào ống tre, để dành xây cái chuồng lợn. |
| 2 | NT1 · Đường làng cuối năm dẫn ra chợ Tết | Anh Tư | Em đi lính vì đam mê… đam mê nuôi lợn. Đá giặc ném em còn định nhặt về xây chuồng cơ mà. |
| 3 | NT1 · Đường làng cuối năm dẫn ra chợ Tết | Anh Tư | Cả mùa đông em nhịn quà, nhịn cả bánh đa. Tối nào cũng lắc ống tre nghe leng keng cho đỡ thèm. |
| 4 | NT1 · Đường làng cuối năm dẫn ra chợ Tết | Anh Tư | Cuối Chạp chẻ ống ra, đủ mua đúng một con lợn… lợn đất nung. Không ăn cám, mà ăn hết tiền em. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt1-di-linh-xay-chuong-lon-1.mp4 nn1077-nt1-di-linh-xay-chuong-lon-2.mp4 nn1077-nt1-di-linh-xay-chuong-lon-3.mp4
```

(ra `nn1077-nt1-di-linh-xay-chuong-lon-1-cuoi.png`, `nn1077-nt1-di-linh-xay-chuong-lon-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT1 · Đường làng cuối năm dẫn ra chợ Tết** (clip 1): lưu thành `nn1077-nt1-di-linh-xay-chuong-lon-canh-NT1.png`
```
Cinematic golden-afternoon shot of an earthen village path between bamboo hedges and thatched houses, a mud-and-bamboo pigsty with two fat black pigs, a roadside stall of round rice crackers drying on bamboo racks, a busy year-end pottery market far at the end of the path, adults only, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the path holding a short bamboo money tube, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT1 · Đường làng cuối năm dẫn ra chợ Tết
File Muse đặt tên: `nn1077-nt1-di-linh-xay-chuong-lon-1.mp4` · Ảnh khung đầu: `nn1077-nt1-di-linh-xay-chuong-lon-canh-NT1.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Giặc rút rồi, em được thưởng mấy đồng tiền. Em bỏ cả vào ống tre, để dành xây cái chuồng lợn."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Giặc rút rồi, em được thưởng mấy đồng tiền. Em bỏ cả vào ống tre, để dành xây cái chuồng lợn." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, golden afternoon, while he walks along the village path with his bamboo money tube, talking to the camera like telling a friend; in the background villagers carry baskets, a woman sweeps a yard, smoke rises from a kitchen roof; medium shot, 50mm; he drops three bronze coins one by one into the slot of the bamboo tube, then shakes it by his ear and smiles at the jingle; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. SCENE NT1 (keep IDENTICAL in every clip of this scene): an earthen village path in the Red River delta at the end of the year 1077, soft golden afternoon, bamboo hedges, thatched houses, a neighbour's pigsty of bamboo and mud with two fat black pigs, a small roadside stall selling round rice crackers (bánh đa) drying on bamboo racks, and at the end of the path a busy year-end market with pottery stalls; Anh Tư, back home from the war, walks along the path holding a short bamboo money tube. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, late 1077, after the war, a village in the Red River delta at the end of the year. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village birds, a rooster far away, pigs grunting, market chatter far ahead, light folk flute; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư shaking the bamboo tube by his ear, smiling, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT1 · Đường làng cuối năm dẫn ra chợ Tết · nối liền clip trước
File Muse đặt tên: `nn1077-nt1-di-linh-xay-chuong-lon-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt1-di-linh-xay-chuong-lon-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Em đi lính vì đam mê… đam mê nuôi lợn. Đá giặc ném em còn định nhặt về xây chuồng cơ mà."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Em đi lính vì đam mê, đam mê nuôi lợn. Đá giặc ném em còn định nhặt về xây chuồng cơ mà." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, golden afternoon, while he walks along the village path with his bamboo money tube, talking to the camera like telling a friend; in the background villagers carry baskets, a woman sweeps a yard, smoke rises from a kitchen roof; he slows down beside the neighbour's pigsty and gazes at it with dreamy admiration as if it were a palace, hand on the bamboo rail, while a fat black pig grunts back at him; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): an earthen village path in the Red River delta at the end of the year 1077, soft golden afternoon, bamboo hedges, thatched houses, a neighbour's pigsty of bamboo and mud with two fat black pigs, a small roadside stall selling round rice crackers (bánh đa) drying on bamboo racks, and at the end of the path a busy year-end market with pottery stalls; Anh Tư, back home from the war, walks along the path holding a short bamboo money tube. The previous clip ended on: Anh Tư shaking the bamboo tube by his ear, smiling; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, late 1077, after the war, a village in the Red River delta at the end of the year. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village birds, a rooster far away, pigs grunting, market chatter far ahead, light folk flute; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư gazing dreamily at the pigsty, a pig grunting at him, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT1 · Đường làng cuối năm dẫn ra chợ Tết · nối liền clip trước
File Muse đặt tên: `nn1077-nt1-di-linh-xay-chuong-lon-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt1-di-linh-xay-chuong-lon-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cả mùa đông em nhịn quà, nhịn cả bánh đa. Tối nào cũng lắc ống tre nghe leng keng cho đỡ thèm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cả mùa đông em nhịn quà, nhịn cả bánh đa. Tối nào cũng lắc ống tre nghe leng keng cho đỡ thèm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, golden afternoon, while he walks along the village path with his bamboo money tube, talking to the camera like telling a friend; in the background villagers carry baskets, a woman sweeps a yard, smoke rises from a kitchen roof; he passes the rice-cracker stall, slows, swallows hard staring at the round crackers, then turns his face away with effort, presses the bamboo tube to his ear and shakes it for comfort; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): an earthen village path in the Red River delta at the end of the year 1077, soft golden afternoon, bamboo hedges, thatched houses, a neighbour's pigsty of bamboo and mud with two fat black pigs, a small roadside stall selling round rice crackers (bánh đa) drying on bamboo racks, and at the end of the path a busy year-end market with pottery stalls; Anh Tư, back home from the war, walks along the path holding a short bamboo money tube. The previous clip ended on: Anh Tư gazing dreamily at the pigsty, a pig grunting at him; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, late 1077, after the war, a village in the Red River delta at the end of the year. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village birds, a rooster far away, pigs grunting, market chatter far ahead, light folk flute; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking away from the cracker stall, tube pressed to his ear, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT1 · Đường làng cuối năm dẫn ra chợ Tết · nối liền clip trước
File Muse đặt tên: `nn1077-nt1-di-linh-xay-chuong-lon-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt1-di-linh-xay-chuong-lon-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cuối Chạp chẻ ống ra, đủ mua đúng một con lợn… lợn đất nung. Không ăn cám, mà ăn hết tiền em."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cuối Chạp chẻ ống ra, đủ mua đúng một con lợn, lợn đất nung. Không ăn cám, mà ăn hết tiền em." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, golden afternoon, one continuous shot: Anh Tư stands at a pottery stall at the year-end market, the split bamboo tube in one hand; he lifts up a tiny unglazed brown terracotta pig the size of his palm, looks at it, then at the camera with a crumpled face; a comic snap zoom on his face at the last word; adults only around him; only Anh Tư speaks. Comic snap zoom: a fast optical punch-in on the face in under a second, then a hard hold; camera body does not travel. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): an earthen village path in the Red River delta at the end of the year 1077, soft golden afternoon, bamboo hedges, thatched houses, a neighbour's pigsty of bamboo and mud with two fat black pigs, a small roadside stall selling round rice crackers (bánh đa) drying on bamboo racks, and at the end of the path a busy year-end market with pottery stalls; Anh Tư, back home from the war, walks along the path holding a short bamboo money tube. The previous clip ended on: Anh Tư walking away from the cracker stall, tube pressed to his ear; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, late 1077, after the war, a village in the Red River delta at the end of the year. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: village birds, a rooster far away, pigs grunting, market chatter far ahead, light folk flute; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư holding a tiny terracotta pig, face crumpled, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Đi lính / để xây chuồng lợn
```

Hook dự phòng:
```
Đam mê đi lính… / đam mê nuôi lợn
```

**Tiêu đề:**
```
Đi lính để xây chuồng lợn | Như Nguyệt 1077 ngoại truyện 1/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Giặc rút, Anh Tư được thưởng mấy đồng, bỏ cả vào ống tre để dành xây chuồng lợn 🐷 Nhịn quà cả mùa đông, cuối Chạp chẻ ống ra… đủ mua đúng một con lợn đất nung. Lợn đất của Anh Tư năm 1077, lợn đất nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 1/6 của loạt Như Nguyệt 1077. Hồi bé bạn có nuôi lợn đất không, đập ra được bao nhiêu? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi thời Lý có lợn đất không) "Đồ đất nung thời Lý rất phổ biến; con lợn trong video là đất nung mộc, dựng theo tinh thần thời đó, không phải hiện vật cụ thể."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Đi lính để xây chuồng lợn | Như Nguyệt 1077 ngoại truyện 1/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Giặc rút, Anh Tư được thưởng mấy đồng, bỏ cả vào ống tre để dành xây chuồng lợn 🐷 Nhịn quà cả mùa đông, cuối Chạp chẻ ống ra… đủ mua đúng một con lợn đất nung. Lợn đất của Anh Tư năm 1077, lợn đất nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
heo đất, lợn đất bát tràng, tiết kiệm, ống tre, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: đi lính để xây chuồng lợn 🐷

Tiếp thị liên kết · Video AI tái hiện. Giặc rút, Anh Tư được thưởng mấy đồng, bỏ cả vào ống tre để dành xây chuồng lợn 🐷 Nhịn quà cả mùa đông, cuối Chạp chẻ ống ra… đủ mua đúng một con lợn đất nung. Lợn đất của Anh Tư năm 1077, lợn đất nhà mình bây giờ ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Hồi bé bạn có nuôi lợn đất không, đập ra được bao nhiêu? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt1-di-linh-xay-chuong-lon.plan.txt nn1077-nt1-di-linh-xay-chuong-lon.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Đi lính / để xây chuồng lợn
end: Tập sau: / Mẹ dặn chấm dè dè →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt1-di-linh-xay-chuong-lon-1.mp4 | Làng quê · cuối năm 1077
clip: nn1077-nt1-di-linh-xay-chuong-lon-2.mp4 |  | chuyen=cat
clip: nn1077-nt1-di-linh-xay-chuong-lon-3.mp4 |  | chuyen=cat
clip: nn1077-nt1-di-linh-xay-chuong-lon-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Giặc rút rồi, / em được thưởng / mấy đồng tiền. / Em bỏ cả vào ống tre, / để dành / xây cái chuồng lợn.
sub: 2 | 0.4-9.2 | Em đi lính / vì đam mê… / đam mê nuôi lợn. / Đá giặc ném / em còn định nhặt về / xây chuồng cơ mà.
sub: 3 | 0.4-9.2 | Cả mùa đông / em nhịn quà, / nhịn cả bánh đa. / Tối nào cũng lắc ống tre / nghe leng keng / cho đỡ thèm.
sub: 4 | 0.4-9.2 | Cuối Chạp chẻ ống ra, / đủ mua đúng một con lợn… / lợn đất nung. / Không ăn cám, / mà ăn hết tiền em.
```

