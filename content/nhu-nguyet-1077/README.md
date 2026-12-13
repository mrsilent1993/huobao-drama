# Loạt "Như Nguyệt 1075–1077"

Kháng chiến chống Tống thời Lý qua mắt Anh Tư: đánh sang đất Tống trước (Khâm Châu, Liêm Châu, Ung Châu), về giữ phòng tuyến sông Như Nguyệt, bài thơ Nam quốc sơn hà (truyền tụng), giảng hòa.

**Từ 03/12 cả loạt chạy theo lịch 10 ngày, mỗi ngày 2 tập** (tập nhỏ 12h trưa, tập chính 19h tối), xếp đúng dòng thời gian: từ chuyện Tống cấm chợ biên giới (1074) đến định biên giới (1084). Trước đó (02/12) anh đã quyết định rút ngắn sau khi chuỗi Bạch Đằng dài 1,5–3 phút ít view.

- **Tập chính** (`c1`–`c10`): **6–8 clip, 50–80 giây**, đăng **19h**, phong cách trailer bản 8: xen cảnh triều Tống tranh cãi với phía nhà Lý, chỗ nối hai phía cắt thẳng; ngày nắng vàng bụi, đêm ánh đuốc; cảnh lớn quay chậm. Nội dung ở `_tap_chinh.py` (bảng `NOI_DUNG` chọn clip từ bản đầy đủ cũ hoặc viết mới; c5, c6 viết mới; c7–c10 là c5–c8 cũ). Chạy `python3 _tap_chinh.py`.
  - Dàn nhân vật triều Tống cố định, không tên, hư cấu: quan chủ chiến, quan trẻ chủ chiến (áo đỏ sẫm, bên trái), quan chủ hòa (áo lục, bên phải), lão thần (áo xám, cuối bàn); ngai vua trống sau rèm. Phụ đề người triều Tống có tên vai ở dòng đầu.
  - Mỗi tập có đủ: một câu mở gây tò mò, một câu đùa của Anh Tư, một nhịp đảo chiều, câu cuối dẫn sang tập sau.
- **Tập nhỏ** (`n1`–`n10`): 4 clip, khoảng 39 giây, đăng **12h**, mỗi tập một chi tiết nhỏ của đúng ngày ấy. Sửa trong `_nguon.py`, chạy `python3 _nguon.py`. Tướng Tống là người thật (Quách Quỳ, Triệu Tiết) chỉ quay từ phía sau; lính hầu Tống là nhân vật hư cấu, dựng thông cảm.
- **Trailer nhịp nhanh** (`_trailer_nhanh.py`, 04/12): 5 clip Muse; clip 1–4 mỗi clip hai nửa 5 giây cắt đôi xếp xen kẽ, clip 5 riêng cho câu "Nam quốc sơn hà, Nam đế cư" (hướng dẫn thanh điệu từng âm tiết), khoảng 40 giây, một giọng Lý Thường Kiệt ngoài hình.
- **Trailer "Thiên mệnh"** (`_trailer_thien_menh.py`, 6 clip, khoảng 33 giây, 03/12): theo khung trailer "Mandate of Heaven" anh gửi: ngả xám lạnh, hai màu nổi đỏ thẫm (Tống) và chàm (Lý), không lời thoại, giọng nữ ngân không lời; câu trích và tựa chèn hậu kỳ.
- **Trailer 30 giây, dồn dập** (`_trailer_30.py`, 7 clip, mỗi clip chỉ lấy 4-6 giây đầu, cắt thẳng; dựng bằng `tiktok.py --chi tiktok`): **bản chính**, đăng ngày 0, ghim đầu trang.
- **Trailer 60 giây** (`_trailer_60.py`, 6 clip, 03/12): bản dự phòng (YouTube); mạch "ba đường / đường thứ tư", vua xa mờ trên ngai, có nhịp cười Anh Tư. Trailer ngắn 40 giây (`_trailer_ngan.py`) và trailer đầy đủ 1 phút 57 giây (`_trailer.py`) là bản cũ (ngai vua còn trống), chỉ giữ để tham khảo.
- **03/12: bỏ nhân vật Mít, viết lại mọi câu Anh Tư cho hài hơn** (mỗi câu một cú chốt, Anh Tư đi một mình, nói thẳng với người xem). Bảng sửa: `SUA_HAI` trong `_tap_chinh.py` và `_nguon.py`.
- **Tập đặc biệt (03/12, anh đặt): "Công thành Khâm Châu, Liêm Châu"** (`_tap_dac_biet.py`, 6 clip, 58 giây, thuần cảnh lớn): hạm đội ra khỏi sương → đổ bộ → cổng Khâm Châu → thủy bộ cùng tiến → đêm công thành Liêm Châu → rạng sáng trên mặt thành. Đăng tùy chọn, gợi ý tối ngày 2. Chạy `python3 _tap_dac_biet.py`.
- Bỏ 3 tập nhỏ cũ: "Thang mây là gì?", "Lính gác hai bờ", "Bài thơ ai viết?" (nội dung soát nguồn bài thơ vẫn nằm trong mô tả tập "Nam quốc sơn hà").

