# Như Nguyệt 1077, tập nhỏ 8: Ai bàn đánh sẽ chém!

**Loạt:** Như Nguyệt 1077, tập nhỏ 8/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n8-ai-ban-danh-se-chem-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 8, trước tập chính "Nam quốc sơn hà".
- **Mạch (cả 4 clip Anh Tư gánh tre dọc lũy vừa đi vừa nói):** bên kia sông im như tờ, không ném đá, không kết bè → nghe đồn Quách Quỳ ra lệnh "ai bàn đánh sẽ chém", cả trại im thin thít (Việt sử lược, Tống sử: sau trận vượt sông không thành, Quách Quỳ cấm bàn đánh) → kho câu hài #8: "mỗi sáng em có hai lựa chọn… rồi cai đội chọn hộ" → callback: "bên kia ai bàn đánh thì bị chém, bên này em vừa bàn nghỉ… được thưởng thêm hai bó tre".
- Chữ chú thích phe: lũy bờ nam (ô chàm, Lý), trại bên kia sông (ô đỏ, Tống).

**Lịch sử:**
- **Sử chép (A/B):** sau khi cánh quân vượt sông bị đánh lui, Quách Quỳ không cho đánh tiếp, ra lệnh "ai bàn đánh sẽ chém" (sử Tống chép), đóng quân chờ thủy quân và lương.
- **Hư cấu:** lính hầu Tống, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng | Anh Tư | Mấy hôm nay bên kia sông im như tờ. Không ném đá, không kết bè, chỉ ngồi nhìn sang. |
| 2 | LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng | Anh Tư | Nghe đồn tướng Tống Quách Quỳ ra lệnh: ai bàn đánh sẽ chém. Cả trại im thin thít. |
| 3 | LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng | Anh Tư | Mỗi sáng em có hai lựa chọn: ngủ tiếp, hoặc nằm nghĩ ngủ tiếp bao lâu. Rồi cai đội chọn hộ. |
| 4 | LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng | Anh Tư | Bên kia ai bàn đánh thì bị chém. Bên này em vừa bàn nghỉ… được thưởng thêm hai bó tre. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n8-ai-ban-danh-se-chem-1.mp4 nn1077-n8-ai-ban-danh-se-chem-2.mp4 nn1077-n8-ai-ban-danh-se-chem-3.mp4
```

(ra `nn1077-n8-ai-ban-danh-se-chem-1-cuoi.png`, `nn1077-n8-ai-ban-danh-se-chem-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng** (clip 1): lưu thành `nn1077-n8-ai-ban-danh-se-chem-canh-LN.png`
```
Cinematic pale-morning shot along the top of a long earth rampart on a river bank with rows of sharpened bamboo fences, across a wide misty river a quiet far army camp of grey tents with idle wooden trebuchets and thin cooking smoke, a few soldiers mending fences far away, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the rampart with a bundle of bamboo stakes on his shoulder, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng
File Muse đặt tên: `nn1077-n8-ai-ban-danh-se-chem-1.mp4` · Ảnh khung đầu: `nn1077-n8-ai-ban-danh-se-chem-canh-LN.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Mấy hôm nay bên kia sông im như tờ. Không ném đá, không kết bè, chỉ ngồi nhìn sang."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Mấy hôm nay bên kia sông im như tờ. Không ném đá, không kết bè, chỉ ngồi nhìn sang." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: the squad leader drops a bundle of bamboo stakes onto Anh Tư's shoulder and points along the rampart without a word; Anh Tư sets off; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, pale morning light, while he walks along the top of the rampart with bamboo stakes on his shoulder, the quiet Song camp far across the river behind him, talking to the camera like telling a friend; he nods across the river at the quiet far camp; only Anh Tư speaks, the squad leader never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. SCENE LN (keep IDENTICAL in every clip of this scene): the top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077, pale morning light and thin mist; rows of sharpened bamboo fences on the river side; across the 100 m wide river the Song camp on the north bank lies QUIET and far away: grey tents, idle wooden trebuchets, thin columns of cooking smoke, nobody moving toward the river; a few Lý soldiers mend fences in the distance; Anh Tư walks along the rampart with a bundle of bamboo stakes on his shoulder; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Song camp after the failed crossing. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: morning birds, the river, wind in the bamboo, a mallet far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking, nodding at the quiet far camp, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Quân Lý · lũy bờ nam" (ô chàm, Lý) 1.6–5.2s · "Bên kia sông: trại Tống" (ô đỏ, Tống) 5.6–9s


