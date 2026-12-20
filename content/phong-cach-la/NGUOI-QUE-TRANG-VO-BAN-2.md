# Người que sống trong trang vở · bản 2

Bản 2 (20/12/2026) làm lại từ bản dựng lại theo video của DreW. Prompt gốc không công khai, nên đây vẫn là bản dựng lại, không phải prompt gốc.

## Bản 2 sửa gì so với bản 1

| Chỗ | Bản 1 | Bản 2 | Vì sao |
|---|---|---|---|
| Độ dài | 25 giây, lệch với công cụ | **30 giây cho Muse** (một clip), kèm bản 10 giây để thử | Muse của kênh làm thẳng clip 30 giây |
| Chữ trên trang | Bắt video tự vẽ chữ, công thức | **Chữ chỉ nằm trong ảnh khung đầu**; video bị cấm vẽ lại hay sửa chữ | Mô hình video hay làm méo chữ, nhất là chữ có dấu |
| Giấy | "Graph paper" kiểu Mỹ, ô vuông xanh | **Vở ô ly Việt Nam**: ô to chia bốn dòng nhỏ, kẻ tím nhạt, lề đỏ | Trông đúng là vở học trò Việt, khác hẳn video gốc |
| Phép chia | Ngoặc chia kiểu Mỹ | **Cách đặt tính chia kiểu Việt**: gạch đứng, gạch ngang, thương ở dưới | Đúng cách học sinh Việt Nam viết |
| Số người que | 25, cùng làm mọi việc | **12, chia 4 tổ 3 người**, mỗi nhịp chỉ một tổ hành động, các tổ khác đứng yên | Đông quá thì người que dính nhau, mất tay chân |
| Nhịp | 6 trò dồn trong 25 giây | 4 trò, mỗi trò một mốc thời gian, có nhịp nghỉ | Mỗi đoạn một hành động chính thì mô hình làm đúng hơn |
| Chuyển động | "Flipbook" chung chung | **Vẽ theo nhịp đôi (12 hình/giây) và nét rung nhẹ** (line boil) | Đây chính là thứ làm hình trông như vẽ tay |
| Bút chì | Có đầu bút chì bay vào khung | **Nét mới tự vẽ ra**, không có bút, không có tay | Đầu bút hay kéo theo bàn tay người |
| Đếm ngón tay | Người que dẫn đầu đếm ngón tay | Bỏ, thay bằng gõ gậy vào từng chữ số | Luật kênh: không đếm ngón tay |
| Anh Tư | "Sứt răng cửa", ghi chữ "Như Nguyệt" | Đúng nhận diện kênh: khăn nâu, búi tóc, sẹo mày trái, áo nâu, chân đất; trên trang chỉ có số "1077" | Giữ nhân vật thống nhất; số dễ vẽ đúng hơn chữ có dấu |
| Vòng lặp | "Khung cuối giống khung đầu" | Gắn ảnh khung đầu làm `image_1`, ép 2 giây cuối về đúng ảnh đó, có cách sửa khi lệch | Có cách làm cụ thể để nối vòng |
| Prompt code | Chung chung | Khung 1080×1920, dòng thời gian cố định 30 giây, nét rung có hạt giống, nút xuất WebM, kiểm thử bằng ảnh chụp từng giây | Chạy được, quay ra video được, kiểm được |

**Ghi chú về caption "Neon + Helium swarm in Antigravity":** bản 1 đoán đây là tên quy trình agent. Em chưa kiểm chứng được, nên bản 2 không dựa vào điều đó. Phần prompt code chỉ dùng cách chia việc cho nhiều agent, công cụ nào cũng làm được.

---

## DNA hình ảnh (giữ trong mọi prompt)

