#!/usr/bin/env python3
"""Bạch Đằng 1288, tập 8 "Sông thành rừng": trận Bạch Đằng 9/4/1288, triều rút, thuyền giặc mắc cọc.
Mỗi clip một người nói, lời tiếng Việt đặt đầu prompt, khóa bối cảnh theo cảnh.
Chạy: python3 _tap8.py → bd1288-tap8-song-thanh-rung.md + bd1288-tap8.plan.txt + Word
"""
import os
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _gioi_thieu import STAKE
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

BASE = ("Epic cinematic historical naval battle film, live-action, photorealistic, sweeping aerial and crane shots, "
        "thousands of extras, vertical 9:16. Vietnam, Trần dynasty, 9 April 1288, the Bạch Đằng river between towering "
        "limestone karsts: Trần soldiers with topknots, black-lacquered teeth, brown cotton tunics, small light war boats; "
        "Yuan fleet of big wooden war junks with matting sails, soldiers in lamellar armor. Trần kings and Trần Hưng Đạo "
        "seen ONLY from far away or from behind. No text, no subtitles, NO FLAGS, BANNERS OR PENNANTS anywhere (also none on mast tops), no blood, no gore, no dead or "
        "drowning bodies, nobody killed on screen, no children.")
AUDIO = "Audio: {amb}; any music stays far UNDER the voice, so every Vietnamese word is perfectly clear."
EPIC = ("an original epic orchestral score with thundering war drums, low male choir, low strings, horns and a bamboo "
        "flute motif")
V_NARR = ("a calm, deep, slow male baritone with a Northern Vietnamese accent, documentary style, OFF-SCREEN voice-over; "
          "nobody on screen moves their lips")
V_CAI = "a clipped, gruff male voice in his 40s, Northern Vietnamese accent, short commands, low and tense"
V_QUAN = ("a harsh, panicked male voice in his 40s speaking Vietnamese with a slight foreign accent, shouting orders "
          "but every word clear")

# Khối thực thể có số đo (skill seedance-epic-fantasy-scifi): độ lớn mua bằng vật so sánh và góc thấp, không bằng chữ "epic".
ENT = {
    "fleet": ("FLEET: more than a hundred big Yuan wooden war junks, each about 30 m long; the side rail stands about 5 m "
              "above the water, three times the height of a soldier on deck; four huge bamboo-mat sails per ship, each about "
              "20 m tall. Appearance and number only."),
    "stake": ("STAKES: each stake is ONE whole stripped ironwood tree trunk, as thick as a grown man's thigh (20-30 cm), "
              "2.5-3 m long, crude sharpened tip, no iron tip; rows slanting downstream; even at low tide the exposed part "
              "stands taller than a man beside it. The stakes are spaced about one metre apart, so each one reads as a separate "
              "heavy log; the nearest stake always has a person or a small boat right beside it for scale. They look like "
              "short thick tree trunks, NEVER like thin sticks, reeds, bamboo poles, spears or fence posts. Appearance only."),
    "river": ("RIVER: the Bạch Đằng is about 600 m wide between 200 m tall limestone karst cliffs and mangroves; the stake "
              "field spans the whole river, about 150 m deep. Environment only."),
    "boats": ("TRẦN BOATS: hundreds of small flat-bottomed wooden boats, each about 6 m long with six rowers, one fifth the "
              "length of a junk and lower than half its side rail. Appearance only."),
}
TECH = ("Technical: volumetric fog, god rays through mist and smoke, photorealistic film VFX, 35 mm film grain, slight "
        "anamorphic flare, grade dark teal-grey and gold.")

