# Ngữ pháp máy quay cho Muse

Cập nhật 07/12/2026 · rút từ melies.co/cinematic-techniques · áp dụng từ Như Nguyệt tập 7 (c7–c10, n7–n10) và mọi seri sau.

## Tóm tắt

Viết tên kỹ thuật thôi thì Muse hay làm sai. Mỗi kỹ thuật phải kèm **cách làm đúng** và **lỗi cấm**. `tools/may_quay.py` tự nhận diện theo từ khóa trong mô tả máy và chèn câu luật, không phải sửa từng clip. Bật: tập chính trong `MAY_QUAY` ở `_tap_chinh.py`; tập nhỏ/ngoại truyện đặt `ep["may_quay"] = True`.

| Kỹ thuật | Viết thế nào cho đúng | Cấm |
|---|---|---|
| **Cẩu máy lộ toàn cảnh** (crane, camera rises) | Nâng thật + lùi nhẹ, liên tục ~6 giây, **giữ một vật tiền cảnh làm mốc** (cọc tre, mép lũy, vai) để thấy thị sai; nhân vật giữ nguyên, chỉ nhỏ dần | Ngẩng máy, zoom ra, cắt sang toàn cảnh |
| **Lùi máy** (pull-back) | Máy đi lùi thật, có thị sai tiền cảnh, lộ dần thứ ngoài khung | Zoom ra, cắt |
| **Bay cao** (aerial) | Bay cao, chậm, chân trời đứng yên, đất đọc như bản đồ, người là chấm nhỏ. Dùng thay sa bàn để phân phe | Zoom giật, lao xuống cảnh |
| **Đi và nói** (walk-and-talk) | Steadicam trôi lùi trước mặt, người quay bước thật: êm, không rung bước, không trôi lơ lửng. **Tiền cảnh, giữa, hậu cảnh mỗi lớp một việc nhỏ đang xảy ra** | "smooth handheld" (Muse ra rung giả), người đứng làm cảnh |
| **Chuyển nét** (rack focus) | Máy đứng, không zoom, nét chuyển ~2 giây từ vật tiền cảnh sang mặt | Biến hình, cả hai lớp cùng nét |
| **Góc thấp** (tướng quay lưng trên đồi) | Máy hơi thấp hơn tầm mắt, ngửa lên, có trời | Góc sát đất chỉ thấy chân |
| **Đêm có đuốc** (cảnh trận đêm) | **Blue hour**: trời xanh cô-ban còn sáng ở chân trời, đuốc ấm đã cháy, hình nào cũng đọc được | Trời đen kịt, mặt trời |
| **Bình minh, hoàng hôn** | Golden hour: nắng thấp, chiếu ngang, bóng dài, lóe ngang | Nắng đỉnh đầu, chỉnh cam giữa trưa |
| **Tia sáng** | Mỗi tia có nguồn thật (cửa, khe, đuốc, mặt trời) và có khói; người cắt ngang tia | Vệt sáng lơ lửng |
| **Sương** | Nhẹ, 2–3 lớp nhạt dần, nhân vật luôn rõ | Tường trắng che mất người |
| **Khói** | Có nguồn thấy được, chiếu ngang/ngược, mặt sạch | Khói không nguồn làm đục mặt |
| **Đám đông xa (cảnh trận)** | Giấu bằng khói, sương, khoảng cách: người hiện muộn thành bóng mờ, đuốc nở thành quầng | Đám đông sắc nét ở xa |

- Cảnh một máy quay liền chỉ hay khi các lớp có việc; hành lang đi không mà không có gì xảy ra thì thà cắt ngắn.
- Trang nguồn dạy ngôn ngữ phim chung, chưa thử riêng với Muse: thử 2–3 clip, clip nào Muse làm tệ hơn thì ghi lại ở đây để bỏ luật đó.

## Câu prompt dán vào Muse (tiếng Anh)