- **Trang vở ô ly Việt Nam**, nhìn thẳng từ trên xuống: giấy trắng ngà, ô to kẻ tím nhạt, mỗi ô chia bốn dòng nhỏ mờ hơn, một đường lề đỏ mờ bên trái. Trang không cong, không lật, không đổi bố cục.
- **Chỉ có nét bút chì đen**, thêm một màu nhấn duy nhất (đỏ hoặc vàng tùy bản).
- **Người que**: đầu tròn, thân một nét, tay chân một nét; vẽ theo nhịp đôi, nét rung nhẹ mỗi hai hình; co giãn kiểu hoạt hình.
- **Chữ và hình vẽ là địa hình**: gạch đứng của phép chia là cột để trèo, đường cong là cầu trượt, mái nhà là dốc, chữ số là vật nặng phải khiêng.
- **Một tổ một việc**: mỗi lúc chỉ một nhóm làm trò chính, các nhóm khác đứng yên tại chỗ của mình.
- **Máy quay khóa cứng.**
- **Hài đến từ vật lý nhỏ**: trượt, ngã ngồi, khiêng nặng, kéo dây, xếp chồng.
- **Không thoại, không nhạc**: tiếng bút chì sột soạt, giấy sột soạt, tiếng "bụp" nhỏ, bước chân tí hon.
- **Kết thúc về đúng khung đầu** để lặp vòng.

---

## 1. Ảnh khung đầu (làm trước, duyệt chữ ở bước này)

Tạo bằng mô hình ảnh (Nano Banana, GPT Image…). Chữ sai thì tạo lại ảnh; đừng trông vào video để sửa chữ.

**Bản chữ Việt:**
```text
Vertical 9:16 flat top-down scan of one page of a Vietnamese school notebook (vở ô ly): warm off-white paper with fine grain; large squares ruled in pale violet ink, each large square divided by three fainter horizontal lines into four small rows; one faint red vertical margin line on the left. No spiral, no desk, no hands, no shadows.
Hand-drawn in soft black pencil only, clean and minimal, generous white space:
- Top centre, neat handwritten title "Phép chia".
- Centre-left, a big long division written the Vietnamese way: "864" on the left, a tall vertical line, "24" to the right of it on top, a horizontal line under "24", and the answer "36" under that line. The vertical and horizontal lines are bold and long enough to climb and walk on.
- Centre-right, small x and y axes with one smooth upward U-shaped curve and the label "y = x²".
- Bottom, a simple doodle house: triangle roof, square door, two windows, a round sun, two clouds, one small tree, a winding path.
Twelve tiny stick figures stand still in their home spots, in four groups of three: three on top of "864", three at the foot of the curve, three by the house, three on the clouds. One slightly bigger leader stick figure stands on the title holding a tiny stick, with a tiny red scarf. Round heads, one-line bodies and limbs, clear separate silhouettes, none touching.
Only black pencil, pale violet grid, faint red margin, and the red scarf and the house door in red pencil. Every number and letter crisp and correctly spelled. No other text, no watermark, no 3D, no vector gloss, no realistic people.
```

**Bản chữ Anh (nếu chữ Việt có dấu bị lỗi):** thay `"Phép chia"` bằng `"Division"`, giữ nguyên phần còn lại.

---

## 2. Prompt video 30 giây (Muse, gắn ảnh khung đầu làm `image_1`)

Khoảng 2.800 ký tự, dưới xa giới hạn 5.000 kể cả phần mở đầu useapi tự thêm.

```text
Vertical 9:16 video, 30 seconds, hand-drawn stick-figure animation living on one page of a Vietnamese ô ly notebook. The video starts exactly on image_1 and ends exactly on image_1.

LOOK: top-down, flat page; warm off-white paper, pale violet ô ly grid, faint red margin, soft black pencil lines only, plus the leader's red scarf and the red house door. Animate on twos (12 drawings per second) with a gentle line boil, like a pencil flipbook: squash and stretch, anticipation, small overshoot.

PAGE RULE - VERY IMPORTANT: the camera never moves and the page never warps, scrolls or changes. All numbers, letters, the division lines, the curve, the axes and the house stay exactly as in image_1 at all times; nothing is redrawn, rewritten, added or erased, except the one new pencil line at 22-26s.

CAST: twelve tiny stick figures in four groups of three (on "864", at the curve, by the house, on the clouds) and one leader with a tiny red scarf and a small stick. Round heads, one-line bodies, two arms, two legs each, always separate, never merging. Only one group acts at a time; the others stand still in their home spots.

0-3s: the page is still for one second; then the leader taps the title with his stick, and all twelve figures blink and stretch.
3-10s: the "864" group: two figures climb the tall vertical line of the division like a pole; the third walks along the horizontal line under "24" like a balance beam, wobbles, and sits down hard on the "3" of "36". The leader taps each digit of "36" with his stick, and a small pencil check mark pops beside it.
10-17s: the curve group: they climb the y axis, slide down the U-shaped curve like a playground slide one after another, and the last one shoots up the other side and lands softly in the left cloud, which squashes like a pillow.
17-22s: the house group: two pull a pencil-line rope to straighten the crooked roof, one sweeps the path with a tiny broom; the roof clicks into place.
22-26s: a new curved pencil arrow draws itself from the top edge down to the house (no pencil, no hand visible); all twelve figures run, jump on it and ride it like a roller coaster, then the arrow fades away completely, leaving the page clean.
26-30s: every figure runs back to its home spot, waves once, and freezes; the leader returns to the title; from 28s the frame is exactly image_1, held still to the end.

SOUND only: pencil scratches, soft paper rustle, tiny footsteps, small cartoon pops, a short slide whistle on the curve, a creak of the roof. No dialogue, no voice, no music.

AVOID: realistic people, hands, fingers counting, a pencil object, 3D, CGI, glossy vector art, neon, dark background, colour other than red accents, changing or melting text, extra numbers, camera movement, extra limbs, merged figures, flickering grid.
```

