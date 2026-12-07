# Ngữ pháp máy quay cho kênh POV tiếng Anh

Cập nhật 07/12/2026, bản 16:9. Học từ **toàn bộ 424 kỹ thuật** trong file anh gửi (bản lưu: `.claude/skills/melies-cinematic/references/melies-424.md`). Bảng xếp loại từng kỹ thuật cho kênh này ở `MELIES-424-CHO-POV.md`: dùng 127, có điều kiện 95, không dùng 202. Code đi kèm: `tools/camera.py`; bộ dựng tập `tools/build.py` tự chèn luật.

> Độ tin cậy của nguồn: file gốc ghi rằng chỉ 4 kỹ thuật được kiểm trực tiếp trên melies.co, 420 kỹ thuật còn lại lấy từ bản sao trên GitHub. Cả bộ là ngôn ngữ phim nói chung, **chưa thử riêng với Muse**.

## Khác kênh Anh Tư ở đâu

| Mục | Kênh Anh Tư | Kênh POV tiếng Anh |
|---|---|---|
| Ai ở trong hình | Anh Tư nói thẳng vào máy | Không có nhân vật chính. Người xem là "you" |
| Lời | Hội thoại, mỗi clip một người nói | Một giọng đọc, không ai mấp máy môi |
| Hài | Zoom giật, cảnh ăn làm câu chốt | Bỏ. Cái hay nằm ở **sự thật gây bất ngờ** |
| Khung hình | 9:16 | **16:9** |
| Luật mới | | Thêm 30 luật từ bản 424 (bay lùi hoặc bay tiến, cẩu vòng, jib, pedestal, tracking, slider, quarter arc, hyperlapse, góc cao, cutaway, ống kính, bố cục, ánh sáng bên hông, ánh sáng thực, khói bụi mù xa, tuyết, biển…) |

## Công thức một clip (Melies)

`[Cỡ cảnh] + [Chuyển động] + [Góc máy] + [Ánh sáng]`, thêm tối đa **một** cụm ống kính hoặc bố cục. Ví dụ clip 5 tập 1: *Tracking Shot · Low Angle · Hard Light · Dust · Repetition and Pattern*.

## Bố cục 16:9

- Khung ngang rộng, nên **cảnh rộng là thế mạnh**. Đặt công trình ở 1/3 trái hoặc 1/3 phải, chừa khoảng trống (negative space) cho chữ mở đầu và chữ kết.
- Phụ đề 2 dòng ở đáy, mỗi dòng ≤42 ký tự. Chữ to "POV…" ở giữa trong 2,6 giây đầu.
- Trượt ngang, tracking và slider đẹp hơn ở khung ngang. Cẩu lên vẫn hay, nhưng phải có vật mốc tiền cảnh.
- Tránh đặt người đúng tâm trừ cảnh nghi lễ (Central Framing).

## 1. Năm bài học lớn (giữ nguyên)

1. **Mỗi clip chỉ một công thức:** 1 cỡ cảnh, 1 chuyển động, 1 góc, 1 ánh sáng. Bộ dựng chèn tối đa 4 câu luật mỗi clip.
2. **Tả cách làm đúng và cấm lỗi hay gặp:**
   - Muốn cẩu máy thì AI ra ngẩng máy.
   - Muốn lùi máy thì ra zoom ra.
   - Muốn Steadicam thì ra rung tay giả.
   - Muốn tia sáng thì ra vệt sáng lơ lửng.
3. **Thứ gì cũng phải có nguồn:** khói có lò, bụi có xe trượt hoặc chân người, tia sáng có cửa hoặc khe, hơi nước có nồi.
4. **Hoành tráng bằng tầm vóc, không bằng đám đông gần:** bay cao, cẩu lên có vật mốc, người nhỏ giữa công trình khổng lồ, đám đông chỉ ở xa và mờ.
5. **Cảnh quay liền chỉ hay khi có việc xảy ra ở cả ba lớp:** tiền cảnh, trung cảnh, hậu cảnh.

