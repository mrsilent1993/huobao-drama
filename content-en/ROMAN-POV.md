# Seri POV La Mã (tài khoản X riêng)

**Đã chốt (08/12/2026):**

| Mục | Chốt |
|---|---|
| Format | Video 20 giây không lời (2 clip × 10 giây, `tools/short20.py`) |
| Người kể | Một lính lê dương hư cấu, kể đời mình ở ngôi thứ nhất qua chữ mở, chữ kết và bài đăng. Không lộ mặt (góc nhìn thứ nhất) |
| Tài khoản | Riêng, không chung với Dave |
| Giờ đăng | 21h giờ Việt Nam, luôn ghi nhãn AI |

**Luật:** không máu, không cảnh chết, không mặt trẻ em, không cờ, không chữ trong video. Nhân vật thật (Trajan…) chỉ ở xa hoặc quay lưng. Tránh chủ đề Thập tự chinh.

## Danh sách tập (theo đời người lính)

| Tập | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | `shorts/roman-ep01-recruit/` | Ngày đầu tân binh: kiếm gỗ, khiên mây nặng gấp đôi | Có prompt |
| 2 | (dự kiến) | Tập bơi qua sông và hành quân 20 dặm trong 5 giờ | |
| 3 | `shorts/roman-101/` | Hành quân vào Dacia năm 101, dựng trại tối | Có prompt |
| 4 | (dự kiến) | Ăn uống: bánh mì, cháo lúa mì, posca | |
| 5 | (dự kiến) | Xây đường La Mã | |
| 6 | (dự kiến) | Ngày lĩnh lương (lương muối là hạng C, cần nói rõ) | |
| 7 | (dự kiến) | Giải ngũ sau 25 năm, nhận đất | |

Chuỗi phụ sau đó: Colosseum, Pompeii trước ngày núi lửa.

## Quy trình mỗi tập

1. Viết `shorts/<slug>/short.py`, chạy `python3 content-en/tools/short20.py build ...`, phải ra `bad 0`.
2. Xuất Word/PDF, gói zip cho Muse.
3. Anh làm clip 1 trên Muse/Flow → `short20.py lastframe` → làm clip 2 bằng ảnh khung cuối → `short20.py finish`.
