# Lam Sơn, tập 11: Thư dụ Cầm Bành (bản 9: clip 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối thứ Bảy 9/1/2027 · 4 clip × 20 giây, khoảng 80 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vấn đề:** vây hai tháng, Cầm Bành vẫn đóng cổng chờ cứu binh.
2. **Vì sao gửi thư:** đánh thì phá được, nhưng dân trong thành chết theo. Lê Lợi viết thư: mở cổng thì tha.
3. **Đưa thư:** Anh Tư một mình đi tới cổng, run trong bụng mà lá thư vẫn rung.
4. **Kết quả:** cứu binh không tới, cổng mở. Lê Lợi tha, quân không động tới dân.

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Cổng đóng kín → máy lùi xa: cả vòng vây quanh thành | **Người dẫn chuyện:** Nghĩa quân vây thành Trà Lân đã hai tháng. Cầm Bành đóng chặt cổng, chờ giặc ở Nghệ An tới cứu. Chờ mãi, con đường ấy vẫn không một bóng người. |
| 2 | Bàn tay gấp thư → ngoài lều là thành có vài ô cửa sáng | **Lê Lợi:** Không đánh nữa, trong thành còn dân. Viết thư cho Cầm Bành: mở cổng ra hàng thì ta tha hết. Mang tới tận cổng cho ta. |
| 3 | Anh Tư đi tới, mặt nghiêm mà lá thư run → đứng trước cổng cao | **Anh Tư (nghĩ thầm):** Cai bảo run thì run trong bụng. Em run trong bụng rồi, mà sao lá thư nó vẫn rung. |
| 4 | Cổng mở, quân trong thành đặt giáo → đi qua phố, nhặt giúp bà cụ cái rổ | **Người dẫn chuyện:** Cứu binh không tới, Cầm Bành mở cổng ra hàng. Lê Lợi tha cho, nghĩa quân không động tới dân. Một nhà mở cửa, rồi cả phố mở theo. |

**Hook:** `Một lá thư / mở một thành` · dự phòng: `Run trong bụng / mà thư vẫn rung`

**Ảnh cần có:** bốn ảnh khung đầu dưới đây, thêm `lam_son_quan_sheet.png`, `anh_tu_ref.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c10-v7-1-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, grey morning, early 15th century north-central Vietnam: frontal close view of a colossal closed citadel gate seen from outside, two leaves of thick dark timber studded with iron, scarred by old spear marks, set in a tall brick gateway with a dark tiled roof, high rammed-earth walls on both sides rising out of frame; tiny helmeted guards look down from the top. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No flags, no writing, no text, no watermark.
```

## Clip 1 · Hai tháng vây thành (20 giây)

File Muse: `ls-c10-v9-1.mp4` · Ảnh khung đầu: `ls-c10-v7-1-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** mốc "Thành Trà Lân · cuối năm 1424"

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A hill citadel above a river, grey morning, north-central Vietnam. One continuous shot, no cut.

The besiegers are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2. Only the garrison is on the walls; every besieger is outside and below.

0-3s: close on the big closed gate of dark timber and iron studs. A little dust falls from a beam.
3-12s: the camera moves straight backward and slowly up, over the moat, a thorn fence, men sitting around cooking pots, one mending a sandal, one asleep, then many shelters. The whole citadel comes into view on its hill, walls about five times a man's height, with huts, ditches and smoke all around it down to the river.
12-15s: the camera stops far away. The gate is a small dark spot.
15-20s: the camera turns slowly to one side: a long road leads from the citadel to the horizon. Nobody is on it.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: flat grey light, brown earth, thin smoke.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Nghĩa quân vây thành Trà Lân đã hai tháng. Cầm Bành đóng chặt cổng, chờ giặc ở Nghệ An tới cứu. Chờ mãi, con đường ấy vẫn không một bóng người." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Wind, crows, a cough, a pot lid. No music.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Nghĩa quân vây thành Trà Lân đã hai tháng. Cầm Bành đóng chặt cổng, chờ giặc ở Nghệ An tới cứu. Chờ mãi, con đường ấy vẫn không một bóng người.*

## Ảnh khung đầu clip 2: `ls-c10-v7-2-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, night inside a simple thatched command tent, early 15th century north-central Vietnam, close shot from behind and above a man's shoulder: his strong hands fold a sheet of handmade paper with a vermilion-red border on a low wooden table beside a brush, an inkstone and an oil lamp; only the edge of his dark lamellar shoulder armour and indigo sleeve is visible; the writing on the paper is hidden by the fold. Warm lamp light, deep shadows. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No readable letters, no text, no watermark.
```

## Clip 2 · Viết cho nó lá thư (20 giây)

File Muse: `ls-c10-v9-2.mp4` · Ảnh khung đầu: `ls-c10-v7-2-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Inside a thatched tent at night, north-central Vietnam. One continuous shot, no cut.

