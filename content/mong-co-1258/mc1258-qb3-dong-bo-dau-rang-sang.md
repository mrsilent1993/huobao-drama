# Mông Cổ 1258, video giới thiệu 3: Đông Bộ Đầu rạng sáng

**Loạt:** Mông Cổ 1258, video giới thiệu 3/3 · **3 clip, khoảng 0 phút 29 giây**, một bản dùng chung TikTok, YouTube, Facebook · **video 30 giây quảng bá loạt Mông Cổ 1258 · 3 clip nối liền một góc máy**

**File Muse đặt tên:** `mc1258-qb3-dong-bo-dau-rang-sang-1..3.mp4` · **Người nói:** Dẫn chuyện. Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. Anh Tư đi một mình, nói thẳng với người xem.

## Mạch tập

- Video quảng bá 3/3 (ngày đăng chờ anh chốt, nên là hôm trước khi loạt bắt đầu 20/12). Một góc máy khóa trên sông, đêm → giờ xanh → rạng sáng.

**Lịch sử:**
- **Sử chép (A):** ngày 24 tháng Chạp năm Đinh Tỵ, vua Trần Thái Tông và Thái tử ngự thuyền tiến đến Đông Bộ Đầu đánh, quân Mông Cổ thua chạy.
- **Dựng hình:** đêm hôm trước thuyền ngược sông trong im lặng.

## Xem nhanh: toàn bộ hội thoại

| Clip | Cảnh | Người nói (duy nhất) | Câu |
|---|---|---|---|
| 1 | SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước | Dẫn chuyện | Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm. Vua và Thái tử cùng đi. |
| 2 | SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước | Dẫn chuyện | Mái chèo nhấc lên, hạ xuống đều đều, không một tiếng động. Trước mặt: bến Đông Bộ Đầu. |
| 3 | SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước | Dẫn chuyện | Rạng sáng 24 tháng Chạp, trống trận nổi lên. Kinh thành sắp trở về. Loạt mới: Mông Cổ 1258. |

## Làm liên tục (đọc trước khi tạo)

Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:

```
python3 ../tools/khung_cuoi.py mc1258-qb3-dong-bo-dau-rang-sang-1.mp4 mc1258-qb3-dong-bo-dau-rang-sang-2.mp4 mc1258-qb3-dong-bo-dau-rang-sang-3.mp4
```

