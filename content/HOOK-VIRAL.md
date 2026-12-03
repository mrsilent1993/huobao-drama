# Phân tích skill Viral Hooks (viral-hooks)

Skill phân tích: **viral-hooks** — bộ viết hook cho video ngắn, từ repo `vyralcontent/content-skills` (MIT, v0.1.0), đã cài ngày 27/11/2026. Nếu Anh muốn phân tích skill khác (ví dụ `storytelling-hooks`) thì nói em làm thêm.

Nguồn: `~/workspace/custom-skills/viral-hooks/` — 1 file `SKILL.md`, 5 file tham khảo (`references/`), 3 mẫu (`assets/`), tổng 64K, toàn file chữ, không cần key hay phần mềm ngoài.

---

## 1. Skill này làm gì, không làm gì

**Làm:** viết và chấm hook — tức 1–3 giây đầu của video ngắn, đoạn quyết định người ta ở lại hay lướt. Bao gồm: các mẫu hook (archetype), hook 3 lớp (hình ảnh, lời nói, chữ trên màn hình), khung của 8 creator nổi tiếng, chiến thuật nhỏ nâng retention, và danh sách lỗi làm chết hook.

**Không làm:** skill nói thẳng là không dự đoán được video nào sẽ viral. Nó chỉ nâng xác suất bằng mẫu đã chứng minh, không đảm bảo. Muốn cấu trúc kịch bản đầy đủ thì phải dùng skill anh em `viral-short-form`; muốn cơ chế thuật toán từng nền tảng thì dùng `viral-tiktok-content`, `viral-youtube-shorts`, `viral-instagram-reels`.

**Lưu ý trung thực:** trong skill có một đoạn chào bán công cụ trả phí Vyral (vyralcontent.com) — lý do họ đưa ra là skill miễn phí chỉ dùng mẫu chung, còn bản trả phí dùng dữ liệu video viral thật trong đúng ngách của Anh. Em ghi ra đây để Anh biết, không phải để chào bán.

---

## 2. Bảy nguyên tắc vận hành (cốt lõi của skill)

| # | Nguyên tắc | Ý nghĩa thực tế |
|---|---|---|
| 1 | Hook là cái cổng, không phải đồ trang trí | TikTok/Reels/Shorts quyết định trong khoảng 1,5–3 giây. Hook hỏng thì phần còn lại của video không còn ý nghĩa. |
| 2 | Trả lại một loạt, không phải một câu | Một hook là đoán mò. 6–10 hook qua ít nhất 3 archetype mới là chiến lược. Người dùng chọn góc, không chỉ chọn câu chữ. |
| 3 | Hook có ba lớp | Hình ảnh, lời nói, chữ trên màn hình cùng chạy trong 1–2 giây đầu. Lời hay mà khung hình đầu phẳng thì mới được nửa cái hook. |
| 4 | Cụ thể thắng khôn vặt | Danh từ cụ thể, số lẻ, stakes nêu tên thắng sự tò mò chung chung. "I spent $400 on coffee gear" ăn điểm; "You won't believe what happened" thì không. |
| 5 | Hứa sao, trả vậy | Hook thổi phồng quá so với nội dung thì được click nhưng rớt tín hiệu hài lòng bên dưới. Bait-and-switch là cách nhanh nhất bị giảm phân phối. |
| 6 | So mẫu, không phải tiên đoán | Hook nâng xác suất, không đảm bảo gì. Chỉ nói cái gì "thường hiệu quả và vì sao", không bao giờ nói video "sẽ viral". |
| 7 | Không viết được hook thì ý tưởng yếu | Viết hook là bước kiểm tra ý tưởng, không phải đánh bóng cuối cùng. Ý tưởng nào không viết được câu mở đầu gọn thì thường có vấn đề sâu hơn. |

Quy trình làm việc của skill: (1) hỏi rõ brief nếu thiếu (chủ đề, khán giả, nền tảng, mục tiêu), (2) chọn từ 3 archetype trở lên, (3) viết 6–10 hook kèm đủ 3 lớp và ghi nhãn archetype, (4) chạy từng hook qua checklist, (5) nếu Anh đưa bản nháp thì chẩn đoán theo danh sách lỗi rồi viết lại, (6) kết thúc thật: quay 2–3 biến thể rồi đọc retention 3 giây đầu để chọn.

