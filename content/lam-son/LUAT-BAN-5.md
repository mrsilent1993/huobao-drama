# Lam Sơn · luật bản 5 (anh duyệt 19/12/2026)

Áp từ tập 1 trở đi, cho cả chuỗi Lam Sơn và các chuỗi sau.

## 1. Clip 30 giây

Muse tạo thẳng một clip 30 giây, không cần cắt.
- **Tập nhỏ:** 1 prompt × 30 giây. Bốn nhịp gieo, đẩy, lật, chốt, mỗi nhịp khoảng 7,5 giây; giữ nguyên câu hài 16–22 chữ. Lời nhân vật trong các khoảng 0.4–7.0, 7.8–14.6, 15.4–22.2, 23.0–29.6 giây.
- **Tập lớn:** 2 prompt × 30 giây (khoảng 60 giây). Mỗi prompt 3 đoạn 10 giây, mỗi đoạn một người nói. Dẫn chuyện bắt đầu từ giây 0.8 của đoạn, nhân vật từ giây 0.4, kết trước giây 9.4.
- **Cách viết prompt:** mở bằng `Vertical 9:16 video, 30 seconds, …`, chia mốc `0-10s / 10-20s / 20-30s` (tập nhỏ `0-7.5s …`), cắt cứng giữa các đoạn khi đổi cảnh. Dòng `Audio` liệt kê từng câu kèm mốc giây và người nói.
- **Giới hạn:** tối đa 4 dòng `RULE - VERY IMPORTANT` mỗi prompt. **Cả prompt dưới 5.000 ký tự, kể cả phần useapi tự thêm cho từng ảnh** (mỗi ảnh mẫu người khoảng 270 ký tự). Kiểm tra bằng `doc_tap` + `dung_prompt` của `useapi_muse.py`.
- **Ảnh:** ảnh bối cảnh các đoạn sau đặt tên có `-canh` và đính kèm; prompt gọi "framed like image_N". Clip 2 nối từ khung cuối clip 1 (`<tập>-1-cuoi.png`) khi liền cảnh.
- **Tập trận dùng khối rút gọn** `LAM SƠN ARMY (as in its sheet)`, `MING ARMY (as in its sheet)`, `COSTUME AVOID` ngắn cho vừa 5.000 ký tự; ảnh mẫu trang phục vẫn đính kèm đủ.

## 2. Tập có trận: luật hào hùng

Áp cho Chính 2, 4, 5, 6, 7, 9, 10, 11.

| # | Luật cũ | Luật mới |
|---|---|---|
| 1 | Không nhạc nền | Có nhạc sử thi trong clip (trống trận, cồng đồng, kèn trầm, bè hợp xướng không lời), nhỏ xuống dưới lời |
| 2 | Không cờ | Cờ vải trơn không chữ, không hình: nghĩa quân chàm hoặc nâu, quân Minh đỏ sẫm |
| 3 | Không nói số quân | Được nói số theo sử sách, ghi nguồn; số chưa chắc thì không nói |
| 4 | Chèn 1–2 cảnh hài | Tập trận nghiêm trang hoàn toàn, hài để dành cho tập nhỏ |
| 5 | Mở và kết bằng tranh mực | Bỏ ở tập trận: mở thẳng vào toàn cảnh, kết bằng cẩu lên |
| 6 | Không quay vòng; lia nhanh một lần | Cho quay vòng quanh người anh hùng ở cao trào; cho lia nhanh, tăng giảm tốc |
| 7 | Mỗi đoạn kín lời 16–22 chữ | Mỗi clip 30 giây 1–2 câu ngắn và một tiếng hô; còn lại là trận, tiếng hô, nhạc |
| 8 | Vua, tướng chỉ thấy xa hoặc sau lưng, không nói | **(Anh chốt lại 20/12)** Vua, tướng thật vẫn **chỉ thấy xa hoặc từ sau lưng**, bóng ngược sáng, không bao giờ thấy mặt; **được nói bình thường** — câu dài, nhiều câu, nói ở nhiều đoạn để lấp khoảng trống, miễn là luôn quay lưng hoặc ở xa nên không thấy môi. Bỏ giới hạn 8 chữ. Lời vẫn là hư cấu, caption ghi rõ. Vẫn giữ: mỗi đoạn 10 giây chỉ một người nói, lời dứt trước giây 9.4 |
| 9 | Không cảnh chết | Cảnh rộng được thấy người ngã, giặc vỡ chạy, khiên giáo gãy; không cận cảnh cái chết |
| 10 | Không máu | Vẫn không máu; chỉ bùn, bụi, khói, lửa |