## 2. Khung 6 clip của một tập

| Clip | Vai trò | Công thức máy gợi ý | Ánh sáng |
|---|---|---|---|
| 1 | **Thả người xem vào thời đại.** Năm, nơi chốn, "you wake…" | Bay cao hoặc toàn cảnh định vị | Bình minh |
| 2 | **Đời sống thường ngày:** ăn gì, mặc gì, được trả gì | Trượt ngang hoặc Steadicam qua chợ, lò, phố | Nắng sớm, có khói hoặc hơi nước |
| 3 | **Chi tiết nhỏ ít người biết** | Đặc tả vật, rồi chuyển nét | Theo cảnh |
| 4 | **Một người thật hoặc một bằng chứng thật** | Cẩu máy lộ cảnh | Theo cảnh |
| 5 | **Quy mô và công sức** | Góc thấp tiến chậm, hoặc nhìn thẳng từ trên xuống | Nắng gắt hoặc ánh đuốc |
| 6 | **Cú chốt bằng con số,** rồi "Which era next?" | Time-lapse, hoặc cẩu lên thật cao | Hoàng hôn |

## 3. Công thức theo loại cảnh

| Loại cảnh | Cỡ cảnh | Chuyển động | Góc | Ánh sáng |
|---|---|---|---|---|
| Định vị thời đại | Toàn cảnh xa | Bay cao, chậm, chân trời đứng yên | Cao | Bình minh hoặc blue hour |
| Lộ công trình khổng lồ | Từ chi tiết ra toàn cảnh | Lộ tầm vóc hoặc cẩu lên, giữ một người làm thước đo | Thấp dần lên cao | Golden hour |
| Chợ, phố, xưởng | Trung | Trượt ngang hoặc Steadicam | Ngang tầm mắt | Nắng xuyên mái che, có khói hoặc hơi nước |
| "Bạn đang làm việc đó" | Cận | Góc thứ nhất: chỉ thấy tay | Tầm mắt | Theo cảnh |
| Vật chứng (giấy cói, đồng xu, công cụ) | Đặc tả | Đứng yên hoặc chuyển nét | – | Một nguồn sáng rõ |
| Quy mô lao động | Toàn | Nhìn thẳng từ trên xuống, hoặc góc thấp tiến chậm | Theo cảnh | Nắng gắt, có bụi |
| Đêm, trong nhà | Cận trung | Đứng yên | Ngang | Đèn dầu là nguồn duy nhất |
| Kết tập | Toàn | Time-lapse | Đứng yên | Hoàng hôn sang blue hour |

## 4. Câu luật (tiếng Anh, bộ dựng tự chèn theo từ khóa)

Nguyên văn các câu nằm trong `tools/camera.py`. Từ khóa để gọi:

