# Mông Cổ 1258, video giới thiệu 2: Chín ngày trong thành trống

**Loạt:** Mông Cổ 1258, video giới thiệu 2/3 · **3 clip, khoảng 0 phút 29 giây**, một bản dùng chung TikTok, YouTube, Facebook · **video 30 giây quảng bá loạt Mông Cổ 1258 · 3 clip nối liền một góc máy**

**File Muse đặt tên:** `mc1258-qb2-chin-ngay-thanh-trong-1..3.mp4` · **Người nói:** Dẫn chuyện. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Video quảng bá 2/3 (ngày đăng chờ anh chốt). Cùng góc máy với qb1 (cùng ảnh cảnh TLC), nên ba video xem liền như một câu chuyện.

**Lịch sử:**
- **Sử chép (A/B):** quân Mông Cổ ở Thăng Long khoảng chín ngày (các sách ghi khác nhau), thiếu lương; rồi quân Trần phản công ở Đông Bộ Đầu.
- **Dựng hình:** ngựa gặm cỏ, khói bếp thưa dần.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Quân Mông Cổ đóng trong thành trống. Ngày đầu, khói bếp của họ bốc lên khắp phố. |
| 2 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Nhưng kho đã hết lương, đồng không còn lúa. Ngựa đói gặm trơ cả cỏ ven đường. |
| 3 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-qb2-chin-ngay-thanh-trong-1.mp4 mc1258-qb2-chin-ngay-thanh-trong-2.mp4 mc1258-qb2-chin-ngay-thanh-trong-3.mp4
```

(ra `mc1258-qb2-chin-ngay-thanh-trong-1-cuoi.png`, `mc1258-qb2-chin-ngay-thanh-trong-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video)** (clip 1): lưu thành `mc1258-qb2-chin-ngay-thanh-trong-canh-TLC.png`
```
Epic high aerial view of an ancient Vietnamese walled capital by a wide brown river, earth-and-brick citadel walls, curved tiled palace roofs, streets of tiled and thatched houses and markets, a long riverside wharf with many wooden boats, a giant old banyan tree at the river gate, a lake in the upper left, low winter mist, pale morning light, realistic, vertical 9:16.
```

## Clip 1 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video)
File Muse đặt tên: `mc1258-qb2-chin-ngay-thanh-trong-1.mp4` · Ảnh khung đầu: `mc1258-qb2-chin-ngay-thanh-trong-canh-TLC.png`

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Quân Mông Cổ đóng trong thành trống. Ngày đầu, khói bếp của họ bốc lên khắp phố."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Quân Mông Cổ đóng trong thành trống. Ngày đầu, khói bếp của họ bốc lên khắp phố." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; the city is empty of townspeople; Mongol riders and their small horses fill the squares, tiny and soft; on the first day many columns of cooking smoke rise from all over the city; clouds race across. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. SCENE TLC (keep IDENTICAL in every clip of this scene): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, early 1258, the Mongol army inside the empty capital. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: many columns of cooking smoke over the occupied city, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) · nối liền clip trước
File Muse đặt tên: `mc1258-qb2-chin-ngay-thanh-trong-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-qb2-chin-ngay-thanh-trong-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Nhưng kho đã hết lương, đồng không còn lúa. Ngựa đói gặm trơ cả cỏ ven đường."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Nhưng kho đã hết lương, đồng không còn lúa. Ngựa đói gặm trơ cả cỏ ven đường." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; days flash by: the fields around the walls are bare stubble, the grass along the streets and the river bank turns from green to bare brown earth as the herds of horses graze it down; riders come back from the countryside with nothing on their saddles. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. The previous clip ended on: many columns of cooking smoke over the occupied city; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, early 1258, the Mongol army inside the empty capital. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: bare brown earth along the streets, the herds standing still, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) · nối liền clip trước
File Muse đặt tên: `mc1258-qb2-chin-ngay-thanh-trong-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-qb2-chin-ngay-thanh-trong-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; the columns of smoke over the city grow fewer day by day; the time-lapse slows at golden dusk; far downstream at the bottom edge of the frame, in the mist on the river, a long column of slim Trần boats gathers silently without torches; the light turns to blue hour. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. The previous clip ended on: bare brown earth along the streets, the herds standing still; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, early 1258, the Mongol army inside the empty capital. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: blue hour, only a few thin smokes over the city, the boats gathered far downstream, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Chiếm được kinh thành… / mà không có gì ăn
```

Hook dự phòng:
```
Chín ngày / trong thành trống
```

**Tiêu đề:**
```
Chín ngày trong thành trống | Mông Cổ 1258 video giới thiệu 2/3
```

**Mô tả và hashtag:**
```
Quân Mông Cổ chiếm được Thăng Long… nhưng kho không còn lương, đồng không còn lúa 🐎 Ngựa đói gặm trơ cả cỏ ven đường, khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về. Đây là video giới thiệu 2/3 của loạt Mông Cổ 1258. Theo bạn, vì sao chiếm được kinh thành mà vẫn thua? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Loạt mới "Mông Cổ 1258" bắt đầu 20/12 🔥
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi chín ngày) "Sử Việt chép quân Mông Cổ ở Thăng Long khoảng chín ngày; các sách ghi khác nhau."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Chín ngày trong thành trống | Mông Cổ 1258 video giới thiệu 2/3 #Shorts
```

**Mô tả:**
```
Quân Mông Cổ chiếm được Thăng Long… nhưng kho không còn lương, đồng không còn lúa 🐎 Ngựa đói gặm trơ cả cỏ ven đường, khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về. Video giới thiệu của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
mông cổ 1258, thăng long, chín ngày, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có video giới thiệu Mông Cổ 1258: chín ngày trong thành trống 🐎

Quân Mông Cổ chiếm được Thăng Long… nhưng kho không còn lương, đồng không còn lúa 🐎 Ngựa đói gặm trơ cả cỏ ven đường, khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về.

Theo bạn, vì sao chiếm được kinh thành mà vẫn thua? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-qb2-chin-ngay-thanh-trong.plan.txt mc1258-qb2-chin-ngay-thanh-trong.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Chiếm được kinh thành… / mà không có gì ăn
end: Loạt mới / Mông Cổ 1258 · 20/12 →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-qb2-chin-ngay-thanh-trong-1.mp4 | Thăng Long · đầu năm 1258
clip: mc1258-qb2-chin-ngay-thanh-trong-2.mp4 |  | chuyen=cat
clip: mc1258-qb2-chin-ngay-thanh-trong-3.mp4 |  | chuyen=fadeblack:0.5

sub: 1 | 0.8-9.2 | Quân Mông Cổ / đóng trong thành trống. / Ngày đầu, / khói bếp của họ / bốc lên khắp phố.
sub: 2 | 0.8-9.2 | Nhưng kho đã hết lương, / đồng không còn lúa. / Ngựa đói / gặm trơ cả cỏ / ven đường.
sub: 3 | 0.8-9.2 | Khói bếp / thưa dần mỗi ngày. / Còn ngoài sông, / thuyền quân Trần / đang lặng lẽ tụ về.
```