Khối dùng chung (bản 5): `EPIC WAR LOCK`, `MUSIC`, `LL` (Lê Lợi **chỉ thấy sau lưng hoặc bóng xa**: búi tó khăn sẫm, giáp vảy nâu sẫm trơn trên áo chàm, áo choàng sẫm, kiếm một lưỡi; không vàng, không rồng; không tả mặt).

**Luật nhân vật thật (mọi tập, chốt 20/12):** Lê Lợi, Lê Lai, Nguyễn Trãi, Trần Nguyên Hãn, Đinh Lễ, Lê Sát, Nguyễn Chích… và tướng Minh (Liễu Thăng, Vương Thông, Mộc Thạnh…) chỉ thấy từ xa hoặc sau lưng, không cận mặt. **Bỏ giới hạn 8 chữ:** họ được nói đủ dài để lấp đoạn, được nói ở nhiều đoạn, miễn là luôn quay lưng hoặc ở xa (không thấy môi). Lời là hư cấu, caption ghi rõ. Góc thấp và ngược sáng vẫn dùng được, miễn là quay từ sau lưng. Vẫn giữ: mỗi đoạn 10 giây chỉ một người nói, lời dứt trước giây 9.4.

## 3. Giữ nguyên ở mọi tập

- Không trẻ em. Không đếm bằng ngón tay. Không chữ, không phụ đề trên hình.
- Bên ta không ra kiểu Trung Quốc; quân Minh không bím tóc Mãn Thanh.
- Không sai niên đại. Anh Tư và cai đội không già đi.
- Không chế giễu quân giặc; giặc mạnh, kỷ luật thì chiến thắng mới hào hùng.
- Tập không có trận và các tập nhỏ: giữ luật cũ (không nhạc nền, không cờ), chỉ đổi sang clip 30 giây.
- Vua, tướng thật ở mọi tập: chỉ thấy xa hoặc sau lưng; được nói đủ dài, nhiều đoạn (xem luật 8, sửa 20/12).
- Khung chuỗi: **18 tập chính + 18 tập nhỏ** (Anh chốt 19/12), xem `KE-HOACH-18-TAP-BAN-5.md`.

## 4. Bản 6 (22/12/2026): thử từ tập 8

Áp cho các tập lớn viết lại từ tập 8. Phần nào khác mục 1–2 ở trên thì theo mục này. **Chưa kiểm chứng bằng clip thật**; nếu giọng vẫn lỗi thì xem lại.

- **Clip 15 giây**, mỗi clip một ý, nhiều nhất một người nói một lần. Tập thường 4 clip, tập trận 5 clip.
- ~~Khóa tiếng Việt trong prompt~~: bỏ, xem mục 5.
- **Mỗi clip có ảnh khung đầu riêng**, cắt thẳng, không nối khung. Clip nào lỗi thì tạo lại đúng clip đó.
- **Tập có trận lớn (anh dặn 22/12):** sống động, quy mô hoành tráng. Có một clip đánh riêng **không lời**, khoảng 5 cú cắt, xen cận cảnh nhỏ (dây nỏ, giọt sương, bàn chân trong bùn) với toàn cảnh hàng nghìn quân; ba lớp tiền cảnh, trung cảnh, hậu cảnh đều chuyển động.
- **Nói thẳng ai thắng, ai thua** ở clip sau trận.
- **Tên riêng khó** đưa lên chữ trên hình, hạn chế trong lời đọc.

## 5. Bản 7 (23/12/2026): hình riêng, lời riêng, trận trông như thật

