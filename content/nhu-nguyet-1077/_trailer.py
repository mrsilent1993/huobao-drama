#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" (làm lại lần 3, 30/11) theo skill cinematic-director-video (smixs/visual-skills, CC BY 4.0:
dàn dựng trước, cú pháp sau), giữ phần khóa tông màu và âm thanh từng nhịp của skill shortfilm-prompt và khoảnh khắc
nguyên nhân → kết quả của skill Seedance. 8 clip Muse, khoảng 79 giây.

Năm điểm neo (dramaturgy §13):
- Cảm xúc: sự kiên định của người giữ nhà trước sức ép.
- Hình ảnh lặp lại: CÂY CỌC TRE. Clip 4 cắm cọc → clip 5 bị đe dọa → clip 6 nứt → clip 7 được buộc lại → clip 8 bàn tay
  Anh Tư đặt lên nó.
- Âm thanh lặp lại: tiếng BÚA SẮT nện đe bên Tống (clip 1, 5) đối lại tiếng VỒ GỖ gõ cọc tre bên Lý (clip 4, 7, 8).
- Điểm gãy: đêm vượt sông, cọc tre nứt (clip 6), cắt đen, im lặng.
- Hình cuối: bàn tay Anh Tư đặt trên cây cọc nứt đã buộc dây, dòng sông trong sương.
Địa hình cố định: phía Tống luôn ở xa / phía trên khung hình; lũy nhà Lý luôn ở tiền cảnh, phía dưới khung hình.
Chạy: python3 _trailer.py → nn1077-trailer.md + nn1077-trailer.plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

from _tap3 import FACE, V_TU, SO_RULE  # noqa: E402
from _tap8 import V_NARR  # noqa: E402
from series import loi_muse, tieng_viet  # noqa: E402

BASE = "nn1077-trailer"

MULTI = ("Important direction: this must be a clearly edited multi-shot sequence with visible hard cuts between the "
         "shots listed below. Do not generate a single continuous take. Each shot has a different camera angle and "
         "framing. The tone is an epic historical war trailer.")
SINGLE = "Important direction: one continuous take, no cuts, slow and quiet."
STYLE = ("Visual style, locked for every clip (bản 4): the cinematic reveal-trailer look of a big-budget historical "
         "strategy game, but photorealistic live-action with real actors, real fire and mud: night, dusk or dawn; deep black "
         "shadows; warm torchlight against cold blue moonlight; thick smoke, floating embers, god rays; silhouettes against "
         "fire; shallow depth of field; rich film grain; warm-orange and teal grade; IMAX anamorphic look, 24mm wides, 50mm "
         "and 85mm closer shots, 100mm macro inserts. Handheld shot. Throughout, maintain an extremely subtle, breath-like "
         "camera float to enhance presence.")
STYLE_DAY = ("Visual style for this DAYTIME clip (bản 5, 02/12): the daylight reveal-trailer look of a big-budget "
             "historical strategy game, but photorealistic live-action: warm golden-beige dusty light, soft haze and heat "
             "shimmer, low contrast, desaturated earth tones with dull red-brown accents; long telephoto lenses (200-400mm) "
             "that compress massed formations into a wall of men; very shallow depth of field, the background a soft blur "
             "of ranks; slow lateral tracking and slow push-ins; rich film grain, IMAX anamorphic look. Handheld shot. "
             "Throughout, maintain an extremely subtle, breath-like camera float to enhance presence.")
DAY = {"A", "C", "D", "E", "F", "I", "J"}  # cảnh ngày theo kiểu trailer ban ngày; còn lại giữ kiểu đêm ánh đuốc (bản 4)

SLOW = ("SLOW MOTION: the whole clip is shot at a high frame rate and played about four times slower: embers drift, "
        "smoke curls, sparks and water drops hang in the air, cloth and hair move heavily; the narration stays at normal "
        "speed over the slow images.")
GEO = ("Geography, kept in every shot: the Song side is always far away or at the top of the frame; the Lý earth rampart "
       "with bamboo stakes is always in the foreground at the bottom of the frame; the river runs across the frame "
       "between them.")
