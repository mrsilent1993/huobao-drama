# La Mã, đoạn 30 giây: Dựng trại hành quân trong một buổi chiều (Dacia, năm 101)

**3 clip × 10 giây, khoảng 30 giây**, dọc 9:16. Đăng riêng trên X (tài khoản La Mã) hoặc chèn trước/sau tập 3 (`roman-101`, hành quân vào Dacia).

**File Muse đặt tên:** `roman-camp-1..3.mp4` · **Giọng:** theo công thức của seri: 3 câu tiếng Anh của người lính (giọng trầm, trong đầu, không ai trên hình mấp máy môi) + 1 khẩu lệnh Latin hô xa. Không có người dẫn chuyện giảng sử.

## Mạch

- Dựng theo khung "time-lapse xây thành trên đảo sông" của tập Như Nguyệt 1077 (máy khóa cao, công trình mọc lên từng phần).
- **Cấu trúc:** Trước–Sau. Clip 1: cao nguyên cỏ trống bên khúc sông. Clip 3: trại vuông hoàn chỉnh, đuốc thắp dọc lũy.
- **Máy:** cả 3 clip là **một góc máy khóa cố định**, đặt cao nhìn chéo xuống.
  - Vật mốc không bao giờ đổi: khúc quanh sông, cây sồi già đứng một mình ngoài góc trại, mỏm đá xám.
  - Clip 2 và 3 lấy **khung cuối clip trước** làm ảnh khung đầu (`python3 content-en/tools/short20.py lastframe <clip>.mp4`).
- **Ánh sáng chạy theo thời gian** (cả buổi chiều, không phải nhiều ngày như Như Nguyệt):
  - Clip 1: đầu giờ chiều, nắng gắt, bóng mây lướt nhanh.
  - Clip 2: chiều muộn, nắng xiên dần.
  - Clip 3: chậm lại, giờ vàng chuyển sang giờ xanh, đuốc thắp dọc lũy. Đây là khung kết.

**Lịch sử:**
- **A:** quân La Mã đi chiến dịch dựng trại có hào, lũy đất và cọc **mỗi tối**, kể cả khi chỉ ở một đêm (Polybius VI.27–32, Josephus *Chiến tranh Do Thái* III.76–84).
- **A:** trại vuông, đường thẳng, 4 cổng; lều da 8 người (contubernium) xếp thành hàng; lều chỉ huy ở giữa. Thợ đo (mensores) dùng groma cắm mốc trước khi quân đến.
- **A:** cọc gỗ hai đầu nhọn (pila muralia) cắm trên lũy, khảo cổ tìm được nhiều chiếc.
- **B:** thời gian dựng khoảng 2–3 giờ là ước tính. Sáng hôm sau phá trại (Josephus tả lấp hào, đốt trại) chi tiết thay đổi theo thời kỳ.
- **B:** cách bố trí cụ thể (Hyginus, *De munitionibus castrorum*) là tài liệu muộn hơn, khoảng thế kỷ 2.
- **C:** người lính kể là hư cấu. Video không nêu kích thước trại hay số quân.

## Xem nhanh: lời

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.8–4.0 | Lính (giọng trong đầu) | Twenty miles marched. Now we build a fort. | Twenty miles marched. Now we build a fort. |
| 1 | 6.0–7.0 | Centurion hô xa (Latin) | Fodite! | [Dig!] |
| 2 | 0.8–4.2 | Lính | Ditch, wall, stakes. Then the tents. Every night. | Ditch, wall, stakes. Then the tents. Every night. |
| 3 | 5.5–9.0 | Lính | Tomorrow we tear it down. And march. | Tomorrow we tear it down. And march. |

Tiếng Anh: 3 câu, 7–8 từ mỗi câu (khoảng 2,6 từ/giây cho giọng trầm chậm). Latin: 1 khẩu lệnh (*fodite* = đào đi, số nhiều; hạng B: nghĩa đúng, câu hô không được ghi lại).

## Ảnh khung đầu (tạo một lần, cho clip 1): lưu thành `roman-camp-canh.png`

