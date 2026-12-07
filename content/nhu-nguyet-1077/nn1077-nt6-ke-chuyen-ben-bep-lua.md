# Như Nguyệt 1077, ngoại truyện 6: Kể chuyện bên bếp lửa

**Loạt:** Như Nguyệt 1077, ngoại truyện 6/6 · **4 clip, khoảng 0 phút 39 giây**, một bản dùng chung TikTok, YouTube, Facebook · **ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm**

**File Muse đặt tên:** `nn1077-nt6-ke-chuyen-ben-bep-lua-1..4.mp4` · **Người nói:** Anh Tư. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Ngoại truyện 6/6, có gắn link: **Sách Truyện kể Anh Hùng Lịch Sử Việt Nam (~10%)**.
- **Mạch (máy trôi quanh vòng người bên bếp lửa, nói liền mạch):** cả xóm ngồi nghe, "em là người kể hay nhất xóm" (gieo) → bó tre phình dần: một bó, mười bó, "một mình cắm hết bờ sông" (callback c4 cắm tre) → lật: "thế Thái úy làm gì?" … "Thái úy đưa tre cho em" (callback n10 Thái úy) → "chuyện thật đã đủ hay rồi, khỏi cần bịa", từ đó kể đúng sách.
- Chỉ người lớn quanh bếp, không có trẻ em. Không câu nào chê sách hay nói sách "chữa" được gì.
- **Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** "Chuyện thật đã đủ hay": cuốn sách mở trên bàn, tay anh lật vài trang; không quay bìa có logo nếu không cần.
- Luật link: anh đã dùng thật món này; bài ghi "Tiếp thị liên kết · Video AI tái hiện."; clip Muse không bao bì, không logo; không nói công dụng sức khỏe; nhân vật không chê sản phẩm.

**Lịch sử:**
- **Hư cấu:** toàn bộ. Lý Thường Kiệt chỉ được nhắc tên ("Thái úy"), không xuất hiện.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | NT6 · Bếp lửa nhà tranh tối rét | Anh Tư | Tối rét, cả xóm ngồi quanh bếp nghe em kể chuyện giữ sông. Em là người kể hay nhất xóm. |
| 2 | NT6 · Bếp lửa nhà tranh tối rét | Anh Tư | Hôm đầu, em chặt một bó tre. Hôm sau, mười bó. Hôm nay… em một mình cắm hết bờ sông. |
| 3 | NT6 · Bếp lửa nhà tranh tối rét | Anh Tư | Ông lão hỏi: thế Thái úy làm gì? Em nghĩ mãi, bảo: Thái úy… đưa tre cho em. |
| 4 | NT6 · Bếp lửa nhà tranh tối rét | Anh Tư | Ông lão cười: chuyện thật đã đủ hay rồi, khỏi cần bịa. Từ hôm ấy em kể đúng sách. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py nn1077-nt6-ke-chuyen-ben-bep-lua-1.mp4 nn1077-nt6-ke-chuyen-ben-bep-lua-2.mp4 nn1077-nt6-ke-chuyen-ben-bep-lua-3.mp4
```

(ra `nn1077-nt6-ke-chuyen-ben-bep-lua-1-cuoi.png`, `nn1077-nt6-ke-chuyen-ben-bep-lua-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh NT6 · Bếp lửa nhà tranh tối rét** (clip 1): lưu thành `nn1077-nt6-ke-chuyen-ben-bep-lua-canh-NT6.png`
```
Cinematic low-key firelight shot inside a thatched house on a cold evening, a hearth fire on the earthen floor with a steaming clay pot on three stones, adult villagers only sitting on low stools in a circle around the fire wrapped in brown cloth, an old man with a thin white beard closest to the fire, Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces, sitting among them telling a story with big gestures, Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor (only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate armor, no flags or banners, no readable writing, realistic, vertical 9:16. Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.
```