A commander is seen ONLY from behind, face never shown: topknot under a dark headband, plain dark-brown lamellar armour over an indigo tunic. No writing is readable.

0-5s: close on his hands on a low table with a brush, an inkstone and an oil lamp. He folds a sheet of paper with a red border, once, twice, and presses the fold flat with his thumb.
5-11s: the camera rises slowly to behind his shoulder. Through the open door of the tent we see the dark citadel on its hill, with a few small lit windows inside the walls. He looks at them.
11-15s: without turning he holds the letter out to the side. A thin tanned hand in a brown sleeve takes it carefully with two fingers, then with the whole hand.
15-20s: the hand closes around the letter. A thin man in brown, seen only from behind, bows, steps out of the tent and walks toward the dark citadel.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: dark night, one warm oil lamp.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, steady, commanding male voice, the speaker's mouth is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Không đánh nữa, trong thành còn dân. Viết thư cho Cầm Bành: mở cổng ra hàng thì ta tha hết. Mang tới tận cổng cho ta." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Paper, lamp flame, crickets, a dog far away. No music.
```

**Lời trong clip này:** Lê Lợi, vào ở giây 1.0: *Không đánh nữa, trong thành còn dân. Viết thư cho Cầm Bành: mở cổng ra hàng thì ta tha hết. Mang tới tận cổng cho ta.*

## Ảnh khung đầu clip 3: `ls-c10-v7-3-dau.png`

Đính kèm `anh_tu_ref.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, early morning on a bare dirt causeway, early 15th century north-central Vietnam: a lean Vietnamese man around 30 with a small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown tunic with a brown sash, barefoot, walks straight toward the camera, very upright and stiff, holding a folded letter with a vermilion-red border in front of his chest with both hands; far behind him, out of focus, a siege camp whose men have all stopped to watch. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No flags, no text, no watermark.
```

## Clip 3 · Run trong bụng (20 giây)

File Muse: `ls-c10-v9-3.mp4` · Ảnh khung đầu: `ls-c10-v7-3-dau.png` · Đính kèm: `anh_tu_ref.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A bare earth causeway to a citadel gate, early morning, north-central Vietnam. Two shots, one hard cut at 11.0s.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot. His mouth stays closed the whole time.

SHOT 1, 0-11s: the camera moves backward in front of him at walking pace, chest-up. He walks without stopping, back very straight, eyes ahead, face serious, holding a folded letter with a red border in both hands. The letter shakes and rattles. He looks down at it, holds it tighter against his chest; the sleeve shakes too. He swallows and keeps walking. Far behind him a group of men has stopped working to watch.
SHOT 2, 11-15s: from low behind him: he stops in front of the closed gate and holds the letter up. The walls are about five times his height. Along the top, guards in helmets lean over one by one and point spears down at him.
15-20s: still shot 2: a small shutter in the gate opens, an arm reaches out, takes the letter and closes the shutter. He stands there with both hands still held up, empty, and they are still shaking.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: pale cool morning, brown earth.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: the private thought of Anh Tư, a calm, deadpan male voice. It starts at 1.0s, ends before 19s, and says exactly: "Cai bảo run thì run trong bụng. Em run trong bụng rồi, mà sao lá thư nó vẫn rung." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Bare feet on earth, rattling paper, wind, then spear shafts on stone. No music.
```

**Lời trong clip này:** Anh Tư (nghĩ thầm), vào ở giây 1.0: *Cai bảo run thì run trong bụng. Em run trong bụng rồi, mà sao lá thư nó vẫn rung.*

## Ảnh khung đầu clip 4: `ls-c10-v7-4-dau.png`

Đính kèm `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, sunny late morning, early 15th century north-central Vietnam, symmetrical frontal wide shot from outside: a colossal citadel gate of iron-studded timber in a brick gateway with a dark tiled roof, a thin vertical line of warm light just appearing between its two closed leaves; before it on both sides of the empty causeway stand long silent ranks of Vietnamese peasant fighters with topknots, headbands and spears, seen from behind. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No flags, no writing, no text, no watermark.
```

## Clip 4 · Cổng mở (20 giây)

File Muse: `ls-c10-v9-4.mp4` · Ảnh khung đầu: `ls-c10-v7-4-dau.png` · Đính kèm: `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. The same citadel gate, late morning. One continuous shot, no cut.

The besiegers are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_2; they stay outside until the gate is fully open.

