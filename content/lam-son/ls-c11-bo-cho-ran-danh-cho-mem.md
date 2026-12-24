# Lam Sơn, tập 12: Bỏ chỗ rắn, đánh chỗ mềm (bản 9: clip 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối Chủ Nhật 10/1/2027 · 5 clip × 20 giây, khoảng 100 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vì sao vào nam:** giặc dồn vào các thành lớn; phía nam ít quân, lại bị cắt rời.
2. **Nhử:** đánh một hiệp rồi lui, cho giặc đuổi ra bờ sông.
3. **Phục kích ở bờ sông (không lời):** quân ta từ hai bãi lau sậy ra đánh, một con voi chiến đi trước.
4. **Thủy quân tới:** hơn bảy mươi chiến thuyền vượt biển, thủy bộ cùng đánh.
5. **Được gì:** phía nam về tay nghĩa quân, thêm mấy vạn người, đủ sức tiến ra Bắc (mở sang tập 13).

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Bay dọc tường thành đông nghịt giặc → theo đoàn quân ta về phía biển | **Người dẫn chuyện:** Giặc dồn quân giữ các thành lớn. Phía nam ít quân, lại bị cắt rời. Lê Lợi chọn đánh chỗ mềm trước, men theo biển mà vào. |
| 2 | Khiên chạm khiên → ta lùi từng bước → giặc bỏ hàng đuổi theo | **Cai đội:** Đánh một hiệp rồi lui! Cứ lui từ từ, nhử chúng đuổi theo ra bờ sông! Vào lau rồi thì nằm im! |
| 3 | Phục kích bên sông: voi ra khỏi lau sậy, đánh nhau trong nước ngang gối | (không lời, chỉ tiếng trận) |
| 4 | Đoàn thuyền giữa sóng → lội lên bãi → hai cánh quân gặp nhau | **Người dẫn chuyện:** Đường bộ thắng rồi, hơn bảy mươi chiến thuyền vượt biển tới tiếp ứng. Thủy bộ cùng đánh, giặc không đỡ nổi, phải bỏ đồn mà chạy. |
| 5 | Anh Tư buộc dây đỏ cho lính mới → dòng người mới kéo dài | **Người dẫn chuyện:** Phía nam về tay nghĩa quân. Trai tráng theo về mấy vạn người, có bác còn cầm ngược ngọn giáo. Giờ ta đủ sức tiến ra Bắc. |

**Hook:** `Bỏ chỗ rắn / đánh chỗ mềm` · dự phòng: `Giả thua / để thắng`

**Ảnh cần có:** năm ảnh khung đầu dưới đây, thêm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `anh_tu_ref.png`, `voi_chien_sheet.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c11-v7-1-dau.png`

Đính kèm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, bright morning, early 15th century central Vietnam: the camera floats just outside the top of a huge rammed-earth citadel wall crowded with Ming soldiers in red quilted coats and iron helmets, a dense hedge of spears, plain dark-red flags, stacked stones; the wall runs away in perspective toward a massive corner bastion; beyond it green plain and a strip of sea. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No writing on flags, no text, no watermark.
```

## Clip 1 · Phía nam ít quân (20 giây)

File Muse: `ls-c11-v9-1.mp4` · Ảnh khung đầu: `ls-c11-v7-1-dau.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** mốc "Nghệ An · năm 1425"

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A large earth-walled citadel near the sea, bright morning, central Vietnam. One continuous aerial shot, no cut.

ON THE WALL: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_3, plain dark-red flags. ON THE PLAIN: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags.

0-5s: the camera flies along the outside of the long wall. The top is crowded with soldiers, spears, piles of stones, cooking smoke; some soldiers point down at the plain.
5-11s: it passes the corner bastion, turns right and drops toward the plain. From the siege ditches there a long marching column with one war elephant leaves and takes the road along the coast.
11-15s: the camera follows above the column. Ahead are white dunes, open sea and wide green land with only a few villages.
15-20s: the camera lets the column pass and looks back: men and elephant walk on through wind and sand, and the citadel behind them is already small in the haze.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: clear daylight, red coats, white sand, blue sea.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Giặc dồn quân giữ các thành lớn. Phía nam ít quân, lại bị cắt rời. Lê Lợi chọn đánh chỗ mềm trước, men theo biển mà vào." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Wind, flags, then surf and marching feet. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Giặc dồn quân giữ các thành lớn. Phía nam ít quân, lại bị cắt rời. Lê Lợi chọn đánh chỗ mềm trước, men theo biển mà vào.*

