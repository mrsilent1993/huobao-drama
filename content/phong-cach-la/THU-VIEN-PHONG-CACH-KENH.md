# Thư viện phong cách của kênh Anh Tư (bản gộp 13/12/2026)

**Cập nhật 16/12/2026:** thư viện lớn 224 phong cách (mã PC001–PC224) lưu tại `phong-cach-la/TAT-CA-PHONG-CACH-VIDEO.md`; bản tóm tắt và đối chiếu với Lam Sơn ở `phong-cach-la/HOC-TU-THU-VIEN-224.md`. Tra hai file này trước khi chọn phong cách mới.

**Mục đích:** trước khi viết bất kỳ kịch bản nào, tra file này để chọn phong cách và kỹ thuật hợp nhất. Mỗi tập (hoặc mỗi tập ngoại truyện) nên khác tập liền trước. Đã gộp từ:
- `nghien-cuu/thu-vien-13-phong-cach-ai-video.md`: 13 phong cách, mã **H01–H13**.
- `phong-cach-la/style-trailer-dai-bang.md`: 11 phong cách, mã **T01–T11**.
- `phong-cach-la/style-ngoai-truyen-nhu-nguyet.md`: 8 phong cách của nx1–nx8.
- `phong-cach-la/phong-cach-bo-sung-dot-2.md`: danh sách anh gửi 13/12, mã **A**, **B**, **C**.

## 0. Luật dùng chung (mọi phong cách)

1. **Lời, giọng, phụ đề không đổi theo phong cách.** Anh Tư luôn giọng Bắc, xưng "em"; mỗi clip một người nói; luật phụ đề như cũ.
2. **Phong cách vẽ thì phải có ảnh mẫu Anh Tư riêng**, đặt tên `anh_tu_<phong-cach>.png`. `useapi_muse.py` tự nhận ra và dặn Muse giữ cả nhân vật lẫn phong cách.
3. **Không ghi tên hãng, studio hay nghệ sĩ trong prompt** (Ghibli, Pixar, Wes Anderson, LEGO…). Tả bằng chất liệu và ánh sáng thay vào đó.
4. **Việt hóa mọi phong cách gốc nước ngoài:**
   - trang phục Lý–Trần, mái cong kiểu Việt, giấy dó, điệp, sơn mài, chàm, nâu;
   - cấm thủy mặc Trung Hoa, mái kiểu Tử Cấm Thành, áo Minh–Thanh, Nhật, Hàn.
5. **Luật nội dung không đổi:** không cờ, không máu, không cảnh chết, không số quân, không trẻ em; người thật chỉ thấy từ xa hoặc từ phía sau; đối phương không nêu tên và được nhìn bằng con mắt cảm thông; nhãn AI trên mọi bài.
6. **Phong cách giả tư liệu** (phim cũ, bản tin, ảnh lưu trữ): luôn có chữ "AI dựng lại" trên hình, để không ai tưởng là tư liệu thật.
7. **Chuỗi chính** (tập lớn) mặc định là cảnh thật điện ảnh. Phong cách vẽ dành cho ngoại truyện, tập đặc biệt, trailer, teaser, ảnh bìa, đoạn mở hay đoạn chuyển cảnh. Chuỗi Mông Cổ 1258 không dùng cảnh siêu thực.

## 1. Bảng chọn nhanh theo loại nội dung

