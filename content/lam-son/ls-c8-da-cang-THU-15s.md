# THỬ — Lam Sơn tập 9 Đa Căng, bản 4 clip × 15 giây (test giọng)

**Đây là bản THỬ để kiểm tra giọng, KHÔNG thay bản 30s gốc** (`ls-c8-ve-nui-cu-danh-tran-moi.md` giữ nguyên).

**Giả thuyết đang test:** giọng baked của Muse gãy ở clip 30s (mất dấu, sai tên). Bản này về đúng công thức đang chạy tốt ở các chuỗi khác: **clip ngắn (15s), mỗi clip MỘT câu ngắn, một người nói**, và **tên riêng khó đẩy lên chữ mốc** (không cho model đọc).

**Luật của bản thử:**
- 4 clip × 15 giây = 60 giây (đúng tổng cũ). Mỗi tập lớn vốn có ~4 nhịp thoại → mỗi nhịp thành một clip.
- Mỗi clip **đúng một câu**, nói xong trước giây 9; từ giây 9–15 là hình chuyển cảnh, không ai nói.
- **Chữ mốc gánh tên riêng:** Lê Trăn, Nguyễn Chích, Đa Căng hiện bằng CHỮ trên hình, voice chỉ đọc chữ phổ thông + "Nghệ An" (tên dễ).
- Giữ cú máy, khung-giao nối 4 clip, luật thành to, Lê Lợi chỉ thấy lưng/bóng.

**Cần nghe khi test:** (1) còn đọc "không dấu" không? (2) có còn đọc sai tên không (giờ chỉ còn "Nghệ An")? (3) câu một người ở 15s có bị dồn/hụt hơi không?

## Khung-giao nối 4 clip

| Giao | Cuối clip (13–15s) | Đầu clip sau (0–1s) |
|---|---|---|
| 1→2 | Bóng hàng quân giơ giáo trước lò rèn khổng lồ, Lê Lợi vừa vào khung thành bóng đen. Giống `ls-c8t-khung-giao-1.png` | Mở đúng `ls-c8t-da-cang-15s-1-cuoi.png`, giữ yên 1s |
| 2→3 | Máy sát đất sau đoàn đuốc đi xa, cuối đường là thành Đa Căng khổng lồ lúc rạng đông. Giống `ls-c8t-khung-giao-2.png` | Mở đúng `ls-c8t-da-cang-15s-2-cuoi.png`, giữ yên 1s |
| 3→4 | Cổng thành vỡ tung, lửa bùng trên lầu cổng, giặc dạt ra. Giống `ls-c8t-khung-giao-3.png` | Mở đúng `ls-c8t-da-cang-15s-3-cuoi.png`, giữ yên 1s |

Cắt thẳng, không nối mờ, không chữ mốc ở đầu clip 2–3–4.

## Xem nhanh: lời (mỗi clip một câu)

| Clip | Giây | Cảnh | Người nói | Câu | Chữ mốc trên hình |
|---|---|---|---|---|---|
| 1 | 15s | Lò rèn đỏ lửa, Anh Tư mài giáo | Dẫn chuyện | Giặc giữ sứ giả, cuộc hòa tan vỡ. Lò rèn đỏ lửa suốt đêm. | `Lam Sơn · 1424` |
| 2 | 15s | Lê Lợi bóng đen trước lò rèn, rồi rước đuốc ra | Lê Lợi (quay lưng) | Mười năm giặc đi tìm ta. Lần này, ta đi tìm giặc. | `Theo kế Nguyễn Chích · vào Nghệ An` |
| 3 | 15s | Xông tới cổng, bắc cầu qua hào, phá cổng | Cai đội (hô) | Phá cổng! Bắc cầu qua hào! Đừng cho tên nào chạy thoát! | `Thành Đa Căng · thu 1424` |
| 4 | 15s | Cổng vỡ, giặc chạy, bình minh xuôi nam | Dẫn chuyện | Nghĩa quân hạ thành, giặc bỏ chạy, mở đường vào đất Nghệ An. | `Trận mở màn thắng lợi` |

**Hook:** `Về núi cũ / đánh trận mới`

