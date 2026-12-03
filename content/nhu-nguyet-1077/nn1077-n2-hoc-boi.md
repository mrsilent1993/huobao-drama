# Như Nguyệt 1077, tập nhỏ 2: Học bơi trước khi ra biển

**Loạt:** Như Nguyệt 1077, tập nhỏ 2/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n2-hoc-boi-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 2: chiều trước ngày thủy quân ra khơi, cả bãi biển tập chèo, tập bơi.
- **Mạch (bản mới, cả 4 clip Anh Tư vừa đi dọc bãi vừa nói, như tập nhỏ 3):** cai đội đẩy ra biển: "ai chưa biết bơi, tối nay học; em đang đi học đây" → ông chài dạy bơi như cá, "em bơi thử… ông bảo: thôi, bơi như trâu" (lạc hướng) → "bơi như trâu thì chậm nhưng chắc; trâu nhà em chưa chìm lần nào" (tự an ủi) → kết: "cả đội lướt như cá, em bơi như trâu; cai đội gật gù: được, mai mày đi cuối" (callback). Gieo sẵn cho tập 2: "cả đội lướt như cá, em như trâu tắm".

**Lịch sử:**
- **Dựng lại:** việc luyện thủy quân trước khi vượt biển là hình dung, sử không ghi chi tiết.
- **Hư cấu:** toàn bộ tình huống.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | HB · Bãi biển hoàng hôn, trước ngày vượt biển | Anh Tư | Cai đội bảo: mai đổ bộ, nước ngập đến ngực. Ai chưa biết bơi… tối nay học. Em đang đi học đây. |
| 2 | HB · Bãi biển hoàng hôn, trước ngày vượt biển | Anh Tư | Thầy dạy em là một ông chài. Ông bảo: bơi như cá. Em bơi thử… ông bảo: thôi, bơi như trâu. |
| 3 | HB · Bãi biển hoàng hôn, trước ngày vượt biển | Anh Tư | Bơi như trâu thì chậm, nhưng chắc. Trâu nhà em qua sông mấy lần chưa chìm lần nào. |
| 4 | HB · Bãi biển hoàng hôn, trước ngày vượt biển | Anh Tư | Mai đổ bộ, cả đội lướt như cá, em bơi như trâu. Cai đội gật gù: được, mai mày đi cuối. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n2-hoc-boi-1.mp4 nn1077-n2-hoc-boi-2.mp4 nn1077-n2-hoc-boi-3.mp4
```

(ra `nn1077-n2-hoc-boi-1-cuoi.png`, `nn1077-n2-hoc-boi-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh HB · Bãi biển hoàng hôn, trước ngày vượt biển** (clip 1): lưu thành `nn1077-n2-hoc-boi-canh-HB.png`
```
Cinematic sunset shot of a long calm beach with a row of wooden war boats pulled up on the sand, lines of soldiers practising rowing and swimming in the shallows, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, wet to the waist, walking along the waterline, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh HB · Bãi biển hoàng hôn, trước ngày vượt biển
File Muse đặt tên: `nn1077-n2-hoc-boi-1.mp4` · Ảnh khung đầu: `nn1077-n2-hoc-boi-canh-HB.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Cai đội bảo: mai đổ bộ, nước ngập đến ngực. Ai chưa biết bơi… tối nay học. Em đang đi học đây."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo: mai đổ bộ, nước ngập đến ngực. Ai chưa biết bơi, tối nay học. Em đang đi học đây." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: by the boats the squad leader points at Anh Tư, then at the sea, and gives him a hard push toward the water without a word; Anh Tư turns toward the camera and sets off along the waterline; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, golden sunset light, while he walks barefoot along the wet sand at the waterline past the row of war boats and talks to the camera like telling a friend; only Anh Tư speaks, the squad leader never speaks. SCENE HB (keep IDENTICAL in every clip of this scene): a long calm beach at sunset on the Đại Việt coast in 1075; wooden war boats pulled up on the sand in a long row; further out, lines of Lý soldiers practise rowing and swimming in the shallows; Anh Tư, wet to the waist, walks along the waterline; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1075, before the sea expedition. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: gentle surf, oars and splashing far away, gulls, a work chant; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư setting off along the waterline toward the sea, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh HB · Bãi biển hoàng hôn, trước ngày vượt biển · nối liền clip trước
File Muse đặt tên: `nn1077-n2-hoc-boi-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n2-hoc-boi-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Thầy dạy em là một ông chài. Ông bảo: bơi như cá. Em bơi thử… ông bảo: thôi, bơi như trâu."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Thầy dạy em là một ông chài. Ông bảo: bơi như cá. Em bơi thử, ông bảo: thôi, bơi như trâu." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, golden sunset light, while he walks barefoot along the wet sand at the waterline past the row of war boats and talks to the camera like telling a friend; behind him in the shallows a grey-haired Đại Việt fisherman in a plain brown tunic shows the soldiers a smooth fish-like stroke; Anh Tư glances back at him, mimes the smooth stroke with one arm, then shrugs and mimes a heavy clumsy paddle on the last words; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a long calm beach at sunset on the Đại Việt coast in 1075; wooden war boats pulled up on the sand in a long row; further out, lines of Lý soldiers practise rowing and swimming in the shallows; Anh Tư, wet to the waist, walks along the waterline; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư setting off along the waterline toward the sea; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1075, before the sea expedition. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: gentle surf, oars and splashing far away, gulls, a work chant; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư miming a clumsy paddle, the fisherman behind, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh HB · Bãi biển hoàng hôn, trước ngày vượt biển · nối liền clip trước
File Muse đặt tên: `nn1077-n2-hoc-boi-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n2-hoc-boi-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Bơi như trâu thì chậm, nhưng chắc. Trâu nhà em qua sông mấy lần chưa chìm lần nào."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Bơi như trâu thì chậm, nhưng chắc. Trâu nhà em qua sông mấy lần chưa chìm lần nào." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, golden sunset light, while he walks barefoot along the wet sand at the waterline past the row of war boats and talks to the camera like telling a friend; he wades a few steps into the knee-deep water while walking, demonstrates the buffalo paddle with his head held stiffly high above the water and his arms pawing slowly, then steps back onto the sand, dripping and proud; shallow water, safe; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a long calm beach at sunset on the Đại Việt coast in 1075; wooden war boats pulled up on the sand in a long row; further out, lines of Lý soldiers practise rowing and swimming in the shallows; Anh Tư, wet to the waist, walks along the waterline; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư miming a clumsy paddle, the fisherman behind; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1075, before the sea expedition. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: gentle surf, oars and splashing far away, gulls, a work chant; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư dripping and proud, head held high, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh HB · Bãi biển hoàng hôn, trước ngày vượt biển · nối liền clip trước
File Muse đặt tên: `nn1077-n2-hoc-boi-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n2-hoc-boi-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Mai đổ bộ, cả đội lướt như cá, em bơi như trâu. Cai đội gật gù: được, mai mày đi cuối."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Mai đổ bộ, cả đội lướt như cá, em bơi như trâu. Cai đội gật gù: được, mai mày đi cuối." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, golden sunset light, while he walks barefoot along the wet sand at the waterline past the row of war boats and talks to the camera like telling a friend; he walks back toward the boats where the squad leader stands with folded arms; the squad leader nods slowly and points to the last boat in the row; Anh Tư's proud face drops, he looks at the camera and trudges toward the last boat; only Anh Tư speaks, the squad leader never speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a long calm beach at sunset on the Đại Việt coast in 1075; wooden war boats pulled up on the sand in a long row; further out, lines of Lý soldiers practise rowing and swimming in the shallows; Anh Tư, wet to the waist, walks along the waterline; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư dripping and proud, head held high; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, 1075, before the sea expedition. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: gentle surf, oars and splashing far away, gulls, a work chant; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư trudging toward the last boat in the row, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Mai đổ bộ / mà chưa biết bơi
```