| Loại nội dung | Phong cách nên thử (theo thứ tự) |
|---|---|
| Tập lớn chuỗi sử (trận, cao trào) | Cảnh thật điện ảnh · **A4** dựng cảnh trống rồi ghép người (cảnh cẩu lớn) · **B7** phơi sáng kép (chuyển cảnh) |
| Trailer, teaser chuỗi mới | T01 sơn dầu sử thi · T04 concept art · T02 sơn mài Việt · **A1** cuộn tranh thành thế giới 3D · **A3** tọa độ và ngày giờ · **A13** poster chuyển động |
| Kể lại cả trận hay cả chuỗi (tổng kết) | **B12** tranh thêu biên niên (Việt hóa) · **B23** đường đồng mức bản đồ · sa bàn (nx7) · **B17** tilt-shift |
| Ngoại truyện hài | Phim tài liệu giả (nx2) · **C6** họp báo, bản tin giả · khung đối xứng hài mặt lạnh (nx1, **C11**) · **C5** vật biết nói |
| Ngoại truyện buồn, phía bên kia | Macro phim nghệ thuật (nx4) · T08 màu nước · **B18** phim đen trắng thập niên 40 · **B21** kintsugi (hậu chiến) |
| Huyền tích, thơ, thần | Rối bóng (nx3) · H11 cắt giấy · **B4** sách cổ minh họa (Việt hóa thành sách giấy dó) · **A15** chữ xếp thành hình |
| Làng quê, Tết, chữa lành | Tranh Đông Hồ (nx8) · H10 3D phương Đông · **C2** hoạt hình 2D vẽ tay nền màu nước · **B16** giấy cuộn · **C9** móc len |
| Hành động, rừng núi | FPV (nx5) · cảnh thật tương phản cao |
| Chuyện đồ vật (cái nồi, cái chổi) | H03 đất sét · **C5** vật biết nói · **C7** vỉ nhân vật sưu tầm · **C8** gạch đồ chơi |
| Hook tò mò, bài tương tác | **A3** tọa độ và ngày giờ · **A6** chữ ẩn trong cảnh · **A8** hình mặt người tình cờ · **C14** tư liệu cũ giả (có nhãn) |
| Ảnh bìa, poster tập | **A13** poster chuyển động · **B1** Bauhaus · **B2** in đá màu · **C13** pop art chấm in · **B22** áp phích phun sơn |
| Hậu kỳ, kỹ thuật | **A4** dựng cảnh trống trước · **A7** bản đồ độ sâu và phân lớp · **A10** đổi ánh sáng sau khi tạo · **A12** tách lớp làm parallax |

## 2. Kỹ thuật (không phải phong cách): dùng được ở mọi tập

| Mã | Kỹ thuật | Cách áp vào kênh | Câu mẫu (tiếng Anh) |
|---|---|---|---|
| **A3** | Prompt chỉ có tọa độ và thời điểm | Hook "đoán đây là đâu": khung đầu chỉ có tọa độ và năm, rồi Anh Tư bước vào. Sông Như Nguyệt khoảng 21.19° N, 105.95° E; Đông Bộ Đầu khoảng 21.04° N, 105.85° E; Bạch Đằng khoảng 20.93° N, 106.78° E | `Create a photorealistic image at 21.19° N, 105.95° E, spring 1077, 06:00, vertical 9:16.` Thêm luật kênh: no flags, no text |
| **A4** | Dựng cảnh trống trước, ghép diễn viên sau | (1) tạo clip hoặc ảnh cảnh **không có người**, máy chuyển động đúng ý; (2) đưa cho Seedance hoặc Muse "add the actors": Anh Tư kèm ảnh mẫu. Máy chắc tay, mặt ít trôi | Bước 1: `…the same scene with NO people at all, camera move: …` · Bước 2: `Add Anh Tư (image_2) into this exact shot, keep the camera move identical.` |
| **A7** | Bản đồ độ sâu, phân lớp, pháp tuyến | Tách tiền cảnh, hậu cảnh của ảnh khung đầu để làm parallax hoặc đổi sáng | `Output a depth map of this image in greyscale, pixel-aligned.` |
| **A10** | Đổi ánh sáng sau khi tạo | Một ảnh cảnh dùng được cho bình minh, hoàng hôn, đêm ở nhiều clip, giữ đúng bố cục để cắt khớp hình | `Relight this exact image as blue dawn; keep every object and position identical.` |
| **A12** | Tách ảnh thành lớp trong suốt | Teaser rẻ: ảnh khung đầu chia 3 lớp, dựng parallax bằng ffmpeg, không tốn lượt Muse | `Split this image into foreground, midground, background layers on transparent backgrounds.` |
| **A2** | Dải khung hoạt hình + tiếng | Sticker hay ảnh động Anh Tư cho bình luận và cộng đồng | (dùng khi làm sticker) |
| **A14** | Lộ hậu trường | Clip hài phá bức tường thứ tư: lộ cảnh "đoàn phim" năm 1077 dựng cảnh Như Nguyệt | `Show the behind-the-scenes of how this shot was filmed: crew, lights, set — all in 11th-century Vietnamese style.` |

## 3. Phong cách đợt 2: bản Việt hóa cho kênh

★ là mức hợp với kênh. Mỗi dòng có cách Việt hóa và câu đầu để dán vào prompt.

