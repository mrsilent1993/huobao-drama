<!-- Bản sao từ nhánh claude/focused-hypatia-lm855k, content/NGU-PHAP-MAY-QUAY-MUSE.md (07/12/2026). Sửa ở bản gốc, không sửa ở đây. -->
# Ngữ pháp máy quay cho Muse

Cập nhật 07/12/2026. Học từ bản đủ **424 kỹ thuật** của melies.co/cinematic-techniques (13 nhóm), lọc lại cho kênh **POV – Một Ngày Ở Đại Việt**. Bộ sinh prompt `tools/may_quay.py` tự chèn các câu luật dưới đây theo từ khóa; bật cho Như Nguyệt c7–c10, n7–n10 và mọi seri sau.

> Độ tin cậy của nguồn: 4 trang đọc trực tiếp trên melies, cộng 15 trang em tự đọc (Crane Up, Steadicam, Establishing, Long Take, Oner, Rack Focus, Fog, Mist, Smoke, Blue Hour, Golden Hour, Volumetric, Low Angle, Bird's-Eye, Aerial). Phần còn lại lấy từ bản sao trên GitHub. Tất cả là ngôn ngữ phim nói chung, **chưa thử riêng với Muse**.

---

## 1. Năm bài học lớn

1. **Mỗi clip chỉ một công thức:** 1 cỡ cảnh + 1 chuyển động + 1 góc máy + 1 ánh sáng. Nhồi nhiều kỹ thuật vào 10 giây thì Muse làm cái nào cũng dở. Bộ sinh prompt giới hạn **tối đa 4 câu luật mỗi clip**.
2. **Gọi tên thôi chưa đủ, phải tả cách làm đúng và cấm lỗi hay gặp.** Mỗi trang melies đều có mục "What usually goes wrong", và lỗi của AI rất giống nhau:
   - Muốn cẩu máy thì ra ngẩng máy.
   - Muốn lùi máy thì ra zoom ra.
   - Muốn Steadicam thì ra rung tay giả.
   - Muốn tia sáng thì ra vệt sáng lơ lửng.
3. **Thứ gì cũng phải có nguồn:**
   - Khói có bếp, có đuốc.
   - Tia sáng có cửa, có khe.
   - Đèn dầu, ngọn lửa phải thấy trong khung.
   - Sương đi với buổi sớm hoặc mặt sông.

   AI vẽ thứ không có nguồn là lộ ngay.
4. **Muốn hoành tráng thì đi bằng tầm vóc, không đi bằng đám đông gần:**
   - Bay cao, cẩu lên có vật mốc tiền cảnh.
   - Người nhỏ giữa đất trời.
   - Lớp khói và sương xếp xa dần.
   - Đám đông chỉ ở xa, hiện muộn trong khói.

   Cách này vừa đẹp vừa đúng luật cảnh chiến an toàn.
   - Lưu ý: bản tổng hợp gợi ý "tránh cảnh đại quân hoành tráng", trái với ý anh muốn. Em hiểu là **tránh đại quân gần mặt**, còn hoành tráng thì vẫn làm bằng cách trên.
5. **Cảnh quay liền chỉ hay khi có việc xảy ra ở nhiều lớp**: tiền cảnh, giữa và hậu cảnh đều có hành động. Đi bộ không có gì xảy ra thì thà cắt ngắn.

---

## 2. Công thức theo loại cảnh của kênh

| Loại cảnh | Cỡ cảnh | Chuyển động | Góc | Ánh sáng | Ghi chú |
|---|---|---|---|---|---|
| **Anh Tư nói với máy** (POV) | Cận trung, 50–85mm | Đứng yên hoặc tiến rất chậm | Ngang tầm mắt | Theo cảnh | Mắt nhìn thẳng ống kính khi nói |
| **Đi và nói** (tập nhỏ) | Trung, 35mm | Steadicam lùi trước mặt | Ngang vai | Golden hour hoặc ban ngày dịu | 3 lớp có việc |
| **Mở tập, định vị nơi chốn** | Toàn cảnh xa | Đứng yên, chỉ khói và nước động | Cao vừa | Theo giờ trong ngày | Một clip là đủ, không bay vòng |
| **Lộ cảnh hoành tráng** | Cận rồi lùi ra toàn | Cẩu lên và lùi, khoảng 6 giây | Cao dần | Blue hour hoặc golden hour | Vật mốc tiền cảnh |
| **Hai bờ, hai phe** | Toàn cảnh xa | Bay cao, chậm, chân trời đứng yên | Từ trên cao | Lửa cam bờ bắc, đuốc trắng bờ nam | Thay sa bàn |
| **Cảnh trận đêm** | Trung hoặc toàn | Một chuyển động liền | Ngang hoặc hơi thấp | Blue hour, có đuốc | Đám đông xa, khói giấu |
| **Tướng thật** (quay lưng) | Toàn hoặc trung | Đứng yên hoặc cẩu chậm | **Góc thấp** | Bóng đen trên nền trời | Không lộ mặt |
| **Triều đình** | Toàn, cân đối | Đứng yên hoặc tiến chậm | Ngang | Ánh sáng qua cửa, có tia | Vua xa, mờ |
| **Đời thường làng quê** | Trung | Đi theo sau hoặc Steadicam | Ngang | Nắng xuyên lá, bếp lửa trong nhà | Có hơi nước, khói bếp |
| **Đêm trong lều, trong nhà** | Cận trung | Đứng yên | Ngang | Ánh lửa nhỏ: đèn dầu là nguồn duy nhất | Góc tối, có lửa lay |
| **Cú chốt hài** | Cận | Zoom giật vào mặt rồi đứng | Ngang | Theo cảnh | Mặt Anh Tư méo xệch |
| **Vật gây cười hoặc vật bán hàng** | Đặc tả | Đứng yên hoặc chuyển nét | – | Theo cảnh | Vật giữ nguyên hình, không biến dạng |

---

## 3. Câu prompt dán vào Muse (tiếng Anh)

Bộ sinh prompt tự chèn. Khi viết prompt tay thì chép nguyên câu.

### Chuyển động máy

**Cẩu máy** (từ khóa: `crane`, `camera rises`, `pull-back and rise`)
```
Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about 6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note.
```

**Bay cao** (`aerial`, `drone`, `bird's-eye`)
```
Aerial, done right: the camera stays high and flies slowly and level, horizon stable, the land reads like a map, people are only small specks, scale first; no snap zoom, never dive down into the scene.
```

**Lùi máy** (`pull-back`)
```
Pull-back, done right: the camera physically travels backward with foreground parallax, revealing things that were outside the frame; not a zoom-out, no cut.
```

**Tiến vào** (`dolly in`, `push-in`)
```
Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true parallax; not a zoom, no cut.
```

**Đi và nói** (`walk-and-talk`)
```
Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, the midground and the background each have their own small action happening at the same time, never extras who only stand there.
```

**Đi theo sau** (`following behind`)
```
Follow shot, done right: the camera trails behind him at a fixed distance, the back of his head in the near frame, the world opening ahead; steady, human walking pace.
```

**Qua vai** (`over-the-shoulder`)
```
Over-the-shoulder, done right: the near shoulder and head soft in the foreground, the far face sharp, the 180-degree line held.
```

**Zoom giật cho cú chốt hài** (`snap zoom`, `crash zoom`)
```
Comic snap zoom: a fast optical punch-in on the face in under a second, then a hard hold; camera body does not travel.
```

**Chuyển nét** (`rack focus`)
```
Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from the named foreground object onto the face, one plane going soft as the other comes sharp; nothing morphs.
```

**Góc thấp** (`low angle`)
```
Low angle, done right: camera only slightly below eye height, tilted up, sky in frame, the figure monumental; never a worm's-eye view of boots or nostrils.
```

**Toàn cảnh định vị** (`establishing`, `extreme long shot`)
```
Establishing wide, done right: place, time of day and who is where read in one frame; only a small living motion (smoke, water, wind); no touring, not a postcard.
```

**Đặc tả vật** (`insert`, `macro`)
```
Insert, done right: a tight, real-scale close view of the one object that matters, sharp, everything else soft; the object keeps its shape, nothing morphs.
```

**Ăn** (`eats`, `takes a bite`; dùng cho các tập đời thường có đồ ăn)
```
Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the chewing natural, no morphing food, no food appearing from nowhere.
```

### Ánh sáng (mỗi clip chỉ một)

**Đêm có đuốc, cảnh trận** (tự bật khi cảnh đêm và cảnh trận)
```
Night light: blue hour, deep cobalt sky still glowing near the horizon, warm torches and fires already lit against it, so every shape stays readable; no sun disk, never a pitch-black sky.
```

**Bình minh, hoàng hôn** (`golden`, `sunrise`, `sunset`, `dawn`)
```
Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon.
```

**Đèn dầu, nến** (`oil lamp`, `candle`)
```
Small-flame light, where a lamp or candle is the key: about 1800K, rapid falloff, corners dark, natural flicker; no electric fill.
```

**Ánh lửa tối** (`low-key`, `firelight`)
```
Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure.
```

**Bóng đen trên nền sáng** (`silhouette`)
```
Silhouette, done right: the figure dark against a brighter sky or fire, limbs separated so the outline reads, no face detail needed.
```

**Nắng xuyên lá** (`dappled`, `through the leaves`)
```
Dappled light: sun through real leaves overhead, irregular leaf-shaped patches moving gently on faces and clothes.
```

**Tia sáng** (`shaft`, `god ray`, `beam`)
```
Light beams only where there is a real source and real haze: every shaft comes from a door, a gap, a torch or the sun, and bodies interrupt it; no floating glowing stripes.
```

### Không khí

**Đám đông xa trong cảnh trận** (tự bật cho mọi cảnh trận)
```
Crowds far away are hidden by smoke, mist and distance: figures appear late out of the haze as soft silhouettes, torches bloom into round glows, nothing sharp far away.
```

**Sương** (`mist`)
```
Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him.
```

**Khói** (`smoke`, `burn`)
```
Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it.
```

**Hơi nước** (`steam`; nồi bánh chưng, nồi cơm, bát canh)
```
Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning as it rises.
```

**Tàn lửa** (`ember`, `sparks`)
```
Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short trajectories, never a blizzard of sparks.
```

**Mưa** (`rain`)
```
Rain, done right: drops backlit so they read as silver streaks, ground wet and reflecting the light, drops the right size.
```

---

## 4. Chuyển cảnh và hậu kỳ (làm trong `tiktok.py`, không đưa vào Muse)

| Kỹ thuật | Dùng khi | Cách làm ở kênh |
|---|---|---|
| **Cắt thẳng** | Đổi phe (Lý sang Tống) | `cat` (đã có) |
| **Mờ chồng** | Qua thời gian, qua nơi khác | `fade:0.3` (đã có) |
| **Mờ về đen** | Hết tập, ngắt chương | `fadeblack:0.4` (đã có) |
| **Cắt theo động tác** | Clip nối liền: clip trước bắt đầu động tác, clip sau làm tiếp | Viết khung cuối clip A khớp khung đầu clip B (`lien_tuc`) |
| **Cắt đối nghịch** | Cú chốt: im lặng → ồn, nghiêm → hài | Hai clip cắt thẳng, không mờ |
| **Dừng hình** | Chốt câu hài, mặt Anh Tư | Hậu kỳ dừng khung cuối 0,5–1 giây. Có thể thêm vào `tiktok.py` nếu anh cần |
| **Lời đi trước hình** (J-cut) | Lời dẫn chuyện vào trước khi hình đổi | Đặt lời ở đầu clip sau sớm hơn 0,3 giây |

---

## 5. Không dùng cho kênh này

- **Muse làm dở hoặc lộ AI:** máy bay luồn kiểu FPV, xoay 360 độ quanh người, nghiêng khung kiểu Dutch nhiều lần, ống mắt cá, hình biến dạng (morph), bullet time, quay chậm cảnh đánh nhau, mưa tia lửa dày đặc.
- **Trái luật kênh:** cảnh đại quân giáp mặt; cận cảnh va chạm; đèn sáng đều kiểu quảng cáo làm trắng da Anh Tư.
- **Lệch thời và lệch giọng kênh:** neon, vaporwave, film noir, giallo và toàn bộ nhóm "viral looks" (búp bê nhựa, truyện tranh, đất sét…), trừ khi làm video trend riêng.
- **Teal-and-orange quá đậm:** giữ mức nhẹ đang có, không đẩy thêm.

---

## 6. Quay đuôi sản phẩm 5 giây (anh tự quay bằng điện thoại, dùng cho ngoại truyện có link)

- **Cỡ:** đặc tả sản phẩm, rồi một cảnh trung có tay anh cầm hoặc dùng.
- **Ánh sáng:** cạnh cửa sổ, nắng gián tiếp, một bên sáng một bên tối nhẹ. Không bật đèn trần.
- **Máy:** đặt yên hoặc đẩy tay thật chậm 2–3 giây về phía sản phẩm. Không xoay vòng.
- **Màu:** để tự nhiên, không lọc màu, để sản phẩm đúng màu thật.
- **Không khí:** đồ ăn nóng thì cho hơi nước bốc lên, có nắng chiếu ngược phía sau.

---

## 7. Thử trước khi chốt

| Clip | Thử luật | Kết quả (anh ghi) |
|---|---|---|
| c8 clip 2 | Cẩu máy lộ phòng tuyến | |
| c8 clip 1 | Bay cao hai bờ lửa | |
| c7 clip 6 | Blue hour + đám đông giấu trong khói | |
| n8 clip 1 | Đi và nói Steadicam | |
| n9 clip 3 | Ăn nắm cơm (luật "eating beat") | |

Clip nào Muse làm tệ hơn bản cũ thì anh ghi lại, em bỏ luật đó khỏi `tools/may_quay.py`.
