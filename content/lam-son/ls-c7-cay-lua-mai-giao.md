# Lam Sơn, tập 8: Cấy lúa, mài giáo (bản 10: 3 clip × 20 giây, chung prompt, tách khối hình và khối tiếng)

**Đăng 19h tối thứ Tư 6/1/2027 · 3 clip × 20 giây, đúng 60 giây** · dọc 9:16 · một bản dùng chung TikTok, YouTube Shorts, Facebook.

**Cách làm bản này:**

- Dán **nguyên một khung prompt** vào Muse, clip ra có sẵn tiếng nói.
- Trong prompt, **hình viết đủ ở trên**, **tiếng nằm riêng ở cuối** kèm lệnh không vẽ theo lời.
- Lời chỉ nhắc thứ đã có trong cảnh, để nếu Muse có vẽ theo thì cũng không lạc.
- Không nhép môi: người có lời quay lưng hoặc ngậm miệng.

**Mạch truyện, mỗi clip một ý:**

1. **Vì sao phải hòa:** sau trận Khôi, quân kiệt sức, hết gạo, lính quấn băng cũng xuống cấy. Cai đội soi hàng, cây mạ của Anh Tư đổ.
2. **Hòa mà vẫn chuẩn bị đánh:** Anh Tư bị phạt canh ruộng, ngồi mài giáo; xa xa lò rèn đỏ.
3. **Vì sao hết hòa:** giặc sinh nghi, giữ luôn sứ giả. Hàng người gặt lần lượt đứng dậy, tay ai cũng cầm giáo.

## Xem nhanh

| Clip | Hình (gửi Muse) | Lời (có sẵn trong prompt) |
|---|---|---|
| 1 | Bàn tay quấn băng cắm mạ → cả hàng lính bị thương đang cấy → cai đội đi soi hàng, cây mạ cuối đổ | **Người dẫn chuyện:** Sau trận Khôi, nghĩa quân kiệt sức, gạo cũng hết. Lê Lợi đành xin giảng hòa, cho quân về ruộng cấy lúa. Người còn băng tay cũng xuống cấy. |
| 2 | Đêm, Anh Tư ngồi mài giáo cạnh cây mạ nghiêng; xa xa mấy lò rèn đỏ | **Anh Tư (nghĩ thầm):** Cây mạ em nghiêng, cai phạt canh ruộng cả đêm. Ngày cấy lúa, đêm mài giáo. Giặc hỏi thì em bảo rèn liềm gặt. |
| 3 | Cổng trại giặc khép sau lưng sứ giả → hàng người gặt lần lượt đứng dậy, tay cầm giáo | **Người dẫn chuyện:** Sứ giả mang lễ vật sang trại giặc. Giặc sinh nghi, giữ người không cho về. Cuộc hòa đến đây là hết. Muốn sống thì phải cầm giáo trở lại. |

**Hook:** `Ngày cấy lúa / đêm mài giáo` · dự phòng: `Hàng lúa này / là hàng quân`

**Ảnh cần có:** ba ảnh khung đầu dưới đây (ảnh nào anh đã tạo rồi thì dùng lại, tên giữ nguyên), thêm `lam_son_quan_sheet.png`, `cai_doi_sheet.png`, `anh_tu_ref.png`, `minh_quan_sheet.png`. Clip nào hỏng chỉ cần tạo lại đúng clip đó.

**Nếu trước đây đã chạy tập này bằng `useapi_muse.py`:** lần đầu thêm `--redo` kèm số clip (ví dụ `--clips 1 --redo 1`).

# Prompt từng clip

## Ảnh khung đầu clip 1: `ls-c7-v7-1-dau.png`

Đính kèm `lam_son_quan_sheet.png`, `cai_doi_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, camera at water level in a flooded rice paddy at dawn, early 15th century northern Vietnam: in close-up a rough tanned hand with a clean strip of brown cloth bandaged around the wrist and forearm presses one young green rice seedling into still muddy water, ripples spreading, the sky reflected; behind it, soft and out of focus, a straight row of seedlings and bent figures. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No blood, no text, no watermark, no modern objects, no children.
```

## Clip 1 · Lính quấn băng đi cấy (20 giây)

