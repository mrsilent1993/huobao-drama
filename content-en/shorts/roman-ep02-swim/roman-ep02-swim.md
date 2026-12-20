# La Mã tập 2: Tân binh phải biết bơi (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Can’t swim? Then you\Ncan’t be a legionary.  
**Chữ kết (3,5 giây cuối):** No bridge? No problem.\NEvery recruit swims.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | No armour today. Just cold water. | No armour today. Just cold water. |
| 1 | 4–5 | Centurion hô xa (Latin) | Nata! | [Swim!] |
| 2 | 1–3.5 | Lính (giọng trong đầu) | Not every river has a bridge. | Not every river has a bridge. |
| 2 | 6–9 | Lính (giọng trong đầu) | So every one of us swims. | So every one of us swims. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep02-swim.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, on the bank of a wide calm side-arm of the Rhine near a legionary fortress, summer.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: bare feet step off a muddy bank into cold green river water; the POV hands push reeds aside; goosebumps on the forearms.
3-7s: Ahead, a long line of recruits in loincloths and short tunics wade chest-deep, then start swimming toward the far bank of a wide river; a centurion stands on the bank behind.
7-10s: The POV dives forward and swims: arms stroke through the water in front of the lens, splashes, the lens half in and half out of the water.
10-13s: The far bank with willows and a wooden watchtower comes closer, stroke by stroke.
13-16s: The POV hands grab roots and pull the body out; dripping arms; other recruits climb out beside, laughing and panting.
16-20s: The camera rises from behind the POV shoulder: the wide river, a line of small heads still swimming across, the fortress on the far bank, green forest beyond.

Camera 0-10s: Handheld first-person at water level. Soft dawn light; mist rising from the river surface.
Camera 10-20s: Swimming first-person continuing, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows. at sunrise, mist burning off the water.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "No armour today. Just cold water."
- 4-5s, VOICE B (Latin): "Nata!"
- 11-13.5s, VOICE A: "Not every river has a bridge."
- 16-19s, VOICE A: "So every one of us swims."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, on the bank of a wide calm side-arm of the Rhine near a legionary fortress, summer.

0-3s: Mid-action: bare feet step off a muddy bank into cold green river water; the POV hands push reeds aside; goosebumps on the forearms.
3-7s: Ahead, a long line of recruits in loincloths and short tunics wade chest-deep, then start swimming toward the far bank of a wide river; a centurion stands on the bank behind.
7-10s: The POV dives forward and swims: arms stroke through the water in front of the lens, splashes, the lens half in and half out of the water.

Camera: Handheld first-person at water level. Soft dawn light; mist rising from the river surface.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "No armour today. Just cold water."
- 4-5s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Nata!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep02-swim/clips/roman-ep02-swim-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, on the bank of a wide calm side-arm of the Rhine near a legionary fortress, summer. Continue seamlessly from the attached start frame.

0-3s: The far bank with willows and a wooden watchtower comes closer, stroke by stroke.
3-6s: The POV hands grab roots and pull the body out; dripping arms; other recruits climb out beside, laughing and panting.
6-10s: The camera rises from behind the POV shoulder: the wide river, a line of small heads still swimming across, the fortress on the far bank, green forest beyond.

Camera: Swimming first-person continuing, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows. at sunrise, mist burning off the water.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 1-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Not every river has a bridge."
- 6-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "So every one of us swims."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
In Rome’s army, every recruit had to learn to swim.

No armour today. The centurion points at the river and says one word: swim. Not every river has a bridge.

Could you cross it?

AI-generated
```

## Nguồn

- **A** · Vegetius (*Epitoma rei militaris* I.10): mọi tân binh phải học bơi vào mùa hè, vì sông không phải lúc nào cũng có cầu; quân ở Rome bơi ở sông Tiber sau giờ tập.
- **B** · Vegetius viết cuối thế kỷ 4; áp cho năm 100 là hợp lý nhưng không chắc từng chi tiết.
- **B** · Trang phục khi bơi (khố, áo ngắn) là suy đoán hợp lý.
- **C** · "Ngày thứ 9" và nhân vật người lính là hư cấu.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*nata* = bơi đi (mệnh lệnh của natare)), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Lời lính bằng tiếng Anh là giọng trong đầu nhân vật hư cấu (người La Mã nói tiếng Latin).
