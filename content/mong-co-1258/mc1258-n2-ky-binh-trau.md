# Mông Cổ 1258, tập nhỏ 2: Kỵ binh trâu

**Loạt:** Mông Cổ 1258, tập nhỏ 2/10 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **tập nhỏ, đăng 12h · 4 clip**

**File Muse đặt tên:** `mc1258-n2-ky-binh-trau-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Tập nhỏ 12h ngày 23/1. Nối tập 1 ("mai ra biên giới canh tiếp"): Anh Tư đã ở chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao.
- **Làm lại 09/12 cho hài (anh dặn: đi nói thì phải nói hài).** Khung hài 4 nhịp, mỗi clip có một cái cười bằng hình:
- 1. Gieo: lính Mông Cổ mỗi người mấy con ngựa, "đồn mình cả chòi có đúng… một con trâu" (trâu quay sang nhìn, nhai).
- 2. Đẩy: "em quyết luyện thành kỵ binh, ngựa không có thì cưỡi trâu… trâu cũng bốn chân, chỉ hơi chậm" (ngồi oai như tướng, trâu không nhúc nhích).
- 3. Lật: "hô một tiếng xung phong! trâu nhìn em, nhai cỏ, rồi nằm xuống giữa vũng bùn, cả đồn vỗ tay" (zoom giật vào mặt dính bùn).
- 4. Chốt: "cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Từ mai mày đi cày" (cai đặt cái ách lên vai), cẩu lên lộ cả thung lũng.

**Lịch sử:**
- **Sử và hiểu biết chung (B):** kỵ binh Mông Cổ thường mang nhiều ngựa dự bị mỗi người khi hành quân xa; quân Trần chủ yếu là bộ binh và thủy binh.
- **Hư cấu:** con trâu, toàn bộ lời Anh Tư.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Nghe đồn lính Mông Cổ mỗi người mấy con ngựa. Đồn mình cả chòi có đúng… một con trâu. |
| 2 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Em quyết luyện thành kỵ binh. Ngựa không có, thì cưỡi trâu. Trâu cũng bốn chân, chỉ hơi… chậm. |
| 3 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Hô một tiếng: xung phong! Trâu nhìn em, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cả đồn vỗ tay. |
| 4 | BGT · Chòi canh biên giới, con trâu của đồn | Anh Tư | Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Từ mai mày đi cày. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-n2-ky-binh-trau-1.mp4 mc1258-n2-ky-binh-trau-2.mp4 mc1258-n2-ky-binh-trau-3.mp4
```