Hook dự phòng:
```
Ông chài bảo: / thôi, bơi như trâu
```

**Tiêu đề:**
```
Học bơi trước khi ra biển | Như Nguyệt 1077 tập nhỏ 2/10
```

**Mô tả và hashtag:**
```
Mai đổ bộ, nước ngập đến ngực… mà Anh Tư chưa biết bơi 😅 Ông chài dạy bơi như cá, Anh Tư bơi thử xong ông bảo: thôi, bơi như trâu. Chậm nhưng chắc! Cai đội gật gù: được, mai mày đi cuối. Đây là tập nhỏ 2/10 của loạt Như Nguyệt 1077. Bạn biết bơi từ năm mấy tuổi? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 2 "Khâm Châu, Liêm Châu" 🌊
```

**Mẫu trả lời 60 phút đầu:**
1. (Về chuyện thật hay không) "Tập nhỏ này là tình huống tưởng tượng cho vui trước chuyến vượt biển năm 1075."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Học bơi trước khi ra biển | Như Nguyệt 1077 tập nhỏ 2/10 #Shorts
```

**Mô tả:**
```
Mai đổ bộ, nước ngập đến ngực… mà Anh Tư chưa biết bơi 😅 Ông chài dạy bơi như cá, Anh Tư bơi thử xong ông bảo: thôi, bơi như trâu. Chậm nhưng chắc! Cai đội gật gù: được, mai mày đi cuối. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (tình huống tưởng tượng); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
học bơi, thủy quân nhà lý, 1075, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: học bơi trước khi ra biển 🏊

Mai đổ bộ, nước ngập đến ngực… mà Anh Tư chưa biết bơi 😅 Ông chài dạy bơi như cá, Anh Tư bơi thử xong ông bảo: thôi, bơi như trâu. Chậm nhưng chắc! Cai đội gật gù: được, mai mày đi cuối.

Bạn biết bơi từ năm mấy tuổi? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n2-hoc-boi.plan.txt nn1077-n2-hoc-boi.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Mai đổ bộ / mà chưa biết bơi
end: Tối nay 19h / Khâm Châu, Liêm Châu →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n2-hoc-boi-1.mp4 | Bờ biển Đại Việt · cuối năm 1075
clip: nn1077-n2-hoc-boi-2.mp4 |  | chuyen=cat
clip: nn1077-n2-hoc-boi-3.mp4 |  | chuyen=cat
clip: nn1077-n2-hoc-boi-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Cai đội bảo: / mai đổ bộ, / nước ngập đến ngực. / Ai chưa biết bơi… / tối nay học. / Em đang đi học đây.
sub: 2 | 0.4-9.2 | Thầy dạy em / là một ông chài. / Ông bảo: bơi như cá. / Em bơi thử… / ông bảo: / thôi, bơi như trâu.
sub: 3 | 0.4-9.2 | Bơi như trâu / thì chậm, / nhưng chắc. / Trâu nhà em / qua sông mấy lần / chưa chìm lần nào.
sub: 4 | 0.4-9.2 | Mai đổ bộ, / cả đội lướt như cá, / em bơi như trâu. / Cai đội gật gù: / được, / mai mày đi cuối.
```

