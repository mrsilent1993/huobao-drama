# La Mã tập 14: Tập bắn nỏ xoắn scorpio (20 giây)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** A 1,900-year-old\Nsniper machine.  
**Chữ kết (3,5 giây cuối):** Hand-wound, no gunpowder.\NHits across the field.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–2.5 | Lính (giọng trong đầu) | Today I'm on the scorpion. | Today I'm on the scorpion. |
| 1 | 7–8 | Centurion hô xa (Latin) | Mitte! | [Loose!] |
| 2 | 4–6.5 | Lính (giọng trong đầu) | Twisted sinew. That's the spring. | Twisted sinew. That's the spring. |
| 2 | 7–9.5 | Lính (giọng trong đầu) | Miss again, and I clean it. | Miss again, and I clean it. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep14-scorpion.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), artillery drill on the training field outside a legionary fortress, around 100 AD; target practice only.
Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and light logic; one clean hard cut at 10s only, no other cuts, no fades.

0-3s: The POV hands turn the winch handle of a scorpion, a bolt-shooting torsion machine on a wooden stand; two thick bundles of twisted cord groan as the arms pull back.
3-7s: A crewmate lays a long wooden bolt with an iron tip in the slider; the POV leans to aim along it toward a straw target on a wooden frame far across the field.
7-10s: The POV pulls the trigger lever: the arms snap forward with a loud crack, the bolt flies away from the camera across the field.
10-14s: Far across the field the bolt hits the straw target; straw bursts out of it.
14-17s: The crew laughs; down the line, more scorpions on wooden stands and one mounted on a mule cart, other crews winding them.
17-20s: Crane up from behind the POV shoulder: the long row of machines, the field, the fortress rampart behind, at golden hour.

Camera 0-10s: Handheld first-person close on the machine, then a steady look down the field; hard morning sun from the side; dust from the crew's feet.
Camera 10-20s: Long-lens view of the target, then first-person, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-2.5s, VOICE A: "Today I'm on the scorpion."
- 7-8s, VOICE B (Latin): "Mitte!"
- 14-16.5s, VOICE A: "Twisted sinew. That's the spring."
- 17-19.5s, VOICE A: "Miss again, and I clean it."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), artillery drill on the training field outside a legionary fortress, around 100 AD; target practice only.

0-3s: The POV hands turn the winch handle of a scorpion, a bolt-shooting torsion machine on a wooden stand; two thick bundles of twisted cord groan as the arms pull back.
3-7s: A crewmate lays a long wooden bolt with an iron tip in the slider; the POV leans to aim along it toward a straw target on a wooden frame far across the field.
7-10s: The POV pulls the trigger lever: the arms snap forward with a loud crack, the bolt flies away from the camera across the field.

Camera: Handheld first-person close on the machine, then a steady look down the field; hard morning sun from the side; dust from the crew's feet.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-2.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Today I'm on the scorpion."
- 7-8s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Mitte!"
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep14-scorpion/clips/roman-ep14-scorpion-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character), artillery drill on the training field outside a legionary fortress, around 100 AD; target practice only. Continue seamlessly from the attached start frame.

0-4s: Far across the field the bolt hits the straw target; straw bursts out of it.
4-7s: The crew laughs; down the line, more scorpions on wooden stands and one mounted on a mule cart, other crews winding them.
7-10s: Crane up from behind the POV shoulder: the long row of machines, the field, the fortress rampart behind, at golden hour.

Camera: Long-lens view of the target, then first-person, then crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent of about 4 seconds, keeping a foreground anchor at the start; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 4-6.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Twisted sinew. That's the spring."
- 7-9.5s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Miss again, and I clean it."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
The Romans had a sniper machine, powered by twisted sinew.

A bolt-thrower powered by twisted sinew. Wind it, aim it, loose it.

Trajan's Column even shows one on a mule cart.

Would you trust your aim?

AI-generated
```

## Nguồn

- **A** · Nỏ xoắn scorpio/ballista dùng bó gân thú xoắn làm lò xo (Vitruvius X.10–12, Heron).
- **A** · Cột Trajan khắc máy bắn đặt trên xe kéo (carroballista).
- **B** · Vegetius (II.25) ghi mỗi lê dương có 55 xe ballista, nhưng ông viết cuối thế kỷ 4.
- **B** · Tầm bắn hiệu quả vài trăm mét là ước tính; chữ kết chỉ ghi "across the field".
- **C** · "Máy bắn tỉa" ở chữ mở là cách nói vui.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*mitte* = bắn/thả đi), nhưng câu hô chính xác trong quân đội không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
