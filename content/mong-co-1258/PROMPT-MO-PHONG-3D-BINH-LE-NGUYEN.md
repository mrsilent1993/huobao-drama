Build a 9:16 vertical 3D tactical battle simulation web app of the BATTLE OF BÌNH LỆ NGUYÊN (Đại Việt vs. the Mongol army, 17 January 1258), presented as a military ISR reconnaissance drone feed. Use Three.js / WebGL2. All on-screen text is Vietnamese with full diacritics, exactly as written below. Original visual identity: no logos, names or watermarks of other channels.

## 0. DELIVERABLE
- One Vite + TypeScript project that also builds to a single static folder. Runs in desktop Chrome, no backend.
- Render size exactly 1080×1920. Total scripted length 75 seconds.
- Deterministic: seeded random numbers and fixed simulation step (1/30 s), so every playback and every recording is identical.
- Put all battle data (phases, unit groups, camera waypoints, texts, colours) in one file, `battle.config.ts`, so another battle can be made by replacing that file.

## 1. HISTORICAL FACTS TO RESPECT
- The Mongol army comes from the NORTH bank of a river; the Đại Việt army holds the SOUTH bank with infantry and war elephants. King Trần Thái Tông commands in person.
- Mongol commander: Ngột Lương Hợp Thai (Uriyangqadai). Vanguard: Triệt Triệt Đô (Chechegtu), who crosses and engages against orders. A Truật (Aju) has archers shoot at the elephants (source: An Nam chí lược, juan 4; it does not mention feet).
- The elephants panic, turn back and break their own infantry lines. Đại Việt LOSES the battle.
- Lê Phụ Trần (Lê Tần) rides alone through the enemy, persuades the king to withdraw, and shields him with boat planks from arrows. The king escapes by boat, so the Mongols win the field but miss their target.
- Army sizes are uncertain. Modern estimates for the Mongol side are about 3,000 horsemen plus 10,000 Yunnan foot soldiers; Đại Việt numbers are unknown. NEVER display a counter as a historical headcount.
- There is NO city and NO fortress on this battlefield. Do not add walls.
- Time of day is not recorded; the lighting below is a dramatization.

## 2. TERRAIN (1,600 m × 2,400 m)
- Flat river plain in northern Vietnam, dry season: harvested rice fields with low earth dikes, a raised dirt road, bamboo groves, two small hamlets of thatched roofs, reeds along the banks, low hills far to the north.
- One river crossing the map from west to east, about 120 m wide, with two shallow fords (west, centre). A landing with about 60 plain wooden boats on the south side, behind the Đại Việt line, reached through a small creek.
- Heightmap from layered noise plus hand-placed river, road and dikes. Water shader with slow flow, ripples where units cross, reflection of torches.
- Particles: ground mist, dust behind cavalry, splashes at the fords, trampled straw, smoke from torches. All pooled.
- Lighting keyed to the timeline: 0 s night with moon and torches → 15 s blue dawn → 25 s golden sunrise → 45 s hazy white daylight full of dust → 65 s grey light over the river. Keep units readable at every moment, never a black frame.

## 3. UNITS (3,600 agents)
Đại Việt, colour language indigo / brown, HUD green #58E08A:
- 1,500 infantry with spears and round rattan shields, in loose blocks, no metal helmets
- 240 archers and crossbowmen behind them
- 24 war elephants, plain wooden howdah, a driver and two men; no gold, no armour
- 1 king's elephant with a guard of 60; 1 hero rider: Lê Phụ Trần
Mongol army, colour language dark red / grey, HUD red #FF5A4F:
- 700 light horse archers; 260 heavy cavalry in wedges
- 850 Yunnan foot soldiers
- 3 commanders: Ngột Lương Hợp Thai (north bank), Triệt Triệt Đô (vanguard), A Truật (archers)
Rules for the look: low-poly but correct silhouettes; no writing, star or emblem on any flag; no blood, no gore. Fallen units sink and fade out in the dust.

Rendering: InstancedMesh per unit type, 3 LODs (mesh, low mesh, billboard), walk / run / attack motion in the vertex shader from a per-instance phase offset. No per-agent skinned meshes.

Behaviour: typed arrays + uniform spatial hash grid. Steering = separation, alignment, cohesion, formation slot, terrain cost (river slows infantry to 35 %, mud 60 %), obstacle avoidance. State machine per agent: MARCH, HOLD, CHARGE, ENGAGE, PANIC, ROUT, EMBARK. Morale per group: drops with losses, a fleeing neighbour or a panicking elephant within 25 m; below 30 % → ROUT. Horse archers advance, shoot, wheel away and return. Never perfect rows: every slot has positional noise and reaction delay.

Elephants: speed 4 m/s, large collision radius, frighten horses within 20 m. When hit by the arrow volley: 0.5–2.5 s random delay, turn 180°, run back through their own infantry, pushing agents aside and cutting morale. This cascade is the turning point and must read clearly from the air.

Arrows: instanced ballistic streaks, up to 1,500 alive, thin and fast, never glowing.

The script guarantees the historical outcome: simulation decides the details, phase triggers decide the result.

## 4. TIMELINE (75 s, 7 phases)
Each phase has: start time, title (bold uppercase), one caption, camera move, zoom, lighting key, unit orders. Camera moves on a Catmull-Rom spline with eased speed, light drone drift, no cuts except one optical-zoom jump per phase at most.

PHASE 01 | 0–10 s | title: TRONG SƯƠNG ĐÊM | caption: 17/1/1258. Quân Mông Cổ tới bờ bắc.
Night, moon, mist. The whole Mongol column with torches comes down the road to the river. Start with the drone already moving over the torches (no title card, action in the first second). Alt 420 m → 260 m, zoom 1.4x.