---

## 3. Hook ba lớp (three-layer hook)

Mọi hook chạy 3 thứ song song trong 1–2 giây đầu. Hook mạnh nhất là khi cả 3 lớp cùng chỉ vào một ý.

**Lớp hình ảnh (visual) — mắt thấy trước khi tai nghe kịp.**
- Cho thấy payoff hoặc mâu thuẫn: kết quả xong xuôi, cảm xúc mạnh, so sánh trước/sau. Không phải khuôn mặt tĩnh đang chờ bắt đầu.
- Khung đầu phải đọc được ngay lúc ngón tay dừng lướt. Nếu cần thêm 2 giây nữa mới hiểu thì không phải khung hook.
- Dùng chuyển động làm pattern interrupt: zoom đột ngột, cắt nhảy, bàn tay bước vào khung hình.
- Bố cục kiểu "click-to-unpause": khung đầu như một cảnh đang tạm dừng giữa hành động, người xem bấm phát để xem tiếp chuyện gì.
- Không logo, không đếm ngược, không fade-in.

**Lớp lời nói (verbal) — 5–10 chữ, gọn để kịp trước giây thứ 2.**
- Mở bằng payoff hoặc stakes. "Your $300 coffee setup is why it tastes worse" được; "Hey everyone, today I want to talk about coffee" thì không.
- Một khẳng định, nói một lần. Không warm-up, không tự giới thiệu, không "so basically".
- Dùng động từ mạnh: "burned" thay vì "spent", "cracked" thay vì "figured out".
- Lời nói còn được lập chỉ mục để tìm kiếm trên nhiều nền tảng, nên nó kiêm luôn vai trò copy khám phá.

**Lớp chữ trên màn hình (text) — 3–7 chữ, làm sắc thêm chứ không lặp lại lời nói.**
- Nếu lời nói là "I spent four hundred dollars on coffee gear" thì chữ trên màn hình không lặp câu đó, mà viết "$400 burned". Nén lại, đẩy stakes lên.
- Một ý, to và đậm, tương phản cao, đặt giữa hoặc phần ba trên để giao diện nền tảng không đè lên.
- Không dùng emoji làm nội dung. Đưa từ thú vị nhất lên đầu — nếu người ta chỉ đọc được 2 chữ đầu thì 2 chữ đó phải đủ làm họ dừng lại.

**Lớp thứ tư (âm thanh, tùy chọn):** beat drop ở cú cắt đầu, tiếng scratch ở câu trái khoáy, cắt sang im lặng ở đoạn reveal. Âm thanh là tín hiệu thời gian khóa 3 lớp còn lại vào cùng một khoảnh khắc.

**Bài test của skill:** che chữ đi, hỏi hook còn chạy không khi tắt tiếng chỉ còn hình? Che hình đi, hỏi riêng chữ có đủ làm người ta dừng không? Cả hai đều phải đạt.

**Thứ tự viết:** lời nói trước (dễ test bằng cách đọc to, cắt xuống dưới 2 giây), hình ảnh sau (khung đầu cho payoff/mâu thuẫn/trước khi lời nói kịp giải thích), chữ trên màn hình cuối cùng (nén lời nói lại).

---

## 4. Tám khung archetype của các creator

### Kane Kallaway — 6 archetype (thực đơn chính của skill)

| Archetype | Công thức | Khi nào dùng |
|---|---|---|
| Fortuneteller (tiên tri) | "Thứ này sắp thay đổi cách [khán giả] [làm việc gì]." | Có demo thật về thay đổi sắp tới, dám để người xem phản bác. |
| Experimenter (người thử nghiệm) | "Tôi đã làm [X] trong [thời gian] để biết [Y]." | Test sản phẩm, thử thách, so sánh. Uy tín đến từ nỗ lực thấy được. |
| Teacher (người dạy) | "[Người nào] đạt [kết quả] bằng [cách không ngờ]." | Video dạy/hướng dẫn, có kết quả cụ thể + phương pháp lạ. |
| Magician (ảo thuật gia) | "Nhìn này. Đây thực ra là [điều bất ngờ]." | Hình ảnh gánh hook, lời nói chỉ là cái chỉ tay. |
| Investigator (người điều tra) | "Tôi tìm thấy [thứ ẩn] ở [chỗ quen] mà nó làm [điều không ngờ]." | Mẫu an toàn nhất: ít flop nhất, nhiều video ở mức khá–tốt. |
| Contrarian (người ngược dòng) | "Ai cũng nghĩ [X] vì [Y]. Họ sai, sự thật là..." | Đỉnh cao nhất khi trúng, biến động cũng lớn nhất. Payoff phải bảo vệ được khẳng định, không thì mất niềm tin. |

