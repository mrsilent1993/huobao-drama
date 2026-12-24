# Lam Sơn, tập 10: Lửa trại bỏ không (bản 9: clip 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối thứ Sáu 8/1/2027 · 5 clip × 20 giây, khoảng 100 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vấn đề:** giặc kéo đại quân tới Khả Lưu, chặn đường vào thành Nghệ An. Đánh thẳng thì thiệt quân.
2. **Mưu:** ngày kéo cờ đánh trống, đêm đốt thật nhiều lửa, cho giặc tưởng quân ta còn đủ. Trong lúc đó người rút đi hết.
3. **Giặc mắc mưu:** trại cháy, giặc tưởng ta chạy, đuổi vào khe núi. Anh Tư nằm phục, nín thở.
4. **Phục binh đổ ra (không lời):** từ một giọt sương trên đầu mũi tên tới hai sườn núi cùng đứng dậy.
5. **Ai thắng:** nghĩa quân thắng lớn, giặc lui về cố thủ thành Nghệ An; lửa trại bỏ không vẫn cháy bên sông.

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Bay ngang sông từ trại nhỏ của ta sang trại giặc rất lớn chặn đường | **Người dẫn chuyện:** Giặc kéo đại quân tới Khả Lưu, chặn đường vào thành Nghệ An. Đánh thẳng thì thiệt quân, phải dùng mưu. Mà muốn qua, chỉ có một con đường. |
| 2 | Máy đi dọc dãy lửa trại, càng đi càng vắng người | **Lê Lợi:** Đốt lửa cho nhiều vào, để giặc tưởng ta còn ở cả đây. Còn người thì rút hết vào núi, nằm chờ. Nhớ đi cho khẽ. |
| 3 | Anh Tư nằm trong dương xỉ nhìn giặc vào khe | **Anh Tư (nghĩ thầm):** Giặc thấy trại cháy, tưởng ta bỏ chạy. Nó đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. Em thở khẽ thôi, kẻo lộ cả đội. |
| 4 | Phục kích: đứng dậy hai bên sườn, bắn nỏ, lao xuống, cắt đoàn giặc làm nhiều khúc | (không lời, chỉ tiếng trận) |
| 5 | Quân ta nghỉ trên đường → giặc vào thành xa → lửa trại vẫn cháy | **Người dẫn chuyện:** Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm. |

**Hook:** `Lửa vẫn cháy / người đi phục` · dự phòng: `Trại cháy sáng / không một ai`

**Ảnh cần có:** năm ảnh khung đầu dưới đây, thêm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `anh_tu_ref.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c9-v7-1-dau.png`

Đính kèm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, high aerial view at misty dawn over a wide bend of a jade-green river between forested limestone mountains, early 15th century north-central Vietnam: in the foreground on the near bank a small modest camp of bamboo shelters with a few plain indigo flags and thin cooking smoke; across the river, half hidden in mist, the edge of a much larger military camp. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No writing on flags, no text, no watermark, no modern objects.
```

## Clip 1 · Giặc chặn đường (20 giây)

File Muse: `ls-c9-v9-1.mp4` · Ảnh khung đầu: `ls-c9-v7-1-dau.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** mốc "Khả Lưu · Nghệ An", "Nghĩa quân Lam Sơn" 1.5-4.0s, "Quân Minh" 6.5-9.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A wide river between forested limestone hills in north-central Vietnam, misty dawn. One continuous aerial shot, no cut.

NEAR CAMP: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags. FAR CAMP: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_3, many plain dark-red flags.

0-4s: the camera flies low over the near camp: a dozen bamboo shelters, cooking pots, a few men getting up. Then out over the water.
4-11s: steady flight across the river. The far bank comes out of the mist: a long timber fence, watchtowers, rows of tents, horses, groups of soldiers carrying water and drilling. The camp goes on along the whole valley floor.
11-15s: the camera slows above it. Behind the tents a single road runs between the cliff and the river; it is closed by timber barriers and guards.
15-20s: the camera turns back over the river. Seen from here the near camp is only a few huts and thin smoke at the edge of the forest.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: pale mist, green hills, dull red flags.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Giặc kéo đại quân tới Khả Lưu, chặn đường vào thành Nghệ An. Đánh thẳng thì thiệt quân, phải dùng mưu. Mà muốn qua, chỉ có một con đường." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Wind, water, distant feet and horses. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Giặc kéo đại quân tới Khả Lưu, chặn đường vào thành Nghệ An. Đánh thẳng thì thiệt quân, phải dùng mưu. Mà muốn qua, chỉ có một con đường.*

