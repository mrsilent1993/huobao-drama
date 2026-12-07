# Melies 424 kỹ thuật: lọc cho kênh POV tiếng Anh

Cập nhật 07/12/2026. Em đã đọc hết file 424 kỹ thuật anh gửi (bản lưu ở `.claude/skills/melies-cinematic/references/melies-424.md`) và xếp từng kỹ thuật cho kênh này: khung 16:9, không hội thoại, không nhân vật chính, cảnh lịch sử.

> Độ tin cậy: file gốc ghi rằng chỉ 4 kỹ thuật (Slow Zoom In, Dolly Zoom, Extreme Close-Up, Low-Key Lighting) được kiểm trực tiếp trên melies.co. 420 kỹ thuật còn lại lấy từ bản sao trên GitHub. Chưa kỹ thuật nào được thử riêng trên Muse.

| Mức | Nghĩa | Số kỹ thuật |
|---|---|---|
| **Dùng** | Có câu luật trong `tools/camera.py`; hoặc là tên cỡ cảnh, góc máy mà mô hình hiểu sẵn (chỉ cần ghi tên, ví dụ Medium Shot, Eye Level); hoặc là bước hậu kỳ (nhóm 10) | 127 |
| **Có điều kiện** | Chỉ dùng trong tình huống ghi kèm | 95 |
| **Không dùng** | Lý do ghi theo từng nhóm | 202 |
| | **Tổng** | **424** |

## 1. Chuyển động máy (86)

**Dùng:** Slow Zoom In, Dolly In, Dolly Out, Dolly Left, Dolly Right, Pan Left, Pan Right, Tilt Up, Pedestal Up, Crane Up, Crane Down, Crane Over, Jib Shot, Arc Left, Arc Right, Tracking Shot, Follow Shot, Steadicam, Aerial Pullback, Aerial Push In, Push In, Pull Out, Static Locked-Off, Hyperlapse, Slider Shot, Aerial, Arc, Dolly, Fixed Cam, Pan, Parallax, Tilt, Trucking, Crane Over The Head, Jib Down, Jib Up.

**Có điều kiện:**

- Slow Zoom Out: khi cần mở cảnh mà không di máy; ưu tiên Dolly Out.
- Tilt Down: từ trời xuống công trình, chỉ khi máy đứng chân cố định.
- Pedestal Down: hạ máy xuống ngang tầm người sau một cảnh cao.
- Gimbal Shot: đi qua chợ, phố hẹp khi Steadicam không hợp.
- Walk and Talk: không có hội thoại: chỉ dùng phần máy đi trước người đang bước.
- Wandering: clip "khám phá" ở góc nhìn thứ nhất, tối đa một clip mỗi tập.
- Conveyor: dây chuyền thủ công (gạch, gạo, tiền đúc) chạy ngang khung.
- Super Dolly Out: cú lộ cảnh cuối tập, thay cho Crane Up.
- Earth Zoom: mở tập từ bản đồ xuống thành phố, tối đa một lần mỗi tập, dễ lộ AI.
- Dolly Zoom: một khoảnh khắc nhận ra (ví dụ thấy quy mô công trình), một lần mỗi tập.
- Locked-On: máy gắn lên thuyền hoặc xe, cảnh trôi qua sau.

**Không dùng** (39): Crash Zoom In, Crash Zoom Out, Whip Pan, Whip Tilt, 360-Degree Orbit, Handheld, FPV Drone, Dutch Roll, Camera Roll, Double Dolly, SnorriCam, Lazy Susan, Bolt Cam, Choreo, Falling, Omnidirectional, Pass Through, Zoom, Eyes In, Mouth In, Eating Zoom, Buckle Up, Car Chasing, Car Grip, Road Rush, Flying Cam Transition, Through Object In, Through Object Out, Super Dolly In, Dolly Zoom In, Dolly Zoom Out, YoYo Zoom, Rapid Zoom In, Rapid Zoom Out, Head Tracking, Hero Cam, Robo Arm, Wiggle, 3D Rotation. *Lý do: Muse làm dở hoặc lộ AI (zoom giật, quăng máy, bay FPV, xoay 360, máy xoay trục), hợp hài/hành động hơn sử ký, hoặc cần xe hơi/đồ hiện đại.*

## 2. Cỡ cảnh (25)

**Dùng:** Extreme Close-Up (ECU), Medium Shot (MS), Full Body (WS), Long Shot (WS), Extreme Long Shot (ELS), Establishing Shot, Group Shot, Insert Shot, Cutaway, Wide Shot (WS).

**Có điều kiện:**

