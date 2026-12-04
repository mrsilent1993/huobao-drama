# Như Nguyệt 1077, tập nhỏ 4: Sông Như Nguyệt bây giờ ở đâu?

**Loạt:** Như Nguyệt 1077, tập nhỏ 4/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n4-nhu-nguyet-bay-gio-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 4, trước tập chính "Phòng tuyến sông Như Nguyệt".
- **Mạch (cả 4 clip Anh Tư vừa đi dọc lũy vừa nói):** cai đội dúi que đếm: "đếm đến đâu thiếu đến đấy" (gieo, gag bằng hình: que đầy vết khắc) → sông này nay là sông Cầu, Bắc Ninh → "em đi thì một ngày, giặc đi thì không có ngày đó" (chốt ý phòng tuyến) → kết (kho câu hài #2): "em không lười, em để dành sức… mai còn sức mà than", thấy cai đội liền đứng dậy giả vờ đếm.

**Lịch sử:**
- **Sử chép (A):** sông Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh; phòng tuyến chặn đường quân Tống về Thăng Long.
- **Lưu ý:** "một ngày đường" là ước lượng cho dễ hình dung.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | LN · Đi dọc lũy Như Nguyệt đang đắp | Anh Tư | Cai đội bảo em đi dọc lũy đếm xem thiếu bao nhiêu cọc. Đếm đến đâu… thiếu đến đấy. |
| 2 | LN · Đi dọc lũy Như Nguyệt đang đắp | Anh Tư | Sông này là sông Như Nguyệt, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ. |
| 3 | LN · Đi dọc lũy Như Nguyệt đang đắp | Anh Tư | Từ đây về Thăng Long chỉ một ngày đường. Em đi thì một ngày, giặc đi… thì không có ngày đó. |
| 4 | LN · Đi dọc lũy Như Nguyệt đang đắp | Anh Tư | Em không lười. Em đang để dành sức. Mai cai đội bắt cắm tre… em còn sức mà than. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n4-nhu-nguyet-bay-gio-1.mp4 nn1077-n4-nhu-nguyet-bay-gio-2.mp4 nn1077-n4-nhu-nguyet-bay-gio-3.mp4
```

(ra `nn1077-n4-nhu-nguyet-bay-gio-1-cuoi.png`, `nn1077-n4-nhu-nguyet-bay-gio-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh LN · Đi dọc lũy Như Nguyệt đang đắp** (clip 1): lưu thành `nn1077-n4-nhu-nguyet-bay-gio-canh-LN.png`
```
Cinematic late-morning shot along the top of a long half-built earth rampart beside a wide brown river in Vietnam, rows of sharpened bamboo stakes with some gaps, soldiers and villagers carrying baskets of earth and hammering stakes, green rice plain on the other side, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, holding a notched bamboo tally stick, walking along the rampart, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh LN · Đi dọc lũy Như Nguyệt đang đắp
File Muse đặt tên: `nn1077-n4-nhu-nguyet-bay-gio-1.mp4` · Ảnh khung đầu: `nn1077-n4-nhu-nguyet-bay-gio-canh-LN.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Cai đội bảo em đi dọc lũy đếm xem thiếu bao nhiêu cọc. Đếm đến đâu… thiếu đến đấy."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo em đi dọc lũy đếm xem thiếu bao nhiêu cọc. Đếm đến đâu, thiếu đến đấy." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: the squad leader slaps a notched bamboo tally stick into Anh Tư's hand and points down the long rampart without a word; Anh Tư turns toward the camera and sets off; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, bright late-morning light, while he walks along the top of the half-built rampart with a notched bamboo tally stick in his hand, past workers and rows of bamboo stakes, the river on one side, talking to the camera like telling a friend; he glances at each gap in the stake rows and cuts a notch with a small knife, more and more notches; on the last words he holds up the tally stick, now covered in notches; only Anh Tư speaks, the squad leader never speaks. SCENE LN (keep IDENTICAL in every clip of this scene): the top of the half-built earth rampart along the south bank of the Như Nguyệt river in 1076, a packed-earth path about 2 m wide; on the river side rows of sharpened bamboo stakes, some rows still with gaps; the wide brown river on one side, the green rice plain on the other; soldiers and villagers in brown and indigo cotton carry baskets of earth and hammer stakes along the whole line; bright late-morning light; the north bank is still EMPTY; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1076, the Như Nguyệt river. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: mallets on wood all along the line, a work chant, wind over the river, birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư holding up the tally stick covered in notches, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh LN · Đi dọc lũy Như Nguyệt đang đắp · nối liền clip trước
File Muse đặt tên: `nn1077-n4-nhu-nguyet-bay-gio-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n4-nhu-nguyet-bay-gio-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Sông này là sông Như Nguyệt, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Sông này là sông Như Nguyệt, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, bright late-morning light, while he walks along the top of the half-built rampart with a notched bamboo tally stick in his hand, past workers and rows of bamboo stakes, the river on one side, talking to the camera like telling a friend; he points with the tally stick at the wide brown river beside him, where small boats of villagers ferry baskets of earth along the bank, then sweeps it along the bend of the river toward the far hills; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the half-built earth rampart along the south bank of the Như Nguyệt river in 1076, a packed-earth path about 2 m wide; on the river side rows of sharpened bamboo stakes, some rows still with gaps; the wide brown river on one side, the green rice plain on the other; soldiers and villagers in brown and indigo cotton carry baskets of earth and hammer stakes along the whole line; bright late-morning light; the north bank is still EMPTY; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư holding up the tally stick covered in notches; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1076, the Như Nguyệt river. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: mallets on wood all along the line, a work chant, wind over the river, birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư pointing the tally stick along the river bend, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh LN · Đi dọc lũy Như Nguyệt đang đắp · nối liền clip trước
File Muse đặt tên: `nn1077-n4-nhu-nguyet-bay-gio-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n4-nhu-nguyet-bay-gio-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Từ đây về Thăng Long chỉ một ngày đường. Em đi thì một ngày, giặc đi… thì không có ngày đó."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Từ đây về Thăng Long chỉ một ngày đường. Em đi thì một ngày, giặc đi, thì không có ngày đó." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, bright late-morning light, while he walks along the top of the half-built rampart with a notched bamboo tally stick in his hand, past workers and rows of bamboo stakes, the river on one side, talking to the camera like telling a friend; he points behind him over the green rice plain toward the south, then turns the tally stick toward the empty north bank across the river and taps the nearest bamboo stake with it, with a firm half-smile; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the half-built earth rampart along the south bank of the Như Nguyệt river in 1076, a packed-earth path about 2 m wide; on the river side rows of sharpened bamboo stakes, some rows still with gaps; the wide brown river on one side, the green rice plain on the other; soldiers and villagers in brown and indigo cotton carry baskets of earth and hammer stakes along the whole line; bright late-morning light; the north bank is still EMPTY; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư pointing the tally stick along the river bend; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1076, the Như Nguyệt river. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: mallets on wood all along the line, a work chant, wind over the river, birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư tapping a bamboo stake, the empty north bank behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh LN · Đi dọc lũy Như Nguyệt đang đắp · nối liền clip trước
File Muse đặt tên: `nn1077-n4-nhu-nguyet-bay-gio-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n4-nhu-nguyet-bay-gio-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Em không lười. Em đang để dành sức. Mai cai đội bắt cắm tre… em còn sức mà than."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Em không lười. Em đang để dành sức. Mai cai đội bắt cắm tre, em còn sức mà than." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, bright late-morning light, while he walks along the top of the half-built rampart with a notched bamboo tally stick in his hand, past workers and rows of bamboo stakes, the river on one side, talking to the camera like telling a friend; he slows down, sits on a bundle of cut bamboo by the path and stretches lazily, speaking to the camera with a dry, honest face; on the last words the squad leader appears far down the rampart, Anh Tư jumps up and walks on briskly, pretending to count; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the half-built earth rampart along the south bank of the Như Nguyệt river in 1076, a packed-earth path about 2 m wide; on the river side rows of sharpened bamboo stakes, some rows still with gaps; the wide brown river on one side, the green rice plain on the other; soldiers and villagers in brown and indigo cotton carry baskets of earth and hammer stakes along the whole line; bright late-morning light; the north bank is still EMPTY; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư tapping a bamboo stake, the empty north bank behind; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1076, the Như Nguyệt river. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: mallets on wood all along the line, a work chant, wind over the river, birds; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking on briskly, pretending to count, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Đi dọc lũy / Như Nguyệt / đếm cọc tre
```

Hook dự phòng:
```
Em không lười. / Em đang để dành sức
```

**Tiêu đề:**
```
Sông Như Nguyệt bây giờ ở đâu? | Như Nguyệt 1077 tập nhỏ 4/10
```

**Mô tả và hashtag:**
```
Anh Tư được giao đi dọc lũy đếm xem thiếu bao nhiêu cọc tre… đếm đến đâu thiếu đến đấy 😅 Sông Như Nguyệt ngày ấy, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ. Từ đây về Thăng Long chỉ một ngày đường: em đi thì một ngày, giặc đi thì không có ngày đó. Đây là tập nhỏ 4/10 của loạt Như Nguyệt 1077. Bạn đã từng đi qua sông Cầu chưa? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 4 "Phòng tuyến sông Như Nguyệt" 🎋
```

**Mẫu trả lời 60 phút đầu:**
1. (Về vị trí) "Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Sông Như Nguyệt bây giờ ở đâu? | Như Nguyệt 1077 tập nhỏ 4/10 #Shorts
```

**Mô tả:**
```
Anh Tư được giao đi dọc lũy đếm xem thiếu bao nhiêu cọc tre… đếm đến đâu thiếu đến đấy 😅 Sông Như Nguyệt ngày ấy, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ. Từ đây về Thăng Long chỉ một ngày đường: em đi thì một ngày, giặc đi thì không có ngày đó. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
sông như nguyệt ở đâu, sông cầu, bắc ninh, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: sông như nguyệt bây giờ ở đâu? 🗺️

Anh Tư được giao đi dọc lũy đếm xem thiếu bao nhiêu cọc tre… đếm đến đâu thiếu đến đấy 😅 Sông Như Nguyệt ngày ấy, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ. Từ đây về Thăng Long chỉ một ngày đường: em đi thì một ngày, giặc đi thì không có ngày đó.

Bạn đã từng đi qua sông Cầu chưa? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n4-nhu-nguyet-bay-gio.plan.txt nn1077-n4-nhu-nguyet-bay-gio.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Đi dọc lũy / Như Nguyệt / đếm cọc tre
end: Tối nay 19h / Phòng tuyến / sông Như Nguyệt →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n4-nhu-nguyet-bay-gio-1.mp4 | Sông Như Nguyệt · năm 1076
clip: nn1077-n4-nhu-nguyet-bay-gio-2.mp4 | Nay là sông Cầu, Bắc Ninh | chuyen=cat
clip: nn1077-n4-nhu-nguyet-bay-gio-3.mp4 |  | chuyen=cat
clip: nn1077-n4-nhu-nguyet-bay-gio-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Cai đội bảo em / đi dọc lũy / đếm xem / thiếu bao nhiêu cọc. / Đếm đến đâu… / thiếu đến đấy.
sub: 2 | 0.4-9.2 | Sông này / là sông Như Nguyệt, / sau này / gọi là sông Cầu, / chảy qua đất / Bắc Ninh bây giờ.
sub: 3 | 0.4-9.2 | Từ đây về Thăng Long / chỉ một ngày đường. / Em đi thì một ngày, / giặc đi… / thì không có / ngày đó.
sub: 4 | 0.4-9.2 | Em không lười. / Em đang để dành sức. / Mai cai đội / bắt cắm tre… / em còn sức / mà than.
```

