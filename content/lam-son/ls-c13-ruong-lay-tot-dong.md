# Lam Sơn, tập 14: Ruộng lầy Tốt Động (bản 10: 3 clip × 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối thứ Ba 12/1/2027 · 3 clip × 20 giây, đúng 60 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vì sao dám đánh:** bắt được lính do thám, ta biết mật hiệu của giặc là tiếng pháo. Đêm mưa, cả đội xuống ruộng nằm sẵn.
2. **Đánh thế nào:** ta bắn pháo trước. Giặc tưởng hiệu của mình nên kéo vào ruộng lầy, rồi cả cánh đồng đứng dậy.
3. **Ai thắng:** nghĩa quân đại thắng. Vương Thông bị thương, chạy về Đông Quan, từ đó chỉ còn cố thủ chờ viện binh (mở sang tập 15, 16).

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Lính do thám chỉ vào ống pháo hiệu → đêm mưa, cả đội nằm xuống ruộng, phủ rơm, biến mất | **Người dẫn chuyện:** Nghĩa quân nằm sẵn ở ruộng lầy Tốt Động. Bắt được lính do thám, ta biết mật hiệu của giặc: nghe pháo nổ là hai mặt cùng đánh. |
| 2 | Phát pháo nổ → giặc kéo vào đường hẹp → Anh Tư nằm im, đỉa trên má → cả cánh đồng đứng dậy → giặc sa lầy | **Anh Tư (nghĩ thầm):** Pháo này ta bắn. Giặc tưởng hiệu của nó, kéo vào hết kìa. Đỉa cắn cũng nằm im. |
| 3 | Vương Thông gục trên ngựa chạy xa → Anh Tư gỡ con đỉa → thành Đông Quan đóng cổng, quân ta kéo tới | **Người dẫn chuyện:** Nghĩa quân đại thắng. Vương Thông bị thương, bỏ chạy về thành Đông Quan. Từ trận này, giặc chỉ còn biết đóng cổng, chờ viện binh. |

**Hook:** `Đỉa cắn / cũng cấm nhúc nhích` · dự phòng: `Pháo của ta / giặc tưởng của nó`

**Ảnh cần có:** ba ảnh khung đầu dưới đây, thêm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `cai_doi_sheet.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c13-v10-1-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `cai_doi_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, early 15th century northern Vietnam, rainy night inside a small thatched hut lit by one oil lamp: a Ming scout in a wet red quilted coat, topknot under a black net cap, unhurt, sits on a straw mat with his hands resting on his knees; in front of him on the mat stands a short thick bronze signal tube the length of a forearm; around him the shoulders and backs of Vietnamese fighters with topknots and headbands. Natural light, real skin, mud and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no writing on flags, no text, no watermark, no children.
```

## Clip 1 · Biết mật hiệu của giặc (20 giây)

File Muse: `ls-c13-v10-1.mp4` · Ảnh khung đầu: `ls-c13-v10-1-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `cai_doi_sheet.png` · **Chữ hậu kỳ:** mốc "Tốt Động · cuối năm 1426"

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Northern Vietnam, a rainy night. Two shots, one hard cut at 8.0s.

ANH TƯ is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, mouth closed. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3. THE SCOUT is one Ming soldier like image_4, topknot under a black net cap, never a queue, unhurt and treated calmly. THE SQUAD LEADER is the same man as image_5, seen from behind.

SHOT 1, 0-8s, inside a thatched hut, one oil lamp: the scout sits on a mat and points at the short bronze signal tube in front of him, then lifts both hands and brings them together from two sides. A commander seen ONLY from behind, topknot under a black headband, plain dark-brown lamellar armour, looks at the tube, picks it up and weighs it in his hand. The men around him look at each other.
SHOT 2, 8-20s, outside, last hour of the night, wide flooded rice fields on both sides of one narrow raised road, light rain: fighters step down into knee-deep mud one after another, lie down flat and pull wet rice straw over their backs. Anh Tư lies with only his face above the water. The squad leader walks bent along the row and pushes one spear shaft down out of sight. The camera rises slowly: the men become harder and harder to see, until only fields, straw and rain are left.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: one warm oil lamp in shot 1, then dark blue-grey rain before dawn.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Nghĩa quân nằm sẵn ở ruộng lầy Tốt Động. Bắt được lính do thám, ta biết mật hiệu của giặc: nghe pháo nổ là hai mặt cùng đánh." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Rain on thatch, an oil lamp, then many feet in deep mud, frogs. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Nghĩa quân nằm sẵn ở ruộng lầy Tốt Động. Bắt được lính do thám, ta biết mật hiệu của giặc: nghe pháo nổ là hai mặt cùng đánh.*

