# Ngữ pháp máy quay cho kênh POV tiếng Anh

Cập nhật 07/12/2026. Chuyển từ `content/NGU-PHAP-MAY-QUAY-MUSE.md` (nhánh `claude/focused-hypatia-lm855k`). Sổ tay gốc học từ 424 kỹ thuật của melies.co/cinematic-techniques. Code đi kèm: `tools/camera.py`, bộ dựng tập `tools/build.py` tự chèn luật.

> Độ tin cậy của nguồn: khoảng 19 trang đọc trực tiếp trên melies, phần còn lại lấy từ một bản sao trên GitHub. Cả bộ là ngôn ngữ phim nói chung, **chưa thử riêng với Muse**.

## Khác kênh Anh Tư ở đâu

| Mục | Kênh Anh Tư | Kênh POV tiếng Anh |
|---|---|---|
| Ai ở trong hình | Anh Tư nói thẳng vào máy | Không có nhân vật chính. Người xem là "you" |
| Lời | Hội thoại, mỗi clip một người nói | Một giọng đọc, không ai mấp máy môi |
| Hài | Zoom giật, cảnh ăn làm câu chốt | Bỏ. Cái hay nằm ở **sự thật gây bất ngờ** |
| Luật mới | | Trượt ngang, nhìn thẳng từ trên xuống, góc thứ nhất (chỉ thấy tay), lộ tầm vóc |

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
| Chuyển động | Cẩu lên / cẩu xuống | `crane up`, `camera rises` / `crane down` |
| | Bay cao | `aerial`, `drone`, `bird's-eye` |
| | Lùi máy / tiến vào | `pull-back` / `push-in`, `dolly in` |
| | Trượt ngang *(mới)* | `truck`, `lateral`, `slides sideways` |
| | Đi theo sau, Steadicam | `following behind`, `steadicam` |
| | Góc thứ nhất *(mới)* | `first-person`, `your hands` |
| | Nhìn thẳng xuống *(mới)* | `top-down` |
| | Lộ tầm vóc *(mới)* | `scale reveal` |
| | Chuyển nét, góc thấp, định vị | `rack focus`, `low angle`, `establishing` |
| | Time-lapse, đặc tả | `time-lapse`, `insert`, `extreme close-up of` |
| Ánh sáng (một loại) | Golden hour, blue hour | `golden`, `sunset`, `dawn`; `night=True` |
| | Nắng gắt sa mạc *(mới)* | `harsh sun`, `midday` |
| | Đèn dầu, ánh lửa tối, bóng đen, nắng xuyên lá, tia sáng | `oil lamp`, `firelight`, `silhouette`, `dappled`, `shaft` |
| Không khí | Đám đông xa | `far_crowd=True` |
| | Bụi *(mới)*, khói, sương, hơi nước, tàn lửa, mưa | `dust`, `smoke`, `mist`, `steam`, `ember`, `rain` |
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
| Lời đi trước hình 0,3 giây | Câu đọc mở clip sau vào sớm hơn hình, giữ nhịp liền |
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
