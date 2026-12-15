# Thư viện cú máy (vận kính) cho kênh

**Học từ:** "100 prompt vận kính AI" (Feishu, anh gửi 14/12/2026). Bản gốc lưu ở `nguon-100-van-kinh-feishu.md`.

**Tài liệu gốc nói gì:**
- 100 cú máy, mỗi cú có một prompt tiếng Anh đã chạy thật.
- Tác giả tự báo: 88 cú đạt, 12 cú lệch một phần (có ghi nguyên nhân và cách sửa).
- Tác giả chạy clip 6 giây trên một model mã nguồn mở. Kênh mình chạy Muse/Seedance 10 giây, nên mốc thời gian nhân lên tương ứng.

**Dùng cùng:**
- `THU-VIEN-PHONG-CACH-KENH.md`: chọn phong cách hình.
- File này: chọn cú máy và cách viết dòng máy cho chắc ăn.

## 1. Cách viết dòng máy (rút từ 88 cú đạt)

1. **Mở prompt bằng một câu tóm tắt cú máy:** tên cú máy, máy đi từ đâu đến đâu, để làm gì.
   - Ví dụ: "A majestic continuous crane-up and pull-out shot starting at eye level behind X and soaring high upward and backward to reveal…"
2. **Ghi mốc thời gian đến 0,1 giây, kèm cỡ cảnh ở từng mốc:**
   - "At 0.0 s medium full shot… by 2.5 s medium shot… by 5.5 s chest-up close-up".
   - Mô tả cảnh đầu và cảnh cuối thôi là chưa đủ: model cần biết cỡ cảnh ở giữa chừng.
3. **Có một vật làm mốc để thấy máy di chuyển:**
   - Cây cột, mái hiên, bụi lau, mặt nước lướt qua đáy khung.
   - Không có mốc thì model hay "lười": cú quay vòng 60° bị co còn 15°.
   - Nên ghi rõ "background landmarks sweep at least half the frame".
4. **Câu chốt cuối dòng máy:** "Single continuous uncut take." Với cú có hướng trái phải, thêm "All left/right directions are from the viewer's perspective."
5. **Mỗi đoạn một chiều chuyển động:**
   - Quay vòng: "strictly unidirectional … without reversing".
   - Lia nhanh: "single unidirectional whip pan … never whipping back".
6. **Người phải đi liên tục:** nếu cần người vừa đi vừa nói, viết "walk briskly forward without stopping from 0 s to 10 s". Nếu không, model cho đứng lại nói chuyện.

## 2. Sáu lỗi phải tránh (từ 50% lên 92% đạt) và cách kênh áp dụng

| # | Lỗi | Câu phải ghi vào prompt | Kênh áp thế nào |
|---|---|---|---|
| 1 | **Vật tiền cảnh che đen màn quá 1 giây** (cột, mép bàn, mái) | "foreground … fills at most one third of the frame and clears within 0.8 seconds, zero blackout" | Mọi cú cẩu lên có vật làm mốc tiền cảnh (mái lò rèn, cọc thuyền, bờ đất, mũi thuyền). Ảnh khung đầu chỉ để vật tiền cảnh chiếm tối đa 1/3 khung, không viết "large in the foreground". |
| 2 | **Cảnh có biển hiệu thì hiện chữ nhòe** | "zero text, no signboards, no lettering anywhere" | Kênh đã cấm chữ. Thêm: chợ, phố Thăng Long không có biển hàng, câu đối hay hoành phi. Bản gốc còn ghi một cú **tự mọc lá cờ đỏ nhỏ trên mái chùa ở xa**, nên giữ "no flags" ở mọi prompt. |
| 3 | **Quay vòng lớn với hai người thì áo đổi màu, vũ khí trôi** | Chỉ một nhân vật ở giữa, quay một chiều; có người cố định thì đính kèm ảnh mẫu | Không quay vòng quanh cảnh hai người giao chiến. Quay vòng chỉ dùng cho một người (Anh Tư) và luôn đính kèm `anh_tu_ref.png`. |
| 4 | **Lia nhanh qua lại, qua hai vùng sáng, thì thành cú cắt cứng** | "ONE single unidirectional whip pan … same light … 0.6 s continuous motion blur, never whipping back" | Mỗi clip lia nhanh tối đa một lần, một chiều, trong cùng một vùng sáng. |
| 5 | **Quay song song ngang người trong ngõ hẹp thì bị hút thành quay từ sau lưng** | Cho máy chạy dọc phố rộng, bờ ao, bãi sông hay tường dài; ghi "strict 90-degree side profile parallel tracking, never drifting behind" | Kiểu "cuộn ngang theo người" (N6) phải đặt máy ở phía thoáng: bờ ao, bãi sông, phố rộng. |
| 6 | **Cảnh đếm: ngón tay, ngón chân sai số, số vật lệch với lời** (anh phát hiện 15/12/2026) | "he counts ONLY by tapping the objects one by one with a tool; never counts on fingers or toes, never holds up fingers; the row is too long to be seen whole, so no exact number is ever shown" | Đếm bằng vật: gõ muôi, gõ que, vạch than, xếp sỏi. Hàng vật tràn ra ngoài khung. Không viết "nineteen bowls", "five fingers" trong prompt hình; số chỉ nằm trong lời thoại và hook. Không cho nhân vật giơ ngón tay ra hiệu số. Hài nằm ở chỗ đếm lạc, đếm lại, không ở con số đúng |

