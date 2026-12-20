# La Mã tập 21: Lần đầu bước vào Colosseum (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** 50,000 seats.\NBuilt in about 10 years.  
**Chữ kết (3,5 giây cuối):** Opened 80 AD.\NStill standing.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.3–3.3 | Lính (giọng trong đầu) | Leave in Rome. First time in here. | Leave in Rome. First time in here. |
| 1 | 5–7.5 | Lính (giọng trong đầu) | Fifty thousand people. One building. | Fifty thousand people. One building. |
| 2 | 1–2 | Centurion hô xa (Latin) | Sedete! | [Sit down!] |
| 2 | 6–8.5 | Lính (giọng trong đầu) | Built before I was born. | Built before I was born. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep21-colosseum.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on leave in Rome, entering the Colosseum on a morning before the games, around 100 AD; no fighting shown.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: Mid-action: the POV climbs steep stone stairs inside a dim vaulted corridor packed with people in tunics and togas; light ahead at the top.
3-7s: The POV steps out of a dark archway into blinding light: the giant oval bowl of the Colosseum opens up, tens of thousands of spectators filling the tiers.
7-10s: The POV looks down: the empty sand floor of the arena far below, workers raking it smooth; huge canvas awnings stretched overhead casting shade.
10-14s: The POV squeezes onto a stone bench high up among cheering spectators; a man next to him offers roasted chickpeas from a small cloth bag.
14-17s: Across the bowl: marble seats of the senators at the bottom, wooden seats at the top, a sea of people.
17-20s: Crane up from behind the POV shoulder and out over the rim: the whole Colosseum and the city of Rome around it, at golden hour.

Camera 0-10s: Handheld first-person climbing, then a slow look around; strong daylight bursting in from the opening; dust in the corridor from the crowd's feet.
Camera 10-20s: First-person seated at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, VOICE A: "Leave in Rome. First time in here."
- 5-7.5s, VOICE A: "Fifty thousand people. One building."
- 11-12s, VOICE B (Latin): "Sedete!"
- 16-18.5s, VOICE A: "Built before I was born."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on leave in Rome, entering the Colosseum on a morning before the games, around 100 AD; no fighting shown.

0-3s: Mid-action: the POV climbs steep stone stairs inside a dim vaulted corridor packed with people in tunics and togas; light ahead at the top.
3-7s: The POV steps out of a dark archway into blinding light: the giant oval bowl of the Colosseum opens up, tens of thousands of spectators filling the tiers.
7-10s: The POV looks down: the empty sand floor of the arena far below, workers raking it smooth; huge canvas awnings stretched overhead casting shade.

Camera: Handheld first-person climbing, then a slow look around; strong daylight bursting in from the opening; dust in the corridor from the crowd's feet.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Leave in Rome. First time in here."
- 5-7.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Fifty thousand people. One building."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep21-colosseum/clips/roman-ep21-colosseum-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) on leave in Rome, entering the Colosseum on a morning before the games, around 100 AD; no fighting shown. Continue seamlessly from the attached start frame.

0-4s: The POV squeezes onto a stone bench high up among cheering spectators; a man next to him offers roasted chickpeas from a small cloth bag.
4-7s: Across the bowl: marble seats of the senators at the bottom, wooden seats at the top, a sea of people.
7-10s: Crane up from behind the POV shoulder and out over the rim: the whole Colosseum and the city of Rome around it, at golden hour.

Camera: First-person seated at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 1-2s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Sedete!"
- 6-8.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Built before I was born."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
The Colosseum: about 50,000 seats, built in roughly 10 years.

I've slept in tents for years. Then I walk up the stairs into this.

Around 50,000 seats, awnings for shade, and snacks.

Where would you sit?

AI-generated
```

## Nguồn

- **A** · Colosseum khánh thành năm 80 dưới thời Titus.
- **A** · Có bạt che nắng (velarium); ghế xếp theo tầng lớp, nghị viên ngồi dưới cùng.
- **B** · Sức chứa khoảng 50.000 người là ước tính (có học giả ước 50.000–80.000).
- **B** · Đồ ăn vặt như đậu gà rang là suy đoán hợp lý từ khảo cổ cống thoát nước Colosseum.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*sedete* = ngồi xuống (số nhiều)), nhưng câu hô chính xác không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