```
Vertical 9:16, photorealistic historical reconstruction, high aerial view looking down at an angle onto a wide flat grassy plateau beside a bend of a green river in the hills north of the Danube, spring 101 AD, bright early afternoon light. The plateau is empty open grass. Fixed landmarks: the river bend along the bottom of the frame, one giant old oak tree standing alone near the river outside where the camp will be, and a grey rocky outcrop at the right edge. Four tiny surveyors in red tunics stand on the grass planting tall plain white-painted wooden poles to mark the corners of a large square; one of them sights along a groma, a wooden cross on a pole with four hanging plumb lines. At the top left edge of the frame, the head of a long column of tiny Roman legionaries is just arriving along a dirt road, dust rising. Period: 101 AD, segmented plate armour, red tunics, large curved red rectangular shields carried on the back, packs on poles. No flags or banners, no text, no modern objects, no children.
```

## Clip 1 · cắm mốc, đào hào, đắp lũy

File Muse: `roman-camp-1.mp4` · Ảnh khung đầu: `roman-camp-canh.png`

**Chữ mở (hậu kỳ chèn):** "A Roman army builds\Na fort every night" 0–2,6s

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one view for all 10 seconds.
- The camera is LOCKED: same height, same angle, same framing for all 10 seconds; no zoom, no pan, no cut.
- No flags or banners, no on-screen text, letters or numbers, no blood, no children, no modern objects.

Vertical 9:16, one continuous 10-second shot. Photorealistic historical reconstruction, aerial time-lapse of a single afternoon.

Time-lapse, done right: the camera and the geography stay fixed (the same river bend, the same giant oak tree, the same grey rocky outcrop); only light, racing cloud shadows, water and the flowing lines of tiny people move. No camera shake, nothing morphs; every structure is built piece by piece and then stays exactly where it is.

0-3s: the long column of tiny legionaries pours onto the plateau and spreads out along the lines between the white corner poles; packs and shields are stacked in neat piles.
3-10s: a deep ditch is dug around all four sides of the square at once, thousands of tiny men with short pick-axes and wicker baskets; the dug earth is thrown inward and a low brown earth rampart rises along the inside of the ditch, section by section, all the way round; four gaps are left open in the middle of each side as gates.

Spoken audio, nobody on screen moves their lips:
- 0.8-4.0s, voice-over, the soldier's own inner voice: a deep, low, calm young male voice, quiet and tired, English with a neutral accent: "Twenty miles marched. Now we build a fort."
- 6.0-7.0s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c like k, v like w): "Fodite!"

Audio: wind over the grass, thousands of picks hitting earth, baskets, distant shouted orders, a horn call.

Final frame: an empty square of fresh brown rampart and ditch with four gate gaps, the oak tree, the river bend and the rocky outcrop unchanged, stable and clean.
```

## Clip 2 · cọc trên lũy, lều mọc thành phố (nối liền clip 1)

File Muse: `roman-camp-2.mp4` · Ảnh khung đầu: **khung cuối clip 1** `roman-camp-1-last.png`

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip: the attached image is its LAST FRAME. Start exactly on it: same view, same light, same rampart, same oak tree, same river bend; then the time-lapse simply carries on.
- The camera is LOCKED: same height, same angle, same framing for all 10 seconds; no zoom, no pan, no cut. Never re-establish the scene, never go back to the empty plateau.
- No flags or banners, no on-screen text, letters or numbers, no blood, no children, no modern objects.

Vertical 9:16, one continuous 10-second shot. Photorealistic historical reconstruction, aerial time-lapse of the same afternoon, the sun lowering.

Time-lapse, done right: the camera and the geography stay fixed; only light, cloud shadows, water and the flowing lines of tiny people move. Every structure is built piece by piece and then stays exactly where it is; nothing melts, slides or morphs into place.

0-4s: along the top of the whole rampart, rows of short sharpened wooden stakes are set in, section by section, until a spiky palisade line runs all the way round the square.
4-10s: inside the square, rows of brown leather tents pop up in perfectly straight lines along two wide crossing streets; a larger tent rises at the very centre where the streets meet; mules and carts are led into lines; the shadows grow long.

Spoken audio, nobody on screen moves their lips:
- 0.8-4.2s, the same voice-over, the soldier's own inner voice: the same deep, low, calm young male voice, quiet and tired, English: "Ditch, wall, stakes. Then the tents. Every night."

Audio: mallets on stakes, leather tents flapping, mules, a distant horn call.

Final frame: the finished square camp, palisade all round, straight streets of brown tents, the central tent, the oak tree and the river bend unchanged, late afternoon light, stable and clean.
```