Anh dặn 23/12: câu lời để chung prompt làm Muse vẽ theo câu lời, video không thực tế. Mục này đứng trên mục 1, 2 và 4. **Chưa kiểm chứng bằng clip thật.**

- **Prompt hình không có một câu lời nào**, kể cả lời nhân vật; chỉ tả thứ máy quay thấy và tiếng động tại chỗ. Khóa: `No narrator, no voice-over, no dialogue, no words in any language, no singing`.
- **Lời nằm ở phần B của tài liệu và file `.loi.txt`**, đọc bằng `tools/giong_doc.py` thành mp3, lồng khi dựng bằng dòng `loi:` trong `.plan.txt`.
- **Không nhép môi:** người có lời quay lưng, ở xa, hoặc ngậm miệng (lời Anh Tư là nghĩ thầm).
- **Tả thẳng, không ví von:** không viết "như nước lũ", "mưa tên", "biển người", "lau sậy bật tung"; Muse sẽ vẽ đúng chữ đó. Không viết ý nghĩa của cảnh vào prompt.
- **Trận vẫn đông và sống động nhưng thật:** vài trăm người thấy rõ, xa hơn thì mờ trong bụi; người có sức nặng, trượt, va nhau; tên nỏ ít, nhanh, khó thấy; không cháy nổ, không người bay, không quay chậm, không tia sáng.
- **Nhạc:** trong clip chỉ có trống trận rất nhỏ ở tập trận; bỏ bè hợp xướng.

## 6. Bản 8 (12/2026): giọng vào lại prompt, tách khối

Anh muốn clip có sẵn tiếng. Thay phần "không có câu lời nào" ở mục 5; các luật hình thật khác của mục 5 giữ nguyên. **Chưa kiểm chứng bằng clip thật.**

- Thứ tự prompt: hình → LOOK → khối `SOUND ONLY` ở cuối, có lệnh không minh họa lời.
- Lời chỉ nhắc thứ đã có trong cảnh hoặc ý trừu tượng; không nhắc trận khác, vật khác.
- Clip trận vẫn không lời. Mp3 trong `giong/` là bản dự phòng.

## 7. Bản 9 (12/2026): mỗi prompt một clip 20 giây

Anh chọn 20 giây một clip. Giữ nguyên cách tách khối ở mục 6. **Chưa kiểm chứng bằng clip thật.**

- Thêm một nhịp hành động thật ở giây 15–20, không kéo dài nhịp cũ.
- Lời khoảng 25–31 chữ, dứt trước giây 19. Clip trận lớn không lời.

## 8. Bản 10 (12/2026): mỗi tập chính đúng 60 giây

Anh chốt: **mỗi tập chính 60 giây = 3 clip × 20 giây.** Đổi độ dài clip thì phải đổi số clip theo. Độ dài tập nhỏ anh quyết sau.

- Clip 1: vì sao. Clip 2: đánh hoặc việc chính. Clip 3: kết quả, ai thắng ai thua.
- Clip trận: lời ngắn (câu hô hoặc ý nghĩ của Anh Tư), dứt sớm rồi để tiếng trận.
- Hai cảnh trong một clip nối bằng cắt thẳng, ghi rõ giây cắt. Ảnh khung đầu của bản 7 dùng lại được.

## 9. File .txt cho tool tạo hàng loạt

Tool của anh nhận mỗi dòng một video, không kèm ảnh. Xuất bằng `python3 tools/xuat_txt.py <tập>.md`, file nằm ở `lam-son/txt/`: 4 dòng, mỗi dòng 15 giây (bản 11), nhân vật tả bằng chữ, không nhắc `image_N` và không nhắc "cùng chỗ" với clip khác.

## 10. Cảnh trận phải đông (từ 26/12 theo mục 14: đông nhưng giãn) (anh phản hồi 25/12: tập 14 bản đầu quá ít quân)