SCENES = {
    "A": dict(name="Hạm đội tiến vào lúc triều lên",
              lock=("SCENE A: early morning, full high tide on the Bạch Đằng river between towering limestone karsts, golden "
                    "mist; the great Yuan fleet sails upriver in four long columns chasing a few small Trần boats far ahead."),
              img=("Epic aerial in early morning golden mist over a wide river between towering limestone karsts at full high "
                   "tide, more than a hundred big wooden war junks with full matting sails sailing upriver in four columns, a "
                   "few small boats fleeing far ahead, realistic, vertical 9:16."),
              amb=f"wind in full sails, creaking hulls, war drums from the fleet, {EPIC} confident and rising"),
    "R": dict(name="Mép sông, Anh Tư làm cây thước đo nước",
              lock=("SCENE R (keep IDENTICAL in every clip of this scene, only the water level changes): the muddy edge of the "
                    "Bạch Đằng river behind a screen of tall reeds and mangrove roots; Anh Tư stands IN the river facing the "
                    "camera, a thin red cloth band tied around each of his knees as a marker; Trần soldiers hide flat in the "
                    "reeds on the bank behind him with bows; beyond the reeds, out on the river, the great Yuan fleet."),
              img=("Cinematic shot at the muddy edge of a wide river behind tall reeds and mangrove roots, {FACE}, standing "
                   "chest-deep in the water facing the camera, soldiers hidden flat in the reeds behind him with bows, beyond "
                   "the reeds a great fleet of wooden war junks on the river, realistic, vertical 9:16."),
              amb="lapping water, rustling reeds, the fleet's drums passing on the river"),
    "F": dict(name="Boong thuyền chỉ huy",
              lock=("SCENE F (keep IDENTICAL in every clip of this scene): the bow deck of the lead Yuan war junk, tall bamboo-mat "
                    "sails behind, rows of soldiers in lamellar armor, karst cliffs passing; at the rail stands the Yuan officer: a tall man in his 40s with a thin mustache, lamellar armor with bronze plates and a round helmet with a red tassel."),
              img=("Cinematic shot on the bow deck of a big wooden war junk, tall matting sails behind, rows of soldiers in "
                   "lamellar armor, limestone cliffs passing, a tall Yuan officer with a thin mustache, bronze-plated lamellar "
                   "armor and a red-tasselled round helmet at the rail, realistic, vertical 9:16."),
              amb="wind, creaking timber, the fleet's drums"),
    "B": dict(name="Nước rút, cọc lim nhô lên",
              lock=("SCENE B: mid-morning on the Bạch Đằng river between towering karsts, the tide falling fast, mud flats "
                    "appearing along the banks, the great Yuan fleet still sailing upriver."),
              img=("Epic shot at mid-morning on a wide river between limestone karsts, the tide falling fast, mud flats "
                   "appearing, thick dark stake logs rising out of the water in front of a fleet of big war junks, a soldier on "
                   "the mud beside the nearest stake for scale, realistic, vertical 9:16."),
              amb=f"draining water, a grinding crunch of wood on wood, shouting on the decks, {EPIC} rising"),
    "C": dict(name="Ba mặt đánh vào",
              lock=("SCENE C (keep IDENTICAL in every clip of this scene): the great battle on the Bạch Đằng river at late "
                    "morning, hundreds of small Trần boats charging from upstream and both banks, arrows over the water, the "
                    "big Yuan junks stuck among the stakes, smoke drifting across the karsts. The squad leader in a dark tunic "
                    "with a sword stands in the bow of the nearest Trần boat."),
              img=("Epic aerial of a great naval battle on a wide river between limestone karsts, hundreds of small boats "
                   "charging from upstream and both banks, arrows over the water, big wooden junks stuck among thick stake "
                   "logs, smoke drifting, realistic, vertical 9:16."),
              amb=f"thundering war drums, hundreds of oars, battle cries, {EPIC} at full power"),
    "D": dict(name="Giữa bãi cọc, thuyền chỉ huy mắc kẹt",
              lock=("SCENE D (keep IDENTICAL in every clip of this scene): at low tide in the middle of the stake field, the lead "
                    "Yuan junk impaled on thick stake logs, hull cracked, mast leaning, sail torn, mud and shallow water around; "
                    "on its tilted deck the same Yuan officer grips the rail."),
              img=("Epic shot in a field of thick dark stake logs at low tide, a huge wooden war junk impaled on them with a "
                   "cracked hull, leaning mast and torn matting sail, a Yuan officer in bronze-plated lamellar armor and a "
                   "red-tasselled helmet gripping the rail on the tilted deck, realistic, vertical 9:16."),
              amb=f"groaning timber, water rushing out between the stakes, distant battle, {EPIC}"),
    "H": dict(name="Giáp lá cà trên các thuyền lớn",
              lock=("SCENE H (keep IDENTICAL in every clip of this scene): late morning to afternoon among the stuck Yuan "
                    "junks in the stake field, smoke drifting, sun shafts through the smoke; Trần sailors in brown tunics with "
                    "round rattan shields, spears and grappling hooks swarm the hulls and decks; Yuan soldiers in lamellar "
                    "armor defend the decks. Combat is shown through shield pushes, locked spears, weapons knocked away and "
                    "men forced back; no blood, no wounds, nobody killed, nobody falls into the water."),
              img=("Epic shot of a naval boarding battle among big wooden war junks stuck on thick stake logs, smoke and sun "
                   "shafts, Trần sailors with round rattan shields and spears climbing rope ladders and grappling lines up the "
                   "hulls, shield walls pushing on the decks, realistic, vertical 9:16."),
              amb=f"clashing spears and shields, war cries, creaking ropes, crackling burning sails, {EPIC} at full power"),
    "G": dict(name="Boong thuyền chỉ huy, giáp lá cà",
              lock=("SCENE G (keep IDENTICAL in every clip of this scene): the tilted bow deck of the lead Yuan junk impaled on "
                    "the stakes, its hull side about 5 m high with grappling hooks and rope ladders hanging down to the mud; "
                    "torn sail above, smoke drifting; Trần sailors with round rattan shields push a line of Yuan soldiers back "
                    "toward the bow; the squad leader in a dark tunic with a sword leads them; near the bow stands the same Yuan officer: a tall man in his 40s with a thin mustache, lamellar armor with bronze plates and a round helmet with a red tassel, "
                    "holding a curved sword. Anh Tư carries his long bamboo measuring pole with the red cloth bands still on "
                    "his knees. No blood, no wounds, nobody killed, nobody falls into the water."),
              img=("Cinematic shot on the tilted bow deck of a big wooden war junk stuck on stakes, torn sail and smoke above, "
                   "Trần sailors with round rattan shields pushing a line of Yuan soldiers in lamellar armor toward the bow, a "
                   "tall Yuan officer with a thin mustache and red-tasselled helmet holding a curved sword, {FACE}, holding a "
                   "long bamboo measuring pole, realistic, vertical 9:16."),
              amb=f"clashing shields, shouts, creaking tilted timber, {EPIC}"),
    "E": dict(name="Hoàng hôn, sông thành rừng cọc",
              lock=("SCENE E: sunset over the Bạch Đằng river, the sky burning orange behind the karsts, hundreds of stuck Yuan "
                    "junks tilted among the stakes as far as the eye can see, thin smoke rising; Anh Tư stands ankle-deep in "
                    "the shallows at the river's edge, the red cloth bands still tied around his knees."),
              img=("Epic wide shot at sunset over a wide river between limestone karsts, burning orange sky, hundreds of big "
                   "wooden junks stuck and tilted among thick stake logs, thin smoke, {FACE}, standing ankle-deep in the "
                   "shallows with red cloth bands tied around his knees, wringing water out of his tunic, realistic, "
                   "vertical 9:16."),
              amb=f"calm water, gulls, the bamboo flute motif of {EPIC}, soft"),
}