## Ảnh khung đầu clip 2: `ls-c11-v7-2-dau.png`

Đính kèm `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, midday on a sandy plain with scrub, early 15th century central Vietnam: seen over the shoulders of Vietnamese peasant fighters with topknots, headbands, rattan shields and spears, Ming soldiers in red quilted coats and iron helmets run toward us, a few steps away, uneven, dust around their feet, plain dark-red flags behind. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow. No blood, no writing, no text, no watermark.
```

## Clip 2 · Đánh một hiệp rồi lui (20 giây)

File Muse: `ls-c11-v9-2.mp4` · Ảnh khung đầu: `ls-c11-v7-2-dau.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** "Cánh quân Trần Nguyên Hãn" 0.5-3.0s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A sandy plain near a river, midday, central Vietnam. Four shots, hard cuts at 4.0s, 11.0s and 15.0s.

OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2. MING: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_3.
REAL PHYSICS - VERY IMPORTANT: people have weight; they slip, tire, hesitate and bump into each other. Wood bends, shields are pushed back, mud and water stick to clothes. Crossbow bolts are few, fast and hard to see and hit shields, earth or trees; never a sky full of arrows. No explosion, no fireball, no flying bodies. Hundreds of real men are seen close and at middle distance, unevenly spaced, each doing something different; the rest fade into dust and distance. Falls only in wide shots, no wounds, no blood.

SHOT 1, 0-4s: inside our front rank. The Ming front rank runs in and the shields meet; men on both sides lean their full weight, feet dig into the sand, spear shafts slide over shield rims.
SHOT 2, 4-11s: the camera walks backward behind a stocky man in a dark indigo headband, seen from behind. He taps men on the shoulder and pulls them back by the belt. Our line steps back again and again, still facing the enemy, some stumbling, others closing the gap.
SHOT 3, 11-15s: from a dune: our line turns and runs toward a wide belt of tall reeds at the river. The Ming soldiers see it, leave their ranks and run after them in a long uneven crowd, dust behind them.
SHOT 4, 15-20s: handheld with our men inside the reeds: they push through, drop down flat, pull their shields over their backs and go still, breathing hard.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: harsh midday sun, pale sand, dust.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a loud, firm, mature male sergeant, heard but his mouth is never seen. It starts at 4.0s, ends before 19s, and says exactly: "Đánh một hiệp rồi lui! Cứ lui từ từ, nhử chúng đuổi theo ra bờ sông! Vào lau rồi thì nằm im!" The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Shields knocking together, sand, breath, distant shouting without words. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Cai đội, vào ở giây 4.0: *Đánh một hiệp rồi lui! Cứ lui từ từ, nhử chúng đuổi theo ra bờ sông! Vào lau rồi thì nằm im!*

## Ảnh khung đầu clip 3: `ls-c11-v7-3-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `voi_chien_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, midday, early 15th century central Vietnam: very low angle on a wet river sandbank between two walls of reeds taller than a man; a dense mass of Ming soldiers in red quilted coats and iron helmets has run in and slows down, looking around, water around their boots, plain dark-red flags, dust behind them; the reeds on both sides stand perfectly still. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no writing, no text, no watermark.
```

## Clip 3 · Cả bờ sông đứng dậy (20 giây)

File Muse: `ls-c11-v9-3.mp4` · Ảnh khung đầu: `ls-c11-v7-3-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `voi_chien_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A river with sandbanks and tall reeds, midday, central Vietnam. Six shots with hard cuts.

ANH TƯ is the same man as image_2. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3. MING: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_4. ONE war elephant only, like image_5.
REAL PHYSICS - VERY IMPORTANT: people have weight; they slip, tire, hesitate and bump into each other. Wood bends, shields are pushed back, mud and water stick to clothes. Crossbow bolts are few, fast and hard to see and hit shields, earth or trees; never a sky full of arrows. No explosion, no fireball, no flying bodies. Hundreds of real men are seen close and at middle distance, unevenly spaced, each doing something different; the rest fade into dust and distance. Falls only in wide shots, no wounds, no blood.

