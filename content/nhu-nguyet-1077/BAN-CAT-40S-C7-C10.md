# Bản cắt 40 giây cho Facebook: Như Nguyệt c7–c10 (13–16/12)

**Vì sao cắt:** tuần 05–11/12, tập lớn 78 giây chỉ được xem trung bình 26–43%. Tập nhỏ khoảng 40 giây được 48–55% (xem `../nghien-cuu/so-lieu-dang-bai.md`).

**Không phải tạo video mới.** Bản cắt chỉ lấy lại 4 trong 8 clip anh đã có, đổi hook thành câu hỏi nghịch lý. Phụ đề và chú thích phe giữ nguyên.

**Lệnh dựng:** chạy trong thư mục chứa clip. Đã chạy thử với clip giả, ra 39,2 giây, chữ hook hiện gọn.

```
python3 ../tools/tiktok.py nn1077-c7-dem-vuot-song-40s.plan.txt nn1077-c7-dem-vuot-song-40s.mp4
python3 ../tools/tiktok.py nn1077-c8-nam-quoc-son-ha-40s.plan.txt nn1077-c8-nam-quoc-son-ha-40s.mp4
python3 ../tools/tiktok.py nn1077-c9-tap-kich-dem-40s.plan.txt nn1077-c9-tap-kich-dem-40s.mp4
python3 ../tools/tiktok.py nn1077-c10-giang-hoa-40s.plan.txt nn1077-c10-giang-hoa-40s.mp4
```

| Ngày | Tập | Giữ clip | Mạch 40 giây | Hook mới |
|---|---|---|---|---|
| CN 13/12 | c7 Đêm quân Tống vượt sông | 2, 4, 7, 8 | Đá to bằng cái nồi → giặc kết bè vượt sông → đánh hai bên sườn, giặc rút → "Em cắm bốn mươi" | Quân Tống / vượt được sông… / sao lại quay về? |
| T2 14/12 | c8 Nam quốc sơn hà | 3, 4, 5, 8 | Tương truyền có tiếng đọc thơ → bài thơ (2 câu đầu) → bài thơ (2 câu sau) → "Em nhớ mỗi thế là đủ đứng lũy" | Một bài thơ / đọc giữa đêm / cả phòng tuyến / đứng dậy |
| T3 15/12 | c9 Đêm vượt sông tập kích | 1, 3, 5, 8 | "Con gì đi về đêm?" → tim đập như trống trận → trại giặc rối loạn → lỡ thuyền, "bơi như trâu" | Giặc chờ mình / qua sông… / mình qua thật, / lúc nửa đêm |
| T4 16/12 | c10 Giảng hòa (tập cuối) | 1, 2, 3, 8 | Đang thắng lại xin hòa → "mở cho nó một đường về" → triều Tống hiểu ra → sông Cầu hôm nay | Đang thắng… / sao lại / xin giảng hòa? |

## Cách đăng

- **Facebook: chỉ đăng bản 40 giây.** Bản 8 clip đầy đủ đưa lên YouTube.
  - Không đăng cả hai bản trên Facebook trong cùng một ngày. Lần trước bài Phòng tuyến bản 9h được 64,9K view, bản 19h chỉ 7,5K.
- **Thử khung 9h sáng với c8 (14/12).** Nam quốc sơn hà là tập dễ được chia sẻ nhất. Tập nhỏ n8 vẫn đăng 12h, nên c8 bản 40 giây lên 9h thay vì 19h.
  - Hôm đó lúc 19h không đăng thêm gì của Như Nguyệt.
  - So view 24 giờ của c8 với c7 để biết khung 9h có hơn không.
- **Dòng đầu mô tả bài trên Facebook = câu hook.** Ví dụ c7: "Quân Tống vượt được sông… sao lại phải quay về? 🌊", phần còn lại giữ như mô tả cũ.
- **Ảnh bìa:** dùng ảnh `.jpg` mà lệnh dựng tạo ra cùng tên video. Ảnh lấy từ khung đầu và có sẵn chữ hook.

## Sau 16/12

- Ghi lại xem trung bình của 4 bản 40 giây, so với c5, c6 (26–30%).
- Nếu bản 40 giây được từ 40% trở lên: từ tập 6 chuỗi Mông Cổ, tập lớn chỉ 6 clip, hook luôn là câu nghịch lý.