- Mở prompt bằng quy mô trận đánh; có khối `SCALE`: đông kín từ trước ống kính tới chân trời, không bao giờ là nhóm nhỏ.
- Clip trận 4–5 cảnh, ít nhất 2 cảnh rộng từ trên cao, mỗi cảnh từ 4 giây. Không viết "một người, rồi mười người", không viết "vài chục người".
- Cảnh cận cũng phải thấy đám đông phía sau. Tiếng trận và trống lớn lên khi hai quân chạm nhau.
- Vẫn giữ hình thật: không cháy nổ, không người bay, không mưa tên.

## 11. Bản 11: 15 giây mỗi clip (anh yêu cầu 25/12)

- Một tập chính = 4 clip × 15 giây = 60 giây. Lời phải dứt trước giây 14.
- Tập có trận: clip 1 lý do, clip 2 vào trận (có một câu ngắn), clip 3 trận chính (không lời, chỉ tiếng trận), clip 4 ai thắng.
- Clip trận chỉ 2–3 cảnh, ít nhất một cảnh rộng từ trên cao dài 7 giây trở lên.

## 12. Rút từ clip Muse thật đầu tiên (tập 14 clip 5, bản 10 giây, 25/12)

- **Được:** giọng tiếng Việt đọc đúng, quân đông. Giữ khối `VOICE-OVER - REQUIRED`.
- **Hỏng:** quân ta và giặc đứng lẫn nhau trước cổng, xếp hàng như diễu hành, quân ta trông như kéo vào thành; cờ có chữ; thành giống cung điện Trung Hoa.
- **Vì:** một cảnh nhét cả hai bên cùng đi về một cổng, cộng câu "đông kín tới chân trời" và "đội quân đi về phía thành".
- **Luật:** mỗi cảnh ghi rõ ai ở đâu, ai không được có mặt. Cảnh tháo chạy chỉ có giặc; quân ta ở cảnh sau, cách một khoảng đất trống. Thêm khối `NOT A PARADE`. Không dùng "row behind row", "columns". Tả thành bằng tường gạch, một cổng mái thấp, không lầu, không rồng.
- Khối `SCALE` chỉ dùng cho cảnh trận, không dùng cho cảnh tháo chạy.


## 13. Hai người nói trong một clip (rút từ 3 clip thật tập nhỏ 2, 25/12)

- **Được:** Muse tạo hai giọng khác nhau, đọc đúng lời.
- **Hỏng:** cảnh 2 và 3, máy cận mặt cai đội lúc Anh Tư nói, nên cai đội nhép luôn câu của Anh Tư.
- **Luật:** mỗi cú máy chỉ thấy mặt **người đang nói**; người kia ở ngoài khung hoặc quay lưng. Viết thành 2 cú, cắt thẳng ở quãng nghỉ giữa hai câu. Không đẩy máy vào mặt người không nói. Tối đa một câu mỗi người trong một clip.
- Mẫu: `tools/mau-prompt/nho-01-03.py`. **Cách mới chưa kiểm chứng bằng clip thật.**
- Lỗi khác trong 3 clip: cổng trại tự hiện tấm biển (ghi "không biển, không bảng"); cai đội nhắm được mắt dù câu thoại nói không nhắm được.

## 14. Quân đông nhưng giãn, hoành tráng và hào hùng (anh dặn 26/12)

- Thay ý "đông kín tới chân trời" ở mục 10. Không viết kín đường, chật khung, `packed`, `dense`, `crowds behind crowds`.
- Tả quân bằng **nhiều toán 20–40 người**, người cách người vài bước, giữa các toán thấy cỏ, nước, đất. Toán gần to, toán xa nhỏ dần trong sương: nhờ vậy vẫn thấy đông.
- Hoành tráng đến từ núi sông rộng, trời, nắng xiên, bụi, voi, máy thấp cho người cao lớn, trống trận và cồng. Hào hùng đến từ hành động: rút kiếm, cùng bật dậy, lao xuống, giơ giáo.
- Khối dùng chung: `SPREAD` và `EPIC` trong `tools/mau-prompt/cap-1-3.py`. **Chưa kiểm chứng bằng clip thật.**

## 15. Không để Anh Tư nhập vào nhân vật khác (rút từ clip thật nhỏ 5, clip 3, 27/12)

