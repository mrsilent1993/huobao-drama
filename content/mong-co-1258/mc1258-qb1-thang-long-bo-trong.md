# Mông Cổ 1258, video giới thiệu 1: Thăng Long bỏ trống

**Loạt:** Mông Cổ 1258, video giới thiệu 1/3 · **3 clip, khoảng 0 phút 29 giây**, một bản dùng chung TikTok, YouTube, Facebook · **video 30 giây quảng bá loạt Mông Cổ 1258 · 3 clip nối liền một góc máy**

**File Muse đặt tên:** `mc1258-qb1-thang-long-bo-trong-1..3.mp4` · **Người nói:** Dẫn chuyện. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Video quảng bá 1/3 (ngày đăng chờ anh chốt), khuôn time-lapse máy khóa của video 30 giây "Dựng phòng tuyến Như Nguyệt" đang thắng.
- **Cấu trúc:** Trước–Sau. Thành đông đúc → dân rời đi → giặc vào thành trống; câu cuối "Chín ngày sau…" để ngỏ, dẫn sang loạt.

**Lịch sử:**
- **Sử chép (A):** cuối năm 1257 quân Mông Cổ (Ngột Lương Hợp Thai) từ Vân Nam tràn vào; triều Trần lui khỏi kinh thành, quân Mông Cổ vào Thăng Long.
- **Dựng hình:** cảnh dân rời kinh bằng thuyền; số người, số thuyền không nêu.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh: dân rời kinh thành. |
| 2 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Thuyền chở người, chở lương, xuôi sông Hồng. Phố xá, cung điện… bỏ lại một thành trống không. |
| 3 | TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) | Dẫn chuyện | Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn. Chín ngày sau… |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-qb1-thang-long-bo-trong-1.mp4 mc1258-qb1-thang-long-bo-trong-2.mp4 mc1258-qb1-thang-long-bo-trong-3.mp4
```

(ra `mc1258-qb1-thang-long-bo-trong-1-cuoi.png`, `mc1258-qb1-thang-long-bo-trong-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video)** (clip 1): lưu thành `mc1258-qb1-thang-long-bo-trong-canh-TLC.png`
```
Epic high aerial view of an ancient Vietnamese walled capital by a wide brown river, earth-and-brick citadel walls, curved tiled palace roofs, streets of tiled and thatched houses and markets, a long riverside wharf with many wooden boats, a giant old banyan tree at the river gate, a lake in the upper left, low winter mist, pale morning light, realistic, vertical 9:16.
```

## Clip 1 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video)
File Muse đặt tên: `mc1258-qb1-thang-long-bo-trong-1.mp4` · Ảnh khung đầu: `mc1258-qb1-thang-long-bo-trong-canh-TLC.png`

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh: dân rời kinh thành." · *Muse đọc:* "Cuối năm một nghìn hai trăm năm mươi bảy, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh: dân rời kinh thành."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cuối năm một nghìn hai trăm năm mươi bảy, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh: dân rời kinh thành." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; days flash by in pale winter light: at first the streets are crowded with tiny people, market stalls and carts; then long lines of people with shoulder poles and carts begin to stream out of the gates toward the river, and boats crowd the wharf being loaded. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. SCENE TLC (keep IDENTICAL in every clip of this scene): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of 1257, the Mongol invasion. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: long lines of tiny people streaming toward the crowded wharf, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) · nối liền clip trước
File Muse đặt tên: `mc1258-qb1-thang-long-bo-trong-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-qb1-thang-long-bo-trong-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Thuyền chở người, chở lương, xuôi sông Hồng. Phố xá, cung điện… bỏ lại một thành trống không."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Thuyền chở người, chở lương, xuôi sông Hồng. Phố xá, cung điện, bỏ lại một thành trống không." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; the loaded boats push off from the wharf and stream downstream in long lines; the markets fold away, the streets thin out day by day, cooking smoke disappears from the roofs one by one, until the city lies still. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. The previous clip ended on: long lines of tiny people streaming toward the crowded wharf; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of 1257, the Mongol invasion. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the empty city, the last boats far downstream, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh TLC · Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video) · nối liền clip trước
File Muse đặt tên: `mc1258-qb1-thang-long-bo-trong-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-qb1-thang-long-bo-trong-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn. Chín ngày sau…"

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Quân Mông Cổ vào được kinh thành, nhưng không gặp một ai, không có gì ăn. Chín ngày sau." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, no cut; the city walls, the river, the wharf and the giant banyan tree never move; the time-lapse slows to real time at golden dusk: far at the northern gate a soft haze of dust rises and small riders in fur-trimmed robes enter the empty streets, tiny and soft; they slow down and stop in the empty squares; the light turns to blue hour, deep cobalt still glowing; only a few Mongol campfires bloom in the vast dark city. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the capital Thăng Long at the end of 1257 seen from high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate as a permanent landmark, the lake to the upper left, low winter mist. The previous clip ended on: the empty city, the last boats far downstream; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of 1257, the Mongol invasion. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: wind over the city, distant market voices, river water, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: blue hour, a few campfires in the vast empty city, stable and clean, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Giặc vào kinh thành / không gặp một ai
```

Hook dự phòng:
```
Thăng Long / bỏ trống
```

**Tiêu đề:**
```
Thăng Long bỏ trống | Mông Cổ 1258 video giới thiệu 1/3
```

**Mô tả và hashtag:**
```
Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh rời kinh thành 🏯 Thuyền chở người, chở lương xuôi sông Hồng. Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn. Đây là video giới thiệu 1/3 của loạt Mông Cổ 1258. Bạn có biết chín ngày sau chuyện gì xảy ra không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Loạt mới "Mông Cổ 1258" bắt đầu 20/12 🔥
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi bỏ trống kinh thành) "Sử chép triều Trần lui khỏi Thăng Long, quân Mông Cổ vào thành trống; cảnh trong video là dựng lại."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Thăng Long bỏ trống | Mông Cổ 1258 video giới thiệu 1/3 #Shorts
```

**Mô tả:**
```
Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh rời kinh thành 🏯 Thuyền chở người, chở lương xuôi sông Hồng. Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn. Video giới thiệu của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
thăng long 1258, vườn không nhà trống, mông cổ đánh đại việt, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có video giới thiệu Mông Cổ 1258: thăng long bỏ trống 🏯

Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh rời kinh thành 🏯 Thuyền chở người, chở lương xuôi sông Hồng. Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn.

Bạn có biết chín ngày sau chuyện gì xảy ra không? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-qb1-thang-long-bo-trong.plan.txt mc1258-qb1-thang-long-bo-trong.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Giặc vào kinh thành / không gặp một ai
end: Loạt mới / Mông Cổ 1258 · 20/12 →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-qb1-thang-long-bo-trong-1.mp4 | Thăng Long · cuối năm 1257
clip: mc1258-qb1-thang-long-bo-trong-2.mp4 |  | chuyen=cat
clip: mc1258-qb1-thang-long-bo-trong-3.mp4 |  | chuyen=fadeblack:0.5

sub: 1 | 0.8-9.2 | Cuối năm 1257, / quân Mông Cổ / từ Vân Nam tràn xuống. / Triều Trần ra lệnh: / dân rời kinh thành.
sub: 2 | 0.8-9.2 | Thuyền chở người, / chở lương, / xuôi sông Hồng. / Phố xá, cung điện… / bỏ lại / một thành trống không.
sub: 3 | 0.8-9.2 | Quân Mông Cổ / vào được kinh thành… / nhưng không gặp một ai, / không có gì ăn. / Chín ngày sau…
```