### Hợp kênh (★★★★–★★★★★)

| Mã | Phong cách | Việt hóa | Câu đầu prompt | ★ |
|---|---|---|---|---|
| A1 | Cuộn tranh thành thế giới 3D | Cuộn tranh lụa vẽ phố chợ Thăng Long thời Lý, máy bay xuyên vào tranh thành thế giới 3D | `A long Vietnamese silk-painted handscroll of Lý-dynasty Thăng Long comes alive as an explorable 3D world; the camera flies into the painting…` | ★★★★★ |
| A3 | Tọa độ và ngày giờ | Xem mục 2 | | ★★★★★ |
| B12 | Thảm thêu biên niên | **Tranh thêu tay Việt** trên vải đũi: chỉ chàm, nâu, đỏ son; hình phẳng, kể trận đánh thành một dải dài; không chữ | `A long hand-embroidered Vietnamese chronicle on raw silk-linen, flat stitched figures in indigo, brown and cinnabar thread, telling the battle as one continuous strip, no lettering…` | ★★★★★ |
| B7 | Phơi sáng kép | Chuyển cảnh: bóng Anh Tư chồng lên dòng sông; bóng tướng chồng lên sa bàn | `Double exposure: the silhouette of [subject] filled with [scene]…` | ★★★★ |
| B4 | Sách cổ minh họa | **Sách giấy dó** viền hoa văn trống đồng, dát vàng nhẹ; bỏ chữ Latin và hình tôn giáo phương Tây | `An illuminated page of an old Vietnamese dó-paper book, bronze-drum pattern borders, light gold leaf, a painted scene of…, no readable text…` | ★★★★ |
| B17 | Tilt-shift mô hình | Đã dùng ở nx7 (sa bàn). Dùng thêm cho cảnh lũy, chợ, làng nhìn từ trên như mô hình | `tilt-shift photo of…, selective focus, miniature effect` | ★★★★ |
| B23 | Đường đồng mức | Bản đồ trận vẽ bằng đường đồng mức; sông núi Như Nguyệt, Chi Lăng nổi lên từng lớp | `Everything drawn as flowing topographic contour lines…` | ★★★★ |
| C6 | Họp báo, bản tin giả | Hài phía bên kia: tướng giặc (không tên) "họp báo" sau khi rút, Anh Tư làm "phóng viên" | `A deadpan press-conference shot in 1077: …` (có nhãn "AI dựng lại, hư cấu") | ★★★★ |
| C14 | Tư liệu cũ giả | Phim đen trắng hạt to khung 4:3 "tìm thấy" năm 1077. **Bắt buộc có chữ "AI dựng lại"** | `Grainy black-and-white archival film look, 4:3 inside 9:16, scratches…` | ★★★★ (cẩn thận) |
| A15 | Chữ xếp thành hình | "Nam quốc sơn hà" bằng **chữ Quốc ngữ** xếp thành rồng hay sông; tự soát lại từng dấu | `Black-on-white typographic illustration: the Vietnamese phrase "…" forms a…` | ★★★★ (soát chữ) |
| C11 | Khung đối xứng | Đã dùng ở nx1. Màu dịu, ánh sáng phẳng, hài mặt lạnh | `perfectly symmetrical composition, muted pastel palette, flat frontal lighting, deadpan` | ★★★★ |
| C2 | Hoạt hình 2D vẽ tay | Làng quê Việt, nền màu nước, gió nhẹ. **Không ghi tên studio** | `Hand-drawn 2D animation, hand-painted watercolor backgrounds, gentle wind…` | ★★★★ |
| C15 | Mực trong nước | Chuyển cảnh, mở tập: mực chàm loang trong nước thành bản đồ sông | `Slow-motion indigo ink dropping into water, swirling into the shape of…` | ★★★★ |
| A13 | Poster chuyển động | Poster tập mới, bìa chuỗi | `Animate this poster: keep the layout, …` | ★★★★ |
| B21 | Kintsugi | Hậu chiến: cái nồi vỡ hàn lại bằng đồng vàng. Hợp mô-típ cái nồi | `Deliberate cracks traced with luminous gold seams…` | ★★★★ |
| B2 | In đá màu thế kỷ 19 | Bản đồ cổ, poster sử | `Chromolithograph of…, rich flat colors, decorative borders` | ★★★ |
| B18 | Phim đen trắng thập niên 40 | Đêm gác, chuyện bí ẩn | `monochrome, high contrast, dramatic window-slat shadows` | ★★★ |
| B16 | Giấy cuộn | Ảnh bìa chữa lành, Tết | `paper quilling art of…` | ★★★ |
| C7 | Vỉ nhân vật sưu tầm | Ảnh hài: "Anh Tư bản sưu tầm" kèm khiên, giáo, cái nồi | `collectible action figure of Anh Tư sealed in a clear blister pack, accessories: rattan shield, spear, dented bronze pot…` | ★★★ |
| C8 | Gạch đồ chơi | Trận đánh bằng gạch đồ chơi cho tập tổng kết vui. **Không ghi tên hãng** | `built entirely from toy building bricks, visible studs…` | ★★★ |
| C5 | Vật biết nói | Cái nồi, cái chổi, cái cọc than thở với người xem (kể bằng lời Anh Tư, vật chỉ biểu cảm, vẫn một người nói mỗi clip) | `Photorealistic [object] with a subtle anthropomorphic face…` | ★★★ |
| A6, A8 | Chữ ẩn, hình mặt tình cờ | Ảnh đố cho cộng đồng: tên tập giấu trong mái nhà, bóng người | | ★★★ |
| A14 | Lộ hậu trường | Xem mục 2 | | ★★★ |
| C9 | Móc len | Quà, chữa lành, nhân vật mềm | `handmade crochet amigurumi…` | ★★★ |
| B1 | Bauhaus | Poster chữ | | ★★ |
| C13 | Pop art chấm in | Bìa hài | | ★★ |
| B22 | Áp phích thriller phun sơn | Poster trailer chuỗi trận đêm | | ★★ |
| B14 | Chữ ký tự, chấm dither | Ảnh kỹ thuật, ít dùng | | ★★ |
| C4, B10, A5, A11 | Không gian trống, giấc mơ lạ, phối cảnh vỡ | Chỉ cho "giấc mơ của Anh Tư" ở ngoại truyện. **Không dùng trong chuỗi chính** | | ★★ |