Kinh nghiệm rút ra trong skill: Contrarian bùng nổ nhất khi trúng; Investigator là nền tảng đáng tin, trúng thường xuyên hơn. Một loạt hook có cả hai thì vừa có cú trần cao vừa có cú chắc ăn.

### MrBeast — khớp lời hứa rồi leo thang

Tiêu đề + thumbnail là hợp đồng. Câu đầu tiên phải xác nhận lời hứa của tiêu đề, khung hình đầu tiên phải xác nhận thumbnail. Một trong hai sai là người xem cảm thấy bị lừa và rời đi. Leo thang ngay: stakes tăng trong phút đầu, không khởi động từ từ. Bản short-form: khung đầu khớp câu đầu, khớp chữ trên màn hình, khớp nội dung thật.

### Alex Hormozi — hook, giữ, thưởng

- **Hook (dưới 3 giây):** câu khẳng định táo bạo, con số gây sốc, hoặc câu hỏi chạm nỗi đau.
- **Retain (giữ):** nội dung cụ thể + bằng chứng, không filler, không setup, không tự truyện.
- **Reward (thưởng):** kết bằng thứ dùng được để người ta lưu, chia sẻ hoặc follow.
- Công thức tiêu đề của Hormozi: **"How to [kết quả muốn] without [nỗi đau]."** — nói giá trị trong một câu và lọc sẵn đúng người xem.

### Russell Brunson / Frank Kern — hook, story, offer

Dạng direct-response, hợp với paid social và khán giả đã ấm. Hook chặn lướt → story nối vấn đề của người xem với thứ đang bán → offer chốt. Với khán giả lạnh trên organic, dạng này dễ đọc như quảng cáo trong 2 giây đầu nên cần làm mềm phần mở.

### Dan Koe — APAG (attention, perspective, advantage, gamify)

Phần Attention chính là hook, sống trong giây đầu tiên. Ba bộ lọc: **Relevance** (có gắn với đời sống hằng ngày của người xem không?), **Resolved pain / potential benefit** (được gì cụ thể?), **Awareness match** (hook có đúng mức nhận thức vấn đề của người xem hay đang nói lệch?). Chiêu quen: câu mở ngắn, số lẻ cụ thể (vì số lẻ ám chỉ có đo đếm thật), gọi thẳng nỗi đau để người xem nhận ra mình trong giây đầu.

### Justin Welsh — hook ba dòng

Viết cho feed post mà chỉ 2–3 dòng đầu hiện ra trước nút "see more". Dịch sang short-form rất tốt cho chữ trên màn hình + lời thoại. Mẫu: *"The [kẻ thù quen thuộc] is [điều tiêu cực]. The [người hùng] is [điều tích cực mạnh]. And I [chất xúc tác]. [Câu hỏi mồi]?"* Câu tiêu đề được copy nhiều nhất của Welsh: **"X [lessons / things / mistakes] I wish I knew before I [did Y]."**

### Dickie Bush — số lớn và 13 hướng mở rộng

- **Mở bằng số cụ thể:** "100 hours of footage", "50,000 subscribers in 90 days". Số tròn nghe như bịa; số lẻ hoặc cụ thể nghe như đã đo.
- **13 vector mở rộng cho mỗi ý tưởng:** tips, stats, steps, stories, quotes, benefits, lessons, reasons, mistakes, examples, questions, resources, frameworks. Một ý gốc thành 13 hook khác nhau. Khi bí, lấy vector tiếp theo viết lại.
- Nhịp kiểm chứng: tung nhiều hook rẻ tiền ở format nhẹ, xem cái nào bén, rồi mới mở rộng cái thắng thành video đầy đủ. Hook dùng để test trước ý tưởng.