---

## 3. Prompt video 10 giây (thử nhanh một trò)

Dùng để thử trước khi chạy bản 30 giây. Cũng gắn ảnh khung đầu làm `image_1`.

```text
Vertical 9:16 video, 10 seconds, hand-drawn stick-figure animation on one page of a Vietnamese ô ly notebook. Starts exactly on image_1 and ends exactly on image_1. Locked top-down camera; the page, numbers, letters and drawings never move, change or get redrawn. Soft black pencil lines only, red scarf accent; animate on twos with a gentle line boil, flipbook squash and stretch.
0-1s: still. 1-6s: only the three figures at the curve move: they climb the y axis and slide down the U-shaped curve one after another; the last one bounces up the far side and lands softly in a cloud that squashes like a pillow. Everyone else stays still. 6-8s: the leader with the red scarf taps the title with his stick and a small check mark pops beside it. 8-10s: the three figures walk back to their spots; from 9s the frame is exactly image_1.
Sound only: pencil scratches, tiny footsteps, a short slide whistle, one soft pop. No dialogue, no music, no hands, no pencil object, no 3D, no changing text, no camera movement.
```

---

## 4. Biến thể Anh Tư 1077 (teaser cho chuỗi Như Nguyệt)

Giữ đúng nhận diện Anh Tư của kênh, ở dạng người que. Dùng làm teaser hoặc tập nhỏ vui, không thay phong cách POV chính.

**Ảnh khung đầu:**
```text
Vertical 9:16 flat top-down scan of a Vietnamese ô ly notebook page: warm off-white paper, pale violet grid with four small rows per square, faint red margin. Soft black pencil drawing with small brown-pencil touches only. Across the middle, a wide winding river drawn with a few flowing lines; on the lower bank, a long fence of sharpened bamboo stakes, a small bamboo watchtower with a ladder, rice sacks, a tiny ferry boat tied to a post; on the upper bank, distant hills drawn in three strokes. Top centre, only the large handwritten number "1077", nothing else written.
Twelve tiny stick-figure soldiers stand at their spots along the lower bank. One of them is Anh Tư: round head, small topknot, a brown-pencil headband, a short scar line across his left eyebrow, a brown-pencil tunic, bare feet. All round heads, one-line bodies, separate silhouettes. No other text, no weapons raised, no watermark.
```