## Ảnh khung đầu clip 2: `ls-c13-v10-2-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, early 15th century northern Vietnam, grey rainy dawn on a low grassy mound above flooded rice fields: close view of a short thick bronze signal tube standing upright on wet earth, a hand in a brown sleeve holding a smoking slow-match a finger's width from its touch hole; behind it, out of focus, wide flooded fields and one narrow raised road, empty and misty. Natural light, real skin, mud and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no writing on flags, no text, no watermark, no children.
```

## Clip 2 · Phát pháo của ta (20 giây)

File Muse: `ls-c13-v10-2.mp4` · Ảnh khung đầu: `ls-c13-v10-2-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Flooded rice fields and one narrow raised road, rainy grey dawn, northern Vietnam. Six shots with hard cuts.

ANH TƯ is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, covered in mud, lips closed while hiding. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3, covered in mud and straw. MING: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_4, plain dark-red flags.
REAL PHYSICS - VERY IMPORTANT: people have weight; they slip, tire, hesitate and bump into each other. Wood bends, shields are pushed back, mud and water stick to clothes. Crossbow bolts are few, fast and hard to see and hit shields, earth or trees; never a sky full of arrows. No explosion, no fireball, no flying bodies. Hundreds of real men are seen close and at middle distance, unevenly spaced, each doing something different; the rest fade into dust and distance. Falls only in wide shots, no wounds, no blood.

0-3s: on a low mound the slow-match touches the bronze signal tube. One short loud bang, a puff of white smoke; no fireball.
3-6.5s: from high above: a long red column with riders on the narrow road; an officer waves his arm forward and the column hurries in between the flooded fields.
6.5-10.5s: at water level: Anh Tư lies still under straw, only eyes and nose above the mud, one small leech on his cheek. Two arm's lengths away boots and horse legs go past and sink to the knee. He does not blink.
10.5-13.5s: the camera low over the mud: one man stands up, then ten, then the whole field on both sides of the road, water and straw running off them, spears up, shouting.
13.5-17s: handheld beside Anh Tư: he wades thigh-deep, loses his footing, gets up, pushes his shield against a Ming shield; behind it a horse is stuck to the belly and its rider climbs off.
17-20s: from high above: our men close in from both sides; the red column breaks into separate groups, many throw down their shields and wade back.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: grey rain light, brown mud, dull red coats.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: the private thought of Anh Tư, a calm, deadpan male voice. It starts at 3.0s, ends before 10.5s, and says exactly: "Pháo này ta bắn. Giặc tưởng hiệu của nó, kéo vào hết kìa. Đỉa cắn cũng nằm im." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: One cannon bang, then rain and boots sucking in mud, then a roar from the whole field, splashing, wood on wood. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Anh Tư (nghĩ thầm), vào ở giây 3.0: *Pháo này ta bắn. Giặc tưởng hiệu của nó, kéo vào hết kìa. Đỉa cắn cũng nằm im.*

## Ảnh khung đầu clip 3: `ls-c13-v10-3-dau.png`

Đính kèm `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical war film shot on location, early 15th century northern Vietnam, rainy grey morning after a battle, seen from far behind: a small group of Ming riders in muddy red coats and iron helmets hurries away from us along a narrow raised road between flooded fields, the rider in the middle in dark armour bent forward over his horse's neck and held up by the riders on both sides, faces not visible; plain dark-red flags and shields lie in the muddy water in the foreground. Natural light, real skin, mud and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no writing on flags, no text, no watermark, no children.
```

## Clip 3 · Vương Thông bỏ chạy (20 giây)

