# Lam Sơn, tập 10: Lửa trại bỏ không (bản 10: 3 clip × 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối thứ Sáu 8/1/2027 · 3 clip × 20 giây, đúng 60 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vấn đề và mưu:** giặc chặn đường, đánh thẳng thì thiệt quân. Lê Lợi đốt lửa nghi binh, rút quân vào núi đặt phục.
2. **Đánh thế nào:** giặc đuổi vào khe núi, phục binh hai bên cùng đổ xuống, cắt đội hình giặc.
3. **Ai thắng:** nghĩa quân thắng lớn ở Bồ Ải, giặc lui về cố thủ thành Nghệ An; lửa trại bên sông vẫn cháy.

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Bay ngang sông sang trại giặc rất lớn chặn đường → đêm, dãy lửa trại cháy, người rút hết vào rừng | **Người dẫn chuyện:** Giặc kéo đại quân tới Khả Lưu, chặn đường vào Nghệ An. Lê Lợi cho đốt lửa thật nhiều, còn quân thì lặng lẽ vào núi, đặt phục. |
| 2 | Anh Tư nằm trong dương xỉ nhìn giặc vào khe → hai sườn núi cùng đứng dậy → lao xuống, cắt đoàn giặc làm nhiều khúc | **Anh Tư (nghĩ thầm):** Giặc tưởng ta bỏ trại, đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. |
| 3 | Quân ta nghỉ trên đường → giặc vào thành xa → lửa trại vẫn cháy | **Người dẫn chuyện:** Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm. |

**Hook:** `Lửa vẫn cháy / người đi phục` · dự phòng: `Trại cháy sáng / không một ai`

**Ảnh cần có:** ba ảnh khung đầu dưới đây (ảnh nào anh đã tạo rồi thì dùng lại, tên giữ nguyên), thêm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `anh_tu_ref.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c9-v7-1-dau.png`

Đính kèm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, high aerial view at misty dawn over a wide bend of a jade-green river between forested limestone mountains, early 15th century north-central Vietnam: in the foreground on the near bank a small modest camp of bamboo shelters with a few plain indigo flags and thin cooking smoke; across the river, half hidden in mist, the edge of a much larger military camp. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No writing on flags, no text, no watermark, no modern objects.
```

## Clip 1 · Đốt lửa rồi bỏ trại (20 giây)

File Muse: `ls-c9-v10-1.mp4` · Ảnh khung đầu: `ls-c9-v7-1-dau.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** mốc "Khả Lưu · Nghệ An", "Trại quân Minh" 5.0-8.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A wide river between forested limestone hills in north-central Vietnam. Two shots, one hard cut at 9.0s.

NEAR CAMP: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags. FAR CAMP: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_3, many plain dark-red flags.

SHOT 1, 0-9s, misty dawn, aerial: the camera flies low over the near camp, a dozen bamboo shelters and a few men, then out over the water. The far bank comes out of the mist: a long timber fence, watchtowers, rows of tents, horses, many soldiers. The camp fills the whole valley floor and closes the only road with timber barriers.
SHOT 2, 9-20s, night, back in the near camp: two men put more wood on a large campfire and step back from the heat. The camera moves slowly sideways along the row of fires. The next fires burn beside empty shelters. Behind them, in the dark, a line of men with spears wrapped in cloth walks quietly into the forest, each holding the shoulder of the man in front. The last man looks back once and is gone. Only the fires remain.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: pale mist and green hills, then dark night with ordinary orange firelight.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Giặc kéo đại quân tới Khả Lưu, chặn đường vào Nghệ An. Lê Lợi cho đốt lửa thật nhiều, còn quân thì lặng lẽ vào núi, đặt phục." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Wind, water, distant horses, then fires crackling and bare feet on leaves. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Giặc kéo đại quân tới Khả Lưu, chặn đường vào Nghệ An. Lê Lợi cho đốt lửa thật nhiều, còn quân thì lặng lẽ vào núi, đặt phục.*

