# X — Bài nhiều like nhất về kỹ thuật quay, hình ảnh, style video (12/12/2026)

Tiêu chí (Anh chốt lại 12/12 20:33): không cần hợp kênh, lấy bài nhiều like nhất, nội dung càng đa dạng càng tốt, xếp hạng theo lượt thích/tương tác. Bỏ bài bán khóa học thuần túy; bài viral có giá trị kỹ thuật thật thì giữ và ghi chú.

Lưu ý nguồn: muse-xkit search hôm nay bị giới hạn (Exa 429, Nitter trống, FxEmbed search 503), nên danh sách dựa trên các vòng search thành công + đọc trực tiếp từng bài để lấy số like thật + tìm web bổ sung. Số like là tại thời điểm kiểm tra 12/12/2026, trừ khi ghi khác.

---

## 1. @showheyohtaki — Từ điển tên gọi chuyển động máy quay & chuyển cảnh — 8.371 like
- Ngày: 11/10/2026. 624.000 view, 13.300 bookmark (số tại 06/11/2026).
- Link thư viện: https://github.com/showheyohtaki/motion-prompt (gallery: showheyohtaki.github.io/motion-prompt)
- Kỹ thuật: vấn đề lớn nhất khi chỉ đạo AI không phải thiếu ý tưởng mà không biết chuyển động đó tên là gì. Bài liệt kê tên chuẩn (dolly in khác zoom in, rack focus, whip pan, match cut, FPV...) kèm clip mẫu; sau đó thành thư viện 192 thuật ngữ, mỗi thuật ngữ có clip chuyển động, định nghĩa 1 dòng và prompt mẫu, gồm cả gói cinematography styles & lighting.
- Giá trị: gọi đúng tên + thêm thời lượng, cường độ, vật chuyển động thì AI làm gần ý hơn hẳn so với "làm đẹp hơn đi".

## 2. @PJaccetturo (PJ Ace) — Hậu trường phim AI Nexus, prompt & quy trình đầy đủ — 4.953 like
- Ngày: 30/10/2026. 517.386 view.
- Link: https://x.com/PJaccetturo/status/2116160696971088319
- Kỹ thuật: thread 13 bài mở toàn bộ quy trình làm phim AI dài: phát triển look nhân vật qua nhiều vòng thiết kế (bản photorealistic thắng bản cách điệu), tạo asset từng cảnh trước, prompt viết theo cấu trúc SCENE CONTEXT + OUTPUT (16:9, 10 giây, 5 shot, mỗi shot 2 giây, hard cut). Một prompt chứa nhiều shot cắt cứng thay vì một cú máy dài.
- Giá trị: mẫu prompt đa shot trong một lần generate, và cách khóa look nhân vật trước khi quay.

## 3. @techhalla — Seedance 2.0 prompt đầy đủ, phần I — 3.035 like
- Ngày: 31/03/2026.
- Link: https://x.com/techhalla/status/2038698494970433787
- Kỹ thuật: prompt mẫu chuẩn mực được cộng đồng lưu trữ lại nhiều nhất: khai báo Style, Camera, Lighting, Audio riêng từng dòng, chú thích ảnh tham chiếu, rồi timeline từng giây với cỡ cảnh ghi trong ngoặc vuông. Một cú tracking POV liên tục không cắt.
- Giá trị: khung prompt 15 giây chia nhịp 0–3 / 3–8 / 8–12 / 12–15, mỗi nhịp một hành động + một chỉ thị máy quay.

## 4. @simonecanciello — Thay người trong video bằng character sheet — 1.641 like
- Ngày: 16/10/2026. 139.615 view.
- Link: https://x.com/simonecanciello/status/2111099437065855376
- Kỹ thuật: đa số video không cần prompt dài, chỉ cần câu "replace the person in {video} with the person in {character sheet}". Điều kiện là character sheet phải chuẩn: prompt tạo sheet 6 góc (toàn thân trước/ngang/sau + cận mặt trước/ngang/sau), giữ 100% mặt, tóc, dáng, trang phục, nền xám nhạt, sáng đều, đính kèm 2–3 ảnh nhân vật.
- Giá trị: cách rẻ nhất để giữ nhân vật nhất quán, và lỗi thường gặp là sheet độ phân giải thấp làm hỏng chất lượng video cuối.

