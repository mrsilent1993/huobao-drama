# Hướng dẫn cho phiên Claude trên máy anh: tạo video bằng Muse, kiểm tra, ghép

Dán nguyên file này (hoặc câu "Đọc content/HUONG-DAN-COWORK-MUSE.md rồi làm tập …") vào phiên Claude chạy trên máy anh
(app Claude Desktop / Cowork, đã bật **Computer use**), mở trong thư mục repo `huobao-drama`.

## 0. Chuẩn bị (một lần mỗi phiên)
1. `git fetch origin claude/focused-hypatia-lm855k && git checkout claude/focused-hypatia-lm855k && git pull`
2. Cần có `python3` và `ffmpeg` trên máy (`ffmpeg -version`). Thiếu thì báo anh, không tự cài khi chưa hỏi.
3. Luật an toàn:
   - Không hỏi, không đọc, không gửi khóa API của Muse; Muse chỉ dùng trên máy anh (app hoặc localhost), không mở đường hầm ra ngoài.
   - Không bấm link lạ trong email hay tin nhắn. Không thanh toán, không mua thêm lượt tạo khi chưa hỏi anh.
   - Mỗi clip tạo lại tối đa 3 lần; quá thì dừng và báo anh.

## 1. Lấy file của một tập
Mỗi tập có một thư mục prompt: `content/xuat/txt/<base>/` (ví dụ `nn1077-c6-chi-lang-duong-den-song`):
- `00-doc-truoc.txt`: thứ tự làm và cảnh của từng clip. **Đọc trước.**
- `anh-canh-XX.txt`: prompt ảnh khung đầu từng cảnh. `anh_tu_ref.jpg`: ảnh mẫu Anh Tư (chỉ dùng khi tạo ảnh khung đầu).
- `clip-NN.txt`: prompt video từng clip.
Kịch bản đầy đủ và file dựng: `content/nhu-nguyet-1077/<base>.md` và `<base>.plan.txt`.

## 2. Tạo trong Muse
1. Tạo ảnh khung đầu từng cảnh (một lần mỗi cảnh), lưu `content/nhu-nguyet-1077/muse/<base>/canh-XX.png`.
   Cảnh có Anh Tư: đính kèm `anh_tu_ref.jpg` khi tạo ảnh.
2. Từng clip: dán nguyên nội dung `clip-NN.txt`, chỉ đính kèm ảnh khung đầu của cảnh đó (KHÔNG đính kèm `anh_tu_ref.jpg`).
3. Tập nhỏ làm liên tục (md có mục "Làm liên tục"): clip sau dùng **khung cuối của clip trước** làm ảnh đầu:
   `python3 content/tools/khung_cuoi.py <file clip trước>.mp4` → ra `<tên>-cuoi.png`.
4. Lưu video đúng tên: `content/nhu-nguyet-1077/muse/<base>/<base>-<số clip>.mp4`.

## 3. Kiểm tra từng clip trước khi báo anh
- Cắt 5 khung: `ffmpeg -v error -i X.mp4 -vf "fps=0.5,scale=360:-1" muse/<base>/kt/X-%02d.jpg`, xem từng ảnh.
- Loại nếu có: cờ, chữ, máu, người ngã hay chết; mặt, tay, vũ khí biến dạng; cảnh nhảy về đầu (clip nối liền);
  quân phục sai thời (lính Lý đội mũ sắt, áo giáp tấm); Lý Thường Kiệt hay tướng thật lộ mặt; vua rõ mặt.
- Lời thoại: đúng câu trong kịch bản, tiếng Việt giọng Bắc, đúng người nói. Không tự nghe được thì ghi "cần anh nghe".
- Độ dài khoảng 10 giây (`ffprobe -v error -show_entries format=duration -of csv=p=0 X.mp4`).

Báo anh theo bảng: clip · đạt/chưa · lý do · đề xuất (tạo lại, sửa prompt chỗ nào). Chờ anh duyệt.

## 4. Ghép khi anh đã duyệt
```
cd content/nhu-nguyet-1077/muse/<base>
cp ../../<base>.plan.txt .
python3 ../../../tools/tiktok.py <base>.plan.txt <base>.mp4
```
Trailer nhanh và trailer 30 giây thêm `--chi tiktok` (file ra `<base>-tiktok.mp4`).
Xem lại 3–4 khung của bản ghép (phụ đề, hook, chữ kết), rồi báo anh đường dẫn file. Không đăng lên mạng xã hội.

## 5. Không commit video
Thư mục `content/nhu-nguyet-1077/muse/` chỉ để trên máy anh, không `git add` (file nặng).
