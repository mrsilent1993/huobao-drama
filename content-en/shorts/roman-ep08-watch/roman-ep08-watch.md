# La Mã tập 8: Gác đêm trên tường trại (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Sleep on night watch?\NBad idea in Rome.  
**Chữ kết (3,5 giây cuối):** Four watches a night.\NStay awake.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | Second watch. Everyone else is asleep. | Second watch. Everyone else is asleep. |
| 1 | 8–9 | Centurion hô xa (Latin) | Signum? | [Password?] |
| 2 | 0.5–3 | Lính (giọng trong đầu) | New password every single night. | New password every single night. |
| 2 | 6–9 | Lính (giọng trong đầu) | Fall asleep up here? Don't. | Fall asleep up here? Don't. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep08-watch.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), night watch on the rampart walkway of a legionary fortress on the Rhine frontier, around 100 AD.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action, night: the POV hands grip the top of a wooden palisade; a torch flickers nearby; beyond the wall, dark forest and river mist under the moon.
3-7s: The POV looks along the walkway: another sentry far away by a torch; the fortress below asleep, rows of dark barrack roofs.
7-10s: Footsteps: a small patrol with a lantern climbs the wooden steps; the lead soldier holds out a small blank wooden tablet with no marks on it.
10-13s: The POV hand takes the blank tablet, turns it over and hands it back; the patrol soldier nods once.
13-16s: The patrol walks on along the wall with the lantern, getting smaller; the POV turns back to the dark forest.
16-20s: The camera rises from behind the POV shoulder: the whole fortress at night, tiny torches dotted along all four walls, the river glowing in moonlight, stars above.

Camera 0-10s: Handheld first-person at eye level, slow and still. Blue moonlight with warm torchlight from the torch on the wall; mist from the river.
Camera 10-20s: First-person at eye level, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Night: moonlight and small warm torch points only; never pitch black, every shape readable.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "Second watch. Everyone else is asleep."
- 8-9s, VOICE B (Latin): "Signum?"
- 10.5-13s, VOICE A: "New password every single night."
- 16-19s, VOICE A: "Fall asleep up here? Don't."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), night watch on the rampart walkway of a legionary fortress on the Rhine frontier, around 100 AD.

0-3s: Mid-action, night: the POV hands grip the top of a wooden palisade; a torch flickers nearby; beyond the wall, dark forest and river mist under the moon.
3-7s: The POV looks along the walkway: another sentry far away by a torch; the fortress below asleep, rows of dark barrack roofs.
7-10s: Footsteps: a small patrol with a lantern climbs the wooden steps; the lead soldier holds out a small blank wooden tablet with no marks on it.

Camera: Handheld first-person at eye level, slow and still. Blue moonlight with warm torchlight from the torch on the wall; mist from the river.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Second watch. Everyone else is asleep."
- 8-9s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Signum?"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep08-watch/clips/roman-ep08-watch-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), night watch on the rampart walkway of a legionary fortress on the Rhine frontier, around 100 AD. Continue seamlessly from the attached start frame.

0-3s: The POV hand takes the blank tablet, turns it over and hands it back; the patrol soldier nods once.
3-6s: The patrol walks on along the wall with the lantern, getting smaller; the POV turns back to the dark forest.
6-10s: The camera rises from behind the POV shoulder: the whole fortress at night, tiny torches dotted along all four walls, the river glowing in moonlight, stars above.

Camera: First-person at eye level, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Night: moonlight and small warm torch points only; never pitch black, every shape readable.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "New password every single night."
- 6-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Fall asleep up here? Don't."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
Falling asleep on night watch was one of the worst crimes in the Roman army.

The night is split into four watches. A patrol comes round to check you're awake, and the password changes every night.

Could you stay awake?

AI-generated
```

## Nguồn

- **A** · Đêm chia làm 4 phiên gác (vigiliae) (Vegetius III.8).
- **A** · Mật khẩu (signum) truyền bằng thẻ gỗ (tessera), có tuần tra kiểm tra lính gác (Polybius VI.34–35).
- **A** · Ngủ gật khi gác là tội rất nặng (Polybius VI.37); bài đăng chỉ nói "one of the worst crimes", không tả hình phạt.
- **B** · Polybius tả quân thời Cộng hòa; áp cho năm 100 là hợp lý nhưng chi tiết có thể khác.
- **B** · Ngủ gật khi gác bị phạt rất nặng; clip chỉ đùa "Don't.", không nói hình phạt.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*signum* = mật khẩu, hiệu lệnh), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
