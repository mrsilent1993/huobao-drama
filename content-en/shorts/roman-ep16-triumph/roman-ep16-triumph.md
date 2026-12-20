# La Mã tập 16: Diễu hành khải hoàn ở Rome, năm 107 (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Roman soldiers sang rude\Nsongs about their general  
**Chữ kết (3,5 giây cuối):** Then came 123 days\Nof games.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | Rome, 107. We won in Dacia. | Rome, 107. We won in Dacia. |
| 1 | 4–5.5 | Centurion hô xa (Latin) | Io triumphe! | [Hail, triumph!] |
| 2 | 0.5–3.5 | Lính (giọng trong đầu) | Today we're allowed to mock the general. | Today we're allowed to mock the general. |
| 2 | 6–8 | Lính (giọng trong đầu) | Just not too loudly. | Just not too loudly. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep16-triumph.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), marching in Trajan's triumph through the streets of Rome after the Dacian wars, 107 AD; the emperor only seen far away from behind.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: the POV marches in step through a packed street of Rome, laurel wreaths on the helmets ahead, flower petals falling from above.
3-7s: Thousands of spectators cheer from temple steps, balconies and rooftops; huge white marble columns, gilded bronze statues, petals in the air.
7-10s: Far ahead, seen from behind: a gilded chariot pulled by four white horses, a figure in purple standing in it, a man behind him holding a golden wreath over his head.
10-13s: Around the POV, soldiers grin and sing loudly, nudging each other, pointing toward the chariot.
13-16s: The procession passes beneath the giant curved wall of the Colosseum, crowds waving from its arches.
16-20s: The camera rises from behind the POV shoulder: the whole procession winding through the Forum between temples and gilded roofs, a sea of people on every step.

Camera 0-10s: Tracking shot alongside the column at marching pace, eye level. Hard bright sun; petals and dust in the air.
Camera 10-20s: Marching first-person continuing, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "Rome, 107. We won in Dacia."
- 4-5.5s, VOICE B (Latin): "Io triumphe!"
- 10.5-13.5s, VOICE A: "Today we're allowed to mock the general."
- 16-18s, VOICE A: "Just not too loudly."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), marching in Trajan's triumph through the streets of Rome after the Dacian wars, 107 AD; the emperor only seen far away from behind.

0-3s: Mid-action: the POV marches in step through a packed street of Rome, laurel wreaths on the helmets ahead, flower petals falling from above.
3-7s: Thousands of spectators cheer from temple steps, balconies and rooftops; huge white marble columns, gilded bronze statues, petals in the air.
7-10s: Far ahead, seen from behind: a gilded chariot pulled by four white horses, a figure in purple standing in it, a man behind him holding a golden wreath over his head.

Camera: Tracking shot alongside the column at marching pace, eye level. Hard bright sun; petals and dust in the air.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Rome, 107. We won in Dacia."
- 4-5.5s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Io triumphe!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep16-triumph/clips/roman-ep16-triumph-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), marching in Trajan's triumph through the streets of Rome after the Dacian wars, 107 AD; the emperor only seen far away from behind. Continue seamlessly from the attached start frame.

0-3s: Around the POV, soldiers grin and sing loudly, nudging each other, pointing toward the chariot.
3-6s: The procession passes beneath the giant curved wall of the Colosseum, crowds waving from its arches.
6-10s: The camera rises from behind the POV shoulder: the whole procession winding through the Forum between temples and gilded roofs, a sea of people on every step.

Camera: Marching first-person continuing, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Today we're allowed to mock the general."
- 6-8s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Just not too loudly."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
At a Roman triumph, soldiers were allowed to sing rude songs about their own general.

Tradition says soldiers sing rude songs about their own general today.

Then Rome throws 123 days of games.

What would you sing?

AI-generated
```

## Nguồn

- **A** · "Io triumphe!" là tiếng hô trong lễ khải hoàn (Horace, Livy).
- **A** · Lính hát bài chế giễu chính tướng của mình trong lễ khải hoàn (Suetonius, Caesar 49, 51).
- **A** · Sau chiến thắng Dacia, Trajan tổ chức 123 ngày hội (Cassius Dio 68.15).
- **B** · Năm khải hoàn (107) và lộ trình diễu hành qua Colosseum là ước tính.
- **B** · Người nô lệ cầm vòng nguyệt quế sau xe là hình ảnh truyền thống; câu thì thầm "memento mori" còn tranh cãi, nên clip không dùng.
- **C** · Nhân vật người lính là hư cấu. Trajan chỉ thấy từ xa, quay lưng, không nói.