GUARD = ("LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets and knee-length trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. "
         "SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. "
         "The young Lý king never appears; General Lý Thường Kiệt "
         "is seen ONLY from behind. No text, no subtitles, no logos, NO FLAGS OR BANNERS, no blood, no gore, no dead "
         "bodies, nobody killed on screen, no children, no game-engine look, no plastic skin, no posing for the camera, "
         "no sword fencing, no weapon touching a body.")
NARR = V_NARR + "; a grave legend-teller who leaves long silences between phrases, the SAME narrator voice in every clip"
CHANT = ("a deep, echoing, solemn male voice reciting slowly like a temple chant, OFF-SCREEN; nobody on screen moves "
         "their lips")
N = "the NARRATOR (off-screen voice-over)"

V_OLD = ("a dry, slow, self-assured male voice of an old court official in his 60s speaking Vietnamese with a slight foreign "
         "accent, every word clear, calm and condescending")
V_YOUNG = ("a sharp, mocking male voice of a court official in his 30s speaking Vietnamese with a slight foreign accent, every "
           "word clear")
V_MSG = ("a breathless, frightened male voice of a young messenger speaking Vietnamese with a slight foreign accent, every "
         "word clear, panting")
V_GEN = ("a deep, hard, measured male voice of a commander in his 50s speaking Vietnamese with a slight foreign accent, every "
         "word clear")
OLD = "THE OLD SONG OFFICIAL (an unnamed fictional court official)"
YOUNG = "THE YOUNG SONG OFFICIAL (an unnamed fictional court official)"
MSG = "THE SONG MESSENGER (unnamed)"
GEN = "THE SONG COMMANDER (an unnamed fictional commander)"
COURT = ("a great Song palace hall in Biện Kinh in warm golden daylight: tall red lacquered pillars, a long low table with a "
         "large painted map of rivers and mountains (only blurred ink marks, no writing), officials in dark-red and green "
         "round-collared robes with black winged hats kneeling on both sides, incense smoke in the sun shafts")

