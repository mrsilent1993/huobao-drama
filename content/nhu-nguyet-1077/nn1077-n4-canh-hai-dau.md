# Như Nguyệt 1077, tập nhỏ 4: Canh cả hai đầu

**Loạt:** Như Nguyệt 1077, tập nhỏ 4/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n4-canh-hai-dau-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 4, trước tập chính "Ba mặt giáp công".
- **Mạch (cả 4 clip Anh Tư vừa đi dọc hàng rào trại vừa nói):** cai đội chỉ phía bắc rồi chỉ luôn phía nam: "cổ em chỉ có một cái" (gieo, gag bằng hình: quay đầu hai bên) → Tống rủ Chiêm Thành, Chân Lạp "như rủ đi ăn cỗ" → phía nam có người giữ, ba châu dân đã vào ở → kết (callback cái cổ): "cổ em được nghỉ, giờ chỉ còn một hướng để nhìn… và tre để cắm" (móc sang Như Nguyệt).

**Lịch sử:**
- **Sử chép (A/B):** năm 1076 nhà Tống kêu gọi Chiêm Thành, Chân Lạp cùng đánh Đại Việt; không thấy sử chép hai nước tiến đánh phối hợp. Năm 1075 Lý Thường Kiệt cho chiêu mộ dân vào ở ba châu phía nam.
- **Hư cấu:** Anh Tư, cai đội, bản đồ vẽ dưới đất, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | VT · Hàng rào gỗ doanh trại Thăng Long | Anh Tư | Cai đội bảo em: canh phía bắc. Lát sau lại bảo: canh cả phía nam. Cổ em chỉ có một cái. |
| 2 | VT · Hàng rào gỗ doanh trại Thăng Long | Anh Tư | Nghe nói nhà Tống rủ Chiêm Thành, Chân Lạp cùng đánh mình. Giặc rủ nhau như rủ đi ăn cỗ. |
| 3 | VT · Hàng rào gỗ doanh trại Thăng Long | Anh Tư | Nhưng phía nam có người giữ rồi. Ba châu ấy dân mình đã vào ở, làng mạc đông vui. |
| 4 | VT · Hàng rào gỗ doanh trại Thăng Long | Anh Tư | Cuối cùng phía nam yên ắng. Cổ em được nghỉ. Giờ chỉ còn một hướng để nhìn… và tre để cắm. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n4-canh-hai-dau-1.mp4 nn1077-n4-canh-hai-dau-2.mp4 nn1077-n4-canh-hai-dau-3.mp4
```

(ra `nn1077-n4-canh-hai-dau-1-cuoi.png`, `nn1077-n4-canh-hai-dau-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh VT · Hàng rào gỗ doanh trại Thăng Long** (clip 1): lưu thành `nn1077-n4-canh-hai-dau-canh-VT.png`
```
Cinematic overcast-afternoon shot along the inner walkway of a tall wooden palisade of an army camp in Vietnam in 1076, wooden watch platforms at the corners, thatched barracks and weapon racks, soldiers sharpening spears, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the palisade, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh VT · Hàng rào gỗ doanh trại Thăng Long
File Muse đặt tên: `nn1077-n4-canh-hai-dau-1.mp4` · Ảnh khung đầu: `nn1077-n4-canh-hai-dau-canh-VT.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Cai đội bảo em: canh phía bắc. Lát sau lại bảo: canh cả phía nam. Cổ em chỉ có một cái."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo em: canh phía bắc. Lát sau lại bảo: canh cả phía nam. Cổ em chỉ có một cái." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: the squad leader points Anh Tư north along the palisade, then, as Anh Tư turns, points south as well, without a word; Anh Tư sets off along the palisade; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, cool overcast light, while he walks along the inner walkway of the camp palisade with a spear on his shoulder, past soldiers sharpening spears, talking to the camera like telling a friend; he keeps turning his head left and right, north and south, faster and faster, then rubs his stiff neck on the last words; only Anh Tư speaks, the squad leader never speaks. SCENE VT (keep IDENTICAL in every clip of this scene): the inner walkway along the tall wooden palisade of a Lý army camp outside Thăng Long in late 1076, wooden watch platforms at the corners, thatched barracks and weapon racks on one side, soldiers sharpening spears and carrying bundles of arrows; cool overcast afternoon light; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, late 1076, a Lý camp outside Thăng Long. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: spears on whetstones, footsteps on packed earth, wind in the palisade, a distant drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư rubbing his stiff neck, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh VT · Hàng rào gỗ doanh trại Thăng Long · nối liền clip trước
File Muse đặt tên: `nn1077-n4-canh-hai-dau-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n4-canh-hai-dau-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe nói nhà Tống rủ Chiêm Thành, Chân Lạp cùng đánh mình. Giặc rủ nhau như rủ đi ăn cỗ."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe nói nhà Tống rủ Chiêm Thành, Chân Lạp cùng đánh mình. Giặc rủ nhau như rủ đi ăn cỗ." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, cool overcast light, while he walks along the inner walkway of the camp palisade with a spear on his shoulder, past soldiers sharpening spears, talking to the camera like telling a friend; he passes two soldiers who have scratched a rough map in the dirt with a stick, one arrow from the top, two from the bottom; he steps carefully around it, glances down at it, then back at the camera with raised eyebrows; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the inner walkway along the tall wooden palisade of a Lý army camp outside Thăng Long in late 1076, wooden watch platforms at the corners, thatched barracks and weapon racks on one side, soldiers sharpening spears and carrying bundles of arrows; cool overcast afternoon light; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư rubbing his stiff neck; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, late 1076, a Lý camp outside Thăng Long. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: spears on whetstones, footsteps on packed earth, wind in the palisade, a distant drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư stepping around the dirt map, eyebrows raised, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh VT · Hàng rào gỗ doanh trại Thăng Long · nối liền clip trước
File Muse đặt tên: `nn1077-n4-canh-hai-dau-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n4-canh-hai-dau-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nhưng phía nam có người giữ rồi. Ba châu ấy dân mình đã vào ở, làng mạc đông vui."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nhưng phía nam có người giữ rồi. Ba châu ấy dân mình đã vào ở, làng mạc đông vui." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, cool overcast light, while he walks along the inner walkway of the camp palisade with a spear on his shoulder, past soldiers sharpening spears, talking to the camera like telling a friend; he passes a messenger in a dusty jacket handing a rolled report to an officer at the gate; Anh Tư nods toward them knowingly, as if he had read the report himself, and speaks with quiet pride; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the inner walkway along the tall wooden palisade of a Lý army camp outside Thăng Long in late 1076, wooden watch platforms at the corners, thatched barracks and weapon racks on one side, soldiers sharpening spears and carrying bundles of arrows; cool overcast afternoon light; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư stepping around the dirt map, eyebrows raised; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, late 1076, a Lý camp outside Thăng Long. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: spears on whetstones, footsteps on packed earth, wind in the palisade, a distant drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư nodding toward the messenger at the gate, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh VT · Hàng rào gỗ doanh trại Thăng Long · nối liền clip trước
File Muse đặt tên: `nn1077-n4-canh-hai-dau-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n4-canh-hai-dau-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cuối cùng phía nam yên ắng. Cổ em được nghỉ. Giờ chỉ còn một hướng để nhìn… và tre để cắm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cuối cùng phía nam yên ắng. Cổ em được nghỉ. Giờ chỉ còn một hướng để nhìn, và tre để cắm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, cool overcast light, while he walks along the inner walkway of the camp palisade with a spear on his shoulder, past soldiers sharpening spears, talking to the camera like telling a friend; he climbs onto the corner watch platform, faces north only, stretches his neck with relief and a small smile; then the squad leader below drops a big bundle of bamboo stakes at the foot of the ladder; Anh Tư looks down at it, then at the camera; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the inner walkway along the tall wooden palisade of a Lý army camp outside Thăng Long in late 1076, wooden watch platforms at the corners, thatched barracks and weapon racks on one side, soldiers sharpening spears and carrying bundles of arrows; cool overcast afternoon light; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư nodding toward the messenger at the gate; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, late 1076, a Lý camp outside Thăng Long. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: spears on whetstones, footsteps on packed earth, wind in the palisade, a distant drum; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư on the watch platform looking down at the bamboo bundle, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Được giao / canh cả hai đầu / mà chỉ có một cái cổ
```