## Clip 3 · giờ vàng sang giờ xanh, đuốc thắp dọc lũy (nối liền clip 2)

File Muse: `roman-camp-3.mp4` · Ảnh khung đầu: **khung cuối clip 2** `roman-camp-2-last.png`

**Chữ kết (hậu kỳ chèn, 3,5 giây cuối):** "Gone by morning.\NBuilt again at dusk."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip: the attached image is its LAST FRAME. Start exactly on it, then the time-lapse carries on and slows down to real time.
- The camera is LOCKED: same height, same angle, same framing for all 10 seconds; no zoom, no pan, no cut.
- No flags or banners, no on-screen text, letters or numbers, no blood, no fighting, no children, no modern objects.

Vertical 9:16, one continuous 10-second shot. Photorealistic historical reconstruction, aerial time-lapse slowing to real time.

Time-lapse, done right: the camera and the geography stay fixed; the finished camp, the oak tree, the rocky outcrop and the river bend never change.

0-5s: the time-lapse slows: low golden sun raking across the camp, long shadows of the palisade stakes over the ditch; small cooking fires light up in rows between the tents, thin smoke rising; tiny sentries take their places on the rampart at the four gates; the golden eagle standard is planted in front of the central tent and catches the last sun.
5-10s: the sky deepens into blue hour, deep cobalt still glowing at the horizon; torches light up one by one along the whole rampart, a square of warm points mirrored in the river bend; the campfires glow in straight rows; everything goes still.

Light: golden hour turning into blue hour; never a pitch-black sky; every shape stays readable.
Crowds far away are hidden by distance and smoke: figures soft, torches bloom into round glows, nothing sharp far away.

Spoken audio, nobody on screen moves their lips:
- 5.5-9.0s, the same voice-over, the soldier's own inner voice: the same deep, low, calm young male voice, quiet and tired, English, slower, with a pause before the last words: "Tomorrow we tear it down. And march."

Audio: crackling fires, low voices, the river, one long distant horn, then quiet.

Final frame: blue hour, the square of torches along the rampart mirrored in the river, rows of campfires inside, the eagle standard at the centre, stable and clean.
```

## Chữ trên video (hậu kỳ chèn)

| Giây (tổng) | Kiểu | Chữ |
|---|---|---|
| 0–2,6 | Chữ mở | A Roman army builds / a fort every night |
| 0,8–4,0 | Phụ đề | Twenty miles marched. Now we build a fort. |
| 6,0–7,0 | Phụ đề | [Dig!] |
| 10,8–14,2 | Phụ đề | Ditch, wall, stakes. Then the tents. Every night. |
| 25,5–29,0 | Phụ đề | Tomorrow we tear it down. And march. |
| 26,5–30 | Chữ kết | Gone by morning. / Built again at dusk. |
| suốt video | Nhãn | AI-generated |

## Bài đăng X (0 hashtag, câu cuối là câu hỏi)

```
Spring 101 AD, Dacia. We marched 20 miles today.

Before anyone sleeps: dig a ditch, raise a wall, set the stakes, pitch the tents in straight lines.

Every single night on campaign.

Could you do this after a 20-mile march?

AI-generated
```

## Nguồn

- **A** · Dựng trại có hào, lũy, cọc mỗi tối khi đi chiến dịch (Polybius VI.27–32; Josephus, *Chiến tranh Do Thái* III.76–84).
- **A** · Thợ đo (mensores) cắm mốc bằng groma trước khi quân đến; trại vuông, 4 cổng, đường thẳng, lều chỉ huy ở giữa.
- **A** · Lều da 8 người; cọc pila muralia trên lũy (tìm thấy khi khảo cổ).
- **A** · Hành quân thường 20 dặm La Mã (Vegetius I.9).
- **B** · Thời gian dựng 2–3 giờ, cách phá trại sáng hôm sau: ước tính, thay đổi theo thời kỳ.
- **B** · Khẩu lệnh *Fodite!* (đào đi): nghĩa đúng, câu hô không được ghi lại.
- **C** · Người lính kể là hư cấu; lời tiếng Anh là giọng trong đầu (người La Mã nói tiếng Latin).
