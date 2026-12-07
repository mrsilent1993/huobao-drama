# Như Nguyệt 1077, tập nhỏ 9: Khói bếp bên kia sông

**Loạt:** Như Nguyệt 1077, tập nhỏ 9/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n9-khoi-bep-ben-kia-song-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 9, trước tập chính "Đêm vượt sông tập kích".
- **Mạch (cả 4 clip Anh Tư vừa ăn nắm cơm dọc lũy lúc rạng sáng vừa nói):** đếm khói bếp bên kia, "hôm qua hai mươi, nay còn mười hai… em đếm giỏi lên mà chẳng vui gì" → "nghe nói bên ấy thiếu lương, gặp nắng ẩm, nước độc, lính ốm la liệt" (sử Tống chép) → kho câu hài #13: "người ta lớn lên nhờ trận mạc, em lớn lên nhờ những lần hết cơm; Ung Châu là lần thứ ba" → kết nhân hậu: "đói thì ai cũng như ai… tự nhiên nuốt không trôi", gói lại nắm cơm.
- Chữ chú thích phe: lũy bờ nam (ô chàm, Lý), khói bếp và trại bên kia sông (ô đỏ, Tống). Không giễu quân Tống đói, ốm.

**Lịch sử:**
- **Sử chép (A):** quân Tống ở bờ bắc thiếu lương, không quen khí hậu, dịch bệnh lan trong trại (sử Tống chép).
- **Hư cấu:** Anh Tư đếm khói bếp, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia | Anh Tư | Sáng sáng em đếm khói bên kia. Hôm qua hai mươi. Nay còn mười hai. Em đếm giỏi lên… mà chẳng vui gì. |
| 2 | LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia | Anh Tư | Nghe nói bên ấy thiếu lương, lại gặp nắng ẩm, nước độc. Lính phương bắc ốm la liệt. |
| 3 | LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia | Anh Tư | Người ta lớn lên nhờ trận mạc. Em lớn lên nhờ những lần hết cơm. Ung Châu là lần thứ ba. |
| 4 | LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia | Anh Tư | Đói thì ai cũng như ai. Em ăn nắm cơm này mà nhìn sang bên ấy… tự nhiên nuốt không trôi. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n9-khoi-bep-ben-kia-song-1.mp4 nn1077-n9-khoi-bep-ben-kia-song-2.mp4 nn1077-n9-khoi-bep-ben-kia-song-3.mp4
```

(ra `nn1077-n9-khoi-bep-ben-kia-song-1-cuoi.png`, `nn1077-n9-khoi-bep-ben-kia-song-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia** (clip 1): lưu thành `nn1077-n9-khoi-bep-ben-kia-song-canh-LS.png`
```
Cinematic grey-gold dawn shot along the top of a long earth rampart on a river bank with rows of sharpened bamboo fences, across a wide misty river a far army camp of grey tents with only a few thin columns of cooking smoke, a few soldiers far along the rampart, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the rampart holding a rice ball wrapped in a banana leaf, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia
File Muse đặt tên: `nn1077-n9-khoi-bep-ben-kia-song-1.mp4` · Ảnh khung đầu: `nn1077-n9-khoi-bep-ben-kia-song-canh-LS.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Sáng sáng em đếm khói bên kia. Hôm qua hai mươi. Nay còn mười hai. Em đếm giỏi lên… mà chẳng vui gì."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Sáng sáng em đếm khói bên kia. Hôm qua hai mươi. Nay còn mười hai. Em đếm giỏi lên, mà chẳng vui gì." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, grey-gold dawn light, while he walks along the top of the rampart with a rice ball in a banana leaf in his hand, the few thin smoke columns of the far camp behind him across the river, talking to the camera like telling a friend; he points across the river with the rice ball, counting the thin smoke columns on his fingers, then lowers his hand, not smiling; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. SCENE LS (keep IDENTICAL in every clip of this scene): grey-gold dawn on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences on the river side; across the 100 m wide misty river the Song camp on the north bank, far and soft: grey tents and only a few thin columns of cooking smoke rising into the pale sky; a few Lý soldiers far along the rampart; Anh Tư walks along the rampart holding a rice ball wrapped in a banana leaf. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, hunger and sickness in the Song camp. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: dawn birds, the river, wind in the bamboo, a far cough across the water; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư lowering his counting hand, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Quân Lý · lũy bờ nam" (ô chàm, Lý) 0.6–4.2s · "Khói bếp: trại Tống" (ô đỏ, Tống) 4.6–8.4s


