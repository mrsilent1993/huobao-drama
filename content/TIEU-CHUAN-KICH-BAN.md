# Tiêu chuẩn làm video: kênh "POV - Một Ngày Ở Đại Việt"

Tổng hợp mọi quy tắc anh đã đặt ra và chỉnh qua từng video, cùng bài học từ số liệu và bình luận người xem (cập nhật 20/11/2026). Mọi kịch bản mới phải theo file này. Khi viết, điền theo `MAU-KICH-BAN.md`.

---

> **Khi tiêu chuẩn thay đổi (anh dặn 26/11/2026):** chỉ ghi quy định mới vào file tiêu chuẩn này và áp dụng cho **các tập làm từ đó trở đi**. **Không tạo lại** file prompt của các tập cũ đã làm, trừ khi anh yêu cầu riêng tập nào.

> **Chọn phong cách hình và kỹ thuật quay (anh dặn 13/12/2026, "có cái nào thì áp dụng"):** trước khi viết kịch bản mới, tra `phong-cach-la/THU-VIEN-PHONG-CACH-KENH.md` (bảng chọn nhanh theo loại nội dung, kỹ thuật A3/A4/A10/A12, bản Việt hóa). Chọn phong cách khác tập liền trước, rồi ghi vào bảng "Đã dùng ở đâu" của file đó. Kiểm soát mặt Anh Tư và "vẻ AI rẻ tiền" theo `SOAT-MAT-VA-VE-AI.md`.

> **Chọn cú máy (anh gửi 14/12/2026):** tra `phong-cach-la/THU-VIEN-VAN-KINH.md`: cách viết dòng máy (mốc 0,1 giây kèm cỡ cảnh, vật làm mốc, "Single continuous uncut take") và **5 lỗi phải tránh**: vật tiền cảnh che quá 1/3 khung hay quá 0,8 giây; biển hiệu mọc chữ; quay vòng hai người; lia nhanh qua lại; quay song song ngang trong ngõ hẹp.

> **Chữ trên hình (anh dặn 13/12/2026, áp từ Mông Cổ tập 2 trở đi):** **bỏ phụ đề lời nói** (không còn dòng `sub:`) và **bỏ câu cuối màn hình** (không còn dòng `end:`). **Vẫn giữ:** ô chú thích phe (`chu:`, như "Quân Trần", "Sứ giả Mông Cổ"), chữ mốc thời gian, địa điểm, tọa độ ở đầu clip (cột thứ hai dòng `clip:`; kỹ thuật A3 tọa độ dùng tiếp), hook giây đầu, nhãn AI. Luật số chữ và tốc độ nói (16–22 chữ, 1,9–3,0 chữ/giây) vẫn giữ để lời vừa 10 giây; luật dòng phụ đề ≤25 ký tự không còn cần.

## 1. Công thức nội dung (video thắng)

Gốc từ video Bạch Đằng 938 "Cắm cọc cả buổi sáng" (1,7 triệu lượt xem, 43,6% xem hết, 14 nghìn lượt chia sẻ). Các video theo công thức này đạt tỷ lệ thích **4,7–5,1%**, gấp đôi video kể kiến thức thẳng (1,9–2,5%).

1. **Người thường bị giao một việc vô lý, không ai giải thích.** Cấp trên gạt đi, không giải thích, nên người xem tò mò đến cuối mới biết lý do. **Câu gạt mỗi tập phải khác nhau và hợp nhân vật, hợp việc** (từ 19/11/2026 không dùng lại "Không hỏi."), tốt nhất là tự nó đã buồn cười hoặc gài sẵn cho cú lật, ví dụ: "Có vữa thì đã chẳng cần mày." (thợ xây), "Vợ mày cũng phải đổi." (đổi tiền, gài cho cảnh vợ giấu hũ đồng), "Sáng mai mày sẽ cảm ơn nó." (nhúng rơm ướt). Không bắt buộc cảnh 1 nào cũng có câu gạt: có thể cho cấp trên bỏ đi luôn, trả lời lạc đề, hoặc chỉ nhìn.
2. **Nhân vật quen mặt: Anh Tư.**
   - Ngoại hình: sẹo ngang lông mày trái, răng cửa mẻ, da rám nắng, khoảng 30 tuổi.
   - **Diễn xuất (anh chốt 25/11/2026):** Anh Tư **vui vẻ bình thường, tự nhiên như người thật**, giống các clip đầu tiên của kênh: hài ở câu nói và tình huống, không ở nét mặt. Phản ứng nhỏ: liếc nhìn, thở dài, nhướng mày, ngập ngừng, nói nhỏ; cười nhẹ **tối đa một lần mỗi clip**. **Không** cười toe, nháy mắt, nhăn nhó hay làm mặt hề. Người xung quanh (tướng, quan, dẫn chuyện) giữ nghiêm. Luôn dùng ảnh tham chiếu (prompt trong `bach-dang/README.md`).
   - **Mỗi clip 10 giây chỉ MỘT người nói, MỘT câu ngắn (từ 25/11/2026):** lời **lấp gần kín 10 giây**: khoảng 20 đến 24 chữ, nói từ giây 0,4 đến 9,2, nhịp vừa phải (khoảng 2,5 chữ/giây); không để trống 2 đến 3 giây, cũng không dồn quá 28 chữ. Hai người đối đáp thì mỗi người một clip liền nhau, cùng bối cảnh (khóa `SCENE`). Khi người khác nói, mặt Anh Tư không có trong khung hình (chỉ thấy lưng), người nói không phải Anh Tư thì quay từ phía sau hoặc đứng một mình. Prompt ghi `ONE VOICE ONLY`. Lý do: Muse hay nhảy câu đang nói sang miệng người bên cạnh khi một clip có hai người nói.
   - **Nói nguồn trong video (từ 29/11/2026, sau góp ý của người xem về video Quang Trung đòi Lưỡng Quảng):** không bao giờ nói "sử ta và nước ngoài đều chép", "giáo sĩ phương Tây có ghi" nếu chưa có tên tài liệu cụ thể; chuyện mức C phải nói "theo sách X chép" (ghi tên sách, tác giả). Khi trả lời bình luận, đưa tên sách gốc, không đưa link bài báo làm "nguồn". Nhớ: Đại Việt sử ký toàn thư chỉ chép đến năm 1675; Khâm định Việt sử thông giám cương mục chép đến 1789.
   - **Năm và số trong lời thoại (từ 26/11/2026):** Muse hay đọc sai năm khi thấy chữ số. Lời thoại gửi Muse tự đổi số thành chữ theo cách đọc miền Bắc ("1287" → "một nghìn hai trăm tám mươi bảy"; hàm `so_thanh_chu` trong `tools/series.py`), kèm câu lệnh đọc đúng từng chữ; phụ đề vẫn giữ chữ số. Năm đọc dài thêm khoảng 6 âm tiết, nên câu có năm phải bớt chữ khác cho vừa 10 giây.
   - **Để Muse nói đúng tiếng Việt (từ 27/11/2026):** câu nói đặt **ngay đầu** prompt video bằng `tieng_viet()` (lệnh chỉ nói tiếng Việt, phát âm rõ thanh điệu, đọc đúng từng chữ); lời gửi Muse làm sạch bằng `loi_muse()` (bỏ "…", số thành chữ); không chen chữ tiếng Anh vào lời thoại; prompt gọn (khoảng 350–500 từ, mô tả mặt Anh Tư chỉ khi Anh Tư có mặt); nhạc để rất nhỏ dưới lời. Phụ đề vẫn giữ "…".
   - **Kiểm tra clip Muse (từ 28/11/2026):** anh bỏ clip lẻ (mỗi file dưới 10 MB, đặt tên đúng như plan) vào thư mục Google Drive của tập; em tải về và chạy `tools/kiem_tra_clip.py <thư mục> <tập>.plan.txt`: kiểm độ dài, khung 9:16, có tiếng; Gemini nghe và chép lại lời, so với kịch bản (% khớp chữ, số người nói, giọng, độ rõ, tiếng lạ, cắt cuối câu); xuất tờ 6 khung hình để soát mặt Anh Tư, cờ, chữ, cọc. Clip lỗi thì sửa prompt đúng chỗ (theo các quy định ở file này) và báo anh tạo lại.
   - **Giao file Word có ảnh Anh Tư (từ 26/11/2026):** mỗi tập xuất thêm `content/xuat/word/<tên tập>.docx` bằng `tools/xuat_word.py` (các `_tapN.py` tự gọi), đầu file có ảnh mẫu `content/nhan-vat/anh_tu_ref.png` và ảnh mặt `anh_tu_mat.png`, rồi đủ prompt từng clip. Mô tả gương mặt trong prompt (FACE) khớp với ảnh mẫu này.
   - **Anh Tư và cai đội là hai nhân vật xuyên không (anh chốt 14/12/2026):** cùng hai người đi qua mọi chuỗi, mọi thời, để giữ chất hài. **Không già đi, không đổi tính, không đổi gương mặt** giữa các chuỗi; không dùng lệ cũ "mỗi tập là một đời con cháu".
   - **Cảnh đếm (anh chốt 15/12/2026):** không bao giờ để nhân vật đếm bằng ngón tay, ngón chân hay giơ ngón tay ra hiệu số; AI hay vẽ sai số ngón và lệch với lời. Đếm bằng vật (gõ muôi, gõ que, vạch than, xếp sỏi), hàng vật dài tràn ra ngoài khung, prompt hình không ghi con số chính xác. Xem lỗi số 6 trong `phong-cach-la/THU-VIEN-VAN-KINH.md`.
   - **Trang phục hai bên (anh chốt 15/12/2026):** loạt Lam Sơn khóa cứng trang phục nghĩa quân, voi chiến và quân Minh bằng khối mô tả cố định + 3 ảnh mẫu trang phục đính kèm mọi clip có quân (`lam-son/TRANG-PHUC-2-BEN.md`). Quân Minh: áo bông đỏ, giáp vải đinh tán, nón lông đỏ hoặc mũ sắt hình bát, búi tóc trùm lưới, không đuôi sam, có súng hỏa mai đồng. Nghĩa quân: không quân phục, áo ngắn nâu/chàm/mộc, khố, chân đất, nỏ, khiên mây, không mũ sắt.
