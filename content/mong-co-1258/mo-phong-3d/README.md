# Mô phỏng 3D trận Bình Lệ Nguyên (17/1/1258)

Video dọc 1080×1920, 75 giây, 7 giai đoạn, kiểu cảnh drone trinh sát. Khoảng 3.650 đơn vị, mô phỏng lặp lại giống hệt mỗi lần chạy.

- `npm install`, `npm run build`: ra thư mục `dist/`, mở qua một máy chủ web bất kỳ. `npm run dev`: xem tại http://localhost:5173
- `node render.mjs 3`: quay ra `binh-le-nguyen.mp4` không cần card đồ họa (cần Playwright và FFmpeg), chậm.
- Trong trình duyệt: phím cách chạy/dừng, ← → đổi giai đoạn, F máy tự do, H ẩn bảng điều khiển, R quay MP4 (Chrome).
- Muốn làm trận khác: sửa `src/battle.config.js` (chữ, đội hình, đường máy quay, ánh sáng). Sông, lạch, đường nằm ở cuối `src/util.js`.

**Sử:** quân Mông Cổ từ bờ bắc, quân Trần giữ bờ nam; Triệt Triệt Đô vượt sông đánh trước, trái lệnh; A Truật cho bắn chân voi; voi quay đầu giẫm lên hàng quân mình; vua Trần xuống thuyền thoát (Wikipedia tiếng Anh, dẫn *An Nam chí lược*, *Nguyên sử*). Lê Phụ Trần khuyên vua, lấy ván che tên: theo ghi chú *Toàn thư* của kênh. **Dựng:** giờ giấc, đội hình, địa hình, số voi, phần trăm sức quân. Quân số thật chưa rõ.

## Lời dẫn

Câu chữ và giây bắt đầu ở `loi-dan/binh-le-nguyen.loi.txt`, đọc bằng `../../tools/giong_doc.py`, ghép bằng `node ghep-loi.mjs` ra `binh-le-nguyen-loi-dan.mp4`.
Nguồn: lệnh của Ngột Lương Hợp Thai và việc Triệt Triệt Đô trái lệnh theo *Nguyên sử* quyển 121; bắn voi theo *An Nam chí lược* quyển 4; Lê Phụ Trần theo *Toàn thư*.