## Ảnh khung đầu clip 2: `ls-c9-v7-2-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, night in a riverside army camp, early 15th century north-central Vietnam: a leader seen ONLY from behind, his face never visible, stands beside a large campfire: topknot under a dark headband, plain dark-brown lamellar armour over an indigo tunic, dark cloak edged with firelight; to his right a long line of big bright campfires runs away along the river bank past bamboo shelters and plain indigo flags; dark forest behind. No gold, no dragons. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No text, no watermark.
```

## Clip 2 · Đốt lửa cho nhiều (20 giây)

File Muse: `ls-c9-v9-2.mp4` · Ảnh khung đầu: `ls-c9-v7-2-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A river bank camp at night, north-central Vietnam. One continuous shot, no cut.

A commander is seen ONLY from behind, face never shown: topknot under a dark headband, plain dark-brown lamellar armour, dark cloak. His men are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2.

0-4s: behind him at a large campfire. Two men put more wood on it and step back from the heat.
4-12s: the camera moves slowly sideways to the right along the row of fires. One man feeds the second fire, then picks up his spear and leaves. The next fires burn beside empty shelters; nobody sits there. Behind them, in the dark, a line of men with spears wrapped in cloth walks quietly into the forest, each one holding the shoulder of the man in front.
12-15s: the camera stops at the last fire. The last man looks back at the camp once and goes in between the trees. Only the fires remain.
15-20s: the camera stays still. Wind moves the straw of the empty shelters. Across the dark river, small torches walk calmly along the fence of the enemy camp.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: dark night, ordinary orange firelight.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, steady, commanding male voice, the speaker's mouth is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Đốt lửa cho nhiều vào, để giặc tưởng ta còn ở cả đây. Còn người thì rút hết vào núi, nằm chờ. Nhớ đi cho khẽ." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Fires crackling, river, bare feet on leaves. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Lê Lợi, vào ở giây 1.0: *Đốt lửa cho nhiều vào, để giặc tưởng ta còn ở cả đây. Còn người thì rút hết vào núi, nằm chờ. Nhớ đi cho khẽ.*

## Ảnh khung đầu clip 3: `ls-c9-v7-3-dau.png`

Đính kèm `anh_tu_ref.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, first grey light, early 15th century north-central Vietnam: a lean Vietnamese man around 30 with a small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown tunic, face streaked with mud, lies flat among wet ferns on a steep forested slope in the left foreground, holding a spear low, looking down to the right; far below in soft focus an empty dirt road runs through a narrow mountain pass, and beyond the pass a tall column of dark smoke rises from a distant river bank. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No text, no watermark.
```

## Clip 3 · Nằm yên (20 giây)