## Ảnh thiết kế cần có
`ls-c8t-canh-lo-ren.png`, `ls-c8t-khung-giao-1.png`, `ls-c8t-khung-giao-2.png`, `ls-c8t-khung-giao-3.png`, cùng `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `minh_quan_sheet.png`. Sau mỗi clip: `python3 ../tools/khung_cuoi.py ls-c8t-da-cang-15s-N.mp4` để lấy khung cuối cho clip sau.

### `ls-c8t-canh-lo-ren.png`
```text
Vertical 9:16, grand cinematic historical war epic still in the look of film concept art, high aerial view at night over the Lam Sơn valley in Thanh Hóa, early 15th century: dozens of open-air forges glowing orange across the dark valley floor among thatched huts, sparks rising, smoke drifting under a deep blue sky, black mountains around; tiny figures beating iron. Painterly but realistic, fine film grain. No flags, no text, no watermark, no children.
```

### `ls-c8t-khung-giao-1.png` (cuối clip 1)
```text
Vertical 9:16, grand cinematic historical war epic still, night, a giant open-air forge fire; in front of it a long row of Lam Sơn fighters' black silhouettes raising spears, and at the centre the black silhouette of a commander in a cloak just stepping into frame with his back to us, face never visible. Orange fire, deep shadow, sparks and smoke. Fine film grain. No faces, no flags, no text, no watermark.
```

### `ls-c8t-khung-giao-2.png` (cuối clip 2)
```text
Vertical 9:16, grand cinematic historical war epic still, camera low near the ground on a dirt road at first dawn, directly behind a long column of Lam Sơn fighters walking away from us with torches held high, spears on shoulders, plain indigo flags; torch smoke drifting left. At the end of the road, rising over the plain, a huge Ming garrison citadel: a vast rectangle of high thick rammed-earth walls about five times a man's height, a tall bastion at each corner, a broad water-filled moat, a massive brick gatehouse with a dark tiled roof, a few red torches and plain dark-red flags on the parapet; the torch column looks small beneath it. Deep blue dawn, orange torchlight. Fine film grain. No faces, no writing on flags, no text, no watermark.
```

### `ls-c8t-khung-giao-3.png` (cuối clip 3)
```text
Vertical 9:16, grand cinematic historical war epic still, first dawn, a low wide angle from outside the moat up at the massive gatehouse of a Ming citadel: the heavy iron-studded wooden gates split and burst inward, splinters and sparks flying, fire racing up the tiled gatehouse roof; Lam Sơn fighters with indigo flags massed on bamboo bridges over the moat below, Ming defenders in dark red falling back on the high walls above. Blue dawn and orange fire. Fine film grain. No blood, no faces close, no writing on flags, no text, no watermark.
```

## Clip 1 · Lò rèn đỏ lửa (15 giây)

File Muse: `ls-c8t-da-cang-15s-1.mp4` · Ảnh khung đầu: `ls-c8t-canh-lo-ren.png` · Đính kèm: `anh_tu_ref.png`, `lam_son_quan_sheet.png`, `ls-c8t-khung-giao-1.png` · **Chữ hậu kỳ:** mốc "Lam Sơn · 1424"

```
Vertical 9:16 video, 15 seconds, the Lam Sơn valley in Thanh Hóa at night, 1424. The video starts exactly on image_1. Two segments joined by one hard cut at 9s.

Anh Tư is the same man as image_2: lean Vietnamese man around 30, deeply tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, blackened teeth, dark-brown cotton tunic, barefoot; he carries a small red whetstone. The fighters are dressed like image_3. The leader is seen ONLY as a black silhouette against fire, his face never shown: topknot under a dark headband, lamellar armour over an indigo tunic, a cloak; no gold, no dragons.

0-9s: starting on image_1, the flycam glides low over the valley of glowing forges, sparks streaming past the lens, then settles close on Anh Tư at a forge running the red whetstone along a new spearhead, sparks on his face.
9-15s: hard cut, a giant forge fire with a long row of fighters' black silhouettes raising spears; the silhouette of the commander in a cloak steps into frame with his back to us; locked, framed like image_4; hold to the last frame, no fade.