## Ảnh khung đầu clip 2: `ls-c9-v7-3-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, first grey light, early 15th century north-central Vietnam: a lean Vietnamese man around 30 with a small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown tunic, face streaked with mud, lies flat among wet ferns on a steep forested slope in the left foreground, holding a spear low, looking down to the right; far below in soft focus an empty dirt road runs through a narrow mountain pass, and beyond the pass a tall column of dark smoke rises from a distant river bank. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No text, no watermark.
```

## Clip 2 · Hai sườn núi đứng dậy (20 giây)

File Muse: `ls-c9-v10-2.mp4` · Ảnh khung đầu: `ls-c9-v7-3-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** "Ải Bồ" 4.0-7.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. An enormous battle filmed like a big-budget historical epic, thousands of soldiers in frame. A narrow forested mountain pass, first light, north-central Vietnam. Four shots, hard cuts at 7.5s, 12.0s and 16.0s.

ANH TƯ is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, mud on his face, mouth closed. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3. ON THE ROAD: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_4.
SCALE - VERY IMPORTANT: thousands of men on each side. Every wide shot is packed with people from the foreground to the horizon: men close to the lens, dense crowds behind them, more crowds fading into mist and dust. Never a small group, never an empty field; even in close shots the background is full of moving men. REAL PHYSICS: people have weight, slip and bump into each other, each man moves differently. Few crossbow bolts. No explosion, no fireball, no flying bodies, no wounds, no blood.

0-7.5s: past his shoulder as he lies still among wet ferns high on the slope: the pass below is filled from wall to wall by an enormous column of soldiers in red, thousands of men, horses and flags, still pouring in from the far end. Along the slope beside him line after line of hidden men lies in the ferns, crossbows ready.
7.5-12s, from the road looking up, camera rising: both mountainsides stand up at once, thousands of men from the ferns at the roadside up to the ridge line, spears and indigo flags, one huge roar.
12-16s, handheld, running downhill beside Anh Tư inside a dense crowd: ferns whip past, men slip on wet earth and run on, hundreds in front, beside and behind; they smash into the side of the red column with their shields.
16-20s, aerial, flying along the pass: two avalanches of men hit the long red column at the same time along its whole length and cut it into pieces; its rear turns and runs, leaving shields and flags on the road.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: cold green dawn, dull red coats, brown road.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: the private thought of Anh Tư, a calm, deadpan male voice. It starts at 1.0s, ends before 8s, and says exactly: "Giặc tưởng ta bỏ trại, đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi." The line is said once. No other words in any language, no singing. Nobody on screen mouths the line; the crowds only roar without words.
Soft under the voice, then loud and full as soon as the line ends: Dripping leaves and many hurried feet; then shouting, crossbow strings, shields, running. Deep war drums start quietly and become powerful when the two armies meet.
```

**Lời trong clip này:** Anh Tư (nghĩ thầm), vào ở giây 1.0: *Giặc tưởng ta bỏ trại, đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi.*

## Ảnh khung đầu clip 3: `ls-c9-v7-5-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, early morning in a narrow mountain pass after a battle, early 15th century north-central Vietnam: rows of Vietnamese peasant fighters with topknots, headbands, spears and rattan shields, seen from behind, stand across the whole dirt road raising plain indigo flags; abandoned plain dark-red flags, helmets and shields lie on the ground; soft morning light through thin dust. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No bodies, no blood, no writing on flags, no text, no watermark.
```

## Clip 3 · Lửa vẫn cháy (20 giây)

File Muse: `ls-c9-v10-3.mp4` · Ảnh khung đầu: `ls-c9-v7-5-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. The same mountain pass, early morning after the battle. One continuous shot, no cut.

The men are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags.

