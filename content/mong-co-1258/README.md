# Mông Cổ lần 1 · 1258: khung 20 tập (anh duyệt 09/12/2026)

**Lịch:** 20/12 → 29/12/2026 (lịch mới anh chốt 14/12), mỗi ngày 2 tập: tập nhỏ 12h (4 clip, khoảng 40 giây) và tập chính 19h (8 clip, khoảng 78 giây).
- Tập cuối "Đông Bộ Đầu" đăng thứ Ba 29/12/2026. Lịch cũ (31/1/2027) trùng ngày 24 tháng Chạp âm lịch; lịch mới không còn trùng, nội dung tập không đổi.
- **3 video 30 giây quảng bá** (time-lapse máy khóa): "Thăng Long bỏ trống", "Chín ngày trong thành trống", "Đông Bộ Đầu rạng sáng". Ngày đăng chờ anh chốt (lịch cũ 15, 18, 21/1 không còn dùng).

**Khác tập lẻ cũ** `tran-danh-noi-tieng/tap-1` (Anh Tư chèo thuyền đưa vua, nghe câu của Trần Thủ Độ): loạt mới không để Anh Tư chèo thuyền vua. Câu "đầu thần chưa rơi" đặt cạnh câu "nhập Tống" của Trần Nhật Hiệu, thành một cặp hai câu trả lời.

**Đã dựng:** qb1, qb2, qb3 (video 30 giây quảng bá), n1, c1 (09/12); n2, c2 (09/12); n3, c3 (09/12); n4, c4 (09/12); n5, c5 (09/12); n6, c6 viết tay theo khung mới (12/12); n7–n10, c7–c10 viết tay (13/12): **xong cả loạt**. **Làm lại theo `BANG-KE-LAM-LAI.md` (13/12):** n1, c1, n2, c2 bản 2 viết tay (từ tập 2 không phụ đề, không câu cuối); n3–n6, c3–c6 bản 2 (14/12); n7–n10, c7–c10 bản 2 (14/12; c10 là bản 4, giữ trận của bản 3). **Cả loạt đã làm lại xong.** ⚠️ `_mong_co.py` chạy không tham số nay tự bỏ qua n1–n6, c1–c6 (danh sách `BAN_2`); đừng gọi đích danh các tập này, sẽ ghi đè bản 2 bằng bản cũ. Bộ sinh `_mong_co.py` (`python3 _mong_co.py [qb1 c1 …]`), gói `../xuat/mong-co-1258.zip`. Kiểm tra phụ đề: `python3 ../tools/chk_tc.py`.

> **Cập nhật 12/12/2026:** áp dụng nghiên cứu kỹ thuật quay, xem `AP-DUNG-KY-THUAT-QUAY.md`.
> - c6–c10 viết **6 clip**, có xương sống nghịch lý, **bỏ time-lapse**.
> - Cắt cứng 3–4 giây, ảnh mẫu 6 góc, dòng Style mới.
> - c1–c5 có thêm bản 40 giây cho Facebook.
> - Các mục bên dưới nói "8 clip" và "⏱" là khung cũ, chỉ còn đúng cho c1–c5.

## Luật riêng của loạt

- **Người thật:**
  - Vua Trần Thái Tông chỉ ở xa, mờ.
  - Thái tử Trần Hoảng (khoảng 17 tuổi, người lớn) ở xa.
  - Trần Thủ Độ, Trần Nhật Hiệu, Lê Phụ Trần chỉ quay từ phía sau.
  - Tướng Mông Cổ Ngột Lương Hợp Thai chỉ quay từ phía sau, ở xa.
- **Lính Mông Cổ** không tên, dựng tôn trọng: người lính xa nhà, ngựa gầy, đói.
  - Không nêu số quân, số người chết.
  - Không có cảnh sứ giả chết: sử chép có một sứ Mông Cổ chết trong ngục, video không nói.
- **Trang phục:**
  - **Quân Trần:** búi tóc, răng đen, chân đất, áo vải nâu và chàm, khiên mây, giáo, nỏ; không mũ sắt.
  - **Quân Mông Cổ:** áo dài vạt chéo (deel) màu nâu, xám, viền lông, mũ lông, giáp vảy da, cung sừng, ngựa thấp bờm dày.
  - Không xăm chữ "Sát Thát" (chuyện năm 1285, không phải 1258).
