# Seri POV La Mã (tài khoản X riêng)

**Đã chốt (08/12/2026):**

| Mục | Chốt |
|---|---|
| Format | Video 20 giây (2 clip × 10 giây, `tools/short20.py`), giọng theo công thức bên dưới |
| Người kể | Một lính lê dương hư cấu, kể đời mình ở ngôi thứ nhất qua chữ mở, chữ kết và bài đăng. Không lộ mặt (góc nhìn thứ nhất) |
| Tài khoản | Riêng, không chung với Dave |
| Giờ đăng | 21h giờ Việt Nam, luôn ghi nhãn AI |

**Công thức giọng (chốt 08/12/2026): 80% tiếng Anh + 20% khẩu lệnh Latin**
- Lính nói tiếng Anh: giọng trầm, mệt, như đang nghĩ trong đầu; 2–4 câu mỗi tập, mỗi câu tối đa 8 từ. Không giảng lịch sử.
- Đúng 1 khẩu lệnh Latin mỗi tập: centurion hô từ xa, 1–3 từ, phụ đề tiếng Anh trong ngoặc vuông, ví dụ `Testudo!` → `[Form the tortoise!]`.
- **Kênh tiếng Anh: mọi lời nói là tiếng Anh (trừ 1 khẩu lệnh Latin), không bao giờ tiếng Việt.** Mỗi prompt có dòng khóa `SPOKEN LANGUAGE: ENGLISH ONLY ... NEVER Vietnamese`. Gói zip cho Muse chỉ chứa prompt tiếng Anh, không kèm ghi chú tiếng Việt.
- Không ai mấp máy môi trên hình (giọng trong đầu, người hô ở ngoài khung hình). Khối giọng cố định nằm trong `tools/short20.py` (`VOICE_EN`, `VOICE_LA`), bộ kiểm tra tự bắt lỗi số câu, số từ, thời lượng.

**Luật:** không máu, không cảnh chết, không mặt trẻ em, không cờ, không chữ trong video. Nhân vật thật (Trajan…) chỉ ở xa hoặc quay lưng. Tránh chủ đề Thập tự chinh.

## Danh sách 42 tập phần 1 (đăng 3 tập/ngày, 14 ngày)

Lịch đăng giờ VN: **21h** (tập mạnh nhất) · **1h** (kỹ thuật/đời thường) · **5h** (thử hook mới). Hẹn giờ bằng lịch đăng của X. Từ tuần 3 mới cân nhắc thêm khung 7h.

### Mạch 1: Đời lính lê dương (10)
| # | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | `shorts/roman-ep01-recruit/` | Tân binh: kiếm gỗ, khiên mây nặng gấp đôi | Có prompt |
| 2 | `shorts/roman-ep02-swim/` | Tân binh phải biết bơi qua sông | Có prompt |
| 3 | `shorts/roman-101/` | Hành quân vào Dacia năm 101, dựng trại tối | Có prompt |
| 4 | `shorts/roman-ep04-food/` | Bữa ăn: tự xay bột, bánh, thịt lợn muối, rượu chua | Có prompt |
| 5 | `shorts/roman-ep05-road/` | Làm đường trên vách hẻm Danube (năm 100) | Có prompt |
| 6 | `shorts/roman-ep06-pay/` | Ngày lĩnh lương, bị trừ gần hết (không phải lương muối) | Có prompt |
| 7 | `shorts/roman-ep07-testudo/` | Bên trong đội hình rùa (buổi tập) | Có prompt |
| 8 | `shorts/roman-ep08-watch/` | Gác đêm, mật khẩu đổi mỗi tối | Có prompt |
| 9 | `shorts/roman-ep09-baths/` | Nhà tắm nóng trong doanh trại | Có prompt |
| 10 | `shorts/roman-ep10-discharge/` | Giải ngũ sau 25 năm, nhận đất hoặc tiền (gọi lại tập 1) | Có prompt |

### Mạch 2: Chiến dịch Dacia (6)
| # | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 11 | `shorts/roman-ep11-pontoon/` | Vượt sông Danube trên cầu thuyền, năm 101 | Có prompt |
| 12 | `shorts/roman-ep12-bridge/` | Xây cầu Trajan ở Drobeta | Có prompt |
| 13 | `shorts/roman-ep13-mountains/` | Lên núi tới Sarmizegetusa, năm 106 (chỉ thấy thành từ xa) | Có prompt |
| 14 | `shorts/roman-ep14-scorpion/` | Tập bắn nỏ xoắn scorpio | Có prompt |

| 15 | `shorts/roman-ep15-winter/` | Mùa đông ở Britannia, nhận gói tất (thư Vindolanda) | Có prompt |
| 16 | `shorts/roman-ep16-triumph/` | Diễu hành khải hoàn ở Rome năm 107 (Trajan chỉ thấy từ xa) | Có prompt |

### Mạch 3: Kỹ thuật La Mã (8)
| # | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 17 | `shorts/roman-ep17-harbour/` | Xây cảng Centumcellae giữa biển bằng bê tông tro núi lửa | Có prompt |
| 18 | `shorts/roman-ep18-aqueduct/` | Đo dốc bằng chorobates, groma; làm cống dẫn nước | Có prompt |
| 19 | `shorts/roman-ep19-ditch/` | Hào chữ V và rãnh bẻ cổ chân | Có prompt |
| 20 | `shorts/roman-ep20-arch/` | Dựng vòm đá, giây phút tháo khung gỗ | Có prompt |
| 21 | `shorts/roman-ep21-colosseum/` | Lính đi phép, lần đầu bước vào Colosseum | Có prompt |