3. **Mỗi clip đúng một câu chốt ngắn**, đủ để người xem gửi cho bạn bè.
4. **Vỡ lẽ ở clip cuối:**
   - Cảnh lớn kèm lời người dẫn chuyện nêu sự kiện thật.
   - Sau đó là **một câu chốt RIÊNG của tập**, nối lại một chi tiết trong chính tập đó. Ví dụ: "Em còn nợ ông ấy hai đồng", "Cấy ngược mà vẫn thắng".
5. **KHÔNG dùng lại câu "Ghi tên em vào sử nhé!"** (bỏ từ 19/11/2026 vì tập nào cũng lặp). Màn hình kết cũng bỏ dòng "Sử không ghi tên Anh Tư". **Ngoại lệ duy nhất (anh duyệt 22/11/2026):** bản làm lại Bạch Đằng 938 giữ câu gốc "Cọc này là của em đóng đấy... các bác ghi tên em vào sử nhé!", vì đây là câu nhận diện của video 1,7 triệu lượt xem.
6. **Kết lửng và nối tập:**
   - Màn hình kết: "Follow để xem [tập hoặc mốc tiếp theo] →". Bản YouTube tự đổi "Follow" thành "Đăng ký".
   - Bình luận ghim nhắc tập trước, để người xem đi tìm cả loạt.

- **Ảnh mẫu Anh Tư bị chèn vào video (anh báo 03/12/2026):** khi đính kèm `anh_tu_ref` lúc tạo video, Muse chèn nguyên ảnh mẫu (Anh Tư đứng cầm giáo bên bờ sông) vào chỗ chuyển cảnh. Từ nay: **ảnh mẫu chỉ đính kèm khi tạo ảnh khung đầu**; tạo video chỉ đính kèm ảnh khung đầu của cảnh. Mọi clip có Anh Tư phải có cảnh mà ảnh khung đầu có sẵn Anh Tư; prompt video có câu cấm chèn ảnh tĩnh, chân dung đứng thẳng, nền bờ sông lau sậy.

### Chất hài

- **Hài kiểu tỉnh bơ, có nhắc lại** (câu ở clip 1 quay lại ở clip cuối), nhắc chéo giữa các tập (ví dụ "cấm đập muỗi" xuất hiện lại ở tập khác).
- **Từ hiện đại** (KPI, ship, CV, đổi tên công ty, thẻ căn cước): **tối đa một từ mỗi tập**, đặt ở câu chốt hài. Người xem chia hai phe, phần đông đùa theo.
- **Câu đùa chỉ nhắm vào:** Anh Tư, việc vô lý, quan tham.
- **Bỏ Mít, Anh Tư hài hơn (anh chốt 03/12/2026, từ loạt Như Nguyệt):** Anh Tư **đi một mình, không có đồng đội đi kèm**; nói thẳng với người xem ("các bác"), xưng "em", không "mày, tao". Không viết Mít vào bối cảnh, cảnh quay, lời thoại. **Mỗi câu của Anh Tư phải có một cú chốt ở cuối**, không chỉ kể: đảo ý ("em chìm rất thả lỏng"), so sánh cụ thể ("tỉ số: bụng hai, em không"), phóng đại tỉnh bơ ("ăn cơm em gánh luôn cái bát"), nhắc lại câu trước ("cái cọc còn nợ em một phát"). Cảnh quay kèm một động tác hài khớp câu chốt. Cai đội được trêu Anh Tư.
- **KHÔNG đùa về:**
  - Anh hùng dân tộc, vua chúa, thần Phật.
  - Dân tộc thiểu số.
  - Nước khác hoặc người nước khác (quân Xiêm, Thanh, Nguyên chỉ là bối cảnh, không bêu riếu).
  - Cái chết, chiến tranh.