0-4s: behind a crowd of tired men on the road. Some sit down, some lift their spears. One picks up a dark-red flag from the ground, looks at it and puts it down.
4-10s: the camera rises out of the pass until the plain behind it is visible. Far away, scattered men in red coats hurry along a road to a walled town; its gate is open for them and then closes.
10-15s: the camera turns slowly toward the river. On the bank the empty camp is still there, its row of campfires burning low, nobody beside them.
15-20s: the camera comes down slowly to the last fire. One tired fighter walks into the empty camp, sits down beside it and holds his hands to the warmth.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: soft morning light, thin dust, small fires.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Tired shouting without words, wind, then river and faint fire. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c9-1.mp3` | Giặc kéo đại quân tới Khả Lưu, chặn đường vào Nghệ An. Lê Lợi cho đốt lửa thật nhiều, còn quân thì lặng lẽ vào núi, đặt phục. |
| 2 | Anh Tư (nghĩ thầm) | 1.0 | `giong/ls-c9-2.mp3` | Giặc tưởng ta bỏ trại, đuổi theo kìa. Nằm yên, chờ nó vào hết khe núi. |
| 3 | Người dẫn chuyện | 1.0 | `giong/ls-c9-3.mp3` | Giặc lọt vào ổ phục, tan vỡ ở Bồ Ải. Nghĩa quân thắng lớn. Giặc lui về cố thủ thành Nghệ An. Mấy đống lửa bên sông vẫn còn ấm. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Anh Tư (nghĩ thầm)** (giọng Achird): `Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c9-lua-trai-bo-khong.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c9-lua-trai-bo-khong.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: Về núi cũ, đánh trận mới (Đa Căng). Mai (9/1): Chính 11 "Thư dụ Cầm Bành". **Chờ anh quyết thứ tự:** đúng sử thì tập 11 (Trà Lân) phải đứng trước tập này. Lời hai tập không nhắc tới nhau nên đổi chỗ được ngay.

- **Có trong *Việt Nam sử lược* (em đọc lại 22/12):** Cầm Bành chờ cứu binh không được, mở cửa thành ra hàng; sau đó mới tới Khả Lưu. Ở Khả Lưu, Lê Lợi cho ban ngày kéo cờ đánh trống, ban đêm đốt lửa để nghi binh, rồi đặt phục; Trần Trí thua, lui về Nghệ An.
- **Theo bài "Chiến dịch giải phóng Nghệ An" (Wikipedia tiếng Việt):** nghĩa quân đốt trại ở Khả Lưu, giả rút về ải Bồ, giặc đuổi theo thì lọt trận phục.
- **Kịch bản gộp** hai lần phục binh (Khả Lưu và Bồ Ải) thành một cho dễ theo dõi.
- **Dựng hình:** dáng sông, khe núi, thành Nghệ An. **Hư cấu:** Anh Tư.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Trận trông như thật: không mưa tên kín trời, không người bay, không cháy nổ, đám đông không đi đều như đúc.
- Clip 1: trại giặc lớn hơn hẳn trại ta và chặn con đường; mấy đống lửa cuối không có người.
- Clip 2: phục binh đứng dậy ở cả hai sườn núi.
- Clip 3: thấy giặc vào thành xa, lửa trại còn cháy.

## Đăng

**Tiêu đề:** `Lửa trại bỏ không | Lam Sơn tập 10`

**Mô tả:**
```
Ngày kéo cờ, đêm đốt lửa sáng cả bờ sông. Giặc tưởng nghĩa quân còn đủ, nhưng người đã đi đặt phục từ lâu 🔥 Bạn có đoán ra mưu này không? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư và lời thoại là hư cấu; hai lần phục binh được gộp làm một.
#povlichsu #POV #lichsuvietnam #lamson #khoinghialamson #nghean #anhtu
```

**YouTube Shorts:** `Lửa trại bỏ không · Khả Lưu, Bồ Ải · Lam Sơn tập 10 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c9-lua-trai-bo-khong.plan.txt ls-c9-lua-trai-bo-khong.mp4` (giọng có sẵn trong clip)