## Clip 2 · cảnh LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia · nối liền clip trước
File Muse đặt tên: `nn1077-n9-khoi-bep-ben-kia-song-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n9-khoi-bep-ben-kia-song-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe nói bên ấy thiếu lương, lại gặp nắng ẩm, nước độc. Lính phương bắc ốm la liệt."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe nói bên ấy thiếu lương, lại gặp nắng ẩm, nước độc. Lính phương bắc ốm la liệt." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, grey-gold dawn light, while he walks along the top of the rampart with a rice ball in a banana leaf in his hand, the few thin smoke columns of the far camp behind him across the river, talking to the camera like telling a friend; he lowers his voice, wipes sweat from his forehead and squints at the damp heat rising off the river, then glances across at the quiet camp with a serious face; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): grey-gold dawn on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences on the river side; across the 100 m wide misty river the Song camp on the north bank, far and soft: grey tents and only a few thin columns of cooking smoke rising into the pale sky; a few Lý soldiers far along the rampart; Anh Tư walks along the rampart holding a rice ball wrapped in a banana leaf. The previous clip ended on: Anh Tư lowering his counting hand; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, hunger and sickness in the Song camp. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: dawn birds, the river, wind in the bamboo, a far cough across the water; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư glancing across at the quiet camp, serious, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Bên kia sông: trại Tống" (ô đỏ, Tống) 0.6–4.2s


## Clip 3 · cảnh LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia · nối liền clip trước
File Muse đặt tên: `nn1077-n9-khoi-bep-ben-kia-song-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n9-khoi-bep-ben-kia-song-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Người ta lớn lên nhờ trận mạc. Em lớn lên nhờ những lần hết cơm. Ung Châu là lần thứ ba."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Người ta lớn lên nhờ trận mạc. Em lớn lên nhờ những lần hết cơm. Ung Châu là lần thứ ba." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, grey-gold dawn light, while he walks along the top of the rampart with a rice ball in a banana leaf in his hand, the few thin smoke columns of the far camp behind him across the river, talking to the camera like telling a friend; he holds up three fingers with a crooked proud grin, bites a big piece of his rice ball and chews happily; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): grey-gold dawn on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences on the river side; across the 100 m wide misty river the Song camp on the north bank, far and soft: grey tents and only a few thin columns of cooking smoke rising into the pale sky; a few Lý soldiers far along the rampart; Anh Tư walks along the rampart holding a rice ball wrapped in a banana leaf. The previous clip ended on: Anh Tư glancing across at the quiet camp, serious; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, hunger and sickness in the Song camp. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: dawn birds, the river, wind in the bamboo, a far cough across the water; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư chewing his rice ball with a crooked grin, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh LS · Lũy bờ nam rạng sáng, nhìn khói bếp bên kia · nối liền clip trước
File Muse đặt tên: `nn1077-n9-khoi-bep-ben-kia-song-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n9-khoi-bep-ben-kia-song-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đói thì ai cũng như ai. Em ăn nắm cơm này mà nhìn sang bên ấy… tự nhiên nuốt không trôi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đói thì ai cũng như ai. Em ăn nắm cơm này mà nhìn sang bên ấy, tự nhiên nuốt không trôi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, grey-gold dawn light, while he walks along the top of the rampart with a rice ball in a banana leaf in his hand, the few thin smoke columns of the far camp behind him across the river, talking to the camera like telling a friend; he stops, looks across the river at the thin smoke for a long moment, then slowly wraps the rest of his rice ball back in the banana leaf and looks at the camera without smiling; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): grey-gold dawn on top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences on the river side; across the 100 m wide misty river the Song camp on the north bank, far and soft: grey tents and only a few thin columns of cooking smoke rising into the pale sky; a few Lý soldiers far along the rampart; Anh Tư walks along the rampart holding a rice ball wrapped in a banana leaf. The previous clip ended on: Anh Tư chewing his rice ball with a crooked grin; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, hunger and sickness in the Song camp. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: dawn birds, the river, wind in the bamboo, a far cough across the water; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư wrapping the rest of his rice ball, quiet, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Khói bếp bên kia / mỗi ngày / một thưa
```

