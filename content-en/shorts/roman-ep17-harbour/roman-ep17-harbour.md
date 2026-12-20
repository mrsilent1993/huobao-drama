# La Mã tập 17: Xây cảng giữa biển bằng bê tông La Mã (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Roman concrete gets\Nstronger in the sea.  
**Chữ kết (3,5 giây cuối):** Roman concrete:\Nsome still in the sea.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3.5 | Lính (giọng trong đầu) | Volcanic ash, lime, water. That's it. | Volcanic ash, lime, water. That's it. |
| 1 | 7–8 | Centurion hô xa (Latin) | Iacite! | [Throw!] |
| 2 | 0.5–3.5 | Lính (giọng trong đầu) | It sets underwater. Even in the sea. | It sets underwater. Even in the sea. |
| 2 | 6–9 | Lính (giọng trong đầu) | Some harbours like this still stand. | Some harbours like this still stand. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep17-harbour.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on building duty at Trajan's new harbour at Centumcellae on the coast of Italy, around 106 AD.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: the POV hands shovel grey volcanic ash into a big wooden trough; a crewmate pours lime and water; it turns into thick grey paste.
3-7s: Workers tip baskets of the wet mix into a huge wooden box frame standing in the open sea, waves slapping outside it.
7-10s: The camera starts to rise; out at sea a wooden cargo ship tips huge stone blocks over its side with a great splash.
10-14s: Still rising, time-lapse: weeks fly by, the wooden frames come away, grey concrete blocks grow into two long curved harbour arms, and an island breakwater rises out of the sea between them.
14-17s: Time slows to real speed: wooden ships sail into the calm water inside the new harbour.
17-20s: High wide view at golden hour: the finished harbour on the open coast, waves breaking white on the breakwater, calm water inside.

Camera 0-10s: Handheld first-person close on the trough, then a slow rise. Hard coastal sun; salt spray from the waves, dust from the ash.
Camera 10-20s: Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Time-lapse inside the shot, done right: the camera keeps moving smoothly while clouds race, shadows sweep and the structure is built piece by piece; nothing melts, slides or morphs into place; then time slows back to real speed. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, VOICE A: "Volcanic ash, lime, water. That's it."
- 7-8s, VOICE B (Latin): "Iacite!"
- 10.5-13.5s, VOICE A: "It sets underwater. Even in the sea."
- 16-19s, VOICE A: "Some harbours like this still stand."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on building duty at Trajan's new harbour at Centumcellae on the coast of Italy, around 106 AD.

0-3s: Mid-action: the POV hands shovel grey volcanic ash into a big wooden trough; a crewmate pours lime and water; it turns into thick grey paste.
3-7s: Workers tip baskets of the wet mix into a huge wooden box frame standing in the open sea, waves slapping outside it.
7-10s: The camera starts to rise; out at sea a wooden cargo ship tips huge stone blocks over its side with a great splash.

Camera: Handheld first-person close on the trough, then a slow rise. Hard coastal sun; salt spray from the waves, dust from the ash.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Volcanic ash, lime, water. That's it."
- 7-8s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Iacite!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep17-harbour/clips/roman-ep17-harbour-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on building duty at Trajan's new harbour at Centumcellae on the coast of Italy, around 106 AD. Continue seamlessly from the attached start frame.

0-4s: Still rising, time-lapse: weeks fly by, the wooden frames come away, grey concrete blocks grow into two long curved harbour arms, and an island breakwater rises out of the sea between them.
4-7s: Time slows to real speed: wooden ships sail into the calm water inside the new harbour.
7-10s: High wide view at golden hour: the finished harbour on the open coast, waves breaking white on the breakwater, calm water inside.

Camera: Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Time-lapse inside the shot, done right: the camera keeps moving smoothly while clouds race, shadows sweep and the structure is built piece by piece; nothing melts, slides or morphs into place; then time slows back to real speed. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "It sets underwater. Even in the sea."
- 6-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Some harbours like this still stand."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
Roman harbour concrete gets stronger in seawater. Some of it still stands.

The trick: volcanic ash concrete that hardens underwater. And ships dumping huge stones to build an island.

Would you have believed it works?

AI-generated
```

## Nguồn

- **A** · Pliny Trẻ tả việc xây cảng Centumcellae (nay là Civitavecchia), có thả đá lớn từ thuyền để làm đảo chắn sóng (Thư VI.31).
- **A** · Bê tông tro núi lửa (pozzolana) đông cứng dưới nước (Vitruvius II.6, V.12); nhiều cảng cổ còn tồn tại.
- **B** · "Mạnh lên trong nước biển": nghiên cứu năm 2017 (Jackson và cộng sự) thấy nước biển tạo tinh thể mới làm bê tông cảng La Mã chắc hơn theo thời gian; kết luận còn đang được nghiên cứu tiếp.
- **B** · Không rõ có lính tham gia xây cảng này; nhân vật là lính đi làm công trình là giả định.
- **B** · Khung gỗ chứa bê tông trong nước là cách Vitruvius mô tả; chi tiết thao tác là tái hiện.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*iacite* = ném/thả xuống (số nhiều)), nhưng câu hô chính xác không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