- **Tướng giặc bị bắt, tù binh (từ 29/11/2026, góp ý tập 9 Bạch Đằng):** dựng tôn trọng, điềm tĩnh, có lễ; không để họ thành trò cười. Anh Tư **không đùa trực tiếp với họ**: câu đùa là tự trêu mình (từ 03/12 không còn đồng đội đi kèm); khi nói với tướng giặc thì nghiêm túc, lễ phép. Không dùng lời khoác lác truyền tụng để chế giễu họ.
- **Vua và danh nhân dựng trang trọng:** Nguyễn Huệ / Quang Trung, Lê Lợi… **chỉ xuất hiện từ phía sau hoặc từ xa**.

### Chọn đề tài

- **Ưu tiên:** công thức Anh Tư gắn với sự kiện hoặc địa danh nổi tiếng (dời đô 130K, ngựa trắng 79K).
- **Ưu tiên:** đề tài người xem xin trực tiếp (Quang Trung, rùa thần Hồ Gươm, Yết Kiêu, video dài hơn, "full bộ").
- **KHÔNG làm thêm biến thể của cùng một đề tài đã chạy** (hai video ăn theo Bạch Đằng 938 chỉ đạt khoảng 2%). Thay vào đó làm **video trả lời bình luận** để khai thác khách của video gốc.
- **Hạn chế:** video kể thẳng không có nhân vật. Loạt "Phía bên kia" chỉ đăng thỉnh thoảng.
- **Không làm livestream.**

---

## 2. Định dạng và độ dài

> **Thư viện phong cách (anh gửi 16/12/2026):** chọn phong cách và kỹ thuật thì tra `phong-cach-la/TAT-CA-PHONG-CACH-VIDEO.md` (224 mã PC) và bản tóm tắt `phong-cach-la/HOC-TU-THU-VIEN-224.md`; phong cách gốc Trung, Nhật phải Việt hóa (giấy dó, điệp, sơn mài, chàm; không chữ đọc được, không mái cong Tử Cấm Thành).

> **Độ dài cố định (anh dặn 16/12/2026, áp từ Lam Sơn trở đi, ưu tiên hơn mọi quy định độ dài bên dưới):** **tập lớn 50–60 giây** (6 clip × 10 giây), **tập nhỏ 30–40 giây** (3–4 clip × 10 giây). **Mỗi tập chỉ MỘT kịch bản, MỘT bản dựng** dùng chung TikTok, YouTube Shorts, Facebook. **Không** làm thêm bản cắt 40 giây cho Facebook, không có file `-40s.plan.txt`, không tách bản TikTok/YouTube.

> **Từ 25/11/2026 (anh duyệt, thay quy định 19/11): không cố định độ dài nữa.** Mỗi tập **dưới 2 phút**, miễn **đủ hội thoại** của câu chuyện; một bản dùng chung TikTok, YouTube, Facebook. Mỗi clip 10 giây chỉ một người nói; hai người đối đáp thì mỗi người một clip liền nhau, chuyển cảnh nhẹ (hòa hình 0,3 giây). **Khóa bối cảnh theo cảnh:** các clip cùng cảnh dùng y nguyên đoạn mô tả `SCENE …` (nơi, giờ, ánh sáng, đồ vật, trang phục, vị trí người) và chung một ảnh khung đầu; đổi cảnh thì tối dần 0,6 giây. Mẫu: `bach-dang-1288/_tap3.py`. Bảng dưới đây áp dụng cho các tập làm trước ngày này.
> **Từ 19/11/2026 (anh duyệt): TikTok 30–35 giây, YouTube 60–70 giây**, linh động theo từng video. Các tập làm trước ngày này giữ nguyên.

| Loại | Số clip Muse (10 giây/clip) | Bản YouTube | Bản TikTok |
|---|---|---|---|
| **Tập chuẩn (mới)** | **7** | **đủ 7 cảnh, khoảng 67 giây** (60–70) | **4 cảnh chính, giữ gần trọn từng cảnh, khoảng 35 giây** (30–35) |
| Tập ít cảnh, cảnh dài hơi | 6, có cảnh dài hơn 10 giây nếu Muse cho | 60–70 giây | 4 cảnh chính, 30–35 giây |
| Trận đánh dài (YouTube) + trailer (TikTok) | 18 + 3 | 3 phút (tự cắt còn 2:59,5 nếu cần) | trailer 30 giây, dẫn sang YouTube |
| Video giới thiệu loạt | 4, quay kiểu trailer | một bản dùng chung, khoảng 39 giây | |

- **Từ 20/11/2026 (anh duyệt): YouTube kể đủ mọi cảnh, TikTok kể ít cảnh hơn nhưng trọn vẹn** (kiểu "YouTube nội dung 1–8, TikTok nội dung 1–4"). Lý do: cắt mọi cảnh còn 5 giây làm mất khoảng 1/4 câu thoại (84/353 câu) và chuyển cảnh quá nhanh.
  - **YouTube:** đủ 7 clip (70 giây trừ 6 lần chuyển cảnh 0,4 giây = 67,6 giây). Muốn 8 cảnh thì khoảng 77 giây, vượt mốc 70 giây, chỉ làm khi anh duyệt.
  - **TikTok:** chọn **4 cảnh chính** bằng khóa `tiktok_canh=[...]` (thường: cảnh mở đầu, cảnh dẫn, cảnh có câu đáng gửi bạn bè, cảnh chốt). Công cụ tự cắt mỗi cảnh giữ gần trọn (từ 0,2 giây đến hết phụ đề cuối + 0,2 giây; cảnh cuối từ phụ đề đầu − 0,3 giây đến hết), cảnh khác bỏ ở TikTok. Ví dụ 9,7 + 9,5 + 9,5 + 7,3 − 1,2 = 34,8 giây.
  - **4 cảnh TikTok phải tự kể được câu chuyện:** đọc riêng 4 cảnh đó vẫn hiểu việc vô lý, cú lật và câu chốt.