**Prompt video 30 giây:**
```text
Vertical 9:16 video, 30 seconds, hand-drawn stick-figure animation on a Vietnamese ô ly notebook page about the river line of 1077. Starts exactly on image_1 and ends exactly on image_1. Locked top-down camera; the page, the river, the fence, the tower and the number "1077" never move, change or get redrawn. Soft black pencil with small brown-pencil touches; animate on twos with a gentle line boil, flipbook squash and stretch.
Anh Tư is the stick figure with the brown headband, small topknot, scar line over his left eyebrow, brown tunic and bare feet; he never changes design. Eleven other soldier stick figures, always separate, one task group at a time.
0-3s: still; then the soldiers stretch and pick up their work.
3-10s: three soldiers carry bamboo stakes and push them into the gaps of the fence, tapping each with a mallet; a tiny pop and dust puff each time.
10-17s: Anh Tư tries to lift a rice sack bigger than himself, wobbles, sits down hard on it, looks at it, then waves two friends over; the three lift it together and carry it to the tower.
17-23s: three soldiers pull a rope hand over hand and the little ferry crosses the river; one climbs the watchtower ladder and shades his eyes to look across the water.
23-27s: when the lookout turns away, Anh Tư and two friends slide down the curve of the river bank like a slide and splash softly in the drawn water; Anh Tư shakes the water off like a dog.
27-30s: everyone runs back to their spots and freezes; from 28s the frame is exactly image_1.
Sound only: pencil scratches, soft river-flow pencil strokes, mallet taps, rope creaks, tiny footsteps, small pops and one soft splash. No dialogue, no music.
AVOID: battle, raised weapons, blood, children, modern objects, Chinese-style costumes or buildings, realistic people, hands, finger counting, a pencil object, 3D, changing text, extra writing, camera movement, merged figures.
```

---

## 5. Các biến thể khác (rút gọn, cùng khung)

Mỗi biến thể cần ảnh khung đầu riêng, tạo theo mẫu ở mục 1 (đổi nội dung trang). Prompt video dùng đúng khung mục 2: giữ các khối LOOK, PAGE RULE, CAST, SOUND, AVOID, chỉ thay các nhịp thời gian.

**Phân số thành cây cầu** (trang ghi "Phân số", phép tính `3/4 + 1/4 = 1`):
```text
3-10s: the bar of "3/4" becomes a narrow bridge over a drawn stream; three figures carry three pizza-slice doodles across it.
10-17s: one figure carries the last slice across the bar of "1/4".
17-24s: the four slices are pushed together above the "=" until they click into one whole circle; the leader taps the "1" and a check mark pops.
24-30s: the figures slide down the slash of "1/4", run home, and the page returns exactly to image_1.
```

**Chìa khóa vàng: máy giặt bổ đôi** (trang ghi "Máy giặt", nhãn chữ số thay chữ: 1 lồng giặt, 2 mô tơ, 3 dây curoa, 4 bơm, chú thích ở lề):
```text
3-10s: three engineers climb the pipes like ladders to the golden key hanging above the machine.
10-17s: they carry the key together down to the round door and turn it; the drum starts to spin smoothly.
17-24s: three ride the drum like a Ferris wheel while three pull the belt hand over hand; small soap-bubble circles float up and each figure surfs one bubble down.
24-30s: the key returns to its hook, everyone goes home, and the page returns exactly to image_1.
Accent colour: golden yellow on the key only (replace red).
```

**Cho bé: đếm số và hình khối** (trang ghi các số `1 2 3 4 5` như bậc đá qua ao, thêm hình tròn, vuông, tam giác, ngôi sao; nhịp chậm, 8 người que):
```text
3-12s: the figures hop from number to number in order, slowly; each number bounces softly and a check mark pops above it.
12-20s: two roll the circle like a wheel, two slide down the triangle, two bounce on the square like a trampoline, two swing from the star.
20-26s: the leader taps the "5" with his stick and everyone claps.
26-30s: everyone waves, walks home, and the page returns exactly to image_1.
Slow, gentle, safe movement; soft red, yellow and blue pencil accents allowed in this version only.
```

---

## 6. Prompt Antigravity (dựng animation bằng code)

Dùng khi muốn hình chuẩn tuyệt đối (chữ không méo, vòng lặp khít 100%) và xuất ra video.