(ra `mc1258-qb3-dong-bo-dau-rang-sang-1-cuoi.png`, `mc1258-qb3-dong-bo-dau-rang-sang-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "nối tiếp / extend từ khung cuối" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.

## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)

**Cảnh SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước** (clip 1): lưu thành `mc1258-qb3-dong-bo-dau-rang-sang-canh-SHB.png`
```
Epic high aerial night view of a wide river with a long column of slim wooden war boats and many rowers moving upstream without torches, ahead on the right bank a long wharf below the dark walls of an ancient city, a few far campfires, a giant banyan tree at the river gate, thin mist on the water, deep blue night, Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing, realistic, vertical 9:16.
```

## Clip 1 · cảnh SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước
File Muse đặt tên: `mc1258-qb3-dong-bo-dau-rang-sang-1.mp4` · Ảnh khung đầu: `mc1258-qb3-dong-bo-dau-rang-sang-canh-SHB.png`

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm. Vua và Thái tử cùng đi."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; at every cut the next shot continues in the same place, same light, same action.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm. Vua và Thái tử cùng đi." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Camera LOCKED high above the river for all 10 seconds, no zoom, no pan, no cut; the river, the wharf, the walls and the banyan tree never move; deep blue night: the long column of slim boats slides upstream through thin mist, oars moving together, no torches; one larger boat in the middle of the column, its people only small dark shapes. Locked-off shot, done right: the camera is perfectly still as if on a heavy tripod, no drift, no breathing, no zoom; only the people, the water and the light move. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. SCENE SHB (keep IDENTICAL in every clip of this scene): the wide Red River at night at the end of the lunar year, seen from a high fixed point above the water looking upstream: a long column of slim Trần war boats with many rowers moves upstream in the dark, without torches; ahead on the right bank the long wharf of Đông Bộ Đầu below the dark walls of Thăng Long, a few far campfires of the Mongol camp; the giant banyan tree at the river gate as a landmark; thin mist on the water. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of the lunar year, early 1258, the Trần counterattack. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: oars dipping softly, water, a far dog barking, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif very low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: the dark column of boats halfway up the frame, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 2 · cảnh SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước · nối liền clip trước
File Muse đặt tên: `mc1258-qb3-dong-bo-dau-rang-sang-2.mp4` · Ảnh khung đầu: **khung cuối của clip 1** `mc1258-qb3-dong-bo-dau-rang-sang-1-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 1 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Mái chèo nhấc lên, hạ xuống đều đều, không một tiếng động. Trước mặt: bến Đông Bộ Đầu."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Mái chèo nhấc lên, hạ xuống đều đều, không một tiếng động. Trước mặt: bến Đông Bộ Đầu." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Camera LOCKED, same view, time-lapse: the night slowly turns to blue hour, the sky warming to deep cobalt at the horizon; the column of boats draws closer and closer to the wharf, the oars rising and falling in perfect rhythm, silver ripples behind each boat; the Mongol campfires on the bank burn low. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the volume shows; faces stay clean; far crowds appear late and soft through it. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the wide Red River at night at the end of the lunar year, seen from a high fixed point above the water looking upstream: a long column of slim Trần war boats with many rowers moves upstream in the dark, without torches; ahead on the right bank the long wharf of Đông Bộ Đầu below the dark walls of Thăng Long, a few far campfires of the Mongol camp; the giant banyan tree at the river gate as a landmark; thin mist on the water. The previous clip ended on: the dark column of boats halfway up the frame; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of the lunar year, early 1258, the Trần counterattack. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: oars dipping softly, water, a far dog barking, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif very low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: blue hour, the boats close to the wharf, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Clip 3 · cảnh SHB · Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước · nối liền clip trước
File Muse đặt tên: `mc1258-qb3-dong-bo-dau-rang-sang-3.mp4` · Ảnh khung đầu: **khung cuối của clip 2** `mc1258-qb3-dong-bo-dau-rang-sang-2-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip 2 xong mới cắt khung cuối rồi tạo clip này)

**Chỉ Dẫn chuyện nói (0.8–9.2s):** "Rạng sáng 24 tháng Chạp, trống trận nổi lên. Kinh thành sắp trở về. Loạt mới: Mông Cổ 1258." · *Muse đọc:* "Rạng sáng hai mươi tư tháng Chạp, trống trận nổi lên. Kinh thành sắp trở về. Loạt mới: Mông Cổ một nghìn hai trăm năm mươi tám."

**Video (Muse)**
```
HARD RULES, highest priority, never break any of them:
- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and distance, same people in the same positions, same props in the same hands, same walking direction; then the action simply carries on forward.
- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he started, never open with a new establishing shot.
- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.
- No flags or banners, no on-screen text, no blood.

SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear standard Northern Vietnamese pronunciation, every syllable and tone pronounced clearly and naturally, never English, never Chinese, never gibberish or invented words. From 0.8s to 9.2s ONLY the NARRATOR (off-screen voice-over) speaks, once, at a calm natural pace, exactly these Vietnamese words and nothing else: "Rạng sáng hai mươi tư tháng Chạp, trống trận nổi lên. Kinh thành sắp trở về. Loạt mới: Mông Cổ một nghìn hai trăm năm mươi tám." Voice: a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; nobody on screen moves their lips. Nobody else speaks; everyone else keeps their mouth closed. One continuous 10-second shot, no cut. Camera: Camera LOCKED, same view, time-lapse slowing to real time: the sun rises behind the city, golden light breaks across the mist; the boats reach the wharf all along its length; the sound of war drums; far on the bank tiny riders turn their horses away from the river; no fighting is seen, nobody falls. Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note. Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high midday sun, never an orange-tinted noon. Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a white wall that hides him. Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, do not move anyone back to where the scene started): the wide Red River at night at the end of the lunar year, seen from a high fixed point above the water looking upstream: a long column of slim Trần war boats with many rowers moves upstream in the dark, without torches; ahead on the right bank the long wharf of Đông Bộ Đầu below the dark walls of Thăng Long, a few far campfires of the Mongol camp; the giant banyan tree at the river gate as a landmark; thin mist on the water. The previous clip ended on: blue hour, the boats close to the wharf; this clip begins at exactly that moment and moves the action forward. Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, the end of the lunar year, early 1258, the Trần counterattack. TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, crossbows, round rattan shields; NO metal helmets. MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with thick manes; NO plate armor, NO writing on clothes. The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children. Audio: oars dipping softly, water, a far dog barking, an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo flute motif very low; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear. Final frame: golden sunrise over the city, the boats along the whole wharf, stable and clean. All numbers and years in the dialogue are written out in Vietnamese words: read them EXACTLY as written, word by word, never as digits, never shortened, never in another language.
```

## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Đêm cuối tháng Chạp / thuyền đi không một tiếng
```