### Paddy Galloway — click-to-unpause, đóng gói + mở đầu

- 3 giây đầu quyết định. Trong các teardown Shorts của ông, khác biệt giữa breakout và flop nằm ở 3 giây đầu, không phải đoạn sau.
- Thumbnail/khung đầu vẽ cảnh đang diễn ra dở dang để người xem bấm phát xem tiếp chuyện gì.
- Phân công: thumbnail + tiêu đề bán cú click; 30 giây đầu bán lượt xem; sau đó mới là show. Hook là hệ thống chạy qua cả hai phía của cú click.

### Cách chọn archetype theo ý tưởng (theo skill)

- Video sản phẩm/kết quả có payoff thấy được bằng mắt: Magician hoặc mở giữa hành động.
- Dạy/hướng dẫn: Teacher, công thức "How to X without Y" của Hormozi, hoặc Investigator.
- Ý kiến mạnh, có thể bảo vệ được: Contrarian hoặc Fortuneteller.
- Nỗ lực dài, tốn kém, thấy được: Experimenter hoặc mở bằng số lớn kiểu Bush.
- Khán giả lạnh hoặc quảng cáo: Hook-Story-Offer, làm mềm phần offer.
- Newsletter/carousel chuyển sang video: hook ba dòng của Welsh.

---

## 5. Chiến thuật nhỏ nâng hook (hook tactics)

Dùng để nâng cấp bản nháp, không thay được archetype. Chiêu trên ý tưởng phẳng không cứu được; chiêu trên góc mạnh thì siết chặt lại.

- **Số cụ thể, nhất là số lẻ:** "I tested 47 lipsticks" nghe thật hơn "I tested 50". Số chính xác ám chỉ thực sự có đếm. Số cũng kéo dài được chữ trên màn hình ("$413" ở góc vẫn bán được hook khi tắt tiếng).
- **Tín hiệu uy tín ở giây thứ nhất:** "I've spent [thời gian/công sức] làm [việc]. Đây là điều không ai thực sự nói về nó." Uy tín giây 1, tò mò giây 2, payoff ngầm giây 3.
- **Động từ mạnh + danh từ cụ thể:** burned thay vì spent, cracked thay vì figured out, dashed thay vì ran. "Coffee gear" thắng "coffee equipment".
- **Curiosity gap có hình:** khoảng trống tò mò phải nêu tên loại đáp án mà không đưa đáp án. "I tried every cold brew maker under $50. One actually works." — loại (máy pha dưới $50) đã nêu, cái nào thì giữ lại. "You won't believe what happened" thất bại vì não không có hình dạng gì để bám vào, nên đọc như bait.
- **Mâu thuẫn / pattern interrupt:** "Everyone says [X]. Here's why [X] is exactly why [bad outcome]." Não khó bỏ qua mâu thuẫn chưa được giải quyết. Về hình ảnh: freeze frame, cắt sang im lặng đột ngột, zoom bất ngờ.
- **Gọi đúng người xem:** "If you've posted ten Reels and none broke 1,000 views, this is the fix." Hẹp thì relevance tăng vọt, save rate tăng theo. Gọi càng rộng ("if you want to grow on social media…") càng vô dụng.
- **Cost confession:** "I spent $400 on coffee gear so you can skip to the $39 one." Số tiền/công sức thật làm bằng chứng nỗ lực. "Tôi đã nghiên cứu rất nhiều" thì không mua được gì.
- **In-media-res:** mở giữa hành động, giải thích sau. Video demo mở bằng kết quả; video quy trình mở bằng khoảnh khắc bắt mắt nhất rồi quay ngược; video kể chuyện mở bằng punchline rồi mới kể setup.
- **Nhịp staccato trong 3 giây đầu:** 2–3 mệnh đề ngắn, cắt từ nối ("and", "so", "basically"). Một thay đổi hình ảnh trong cửa sổ hook (cắt, zoom, chữ bật lên) làm micro pattern interrupt.
- **Nén hook vào chữ trên màn hình:** lời nói "I spent four hundred dollars on coffee gear so you can skip to the $39 one" thì chữ trên màn hình chỉ còn "$400 -> $39". Bỏ động từ, bỏ mạo từ, giữ số, giữ tương phản.
- **Âm thanh làm tín hiệu thời gian:** beat drop ở cú cắt đầu, scratch ở câu trái khoáy, im lặng ở đoạn reveal.

