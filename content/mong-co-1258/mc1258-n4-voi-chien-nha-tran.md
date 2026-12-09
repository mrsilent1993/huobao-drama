# Mông Cổ 1258, tập nhỏ 4: Voi chiến nhà Trần

**Loạt:** Mông Cổ 1258, tập nhỏ 4/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `mc1258-n4-voi-chien-nha-tran-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 25/1. Đi và nói, khung hài 4 nhịp:
- 1. Gieo: được giao tắm cho voi chiến: "voi to bằng cái chòi canh, em to bằng… cái chân voi".
- 2. Đẩy: ngựa giặc thấp, đứng cạnh voi chỉ cao bằng bụng voi, "em thấy mình thắng chắc".
- 3. Lật: Anh Tư đánh rơi nồi đồng, "choang" một tiếng, voi rống, lùi ba bước, ngồi đè lên chòi trống (không ai ở gần).
- 4. Chốt: cai đội: "voi to hơn ngựa giặc, chẳng sợ gì… chỉ sợ voi sợ. Từ mai mày cấm cầm nồi"; cẩu lên lộ đồng Bình Lệ Nguyên.
- **Gài cho tập chính 4:** voi giật mình vì tiếng động lớn, tối nay voi quay đầu giữa trận.

**Lịch sử:**
- **Sử chép (A):** quân Trần có voi chiến; ở Bình Lệ Nguyên vua Trần Thái Tông dàn quân có voi.
- **Hư cấu:** toàn bộ lời Anh Tư, chuyện cái nồi.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên | Anh Tư | Về đại quân, em được giao tắm cho voi chiến. Voi to bằng cái chòi canh, em to bằng… cái chân voi. |
| 2 | TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên | Anh Tư | Ngựa giặc thấp, bờm dày. Đứng cạnh voi chỉ cao bằng cái bụng voi. Em thấy mình thắng chắc. |
| 3 | TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên | Anh Tư | Rồi em đánh rơi cái nồi đồng. Choang một tiếng, voi rống lên, lùi ba bước, ngồi đè lên chòi. |
| 4 | TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên | Anh Tư | Cai đội bảo: voi to hơn ngựa giặc, chẳng sợ gì… chỉ sợ voi sợ. Từ mai mày cấm cầm nồi. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-n4-voi-chien-nha-tran-1.mp4 mc1258-n4-voi-chien-nha-tran-2.mp4 mc1258-n4-voi-chien-nha-tran-3.mp4
```