- **Hỏng:** Lê Lai hiện ra với mặt Anh Tư. **Nguyên nhân có thể:** cùng áo nâu, búi tóc; giọng Anh Tư kể; prompt không ghi Anh Tư vắng mặt.
- **Luật:** nhân vật mới phải khác Anh Tư ở tuổi, vóc người, màu áo. Clip không có Anh Tư thì dùng khối `ONLY THESE PEOPLE` tả những người có mặt (không nhắc tên hay nét mặt Anh Tư, kể cả để cấm), và giao lời cho người dẫn. Clip có cả hai thì tách hai cú, mỗi cú một người.
- Áo Lê Lai: vàng, theo *Lam Sơn thực lục*. Ghi thêm `never red, never orange`, đèn sáng nhạt để vàng không ngả cam. **Chưa kiểm chứng bằng clip thật.**

## 16. Một cú máy chỉ một bên, không trộn cận vài người với toàn cảnh đại quân (anh báo lớn 7, clip 2, 27/12)

- **Hỏng:** anh báo clip không hợp lý. **Nguyên nhân có thể:** một cú liền vừa cận vài người, vừa bay lên, vừa quay vòng, vừa hiện cả hai bên; khối `SPREAD` (đại quân hàng nghìn) đi kèm cảnh vài người mệt; vừa ghi "no wounds" vừa tả người băng vết thương.
- **Luật:** cảnh cận và toàn cảnh tách hai cú. Khối `SPREAD` chỉ dùng khi quân đông thật sự là chủ thể. Bị vây ban đêm: chỉ cho thấy đuốc trên sườn núi, không vẽ lính giặc. Dùng `tran=3` cho cảnh trận tĩnh. **Chưa kiểm chứng bằng clip thật.**

## 17. Clip nào Anh Tư kể thì phải thấy Anh Tư (anh báo nhỏ 12, clip 3 và 4, 27/12)

- **Hỏng:** clip 3 không ra dáng Anh Tư (đứng chung cai đội, quay hơi xa); clip 4 không có Anh Tư trong prompt.
- **Luật:** đưa khối `MAIN CHARACTER` lên đầu, Anh Tư là người duy nhất gần máy, quay từ thắt lưng trở lên, thấy rõ mặt. Người khác chỉ thấy lưng hoặc mờ ở mép khung. Clip chốt của tập nhỏ nên có Anh Tư. **Chưa kiểm chứng bằng clip thật.**

## 18. Không ghi năm bằng số trong prompt (anh báo Muse đọc sai năm, 28/12)

- Phần tả cảnh bỏ hẳn năm, chỉ để mùa và "early fifteenth century". Năm chỉ nằm trong câu lời, viết đủ chữ: "một nghìn bốn trăm hai mươi sáu", không viết tắt "hai sáu".
- Câu lời có năm thì kèm khối `THE YEAR`. Làm tự động bằng `tools/mau-prompt/bo_nam.py` (chạy được thẳng trên file .txt). **Chưa kiểm chứng bằng clip thật.**

## 19. Người chưa biết sử phải hiểu ngay (anh báo nhỏ 7 và lớn 13, 30/12)

- Mỗi clip trả lời một câu: ai đang làm gì, vì sao, rồi sao. Lời nối nhau bằng nguyên nhân và kết quả.
- Mỗi tập tối đa một tên tướng, một địa danh. Tên khác thay bằng "quân ta", "giặc", "nước láng giềng".
- Hình phải thấy đúng việc lời đang kể: nói trở mặt đánh úp thì phải thấy cảnh đánh úp.

## 20. Tập đánh lớn: khối `LON` và ba tầng quy mô (anh báo lớn 16 chưa hoành tráng, 30/12)

- Tường, tháp, voi khổng lồ bên người nhỏ; cận, trung, xa đều có chuyển động; lửa, khói, chớp, mặt trời mọc. Mỗi clip một hình lớn hơn clip trước.
- Khoảng lặng nửa giây trước hiệu lệnh, đỉnh ở clip 6. **Chưa kiểm chứng bằng clip thật.**