File Muse: `ls-c7-v10-1.mp4` · Ảnh khung đầu: `ls-c7-v7-1-dau.png` · Đính kèm: `lam_son_quan_sheet.png`, `cai_doi_sheet.png` · **Chữ hậu kỳ:** mốc "Lam Sơn · năm 1423"

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Flooded rice paddies in a mountain valley of northern Vietnam. Two shots, one hard cut at 11.0s.

The planting men are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, no metal helmets, dressed like image_2, trousers rolled to the knee, unarmed. The squad leader is the same man as image_3, seen from behind, mouth never visible: stocky, about 45, small topknot under a dark indigo headband, indigo cotton tunic.

SHOT 1, 0-11s, dawn: at water level, a hand with a strip of brown cloth tied around the wrist pushes a green seedling into the mud. The camera rises to waist height and moves backward along the row: one man after another bends and plants, one with cloth tied around his head, one with his arm in a cloth sling. It stops on a wide view of about twenty men; a stack of spears stands on the earth bank behind them.
SHOT 2, 11-20s, bright morning: the camera follows two steps behind the squad leader as he walks along the bank, hands behind his back, checking the straight rows. At the end of the last row one seedling leans and falls flat on the water. Beside it a lean man in a brown tunic, seen from behind, stops moving. The squad leader points at the bank next to the seedling and walks off.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: cool dawn in shot 1, clear fresh green morning in shot 2.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Sau trận Khôi, nghĩa quân kiệt sức, gạo cũng hết. Lê Lợi đành xin giảng hòa, cho quân về ruộng cấy lúa. Người còn băng tay cũng xuống cấy." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Water around legs, mud, frogs, a few birds, one small splash. No music.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Sau trận Khôi, nghĩa quân kiệt sức, gạo cũng hết. Lê Lợi đành xin giảng hòa, cho quân về ruộng cấy lúa. Người còn băng tay cũng xuống cấy.*

## Ảnh khung đầu clip 2: `ls-c7-v7-3-dau.png`

Đính kèm `anh_tu_ref.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, moonlit night, early 15th century northern Vietnam: a lean Vietnamese man around 30 with a small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown tunic, barefoot, sits on a low earth dike beside a flooded rice paddy, a spear lying across his knees with a red cord tied around its shaft, a small red whetstone in his right hand on the spearhead; at his feet in the black mirror-like water one single rice seedling leans crookedly; behind him only darkness and faint mountains. Cold blue moonlight. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No flags, no text, no watermark.
```

## Clip 2 · Đêm mài giáo (20 giây)

File Muse: `ls-c7-v10-2.mp4` · Ảnh khung đầu: `ls-c7-v7-3-dau.png` · Đính kèm: `anh_tu_ref.png` · **Chữ hậu kỳ:** không

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. A flooded rice paddy at night under a half moon, northern Vietnam. One continuous shot, no cut.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot. His mouth stays closed the whole time.

0-10s: he sits on the earth bank with a spear across his knees, a red cord tied on its shaft, and rubs a small red whetstone along the spearhead with short even strokes. He stops, tests the edge with his thumb, looks around once and goes on. The camera moves slowly to the right around him, about a quarter circle; behind him, across the dark water, a few small forge fires come into view at the foot of the hill, their reflections broken by ripples.
10-15s: he looks at one crooked seedling in the water at his feet and pushes it upright with the end of the spear. It leans over again. He looks at it, breathes out, and goes back to sharpening.
15-20s: up on the hill one more forge fire is lit. He looks at it, shifts on the bank, and goes on with short even strokes.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: dark blue moonlight, a few small orange fires.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: the private thought of Anh Tư, a calm, deadpan male voice. It starts at 1.0s, ends before 19s, and says exactly: "Cây mạ em nghiêng, cai phạt canh ruộng cả đêm. Ngày cấy lúa, đêm mài giáo. Giặc hỏi thì em bảo rèn liềm gặt." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Stone on iron, frogs, crickets, faint hammering far away. No music.
```

**Lời trong clip này:** Anh Tư (nghĩ thầm), vào ở giây 1.0: *Cây mạ em nghiêng, cai phạt canh ruộng cả đêm. Ngày cấy lúa, đêm mài giáo. Giặc hỏi thì em bảo rèn liềm gặt.*

## Ảnh khung đầu clip 3: `ls-c7-v7-4-dau.png`

Đính kèm `minh_quan_sheet.png`, `lam_son_quan_sheet.png`.

```text
Vertical 9:16, photorealistic frame from a historical film shot on location, grey misty morning, early 15th century northern Vietnam, symmetrical wide shot from far behind: a small party of six unarmed Vietnamese men in plain dark robes and topknots, seen only from behind, carries red lacquered boxes hung on bamboo poles along a straight dirt road toward a tall timber palisade fort; its two heavy gate leaves stand wide open, dark inside, guards in red quilted coats and iron helmets on both sides. Natural light, real skin, dirt and worn cloth, 35mm lens. Not painterly, no glow, no light beams. No flags, no writing, no text, no watermark.
```

## Clip 3 · Hàng lúa thành hàng quân (20 giây)

File Muse: `ls-c7-v10-3.mp4` · Ảnh khung đầu: `ls-c7-v7-4-dau.png` · Đính kèm: `minh_quan_sheet.png`, `lam_son_quan_sheet.png` · **Chữ hậu kỳ:** "Sứ giả Lê Trăn" 1.0-4.5s

```
Vertical 9:16 video, 20 seconds, starting exactly on image_1. Northern Vietnam, early 15th century. Two shots, one hard cut at 8.0s. The camera stands still in both.

