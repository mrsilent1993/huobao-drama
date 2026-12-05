# Như Nguyệt 1077, tập nhỏ 6: Nuôi voi chiến

**Loạt:** Như Nguyệt 1077, tập nhỏ 6/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `nn1077-n6-nuoi-voi-chien-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 6, trước tập chính "Chi Lăng, đường đến sông". Đoàn voi lên ải là dựng lại.
- **Mạch (cả 4 clip Anh Tư vừa đi cạnh voi vừa nói):** "cai giao em dắt voi… thật ra voi dắt em" (đảo ngược, gag bằng hình) → "gánh hai sọt chuối, đến trưa còn hai cái sọt" (vòi voi lấy dần) → đoàn voi lên ải Quyết Lý cho quân Thân Cảnh Phúc → kết (kho câu hài #17): "voi không thèm nhìn ai, chỉ ăn chuối của em… thánh nhân đãi kẻ khù khờ, voi cũng thế".

**Lịch sử:**
- **Sử chép (B):** sử Tống chép quân Lý dùng voi chiến chặn quân Tống ở ải Quyết Lý, Lạng Sơn; tướng chỉ huy là Thân Cảnh Phúc.
- **Hư cấu:** Anh Tư cho voi ăn, đoàn voi đi qua trại, lời thoại.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | VD · Đường núi lên ải, dắt voi chiến | Anh Tư | Cai đội giao em dắt voi lên ải. Thật ra… voi dắt em. Nó đi đâu, em theo đấy. |
| 2 | VD · Đường núi lên ải, dắt voi chiến | Anh Tư | Voi ăn một bữa bằng cả đội em ăn ba ngày. Em gánh hai sọt chuối… đến trưa còn hai cái sọt. |
| 3 | VD · Đường núi lên ải, dắt voi chiến | Anh Tư | Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc. Giặc mà gặp voi… chắc phải nghĩ lại đường về. |
| 4 | VD · Đường núi lên ải, dắt voi chiến | Anh Tư | Voi chiến không thèm nhìn ai, chỉ ăn chuối của em. Thánh nhân đãi kẻ khù khờ… voi cũng thế. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-n6-nuoi-voi-chien-1.mp4 nn1077-n6-nuoi-voi-chien-2.mp4 nn1077-n6-nuoi-voi-chien-3.mp4
```

