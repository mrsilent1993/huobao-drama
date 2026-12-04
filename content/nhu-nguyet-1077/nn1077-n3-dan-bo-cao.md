# Như Nguyệt 1077, tập nhỏ 3: Dán bố cáo làng Tống

**Loạt:** Như Nguyệt 1077, tập nhỏ 3/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n3-dan-bo-cao-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ đăng 12h ngày 3, trước tập chính "42 ngày vây Ung Châu".
- **Mạch (bản 4: Anh Tư vừa đi vừa nói qua các làng của dân Tống, nơi bố văn được yết cho dân đọc):** vừa bị cai đội dúi giấy, phẩy tay đuổi đi: "hỏi giấy viết gì… cai bảo: đi đi" (gieo) → dân đọc rồi gật gù, "em cũng gật gù cho đỡ quê" (tự trào) → một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, "em nghe xong dán thẳng hẳn lên" (gieo: thẳng) → kết: "tờ nào cũng thẳng tắp… dân nghiêng đầu đọc, em mới biết mình dán ngược" (callback gật gù + thẳng, gag bằng hình).

**Lịch sử:**
- **Sử chép (A/B):** đầu năm 1076 quân Lý vào đất Quảng Nam Tây lộ; Lý Thường Kiệt cho yết bài *Phạt Tống lộ bố văn* ở các nơi quân đi qua, nói quân sang để hỏi tội kẻ đặt phép mới (tân pháp) làm khổ dân, không nhằm hại dân Tống (sử Tống và sử Việt đều nhắc).
- **Hư cấu:** làng cụ thể, cụ đọc to, Anh Tư dán ngược, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | LT · Làng Tống bên đường sang Ung Châu | Anh Tư | Sang đất Tống, cai giao em bó giấy, nồi hồ: làng nào cũng dán. Hỏi viết gì… cai bảo: đi đi. |
| 2 | LT · Làng Tống bên đường sang Ung Châu | Anh Tư | Em không biết chữ. Dán tờ đầu, dân xúm lại đọc rồi gật gù. Em cũng gật gù… cho đỡ quê. |
| 3 | LT · Làng Tống bên đường sang Ung Châu | Anh Tư | Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống. Em nghe xong… dán thẳng hẳn lên. |
| 4 | LT · Làng Tống bên đường sang Ung Châu | Anh Tư | Tờ nào cũng thẳng tắp. Đến làng thứ ba, dân nghiêng đầu đọc… em mới biết mình dán ngược. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n3-dan-bo-cao-1.mp4 nn1077-n3-dan-bo-cao-2.mp4 nn1077-n3-dan-bo-cao-3.mp4
```

(ra `nn1077-n3-dan-bo-cao-1-cuoi.png`, `nn1077-n3-dan-bo-cao-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh LT · Làng Tống bên đường sang Ung Châu** (clip 1): lưu thành `nn1077-n3-dan-bo-cao-canh-LT.png`
```
Cinematic misty-morning shot of a Song farming village in the far south of China in 1076: a packed-earth lane between low mud-brick houses with grey tile and thatch roofs, a wooden village gate with a plank notice board, an old banyan tree and a stone well, banana trees, limestone peaks behind; a few villagers in plain undyed hemp tunics with black cloth kerchiefs over their topknots watching curiously; Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, with a roll of papers under one arm and a glue pot in the other hand, walking down the lane while a column of Lý foot soldiers passes calmly behind, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh LT · Làng Tống bên đường sang Ung Châu
File Muse đặt tên: `nn1077-n3-dan-bo-cao-1.mp4` · Ảnh khung đầu: `nn1077-n3-dan-bo-cao-canh-LT.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Sang đất Tống, cai giao em bó giấy, nồi hồ: làng nào cũng dán. Hỏi viết gì… cai bảo: đi đi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Sang đất Tống, cai giao em bó giấy, nồi hồ: làng nào cũng dán. Hỏi viết gì, cai bảo: đi đi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: at the wooden gate of the Song village the squad leader shoves a roll of papers and a glue pot into Anh Tư's arms and waves him toward the village without a word; Anh Tư turns toward the camera and walks in through the gate; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, misty morning light, while he walks down the packed-earth lane of the Song village with a roll of papers under one arm and a glue pot in the other hand, talking to the camera like telling a friend; the Lý column passes calmly in the background; villagers peek out from doorways; on the last words he imitates the squad leader's dismissive wave; only Anh Tư speaks, the squad leader never speaks. SCENE LT (keep IDENTICAL in every clip of this scene): a Song farming village in the far south, early 1076: a packed-earth lane between low mud-brick houses with grey tile or thatch roofs, bamboo fences, a wooden village gate with a plank notice board, an old banyan tree and a stone well in a small square, banana trees, terraced rice fields and green limestone peaks behind; misty morning light; Song villagers of the far south (Quảng Nam Tây lộ, 1076): plain undyed hemp or ramie clothes, men in cross-collared knee-length tunics with a cloth sash and their hair in a topknot wrapped in a black cloth kerchief, women in plain jackets and long skirts with hair in a simple bun, straw sandals or barefoot; calm and curious, not afraid; a column of Lý foot soldiers passes calmly along the lane without entering the houses; Anh Tư walks the lane with a roll of papers and a glue pot; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the village gate at the start. Nothing is burned or broken. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1076, on the march to Ung Châu. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: village morning: roosters, a dog barking far away, murmuring villagers, the soft tramp of a marching column; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking into the village lane, imitating the wave, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh LT · Làng Tống bên đường sang Ung Châu · nối liền clip trước
File Muse đặt tên: `nn1077-n3-dan-bo-cao-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n3-dan-bo-cao-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Em không biết chữ. Dán tờ đầu, dân xúm lại đọc rồi gật gù. Em cũng gật gù… cho đỡ quê."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Em không biết chữ. Dán tờ đầu, dân xúm lại đọc rồi gật gù. Em cũng gật gù, cho đỡ quê." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, misty morning light, while he walks down the packed-earth lane of the Song village with a roll of papers under one arm and a glue pot in the other hand, talking to the camera like telling a friend; the Lý column passes calmly in the background; he slaps a paper onto the plank notice board by a house as he passes; behind him a few Song villagers gather, read it and nod slowly; Anh Tư walks backward a step, nods along with them very seriously, then turns back to the camera with a sheepish look; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Song farming village in the far south, early 1076: a packed-earth lane between low mud-brick houses with grey tile or thatch roofs, bamboo fences, a wooden village gate with a plank notice board, an old banyan tree and a stone well in a small square, banana trees, terraced rice fields and green limestone peaks behind; misty morning light; Song villagers of the far south (Quảng Nam Tây lộ, 1076): plain undyed hemp or ramie clothes, men in cross-collared knee-length tunics with a cloth sash and their hair in a topknot wrapped in a black cloth kerchief, women in plain jackets and long skirts with hair in a simple bun, straw sandals or barefoot; calm and curious, not afraid; a column of Lý foot soldiers passes calmly along the lane without entering the houses; Anh Tư walks the lane with a roll of papers and a glue pot; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the village gate at the start. Nothing is burned or broken. The previous clip ended on: Anh Tư walking into the village lane, imitating the wave; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1076, on the march to Ung Châu. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: village morning: roosters, a dog barking far away, murmuring villagers, the soft tramp of a marching column; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư nodding along seriously, villagers nodding behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh LT · Làng Tống bên đường sang Ung Châu · nối liền clip trước
File Muse đặt tên: `nn1077-n3-dan-bo-cao-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n3-dan-bo-cao-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống. Em nghe xong… dán thẳng hẳn lên."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống. Em nghe xong, dán thẳng hẳn lên." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, misty morning light, while he walks down the packed-earth lane of the Song village with a roll of papers under one arm and a glue pot in the other hand, talking to the camera like telling a friend; the Lý column passes calmly in the background; he reaches the little square with the banyan tree and the stone well, where a grey-bearded old Song villager stands by a freshly pasted paper on the tree, tracing the lines with his finger and reading aloud without sound, the others leaning in; Anh Tư walks on with his chest puffed out, then stops at the next house wall and presses a paper on with great care, smoothing it with both hands; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Song farming village in the far south, early 1076: a packed-earth lane between low mud-brick houses with grey tile or thatch roofs, bamboo fences, a wooden village gate with a plank notice board, an old banyan tree and a stone well in a small square, banana trees, terraced rice fields and green limestone peaks behind; misty morning light; Song villagers of the far south (Quảng Nam Tây lộ, 1076): plain undyed hemp or ramie clothes, men in cross-collared knee-length tunics with a cloth sash and their hair in a topknot wrapped in a black cloth kerchief, women in plain jackets and long skirts with hair in a simple bun, straw sandals or barefoot; calm and curious, not afraid; a column of Lý foot soldiers passes calmly along the lane without entering the houses; Anh Tư walks the lane with a roll of papers and a glue pot; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the village gate at the start. Nothing is burned or broken. The previous clip ended on: Anh Tư nodding along seriously, villagers nodding behind; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1076, on the march to Ung Châu. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: village morning: roosters, a dog barking far away, murmuring villagers, the soft tramp of a marching column; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư smoothing a paper with great care, chest puffed out, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh LT · Làng Tống bên đường sang Ung Châu · nối liền clip trước
File Muse đặt tên: `nn1077-n3-dan-bo-cao-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n3-dan-bo-cao-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Tờ nào cũng thẳng tắp. Đến làng thứ ba, dân nghiêng đầu đọc… em mới biết mình dán ngược."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Tờ nào cũng thẳng tắp. Đến làng thứ ba, dân nghiêng đầu đọc, em mới biết mình dán ngược." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, misty morning light, while he walks down the packed-earth lane of the Song village with a roll of papers under one arm and a glue pot in the other hand, talking to the camera like telling a friend; the Lý column passes calmly in the background; he walks proudly past his own pasted paper on a house wall where three villagers stand reading it with their heads tilted far to one side; he slows, follows their tilted heads with his eyes, tilts his own head the same way, freezes, looks at the camera; then turns and jogs back up the lane with the glue pot as the villagers smile; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Song farming village in the far south, early 1076: a packed-earth lane between low mud-brick houses with grey tile or thatch roofs, bamboo fences, a wooden village gate with a plank notice board, an old banyan tree and a stone well in a small square, banana trees, terraced rice fields and green limestone peaks behind; misty morning light; Song villagers of the far south (Quảng Nam Tây lộ, 1076): plain undyed hemp or ramie clothes, men in cross-collared knee-length tunics with a cloth sash and their hair in a topknot wrapped in a black cloth kerchief, women in plain jackets and long skirts with hair in a simple bun, straw sandals or barefoot; calm and curious, not afraid; a column of Lý foot soldiers passes calmly along the lane without entering the houses; Anh Tư walks the lane with a roll of papers and a glue pot; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the village gate at the start. Nothing is burned or broken. The previous clip ended on: Anh Tư smoothing a paper with great care, chest puffed out; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1076, on the march to Ung Châu. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: village morning: roosters, a dog barking far away, murmuring villagers, the soft tramp of a marching column; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư jogging back up the village lane with the glue pot, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Vào làng Tống / dán bố cáo / mà không biết chữ
```