Audio, in Vietnamese: the narrator, off screen, from 0.8s to 8.4s, exactly: "Giặc giữ sứ giả, cuộc hòa tan vỡ. Lò rèn đỏ lửa suốt đêm." A calm, deep, slow male baritone, Northern Vietnamese accent, documentary tone. Nobody else speaks. Under it: roaring forges, bellows, hissing quenched iron, the whetstone scraping, hammers on anvils, low war drums and a wordless choir rising.

LAM SƠN ARMY (as in its sheet): Vietnamese peasants with NO uniform, topknots and cloth headbands, blackened teeth, short brown or indigo jackets or bare chests, bare feet, bamboo and iron spears, NO metal helmets.
EPIC WAR LOCK: grand cinematic historical war epic, painterly-realistic film concept-art, god rays through smoke and sparks, low heroic angles, fine film grain; Vietnam 15th century. Plain cloth flags, no writing. No video-game look, no blood, no text, no watermark. GRADE: black night and forge orange.
```

## Clip 2 · Lê Lợi tuyên chiến (15 giây)

File Muse: `ls-c8t-da-cang-15s-2.mp4` · Ảnh khung đầu: `ls-c8t-da-cang-15s-1-cuoi.png` · Đính kèm: `lam_son_quan_sheet.png`, `ls-c8t-khung-giao-2.png` · **Chữ hậu kỳ:** mốc "Theo kế Nguyễn Chích · vào Nghệ An" đặt từ giây 2

```
Vertical 9:16 video, 15 seconds, the Lam Sơn valley at night turning to first dawn, 1424. The video starts exactly on image_1 and continues the same moment: a giant forge fire, fighters' silhouettes raising spears, the commander's back in the foreground. Two segments joined by one hard cut at 9s.

The leader is Lê Lợi, seen ONLY from behind or as a black silhouette against the fire, his face never shown: topknot under a dark headband, lamellar armour over an indigo tunic, a cloak, a long single-edged sword. The fighters are dressed like image_2.

0-9s: a slow quarter-orbit around the leader's back, never reaching his face, the forge blazing in front of him, fighters' spears silhouetted; he speaks with his back to us.
9-15s: hard cut, the fighters take torches and form a column and move out of the valley; the camera drops low on the road behind them; at the end of the road the huge Ming citadel rises in the blue dawn; locked, framed like image_3; hold to the last frame, no fade.

Audio, in Vietnamese: Lê Lợi, low and certain, with his back to us, from 1.0s to 8.6s, exactly: "Mười năm giặc đi tìm ta. Lần này, ta đi tìm giặc." A deep, commanding male voice around 39, Northern accent. Nobody else speaks. Under it: roaring fire, spear shafts knocking, marching feet, low war drums and a wordless choir.

EPIC WAR LOCK: grand cinematic historical war epic, painterly-realistic film concept-art, god rays through smoke, low heroic angles, fine film grain; Vietnam 15th century. Plain cloth flags, no writing. Leader only ever shown from behind or as a silhouette. No video-game look, no blood, no text, no watermark. GRADE: forge orange into deep blue dawn.
```

## Clip 3 · Phá cổng Đa Căng (15 giây)

File Muse: `ls-c8t-da-cang-15s-3.mp4` · Ảnh khung đầu: `ls-c8t-da-cang-15s-2-cuoi.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png`, `ls-c8t-khung-giao-3.png` · **Chữ hậu kỳ:** mốc "Thành Đa Căng · thu 1424" đặt từ giây 10

```
Vertical 9:16 video, 15 seconds, the Ming citadel of Đa Căng in Thanh Hóa at first dawn, autumn 1424. The video starts exactly on image_1 and continues the same moment: low behind the torch column, the huge walled citadel ahead. Two segments joined by one hard cut at 9s.

Lam Sơn fighters dressed like image_2 with plain indigo flags; their squad leader a stocky man around 45, short greying beard, dark indigo headband. Ming soldiers dressed like image_3: red quilted coats, red felt hats or spiked iron helmets, topknots under black net caps, never a queue, dark-red flags. The citadel is huge: rammed-earth walls about five times a man's height, a bastion at each corner, a broad moat, a massive gatehouse; defenders high on the walls, attackers tiny below.
SIEGE RULE - VERY IMPORTANT: the Lam Sơn army stays OUTSIDE below the towering walls; only Ming defenders are on the walls; no Lam Sơn is on or inside the walls until the gate bursts.