- Close-Up (CU): tay, công cụ, mặt người lớn; không cận mặt trẻ em.
- Medium Close-Up (MCU): một người làm việc, không nhìn vào ống kính.
- Master Shot: cảnh có nhiều việc diễn ra cùng lúc (công trường, chợ).
- Two-Shot: hai người cùng làm một việc, không đối thoại.
- Three-Shot: nhóm nhỏ quanh một vật.
- Cut-ins: đặc tả một chi tiết đã có trong cảnh rộng trước đó.
- Gesture: một động tác tay kể chuyện (đóng dấu, rót bia).
- Product: vật chứng như cuộn giấy cói, đồng xu, công cụ: quay như sản phẩm.

**Không dùng** (7): Choker Shot (BCU), Cowboy Shot, Reaction Shot, Over-the-Shoulder Coverage (OTS), Single, Interview, Video Portraits. *Lý do: cần nhân vật chính hoặc hội thoại (phỏng vấn, phản ứng, qua vai, chân dung).*

## 3. Góc máy (19)

**Dùng:** Eye Level, High Angle, Low Angle, Bird's-Eye View, Overhead Top-Down, Point of View, Shoulder Level, First-Person.

**Có điều kiện:**

- Worm's-Eye View: chỉ với công trình (cột, tháp), không với người.
- Ground Level: chân, xe trượt, bánh xe sát đất.
- Profile: bóng nghiêng người làm việc trên nền trời.
- Three-Quarter Angle: người làm việc, mặc định cho cận trung.
- Object POV: từ mũi thuyền, từ xe trượt, một lần mỗi tập.

**Không dùng** (6): Dutch Angle, Reverse Angle, Trunk Shot, Hip Level, Fourth Wall, Incline. *Lý do: nghiêng khung, góc hội thoại, nhìn thẳng ống kính; dễ lộ AI hoặc sai giọng kênh.*

## 4. Ánh sáng (41)

**Dùng:** Backlight, Rim Light, Low-Key Lighting, Silhouette, Motivated Lighting, Practical Lighting, Available Light, Naturalistic Ambient, Hard Light, Side Lighting, Window Light, Candlelight, Golden Hour, Blue Hour, Dappled Light, Volumetric Light.

**Có điều kiện:**

- Key Light: khi cần nói rõ hướng nắng (bên trái/phải).
- Fill Light: cảnh trong nhà quá tối: một mặt mở nhẹ 4:1.
- Three-Point Lighting: không dùng tên này, chỉ tả nguồn thật.
- Chiaroscuro: đêm trong đền, xưởng; một nguồn lửa.
- Soft Light: trời âm u, mùa mưa.
- Bounce Light: nắng dội từ đá vôi, tường trắng lên mặt người.
- Top Light: giữa trưa, kèm Hard Light.
- Kicker: viền sáng má khi người quay lưng về phía lửa.
- Cameo Lighting: một người trong vũng sáng, quanh tối (thư lại bên đèn).
- Epiphany: nắng chạm đỉnh công trình đúng lúc lời đọc nói con số chốt.
- Gobo Lighting: bóng mành tre, lá cọ in lên người.

**Không dùng** (14): Hair Light, Eye Light, High-Key Lighting, Rembrandt Lighting, Butterfly Lighting, Loop Lighting, Split Lighting, Short Lighting, Broad Lighting, Underlighting, Cross Lighting, Neon Practicals, Spotlight, Glam. *Lý do: kiểu đèn chân dung trường quay, đèn neon, đèn sân khấu, ánh sáng làm đẹp.*

## 5. Bố cục (32)

**Dùng:** Rule of Thirds, Leading Lines, Frame within Frame, Negative Space, Foreground Interest, Layered Depth, Lead Room, Repetition and Pattern, Figure-Ground, One-Point Perspective, Vanishing Point.

**Có điều kiện:**

- Golden Ratio: thay Rule of Thirds cho cảnh tĩnh, thư thả.
- Central Framing: đền, cổng, trục lễ nghi.
- Centered Composition: cảnh nghi lễ nhìn thẳng.
- Symmetry: kiến trúc đối xứng (đền, cung).
- Asymmetry: một người nhỏ đối trọng với công trình lớn.
- Diagonal Composition: dốc, dây kéo, mái chèo xiên.
- Triangular Composition: kim tự tháp, mái nhà, nhóm ba người.
- Headroom: để trời trên đầu cho chữ.
- Visual Weight: khi cân khung có chữ ở một bên.
- Tonal Contrast: bóng đen trên nền sáng.
- Dirty Frame: nhìn qua đám đông, lá, vải ở mép khung.
- Clean Frame: đặc tả vật chứng.
- Look Space: người nhìn về phía thứ chưa thấy.
- Architexture: tường, mặt đá, mái ngói lấp khung.
- Reflections: phản chiếu trên mặt sông, chậu nước.
- Tableau: cảnh đứng như tranh, máy khóa.