Hook dự phòng:
```
Dân nghiêng đầu đọc… / em mới biết / mình dán ngược
```

**Tiêu đề:**
```
Dán bố cáo làng Tống | Như Nguyệt 1077 tập nhỏ 3/10
```

**Mô tả và hashtag:**
```
Sang đất Tống, Anh Tư bị dúi cho bó giấy với nồi hồ: làng nào cũng dán. Hỏi giấy viết gì thì cai bảo: đi đi 😅 Dân làng đọc xong gật gù, Anh Tư cũng gật gù cho đỡ quê. Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, đó là Phạt Tống lộ bố văn. Anh Tư dán tờ nào cũng thẳng tắp… đến làng thứ ba mới biết mình dán ngược. Đây là tập nhỏ 3/10 của loạt Như Nguyệt 1077. Bạn có biết Phạt Tống lộ bố văn nói gì không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 3 "42 ngày vây Ung Châu" 🧱
```

**Mẫu trả lời 60 phút đầu:**
1. (Về bố cáo) "Phạt Tống lộ bố văn được yết dọc đường quân Lý đi qua, nói rõ lý do đem quân sang đất Tống."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Dán bố cáo làng Tống | Như Nguyệt 1077 tập nhỏ 3/10 #Shorts
```

**Mô tả:**
```
Sang đất Tống, Anh Tư bị dúi cho bó giấy với nồi hồ: làng nào cũng dán. Hỏi giấy viết gì thì cai bảo: đi đi 😅 Dân làng đọc xong gật gù, Anh Tư cũng gật gù cho đỡ quê. Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, đó là Phạt Tống lộ bố văn. Anh Tư dán tờ nào cũng thẳng tắp… đến làng thứ ba mới biết mình dán ngược. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
phạt tống lộ bố văn, bố cáo, 1076, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: dán bố cáo làng tống 📜