(ra `nn1077-n6-nuoi-voi-chien-1-cuoi.png`, `nn1077-n6-nuoi-voi-chien-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh VD · Đường núi lên ải, dắt voi chiến** (clip 1): lưu thành `nn1077-n6-nuoi-voi-chien-canh-VD.png`
```
Cinematic shot of a winding dirt road through a green valley climbing toward misty limestone mountains, one big war elephant with a mahout in brown cotton on its neck walking slowly, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking beside it with two baskets of cut banana trunk on a bamboo shoulder pole, a small column of foot soldiers and two more elephants further back, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh VD · Đường núi lên ải, dắt voi chiến
File Muse đặt tên: `nn1077-n6-nuoi-voi-chien-1.mp4` · Ảnh khung đầu: `nn1077-n6-nuoi-voi-chien-canh-VD.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (1.5–9.2s):** "Cai đội giao em dắt voi lên ải. Thật ra… voi dắt em. Nó đi đâu, em theo đấy."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 1.5s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội giao em dắt voi lên ải. Thật ra, voi dắt em. Nó đi đâu, em theo đấy." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the first 1.5 seconds: the squad leader slaps the shoulder pole with the two banana baskets onto Anh Tư's shoulder and points up the road toward the mountains without a word; Anh Tư sets off beside the elephant; then walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, soft morning light, while he walks along the valley road beside the big war elephant with two baskets of banana trunk on his shoulder pole, talking to the camera like telling a friend; the elephant suddenly turns toward a bush by the road and Anh Tư is pulled along after it, then it turns back to the road and he follows again; only Anh Tư speaks, the squad leader never speaks. SCENE VD (keep IDENTICAL in every clip of this scene): a winding dirt road through a green valley climbing toward the misty limestone mountains of the northern border in early 1077; EXACTLY ONE big war elephant with a Lý mahout in brown cotton sitting on its neck walks slowly along the road; Anh Tư walks beside it carrying two baskets of cut banana trunk on a bamboo shoulder pole; further back a small column of Lý foot soldiers and two more elephants; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, on the road north to the border passes. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: heavy slow elephant steps, the shoulder pole creaking, birds, wind in the grass; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư following the elephant back onto the road, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh VD · Đường núi lên ải, dắt voi chiến · nối liền clip trước
File Muse đặt tên: `nn1077-n6-nuoi-voi-chien-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-n6-nuoi-voi-chien-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Voi ăn một bữa bằng cả đội em ăn ba ngày. Em gánh hai sọt chuối… đến trưa còn hai cái sọt."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Voi ăn một bữa bằng cả đội em ăn ba ngày. Em gánh hai sọt chuối, đến trưa còn hai cái sọt." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, soft morning light, while he walks along the valley road beside the big war elephant with two baskets of banana trunk on his shoulder pole, talking to the camera like telling a friend; as he talks the elephant's trunk keeps reaching back over his shoulder and pulling banana trunk out of the baskets one piece after another; on the last words he tilts the baskets toward the camera: both are empty; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a winding dirt road through a green valley climbing toward the misty limestone mountains of the northern border in early 1077; EXACTLY ONE big war elephant with a Lý mahout in brown cotton sitting on its neck walks slowly along the road; Anh Tư walks beside it carrying two baskets of cut banana trunk on a bamboo shoulder pole; further back a small column of Lý foot soldiers and two more elephants; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư following the elephant back onto the road; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, on the road north to the border passes. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: heavy slow elephant steps, the shoulder pole creaking, birds, wind in the grass; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư showing the two empty baskets, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh VD · Đường núi lên ải, dắt voi chiến · nối liền clip trước
File Muse đặt tên: `nn1077-n6-nuoi-voi-chien-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-n6-nuoi-voi-chien-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc. Giặc mà gặp voi… chắc phải nghĩ lại đường về."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc. Giặc mà gặp voi, chắc phải nghĩ lại đường về." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, soft morning light, while he walks along the valley road beside the big war elephant with two baskets of banana trunk on his shoulder pole, talking to the camera like telling a friend; the road climbs and opens on a view of the misty limestone passes ahead; Anh Tư points up toward the passes, then looks up at the huge elephant beside him with respect and nods; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a winding dirt road through a green valley climbing toward the misty limestone mountains of the northern border in early 1077; EXACTLY ONE big war elephant with a Lý mahout in brown cotton sitting on its neck walks slowly along the road; Anh Tư walks beside it carrying two baskets of cut banana trunk on a bamboo shoulder pole; further back a small column of Lý foot soldiers and two more elephants; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư showing the two empty baskets; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, on the road north to the border passes. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: heavy slow elephant steps, the shoulder pole creaking, birds, wind in the grass; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư looking up at the elephant with respect, the passes ahead, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh VD · Đường núi lên ải, dắt voi chiến · nối liền clip trước
File Muse đặt tên: `nn1077-n6-nuoi-voi-chien-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-n6-nuoi-voi-chien-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Voi chiến không thèm nhìn ai, chỉ ăn chuối của em. Thánh nhân đãi kẻ khù khờ… voi cũng thế."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Voi chiến không thèm nhìn ai, chỉ ăn chuối của em. Thánh nhân đãi kẻ khù khờ, voi cũng thế." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, soft morning light, while he walks along the valley road beside the big war elephant with two baskets of banana trunk on his shoulder pole, talking to the camera like telling a friend; a soldier walking past holds out a banana trunk to the elephant, which ignores him completely; then the elephant gently takes the last piece from Anh Tư's hand and pats his head once with its trunk; the mahout shrugs; Anh Tư looks at the camera with a small proud smile; only Anh Tư speaks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a winding dirt road through a green valley climbing toward the misty limestone mountains of the northern border in early 1077; EXACTLY ONE big war elephant with a Lý mahout in brown cotton sitting on its neck walks slowly along the road; Anh Tư walks beside it carrying two baskets of cut banana trunk on a bamboo shoulder pole; further back a small column of Lý foot soldiers and two more elephants; the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet at the start. The previous clip ended on: Anh Tư looking up at the elephant with respect, the passes ahead; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. Đại Việt, Lý dynasty, early 1077, on the road north to the border passes. LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne). Audio: heavy slow elephant steps, the shoulder pole creaking, birds, wind in the grass; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the elephant patting Anh Tư's head, his small proud smile, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Được giao / dắt voi chiến lên ải
```

Hook dự phòng:
```
Thánh nhân / đãi kẻ khù khờ… / voi cũng thế
```

**Tiêu đề:**
```
Nuôi voi chiến | Như Nguyệt 1077 tập nhỏ 6/10
```

**Mô tả và hashtag:**
```
Anh Tư được giao dắt voi chiến lên ải… thật ra là voi dắt Anh Tư 😅 Gánh hai sọt chuối, đến trưa còn hai cái sọt. Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc chặn giặc. Voi không thèm nhìn ai, chỉ ăn chuối của Anh Tư: thánh nhân đãi kẻ khù khờ. Đây là tập nhỏ 6/10 của loạt Như Nguyệt 1077. Bạn đã từng đứng gần một con voi chưa? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #anhtu #lythuongkiet
```

**Bình luận ghim:**
```
Tối nay 19h: tập 6 "Chi Lăng, đường đến sông" 🐘
```

**Mẫu trả lời 60 phút đầu:**
1. (Về voi chiến) "Sử Tống chép quân Lý dùng voi chặn ở ải Quyết Lý; cảnh cho voi ăn là tưởng tượng."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Nuôi voi chiến | Như Nguyệt 1077 tập nhỏ 6/10 #Shorts
```

**Mô tả:**
```
Anh Tư được giao dắt voi chiến lên ải… thật ra là voi dắt Anh Tư 😅 Gánh hai sọt chuối, đến trưa còn hai cái sọt. Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc chặn giặc. Voi không thèm nhìn ai, chỉ ăn chuối của Anh Tư: thánh nhân đãi kẻ khù khờ. Tập nhỏ của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #lythuongkiet
```

**Thẻ:**
```
voi chiến, thân cảnh phúc, quân nhà lý, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Như Nguyệt 1077: nuôi voi chiến 🐘

Anh Tư được giao dắt voi chiến lên ải… thật ra là voi dắt Anh Tư 😅 Gánh hai sọt chuối, đến trưa còn hai cái sọt. Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc chặn giặc. Voi không thèm nhìn ai, chỉ ăn chuối của Anh Tư: thánh nhân đãi kẻ khù khờ.

Bạn đã từng đứng gần một con voi chưa? 👇

#NhuNguyet1077 #LyThuongKiet #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-n6-nuoi-voi-chien.plan.txt nn1077-n6-nuoi-voi-chien.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: POV: Được giao / dắt voi chiến lên ải
end: Tối nay 19h / Chi Lăng, / đường đến sông →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-n6-nuoi-voi-chien-1.mp4 | Đường lên ải · đầu năm 1077 · dựng lại
clip: nn1077-n6-nuoi-voi-chien-2.mp4 |  | chuyen=cat
clip: nn1077-n6-nuoi-voi-chien-3.mp4 | Ải Quyết Lý | chuyen=cat
clip: nn1077-n6-nuoi-voi-chien-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 1.5-9.2 | Cai đội giao em / dắt voi lên ải. / Thật ra… / voi dắt em. / Nó đi đâu, / em theo đấy.
sub: 2 | 0.4-9.2 | Voi ăn một bữa / bằng cả đội em / ăn ba ngày. / Em gánh hai sọt chuối… / đến trưa / còn hai cái sọt.
sub: 3 | 0.4-9.2 | Đoàn voi này / lên ải Quyết Lý / cho quân Thân Cảnh Phúc. / Giặc mà gặp voi… / chắc phải / nghĩ lại đường về.
sub: 4 | 0.4-9.2 | Voi chiến / không thèm nhìn ai, / chỉ ăn chuối của em. / Thánh nhân / đãi kẻ khù khờ… / voi cũng thế.
```