```text
Build one self-contained HTML file, "notebook-swarm.html", that plays a 30-second looping animation of tiny hand-drawn stick figures living on a Vietnamese ô ly notebook page, and can export it as a video.

Canvas and time
- One <canvas> at 1080x1920 (9:16), scaled to fit the window without distortion.
- A fixed 30.000 s timeline driven by a frame counter at 30 fps. Every visual is a pure function of time t, so any frame can be rendered on demand and t=0 equals t=30 exactly.
- Draw characters "on twos" (update poses every 2nd frame) for a flipbook feel.

Look
- Paper: warm off-white (#FBF8F1) with subtle procedural grain; large squares of 96 px in pale violet (#B9A6D9, 60% opacity), each split by three fainter horizontal lines; one faint red margin line at x=120.
- All drawing in soft black pencil (#2B2B2B), 3-4 px strokes with slight pressure variation; a "line boil": each stroke re-jitters by up to 1.5 px every 3 frames, using a seeded random generator so the result is identical on every run.
- One accent colour: red (#C8442F) for the leader's scarf and the house door.
- Text drawn as pencil strokes or with a system handwriting-like font fallback; it never moves.

Page content (fixed)
- Title "Phép chia" at top centre.
- Vietnamese long division: "864" left of a tall vertical line, "24" to its right on top, a horizontal line under "24", "36" below it.
- Small axes with a U-shaped curve and the label "y = x²" on the centre-right.
- Doodle house with triangle roof, door, two windows, sun, two clouds, tree and winding path at the bottom.

Characters
- A stick-figure rig: round head, one-line body, two two-segment arms and legs with simple IK for feet on surfaces; squash and stretch on landings.
- Twelve figures in four groups of three plus one leader with a red scarf and a small stick. Figures never overlap each other's silhouettes; limbs never detach.

Timeline (same as the video prompt)
0-3 s wake up; 3-10 s division group climbs the vertical line, walks the horizontal line, sits on "3", leader taps "36", check mark pops; 10-17 s curve group slides, last one lands in a cloud that squashes; 17-22 s house group straightens the roof and sweeps the path; 22-26 s a new arrow line draws itself and everyone rides it, then it fades; 26-30 s everyone returns home and freezes; from 28 s the frame equals frame 0.

Sound (optional, muted by default)
- WebAudio-synthesised pencil scratches, pops, a slide whistle and footsteps; no music, no voice.

Controls (outside the artwork)
- Play/pause, restart, a time scrubber, a mute toggle, and an "Export WebM" button that records exactly 30 s with canvas.captureStream(30) and MediaRecorder, then offers the file for download.

Process
1. Write a short plan, then split work into modules with clear interfaces: paper, text, rig, behaviours per group, timeline/loop, audio, export, UI.
2. Use parallel sub-agents if available, one module each; then integrate into one file with no external libraries, images or fonts.
3. Verify in a headless browser: render frames at t = 0, 1, 2, … 30 s and save screenshots; check that frame 0 and frame 30 match pixel for pixel, text never changes, the grid never warps, no figure leaves the page, no limbs detach, and frames render within 16 ms at 1080x1920.
4. Fix every problem found, re-run the checks, and report the file path, what was tested and any remaining issue.
```

---

## 7. Cách chạy để ít lỗi nhất

1. **Ảnh khung đầu trước**: duyệt kỹ từng chữ, từng số. Chữ có dấu lỗi thì dùng bản chữ Anh hoặc chỉ dùng số.
2. **Thử bản 10 giây** với ảnh khung đầu; ổn thì mới chạy bản 30 giây.
3. **Nối vòng**: nếu 2 giây cuối lệch khung đầu, cắt clip ở lúc gần khớp nhất rồi chèn nối mờ 0,3 giây sang ảnh khung đầu. Muốn khít tuyệt đối thì dùng bản code (mục 6).
4. **Người que dính nhau**: giảm còn 8 người (4 tổ × 2) và ghi rõ "only one group acts at a time".
5. **Chữ bị méo**: bớt chữ trên trang, tăng cỡ chữ, giữ khối PAGE RULE.
6. **Hiện bàn tay hay bút chì**: giữ câu "draws itself (no pencil, no hand visible)" và đưa "hands, a pencil object" vào AVOID.
7. **Màu lan ra**: chỉ một màu nhấn; ghi "colour other than red accents" trong AVOID.

## Kiểm tra sau khi tạo

- Giấy là vở ô ly kẻ tím, không phải giấy ô vuông xanh.
- Không chữ nào đổi hình, không thêm chữ.
- Mỗi lúc chỉ một tổ hành động; người que đủ tay chân, không dính nhau.
- Không có tay người, không có đầu bút chì, không đếm ngón tay.
- Giây cuối khớp ảnh khung đầu.
- Bản Anh Tư: khăn nâu, búi tóc, sẹo mày trái, chân đất; không vũ khí giơ lên; không trẻ em.