The guards are Ming soldiers: red quilted coats, brigandine, red felt hats or iron helmets, topknots under black net caps, never a queue, like image_2. The men in the second shot are Vietnamese peasant fighters, no uniform: topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, spears, crossbows, round rattan shields, no metal helmets, like image_3.

SHOT 1, 0-8s, misty morning: six unarmed men in plain dark robes, seen from behind, carry lacquered boxes on bamboo poles up a muddy road and through the open gate of a timber fort. The guards look them over and let them in. When the last one is inside, two guards push the heavy gate leaves shut, one after the other. The empty road remains.

SHOT 2, 8-15s, late afternoon: a ripe rice field. A row of men bends in the rice, seen from behind. The nearest one, a spear with a red cord on its shaft in his hand, stops, listens, straightens up and lifts the spear out of the rice. The man next to him sees it and does the same, then others further down the row, some quickly, some late, until all of them stand holding spears and look toward the same side of the field.
15-20s: still shot 2: the man with the red cord steps out of the rice onto the path. The others follow him one by one, leaving the cut bundles lying in the field.

LOOK: photorealistic, like raw footage from a historical film shot on location with real actors and real objects; 35mm lens, natural light, normal speed, slight handheld movement, real skin, sweat, dirt and worn cloth, natural colours. Vietnam, early 15th century, not Chinese or Japanese. No flags. No text, no letters, no watermark, no modern objects, no children. AVOID: slow motion, light beams, glow, painterly or video-game look, perfect symmetry, copied faces. COLOUR: shot 1 cold grey mist; shot 2 warm late sun on yellow rice.