0-2.5s: the running Ming soldiers slow down between two walls of reeds and look around, water over their ankles. Close detail: rings move across the water in a footprint.
2.5-5.5s: the elephant walks out of the reeds fast, pushing the stems flat, water splashing around its legs. On both banks men stand up from the reeds behind it.
5.5-8s: both sides meet in knee-deep water. Men push with shields, lose their footing, get up soaked.
8-11s: handheld beside Anh Tư: he blocks a spear shaft with his shield, it breaks, he falls to one knee in the current, wipes his eyes and moves forward with the others.
11-15s: from high above: our men come from both banks and close in on the crowd in red; one side stays open and the Ming soldiers run out through it across the plain.
15-20s: knee-deep in the river near the elephant: the mahout brings it to a halt. Our men stand around it soaked and out of breath, shields hanging, and watch the last red coats disappear.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: bright sun on brown water, green reeds.

AUDIO - VERY IMPORTANT: location sound only. No narrator, no voice-over, no dialogue, no words in any language, no singing; only breath, effort and shouting without words. Quiet water, then reeds breaking, the elephant, splashing, wood on wood. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** không có, chỉ tiếng trận.

## Ảnh khung đầu clip 4: `ls-c11-v7-4-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, late afternoon at sea off the coast of central Vietnam, early 15th century: camera skimming just above steep blue-green waves behind the bow of a wooden Vietnamese war boat with a brown woven batten sail, plunging through a crest, spray flying, crowded with peasant fighters with topknots and headbands holding spears and rattan shields; on both sides and far ahead dozens and dozens of the same boats fill the sea to the horizon, plain indigo pennants; a line of white beach and mountains beyond. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No writing, no text, no watermark.
```

## Clip 4 · Bảy mươi chiến thuyền (20 giây)

File Muse: `ls-c11-v9-4.mp4` · Ảnh khung đầu: `ls-c11-v7-4-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** "Thủy quân Lê Ngân" 0.5-3.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. The coast of central Vietnam, late afternoon. Four shots, hard cuts at 6.0s, 10.5s and 15.0s.

The men are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2, a few plain indigo flags. The boats are wooden Vietnamese sailing boats with brown woven sails; no Chinese junks, no dragon heads.

SHOT 1, 0-6s: from a boat in the middle of the fleet, close to the water. The bow rises and falls over the swell, spray comes over the side, men hold the ropes and the mast. On both sides and ahead there are many other boats, some close, some small in the haze, all sailing toward the same shore.
SHOT 2, 6-10.5s: from the beach: several boats run onto the sand, not at the same moment. Men jump into waist-deep water, hold their shields above the waves, wade out and run up the beach past the camera.
SHOT 3, 10.5-15s: from high above the dunes: the men from the boats join a second column that has come by land. Together they walk toward a small walled fort on the shore, where a dark-red flag is being taken down.
SHOT 4, 15-20s: from the wall of the small fort: its gate stands open and our men walk in; behind them the beach is full of boats.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: late sun, blue-green sea, brown sails.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Đường bộ thắng rồi, hơn bảy mươi chiến thuyền vượt biển tới tiếp ứng. Thủy bộ cùng đánh, giặc không đỡ nổi, phải bỏ đồn mà chạy." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Wind in sails, creaking hulls, surf, splashing. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Đường bộ thắng rồi, hơn bảy mươi chiến thuyền vượt biển tới tiếp ứng. Thủy bộ cùng đánh, giặc không đỡ nổi, phải bỏ đồn mà chạy.*

## Ảnh khung đầu clip 5: `ls-c11-v7-5-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, sunset on a dirt road by the dunes, early 15th century central Vietnam, close shot: the tanned hands of a lean man in a dark-brown tunic tie a red cord around the shaft of a new bamboo spear held by a broad-shouldered young adult farmer in a straw hat; behind them, out of focus, a long queue of grown men with bundles, hoes and hats waits along the road. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No children, no text, no watermark.
```

## Clip 5 · Đủ sức ra Bắc (20 giây)

File Muse: `ls-c11-v9-5.mp4` · Ảnh khung đầu: `ls-c11-v7-5-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** "Tân Bình, Thuận Hóa · năm 1425" 1.0-4.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A road beside sand dunes, sunset, central Vietnam. One continuous shot, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, mouth closed. The soldiers are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3. All new men are adults over twenty-five.