**Không dùng** (5): Short Siding, Screen in Screen, Void, Voyeur, Windows. *Lý do: mẹo bố cục cần màn hình hiện đại, cửa sổ nhà cao tầng, hoặc nhìn lén.*

## 6. Ống kính (17)

**Dùng:** 24mm Wide, 35mm Moderate Wide, 85mm Portrait, 135mm Telephoto, 200mm Long Telephoto, Macro, Telephoto Compression.

**Có điều kiện:**

- 14mm Ultra-Wide: không gian hẹp (hầm, buồng), không cận mặt.
- 50mm Normal: trung cảnh mặc định nếu không nêu ống.
- Anamorphic: chỉ lấy vệt flare ngang từ đuốc; 16:9 không phải anamorphic.
- Spherical: mặc định, không cần ghi.
- Vintage Cine Glass: cho cả kênh một chất phim cũ nhẹ.
- Magnification: vật rất nhỏ (hạt, chữ khắc), đi cùng Macro.

**Không dùng** (4): Fisheye, Tilt-Shift, Probe Lens, Split Diopter. *Lý do: méo hình, mô hình tí hon, ống chui, nửa nét nửa mờ: lộ AI hoặc làm mất cảm giác hoành tráng.*

## 7. Màu sắc (19)

**Dùng:** Warm Amber, Filmic Faded, Natural Grade.

**Có điều kiện:**

- Teal and Orange: chỉ rất nhẹ.
- Desaturation: bão cát, mùa đói, cảnh buồn.
- Cool Blue: đêm, mùa đông.
- Day for Night: đêm cần thấy rõ địa hình.
- Moonlight Gel: đêm trăng ngoài trời.
- Palette: một bảng màu cho mỗi thời đại (ví dụ Ai Cập: cát, đá vôi, vải lanh).

**Không dùng** (10): Bleach Bypass, Monochrome, Sepia, Hyper-Saturation, Cross Process, Tungsten Balance, Split Toning, Color Shift, Vintage, Overexposed. *Lý do: màu kiểu nhạc clip, phim tráng hỏng, đen trắng (lệch giọng kênh, khó giữ đều giữa các clip).*

## 8. Thời gian và chuyển động (21)

**Dùng:** Slow Motion, Time-Lapse, Long Take, Timelapse Human, Timelapse Landscape.

**Có điều kiện:**

- Fast Motion: hậu kỳ, nén công việc lặp lại.
- Speed Ramp: hậu kỳ, chậm lại đúng nhịp chốt.
- Freeze Frame: hậu kỳ, dừng khung cuối khi chốt con số.
- Oner: cả clip 10 giây là một cảnh liền, đã là mặc định.
- Motion Blur: đám đông, mái chèo, không dùng cho mặt.
- Infinite Loop: khung cuối khớp khung đầu để X tự phát lặp đẹp.

**Không dùng** (10): Step Printing, Reverse Motion, Bullet Time, Stutter / Stop-Stutter, Boomerang, Stop Motion, Low Shutter, Timelapse Glam, Frozen in Motion, Moonwalk. *Lý do: hiệu ứng thời gian kiểu nhạc clip, hoạt hình, đóng băng: Muse làm dở, lệch giọng kênh.*

## 9. Hiệu ứng trong máy và quang học (57)

**Dùng:** Film Grain, Bokeh, Rack Focus, Shallow Focus, Deep Focus, Focal Shift, Focus Change, Particles.

**Có điều kiện:**

- Lens Flare: chỉ khi có mặt trời hoặc đuốc trong khung.
- Anamorphic Flare: vệt ngang mảnh từ đuốc đêm.
- Halation: rất nhẹ quanh lửa và trời.
- Vignette: rất nhẹ, tự nhiên.
- Double Exposure: chuyển thời đại ở cuối tập (hậu kỳ).
- Light Flash: chuyển cảnh bằng chớp sáng (hậu kỳ).
- Cinemagraph: ảnh bìa động cho X.
- Typography: chữ mở đầu và chữ kết, làm ở hậu kỳ, không để Muse viết chữ.