## Lịch đăng: ngày 0 trailer, rồi 10 ngày

| Ngày | 12h trưa · tập nhỏ (4 clip, 0:39) | 19h tối · tập chính |
|---|---|---|
| 0 | (không đăng) | **Trailer ngắn "Như Nguyệt 1077"** (0:40) |
| 1 | n1 · Chợ biên giới đóng cửa (1074) | c1 · Ngồi yên đợi giặc? (7 clip, 1:08) |
| 2 | n2 · Học bơi trước khi ra biển | c2 · Khâm Châu, Liêm Châu (7 clip, 1:09) |
| 3 | n3 · Dán bố cáo làng Tống | c3 · 42 ngày vây Ung Châu (8 clip, 1:19) |
| 4 | n4 · Canh cả hai đầu | c4 · Ba mặt giáp công (8 clip, 1:18) |
| 5 | n5 · Hai tướng Tống bất hòa | c5 · Thủy chiến Đông Kênh (8 clip, 1:18) |
| 6 | n6 · Nuôi voi chiến | c6 · Chi Lăng, đường đến sông (8 clip, 1:18) |
| 7 | n7 · Nhặt đá giặc ném | c7 · Đêm quân Tống vượt sông (8 clip, 1:18) |
| 8 | n8 · Ai bàn đánh sẽ chém! | c8 · Nam quốc sơn hà (8 clip, 1:18) |
| 9 | n9 · Khói bếp bên kia sông | c9 · Đêm vượt sông tập kích (8 clip, 1:19) |
| 10 | n10 · Thái úy gần sáu mươi tuổi | c10 · Giảng hòa (8 clip, 1:18, khép loạt) |

