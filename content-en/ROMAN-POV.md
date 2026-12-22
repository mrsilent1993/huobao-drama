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

### Mạch Trận đánh (thời Trajan, làm 20/12/2026; quay xa, không máu, không cảnh chết)
| # | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 24 | `shorts/roman-ep24-tapae/` | Tapae 101: Trajan xé áo làm băng | Có prompt |
| 25 | `shorts/roman-ep25-adamclisi/` | Kỵ binh giáp vảy vượt sông băng, mùa đông 101–102 | Có prompt |
| 26 | `shorts/roman-ep26-gold/` | Kho vàng vua Dacia giấu dưới lòng sông, 106 | Có prompt |
| 27 | `shorts/roman-ep27-hatra/` | Hatra 117: thua vì nắng, ruồi, mưa đá | Có prompt |
| 28 | `shorts/roman-ep28-gulf/` | Ra tới vịnh Ba Tư 116, "quá già để đi Ấn Độ" | Có prompt |

Thứ tự đăng theo thời gian: 24 → 25 → 26 → 28 (năm 116) → 27 (năm 117, khép mạch bằng thất bại).

### Mạch Trận nổi tiếng (làm 22/12/2026; mỗi trận một người lính khác)
| # | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 29 | `shorts/roman-ep29-mylae/` | Mylae 260 TCN: mang cầu ra biển | Có prompt |
| 30 | `shorts/roman-ep30-oxen/` | Hannibal và 2.000 con bò đeo đuốc, 217 TCN | Có prompt |
| 31 | `shorts/roman-ep31-zama/` | Zama 202 TCN: 80 con voi, bước sang bên | Có prompt |
| 32 | `shorts/roman-ep32-alesia/` | Alesia 52 TCN: hai bức tường | Có prompt |
| 33 | `shorts/roman-ep33-teutoburg/` | Rừng Teutoburg năm 9, dừng trước trận phục kích | Có prompt |

**Bản dài 45 giây của 5 trận nổi tiếng** (`shorts/roman-long-*/`, dựng bằng `tools/long45.py`): 3 hồi × 15 giây (tình thế, cú lật, cái kết), một prompt liền, dự phòng 3 đoạn × 15 giây. Mỗi clip 15 giây có file prompt riêng `<slug>-clip1-15s.txt` … `clip3`. Không đăng bản 20 giây và bản 45 giây của cùng một trận sát nhau.

### Mạch Chuyện lạ Rome (10 tập 30 giây, làm 22/12/2026)

Mỗi tập một prompt liền 30 giây trong một file md tiếng Anh; nguồn ở `NGUON.md` cùng thư mục. Dựng bằng `tools/short30.py`. Các tập này thay cho mục 25–32 và 38–41 trùng chủ đề trong danh sách cũ bên dưới.

| # | Thư mục | Nội dung |
|---|---|---|
| 34 | `shorts/roman-ep34-toilet/` | Nhà vệ sinh công cộng |
| 35 | `shorts/roman-ep35-crassus/` | Crassus mua nhà đang cháy |
| 36 | `shorts/roman-ep36-laundry/` | Giặt đồ bằng nước tiểu |
| 37 | `shorts/roman-ep37-curse/` | Mất áo choàng, viết bùa nguyền |
| 38 | `shorts/roman-ep38-fastfood/` | Quán đồ ăn nhanh ở Pompeii |
| 39 | `shorts/roman-ep39-insula/` | Tầng trên cùng dành cho người nghèo |
| 40 | `shorts/roman-ep40-nightcarts/` | Cấm xe ban ngày, ồn cả đêm |
| 41 | `shorts/roman-ep41-gladiatordiet/` | Đấu sĩ ăn lúa mạch, mũm mĩm |
| 42 | `shorts/roman-ep42-lift/` | Thang máy dưới Colosseum |
| 43 | `shorts/roman-ep43-velarium/` | Thủy thủ kéo mái che Colosseum |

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

## Quy trình mỗi tập (cập nhật 20/12/2026: một prompt liền cho cả tập)

1. Viết `shorts/<slug>/short.py`, chạy `python3 content-en/tools/short20.py build ...`, phải ra `bad 0`.
2. Bộ dựng xuất `<slug>-prompt-20s.txt`: **một prompt 20 giây liền** (dùng chính). File `<slug>-prompts.txt` là bản dự phòng 2 clip × 10 giây.
3. Anh làm 1 clip 20 giây trên Muse, lưu thành `shorts/<slug>/clips/<slug>.mp4`, rồi chạy `short20.py finish` để chèn chữ mở, phụ đề, chữ kết và nhãn AI. (Nếu dùng bản dự phòng: `<slug>-1.mp4` + `<slug>-2.mp4`, finish tự ghép.)
   - Cả 23 tập (làm lại 20/12/2026) viết riêng cho **một cú máy liền 20 giây không cắt** (`continuous: True`); các tập cần nhảy thời gian (cầu, cảng, cống) dùng time-lapse ngay trong cú máy.
4. Tập 30 giây (`roman-camp-30s`): dùng `roman-camp-30s-prompt-30s.txt`, một clip 30 giây liền.