SOUND ONLY - VERY IMPORTANT: this last part is the soundtrack, not the picture. The picture is already fully described above. Do not illustrate the words of the voice: no extra person, object, place or event may appear because of them.
Voice, VIETNAMESE ONLY, Northern Vietnamese accent, clear correct tones, normal pace: a deep, calm, serious male documentary narrator who is never seen. It starts at 1.0s, ends before 19s, and says exactly: "Sứ giả mang lễ vật sang trại giặc. Giặc sinh nghi, giữ người không cho về. Cuộc hòa đến đây là hết. Muốn sống thì phải cầm giáo trở lại." The line is said once. No other words in any language, no singing. All lips on screen stay closed or out of sight.
Under the voice, softly: Footsteps, creaking poles, the thud of the gate, then wind in dry rice and cloth. No music.
```

**Lời trong clip này:** Người dẫn chuyện, vào ở giây 1.0: *Sứ giả mang lễ vật sang trại giặc. Giặc sinh nghi, giữ người không cho về. Cuộc hòa đến đây là hết. Muốn sống thì phải cầm giáo trở lại.*

# Dự phòng khi Muse đọc sai

Clip nào hình đẹp mà giọng sai thì không cần tạo lại: tắt tiếng clip đó rồi ghép file mp3 dưới đây vào đúng giây.

| Clip | Ai nói | Vào ở giây | File | Câu |
|---|---|---|---|---|
| 1 | Người dẫn chuyện | 1.0 | `giong/ls-c7-1.mp3` | Sau trận Khôi, nghĩa quân kiệt sức, gạo cũng hết. Lê Lợi đành xin giảng hòa, cho quân về ruộng cấy lúa. Người còn băng tay cũng xuống cấy. |
| 2 | Anh Tư (nghĩ thầm) | 1.0 | `giong/ls-c7-2.mp3` | Cây mạ em nghiêng, cai phạt canh ruộng cả đêm. Ngày cấy lúa, đêm mài giáo. Giặc hỏi thì em bảo rèn liềm gặt. |
| 3 | Người dẫn chuyện | 1.0 | `giong/ls-c7-3.mp3` | Sứ giả mang lễ vật sang trại giặc. Giặc sinh nghi, giữ người không cho về. Cuộc hòa đến đây là hết. Muốn sống thì phải cầm giáo trở lại. |

**Prompt giọng** (dán vào công cụ đọc khác nếu anh không dùng file có sẵn; phía sau dấu hai chấm là câu cần đọc):

- **Người dẫn chuyện** (giọng Charon): `Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace:`
- **Anh Tư (nghĩ thầm)** (giọng Achird): `Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace:`

**Đọc lại một câu:** sửa câu trong `ls-c7-cay-lua-mai-giao.loi.txt` rồi chạy `python3 ../tools/giong_doc.py ls-c7-cay-lua-mai-giao.loi.txt --lai 2` (2 là số clip).

## Lịch sử và nối tập

**Nối tập:** Tối qua: Kẹp giữa hai đầu (Khôi Huyện). Mai (7/1): Chính 9 "Về núi cũ, đánh trận mới", mở đúng bằng việc sứ giả bị giữ.

- **Có trong *Việt Nam sử lược* (em đọc lại 22/12):** sau trận Khôi, nghĩa quân lui về Chí Linh, thiếu ăn; Lê Lợi sai Lê Trăn đi xin hòa. Năm 1423, Lê Trăn mang lễ vật sang; Trần Trí ngờ có ý khác, giữ lại không cho về; Lê Lợi tuyệt giao.
- **Hư cấu, dựng hình:** Anh Tư, cai đội, lời của họ, cảnh cấy có lính bị thương, lò rèn đêm, cảnh hàng quân đứng dậy trong ruộng.

## Kiểm tra sau khi tạo

- Nghe đủ câu, đúng dấu, không thêm lời lạ. Hình đẹp mà giọng sai thì dùng mp3 dự phòng.
- Hình không vẽ thêm thứ gì chỉ có trong lời.
- Người nói quay lưng hoặc ngậm miệng, không mấp máy môi.
- Clip 1: thấy lính quấn băng, rồi cây mạ cuối hàng đổ; cai đội không quay mặt lại máy.
- Clip 2: một cây mạ nghiêng; lò rèn hiện dần khi máy vòng.
- Clip 3: cổng khép hẳn trước khi cắt; người trong ruộng đứng dậy không cùng lúc.

## Đăng

**Tiêu đề:** `Cấy lúa, mài giáo | Lam Sơn tập 8`

**Mô tả:**
```
Năm 1423, quân kiệt sức, gạo hết, Lê Lợi xin hòa. Lính về ruộng cấy lúa, nhưng đêm nào lò rèn cũng đỏ 🌾🗡️ Theo bạn, giặc nghi ngờ từ lúc nào? 👇
Video do AI tạo, dựa trên sử liệu về khởi nghĩa Lam Sơn; Anh Tư, cai đội và lời thoại là hư cấu.
#povlichsu #POV #lichsuvietnam #lamson #khoinghialamson #anhtu
```

**YouTube Shorts:** `Cấy lúa, mài giáo · Mùa hòa 1423 · Lam Sơn tập 8 #Shorts`. Thêm dòng nguồn như trên.

Khi đăng: bật nhãn nội dung AI trên cả ba nền tảng.

## Dựng

`python3 ../tools/tiktok.py ls-c7-cay-lua-mai-giao.plan.txt ls-c7-cay-lua-mai-giao.mp4` (giọng có sẵn trong clip)