## Clip 1 · cảnh NT6 · Bếp lửa nhà tranh tối rét
File Muse đặt tên: `nn1077-nt6-ke-chuyen-ben-bep-lua-1.mp4` · Ảnh khung đầu: `nn1077-nt6-ke-chuyen-ben-bep-lua-canh-NT6.png` (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Tối rét, cả xóm ngồi quanh bếp nghe em kể chuyện giữ sông. Em là người kể hay nhất xóm."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank with reeds and a grey sky unless this scene is one.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Tối rét, cả xóm ngồi quanh bếp nghe em kể chuyện giữ sông. Em là người kể hay nhất xóm." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around the circle at the height of the seated people, 35mm, low-key firelight from the hearth as the one warm pool of light, steam from the clay pot, small embers; he talks to the camera and to the listeners like a storyteller; medium shot, 50mm; he leans toward the fire, pulls his cloth tighter, then puffs up proudly as the listeners lean in; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks. SCENE NT6 (keep IDENTICAL in every clip of this scene): inside a thatched house on a cold winter evening after the war, 1077; a hearth fire on the earthen floor with a clay pot steaming on three stones; adult villagers only sit on low stools and straw mats in a circle around the fire, wrapped in brown cloth; an old man with a thin white beard sits closest to the fire; Anh Tư sits among them telling a story with big gestures. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1077, after the war, a cold evening in a village house. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, the pot bubbling, wind outside, quiet listening; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư puffed up proudly, listeners leaning in, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh NT6 · Bếp lửa nhà tranh tối rét · nối liền clip trước
File Muse đặt tên: `nn1077-nt6-ke-chuyen-ben-bep-lua-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `nn1077-nt6-ke-chuyen-ben-bep-lua-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Hôm đầu, em chặt một bó tre. Hôm sau, mười bó. Hôm nay… em một mình cắm hết bờ sông."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Hôm đầu, em chặt một bó tre. Hôm sau, mười bó. Hôm nay, em một mình cắm hết bờ sông." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around the circle at the height of the seated people, 35mm, low-key firelight from the hearth as the one warm pool of light, steam from the clay pot, small embers; he talks to the camera and to the listeners like a storyteller; his arms open wider with every sentence until he spreads them as wide as he can; behind him the listeners exchange doubtful looks; only Anh Tư speaks, nobody else speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): inside a thatched house on a cold winter evening after the war, 1077; a hearth fire on the earthen floor with a clay pot steaming on three stones; adult villagers only sit on low stools and straw mats in a circle around the fire, wrapped in brown cloth; an old man with a thin white beard sits closest to the fire; Anh Tư sits among them telling a story with big gestures. The previous clip ended on: Anh Tư puffed up proudly, listeners leaning in; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1077, after the war, a cold evening in a village house. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, the pot bubbling, wind outside, quiet listening; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư with arms spread wide, listeners exchanging looks, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh NT6 · Bếp lửa nhà tranh tối rét · nối liền clip trước
File Muse đặt tên: `nn1077-nt6-ke-chuyen-ben-bep-lua-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `nn1077-nt6-ke-chuyen-ben-bep-lua-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ông lão hỏi: thế Thái úy làm gì? Em nghĩ mãi, bảo: Thái úy… đưa tre cho em."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ông lão hỏi: thế Thái úy làm gì? Em nghĩ mãi, bảo: Thái úy, đưa tre cho em." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around the circle at the height of the seated people, 35mm, low-key firelight from the hearth as the one warm pool of light, steam from the clay pot, small embers; he talks to the camera and to the listeners like a storyteller; the old man by the fire narrows his eyes at him; Anh Tư's arms freeze in the air, he slowly lowers them, scratches his head, thinks hard, then answers with a hopeful grin; only Anh Tư speaks, the old man never speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): inside a thatched house on a cold winter evening after the war, 1077; a hearth fire on the earthen floor with a clay pot steaming on three stones; adult villagers only sit on low stools and straw mats in a circle around the fire, wrapped in brown cloth; an old man with a thin white beard sits closest to the fire; Anh Tư sits among them telling a story with big gestures. The previous clip ended on: Anh Tư with arms spread wide, listeners exchanging looks; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1077, after the war, a cold evening in a village house. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, the pot bubbling, wind outside, quiet listening; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư scratching his head with a hopeful grin, the old man squinting, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 4 · cảnh NT6 · Bếp lửa nhà tranh tối rét · nối liền clip trước
File Muse đặt tên: `nn1077-nt6-ke-chuyen-ben-bep-lua-4.mp4` · Ảnh khung đầu: **khung cuối của clip 3** `nn1077-nt6-ke-chuyen-ben-bep-lua-3-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 3 xong mới cắt khung cuối rồi tạo clip này) (tạo video: **không** đính kèm ảnh mẫu Anh Tư)

**Chỉ Anh Tư nói (0.4–9.2s):** "Ông lão cười: chuyện thật đã đủ hay rồi, khỏi cần bịa. Từ hôm ấy em kể đúng sách."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.4s to 9.2s ONLY ANH TƯ speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Ông lão cười: chuyện thật đã đủ hay rồi, khỏi cần bịa. Từ hôm ấy em kể đúng sách." Voice: Anh Tư = Anh Tư's voice, IDENTICAL in every clip of every episode: the same warm, slightly husky male voice of a man around 30, medium-low pitch, a natural Northern Vietnamese (Hà Nội) accent, relaxed conversational pace, clear diction, gentle dry humor; never shouting, never high-pitched, never whispery, never a different accent, never a different man's voice. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Steadicam drifting slowly around the circle at the height of the seated people, 35mm, low-key firelight from the hearth as the one warm pool of light, steam from the clay pot, small embers; he talks to the camera and to the listeners like a storyteller; the old man laughs silently and the whole circle laughs with him; Anh Tư sits back down on his stool, hands on his knees, like a good pupil, and gives the camera a small sheepish smile; slow push-in; only Anh Tư speaks. Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there. Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut. Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure. Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): inside a thatched house on a cold winter evening after the war, 1077; a hearth fire on the earthen floor with a clay pot steaming on three stones; adult villagers only sit on low stools and straw mats in a circle around the fire, wrapped in brown cloth; an old man with a thin white beard sits closest to the fire; Anh Tư sits among them telling a story with big gestures. The previous clip ended on: Anh Tư scratching his head with a hopeful grin, the old man squinting; this clip begins at exactly that moment and moves the action forward. Anh Tư: if a reference photo of Anh Tư is attached, he is the SAME man as in it (same face, same age, same scar, same teeth, same hair, same clothes); if no photo is attached, follow this description exactly: a lean Vietnamese man around 30 with deeply tanned skin, hair in a small topknot above a wide faded brown cloth headband wrapped across his forehead, a thin mustache and short stubble, black-lacquered teeth, a thin scar near his eyebrow, a coarse dark-brown long-sleeved cotton tunic tied with a brown cloth sash, loose black trousers, barefoot; he acts naturally like a real person, relaxed and good-humored, with small natural reactions (a glance, a sigh, a raised eyebrow, a faint smile); no grinning, no winking, no exaggerated faces. Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. Đại Việt, Lý dynasty, winter 1077, after the war, a cold evening in a village house. PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only). Audio: crackling fire, the pot bubbling, wind outside, quiet listening; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: Anh Tư sitting like a good pupil by the fire, the circle laughing, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Hôm qua chặt một bó tre… / hôm nay cắm hết bờ sông
```