(ra `mc1258-n4-voi-chien-nha-tran-1-cuoi.png`, `mc1258-n4-voi-chien-nha-tran-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên** (clip 1): lưu thành `mc1258-n4-voi-chien-nha-tran-canh-TV.png`
```
Cinematic misty-morning shot of four huge grey war elephants standing in a row in a shallow stream with mahouts on their necks, a thatched feed shed piled with banana trunks and sugar cane on the bank, a small cooking fire with a big bronze rice pot, soldiers carrying water, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, standing knee-deep in the water scrubbing an elephant's huge leg with a coconut-husk brush, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên
File Muse đặt tên: `mc1258-n4-voi-chien-nha-tran-1.mp4` · Ảnh khung đầu: `mc1258-n4-voi-chien-nha-tran-canh-TV.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Về đại quân, em được giao tắm cho voi chiến. Voi to bằng cái chòi canh, em to bằng… cái chân voi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Về đại quân, em được giao tắm cho voi chiến. Voi to bằng cái chòi canh, em to bằng, cái chân voi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm; walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning by the stream; in the background mahouts wash the elephants, one elephant sprays water over its own back, a soldier stacks banana trunks; he scrubs the huge grey leg, then stands beside it and measures himself against it with his hand: he only reaches its knee; the elephant lifts its trunk and drips water on his head; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE TV (keep IDENTICAL in every clip of this scene): the war-elephant lines of the Trần army in a camp by a shallow stream near Bình Lệ Nguyên, cold misty morning in the last lunar month of 1257: four huge grey war elephants stand in a row in the shallow water, mahouts on their necks; a thatched feed shed piled with banana trunks and sugar cane on the bank; a small cooking fire with a big bronze rice pot; Trần soldiers carry water; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư in the water with a big coconut-husk brush, scrubbing the nearest elephant's leg. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, the war-elephant camp of the Trần army near Bình Lệ Nguyên. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: water splashing, elephants rumbling and flapping their ears, a fire crackling, far drums; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư measuring himself against the elephant's leg, water dripping on him, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên · nối liền clip trước
File Muse đặt tên: `mc1258-n4-voi-chien-nha-tran-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-n4-voi-chien-nha-tran-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ngựa giặc thấp, bờm dày. Đứng cạnh voi chỉ cao bằng cái bụng voi. Em thấy mình thắng chắc."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ngựa giặc thấp, bờm dày. Đứng cạnh voi chỉ cao bằng cái bụng voi. Em thấy mình thắng chắc." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning by the stream; in the background mahouts wash the elephants, one elephant sprays water over its own back, a soldier stacks banana trunks; he wades out, holds his hand flat at the height of a small horse, then raises it to the elephant's belly and grins proudly, puffing out his chest; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the war-elephant lines of the Trần army in a camp by a shallow stream near Bình Lệ Nguyên, cold misty morning in the last lunar month of 1257: four huge grey war elephants stand in a row in the shallow water, mahouts on their necks; a thatched feed shed piled with banana trunks and sugar cane on the bank; a small cooking fire with a big bronze rice pot; Trần soldiers carry water; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư in the water with a big coconut-husk brush, scrubbing the nearest elephant's leg. The previous clip ended on: Anh Tư measuring himself against the elephant's leg, water dripping on him; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, the war-elephant camp of the Trần army near Bình Lệ Nguyên. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: water splashing, elephants rumbling and flapping their ears, a fire crackling, far drums; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư grinning proudly, chest puffed out, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên · nối liền clip trước
File Muse đặt tên: `mc1258-n4-voi-chien-nha-tran-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-n4-voi-chien-nha-tran-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Rồi em đánh rơi cái nồi đồng. Choang một tiếng, voi rống lên, lùi ba bước, ngồi đè lên chòi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Rồi em đánh rơi cái nồi đồng. Choang một tiếng, voi rống lên, lùi ba bước, ngồi đè lên chòi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning by the stream; in the background mahouts wash the elephants, one elephant sprays water over its own back, a soldier stacks banana trunks; he picks up the big bronze rice pot by the fire and it slips from his hands onto a stone with a loud clang; the nearest elephant trumpets, takes three heavy steps back and sits down slowly on the empty thatched feed shed, which sags flat under it like a cushion; nobody is near the shed, nobody is hurt; Anh Tư freezes, holding the pot lid; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the war-elephant lines of the Trần army in a camp by a shallow stream near Bình Lệ Nguyên, cold misty morning in the last lunar month of 1257: four huge grey war elephants stand in a row in the shallow water, mahouts on their necks; a thatched feed shed piled with banana trunks and sugar cane on the bank; a small cooking fire with a big bronze rice pot; Trần soldiers carry water; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư in the water with a big coconut-husk brush, scrubbing the nearest elephant's leg. The previous clip ended on: Anh Tư grinning proudly, chest puffed out; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, the war-elephant camp of the Trần army near Bình Lệ Nguyên. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: water splashing, elephants rumbling and flapping their ears, a fire crackling, far drums; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the elephant sitting on the flattened empty shed, Anh Tư frozen with the pot lid, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh TV · Trại voi chiến bên suối, gần Bình Lệ Nguyên · nối liền clip trước
File Muse đặt tên: `mc1258-n4-voi-chien-nha-tran-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `mc1258-n4-voi-chien-nha-tran-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cai đội bảo: voi to hơn ngựa giặc, chẳng sợ gì… chỉ sợ voi sợ. Từ mai mày cấm cầm nồi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo: voi to hơn ngựa giặc, chẳng sợ gì, chỉ sợ voi sợ. Từ mai mày cấm cầm nồi." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: one continuous shot: medium, 50mm, the squad leader takes the pot from Anh Tư's hands without a word and walks away with it; Anh Tư looks at his empty hands, then at the camera; then a slow crane up and backward, the elephant's huge ear as the foreground anchor, reveals the whole camp by the stream and, beyond the trees, the wide plain of Bình Lệ Nguyên in the morning mist with the far dust of the enemy; Anh Tư tiny by the elephants; only Anh Tư speaks. Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the war-elephant lines of the Trần army in a camp by a shallow stream near Bình Lệ Nguyên, cold misty morning in the last lunar month of 1257: four huge grey war elephants stand in a row in the shallow water, mahouts on their necks; a thatched feed shed piled with banana trunks and sugar cane on the bank; a small cooking fire with a big bronze rice pot; Trần soldiers carry water; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư in the water with a big coconut-husk brush, scrubbing the nearest elephant's leg. The previous clip ended on: the elephant sitting on the flattened empty shed, Anh Tư frozen with the pot lid; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the last lunar month of 1257, the war-elephant camp of the Trần army near Bình Lệ Nguyên. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: water splashing, elephants rumbling and flapping their ears, a fire crackling, far drums; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the camp and the wide misty plain, Anh Tư tiny by the elephants, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Voi to hơn ngựa giặc / chỉ sợ… voi sợ
```

Hook dự phòng:
```
Voi chẳng sợ gì / chỉ sợ voi sợ
```

**Tiêu đề:**
```
Voi chiến nhà Trần | Mông Cổ 1258 tập nhỏ 4/10
```

**Mô tả và hashtag:**
```
Anh Tư được giao tắm cho voi chiến: voi to bằng cái chòi canh, Anh Tư to bằng cái chân voi 🐘 Ngựa giặc đứng cạnh chỉ cao bằng bụng voi, thắng chắc rồi… cho đến khi Anh Tư đánh rơi cái nồi đồng. Cai đội bảo: voi chẳng sợ gì, chỉ sợ voi sợ. Đây là tập nhỏ 4/10 của loạt Mông Cổ 1258. Voi chiến hay kỵ binh, bạn chọn bên nào? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Tối nay 19h: tập 4 "Bình Lệ Nguyên" ⚔️
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi voi sợ tiếng động) "Voi chiến được luyện nhiều năm, nhưng tiếng động lạ và tên bắn vẫn làm voi hoảng; tối nay xem chuyện ở Bình Lệ Nguyên."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Voi chiến nhà Trần | Mông Cổ 1258 tập nhỏ 4/10 #Shorts
```

**Mô tả:**
```
Anh Tư được giao tắm cho voi chiến: voi to bằng cái chòi canh, Anh Tư to bằng cái chân voi 🐘 Ngựa giặc đứng cạnh chỉ cao bằng bụng voi, thắng chắc rồi… cho đến khi Anh Tư đánh rơi cái nồi đồng. Cai đội bảo: voi chẳng sợ gì, chỉ sợ voi sợ. Tập nhỏ của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
voi chiến, nhà trần, bình lệ nguyên, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Mông Cổ 1258: voi chiến nhà trần 🐘

Anh Tư được giao tắm cho voi chiến: voi to bằng cái chòi canh, Anh Tư to bằng cái chân voi 🐘 Ngựa giặc đứng cạnh chỉ cao bằng bụng voi, thắng chắc rồi… cho đến khi Anh Tư đánh rơi cái nồi đồng. Cai đội bảo: voi chẳng sợ gì, chỉ sợ voi sợ.

Voi chiến hay kỵ binh, bạn chọn bên nào? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-n4-voi-chien-nha-tran.plan.txt mc1258-n4-voi-chien-nha-tran.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Voi to hơn ngựa giặc / chỉ sợ… voi sợ
end: Tối nay 19h / Bình Lệ Nguyên →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-n4-voi-chien-nha-tran-1.mp4 | Bình Lệ Nguyên · tháng Chạp 1257
clip: mc1258-n4-voi-chien-nha-tran-2.mp4 |  | chuyen=cat
clip: mc1258-n4-voi-chien-nha-tran-3.mp4 |  | chuyen=cat
clip: mc1258-n4-voi-chien-nha-tran-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Về đại quân, / em được giao / tắm cho voi chiến. / Voi to bằng / cái chòi canh, / em to bằng… cái chân voi.
sub: 2 | 0.4-9.2 | Ngựa giặc / thấp, bờm dày. / Đứng cạnh voi / chỉ cao bằng / cái bụng voi. / Em thấy mình thắng chắc.
sub: 3 | 0.4-9.2 | Rồi em đánh rơi / cái nồi đồng. / Choang một tiếng, / voi rống lên, / lùi ba bước, / ngồi đè lên chòi.
sub: 4 | 0.4-9.2 | Cai đội bảo: / voi to hơn ngựa giặc, / chẳng sợ gì… / chỉ sợ voi sợ. / Từ mai / mày cấm cầm nồi.
```

