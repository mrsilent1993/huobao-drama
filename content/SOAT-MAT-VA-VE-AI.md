# Soát mặt trôi và "vẻ AI rẻ tiền"

Bản 13/12. Em đọc phần chữ của hai kho GitHub được giới thiệu trên X, rồi viết lại bằng lời mình cho hợp kênh Anh Tư. **Không chép mã, không cài, không chạy gì từ hai kho này.**
- `masonmosen/muse-video-prompt-skill`: cách viết prompt và soát mặt.
- `peichh/motion-muse`: danh sách soát dựng.

Mã kiểm tra là của mình: `tools/kiem_tra_clip.py`, chỉ dùng ffmpeg và Gemini.

## 1. Giữ mặt khi viết prompt

| Quy tắc | Kênh mình đang làm | Việc làm thêm |
|---|---|---|
| Dán **nguyên văn** câu tả nhân vật vào mọi clip, không viết lại theo cách khác (viết lại là nguyên nhân chính làm đổi mặt) | ✅ Các bộ sinh dùng chung một câu `AT = …` cho mọi clip | Khi viết tay, **chép** câu tả Anh Tư từ tập trước, đừng gõ lại |
| Khóa mặt mạnh ở đầu prompt: cùng khuôn mặt, mắt, khoảng cách lông mày, tỷ lệ mũi–miệng, đường hàm; không trôi lúc nào | Trước đây chỉ có "keep that person's face… identical" | ✅ Đã sửa `useapi_muse.py`: câu gọi tên ảnh mẫu giờ ghi rõ từng nét mặt và "no face drift at any moment" |
| Mỗi prompt chỉ cho 10 giây; không viết dòng thời gian 15–30 giây (mô hình sẽ nén lại) | ✅ Luôn 10 giây một clip | |
| Danh sách cấm để dài, ghi rõ các lỗi đã gặp | ✅ Có dòng Style dài và chữ "Avoid" sau từng shot | Gặp lỗi mới (lồng tay, méo mặt, da bóng) thì thêm vào Avoid của tập sau |
| Clip nối nhau: mở đầu bằng câu nói rõ vị trí đoạn trong video, cùng người, cùng cảnh, cùng mặt và áo | ✅ "The video starts exactly on image_1 and continues the same walk" | |
| Ảnh mẫu đặt tên không dấu | ✅ `anh_tu_ref.png`, `cai_doi_sheet.png` | |

**Họ cũng thừa nhận:** mô hình video có sẵn trong Muse khóa mặt yếu; cần khóa mặt chắc thì dùng Seedance có ảnh tham chiếu. Điều này khớp với việc anh đang cần thử "có ảnh mẫu và không có ảnh mẫu" trên Muse.

## 2. Soát mặt sau khi tạo clip (mới)

```
cd content/<thư-mục-tập>
python3 ../tools/kiem_tra_clip.py <thư_mục_clip> <file.plan.txt> --ref ../mong-co-1258/anh_tu_ref.png
```

Báo cáo `bao-cao-kiem-tra.md` có thêm:
- **Mặt so với ảnh mẫu:** Gemini nhìn 3 khung (đầu, giữa, cuối clip), chấm điểm giống mẫu từ 1 đến 5.
  - Dưới 4 điểm thì báo "mặt Anh Tư lệch mẫu".
  - Mặt đổi giữa các khung thì báo "mặt đổi giữa clip".
  - Clip không có Anh Tư (dẫn chuyện, cảnh xa) thì bỏ qua.
- **Tờ khung hình:** ảnh mẫu đặt ở ô đầu tiên, sau đó là 6 khung rải đều, để nhìn bằng mắt so ngay.
- **Chỗ nối** `noi-<clip>.jpg`: bên trái là khung cuối clip trước, bên phải là khung đầu clip này. Dùng để soát nhảy mặt, nhảy áo, nhảy cảnh ở chỗ ghép.

Phần nghe lời nói (khớp chữ, giọng Bắc, tiếng lạ, cắt cuối câu) vẫn như cũ.

**Gemini chỉ là người soát phụ.** Tiếng, khẩu hình và chuyển động anh vẫn phải xem lại lần cuối bằng mắt và tai, có bật tiếng.

**Khi mặt lệch thì làm theo thứ tự:**
1. Tạo lại clip đó với cùng prompt (Muse mỗi lần ra một khác).
2. Nếu vẫn lệch: thêm vào Avoid "a different face from image_N", đổi máy quay để mặt nhỏ hơn hoặc quay lưng, hoặc bỏ ảnh khung đầu và chỉ đính kèm ảnh mẫu.
3. Clip nối khung cuối: tạo lại clip N thì **phải tạo lại mọi clip sau nó**.

## 3. Soát dựng: tránh "vẻ AI rẻ tiền"

Đối chiếu từng mục với cách kênh đang dựng (`tiktok.py`).