- **Đoạn cắt linh động:** `tiktok=a-b` nhận mọi khoảng (ví dụ `2-7`, `4-10`), không chỉ `0-5`/`5-10`. Chọn sao cho câu chính nằm trọn trong khoảng cắt.
- **Kiểm tự động:** tập mới đặt `muc=MUC_MOI` (trong `tools/series.py`); khi chạy `_nguon.py` sẽ in thời lượng ước tính của từng bản và cảnh báo `⚠ NGOÀI KHOẢNG` nếu lệch.
- **Không cảnh nào trong 4 cảnh TikTok bị mất câu thoại** (kiểm bằng cách so phụ đề với khoảng cắt).
- **Kỹ thuật:** 1080x1920, 30 khung/giây, H.264 + AAC, âm lượng -14 LUFS.
- **Dựng bằng** `tools/tiktok.py`. Chỉ thử bằng clip giả rồi xóa ngay; **không bao giờ dùng clip Thermostat cũ**.

### Bố cục một clip 10 giây

- **0–5 giây:** hành động cận cảnh và câu lệnh (hoặc câu dẫn).
- **5–10 giây:** phản ứng và câu chốt.
- **Cảnh nào cũng phải hiểu được khi xem riêng**, vì bản TikTok chỉ lấy 4 cảnh.

---

## 3. Chữ trên video

- **Hook giây 0–2,5:** chữ to, dạng "POV: …", mỗi dòng **tối đa khoảng 20 ký tự**, tối đa 3 dòng, ngắt bằng " / ". Có thêm 2 hook dự phòng.
- **Nhãn 3 giây đầu:** "AI tái hiện · lời thoại hư cấu". Tập truyền thuyết dùng "AI tái hiện · theo truyền thuyết" (khóa `legend=True`). Nhãn riêng thì đặt khóa `nhan`, ví dụ "AI tái hiện · lời dụ theo truyền tụng".
- **Mốc thời gian** (nhãn góc trên, 3 giây đầu clip): ngắn, một dòng. Loạt dài ghi tên loạt, ví dụ "Tây Sơn từng mốc · 1773".
- **Phụ đề:**
  - Thời gian chuẩn 0,5–4,8 giây và 5,0–9,5 giây.
  - Mỗi dòng **tối đa khoảng 26 ký tự**. Ngắt tay bằng " / ", không để vỡ thành 4–5 dòng.
  - Kiểm bằng hàm `layout()` của `tools/tiktok.py`.
  - **Lời của nhân vật lịch sử thật** (vua, tướng) thì đặt tên người nói ở dòng đầu phụ đề, ví dụ "Vua Quang Trung: / Đánh cho để dài tóc!", vì nhãn góc trên chỉ hiện 3 giây đầu clip.
- **Màn hình kết:** 1,5–1,8 giây cuối (`end_giay`). Phụ đề cuối phải kết thúc trước lúc màn hình kết hiện.
- **Không dùng emoji trong chữ trên video:** chữ hiện thành ô vuông. Dùng "→".
- **Vùng an toàn:** chữ tránh khoảng 230px trên, khoảng 480px dưới và khoảng 160px bên phải (công cụ dựng đã tự xử lý).

---

## 4. Viết prompt Muse

### Cấu trúc prompt video

`[khối POV] [bối cảnh của tập hoặc của clip] [VOICES…] [nối cảnh nếu có] [diễn biến 0–5s / 5–10s] [mô tả cọc hoặc rồng nếu có] [Audio…]`

- **Khối POV** (tự chèn sẵn): góc nhìn thứ nhất, cầm máy ngang tầm mắt, dọc 9:16, không đồ hiện đại, không chữ trên màn hình, quy tắc an toàn trẻ em, **cấm cờ hiện đại**.
- **Ảnh khung đầu:** một câu tả đủ người, bối cảnh, ánh sáng, "realistic, vertical 9:16".
- **Tên file:** `tiền-tố-số.mp4`, ví dụ `ts1773-1.mp4`. Tiền tố riêng cho từng tập.

### 7 quy tắc hình ảnh (từ bản cuối tập 11 Rạch Gầm)

1. **Mỗi phe một đoạn "chuẩn hình ảnh" đúng năm** (trang phục, thuyền, vũ khí, cờ), in vào file .md bằng khóa `visual` và chép vào bối cảnh mọi clip có phe đó.
2. **Phe nước ngoài phải kèm danh sách cấm bằng chữ in hoa**, ví dụ "Absolutely NO European uniforms, NO tall European sailing warships…".
3. **Cảnh chỉ có một phe:** ghi "The frame contains ONLY … Absolutely NO …" (khóa `setting` riêng của clip).
4. **Hai người trao nhau vật gì:** tách rõ "The GIVER is … / The RECEIVER is Anh Tư…": mặc gì, đứng bên nào, ai làm gì.
5. **Cờ:**
   - Mọi prompt cấm cờ hiện đại; Muse từng tự chèn cờ đỏ sao vàng, 18 bình luận chê.
   - Cảnh cao trào đông người: "ABSOLUTELY NO FLAGS OF ANY KIND", phân biệt hai phe bằng áo và thuyền.
6. **Không có chữ** trên áo, cờ, biển, giấy tờ. Chữ bắt buộc phải có (bia đá, chiếu chỉ) thì để mờ, không đọc được.
7. **Prompt nào sửa sau khi quay:** lưu bản cuối và đặt `md_frozen=True` để không bị ghi đè.

### Chuẩn cụ thể (xem `nghien-cuu/chuan-hinh-anh-quan-doi.md`)

- **Quân Xiêm 1785 ✅** (anh đã kiểm chứng): áo đỏ, chong kraben; cấm vệ mặc áo senakut có mặt sư tử; thuyền sông dài và thấp, pháo ở mũi; không quân phục kiểu Âu.
- **Cọc Bạch Đằng:**
  - Cả thân cây lim dày 20–30 cm, dài 2,5–3 m (có cọc 37–40 cm, dài 3–4 m ở Cao Quỳ), nhiều người cùng đóng.
  - **Không que nhỏ, không búa tay.** Cọc năm 1288 khai quật không bịt sắt.
  - Công cụ tự chèn mô tả `STAKE_SPEC`.
- **Rồng thời Lý:** thân mảnh uốn khúc như rắn, đầu nhỏ, không sừng (`DRAGON_SPEC`). Tốt nhất không quay cận cảnh rồng.
- **Quân Thanh, Tây Sơn, Nguyên, Minh, Nam Hán, quan Hán–Đường:** mức ⚠️ hiểu biết chung. Không gán màu áo khi chưa có nguồn.

### Cảnh giao tranh (từ 30/11/2026, anh góp ý tập 8 Bạch Đằng: đánh nhau không thật)

