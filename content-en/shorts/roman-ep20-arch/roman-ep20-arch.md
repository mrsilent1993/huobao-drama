# La Mã tập 20: Dựng vòm đá, giây phút tháo khung gỗ (20 giây, một cú máy liền)

**Chữ mở (0–2,6 giây, hậu kỳ chèn):** Remove the frame.\NWill the arch hold?  
**Chữ kết (3,5 giây cuối):** The stones lock\Neach other in place.  
**Nhãn:** "AI-generated" nhỏ ở góc suốt video (hậu kỳ chèn).

## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)

| Clip | Giây | Ai nói | Lời | Phụ đề |
|---|---|---|---|---|
| 1 | 0.5–3 | Lính (giọng trong đầu) | Wooden frame first. Then the stones. | Wooden frame first. Then the stones. |
| 2 | 1–2 | Centurion hô xa (Latin) | Cavete! | [Watch out!] |
| 2 | 4–6 | Lính (giọng trong đầu) | This is the scary part. | This is the scary part. |
| 2 | 6.5–9 | Lính (giọng trong đầu) | It holds. It always holds. | It holds. It always holds. |

## Prompt 20 giây (một clip liền, file Muse: `clips/roman-ep20-arch.mp4`)

```
Vertical 9:16 video, 20 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) building the stone gateway of a legionary fortress, around 100 AD.
Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.

0-3s: Mid-action: the POV hands slide a wedge-shaped cut stone onto a curved wooden frame, next to other stones climbing up the curve.
3-7s: Masons set stones up both sides of the frame; scaffolding around a giant stone gateway with twin arches, fortress walls stretching away on both sides.
7-10s: A wooden crane lowers the last wedge stone into the gap at the very top of the arch; it slides in with a thud and a puff of dust.
10-13s: Below the arch, soldiers knock out the wooden wedges under the frame with mallets; the frame drops a few inches; dust falls.
13-16s: Everyone steps back and stares up; the bare stone arch stands on its own; one soldier lets out a breath and laughs.
16-20s: The camera rises from behind the POV shoulder: the finished double-arched gateway, the walls stretching away, a column of soldiers marching in through the new gate.

Camera 0-10s: Handheld first-person close on the hands, then looking up at the arch. Hard sun from the side; stone dust in the air.
Camera 10-20s: First-person looking up, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
VOICE A, the same voice for the whole video: voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences.
VOICE B: a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else.
AUDIO (spoken lines, sound only):
- 0.5-3s, VOICE A: "Wooden frame first. Then the stones."
- 11-12s, VOICE B (Latin): "Cavete!"
- 14-16s, VOICE A: "This is the scary part."
- 16.5-19s, VOICE A: "It holds. It always holds."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
The video ends exactly at 20 seconds on the final wide shot, stable and clean.
```

## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)

### Clip 1 (0–10 giây)

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) building the stone gateway of a legionary fortress, around 100 AD.

0-3s: Mid-action: the POV hands slide a wedge-shaped cut stone onto a curved wooden frame, next to other stones climbing up the curve.
3-7s: Masons set stones up both sides of the frame; scaffolding around a giant stone gateway with twin arches, fortress walls stretching away on both sides.
7-10s: A wooden crane lowers the last wedge stone into the gap at the very top of the arch; it slides in with a thud and a puff of dust.

Camera: Handheld first-person close on the hands, then looking up at the arch. Hard sun from the side; stone dust in the air.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 0.5-3s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "Wooden frame first. Then the stones."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
```

### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu

Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/roman-ep20-arch/clips/roman-ep20-arch-1.mp4` để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).

```
Vertical 9:16 video, 10 seconds, photorealistic cinematic historical epic, first-person POV of a Roman legionary (a fictional character) building the stone gateway of a legionary fortress, around 100 AD. Continue seamlessly from the attached start frame.

0-3s: Below the arch, soldiers knock out the wooden wedges under the frame with mallets; the frame drops a few inches; dust falls.
3-6s: Everyone steps back and stares up; the bare stone arch stands on its own; one soldier lets out a breath and laughs.
6-10s: The camera rises from behind the POV shoulder: the finished double-arched gateway, the walls stretching away, a column of soldiers marching in through the new gate.

Camera: First-person looking up, then Crane up, done right: the camera rises and eases slightly backward, one continuous slow ascent, keeping the POV shoulder as foreground anchor at the start so the parallax proves the height; never fake it with a tilt-up, a zoom-out or a cut. Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows.
Style: photorealistic historical epic, natural light, real dust and sweat, 24mm, slight film grain; NO flags, NO stirrups, NO modern objects.
HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; no blood or injury; distant people are small and simple with no visible faces.
First-person view: exactly two hands with five fingers each, no extra arms or legs.

SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.
AUDIO (spoken lines, sound only):
- 1-2s, a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically (c always hard like k, v like w), only the exact Latin word(s) given, nothing else: "Cavete!"
- 4-6s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "This is the scary part."
- 6.5-9s, voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences: "It holds. It always holds."
AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.
START FRAME: use the last frame of clip 1 as the first frame (image-to-video).
```

## Bài đăng X

```
The scariest moment in Roman building: knocking out the frame under a new arch.

The stones sit on a wooden frame. Then comes the scary part: knock the frame out and see if the arch holds.

Would you stand under it?

AI-generated
```

## Nguồn

- **A** · Vòm La Mã dựng trên khung gỗ (centering), đá hình nêm, đá đỉnh (keystone) đặt cuối; tháo khung sau khi đặt xong.
- **A** · Nhiều vòm La Mã xếp đá khô không cần vữa vẫn đứng (vd. Pont du Gard).
- **B** · Cổng doanh trại bằng đá có hai vòm là kiểu thường gặp; chi tiết cụ thể là tái hiện.
- **B** · Khẩu lệnh Latin: nghĩa từ đúng (*cavete* = coi chừng (số nhiều)), nhưng câu hô chính xác không được ghi lại; là dựng lại hợp lý.
- **C** · Nhân vật người lính và lời tiếng Anh (giọng trong đầu) là hư cấu; người La Mã nói tiếng Latin.
