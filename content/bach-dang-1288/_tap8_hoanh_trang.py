#!/usr/bin/env python3
"""Bạch Đằng 1288, tập 8 BẢN HOÀNH TRÁNG "Trận Bạch Đằng": gần như toàn cảnh lớn, 5 hồi (bày trận, nhử địch, nước rút,
giao tranh, kết), khoảng 3 phút. Giữ nguyên bản tập 8 cũ (_tap8.py) để so sánh.
Chạy: python3 _tap8_hoanh_trang.py → bd1288-tap8-hoanh-trang.md + .plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, BASE, ENT, EPIC, TECH, V_CAI, V_NARR, V_QUAN
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

# Làm lại 30/11 (anh góp ý: cảnh đánh nhau không thật). Video AI dựng giao tranh giả vì múa vũ khí và vũ khí chạm người;
# nên quay như phóng sự, ít người trong cận cảnh, thể hiện trận đánh bằng sức ép và hậu quả.
COMBAT = ("COMBAT REALISM (most important): like documentary footage by a cameraman caught inside the battle, not "
          "choreography. Handheld at chest height, shaking, partly blocked by shields and smoke. Show the fight through "
          "pressure and consequences: men leaning into rattan shields, spear shafts knocking on shields, arrows thudding "
          "into wood, mud sucking at legs, men slipping and pulling each other up. Only 3 to 6 people in close shots; "
          "everyone moves slowly and heavily. NO sword fencing, NO weapon touching a body, NO duels, NO jumping or "
          "spinning, NO posing. No blood, no wounds, nobody killed, nobody falls into deep water.")

ENT = dict(ENT)
ENT["drum"] = ("WAR DRUM: a bronze-studded war drum about 2 m across on a wooden frame on a hilltop 80 m above the river, "
               "beaten by two men with long sticks; the hilltop also holds a line of small figures far away. Appearance only.")
ENT["hill"] = ("HILL: a forested limestone hill about 80 m high on the river bank, its top bare rock, overlooking the whole "
               "bend of the Bạch Đằng and the stake field. Environment only.")

SCENES = {
    "U": dict(name="Dưới nước, đêm trước trận",
              lock=("SCENE U: the night before the battle, moonlight on the high tide of the Bạch Đằng river; under the dark "
                    "water, rows of thick stake logs stand hidden, slanting downstream; above the surface only calm silver "
                    "water and black karsts."),
              img=("Cinematic split-level shot at night: above, calm silver high-tide water under the moon between black "
                   "limestone karsts; below the surface, rows of thick dark stake logs hidden under the water, slanting "
                   "downstream, small fish swimming between them, realistic, vertical 9:16."),
              amb=f"muffled underwater sound, slow heartbeat drum, {EPIC} very low"),
    "N": dict(name="Đỉnh núi nhìn xuống sông lúc rạng sáng",
              lock=("SCENE N: dawn on the bare rock top of a hill above the Bạch Đằng; far away and seen ONLY from behind, "
                    "Hưng Đạo vương, a broad figure in a dark cloak, stands looking down at the river; a few officers behind "
                    "him; the 2 m war drum on its frame nearby; below, the wide river at high tide in golden mist."),
              img=("Epic cinematic shot at dawn from behind a broad figure in a dark cloak standing on a bare rock hilltop, "
                   "a few officers behind him, a huge war drum on a wooden frame nearby, below a wide river at high tide "
                   "between limestone karsts in golden mist, realistic, vertical 9:16."),
              amb=f"wind on the hilltop, distant birds, {EPIC} rising slowly"),
    "R": dict(name="Lau sậy mép sông, chỗ Anh Tư đo nước",
              lock=("SCENE R (keep IDENTICAL in every clip of this scene, only the water level changes): the muddy edge of "
                    "the river behind tall reeds; Anh Tư stands in the water facing the camera, a red cloth band tied around "
                    "each knee as a marker; Trần soldiers lie hidden in the reeds behind him with bows; beyond the reeds, "
                    "the river."),
              img=("Cinematic shot at the muddy edge of a wide river behind tall reeds, {FACE}, standing chest-deep in the "
                   "water facing the camera, red cloth bands visible under the water at his knees, soldiers hidden flat in "
                   "the reeds behind him with bows, realistic, vertical 9:16."),
              amb="lapping water, rustling reeds, distant drums"),
    "A": dict(name="Sông Bạch Đằng lúc triều lên",
              lock=("SCENE A: morning, full high tide on the Bạch Đằng river between towering karsts, golden mist; the "
                    "stake field invisible under the water."),
              img=("Epic aerial in morning golden mist over a wide river between towering limestone karsts at full high "
                   "tide, a few small boats racing upriver, a huge fleet of big wooden war junks with matting sails "
                   "chasing them, realistic, vertical 9:16."),
              amb=f"wind in sails, oars, war drums from the fleet, {EPIC} confident and rising"),
    "F": dict(name="Boong thuyền chỉ huy Nguyên",
              lock=("SCENE F (keep IDENTICAL in every clip of this scene): the bow deck of the lead Yuan war junk, tall "
                    "bamboo-mat sails behind, rows of soldiers in lamellar armor, karst cliffs passing; at the rail the "
                    "Yuan officer: a tall man in his 40s with a thin mustache, lamellar armor with bronze plates and a "
                    "round helmet with a red tassel."),
              img=("Cinematic shot on the bow deck of a big wooden war junk, tall matting sails behind, rows of soldiers in "
                   "lamellar armor, limestone cliffs passing, a tall Yuan officer with a thin mustache, bronze-plated "
                   "lamellar armor and a red-tasselled round helmet at the rail, realistic, vertical 9:16."),
              amb="wind, creaking timber, the fleet's drums"),
    "B": dict(name="Nước rút, cọc nhô lên",
              lock=("SCENE B: late morning on the Bạch Đằng between towering karsts, the tide falling fast, mud flats "
                    "appearing along both banks, the great Yuan fleet in the middle of the river above the stake field."),
              img=("Epic shot at late morning on a wide river between limestone karsts, the tide falling fast, mud flats "
                   "appearing, rows of thick dark stake logs rising out of the water in front of a fleet of big war junks, "
                   "a soldier on the mud beside the nearest stake for scale, realistic, vertical 9:16."),
              amb=f"draining water, grinding crunch of wood on wood, shouting on the decks, {EPIC} rising"),
    "C": dict(name="Ba mặt đánh vào",
              lock=("SCENE C (keep IDENTICAL in every clip of this scene): the great battle at noon, hundreds of small Trần "
                    "boats charging from the upstream bend and from creeks on both banks, the big Yuan junks stuck among "
                    "the stakes, arrows over the water, smoke drifting across the karsts."),
              img=("Epic aerial of a great naval battle on a wide river between limestone karsts at noon, hundreds of small "
                   "boats charging from upstream and from creeks on both banks, big wooden junks stuck among thick stake "
                   "logs, arrows over the water, smoke drifting, realistic, vertical 9:16."),
              amb=f"thundering war drums, hundreds of oars, battle cries, {EPIC} at full power"),
    "K": dict(name="Trên thuyền nhỏ xông trận",
              lock=("SCENE K (keep IDENTICAL in every clip of this scene): inside a small light Trần war boat, about 6 m "
                    "long, charging through the battle at noon, six rowers pulling hard, spray over the bow; around it other "
                    "small boats charge toward the big Yuan junks stuck among the stakes, smoke and arrows in the air; the "
                    "squad leader in a dark tunic stands at the bow with a short sabre; Anh Tư, soaking wet, red cloth bands "
                    "still on his knees, sits at an oar."),
              img=("Cinematic shot inside a small wooden war boat charging through a river battle at noon, six rowers "
                   "pulling hard, spray over the bow, big junks stuck among stakes ahead, smoke and arrows in the air, a "
                   "gruff squad leader with a short sabre at the bow, {FACE}, soaking wet with red cloth bands on his knees, "
                   "at an oar, realistic, vertical 9:16."),
              amb=f"oars, splashing, war drums, shouts, {EPIC} driving"),
    "M": dict(name="Bãi bùn quanh thuyền mắc cọc",
              lock=("SCENE M (keep IDENTICAL in every clip of this scene): low tide around the stuck Yuan junks: wide "
                    "grey-brown mud flats, knee-deep mud and shallow channels, thick stake logs, the big tilted junks "
                    "resting on them, smoke drifting, reeds and mangroves on both banks; Trần soldiers with round rattan "
                    "shields, spears and crossbows wade through the mud."),
              img=("Cinematic shot at low tide on wide grey-brown mud flats around big tilted wooden war junks stuck on "
                   "thick stake logs, smoke drifting, soldiers with round rattan shields and spears wading knee-deep "
                   "toward the ships, reeds and mangroves on both banks, {FACE}, wading in front with a rattan shield, "
                   "realistic, vertical 9:16."),
              amb=f"sucking mud, splashing, heavy breathing, arrows thudding into wood and rattan, {EPIC} low and tense"),
    "W": dict(name="Mai phục trong rừng đước",
              lock=("SCENE W (keep IDENTICAL in every clip of this scene): inside the dense mangroves on the bank of the Bạch "
                    "Đằng at high tide, tangled roots in brown water, green shade; Trần soldiers lie flat among the roots in "
                    "long rows with loaded crossbows and spears, leaves tucked into their tunics; through gaps between the "
                    "trunks the huge hulls of the Yuan fleet slide past only 30 m away."),
              img=("Cinematic shot inside dense mangroves at high tide, tangled roots in brown water, soldiers in brown tunics "
                   "lying flat among the roots with loaded crossbows and spears, leaves tucked into their clothes, through "
                   "gaps between the trunks the huge wooden hulls of a fleet sliding past 30 m away, realistic, vertical 9:16."),
              amb=f"water lapping on roots, insects, the creak of passing hulls, drums of the fleet passing, {EPIC} held very low"),
    "X": dict(name="Boong thuyền giặc hỗn loạn",
              lock=("SCENE X (keep IDENTICAL in every clip of this scene): the crowded deck of a big Yuan junk stuck on the "
                    "stakes as the tide falls, the deck tilting more and more, coils of rope, sacks and crates; Yuan soldiers "
                    "in leather lamellar armor and round helmets shove long bamboo poles against the stake logs below, others cut ropes and throw "
                    "crates overboard; an officer shouts orders; other stuck junks all around."),
              img=("Cinematic shot on the crowded tilting deck of a big wooden war junk stuck on thick stake logs at falling "
                   "tide, soldiers in leather lamellar armor and round helmets shoving long bamboo poles against the stakes below, others throwing "
                   "crates overboard, coils of rope and sacks, other stuck junks all around, realistic, vertical 9:16."),
              amb=f"shouts, creaking and groaning timber, poles scraping on wood, splashes of crates, {EPIC} tense"),
    "G": dict(name="Mạn và boong thuyền giặc",
              lock=("SCENE G (keep IDENTICAL in every clip of this scene): the side and tilted deck of a big stuck Yuan "
                    "junk, hull about 5 m above the mud, grappling hooks and rope ladders hanging down, coils of rope and "
                    "scattered arrows on the deck, torn sail above, smoke; the squad leader in a dark tunic with a short "
                    "sabre and rattan shield at the top of a ladder."),
              img=("Cinematic low-angle shot of the 5 m side of a stuck wooden war junk, grappling hooks and rope ladders "
                   "hanging to the mud, soldiers with rattan shields climbing, a gruff squad leader with a short sabre at "
                   "the top of a ladder, torn sail and smoke above, realistic, vertical 9:16."),
              amb=f"spears knocking on shields, creaking ropes, shouts, {EPIC}"),
    "E": dict(name="Hoàng hôn, sông thành rừng cọc",
              lock=("SCENE E: sunset over the Bạch Đằng, the sky burning orange behind the karsts, hundreds of stuck Yuan "
                    "junks tilted among the stakes as far as the eye can see, thin smoke rising; Anh Tư stands ankle-deep "
                    "in the shallows, the red cloth bands still on his knees."),
              img=("Epic wide shot at sunset over a wide river between limestone karsts, burning orange sky, hundreds of big "
                   "wooden junks stuck and tilted among thick stake logs, thin smoke, {FACE}, standing ankle-deep in the "
                   "shallows with red cloth bands on his knees, realistic, vertical 9:16."),
              amb=f"calm water, gulls, the bamboo flute motif of {EPIC}, soft"),
}


def C(scene, who, a, b, text, cam, **kw):
    return dict(scene=scene, who=who, line=(a, b, text), cam=cam, **kw)


CLIPS = [
    # HỒI 1 · BÀY TRẬN
    C("U", "narr", 0.8, 9.2, "Đêm trước trận, / hàng nghìn cọc gỗ / đã nằm sẵn / dưới nước triều. / Giặc đi trên mặt nước… / không ai nhìn thấy.",
      "underwater then breaking the surface, see the spectacle below", label="Sông Bạch Đằng · đêm 8/4/1288", ent=["stake", "river"],
      spec="0-5s the camera glides UNDER the dark water between rows of thick stake logs, each as thick as a man's thigh, slanting downstream, moonlight rippling on them from above, small fish passing; 5-10s it rises slowly and breaks the surface: only calm silver water and black karsts, nothing visible, the stakes completely hidden",
      end="calm silver water under the moon, nothing visible"),
    C("R", "tu", 0.4, 9.2, "Tướng nhìn bản đồ, / quân nhìn giặc, / còn em / nhìn đầu gối mình. / Nước đến gối / là em hô.",
      "medium shot of Anh Tư standing CHEST-DEEP in the river at dawn facing the camera, whispering, he points down at his submerged knees, shivering a little; the soldiers in the reeds behind him stay still; only Anh Tư speaks",
      chuyen="fade:0.5", end="Anh Tư chest-deep, pointing down"),
    C("N", "narr", 0.8, 9.2, "Rạng sáng / ngày 9 tháng 4, / Hưng Đạo vương / đứng trên núi / nhìn xuống khúc sông / đã bày trận.",
      "slow crane from behind the figure over his shoulder down to the river, see the spectacle below; he is seen ONLY from behind", ent=["hill", "river"],
      spec="0-4s close behind the dark cloak moving in the wind, the figure perfectly still; 4-10s the camera rises past his shoulder and over the cliff edge, revealing the whole river bend 600 m wide at full high tide in golden mist, small boats hidden in every creek along both banks, troops lying in the mangroves",
      end="the whole river bend below the hill in golden mist"),
    # HỒI 2 · NHỬ ĐỊCH
    C("A", "narr", 0.8, 9.2, "Thuyền nhẹ giả thua / nhử giặc vào sông. / Hơn 400 chiến thuyền / đuổi theo, / phủ kín mặt nước.",
      "low racing camera on the water then a grand high aerial, see the spectacle below", chuyen="fade:0.5", ent=["boats", "fleet"],
      spec="0-4s the camera races just above the water beside a few small Trần boats fleeing upriver, oars flashing, spray across the lens, men looking back; 4-10s it lifts high and turns: right behind them the river is covered bank to bank by junks in columns, their sails like hundreds of brown leaves, stretching back kilometres to the sea",
      end="the endless fleet filling the river behind the small boats"),
    C("F", "quan", 0.6, 8.8, "Ha! Người Nam kia / đứng ngâm nước làm gì? / Tắm sáng à? / Kệ nó… / đuổi tiếp, đuổi tiếp!",
      "the Yuan officer at the rail looks down toward the far bank, laughs and points, then waves his sword upriver; nobody else in frame speaks",
      end="the officer laughing, sword pointing upriver"),
    C("W", "narr", 0.8, 9.2, "Hai bên bờ, / quân Trần nằm phục / trong rừng đước, / nhìn hạm đội giặc / đi qua ngay trước mặt.",
      "low among the mangrove roots, see the spectacle below", chuyen="fade:0.3", ent=["fleet"],
      spec="0-4s extreme close among the roots: a soldier's finger rests on a crossbow trigger, a drop of sweat runs down his temple, he does not blink; 4-10s the camera slides slowly along the row of hidden soldiers lying flat in the roots as the shadow of a 30 m hull passes over them through the trunks, then another, and another; nobody moves",
      end="the row of hidden soldiers, a huge hull passing beyond the trunks"),
    # HỒI 3 · NƯỚC RÚT
    C("B", "narr", 0.8, 9.2, "Rồi thủy triều đổi chiều. / Nước rút rất nhanh. / Cọc gỗ / nhô lên khắp mặt sông / như hàm răng.",
      "one continuous move from high aerial down to water level, see the spectacle below", chuyen="fade:0.5", ent=["stake", "fleet"],
      spec="0-4s from high above, the water visibly drops more than a metre in seconds, mud flats spread along both banks; 4-10s row after row of thick dark stake logs breaks the surface across the whole 600 m river, a soldier on the mud beside the nearest one for scale, the stake rows rising in front of the fleet like teeth",
      end="rows of stakes across the whole river in front of the fleet"),
    C("B", "narr", 0.8, 9.2, "Thuyền đầu / trồi lên cọc, / thủng ván. / Thuyền sau / đâm vào đuôi, / cả đoàn kẹt cứng.",
      "slow motion at water level in mid-river, see the spectacle below", ent=["stake", "fleet"],
      spec="the lead junk's bow rides UP onto three thick stake logs that pierce its planks and lift it, it stops dead, its mast whips forward, a 20 m sail tears; the second junk rams its stern, then the third into the second, a chain of collisions rolling back down the column; soldiers stumble and grab the rails; nobody falls into the water",
      end="the lead junk impaled, a chain of jammed junks behind it"),
    C("X", "narr", 0.8, 9.2, "Lính Nguyên / lấy sào đẩy cọc, / chặt dây, vứt hàng / xuống sông… / thuyền vẫn / không nhúc nhích.",
      "handheld on the tilting deck, see the spectacle below", combat=True,
      spec="six Yuan soldiers brace their feet and shove a long bamboo pole against a stake log below; the pole bends and snaps; others cut ropes and heave crates over the side, which splash into the shallow water; the deck tilts a little more and men grab the rail; the ship does not move at all; around it other stuck junks are doing the same",
      end="the tilted deck, a snapped pole, the ship still stuck"),
    C("R", "cai", 0.4, 9.2, "Thằng Tư! / Đừng ngâm nước nữa! / Lên thuyền đánh! / Mày định đứng đấy / đo đến tối à?",
      "a small Trần war boat swings in beside the reeds; the squad leader at its bow leans out, shouts at Anh Tư out of frame and holds out his hand to haul him in; Anh Tư is out of frame",
      end="the squad leader holding out his hand from the boat"),
    C("K", "tu", 0.4, 9.2, "Ngâm từ sáng, / chân tê như khúc gỗ… / lên thuyền / mà các bác cứ tưởng / em cũng là cái cọc.",
      "medium shot: Anh Tư is hauled over the side and flops into the boat like a wet log, legs stiff, then sits up at an oar, dripping, and speaks to the camera with a mild smile while the rowers pull hard; only Anh Tư speaks",
      chuyen="fade:0.3", end="Anh Tư rowing, dripping wet"),
    C("N", "narr", 0.8, 9.2, "Trống trận trên núi / nổi lên. / Từ thượng lưu / và hai bên bờ, / quân Trần / đồng loạt đánh ra.",
      "from the drum on the hill, a diving drone move, see the spectacle below; Hưng Đạo vương stays far away and seen only from behind", chuyen="fadewhite:0.3", ent=["drum", "boats"],
      spec="0-3s the 2 m war drum is struck, its skin shudders and dust jumps off it; 3-10s the drone dives off the hilltop toward the river: hundreds of small boats burst out at once from the upstream bend and from creeks on both banks, drawing hundreds of white wakes that converge like three arrows on the stuck fleet while volleys of arrows arc from both banks",
      end="top-down view of three fans of white wakes closing on the fleet"),
    # HỒI 4 · GIAO TRANH
    C("M", "narr", 0.8, 9.2, "Nước cạn đến đâu, / quân Trần lội bùn / áp sát đến đó, / quăng móc sắt, / leo lên mạn thuyền.",
      "telephoto from the reeds, then handheld at the foot of a hull, see the spectacle below", combat=True, chuyen="fade:0.3",
      spec="0-5s a long telephoto shot from the reeds through smoke and haze: far away, small figures wade through the mud toward the tilted junks in loose groups, one stops to pull a comrade out of the mud; ropes with iron hooks are swung and thrown, most fall short and splash into the mud, one finally catches the rail; 5-10s handheld close behind three soldiers crouched under their shields at the foot of the 5 m hull, panting; a spear shaft from above knocks twice on a shield; one man starts to climb the rope slowly, his bare feet slipping on the wet planks",
      end="a soldier slowly climbing a rope up the hull"),
    C("M", "tu", 0.4, 9.2, "Sáng em đo nước… / giờ em lội bùn. / Tên cắm vào khiên / phập phập… / cái khiên này / đáng tiền nhất đời em.",
      "handheld at chest height beside Anh Tư as he wades knee-deep in the mud behind his round rattan shield, the camera jolting with every step; an arrow thuds into the shield and the jolt pushes his arm back, then a second one; he stops, breathes, glances at the two arrows sticking out, keeps wading and speaks to the camera, out of breath; smoke drifts across; only Anh Tư speaks", combat=True,
      end="Anh Tư behind a shield with two arrows in it"),
    C("G", "tu", 0.4, 9.2, "Lên được boong rồi… / boong nghiêng quá. / Em trượt, / lính Nguyên cũng trượt, / hai đứa cùng ôm / một cái cột buồm.",
      "the deck is tilted about 20 degrees and wet; Anh Tư climbs over the rail and his feet slide; a few steps away a tired Yuan soldier in lamellar armor also slides; both drift down slowly on their backsides into the same leaning mast and grab it from opposite sides, out of breath, too tired to fight, staring at each other; behind them Trần soldiers climb over the rail with shields; the Yuan soldier looks at them, then slowly lays his spear on the deck; slow, heavy, awkward, no fighting moves, nobody hurt; only Anh Tư speaks", combat=True,
      end="Anh Tư and the Yuan soldier both hugging the mast, the spear on the deck"),
    C("C", "narr", 0.8, 9.2, "Càng cố lùi ra, / thuyền càng lún sâu. / Cột buồm gãy, / lính Nguyên bỏ thuyền / chạy vào bờ… / gặp quân mai phục.",
      "from the mud up along a hull, then rising aerial, see the spectacle below", combat=True,
      spec="the camera lies on the mud looking up: a 30 m hull rests on three stake logs; the crew back-paddles and the ship sinks deeper; a tall mast snaps and falls slowly across the next junk; the camera rises to reveal dozens of junks tilted like a fallen forest, exhausted Yuan soldiers wading slowly toward the reeds, some helping each other through the mud, where rows of Trần soldiers rise from the mangroves with spears lowered; the Yuan soldiers stop, drop their weapons and kneel in the mud with empty hands; nobody is crushed, no blood",
      end="aerial of dozens of tilted junks, kneeling men at the reeds"),
    # HỒI 5 · KẾT
    C("E", "narr", 0.8, 9.2, "Theo Nguyên sử, / trận đánh / từ sáng đến chiều tối. / Ô Mã Nhi bị bắt sống, / hơn 400 chiến thuyền / bị bắt.",
      "slow grand aerial at sunset, see the spectacle below", chuyen="fade:0.6", ent=["fleet", "river"],
      spec="a slow high aerial along three kilometres of river glowing orange: hundreds of stuck tilted junks among the stakes all the way to the sea mouth, thin smoke rising, small Trần boats moving calmly between them, long lines of prisoners sitting on the banks",
      end="the river full of stuck junks at sunset"),
    C("E", "tu", 1.4, 9.3, "Sáng nước đến ngực, / trưa đến đầu gối, / chiều cả sông / thành rừng cọc. / Sử ghi trận này… / có cả em đo nước.",
      "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot standing ankle-deep, wringing water out of his tunic, then looks at the camera, calm, a faint smile", chuyen="fadeblack:0.6",
      spec="0-1.4s the drone rises from behind Anh Tư standing ankle-deep, revealing the stuck fleet at sunset, then settles back on him",
      end="Anh Tư ankle-deep at sunset, the stuck fleet behind him"),
]

WHO = {"tu": "ANH TƯ", "cai": "THE SQUAD LEADER", "quan": "THE YUAN OFFICER", "narr": "the NARRATOR (off-screen voice-over)"}
NAME = {"tu": "Anh Tư", "cai": "Cai đội", "quan": "Quan Nguyên", "narr": "Dẫn chuyện"}
VOICE = {"tu": V_TU, "cai": V_CAI, "quan": V_QUAN, "narr": V_NARR}
HOI = {1: "Hồi 1 · Bày trận", 4: "Hồi 2 · Nhử địch", 7: "Hồi 3 · Nước rút", 13: "Hồi 4 · Giao tranh", 17: "Hồi 5 · Kết"}


# Bản 01/12: kiểu trailer điện ảnh của game chiến thuật (như trailer Như Nguyệt bản 4), người đóng thật.
GAME = ("Visual style, locked for every clip: the cinematic reveal-trailer look of a big-budget historical strategy game, "
        "but photorealistic live-action with real actors, ships, mud and fire: deep shadows, low sun or firelight raking "
        "through thick smoke, god rays, floating dust and embers, silhouettes against smoke, shallow depth of field, rich "
        "film grain, warm-orange and teal grade, IMAX anamorphic look.")
SLOW = ("SLOW MOTION: the whole clip is shot at a high frame rate and played about four times slower: spray, splinters, "
        "smoke, embers and dust hang in the air, sails and cloth move heavily; the narration stays at normal speed over the "
        "slow images.")
NO_SLOW = {13}  # lội bùn, ném móc: giữ tốc độ thật như phóng sự


def video_prompt(c):
    a, b, text = c["line"]
    slow = c["who"] == "narr" and CLIPS.index(c) + 1 not in NO_SLOW
    sc = SCENES[c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] or c["scene"] in ("R", "E", "K") else ""
    return " ".join(x for x in [
        tieng_viet(WHO[c["who"]], VOICE[c["who"]], loi_muse(text), a, b),
        "One continuous 10-second shot, no cut.", SLOW if slow else "", f"Camera: {c['cam']}.",
        (COMBAT if c.get("combat") else ""),
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ENT[k] for k in c.get("ent", [])), sc["lock"], face, BASE, GAME,
        AUDIO.format(amb=sc["amb"]),
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


DANG_BAI = """## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
Trận Bạch Đằng 1288 / như bạn chưa từng thấy
```

Hook dự phòng:
```
POV: Hàng nghìn cọc gỗ / nằm sẵn dưới nước triều
400 chiến thuyền / đi thẳng vào bãi cọc
```

**Tiêu đề:**
```
Trận Bạch Đằng 1288: 400 chiến thuyền mắc cọc | Bạch Đằng 1288 tập 8
```

**Mô tả và hashtag:**
```
Đêm trước trận, hàng nghìn cọc gỗ nằm sẵn dưới nước triều. Sáng 9/4/1288, thuyền nhẹ quân Trần giả thua, nhử hạm đội Ô Mã Nhi vào sông lúc triều lên. Rồi thủy triều đổi chiều: cọc nhô lên khắp mặt sông, cả hạm đội kẹt cứng, quân Trần đánh ra từ ba phía 🌊 Theo Nguyên sử, trận đánh từ sáng đến chiều tối; Ô Mã Nhi bị bắt sống, hơn 400 chiến thuyền bị bắt. Theo bạn, điều gì quyết định trận này: cọc, con nước hay con người? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #tranbachdang #tranhungdao #anhtu
```

**Bình luận ghim:**
```
Tập 9 ngày mai 19h: Anh Tư được giao canh tướng Ô Mã Nhi bị bắt sống 👀 Follow để không lỡ tập nào!
```

**Mẫu trả lời 60 phút đầu:**
1. (Về trận đánh) "Sáng 9/4/1288 (8/3 âm lịch), quân Trần nhử hạm đội Ô Mã Nhi vào sông lúc triều lên; triều rút, thuyền giặc mắc cọc. Theo Nguyên sử, trận đánh từ giờ Mão đến giờ Dậu."
2. (Về số thuyền) "Toàn thư chép quân Trần bắt được hơn 400 chiến thuyền và bắt sống Ô Mã Nhi."
3. (Về cách đánh) "Cảnh cọc dưới nước, trống trên núi, cách dàn quân trên màn hình là dựng lại cho dễ hình dung; việc nhử giặc lúc triều lên và thuyền mắc cọc lúc triều rút là sử chép."
4. (Về Anh Tư) "Anh Tư đứng làm thước đo nước là hư cấu cho vui."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Trận Bạch Đằng 1288: 400 chiến thuyền mắc cọc | tập 8 #Shorts
```