## 3. Cú máy hợp kênh (chọn nhanh)

Ký hiệu cột "Ảnh": 📷 là phải đính kèm ảnh mẫu người hoặc cảnh; ✍️ là chạy được bằng chữ.

### Mở tập, giới thiệu nơi chốn

| Số | Cú máy | Ảnh | Dùng khi | Câu khóa |
|---|---|---|---|---|
| #33 | Cẩu lên kéo lùi | ✍️ | Kết tập: Anh Tư nhỏ dần giữa núi, sông, thành (**chữ ký kết tập của kênh**) | "ascends vertically on a massive jib while pulling backward and pitching gently down to keep X anchored in the lower frame… X shrinks into a tiny dot" |
| #37 | Cẩu vượt vật cản | ✍️ | Mở cảnh qua bức tường, lũy tre, mái đình để lộ làng hay trại phía sau | "cresting cleanly over the tiled roof at 2.4 s (zero black occlusion)" |
| #39 | Từ sát đất lên lộ đường chân trời | ✍️ | Mở trận: cỏ, bùn sát máy rồi lộ cánh đồng, hai đạo quân | "ground-to-horizon crane rise… cresting the ridge to reveal" |
| #84 | Kéo lùi và bay lên | ✍️ | Kết lớn: từ mặt người lùi vút lên lộ cả vùng | "drone pull-back & ascend reveal" |
| #88 | Bay xuyên mây lộ cảnh | ✍️ | Mở tập vùng núi (Tây Bắc, sông Thao): xuyên mây lộ đèo | "break through the cloud layer to reveal" |
| #86 | Nhìn thẳng từ trên xuống, trôi ngang | ✍️ | Đoàn quân, đoàn thuyền, đoàn người dời đô (N5 đã dùng) | "strict 90-degree top-down glide following the S-curve" |
| #90 | Bay sát sườn núi vượt đỉnh | ✍️ | Lộ biên giới, lộ biển Bạch Đằng | "skimming the ridge and cresting the peak to reveal the horizon" |

### Nhân vật nói, cảm xúc

| Số | Cú máy | Ảnh | Dùng khi | Câu khóa |
|---|---|---|---|---|
| #01 | Đẩy chậm | 📷 | Anh Tư nói câu buồn, câu chốt | "gradually tightening from medium full (0 s) through medium (2.5 s) into chest-up (5.5 s)" |
| #08 | Đẩy rất nhẹ theo nhịp thở | 📷 | Câu lặng, nhân vật nghĩ | "subtle breathing push" |
| #10 | Hai người, đẩy khép lại | 📷 | Anh Tư và cai đội đứng cạnh nhau, lượt hài chốt | "two-shot tighten push, no axis jump" |
| #30 | Quay nửa vòng qua vai | 📷 | Đổi từ vai Anh Tư sang vai cai đội trong một cú máy, không cắt | "OTS arc shift… one take, no face swap" |
| #29 | Quay vòng chậm cảm xúc | 📷 | Anh Tư một mình lúc hoàng hôn | "slow emotional orbit… eave shifts clearly" |
| #42 | Đi lùi trước mặt | 📷 | Anh Tư vừa đi vừa nói | "leading backward track… walk briskly without stopping" |
| #09 | Đẩy theo sau lưng | ✍️ | Anh Tư bước vào điện, vào trại, lộ cảnh lớn trước mặt | "two feet behind his upper back, easing over his right shoulder at 3.5 s" |

