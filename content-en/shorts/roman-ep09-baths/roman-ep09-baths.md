# La Mã tập 9: Nhà tắm nóng trong doanh trại (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Hot baths on the frontier.\NIn 100 AD.  
**Chữ kết (3,5 giây cuối):** Caerleon fortress baths:\Nruins still standing.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.3–3.3 | Lính (giọng trong đầu) | No soap. Just oil and a scraper. | No soap. Just oil and a scraper. |
| 1 | 4.3–7 | Lính (giọng trong đầu) | Best building in the whole fortress. | Best building in the whole fortress. |
| 2 | 1–2 | Centurion hô xa (Latin) | Exite! | [Out!] |
| 2 | 6–9 | Lính (giọng trong đầu) | Hot water. At the edge of everything. | Hot water. At the edge of everything. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep09-baths.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), the bath house inside a legionary fortress in Britain, around 100 AD.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: The POV hands pour olive oil from a small bronze flask onto the forearm, then scrape it off with a curved bronze scraper; steam drifts past.
3-7s: A large vaulted hall: soldiers in towels sit on stone benches around a big hot pool, steam rising from the water; light falls through high windows.
7-10s: In a corner two soldiers play a board game with small glass counters on a stone bench, laughing; one rolls bone dice.
10-14s: The POV steps down stone stairs into the hot pool; the water rises to the chest; ripples, steam.
14-17s: The POV leans back against the edge and looks up at the vaulted ceiling, steam curling in the window light; tent-mates in the water nearby.
17-20s: Crane up from behind the POV shoulder and out through a high window: the long bath building with smoke rising from its furnace chimney, the fortress and green hills at golden hour.

Camera 0-10s: Handheld first-person at seated eye height, then a slow look around the hall; soft daylight shafts from the high windows through the steam rising from the hot pool.
Camera 10-20s: First-person at water level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, VOICE A: "No soap. Just oil and a scraper."
- 4.3-7s, VOICE A: "Best building in the whole fortress."
- 11-12s, VOICE B (Latin): "Exite!"
- 16-19s, VOICE A: "Hot water. At the edge of everything."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), the bath house inside a legionary fortress in Britain, around 100 AD.

0-3s: The POV hands pour olive oil from a small bronze flask onto the forearm, then scrape it off with a curved bronze scraper; steam drifts past.
3-7s: A large vaulted hall: soldiers in towels sit on stone benches around a big hot pool, steam rising from the water; light falls through high windows.
7-10s: In a corner two soldiers play a board game with small glass counters on a stone bench, laughing; one rolls bone dice.

Camera: Handheld first-person at seated eye height, then a slow look around the hall; soft daylight shafts from the high windows through the steam rising from the hot pool.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.3-3.3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "No soap. Just oil and a scraper."
- 4.3-7s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Best building in the whole fortress."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep09-baths/clips/roman-ep09-baths-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), the bath house inside a legionary fortress in Britain, around 100 AD. Continue seamlessly from the attached start frame.

0-4s: The POV steps down stone stairs into the hot pool; the water rises to the chest; ripples, steam.
4-7s: The POV leans back against the edge and looks up at the vaulted ceiling, steam curling in the window light; tent-mates in the water nearby.
7-10s: Crane up from behind the POV shoulder and out through a high window: the long bath building with smoke rising from its furnace chimney, the fortress and green hills at golden hour.

Camera: First-person at water level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 1-2s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Exite!"
- 6-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Hot water. At the edge of everything."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
Roman frontier forts had heated bath houses. In 100 AD.

Britain is cold and wet. But we get oil, a bronze scraper, a hot pool, and a board game in the corner.

Would you sign up for this?

AI-generated
```

## Nguồn

- **A** · Doanh trại lê dương Caerleon (xứ Wales) có nhà tắm lớn, xây khoảng năm 75; tàn tích còn mở cửa cho khách.
- **A** · Người La Mã tắm bằng dầu và dao cạo cong (strigil); sàn sưởi bằng lò đốt dưới sàn (hypocaust).
- **A** · Quân cờ thủy tinh, xúc xắc tìm thấy ở nhiều doanh trại.
- **B** · Khung cảnh, ánh sáng trong nhà tắm là tái hiện.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*exite* = ra ngoài (số nhiều)), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