## Clip 2 · cảnh LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng · nối liền clip trước
File Muse đặt tên: `nn1077-n8-ai-ban-danh-se-chem-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n8-ai-ban-danh-se-chem-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe đồn tướng Tống Quách Quỳ ra lệnh: ai bàn đánh sẽ chém. Cả trại im thin thít."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe đồn tướng Tống Quách Quỳ ra lệnh: ai bàn đánh sẽ chém. Cả trại im thin thít." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, pale morning light, while he walks along the top of the rampart with bamboo stakes on his shoulder, the quiet Song camp far across the river behind him, talking to the camera like telling a friend; he leans in and lowers his voice as if telling a secret, draws a finger across the air like a blade, then glances across the river at the silent camp and presses his lips shut; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077, pale morning light and thin mist; rows of sharpened bamboo fences on the river side; across the 100 m wide river the Song camp on the north bank lies QUIET and far away: grey tents, idle wooden trebuchets, thin columns of cooking smoke, nobody moving toward the river; a few Lý soldiers mend fences in the distance; Anh Tư walks along the rampart with a bundle of bamboo stakes on his shoulder; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư walking, nodding at the quiet far camp; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Song camp after the failed crossing. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: morning birds, the river, wind in the bamboo, a mallet far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư with his lips pressed shut, glancing across the river, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Trại quân Tống · bờ bắc" (ô đỏ, Tống) 0.6–4.2s


## Clip 3 · cảnh LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng · nối liền clip trước
File Muse đặt tên: `nn1077-n8-ai-ban-danh-se-chem-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n8-ai-ban-danh-se-chem-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Mỗi sáng em có hai lựa chọn: ngủ tiếp, hoặc nằm nghĩ ngủ tiếp bao lâu. Rồi cai đội chọn hộ."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Mỗi sáng em có hai lựa chọn: ngủ tiếp, hoặc nằm nghĩ ngủ tiếp bao lâu. Rồi cai đội chọn hộ." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, pale morning light, while he walks along the top of the rampart with bamboo stakes on his shoulder, the quiet Song camp far across the river behind him, talking to the camera like telling a friend; he counts the two choices on two fingers with a dreamy smile, yawns, then hears a cough behind him, straightens up at once and walks faster; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077, pale morning light and thin mist; rows of sharpened bamboo fences on the river side; across the 100 m wide river the Song camp on the north bank lies QUIET and far away: grey tents, idle wooden trebuchets, thin columns of cooking smoke, nobody moving toward the river; a few Lý soldiers mend fences in the distance; Anh Tư walks along the rampart with a bundle of bamboo stakes on his shoulder; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư with his lips pressed shut, glancing across the river; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Song camp after the failed crossing. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: morning birds, the river, wind in the bamboo, a mallet far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư walking faster, straightened up, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh LN · Dọc lũy bờ nam buổi sáng, trại Tống im ắng · nối liền clip trước
File Muse đặt tên: `nn1077-n8-ai-ban-danh-se-chem-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n8-ai-ban-danh-se-chem-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Bên kia ai bàn đánh thì bị chém. Bên này em vừa bàn nghỉ… được thưởng thêm hai bó tre."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Bên kia ai bàn đánh thì bị chém. Bên này em vừa bàn nghỉ, được thưởng thêm hai bó tre." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, Steadicam, operator walking, no footfall shake, pale morning light, while he walks along the top of the rampart with bamboo stakes on his shoulder, the quiet Song camp far across the river behind him, talking to the camera like telling a friend; he stops and starts to sit down for a rest; the squad leader steps into frame and drops two more bundles of bamboo stakes into his arms; Anh Tư staggers, then speaks to the camera, deadpan; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the top of the long earth rampart on the south bank of the Như Nguyệt river in early 1077, pale morning light and thin mist; rows of sharpened bamboo fences on the river side; across the 100 m wide river the Song camp on the north bank lies QUIET and far away: grey tents, idle wooden trebuchets, thin columns of cooking smoke, nobody moving toward the river; a few Lý soldiers mend fences in the distance; Anh Tư walks along the rampart with a bundle of bamboo stakes on his shoulder; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư walking faster, straightened up; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, the Song camp after the failed crossing. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: morning birds, the river, wind in the bamboo, a mallet far away; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư holding three bundles of stakes, deadpan, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Ai bàn đánh / sẽ chém!
```