**Mô tả:**
```
Đêm trước trận, hàng nghìn cọc gỗ nằm sẵn dưới nước triều. Sáng 9/4/1288, hạm đội Ô Mã Nhi bị nhử vào sông Bạch Đằng lúc triều lên; triều rút, cả hạm đội mắc cọc. Theo Nguyên sử, trận đánh từ sáng đến chiều tối; Ô Mã Nhi bị bắt sống, hơn 400 chiến thuyền bị bắt (Toàn thư).

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu. Cảnh dàn trận là dựng lại.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #tranhungdao #anhtu
```

**Thẻ:**
```
trận bạch đằng 1288, bãi cọc bạch đằng, thủy triều bạch đằng, trần hưng đạo, ô mã nhi, kháng chiến chống nguyên, thủy chiến, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay: trận Bạch Đằng 1288 🌊

Đêm trước trận, hàng nghìn cọc gỗ nằm sẵn dưới nước triều. Sáng ra, 400 chiến thuyền Nguyên đuổi theo mấy chiếc thuyền nhỏ… đi thẳng vào bãi cọc.

Còn tui? Đứng dưới sông làm cây thước đo nước: nước đến gối là hô 😎

Theo cả nhà, điều gì quyết định trận này: cọc, con nước hay con người? 👇

#BachDang1288 #TranBachDang #TranHungDao #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-tap8-hoanh-trang"
    md_name = base + ".md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: Trận Bạch Đằng 1288 / như bạn chưa từng thấy", "end: Follow để xem / Canh tướng Ô Mã Nhi →",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    total = n * 10 - sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    big = [i for i, c in enumerate(CLIPS, 1) if c.get("spec") and c["who"] == "narr"]
    md = ["# Bạch Đằng 1288, tập 8 bản hoành tráng: Trận Bạch Đằng", "",
          f"**{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây** (tập 8 được phép đến 3 phút) · **{len(big)}/{n} clip là "
          f"cảnh lớn** (clip {', '.join(map(str, big))}) · một bản dùng chung TikTok, YouTube, Facebook.", "",
          "**Làm lại 30/11 theo ý anh:** thêm cảnh **cai đội gọi \"Thằng Tư! Đừng ngâm nước nữa! Lên thuyền đánh!\"** (clip 10) và rải đoạn hài khoảng mỗi 20–30 giây để giữ chân người xem: Anh Tư nhìn đầu gối (clip 2), quan Nguyên \"tắm sáng à?\" (clip 5), bị kéo lên thuyền như khúc gỗ \"các bác cứ tưởng em cũng là cái cọc\" (clip 11), khiên cắm tên (clip 14), trượt trên boong nghiêng cùng ôm một cột buồm với lính Nguyên (clip 15). Tập 8 bản cũ (`bd1288-tap8-song-thanh-rung.md`) vẫn giữ để anh chọn.", "",
          "**Sửa 01/12 theo ý anh:** bỏ clip 6 (Anh Tư ngâm nước đến thắt lưng) và clip 9 (Anh Tư ngâm nước đến đầu gối), thay bằng **hai cảnh chiến trường**: clip 6 quân Trần nằm phục trong rừng đước nhìn hạm đội đi qua ngay trước mặt; clip 9 trên boong thuyền giặc hỗn loạn, lấy sào đẩy cọc, chặt dây, vứt hàng mà thuyền không nhúc nhích.", "",
          "**Sửa 30/11 (cảnh đánh nhau không thật):** các clip giao tranh (13–16) viết lại theo kiểu phóng sự chiến trường: máy cầm tay rung, bị khói, khiên che bớt; cận cảnh chỉ 3–6 người; trận đánh thể hiện bằng sức ép và hậu quả (khiên đẩy khiên, cán giáo gõ vào khiên, tên cắm vào gỗ, trượt bùn, kéo nhau dậy); cấm múa kiếm, cấm vũ khí chạm người, cấm đấu tay đôi, cấm quay chậm tạo dáng. Đoạn quy tắc này đặt ngay sau lời thoại trong prompt.", "",
          "**Bản 01/12 (kiểu trailer điện ảnh game chiến thuật, như trailer Như Nguyệt bản 4):** khối kiểu hình khóa chung cho cả 18 clip: nắng thấp hoặc ánh lửa xuyên khói dày, tia sáng, bụi và tàn lửa lơ lửng, bóng người nổi trên nền khói và trời, bóng đen sâu, màu cam pha xanh. **Quay chậm khoảng 4 lần ở các clip người dẫn kể** (1, 3, 4, 6, 7, 8, 9, 12, 16, 17; lời dẫn vẫn tốc độ thường); clip có người nói trên hình (Anh Tư, cai đội, quan Nguyên) và clip 13 (lội bùn, ném móc, kiểu phóng sự) giữ tốc độ thường. Không cờ, Hưng Đạo vương chỉ từ phía sau như cũ.", "",
          "## Năm hồi", "",
          "- **Hồi 1 · Bày trận (clip 1–3):** cọc nằm dưới nước triều; Anh Tư ngâm nước đến ngực; Hưng Đạo vương (từ phía sau) trên núi nhìn xuống.",
          "- **Hồi 2 · Nhử địch (clip 4–6):** thuyền nhẹ giả thua, 400 chiến thuyền phủ kín sông; quan Nguyên cười \"tắm sáng à?\"; quân Trần nằm phục trong rừng đước hai bên bờ.",
          "- **Hồi 3 · Nước rút (clip 7–12):** cọc nhô lên như hàm răng; thuyền đầu trồi lên cọc, cả đoàn đâm nhau; boong thuyền giặc hỗn loạn, đẩy cọc không ra; cai đội gọi lên thuyền; trống trận, ba mũi đánh ra.",
          "- **Hồi 4 · Giao tranh (clip 13–16):** lội bùn, quăng móc, leo mạn (thực tế, không máu); khiên cắm tên; trượt trên boong nghiêng; cột buồm gãy, lính Nguyên chạy vào bờ gặp mai phục.",
          "- **Hồi 5 · Kết (clip 17–18):** 3 km sông thành rừng cọc lúc hoàng hôn; Ô Mã Nhi bị bắt sống; \"sử ghi trận này… có cả em đo nước\".",
          "- **An toàn:** không máu, không xác, không ai rơi xuống nước sâu, không ai bị đè; không cờ; Hưng Đạo vương chỉ từ phía sau, rất xa; lính Nguyên không bị bêu riếu (cảnh cột buồm: cả hai cùng trượt).", "",
          "**Lịch sử (A):** sáng 9/4/1288 (8/3 âm lịch Mậu Tý), thuyền nhẹ quân Trần khiêu chiến rồi giả thua, nhử hạm đội Ô Mã "
          "Nhi vào sông lúc triều lên; triều rút, thuyền mắc cọc. Quân Trần đánh từ thượng lưu và hai bên, bộ binh mai phục hai "
          "bờ. Theo *Nguyên sử*, trận đánh từ giờ Mão đến giờ Dậu. *Toàn thư*: bắt sống Ô Mã Nhi, bắt hơn 400 chiến thuyền. "
          "**Dựng lại:** cọc dưới nước nhìn từ dưới lên, trống trên núi, cột buồm gãy, cách dàn quân trên màn hình. "
          "**Hư cấu:** Anh Tư, cai đội, quan Nguyên và mọi lời thoại.", "",
          "## Xem nhanh", "", "| Clip | Hồi | Cảnh | Người nói | Câu |", "|---|---|---|---|---|"]
    hoi = ""
    for i, c in enumerate(CLIPS, 1):
        hoi = HOI.get(i, hoi)
        md.append(f"| {i} | {hoi} | {c['scene']} · {SCENES[c['scene']]['name']} | {NAME[c['who']]} | {spoken(c['line'][2])} |")
    md += ["", "## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png` nếu có Anh Tư)", ""]
    for k, sc in SCENES.items():
        idx = ", ".join(str(i) for i, c in enumerate(CLIPS, 1) if c["scene"] == k)
        md += [f"**Cảnh {k} · {sc['name']}** (clip {idx}): lưu thành `{base}-canh-{k}.png`", "```",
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
        subs.append(f"sub: {i} | {a}-{b} | {text}")
    plan += [""] + subs
    md += [DANG_BAI, "", "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((md_name, md), (base + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(name, round(total, 1))
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(os.path.join(HERE, md_name)))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), md_name, base], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