### Hài và nhịp

| Số | Cú máy | Ảnh | Dùng khi | Câu khóa |
|---|---|---|---|---|
| #02 | Đẩy dồn | 📷 | Khoảnh khắc "ơ": nghe tiếng động, mặt Anh Tư đơ | "holds wide 0–1.6 s, at 1.7 s a sound snaps his head up, rockets in, brakes at 3.3 s on his eyes" |
| #62 | Zoom dồn | 📷 | Như trên nhưng máy đứng yên | "crash zoom / snap zoom" |
| #20 | Lia theo hướng nhìn | 📷 | Anh Tư nhìn sang, máy lia theo, gặp cái nồi hay con trâu | "eyeline lead pan" |
| #18 | Ngược dòng người | ✍️ | Một người đi ngược đám đông (họ hàng với N5) | "counter-move truck: subject walks against the crowd, camera moves the other way" |
| #43 | Chạy song song ngang | ✍️ | Đi ngang như cua, chạy theo voi (phải ở chỗ thoáng, lỗi 5) | "strict 90-degree side profile parallel tracking" |
| #92 | Nhanh, chậm, nhanh | ✍️ | Nồi rơi, voi quay đầu, tên cắm vào ván | "fast 1.5x → ultra-slow 0.15x at the exact moment of impact → fast 1.5x" |

### Chuyển cảnh trong một clip

| Số | Cú máy | Ảnh | Dùng khi | Câu khóa |
|---|---|---|---|---|
| #53 | Vật lướt qua xóa cảnh | ✍️ | **Đổi mùa, đổi thời trên cùng một khung** (họ hàng A10). Ví dụ một chiếc thuyền lướt qua sát máy, bến đông thành bến trống. | "foreground wipe strictly under 0.6 seconds… the exact same street seamlessly transformed" |
| #54 | Xuyên khung cửa | ✍️ | Bay qua cửa sổ, cổng làng ra cảnh mới | "sails through the open window (zero dark block)" |
| #59 | Đẩy vào bóng đen | ✍️ | Kết clip bằng màn đen để nối clip sau | "pushes into the black silhouette for a blackout" |
| #96 | Từ bóng nước ra cảnh thật | ✍️ | Mở cảnh bằng bóng người dưới vũng nước, ruộng, sông | "reflection-to-reality tilt up" |
| #98 | Giả một cú máy liền nhiều không gian | ✍️ | Đi xuyên sân, hiên, nhà, ra bến trong một clip | "through a wide bright open archway (zero dark block)" |
| #94 | Thời gian chạy ngược | ✍️ | Cái nồi vỡ ghép lại; tro thành nhà. Dùng tiết kiệm, chỉ khi hợp truyện. | "time flows visibly in reverse… snapping back intact" |

### Tạo cảm giác lớn và căng

| Số | Cú máy | Ảnh | Dùng khi | Câu khóa |
|---|---|---|---|---|
| #19 | Máy thấp ngửa lên | ✍️ | Voi chiến, cổng thành, cột buồm từ chân lên | "low-angle tilt up from the feet to the eyes" |
| #68 | Ống dài nén cảnh, chạy ngang | ✍️ | Kỵ binh hay hàng giáo nén dày trước mặt trời lặn | "telephoto compression track, foreground silhouettes parallax" |
| #97 | Bóng đen ngược sáng, chạy ngang | ✍️ | Người lính đội nón đi trước hoàng hôn trên bờ sông (rất hợp kênh) | "strict 90-degree side profile, razor-sharp silhouette against the sunset" |
| #61 | Kéo lùi và zoom vào cùng lúc (chóng mặt) | 📷 | Anh Tư nhận ra điều khủng khiếp | "dolly back while zooming in at the exact matching rate; head stays the same size" |
| #64, #65 | Chuyển nét trước sau | 📷 / ✍️ | Từ ngọn giáo sang mặt người, từ cái nồi sang trận | "rack focus fore-to-back" |
| #70 | Từ nhòe sang nét | ✍️ | Mở hồi tưởng, tỉnh dậy | "defocus-to-sharp reveal" |
| #66 | Máy nghiêng | ✍️ | Say sóng, choáng sau trận | "Dutch angle 25 degrees, locked" |