File Muse: `ls-c13-v10-3.mp4` · Ảnh khung đầu: `ls-c13-v10-3-dau.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Northern Vietnam, a rainy grey morning after the battle. Three shots, hard cuts at 6.0s and 13.0s.

ANH TƯ is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot, covered in mud, mouth closed. OURS: Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3, a few plain indigo flags. MING: Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_4.

SHOT 1, 0-6s, from far behind: a small group of Ming riders hurries away along the narrow raised road. The rider in the middle, in dark armour, face never visible, is bent over his horse's neck; the riders beside him hold him up. Dark-red flags and shields lie in the water.
SHOT 2, 6-13s, in the field: tired men pull each other out of the mud. Anh Tư sits down on the edge of the road, picks the leech off his cheek, looks at it, and puts it back in the water. The man next to him, still breathing hard, starts to smile. Men behind them raise spears and a plain indigo flag.
SHOT 3, 13-20s, aerial: the rain stops. Far away on the plain stands a very large walled citadel beside a wide river; the last riders reach it and its heavy gate closes behind them. On the roads around it, long columns of our men are already walking toward the walls.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. Plain cloth flags with no writing. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: grey morning, wet brown fields, a little clear sky at the end.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Nghĩa quân đại thắng. Vương Thông bị thương, bỏ chạy về thành Đông Quan. Từ trận này, giặc chỉ còn biết đóng cổng, chờ viện binh." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Hooves in mud, rain fading, tired cheering without words, then wind and a distant heavy gate. Very quiet slow war drums far underneath.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Nghĩa quân đại thắng. Vương Thông bị thương, bỏ chạy về thành Đông Quan. Từ trận này, giặc chỉ còn biết đóng cổng, chờ viện binh.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c13-1.mp3` | Nghĩa quân nằm sẵn ở ruộng lầy Tốt Động. Bắt được lính do thám, ta biết mật hiệu của giặc: nghe pháo nổ là hai mặt cùng đánh. |
| 2 | Anh Tư (nghĩ thầm) | 3.0 | `giong/ls-c13-2.mp3` | Pháo này ta bắn. Giặc tưởng hiệu của nó, kéo vào hết kìa. Đỉa cắn cũng nằm im. |
| 3 | Người dẫn chuyện | 1.0 | `giong/ls-c13-3.mp3` | Nghĩa quân đại thắng. Vương Thông bị thương, bỏ chạy về thành Đông Quan. Từ trận này, giặc chỉ còn biết đóng cổng, chờ viện binh. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Anh Tư (nghĩ thầm)** (giọng Achird): `Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c13-ruong-lay-tot-dong.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c13-ruong-lay-tot-dong.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: Chông sắt Cổ Sở, kết bằng chiếc chông chìm xuống bùn. Tập này mở ngay đêm đó, cạnh chính ruộng lầy ấy. Mai (13/1): Chính 15 "Bắn thư thay tên", giặc đã co về Đông Quan.

- **Bài "Trận Tốt Động – Chúc Động" (Wikipedia tiếng Việt, em đọc lại 25/12):** Vương Thông định cho một cánh đi vòng ra sau, nổ pháo làm hiệu để hai mặt cùng đánh. Nghĩa quân bắt được lính do thám nên biết kế, chủ động bắn pháo nhử giặc vào Tốt Động (bài dẫn Trần Trọng Kim và Phan Huy Lê).
- **Cũng theo bài đó:** Đinh Lễ, Lý Triện lệnh cho quân nằm im; trời mưa, ruộng nước lầy lội, giặc sa lầy trên đường hẹp. Vương Thông bị thương nặng, chạy về Đông Quan. Trận chính vào sáng sớm 7/11/1426.
- **Lược bớt:** trận phục kích ở Chúc Động cùng buổi sáng. Không nêu số giặc chết vì sử Việt và sử Trung Quốc chép rất khác nhau.
- **Dựng hình:** nằm phủ rơm trong ruộng nước, hình dáng ống pháo hiệu, cảnh hỏi lính do thám. **Hư cấu:** Anh Tư, cai đội, con đỉa.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Trận trông như thật: không mưa tên kín trời, không người bay, không cháy nổ, đám đông không đi đều như đúc.
- Clip 1: lính do thám không bị đánh, không bị trói đau; quân ta nằm xuống gần như biến mất.
- Clip 2: phát pháo chỉ có tiếng nổ và khói trắng; Anh Tư nằm im tới khi cả đồng đứng dậy.
- Clip 3: Vương Thông chỉ thấy từ xa, sau lưng; thành Đông Quan phải thật lớn.

## Đăng

**Tiêu đề:** `Ruộng lầy Tốt Động | Lam Sơn tập 14`

**Mô tả:**
```
Cuối năm 1426, giặc hẹn nhau: nghe pháo nổ là cùng tiến đánh. Không ngờ nghĩa quân biết trước mật hiệu, và phát pháo đầu tiên lại là của ta 🌧️ Nếu là bạn, bạn có nằm im nổi trong ruộng đầy đỉa không? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư, cai đội và lời thoại là hư cấu, cách nằm phục trong ruộng là dựng hình.
#povlichsu #POV #lichsuvietnam #lamson #totdong #khoinghialamson #anhtu
```

**YouTube Shorts:** `Ruộng lầy Tốt Động · Lam Sơn tập 14 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c13-ruong-lay-tot-dong.plan.txt ls-c13-ruong-lay-tot-dong.mp4` (giọng có sẵn trong clip)