File Muse: `ls-c9-v9-3.mp4` · Ảnh khung đầu: `ls-c9-v7-3-dau.png` · Đính kèm: `anh_tu_ref.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** "Ải Bồ" 5.5-8.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A steep forested slope above a narrow mountain pass, first light, north-central Vietnam. One continuous shot, no cut, the camera almost still.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, mud on his face, his mouth closed. On the road below: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_3.

0-5s: he lies among wet ferns, watching the road below. Far beyond the pass, dark smoke rises from the river bank. He lowers his head a little further.
5-11s: focus moves to the road: Ming soldiers come into the pass in a long, hurried column, some running, some looking up at the slopes, an officer waving them on.
11-15s: focus returns to Anh Tư. His fingers close around the spear shaft. Beside him a second man lies in the ferns, then we notice a third and a fourth, crossbows ready. All of them keep still.
15-20s: more and more soldiers come into the pass below; the end of the column is still not in sight. Some of them look up at the slope. Anh Tư lowers his forehead to the ground and holds still.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: cold grey-green dawn.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: the private thought of Anh Tư, a calm, deadpan male voice. It starts at 1.0s, ends before 19s, and says exactly: "Giặc thấy trại cháy, tưởng ta bỏ chạy. Nó đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. Em thở khẽ thôi, kẻo lộ cả đội." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Many hurried feet and armour far below, dripping leaves. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Anh Tư (nghĩ thầm), vào ở giây 1.0: *Giặc thấy trại cháy, tưởng ta bỏ chạy. Nó đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. Em thở khẽ thôi, kẻo lộ cả đội.*

## Ảnh khung đầu clip 4: `ls-c9-v7-4-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, low angle on the floor of a narrow mountain pass at first light, early 15th century north-central Vietnam: a dense column of Ming soldiers in red quilted coats, brigandine and spiked iron helmets with topknots under black net caps, plain dark-red flags, has stopped on the dirt road and looks up; on both sides steep slopes thick with ferns and trees rise into mist, seemingly empty. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no writing on flags, no text, no watermark.
```

## Clip 4 · Hai sườn núi đứng dậy (20 giây)

File Muse: `ls-c9-v9-4.mp4` · Ảnh khung đầu: `ls-c9-v7-4-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A narrow forested mountain pass, first light, north-central Vietnam. Six shots with hard cuts.

ANH TƯ is the same man as image_2. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3. ON THE ROAD: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_4.
REAL PHYSICS - VERY IMPORTANT: people have weight; they slip, tire, hesitate and bump into each other. Wood bends, shields are pushed back, mud and water stick to clothes. Crossbow bolts are few, fast and hard to see and hit shields, earth or trees; never a sky full of arrows. No explosion, no fireball, no flying bodies. Hundreds of real men are seen close and at middle distance, unevenly spaced, each doing something different; the rest fade into dust and distance. Falls only in wide shots, no wounds, no blood.

0-2.5s: the Ming column has stopped on the road; men look up at the ferns on both sides. Close detail: a drop of water falls from the tip of a loaded crossbow bolt.
2.5-5s: from the road: men stand up out of the ferns on both slopes, first a few near us, then everywhere up to the trees, and shout.
5-7.5s: from behind three crossbowmen on the slope: they shoot, bend down and pull the strings back with their feet. Below, soldiers lift their shields and crowd together.
7.5-11s: handheld downhill beside Anh Tư: ferns hit the camera, he slides on wet earth, catches a branch, runs on, and pushes with his shield into the side of the column together with ten others.
11-15s: from the cliff top: our men have reached the road in several places and the long column is cut into separate groups. The rear of the column turns and runs back out of the pass, leaving shields on the road.
15-20s: back on the road beside Anh Tư: the pushing around him stops. Soldiers in red lay down their spears and step back with open hands. He leans on his spear, out of breath.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: cold green dawn, dull red coats, brown road.

AUDIO - VERY IMPORTANT: location sound only. No narrator, no voice-over, no dialogue, no words in any language, no singing; only breath, effort and shouting without words. Quiet and one drop, then shouting, crossbow strings, shields, running feet. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** không có, chỉ tiếng trận.

## Ảnh khung đầu clip 5: `ls-c9-v7-5-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, early morning in a narrow mountain pass after a battle, early 15th century north-central Vietnam: rows of Vietnamese peasant fighters with topknots, headbands, spears and rattan shields, seen from behind, stand across the whole dirt road raising plain indigo flags; abandoned plain dark-red flags, helmets and shields lie on the ground; soft morning light through thin dust. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No bodies, no blood, no writing on flags, no text, no watermark.
```

## Clip 5 · Lửa vẫn cháy (20 giây)

File Muse: `ls-c9-v9-5.mp4` · Ảnh khung đầu: `ls-c9-v7-5-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. The same mountain pass, early morning after the battle. One continuous shot, no cut.

The men are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags.

