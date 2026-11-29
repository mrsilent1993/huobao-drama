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

# Cảnh giao tranh phải thật như phim chiến tranh nghiêm túc (anh góp ý 29/11: đánh nhau không thực tế).
COMBAT = ("Realistic, grounded historical combat like a serious war film: handheld camera at shoulder height, people move "
          "heavily in mud and on a tilted deck, they slip and tire; every action has weight; shields take hits with a dull "
          "thud; spears are thrust, blocked and pushed aside; few moves, short and clumsy, not choreographed; no acrobatics, no "
          "flips, no jumping kicks, no superhuman strength, no magic, no glowing effects, no slow-motion posing. Results are "
          "shown, not violence: no blood, no wounds, nobody killed, nobody falls into deep water.")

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
    "M": dict(name="Bãi bùn lúc nước ròng quanh thuyền mắc cọc",
              lock=("SCENE M (keep IDENTICAL in every clip of this scene): low tide around the stuck Yuan junks: wide grey-brown "
                    "mud flats, knee-deep mud and shallow channels, thick stake logs sticking out, the big tilted junks resting "
                    "on them, smoke drifting, reeds and mangroves on both banks. Trần soldiers in brown tunics with round rattan "
                    "shields, spears, short sabres and crossbows wade through the mud; on the banks more Trần soldiers wait in "
                    "the reeds. Everyone moves heavily: mud to the knees, splashing, slipping, breathing hard."),
              img=("Cinematic shot at low tide on wide grey-brown mud flats around big tilted wooden war junks stuck on thick "
                   "stake logs, smoke drifting, Trần soldiers with round rattan shields and spears wading knee-deep through the "
                   "mud toward the ships, reeds and mangroves on both banks, {FACE}, wading in front with a rattan shield and a "
                   "long bamboo measuring pole, realistic, vertical 9:16."),
              amb=f"sucking mud, splashing, heavy breathing, arrows thudding into wood and rattan, distant shouts, {EPIC} low and tense"),
    "H": dict(name="Leo mạn thuyền dưới mũi giáo",
              lock=("SCENE H (keep IDENTICAL in every clip of this scene): the side of a big stuck Yuan junk, its hull rising about "
                    "5 m above the mud, grappling hooks and rope ladders hanging down; Yuan soldiers in lamellar armor lean over "
                    "the rail above and thrust long spears down; Trần soldiers below hold rattan shields over their heads and "
                    "climb; smoke and sun shafts."),
              img=("Cinematic low-angle shot of the 5 m tall side of a stuck wooden war junk, grappling hooks and rope ladders "
                   "hanging down to the mud, Yuan soldiers in lamellar armor thrusting long spears down from the rail, Trần "
                   "soldiers below holding round rattan shields over their heads and climbing, smoke and sun shafts, realistic, "
                   "vertical 9:16."),
              amb=f"spears knocking on shields, creaking ropes, shouts from above, {EPIC}"),
    "G": dict(name="Trên boong thuyền chỉ huy",
              lock=("SCENE G (keep IDENTICAL in every clip of this scene): the tilted deck of the lead Yuan junk impaled on the "
                    "stakes, coils of rope, scattered arrows, torn sail above, smoke; the first Trần soldiers have just climbed "
                    "over the rail and hold the top of the ladders; the squad leader in a dark tunic with a short sabre and a "
                    "rattan shield leads them; a few Yuan soldiers in lamellar armor face them with spears."),
              img=("Cinematic shot on the tilted deck of a big wooden war junk stuck on stakes, coils of rope and scattered "
                   "arrows, torn sail and smoke above, Trần soldiers with rattan shields and short sabres holding the top of the "
                   "ladders, a few Yuan soldiers in lamellar armor facing them with spears, realistic, vertical 9:16."),
              amb=f"tense breathing, creaking timber, wood knocking on wood, {EPIC}"),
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
    dict(scene="M", who="narr", chuyen="fade:0.3", ent=["fleet", "stake"],
         line=(0.8, 9.2, "Nước cạn đến đâu, / quân Trần lội bùn / áp sát đến đó. / Trên bờ, cung nỏ / bắn yểm trợ."),
         cam="wide then low handheld, see the spectacle below",
         spec="from the reeds on both banks hundreds of Trần soldiers step down onto the mud flats and wade toward the stuck junks, mud to the knees, holding rattan shields; behind them crossbowmen kneel at the edge of the reeds and shoot volleys over their heads at the decks; arrows from the junks thud into the mud and into the shields; men slip, get up and keep going",
         end="lines of soldiers wading through the mud toward the tilted junks"),
    dict(scene="M", who="tu",
         line=(0.4, 9.2, "Sáng em đo nước… / giờ em lội bùn. / Tên cắm vào khiên / phập phập… / cái khiên này / đáng tiền nhất đời em."),
         cam="handheld close-up of Anh Tư wading knee-deep in the mud behind his round rattan shield; two arrows thud into the shield and stick there; he glances at them, keeps wading and speaks to the camera, out of breath; nobody else speaks",
         end="Anh Tư in the mud behind a shield with two arrows stuck in it"),
    dict(scene="H", who="narr",
         line=(0.8, 9.2, "Móc sắt quăng lên mạn. / Lính Nguyên đứng trên cao / đâm giáo xuống. / Quân Trần giơ khiên / che đầu mà leo."),
         cam="low angle from the mud up the hull, see the spectacle below",
         spec="grappling hooks fly up and catch the rail; rope ladders are pulled tight; Yuan soldiers lean over and thrust long spears down, the spear points knock against the rattan shields held flat over the climbers' heads; one Trần soldier loses his grip, slides down the rope into the soft mud, gets up and climbs again; the first climbers reach the rail",
         end="the first Trần soldiers reaching the rail of the junk"),
    dict(scene="G", who="cai",
         line=(0.4, 9.2, "Giữ chắc đầu thang! / Đừng đuổi xuống bùn! / Bắt sống, trói lại, / đừng để đứa nào / chạy lên bờ!"),
         cam="the squad leader, just over the rail, blocks a Yuan spear thrust with his rattan shield, pushes the shaft aside with his sabre and shoves the soldier back against the mast, then turns and gives the order to the men coming up the ladders; short, heavy, realistic moves; Anh Tư is out of frame",
         end="the squad leader holding the top of the ladders, Yuan soldiers backing away"),
    dict(scene="M", who="narr", ent=["fleet"],
         line=(0.8, 9.2, "Lính Nguyên bỏ thuyền / lội bùn chạy vào bờ… / nhưng hai bờ / đã có quân mai phục. / Đánh đến tận chiều."),
         cam="wide aerial then low along the bank, see the spectacle below",
         spec="Yuan soldiers drop their spears and jump from the tilted junks into the mud, sink to their thighs and struggle toward the banks; when they reach the reeds, rows of Trần soldiers rise from the mangroves with spears lowered and crossbows aimed; the Yuan soldiers stop, raise empty hands and kneel in the mud; the light turns golden as the afternoon passes; no blood, nobody killed",
         end="Yuan soldiers kneeling in the mud before the Trần line at the edge of the reeds"),
    dict(scene="M", who="tu",
         line=(0.4, 9.2, "Ông hỏi em đo cái gì à? / Em đo bùn. / Chỗ ông đứng / ngập đến đùi. / Nắm sào đi, em kéo lên."),
         cam="the Yuan officer, without his helmet, is stuck thigh-deep in the mud below his junk and cannot move; Anh Tư stands on firmer mud a few steps away and calmly holds out his long bamboo measuring pole to him; the officer grabs it, mouth closed; two Trần soldiers behind Anh Tư wait with a rope to tie his hands",
         end="the officer holding the end of the pole, Anh Tư pulling him out of the mud"),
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
        (COMBAT if c["scene"] in ("M", "H", "G") else ""),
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

Ông quan Nguyên đi ngang còn cười: "tắm sáng à?"… đến chiều thì sa lầy ngập đùi, phải nắm cây sào đo nước của tui mới lên được 😎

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
          "- **Giao tranh thực tế (clip 12–17, làm lại 29/11):** nước cạn đến đâu quân Trần **lội bùn** áp sát đến đó, cung nỏ trên bờ bắn yểm trợ; Anh Tư lội bùn sau tấm khiên mây, tên cắm vào khiên; móc sắt và thang dây, **lính Nguyên đứng trên cao đâm giáo xuống, quân Trần giơ khiên che đầu mà leo**; cai đội giữ đầu thang: \"bắt sống, đừng để chạy lên bờ\"; lính Nguyên nhảy xuống bùn chạy vào bờ thì **gặp quân mai phục hai bờ** (đúng sử chép); ông quan sa lầy ngập đùi, Anh Tư chìa cây sào đo nước: \"em đo bùn, chỗ ông đứng ngập đến đùi\". Mọi động tác ngắn, nặng, vụng như thật, không nhào lộn, không bạo lực, không máu, không ai chết.",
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