Hook dự phòng:
```
Bên kia bàn đánh bị chém / bên này bàn nghỉ / được thưởng tre
```

**Tiêu đề:**
```
Ai bàn đánh sẽ chém! | Như Nguyệt 1077 tập nhỏ 8/10
```

**Mô tả và hashtag:**
```
Sau trận vượt sông không thành, bên kia sông im như tờ: nghe đồn tướng Tống Quách Quỳ ra lệnh ai bàn đánh sẽ chém 😶 Bên này Anh Tư vừa bàn nghỉ… được thưởng thêm hai bó tre. Đây là tập nhỏ 8/10 của loạt Như Nguyệt 1077. Theo bạn, lệnh ấy là khôn ngoan hay sai lầm? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 8 "Nam quốc sơn hà" 📜
```

**Mẫu trả lời 60 phút đầu:**
1. (Về câu lệnh) "Sử Tống chép Quách Quỳ cấm bàn chuyện đánh tiếp sau khi cánh quân vượt sông bị đánh lui."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Ai bàn đánh sẽ chém! | Như Nguyệt 1077 tập nhỏ 8/10 #Shorts
```

**Mô tả:**
```
Sau trận vượt sông không thành, bên kia sông im như tờ: nghe đồn tướng Tống Quách Quỳ ra lệnh ai bàn đánh sẽ chém 😶 Bên này Anh Tư vừa bàn nghỉ… được thưởng thêm hai bó tre. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
quách quỳ, ai bàn đánh sẽ chém, như nguyệt 1077, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: ai bàn đánh sẽ chém! ⛺

Sau trận vượt sông không thành, bên kia sông im như tờ: nghe đồn tướng Tống Quách Quỳ ra lệnh ai bàn đánh sẽ chém 😶 Bên này Anh Tư vừa bàn nghỉ… được thưởng thêm hai bó tre.

Theo bạn, lệnh ấy là khôn ngoan hay sai lầm? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n8-ai-ban-danh-se-chem.plan.txt nn1077-n8-ai-ban-danh-se-chem.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Ai bàn đánh / sẽ chém!
end: Tối nay 19h / Nam quốc sơn hà →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n8-ai-ban-danh-se-chem-1.mp4 | Lũy Như Nguyệt · đầu năm 1077
clip: nn1077-n8-ai-ban-danh-se-chem-2.mp4 |  | chuyen=cat
clip: nn1077-n8-ai-ban-danh-se-chem-3.mp4 |  | chuyen=cat
clip: nn1077-n8-ai-ban-danh-se-chem-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Mấy hôm nay / bên kia sông / im như tờ. / Không ném đá, / không kết bè, / chỉ ngồi nhìn sang.
sub: 2 | 0.4-9.2 | Nghe đồn / tướng Tống Quách Quỳ / ra lệnh: / ai bàn đánh sẽ chém. / Cả trại / im thin thít.
sub: 3 | 0.4-9.2 | Mỗi sáng / em có hai lựa chọn: / ngủ tiếp, / hoặc nằm nghĩ / ngủ tiếp bao lâu. / Rồi cai đội chọn hộ.
sub: 4 | 0.4-9.2 | Bên kia / ai bàn đánh thì bị chém. / Bên này / em vừa bàn nghỉ… / được thưởng / thêm hai bó tre.

chu: 1 | 1.6-5.2 | Quân Lý · lũy bờ nam | ly
chu: 1 | 5.6-9.0 | Bên kia sông: trại Tống | tong
chu: 2 | 0.6-4.2 | Trại quân Tống · bờ bắc | tong
```