| 22 | `shorts/roman-ep22-marriage/` | Lính bị cấm cưới vợ đến năm 197 | Có prompt |
| 23 | `shorts/roman-ep23-mules/` | Vì sao lính bị gọi là "con la của Marius" | Có prompt |
| — | `shorts/roman-camp-30s/` | Trại hành quân 30 giây, bản hoành tráng | Có prompt |

Còn lại: 24 Đèn hải đăng và cảng Trajan ở Portus · Cần cẩu chạy bằng bánh xe người đạp · Hệ thống sưởi dưới sàn

### Mạch 4: Đời thường ở Rome (8)
25 Ở nhà tập thể insula tầng 5 · 26 Nhà vệ sinh công cộng ngồi chung · 27 Quán ăn đường phố (thermopolium) · 28 Chợ Trajan · 29 Nhà tắm công cộng · 30 Xe chở hàng chỉ được vào thành ban đêm · 31 Đội cứu hỏa vigiles · 32 Xem đua xe ở Circus Maximus

### Mạch 5: Pompeii trước ngày núi lửa (5)
33 Sáng ở tiệm bánh · 34 Quán rượu và chữ vẽ tường (không quay chữ) · 35 Nhà giàu có vườn và tranh tường · 36 Động đất nhỏ, không ai để ý · 37 Buổi trưa cuối cùng, ngọn núi bốc khói ở xa (dừng trước thảm họa)

### Mạch 6: Đấu trường (5)
38 Hầm dưới Colosseum, thang nâng thú · 39 Trường đấu sĩ: tập với kiếm gỗ (gọi lại tập 1) · 40 Bác sĩ của đấu sĩ, ăn đậu và lúa mạch · 41 Tấm bạt che nắng velarium do lính thủy kéo · 42 Buổi sáng trước khi đấu trường mở cửa (không cảnh chết)

**Thứ tự đăng (gợi ý, 21h · 1h · 5h):** ngày 1: tập 1, 5, 2 · ngày 2: tập 3, 4, 7 · ngày 3: tập 6, 9, 8 · ngày 4: tập 11, 12, 14 · ngày 5: tập 13, 15, 10 · ngày 6: tập 16, 17, 19 · ngày 7: tập 21, 18, 20. Sau 3 ngày so hook thắng/thua rồi chỉnh.

## Luật hook (chốt 20/12/2026)

Chữ mở trên video và **dòng đầu bài đăng** dùng cùng một ý (trên X, chữ bài đăng được đọc trước khi video chạy).
- Tối đa 8 từ; mỗi dòng chữ trên video tối đa 30 ký tự.
- Phải có ít nhất một: **sự thật ngược điều người ta tưởng**, **con số lạ**, hoặc **câu hỏi "why"**.
- Không mở bằng "Day…" hay "POV…" (kiểu nhật ký, quá nhiều kênh dùng). Bộ kiểm tra chặn.
- Lời giải nằm trong video trước giây 20; chữ kết là câu trả lời.

## Quy tắc đăng bài trên X (chốt 08/12/2026, theo tài liệu chiến lược của anh)

| Việc | Quy tắc | Độ chắc |
|---|---|---|
| Hashtag | **0 hashtag.** Từ khóa viết tự nhiên trong bài ("Roman legionary", "Trajan", "Dacia"). Bộ kiểm tra chặn từ 2 hashtag | B: X đã bỏ ưu tiên hashtag, nhưng số liệu chính xác không công bố |
| Câu cuối bài | Luôn là câu hỏi, ngay trước nhãn "AI-generated". Bộ kiểm tra bắt lỗi | A (cách làm), hiệu quả cụ thể là B |
| 60 phút đầu | Anh **trả lời mọi bình luận**, trả lời bằng câu hỏi lại để kéo dài hội thoại | B: bộ xếp hạng X công khai năm 2023 cho điểm "tác giả trả lời bình luận" rất cao; mô hình 2026 có thể khác |
| Hook 0–3 giây | Frame đầu đã có hành động (tay đang làm gì đó), chữ mở hiện ngay | A (nguyên tắc chung) |
| Không làm | Không dùng app tăng tương tác giả, không tự trả lời bài của mình bằng tài khoản phụ | Có thể bị phạt |

Các con số trọng số ("reply 5–20 điểm", "copy link ~20 điểm", tên mô hình "Phoenix") trong tài liệu tổng hợp: em xếp **hạng C** cho đến khi kiểm được với mã nguồn X công khai.

## Quy trình mỗi tập

1. Viết `shorts/<slug>/short.py`, chạy `python3 content-en/tools/short20.py build ...`, phải ra `bad 0`.
2. Xuất Word/PDF, gói zip cho Muse.
3. Anh làm clip 1 trên Muse/Flow → `short20.py lastframe` → làm clip 2 bằng ảnh khung cuối → `short20.py finish`.

## Nhật ký số liệu X

| Ngày chụp | Kỳ | Lượt xem | Tương tác % | Người tương tác | Vào hồ sơ | Trả lời | Thích | Đăng lại | Dấu trang | Chia sẻ | Follower xác minh | Lượt xem xác minh 90 ngày |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/12/2026 | khoảng 5–11/12 | 1.772 | 2,8% | 50 | 21 | 6 | 23 | 0 | 0 | 0 | 257/500 | khoảng 37K/500K (đọc từ thanh, hạng B) |

Mục tiêu bật kiếm tiền: cần thêm 243 follower xác minh và khoảng 463K lượt xem xác minh trong 90 ngày (khoảng 5.200 lượt/ngày, hiện khoảng 250/ngày). Trả lời bình luận không được tính.