0-4s: the camera stands still behind two loose lines of waiting men. A bar is pulled away inside; one gate leaf opens a hand's width, stops, then both are pushed open by many hands. Dust falls from them.
4-9s: inside stands the garrison. An older man in a dark robe, far from the camera, bows and holds up the letter with the red border. Behind him soldiers lay their spears on the ground, some at once, some after looking at their neighbours.
9-15s: the camera walks forward through the gateway into a street of thatched houses with our men, who walk in two lines and touch nothing. A door opens a little and an old woman looks out. One soldier picks up a basket that has rolled onto the road and sets it by her step.
15-20s: the old woman opens her door fully. Further along the street other doors open, and grown men and women step out to look.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: warm late-morning sun, brown earth.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 3.0s, ends before 19s, and says exactly: "Cứu binh không tới, Cầm Bành mở cổng ra hàng. Lê Lợi tha cho, nghĩa quân không động tới dân. Một nhà mở cửa, rồi cả phố mở theo." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: A wooden bar, hinges, spears put down on earth, footsteps, a rooster. No music.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 3.0: *Cứu binh không tới, Cầm Bành mở cổng ra hàng. Lê Lợi tha cho, nghĩa quân không động tới dân. Một nhà mở cửa, rồi cả phố mở theo.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c10-1.mp3` | Nghĩa quân vây thành Trà Lân đã hai tháng. Cầm Bành đóng chặt cổng, chờ giặc ở Nghệ An tới cứu. Chờ mãi, con đường ấy vẫn không một bóng người. |
| 2 | Lê Lợi | 1.0 | `giong/ls-c10-2.mp3` | Không đánh nữa, trong thành còn dân. Viết thư cho Cầm Bành: mở cổng ra hàng thì ta tha hết. Mang tới tận cổng cho ta. |
| 3 | Anh Tư (nghĩ thầm) | 1.0 | `giong/ls-c10-3.mp3` | Cai bảo run thì run trong bụng. Em run trong bụng rồi, mà sao lá thư nó vẫn rung. |
| 4 | Người dẫn chuyện | 3.0 | `giong/ls-c10-4.mp3` | Cứu binh không tới, Cầm Bành mở cổng ra hàng. Lê Lợi tha cho, nghĩa quân không động tới dân. Một nhà mở cửa, rồi cả phố mở theo. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Lê Lợi** (giọng Orus): `Say in a deep, steady, commanding Northern Vietnamese male voice, clear diction, normal pace:`
- **Anh Tư (nghĩ thầm)** (giọng Achird): `Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c10-thu-du-cam-banh.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c10-thu-du-cam-banh.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: Lửa trại bỏ không. Mai (10/1): Chính 12 "Bỏ chỗ rắn, đánh chỗ mềm". **Chờ anh quyết thứ tự:** đúng sử thì tập này đứng trước "Lửa trại bỏ không".

- ***Việt Nam sử lược*:** Cầm Bành chờ cứu binh mãi không được, phải mở cửa thành ra hàng.
- **Bài "Chiến dịch giải phóng Nghệ An" (Wikipedia tiếng Việt):** nghĩa quân vừa đánh vừa dụ hàng, vây khoảng hai tháng; Lê Lợi tha cho Cầm Bành.
- **Kế hoạch 18 tập ghi theo *Toàn thư*:** Lê Lợi sai người chiêu dụ Cầm Bành. Em chưa đọc lại được bản gốc.
- **Hư cấu, dựng hình:** Anh Tư là người đưa thư, lá thư viền son, câu của Lê Lợi, hình dáng thành và cổng.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Clip 1: không có nghĩa quân trên tường.
- Clip 3: chỉ lá thư và tay áo run, mặt vẫn nghiêm.
- Clip 4: cổng mở hẳn rồi quân ta mới vào.
- Không nhạc, không cờ.

## Đăng

**Tiêu đề:** `Thư dụ Cầm Bành | Lam Sơn tập 11`

**Mô tả:**
```
Vây hai tháng, Lê Lợi không phá thành mà gửi một lá thư ✉️ "Miền Trà Lân trúc chẻ tro bay", bạn còn nhớ câu này trong Bình Ngô đại cáo không? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư đưa thư, lời thoại và câu nói của Lê Lợi là hư cấu.
#povlichsu #POV #lichsuvietnam #lamson #binhngodaicao #tralan #anhtu
```

**YouTube Shorts:** `Thư dụ Cầm Bành · Thành Trà Lân · Lam Sơn tập 11 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c10-thu-du-cam-banh.plan.txt ls-c10-thu-du-cam-banh.mp4` (giọng có sẵn trong clip)