- Video AI dựng giao tranh giả chủ yếu vì **múa vũ khí** và **vũ khí chạm người**. Prompt clip giao tranh phải có khối `COMBAT REALISM` (mẫu: `bach-dang-1288/_tap8_hoanh_trang.py`), đặt ngay sau lời thoại.
- **Quay như phóng sự:** máy cầm tay ngang ngực, rung, bị khói, khiên, người che bớt; ánh sáng tự nhiên, màu xỉn.
- **Cận cảnh chỉ 3–6 người**; đám đông chỉ xuất hiện ở cảnh rộng, ở xa.
- **Thể hiện bằng sức ép và hậu quả:** khiên đẩy khiên, cán giáo gõ vào khiên, tên cắm vào gỗ, trượt bùn, kéo nhau dậy, thở dốc. Ném móc thì phần lớn trượt.
- **Cấm:** múa kiếm, vũ khí chạm người, đấu tay đôi, xoay người, nhảy, quay chậm tạo dáng, sức mạnh phi thường.
- Clip giao tranh **bỏ khối thực thể có số đo và khối kỹ thuật** để prompt không quá dài (dưới khoảng 750 chữ).

### Nối cảnh

- **Hai clip liền nhau cùng một cảnh:** đánh dấu `noi=True`.
- Clip sau dùng **khung cuối của clip trước** làm ảnh khung đầu (cắt bằng `tools/khung-cuoi.py`).
- Prompt clip sau có câu "Continue seamlessly from the previous shot…".

---

## 5. Giọng nói

- **Giọng vùng miền:**
  - Mặc định giọng Bắc (Hà Nội): người xem chê giọng Nam trong các trận ở miền Bắc.
  - Tập ở miền Trung, miền Nam ghi đè bằng khóa `giong`, ví dụ "Central Vietnamese (Bình Định) accent" cho các tập Tây Sơn. Khóa này chỉ đổi giọng các nhân vật khác; **Anh Tư vẫn giọng Bắc** (`ANH_TU_VOICE`).
- **Mỗi nhân vật một giọng cố định**, tự chèn vào prompt từng clip (bảng `VOICES` trong `tools/series.py`, chi tiết ở `nghien-cuu/giong-nhan-vat.md`, bản xuất `xuat/TIEU-CHUAN-GIONG-NOI.md`):
  - **Anh Tư:** **một giọng duy nhất ở mọi clip, mọi tập, mọi loạt (anh chốt 26/11/2026): giọng Bắc (Hà Nội)**, nam khoảng 30 tuổi, ấm, hơi khàn, giọng trung trầm, nói thong thả, hài nhẹ kiểu tỉnh bơ, không gào. Câu mô tả giọng nằm ở một chỗ duy nhất: `ANH_TU_VOICE` trong `tools/series.py`; mọi tập dán y nguyên câu đó, không viết lại ở từng tập. Thay quy định giọng Huế 25/11.
  - **Người dẫn chuyện:** nam trầm, chậm, kiểu phim tài liệu, giống nhau ở mọi video.
  - **Viên chỉ huy:** cộc, ngắn gọn, khác hẳn giọng Anh Tư.
  - **Nhân vật riêng của tập:** khai báo bằng khóa `voices={"Tên": "mô tả"}`.
- **Âm thanh:** chỉ âm thanh tự nhiên, **không nhạc nền**. Trailer được dùng trống trận.
- **Nếu Muse có chọn giọng hoặc giọng tham chiếu:** dùng đúng một giọng cho mỗi nhân vật ở mọi clip.
- **Nhân vật lịch sử đọc lời nổi tiếng** (ví dụ vua Quang Trung đọc lời dụ):
  - Một giọng riêng, mô tả rõ và khác hẳn giọng Anh Tư và người dẫn chuyện (ví dụ `QT_VOICE`: trầm, vang, hùng hồn, giọng Bình Định, mỗi vế như một hồi trống). Tạo giọng một lần, dùng lại ở mọi clip người đó nói.
  - Prompt clip ghi "ONLY [tên] speaks… Anh Tư and the soldiers keep their mouths closed". Vì vua chỉ thấy từ phía sau, nếu Muse gán giọng cho gương mặt khác thì chọn bản không ai mấp máy môi.
  - Clip có lời nhân vật thật thì không để Anh Tư nói cùng lúc; người dẫn chuyện để sang clip khác.

---

## 6. Độ chính xác lịch sử

- **Mức nguồn ghi trong mọi tập:**
  - **A:** sử Việt và sử nước ngoài, hoặc khảo cổ, cùng xác nhận.
  - **B:** chính sử Việt (*Toàn thư*, sử nhà Nguyễn…).
  - **C:** truyền thuyết, giai thoại, tiểu thuyết lịch sử (ví dụ *Hoàng Lê nhất thống chí*).
- **Phần lịch sử của mỗi tập tách rõ:** sử chép (kèm nguồn), phần dựng lại, phần **hư cấu** (Anh Tư, lời thoại, chi tiết thêm).
- **Câu của nhân vật thật** lấy theo ý sử chép, ghi "phỏng theo", không nhận là nguyên văn.
- **Câu nói nổi tiếng phải đối chiếu văn bản gốc trước khi ghi nguồn.** Ví dụ: "Đánh cho để dài tóc…" thường được gán cho *Hoàng Lê nhất thống chí*, nhưng đọc lại hồi 14 thì sách không chép; lời dụ ở Nghệ An trong sách là "Trong khoảng vũ trụ, đất nào sao ấy…". Câu chưa thấy văn bản gốc ghi mức C (truyền tụng) và không nêu địa danh khi các nguồn ghi khác nhau.
- **Chuyện đang tranh luận** (ví dụ "vua giả" năm 1790): video để ngỏ, mời người xem bình chọn.
- **Số liệu:** tra trước khi viết, ghi khoảng giá trị nếu các nguồn lệch nhau. Không suy diễn quá nguồn; "nhiều người cùng làm" thì không khẳng định một cách đóng cọc cụ thể.
- **Phân biệt thời đại**, không ghép nhầm nhân vật (ví dụ Yết Kiêu thuộc thời Trần, không phải năm 1427).
- **Chuyện có cách gọi tranh cãi** (Tây Sơn bị sử nhà Nguyễn gọi là "giặc"): caption ghi "theo sử hiện đại".
- **Video đã đăng có lỗi:** sửa bản dùng về sau, ghim bình luận nhận lỗi, hoặc làm video trả lời.

---

## 7. An toàn và kiểm duyệt (bắt buộc)

Bảng kiểm đầy đủ theo nội quy TikTok, YouTube và luật Việt Nam: **`nghien-cuu/noi-quy-tiktok-youtube.md`**. Mỗi video phải qua 2 lần duyệt (kịch bản và bản dựng) của **Sử gia** và **Kiểm duyệt nội quy**; một trong hai chặn thì dừng.

- **Trẻ em:**
  - Không trẻ em cận cảnh, không thấy mặt, không khóc, không trong cảnh chiến tranh. Chỉ thấy từ phía sau hoặc từ xa.
  - **Không dựng chuyện hôn nhân hay tình cảm có người dưới 18 tuổi** (ví dụ Ngọc Hân năm 1786 mới 16 tuổi, nên không làm).
  - Nhân vật thiếu niên như Trần Quốc Toản thì không nhắc ở trận đánh.
  - (Video A3 từng bị TikTok gắn cờ an toàn trẻ em.)