Hook dự phòng:
```
Cổ em / chỉ có một cái
```

**Tiêu đề:**
```
Canh cả hai đầu | Như Nguyệt 1077 tập nhỏ 4/10
```

**Mô tả và hashtag:**
```
Cai đội bảo Anh Tư canh phía bắc, lát sau bảo canh cả phía nam… cổ em chỉ có một cái 😅 Năm 1076, nhà Tống rủ cả Chiêm Thành, Chân Lạp cùng đánh Đại Việt. Nhưng phía nam đã có người giữ, ba châu dân mình đã vào ở. Đây là tập nhỏ 4/10 của loạt Như Nguyệt 1077. Bạn đã từng bị giao hai việc cùng lúc chưa? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 4 "Ba mặt giáp công" 🗺️
```

**Mẫu trả lời 60 phút đầu:**
1. (Về Chiêm Thành, Chân Lạp) "Sử Tống chép nhà Tống kêu gọi hai nước cùng đánh; không thấy sử chép hai nước tiến đánh phối hợp."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Canh cả hai đầu | Như Nguyệt 1077 tập nhỏ 4/10 #Shorts
```

**Mô tả:**
```
Cai đội bảo Anh Tư canh phía bắc, lát sau bảo canh cả phía nam… cổ em chỉ có một cái 😅 Năm 1076, nhà Tống rủ cả Chiêm Thành, Chân Lạp cùng đánh Đại Việt. Nhưng phía nam đã có người giữ, ba châu dân mình đã vào ở. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
chiêm thành, chân lạp, 1076, canh gác, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: canh cả hai đầu 👀