CLIPS = [
    dict(k="A", name="Ba đường", label="Biện Kinh · năm 1075 · dựng lại", who=OLD, voice=V_OLD, multi=False, slow=False,
         pre="Quan Tống: / ",
         line=(0.4, 9.2, "Giao Chỉ là nước nhỏ. Ta đánh xuống, họ chỉ có ba đường: giữ thành, xin hàng, hoặc chạy lên núi."),
         subs=[(0.4, 9.2, "Quan Tống: / Giao Chỉ là nước nhỏ. / Ta đánh xuống, họ chỉ có / ba đường: giữ thành, / xin hàng, / hoặc chạy lên núi.")],
         img=("Warm golden daylight in " + COURT + "; at the head of the map table an old official with a thin grey beard "
              "and a black winged hat leans over the map, one finger on it, realistic, vertical 9:16."),
         story=("The Song court is certain how a small southern kingdom will react. Function: Power. Emotion: calm arrogance. "
                "Unnamed fictional officials; historical basis: the Song court did prepare to attack Đại Việt in 1075."),
         shots=[(0.0, 10.0, "Medium shot, 85mm, slow push-in: the old official at the head of the long map table taps three "
                            "places on the painted map with one finger, one per option, unhurried; the officials around the "
                            "table nod; dust floats in the sun shafts; he speaks to the room, a thin smile, his eyes half closed.")],
         audio="a quiet palace hall, a brush laid on wood, distant bell, the faint hum of a low string note",
         final="the old official's finger resting on the map, the officials nodding"),
    dict(k="B", name="Đường thứ tư", label="", chuyen="cat", who="the NARRATOR (off-screen voice-over)", voice=None, multi=True,
         line=(0.8, 9.2, "Nhưng họ không nghĩ đến đường thứ tư. Có một người không chờ giặc đến cửa."),
         subs=[(0.8, 4.4, "Nhưng họ không nghĩ đến / đường thứ tư."), (5.0, 9.2, "Có một người / không chờ giặc đến cửa.")],
         img=("Night in a torchlit wooden hall of the Lý court, seen from directly behind a broad general in a frayed dark "
              "cloak over worn armor bending over a large map on a table (only blurred ink marks), torch smoke, realistic, "
              "vertical 9:16."),
         story=("Hard contrast with the Song court: the Lý general chooses the route nobody imagined, to strike first. "
                "Function: Shift. Emotion: cold resolve. General Lý Thường Kiệt is seen ONLY from behind."),
         shots=[(0.0, 5.0, "Medium, 50mm, from directly behind the general in the torchlit hall: in slow motion his hand "
                           "slides across the map from the south, over the mountains, deep into the north, and stops; torch "
                           "embers drift past."),
                (5.0, 10.0, "Cut to. Wide, 24mm, dawn on the sea in golden haze: hundreds of Lý war boats with patched "
                            "matting sails push out to sea in long lines, oars dipping together, in slow motion.")],
         audio="a single deep drum beat as the hand stops, then waves and hundreds of oars, low strings rising",
         final="the fleet pushing out to sea in long lines"),
    dict(k="C", name="Không bao giờ", label="", chuyen="cat", who=YOUNG, voice=V_YOUNG, multi=False, slow=False,
         pre="Quan Tống: / ",
         line=(0.4, 9.2, "Đánh sang đất Tống ư? Một nước nhỏ mà dám đánh trước? Chuyện đó không bao giờ xảy ra."),
         subs=[(0.4, 9.2, "Quan Tống: / Đánh sang đất Tống ư? / Một nước nhỏ / mà dám đánh trước? / Chuyện đó / không bao giờ xảy ra.")],
         img=("Warm golden daylight in " + COURT + "; a younger official with a short black beard and a black winged hat sits "
              "back on his heels with a mocking smile, realistic, vertical 9:16."),
         story=("A younger official mocks the very idea of a small kingdom striking first. Function: Pressure (dramatic irony). "
                "Emotion: contempt."),
         shots=[(0.0, 10.0, "Medium close, 85mm, static: the younger official sits back on his heels, flicks his sleeve, and "
                            "speaks with a mocking smile; two officials beside him chuckle silently behind their sleeves; "
                            "incense smoke drifts across the sun shaft behind him.")],
         audio="quiet hall, rustling silk, a soft chuckle, incense crackle",
         final="the younger official smiling, the officials chuckling behind their sleeves"),
    dict(k="D", name="Khâm Châu", label="Khâm Châu · cuối năm 1075", chuyen="cat", who="the NARRATOR (off-screen voice-over)",
         voice=None, multi=True,
         line=(0.8, 9.2, "Cuối năm 1075, Khâm Châu, rồi Liêm Châu, thất thủ chỉ trong vài ngày."),
         subs=[(0.8, 9.2, "Cuối năm 1075, / Khâm Châu, / rồi Liêm Châu, / thất thủ / chỉ trong vài ngày.")],
         img=("Grey dawn mist on a beach before the brick walls of a Song port town, dozens of Lý war boats sliding onto the "
              "sand, soldiers with rattan shields jumping into the shallows, realistic, vertical 9:16."),
         story=("While the Song court laughs, the Lý army is already ashore. Function: Action, the answer to the joke. Emotion: "
                "shock."),
         shots=[(0.0, 4.0, "Low at the water, 24mm, slow motion: boat bows slide onto the sand in the grey mist; bare feet "
                           "splash into the shallows; spray hangs in the air."),
                (4.0, 10.0, "Cut to. Wide, 35mm: the brick town gate stands open; sleepy Song guards in red-brown padded coats "
                            "stand up, see the lines of rattan shields and spears filling the street, and slowly lay down "
                            "their spears; nobody is hurt.")],
         audio="surf, splashing feet, the creak of a gate, then sudden silence",
         final="Song guards laying down their spears in the gateway"),
    dict(k="E", name="Tin dữ", label="Biện Kinh", chuyen="cat", who=MSG, voice=V_MSG, multi=False, slow=False,
         pre="Lính báo tin: / ",
         line=(0.4, 9.2, "Bẩm! Khâm Châu, Liêm Châu đã mất. Quân Giao Chỉ vây Ung Châu đã hơn một tháng!"),
         subs=[(0.4, 9.2, "Lính báo tin: / Bẩm! Khâm Châu, / Liêm Châu đã mất. / Quân Giao Chỉ / vây Ung Châu / đã hơn một tháng!")],
         img=("Warm golden daylight in " + COURT + "; at the door a young messenger in a mud-stained travel coat has dropped to "
              "his knees, out of breath, realistic, vertical 9:16."),
         story=("The news reaches the same hall. Function: Impact on the Song side. Emotion: the smiles freeze."),
         shots=[(0.0, 10.0, "Medium wide, 35mm, from the end of the map table: the mud-stained messenger kneels at the door, "
                            "panting, and gasps out the news; at the table the younger official's smile freezes, a brush "
                            "slips from an official's fingers and rolls across the map; the old official slowly lifts his "
                            "eyes from the map.")],
         audio="running footsteps, a door thrown open, panting, a brush clattering on wood, then dead silence",
         final="the brush lying on the map, the officials frozen"),
    dict(k="F", name="Chỉ một con sông", label="Bờ bắc sông Như Nguyệt · năm 1076", chuyen="fadeblack:0.5", who=GEN, voice=V_GEN,
         multi=False, slow=False, geo=True, pre="Tướng Tống: / ",
         line=(0.4, 9.2, "Lần này ta đem đại quân. Trước mặt chúng chỉ còn một con sông. Qua sông, là Thăng Long."),
         subs=[(0.4, 9.2, "Tướng Tống: / Lần này ta đem đại quân. / Trước mặt chúng / chỉ còn một con sông. / Qua sông, là Thăng Long.")],
         img=("Golden dusty daylight on the north bank of a river, telephoto shot: in the foreground, in profile, an unnamed "
              "Song commander in ornate dark iron lamellar armor, a long black cloak and a tall black hat, a thin grey beard; "
              "beside him a young aide in a pale blue robe; behind them, compressed into a soft blur, endless ranks of Song "
              "soldiers in red-brown padded coats and wide-brimmed hats filling the plain in dust haze, no flags, realistic, "
              "vertical 9:16."),
         story=("A year later the Song army reaches the river. Function: Power. Emotion: overwhelming confidence. The commander "
                "is an unnamed fictional character, not a real named general."),
         shots=[(0.0, 10.0, "Telephoto, 300mm, slow lateral track: the commander stands in profile looking across the river, "
                            "chin raised; his aide glances up at him; behind them the endless ranks fill the plain in the "
                            "golden dust; he speaks without turning his head, slowly, certain.")],
         audio="wind, the creak of armor and leather, thousands of feet marching in the distance, low drums",
         final="the commander in profile, the endless army behind him"),
    dict(k="G", name="Con sông có người giữ", label="", chuyen="cat", who="the NARRATOR (off-screen voice-over)", voice=None,
         multi=True, geo=True, combat=True,
         line=(0.8, 8.4, "Nhưng con sông ấy có cọc tre, có nỏ… và có một bài thơ."),
         subs=[(0.8, 8.4, "Nhưng con sông ấy / có cọc tre, có nỏ… / và có một bài thơ.")],
         img=("Night on a river, bamboo rafts crowded with Song soldiers holding tall shields crossing toward an earth rampart "
              "lined with sharpened bamboo stakes, torches flaring, realistic, vertical 9:16."),
         story=("The crossing fails against the bamboo line. Function: Crack. Emotion: the confidence breaks. Documentary "
                "realism in the fight, slow motion on the spectacle."),
         shots=[(0.0, 3.5, "Wide, 24mm, slow motion: rafts crowded with Song soldiers pole across the black water toward the "
                           "torchlit rampart."),
                (3.5, 7.0, "Cut to. Handheld at chest height, 35mm: at the bamboo fence two shield lines lean into each "
                           "other, spear shafts knock on rattan, a Lý soldier's heels slide in the mud; a bamboo stake bends "
                           "and cracks; only three or four men in frame; no fencing, no weapon touching a body."),
                (7.0, 10.0, "Cut to. Wide, 24mm, slow motion: a volley of crossbow bolts rises from the rampart against the "
                            "moon; then cut to black and silence at 9.0s.")],
         audio="water and rafts, a sudden roar, shields knocking, the crack of bamboo, the whistle of bolts, then total silence",
         final="black, silence"),
    dict(k="H", name="Nam quốc sơn hà", label="Theo truyền tụng", chuyen="cat", who="a SOLEMN OFF-SCREEN VOICE reciting a poem",
         voice=None, multi=True,
         line=(2.0, 7.0, "Nam quốc sơn hà, Nam đế cư."), subs=[(2.0, 7.0, "Nam quốc sơn hà / Nam đế cư.")],
         img=("Night, seen from directly behind a broad general in a dark cloak over worn armor standing on top of an earth "
              "rampart with his arms spread wide, facing thousands of soldiers below holding torches like a sea of fire, "
              "embers and smoke, no flags, realistic, vertical 9:16."),
         story=("Out of the silence the verse is heard (according to legend) and the army rises. Function: Shift, emotional "
                "peak. Emotion: resolve reborn. Lý Thường Kiệt seen ONLY from behind."),
         shots=[(0.0, 2.0, "Macro, 100mm: darkness, then one candle flame catches; embers drift up in slow motion."),
                (2.0, 6.5, "Cut to. Wide, 24mm, from directly behind the general on the rampart: in slow motion he spreads "
                           "his arms wide before thousands of soldiers holding torches like a sea of fire; his frayed cloak "
                           "lifts in the hot wind."),
                (6.5, 10.0, "Cut to. Medium, 50mm, low among the soldiers: in slow motion they raise shields and spears "
                            "together, torchlight on soot-streaked faces with set jaws, lips closed.")],
         audio="silence, ONE temple bell, the chant echoes over the field, ONE deep drum hit, the choir swells and holds",
         final="thousands of torches and raised shields below the general's back"),
    dict(k="I", name="Ta đã đoán sai", label="", chuyen="fadeblack:0.5", who=GEN, voice=V_GEN, multi=False, slow=False,
         geo=True, pre="Tướng Tống: / ",
         line=(0.4, 9.2, "Một nước nhỏ mà dám đánh trước, giữ được cả một con sông. Ta đã đoán sai ngay từ đầu."),
         subs=[(0.4, 9.2, "Tướng Tống: / Một nước nhỏ / mà dám đánh trước, / giữ được cả một con sông. / Ta đã đoán sai / ngay từ đầu.")],
         img=("Grey dawn mist on the north bank of a river, the same unnamed Song commander in dark iron lamellar armor and "
              "black cloak, now without his hat, standing alone in profile looking across at an earth rampart with bamboo "
              "stakes on the far bank, tents behind him half taken down, realistic, vertical 9:16."),
         story=("Callback to the first scene: the enemy admits the misjudgment. Function: Aftermath. Emotion: quiet defeat, "
                "respectful, not mocked."),
         shots=[(0.0, 10.0, "Medium, 85mm, static in the grey dawn mist: the commander, hatless, stands alone in profile, "
                            "looks across the river at the rampart, exhales slowly, lowers his eyes and speaks quietly; behind "
                            "him tents are being taken down.")],
         audio="morning birds, river water, the soft thud of tent poles being lowered",
         final="the commander lowering his eyes, the rampart across the river in the mist"),
    dict(k="J", name="Anh Tư", label="", chuyen="fadeblack:0.6", who="ANH TƯ", voice=V_TU, multi=False, face=True, slow=False,
         line=(1.6, 7.6, "Em không biết chữ Hán… mà câu đó, em nghe là hiểu."),
         subs=[(1.6, 7.6, "Em không biết chữ Hán… / mà câu đó, / em nghe là hiểu.")],
         img=("Quiet misty dawn on an earth rampart by a river, {FACE}, sitting beside a cracked bamboo stake bound with fresh "
              "rope, soot on his face, a torn sleeve, a wooden mallet across his knees, realistic, vertical 9:16."),
         story=("Exit. An ordinary soldier sits by the repaired stake and says one dry line. Function: Aftermath and final "
                "image. Emotion: quiet pride, deadpan."),
         shots=[(0.0, 10.0, "One continuous medium shot, 50mm: Anh Tư sits on the rampart beside the cracked bamboo stake "
                            "bound with fresh rope, soot on his cheeks, looks out at the misty river, exhales once, turns to "
                            "the camera and speaks deadpan, the faintest smile; after the line he rests his palm on the stake.")],
         audio="birdsong, gentle water, one distant wooden mallet knock on bamboo, a soft bamboo flute",
         final="Anh Tư's palm resting on the rope-bound bamboo stake, the misty river behind"),
]