- **Bạo lực:**
  - Không máu, không xác, không cảnh chết, hành quyết hay tự tử.
  - Cái chết chỉ nói bằng lời dẫn chuyện, khi thật cần.
  - Cầu sập, thuyền lật: không dựng người rơi xuống nước.
- **Đề tài nhạy cảm KHÔNG làm:**
  - Đánh Chiêm Thành: người Chăm nay là dân tộc thiểu số.
  - Các mốc hành quyết (năm 1777, năm 1802).
- **Danh nhân và nhân vật lịch sử gây tranh cãi** (ví dụ Nguyễn Ánh): giọng trung tính, không chế giễu.
- **Quốc kỳ:** không để cờ hiện đại xuất hiện, nhất là trên thuyền giặc.
- **Nhãn AI:**
  - TikTok bật "Nội dung do AI tạo".
  - YouTube (từ 30/11/2026, theo trang chính thức): mục **"Sử dụng AI" (AI use) trong phần Thuộc tính** khi tải lên chọn **Có** (trước gọi là "Nội dung bị thay đổi"). Bắt buộc vì cảnh AI như thật có người thật trong sử; khai báo không làm giảm lượt xem hay quyền kiếm tiền, còn không khai báo nhiều lần có thể bị đình chỉ khỏi YPP. Chi tiết: `nghien-cuu/chinh-sach-youtube-2026.md`.
  - Video có nhãn "AI tái hiện" ở đầu.
- **Kiểm duyệt của TikTok:** tự hại, máu me, trẻ em, thù ghét, nhãn AI, thông tin sai: kiểm từng tập trước khi đăng.

---

**File Word (.docx) của mọi kịch bản tạo video (từ 01/12/2026):** ngoài ảnh Anh Tư ở đầu file, **mỗi clip có Anh Tư và mỗi cảnh có Anh Tư đều chèn ảnh Anh Tư cỡ nhỏ ngay tại chỗ**, kèm dòng nhắc đính kèm ảnh khi tạo trong Muse (công cụ `tools/xuat_word.py` tự làm). Gói zip prompt txt có cảnh Anh Tư kèm sẵn `anh_tu_ref.jpg`. Prompt không ghi tên file ảnh (Muse sẽ đi tìm file và báo thiếu hình).

## 8. Thông tin đăng (có sẵn trong mỗi file .md)

**TikTok:**
- Hook và 2 hook dự phòng.
- Tiêu đề.
- Mô tả: câu vô lý + bối cảnh sử + **câu hỏi kéo bình luận**.
- Hashtag: `#povlichsu #POV #lichsuvietnam #xuhuong #fyp` + hashtag của loạt + hashtag của tập.
- Bình luận ghim. Đăng xong ghim ngay.

**YouTube Shorts:**
- Tiêu đề tối đa 100 ký tự + `#Shorts`.
- Mô tả: thêm dòng "video do AI tạo, nhân vật và lời thoại hư cấu". Bỏ `#fyp #xuhuong`.
- **Thẻ:** viết có dấu, ngăn cách bằng dấu phẩy, không có dấu #.
- Bình luận ghim: đổi "Follow" thành "Đăng ký".
- **Chính sách YouTube (soát 30/11/2026, chi tiết `nghien-cuu/chinh-sach-youtube-2026.md`):**
  - **Tránh "nội dung không nguyên bản"** (điều kiện kiếm tiền, xét cả kênh): không để các tập trông như làm từ một khuôn. Mỗi tập đổi cấu trúc (số clip 8–14, người mở đầu, kiểu kết; không phải tập nào cũng mở và kết bằng máy bay), có phần nguồn sử riêng trong mô tả; không đăng lại video cũ hay bản cắt của video đã đăng.
  - **Ngưỡng kiếm tiền:** hiện nay 1.000 người đăng ký + 10 triệu lượt xem Shorts/90 ngày (hoặc 4.000 giờ xem video dài/12 tháng); **kênh mới từ 1/2/2027 phải 20 triệu lượt xem Shorts hoặc 8.000 giờ**. Kênh đã vào YPP trước ngày đó giữ nguyên. Mức thấp (Super Thanks, hội viên): 500 người đăng ký + 3 triệu lượt xem Shorts/90 ngày, không đổi.
  - **Giữ kênh hoạt động:** ít nhất 5 Shorts mỗi 90 ngày.

**Quy tắc chung:**
- **Tiêu đề và hook KHÔNG lộ cú lật ở cuối.**
- **Bình luận ghim là câu hỏi hoặc gợi ý, KHÔNG trả lời luôn câu hỏi ở caption.** Đáp án thì trả lời bằng video.
- **Đăng mỗi ngày một tập** theo thứ tự của loạt.
- Video giới thiệu loạt: ghim lên trang cá nhân; trên YouTube tạo danh sách phát.
- **Trailer trên TikTok dẫn sang YouTube** bằng biểu tượng YouTube ở trang cá nhân. Chỉ nhắc nhẹ trong bình luận ghim, không kêu gọi rời TikTok bằng lời trong video.
- **Video trả lời bình luận:** đăng bằng "Trả lời bằng video", kéo nhãn bình luận xuống giữa màn hình.

---

## 9. Chuyển cảnh khi dựng

- **Mặc định:** hòa hình và hòa tiếng 0,4 giây.
- **Đổi riêng từng chỗ nối:**
  - `fadeblack:0.8`: khi nhảy thời gian (đêm sang sáng, năm này sang năm khác).
  - `fadewhite:0.3`: trailer.
  - `fade:0.25`: giữa các cảnh hành động.
  - `cat`: cắt thẳng cho cú bất ngờ (phất cờ, tiếng hô).
- **Mỗi chỗ chuyển cảnh làm video ngắn đi đúng bằng thời lượng chuyển.** Thời lượng trong phiếu sản xuất đã trừ phần này.

---

## 10. Quy trình một video

1. **Chọn đề tài** (mục 1), tra nguồn, ghi mức nguồn.
2. **Viết vào `_nguon.py`** của loạt theo `MAU-KICH-BAN.md`: tình huống vô lý, 7 cảnh (YouTube 60–70 giây, TikTok 30–35 giây), câu chốt từng cảnh, câu chốt cuối riêng, đoạn cắt cho bản ngắn.
3. **Chạy `python3 _nguon.py`.** Kiểm chia dòng bằng `layout()`, dựng thử bằng clip giả rồi xóa.
4. **Xuất phiếu** bằng `python3 tools/xuat_phieu.py`, gửi anh file .md hoặc phiếu. Khi anh muốn chọn kiểu kể, làm **3 mẫu**, mỗi mẫu một kiểu (ví dụ: công thức Anh Tư cổ điển · nhật ký đếm ngày · cặp đôi hài), kèm gợi ý nên chọn mẫu nào.
5. **Anh tạo clip trên Muse** (chú ý nối cảnh, nghe lại giọng, xem lại cờ, chữ, trang phục), rồi gửi Drive.
6. **Dựng ra 2 bản**, kiểm thời lượng, chữ, âm lượng, rồi gửi anh.
7. **Đăng** theo mục 8. Sau 1–2 ngày, đọc bình luận và số liệu, đưa bài học mới vào file này.