| Tập chính | Mạch |
|---|---|
| c1 · Ngồi yên đợi giặc? | Quan trẻ Tống cười "chạy lên núi" → Anh Tư nói đúng câu ấy → Lý Thường Kiệt "ngồi yên đợi giặc…" → hạm đội ra khơi → say sóng → "đường thứ tư: đường biển" |
| c2 · Khâm Châu, Liêm Châu | Đổ bộ lúc chưa sáng → Anh Tư ngâm nước → thành bị chiếm → triều Tống đọc bố cáo, "đối thủ này không tầm thường" → Liêm Châu thất thủ → "chuẩn bị đánh lâu" |
| c3 · 42 ngày vây Ung Châu | **Làm lại 07/12, bản hoành tráng theo ngữ pháp máy quay mới**, hook "Không trèo được tường… thì đắp một quả đồi". Cẩu máy hạ từ toàn cảnh vây thành xuống chân tường ("đắp đến khi em cao bằng nó") → triều Tống "cứ để chúng vây cho mỏi tay" (chuyển nét) → nhìn thẳng từ trên cao, time-lapse hàng vạn bao đất → bếp lửa "tay vẫn gánh" → ải Côn Lôn: bay cao, quân Lý bóng đen trên núi → ngày 42: cẩu lên từ sau hàng trống, tường khiên tràn lên ụ đất, không ai ngã → lão thần "còn gọi họ là nước nhỏ?" → "cao bằng thành rồi… mai gánh xuống", cẩu lên lộ cả trận vây. Có chữ chú thích phe |
| c4 · Ba mặt giáp công | Quan chủ chiến vẽ ba mũi tên: bắc đại quân Tống, nam Chiêm Thành, Chân Lạp → quan chủ hòa "nhận lời thì dễ, đem quân đi thật mới khó" → tin về điện triều Lý → ba châu phía nam đã có dân vào ở → Anh Tư "lần đầu thấy mình quan trọng" → dồn sức về sông Như Nguyệt → phía nam không thấy quân đến → "em lại thấy mình không quan trọng, đi cắm tre" |
| c5 · Thủy chiến Đông Kênh | **Làm lại 09/12, bản hoành tráng:** bay cao trên hạm đội Tống như bản đồ → triều Tống (kéo nét vào ngón tay trên cửa sông hẹp) → cẩu lên từ sau mặt trống thuyền Lý giữa đảo đá vôi → nhìn thẳng từ trên cao: thuyền Lý như đàn cá, thuyền Tống mắc kẹt → time-lapse máy khóa: thuyền Tống quay ra biển → Anh Tư "bơi như trâu" (zoom giật) → cai đội "cắm thêm tre", cẩu lên lộ cả phòng tuyến. Có chữ chú thích phe |
| n5 · Hai tướng Tống bất hòa | **Làm lại 09/12:** time-lapse máy khóa trại Tống lan kín bờ bắc, sông về phía biển vẫn trống → cẩu lên sau lưng hai tướng trên chòi gỗ "không có thuyền, không qua được sông" → lính hầu cầm đèn dầu đi giữa hai lều → Anh Tư "bên kia ngóng thuyền, bên này em ngóng cơm", cẩu lên lộ cả hai bờ. Có chữ chú thích phe |
| c6 · Chi Lăng, đường đến sông | (bản 2, luật cảnh trận an toàn) Đại quân Tống như vệt đen qua đèo trong sương → "đi chậm mà chắc" → máy sau lưng voi đứng yên ở ải Quyết Lý, đất rung, voi rống → quan quân Tống đặt tay lên vai lính trẻ "giữ hàng" → Chi Lăng kể trên sa bàn → Anh Tư tự đấm mình ngất, cai đội "thằng ngốc nhất đội" → bên kia sông đại quân Tống dừng lại |
| c7 · Đêm quân Tống vượt sông | (luật cảnh trận an toàn) Bóng máy bắn đá bên kia sông, đá rơi tõm xuống nước → Anh Tư "đá to bằng cái nồi… chỉ thiếu cơm" → quan quân Tống "thuyền không tới thì kết bè" → đêm, bè lướt qua sát mặt nước → cai đội "giặc lên bờ rồi!" (giao chiến ngoài khung) → rào tre bị phá, bóng quân Tống qua chỗ vỡ trong khói → từ đồi cao, Lý Thường Kiệt (chỉ thấy sau lưng) nhìn hai cánh đuốc quân Lý khép lại, lửa quân Tống lui về bờ bắc → sáng hôm sau Anh Tư cắm lại cọc: "giặc nhổ mười cây, em cắm bốn mươi" |
| n7 · Nhặt đá giặc ném | (đi và nói liên tục) Cai đội dúi sọt → "đá to bằng cái cối, định về xây chuồng lợn" → hài #1 "đáng sợ là nhặt hết trước bữa cơm" → hài #4 "vở chèo, vai người gánh đạo cụ", đổ cả sọt lấp chỗ lũy hở |
| c8 · Nam quốc sơn hà | (làm lại 06/12, hoành tráng) Từ trên cao: biển lửa trại Tống bờ bắc, dải đuốc mảnh dọc lũy bờ nam → Anh Tư trên lũy "trong đền bên sông có tiếng đọc thơ", máy rút lộ cả phòng tuyến → đền cổ dưới cây đa, hàng trăm lính quỳ (theo truyền tụng) → bốn câu thơ: cả phòng tuyến đứng dậy, sóng đuốc, trống trận; bên kia lính Tống quay đầu lắng nghe → "nổi da gà… nguyên một chuồng gà" → lão thần Tống trong mưa "họ không lùi" → rạng sáng, Anh Tư cắm cọc giảng nghĩa, máy cẩu lộ hàng nghìn người cắm tre. Có chữ chú thích phe |
| n8 · Ai bàn đánh sẽ chém! | (đi và nói liên tục) Anh Tư gánh tre dọc lũy: bên kia im như tờ → nghe đồn Quách Quỳ ra lệnh "ai bàn đánh sẽ chém" → hài #8 "mỗi sáng hai lựa chọn… cai đội chọn hộ" → "em vừa bàn nghỉ… được thưởng thêm hai bó tre". Có chữ chú thích phe |
| c9 · Đêm vượt sông tập kích | (làm lại 06/12, cảnh trận an toàn, rõ hai phe) Hài #12 "con gì đi về đêm… quân ta: đêm nay tập kích" → quan đọc tấu: lương cạn, có dịch → trên thuyền "im phăng phắc trừ tim em", máy rút lộ hàng chục thuyền → từ trên cao hàng trăm thuyền vượt sông dưới trăng, tướng đứng mũi thuyền (chỉ thấy sau lưng) → trại Tống rối loạn: kho cỏ cháy xa, ngựa sổng, không ai ngã → Anh Tư suýt dắt ngựa về cày → quan chủ chiến "phải làm sao?" → hài #16 rạng sáng lỡ thuyền "quay đầu thấy cả sông… bơi như trâu". Có chữ chú thích phe |
| n9 · Khói bếp bên kia sông | (đi và nói liên tục) Anh Tư ăn nắm cơm dọc lũy rạng sáng: đếm khói bếp "hai mươi còn mười hai… chẳng vui gì" → bên ấy thiếu lương, nắng ẩm, lính ốm → hài #13 "lớn lên nhờ những lần hết cơm, Ung Châu là lần thứ ba" → "đói thì ai cũng như ai… nuốt không trôi". Có chữ chú thích phe |
| c10 · Giảng hòa | (làm lại 06/12, tập cuối, hoành tráng, rõ hai phe) Từ trên cao: một con thuyền sứ giả nhà Lý vượt sông giữa hai đạo quân im lặng, quan Tống xuống bến đón → cai đội: "đang thắng sao lại hòa? Giặc cùng đường thì nó liều, mở cho nó một đường về" → lão thần Tống "người biết thắng như thế mới đáng sợ" → quân Tống rút thành dòng người nhỏ trong bụi vàng, quân Lý đứng lặng nhìn → Anh Tư vẫy tay "về nhà đi các bác", cả phòng tuyến ngồi nghỉ → hài #14 "gói đồ nhanh nhất đội" → đoàn sứ qua núi, 1084 định biên giới → sông Cầu hôm nay, "có anh lính cắm tre phồng tay". Có chữ chú thích phe |
| n10 · Thái úy gần sáu mươi tuổi | (đi và nói liên tục, hoàng hôn trên lũy) "Thái úy đã gần sáu mươi" → "hơn tám mươi vẫn cầm quân đánh Chiêm Thành, làm tướng qua ba đời vua" → leo chòi canh "chân run như cầy sấy" → "tập cuối rồi, bình luận nhé". Có chữ chú thích phe |