PHASE 02 | 10–20 s | title: BỜ NAM ĐÃ CHỜ SẴN | caption: Vua Trần Thái Tông đích thân ra trận.
Fly over the river to the Đại Việt line at blue dawn: infantry blocks, 24 elephants in front, king's elephant behind. Alt 240 m, orbit 40°, zoom 1.8x to the king.

PHASE 03 | 20–31 s | title: TIỀN QUÂN VƯỢT SÔNG | caption: Triệt Triệt Đô trái lệnh, đánh trước.
Vanguard cavalry splashes through the centre ford, then the west ford; the main body follows. Sunrise behind the dust. Camera low and fast along the ford, alt 90 m, zoom 1.4x → 2.2x.

PHASE 04 | 31–42 s | title: VOI TIẾN | caption: Đàn voi xô vào kỵ binh, ngựa hoảng.
Elephants advance, horses shy away, the Mongol vanguard bends back. Đại Việt is winning for a few seconds. Side tracking shot, alt 70 m, zoom 2.0x.

PHASE 05 | 42–53 s | title: NHẮM VÀO ĐÀN VOI | caption: A Truật cho bắn voi. Đàn voi hoảng, quay đầu.
Horse archers form an arc, one huge volley, 1 s of near silence, then the elephants turn and break their own lines. Zoom 2.8x on the first elephant, then pull back quickly to alt 300 m to show the whole line tearing open.

PHASE 06 | 53–64 s | title: MỘT NGƯỜI, MỘT NGỰA | caption: Lê Phụ Trần tới bên vua, khuyên lui.
Follow one rider against the stream of fleeing men to the king's elephant; the king's group turns toward the landing. Tracking camera, alt 60 m, zoom 2.4x.

PHASE 07 | 64–75 s | title: THUA TRẬN, CÒN VUA | caption: Lấy ván thuyền che tên. Vua Trần thoát.
Boats leave under arrows, planks raised around the king's boat, Mongol cavalry stops at the water's edge. Last 3 s: camera climbs to 450 m, boats get small, final line in the centre: "12 NGÀY SAU: ĐÔNG BỘ ĐẦU".

## 5. HUD
Draw the WHOLE HUD on one 2D canvas of 1080×1920 (not HTML elements), then composite it over the WebGL canvas, so that recording captures both. Font: "Be Vietnam Pro" for titles and "JetBrains Mono" for readouts, loaded before start; check that Ệ, Ử, Ữ, Ỗ render correctly. Thin lines, 85 % white, soft shadow, very light scan noise and vignette.
- Safe areas for TikTok / Shorts: keep all text out of the top 130 px, the bottom 340 px and the right 130 px.
- Top bar: blinking red REC dot + timecode running from T+00:00; label "MÔ PHỎNG · BÌNH LỆ NGUYÊN 1258". Two strength bars facing each other: "ĐẠI VIỆT" green, "MÔNG CỔ" red, each with a live percentage of remaining SIMULATED strength. Under them, small: "Quân số thật chưa rõ · số liệu mô phỏng".
- Heading strip with moving ticks "HDG 184°", "ALT 260 M", "ZOOM 1.8X", all from the real camera, updated at 10 Hz.
- Light corner brackets and a small centre reticle, 35 % opacity.
- World-to-screen callouts: thin leader line, small box, hide when off screen or behind the camera, never overlap (simple vertical push-apart), at most 3 at once. Texts: "TRẦN THÁI TÔNG", "LÊ PHỤ TRẦN", "ĐÀN VOI", "TRIỆT TRIỆT ĐÔ", "A TRUẬT", "NGỘT LƯƠNG HỢP THAI", "BẾN THUYỀN".
- Lower third above the bottom safe area: "GIAI ĐOẠN 01/07", title 64 px, caption 34 px, max two lines, slides in within 0.4 s.
- Permanent small label: "AI tái hiện · mô phỏng".

## 6. AUDIO (optional, WebAudio, generated in code)
Low wind and drone hum, distant drums that speed up phase by phase, hooves in water, one deep horn at phase 05, sudden near silence for 1 s before the elephants turn. No music library, no voice. Leave −12 dB headroom for a Vietnamese narrator added later. Mute button.

## 7. CONTROLS
Space play / pause; ← → previous / next phase; scrubber with 7 phase marks; F camera follow / free orbit; H hide the developer panel; R record.
Seeking must be exact: store a simulation snapshot at every phase start and re-simulate from there.
Clean recording mode: hides cursor and every control, plays 0–75 s, renders frame by frame at a fixed 30 fps (offline, not real time), and saves an MP4 (H.264 via WebCodecs + an mp4 muxer; fall back to WebM). Show progress.

## 8. PERFORMANCE AND ACCEPTANCE
- 60 fps target, 30 fps minimum in preview on a laptop with integrated graphics; automatic quality levels (3,600 / 2,400 / 1,500 agents).
- Under 150 draw calls; no memory allocation in the per-frame loop.
Check and report before finishing:
1. Two recordings are frame-identical.
2. The elephant turn at 42–53 s is understandable with the sound off.
3. Đại Việt ends clearly weaker, yet the king's boat gets away.
4. No text leaves the safe areas; all Vietnamese diacritics are correct.
5. No city walls, no writing or star on flags, no blood.
6. Take screenshots at 5, 15, 26, 37, 47, 58 and 72 s, look at them, and fix what looks wrong.

Build in this order, and show me the result after each step: (1) terrain, camera spline, lighting; (2) agents and formations; (3) the seven phases; (4) HUD; (5) recording.