### Câu trending (03/12/2026) — TẠM KHÔNG ÁP DỤNG (03/12 tối anh bảo "làm lại như bình thường")
- Kho câu: `content/cau-trending-anh-tu.md`. Chỉ Anh Tư nói, tối đa 1 câu trend mỗi clip, 2–3 câu mỗi tập (thay quy tắc cũ "tối đa 1 từ hiện đại mỗi tập").
- Đổi sang giọng Bắc, xưng "em"; câu trend phải mọc từ cảnh và vẫn tự trêu mình. Dùng xong thì ghi vào mục "Đã dùng" để không lặp.

### Hook theo skill viral-hooks (03/12/2026) — TẠM KHÔNG ÁP DỤNG (03/12 tối anh bảo "làm lại như bình thường"; Như Nguyệt 1077 quay về bản phương án B). Giữ để tham khảo.
Tài liệu: `content/HOOK-VIRAL.md`.
- Viết hook trước kịch bản. Ý tưởng nào không viết được hook gọn thì đổi góc.
- Hook 3 lớp, cùng chỉ vào một ý, trong 2 giây đầu clip 1:
  - Khung đầu: cảnh đang dở hành động hoặc mâu thuẫn, đọc được ngay. Không fade-in, không thẻ địa danh, không mặt đứng chờ.
  - Lời: 5–10 chữ, là câu đầu của clip 1, không chào, không dẫn dắt.
  - Chữ trên màn hình: 3–7 chữ, nén lời lại, không lặp nguyên văn. Có số thì đưa số lên.
- Archetype hợp kênh: Investigator (phát hiện chuyện lạ ở chỗ quen), Magician (vật lạ gây cười), Contrarian nhẹ (mâu thuẫn sử có thật), Experimenter (công sức thấy được, có số). Tránh Teacher, Fortuneteller.
- Hứa gì trả nấy: payoff phải có trong tập. Không bait.
- Lỗi cấm: mở bằng triều Tống ngồi bàn, mở bằng dẫn chuyện "Năm 10xx…", build-up 2 câu rồi mới vào ý, câu trend hoặc chơi chữ ngay ở hook (để dành cho cú chốt).
- Tập chính rút còn 6 clip, khoảng 58 giây; tập nhỏ giữ 4 clip, 39 giây.
- Caption: dòng đầu là câu hook; ảnh bìa dùng chữ hook.
- **Thuần Việt (03/12, anh dặn):** bỏ hết câu đùa liên quan tiếng Anh: không từ mượn hay chêm tiếng Anh (capybara, deadline, ship, slay, flex, wow, check, fen, bro, VIP, OK…), không đọc bồi tiếng Anh (gét gô, mai đẹt ti ni, fishu, vuýp), không "vs" trên chữ màn hình. Chỉ dùng câu trend thuần Việt.

### Vua trong cảnh triều đình (03/12/2026, anh dặn)
- Cảnh quan trong triều bàn bạc (cả triều Tống lẫn triều Lý) phải có vua ngồi trên ngai vàng ở cuối điện: chỉ thấy rất xa và mờ (ngoài vùng nét), áo vàng, không rõ mặt, không nói. Không còn "ngai trống".
- Triều Lý năm 1075–1077: vua Lý Nhân Tông còn nhỏ (khoảng 10 tuổi), nên dựng là cậu bé ngồi ngai, xa và mờ; đây là ngoại lệ duy nhất của luật "không có trẻ em".
- Áp từ nay về sau: khối luật chung (BASE_LY, GUARD_COURT), bối cảnh triều Tống (COURT) và điện triều Lý (CD) đã sửa; tập nào dựng lại sẽ tự có.

### Prompt Muse: luật cấm đặt đầu, khai báo phạm vi ảnh mẫu (03/12/2026, mẹo từ muse-video-prompt-skill)
- Mỗi prompt video mở bằng đoạn riêng "HARD RULES" (gạch đầu dòng): video bắt đầu đúng ảnh khung đầu và ở yên trong cảnh; không chèn ảnh tĩnh, chân dung, khung đứng hình; (có Anh Tư) không cảnh Anh Tư đứng thẳng cầm giáo, không bờ sông lau sậy trời xám; không cờ, chữ, máu. Lệnh cấm lẫn trong đoạn dài hay bị Muse bỏ qua.
- Prompt ảnh khung đầu có Anh Tư kết bằng "Reference photo rule": ảnh mẫu chỉ để lấy mặt, tóc, khăn, quần áo; không lấy nền, tư thế, bố cục, ánh sáng.
- Code: `CAM_DAU_TU`, `CAM_DAU`, `REF_SCOPE` trong `nhu-nguyet-1077/_nguon.py`; dùng ở `_tap_chinh.py` và `bach-dang-1288/_nt_engine.py` (bật bằng khóa `cam_dau`, `ref_scope`, loạt cũ không đổi).

## Quân phục đúng thời, đồng nhất mọi ảnh (03/12/2026)
- Luật quân phục (khối LÝ ARMY / SONG ARMY) phải có ở **cả prompt video lẫn prompt ảnh khung đầu**. Ảnh khung đầu quyết định trang phục cả clip, nên mọi ảnh có lính, thuyền chèo hay Anh Tư đều kèm câu `QUAN_PHUC` (tự thêm trong `S()` của `_nguon.py`), giống hệt nhau ở mọi tập.
- Quân Lý: áo ngắn vải nâu/chàm, quần lửng hoặc quần sẫm, chân đất, búi tóc hoặc khăn vấn, gần như không giáp (chỉ cai/quan: áo giáp vảy da sẫm), khiên mây tròn, **không mũ sắt**. Cai đội mô tả cố định như vậy, không viết "dark tunic" chung chung.
- Quân Tống: áo bông dài đến gối màu nâu đỏ/nâu/xám, thắt đai, nón rộng vành hoặc mũ vải; chỉ vài lính nặng mặc giáp vảy sắt sẫm, mũ có che gáy.
- Không cờ, không giáp tấm, không chữ đọc được. Không viết lời dẫn kiểu "gõ vào mũ" cho lính Lý.