0-4s: behind a crowd of tired men on the road. Some sit down, some lift their spears. One picks up a dark-red flag from the ground, looks at it and puts it down.
4-10s: the camera rises out of the pass until the plain behind it is visible. Far away, scattered men in red coats hurry along a road to a walled town; its gate is open for them and then closes.
10-15s: the camera turns slowly toward the river. On the bank the empty camp is still there, its row of campfires burning low, nobody beside them.
15-20s: the camera comes down slowly to the last fire. One tired fighter walks into the empty camp, sits down beside it and holds his hands to the warmth.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: soft morning light, thin dust, small fires.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Tired shouting without words, wind, then river and faint fire. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c9-1.mp3` | Giặc kéo đại quân tới Khả Lưu, chặn đường vào thành Nghệ An. Đánh thẳng thì thiệt quân, phải dùng mưu. Mà muốn qua, chỉ có một con đường. |
| 2 | Lê Lợi | 1.0 | `giong/ls-c9-2.mp3` | Đốt lửa cho nhiều vào, để giặc tưởng ta còn ở cả đây. Còn người thì rút hết vào núi, nằm chờ. Nhớ đi cho khẽ. |
| 3 | Anh Tư (nghĩ thầm) | 1.0 | `giong/ls-c9-3.mp3` | Giặc thấy trại cháy, tưởng ta bỏ chạy. Nó đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. Em thở khẽ thôi, kẻo lộ cả đội. |
| 5 | Người dẫn chuyện | 1.0 | `giong/ls-c9-5.mp3` | Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Lê Lợi** (giọng Orus): `Say in a deep, steady, commanding Northern Vietnamese male voice, clear diction, normal pace:`
- **Anh Tư (nghĩ thầm)** (giọng Achird): `Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c9-lua-trai-bo-khong.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c9-lua-trai-bo-khong.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: Về núi cũ, đánh trận mới (Đa Căng). Mai (9/1): Chính 11 "Thư dụ Cầm Bành". **Chờ anh quyết thứ tự:** đúng sử thì tập 11 (Trà Lân) phải đứng trước tập này. Lời hai tập không nhắc tới nhau nên đổi chỗ được ngay.

- **Có trong *Việt Nam sử lược* (em đọc lại 22/12):** Cầm Bành chờ cứu binh không được, mở cửa thành ra hàng; sau đó mới tới Khả Lưu. Ở Khả Lưu, Lê Lợi cho ban ngày kéo cờ đánh trống, ban đêm đốt lửa để nghi binh, rồi đặt phục; Trần Trí thua, lui về Nghệ An.
- **Theo bài "Chiến dịch giải phóng Nghệ An" (Wikipedia tiếng Việt):** nghĩa quân đốt trại ở Khả Lưu, giả rút về ải Bồ, giặc đuổi theo thì lọt trận phục.
- **Kịch bản gộp** hai lần phục binh (Khả Lưu và Bồ Ải) thành một cho dễ theo dõi.
- **Dựng hình:** dáng sông, khe núi, thành Nghệ An. **Hư cấu:** Anh Tư, cai đội, câu chữ cụ thể của Lê Lợi.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Trận trông như thật: không mưa tên kín trời, không người bay, không cháy nổ, đám đông không đi đều như đúc.
- Clip 1: trại giặc lớn hơn hẳn trại ta và chặn con đường.
- Clip 2: mấy đống lửa cuối không có người.
- Clip 5: thấy giặc vào thành xa, lửa trại còn cháy.

## Đăng

**Tiêu đề:** `Lửa trại bỏ không | Lam Sơn tập 10`

**Mô tả:**
```
Ngày kéo cờ, đêm đốt lửa sáng cả bờ sông. Giặc tưởng nghĩa quân còn đủ, nhưng người đã đi đặt phục từ lâu 🔥 Bạn có đoán ra mưu này không? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư, lời thoại và câu nói của Lê Lợi là hư cấu; hai lần phục binh được gộp làm một.
#povlichsu #POV #lichsuvietnam #lamson #khoinghialamson #nghean #anhtu
```

**YouTube Shorts:** `Lửa trại bỏ không · Khả Lưu, Bồ Ải · Lam Sơn tập 10 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c9-lua-trai-bo-khong.plan.txt ls-c9-lua-trai-bo-khong.mp4` (giọng có sẵn trong clip)