0-1s: hold image_1 almost still, torch smoke drifting left; at 1s the squad leader shouts and the column breaks into a run toward the gate.
1-9s: camera low racing with the charging column, Anh Tư among them, the dark citadel filling the sky; fighters throw bamboo bridges over the moat and heave a long log ram at the gate, massed below the wall while defenders shoot down.
9-15s: hard cut, slow motion: the ram slams home and the great gates split and burst inward, splinters and sparks, fire racing up the gatehouse roof; locked, framed like image_4; hold the last frame.

Audio, in Vietnamese: the squad leader, a rough roaring shout with his back to us, from 1.2s to 7.6s, exactly: "Phá cổng! Bắc cầu qua hào! Đừng cho tên nào chạy thoát!" A rough, deep male voice around 45, gruff Northern (Hà Nội) accent. Nobody else speaks. Under it: running feet, a roar, the ram's thuds, bolts hissing, fire, huge war drums and bronze gongs.

LAM SƠN ARMY: peasants, cloth headbands, no metal helmets, bamboo and iron spears, round rattan shields.
EPIC WAR LOCK: grand cinematic historical war epic, painterly-realistic film concept-art, god rays through smoke, low heroic angles, speed ramps, fine film grain; Vietnam 15th century. Plain cloth flags, no writing. No video-game look, no blood, no gore, no close-up death, no gunpowder, no text, no watermark. GRADE: blue dawn and torch orange.
COSTUME AVOID: Qing queues, samurai, Korean, Mongol, Tang or Song armour, helmets or uniforms on the Vietnamese side, gold dragons, writing on flags.
```

## Clip 4 · Hạ thành, xuôi nam (15 giây)

File Muse: `ls-c8t-da-cang-15s-4.mp4` · Ảnh khung đầu: `ls-c8t-da-cang-15s-3-cuoi.png` · Đính kèm: `lam_son_quan_sheet.png`, `minh_quan_sheet.png` · **Chữ hậu kỳ:** mốc "Trận mở màn thắng lợi" đặt từ giây 10

```
Vertical 9:16 video, 15 seconds, the Ming citadel of Đa Căng at sunrise, autumn 1424. The video starts exactly on image_1 and continues the same moment: the burst gate, fire on the gatehouse. Two segments joined by one hard cut at 9s.

Lam Sơn fighters dressed like image_2 with plain indigo flags; Ming soldiers dressed like image_3 in dark red, falling back and fleeing, treated with dignity, never mocked.

0-9s: Lam Sơn fighters pour IN through the shattered gate only; the Ming garrison breaks and flees out the far side, dark-red flags dropping; smoke rising from the gatehouse; no blood.
9-15s: hard cut, sunrise: a long column with indigo flags marches south along a river road out of the valley, smoke rising far behind from the empty citadel; the camera trails low behind them, then lifts gently toward the mountains; hold the last second.

Audio, in Vietnamese: the narrator, off screen, proud, from 1.0s to 8.8s, exactly: "Nghĩa quân hạ thành, giặc bỏ chạy, mở đường vào đất Nghệ An." A calm, deep, slow male baritone, Northern Vietnamese accent, documentary tone. Nobody else speaks. Under it: a far roar, dropping weapons, then marching feet, wind and morning birds, a long đàn bầu note over a low choir.

EPIC WAR LOCK: grand cinematic historical war epic, painterly-realistic film concept-art, god rays through smoke, low heroic angles, fine film grain; Vietnam 15th century. Plain cloth flags, no writing. No video-game look, no blood, no gore, no close-up death, no text, no watermark. GRADE: blue dawn and fire orange into gold sunrise.
COSTUME AVOID: Qing queues, samurai, Korean, Mongol, Tang or Song armour, helmets or uniforms on the Vietnamese side, gold dragons, writing on flags.
```

## Dựng (4 clip)
1. Lần lượt: `python3 ../tools/khung_cuoi.py ls-c8t-da-cang-15s-1.mp4` (và -2, -3) để lấy khung cuối cho clip kế.
2. Ghép 4 clip theo thứ tự (chữ mốc đặt theo bảng trên). `tiktok.py` ghép được nhiều clip; dùng `ls-c8t-da-cang-15s.plan.txt`.
3. Đăng kèm nhãn nội dung AI.