Hook dự phòng:
```
Đói thì ai / cũng như ai
```

**Tiêu đề:**
```
Khói bếp bên kia sông | Như Nguyệt 1077 tập nhỏ 9/10
```

**Mô tả và hashtag:**
```
Sáng nào Anh Tư cũng đếm khói bếp bên trại Tống: hôm qua hai mươi, nay còn mười hai 🔥 Bên ấy thiếu lương, không quen nắng ẩm phương nam, lính ốm la liệt. Anh Tư lớn lên nhờ những lần hết cơm… nên nhìn sang bên ấy, tự nhiên nuốt không trôi. Đây là tập nhỏ 9/10 của loạt Như Nguyệt 1077. Theo bạn, điều gì đáng sợ nhất với một đạo quân xa nhà? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 9 "Đêm vượt sông tập kích" 🔥
```

**Mẫu trả lời 60 phút đầu:**
1. (Về dịch bệnh) "Sử Tống chép quân Tống ở Như Nguyệt thiếu lương và bị dịch bệnh; video không nêu con số."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Khói bếp bên kia sông | Như Nguyệt 1077 tập nhỏ 9/10 #Shorts
```

**Mô tả:**
```
Sáng nào Anh Tư cũng đếm khói bếp bên trại Tống: hôm qua hai mươi, nay còn mười hai 🔥 Bên ấy thiếu lương, không quen nắng ẩm phương nam, lính ốm la liệt. Anh Tư lớn lên nhờ những lần hết cơm… nên nhìn sang bên ấy, tự nhiên nuốt không trôi. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
khói bếp, trại tống, dịch bệnh, như nguyệt 1077, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: khói bếp bên kia sông 🔥

Sáng nào Anh Tư cũng đếm khói bếp bên trại Tống: hôm qua hai mươi, nay còn mười hai 🔥 Bên ấy thiếu lương, không quen nắng ẩm phương nam, lính ốm la liệt. Anh Tư lớn lên nhờ những lần hết cơm… nên nhìn sang bên ấy, tự nhiên nuốt không trôi.

Theo bạn, điều gì đáng sợ nhất với một đạo quân xa nhà? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n9-khoi-bep-ben-kia-song.plan.txt nn1077-n9-khoi-bep-ben-kia-song.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Khói bếp bên kia / mỗi ngày / một thưa
end: Tối nay 19h / Đêm vượt sông tập kích →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n9-khoi-bep-ben-kia-song-1.mp4 | Lũy Như Nguyệt · đầu năm 1077
clip: nn1077-n9-khoi-bep-ben-kia-song-2.mp4 |  | chuyen=cat
clip: nn1077-n9-khoi-bep-ben-kia-song-3.mp4 |  | chuyen=cat
clip: nn1077-n9-khoi-bep-ben-kia-song-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Sáng sáng em / đếm khói bên kia. / Hôm qua hai mươi. / Nay còn mười hai. / Em đếm giỏi lên… / mà chẳng vui gì.
sub: 2 | 0.4-9.2 | Nghe nói bên ấy / thiếu lương, / lại gặp nắng ẩm, / nước độc. / Lính phương bắc / ốm la liệt.
sub: 3 | 0.4-9.2 | Người ta / lớn lên nhờ trận mạc. / Em lớn lên / nhờ những lần hết cơm. / Ung Châu / là lần thứ ba.
sub: 4 | 0.4-9.2 | Đói thì ai / cũng như ai. / Em ăn nắm cơm này / mà nhìn sang bên ấy… / tự nhiên / nuốt không trôi.

chu: 1 | 0.6-4.2 | Quân Lý · lũy bờ nam | ly
chu: 1 | 4.6-8.4 | Khói bếp: trại Tống | tong
chu: 2 | 0.6-4.2 | Bên kia sông: trại Tống | tong
```

