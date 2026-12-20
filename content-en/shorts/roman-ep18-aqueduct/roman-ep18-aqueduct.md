# La Mã tập 18: Đo dốc làm cống dẫn nước (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** No pumps. No engines.\NWater for miles.  
**Chữ kết (3,5 giây cuối):** Pont du Gard aqueduct:\Ndrops ~25 cm per km.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.3–3.3 | Lính (giọng trong đầu) | A long table. A groove of water. | A long table. A groove of water. |
| 1 | 4.5–5.5 | Centurion hô xa (Latin) | Recte! | [Straight!] |
| 2 | 0.5–3.5 | Lính (giọng trong đầu) | Downhill the whole way. Barely. | Downhill the whole way. Barely. |
| 2 | 6–8.5 | Lính (giọng trong đầu) | Gravity does the rest. | Gravity does the rest. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep18-aqueduct.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) helping survey and build an aqueduct for a legionary fortress, around 100 AD.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: the POV eye at the end of a long wooden levelling table; water in a long groove on top lies perfectly still; the POV hand taps a wedge under one leg.
3-7s: Across the hillside, a surveyor sights along a wooden cross on a pole with four hanging plumb lines; soldiers plant a line of tall marker poles across the valley.
7-10s: The camera starts to rise; time begins to speed up: soldiers dig a long channel following the poles along the slope.
10-14s: Still rising, time-lapse: tall stone arches rise across the valley one after another, scaffolding climbing and vanishing.
14-17s: Time slows to real speed: the camera glides along the top of the finished arches beside the stone channel as the first clear water arrives, flowing gently.
17-20s: High wide view at golden hour: the aqueduct marching across the valley on its arches all the way to the fortress.

Camera 0-10s: Close first-person at table height, then a slow rise. Hard morning sun from the side; dust from the digging.
Camera 10-20s: Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Time-lapse inside the shot, done right: the camera keeps moving smoothly while clouds race, shadows sweep and the structure is built piece by piece; nothing melts, slides or morphs into place; then time slows back to real speed. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, VOICE A: "A long table. A groove of water."
- 4.5-5.5s, VOICE B (Latin): "Recte!"
- 10.5-13.5s, VOICE A: "Downhill the whole way. Barely."
- 16-18.5s, VOICE A: "Gravity does the rest."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) helping survey and build an aqueduct for a legionary fortress, around 100 AD.

0-3s: Mid-action: the POV eye at the end of a long wooden levelling table; water in a long groove on top lies perfectly still; the POV hand taps a wedge under one leg.
3-7s: Across the hillside, a surveyor sights along a wooden cross on a pole with four hanging plumb lines; soldiers plant a line of tall marker poles across the valley.
7-10s: The camera starts to rise; time begins to speed up: soldiers dig a long channel following the poles along the slope.

Camera: Close first-person at table height, then a slow rise. Hard morning sun from the side; dust from the digging.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "A long table. A groove of water."
- 4.5-5.5s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Recte!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep18-aqueduct/clips/roman-ep18-aqueduct-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) helping survey and build an aqueduct for a legionary fortress, around 100 AD. Continue seamlessly from the attached start frame.

0-4s: Still rising, time-lapse: tall stone arches rise across the valley one after another, scaffolding climbing and vanishing.
4-7s: Time slows to real speed: the camera glides along the top of the finished arches beside the stone channel as the first clear water arrives, flowing gently.
7-10s: High wide view at golden hour: the aqueduct marching across the valley on its arches all the way to the fortress.

Camera: Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Time-lapse inside the shot, done right: the camera keeps moving smoothly while clouds race, shadows sweep and the structure is built piece by piece; nothing melts, slides or morphs into place; then time slows back to real speed. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Downhill the whole way. Barely."
- 6-8.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Gravity does the rest."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
The Romans moved water for miles with no pumps. Just a tiny slope.

We measure it with a water table and a cross on a stick, then build so the water flows downhill. Barely.

Would you trust that slope?

AI-generated
```

## Nguồn

- **A** · Dụng cụ đo: bàn cân nước chorobates và chữ thập dây dọi groma (Vitruvius VIII.5; Hero of Alexandria).
- **A** · Nhiều doanh trại lê dương có cống dẫn nước riêng; lính có thợ đo đạc (mensor).
- **B** · Độ dốc trung bình tuyến Pont du Gard khoảng 25 cm/km là số ước tính phổ biến.
- **B** · Thao tác chêm chân bàn là tái hiện.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*recte* = thẳng, đúng rồi), nhưng câu hô chính xác không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