- **Chữ chú thích phe:** ô chàm là quân Trần, ô đỏ sẫm là quân Mông Cổ (dùng lại mã `ly`/`tong` của `tiktok.py`).
- Không cờ, không máu, không trẻ em. Cảnh trận theo luật an toàn (AN_TOAN).
- **Mỗi tập chính có đúng một clip time-lapse máy khóa** (đánh dấu ⏱ ở bảng dưới), còn lại theo `NGU-PHAP-MAY-QUAY-MUSE.md`.

## Chuẩn hoành tráng cho mọi tập chính (anh dặn 09/12)

**Luật bắt buộc, áp cho cả 10 tập chính** (bật `may_quay` cho cả loạt ngay từ c1):
1. **Clip 1 luôn là cảnh lớn**: bay cao, cẩu máy hoặc time-lapse. Không mở bằng cảnh nói chuyện.
2. **Ít nhất 4 trên 8 clip là cảnh lớn.** Có 1 clip time-lapse máy khóa (⏱), và ít nhất 1 cú cẩu máy có vật mốc ở tiền cảnh.
3. **Hoành tráng bằng tầm vóc, không bằng đám đông gần:**
   - Người nhỏ trong cảnh rộng; đám đông ở xa, mờ trong sương, khói, bụi.
   - Tối đa 3 người rõ mặt mỗi clip.
4. **Mỗi clip một công thức:** 1 cỡ cảnh, 1 chuyển động, 1 góc máy, 1 kiểu ánh sáng. Thứ gì cũng phải có nguồn (khói từ lửa, tia sáng từ cửa).
5. **Clip cuối kết bằng cẩu lên lộ toàn cảnh**, Anh Tư tí hon trong đó (như c3 và c5 Như Nguyệt bản mới).
6. **Ánh sáng đẹp nhất có thể:** cảnh lớn đặt vào giờ vàng, giờ xanh hoặc rạng sáng có sương. Không có nắng trưa gắt.
7. **Clip lời thoại vẫn có chiều sâu:** tiền cảnh, trung cảnh và hậu cảnh đều có việc đang xảy ra.

**Cảnh lớn của từng tập:**

| Tập | Cảnh lớn chính (kỹ thuật) | Cảnh lớn phụ |
|---|---|---|
| c1 Sứ giả không về | Đoàn sứ Mông Cổ cưỡi ngựa qua cổng thành Thăng Long lúc rạng sáng, **cẩu lên** lộ cả kinh thành trong sương | Điện triều: vua xa mờ, tia nắng xuyên cửa, **bố cục cân đối** |
| c2 Sửa khí giới | ⏱ Bến sông Thăng Long thuyền tụ kín, lò rèn đỏ lửa ngày đêm | **Bay cao** trên đoàn quân ra biên giới như sợi chỉ qua núi |
| c3 Từ thượng nguồn | ⏱ Đoàn ngựa Mông Cổ lần xuống thung lũng sông Thao | **Góc thấp, bóng đen**: kỵ binh trên đỉnh đèo, trời vàng phía sau |
| c4 Bình Lệ Nguyên | **Cẩu lên sau hàng voi chiến** lộ hai trận tuyến trong bụi vàng (trận chỉ nghe tiếng) | **Nhìn thẳng từ trên cao**: hàng voi quay đầu như sóng vỡ (không ai ngã) |
| c5 Lê Phụ Trần | **Nhìn thẳng từ trên cao**: thuyền vua rời bến, vệt tên xa như mưa, không ai trúng | **Cẩu xuống** từ mặt sông mưa đến thuyền nhỏ đi trong đêm |
| c6 Thăng Long bỏ trống | ⏱ Phố đông → dân dọn đi → thành trống (khuôn video thắng) | **Bay cao** trên đoàn thuyền dân xuôi sông Hồng lúc hoàng hôn |
| c7 Hai câu trả lời | ⏱ Bến Thiên Mạc, thuyền các nơi tụ về | **Cẩu lên** từ mặt nước có hai chữ đang tan, lộ cả đoàn thuyền vua giữa dòng lúc giờ xanh |
| c8 Chín ngày thành trống | ⏱ Khói bếp trại Mông Cổ thưa dần trong thành trống | **Đẩy máy chậm** dọc phố vắng: cửa mở, gió lùa, một con ngựa gầy đứng giữa đường |
| c9 Đêm trước Đông Bộ Đầu | ⏱ Sông Hồng từ đêm tối → giờ xanh → rạng sáng, thuyền áp dần vào bến | **Bóng đen**: hàng người chèo trên nền trời giờ xanh, mái chèo nhấc lên đều |
| c10 Đông Bộ Đầu | **Cẩu lên từ mũi thuyền** lúc mặt trời mọc, lộ hàng trăm thuyền đổ vào bến (trận chỉ nghe tiếng) | ⏱ Kết: khói bếp nhà dân nhóm lại từng nhà (trước–sau với c6), cẩu lên, Anh Tư tí hon |