| Nhóm | Luật | Từ khóa trong mô tả máy |
|---|---|---|
| Chuyển động | Cẩu lên / cẩu xuống / cẩu vòng | `crane up` / `crane down` / `crane over` |
| | Jib, pedestal | `jib up`, `jib down`, `pedestal` |
| | Bay tiến / bay lùi | `aerial push in` / `aerial pullback` |
| | Tracking, slider, quarter arc, pan, tilt | `tracking`, `slider`, `quarter arc`, `slow pan`, `tilt up` |
| | Hyperlapse, máy khóa, zoom quang chậm | `hyperlapse`, `locked-off`, `slow zoom` |
| | Bay cao | `aerial`, `drone`, `bird's-eye` |
| | Lùi máy / tiến vào | `pull-back` / `push-in`, `dolly in` |
| | Trượt ngang *(mới)* | `truck`, `lateral`, `slides sideways` |
| | Đi theo sau, Steadicam | `following behind`, `steadicam` |
| | Góc thứ nhất *(mới)* | `first-person`, `your hands` |
| | Nhìn thẳng xuống *(mới)* | `top-down` |
| | Lộ tầm vóc *(mới)* | `scale reveal` |
| | Chuyển nét, góc thấp, góc cao, định vị | `rack focus`, `low angle`, `high angle`, `establishing` |
| | Toàn cảnh rất xa, cutaway, quay chậm | `extreme long shot`, `cutaway`, `slow motion` |
| | Time-lapse, đặc tả | `time-lapse`, `insert`, `extreme close-up of` |
| Ánh sáng (một loại) | Golden hour, blue hour | `golden`, `sunset`, `dawn`; `night=True` |
| | Nắng gắt sa mạc *(mới)* | `harsh sun`, `midday` |
| | Ngược sáng, bên hông, nguồn sáng thấy trong khung | `backlit`, `side light`, `practical` |
| | Cửa sổ, đèn dầu, ánh lửa tối, bóng đen, nắng xuyên lá, tia sáng | `window light`, `oil lamp`, `firelight`, `silhouette`, `dappled`, `volumetric` |
| Ống kính, bố cục (tối đa một) | 24, 35, 85mm, tele 200mm, macro, nét sâu, nét mỏng | `24mm`, `35mm`, `85mm`, `telephoto`, `macro`, `deep focus`, `shallow focus` |
| | Đường dẫn, ba lớp, tiền cảnh, khung trong khung, khoảng trống, lặp, phối cảnh một điểm, 1/3 | `leading lines`, `three planes`, `foreground anchor`, `through the doorway`, `negative space`, `pattern`, `one-point`, `on a third` |
| Màu (một mỗi tập) | Tự nhiên, hổ phách, phim | `"grade": "natural" / "amber" / "filmic"` trong `ep.py` |
| Không khí | Đám đông xa | `far_crowd=True` |
| | Bụi, bão cát, bụi lơ lửng, mù xa, sương mù, sương, khói, hơi nước, tàn lửa, mưa, tuyết | `dust`, `sandstorm`, `dust motes`, `haze`, `fog`, `mist`, `smoke`, `steam`, `ember`, `rain`, `snow` |
| | Mặt nước *(mới)* | `boat`, `river` |

## 5. Không dùng

- **Muse làm dở hoặc lộ AI:** bay luồn kiểu FPV, xoay 360 độ, nghiêng khung kiểu Dutch nhiều lần, ống mắt cá, hình biến dạng, bullet time.
- **Trái luật kênh:** máu, thương tích, cảnh chết, roi vọt; mặt trẻ em; cờ; chữ đọc được (AI viết chữ cổ sai, người xem soi ngay).
- **Lệch thời:** thời nào có danh sách cấm riêng, ghi ở dòng `style` của tập. Ví dụ Ai Cập cổ: không lạc đà, ngựa, bánh xe, sắt.
- **Màu:** không đẩy teal-and-orange, không lọc màu kiểu viral.

## 6. Chuyển cảnh (hậu kỳ, không đưa vào Muse)

| Kỹ thuật | Dùng khi |
|---|---|
| Cắt thẳng | Mặc định giữa các clip |
| Mờ chồng 0,3 giây | Qua giờ trong ngày (sáng sang trưa, trưa sang chiều) |
| Lời đi trước hình 0,3 giây (J-cut) | Câu đọc mở clip sau vào sớm hơn hình, giữ nhịp liền |
| Match cut, graphic match | Nối hai thời đại bằng hình giống nhau (khối đá thành khối đá), dùng cho trailer |
| Smash cut | Từ yên lặng sang ồn ào, một lần mỗi tập |
| Montage | Bản trailer 15 giây |
| Mờ về đen | Sau chữ "Which era next?" |

## 7. Thử trước khi chốt

| Clip tập 1 | Thử luật | Kết quả (anh ghi) |
|---|---|---|
| 1 | Bay cao về phía kim tự tháp | |
| 2 | Trượt ngang qua dãy lò | |
| 3 | Đặc tả rồi chuyển nét | |
| 4 | Cẩu máy từ mái chèo | |
| 6 | Time-lapse hoàng hôn | |

Clip nào Muse làm tệ, anh ghi lại để em sửa hoặc bỏ luật đó trong `tools/camera.py`.