HOOK = "Năm 1075 / nhà Tống tin rằng / Đại Việt chỉ có ba đường…"
END = "NHƯ NGUYỆT 1077 / Follow để xem tập 1 →"


def video_prompt(c):
    """Lời tiếng Việt ở đầu (tiêu chuẩn kênh), rồi cấu trúc 11 khối rút gọn của skill cinematic-director-video."""
    a, b, text = c["line"]
    timeline = " ".join(f"Shot {i}, {s:.1f}-{e:.1f}s: {d}" for i, (s, e, d) in enumerate(c["shots"], 1))
    return " ".join(x for x in [
        tieng_viet(c["who"], c["voice"] or (CHANT if "POEM" in c["who"].upper() else NARR), loi_muse(text), a, b),
        MULTI if c["multi"] else SINGLE, SLOW if c.get("slow", True) else "",
        (f"Character lock: Anh Tư is the person in the reference photo, the same face, hair and clothes: {FACE}."
         if c.get("face") else ""),
        f"Generate a 10-second {'multi-shot' if c['multi'] else 'single-shot'} historical war film trailer clip, "
        "photorealistic live-action, vertical 9:16, staircase editing: long, shorter, pause, impact.",
        f"Story: {c['story']}", STYLE_DAY if c["k"] in DAY else STYLE, GEO if c.get("geo") else "", f"Timeline: {timeline}",
        f"Audio, in order: {c['audio']}; no song, the music always stays under the voice.",
        f"Final frame: {c['final']}, stable and clean.", GUARD, SO_RULE] if x)