**Tập nhỏ** giữ kiểu đi và nói liền mạch, nhưng có một clip cảnh lớn khi hợp: n3 thảo nguyên trong ký ức (bay cao), n6 dòng người rời kinh (cẩu lên), n9 thuyền đưa tin trên sông đêm (bay cao, giờ xanh).

## 20 tập

| Ngày | 12h · tập nhỏ | 19h · tập chính | ⏱ Clip time-lapse của tập chính |
|---|---|---|---|
| 20/12 | **n1 · Anh Tư lính nhà Trần**: búi tóc, nhuộm răng, "đổi triều rồi mà em vẫn đi lính" | **c1 · Sứ giả không về**: sứ Mông Cổ đến đòi thần phục, triều Trần giam sứ; Anh Tư được giao canh ngục. Hook: `Sứ giặc đến đòi hàng… / vua sai giam lại` | Trước cổng ngục: ngày đêm trôi, lính gác thay ca, Anh Tư ngủ gật rồi bị đánh thức |
| 21/12 | **n2 · Kỵ binh trâu**: giặc mỗi người mấy con ngựa, đồn mình có một con trâu; Anh Tư cưỡi trâu luyện kỵ binh, trâu nằm xuống vũng bùn | **c2 · Sửa khí giới cả nước**: chiếu vua sửa vũ khí, đóng thuyền, quân ra biên giới. Hook: `Cả nước / mài giáo một lúc` | Bến sông Thăng Long: thuyền tụ dần kín bến, lò rèn đỏ lửa ngày đêm |
| 22/12 | **n3 · Lính Mông Cổ xa nhà**: một người lính Mông Cổ không tên, xa thảo nguyên, rét ẩm phương nam (dựng thông cảm) | **c3 · Từ thượng nguồn sông Thao**: quân Mông Cổ từ Vân Nam theo sông Thao xuống, trong quân có lính Đại Lý (mức B). Hook: `Họ không đến từ phía bắc / mà từ thượng nguồn` | Thung lũng sông Thao từ trên cao: đoàn ngựa như sợi chỉ lần xuống qua nhiều ngày |
| 23/12 | **n4 · Voi chiến nhà Trần**: Anh Tư chăm voi, "voi to hơn ngựa giặc, chỉ sợ… voi sợ" (gài cho c4) | **c4 · Bình Lệ Nguyên**: vua Trần Thái Tông thân chinh (ở xa), quân Mông Cổ bắn voi, voi quay đầu, trận vỡ (mức B, theo *Nguyên sử*). Hook: `Vua đích thân ra trận / và… voi quay đầu` | — (cảnh trận an toàn, cẩu máy lên sau hàng voi) |
| 24/12 | **n5 · Lui về Phù Lỗ**: đoàn quân lui qua cầu Phù Lỗ trong đêm mưa, Anh Tư "lui có trật tự… trừ em" | **c5 · Lê Phụ Trần cứu vua**: giữa trận, Lê Phụ Trần lấy ván che tên, đưa vua xuống thuyền (mức A). Hook: `Tên bay như mưa / một người lấy ván che vua` | — (nhìn thẳng từ trên cao: thuyền vua rời bến, mưa tên chỉ là vệt xa, không ai trúng) |
| 25/12 | **n6 · Dân rời kinh thành**: Anh Tư khuân đồ giúp một bà cụ, "bà mang nồi, em mang… cả cái chạn" | **c6 · Thăng Long bỏ trống**: triều đình và dân rời kinh, để lại thành trống. Hook: `Giặc vào kinh thành / không gặp một ai` | **Thăng Long từ trên cao: phố đông → dân dọn đi → thành trống không** (khuôn video thắng) |
| 26/12 | **n7 · Ăn gì trên thuyền chạy giặc**: cơm nắm, cá khô, "chạy giặc mà em béo lên" | **c7 · Hai câu trả lời**: vua hỏi kế. Trần Nhật Hiệu chấm nước viết hai chữ "nhập Tống"; Trần Thủ Độ: "đầu thần chưa rơi xuống đất, xin bệ hạ đừng lo" (mức A). Hook: `Một người bảo sang Tống / một người bảo đừng lo` | Bến Thiên Mạc: ngày đêm trôi, thuyền vua neo giữa dòng, thuyền các nơi tụ về |
| 27/12 | **n8 · Ngựa gầy**: quân Mông Cổ trong thành trống thiếu cỏ, thiếu lương (dựng thông cảm); Anh Tư "bên kia ngựa gầy, bên này em cũng gầy" | **c8 · Chín ngày trong thành trống**: quân Mông Cổ ở Thăng Long khoảng chín ngày, thấy sứ giả bị trói (không nói chuyện sứ chết), đói, mỏi. Hook: `Chiếm được kinh thành… / mà không có gì ăn` | **Thành trống từ trên cao: khói bếp trại Mông Cổ thưa dần, ngựa đứng im, lá rụng** |
| 28/12 | **n9 · Người đưa tin**: một người dân chèo thuyền đêm báo tin giặc mỏi (hư cấu, dựng trang trọng) | **c9 · Đêm trước Đông Bộ Đầu**: thuyền quân Trần lặng lẽ ngược sông về kinh, vua và Thái tử cùng đi (ở xa). Hook: `Đêm 23 tháng Chạp / thuyền đi không một tiếng` | Khúc sông Hồng: đêm tối → giờ xanh → rạng sáng, thuyền áp dần vào bến |
| 29/12 | **n10 · "Giặc Phật"**: dân gọi quân Mông Cổ rút về là "giặc Phật" vì không cướp phá (mức A/B); Anh Tư "giặc hiền mà em vẫn chạy nhanh" | **c10 · Đông Bộ Đầu**: rạng sáng 24 tháng Chạp, thuyền Trần đánh vào Đông Bộ Đầu, quân Mông Cổ rút; ở Quy Hóa bị dân binh (Hà Bổng) chặn (mức A). Hook: `Đánh trận / mà về kịp / ăn Tết` | **Bản 2 (13/12): 8 clip, có giao tranh** không máu, không ai chết: đổ bộ, mưa tên, kỵ binh xông vào bức tường khiên (cẩu lên quay chậm), cai đội hét giữa trận, quân Mông Cổ rút, Quy Hóa, bà cụ trả nồi, cẩu lên chợ Tết |