0-4s: close: Anh Tư unties the red cord from his own spear and ties it around the spear of a farmer in a straw hat. He pulls the knot tight and taps the shaft. The farmer shifts his grip and nods.
4-11s: the camera moves back and up. Behind the farmer a long line of men waits along the road, farmers, fishermen, woodcutters with bundles and tools; each is given a spear and walks over to a group.
11-15s: from high above: many groups stand and sit on the plain between dunes and sea. The front ones start walking along the road toward the hills in the north.
15-20s: the camera comes down again beside the marching column: the farmer holds his spear upside down. Anh Tư, walking next to him, turns it the right way up without a word. They walk on.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: warm sunset, long shadows.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Phía nam về tay nghĩa quân. Trai tráng theo về mấy vạn người, có bác còn cầm ngược ngọn giáo. Giờ ta đủ sức tiến ra Bắc." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Cord, wood, surf, many feet. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Phía nam về tay nghĩa quân. Trai tráng theo về mấy vạn người, có bác còn cầm ngược ngọn giáo. Giờ ta đủ sức tiến ra Bắc.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c11-1.mp3` | Giặc dồn quân giữ các thành lớn. Phía nam ít quân, lại bị cắt rời. Lê Lợi chọn đánh chỗ mềm trước, men theo biển mà vào. |
| 2 | Cai đội | 4.0 | `giong/ls-c11-2.mp3` | Đánh một hiệp rồi lui! Cứ lui từ từ, nhử chúng đuổi theo ra bờ sông! Vào lau rồi thì nằm im! |
| 4 | Người dẫn chuyện | 1.0 | `giong/ls-c11-4.mp3` | Đường bộ thắng rồi, hơn bảy mươi chiến thuyền vượt biển tới tiếp ứng. Thủy bộ cùng đánh, giặc không đỡ nổi, phải bỏ đồn mà chạy. |
| 5 | Người dẫn chuyện | 1.0 | `giong/ls-c11-5.mp3` | Phía nam về tay nghĩa quân. Trai tráng theo về mấy vạn người, có bác còn cầm ngược ngọn giáo. Giờ ta đủ sức tiến ra Bắc. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Cai đội** (giọng Fenrir): `Say firmly in a loud, clear, mature Northern Vietnamese male voice, every syllable distinct, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c11-bo-cho-ran-danh-cho-mem.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c11-bo-cho-ran-danh-cho-mem.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: tập 11. Mai (11/1): Chính 13 "Chông sắt Cổ Sở", mở bằng ba đạo quân tiến ra Bắc.

- ***Việt Nam sử lược*:** năm 1425, Trần Nguyên Hãn đem hơn một nghìn quân vào Tân Bình, Thuận Hóa; tới Bố Chính gặp quân Minh, đặt phục đánh tan. Lê Ngân đem hơn 70 chiến thuyền theo đường biển tới. Nghĩa quân lấy cả hai vùng, mộ thêm mấy vạn quân.
- **Bài "Chiến dịch giải phóng Nghệ An":** quân Minh ở phía nam ít và bị cô lập.
- **Kế hoạch 18 tập ghi theo *Toàn thư*:** giả thua nhử giặc, có một con voi.
- **Phóng lớn để dựng phim:** cảnh trận có nhiều người hơn con số một nghìn trong sách; lời đọc không nói số quân bộ.
- **Hư cấu:** Anh Tư, cai đội, câu lệnh, dây đỏ.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Trận trông như thật: không mưa tên kín trời, không người bay, không cháy nổ, đám đông không đi đều như đúc.
- Clip 2: quân ta lui có hàng lối.
- Clip 3: đúng một con voi, không bị thương.
- Clip 4: thuyền Việt buồm nâu, không đầu rồng.
- Clip 5: lính mới đều là người lớn.

## Đăng

**Tiêu đề:** `Bỏ chỗ rắn, đánh chỗ mềm | Lam Sơn tập 12`

**Mô tả:**
```
Giặc mạnh ở thành lớn thì ta đi đánh nơi giặc yếu. Năm 1425: giả thua, đặt phục, rồi hơn 70 chiến thuyền vượt biển ⛵ Bạn biết Trần Nguyên Hãn là ai không? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư, cai đội và lời thoại là hư cấu, cảnh trận được phóng lớn.
#povlichsu #POV #lichsuvietnam #lamson #trannguyenhan #khoinghialamson #anhtu
```

**YouTube Shorts:** `Bỏ chỗ rắn, đánh chỗ mềm · Tân Bình, Thuận Hóa · Lam Sơn tập 12 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c11-bo-cho-ran-danh-cho-mem.plan.txt ls-c11-bo-cho-ran-danh-cho-mem.mp4` (giọng có sẵn trong clip)