Cai đội bảo Anh Tư canh phía bắc, lát sau bảo canh cả phía nam… cổ em chỉ có một cái 😅 Năm 1076, nhà Tống rủ cả Chiêm Thành, Chân Lạp cùng đánh Đại Việt. Nhưng phía nam đã có người giữ, ba châu dân mình đã vào ở.

Bạn đã từng bị giao hai việc cùng lúc chưa? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n4-canh-hai-dau.plan.txt nn1077-n4-canh-hai-dau.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Được giao / canh cả hai đầu / mà chỉ có một cái cổ
end: Tối nay 19h / Ba mặt giáp công →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n4-canh-hai-dau-1.mp4 | Doanh trại Thăng Long · cuối năm 1076
clip: nn1077-n4-canh-hai-dau-2.mp4 |  | chuyen=cat
clip: nn1077-n4-canh-hai-dau-3.mp4 |  | chuyen=cat
clip: nn1077-n4-canh-hai-dau-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Cai đội bảo em: / canh phía bắc. / Lát sau lại bảo: / canh cả phía nam. / Cổ em / chỉ có một cái.
sub: 2 | 0.4-9.2 | Nghe nói nhà Tống / rủ Chiêm Thành, Chân Lạp / cùng đánh mình. / Giặc rủ nhau / như rủ đi ăn cỗ.
sub: 3 | 0.4-9.2 | Nhưng phía nam / có người giữ rồi. / Ba châu ấy / dân mình đã vào ở, / làng mạc / đông vui.
sub: 4 | 0.4-9.2 | Cuối cùng / phía nam yên ắng. / Cổ em được nghỉ. / Giờ chỉ còn / một hướng để nhìn… / và tre để cắm.
```

