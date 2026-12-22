# La Mã tập 27 (Trận đánh 4): Hatra, thành sa mạc đánh bại Trajan, năm 117 (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** The city that beat Trajan?\NFlies.  
**Chữ kết (3,5 giây cuối):** Hatra, 117 AD.\NTrajan never took it.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | Heat. No water. And the flies. | Heat. No water. And the flies. |
| 2 | 0.5–1.5 | Centurion hô xa (Latin) | Scuta! | [Shields up!] |
| 2 | 3–5 | Lính (giọng trong đầu) | Hail. In the desert. | Hail. In the desert. |
| 2 | 6.5–9.5 | Lính (giọng trong đầu) | We're leaving. The city won. | We're leaving. The city won. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep27-hatra.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), in the siege camp before the desert city of Hatra in Mesopotamia, 117 AD; no fighting close.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: the POV hand waves frantically at a swarm of flies covering a piece of bread and a cup of water.
3-7s: A Roman camp in brutal desert heat: soldiers hide under cloaks stretched on spears, heat haze shimmering over the sand.
7-10s: Far away through the haze, the huge round walls and towers of Hatra rise from the flat desert; the sky above it turns dark purple.
10-13s: Thunder cracks; big hailstones bounce off the raised shields and the sand; soldiers crouch under their shields, laughing in disbelief.
13-16s: The storm passes; a rainbow arcs over the round walls of Hatra; steam rises from the wet sand.
16-20s: The camera rises from behind the POV shoulder: the Roman camp packing up, a long column starting to march away across the desert, the round city untouched behind it.

Camera 0-10s: Handheld first-person at seated eye level, then a slow look across the camp. Harsh white midday sun, heat haze; dust blowing. Battle and crowds stay far away, soft in rain, snow, dust or haze; nothing sharp far away; no weapons striking anyone.
Camera 10-20s: First-person crouched, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows. after the storm.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "Heat. No water. And the flies."
- 10.5-11.5s, VOICE B (Latin): "Scuta!"
- 13-15s, VOICE A: "Hail. In the desert."
- 16.5-19.5s, VOICE A: "We're leaving. The city won."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), in the siege camp before the desert city of Hatra in Mesopotamia, 117 AD; no fighting close.

0-3s: Mid-action: the POV hand waves frantically at a swarm of flies covering a piece of bread and a cup of water.
3-7s: A Roman camp in brutal desert heat: soldiers hide under cloaks stretched on spears, heat haze shimmering over the sand.
7-10s: Far away through the haze, the huge round walls and towers of Hatra rise from the flat desert; the sky above it turns dark purple.

Camera: Handheld first-person at seated eye level, then a slow look across the camp. Harsh white midday sun, heat haze; dust blowing. Battle and crowds stay far away, soft in rain, snow, dust or haze; nothing sharp far away; no weapons striking anyone.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Heat. No water. And the flies."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep27-hatra/clips/roman-ep27-hatra-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), in the siege camp before the desert city of Hatra in Mesopotamia, 117 AD; no fighting close. Continue seamlessly from the attached start frame.

0-3s: Thunder cracks; big hailstones bounce off the raised shields and the sand; soldiers crouch under their shields, laughing in disbelief.
3-6s: The storm passes; a rainbow arcs over the round walls of Hatra; steam rises from the wet sand.
6-10s: The camera rises from behind the POV shoulder: the Roman camp packing up, a long column starting to march away across the desert, the round city untouched behind it.

Camera: First-person crouched, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows. after the storm.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-1.5s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Scuta!"
- 3-5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Hail. In the desert."
- 6.5-9.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "We're leaving. The city won."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
Hatra, 117 AD. Trajan, conqueror of Dacia, besieges a small desert city.

What stops him: brutal heat, no water, flies in every cup, then thunder and hail. (Cassius Dio)

Trajan never took Hatra.

Would you have stayed?

AI-generated
```

## Nguồn

- **A** · Trajan vây Hatra năm 117 và thất bại; Cassius Dio (68.31) kể nắng nóng, thiếu nước, ruồi bu vào đồ ăn thức uống, sấm sét, mưa đá, cầu vồng.
- **A** · Septimius Severus cũng vây Hatra hai lần (198–199) và thất bại.
- **B** · Không ghi "Rome never took it": sau này Hatra có thời là đồng minh hoặc chư hầu của La Mã (những năm 230). Nắng nóng là suy từ địa hình sa mạc, Dio chương 31 nói rõ ruồi, sấm, mưa đá.
- **B** · Tường thành Hatra hình tròn; quy mô và hình dạng năm 117 là tái hiện từ khảo cổ thời sau.
- **C** · Hài nhắm vào lính La Mã, không chế giễu người Hatra.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*scuta* = khiên (giơ khiên lên)), nhưng câu hô chính xác không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