**Không dùng** (41): Forced Perspective, Light Leak, Chromatic Aberration, Infrared, Night Vision, Thermal, Slit-Scan, Kaleidoscope, Projections, Morph, Altered State, Anthropo, Collage, Datamosh, Diorama, Distortions, Duplication, Echo Print, Feedback, Floating UI, Generative, Levitation, Masking, Mixed Media, Morphing, Object Portal, Photogrammetry, Ratio Switch, Scale Shift, Shadow Box, Transformation, Wigglegram, X-Ray, Zoetrope, Floating Fall, Smash and Grab, Cyclope, Argus, Sticker Peel, Selfie Twin, Bubbles. *Lý do: biến hình, nhân bản, ảo giác, giao diện, nhiệt/hồng ngoại: phá cảm giác "bạn đang ở đó" và lộ AI.*

## 10. Dựng và chuyển cảnh (hậu kỳ) (23)

**Dùng:** Match Cut, Graphic Match, Match on Action, Smash Cut, Dissolve, Fade In / Fade Out, Montage, Invisible Cut, J-Cut / L-Cut (Visual Setup), Match Motion.

**Có điều kiện:**

- Jump Cut: cùng khung, nhảy giờ trong ngày.
- Cross-Cutting: hai nơi cùng lúc (bến sông và công trường).
- Split Screen: xưa và nay, chỉ ở tập đặc biệt.
- Axial Cut: nhảy từ toàn vào trung cùng trục.
- Crash Cut: từ yên lặng sang ồn ào, một lần.
- Flash Cut: chớp nhanh hình vật chứng.
- Quick Cuts: trailer hoặc bản 15 giây.
- Transitions: chỉ khi có lý do.
- Fragments: kể một sự việc qua nhiều mảnh, trailer.

**Không dùng** (4): Wipe, Iris, Match Split, Set Transition. *Lý do: Wipe, Iris, chia khung, chuyển bối cảnh trong máy: kiểu cổ điển hoặc kỹ xảo, không hợp kênh.*

## 11. Không khí và thời tiết (13)

**Dùng:** Rain, Fog, Mist, Atmospheric Haze, Smoke, Dust Motes, Steam, Snow, Sparks and Embers, Dust and Sand, Ocean.

**Có điều kiện:**

- Wet-Down: phố đêm (London, Edo) sau mưa.
- Underwater: chỉ khi tập có tàu đắm hoặc lặn bắt ngọc.

**Không dùng** (0): . *Lý do: không có.*

## 12. Phong cách thể loại (27)

**Dùng:** Documentary, Blockbuster Gloss.

**Có điều kiện:**

- Spaghetti Western: lấy bụi và nắng gắt cho sa mạc, bỏ súng.
- Wuxia: sương núi, rừng tre cho tập châu Á.
- Cinéma Vérité: chợ, phố: cảm giác quan sát thật.
- Arthouse: clip yên tĩnh, máy khóa, nhiều khoảng trống.
- Photography: khung kết như ảnh tĩnh.

**Không dùng** (20): Film Noir, Neo-Noir, German Expressionism, Giallo, Found Footage, French New Wave, Tech Noir, Southern Gothic, Cosmic Horror, Vaporwave, Animation, BTS, Dreamcore, Dystopian, Magical Realism, Maximalism, Pixel Art, Stylistic Suck, Video Game, Weirdcore. *Lý do: noir, kinh dị, viễn tưởng, hoạt hình, trò chơi, mỹ thuật số: sai thời và sai giọng kênh.*

## 13. Look viral / trend (44)

**Dùng:** không có.

**Có điều kiện:**

- Agamemnon: tập Hy Lạp, thời đồ đồng: lấy màu đồng thau và trời chiều.
- Knight's Diary: tập Trung cổ châu Âu: vàng lá, sắt, bùn.

**Không dùng** (42): Ink Riot, Fallen Angel, Fairytale Castle, Comic, Cold Vision, Casual Monster Slayer, Mighty Fighter, Canvas, Pigeons, Superstar, Pearl Earring, LSD, Blue Depth, 2000s Paparazzi, Dolphin Ride, Multiverse, Skatedog, Sketch, Monet Muse, Akrill, Magazine, Lost in a Book, Penguin Ride, 3D Render, Action Figure, Orbital Presence, Acid, Noir, Race Track, Flash Comic, Paper, Random Glow, Toxic, Broken Mirror, Hand Paint, Lava, Marble, Modern, Puffin Ride, Origami, Two Color, Ultraviolet. *Lý do: trend ảnh mạng (cưỡi thú, đồ chơi, tranh, giấy, ảo giác): chỉ dùng nếu làm video trend riêng.*