## Clip nối liền (03/12/2026)
- Lỗi đã gặp: mọi clip cùng cảnh dùng chung một ảnh khung đầu và prompt tả lại cảnh từ đầu, nên Muse quay lại cảnh đầu ở mỗi clip (rõ nhất ở tập vừa đi vừa nói).
- Tập có cảnh liền mạch (vừa đi vừa nói): đặt `lien_tuc=True`. Clip cùng cảnh có Anh Tư nối liền clip trước: ảnh khung đầu là **khung cuối của clip trước** (`tools/khung_cuoi.py`), prompt mở bằng luật `CAM_NOI` (cấm dựng lại cảnh, cấm đưa Anh Tư về chỗ cũ) và ghi rõ clip trước kết thúc ở đâu; nối bằng cắt thẳng, không hòa hình. Phải tạo lần lượt từng clip.
- Tập viết thành nhiều cú máy khác nhau (khác giờ, khác người nói) thì không bật, vẫn dùng ảnh cảnh chung.

## Kho câu hài Anh Tư (04/12/2026)
- Viết lời Anh Tư cho tập mới: lấy trước từ `content/kho-cau-hai-anh-tu.md` (câu đã chế theo luật kênh, đã đo chữ), mỗi tập lớn 1–2 câu, tập nhỏ tối đa 1 câu, không lặp giữa các tập; đánh dấu câu đã dùng trong kho.
- Câu gốc anh gửi lưu ở `content/comment-hai-huoc-loc-cho-anh-tu.md`; chỉ lấy khung đùa, phải đổi cho hợp thời Lý, giọng Bắc, thuần Việt.

## Cảnh chiến trận an toàn cho Muse (05/12/2026)
Anh thấy Muse làm cảnh chiến trận dở (hình biến dạng ở chỗ cắt giữa clip, đám đông gần dính tay chân, hai bên va chạm). Từ tập 6, mọi clip có cảnh trận viết theo luật sau (trong code: `an_toan=True`, khối `AN_TOAN` ở `_tap_chinh.py`):
- **Mỗi clip một cú máy liền**, không cắt giữa clip; muốn đổi góc thì sang clip sau.
- **Trận đánh ở ngoài khung hình, kể bằng tiếng** (trống, tiếng hô, tiếng tên); hình là người nghe, người chờ.
- **Gần thì ít người** (tối đa 3 người rõ mặt), **đông thì xa và mờ** (sương, khói, ngược sáng, bóng đen).
- **Quay trước và sau va chạm**, không quay lúc hai bên chạm nhau.
- ~~Diễn biến chiến thuật kể trên sa bàn~~ **Bỏ sa bàn (anh duyệt 05/12: không hợp lý).** Diễn biến kể bằng cảnh thật nhìn từ xa: chỗ rào vỡ sau khi giặc qua (bóng người xa trong khói), hai cánh đuốc khép lại nhìn từ đồi cao (chỉ là ánh lửa di chuyển), tướng thật chỉ thấy từ sau lưng, ở xa.
- Không dùng câu "ống tele nén đội hình đông người" của khối phong cách ban ngày cho các clip này.
Tập 3, 5 và trailer nhanh còn viết kiểu cũ; sửa theo luật này nếu anh duyệt bản tập 6.

## Chữ chú thích phe Tống / Lý (05/12/2026, áp dụng từ Như Nguyệt tập 8)
- Clip nào có quân, trại, triều đình hay thuyền của một phe thì chèn ô chữ ngắn để người xem biết đó là bên nào:
  **ô đỏ sẫm = Tống**, **ô xanh chàm = Lý (Đại Việt)**. Không chèn lại khi clip sau vẫn ở cùng cảnh, cùng phe.
- Chữ ≤25 ký tự, nêu phe và chỗ: "Trại quân Tống · bờ bắc", "Quân Lý · lũy bờ nam", "Triều Tống", "Sứ giả nhà Lý".
- Hiện khoảng 3,5–4 giây, khớp đúng đoạn hình có phe đó (clip nhiều cảnh: mỗi đoạn một ô). Clip 1 tự lùi sau hook (2,6 giây).
- Chữ do hậu kỳ chèn (`chu:` trong `.plan.txt`, `tools/tiktok.py` vẽ), **không** đưa vào prompt Muse.
- Khai báo: tập chính trong `PHE` ở `_tap_chinh.py`; tập nhỏ thêm khóa `phe` cho clip trong `_nguon.py`.

## Ngữ pháp máy quay cho Muse (07/12/2026, rút từ melies.co/cinematic-techniques, áp dụng từ Như Nguyệt tập 7)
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

## Chọn cấu trúc trước khi viết (07/12/2026)

Học từ infographic "12 kiểu cấu trúc kịch bản" (@midori_tatsuta): trước khi dựng, thắng thua đã quyết ở cấu trúc. Mỗi tập chọn **một** cấu trúc, ghi tên nó vào phần "Mạch" của tập.

| Cấu trúc | Dùng ở kênh thế nào | Luật |
|---|---|---|
| **Theo chân 1 ngày** | Format gốc của kênh, tập nhỏ đi và nói | Mốc thời gian rõ (sáng, trưa, tối) qua ánh sáng và nhãn `label` |
| **Khởi–thừa–chuyển–hợp** | Khung hài 4 clip: gieo, đẩy, lật, chốt (6 ngoại truyện nt1–nt6) | Cú lật nằm ở **clip 3**, clip 4 chỉ chốt và thêm một nhịp đệm |
| **PREP** | Hook nói kết luận trước | Clip cuối nhắc lại kết luận bằng câu khác, đừng lặp nguyên hook |
| **Trước–Sau** | Callback tập cũ; đuôi sản phẩm "đồ năm 1077 → đồ bây giờ" | Đoạn giữa kể ngắn; hai đầu đặt cạnh nhau cho dễ so |
| **Xếp hạng** | Tập tổng hợp, ví dụ "5 lần Anh Tư suýt toang ở Như Nguyệt" | Đi từ hạng thấp lên, hạng 1 để clip cuối, hook hứa trước hạng 1 |
| **Phủ định điều hiển nhiên** | What If, các tập lật lại hiểu lầm phổ biến | **Bắt buộc có bằng chứng**: chỉ bác bằng sử liệu mức A/B, mức C phải ghi "theo truyền tụng" |
| **Kiểm chứng** | "Đoán xem lính thời Lý ăn gì?" | Cho người xem đoán ở clip 1, lật kết quả ở clip cuối |
| **"Ai cũng từng thế"** | Chỉ dùng ở hậu kỳ, ghép nhanh nhiều cảnh | Không hợp clip Muse 10 giây một người nói; không dùng cho tập thường |

Các kiểu Hỏi–Đáp, Giải quyết vấn đề, List, Hướng dẫn từng bước ít hợp kênh kể chuyện, chỉ dùng khi có lý do rõ.
