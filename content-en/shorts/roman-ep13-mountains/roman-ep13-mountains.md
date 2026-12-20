# La Mã tập 13: Lên núi tới kinh đô Dacia, năm 106 (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Their capital hid\Nin the clouds.  
**Chữ kết (3,5 giây cuối):** Sarmizegetusa, 106 AD:\Nthe last Dacian stronghold.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | No roads up here. Just trees. | No roads up here. Just trees. |
| 1 | 4–5 | Centurion hô xa (Latin) | Silentium! | [Silence!] |
| 2 | 0.5–3 | Lính (giọng trong đầu) | Their capital. Right over there. | Their capital. Right over there. |
| 2 | 6–9 | Lính (giọng trong đầu) | Nobody talks. Sound carries up here. | Nobody talks. Sound carries up here. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep13-mountains.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), summer 106 AD, marching up the forested Orastie Mountains toward the Dacian capital Sarmizegetusa; no fighting.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: Looking down: hobnailed sandals climb a steep muddy path between roots and rocks; the POV hand grabs a branch to pull up.
3-7s: A long column of legionaries winds up the forest path ahead in thick mist between tall beech trees, shields on their backs, nobody talking.
7-10s: The POV stops at a gap in the trees: across the valley, high on a far ridge, the stone walls and terraces of a mountain fortress appear through the mist, small and far away.
10-14s: The column reaches a clearing on the ridge and halts; soldiers drop packs and drink from leather water skins, looking toward the far fortress.
14-17s: Soldiers start cutting trees and stacking timber for a camp rampart; the far fortress still visible across the valley.
17-20s: Crane up from behind the POV shoulder: endless forested mountains, the Roman camp starting on one ridge, the distant fortress on another, mist in the valleys at golden hour.

Camera 0-10s: Handheld first-person at eye height, climbing; soft grey light in the mist at dawn; breath visible in the cold air.
Camera 10-20s: First-person at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "No roads up here. Just trees."
- 4-5s, VOICE B (Latin): "Silentium!"
- 10.5-13s, VOICE A: "Their capital. Right over there."
- 16-19s, VOICE A: "Nobody talks. Sound carries up here."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), summer 106 AD, marching up the forested Orastie Mountains toward the Dacian capital Sarmizegetusa; no fighting.

0-3s: Looking down: hobnailed sandals climb a steep muddy path between roots and rocks; the POV hand grabs a branch to pull up.
3-7s: A long column of legionaries winds up the forest path ahead in thick mist between tall beech trees, shields on their backs, nobody talking.
7-10s: The POV stops at a gap in the trees: across the valley, high on a far ridge, the stone walls and terraces of a mountain fortress appear through the mist, small and far away.

Camera: Handheld first-person at eye height, climbing; soft grey light in the mist at dawn; breath visible in the cold air.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "No roads up here. Just trees."
- 4-5s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Silentium!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep13-mountains/clips/roman-ep13-mountains-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), summer 106 AD, marching up the forested Orastie Mountains toward the Dacian capital Sarmizegetusa; no fighting. Continue seamlessly from the attached start frame.

0-4s: The column reaches a clearing on the ridge and halts; soldiers drop packs and drink from leather water skins, looking toward the far fortress.
4-7s: Soldiers start cutting trees and stacking timber for a camp rampart; the far fortress still visible across the valley.
7-10s: Crane up from behind the POV shoulder: endless forested mountains, the Roman camp starting on one ridge, the distant fortress on another, mist in the valleys at golden hour.

Camera: First-person at eye level, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Their capital. Right over there."
- 6-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Nobody talks. Sound carries up here."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
The Dacian capital sat high in the mountains, hidden in fog. Trajan’s legions climbed anyway.

No roads. Thick forest, fog, and somewhere above us, their capital.

The ruins are still up there, in Romania.

Would you make the climb?

AI-generated
```

## Nguồn

- **A** · Sarmizegetusa Regia, kinh đô Dacia ở núi Orăștie (Romania), bị quân Trajan chiếm năm 106; tàn tích là di sản UNESCO.
- **B** · Đường hành quân, thời gian vây thành và địa hình cụ thể trong clip là tái hiện.
- **B** · Clip không có cảnh đánh nhau; chỉ thấy thành ở xa.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*silentium* = im lặng), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