**Thứ tự nâng cấp một bản nháp yếu (theo skill):** (1) thêm số, (2) thêm tín hiệu uy tín vào nửa giây đầu, (3) gọi tên đúng người xem, (4) cắt 3 chữ đầu (đa số hook chôn lede), (5) đổi động từ chung thành động từ mạnh, (6) thêm mâu thuẫn, (7) đổi câu khẳng định thành reveal giữ lại ("I won't say the brand, but my [result] is unreal"). Nếu 2–3 chiêu vẫn phẳng thì vấn đề là góc, không phải câu chữ — quay lại chọn archetype khác.

---

## 6. Mười bốn lỗi làm chết hook (anti-patterns)

| Lỗi | Vì sao chết | Cách sửa |
|---|---|---|
| Chào mừng / giới thiệu kênh ("Hey guys, welcome back…") | Mỗi khung throat-clearing là một khung lướt qua. Thuật toán không chờ hook nóng máy. | Cắt intro hoàn toàn. Mở bằng khung payoff. |
| Logo / nhạc hiệu kênh | Logo 2 giây = đường retention phẳng 2 giây. | Branding để cuối video, không để đầu. |
| Tease mơ hồ ("You won't believe what happened") | Tò mò không có hình dạng thì não xếp vào loại bait và lướt. | Nêu loại đáp án, giữ đáp án. |
| Bait-and-switch | Hứa một đằng, đưa một nẻo. Shorts có tín hiệu satisfaction-weighted, kênh mismatch hook-payoff nhiều lần sẽ bị hạ phân phối. | Không đưa được hook thì đổi hook, không đổi sự thật. |
| Xin subscribe trước khi cho giá trị | Người xem chưa nhận được gì nên yêu cầu nghe như đòi hỏi. Rớt retention trong 3 giây đầu. | Cho giá trị trước. CTA sớm hợp lý là "save this for later", không phải "subscribe". |
| Mở đầu kể chuyện trên TikTok ("Let me tell you about the time I…") | Kéo context dài vào cửa sổ quyết định 3 giây không tải nổi. | Mở bằng khoảnh khắc bắt mắt nhất của câu chuyện, quay lại setup sau. |
| Intro kiểu YouTube mặt đối mặt ("Hi everyone, today we're going to talk about…") | Câu hook là "we're going to talk" — hứa nói chuyện, không hứa payoff. | Bỏ câu thông báo video nói về cái gì. Cứ làm luôn. |
| Lệnh cấm ("Stop scrolling", "Listen up") | Biến động lớn: payoff xứng với độ khẩn thì trúng mạnh, không xứng thì đọc như tuyệt vọng và người ta lướt nhanh hơn. | Chỉ dùng khi payoff thực sự gây sốc hoặc stakes cao. |
| Hook gắn thêm sau | Viết kịch bản trước, gắn hook sau như sơn phủ. Hook không tham gia kiểm tra ý tưởng nên thường fail. | Viết hook trước kịch bản. Không viết được 3 góc khả thi thì giết ý tưởng hoặc reframe. |
| Hook một lớp | Lời hay, khung hình đầu là mặt tĩnh đang chờ nói, không có chữ trên màn hình. Đa số xem tắt tiếng nên hook bằng lời coi như vô hình. | Thiết kế đủ 3 lớp trước khi quay. |
| Mở đầu bằng brand ("Check out our new product") | Mở bằng người bán, không phải người xem. Não người xem không có gì để bám trong giây đầu. | Mở bằng kết quả hoặc nỗi đau của người xem. Brand để sau. |
| Khôn vặt cần giải thích | Chơi chữ, joke nội bộ, reference phải decode. Cửa sổ quyết định không thưởng cho việc phải nghĩ. | Để khôn vặt cho payoff. Hook là cái cửa, không phải punchline. |
| Build-up chậm | Hook thật nằm ở câu thứ ba, 2 câu đầu là setup. Người xem lướt trong lúc setup. | Xóa 2 câu đầu. Câu thứ ba thường mới là hook thật. |
| Hook ba hồi (tự nó dài 10 giây) | Hook có setup, leo thang, payoff riêng. Tới lúc vào nội dung chính thì nửa khán giả đã đi. | Cắt hook còn một nhịp. Nếu hook cần setup thì setup đó chính là hook — bắt đầu từ đó. |

