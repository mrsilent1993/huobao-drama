# La Mã tập 5: Làm đường trên vách núi sông Danube (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Trajan built a road\Non a vertical cliff.  
**Chữ kết (3,5 giây cuối):** Danube gorge, 100 AD.\NThe plaque survives.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3.5 | Lính (giọng trong đầu) | Today's road? On a cliff. | Today's road? On a cliff. |
| 1 | 7–8 | Centurion hô xa (Latin) | Tenete! | [Hold it!] |
| 2 | 0.5–2.5 | Lính (giọng trong đầu) | Don't look down. | Don't look down. |
| 2 | 6.5–9 | Lính (giọng trong đầu) | Trajan's road. Our hands. | Trajan's road. Our hands. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep05-road.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, in the Iron Gates gorge of the Danube in 100 AD, where Trajan's legions cut a road into the cliff.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: Looking down: the POV hands hammer an iron chisel into grey limestone; stone chips fly; far below, the green Danube rushes through the narrow gorge.
3-7s: Along the cliff, soldiers in tunics with leather belts cut a narrow ledge into the rock face; square holes are cut into the wall below the ledge.
7-10s: Two soldiers slide a long heavy wooden beam into one of the square holes so it sticks out over the river like a bracket; a centurion with a sideways crested helmet watches from the ledge.
10-14s: The POV walks along a finished wooden walkway laid on the beams, planks under the feet, the cliff on the left, the drop to the river on the right.
14-17s: A long line of soldiers with packs marches along the cliff road ahead, small against the giant rock walls.
17-20s: The camera rises from behind the POV shoulder over the gorge: the thin road clinging to the cliff for miles through the gorge, tiny marching soldiers, high limestone walls at golden hour.

Camera 0-10s: Handheld first-person close on the hands, then looking along the cliff; hard sun from the side; dust from the chisels.
Camera 10-20s: First-person walking at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, VOICE A: "Today's road? On a cliff."
- 7-8s, VOICE B (Latin): "Tenete!"
- 10.5-12.5s, VOICE A: "Don't look down."
- 16.5-19s, VOICE A: "Trajan's road. Our hands."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, in the Iron Gates gorge of the Danube in 100 AD, where Trajan's legions cut a road into the cliff.

0-3s: Looking down: the POV hands hammer an iron chisel into grey limestone; stone chips fly; far below, the green Danube rushes through the narrow gorge.
3-7s: Along the cliff, soldiers in tunics with leather belts cut a narrow ledge into the rock face; square holes are cut into the wall below the ledge.
7-10s: Two soldiers slide a long heavy wooden beam into one of the square holes so it sticks out over the river like a bracket; a centurion with a sideways crested helmet watches from the ledge.

Camera: Handheld first-person close on the hands, then looking along the cliff; hard sun from the side; dust from the chisels.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Today's road? On a cliff."
- 7-8s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Tenete!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep05-road/clips/roman-ep05-road-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a young Roman legionary (a fictional character), around 100 AD, in the Iron Gates gorge of the Danube in 100 AD, where Trajan's legions cut a road into the cliff. Continue seamlessly from the attached start frame.

0-4s: The POV walks along a finished wooden walkway laid on the beams, planks under the feet, the cliff on the left, the drop to the river on the right.
4-7s: A long line of soldiers with packs marches along the cliff road ahead, small against the giant rock walls.
7-10s: The camera rises from behind the POV shoulder over the gorge: the thin road clinging to the cliff for miles through the gorge, tiny marching soldiers, high limestone walls at golden hour.

Camera: First-person walking at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-2.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Don't look down."
- 6.5-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Trajan's road. Our hands."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
Trajan built a road on a vertical cliff above the Danube, in 100 AD.

Problem: the river runs between cliffs.

So we cut a ledge into the rock and hang a wooden road over the water.

Would you walk on it?

AI-generated
```

## Nguồn

- **A** · Đường của Trajan ở hẻm Iron Gates (Djerdap) xây xong năm 100; tấm bia Tabula Traiana ghi việc này vẫn còn (năm 1972 được dời lên cao khi làm đập).
- **A** · Đường gồm gờ đá đục vào vách và sàn gỗ gác trên dầm cắm vào lỗ vuông; dấu lỗ dầm còn thấy được.
- **A** · Lính lê dương làm đường, cầu, công trình là việc thường xuyên.
- **B** · Chi tiết dụng cụ và cách gác dầm trong clip là tái hiện.
- **C** · Nhân vật người lính là hư cấu.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*tenete* = giữ chặt (số nhiều)), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Lời lính bằng tiếng Anh là giọng trong đầu nhân vật hư cấu (người La Mã nói tiếng Latin).