Dùng khi viết prompt tay, hoặc để Biên kịch chép. Bộ sinh prompt (`tools/may_quay.py`) tự chèn các câu này khi mô tả máy có từ khóa tương ứng.

### 1. Cẩu máy lộ toàn cảnh
Từ khóa kích hoạt: `crane, camera rises, pull-back and rise`

```
Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note.
```

### 2. Lùi máy
Từ khóa kích hoạt: `pull-back`

```
Pull-back, done right: the camera physically travels backward with foreground parallax, revealing things that were outside the frame; not a zoom-out, no cut.
```

### 3. Bay cao
Từ khóa kích hoạt: `aerial, drone, bird's-eye`

```
Aerial, done right: the camera stays high and flies slowly and level, horizon stable, the land reads like a map, people are only small specks, scale first; no snap zoom, never dive down into the scene.
```

### 4. Đi và nói
Từ khóa kích hoạt: `walk-and-talk, steadicam`

```
Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there.
```

### 5. Chuyển nét
Từ khóa kích hoạt: `rack focus`

```
Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from the named foreground object onto the face, one plane going soft as the other comes sharp; nothing morphs.
```

### 6. Góc thấp
Từ khóa kích hoạt: `low angle, from below`

```
Low angle, done right: camera only slightly below eye height, tilted up, sky in frame, the figure monumental; never a worm's-eye view of boots or nostrils.
```

### 7. Đêm có đuốc (cảnh trận đêm)
Từ khóa kích hoạt: `tự bật khi cảnh đêm + cảnh trận`

```
Night light: blue hour, deep cobalt sky still glowing near the horizon, warm torches and fires already lit against it, so every shape stays readable; no sun disk, never a pitch-black sky.
```

### 8. Bình minh, hoàng hôn
Từ khóa kích hoạt: `golden, sunrise, sunset, dawn`

```
Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon.
```

### 9. Tia sáng
Từ khóa kích hoạt: `shaft, god ray, beam`

```
Light beams only where there is a real source and real haze: every shaft comes from a door, a gap, a torch or the sun, and bodies interrupt it; no floating glowing stripes.
```

### 10. Sương
Từ khóa kích hoạt: `mist, misty`

```
Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him.
```

### 11. Khói
Từ khóa kích hoạt: `smoke, burn, fire`

```
Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it.
```

### 12. Đám đông xa
Từ khóa kích hoạt: `tự bật cho mọi cảnh trận`

```
Crowds far away are hidden by smoke, mist and distance: figures appear late out of the haze as soft silhouettes, torches bloom into round glows, nothing sharp far away.
```

## Mẹo viết mô tả máy cho một clip 10 giây

- Mỗi clip **một** chuyển động máy chính. Ghi thời lượng ("6-second crane"), điểm đầu và điểm cuối.
- Cảnh lộ toàn cảnh: ghi rõ **vật mốc tiền cảnh** và **thứ được lộ ra** (ví dụ: "cọc tre ở tiền cảnh, lộ hai dải đuốc dọc lũy").
- Cảnh đi và nói: ghi việc của **3 lớp** (tiền cảnh, giữa, hậu cảnh), không để người chỉ đứng làm cảnh.
- Ánh sáng: chọn **một** (blue hour / golden hour / ánh đuốc trong lều), ghi luôn điều cấm.
- Khói, sương: phải có **nguồn** (bếp, đuốc, nhà cháy, mặt sông sáng sớm).

## Thử trước khi đưa vào chuẩn

| Clip | Thử luật | Kết quả (anh ghi) |
|---|---|---|
| c8 clip 2 | Cẩu máy lộ phòng tuyến | |
| c8 clip 1 | Bay cao hai bờ lửa | |
| c7 clip 6 | Đêm kiểu blue hour, cảnh trận | |
| n8 clip 1 | Đi và nói Steadicam | |

Clip nào Muse làm tệ hơn bản cũ thì ghi lại, em bỏ luật đó khỏi chuẩn.