(ra `mc1258-n2-ky-binh-trau-1-cuoi.png`, `mc1258-n2-ky-binh-trau-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh BGT · Chòi canh biên giới, con trâu của đồn** (clip 1): lưu thành `mc1258-n2-ky-binh-trau-canh-BGT.png`
```
Cinematic misty-morning shot of a border watch post on a high ridge above a wide river valley, a tall bamboo watchtower with a big war drum, a sharpened bamboo palisade, a thatched hut, layers of mist in the valley and blue mountain ridges, a few soldiers on guard, a trader with a laden pack horse on the trail, a big sleepy grey water buffalo tied to a post beside a wide mud puddle, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, walking along the ridge trail, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh BGT · Chòi canh biên giới, con trâu của đồn
File Muse đặt tên: `mc1258-n2-ky-binh-trau-1.mp4` · Ảnh khung đầu: `mc1258-n2-ky-binh-trau-canh-BGT.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Nghe đồn lính Mông Cổ mỗi người mấy con ngựa. Đồn mình cả chòi có đúng… một con trâu."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nghe đồn lính Mông Cổ mỗi người mấy con ngựa. Đồn mình cả chòi có đúng, một con trâu." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm; walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like telling a friend; cold misty morning on the ridge; in the background soldiers sharpen bamboo stakes, one hangs washing on the palisade, mist rolls in the valley below; he counts several horses on his fingers with wide eyes, then stops beside the big sleepy buffalo tied at the post, which slowly turns its head and stares at him, chewing; he points at it with a flat face; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE BGT (keep IDENTICAL in every clip of this scene): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư pointing at the chewing buffalo, flat face, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```
**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** "Đồn biên giới quân Trần" (ô chàm, Trần) 0.6–4s


## Clip 2 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ky-binh-trau-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-n2-ky-binh-trau-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Em quyết luyện thành kỵ binh. Ngựa không có, thì cưỡi trâu. Trâu cũng bốn chân, chỉ hơi… chậm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Em quyết luyện thành kỵ binh. Ngựa không có, thì cưỡi trâu. Trâu cũng bốn chân, chỉ hơi, chậm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium shot, 50mm, the camera keeps the same distance, one continuous shot: Anh Tư unties the rope, climbs onto the buffalo's broad back with great effort, sits up straight like a general, raises a bamboo stick like a sabre and speaks to the camera proudly during a slow push-in toward his proud face; the buffalo does not move at all; only Anh Tư speaks. Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư pointing at the chewing buffalo, flat face; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư sitting proudly on the motionless buffalo, stick raised, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ky-binh-trau-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-n2-ky-binh-trau-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hô một tiếng: xung phong! Trâu nhìn em, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cả đồn vỗ tay."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hô một tiếng: xung phong! Trâu nhìn em, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cả đồn vỗ tay." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: medium-wide shot, 35mm, locked camera: Anh Tư kicks his heels and points the stick forward; the buffalo turns its head, looks back at him, keeps chewing, walks two slow steps into the mud puddle and lies down in it with a big splash, Anh Tư still on its back, sinking to the waist; behind him the soldiers stop working and clap; on the last words a comic snap zoom onto Anh Tư's mud-splattered face; only Anh Tư speaks. Comic snap zoom: a fast optical punch-in on the face in under a second, then a hard hold; camera body does not travel. Locked-off shot, done right: the camera is perfectly still as if on a heavy tripod, no drift, no breathing, no zoom; only the people, the water and the light move. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư sitting proudly on the motionless buffalo, stick raised; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư in the mud on the lying buffalo, soldiers clapping, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh BGT · Chòi canh biên giới, con trâu của đồn · nối liền clip trước
File Muse đặt tên: `mc1258-n2-ky-binh-trau-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `mc1258-n2-ky-binh-trau-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Từ mai mày đi cày."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cai đội bảo: kỵ binh trâu chưa đánh được giặc, nhưng cày được ruộng. Từ mai mày đi cày." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: one continuous shot: medium, 50mm, the squad leader walks into frame and drops a wooden plough yoke onto Anh Tư's muddy shoulder without a word; Anh Tư, covered in mud, looks at the yoke, then at the camera, deadpan; then a slow crane up and backward, the bamboo watchtower as the foreground anchor, reveals the whole ridge, Anh Tư and the buffalo tiny in the mud, and the vast Thao river valley in layers of mist; only Anh Tư speaks. Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): a Trần border watch post on a high ridge above the wide valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a laden pack horse walks the trail; the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet; Anh Tư walks along the ridge trail. A big sleepy grey water buffalo with a rope through its nose is tied to a post beside a wide mud puddle near the hut. The previous clip ended on: Anh Tư in the mud on the lying buffalo, soldiers clapping; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, late 1257, a Trần border watch post above the Thao river. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind on the ridge, a horse's bells, far birds, the bamboo creaking; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the vast misty valley, Anh Tư and the buffalo tiny in the mud, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Giặc có ngựa… / đồn mình có một con trâu
```

Hook dự phòng:
```
Kỵ binh trâu / chưa đánh được giặc
```

**Tiêu đề:**
```
Kỵ binh trâu | Mông Cổ 1258 tập nhỏ 2/10
```

**Mô tả và hashtag:**
```
Nghe đồn lính Mông Cổ mỗi người mấy con ngựa, còn đồn của Anh Tư có đúng một con trâu 🐃 Anh Tư quyết luyện thành kỵ binh: hô xung phong, trâu nhìn, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Đây là tập nhỏ 2/10 của loạt Mông Cổ 1258. Bạn chọn cưỡi ngựa Mông Cổ hay trâu nhà mình? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Tối nay 19h: tập 2 "Sửa khí giới cả nước" ⚒️
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi ngựa) "Kỵ binh Mông Cổ hay mang nhiều ngựa dự bị khi đi xa; quân Trần mạnh về bộ binh và thủy binh."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Kỵ binh trâu | Mông Cổ 1258 tập nhỏ 2/10 #Shorts
```

**Mô tả:**
```
Nghe đồn lính Mông Cổ mỗi người mấy con ngựa, còn đồn của Anh Tư có đúng một con trâu 🐃 Anh Tư quyết luyện thành kỵ binh: hô xung phong, trâu nhìn, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Tập nhỏ của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
kỵ binh mông cổ, cưỡi trâu, lính nhà trần, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có tập nhỏ Mông Cổ 1258: kỵ binh trâu 🐃

Nghe đồn lính Mông Cổ mỗi người mấy con ngựa, còn đồn của Anh Tư có đúng một con trâu 🐃 Anh Tư quyết luyện thành kỵ binh: hô xung phong, trâu nhìn, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng.

Bạn chọn cưỡi ngựa Mông Cổ hay trâu nhà mình? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-n2-ky-binh-trau.plan.txt mc1258-n2-ky-binh-trau.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Giặc có ngựa… / đồn mình có một con trâu
end: Tối nay 19h / Sửa khí giới cả nước →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-n2-ky-binh-trau-1.mp4 | Biên giới · cuối năm 1257
clip: mc1258-n2-ky-binh-trau-2.mp4 |  | chuyen=cat
clip: mc1258-n2-ky-binh-trau-3.mp4 |  | chuyen=cat
clip: mc1258-n2-ky-binh-trau-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Nghe đồn lính Mông Cổ / mỗi người mấy con ngựa. / Đồn mình / cả chòi / có đúng… một con trâu.
sub: 2 | 0.4-9.2 | Em quyết / luyện thành kỵ binh. / Ngựa không có, / thì cưỡi trâu. / Trâu cũng bốn chân, / chỉ hơi… chậm.
sub: 3 | 0.4-9.2 | Hô một tiếng: xung phong! / Trâu nhìn em, / nhai cỏ, / rồi nằm xuống / giữa vũng bùn. / Cả đồn vỗ tay.
sub: 4 | 0.4-9.2 | Cai đội bảo: / kỵ binh trâu / chưa đánh được giặc… / nhưng cày được ruộng. / Từ mai / mày đi cày.

chu: 1 | 0.6-4.0 | Đồn biên giới quân Trần | ly
```