def main():
    plan = [f"# Dựng: python3 ../tools/tiktok.py {BASE}.plan.txt {BASE}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            f"hook: {HOOK}", f"end: {END}", "end_giay: 2.0", "nhan: AI tái hiện · dựa trên sử liệu", ""]
    subs = []
    md = ["# Trailer \"Như Nguyệt 1077\" (bản 6: cốt chuyện kiểu trailer \"Hannibal\", triều Tống đoán sai)", "",
          f"**{len(CLIPS)} clip Muse, khoảng {len(CLIPS) * 10 - 4} giây.** Bản 6 (02/12) theo **cốt chuyện** trailer Hannibal anh gửi "
          "(không chép hình, lời hay cảnh): bên kia ngồi bàn chắc chắn đối thủ chỉ có vài đường → cắt sang chính người họ coi "
          "thường đang làm đúng điều họ cho là không thể → tin dữ báo về → cao trào → bên kia tự nhận đã đoán sai.", "",
          "## Cốt chuyện cắt xen", "",
          "- **Triều Tống (ban ngày, vàng nâu):** quan già \"họ chỉ có ba đường: giữ thành, xin hàng, hoặc chạy lên núi\" (clip 1) → quan trẻ \"một nước nhỏ mà dám đánh trước? không bao giờ\" (clip 3) → lính báo tin \"Khâm Châu, Liêm Châu đã mất\" (clip 5) → tướng Tống bên sông \"trước mặt chúng chỉ còn một con sông\" (clip 6) → tướng Tống lúc bình minh \"ta đã đoán sai ngay từ đầu\" (clip 9).",
          "- **Phía nhà Lý (đêm và cảnh lớn, quay chậm):** \"đường thứ tư\": bàn tay Lý Thường Kiệt (từ phía sau) vạch qua bản đồ, hạm đội ra khơi (clip 2) → Khâm Châu thất thủ (clip 4) → con sông có cọc tre, có nỏ… và có một bài thơ (clip 7) → Nam quốc sơn hà, dang tay trước biển đuốc (clip 8) → Anh Tư chốt (clip 10).",
          "- **Nhân vật triều Tống đều không tên, hư cấu** (không gán lời cho Vương An Thạch, Quách Quỳ hay ai có thật); được dựng nghiêm túc, không bêu riếu. Không cờ; Lý Thường Kiệt chỉ từ phía sau; quân phục đúng thời (xem `../nghien-cuu/chuan-hinh-anh-quan-doi.md`).",
          "- **Lời thoại triều Tống nói tiếng Việt** (giọng hơi lơ lớ nước ngoài, rõ chữ), phụ đề ghi người nói ở đầu.", "",
          "**Lịch sử:** 1075 nhà Tống chuẩn bị đánh Đại Việt; Lý Thường Kiệt đem quân đánh trước; Ung Châu bị vây khoảng 42 ngày "
          "rồi thất thủ; phòng tuyến sông Như Nguyệt; quân Tống vượt sông ban đêm. Bài thơ: theo truyền tụng (mức C), có nhãn. "
          "Cây cọc nứt và Anh Tư là hư cấu.", "",
          "## Xem nhanh", "", "| Clip | Cảnh | Lời | Chức năng | Âm thanh |", "|---|---|---|---|---|"]
    md += [f"| {i} | {c['name']} | {c['line'][2]} | {c['story'].split('Function: ')[1].split('.')[0]} | {c['audio']} |"
           for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh; clip 8 kèm `anh_tu_ref.png`)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['k']} · {c['name']}** (clip {i}): lưu thành `{BASE}-canh-{c['k']}.png`", "```",
               c["img"].format(FACE=FACE), "```", ""]
    for i, c in enumerate(CLIPS, 1):
        f = f"{BASE}-{i}.mp4"
        md += [f"## Clip {i} · cảnh {c['k']} · {c['name']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{BASE}-canh-{c['k']}.png`" + (" + `anh_tu_ref.png`" if c.get("face") else ""),
               "", "**Video (Muse)**", "```", video_prompt(c), "```", ""]
        plan.append(f"clip: {f} | {c['label']}" + (f" | chuyen={c['chuyen']}" if c.get("chuyen") else ""))
        subs += [f"sub: {i} | {a}-{b} | {t}" for a, b, t in c["subs"]]
    plan += [""] + subs
    cap = ("Hai trăm năm trước Bạch Đằng 1288… có một người không đợi giặc đến cửa. Ông đi trước một bước, rồi trở về và "
           "chọn một dòng sông 🌊 Như Nguyệt 1077: 8 tập chính 19h, 8 tập nhỏ 12h, bắt đầu từ ngày mai. Bạn đoán xem người "
           "ấy là ai? 👇")
    md += ["## Đăng TikTok", "", "**Mô tả và hashtag:**", "```", cap,
           "#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #namquocsonha #anhtu", "```", "",
           "**Bình luận ghim:**", "```", "Mai 12h tập nhỏ đầu tiên, 19h tập 1 \"Ngồi yên đợi giặc?\" ⚔️ Follow để không lỡ tập nào!", "```", "",
           "Không trả lời đáp án \"người ấy là ai\" trong bình luận. Bật nhãn \"Nội dung do AI tạo\".", "",
           "## Đăng YouTube Shorts", "", "**Tiêu đề:**", "```", "NHƯ NGUYỆT 1077 | Trailer | Hai trăm năm trước Bạch Đằng #Shorts", "```", "",
           "**Mô tả:**", "```", cap, "",
           "Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); bài thơ theo truyền tụng; nhân vật Anh Tư là hư cấu.",
           "", "#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #lythuongkiet #anhtu", "```", "",
           "**Thẻ:**", "```", "trailer như nguyệt 1077, lý thường kiệt, sông như nguyệt, nam quốc sơn hà, kháng chiến chống tống, nhà lý, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts", "```", "",
           "Mục **\"Sử dụng AI\"** (AI use) trong phần Thuộc tính chọn **Có**.", "",
           "## Đăng Facebook", "", "Dùng mô tả TikTok, bỏ `#fyp #xuhuong`; đăng 19h ngày 0, ghim lên đầu trang; bật \"Thông tin về AI\".", "",
           "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((BASE + ".md", md), (BASE + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(name)
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(os.path.join(HERE, BASE + ".md")))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), BASE + ".md", BASE], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