Hook dự phòng:
```
Thái úy làm gì? / Thái úy… đưa tre cho em
```

**Tiêu đề:**
```
Kể chuyện bên bếp lửa | Như Nguyệt 1077 ngoại truyện 6/6
```

**Mô tả và hashtag:**
```
Tiếp thị liên kết · Video AI tái hiện. Tối rét, cả xóm ngồi quanh bếp nghe Anh Tư kể chuyện giữ sông 🔥 Hôm đầu chặt một bó tre, hôm sau mười bó, hôm nay một mình cắm hết bờ sông… Ông lão hỏi: thế Thái úy làm gì? Chuyện thật đã đủ hay rồi, khỏi cần bịa. Cuốn sách chuyện thật ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Đây là ngoại truyện 6/6 của loạt Như Nguyệt 1077. Bạn muốn Anh Tư kể tiếp chuyện anh hùng nào? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #ngoaitruyen #anhtu #doisongxua
```

**Bình luận ghim:**
```
🛒 Link sản phẩm: [dán link Shopee] (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi link) "Link ở bình luận ghim nhé, em dùng thật rồi mới gắn."
2. (Hỏi Thái úy là ai) "Thái úy Lý Thường Kiệt, người chỉ huy phòng tuyến sông Như Nguyệt năm 1077."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Kể chuyện bên bếp lửa | Như Nguyệt 1077 ngoại truyện 6/6 #Shorts
```