CLIPS = [
    dict(scene="A", who="narr", label="Sông Bạch Đằng · sáng 9/4/1288", ent=["fleet", "river"],
         line=(0.8, 9.2, "Ngày chín tháng tư / năm 1288. / Hạm đội Nguyên / đuổi vào sông Bạch Đằng / lúc triều lên."),
         cam="grand aerial move, see the spectacle below",
         spec="0-4s the camera skims just above the water: a small fishing boat sits blurred in the lower-left foreground while the bow of a 30 m junk slides over the lens, its rail blotting out half the sky; 4-10s the drone shoots straight up to the height of the karst tops, revealing more than a hundred junks in four columns filling the whole river and fading into the mist",
         end="high aerial of the whole fleet filling the river between the karsts"),
    dict(scene="R", who="cai",
         line=(0.4, 9.2, "Mày đứng xuống sông. / Nước đến cổ thì im. / Nước xuống đến đầu gối… / thì hô. / Hô sớm là tao dìm."),
         cam="the squad leader crouching in the reeds on the bank faces the camera and whispers the order, pointing down at the river; Anh Tư is out of frame",
         end="the squad leader in the reeds, finger on his lips"),
    dict(scene="R", who="tu",
         line=(0.4, 9.2, "Cả đạo quân có trống, / có cung, có tên… / còn em làm / cây thước đo nước. / Nước đến ngực rồi… / chưa được hô."),
         cam="medium shot of Anh Tư alone standing CHEST-DEEP in the river facing the camera, whispering, the red cloth bands on his knees visible under the clear water; behind him through the reeds the fleet sails past",
         end="Anh Tư chest-deep in the water, the fleet passing behind the reeds"),
    dict(scene="F", who="quan",
         line=(0.6, 8.8, "Ha! Người Nam đứng / ngâm nước làm gì kia? / Tắm sáng à? / Kệ nó… / đuổi tiếp, đuổi tiếp!"),
         cam="the Yuan officer at the rail looks down toward the far bank, laughs and points, then waves his sword upriver; nobody else in frame speaks",
         end="the officer laughing, sword pointing upriver"),
    dict(scene="R", who="tu", chuyen="fade:0.3",
         line=(0.4, 9.2, "Dạ không tắm ạ… / em đo nước. / Nước xuống tới / thắt lưng rồi đây… / ông chờ thêm tí."),
         cam="same framing as before but now the water is only WAIST-DEEP on Anh Tư; he glances down at the water line, then politely looks toward the passing fleet",
         end="Anh Tư waist-deep, looking toward the fleet"),
    dict(scene="B", who="narr", chuyen="fade:0.5", ent=["fleet", "stake"],
         line=(0.8, 9.2, "Nước rút. / Cọc lim nhô lên / ngay trước mũi thuyền. / Hạm đội / trở tay không kịp."),
         cam="one continuous move from low aerial down to water level, see the spectacle below",
         spec="0-3s the fleet sails on; 3-6s in seconds the water drops more than a metre, mud flats appear on the banks and row after row of thick dark stake logs break the surface across the river, a soldier on the mud standing beside the nearest one for scale; 6-10s slow motion, in MID-RIVER: the lead junk's bow rides UP onto three thick stake logs that pierce its hull planks and lift the bow, it stops dead, the mast whips forward, a 20 m sail snaps and sags, a whole row of soldiers stumbles and grabs the rails, the second junk rams its stern; nobody falls into the water",
         end="the lead junk impaled on the stakes with the second junk jammed into its stern"),
    dict(scene="R", who="tu",
         line=(0.4, 9.2, "Đầu gối rồi! / Đầu gối rồi! / Đánh đi các bác… / em ngâm từ sáng, / da nhăn như quả táo tàu!"),
         cam="same framing: the water is now only KNEE-DEEP, exactly at the red cloth bands; Anh Tư points down at his knees and calls out urgently toward the reeds, then looks at his wrinkled fingers",
         end="Anh Tư knee-deep pointing at the red band on his knee"),
    dict(scene="C", who="narr", chuyen="fadewhite:0.3", ent=["boats", "fleet"],
         line=(0.8, 9.2, "Từ thượng lưu, / Hưng Đạo vương / đánh xuống. / Hai vua Trần / đem quân từ hai bên / ập vào."),
         cam="after a white flash, a diving drone move from the hilltop, see the spectacle below",
         spec="a war drum two metres across is struck on an 80 m hilltop, then the drone dives toward mid-river: hundreds of small boats burst out at once from the upstream bend and from the mangroves on both banks, drawing hundreds of white wakes that converge like three arrows on the stuck junks; infantry pour onto the mud flats; a volley of arrows crosses the river",
         end="top-down aerial of three converging fans of white wakes around the stuck junks"),
    dict(scene="C", who="cai",
         line=(0.4, 9.2, "Bắn vào buồm! / Đừng bắn vào cọc… / cọc nhà mình đấy! / Thằng Tư lên thuyền, / khỏi đo nữa!"),
         cam="the squad leader in the bow of the charging boat turns back and shouts, pointing his sword at the sails, then waves someone aboard; Anh Tư is out of frame"),
    dict(scene="D", who="narr", ent=["fleet", "stake"],
         line=(0.8, 9.2, "Hàng trăm thuyền lớn / mắc cọc, vỡ ván, / gãy buồm. / Càng cố lùi ra… / càng mắc chặt."),
         cam="from the mud up along the hull, then rising aerial, see the spectacle below",
         spec="the camera lies on the mud and looks up: the hull of a 30 m junk rests on three thick stake logs that pierce its planks, a crack climbs the hull; every time the crew back-paddles the ship jerks backward and sinks deeper onto the stakes; the mast leans and the sail tears; the camera rises to reveal dozens of junks stuck at the same tilted angle across the river like a fallen forest",
         end="aerial of dozens of junks tilted at the same angle among the stakes"),
    dict(scene="D", who="quan",
         line=(0.4, 9.2, "Nước đâu hết rồi?! / Thằng ngâm nước / lúc sáng… / nó đo cái gì / mà sông cạn thế này?!"),
         cam="the same Yuan officer, now gripping the tilted rail, stares down at the mud and the stakes in disbelief and shouts; nobody else in frame speaks",
         end="the officer gripping the tilted rail, staring down"),
    dict(scene="H", who="narr", chuyen="fade:0.3", ent=["fleet", "boats"],
         line=(0.8, 9.2, "Tên lửa trút xuống buồm. / Móc sắt quăng sang mạn. / Quân Trần áp sát, / leo lên từng / chiếc thuyền lớn."),
         cam="grand move from a high angle down to the hull of a stuck junk, see the spectacle below",
         spec="a volley of fire arrows arcs over the river and lights the bamboo-mat sails one after another; grappling hooks fly and bite the rails; rope ladders are thrown up; hundreds of Trần sailors climb the 5 m hulls of the stuck junks, tiny against the ships; smoke rolls up the karst cliffs",
         end="Trần sailors climbing the hull of a stuck junk under burning sails"),
    dict(scene="G", who="tu",
         line=(0.4, 9.2, "Thuyền họ cao / gấp ba người… / leo một bậc, tụt nửa bậc. / Ngâm nước cả sáng, / giờ chân còn run."),
         cam="Anh Tư alone in frame climbing a rope ladder up the hull with his bamboo pole slung on his back, slipping half a rung, looking down at the mud and then at the camera; nobody else speaks",
         end="Anh Tư hanging on the rope ladder halfway up the hull"),
    dict(scene="G", who="cai",
         line=(0.4, 9.2, "Giữ hàng! Giữ khiên! / Dồn chúng về mũi thuyền! / Đứa nào buông giáo / thì tha, / không cần đánh nữa!"),
         cam="the squad leader on the tilted deck behind a wall of rattan shields shouts the order and pushes forward; the shield wall shoves the Yuan line back step by step; spears clash and lock above the shields; Anh Tư is out of frame",
         end="the shield wall pressing the Yuan soldiers toward the bow"),
    dict(scene="H", who="narr", ent=["fleet"],
         line=(0.8, 9.2, "Trên từng boong thuyền, / giáo chạm giáo, / khiên chạm khiên. / Quân Nguyên bị dồn, / không còn đường lùi."),
         cam="sweeping move across several decks, see the spectacle below",
         spec="the drone glides low across the decks of several stuck junks in a row: on each deck a Trần shield wall pushes a Yuan line back toward the bow, spears lock and are wrenched away, a Yuan spear is knocked out of a hand and spins down into the mud, Yuan soldiers step back until their backs touch the bow rail; no blood, nobody falls",
         end="Yuan soldiers pressed against the bow rails of several junks"),
    dict(scene="G", who="tu",
         line=(0.4, 9.2, "Ông hỏi em đo cái gì à? / Em đo từ đây tới ông… / vừa đúng một sào. / Giờ ông đứng yên nhé."),
         cam="on the tilted deck Anh Tư faces the Yuan officer; with one flick of his long bamboo measuring pole he hooks the curved sword out of the officer's hand, it spins away and drops into the mud below; then he rests the tip of the pole lightly on the officer's breastplate like a measuring stick and speaks calmly; the officer freezes with his mouth closed and says nothing",
         end="Anh Tư holding the pole tip on the frozen officer's breastplate"),
    dict(scene="H", who="narr", ent=["fleet"],
         line=(0.8, 9.2, "Nhiều toán quân Nguyên / buông giáo xin hàng. / Trận đánh kéo dài / từ sáng / đến chiều tối."),
         cam="slow aerial in golden afternoon light, see the spectacle below",
         spec="across the stuck fleet Yuan soldiers throw their spears and swords into piles on the decks and kneel with empty hands raised; Trần sailors lower their spears and stand guard; the light turns golden as the afternoon passes over the smoking river",
         end="kneeling Yuan soldiers and weapon piles on the decks in golden light"),
    dict(scene="E", who="tu", chuyen="fadeblack:0.6", ent=["fleet", "river"],
         line=(1.8, 9.3, "Sáng nước đến ngực, / trưa đến đầu gối, / chiều thì cả sông / thành rừng cọc. / Em đo đúng từng tấc."),
         cam="drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot standing ankle-deep, wringing water out of his tunic, then looks at the camera, calm, a faint smile",
         spec="0-1.8s the drone rises from behind Anh Tư standing ankle-deep at the river's edge, revealing three kilometres of river filled with hundreds of tilted stuck junks all the way to the sea mouth at sunset; then it settles back on him",
         end="medium shot of Anh Tư ankle-deep wringing his tunic, the stuck fleet behind him"),
]
WHO = {"tu": "ANH TƯ", "cai": "THE SQUAD LEADER", "quan": "THE YUAN OFFICER", "narr": "the NARRATOR (off-screen voice-over)"}
NAME = {"tu": "Anh Tư", "cai": "Cai đội", "quan": "Quan Nguyên", "narr": "Dẫn chuyện"}
VOICE = {"tu": V_TU, "cai": V_CAI, "quan": V_QUAN, "narr": V_NARR}
PREFIX = {k: "" for k in NAME}