### Góc nhìn thứ nhất (dùng tiết kiệm, hợp tập nhỏ)

| Số | Cú máy | Ảnh | Dùng khi |
|---|---|---|---|
| #71 | Mắt Anh Tư đi bộ | ✍️ | Đi qua cổng làng; đẩy cánh cửa che dưới 1 giây |
| #74 | Nhìn xuống tay mình | ✍️ | Mài giáo, nấu cơm, mở nắp nồi |
| #73 | Máy buộc trước ngực | ✍️ | Anh Tư chạy hoảng, cả thế giới rung quanh mặt |
| #77 | Nhìn qua khe cửa | ✍️ | Nhìn trộm sứ giả, nhìn trộm triều đình |
| #78 | Nằm ngửa nhìn lên rồi ngồi dậy | ✍️ | Tỉnh dậy sau trận |

## 4. Không dùng (lạc kênh hoặc dễ hỏng)

- **Xe, buồng lái, kính cường lực, neon, phố hiện đại:** #48, #76, #80, #87, #100, #55 (dạng cửa kính).
- **#24 quay vòng hai người đánh nhau:** trái luật kênh (không giáp chiến cận) và hỏng nặng.
- **#91 đứng hình xoay quanh, #99 rút khung giật:** cả hai đều lệch trong thử nghiệm và mọc chữ nhòe.
- **#56 lộn vòng, #60 lia xoay 360:** quá màu mè cho phim lịch sử; chỉ cân nhắc cho tập nhỏ hoạt hình.
- **#93 ống kính thăm dò siêu nhỏ, #95 dưới nước:** gần như không có chỗ dùng.

## 5. Đã áp ngay vào tập 3–6 Mông Cổ (14/12)

| Tập | Sửa theo lỗi | Sửa gì |
|---|---|---|
| C3 | 1 | Ảnh khung đầu clip 2, 3, 5, 6: vật tiền cảnh chỉ chiếm 1/3 khung. Dòng máy thêm "clears within 0.8 seconds, zero blackout". |
| C3 | (#83) | Clip 3 bay theo lửa hiệu: thêm ngọn cây sát đỉnh núi lướt nhanh qua đáy khung để thấy tốc độ. |
| C4, C5, C6 | 1 | Ảnh lui quân, ảnh bến sông, mũi thuyền kết C6: vật tiền cảnh chiếm tối đa 1/3 khung, rời khung trong 0,8 giây. |
| N4 | 4 | Clip 3: lia nhanh **một lần, một chiều**, cùng ánh sáng, nhòe 0,6 giây, không lia ngược. |
| N5 | (mục 1.4) | Clip 1–3: thêm câu "trái phải tính theo người xem", vì dòng người đi từ trên trái xuống dưới phải. |
| N6 | 5 | Cả 4 clip thêm "strict 90-degree side profile, never drifting behind". **Clip 3 dời từ ngõ kẹp hai dãy nhà sang lối hẹp ven ao làng**: nhà mái thấp một bên, mặt ao một bên. Máy chạy phía mặt ao nên vẫn quay ngang được, chạn vẫn quệt mái hiên. |

## 6. Bảng ghi đã dùng ở đâu (cập nhật khi viết tập mới)

| Cú máy | Đã dùng |
|---|---|
| #33 cẩu lên kéo lùi | Kết hầu hết tập chính Mông Cổ bản 2 |
| #86 nhìn thẳng từ trên xuống | N5 Mông Cổ, C5 clip 5 |
| #92 nhanh, chậm, nhanh | C4 clip 5 (voi quay đầu), C5 clip 5 (tên cắm vào ván) |
| #64 chuyển nét | C4 clip 3, C5 clip 2 |
| #43 chạy song song ngang | N6 Mông Cổ (cuộn ngang theo người), C4 clip 2 (voi xông lên) |
| #53 vật lướt qua xóa cảnh | Chưa dùng. Gợi ý cho C8 "Chín ngày thành trống" hoặc tập Tết. |
| #96 từ bóng nước ra cảnh thật | Chưa dùng. Gợi ý cho N7 hoặc N8. |
| #97 bóng đen ngược sáng | Chưa dùng. Gợi ý cho C9 "Đêm trước Đông Bộ Đầu". |