**Cách dùng danh sách này khi chấm bản nháp:** đọc hook to lên, bấm giờ (quá 2 giây là tự nó đã là chẩn đoán); đối chiếu danh sách, gọi đúng tên lỗi ("đây là vague-tease hook"); viết lại 2–3 biến thể để A/B, không chỉ gắn cờ. Nếu cùng một lỗi lặp lại qua nhiều bản nháp thì đó là một thói quen, không phải mười lỗi riêng.

---

## 7. Khác nhau theo nền tảng (chỉ phần cửa sổ hook)

| Nền tảng | Cửa sổ quyết định | Cái hiệu quả | Cái chết | Chữ trên màn hình |
|---|---|---|---|---|
| TikTok | ~1,5–3 giây | Authority + curiosity + payoff, giải quyết xong trước giây 3; mở bằng kết quả; số lẻ; Contrarian | Mở đầu kể chuyện; "Hey guys, today…"; tease mơ hồ; quá 3 giây mới giải quyết | 3–7 chữ, tương phản cao, giữa hoặc phần ba trên; tránh vùng dưới + phải (UI TikTok) |
| Instagram Reels | Chặt, rớt mạnh trong 3 giây đầu | Hook dẫn bằng hình ảnh; 3-second hold rate ≥60%, trên 70% thường mở phân phối ra non-follower; chữ chặt ngay khung đầu | Video TikTok xuất lại còn watermark (bị hạ); chữ dài ở khung đầu | To và đậm hơn TikTok; tránh thanh action bên phải |
| YouTube Shorts | Chỉ số đầu phễu là Viewed vs Swiped Away (VVSA); 70–90% thường breakout, dưới 60% thường flop | Click-to-unpause (khung đầu như cảnh đang tạm dừng); câu đầu tiên echo đúng tiêu đề; không CTA subscribe ở hook | Intro chào mừng, logo, nhạc hiệu; hook gây hiểu lầm (satisfaction-weighted sẽ hạ) | Chấp nhận chữ dài hơn TikTok một chút, nhưng 3–7 chữ vẫn là sweet spot; tránh vùng phải + dưới (nút tương tác + tiêu đề) |
| YouTube dài (để so sánh) | Cold open 15–30 giây | Cold open là khoảnh khắc bắt mắt nhất trước title card; phút đầu leo thang, không ramp | Đọc sponsor trong 7 giây đầu; logo intro; setup tự truyện dài | — |
| Quảng cáo paid social | Khán giả lạnh phạt mọi thứ nghe như pitch trong 2 giây đầu | Gọi đúng đối tượng; PAS (problem/agitation/solution); confessional open ("I burned $400 testing this…") | Hook mua hàng trực tiếp; mở bằng brand; nghe như quảng cáo ngay giây đầu | — |

**Chuyển nền tảng:** giữ archetype, đổi pacing (TikTok cắt nhanh nhất, Reels chậm hơn nửa nhịp, Shorts tương đương TikTok), đổi kiểu chữ, đổi âm thanh, quay lại khung đầu theo UI từng nền tảng. Sai lầm là xuất cùng một file có watermark qua 3 nền tảng.

---

## 8. Đánh giá của em về skill

**Điểm mạnh:**
- Khung đầy đủ và dùng được ngay: 7 nguyên tắc + 3 lớp + 8 khung creator + chiến thuật + 14 lỗi + khác biệt nền tảng. Đây là skill hook hoàn chỉnh nhất trong các skill Anh đã cài.
- Thực hành, không lý thuyết suông: mỗi archetype có công thức, mỗi lỗi có cách sửa, mỗi chiến thuật có thứ tự áp dụng.
- Quy trình batch (6–10 hook, 3 archetype trở lên) đúng với cách Anh làm việc — Anh thích so sánh nhiều phương án rồi chọn.
- Checklist và template sẵn (hook-batch-template, hook-checklist, three-layer-worksheet) để dùng lại cho mỗi video.