def video_prompt(c):
    """Lời tiếng Việt đặt ĐẦU prompt, rồi mới tới bối cảnh, máy quay, âm thanh (Muse đọc rõ hơn)."""
    a, b, text = c["line"]
    sc = SCENES[c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] else ""
    return " ".join(x for x in [
        tieng_viet(WHO[c["who"]], VOICE[c["who"]], loi_muse(text), a, b),
        "One continuous 10-second shot, no cut.", f"Camera: {c['cam']}.",
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ENT[k] for k in c.get("ent", [])), sc["lock"], face, BASE,
        AUDIO.format(amb=sc["amb"]), TECH if c.get("spec") else "",
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


DANG_BAI = """## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Bạn được giao / làm cây thước đo nước / cho cả trận Bạch Đằng
```

Hook dự phòng:
```
POV: Nước đến đầu gối / thì hô đánh
POV: Giặc hỏi: thằng ngâm nước / nó đo cái gì?
```

**Tiêu đề:**
```
Trận Bạch Đằng 1288: nước đến đầu gối thì đánh | Bạch Đằng 1288 tập 8
```

**Mô tả và hashtag:**
```
Cả đạo quân có trống, có cung… còn Anh Tư được giao làm cây thước đo nước 🌊 Đứng ngâm từ sáng: nước đến ngực thì im, xuống thắt lưng thì chờ, tới đầu gối thì hô. Và rồi nước rút thật: cọc lim nhô lên ngay trước mũi thuyền, cả hạm đội Nguyên mắc kẹt, quân Trần trèo lên từng thuyền đánh giáp lá cà. Đây là tập 8 của loạt Bạch Đằng 1288. Theo bạn, ông quan Nguyên lúc sáng còn cười sẽ ra sao? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #tranbachdang #tranhungdao #anhtu
```

**Bình luận ghim:**
```
Tập 9 ngày mai 19h: Anh Tư được giao canh một ông tướng… người từng đòi "lên trời cũng đuổi theo" 👀 Follow để không lỡ tập nào!
```

**Mẫu trả lời 60 phút đầu:**
1. (Về trận đánh) "Sáng 9/4/1288 (8/3 âm lịch), quân Trần nhử hạm đội Ô Mã Nhi vào sông lúc triều lên; triều rút, thuyền giặc mắc cọc. Theo Nguyên sử, trận đánh kéo dài từ giờ Mão đến giờ Dậu."
2. (Về người đo nước) "Anh Tư đứng làm thước đo nước là chi tiết hư cấu cho vui; còn việc quân Trần tính đúng con nước để đánh là có thật."
3. (Về kết quả) "Hơn 400 chiến thuyền bị bắt, nhiều tướng giặc bị bắt sống. Chuyện Ô Mã Nhi ở tập 9."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Trận Bạch Đằng 1288: nước đến đầu gối thì đánh | tập 8 #Shorts
```

**Mô tả:**
```
Cả đạo quân có trống, có cung… còn Anh Tư được giao làm cây thước đo nước 🌊 Nước đến đầu gối thì hô. Và rồi cọc lim nhô lên, cả hạm đội Nguyên mắc kẹt giữa sông Bạch Đằng. Đây là tập 8 của loạt Bạch Đằng 1288.

Video do AI tạo, dựa trên sử liệu; nhân vật Anh Tư và lời thoại là hư cấu. Đăng ký kênh để xem đủ 10 tập.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #tranhungdao #anhtu
```

**Thẻ:**
```
trận bạch đằng 1288, bãi cọc bạch đằng, thủy triều bạch đằng, trần hưng đạo, ô mã nhi, kháng chiến chống nguyên, thủy chiến, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục "Nội dung bị thay đổi" chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có tập 8: trận Bạch Đằng 🌊

Cả đạo quân có trống, có cung… còn tui được giao làm cây thước đo nước. Đứng ngâm từ sáng: nước đến ngực thì im, tới đầu gối thì hô 😂

Ông quan Nguyên đi ngang còn cười: "tắm sáng à?"… đến trưa thì bị tui lấy cây sào đo nước hất văng cả kiếm 😎

Cả nhà đoán ông quan ấy sẽ ra sao? 👇

#BachDang1288 #TranBachDang #TranHungDao #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-tap8"
    md_name = base + "-song-thanh-rung.md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: POV: Bạn được giao / làm cây thước đo nước / cho cả trận Bạch Đằng", "end: Follow để xem / Người từng đòi lên trời →",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    trans = sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    total = n * 10 - trans
    md = ["# Bạch Đằng 1288, tập 8: Cây thước đo nước (trận Bạch Đằng, bản viết lại)", "",
          f"**Loạt:** Bạch Đằng 1288, 10 tập · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, một bản dùng "
          "chung TikTok, YouTube, Facebook · **cảnh hoành tráng ở clip 1, 6, 8, 10, 12; trò cười nước rút theo người Anh Tư xuyên suốt.**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Giọng:** Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc "
          "trầm; cai đội gắt; quan Nguyên (một người, xuất hiện 2 lần) từ cười cợt đến hốt hoảng.", "",
          "## Mạch tập (viết lại từ đầu)", "",
          "- **Trò cười chính, nhìn thấy được trên hình:** Anh Tư bị giao làm **cây thước đo nước sống**: đứng ngâm dưới sông, buộc dải vải đỏ ở hai đầu gối; nước rút đến đầu gối thì hô. Mực nước tụt dần theo người anh qua các clip: **ngang ngực (clip 3) → thắt lưng (clip 5) → đầu gối (clip 7) → mắt cá (clip 18)**.",
          "- **Cú lật của quan Nguyên:** clip 4 ông thấy \"người Nam ngâm nước\", cười \"tắm sáng à? kệ nó\"; clip 11 thuyền mắc cọc, chính ông hỏi \"thằng ngâm nước lúc sáng nó đo cái gì mà sông cạn thế này?!\".",
          "- **Cảnh hoành tráng (mỗi clip một cảnh choáng ngợp):** hạm đội phủ kín sông (clip 1); nước rút, cọc lim nhô lên, thuyền đầu trồi lên cọc, thuyền sau đâm đuôi (clip 6); trống trận và ba mũi vệt nước xiết vào (clip 8); càng lùi càng lún, cả khúc sông như rừng đổ rạp (clip 10). Clip 18 bay lên lộ ra 3 km sông đầy thuyền kẹt.",
          "- **Giáp lá cà (clip 12–17, mới thêm):** tên lửa đốt buồm, móc sắt và thang dây, hàng trăm quân Trần trèo lên thuyền lớn; Anh Tư leo thang \"lên một bậc tụt nửa bậc\"; tường khiên mây dồn quân Nguyên về mũi thuyền; **Anh Tư dùng cây sào đo nước hất văng kiếm của chính ông quan, rồi \"đo\": từ đây tới ông vừa đúng một sào**; quân Nguyên buông giáo xin hàng. Cảnh đánh chỉ cho thấy kết quả (đẩy khiên, giáo khóa nhau, vũ khí văng đi, quỳ xin hàng): **không máu, không vết thương, không ai chết, không ai rơi xuống nước**.",
          "- **Mỗi clip một người nói**, lời lấp gần kín 10 giây, câu tiếng Việt đặt đầu prompt; cảnh R (Anh Tư dưới sông) khóa chung bối cảnh, **chỉ mực nước thay đổi**.",
          "- **Cọc to:** mô tả có số đo, mỗi cây cách nhau 1 m, luôn có người đứng cạnh để so; nên đính kèm ảnh cọc mẫu (prompt P01 trong file Seedance tập 8).",
          "- **An toàn:** không máu, không xác, không ai rơi xuống nước; không cờ, kể cả cờ đuôi nheo; Hưng Đạo vương, hai vua chỉ thấy rất xa. Chuyện bắt Ô Mã Nhi để dành cho tập 9.", "",
          "**Lịch sử (mức A):** sáng 9/4/1288 (8/3 âm lịch Mậu Tý), hạm đội Ô Mã Nhi bị nhử vào sông Bạch Đằng lúc triều lên; triều "
          "rút, thuyền mắc cọc, vỡ, kẹt. Trần Hưng Đạo đánh từ thượng lưu, hai vua Trần đem quân từ hai bên đánh vào, bộ binh mai "
          "phục hai bờ. Theo *Nguyên sử*, trận đánh kéo dài từ giờ Mão đến giờ Dậu (sáng đến chiều tối). **Phần dựng lại:** cách "
          "dàn trận trên màn hình, cây trống trên đồi. **Hư cấu:** Anh Tư, cai đội, quan Nguyên và mọi lời thoại. Không nêu thương vong.", "",
          "## Xem nhanh: toàn bộ hội thoại", "", "| Clip | Cảnh | Người nói (duy nhất) | Câu |", "|---|---|---|---|"]
    md += [f"| {i} | {c['scene']} · {SCENES[c['scene']]['name']} | {NAME[c['who']]} | {spoken(c['line'][2])} |"
           for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)", ""]
    for k, sc in SCENES.items():
        clips = ", ".join(str(i) for i, c in enumerate(CLIPS, 1) if c["scene"] == k)
        md += [f"**Cảnh {k} · {sc['name']}** (clip {clips}): lưu thành `{base}-canh-{k}.png`", "```",
               sc["img"].format(FACE=FACE), "```", ""]
    for i, c in enumerate(CLIPS, 1):
        f = f"{base}-{i}.mp4"
        a, b, text = c["line"]
        md += [f"## Clip {i} · cảnh {c['scene']} · {SCENES[c['scene']]['name']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{base}-canh-{c['scene']}.png`"
               + (" + `anh_tu_ref.png`" if c["who"] == "tu" or "{FACE}" in SCENES[c["scene"]]["img"] else ""), "",
               f"**Chỉ {NAME[c['who']]} nói ({a:.1f}–{b:.1f}s):** \"{spoken(text)}\""
               + (f" · *Muse đọc:* \"{noi(text)}\"" if noi(text) != spoken(text) else ""), "",
               "**Video (Muse)**", "```", video_prompt(c), "```", ""]
        extra = f" | chuyen={c['chuyen']}" if c.get("chuyen") else ""
        plan.append(f"clip: {f} | {c.get('label', '')}{extra}")
        subs.append(f"sub: {i} | {a}-{b} | {PREFIX[c['who']]}{text}")
    plan += [""] + subs
    md += [DANG_BAI, "", "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((md_name, md), (base + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(name, round(total, 1))
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(os.path.join(HERE, md_name)))


if __name__ == "__main__":
    main()