## Ngoại truyện có gắn link (6 tập hài, sau khi hết loạt, đăng 19h)

Lời và luật ở `NGOAI-TRUYEN-CO-LINK.md`; bộ sinh `_ngoai_truyen.py` (`python3 _ngoai_truyen.py [nt1 …]`); gói riêng `../xuat/nhu-nguyet-1077-ngoai-truyen-6-tap.zip`. Mỗi tập 4 clip đi và nói liền mạch, khoảng 40 giây, sau clip 4 ghép 5 giây đuôi sản phẩm anh tự quay.

| Ngày | Tập | Sản phẩm gắn link |
|---|---|---|
| 17/12 | nt1 · Đi lính để xây chuồng lợn | Heo đất Bát Tràng |
| 19/12 | nt2 · Mẹ dặn chấm dè dè | Muối tiêu lá chanh Tây Ninh |
| 21/12 | nt3 · Đêm dài nhất năm (Đông chí) | Khô gà |
| 23/12 | nt4 · Bơi như rái cá | Sốt Làng Chài Xưa |
| 25/12 | nt5 · Giữ sông cả mùa, được cái chân gà | Chân gà Bà Tuyết |
| 28/12 | nt6 · Kể chuyện bên bếp lửa | Sách Truyện kể Anh Hùng Lịch Sử Việt Nam |