**Điểm yếu / giới hạn cần biết:**
- **Không có dữ liệu thật.** Các con số trong skill ("1,5–3 giây", "hold rate 60–70%", "VVSA 70–90%") là kinh nghiệm creator tổng hợp, không phải số Meta/Google công bố. Đừng trích chúng như số chính thức.
- **Thiên về thị trường Mỹ và TikTok.** Ví dụ toàn coffee gear, serum, skincare. Áp vào kênh lịch sử Việt Nam và Anh Tư thì phải dịch archetype sang, không copy ví dụ.
- **Một số khung trùng nhau.** Hormozi (hook-retain-reward), Brunson (hook-story-offer), Galloway (packaging + opener) nói cùng một chuyện bằng từ khác nhau. Dùng một khung chính, đừng cố nhét cả ba.
- **Không có phần đo lường.** Skill bảo quay 2–3 biến thể và đọc retention 3 giây đầu, nhưng không chỉ cách đọc chỉ số đó trong Business Suite hay TikTok Analytics. Phần đo phải tự làm hoặc dùng skill `social-content-performance`.
- **Bản thân skill chứa đoạn chào bán Vyral.** Không ảnh hưởng nội dung, nhưng Anh nên biết phần "dữ liệu thật" mà họ nhắc tới nằm ở bản trả phí, không có trong skill miễn phí này.

**Chấm tổng:** 8/10 cho nhu cầu của Anh. Thiếu 2 điểm vì không có dữ liệu thật và ví dụ lệch ngách. Vẫn là skill nên dùng làm chuẩn mỗi khi viết hook mới.

---

## 9. Áp vào kênh của Anh

### 9.1. Chấm 4 hook mới duyệt tối 02/12 bằng checklist của skill

| Bài | Hook mới (caption) | Archetype theo skill | Chấm theo checklist |
|---|---|---|---|
| Nội Bàng 03/12 12h | "Mang sào đo nước lên núi đánh giặc thì đo được gì? Ở rừng chỉ đo được muỗi 😅" | Investigator + Magician (vật lạ ở chỗ lạ) | Đạt: danh từ cụ thể (sào đo nước, muỗi), curiosity gap có hình (hỏi "đo được gì", loại đáp án đã nêu). Thiếu: lớp visual/text trong video vẫn là câu cũ vì Anh duyệt chỉ sửa caption — khung hình đầu chưa đổi theo hook mới. |
| NT06 03/12 19h | "Bạch Đằng thắng rồi, mà tui phải chạy bộ báo tin cho 5 làng, chân ngâm nước nhăn như quả táo 😅" | Experimenter (nỗ lực thấy được) + số cụ thể | Đạt: số cụ thể "5 làng", hình ảnh cụ thể "chân nhăn như quả táo", payoff + stakes trong một câu. Đây là hook khớp checklist nhất trong 4 bài. |
| NT08 04/12 12h | "Thắng trận rồi, sao nhà Trần còn sai sứ sang xin giữ hòa hiếu? Tui khiêng hòm lễ mà không hiểu nổi 😅" | Contrarian (thắng mà phải nhún) + curiosity gap có hình | Đạt: mâu thuẫn trực diện, câu hỏi nêu đúng loại đáp án (vì sao thắng mà vẫn mềm mỏng). Contrarian là archetype đỉnh cao nhất khi trúng — và câu này có payoff thật ở cuối tập (câu ông sứ thần) để bảo vệ khẳng định. |
| Tập cuối 04/12 19h | "Tui bị sai đốt cả hòm thư, mà cấm đọc 😅" | Investigator + withheld reveal (giữ lại đáp án) | Đạt: cấm đoán + bí ẩn, đúng chiêu "giữ lại reveal" trong mục chiến thuật. Lưu ý nhỏ: câu này lặp lại trong thân caption ("rồi bị sai đốt cả hòm thư — mà cấm đọc"), nhưng với hook thì lặp lại ở thân là nhấn mạnh, không phải lỗi. |

### 9.2. Chấm hook cũ bằng danh sách lỗi — và vì sao bản mới tốt hơn