**Mạch hài Anh Tư cả loạt:**
- Gài ở n1: Anh Tư tự hào "em lính lâu năm nhất kênh".
- Trả ở c10: thắng xong, dân đón về kinh; cai đội bảo "sắp Tết, ra chợ mua lá dong". Câu này nối sang chuỗi Tết và Lam Sơn.
- Kho câu hài đã dùng gần hết; loạt này viết câu mới, duyệt từng tập rồi thêm vào kho.

## Nguồn và mức độ (đối chiếu trước khi quay)

| Việc | Mức | Ghi chú |
|---|---|---|
| Sứ Mông Cổ đến (1257), triều Trần giam sứ | A | *Toàn thư*; video không nói chuyện sứ chết |
| Chiếu sửa khí giới, quân ra biên giới (mùa thu 1257) | A | |
| Ngột Lương Hợp Thai từ Vân Nam theo sông Thao; trong quân có lính Đại Lý | A / B | *Nguyên sử*; con số quân các sách khác nhau, không nêu |
| Trận Bình Lệ Nguyên, vua thân chinh, quân lui | A | |
| Chuyện voi bị bắn quay đầu | B | Theo *Nguyên sử*; ghi "sử Mông Nguyên chép" |
| Lê Phụ Trần che vua, đưa xuống thuyền | A | *Toàn thư* |
| Bỏ trống Thăng Long, lui về Thiên Mạc | A | |
| Trần Nhật Hiệu viết "nhập Tống"; Trần Thủ Độ "đầu thần chưa rơi xuống đất…" | A | *Toàn thư*; dựng trang trọng, Nhật Hiệu không bị chế giễu |
| Quân Mông Cổ ở Thăng Long khoảng chín ngày | A / B | Các sách ghi khác nhau |
| Đông Bộ Đầu ngày 24 tháng Chạp năm Đinh Tỵ (đầu 1258), vua và Thái tử cùng đi | A | |
| Hà Bổng chặn quân rút ở Quy Hóa; dân gọi "giặc Phật" | A / B | *Toàn thư* |
| Lịch cũ trùng 24 tháng Chạp (31/1/2027); lịch mới 20–29/12/2026 không còn trùng | — | Đã ghi chú |

**Không làm:** cái chết của sứ giả, số quân, số người chết, chuyện tàn sát (có sách chép quân Mông Cổ tàn phá kinh thành, nhưng loạt này không đưa lên hình).
