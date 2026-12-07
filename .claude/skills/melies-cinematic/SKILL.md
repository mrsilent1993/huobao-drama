---
name: melies-cinematic
description: Camera grammar for AI video prompts (Muse4AI and similar text/image-to-video models), distilled from the 424 techniques of melies.co/cinematic-techniques. Use whenever writing or reviewing shot lists, start-frame prompts or video-clip prompts for the user's history channels (POV – Một Ngày Ở Đại Việt, the English POV-history channel on X, or any new series), or when the user asks for shots that are "hoành tráng", "điện ảnh", cinematic, epic, or mentions Melies, cẩu máy, flycam, time-lapse, góc máy, ánh sáng.
---

# Melies cinematic techniques: camera grammar for AI video

Source: melies.co/cinematic-techniques (424 techniques, 13 groups). The full library, one entry per technique with its definition and sample prompt, is in `references/melies-424.md`. That file states that only 4 techniques were checked directly on melies.co and the other 420 come from a GitHub mirror. This is general film language and has **not yet been tested specifically on Muse**. Treat the test table in the handbook as the authority once the user fills it in.

Channel triage of all 424 (use / conditional / don't use, with the condition or reason): `content-en/MELIES-424-CHO-POV.md`, generated and coverage-checked by `content-en/tools/melies_triage.py`. For a new channel, copy that script and re-triage instead of starting from scratch.

## The five laws

1. **One recipe per clip:** 1 shot size + 1 camera move + 1 angle + 1 light. At most **4 rule sentences** per clip prompt. Stacking techniques into 10 seconds makes the model do all of them badly.
2. **Name it, describe it done right, forbid the usual failure.** AI models reliably fake:
   - a crane with a tilt-up
   - a pull-back with a zoom-out
   - Steadicam with fake handheld shake
   - light beams with floating glowing stripes

   Every rule sentence in `references/rules.md` already carries its "done right / never" clause. Paste it verbatim.
3. **Everything has a visible source:**
   - smoke → a fire, torch or oven
   - dust → sledges, feet or wind
   - light shafts → a door or gap
   - steam → a pot
   - mist → dawn or water
4. **Epic comes from scale, not from close crowds.** Use aerials, cranes with a foreground anchor, and a small human against a giant structure. Crowds stay far and soft in haze. This is also what keeps battle and labour scenes safe.
5. **A long take only works with action on three planes** (foreground, midground, background). Otherwise cut it short.

## How to apply

- Write the clip's camera line in plain English with the trigger keywords (`aerial`, `crane up`, `push-in`, `lateral truck`, `rack focus`, `time-lapse`, `golden`, `dust`…). Then append the matching sentences from `references/rules.md`, or call the generator:
  - English time-travel POV channel (host: Dave, a modern delivery rider; one speaker per 10 s clip, Muse makes the voices): `content-en/tools/build_pov.py` builds the episode with the Muse dialogue prompt format (HARD RULES, spoken-language block, fixed character and voice blocks from `characters.py`, camera rules), and checks word counts and that jokes from `content-en/KHO-CAU-HAI-DAVE.md` are never reused.
  - Older narrator-only format (no host): `content-en/tools/camera.py` → `rules(desc, night=..., far_crowd=...)`. The episode builder `content-en/tools/build.py` does this automatically and enforces the standard (`bad 0`). `voice.py` makes the narration with Gemini TTS and captions timed to it, and `animatic.py` renders a 16:9 preview.
  - Recipe per clip: one shot size + one movement + one angle + one light, plus at most one lens or composition phrase. Name each technique by its Melies name in the camera line (e.g. "Tracking shot alongside…, low angle; hard sun; dust; rows of men as a repeating pattern").
  - Đại Việt channel (branch `claude/focused-hypatia-lm855k`): `content/tools/may_quay.py` → `luat(...)`.
- Episode arc for the 6-clip POV format, and per-scene recipes: `content-en/NGU-PHAP-MAY-QUAY-EN.md`. The Vietnamese-channel version is `content/NGU-PHAP-MAY-QUAY-MUSE.md` on the branch above.
- Transitions belong in post-production, not in the Muse prompt: hard cut by default, 0.3 s dissolve for time skips, J-cut narration 0.3 s early, fade to black at the end.

## Never use

- **Shots AI models handle badly:** FPV fly-throughs, 360° orbits, repeated Dutch tilts, fisheye, morphing, bullet time, slow-motion fighting, spark blizzards.
- **Channel safety:** no blood, death, corpses or whipping; no children's faces; no flags; no readable writing (models garble ancient scripts).
- **Wrong look for these channels:** neon, vaporwave, noir, and "viral looks" (plastic doll, clay, comic), unless the user asks for a trend video.
- **Period errors:** list per-era bans in the episode's style line (e.g. Old Kingdom Egypt: no camels, horses, wheels or iron).

## Working with the user

Reply in Vietnamese, Northern register: address the user as "anh", refer to yourself as "em". When a clip fails in Muse, ask which rule caused it, then remove or rewrite that sentence in `camera.py` (and regenerate `references/rules.md`). Don't patch around it.