### Không dùng cho kênh

| Mã | Lý do |
|---|---|
| B26 Đôn Hoàng, B27 Tống cực giản, A5 dreamcore Trung Hoa | Dễ làm kênh trông như phim Trung Quốc |
| C1 sinh vật lai kiểu Ý, C10 sàn diễn thời trang, C12 thành phố tương lai xanh | Lệch không khí kênh sử |
| B5, B6, B11, B15, B19, B20, B25, B8, B9, C3 | Hợp kênh khác. Riêng C3 (3D kiểu phim gia đình) đã có H10 3D phương Đông thay thế |
| B3, B24 | Hoa văn dân tộc nước ngoài. Muốn dùng thì thay bằng hoa văn thổ cẩm Việt (Thái, H'Mông) |

Các phong cách còn lại trong danh sách (Baroque, Art Deco, Ukiyo-e, Gyotaku, Shibori, Pop-up Book, Tarot…): chỉ dùng khi một tập cần đúng chất liệu đó, và phải Việt hóa theo mục 0.

**Ghi chú:** Pop-up Book (sách bật hình) và Cross-Stitching (thêu chữ thập) có thể Việt hóa hay cho ngoại truyện thiếu nhi, nhưng kênh cấm trẻ em xuất hiện, nên chỉ dùng chất liệu, không dùng nhân vật trẻ em.

## 4. Đã dùng ở đâu (để không lặp)

| Phong cách hay kỹ thuật | Đã dùng |
|---|---|
| Sơn dầu sử thi T01 | Trailer Mông Cổ "Đại bàng" |
| Đất sét H03 | "Cái nồi nghìn năm" |
| Mực trên giấy dó, khung đối xứng | nx1 |
| Phim tài liệu giả | nx2 |
| Rối bóng | nx3 |
| Macro phim nghệ thuật | nx4 |
| FPV | nx5, Một vòng Thăng Long |
| 3D phương Đông H10 | nx6 |
| Sa bàn, tilt-shift | nx7 |
| Đông Hồ | nx8 |
| Cảnh thật điện ảnh, cẩu lên kết | Mọi tập lớn Như Nguyệt và Mông Cổ |

Mỗi lần dùng một phong cách mới, ghi thêm một dòng vào bảng này.
