# La Mã tập 7: Bên trong đội hình rùa (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** 30 men. One shell.\NZero visibility.  
**Chữ kết (3,5 giây cuối):** Shields overhead.\NWalk as one.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | Hot. Dark. Shoulder to shoulder. | Hot. Dark. Shoulder to shoulder. |
| 1 | 7–8 | Centurion hô xa (Latin) | Testudo! | [Form the tortoise!] |
| 2 | 1–4 | Lính (giọng trong đầu) | Hold the line. No one turns back. | Hold the line. No one turns back. |
| 2 | 6.5–9 | Lính (giọng trong đầu) | Thirty men. One shell. | Thirty men. One shell. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep07-testudo.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, a drill on the training field outside a legionary fortress, no enemy, no fighting.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: Darkness and thin slits of sunlight: the POV hands hold a large curved red rectangular shield overhead; shields of the men around overlap like roof tiles.
3-7s: Inside the formation: helmets and shoulders of soldiers packed close, breathing hard, everyone stepping in time; light flickers through the gaps.
7-10s: A muffled shout from outside; every shield shifts and locks tighter, the gaps close, and the space goes almost dark.
10-14s: The order to break: the overhead shields lift, daylight floods in, the POV blinks and looks out across the field.
14-17s: Ahead, another unit of about thirty soldiers forms its own tortoise and walks as one block toward a wooden practice wall, red shields on the front, sides and overhead like a shell; a centurion with a sideways crested helmet walks beside it.
17-20s: Crane up over the field: the shell of shields gleaming at golden hour, other units drilling in the distance, the fortress rampart behind.

Camera 0-10s: Handheld first-person in a cramped space, stepping in time; hard sun leaking through gaps between shields; dust kicked up by the feet.
Camera 10-20s: First-person at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "Hot. Dark. Shoulder to shoulder."
- 7-8s, VOICE B (Latin): "Testudo!"
- 11-14s, VOICE A: "Hold the line. No one turns back."
- 16.5-19s, VOICE A: "Thirty men. One shell."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, a drill on the training field outside a legionary fortress, no enemy, no fighting.

0-3s: Darkness and thin slits of sunlight: the POV hands hold a large curved red rectangular shield overhead; shields of the men around overlap like roof tiles.
3-7s: Inside the formation: helmets and shoulders of soldiers packed close, breathing hard, everyone stepping in time; light flickers through the gaps.
7-10s: A muffled shout from outside; every shield shifts and locks tighter, the gaps close, and the space goes almost dark.

Camera: Handheld first-person in a cramped space, stepping in time; hard sun leaking through gaps between shields; dust kicked up by the feet.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Hot. Dark. Shoulder to shoulder."
- 7-8s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Testudo!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep07-testudo/clips/roman-ep07-testudo-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, a drill on the training field outside a legionary fortress, no enemy, no fighting. Continue seamlessly from the attached start frame.

0-4s: The order to break: the overhead shields lift, daylight floods in, the POV blinks and looks out across the field.
4-7s: Ahead, another unit of about thirty soldiers forms its own tortoise and walks as one block toward a wooden practice wall, red shields on the front, sides and overhead like a shell; a centurion with a sideways crested helmet walks beside it.
7-10s: Crane up over the field: the shell of shields gleaming at golden hour, other units drilling in the distance, the fortress rampart behind.

Camera: First-person at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 1-4s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Hold the line. No one turns back."
- 6.5-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Thirty men. One shell."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
30 men, one shell of shields, and you can’t see a thing.

Front rank shields forward, sides out, everyone else overhead. Dark, hot, and you all step together.

Could you keep in step?

AI-generated
```

## Nguồn

- **A** · Đội hình rùa (testudo) được Cassius Dio, Livy mô tả và khắc trên cột Trajan.
- **A** · Khiên cong chữ nhật (scutum) là khiên của lính lê dương thời này.
- **B** · Số người một khối rùa thay đổi; 30 người là minh họa.
- **C** · Nhân vật người lính là hư cấu; cảnh là buổi tập, không phải trận đánh.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*testudo* = con rùa, tên đội hình), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Lời lính bằng tiếng Anh là giọng trong đầu nhân vật hư cấu (người La Mã nói tiếng Latin).