Hook dự phòng:
```
Rạng sáng / 24 tháng Chạp
```

**Tiêu đề:**
```
Đông Bộ Đầu rạng sáng | Mông Cổ 1258 video giới thiệu 3/3
```

**Mô tả và hashtag:**
```
Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm, vua và Thái tử cùng đi 🌅 Mái chèo nhấc lên, hạ xuống, không một tiếng động. Rạng sáng 24 tháng Chạp, trống trận nổi lên ở bến Đông Bộ Đầu. Đây là video giới thiệu 3/3 của loạt Mông Cổ 1258. Bạn đã nghe về trận Đông Bộ Đầu chưa? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #mongco1258 #khangchienchongmongco #anhtu #nhatran
```

**Bình luận ghim:**
```
Loạt mới "Mông Cổ 1258" bắt đầu 20/12 🔥
```

**Mẫu trả lời 60 phút đầu:**
1. (Hỏi ngày) "Sử chép ngày 24 tháng Chạp năm Đinh Tỵ; năm nay 24 tháng Chạp rơi vào cuối tháng 1, tập cuối của loạt đăng đúng ngày ấy."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Đông Bộ Đầu rạng sáng | Mông Cổ 1258 video giới thiệu 3/3 #Shorts
```

**Mô tả:**
```
Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm, vua và Thái tử cùng đi 🌅 Mái chèo nhấc lên, hạ xuống, không một tiếng động. Rạng sáng 24 tháng Chạp, trống trận nổi lên ở bến Đông Bộ Đầu. Video giới thiệu của loạt Mông Cổ 1258.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #mongco1258 #anhtu #nhatran
```

**Thẻ:**
```
đông bộ đầu, trần thái tông, mông cổ 1258, nhà trần, kháng chiến chống mông cổ, đông bộ đầu, mông cổ 1258, trần thái tông, trần thủ độ, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có video giới thiệu Mông Cổ 1258: đông bộ đầu rạng sáng 🌅

Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm, vua và Thái tử cùng đi 🌅 Mái chèo nhấc lên, hạ xuống, không một tiếng động. Rạng sáng 24 tháng Chạp, trống trận nổi lên ở bến Đông Bộ Đầu.

Bạn đã nghe về trận Đông Bộ Đầu chưa? 👇

#MongCo1258 #KhangChienChongMongCo #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI".

## Chữ trên video (mình chèn ở hậu kỳ)

```
# Dựng: python3 ../tools/tiktok.py mc1258-qb3-dong-bo-dau-rang-sang.plan.txt mc1258-qb3-dong-bo-dau-rang-sang.mp4  (một bản dùng chung TikTok, YouTube, Facebook)
hook: Đêm cuối tháng Chạp / thuyền đi không một tiếng
end: Loạt mới / Mông Cổ 1258 · 20/12 →
nhan: AI tái hiện · lời thoại hư cấu
end_giay: 1.6
chuyen: fade 0.3

clip: mc1258-qb3-dong-bo-dau-rang-sang-1.mp4 | Sông Hồng · cuối tháng Chạp
clip: mc1258-qb3-dong-bo-dau-rang-sang-2.mp4 |  | chuyen=cat
clip: mc1258-qb3-dong-bo-dau-rang-sang-3.mp4 |  | chuyen=fadeblack:0.5

sub: 1 | 0.8-9.2 | Cuối tháng Chạp, / đoàn thuyền quân Trần / ngược sông Hồng / trong đêm. / Vua và Thái tử / cùng đi.
sub: 2 | 0.8-9.2 | Mái chèo / nhấc lên, hạ xuống / đều đều, / không một tiếng động. / Trước mặt: / bến Đông Bộ Đầu.
sub: 3 | 0.8-9.2 | Rạng sáng / 24 tháng Chạp, / trống trận nổi lên. / Kinh thành / sắp trở về. / Loạt mới: Mông Cổ 1258.
```