## Ngoại truyện nối tiếp (8 tập, không gắn link, 13/12)

Bộ sinh `_ngoai_truyen_noi_tiep.py` (`python3 _ngoai_truyen_noi_tiep.py [nx1 …]`). Mỗi tập 4 clip ≈ 40 giây. **Trailer giới thiệu cả 8 tập:** `nn1077-nx-trailer-8-ngoai-truyen.md` (4 clip, mỗi clip ghép 2 phong cách, đề xuất đăng 12h 17/12). Lịch đề xuất ở `../LICH-DANG-CA-CHUOI.md` mục 3.

| Tập | Tên | Năm | Mức sử | Phong cách hình (chốt 13/12) |
|---|---|---|---|---|
| nx1 | Khoa thi đầu tiên | 1075 | A | Hoạt họa mực trên giấy dó, khung đối xứng |
| nx2 | Đánh thua về còn bị phạt | 1077 | A | Cảnh thật, phim tài liệu giả, zoom giật |
| nx3 | Bài thơ không ký tên | 1077 | A/C (ghi rõ chỗ tranh luận) | Rối bóng sau đèn dầu |
| nx4 | Bên kia sông cũng nhớ nhà | 1077 | A/B | Cảnh thật phim nghệ thuật, macro tông lạnh |
| nx5 | Phò mã giữ núi | 1076 | B | Cảnh thật hành động, flycam FPV |
| nx6 | Đổi người lấy đất | 1079 | A/B | Hoạt hình 3D phương Đông |
| nx7 | Đòi đất bằng ngòi bút | 1084 | A | Sa bàn, tượng gỗ, nhìn từ trên xuống |
| nx8 | Hết giặc về quê cấy lúa | 1077 | A/B, nối sang Mông Cổ 1258 | Tranh Đông Hồ hóa cảnh thật |

## Nguồn và mức độ