**Mô tả:**
```
Tiếp thị liên kết · Video AI tái hiện. Tối rét, cả xóm ngồi quanh bếp nghe Anh Tư kể chuyện giữ sông 🔥 Hôm đầu chặt một bó tre, hôm sau mười bó, hôm nay một mình cắm hết bờ sông… Ông lão hỏi: thế Thái úy làm gì? Chuyện thật đã đủ hay rồi, khỏi cần bịa. Cuốn sách chuyện thật ở cuối video. 🛒 Link sản phẩm: [dán link Shopee] Ngoại truyện của loạt Như Nguyệt 1077.

Video do AI tạo, dựa trên sử liệu (chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #anhtu #doisongxua
```

**Thẻ:**
```
sách lịch sử, truyện kể anh hùng lịch sử việt nam, sách cho gia đình, ngoại truyện như nguyệt, đời sống người việt xưa, lý thường kiệt, nhà lý, kháng chiến chống tống, như nguyệt 1077, sông như nguyệt, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có ngoại truyện Như Nguyệt 1077: kể chuyện bên bếp lửa 🔥

Tiếp thị liên kết · Video AI tái hiện. Tối rét, cả xóm ngồi quanh bếp nghe Anh Tư kể chuyện giữ sông 🔥 Hôm đầu chặt một bó tre, hôm sau mười bó, hôm nay một mình cắm hết bờ sông… Ông lão hỏi: thế Thái úy làm gì? Chuyện thật đã đủ hay rồi, khỏi cần bịa. Cuốn sách chuyện thật ở cuối video. 🛒 Link sản phẩm: [dán link Shopee]

Bạn muốn Anh Tư kể tiếp chuyện anh hùng nào? 👇

#NhuNguyet1077 #NgoaiTruyen #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py nn1077-nt6-ke-chuyen-ben-bep-lua.plan.txt nn1077-nt6-ke-chuyen-ben-bep-lua.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Hôm qua chặt một bó tre… / hôm nay cắm hết bờ sông
end: Follow để xem / Anh Tư đi trận tiếp →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: nn1077-nt6-ke-chuyen-ben-bep-lua-1.mp4 | Bên bếp lửa · mùa đông 1077
clip: nn1077-nt6-ke-chuyen-ben-bep-lua-2.mp4 |  | chuyen=cat
clip: nn1077-nt6-ke-chuyen-ben-bep-lua-3.mp4 |  | chuyen=cat
clip: nn1077-nt6-ke-chuyen-ben-bep-lua-4.mp4 |  | chuyen=fadeblack:0.4

sub: 1 | 0.4-9.2 | Tối rét, cả xóm / ngồi quanh bếp / nghe em kể / chuyện giữ sông. / Em là người kể / hay nhất xóm.
sub: 2 | 0.4-9.2 | Hôm đầu, em chặt / một bó tre. / Hôm sau, mười bó. / Hôm nay… / em một mình / cắm hết bờ sông.
sub: 3 | 0.4-9.2 | Ông lão hỏi: / thế Thái úy làm gì? / Em nghĩ mãi, bảo: / Thái úy… đưa tre cho em.
sub: 4 | 0.4-9.2 | Ông lão cười: / chuyện thật / đã đủ hay rồi, / khỏi cần bịa. / Từ hôm ấy / em kể đúng sách.
```