## 5. @techhalla — Seedance 2.0 prompt, phần II (thảm bay Beirut) — 902 like
- Ngày: 31/03/2026. 262.403 view.
- Link: https://x.com/techhalla/status/2038922299152212250
- Kỹ thuật: phong cách Gritty Cine Verité, ống kính 35mm cầm tay rung nhẹ tự nhiên, nắng trưa Địa Trung Hải tương phản cao, haze thể tích, âm thanh không gian (gió, vải vỗ, tiếng tên lửa xa). Vật lý được viết vào prompt: thảm lún xuống dưới sức nặng rồi mới ổn định.
- Giá trị: "lỗi" của máy quay thật (rung tay, cháy sáng) chính là thứ làm video trông như quay thật.

## 6. @_OAK200 — Casting thử nhân vật AI trước khi quay — 829 like
- Ngày: 21/06/2026. 95.285 view.
- Link: https://x.com/_OAK200/status/2068778344020074646
- Kỹ thuật: character sheet chỉ cho biết nhân vật trông thế nào, không cho biết họ diễn ra sao. Quy trình: Midjourney tạo nhân vật, GPT Image 2 dựng sheet, system prompt casting tạo vai diễn, thoại và điểm kích hoạt giọng, Seedance 2.0 quay buổi thử vai để kiểm tra giọng, cảm xúc, biểu cảm, thần thái trước khi vào sản xuất.
- Giá trị: thêm một khâu kiểm tra diễn xuất rẻ tiền trước khi đốt credit quay thật.

## 7. @HaileyAILabs — 13 phong cách hình ảnh, prompt đầy đủ — 796 like
- Ngày: 11/12/2026.
- Link: https://x.com/haileyailabs/status/2131305004455846239
- Kỹ thuật: luận điểm "hào cạnh tranh tiếp theo của AI video là thẩm mỹ". 13 phong cách có độ nhận diện cao (bột màu châu Âu, búp bê len stop-motion, đất sét, siêu thực tự nhiên, 3D phương Đông trong trẻo, cắt giấy, cel cổ điển...), mỗi phong cách có prompt tái sử dụng + prompt mẫu + gợi ý chuyển động image-to-video. Đã lưu trọn bộ tại thu-vien-13-phong-cach-ai-video.md.
- Giá trị: thư viện style dùng ngay, phần "cấm" trong prompt (cấm mặt anime, cấm 3D nhựa, cấm filter vàng) là thứ giữ phong cách không trôi.

## 8. @abxxai — Video AI không trông như AI: prompt cả lỗi quay điện thoại — 339 like
- Ngày: 09/12/2026. 53.384 view. Ghi chú: thread có chèn link mời đăng ký nhận credit, nhưng phần kỹ thuật thật và đầy đủ.
- Link: https://x.com/abxxai/status/2130684137736655177
- Kỹ thuật: ngừng đòi hoàn hảo, hãy prompt những lỗi người thật mắc khi quay điện thoại. Mở đầu bằng character sheet 3 phần 16:9, nền studio xám, da có kết cấu thật, vải nhăn tự nhiên, giả lập phim 35mm hạt mịn, màu trầm.
- Giá trị: hướng ngược với "cinematic 8k" — độ không hoàn hảo có kiểm soát tạo cảm giác thật.

## 9. @F8Q75WZwaibw — Video 4K60fps bằng Muse + Blender, tiếp sức 6 giai đoạn — like chưa kiểm chứng
- Ngày: 11/12/2026. Ghi chú: bài bán tài liệu note 480 yên, giữ lại vì tư duy quy trình có giá trị thật.
- Link: https://x.com/f8q75wzwaibw/status/2131222831950422302
- Kỹ thuật: video AI hỏng vì giao một AI làm hết mọi khâu. Giải pháp tiếp sức: mỗi công cụ chỉ làm khâu giỏi nhất (tạo khung hình chuẩn, Blender kiểm tra không gian 3D và thị sai, image-to-video, nối, nâng chất lượng), thứ tự và tiêu chuẩn đạt viết thành skill để chất lượng lặp lại được.
- Giá trị: khâu kiểm tra không gian bằng 3D trước khi generate là ý tưởng ít người làm.

---

## Mẫu số chung rút ra từ các bài nhiều like nhất

1. Gọi đúng tên chuyển động máy quay thay vì mô tả cảm tính (bài số 1, 8.371 like — cao nhất).
2. Prompt chia nhịp theo giây, mỗi nhịp một hành động + một chỉ thị máy quay (số 2, 3, 5).
3. Khóa nhân vật bằng character sheet chuẩn trước, diễn thử trước khi quay thật (số 4, 6, 8).
4. Độ thật đến từ lỗi có kiểm soát: rung tay, cháy sáng, da có kết cấu, vải nhăn (số 5, 8).
5. Phong cách là hào cạnh tranh: prompt style phải có cả phần "cấm" để không trôi về mặc định của model (số 7).
6. Quy trình tiếp sức nhiều công cụ thắng một prompt thần thánh (số 9).