| Lỗi trông như AI làm | Cách sửa | Kênh mình |
|---|---|---|
| Chỗ nối nào cũng chuyển mờ, hoặc cùng một kiểu chuyển cảnh | Chọn chỗ nối có chủ ý: phần lớn cắt cứng hoặc cắt khớp hình; không dùng một kiểu chuyển cảnh 3 lần liền | ✅ `chuyen: cat` là mặc định; mờ đen 0,4 giây chỉ ở chỗ đổi nhịp (trước câu hài, trước cảnh cẩu kết) |
| Shot nào cũng dài bằng nhau | Xen shot ngắn với shot dài; dồn nhanh trước cao trào, chậm lại trước câu kết | Clip luôn 10 giây, nên **chia nhịp ngay trong clip** (cắt cứng 3,5 / 7 giây, quay chậm lúc va chạm) |
| Khung đứng im giữa các chuyển động | Lúc nào cũng có thứ chuyển động: máy trôi nhẹ, khói, nước, người ở tiền và hậu cảnh | ✅ Luật "giữ chiều sâu sống": tiền, trung và hậu cảnh đều có việc riêng. **Không để khung đứng im quá 1 giây**, kể cả khung khóa (phải có khói, sương, người đi) |
| Hình phẳng, sạch, như nhựa | Hạt phim nhẹ, bóng thật, một màu nhấn mạnh mỗi shot | ✅ "fine 35mm film grain", "no glossy CGI, no heavy HDR" |
| Cắt và tiếng động lệch nhịp | Cắt trúng nhịp trống (±1 khung); tiếng vút bắt đầu trước chỗ cắt, tiếng va rơi đúng chỗ cắt | Khi ghép nhạc nền, đặt chỗ cắt vào đầu ô nhịp (4 phách) |
| Quá nhiều hiệu ứng | Mỗi shot một chuyển động chính, mỗi chỗ nối một kiểu chuyển; loé sáng, nhiễu sóng mỗi video tối đa 1–2 lần | ✅ Kênh không dùng nhiễu sóng; mờ trắng chỉ một lần ở cuối |
| Chữ nhỏ, không kịp đọc | Trên khung 1080×1920: tiêu đề từ 120 px, phụ đề từ 56 px; chữ giữ ít nhất 1 giây, câu cuối màn hình ít nhất 1 giây | Phụ đề đang 54 px (sát mức 56), hook to hơn. Câu cuối màn hình 1,6–2 giây ✅. Phụ đề ≤ 25 ký tự mỗi dòng ✅ |
| Không có mạch truyện | Hook ở giây 0–2, dồn lên, **đỉnh ở 70–80% thời lượng**, kết êm | ✅ Khung 4 nhịp: đỉnh ở clip 3 trên 4. Khung 8 clip: đỉnh ở clip 3–4, lật ở clip 5–6. **Mục nên chỉnh:** ở c10 bản 2, cú va chạm lớn nhất (clip 3) mới ở mốc 30–40%. Bản 40 giây (1, 3, 7, 8) thì đỉnh rơi đúng khoảng 40–50% |
| Chữ đè lên vùng giao diện ứng dụng | Phụ đề nằm trong vùng an toàn, cao khoảng 0,62–0,72 khung (TikTok, Reels, Shorts che 20% đáy và mép phải) | ✅ `SUB_Y = 0.64·H` và chữ lùi khỏi mép phải (`RIGHT_UI`) |
| Tiêu đề đè lên chỗ rối | Đặt chữ lên shot tĩnh, không đặt lên vùng nhiều chi tiết, tương phản gắt | Chữ chú thích phe (ly/tong) nên đặt ở 3 giây đầu clip, khi máy còn ở cảnh rộng |

### Danh sách soát cuối, trước khi đăng (9 mục)

1. Chỗ cắt trúng nhịp trống, tiếng động rơi đúng hành động.
2. Không có kiểu chuyển cảnh nào lặp 3 lần liền; mờ đen hay mờ trắng tối đa 1–2 lần mỗi video.
3. Không có khung nào đứng im hoàn toàn quá 1 giây.
4. Nhịp trong clip có thay đổi (cắt cứng, quay chậm, cẩu lên), không đều đều.
5. Chữ đọc được trên điện thoại: thu một khung về rộng 480 px rồi xem.
6. Đỉnh cảm xúc ở khoảng 70–80% video; câu cuối màn hình giữ ít nhất 1 giây.
7. Không có cờ, chữ đọc được, máu, trẻ em (soát bằng tờ khung hình).
8. Hướng chuyển động liền mạch qua chỗ cắt (người chạy trái sang phải thì shot sau vẫn trái sang phải).
9. Xem lại một lượt đủ tốc độ, có bật tiếng; chỗ nào thấy "như mẫu dựng sẵn" thì sửa.

## 4. Những phần em không lấy

- **Dựng hoạt hình, người que, đồ họa bằng Remotion:** kênh làm cảnh thật.
- **12 kiểu chuyển cảnh nhanh (vụt, phóng, cắt lát, nhiễu sóng, loé sáng):** hợp video quảng cáo sôi động, không hợp phim sử.
  - Kênh chỉ dùng cắt cứng, cắt khớp hình, mờ đen và mờ trắng.
  - Cú "cắt giấu" (một vật lướt qua che máy rồi cắt) có thể thử cho cảnh trận đánh.
- **Cài skill vào Muse bằng cách dán link:** không làm, vì sẽ chạy mã của người lạ trên tài khoản Muse.