Sang đất Tống, Anh Tư bị dúi cho bó giấy với nồi hồ: làng nào cũng dán. Hỏi giấy viết gì thì cai bảo: đi đi 😅 Dân làng đọc xong gật gù, Anh Tư cũng gật gù cho đỡ quê. Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, đó là Phạt Tống lộ bố văn. Anh Tư dán tờ nào cũng thẳng tắp… đến làng thứ ba mới biết mình dán ngược.

Bạn có biết Phạt Tống lộ bố văn nói gì không? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n3-dan-bo-cao.plan.txt nn1077-n3-dan-bo-cao.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Vào làng Tống / dán bố cáo / mà không biết chữ
end: Tối nay 19h / 42 ngày vây Ung Châu →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n3-dan-bo-cao-1.mp4 | Làng Tống, đường sang Ung Châu · năm 1076
clip: nn1077-n3-dan-bo-cao-2.mp4 |  | chuyen=cat
clip: nn1077-n3-dan-bo-cao-3.mp4 | Phạt Tống lộ bố văn | chuyen=cat
clip: nn1077-n3-dan-bo-cao-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Sang đất Tống, / cai giao em / bó giấy, nồi hồ: / làng nào cũng dán. / Hỏi viết gì… / cai bảo: đi đi.
sub: 2 | 0.4-9.2 | Em không biết chữ. / Dán tờ đầu, / dân xúm lại đọc / rồi gật gù. / Em cũng gật gù… / cho đỡ quê.
sub: 3 | 0.4-9.2 | Một cụ đọc to: / quân Lý sang / hỏi tội phép mới / làm khổ dân Tống. / Em nghe xong… / dán thẳng hẳn lên.
sub: 4 | 0.4-9.2 | Tờ nào cũng / thẳng tắp. / Đến làng thứ ba, / dân nghiêng đầu đọc… / em mới biết / mình dán ngược.
```