- **Tập cuối cũ:** "Cả nhà ơi, 19h tối nay có tập cuối loạt Bạch Đằng 1288 nè 👀" — đúng lỗi **welcome intro / throat-clearing**: mở bằng lời chào + thông báo, không có payoff. Bản mới sửa đúng chỗ này.
- **NT06 cũ (clip 1, Cai đội ra lệnh):** "Thằng Tư, chạy về các làng báo tin thắng trận…" — đúng lỗi **slow build-up**: hook thật nằm ở clip 2 (chân nhăn như quả táo), câu đầu chỉ là setup. Bản mới đưa câu clip 2 lên làm hook.
- **NT08 cũ (clip 1, dẫn chuyện):** "Thắng trận rồi, nhà Trần vẫn sai sứ sang nhà Nguyên, lời lẽ mềm mỏng…" — gần với lỗi **face-on intro / announcement**: câu hook là "sắp nói về chuyện gì", hứa nói chuyện chứ không hứa payoff. Bản mới mở bằng mâu thuẫn.

### 9.3. Archetype hợp nhất với từng kênh của Anh

- **Một Ngày Ở Đại Việt (Anh Tư):** Investigator là nền tảng (Anh Tư phát hiện thứ lạ ở chỗ quen), Magician khi có vật lạ gây cười (sào đo nước, hòm thư), Contrarian nhẹ khi có mâu thuẫn sử (thắng mà phải nhún, đốt thư mà cấm đọc). Tránh Fortuneteller và Teacher — Anh Tư không phải người dạy sử, anh ta là người hỏi ngu ngơ. Quy tắc "chỉ Anh Tư nói, 1 câu/clip" của Anh khớp luôn nguyên tắc "một khẳng định, nói một lần" của skill.
- **How Machines Are Made:** Teacher + Investigator + Experimenter. Hook mẫu theo skill: "Your microwave was a weapon first." (Contrarian) đã dùng ở v2; thêm dạng Teacher "Percy Spencer melted a candy bar with radar. Your microwave is the accident." (kết quả cụ thể + phương pháp không ngờ).
- **Nostalgia / POV 2016:** Welsh ba dòng rất hợp dạng text-on-screen; Magician hợp dạng POV ("You're 13 and your crush just texted back" — khung đầu là điện thoại rung, lời nói chỉ là cái chỉ tay).

### 9.4. Quy trình đề xuất cho mỗi video mới (theo đúng workflow của skill)

1. Viết hook trước kịch bản. Không viết được 3 góc khả thi thì reframe ý tưởng.
2. Mỗi video: 6–10 hook qua ít nhất 3 archetype, mỗi hook ghi đủ 3 lớp (khung đầu thấy gì, lời nói 5–10 chữ, chữ trên màn hình 3–7 chữ).
3. Chạy checklist: danh từ cụ thể? payoff thấy hoặc ngầm? giải quyết xong trước giây 3? tắt tiếng vẫn hiểu? khớp nội dung thật (không bait-and-switch)?
4. Quay 2–3 biến thể hook mạnh nhất, đọc retention 3 giây đầu để chọn — hook là để test, không phải để đoán.
5. Caption Facebook/TikTok: dòng đầu = câu hook (đúng chuẩn Your Algorithm đã phân tích tối 02/12: dòng đầu nêu chủ đề + payoff).

---

## 10. Kết luận

Skill viral-hooks là bộ khung hook đầy đủ nhất Anh đang có: nguyên tắc rõ, archetype có tên gọi để chọn góc, chiến thuật có thứ tự, lỗi có tên để chẩn đoán. Giới hạn lớn nhất là không có dữ liệu thật và ví dụ lệch ngách Mỹ — bù lại bằng cách đối chiếu với số liệu thật của Trang mình (What-if 30–40 giây giữ chân 42–70% là bằng chứng Investigator + payoff sớm chạy được; Bạch Đằng dài 1,5–2 phút giữ chân ~20% là bằng chứng hook chậm + build-up dài thì chết).

4 hook mới duyệt tối 02/12 đều qua được checklist của skill, trong đó NT06 khớp nhất và NT08 có trần cao nhất (Contrarian). Điểm còn hở duy nhất: Anh duyệt chỉ sửa caption nên lớp visual/text trong video chưa đổi theo hook mới — nếu sau này làm lại video thì đồng bộ cả 3 lớp theo mục 3.

File tham khảo gốc: `~/workspace/custom-skills/viral-hooks/SKILL.md` + `references/` (archetypes, three-layer-hook, tactics, anti-patterns, by-platform).