| Việc | Mức | Ghi chú |
|---|---|---|
| Chủ trương đánh trước ("ngồi yên đợi giặc không bằng đem quân ra trước…") | B ✱ | *Việt sử lược*, *Toàn thư*; đối chiếu nguyên văn trước khi quay |
| Chiếm Khâm Châu, Liêm Châu (cuối 1075 – đầu 1076); Tông Đản chỉ huy bộ binh | A | Sử Việt và sử Tống |
| Vây Ung Châu khoảng 42 ngày, Tô Giám giữ thành | A | Không nêu số người chết (sử Tống chép con số lớn, có tranh cãi), không nêu cái chết của Tô Giám |
| Phạt Tống lộ bố văn | A/B | Yết dọc đường nói rõ lý do đem quân (hỏi tội kẻ bày phép mới làm khổ dân) |
| Triều Tống chia phe khi bàn việc đánh Đại Việt; phía bắc có Liêu, phía tây có Tây Hạ | B | Bối cảnh chung; mọi nhân vật và lời thoại ở triều Tống là hư cấu, ghi "dựng lại" |
| Phòng tuyến Như Nguyệt; Lý Kế Nguyên chặn thủy quân Tống; Quách Quỳ, Triệu Tiết | A | |
| Quân Tống vượt sông, có lúc phá phòng tuyến, bị đẩy lui | A | Các nguồn chép chi tiết khác nhau |
| Lý Thường Kiệt tập kích trại Triệu Tiết | B ✱ | Đối chiếu trước khi quay |
| Bài thơ Nam quốc sơn hà vang lên từ đền thờ Trương Hống, Trương Hát | C | Gắn nhãn "theo truyền tụng"; tác giả còn bàn, có bản gắn với Lê Hoàn năm 981 |
| Giảng hòa mùa xuân 1077; Tống trả Quảng Nguyên khoảng năm 1079 | A ✱ | Một số sách nước ngoài coi kết cục chưa ngã ngũ; video chỉ nói quân Tống không qua được sông, phải rút |
| Tống cấm chợ biên giới, thu thuyền của các động để luyện thủy quân (1073–1075; Thẩm Khởi, Lưu Di) | B | Sử Việt và *Tống sử* đều nhắc là một nguyên nhân của cuộc chiến |
| Viện binh Tống bị chặn ở ải Côn Lôn | A/B | Không nêu tên tướng, không nêu thương vong |
| Năm 1076 nhà Tống kêu gọi Chiêm Thành, Chân Lạp cùng đánh Đại Việt (c4, n4) | B | Không thấy sử chép hai nước tiến đánh phối hợp; video nói "không thấy quân hai nước kéo đến" |
| Năm 1069 Chiêm Thành nhường ba châu; năm 1075 Lý Thường Kiệt cho chiêu mộ dân vào ở (c4, n4) | A | |
| Phòng tuyến dài chừng 30 km, cọc ngầm, quân giữ các bến đò | B | Số bến các sách ghi khác nhau, video không nêu |
| Thủy quân Tống (Dương Tùng Tiên) bị Lý Kế Nguyên chặn ở Đông Kênh | A/B | Video nói "đánh chặn nhiều trận", không nêu số trận; cách đánh "đánh rồi lui" là phần dựng hình |
| Tống vượt biên khoảng 8/1/1077; Thân Cảnh Phúc dùng voi ở ải Quyết Lý, lui về Chi Lăng; Tống đến Như Nguyệt khoảng 18/1/1077 | A/B | Ngày quy đổi dương lịch, các sách chênh vài ngày; "ải Nam Quan" là tên gọi quen thuộc ngày nay |
| Quách Quỳ thận trọng, Triệu Tiết muốn tiến nhanh; Quách Quỳ ra lệnh "ai bàn đánh sẽ chém" | B | Sử Tống chép; hai tướng chỉ quay từ phía sau |
| Trại Tống thiếu lương, dịch bệnh | A | Không nêu số người chết |
| Năm 1084 sứ Lý (Lê Văn Thịnh) bàn định biên giới | A/B | Video không nêu tên người |
| Lý Thường Kiệt mất năm 1105, thọ hơn tám mươi | A/B ✱ | Năm sinh thường ghi 1019 |

**Không làm:** cái chết của các tướng hai bên (Hoằng Chân, Chiêu Văn…), số người chết, chuyện Chiêm Thành, Chân Lạp hợp tác với Tống (đề tài dân tộc thiểu số nhạy cảm), vua Lý Nhân Tông (khi ấy còn nhỏ tuổi, không đưa trẻ em lên hình).

**Tài liệu đã xem:** Wikipedia tiếng Việt "Chiến dịch đánh Tống 1075–1076", "Trận Như Nguyệt", "Phạt Tống lộ bố văn"; Wikipedia tiếng Anh "Battle of Như Nguyệt River (1077)"; Bảo tàng Lịch sử Quốc gia "Lý Thường Kiệt - nỗi kinh hoàng của quân Tống"; báo SGGP "Lý Thường Kiệt: Khí phách Tuyên ngôn Độc lập".
