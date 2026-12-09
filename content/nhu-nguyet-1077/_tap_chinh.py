#!/usr/bin/env python3
"""10 tập chính "Như Nguyệt 1077" theo phong cách trailer bản 8 (`_trailer.py`). Lịch 10 ngày (03/12): mỗi tập 6–8 clip
(50–80 giây), đăng 19h; danh sách clip ở NOI_DUNG cuối file (lấy từ bản đầy đủ hoặc viết mới), bản đầy đủ cũ giữ trong
EPS[...]["clips_day_du"] (c5 Thủy chiến Đông Kênh, c6 Chi Lăng viết mới; c7–c10 là c5–c8 cũ):
- xen cảnh triều Tống tranh cãi (phe chủ chiến áo đỏ sẫm bên TRÁI, phe chủ hòa áo lục bên PHẢI, lão thần áo xám cuối bàn,
  ngai vua trống sau rèm) với phía nhà Lý; nhân vật triều Tống đều không tên, hư cấu, dựng nghiêm túc, không bêu riếu;
- hình kiểu trailer điện ảnh: ban ngày nắng vàng bụi, ống kính tele; ban đêm ánh đuốc; cảnh lớn của dẫn chuyện quay chậm,
  clip có lời thoại giữ tốc độ thường;
- Anh Tư vẫn là người lính dẫn chuyện phía Lý, đi một mình (03/12 bỏ Mít), tự trêu mình, nói thẳng với người xem; mỗi câu có một cú chốt.
Tập nhỏ n1–n10 dựng bằng `_nguon.py`; nội dung đăng bài, nguồn sử của tập chính lấy lại từ `_nguon.py` rồi sửa ở đây.
Chạy: python3 _tap_chinh.py          → dựng cả 10 tập chính
      python3 _tap_chinh.py c3 c5    → chỉ dựng tập 3 và 5
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

import _nguon as NG  # noqa: E402
import _trailer as TR  # noqa: E402
from _nt_engine import dang_bai  # noqa: E402
from _tap3 import FACE, V_TU, SO_RULE  # noqa: E402
from _tap8 import V_CAI  # noqa: E402
from series import loi_muse, tieng_viet  # noqa: E402
import may_quay as MQ  # noqa: E402  07/12: ngữ pháp máy quay cho Muse
MAY_QUAY = {"c7", "c8", "c9", "c10"}  # bật từ tập 7; c1–c6 đã giao, giữ nguyên

# ───────────────────────── Người nói ─────────────────────────
# khóa: (tên trong prompt, giọng, tiền tố phụ đề, tên trong bảng, bên Tống?)
SP = {
    "chien": ("THE WAR-PARTY MINISTER (unnamed, fictional)", TR.CLIPS[0]["voice"], "Quan chủ chiến: / ", "Quan chủ chiến", True),
    "hoa": ("THE PEACE-PARTY MINISTER (unnamed, fictional)", TR.CLIPS[1]["voice"], "Quan chủ hòa: / ", "Quan chủ hòa", True),
    "tre": ("THE YOUNG WAR-PARTY OFFICIAL (unnamed, fictional)", TR.CLIPS[2]["voice"], "Quan trẻ chủ chiến: / ",
            "Quan trẻ chủ chiến", True),
    "lao": ("THE OLD MINISTER (unnamed, fictional)", TR.CLIPS[3]["voice"], "Lão thần: / ", "Lão thần", True),
    "msg": ("THE SONG MESSENGER (unnamed)", TR.V_MSG, "Lính báo tin: / ", "Lính báo tin", True),
    "tau": ("THE OFFICIAL READING THE REPORT (unnamed, fictional)",
            "a trembling, tired male voice of a Song court official in his 50s reading a report, speaking Vietnamese with "
            "a slight foreign accent, every word clear", "Quan đọc tấu: / ", "Quan đọc tấu", True),
    "qt": ("THE SONG STAFF OFFICER (an unnamed fictional officer)", TR.V_GEN, "Quan quân Tống: / ", "Quan quân Tống", True),
    "lt": ("THE OLD SONG SOLDIER (unnamed)",
           "a low, tired, gentle male voice of an old foot soldier in his 50s speaking Vietnamese with a slight foreign "
           "accent, every word clear, homesick", "Lính Tống: / ", "Lính Tống già", True),
    "tu": ("ANH TƯ", V_TU, "", "Anh Tư", False),
    "cai": ("THE SQUAD LEADER", V_CAI, "", "Cai đội", False),
    "narr": (TR.N, TR.NARR, "", "Dẫn chuyện", False),
    "lk": ("LÝ THƯỜNG KIỆT (seen only from behind)", NG.E.VOICE["lk"], "Thái úy Lý Thường Kiệt: / ", "Lý Thường Kiệt", False),
    "than": ("a SOLEMN OFF-SCREEN VOICE reciting a poem", TR.CHANT, "", "Giọng đọc thơ", False),
}

# ───────────────────────── Bối cảnh ─────────────────────────
COURT = ("a great Song palace hall in Biện Kinh: tall red lacquered pillars; a long low table with a large painted map of "
         "rivers and mountains (only blurred ink marks, no writing); the war party in dark-red round-collared robes on the "
         "LEFT, the peace party in green robes on the RIGHT, all with black winged hats; far behind, on a raised golden throne "
         "behind a half-drawn gauze curtain, the Song emperor in a yellow robe sits very far away and out of focus, only a soft "
         "blurred figure, his face never sharp or visible, he does not speak; incense smoke")
CAST = ("Court cast, the SAME four men in every court clip of the series: the WAR-PARTY MINISTER, a broad man in his 40s "
        "with a full black beard, dark-red robe, always on the LEFT; the YOUNG OFFICIAL, a lean man in his 30s with a short "
        "black beard, dark-red robe, on the LEFT beside him; the PEACE-PARTY MINISTER, a man in his 60s with a long white "
        "beard, green robe, always on the RIGHT; the OLD MINISTER, a very thin man in his 70s in a grey robe, sitting alone "
        "at the far end of the table with a teacup. Song court officials, not soldiers: no armor in the hall.")
CAST_IMG = ("on the left a broad minister with a full black beard and a lean young official with a short beard, both in "
            "dark-red robes; on the right an old minister with a long white beard in a green robe; at the far end a very "
            "thin old man in a grey robe with a teacup")
COURT_AMB = "silk rustling, incense, distant palace bells, a low drum"


def court(k, name, light):
    return NG.S(name, f"SCENE {k} (keep IDENTICAL in every clip of this scene): {light} in {COURT}. {CAST}",
                f"{light.capitalize()} in {COURT}; {CAST_IMG}", COURT_AMB)


NB_LOCK = NG.SC["NB"]["lock"].replace("across the 100 m river the Song camp", "the 100 m wide river in front of it")
NB_IMG = NG.SC["NB"]["img"].replace("an army camp across the river", "a wide river in front")
SC = dict(NG.SC)
SC.update({
    "GX": NG.S("Sông Như Nguyệt giữa hai đạo quân, thuyền sứ giả",
               "SCENE GX (keep IDENTICAL in every clip of this scene): misty spring dawn high above the wide Như Nguyệt river, "
               "1077; the long Lý earth rampart with bamboo fences along the south bank and the huge Song camp of grey tents "
               "on the north bank, both silent; in the middle of the river one small Lý boat with two envoys in dark robes "
               "crossing alone; a small landing on the north bank.",
               "Epic cinematic aerial shot at misty spring dawn of a wide river between a long earth rampart with bamboo "
               "fences on one bank and a huge camp of grey tents on the other, both silent, one tiny boat with two figures "
               "in dark robes crossing alone in the middle",
               "calm water, far birds, a low solemn choir"),
    "RT": NG.S("Quân Tống rút lên phía bắc",
               "SCENE RT (keep IDENTICAL in every clip of this scene): golden dusty light over the plain north of the Như "
               "Nguyệt river, spring 1077; endless columns of Song soldiers in padded coats with carts walking away north "
               "into the dust, far and small; the empty north bank with trampled earth and a lone trebuchet frame; across "
               "the river the Lý rampart with soldiers standing quietly.",
               "Epic cinematic aerial in golden dusty light of endless columns of soldiers in padded coats with carts walking "
               "away north across a wide plain, far and small, an empty river bank with trampled earth and a lone wooden "
               "trebuchet frame, a long earth rampart across the river",
               "carts creaking far away, wind, a long horn"),
    "GD": NG.S("Trại quân Lý ngày giảng hòa",
               "SCENE GD (keep IDENTICAL in every clip of this scene): bright spring morning in the Lý camp behind the Như "
               "Nguyệt rampart, 1077; thatched huts, rolled sleeping mats, soldiers folding their things slowly; the squad "
               "leader standing with arms crossed; Anh Tư with a cloth bundle.",
               "Cinematic bright morning shot of an army camp of thatched huts behind an earth rampart, soldiers slowly "
               "folding sleeping mats, a gruff squad leader with arms crossed, {FACE}, tying a cloth bundle at lightning speed",
               "birds, soldiers chatting, cloth rustling"),
    "HK": NG.S("Sông Cầu hôm nay, hoàng hôn",
               "SCENE HK (keep IDENTICAL in every clip of this scene): golden sunset on the calm Cầu river (the old Như Nguyệt), "
               "a low grassy bank where the old rampart once stood, rice fields on both banks, a small fishing boat drifting; "
               "Anh Tư, in his old soldier clothes, sits alone on the grassy bank.",
               "Cinematic golden sunset over a calm river, a low grassy bank, rice fields on both banks, a small fishing boat "
               "drifting, {FACE}, sitting alone on the grassy bank in his old soldier clothes",
               "evening birds, calm water, wind in the rice"),
    "VX": NG.S("Vượt sông ban đêm, nhìn từ trên cao",
               "SCENE VX (keep IDENTICAL in every clip of this scene): night high above the wide misty Như Nguyệt river under "
               "the moon, early 1077; hundreds of small dark Lý boats glide side by side toward the north bank, oars wrapped "
               "in cloth; at the bow of the leading boat a broad-shouldered general stands still, seen only from behind and "
               "far away; ahead on the north bank the sleeping Song camp lies dark with a few dying fires.",
               "Epic cinematic aerial night shot under the moon of hundreds of small dark boats gliding side by side across a "
               "wide misty river, a broad-shouldered figure standing at the bow of the leading boat seen from behind and far, "
               "a dark sleeping army camp with a few dying fires on the far bank",
               "oars dipping softly, water, a frog going silent"),
    "TC": NG.S("Trại Tống đêm bị tập kích, nhìn từ trên cao",
               "SCENE TC (keep IDENTICAL in every clip of this scene): night over the Song camp on the north bank during the "
               "Lý raid, early 1077; rows of grey tents, far away a tall burning hay store with sparks rising; loose horses "
               "galloping between the tents; small soft figures of Song soldiers in red-brown padded coats running out half "
               "dressed; no fighting visible, nobody lying on the ground.",
               "Epic cinematic night shot from above over a large camp of grey tents, a tall burning hay store far away with "
               "sparks rising into the sky, loose horses galloping between the tents, small soft figures in red-brown padded "
               "coats running out half dressed, nobody on the ground",
               "fire roaring far away, hooves, shouts in confusion, drums from the dark"),
    "VV": NG.S("Bờ bắc lúc rạng sáng, Anh Tư lỡ thuyền",
               "SCENE VV (keep IDENTICAL in every clip of this scene): grey-gold dawn on the muddy north shore of the wide "
               "misty Như Nguyệt river, early 1077; the last Lý boats already rowing away toward the south bank; thin smoke "
               "over the far Song camp behind; Anh Tư stands alone on the shore with his spear and rattan shield.",
               "Cinematic grey-gold dawn shot on a muddy river shore, a wide misty river with the last small boats rowing away "
               "toward the far bank, thin smoke rising behind, {FACE}, standing alone on the shore with a spear and a rattan "
               "shield",
               "dawn birds, water lapping, oars fading away"),
    "HN": NG.S("Hai bờ Như Nguyệt ban đêm, nhìn từ trên cao",
               "SCENE HN (keep IDENTICAL in every clip of this scene): night high above the Như Nguyệt river in early 1077 "
               "under a pale moon; the wide black river winds through the plain; on the north bank a vast sea of orange "
               "campfires of the Song camp spreads to the horizon; on the south bank one long thin line of pale torches "
               "follows the earth rampart as far as the eye can see; thin mist on the water; no people visible up close.",
               "Epic cinematic aerial night shot under a pale moon of a wide black river winding through a plain, on the "
               "north bank a vast sea of orange campfires spreading to the horizon, on the south bank one long thin line of "
               "pale torches following an earth rampart into the distance, thin mist on the water",
               "wind high above, the river, a single deep drum far away"),
    "DL": NG.S("Đền cổ bên sông, hàng trăm lính quỳ nghe thơ",
               "SCENE DL (keep IDENTICAL in every clip of this scene): night at an ancient temple with curved grey-tiled "
               "roofs on a rise by the Như Nguyệt river behind the rampart, a giant banyan tree over it, every door glowing "
               "with warm candlelight, incense smoke rising into the moonlight, an altar inside with no statue visible; on "
               "the slope below, hundreds of Lý soldiers kneel in long rows, small and soft in the haze; beyond, the "
               "rampart lined with torches along the river.",
               "Epic cinematic night shot of an ancient temple with curved grey-tiled roofs on a rise by a river under a "
               "giant banyan tree, every door glowing with candlelight, incense smoke rising into the moonlight, hundreds "
               "of soldiers kneeling in long rows on the slope below, small and soft in the haze, a rampart lined with "
               "torches beyond",
               "crickets, a temple bell, banyan leaves rustling, the river"),
    "DA": NG.S("Đền cổ bên sông, Anh Tư quỳ hàng đầu",
               "SCENE DA (keep IDENTICAL in every clip of this scene): night outside an ancient temple with curved grey-tiled "
               "roofs by the river, glowing doors and incense smoke; Anh Tư kneels at the front of long rows of Lý soldiers; "
               "behind him, out of focus, soldiers standing with raised torches.",
               "Cinematic night shot outside an ancient temple with glowing doors and incense smoke, long rows of soldiers "
               "behind, some standing with raised torches, out of focus, {FACE}, kneeling at the front of the rows",
               "crickets, a temple bell, torches crackling"),
    "BR": NG.S("Bình minh trên phòng tuyến Như Nguyệt",
               "SCENE BR (keep IDENTICAL in every clip of this scene): golden sunrise on the long earth rampart of the Như "
               "Nguyệt river, early 1077; thousands of Lý soldiers planting new sharpened bamboo stakes in rows along the "
               "river as far as the eye can see; mist rising off the water; far across the river the Song camp soft in the "
               "haze; Anh Tư in the foreground with a new bamboo stake.",
               "Epic cinematic golden sunrise over a long earth rampart along a misty river, thousands of soldiers planting "
               "rows of sharpened bamboo stakes into the distance, a far army camp soft in the haze across the water, "
               "{FACE}, in the foreground planting a new bamboo stake with both hands",
               "dawn birds, hundreds of mallets on bamboo, the river"),
    "RV": NG.S("Rào tre bị phá trong đêm",
               "SCENE RV (keep IDENTICAL in every clip of this scene): night on the south rampart of the Như Nguyệt river, "
               "early 1077; a stretch of sharpened bamboo fence flattened and broken in the trampled mud, a dropped torch "
               "burning on the ground, thick smoke drifting; far beyond the gap, small and soft in the smoke, a line of "
               "Song soldiers in red-brown padded coats with spears; on the left far back, a tight line of round Lý rattan "
               "shields; nobody lying on the ground.",
               "Cinematic night shot on an earth rampart, a stretch of sharpened bamboo fence flattened and broken in the "
               "mud, a dropped torch burning on the ground, thick drifting smoke, far beyond the gap small soft silhouettes "
               "of soldiers in red-brown padded coats with spears, far on the left a tight line of round rattan shields, "
               "nobody on the ground",
               "fire crackling, shouts and drums far out of frame, bamboo creaking, wind"),
    "HC": NG.S("Đồi chỉ huy, hai cánh đuốc quân Lý",
               "SCENE HC (keep IDENTICAL in every clip of this scene): night on a low hill above the Như Nguyệt river, early "
               "1077; in the foreground General Lý Thường Kiệt, seen ONLY from behind and far, broad-shouldered, near sixty, "
               "dark robe over dark leather lamellar, topknot, no helmet, cloak in the wind; below, the dark plain by the "
               "river: two long lines of pale torches on the left and the right, a cluster of warm orange fires in the "
               "middle near the black water, bamboo rafts at the bank; only far lights, no faces.",
               "Epic cinematic night shot from behind a broad-shouldered general on a low hill, dark robe over leather "
               "lamellar, topknot, cloak in the wind, his face not visible, looking down on a dark plain by a black river "
               "where two long lines of pale torches on the left and right close around a cluster of warm orange fires near "
               "the water, bamboo rafts at the bank",
               "wind on the hill, distant drums from both sides, a deep horn"),
    "VB": NG.S("Bè Tống vượt sông ban đêm",
               "SCENE VB (keep IDENTICAL in every clip of this scene): night on the wide black Như Nguyệt river in thin mist, "
               "early 1077; a few low bamboo rafts and a narrow floating bridge of tied boats creep from the north bank toward "
               "the dark south bank; on the nearest raft only three or four Song soldiers in red-brown padded coats crouch "
               "with spears and shields, torches put out; far ahead the dark line of the rampart with a few faint fires.",
               "Cinematic night shot at water level on a wide black river in thin mist, a low bamboo raft with three or four "
               "crouching soldiers in red-brown padded coats with spears and shields, torches out, a narrow floating bridge "
               "of tied boats behind, far ahead the dark line of an earth rampart with a few faint fires",
               "water lapping on bamboo, muffled breathing, oars dipping softly, a frog, distant wind"),
    "SN": NG.S("Sa bàn sông Như Nguyệt trong lều quân Lý",
               "SCENE SN (keep IDENTICAL in every clip of this scene): inside a Lý command tent at night, early 1077, warm "
               "light from one oil lamp; a large low sand table of the Như Nguyệt river: a strip of real water in a clay "
               "channel, a long ridge of earth along the south side with rows of tiny bamboo sticks as fences, small carved "
               "wooden figures: dark-painted Lý tokens and red-painted Song tokens; only the hands and dark sleeve of an "
               "unnamed Lý officer are visible.",
               "Cinematic close shot of a sand table of a river at night lit by one oil lamp, a clay channel with real water, "
               "an earth ridge along one side with rows of tiny bamboo sticks as fences, small carved wooden figures painted "
               "dark and red, a man's hand in a dark sleeve",
               "lamp hiss, far drums outside, wind against the tent"),
    "BM": NG.S("Lũy Như Nguyệt lúc bình minh sau trận",
               "SCENE BM (keep IDENTICAL in every clip of this scene): dawn after the night battle on the Như Nguyệt rampart, "
               "early 1077, cold blue mist turning gold; several rows of sharpened bamboo fences pulled out and broken, "
               "trampled mud, a few dropped rattan shields and broken spears lying on the ground, NO people lying anywhere; "
               "on the river a few empty bamboo rafts drift away toward the north bank; Lý soldiers stand quietly along the "
               "rampart.",
               "Cinematic dawn shot of an earth rampart by a misty river after a night battle, rows of sharpened bamboo fences "
               "pulled out and broken, trampled mud, a few dropped rattan shields and broken spears, nobody lying on the "
               "ground, empty bamboo rafts drifting away on the river, soldiers standing quietly along the rampart in the "
               "cold gold light, {FACE}, kneeling among the broken fences with a wooden mallet and a new bamboo stake",
               "dawn birds, water lapping, a crow far away, someone hammering a stake"),
    "QL": NG.S("Ải Quyết Lý, phía quân Lý",
               "SCENE QL (keep IDENTICAL in every clip of this scene): a muddy dirt road through a narrow valley at the Quyết "
               "Lý pass on the northern border, early 1077, thick white morning mist, steep limestone slopes fading into "
               "the mist on both sides; in the foreground, seen from behind, ONE big Lý war elephant with a mahout in a "
               "brown cotton jacket sitting on its neck stands still on the road; two more elephants faintly visible "
               "beside it in the mist; far ahead in the mist only dark blurred silhouettes of spearmen.",
               "Cinematic low shot from behind one big war elephant standing still on a muddy road in a narrow misty "
               "valley between limestone slopes, a mahout in a brown cotton jacket on its neck, two more elephants faint "
               "in the mist beside it, far ahead only dark blurred silhouettes of spearmen in the mist",
               "deep slow breathing of the elephants, dripping mist, a distant drum"),
    "QT": NG.S("Ải Quyết Lý, phía quân Tống",
               "SCENE QT (keep IDENTICAL in every clip of this scene): the Song front line on a muddy road at the Quyết Lý "
               "pass, early 1077, thick white morning mist; three Song soldiers in knee-length padded red-brown coats and "
               "wide-brimmed hats kneel in the front row with long-bladed polearms; the Song staff officer, an unnamed "
               "fictional officer in his 50s with a grey-streaked beard in a dark padded coat over dark iron lamellar, "
               "stands behind them; far ahead in the mist only the huge dark blurred shapes of elephants.",
               "Cinematic shot of three kneeling soldiers in knee-length padded red-brown coats and wide-brimmed hats with "
               "long-bladed polearms on a muddy road in thick morning mist, an officer in his 50s with a grey-streaked beard "
               "in a dark padded coat over dark iron lamellar standing behind them, far ahead in the mist the huge dark "
               "blurred shapes of elephants",
               "heavy breathing, dripping mist, distant trumpeting, a low drum"),
    "SB": NG.S("Sa bàn trong hang chỉ huy quân Lý",
               "SCENE SB (keep IDENTICAL in every clip of this scene): inside a rock cave used as a Lý command post at Chi "
               "Lăng, early 1077, warm light from two oil lamps; a large low sand table modelling the valley: clay "
               "limestone ridges on both sides, a groove for the valley road, small carved wooden figures; only the hands "
               "and dark sleeve of an unnamed Lý officer are visible.",
               "Cinematic close shot of a large sand table in a rock cave lit by oil lamps, clay limestone ridges and a "
               "groove for a valley road, small carved wooden figures of crossbowmen, elephants and red-painted tokens, a "
               "man's hand in a dark sleeve placing a figure",
               "lamp hiss, water dripping in the cave, a muffled drum outside"),
    "TT": court("TT", "Triều Tống, nắng vàng (dựng lại)", "warm golden daylight in the sun shafts"),
    "TX": court("TX", "Triều Tống, mùa đông xám (dựng lại)", "cold grey winter light"),
    "TD": court("TD", "Triều Tống, chiều mưa tối (dựng lại)", "dim grey light of a rainy evening, rain on the roof tiles"),
    "NB": dict(NG.SC["NB"], lock=NB_LOCK, img=NB_IMG),
    "NX": NG.S("Bờ sông Như Nguyệt khi giặc chưa đến",
               "SCENE NX: the Như Nguyệt river (a stretch of the Cầu river), about 100 m wide, winding through a green plain; "
               "along the south bank thousands of Lý soldiers and villagers in brown and indigo cotton raise a long earth "
               "rampart and plant rows of sharpened bamboo stakes; the north bank is still EMPTY.",
               "Epic aerial of a winding river about 100 m wide through a green plain, thousands of people in brown and "
               "indigo cotton clothes raising a long earth rampart and planting rows of sharpened bamboo stakes along the "
               "south bank, the north bank empty",
               "wind, thousands of hoes and mallets, work chants, low strings"),
    "TL": NG.S("Lều chỉ huy quân Tống bờ bắc",
               "SCENE TL (keep IDENTICAL in every clip of this scene): a large Song command tent on the north bank of the "
               "Như Nguyệt river: oil lamps, a low table with a map (only blurred ink marks), the SONG STAFF OFFICER, an "
               "unnamed fictional officer in his 50s with a grey-streaked beard in a dark padded coat over dark iron "
               "lamellar and a neck-guard helmet under his arm, two tired aides in red-brown padded coats; through the "
               "open flap, the river and the Lý rampart far away.",
               "Cinematic shot inside a large army command tent on a river bank, oil lamps, a low table with a map showing "
               "only blurred marks, an officer in his 50s with a grey-streaked beard in a dark padded coat over dark iron "
               "lamellar, two tired aides in red-brown padded coats, through the open flap a river and a far earth rampart",
               "canvas flapping, lamp hiss, distant coughing, a low drum"),
    "TN": NG.S("Bên đống lửa trại Tống ban đêm",
               "SCENE TN: night in the Song camp on the north bank, a small cooking fire between grey tents; an OLD SONG "
               "SOLDIER in his 50s in a worn red-brown padded coat and a soft cloth cap warms his hands beside a young "
               "Song soldier; across the dark river, the faint glow of the Lý rampart.",
               "Cinematic night shot of a small cooking fire between grey army tents, an old soldier in a worn red-brown "
               "padded coat and soft cloth cap warming his hands beside a young soldier, across a dark river the faint "
               "glow of torches on a far rampart",
               "a crackling fire, crickets, the river, distant coughing"),
    "VS": NG.S("Vượt sông ban đêm",
               "SCENE VS (keep IDENTICAL in every clip of this scene): night on the Như Nguyệt river in thin mist, dozens "
               "of small Lý boats crossing silently toward the dark north bank, oars wrapped in cloth, soldiers crouched "
               "with rattan shields and spears; in one boat Anh Tư sits hunched behind his shield; the squad leader at the bow.",
               "Cinematic night shot of dozens of small wooden boats crossing a misty river silently, oars wrapped in "
               "cloth, soldiers crouched with rattan shields and spears, {FACE}, hunched in one boat, a gruff squad leader at the bow",
               "muffled oars, water, heavy breathing, a low pulse"),
    "SU": NG.S("Đường núi đi sứ",
               "SCENE SU: a mountain road through green limestone hills on the northern border, a small embassy of Lý "
               "envoys in dark robes on horseback with a few guards, golden light, mist in the valleys.",
               "Epic cinematic shot of a mountain road through green limestone hills in golden light, a small embassy "
               "of envoys in dark robes on horseback with a few guards, mist in the valleys",
               "hooves on stone, wind, birds, the bamboo flute motif"),
})
SC.update({
    "KT": NG.S("Khâm Châu lúc rạng sáng, Anh Tư lội vào bờ",
               SC["KC"]["lock"].replace("SCENE KC", "SCENE KT") + " In the foreground Anh Tư wades chest-deep with his rattan shield over his head.",
               SC["KC"]["img"] + ", in the foreground {FACE}, wading chest-deep with a rattan shield over his head", SC["KC"]["amb"]),
    "UA": NG.S("Rạng sáng ngày thứ 42, tổng công thành Ung Châu",
               "SCENE UA (keep IDENTICAL in every clip of this scene): grey-gold dawn at the tall grey brick walls of Ung Châu; "
               "the long Lý earth ramp now reaches the crenellations; rows of big war drums on the ground before the ramp; a "
               "dense wall of Lý round rattan shields with spears stands at the foot of the ramp; on the parapet Song defenders "
               "in red-brown padded coats and dark iron lamellar hold spears behind the merlons; smoke and dust in the low sun.",
               "Epic cinematic dawn shot of tall grey brick city walls, a long earth ramp reaching up to the crenellations, rows "
               "of big war drums on the ground, a dense wall of round rattan shields with spears at the foot of the ramp, "
               "defenders in padded coats on the parapet, smoke and dust in the low golden sun",
               "huge war drums, a rising roar, wind, a low male choir"),
    "CN": NG.S("Ải Côn Lôn, viện binh Tống bị chặn",
               "SCENE CN (keep IDENTICAL in every clip of this scene): a narrow mountain pass between steep green limestone "
               "ridges in morning haze (Côn Lôn pass); a long Song relief column in red-brown padded coats with spears and a "
               "few horsemen winds up the road; on both ridges above, lines of Lý soldiers with round rattan shields and "
               "crossbows stand up out of the brush; the Lý commander is never shown; no one is hurt.",
               "Epic aerial cinematic shot of a narrow mountain pass between steep green limestone ridges in morning haze, a long "
               "column of soldiers in red-brown padded coats with spears winding up the road, lines of soldiers with round "
               "rattan shields and crossbows standing up on both ridges above",
               "drums echoing off the cliffs, horses neighing, wind, a low choir"),
    "TA": NG.S("Trại Tống trong đêm tập kích, Anh Tư",
               "SCENE TA: night in the Song camp on the north bank during the Lý night raid: grey tents, a burning hay store far "
               "behind, loose horses running between the tents; Anh Tư stands among the tents with his spear.",
               "Cinematic night shot of a large army camp of grey tents, a burning hay store far behind, loose horses running "
               "between the tents, {FACE}, standing among the tents with a spear",
               "hooves, fire crackling, shouts far away, a low pulse"),
})
DEM = {"KC", "KT", "UT", "UA", "DT", "TN", "VS", "BT", "TA"}  # cảnh mặc định ánh đêm, rạng sáng (khối STYLE); còn lại khối STYLE_DAY
TONG = {"TT", "TX", "TD", "TL", "TN", "TB", "AQ", "TQ", "TA"}


def K(sc, who, text, shots, audio, final, fn, dem=None, slow=None, label="", chuyen=None, geo=False, combat=False):
    """Một clip 10 giây. text có ' / ' để ngắt dòng phụ đề; thời điểm lời tự tính theo khoảng 2,5 chữ mỗi giây."""
    n = len(re.findall(r"\w+", text))
    a = 1.2 if who == "lk" else (0.8 if who in ("narr", "than") else 0.4)
    b = round(min(9.2, a + n / 2.5), 1)
    if isinstance(shots, str):
        shots = [shots]
    if not isinstance(shots[0], tuple):
        cuts = {1: [0, 10], 2: [0, 7, 10], 3: [0, 4, 7.5, 10]}[len(shots)]
        shots = [(cuts[i], cuts[i + 1], s) for i, s in enumerate(shots)]
    return dict(sc=sc, who=who, text=text, line=(a, b), shots=shots, audio=audio, final=final, fn=fn,
                dem=(sc in DEM) if dem is None else dem, slow=(who in ("narr", "than")) if slow is None else slow,
                label=label, chuyen=chuyen, geo=geo, combat=combat)


COMBAT = ("Combat realism: documentary style, men push and shove with shields, spears thrust between shields, nobody "
          "fences; at most 4 to 6 people in any close shot; no weapon touches a body.")
# 05/12: Muse làm cảnh chiến trận dở (cắt giữa clip, đám đông gần, hai bên va chạm) → clip gắn an_toan=True dùng luật này.
AN_TOAN = ("Battle-safe staging, strictly: ONE continuous camera move, no cuts; the fighting itself stays OFF-SCREEN and is "
           "only HEARD (drums, shouts, bolts whistling), never shown; at most 3 people clearly visible, all other people "
           "only far away, small, soft, in mist, smoke or silhouette; the two sides never touch or clash; nothing morphs, "
           "nobody merges with another body, weapons stay rigid and simple; slow, calm, heavy movement.")
# 05/12: anh muốn người xem phân biệt được hai phe → clip gắn ro_phe=True thêm luật màu áo, phía bờ, màu ánh sáng.
RO_PHE = ("Side clarity, strictly: the two armies must never look alike. SONG soldiers ALWAYS wear knee-length padded "
          "dull red-brown coats with a sash and wide-brimmed hats or soft cloth caps, and are ALWAYS on the NORTH bank, on "
          "the rafts, or in their own camp, lit by warm orange fires. LÝ soldiers ALWAYS wear short indigo and brown cotton "
          "jackets, topknots or cloth headbands, bare feet, round rattan shields, and are ALWAYS on the SOUTH earth rampart "
          "behind the bamboo fences, lit by a few cold pale torches. Never mix the two colours in one group.")
CROWD_NOTE = ("Historical basis for the court scenes: the Song court really was split between a war party and a peace "
              "party, with the Liao in the north and the Western Xia in the west; the ministers here are unnamed and "
              "fictional and are shown with respect, never as a joke.")


STYLE_NIGHT = re.sub(r" \(bản[^)]*\)", "", TR.STYLE)
STYLE_DAY = re.sub(r" \(bản[^)]*\)", "", TR.STYLE_DAY)
GUARD_LY, _rest = TR.GUARD.split("SONG ARMY", 1)
GUARD_SONG, GUARD_COURT = ("SONG ARMY" + _rest).split("The young Lý king ", 1)
GUARD_COURT = "The young Lý king " + GUARD_COURT
# 03/12: anh dặn cảnh triều đình phải có vua ngồi trên ngai, xa và mờ (cả triều Lý lẫn triều Tống)
GUARD_COURT = re.sub(r"^The young Lý king[^;.]*[;.] ?", "In court scenes the king or emperor is always on the throne, but only far away and out of focus, a small blurred figure in a yellow robe, face never sharp or visible, he does not speak. ", GUARD_COURT)
GUARD_COURT = GUARD_COURT.replace("no children,", "no children (except the boy king of Lý, only as a far, blurred figure on the throne),")


def guard(c, timeline):
    """Chỉ mô tả quân phục bên nào có mặt trong clip (cho prompt gọn); luật chung luôn giữ."""
    if c["sc"] in ("TT", "TX", "TD"):
        return GUARD_COURT
    ly = c["sc"] not in TONG or "Lý" in timeline
    song = c["sc"] in TONG or "Song" in timeline or c["sc"] in ("NS", "KC", "BI")
    return (GUARD_LY if ly else "") + (GUARD_SONG if song else "") + GUARD_COURT


def an_toan_style(st):
    """Clip an toàn: bỏ câu ống tele nén đội hình đông người (Muse vẽ đám đông gần rất dở)."""
    return re.sub(r"long telephoto lenses \([^)]*\) that compress massed formations into a wall of men; ", "", st).replace(
        "the background a soft blur of ranks", "the background soft and misty")


def video_prompt(ep, c):
    a, b = c["line"]
    who, voice = SP[c["who"]][:2]
    sc = SC[c["sc"]]
    multi = len(c["shots"]) > 1
    timeline = " ".join(f"Shot {i}, {s:.1f}-{e:.1f}s: {d}" for i, (s, e, d) in enumerate(c["shots"], 1))
    tu = c["who"] == "tu" or "Anh Tư" in timeline or "Anh Tư" in sc["lock"]
    return (NG.CAM_DAU_TU if tu else NG.CAM_DAU) + "\n\n" + " ".join(x for x in [
        tieng_viet(who, voice, loi_muse(c["text"]), a, b),
        TR.MULTI if multi else "Important direction: one continuous 10-second take, no cuts.",
        TR.SLOW if c["slow"] else "",
        FACE + "." if tu else "",
        f"Generate a 10-second {'multi-shot' if multi else 'single-shot'} historical war film clip, photorealistic "
        "live-action, vertical 9:16, in the style of an epic historical film trailer.",
        f"Story: {c['fn']}" + (f" {CROWD_NOTE}" if c["sc"] in ("TT", "TX", "TD") else ""),
        f"Setting: {sc['lock']} Period: Đại Việt and Northern Song, {ep['era']}.",
        an_toan_style(STYLE_NIGHT if c["dem"] else STYLE_DAY) if c.get("an_toan") else (STYLE_NIGHT if c["dem"] else STYLE_DAY), TR.GEO if c["geo"] else "", COMBAT if c["combat"] else "",
        AN_TOAN if c.get("an_toan") else "",
        RO_PHE if c.get("ro_phe") else "",
        MQ.luat(timeline, dem=bool(c["dem"]), chien=bool(c.get("an_toan") or c["combat"])) if ep.get("key") in MAY_QUAY else "",
        f"Timeline: {timeline}",
        f"Audio, in order: {c['audio']}; under it {sc['amb']}; no song, the music always stays under the voice.",
        f"Final frame: {c['final']}, stable and clean.",
        guard(c, timeline), SO_RULE] if x)


def subtitle(c):
    return SP[c["who"]][2] + c["text"]


# ═════════════ BẢN ĐẦY ĐỦ CŨ (02/12; c7–c10 là c5–c8 cũ), nguồn để chọn clip ═════════════
B = "Biện Kinh · dựng lại"
EPS = {}

EPS["c1"] = dict(
    hook="Năm 1075 / bên kia tính ba đường / cho mình…", end="Follow để xem / Khâm Châu, Liêm Châu →",
    era="1075, on the eve of the war",
    mach=["**Mở ở triều Tống:** phe chủ chiến khoe đã tích lương, đóng thuyền; quan trẻ chủ chiến cười: \"Giao Chỉ biết tin thì đóng cửa, giấu gạo, chạy lên núi\".",
          "**Đối chiếu hài:** Anh Tư cũng vừa nói đúng câu ấy với Mít (\"em thuộc bài này rồi\"), rồi Lý Thường Kiệt (chỉ từ phía sau) tâu \"ngồi yên đợi giặc không bằng đem quân ra trước\".",
          "**Cảnh lớn quay chậm:** điện triều Lý, thủy quân ra khơi, bộ binh vào núi. Kết: \"bên kia tính ba đường cho mình, mình đi đường thứ tư: đường biển\"."],
    mo_ta="Năm 1075, triều Tống tính sẵn ba đường cho Đại Việt: giữ thành, xin hàng hoặc chạy lên núi. Thái úy Lý Thường Kiệt chọn đường thứ tư: \"ngồi yên đợi giặc không bằng đem quân ra trước\" ⚔️ Anh Tư thì… say sóng ngay chuyến đầu.",
    clips=[
        K("TT", "chien", "Lương đã tích, / thuyền đang đóng, / quân đang luyện. / Sang năm ta xuống nam, / một trận là xong!",
          ["Medium, 50mm, from the right side of the table: the war-party minister stands at the map and stabs a brush handle at three places along the southern border, one per phrase, then sweeps it down toward the south; the red-robed men behind him nod.",
           "Cut to. Medium close, 85mm: across the table the peace-party minister in green slowly lifts his eyes from the map and says nothing."],
          "a brush handle tapping wood, murmurs of agreement, a low drum", "the peace-party minister lifting his eyes",
          "Function: Setup, the threat. Emotion: confidence and pride on the Song side.", label="Biện Kinh · năm 1075 · dựng lại"),
        K("TR", "cai", "Có tin từ biên giới: / nhà Tống tích lương, / luyện quân, / đóng thuyền. / Sắp sang đánh mình rồi.",
          "Medium, 50mm, slow push-in: the squad leader by the weapon rack gives the news to the soldiers sharpening spears in a low, grim voice; the whetstones stop one by one; Anh Tư is not in this shot.",
          "whetstones on iron stopping one by one, birds falling silent", "the squad leader, the soldiers frozen with their whetstones",
          "Function: The same news reaches the Lý side. Emotion: grim alarm.", label="Thăng Long · năm 1075"),
        K("TR", "tu", "Giặc sắp sang / thì mình đóng cửa, / giấu gạo, / chạy lên núi… / em thuộc bài này rồi / các bác ạ.",
          ["Medium, 50mm: on the log Anh Tư whispers to Mít, counting the steps on his fingers one by one with a confident mild smile; only Anh Tư speaks.",
           "Cut to. Close, 85mm: Mít nods slowly, impressed."],
          "camp voices, a whetstone, a soft plucked string", "Mít nodding, impressed",
          "Function: Comic relief, the old habit. Emotion: naive confidence."),
        K("TT", "tre", "Giao Chỉ biết tin / thì làm gì? / Đóng cửa, giấu gạo, / chạy lên núi. / Ta cứ thong thả mà đánh.",
          ["Medium close, 85mm: the young official on the left laughs once and taps three places on the map with a brush handle, one per option, smiling mockingly at the peace party; the red-robed men chuckle behind their sleeves.",
           "Cut to. Wide, 35mm: at the far end of the table the old minister in grey sips his tea without looking up."],
          "a brush handle tapping wood three times, chuckles, rising murmurs", "the old minister sipping tea at the far end",
          "Function: Mirror of the previous clip: the enemy expects exactly the same old habit. Emotion: mockery."),
        K("CD", "narr", "Nhưng Thái úy / Lý Thường Kiệt / không chờ giặc đến. / Ông tâu với triều đình / một câu / mà sử còn chép lại.",
          ["Close, 100mm macro: rows of officials' hands resting on their knees, utterly still, a shaft of morning light moving over them.",
           "Cut to. Wide, 24mm, slow push-in down the length of the hall: General Lý Thường Kiệt, seen only from behind, steps forward alone into the shaft of light and bows toward the dais, where the boy king sits far away on the golden throne, a small blurred figure."],
          "silence, rustling robes, one deep drum beat as he steps forward, a single bell", "the general from behind in the shaft of light",
          "Function: Shift, the fourth way. Emotion: cold resolve. General Lý Thường Kiệt is seen ONLY from behind.", chuyen="fade:0.5"),
        K("CD", "lk", "Ngồi yên đợi giặc / không bằng / đem quân ra trước / để chặn / mũi nhọn của giặc.",
          [(0, 7.5, "Medium, 50mm, from directly behind Lý Thường Kiệt: he raises his head and speaks each word slowly and firmly toward the dais, where the boy king sits far away on the golden throne, a small blurred figure; his face and mouth are never visible."),
           (7.5, 10, "Cut to. Wide, 35mm, still from behind him: the officials on both sides slowly raise their heads and look at his back.")],
          "his voice in the silent hall, a distant drum, the bamboo flute motif", "the officials looking up at the general's back",
          "Function: The decision. Emotion: certainty. Historical: the line is recorded in Vietnamese chronicles."),
        K("TR", "tu", "Đánh sang trước à? / Em tưởng / chỉ được giữ nhà. / Hóa ra giữ nhà / cũng có nhiều kiểu. / Căng đét!",
          "Medium, 50mm, handheld: Anh Tư jumps up from the log, eyes wide, whispers to Mít, then breaks into a mild excited smile; Mít scrambles up too; only Anh Tư speaks.",
          "camp noise, a drum roll starting far away", "Anh Tư and Mít standing, excited",
          "Function: Comic reaction. Emotion: surprise turning into excitement."),
        K("TT", "hoa", "Các ngài cứ cười đi. / Kẻ bị dồn vào góc / hiếm khi ngồi yên / chờ ta đến tận cửa.",
          ["Medium, 50mm: the peace-party minister in green raises one hand and the chuckling stops; he speaks slowly, looking straight at the young official.",
           "Cut to. Medium close, 85mm: the young official's smile fades a little; he looks down at the map."],
          "the chuckling dying out, silk rustling, a low drone", "the young official looking down at the map",
          "Function: Warning, foreshadowing. Emotion: unease."),
        K("BT", "narr", "Cuối năm 1075, / quân Lý chia hai đường: / thủy quân vượt biển, / bộ binh / vượt núi biên giới.",
          ["Low over the surf, 35mm: the bows of war boats push off the sand one after another, spray hanging in the air.",
           "Cut to. Aerial, 24mm, rising: hundreds of boats in long lines head out to sea in golden dawn haze, and far inland a long column of foot soldiers winds into the mountains."],
          "surf, hundreds of oars, a low male choir rising", "the fleet heading out to sea, the column in the mountains",
          "Function: Spectacle, the march begins. Emotion: awe.", label="Cửa biển · cuối năm 1075"),
        K("SB", "tu", "Trên bờ / em đánh giặc giỏi lắm… / lên thuyền / em đánh nhau / với chính cái bụng mình.",
          ["Medium, 50mm, handheld on the rocking boat: Anh Tư, pale at his oar, clutches his stomach and speaks weakly to the camera while Mít pats his back; only Anh Tư speaks.",
           "Cut to. Wide, 24mm: the squad leader at the bow glances back and points sternly over the side."],
          "waves, creaking oars, a groan, wind", "the squad leader pointing over the side",
          "Function: Comic relief, seasick. Emotion: misery played lightly."),
        K("SB", "tu", "Bên kia / họ tính ba đường / cho mình. / Mình đi đường thứ tư: / đường biển. / Mai em kể tiếp.",
          "Medium close, 85mm: Anh Tư, recovered, at his oar looks out at the green coast in late golden light, then at the camera, calm, faint smile; the fleet in long lines behind him.",
          "waves, oars in rhythm, the bamboo flute motif", "Anh Tư at his oar, the fleet behind him",
          "Function: Ending and hook to the next episode. Emotion: quiet resolve.", chuyen="fadeblack:0.5"),
    ])

EPS["c2"] = dict(
    hook="Họ đánh thành của ta… / rồi bảo thương dân ta?", end="Follow để xem / 42 ngày vây Ung Châu →",
    era="late 1075 to early 1076, on the Song coast",
    mach=["**Mở bằng cảnh lớn quay chậm:** thủy quân đổ bộ Khâm Châu lúc trời chưa sáng; Anh Tư ngâm nước đến ngực (\"hai trăm năm nữa em còn ngâm ở Bạch Đằng cơ\"); thành mất gần như không kịp chống cự; cai đội cấm cướp nhà dân.",
          "**Triều Tống:** lính báo tin giữa lúc các quan đang uống trà; phe chủ chiến gạt đi \"một thành nhỏ ven biển thì đã sao\"; quan đọc tấu đọc bố cáo của quân Lý (sang để hỏi tội kẻ bày phép mới làm khổ dân); phe chủ hòa: \"đối thủ này không tầm thường\".",
          "**Kết:** Liêm Châu thất thủ, bộ binh Tông Đản vượt núi, hẹn nhau ở Ung Châu; Anh Tư: \"hai thành đầu dễ như ăn kẹo, thành thứ ba…\"."],
    mo_ta="Cuối năm 1075, thủy quân Lý đổ bộ Khâm Châu lúc trời chưa sáng; vài ngày sau Liêm Châu cũng thất thủ 🌊 Ở Biện Kinh, triều Tống vừa nghe tin mất thành, vừa phải đọc bố cáo của quân Lý: sang đây là để hỏi tội kẻ bày phép mới làm khổ dân.",
    clips=[
        K("KC", "narr", "Cuối năm 1075, / thủy quân Lý / đổ bộ Khâm Châu / lúc trời chưa sáng.",
          ["Close on the water, 35mm: dozens of boat bows slide silently onto the sand in the grey mist.",
           "Cut to. Wide, 24mm, crane rising: hundreds of soldiers jump into the chest-deep shallows and wade ashore holding rattan shields over their heads toward the dark town walls."],
          "surf, the hiss of hulls on sand, splashing, low strings", "soldiers wading ashore toward the town walls",
          "Function: Opening spectacle, the landing. Emotion: tension in silence.", label="Khâm Châu · cuối năm 1075"),
        K("KC", "tu", "Nhảy xuống nước / sâu đến ngực… / quen rồi. / Hai trăm năm nữa / em còn ngâm / ở Bạch Đằng cơ.",
          "Medium, 50mm, handheld at water level: Anh Tư wades chest-deep toward the beach holding his shield up and speaks to the camera with a mild knowing smile; Mít struggles beside him; only Anh Tư speaks.",
          "splashing, heavy breathing, surf", "Anh Tư wading ashore", "Function: Comic relief, a wink to the Bạch Đằng series. Emotion: dry humor."),
        K("KC", "narr", "Quân Tống không ngờ / giặc đến từ biển. / Thành Khâm Châu / bị chiếm gần như / không kịp chống cự.",
          ["Handheld, 35mm, through the open brick gate: Lý soldiers run in; the half-asleep Song guards in padded coats stand up, see the shields and spears filling the street and slowly put down their spears.",
           "Cut to. Medium, 50mm: Song officials come out of a hall in sleeping robes and stop, stunned; nobody is hurt."],
          "running feet on stone, a dropped spear clattering, a startled dog, then silence", "Song guards laying down their spears in the street",
          "Function: Swift victory without bloodshed. Emotion: surprise."),
        K("KC", "cai", "Không ai được / cướp nhà dân! / Kho lương thì giữ, / dân thì để yên. / Đứa nào làm trái, / tao xử.",
          "Medium, 50mm: in the street of the captured town at sunrise the squad leader stops his men with a raised hand and gives the order firmly; behind him townspeople peek out of doorways; Anh Tư is not in this shot.",
          "the order echoing in the street, a door creaking", "the squad leader in the street, townspeople peeking out",
          "Function: Discipline, the army does not harm civilians. Emotion: firmness."),
        K("TT", "msg", "Bẩm! / Khâm Châu đã mất! / Giặc đến từ biển, / lúc trời chưa sáng!",
          "Medium wide, 35mm, from the end of the map table: the ministers are taking tea and fruit when a mud-stained messenger bursts in and drops to his knees at the door, panting; the young official's cup stops halfway to his lips; a brush rolls across the map.",
          "running footsteps, a door thrown open, panting, a cup set down", "the officials frozen around the map table",
          "Function: Impact on the Song side. Emotion: shock.", label=B),
        K("TT", "chien", "Một thành nhỏ / ven biển thì đã sao? / Sai biên quan / đánh đuổi là xong!",
          ["Medium, 50mm: the war-party minister waves the news away with one hand and keeps peeling a fruit, speaking loudly and dismissively.",
           "Cut to. Medium close, 85mm: the peace-party minister watches him, unblinking."],
          "a fruit peeled, a loud voice, silence after it", "the peace-party minister watching, unblinking",
          "Function: Denial. Emotion: arrogance."),
        K("DN", "narr", "Dọc đường, / quân Lý dán bố cáo: / đem quân sang / là để hỏi tội / kẻ bày phép mới / làm khổ dân.",
          ["Medium, 50mm: Anh Tư slaps glue on a wooden board at the roadside and Mít presses a sheet of paper on it (only blurred ink marks); dust from the marching column drifts past.",
           "Cut to. Wide, 24mm: Song villagers in plain clothes gather in front of the board, an old man leaning close to read it."],
          "a brush of glue, paper smoothed by hand, marching feet, murmurs", "villagers gathered in front of the notice board",
          "Function: The war of words. Emotion: curiosity.", dem=False),
        K("TT", "tau", "Bẩm… họ còn dán / bố cáo khắp nơi, / nói sang đây là để / cứu dân ta / khỏi phép mới.",
          ["Medium wide, 35mm, slow push-in: an official in a dark robe stands between the two factions holding a torn-down copy of the notice (only blurred marks) and reads it out, his voice unsure.",
           "Cut to. Medium, 50mm: the war-party minister drops the fruit; the red-robed men stare at one another."],
          "paper rustling, a fruit dropping on wood, a sharp intake of breath", "the war party staring at one another",
          "Function: The enemy's proclamation reaches the court. Emotion: humiliation."),
        K("TT", "hoa", "Đánh thành của ta, / rồi nói thương dân ta. / Đối thủ này… / không tầm thường đâu.",
          ["Medium close, 85mm: the peace-party minister speaks quietly, half to himself, one finger resting on the southern edge of the map.",
           "Cut to. Wide, 24mm, high angle: the whole hall silent around the map table, the emperor far behind the curtain, a small blurred figure on the throne."],
          "one finger on paper, a distant bell, silence", "the silent hall around the map table",
          "Function: Respect for the opponent. Emotion: unease."),
        K("DN", "narr", "Ba ngày sau, / Liêm Châu cũng thất thủ. / Bộ binh Tông Đản / vượt núi. / Hai đạo quân / hẹn nhau ở Ung Châu.",
          ["Aerial, 24mm: a long column of Lý foot soldiers winds through green limestone mountains in golden haze.",
           "Cut to. Wide, 24mm: on the coast, Lý war boats line the beach below a second walled town, cooking smoke rising."],
          "marching feet, wind, drums building", "the boats on the beach below the second town",
          "Function: The two armies converge. Emotion: momentum.", chuyen="fade:0.5"),
        K("DN", "tu", "Hai thành đầu / dễ như ăn kẹo. / Thành thứ ba… / cai đội bảo / chuẩn bị đánh lâu. / Mai em kể tiếp.",
          "Medium, 50mm: on the mountain road Anh Tư walks beside Mít in the marching column, glue pot in hand, and speaks to the camera; the squad leader's hand thumps his shoulder and points ahead; Anh Tư's smile fades.",
          "marching feet, birds, a heavy hand on a shoulder", "Anh Tư looking ahead, his smile gone",
          "Function: Ending and hook. Emotion: easy confidence meeting a warning.", chuyen="fadeblack:0.5"),
    ])

EPS["c3"] = dict(
    hook="Họ bảo: / cứ để chúng vây / cho mỏi tay…", end="Follow để xem / Ba mặt giáp công →",
    era="early 1076, the siege of Ung Châu",
    mach=["**Mở bằng Anh Tư** dưới chân tường Ung Châu (\"tường cao gấp năm lần em\"); triều Tống ung dung: \"cứ để chúng vây cho mỏi tay\".",
          "**Đếm ngày:** gánh đất làm ụ (quay chậm), tay Anh Tư tự giơ lên như đang gánh; cai đội \"thấp một gang là leo… không tới\"; tin quân cứu viện bị chặn ở đèo; phe chủ hòa hỏi lại \"giờ ai mỏi hơn?\".",
          "**Đêm đá rơi, ngày thứ 42:** ụ đất cao bằng mặt thành, thành thất thủ (không có cảnh chém giết); lão thần: \"các ngài còn gọi họ là nước nhỏ nữa không?\"."],
    mo_ta="Ung Châu thành cao, hào sâu, có Tô Giám giữ; triều Tống bảo \"cứ để chúng vây cho mỏi tay\". Quân Lý vây 42 ngày, chất từng bao đất làm ụ cao bằng mặt thành 🧱 Anh Tư gánh đất quen tay đến mức không gánh gì tay vẫn giơ lên.",
    clips=[
        K("UC", "tu", "Đây là / thành Ung Châu. / Tường cao gấp năm lần em. / Em đứng ngửa cổ nhìn / mỏi cả gáy.",
          "Low angle, 24mm, slow tilt up from Anh Tư to the top of the wall: Anh Tư stands at the foot of the tall grey wall with a shoulder pole, cranes his neck, then rubs the back of his neck and speaks to the camera; Mít cranes beside him.",
          "wind along the wall, distant drums", "Anh Tư rubbing his neck at the foot of the wall",
          "Function: Scale and a comic opening. Emotion: awe played lightly.", label="Ung Châu · đầu năm 1076"),
        K("TT", "tre", "Ung Châu tường cao, / hào sâu, / có Tô Giám giữ. / Cứ để chúng vây / cho mỏi tay.",
          ["Medium close, 85mm: the young official leans back at ease, teacup in hand, and speaks with a light smile; the red-robed men nod.",
           "Cut to. Medium, 50mm: at the far end the old minister sets his cup down a little too hard."],
          "tea poured, an easy laugh, a cup set down hard", "the old minister's cup on the table",
          "Function: Song confidence. Emotion: complacency.", label=B),
        K("UC", "narr", "Quân Lý vây kín thành, / rồi chất từng bao đất / sát chân tường, / cao dần lên / từng ngày.",
          ["Telephoto, 300mm, compressed: a chain of soldiers carries earth sacks on shoulder poles up a growing ramp against the wall, dust hanging in the golden air.",
           "Cut to. Close, 100mm macro: a sack drops onto the ramp and bursts a puff of dust."],
          "shovels, creaking shoulder poles, a work chant, a thud of earth", "the earth ramp growing against the wall",
          "Function: The method, patience as a weapon. Emotion: grim endurance."),
        K("UC", "tu", "Ngày nào cũng gánh đất. / Hôm qua gánh ba mươi bao… / hôm nay tay em / tự giơ lên / như đang gánh.",
          "Medium, 50mm: in the evening Anh Tư sits by the ramp with an empty shoulder pole; his arms keep rising on their own as if carrying; he stares at them and speaks to the camera; Mít laughs silently.",
          "evening insects, a creaking pole, a soft plucked string", "Anh Tư staring at his own raised arms",
          "Function: Comic relief. Emotion: exhausted humor."),
        K("UC", "cai", "Gánh tiếp! / Ụ đất cao bằng tường / là leo được. / Thấp một gang / là leo… / không tới.",
          ["Medium, 50mm: the squad leader at the foot of the ramp claps his hands and gives the order; behind him Anh Tư and Mít pick up their poles again.",
           "Cut to. Close, 85mm: the squad leader holds up one hand, a hand-span between thumb and finger."],
          "a clap, poles lifted, a groan", "the squad leader's hand showing a hand-span",
          "Function: Discipline with dry humor. Emotion: determination."),
        K("TT", "msg", "Bẩm! / Quân cứu viện / bị chặn ở đèo, / không đến được / Ung Châu!",
          "Medium wide, 35mm: a dust-covered messenger runs in and drops to his knees at the door, panting; at the table the young official's teacup stops halfway to his lips.",
          "running footsteps, panting, a cup stopping", "the young official's cup frozen in mid-air",
          "Function: Reversal on the Song side. Emotion: alarm. Historical: the Song relief force was stopped in the passes."),
        K("TT", "hoa", "Ngài bảo / vây cho chúng mỏi. / Giờ thì ai mỏi hơn: / chúng… / hay thành của ta?",
          ["Medium, 50mm: the peace-party minister turns slowly to the young official and speaks quietly.",
           "Cut to. Medium close, 85mm: the young official puts the cup down and says nothing."],
          "a quiet voice, a cup set down, silence", "the young official silent, cup on the table",
          "Function: The argument turns. Emotion: cold reproach."),
        K("UC", "narr", "Trên tường, / quân Tống bắn tên, / thả đá ngày đêm. / Hai bên giằng co / hơn một tháng.",
          ["Wide, 24mm, night: torches along the wall, stones and arrows falling onto raised rattan shields, sparks and dust hanging in the air.",
           "Cut to. Medium, 50mm: a row of soldiers crouched under shields; a stone bounces off a shield."],
          "thuds on rattan, arrows hissing, a deep drum", "soldiers crouched under shields in the torchlight",
          "Function: Endurance under fire. Emotion: dread.", dem=True, chuyen="fade:0.5", combat=True),
        K("UC", "tu", "Đá rơi cộp cộp / lên khiên. / Em đếm được / hai mươi viên… / rồi chuyển sang đếm sao / cho đỡ sợ.",
          "Medium close, 85mm, night: Anh Tư crouches under his rattan shield beside Mít, flinching at each thud and whispering, then looks up at the stars between the shields with a faint smile.",
          "thuds on rattan, crickets between the thuds", "Anh Tư looking up at the stars between the shields",
          "Function: Comic relief in fear. Emotion: nervous calm.", dem=True),
        K("UT", "narr", "Ngày thứ 42, / ụ đất / đã cao bằng mặt thành. / Thành Ung Châu / thất thủ.",
          ["Wide, 24mm, dawn: the earth ramp now reaches the crenellations; soldiers climb up through smoke and dust.",
           "Cut to. Crane rising: dawn on top of the wall, the Lý camp below, smoke rising from the town; no fighting visible."],
          "a deep drum, wind on the wall, low male choir", "dawn on top of the wall, the camp below",
          "Function: Climax. Emotion: exhausted triumph, no celebration of death."),
        K("TD", "lao", "Một thành tường cao, / hào sâu… / bốn mươi hai ngày. / Các ngài còn gọi họ / là nước nhỏ nữa không?",
          ["Medium close, 85mm, static: the old minister speaks very quietly without raising his eyes from his cup.",
           "Cut to. Wide, 24mm, high angle: both factions silent; nobody answers."],
          "rain on the roof, a very quiet voice, silence", "the silent hall in the rain",
          "Function: Aftermath on the Song side. Emotion: sober respect.", label=B),
        K("UT", "tu", "Bốn mươi hai ngày / gánh đất… / đứng trên tường rồi / mới thấy mình gánh / cả một quả đồi. / Giờ thì về giữ nhà.",
          "Medium, 50mm, dawn: Anh Tư stands exhausted on top of the wall, looks down the long ramp, then at the camera with a faint proud smile; Mít sits on the parapet behind him.",
          "wind, the bamboo flute motif", "Anh Tư on the wall at dawn",
          "Function: Ending and hook. Emotion: tired pride.", chuyen="fadeblack:0.5"),
    ])

EPS["c4"] = dict(
    hook="Lần này / họ đem đại quân… / còn mình có tre", end="Follow để xem / Đêm quân Tống vượt sông →",
    era="1076, the Như Nguyệt river line",
    mach=["**Mở ở triều Tống (mùa đông xám):** phe chủ chiến thắng thế, \"lần này đem đại quân, có ngựa, có thuyền\"; phe chủ hòa nhắc: \"đại quân thì cần lương, đường xuống phương Nam xa lắm\".",
          "**Phía Lý:** đắp lũy, cắm tre bên sông Như Nguyệt; cai đội \"thưa một gang là giặc lách qua\"; tay Anh Tư phồng như bánh bao; Lý Kế Nguyên chặn thủy quân Tống ngoài biển (quay chậm).",
          "**Đại quân đến và dừng lại** (quay chậm, tele); quan quân Tống bên bờ bắc: \"thuyền của ta vẫn chưa tới\"; kết: hai bên nhìn nhau qua sông, \"cả hai cùng… chờ\"."],
    mo_ta="Năm 1076, triều Tống quyết đem đại quân đánh thẳng Thăng Long. Lý Thường Kiệt chọn sông Như Nguyệt (một khúc sông Cầu) làm phòng tuyến 🎋 Quân dân đắp lũy, cắm tre nhiều lớp; Lý Kế Nguyên chặn thủy quân Tống ngoài biển. Đầu năm 1077 đại quân đến… rồi dừng lại.",
    clips=[
        K("TX", "chien", "Lần này / không đánh nhỏ nữa. / Đem đại quân, / có ngựa, có thuyền, / đánh thẳng Thăng Long!",
          ["Medium, 50mm, low angle: the war-party minister stands at the head of the map table, chin raised, sweeping his hand from north to south across the map; the red-robed men straighten with pride.",
           "Cut to. Medium close, 85mm: across the table the peace-party minister bows his head."],
          "a heavy palace gong, a hand sweeping across paper, war drums starting far away", "the peace-party minister bowing his head",
          "Function: Escalation. Emotion: triumph on one side, silence on the other.", label="Biện Kinh · năm 1076 · dựng lại"),
        K("TX", "hoa", "Đại quân thì cần lương. / Lương thì phải chở. / Đường xuống phương Nam… / xa lắm đấy.",
          ["Medium close, 85mm: the peace-party minister, still bowed, speaks quietly, tracing with one finger a long road on the map from north to south.",
           "Cut to. Close, 100mm macro: his finger stops at a river near the southern edge of the map."],
          "a finger sliding on paper, wind at the doors", "his finger stopped at the river on the map",
          "Function: Foreshadowing: supply will decide the war. Emotion: weary warning."),
        K("NX", "narr", "Còn Lý Thường Kiệt / chọn sông Như Nguyệt / làm phòng tuyến, / chặn đường / xuống Thăng Long.",
          ["Aerial, 24mm, golden haze: the river winding through the green plain; along the south bank thousands of men and women raise a long earth rampart.",
           "Cut to. Telephoto, 300mm: a row of sharpened bamboo stakes being hammered in, one after another, dust hanging in the light."],
          "thousands of mallets in rhythm, a work chant, low strings", "the rampart and stakes along the empty river",
          "Function: The answer from the Lý side. Emotion: calm resolve.", label="Sông Như Nguyệt · năm 1076", geo=True),
        K("NB", "cai", "Tư, Mít! / Cắm dày vào! / Thưa một gang / là giặc lách qua được. / Tre đâu, / chặt thêm tre!",
          ["Medium, 50mm: on the rampart the squad leader walks along a row of sharpened bamboo stakes, kicks one that stands too far from the next and barks at Anh Tư and Mít.",
           "Cut to. Medium, 50mm: Anh Tư and Mít hurry past with a bundle of bamboo on their shoulders."],
          "a kick on bamboo, a bark, hurried feet", "Anh Tư and Mít hurrying with bamboo",
          "Function: Work and discipline. Emotion: urgency."),
        K("NB", "tu", "Em chặt tre / cả buổi sáng, / tay phồng như bánh bao. / Tre làng em / chắc trọc hết rồi.",
          "Medium close, 85mm: Anh Tư sits on the rampart and shows his blistered palms to the camera with a pained mild smile while Mít blows on his own hands; only Anh Tư speaks.",
          "mallets in the distance, wind in bamboo", "Anh Tư showing his palms",
          "Function: Comic relief. Emotion: tired humor."),
        K("BI", "narr", "Ngoài biển, / Lý Kế Nguyên / chặn thủy quân Tống, / để quân bộ của giặc / không có thuyền / qua sông.",
          ["Wide, 24mm: a line of Lý war boats rows hard into grey waves toward a fleet of big Song ships with matting sails; Lý Kế Nguyên is only a far figure at a stern.",
           "Cut to. Medium, 50mm: spray bursts over a Lý bow; in the distance the big Song ships turn away."],
          "wind, waves, drums, oars", "the Song ships turning away",
          "Function: The hidden key, no boats for the Song. Emotion: driving energy.", chuyen="fade:0.5"),
        K("NS", "narr", "Đầu năm 1077, / đại quân Tống / kéo đến bờ bắc… / rồi dừng lại / trước dòng sông.",
          ["Telephoto, 400mm, compressed: column after column of Song soldiers in red-brown padded coats pours across the plain toward the river in golden dust, wide-brimmed hats bobbing.",
           "Cut to. Wide, 24mm, from behind the bamboo stakes on the south rampart: across the river the front rank halts at the water's edge and spreads along the bank as far as the eye can see."],
          "marching like thunder, then it stops; wind over the water", "the Song army halted along the far bank",
          "Function: The great army meets the river. Emotion: the huge advance frozen.", geo=True),
        K("TL", "qt", "Bờ bên kia / toàn lũy đất, cọc tre. / Còn thuyền của ta… / vẫn chưa tới.",
          ["Medium, 50mm, golden daylight at the open flap of the command tent: the Song staff officer lowers the hand shading his eyes from the river and speaks flatly to two aides.",
           "Cut to. Telephoto, 300mm, his point of view: the Lý rampart across the river, rows of bamboo stakes, not a single boat on the water."],
          "canvas flapping, wind, a flat voice", "the Lý rampart across the empty river",
          "Function: The Song problem from inside. Emotion: frustration.", dem=False, label="Bờ bắc · trại Tống"),
        K("NB", "tu", "Bên kia trại giặc / san sát như cái chợ. / Bên này / tụi em nấp sau lũy / như nấp sau quầy hàng.",
          "Medium, 50mm: Anh Tư peeks over the rampart at the vast camp spreading across the far bank, ducks back down beside Mít and speaks to the camera with a mild grin; only Anh Tư speaks.",
          "a distant camp din across the water, wind in bamboo", "Anh Tư crouched behind the rampart",
          "Function: Comic relief. Emotion: nervous humor."),
        K("NB", "cai", "Không ai / được bơi sang / khiêu khích! / Giữ lũy. / Muốn qua sông / thì để nó tự tìm cách.",
          "Medium, 50mm: the squad leader grabs a young soldier who is pulling off his jacket to swim across, pushes him back behind the stakes and gives the order to the whole row.",
          "a scuffle of feet, a firm voice", "the squad leader facing the row of soldiers",
          "Function: The strategy in one order: make the enemy come. Emotion: firmness."),
        K("NB", "tu", "Hai bên / nhìn nhau qua sông. / Ai sang trước / người ấy thiệt. / Thế là cả hai / cùng… chờ.",
          "Wide, 35mm, dusk: Anh Tư and Mít sit on the rampart, chins on their arms, staring across the river; on the far bank tiny figures sit staring back; Anh Tư turns his head to the camera and speaks slowly.",
          "evening insects, the river, the bamboo flute motif", "the two banks facing each other at dusk",
          "Function: Ending and hook. Emotion: suspense.", chuyen="fadeblack:0.5"),
    ])

EPS["c7"] = dict(
    hook="Đá to bằng cái nồi / bay qua sông / suốt ngày đêm", end="Follow để xem / Nam quốc sơn hà →",
    era="early 1077, the Song crossing of the Như Nguyệt",
    mach=["**Mở bằng máy bắn đá kéo tay bên Tống** (đêm, quay chậm); Anh Tư: \"nghe như trời đang ném cả cái bếp\".",
          "**Lều chỉ huy Tống:** \"thuyền không tới thì ta kết bè, đêm nay vượt sông\"; quân Tống vượt sông, phá mấy lớp rào; cai đội \"khiên lên trước, giáo theo sau\"; Anh Tư \"lùi mà không vỡ mới là giỏi\"; Lý Thường Kiệt đánh hai bên sườn (không lên hình), dồn giặc về bè.",
          "**Triều Tống:** tin \"đã qua sông nhưng không giữ được bờ nam\"; phe chủ chiến \"qua được một lần thì qua được lần nữa\". **Kết:** Anh Tư cắm lại gấp đôi tre: \"muốn qua lần nữa thì… mời\"."],
    mo_ta="Quân Tống ném đá sang suốt ngày đêm, rồi một đêm kết bè vượt sông Như Nguyệt, phá được mấy lớp rào… Quân Lý lùi có hàng lối, rồi đánh hai bên sườn, dồn giặc về bè trước khi trời sáng 🌙 Ở Biện Kinh, phe chủ chiến chỉ nói một câu: đánh tiếp!",
    clips=[
        K("TB", "narr", "Quân Tống / dựng máy bắn đá / bờ bắc, / ném đá sang lũy / suốt ngày đêm.",
          ["Wide, 24mm, night: dozens of Song soldiers haul on ropes and the arm of a wooden traction trebuchet whips up, its sling releasing a stone into the dark.",
           "Cut to. Medium, 50mm: the stone lands on the far rampart, earth and splinters of bamboo hanging in the torchlight."],
          "men grunting on ropes, the creak and whip of the arm, a distant crash", "earth and bamboo splinters hanging in the torchlight",
          "Function: Opening spectacle, pressure. Emotion: menace.", dem=True, label="Bờ bắc Như Nguyệt · đầu năm 1077"),
        K("NB", "tu", "Đá to bằng cái nồi / bay qua sông. / Em nấp sau lũy / mà nghe như trời / đang ném cả cái bếp.",
          "Medium close, 85mm, night: Anh Tư crouches behind the rampart beside Mít, flinching at each distant thud, and whispers to the camera with a nervous mild grin.",
          "distant thuds, falling earth, a nervous breath", "Anh Tư crouched beside Mít",
          "Function: Comic relief under fire. Emotion: nervous humor.", dem=True),
        K("TL", "qt", "Thuyền không tới / thì ta kết bè. / Đêm nay vượt sông. / Sáng ra / phải đứng ở bờ nam.",
          ["Medium, 50mm, night, inside the command tent by oil lamps: the Song staff officer slams his palm on the map table and gives the order to his aides.",
           "Cut to. Wide, 24mm, night, outside: soldiers lash logs and bamboo into rafts at the water's edge by shaded lanterns."],
          "a palm on wood, lamp hiss, ropes creaking on logs", "soldiers lashing rafts by shaded lanterns",
          "Function: The Song decision. Emotion: hard determination.", dem=True),
        K("NB", "narr", "Rồi một đêm, / quân Tống / lặng lẽ vượt sông / trên bè, / đánh thẳng vào lũy.",
          ["Wide, 24mm, from the south rampart, night: dark shapes of rafts packed with Song soldiers glide out of the mist toward the bank.",
           "Cut to. Close, 85mm: a Lý sentry's eyes widen behind a bamboo stake; he raises a horn to his lips."],
          "water lapping, silence, then one horn blast", "the sentry blowing the horn",
          "Function: The attack begins. Emotion: dread.", dem=True, geo=True, chuyen="fade:0.5"),
        K("NB", "cai", "Giặc lên bờ rồi! / Giữ hàng rào! / Khiên lên trước, / giáo theo sau! / Không ai được lùi!",
          ["Medium, 50mm, handheld, night: the squad leader runs along the rampart shouting orders; soldiers lock rattan shields behind the bamboo fence, spears lowered over the top.",
           "Cut to. Wide, 24mm: torches flare one after another along the whole rampart."],
          "shouted orders, shields knocking together, torches catching", "torches along the whole rampart",
          "Function: The defense. Emotion: urgency.", dem=True),
        K("NB", "narr", "Quân Tống / phá được mấy lớp rào, / tràn qua lũy. / Quân Lý / phải lùi lại một đoạn.",
          ["Wide, 24mm, night: Song soldiers in padded coats pull down bamboo fences with ropes and hooks and push through the gap behind shields; the Lý shield lines step back in order.",
           "Cut to. Medium, 50mm: sparks and dust hang in the torchlight over two shield lines pressing against each other, 4 to 6 men in frame."],
          "bamboo cracking, ropes straining, shields grinding, deep drums", "the two shield lines pressing in the torchlight",
          "Function: The line breaks. Emotion: shock.", dem=True, combat=True),
        K("NB", "tu", "Lùi! Lùi! / Không phải chạy, / là lùi có hàng lối. / Lùi mà không vỡ / mới là giỏi.",
          "Medium, 50mm, handheld, night: Anh Tư steps back in line with his shield raised beside Mít, whispering to Mít between breaths, eyes on the front.",
          "heavy breathing, shields knocking, steps in rhythm", "Anh Tư and Mít stepping back in line",
          "Function: Discipline seen from inside. Emotion: fear held in check.", dem=True),
        K("NB", "narr", "Lý Thường Kiệt / tung quân đánh / vào hai bên sườn. / Quân Tống bị dồn / ra sát bờ sông, / phải rút về bờ bắc.",
          ["Wide, 24mm, night: from both ends of the rampart columns of Lý soldiers with torches pour in from the sides; the Song shield line bends back toward the river.",
           "Cut to. Wide, 35mm, before dawn: Song soldiers climb back onto the rafts and push off into the mist."],
          "drums from both sides, running feet, then oars in the mist", "the rafts pushing off into the mist",
          "Function: The counterattack. Emotion: relief. General Lý Thường Kiệt does not appear.", dem=True, combat=True),
        K("TT", "msg", "Bẩm! / Quân ta đã qua sông… / nhưng không giữ được / bờ nam, / phải rút về!",
          "Medium wide, 35mm: a messenger kneels at the door and reports; at the table the war-party minister half rises, and the young official exchanges a look with him.",
          "a door, panting, a chair scraping", "the war-party minister half risen",
          "Function: The news in the court. Emotion: frustration.", label=B),
        K("TT", "chien", "Qua được một lần / thì qua được lần nữa! / Bảo họ / đánh tiếp!",
          ["Medium, 50mm: the war-party minister slams his fist on the map and shouts the order toward the door.",
           "Cut to. Medium close, 85mm: the old minister at the far end closes his eyes."],
          "a fist on wood, a shout echoing in the hall", "the old minister closing his eyes",
          "Function: Pride over reality. Emotion: stubborn anger."),
        K("NB", "tu", "Đêm qua / giặc nhổ mười cây tre, / sáng nay em cắm hai mươi. / Bên kia / muốn qua lần nữa / thì… mời.",
          "Medium, 50mm, morning mist: Anh Tư hammers a new bamboo stake into the rampart with a wooden mallet, then looks across the river and at the camera with a tired, stubborn smile; Mít carries more stakes behind him.",
          "a wooden mallet on bamboo, birds, the river", "Anh Tư beside the new stake",
          "Function: Ending and hook. Emotion: tired defiance.", chuyen="fadeblack:0.5"),
    ])

EPS["c8"] = dict(
    hook="Bài thơ / vang lên giữa đêm / bên sông Như Nguyệt", end="Follow để xem / Đêm vượt sông tập kích →",
    era="early 1077, nights on the Như Nguyệt",
    mach=["**Mở bằng Anh Tư trên lũy ban đêm** (\"người ta đồn trong đền có tiếng đọc thơ\"); theo truyền tụng (mức C), bài Nam quốc sơn hà vang lên từ đền bên sông; nguyên văn bốn câu và lời giảng nghĩa.",
          "**Bên kia sông:** một người lính Tống già bên đống lửa: \"đêm nào ta cũng nhớ nhà\" (nhân đạo, không giễu). **Triều Tống:** lão thần nhắc lại ba đường: \"họ không giữ thành, không xin hàng, không chạy lên núi; họ đứng ở bờ sông và không lùi\".",
          "**Kết:** Anh Tư lẩm nhẩm Nam quốc sơn hà khi cắm tre… rồi quên câu sau."],
    mo_ta="Tương truyền, giữa lúc giằng co trên sông Như Nguyệt, trong đền thờ bên sông vang lên bài thơ \"Nam quốc sơn hà Nam đế cư…\" 🇻🇳 Bên kia sông, người lính Tống già chỉ nhớ nhà. Ở Biện Kinh, lão thần nói: họ không giữ thành, không xin hàng, không chạy lên núi.",
    clips=[
        K("NB", "tu", "Đêm nay / quân mình đang mỏi. / Người ta đồn / trong đền bên sông / có tiếng đọc thơ. / Em đi nghe thử.",
          "Medium, 50mm, night: on the dark rampart Anh Tư whispers to Mít, nods toward a faint candlelight behind them, then the two slip away down the back of the rampart.",
          "crickets, the river, a faint bell far away", "Anh Tư and Mít slipping away toward the candlelight",
          "Function: Quiet opening, curiosity. Emotion: weariness and hope.", dem=True, label="Lũy Như Nguyệt · đêm"),
        K("DT", "narr", "Tương truyền, / giữa lúc giằng co, / trong đền thờ / Trương Hống, Trương Hát / bên sông, / vang lên tiếng đọc thơ.",
          ["Wide, 24mm, night: the small temple on the river bank, incense smoke drifting out of the open doors in candlelight, soldiers kneeling outside one by one.",
           "Cut to. Close, 100mm macro: a candle flame bending in a breath of wind."],
          "crickets, a temple bell, a breath of wind", "the candle flame bending",
          "Function: The legend begins (told as legend). Emotion: awe."),
        K("DT", "than", "Nam quốc sơn hà / Nam đế cư. / Tiệt nhiên định phận / tại thiên thư.",
          "Slow push-in, 35mm, night: from behind the kneeling soldiers toward the open temple doors and the glowing altar; nobody on screen moves their lips.",
          "the chanting voice, a low male choir under it, the temple bell", "the glowing altar through the open doors",
          "Function: The poem, part one. Emotion: sacred awe."),
        K("DT", "than", "Như hà nghịch lỗ / lai xâm phạm? / Nhữ đẳng hành khan / thủ bại hư.",
          "Medium close, 85mm, night: the faces of the kneeling soldiers in candlelight, an old soldier closing his eyes, a young one lifting his chin; nobody on screen moves their lips.",
          "the chanting voice, the choir rising, then silence", "the young soldier lifting his chin",
          "Function: The poem, part two. Emotion: resolve."),
        K("DT", "narr", "Nghĩa là: / sông núi nước Nam / vua Nam ở, / sách trời đã định. / Giặc nào xâm phạm / sẽ chuốc lấy bại vong.",
          ["Aerial, 24mm, night: from the temple roof out over the rampart lined with torches and the dark river.",
           "Cut to. Wide: the dark mass of the Song camp on the far bank, a few small fires."],
          "the river, the bamboo flute motif, low strings", "the two banks at night, torches and small fires",
          "Function: Meaning of the poem. Emotion: pride."),
        K("DT", "tu", "Tao không biết chữ Hán… / nhưng nghe đến đâu / nổi da gà đến đó. / Mày nhìn tay tao này.",
          "Medium close, 85mm, night: Anh Tư, kneeling, whispers to Mít and holds out his forearm, then rubs it; Mít shows his own arm; candlelight on their faces; only Anh Tư speaks.",
          "crickets, a whisper, the bell fading", "Anh Tư and Mít comparing their arms",
          "Function: Human reaction with light humor. Emotion: goosebumps."),
        K("TN", "lt", "Bên kia sông / đêm nào cũng có tiếng. / Còn ta… / đêm nào cũng nhớ nhà.",
          ["Medium, 50mm, night: by a small cooking fire the old Song soldier warms his hands and speaks quietly to the young soldier next to him, looking across the river.",
           "Cut to. Close, 85mm: the young soldier pulls his padded coat tighter and stares into the fire."],
          "a crackling fire, crickets, distant coughing", "the young Song soldier staring into the fire",
          "Function: The enemy as tired human beings. Emotion: homesickness, shown with respect.", label="Bờ bắc · trại Tống"),
        K("TD", "lao", "Họ không giữ thành, / không xin hàng, / không chạy lên núi. / Họ đứng ở bờ sông… / và không lùi.",
          ["Medium close, 85mm, static: the old minister speaks to the half-empty hall, slowly turning his cold teacup.",
           "Cut to. Medium, 50mm: the young official, who once mocked the three ways, lowers his eyes."],
          "rain on the roof, a cup turned on wood, silence", "the young official lowering his eyes",
          "Function: Callback to the three ways. Emotion: sober understanding.", label=B),
        K("NB", "narr", "Bài thơ / được gọi là / bản tuyên ngôn độc lập / đầu tiên. / Còn ai là tác giả, / sử học vẫn còn bàn.",
          "Wide, 24mm, dawn: mist lifting off the river, the rampart and its bamboo stakes emerging, soldiers standing up along it.",
          "birds at dawn, the river, the bamboo flute motif", "the rampart emerging from the mist",
          "Function: Context and honesty about sources. Emotion: calm pride.", dem=False, chuyen="fade:0.5"),
        K("NB", "tu", "Từ hôm ấy, / mỗi lần cắm tre / em lại lẩm nhẩm: / Nam quốc sơn hà… / rồi quên mất câu sau.",
          "Medium, 50mm, morning: Anh Tư hammers a stake, murmuring to himself, stops, frowns trying to remember, then shrugs at the camera with a sheepish smile; Mít rolls his eyes behind him.",
          "a mallet on bamboo, a murmur, birds", "Anh Tư shrugging sheepishly",
          "Function: Ending with light humor. Emotion: warmth.", chuyen="fadeblack:0.5"),
    ])

EPS["c9"] = dict(
    hook="Đánh không qua được / rút thì mất mặt… / họ phải làm sao?", end="Follow để xem / tập cuối: Giảng hòa →",
    era="early 1077, the night raid across the Như Nguyệt",
    mach=["**Mở ở triều Tống (chiều mưa):** quan đọc tấu \"lương chỉ còn ít ngày, thuyền chưa tới, trong trại đã có dịch\"; bờ bắc khói bếp thưa dần; Anh Tư thương bên kia: \"hồi ở Ung Châu tao cũng đói thế\".",
          "**Đêm tập kích:** cai đội báo Thái úy đích thân dẫn quân; Anh Tư \"tim em đập to quá\"; vượt sông, đánh vào trại Triệu Tiết, kho cỏ cháy, ngựa sổng (quay chậm, không có cảnh chết); Anh Tư suýt bắt ngựa về cày; cai đội \"không lấy ngựa, không lấy đồ\".",
          "**Triều Tống:** phe chủ chiến ngồi sụp xuống: \"đánh không qua được, rút về thì mất mặt, các ngài bảo ta phải làm sao?\"."],
    mo_ta="Bờ bắc, trại Tống ngày một im lặng: thuyền không tới, lương cạn, bệnh dịch lan. Một đêm, Lý Thường Kiệt đích thân dẫn quân vượt sông đánh vào trại giặc 🔥 Ở Biện Kinh, phe chủ chiến lần đầu hỏi: giờ ta phải làm sao? Anh Tư thì suýt bắt một con ngựa sổng về cày ruộng.",
    clips=[
        K("TD", "tau", "Bẩm, lương ở bờ bắc / chỉ còn ít ngày. / Thuyền vẫn chưa tới. / Trong trại / đã có dịch.",
          ["Medium wide, 35mm, slow push-in: an official reads from an unrolled report (only blurred marks), his hands trembling; nobody moves.",
           "Cut to. Medium, 50mm: the war-party minister grips the edge of the table."],
          "rain on the roof, the rustle of the report, a trembling voice", "the war-party minister gripping the table",
          "Function: Opening with the Song crisis. Emotion: dread.", label="Biện Kinh · đầu năm 1077 · dựng lại"),
        K("TB", "narr", "Bờ bắc, / trại Tống / ngày một im lặng. / Khói bếp thưa dần, / tiếng ho / thì dày thêm.",
          ["Telephoto, 300mm, hazy grey daylight: thin smoke from only a few cooking fires among the rows of grey tents.",
           "Cut to. Medium, 50mm: tired Song soldiers wrapped in padded coats sit by a cold fire, one coughing into his sleeve."],
          "wind, coughing, a horse snorting, low strings", "tired Song soldiers by a cold fire",
          "Function: The enemy's suffering, shown with respect. Emotion: pity."),
        K("NB", "tu", "Mày thấy không, / khói bếp bên kia / mỗi ngày một ít. / Hồi ở Ung Châu / tao cũng đói thế.",
          "Medium, 50mm: Anh Tư points across the river with his chin, speaking quietly to Mít without a smile; Mít looks and nods slowly.",
          "wind in bamboo, the river", "Mít nodding slowly", "Function: Empathy across the river. Emotion: quiet pity."),
        K("NB", "cai", "Đêm nay / Thái úy đích thân / dẫn quân vượt sông / đánh vào trại giặc. / Đội mình đi theo.",
          "Medium close, 85mm, night: the squad leader crouches before his men behind the rampart and speaks in a low voice; Anh Tư and Mít listen, faces lit by a shaded lantern.",
          "a low voice, a lantern shutter, crickets", "Anh Tư and Mít listening by the lantern",
          "Function: The plan. Emotion: tension.", dem=True, chuyen="fade:0.5"),
        K("VS", "tu", "Đi đánh đêm / phải im lặng. / Mà tim em / đập to quá… / chắc bên kia / nghe thấy mất.",
          "Close, 85mm, night: in the small boat Anh Tư, pressed against Mít, puts a hand on his chest and whispers to the camera; dark water, cloth-wrapped oars dipping.",
          "muffled oars, a heartbeat-like drum", "Anh Tư with his hand on his chest",
          "Function: Comic relief in tension. Emotion: nervous."),
        K("VS", "narr", "Quân Lý / vượt sông trong đêm, / đánh thẳng vào trại / của Triệu Tiết / khi quân Tống / còn chưa kịp dậy.",
          ["Wide, 24mm, night: dozens of dark boats slide out of the mist onto the north bank; soldiers climb out silently.",
           "Cut to. Medium, 50mm: the first torches flare at the edge of the sleeping Song camp."],
          "boats grinding on mud, silence, then a torch catching", "torches flaring at the edge of the camp",
          "Function: The raid begins. Emotion: suspense."),
        K("TB", "narr", "Trại giặc rối loạn. / Lửa cháy kho cỏ, / ngựa sổng chuồng, / quân Tống chạy ra / mà không biết / giặc ở đâu.",
          ["Wide, 24mm, night: a hay store bursts into flame, sparks and embers hanging in the air; loose horses gallop between the tents.",
           "Cut to. Medium, 50mm: Song soldiers stumble out of tents half dressed, looking around in confusion; nobody is hurt on screen."],
          "fire roaring, horses neighing, shouts, war drums", "confused Song soldiers in the firelight",
          "Function: Chaos in the camp. Emotion: spectacle without cruelty.", dem=True, combat=True),
        K("TB", "tu", "Ngựa sổng / chạy qua mặt em. / Em định bắt / một con về cày ruộng… / cai đội lườm, / em buông.",
          "Medium, 50mm, handheld, night: a loose horse gallops past; Anh Tư grabs its halter for a second, sees something off-screen, lets go at once and speaks to the camera sheepishly; Mít pulls him along.",
          "hooves, fire crackling, a sheepish laugh", "Anh Tư letting go of the halter",
          "Function: Comic relief. Emotion: sheepish humor.", dem=True),
        K("TB", "cai", "Đánh xong rút ngay! / Không lấy ngựa, / không lấy đồ! / Lấy được bao nhiêu / lo sợ của giặc / là đủ.",
          "Medium, 50mm, night: by the burning hay store the squad leader waves his men back toward the river and gives the order sharply.",
          "fire, a sharp order, running feet toward the water", "the squad leader waving his men back",
          "Function: Discipline, the goal is fear not loot. Emotion: firmness.", dem=True),
        K("TD", "chien", "Đánh thì không qua được. / Rút về… / thì mất mặt triều đình. / Các ngài bảo ta / phải làm sao?",
          ["Medium, 50mm: the war-party minister, who once stood so proudly, slowly sits down on his heels and speaks, his fist opening on the map.",
           "Cut to. Wide, 24mm, high angle: nobody on either side answers."],
          "rain on the roof, a heavy breath, silence", "the silent hall, nobody answering",
          "Function: The Song dilemma at its peak. Emotion: defeat, shown with respect.", label=B),
        K("NB", "tu", "Bên kia đánh không được, / rút thì ngại. / Em mà là họ… / em cũng khó xử. / Mai xem Thái úy / mở đường nào.",
          "Medium, 50mm, dawn: back on the rampart, smoke still rising across the river, Anh Tư sits down heavily beside Mít and speaks to the camera, thoughtful.",
          "birds at dawn, distant smoke, the bamboo flute motif", "Anh Tư and Mít on the rampart, smoke across the river",
          "Function: Ending and hook to the finale. Emotion: thoughtful.", chuyen="fadeblack:0.5"),
    ])

EPS["c10"] = dict(
    hook="Đang thắng thế / mà xin hòa?", end="Hết loạt Như Nguyệt / Cảm ơn cả nhà!",
    era="spring 1077 to 1079, the peace",
    mach=["**Mở bằng con thuyền sứ giả** qua sông trong sương (quay chậm); Anh Tư ngạc nhiên \"đang thắng thế mà xin hòa?\"; cai đội: \"mở cho nó một con đường\".",
          "**Triều Tống lần cuối:** lão thần \"người biết thắng như thế mới đáng sợ\"; phe chủ chiến \"thần biết ăn nói sao với thiên hạ?\"; phe chủ hòa đặt tay lên vai: \"cứ nói thật: ta đã đưa được quân về nhà\". Hai phe lần đầu không giận nhau.",
          "**Kết loạt:** quân Tống rút (quay chậm, tele); Anh Tư \"về nhà đi các bác\"; Quảng Nguyên đòi lại bằng đi sứ, năm 1079; Anh Tư đặt tay lên một cây cọc tre cũ: \"gần nghìn năm trước, ở đây có hàng cọc tre\"."],
    mo_ta="Mùa xuân 1077, đang thắng thế, Lý Thường Kiệt lại chủ động sai người sang xin giảng hòa 🤝 Ở Biện Kinh, hai phe cãi nhau suốt hai năm lần đầu ngồi lặng cạnh nhau. Quân Tống rút về; Quảng Nguyên thì nhà Lý kiên trì đòi lại bằng đi sứ. Tập cuối loạt Như Nguyệt 1077.",
    ghim="Cảm ơn cả nhà đã theo loạt Như Nguyệt 🙏 Bạn muốn Anh Tư đi tiếp trận nào? Bình luận nhé 👇",
    clips=[
        K("GH", "narr", "Mùa xuân 1077, / Lý Thường Kiệt / sai người / sang trại Tống / xin giảng hòa.",
          ["Wide, 24mm, misty spring morning: a small Lý boat with two envoys in dark robes pushes off from the south bank.",
           "Cut to. Telephoto, 300mm: the boat crossing the mist toward the silent Song camp."],
          "soft water, a single oar, birds, low strings", "the boat disappearing into the mist",
          "Function: The unexpected move. Emotion: quiet surprise.", label="Như Nguyệt · mùa xuân 1077"),
        K("GH", "tu", "Đang thắng thế / mà xin hòa? / Ở làng em / thắng ván cờ / là bắt người thua / khao một chầu.",
          "Medium, 50mm: on the rampart Anh Tư turns to Mít, puzzled, and speaks with a mild frown, gesturing toward the boat.",
          "birds, the river", "Anh Tư gesturing toward the boat", "Function: The question the viewer has. Emotion: puzzled humor."),
        K("GH", "cai", "Mày ngốc lắm! / Giặc thua / mà không có đường về / thì nó liều. / Mở cho nó / một con đường.",
          ["Medium, 50mm: the squad leader flicks Anh Tư's ear lightly and speaks firmly, pointing at the river.",
           "Cut to. Close, 85mm: Anh Tư rubs his ear and looks back at the boat, thinking."],
          "a light flick, a firm voice, the river", "Anh Tư looking at the boat, thinking",
          "Function: The strategy explained. Emotion: wisdom with a smile."),
        K("TD", "lao", "Họ đang thắng / mà mở cho ta / một con đường về. / Người biết thắng như thế… / mới đáng sợ.",
          ["Medium close, 85mm, static, dim evening light: the old minister holds a letter (only blurred marks) and speaks very quietly.",
           "Cut to. Medium, 50mm: the war-party minister and the peace-party minister look at each other across the map, for the first time without anger."],
          "evening rain, paper unfolding, a very quiet voice", "the two ministers looking at each other across the map",
          "Function: The Song side understands. Emotion: respect.", label=B),
        K("TD", "chien", "Rút về thế này… / thần biết ăn nói sao / với thiên hạ?",
          "Medium close, 85mm: the war-party minister, sitting, speaks low, his voice cracking, looking toward the throne far behind the curtain, where the emperor sits as a small blurred figure.",
          "rain, a cracking voice, silence", "the war-party minister looking toward the blurred throne",
          "Function: Pride at its end. Emotion: shame, shown with respect."),
        K("TD", "hoa", "Cứ nói thật: / ta đã đưa được / quân về nhà. / Thế là đủ.",
          ["Medium, 50mm: the peace-party minister places a hand on the war-party minister's shoulder and speaks gently.",
           "Cut to. Wide, 24mm, high angle: the long hall, the two men side by side at the map, the light fading."],
          "rain easing, a gentle voice, one distant bell", "the two ministers side by side, the light fading",
          "Function: Resolution of the court conflict. Emotion: humane closure."),
        K("NS", "narr", "Quân Tống nhổ trại, / rút lên phía bắc. / Thăng Long vẫn yên. / Quân Tống / không qua được sông.",
          ["Telephoto, 400mm, golden dusty light: long lines of Song soldiers in padded coats walk away north across the plain, carts creaking, dust hanging in the air.",
           "Cut to. Wide, 24mm: the empty north bank, trampled earth, a lone trebuchet frame left standing."],
          "carts creaking, slow footsteps fading, wind", "the empty north bank and the lone trebuchet frame",
          "Function: The outcome. Emotion: quiet victory, no gloating.", chuyen="fade:0.5"),
        K("GH", "tu", "Nhìn họ đi / mà thấy… / cũng mệt như mình. / Về nhà đi các bác, / ở nhà có người chờ.",
          "Medium close, 85mm: Anh Tư on the rampart watches the far bank empty out, speaks softly, then raises a hand in a small, quiet wave; Mít beside him.",
          "wind, the bamboo flute motif", "Anh Tư raising his hand in a quiet wave",
          "Function: Humanity toward the enemy. Emotion: tenderness."),
        K("SU", "narr", "Nhưng quân Tống / vẫn giữ Quảng Nguyên. / Nhà Lý kiên trì / đòi lại bằng đi sứ. / Năm 1079, / Tống trả đất.",
          ["Wide, 24mm: a small embassy of Lý envoys in dark robes rides north along the mountain road in golden light.",
           "Cut to. Wide, 24mm: the same road in another season, the envoys riding back south, mist in the hills."],
          "hooves on stone, wind, the bamboo flute motif", "the envoys riding back south in the mist",
          "Function: The long diplomatic tail. Emotion: patience."),
        K("GH", "tu", "Đánh thì mấy tháng, / đòi đất / thì mấy năm. / Ông cha mình / kiên nhẫn thật / các bác ạ.",
          "Medium, 50mm: Anh Tư sits on the rampart beside Mít and speaks to the camera with a warm, admiring smile.",
          "birds, the river", "Anh Tư smiling at the camera", "Function: The lesson, lightly. Emotion: admiration."),
        K("NB", "tu", "Sông Như Nguyệt / giờ hiền khô. / Ai qua sông Cầu / thì nhớ: / gần nghìn năm trước, / ở đây có hàng cọc tre.",
          "Medium, 50mm, sunset: Anh Tư sits on the rampart beside a single old bamboo stake, rests his hand on it, looks at the calm river and then at the camera with a warm faint smile.",
          "the calm river, the bamboo flute motif closing", "Anh Tư's hand on the old bamboo stake, the calm river at sunset",
          "Function: Ending of the series. Emotion: warmth and pride.", chuyen="fadeblack:0.5"),
    ])


# ═════════════ LỊCH 10 NGÀY (03/12): 10 tập chính 6–8 clip (50–80 giây), đăng 19h ═════════════
# Mỗi tập lấy clip từ bản đầy đủ ở trên (nguồn, số thứ tự, các trường sửa lại) hoặc clip viết mới bằng K(...).
# Bản đầy đủ giữ nguyên trong EPS[...]["clips_day_du"] để dùng lại khi cần.
TEN = {"c1": "Ngồi yên đợi giặc?", "c2": "Khâm Châu, Liêm Châu", "c3": "42 ngày vây Ung Châu",
       "c4": "Ba mặt giáp công", "c5": "Thủy chiến Đông Kênh", "c6": "Chi Lăng, / đường đến sông",
       "c7": "Đêm quân Tống vượt sông", "c8": "Nam quốc sơn hà", "c9": "Đêm vượt sông tập kích", "c10": "tập cuối: Giảng hòa"}


def _ghim(k):
    so = int(k[1:])
    if so == 10:
        return "Cảm ơn cả nhà đã theo loạt Như Nguyệt 🙏 Bạn muốn Anh Tư đi tiếp trận nào? Bình luận nhé 👇"
    nho, lon = NG.EPS[f"n{so + 1}"]["title"], NG.EPS[f"c{so + 1}"]["title"]
    return f"12h trưa mai: tập nhỏ \"{nho}\" · 19h tối mai: tập {so + 1} \"{lon}\" 👇"


NOI_DUNG = {
    # 03/12 tối: câu Anh Tư viết lại theo funny-reels + standup-script (Dựng → Cú đấm → Tag; callback "ăn vì lo").
    "c1": dict(chon=[("c1", 4, dict(text="Giao Chỉ nước nhỏ. / Biết tin thì đóng cửa, / giấu gạo, chạy lên núi. / Ta cứ thong thả mà đánh.",
                                    label="Biện Kinh · năm 1075 · dựng lại", fn="Function: Hook, the Song court calls Đại Việt small and predictable. Emotion: mockery.")),
                     K("TR", "tu", "Bên kia bảo / mình thấy giặc là chạy. / Đúng thế… chạy một mạch / sang nhà họ. / Nhanh đến mức / quên cả dép.",
                       "Medium, 50mm: in the camp Anh Tư nods seriously at the news, then points north across the whole horizon with a straight face; on the last words he glances down at his own bare feet, wiggles his toes and looks back at the camera, deadpan; only Anh Tư speaks.",
                       "camp voices, a whetstone, a soft plucked string", "Anh Tư looking at his bare feet",
                       "Function: Comic answer to the mockery (misdirection, tag on the bare feet). Emotion: deadpan confidence.", label="Thăng Long · năm 1075"),
                     ("c1", 6, dict(label="Điện triều Lý · năm 1075")),
                     K("TR", "tu", "Ông bà dạy: tránh. / Cha em dạy: nấp. / Thái úy dạy: / sang tận nhà nó / mà ngồi. / Em nghe Thái úy.",
                       "Medium, 50mm: Anh Tư sits on a log and counts on his fingers, one, two, then pauses at three with raised eyebrows; on the last words he stands, turns the log to face north and sits down again with folded arms, deadpan to the camera; only Anh Tư speaks.",
                       "camp noise, a drum roll starting far away", "Anh Tư sitting with folded arms facing north",
                       "Function: The strategy in a soldier's words (rule of three). Emotion: deadpan humor."),
                     ("c1", 9, {}),
                     K("SB", "tu", "Lương mười ngày. / Ngày đầu, em ăn vì đói. / Ngày hai, em ăn vì lo. / Ngày ba… / em lo vì hết ăn.",
                       "Medium, 50mm, on the rocking boat: Anh Tư counts the days on his fingers, then opens his cloth rice pouch, finds it empty, shakes it upside down, and looks at the camera with quiet worry; only Anh Tư speaks.",
                       "waves, creaking oars, wind", "Anh Tư holding the empty rice pouch",
                       "Function: Self-mockery at sea (escalation, plants the callback). Emotion: guilt, humor.", label="Trên biển · cuối năm 1075"),
                     K("SB", "tu", "Say sóng ba ngày. / Đàn cá bơi theo thuyền em / không bỏ bữa nào. / Em đi đánh giặc… / mà thành ra / nuôi cá.",
                       "Medium, 50mm, handheld on the rocking boat: Anh Tư, pale, leans on the side of the boat; in the clear water below a small school of fish swims alongside the boat; he looks down at them, then at the camera, weakly resigned; nothing disgusting is shown; only Anh Tư speaks.",
                       "waves, a weak groan, gulls", "the small school of fish swimming beside the boat",
                       "Function: Seasick gag (specific exaggeration). Emotion: misery, humor."),
                     K("SB", "tu", "Thấy đất liền rồi! / Em đói vì đói thật, / không phải vì lo. / Mai lên bờ… / nhớ mang dép.",
                       "Medium, 50mm, dawn on the boat: Anh Tư, pale but hopeful, sees the faint coastline on the horizon, his stomach growls, he puts a hand on it and smiles with relief; on the last words he glances down at his bare feet, then back at the camera, deadpan; only Anh Tư speaks.",
                       "dawn wind, waves, the bamboo flute motif", "Anh Tư with a hand on his stomach, the coast ahead",
                       "Function: Big closer, double callback (eating out of worry; the forgotten sandals). Emotion: hope, humor.")],
               mo_ta="Năm 1075, triều Tống bảo: Giao Chỉ nước nhỏ, biết tin thì đóng cửa, giấu gạo, chạy lên núi. Chạy thật… chạy một mạch sang nhà họ ⚔️ Thái úy Lý Thường Kiệt: \"ngồi yên đợi giặc không bằng đem quân ra trước để chặn mũi nhọn của giặc\". Còn Anh Tư: lương mười ngày, ngày đầu ăn vì đói, ngày hai ăn vì lo, ngày ba… lo vì hết ăn.",
               mach=["Quan trẻ triều Tống: \"Giao Chỉ nước nhỏ… chạy lên núi\" → Anh Tư: \"chạy một mạch sang nhà họ, nhanh đến mức quên cả dép\" (lạc hướng + tag).",
                     "Lý Thường Kiệt (chỉ từ phía sau, vua nhỏ ngồi ngai xa và mờ): \"ngồi yên đợi giặc…\" → Anh Tư: \"ông bà dạy tránh, cha em dạy nấp, Thái úy dạy sang tận nhà nó mà ngồi\" (quy tắc 3).",
                     "Thủy quân ra khơi → \"ngày đầu ăn vì đói, ngày hai ăn vì lo, ngày ba lo vì hết ăn\" (leo thang, gieo callback) → \"đi đánh giặc mà thành ra nuôi cá\" → kết: \"em đói vì đói thật, không phải vì lo. Mai lên bờ… nhớ mang dép\" (callback kép về clip 6 và clip 2)."]),
    "c2": dict(chon=[("c2", 1, {}), ("c2", 2, {}), ("c2", 3, {}),
                     ("c2", 8, dict(text="Bẩm, Khâm Châu đã mất. / Họ còn dán bố cáo, / nói sang đây là để / cứu dân ta / khỏi phép mới.", label=B)),
                     ("c2", 9, {}), ("c2", 10, {}), ("c2", 11, {})],
               mach=["Đổ bộ Khâm Châu lúc trời chưa sáng (quay chậm) → Anh Tư: \"cả đội lướt như cá, em như trâu tắm\" (tương phản, tag: cả đội quay lại lườm) → thành bị chiếm gần như không kịp chống cự.",
                     "Triều Tống nghe tin mất thành và bố cáo của quân Lý → quan chủ hòa: \"đánh thành của ta, rồi nói thương dân ta; đối thủ này không tầm thường\".",
                     "Liêm Châu thất thủ, hai đạo quân hẹn nhau ở Ung Châu → Anh Tư được phát cuốc: \"kẹo gì mà phải cuốc?\" (lạc hướng), tag không lời: lặng lẽ lấy nắm cơm ra ăn vì lo (callback tập 1)."]),
    "c3": dict(chon=[("c3", 1, {}), ("c3", 2, {}), ("c3", 3, {}), ("c3", 4, {}),
                     K("CN", "narr", "Viện binh Tống / từ Quế Châu kéo xuống. / Ở ải Côn Lôn, / quân Lý đã chờ sẵn. / Ung Châu / chỉ còn một mình.",
                       [(0, 4, "Aerial, 24mm, slow push through the morning haze: the long Song relief column in red-brown coats winds up the narrow pass between the limestone ridges, a few horsemen at its head."),
                        (4, 7.5, "Cut to. Low angle, 35mm, slow motion: on both ridges hundreds of Lý soldiers stand up out of the brush at once, rattan shields raised, a war drum booms and echoes off the cliffs."),
                        (7.5, 10, "Cut to. Wide, 50mm: at the head of the column the Song horsemen rein in, horses rearing; the officer looks up at the ridges, steady and grim, and raises his hand to halt the column; nobody is hurt.")],
                       "drums echoing off the cliffs, horses neighing, wind, a low choir",
                       "the Song column halted under the ridges lined with shields",
                       "Function: The relief army is blocked; the city is alone. Emotion: awe, inevitability.",
                       label="Ải Côn Lôn", geo=True),
                     ("c3", 10, {}),
                     ("c3", 11, dict(text="Thành cao, hào sâu… / bốn mươi hai ngày / là mất. / Các ngài còn gọi họ / là nước nhỏ nữa không?")),
                     ("c3", 12, {})],
               mach=["**Bản hoành tráng (03/12):** mở bằng cảnh trên cao: thành Ung Châu bị trại Lý vây kín bốn phía, máy lao xuống chân tường, nơi Anh Tư bé tí: \"đắp đến khi nào? đến khi em cao bằng nó\" (gieo) → quan trẻ triều Tống: \"cứ để chúng vây cho mỏi tay\" (gieo câu đối phương).",
                     "Ngày đêm hàng vạn bao đất chuyền tay, tên đá trút xuống mái khiên, không ai trúng (quay chậm) → Anh Tư: \"tối về cầm bát cơm mà tay vẫn gánh\" (callback câu đối phương) → ải Côn Lôn: quân Lý đứng dậy trên hai sườn núi, viện binh Tống dừng lại, \"Ung Châu chỉ còn một mình\".",
                     "Rạng sáng ngày thứ 42: trống trận, tường khiên tràn lên ụ đất, quân giữ thành bị đẩy lùi rồi hạ giáo, không ai ngã → lão thần: \"các ngài còn gọi họ là nước nhỏ nữa không?\" → kết (callback clip 1 + tag): \"em cao bằng thành rồi… cai đội bảo: mai gánh xuống.\""],
               lich_su_them=["**Sử chép (A/B):** viện binh Tống từ Quế Châu bị quân Lý chặn ở ải Côn Lôn, không đến được Ung Châu (video không nêu tên, không nêu số người chết)."]),
    # 05/12: anh thấy chủ đề cũ (đắp lũy) chưa hay → hướng 1 "Ba mặt giáp công" (Tống rủ Chiêm Thành, Chân Lạp đánh từ nam)
    "c4": dict(hook="Họ không đánh một mình… / họ rủ thêm hai nước", era="1076, the Song plan to attack Đại Việt from north and south",
               chon=[K("TX", "chien", "Bắc ta đánh xuống, / nam có Chiêm Thành, / Chân Lạp đánh lên. / Giao Chỉ… / kẹp giữa hai đầu!",
                       ["Medium, 50mm, low angle, cold grey winter light: the war-party minister dips a brush in red ink and draws one bold arrow down the painted map from the north, then two arrows up from the south, chin raised.",
                        "Cut to. Close, 100mm macro: the three wet red arrows closing on the small painted land between them, the blurred emperor far away on the throne behind."],
                       "a heavy palace gong, a brush on paper, war drums starting far away", "the three red arrows on the map",
                       "Function: Hook, the Song plan to crush Đại Việt from both ends. Emotion: arrogance.",
                       label="Biện Kinh · năm 1076 · dựng lại"),
                     K("TX", "hoa", "Hai nước ấy / nhận lời thì dễ. / Còn vượt núi / đem quân đi thật… / mới là khó.",
                       ["Medium close, 85mm: across the table the peace-party minister does not look up; he slowly lays his finger on the two southern arrows.",
                        "Cut to. Close, 100mm macro: his finger smudging the wet red ink of the southern arrows into a blur."],
                       "wind at the doors, a quiet voice", "the smudged red arrows",
                       "Function: Foreshadowing, the southern arms may never come. Emotion: weary doubt."),
                     K("CD", "narr", "Tin về Thăng Long: / phía bắc, đại quân Tống. / Phía nam, / Chiêm Thành có thể / đánh úp bất cứ lúc nào.",
                       [(0, 4, "Wide, 24mm, morning light: a dusty messenger runs up the long steps of the Lý court and kneels at the doors; inside, rows of kneeling officials turn their heads."),
                        (4, 10, "Cut to. Slow push-in down the hall: the boy king sits far away on the golden throne, a small blurred figure; General Lý Thường Kiệt, seen ONLY from behind, rises from his place and steps forward into a shaft of light.")],
                       "running feet, a murmur through the hall, then silence and a low drum", "the general from behind in the shaft of light",
                       "Function: The danger arrives at the Lý court. Emotion: tension.", label="Thăng Long · năm 1076"),
                     K("NP", "narr", "Ba châu phía nam, / Lý Thường Kiệt / đã đưa dân vào ở, / dựng làng, / giữ chặt từ trước.",
                       [(0, 4, "Aerial, 24mm, golden haze, very slow: a steep green mountain range runs down into the sea; on the narrow pass a small Lý watch post looks south."),
                        (4, 7.5, "Cut to. Aerial, slow descent: below the pass, new villages of thatched houses spread along the coast and the river valleys, families planting young rice, fishing boats on the sand."),
                        (7.5, 10, "Cut to. Telephoto, 300mm: on the pass a line of Lý soldiers with rattan shields and long spears stands calmly looking south over the empty valleys.")],
                       "the narrator's voice, wind over the pass, surf far below, a work song, low strings", "the soldiers on the pass looking south",
                       "Function: The south was secured in advance. Emotion: calm confidence.", label="Biên giới phía nam · năm 1076", geo=True),
                     K("TR", "tu", "Phía bắc có giặc, / phía nam cũng có giặc. / Em đứng giữa… / lần đầu thấy mình / quan trọng.",
                       "Medium, 50mm, afternoon in the camp: soldiers have scratched a big rough map in the dirt with a stick, one arrow from the top, two from the bottom; Anh Tư steps right into the middle of it, between the arrows, looks down at himself, then stands up straight and speaks to the camera with a small proud smile; only Anh Tư speaks.",
                       "spears on whetstones, a chuckle nearby, wind", "Anh Tư standing proudly in the middle of the dirt map",
                       "Function: Comic relief (self-mockery). Emotion: misplaced pride.", label="Doanh trại Thăng Long"),
                     K("NX", "narr", "Nhưng Lý Thường Kiệt / chọn dồn sức / về một khúc sông: / Như Nguyệt. / Mũi chính của giặc / là từ phương bắc.",
                       [(0, 4, "Wide, 35mm, from behind and slightly below: General Lý Thường Kiệt, seen ONLY from behind, stands on a low hill above a wide bend of the river, his robe moving in the wind."),
                        (4, 10, "Cut to. Aerial, slow rise over his shoulder: along the whole south bank of the Như Nguyệt thousands of soldiers and villagers raise a long earth rampart and drive rows of sharpened bamboo stakes, dust glowing gold.")],
                       "the narrator's voice, thousands of mallets in rhythm, a work chant, a low male choir rising",
                       "the rampart spreading along the river bend",
                       "Function: The decision, one river. Emotion: resolve.", label="Sông Như Nguyệt · năm 1076", geo=True),
                     K("NP", "narr", "Rốt cuộc, / phía nam / không thấy quân / hai nước kéo đến. / Mặt trận chỉ còn / một con sông.",
                       [(0, 5, "Wide, 24mm, dusk: on the southern pass the Lý watch post stands quiet; the valleys below are calm, cooking smoke rising from the new villages, nobody coming."),
                        (5, 10, "Cut to. Aerial, slow push north: the camera flies away from the pass over mountains and plains toward a far river glinting in the last light.")],
                       "the narrator's voice, evening wind, a single temple bell far away, low drums", "the far river glinting at dusk",
                       "Function: Resolution of the southern threat, focus on the river. Emotion: relief, gathering tension.", dem=True),
                     K("TR", "tu", "Phía nam / không ai đến nữa. / Em lại thấy mình / không quan trọng. / Thôi, / em đi cắm tre.",
                       "Medium, 50mm, evening in the camp: Anh Tư stands alone in the middle of the scuffed dirt map, the two southern arrows already rubbed out by feet; he looks down, sighs, then the squad leader drops a big bundle of bamboo stakes at his feet; Anh Tư shoulders it and looks at the camera; only Anh Tư speaks.",
                       "evening insects, bamboo clattering, the bamboo flute motif", "Anh Tư shouldering the bamboo bundle",
                       "Function: Ending and tag (callback to his 'importance'). Emotion: dry humor.", dem=True, chuyen="fadeblack:0.5")],
               mach=["**Ba mặt giáp công (05/12):** quan chủ chiến vẽ ba mũi tên đỏ: một từ bắc, hai từ nam (Chiêm Thành, Chân Lạp), \"Giao Chỉ kẹp giữa hai đầu\" → quan chủ hòa lấy ngón tay quệt nhòe hai mũi tên phía nam: \"nhận lời thì dễ, đem quân đi thật mới khó\" (gieo).",
                     "Tin dữ về điện triều Lý (vua nhỏ xa mờ trên ngai, Lý Thường Kiệt chỉ thấy phía sau) → ba châu phía nam đã có dân vào ở, giữ chặt từ trước (cảnh lớn đèo biển) → Anh Tư đứng giữa bản đồ vẽ dưới đất: \"lần đầu thấy mình quan trọng\".",
                     "Lý Thường Kiệt dồn sức về một khúc sông Như Nguyệt (cảnh lớn đắp lũy) → \"rốt cuộc phía nam không thấy quân hai nước kéo đến, mặt trận chỉ còn một con sông\" → kết (callback): \"em lại thấy mình không quan trọng… thôi, em đi cắm tre\"."],
               mo_ta="Năm 1076, nhà Tống không định đánh một mình: phía bắc đại quân Tống, phía nam còn rủ Chiêm Thành, Chân Lạp cùng đánh lên 🗺️ Nhưng ba châu phía nam, Lý Thường Kiệt đã đưa dân vào ở, giữ chặt từ trước, rồi dồn sức về một khúc sông: Như Nguyệt. Còn Anh Tư: đứng giữa hai đầu giặc, lần đầu thấy mình quan trọng."),
    # 04/12: anh bảo làm tập 5 → bản hoành tráng (như c3, c4) + câu hài #9 (callback "bơi như trâu" tập nhỏ 2)
    "c5": dict(hook="Thuyền Tống / định vào sông… / ngoài biển có người chặn", era="late 1076 to early 1077, the naval war off the coast",
               chon=[K("BI", "narr", "Cùng lúc ấy, / thủy quân Tống / từ Lôi Châu / vượt biển xuống nam, / định chở quân / vào sông nước ta.",
                       [(0, 4, "Aerial, 24mm, cold grey sea, very slow: a fleet of big Song ships with matting sails ploughs south along a misty coast, dozens of them in long lines, waves breaking on their bows."),
                        (4, 7, "Cut to. Low shot at water level, 35mm, slow motion: a huge wooden bow cuts through a wave toward the camera, spray glittering."),
                        (7, 10, "Cut to. Telephoto, 300mm: on the deck of the leading ship Song soldiers in red-brown padded coats stand packed among grain sacks, staring south.")],
                       "the narrator's voice, wind, heavy waves, creaking masts, low drums",
                       "the Song soldiers on deck staring south",
                       "Function: Hook, the second Song arm arrives by sea. Emotion: threat.",
                       label="Biển phía bắc · cuối năm 1076"),
                     K("TX", "chien", "Thủy quân đi biển, / bộ binh đi núi. / Gặp nhau bên sông / là Thăng Long / chỉ còn một bước!",
                       ["Medium, 50mm, cold grey winter light: the war-party minister sweeps his hand along the painted coast on the map table, then brings both hands together on the river.",
                        "Cut to. Medium close, 85mm: he looks up at the others, certain, the blurred figure of the emperor on the far throne behind him."],
                       "a confident voice, silk rustling, a distant gong", "the minister looking up, certain",
                       "Function: The Song plan. Emotion: confidence.", label="Biện Kinh · cuối năm 1076 · dựng lại"),
                     K("TX", "hoa", "Biển phương Nam / sóng to, đá ngầm. / Thuyền to chưa chắc đã / vào lọt / cửa sông nhỏ.",
                       ["Medium close, 85mm: across the table the peace-party minister does not look up; he quietly sets one finger on the jagged painted coastline full of tiny islands.",
                        "Cut to. Close, 100mm macro: his finger resting on a narrow river mouth between the painted islands."],
                       "wind at the doors, a quiet voice", "his finger on the narrow river mouth",
                       "Function: Foreshadowing. Emotion: weary doubt."),
                     K("BI", "narr", "Nhưng ngoài biển, / Lý Kế Nguyên / đem thủy quân / chặn ở Đông Kênh, / đánh chặn nhiều trận.",
                       [(0, 4, "Aerial, 24mm, dawn, slow push between towering limestone islands rising out of a misty green sea: a long line of slim Lý war boats glides out of a river mouth, oars rising and falling together; the Lý commander is only a tiny far figure at a bow."),
                        (4, 7, "Cut to. Close, 85mm, slow motion: drummers at the bow of a Lý boat strike a war drum, spray flying off the skin."),
                        (7, 10, "Cut to. Wide, 24mm: the slim boats spread out in a line across the channel between the islands, facing the big Song ships appearing out of the mist.")],
                       "the narrator's voice, war drums from the boats, oars in rhythm, a low male choir",
                       "the line of Lý boats across the channel",
                       "Function: The Lý answer at sea. Emotion: rising pride. Lý Kế Nguyên is seen only far away.",
                       label="Đông Kênh · đầu năm 1077"),
                     K("BI", "narr", "Thuyền Tống / to như nhà, / thuyền Lý / nhỏ mà nhanh. / Đánh rồi lui, / lui rồi lại đánh.",
                       [(0, 3.5, "Medium, 35mm, slow motion, spray: Lý rowers pull hard behind raised rattan shields as their slim boat races along the towering side of a big Song ship; crossbow bolts fly between the boats; nobody is hit on screen."),
                        (3.5, 7, "Cut to. Aerial, 24mm: the slim Lý boats dart out from behind the limestone islands, strike, and slip back into the narrow channels where the big ships cannot turn."),
                        (7, 10, "Cut to. Wide, 24mm, low over the water: a big Song ship scrapes slowly past a rock, its matting sail flapping, as the Lý boats circle back out of the mist.")],
                       "the narrator's voice, drums, oars, waves, wood creaking, shouted commands far away",
                       "the Lý boats circling back out of the mist",
                       "Function: The naval fight, how the small beat the big. Emotion: excitement. No blood, nobody falls.",
                       combat=True),
                     K("BI", "narr", "Thủy quân Tống / không vào được sông. / Kế gặp nhau bên sông / của triều Tống / gãy một nửa.",
                       [(0, 5, "Wide, 24mm, golden late light: one after another the big Song ships turn their matting sails and head back out to the open sea."),
                        (5, 10, "Cut to. Aerial, slow rise: the slim Lý boats hold their line across the river mouth between the limestone islands, oars raised, as the Song sails shrink on the horizon.")],
                       "the narrator's voice, wind, waves, one deep drum, the choir resolving",
                       "the Lý boats holding the river mouth, the Song sails on the horizon",
                       "Function: The result, the Song plan breaks in half. Emotion: triumph without cruelty."),
                     K("NB", "tu", "Đời là bể khổ… / mà em không biết bơi. / May mà / ông chài dạy rồi: / bơi như trâu. / Chậm, mà vẫn khổ.",
                       "Medium, 50mm, golden daylight on the Như Nguyệt rampart: a messenger runs past shouting the news; Anh Tư looks out at the wide river, mimes the slow buffalo paddle with both arms, head held stiffly high, then drops his arms with a sigh and speaks to the camera with a dry, honest face; only Anh Tư speaks.",
                       "a running messenger's footsteps, wind over the river, the bamboo flute motif", "Anh Tư dropping his arms with a sigh",
                       "Function: Comic relief, relief he is not at sea (callback to the swimming lesson). Emotion: dry humor.",
                       label="Lũy Như Nguyệt"),
                     K("NB", "cai", "Thuyền không tới / thì giặc đi bộ tới. / Đừng mừng sớm! / Cắm thêm tre, / cắm dày vào!",
                       ["Medium, 50mm: the squad leader drops a big bundle of fresh bamboo stakes on the rampart and points at the empty river, stern.",
                        "Cut to. Wide, 35mm, dusk: Anh Tư shoulders the bundle with a sigh and trudges along the rampart past the long rows of stakes."],
                       "bamboo clattering, wind, a distant drum", "Anh Tư trudging with the bundle at dusk",
                       "Function: Reality check and hook to the land war. Emotion: sternness, resolve.", chuyen="fadeblack:0.5")],
               mach=["**Bản hoành tráng (04/12):** thủy quân Tống từ Lôi Châu vượt biển xuống nam (quay chậm) → quan chủ chiến: \"thủy quân đi biển, bộ binh đi núi, gặp nhau bên sông\" → quan chủ hòa: \"thuyền to chưa chắc vào lọt cửa sông nhỏ\" (gieo).",
                     "Đông Kênh rạng sáng giữa các đảo đá: thuyền Lý thon nhỏ ra khỏi cửa sông, trống trận → \"thuyền Tống to như nhà, thuyền Lý nhỏ mà nhanh, đánh rồi lui, lui rồi lại đánh\" (quay chậm, không máu) → thuyền Tống quay ra biển: \"kế gặp nhau bên sông gãy một nửa\".",
                     "Anh Tư trên lũy (kho câu hài #9, gọi lại tập nhỏ 2): \"đời là bể khổ mà em không biết bơi… bơi như trâu, chậm mà vẫn khổ\" → cai đội: \"thuyền không tới thì giặc đi bộ tới, cắm thêm tre\" (móc sang tập 6, đường bộ)."],
               lich_su_them=["**Sử chép (A/B):** Lý Kế Nguyên đem thủy quân chặn đánh thủy quân Tống ở vùng Đông Kênh; thủy quân Tống không vào được sông để hợp với bộ binh. Cách đánh \"đánh rồi lui\" là phần dựng hình cho dễ hình dung."],
               mo_ta="Kế của Tống: thủy quân đi biển, bộ binh đi núi, gặp nhau bên sông rồi về Thăng Long. Nhưng ngoài biển, tướng Lý Kế Nguyên đem thủy quân chặn ở Đông Kênh: thuyền Tống to như nhà, thuyền Lý nhỏ mà nhanh 🌊 Thủy quân Tống không vào được sông. Còn Anh Tư trên lũy: đời là bể khổ… mà em chỉ biết bơi như trâu."),
    # 05/12 (bản 2): Muse làm cảnh trận dở → viết lại theo luật AN_TOAN: một cú máy mỗi clip, trận đánh ngoài khung hình,
    # gần thì ít người, đông thì xa và mờ, không va chạm; chiến thuật Chi Lăng kể trên sa bàn.
    "c6": dict(hook="Voi chiến / chặn đường núi… / rồi biến vào rừng", era="January 1077, from the northern border to the Như Nguyệt",
               chon=[dict(K("AQ", "narr", "Đầu năm 1077, / đại quân Tống / vượt ải Nam Quan, / tràn xuống / đất Lạng Sơn.",
                       "Aerial, 24mm, very slow push forward, dawn, one continuous shot: seen from very high and far, the Song army is only a thin dark line winding down through the narrow pass between steep limestone mountains, half hidden in thick mist; no faces or details, the line simply creeps forward like a slow river while the camera drifts.",
                       "the narrator's voice, a low wind, thousands of far footsteps like rain, one heavy drum every few seconds",
                       "the dark line disappearing into the mist",
                       "Function: Hook, the great army crosses the border. Emotion: dread.",
                       label="Ải biên giới · đầu năm 1077"), an_toan=True),
                     dict(K("AQ", "qt", "Đường núi hẹp, dốc dài. / Đi chậm mà chắc. / Mỗi bước tiến / phải giữ được / đường chở lương.",
                       "Medium, 50mm, mist, one continuous shot, slow push-in: the Song staff officer sits on his horse at the roadside, the column passing behind him only as soft out-of-focus shapes in the mist; he looks back up the pass, then turns to an aide standing by his stirrup and speaks flatly.",
                       "hooves shifting, far ox carts creaking, a flat voice", "the officer looking back up the pass",
                       "Function: The Song caution and the weight of supply. Emotion: weariness."), an_toan=True),
                     dict(K("QL", "narr", "Ở ải Quyết Lý, / phò mã Thân Cảnh Phúc / đem voi chiến / ra chặn đường. / Đất rung / dưới chân voi.",
                       "Low angle, 24mm, one continuous shot from behind the big war elephant standing still on the muddy road: thick mist ahead; the ground trembles slightly, small pebbles jump in a puddle; the elephant slowly flaps its ears and shifts its weight; the mahout on its neck tightens the rope and looks ahead; the camera rises very slowly over the mahout's shoulder and reveals, far ahead in the mist, a dark blurred row of standing spearmen; the elephant lifts its trunk and trumpets once.",
                       "the narrator's voice, deep breathing, pebbles rattling in the puddle, a rising drum roll, one trumpeting call",
                       "the elephant with its trunk raised, the blurred row of spearmen far ahead",
                       "Function: The first blow, the elephants, before the clash. Emotion: awe. The Lý commander Thân Cảnh Phúc is not shown.",
                       label="Ải Quyết Lý · tháng 1 năm 1077"), an_toan=True),
                     dict(K("QT", "qt", "Voi không sợ tên. / Đao dài lên trước! / Giữ hàng… / không ai được lùi!",
                       "Medium, 50mm, handheld but steady, one continuous shot: the Song staff officer walks slowly behind the three kneeling soldiers and shouts the order; he stops behind the youngest and puts a hand on his shoulder; the young soldier tightens his grip on his long-bladed polearm and keeps his eyes on the huge dark shapes in the mist ahead, breathing hard but steady.",
                       "heavy breathing, distant trumpeting, a shouted order, the drum growing", "the young Song soldier holding his place, the shapes in the mist",
                       "Function: The Song side holds with courage, shown with respect. Emotion: fear held in check.", dem=False), an_toan=True),
                     dict(K("SB", "narr", "Rồi quân Lý lui / về Chi Lăng: / nỏ trên vách đá, / voi dưới thung lũng, / đánh chặn từng chặng.",
                       "Close, 50mm, one continuous slow push-in, lamplight: on the sand table a hand in a dark sleeve places small wooden crossbowmen one by one on the clay cliffs on both sides of the valley groove, then slides two small carved wooden elephants into the groove; at the far end of the groove a row of red-painted tokens waits; the hand stops and the lamp flame flickers.",
                       "the narrator's voice, wood clicking softly on clay, lamp hiss, a muffled drum outside",
                       "the wooden elephants in the valley groove facing the red tokens",
                       "Function: The tactic at Chi Lăng, told on the sand table. Emotion: calm cunning.",
                       label="Chi Lăng · tháng 1 năm 1077", dem=True), an_toan=True),
                     K("NB", "tu", "Em tự đấm mình một cái / mà em ngất. / Thế là em mạnh quá… / hay em yếu quá?",
                       "Medium, 50mm, golden afternoon on the Như Nguyệt rampart, one continuous shot: while two soldiers drill with spears behind him, Anh Tư practises a fierce punch, it slips and he knocks himself on the forehead; he sits down dazed, then looks at the camera, genuinely puzzled; only Anh Tư speaks.",
                       "spears thudding in drill, a dull bonk, a bird chirping", "Anh Tư sitting dazed and puzzled",
                       "Function: Comic relief while the enemy approaches (setup). Emotion: innocent confusion.", label="Lũy Như Nguyệt"),
                     K("NB", "cai", "Mày mạnh hay yếu / tao không biết. / Biết mỗi một điều: / mày vừa đánh trúng / thằng ngốc nhất đội.",
                       "Medium, 50mm, one continuous shot: the squad leader stands over Anh Tư, who still sits dazed at his feet, arms folded, and answers flatly while the two drilling soldiers behind stifle their laughter; on the last words he hauls Anh Tư up by the collar and pushes a spear into his hands; only the squad leader speaks.",
                       "stifled laughter, spears thudding, a flat voice", "Anh Tư standing with the spear, rubbing his forehead",
                       "Function: Punchline (reversal). Emotion: dry humor."),
                     dict(K("NS", "narr", "Giữa tháng 1 năm 1077, / đại quân Tống / tràn đến bờ bắc… / rồi dừng lại / trước dòng sông.",
                       "Wide, 35mm, one continuous slow push-in from behind a row of sharpened bamboo stakes on the south rampart, golden late light and dust: across the wide river, far away on the north bank, the Song army is a long dark mass of small figures that has halted at the water's edge under a haze of dust; nothing moves over there; two Lý soldiers in the foreground, seen from behind, watch in silence.",
                       "far marching like thunder that suddenly stops, wind over the water, one deep drum",
                       "the dark mass halted on the far bank, the two Lý soldiers watching",
                       "Function: Ending and hook, the great army meets the river. Emotion: the huge advance frozen.",
                       label="Như Nguyệt · tháng 1 năm 1077", geo=True, chuyen="fadeblack:0.5"), an_toan=True)],
               mach=["**Bản 2 (05/12, viết lại vì Muse làm cảnh trận dở):** mỗi clip một cú máy, trận đánh ngoài khung hình (chỉ nghe), gần thì ít người, đông thì xa và mờ, hai bên không chạm nhau.",
                     "Đại quân Tống như một vệt đen bò qua đèo trong sương → quan quân Tống trên ngựa: \"đi chậm mà chắc\" → ải Quyết Lý: máy sau lưng một con voi đứng yên, đất rung, voi rống (chưa va chạm) → phía Tống: quan quân đặt tay lên vai lính trẻ, \"giữ hàng\" (dựng tôn trọng) → Chi Lăng kể trên sa bàn: nỏ gỗ lên vách đất sét, voi gỗ vào thung lũng.",
                     "Cặp câu hài #11a/#11b ở lũy Như Nguyệt → kết: từ sau hàng cọc tre, bên kia sông đại quân Tống đứng thành một khối đen rồi dừng lại."],
               mo_ta="Đầu năm 1077, đại quân Tống vượt ải tràn xuống Lạng Sơn. Ở ải Quyết Lý, phò mã Thân Cảnh Phúc đem voi chiến ra chặn đường 🐘 rồi lui về Chi Lăng: nỏ trên vách đá, voi dưới thung lũng, đánh chặn từng chặng. Giữa tháng 1, quân Tống đến bờ bắc sông Như Nguyệt… và dừng lại. Còn Anh Tư: tập đấm, tự đấm mình ngất."),
    # 05/12: tập 7 viết theo luật cảnh trận an toàn (AN_TOAN): mỗi clip một cú máy, trận đánh ngoài khung hình,
    # diễn biến vượt sông kể trên sa bàn, cảnh lớn là trước trận (bè trong sương) và sau trận (bình minh, rào gãy).
    "c7": dict(hook="Thuyền không tới… / thì họ kết bè / vượt sông ban đêm",
               chon=[dict(K("NB", "narr", "Quân Tống / dựng máy bắn đá / bờ bắc, / ném đá sang lũy / suốt ngày đêm.",
                       "Wide, 35mm, night, one continuous slow push-in from behind the bamboo fences on the south rampart: across the wide black river, far away on the north bank, the arms of wooden trebuchets swing up as dark silhouettes against the camp fires; a single stone arcs slowly through the night sky and falls with a heavy splash into the river in front of the rampart; two Lý soldiers in the foreground, seen from behind, duck slightly, then straighten.",
                       "the narrator's voice, far creaking ropes, a whoosh, a heavy splash, a low drum",
                       "the ripples on the black water, the two soldiers straightening",
                       "Function: The bombardment begins. Emotion: menace.", label="Như Nguyệt · tháng 1 năm 1077", dem=True), an_toan=True),
                     K("NB", "tu", "Đá to bằng cái nồi / bay qua sông. / Em nấp sau lũy / đếm được đủ / một bộ nồi niêu. / Chỉ thiếu cơm.",
                       "Medium close, 85mm, night, one continuous shot: Anh Tư crouches behind the rampart, flinching at each distant thud as dust trickles from the earth onto his head, counting on his fingers, then speaks to the camera with a nervous grin; only Anh Tư speaks.",
                       "distant thuds, dust trickling, the river", "Anh Tư crouched, counting on his fingers",
                       "Function: Comic relief under fire. Emotion: nervous humor.", dem=True),
                     K("TL", "qt", "Thuyền không tới / thì ta kết bè. / Đêm nay vượt sông. / Sáng ra / phải đứng ở bờ nam.",
                       "Medium, 50mm, lamplight, one continuous shot: in the command tent the Song staff officer presses his palm flat on the map, looks up at his two aides and gives the order in a low, hard voice; the aides bow and step out through the flap into the dark.",
                       "lamp hiss, canvas flapping, a low hard voice", "the empty flap swinging after the aides",
                       "Function: The Song decision. Emotion: hard determination.", dem=True),
                     dict(K("VB", "narr", "Rồi một đêm, / quân Tống bắc cầu phao, / kết bè / lặng lẽ vượt sông, / đánh thẳng vào lũy.",
                       "Low shot at water level, 35mm, night, one continuous slow drift: the nearest bamboo raft glides silently past the camera through the mist, three crouching Song soldiers gripping their spears, faces tense and lit only by faint far fires; behind them the narrow floating bridge stretches into the dark; the raft moves on toward the black rampart ahead and the camera stays behind on the water.",
                       "the narrator's voice, water lapping on bamboo, held breath, a frog going silent",
                       "the raft disappearing into the mist toward the rampart",
                       "Function: The crossing, before the clash. Emotion: dread. Song soldiers shown as brave, tense men."), an_toan=True),
                     dict(K("NB", "cai", "Giặc lên bờ rồi! / Giữ hàng rào! / Khiên lên trước, / giáo theo sau! / Không ai được lùi!",
                       "Medium close, 50mm, night, torchlight, one continuous shot: the squad leader turns from the dark river toward his men and shouts the order; behind him two soldiers lock their rattan shields and lower their spears through the bamboo fence; the fight itself is not seen, only shouts and the whistle of bolts out of frame.",
                       "shouts out of frame, bolts whistling, the squad leader's voice, a drum beating fast", "the two locked shields in torchlight",
                       "Function: The defense, seen from inside one squad. Emotion: urgency.", dem=True), an_toan=True),
                     dict(K("RV", "narr", "Quân Tống / phá được mấy lớp rào, / tràn qua lũy. / Quân Lý / phải lùi lại một đoạn.",
                       "Wide, 35mm, night, one continuous slow push-in along the south rampart: in the foreground a stretch of sharpened bamboo fence lies flattened and broken in the mud, a dropped torch still burning on the ground, smoke drifting across; far beyond the gap, small and soft in the smoke, a line of Song soldiers in red-brown padded coats with spears walks through the broken fence; further back on the left, the round rattan shields of the Lý soldiers step back slowly in a tight line; the two groups never touch; the fight is only heard.",
                       "the narrator's voice, shouts and drums out of frame, bamboo creaking, fire crackling",
                       "the broken fence and the gap in the smoke",
                       "Function: The line breaks, shown as the gap after the break. Emotion: shock. Song soldiers shown with respect.", dem=True), an_toan=True),
                     dict(K("HC", "narr", "Lý Thường Kiệt / tung quân đánh / vào hai bên sườn. / Quân Tống bị dồn / ra sát bờ sông, / phải rút về bờ bắc.",
                       "Wide, 24mm, night, one continuous slow crane rising: in the foreground, seen ONLY from behind and far, General Lý Thường Kiệt stands still on a low hill, his cloak moving in the wind, one arm raised; below him the dark plain by the river: two long lines of pale torches flow in from the left and from the right like two rivers of light and close slowly around a cluster of warm orange fires in the middle; the orange cluster shrinks back toward the black water and onto the rafts, drifting away to the north bank; everything below is only far moving lights, no faces, no clash.",
                       "the narrator's voice, distant drums rolling from both sides, a wind on the hill, a deep horn",
                       "the orange lights drifting away across the black river, the general still on the hill from behind",
                       "Function: The counterattack from both flanks, seen as moving lights from far. Emotion: relief and pride. General Lý Thường Kiệt is seen ONLY from behind and far away, never his face.", dem=True), an_toan=True),
                     dict(K("BM", "tu", "Giặc nhổ mười cây tre. / Sáng nay em cắm hai mươi. / Muốn qua lần nữa / thì… mời. / Em cắm bốn mươi.",
                       "Medium, 50mm, cold gold dawn, one continuous shot: among the broken bamboo fences Anh Tư hammers a new stake into the rampart with a wooden mallet, looks across the river at the empty rafts drifting away, picks up an armful of new stakes and speaks to the camera with a tired, stubborn grin; only Anh Tư speaks.",
                       "dawn birds, a mallet on bamboo, water lapping, the bamboo flute motif",
                       "Anh Tư with an armful of new stakes, the empty rafts behind",
                       "Function: Ending and tag. Emotion: tired stubbornness.", label="Sáng hôm sau", dem=True,
                       chuyen="fadeblack:0.5"), an_toan=True)],
               mach=["**Viết theo luật cảnh trận an toàn (05/12):** mỗi clip một cú máy, trận đánh chỉ nghe tiếng; diễn biến kể bằng cảnh rào vỡ và cảnh hai cánh đuốc nhìn từ xa (anh bỏ cảnh mô hình 05/12), cảnh lớn là trước trận và sau trận.",
                     "Đêm: từ sau rào tre nhìn sang bờ bắc, cần máy bắn đá vung lên, một hòn đá rơi tõm xuống sông → Anh Tư đếm \"đủ một bộ nồi niêu, chỉ thiếu cơm\" → quan quân Tống: \"thuyền không tới thì ta kết bè\" → bè Tống trôi qua sát mặt nước trong sương (lính Tống căng thẳng, dựng tôn trọng).",
                     "Cai đội: \"giặc lên bờ rồi, giữ hàng rào!\" (trận ngoài khung hình) → rào tre bị phá, bóng quân Tống đi qua chỗ vỡ trong khói, khiên quân Lý lùi lại phía xa (không va chạm) → từ đồi cao, Lý Thường Kiệt (chỉ thấy từ sau, xa) nhìn hai cánh đuốc quân Lý khép lại, ép cụm lửa quân Tống về bờ sông, lên bè rút về bờ bắc → bình minh: rào gãy, bè trống trôi đi, Anh Tư \"giặc nhổ mười, em cắm hai mươi… em cắm bốn mươi\"."],
               mo_ta="Thuyền không tới, quân Tống bắc cầu phao, kết bè vượt sông Như Nguyệt ban đêm, phá được mấy lớp rào… Lý Thường Kiệt tung quân đánh vào hai bên sườn, dồn giặc về bờ bắc 🌙 Sáng ra Anh Tư cắm lại gấp đôi tre."),
    # 06/12: tập 8 làm lại lần 2 theo ý anh "khung cảnh phải hoành tráng": bài thơ làm cả phòng tuyến đứng dậy.
    "c8": dict(hook="Một bài thơ / làm cả phòng tuyến / đứng dậy",
               chon=[K("HN", "narr", "Đầu năm 1077, / hai bên giằng co / trên sông Như Nguyệt. / Bờ bắc, lửa trại Tống / kín cả cánh đồng.",
                       [(0, 4, "Aerial, 24mm, night, very slow push forward high above the river under a pale moon: the wide black Như Nguyệt river winds through the plain; on the north bank a vast sea of orange campfires spreads to the horizon; on the south bank one long thin line of pale torches follows the earth rampart as far as the eye can see."),
                        (4, 7, "Cut to. Wide, 35mm, low over the water, slow motion: thin mist drifting on the black river, the two banks of lights trembling in its reflection."),
                        (7, 10, "Cut to. Aerial, slow rise: the thin line of pale torches along the south rampart, tiny and endless, holding against the sea of orange fires.")],
                       "the narrator's voice, wind high above, the river, a single deep drum, a low male choir rising",
                       "the thin line of pale torches holding against the sea of orange fires",
                       "Function: Epic establishing shot of the standoff. Emotion: awe and tension. Both armies seen only as far lights.",
                       dem=True, label="Như Nguyệt · đầu năm 1077"),
                     K("NB", "tu", "Mấy đêm liền / giặc ném đá, / lính mình mỏi rã. / Người ta đồn / trong đền bên sông / có tiếng đọc thơ.",
                       "Medium, 50mm, night, one continuous slow pull-back and rise: on the dark rampart Anh Tư sits hunched against the earth wall among tired soldiers dozing on their spears and whispers to the camera, then turns his head toward a faint candlelight glowing from a temple behind the rampart; as he finishes, the camera keeps rising to reveal the rampart stretching away into the night, lined with torches as far as the eye can see; only Anh Tư speaks.",
                       "crickets, the river, a faint temple bell far away, low strings",
                       "the endless rampart of torches, Anh Tư small among the tired soldiers",
                       "Function: The human face of the line, weariness and curiosity. Emotion: tired hope.", dem=True),
                     K("DL", "narr", "Tương truyền, / giữa lúc giằng co, / trong đền thờ / Trương Hống, Trương Hát / bên sông, / vang lên tiếng đọc thơ.",
                       [(0, 4, "Aerial, 24mm, night, slow descent through drifting incense smoke: an ancient temple with curved tiled roofs on a rise by the river under a giant banyan tree, every door glowing with candlelight; below it on the slope hundreds of soldiers kneel in long rows, small and soft in the haze."),
                        (4, 7.5, "Cut to. Wide, 35mm, slow push-in at ground level between the kneeling rows toward the glowing doors, incense smoke curling in the moonlight."),
                        (7.5, 10, "Cut to. Close, 100mm macro: a candle flame on the altar bends in a sudden breath of wind.")],
                       "the narrator's voice, a temple bell, the banyan leaves rustling, a sudden breath of wind",
                       "the candle flame bending", "Function: The legend begins, told as legend. Emotion: sacred awe.",
                       dem=True, label="Theo truyền tụng"),
                     K("DL", "than", "Nam quốc sơn hà / Nam đế cư. / Tiệt nhiên định phận / tại thiên thư.",
                       [(0, 3.5, "Slow push-in, 35mm, night: through the open temple doors the glowing altar, incense smoke rising in one straight column; nobody on screen moves their lips."),
                        (3.5, 7, "Cut to. Aerial, slow motion, rising from the temple roof out over the river: along the rampart, soldier after soldier stands up and lifts his torch, a long wave of light running away into the distance."),
                        (7, 10, "Cut to. Low angle, 24mm, slow motion: a row of huge war drums on the rampart, drummers raising their sticks high, silhouetted against the torches, waiting.")],
                       "the solemn chanting voice, a low male choir under it, the wave of torches whooshing, silence before the drums",
                       "the drummers with sticks raised against the torches",
                       "Function: The poem, part one; the whole line rises. Emotion: sacred awe turning into resolve.", dem=True),
                     K("DL", "than", "Như hà nghịch lỗ / lai xâm phạm? / Nhữ đẳng hành khan / thủ bại hư.",
                       [(0, 3.5, "Low angle, 24mm, slow motion, night: the drummers bring their sticks down together on the huge war drums, dust leaping off the skins, torches blazing behind them; nobody on screen moves their lips."),
                        (3.5, 7, "Cut to. Telephoto, 300mm, across the black river: on the north bank Song soldiers in red-brown padded coats by their campfires slowly turn their heads toward the south bank and listen in silence, tired, human, dignified."),
                        (7, 10, "Cut to. Aerial, very slow pull-back: the whole south rampart a river of standing torches under the moon, the temple glowing at its heart.")],
                       "the chanting voice rising, thundering war drums, the choir swelling, then a long echo over the water",
                       "the river of torches with the glowing temple at its heart",
                       "Function: The poem, part two; even the other bank listens. Emotion: resolve and pride. Song soldiers shown with respect.", dem=True),
                     K("DA", "tu", "Chữ Hán em không biết. / Nghe đến đâu / nổi da gà đến đó. / Các bác xem tay em: / nguyên một chuồng gà.",
                       "Medium close, 85mm, night, one continuous slow push-in: Anh Tư, kneeling at the front of the rows outside the temple, holds out his forearm to the camera and rubs it, wide-eyed; behind him, out of focus, long rows of soldiers standing with raised torches and the glowing temple doors; only Anh Tư speaks.",
                       "drums fading, a temple bell, crickets returning", "Anh Tư showing his forearm, the torches behind",
                       "Function: Gentle human relief after the poem. Emotion: awe with a small smile.", dem=True),
                     K("TD", "lao", "Họ không giữ thành, / không xin hàng, / không chạy lên núi. / Họ đứng ở bờ sông… / và không lùi.",
                       [(0, 8, "Medium close, 85mm, static, dim rainy evening: in the half-empty great hall the old minister speaks very quietly, slowly turning his cold teacup; rain streams down the tall doors behind him; the emperor far away on the throne, a small blurred figure."),
                        (8, 10, "Cut to. Aerial, slow pull-back out through the doors: the vast Song palace in Biện Kinh, endless grey-tiled roofs and golden ridges shining in the rain.")],
                       "rain on the roof tiles, the old man's quiet voice, a distant palace bell",
                       "the vast palace roofs in the rain",
                       "Function: The enemy court understands. Emotion: cold respect.", dem=False, label=B),
                     K("BR", "tu", "Thầy đồ giảng: / đất Nam thì người Nam ở, / ai xâm phạm sẽ thua. / Em nhớ mỗi thế / là đủ đứng lũy.",
                       "Medium, 50mm, golden sunrise, one continuous shot: Anh Tư plants a new bamboo stake firmly with both hands, straightens his back and speaks to the camera with a small proud smile; as he finishes, the camera rises fast in one smooth crane move to reveal the whole rampart in golden light, thousands of soldiers planting new stakes along the river, mist rising off the water, the Song camp far and soft on the other bank; only Anh Tư speaks.",
                       "dawn birds, hundreds of mallets on bamboo, the bamboo flute motif rising into the full orchestra",
                       "the whole rampart in golden sunrise, Anh Tư small beside his new stake",
                       "Function: Ending: the meaning of the poem in plain words, and the whole line standing. Emotion: quiet pride.",
                       dem=False, label="Rạng sáng")],
               mach=["**Làm lại 06/12 theo ý anh \"khung cảnh phải hoành tráng\":** ý chính là bài thơ làm cả phòng tuyến đứng dậy; cảnh lớn quay từ trên cao, máy cẩu, quay chậm; không có cảnh đánh nhau, đám đông chỉ ở xa.",
                     "Mở: từ trên cao, bờ bắc biển lửa trại Tống, bờ nam một dải đuốc mảnh dọc lũy → Anh Tư trên lũy, lính mỏi rã, \"trong đền bên sông có tiếng đọc thơ\", máy rút lên lộ cả phòng tuyến → theo truyền tụng (mức C): đền cổ dưới cây đa, hàng trăm lính quỳ trong khói hương.",
                     "Hai câu đầu bài thơ: lính dọc phòng tuyến lần lượt đứng dậy, đuốc giơ lên thành làn sóng ánh sáng, trống trận giơ dùi → hai câu sau: trống nổi, bên kia sông lính Tống quay đầu lắng nghe (dựng tôn trọng), cả bờ nam thành dòng sông đuốc → Anh Tư \"nổi da gà… nguyên một chuồng gà\".",
                     "Lão thần triều Tống trong chiều mưa: \"họ đứng ở bờ sông… và không lùi\", máy rút ra mái cung điện mênh mông → rạng sáng, Anh Tư cắm cọc giảng nghĩa bài thơ, máy cẩu bay lên lộ cả phòng tuyến hàng nghìn người cắm tre trong nắng vàng."]),
    # 06/12: tập 9 làm lại: luật cảnh trận an toàn, cảnh lớn, rõ hai phe; kho câu hài #12 (con gì đi về đêm) và #16 (quay đầu là bờ).
    "c9": dict(hook="Con gì đi về đêm? / Không phải con ma… / quân ta",
               chon=[K("NB", "tu", "Cai đội hỏi: / con gì đi về đêm? / Em bảo: con ma. / Cai đội bảo: / sai, quân ta. / Đêm nay… tập kích.",
                       "Medium, 50mm, night, one continuous shot: on the dark rampart, behind Anh Tư out of focus the squad leader crouches and whispers orders to a few soldiers who tie cloth around their oars; Anh Tư leans toward the camera and whispers the story with wide eyes, then swallows hard on the last words; only Anh Tư speaks, the squad leader never speaks.",
                       "crickets, the river, whispered orders far behind, cloth tearing, a low pulse",
                       "Anh Tư swallowing hard, the soldiers tying cloth on the oars behind",
                       "Function: Hook: the night raid announced through a joke. Emotion: nervous humor.", dem=True,
                       label="Lũy Như Nguyệt · đêm"),
                     ("c9", 1, dict(label=B)),
                     K("VS", "tu", "Lệnh: / tuyệt đối im lặng. / Cả thuyền im phăng phắc… / trừ tim em. / Tim em đập / như đánh trống trận.",
                       "Close, 85mm, night, one continuous slow pull-back: in the small boat Anh Tư presses both hands on his chest as if to muffle it and whispers to the camera; as the camera pulls back and rises it reveals dozens of dark boats behind his, gliding silently through the mist on the wide black river, cloth-wrapped oars dipping; only Anh Tư speaks.",
                       "muffled oars, water, a heartbeat drum very low, held breath",
                       "dozens of dark boats gliding in the mist behind Anh Tư's boat",
                       "Function: The crossing, felt from inside one boat. Emotion: fear and awe.", dem=True),
                     dict(K("VX", "narr", "Đêm ấy, / quân Lý / lặng lẽ vượt sông, / đánh úp vào trại Tống / khi quân Tống / còn chưa kịp dậy.",
                       "Aerial, 24mm, night, one continuous very slow push forward under the moon: hundreds of dark boats glide side by side across the wide misty river toward the north bank, tiny and silent; at the bow of the leading boat a broad-shouldered general stands still, seen only from behind and far away; ahead, the sleeping Song camp lies dark with a few dying fires; nothing else moves.",
                       "the narrator's voice, oars dipping softly, a frog going silent, a low choir holding one note",
                       "the boats reaching the dark north bank below the sleeping camp",
                       "Function: The epic crossing, before the raid. Emotion: awe and suspense. The general is seen ONLY from behind and far away."), an_toan=True),
                     dict(K("TC", "narr", "Trại giặc rối loạn. / Lửa cháy kho cỏ, / ngựa sổng chuồng, / quân Tống chạy ra / mà không biết / giặc ở đâu.",
                       "Wide, 24mm, night, one continuous slow crane rising over the Song camp: far away a hay store burns tall, sparks and embers rising into the sky; loose horses gallop across the frame between the grey tents; small soft figures of Song soldiers in red-brown padded coats run out of the tents half dressed and look around in confusion; no fighting is visible, nobody falls, no fire touches anyone.",
                       "the narrator's voice, fire roaring far away, hooves, shouts in confusion, war drums from the dark",
                       "the burning hay store far away and the confused camp below",
                       "Function: The raid, shown as confusion and fire far away. Emotion: chaos. Song soldiers shown as confused, never mocked.", dem=True), an_toan=True),
                     ("c9", 8, dict(an_toan=True)),
                     ("c9", 10, {}),
                     dict(K("VV", "tu", "Người ta bảo / quay đầu là bờ. / Em quay đầu… / thấy cả sông. / Thôi, / bơi như trâu vậy.",
                       "Medium wide, 35mm, grey-gold dawn, one continuous shot: Anh Tư stands alone on the muddy north shore, the last Lý boats already rowing away across the misty river toward the south bank; he looks back at the thin smoke over the far camp, turns to the wide river, speaks to the camera with a long sigh, then rolls up his trousers and wades in; only Anh Tư speaks.",
                       "dawn birds, water lapping, oars fading away, the bamboo flute motif",
                       "Anh Tư wading into the wide river, the boats far ahead",
                       "Function: Ending: left behind at dawn, callback to swimming like a buffalo. Emotion: tired comedy.",
                       dem=False, label="Rạng sáng"), an_toan=True)],
               mach=["**Làm lại 06/12:** luật cảnh trận an toàn (mỗi clip một cú máy, trận đánh chỉ thấy là lửa và ngựa ở xa, không ai ngã), cảnh lớn từ trên cao, rõ hai phe (chữ chú thích + màu áo), không sa bàn.",
                     "Kho câu hài #12: \"cai đội hỏi con gì đi về đêm, em bảo con ma, cai bảo sai, quân ta: đêm nay tập kích\" → quan đọc tấu ở Biện Kinh: lương cạn, thuyền chưa tới, có dịch → trên thuyền: \"cả thuyền im phăng phắc, trừ tim em\", máy rút lộ hàng chục thuyền trong sương.",
                     "Từ trên cao: hàng trăm thuyền lặng lẽ vượt sông dưới trăng, vị tướng đứng mũi thuyền (chỉ thấy từ sau, xa) → trại Tống rối loạn: kho cỏ cháy xa, ngựa sổng, lính Tống chạy ra ngơ ngác (không đánh nhau trong khung) → Anh Tư túm ngựa định dắt về cày, \"buông cả giấc mơ\" → quan chủ chiến: \"phải làm sao?\" → kho câu hài #16, rạng sáng Anh Tư lỡ thuyền: \"quay đầu là bờ… em quay đầu thấy cả sông. Thôi, bơi như trâu vậy\" (callback tập nhỏ 2)."],
               mo_ta="Bờ bắc, trại Tống thiếu lương, thuyền không tới, bệnh dịch lan. Một đêm, quân Lý lặng lẽ vượt sông đánh úp trại giặc 🔥 Anh Tư thì tim đập như trống trận, suýt dắt ngựa sổng về cày… rồi rạng sáng lỡ thuyền, đành bơi như trâu về."),
    # 06/12: tập 10 (cuối loạt) làm lại: cảnh lớn, rõ hai phe; kho câu hài #14 (gói đồ nhanh nhất đội).
    "c10": dict(hook="Đang thắng… / mà xin hòa?",
                chon=[K("GX", "narr", "Mùa xuân 1077, / đang thắng thế, / Lý Thường Kiệt / lại sai người / sang trại Tống / bàn giảng hòa.",
                        [(0, 4, "Aerial, 24mm, misty spring dawn, very slow push: the wide Như Nguyệt river between two vast armies, the long Lý rampart on the south bank and the huge Song camp on the north bank, both silent; in the middle of the river one tiny boat crosses alone."),
                         (4, 7, "Cut to. Low at water level, 35mm, slow motion: the small Lý boat cuts through the mist, two envoys in dark robes standing calmly at the bow, the oarsman rowing slowly."),
                         (7, 10, "Cut to. Telephoto, 300mm: on the north bank a few Song officers in dark padded coats walk down to the landing and wait with their hands folded, dignified.")],
                        "the narrator's voice, oars in calm water, a far bird, a low solemn choir",
                        "the Song officers waiting at the landing as the boat comes out of the mist",
                        "Function: The surprising peace offer, seen as one small boat between two armies. Emotion: awe and suspense.",
                        dem=False, label="Như Nguyệt · mùa xuân 1077"),
                      K("GH", "cai", "Đang thắng sao lại hòa? / Giặc cùng đường / thì nó liều. / Mở cho nó / một đường về.",
                        "Medium, 50mm, misty morning, one continuous shot: on the rampart Anh Tư stares at the envoys' boat and opens his mouth to ask; the squad leader flicks his ear lightly and speaks firmly, pointing at the river; Anh Tư rubs his ear and looks back at the boat, thinking; only the squad leader speaks.",
                        "water lapping, the squad leader's gruff voice, a far bird",
                        "Anh Tư rubbing his ear, looking at the boat",
                        "Function: The reason for peace in plain words. Emotion: understanding."),
                      ("c10", 4, {}),
                      dict(K("RT", "narr", "Quân Tống nhổ trại, / rút lên phía bắc. / Thăng Long vẫn yên. / Quân Tống / không qua được sông.",
                        [(0, 7, "Aerial, 24mm, golden dusty light, one very slow pull-back: endless columns of Song soldiers in padded coats with carts walk away north across the wide plain into the dust, far and small; the empty north bank below with trampled earth and a lone trebuchet frame left standing."),
                         (7, 10, "Cut to. Wide, 35mm, slow push along the south rampart: the Lý soldiers stand quietly along the bamboo fences watching them go, spears lowered, no one cheering.")],
                        "the narrator's voice, carts creaking far away, wind, a long horn, the choir rising",
                        "the Lý soldiers standing quietly, spears lowered",
                        "Function: The Song army withdraws; the line held. Emotion: relief and dignity. No mocking of the enemy."), an_toan=True),
                      K("GH", "tu", "Nhìn họ đi / mà thấy… / cũng mệt như mình. / Về nhà đi các bác, / ở nhà có người chờ.",
                        "Medium close, 85mm, one continuous slow pull-back and rise: Anh Tư alone on the rampart watches the far bank empty out, speaks softly, then raises a hand in a small, quiet wave; as the camera rises, along the whole rampart behind him thousands of soldiers sit down on the earth, take off their headbands and rest in the morning light; only Anh Tư speaks.",
                        "wind, the river, a far horn fading, the bamboo flute motif",
                        "the whole rampart resting, Anh Tư's small wave",
                        "Function: Human farewell to the enemy. Emotion: tenderness."),
                      K("GD", "tu", "Ba năm đi lính, / lúc em hăng hái nhất… / là hôm nay: / nghe tin giảng hòa, / em gói đồ / nhanh nhất đội.",
                        "Medium, 50mm, bright morning, one continuous shot: in the Lý camp Anh Tư stuffs his clothes, bowl and sandals into a cloth bundle at lightning speed, ties it, throws it over his shoulder and stands ready while the other soldiers behind him have only just started folding their mats; the squad leader stares at him; Anh Tư speaks to the camera with a beaming grin; only Anh Tư speaks.",
                        "birds, laughter far away, cloth rustling fast, a quick bamboo flute run",
                        "Anh Tư ready with his bundle on his shoulder, beaming",
                        "Function: Comic relief, peace felt by one soldier. Emotion: joy."),
                      K("SU", "narr", "Đất bị chiếm, / nhà Lý kiên trì / đòi lại bằng đi sứ. / Năm 1084, / biên giới hai nước / được định rõ.",
                        [(0, 7, "Aerial, 24mm, golden light, very slow: a small embassy of Lý envoys in dark robes rides up a winding mountain road through endless green limestone peaks, mist filling the valleys below, the road climbing toward the border pass."),
                         (7, 10, "Cut to. Medium, 50mm: in a plain wooden hall two groups of officials, seen from the side and behind, lay a painted map showing only blurred ink marks on a low table between them.")],
                        "the narrator's voice, hooves on stone, wind, the bamboo flute motif",
                        "the map on the low table between the two delegations",
                        "Function: The long road to the border. Emotion: patience.", label="Đường đi sứ · 1079–1084"),
                      K("HK", "tu", "Sông Như Nguyệt / giờ hiền khô. / Ai qua sông Cầu thì nhớ: / gần nghìn năm trước, / có anh lính / cắm tre phồng tay.",
                        "Medium, 50mm, golden sunset, one continuous shot: Anh Tư sits alone on the rampart and holds up his old blistered palms to the camera with a warm, proud smile; as he finishes, the camera rises slowly over his shoulder to reveal the calm golden river, a fishing boat drifting, rice fields on both banks, the old rampart grown over with grass; only Anh Tư speaks.",
                        "evening birds, the calm river, the full theme on bamboo flute and strings",
                        "the calm golden river and the grassy old rampart, Anh Tư small on it",
                        "Function: Ending of the series. Emotion: warm pride.", dem=False, label="Sông Cầu · hôm nay")],
                mach=["**Làm lại 06/12 (tập cuối):** cảnh lớn, rõ hai phe, luật cảnh trận an toàn; kho câu hài #14.",
                      "Từ trên cao: sông Như Nguyệt giữa hai đạo quân im lặng, một con thuyền nhỏ chở sứ giả nhà Lý vượt sông; bên kia quan Tống xuống bến đón (dựng đàng hoàng) → cai đội cốc tai Anh Tư: \"đang thắng sao lại hòa? Giặc cùng đường thì nó liều, mở cho nó một đường về\" → lão thần triều Tống: \"người biết thắng như thế mới đáng sợ\".",
                      "Quân Tống nhổ trại rút lên bắc thành những dòng người nhỏ trong bụi vàng, máy bắn đá bỏ lại; quân Lý đứng lặng nhìn, không reo hò → Anh Tư vẫy tay \"về nhà đi các bác, ở nhà có người chờ\", cả phòng tuyến ngồi xuống nghỉ → kho câu hài #14: \"ba năm đi lính, lúc hăng hái nhất là hôm nay… gói đồ nhanh nhất đội\".",
                      "Đoàn sứ nhà Lý qua núi, năm 1084 biên giới được định rõ → hoàng hôn trên sông Cầu hôm nay, Anh Tư khoe đôi tay chai: \"gần nghìn năm trước, có anh lính cắm tre phồng tay\", máy bay lên lộ dòng sông yên bình, lũy cũ cỏ mọc."],
                lich_su_them=["**Sử chép (A/B):** năm 1084, sứ nhà Lý (Lê Văn Thịnh) bàn định biên giới với nhà Tống, Tống trả thêm một số động, huyện vùng biên (video không nêu tên người)."],
                mo_ta="Mùa xuân 1077, đang thắng thế, Lý Thường Kiệt lại chủ động sai người sang xin giảng hòa 🤝 Mở cho giặc một đường về, quân Tống rút, Thăng Long yên. Đất bị chiếm thì nhà Lý kiên trì đòi lại bằng đi sứ: khoảng năm 1079 (theo sử Việt) Tống trả Quảng Nguyên, năm 1084 biên giới hai nước được định rõ. Tập cuối loạt Như Nguyệt 1077."),
}

# 03/12: Anh Tư hài hơn, bỏ Mít (anh duyệt). Sửa theo (nguồn, số clip trong bản đầy đủ); ghép đè lên lựa chọn ở NOI_DUNG.
SUA_HAI = {
    ("c2", 2): dict(sc="KT", dem=True, text="Lệnh: lội vào thật khẽ. / Cả đội lướt như cá. / Em… như trâu tắm. / Cả đội quay lại / lườm em.",
                    shots="Medium, 50mm, handheld at water level, grey dawn: the other soldiers glide silently through the chest-deep water, shields over their heads; Anh Tư splashes loudly like a buffalo; on the last words the men around him turn their heads and glare; he freezes and whispers to the camera; only Anh Tư speaks.",
                    final="Anh Tư frozen in the water, shield over his head"),
    ("c2", 11): dict(text="Hai thành đầu / dễ như ăn kẹo. / Thành thứ ba / được phát cuốc. / Kẹo gì mà phải cuốc?",
                     shots="Medium, 50mm: on the mountain road Anh Tư walks in the marching column; the squad leader hands him a hoe without a word; Anh Tư stares at it and speaks to the camera, puzzled; then, silently, he takes a rice ball from his pouch and starts eating it, worried; only Anh Tư speaks.",
                     final="Anh Tư holding the hoe, eating a rice ball, worried"),
    ("c3", 1): dict(text="Thành cao gấp năm lần em. / Cai đội bảo: / không trèo, mình đắp. / Đắp đến khi nào? / Đến khi… / em cao bằng nó.",
                    shots=[(0, 3, "Aerial, 24mm, epic crane down from high above: the tall grey walls of Ung Châu ringed on all sides by the vast Lý siege camp, thousands of tents, cooking smoke and dust; the camera dives along the wall toward its foot, where one tiny soldier stands with a shoulder pole; Anh Tư's voice begins off screen."),
                           (3, 10, "Cut to. Low angle, 24mm, slow tilt: Anh Tư stands at the foot of the tall grey wall with a shoulder pole, cranes his neck all the way up, then measures himself against the wall with a flat hand over his head and speaks to the camera, deadpan; only Anh Tư speaks.")],
                    final="Anh Tư with his hand flat over his head, the tall wall behind"),
    ("c3", 3): dict(text="Ngày đêm, / hàng vạn bao đất / chất sát chân tường. / Trên thành, / tên đá trút xuống, / ụ đất vẫn cao lên.",
                    shots=[(0, 4, "Aerial, 24mm, top-down, very slow: thousands of Lý soldiers in long human chains pass earth sacks hand to hand toward the wall, the ramp growing like a hill against the bricks; the light shifts from day to torchlit night and back to day."),
                           (4, 7.5, "Cut to. Medium, 50mm, slow motion, under a roof of raised rattan shields: Song arrows and stones rain down and thud into the shields; dust shakes loose; the men keep passing sacks underneath; nobody is hit."),
                           (7.5, 10, "Cut to. Close, 100mm macro, slow motion: a sack drops onto the ramp and bursts a golden puff of dust; pull back to reveal the ramp nearly at the crenellations.")],
                    final="the ramp nearly at the crenellations, dust in the golden light"),
    ("c3", 10): dict(sc="UA", combat=True, slow=True,
                     text="Ngày thứ 42, / ụ đất cao bằng mặt thành. / Trống trận nổi lên, / quân Lý tràn lên tường. / Ung Châu / thất thủ.",
                     shots=[(0, 3.5, "Close, 85mm, slow motion, dawn: rows of drummers strike the huge war drums at once, dust jumping off the drum skins, the low sun behind them."),
                            (3.5, 7, "Cut to. Wide, 24mm, slow motion, tracking up the ramp: the dense wall of Lý rattan shields surges up the earth ramp toward the crenellations like a wave, bamboo ladders rising on both sides."),
                            (7, 10, "Cut to. Crane rising over the parapet: the shield wall pushes over the top; the Song defenders are shoved back step by step behind their spears, then lower them; the sun breaks over the wall; no weapon touches a body, nobody falls.")],
                     audio="huge war drums, a rising roar, wind, a low male choir",
                     final="the shield wall on top of the wall, the sun breaking behind",
                     fn="Function: Climax, the final assault. Emotion: overwhelming power, no celebration of death."),
    ("c3", 4): dict(text="Bên kia bảo: / vây cho mỏi tay. / Đúng thế. / Tối về / em cầm bát cơm… / mà tay vẫn gánh.",
                    shots="Medium, 50mm, evening by a cooking fire: Anh Tư sits with a bowl of rice, but his arms rise on their own to shoulder height as if carrying a pole, lifting the bowl with them; he stares at the bowl, then at the camera; only Anh Tư speaks.",
                    final="Anh Tư holding the rice bowl up like a shoulder pole"),
    ("c3", 12): dict(text="Bốn mươi hai ngày. / Em cao bằng thành rồi… / nhờ đứng trên / đống đất tự gánh. / Cai đội bảo: / mai gánh xuống.",
                     shots="Medium, 50mm, dawn: Anh Tư stands exhausted but proud on top of the finished earth ramp, level with the top of the wall, measures himself against the parapet with a flat hand over his head and smiles; on the last words the squad leader below points down at the ramp; Anh Tư's smile freezes and he looks at the camera; only Anh Tư speaks.",
                     final="Anh Tư on top of the ramp, smile frozen, level with the wall"),
    ("c4", 4): dict(text="Tư! / Cắm dày vào! / Thưa một gang / là giặc lách qua được. / Tre đâu, / chặt thêm tre!",
                    shots=["Medium, 50mm: on the rampart the squad leader walks along a row of sharpened bamboo stakes, kicks one that stands too far from the next and barks at Anh Tư out of frame.",
                           "Cut to. Medium, 50mm: Anh Tư hurries past alone with a huge bundle of bamboo on his shoulder."],
                    final="Anh Tư hurrying with the bamboo"),
    ("c4", 5): dict(text="Em chặt tre / từ sáng đến trưa. / Tay phồng như bánh bao. / Cai đội nhìn / bảo: tốt, / chiều chặt tiếp.",
                    shots="Medium close, 85mm: Anh Tư sits on the rampart and shows his blistered palms to the camera; the squad leader glances at them, nods approvingly and points at the bamboo grove; Anh Tư's face falls; only Anh Tư speaks.",
                    final="Anh Tư's face falling"),
    ("c4", 11): dict(text="Hai bên / nhìn nhau qua sông. / Ai sang trước thì thiệt. / Thế là cùng chờ. / Chờ lâu đến mức / em mọc râu.",
                     shots="Wide, 35mm, dusk: Anh Tư sits alone on the rampart, chin on his arms, staring across the river; on the far bank tiny figures sit staring back; he strokes a scraggly bit of beard on his chin and speaks to the camera slowly; only Anh Tư speaks.",
                     final="Anh Tư stroking his chin, the far bank behind"),
    ("c7", 2): dict(text="Đá to bằng cái nồi / bay qua sông. / Em nấp sau lũy / đếm được đủ / một bộ nồi niêu. / Chỉ thiếu cơm.",
                    shots="Medium close, 85mm, night: Anh Tư crouches behind the rampart, flinching at each distant thud and counting on his fingers, then speaks to the camera with a nervous grin; only Anh Tư speaks.",
                    final="Anh Tư crouched, counting on his fingers"),
    ("c7", 11): dict(text="Giặc nhổ mười cây tre. / Sáng nay em cắm hai mươi. / Muốn qua lần nữa / thì… mời. / Em cắm bốn mươi.",
                     shots="Medium, 50mm, morning mist: Anh Tư hammers a new bamboo stake into the rampart with a wooden mallet, looks across the river, picks up an armful of new stakes and speaks to the camera with a tired, stubborn grin; only Anh Tư speaks.",
                     final="Anh Tư with an armful of new stakes"),
    ("c8", 6): dict(text="Chữ Hán em không biết. / Nghe đến đâu / nổi da gà đến đó. / Các bác xem tay em: / nguyên một chuồng gà.",
                    shots="Medium close, 85mm, night: Anh Tư, kneeling outside the temple, holds out his forearm to the camera and rubs it, wide-eyed; candlelight on his face; only Anh Tư speaks.",
                    final="Anh Tư showing his forearm in candlelight"),
    ("c9", 4): dict(shots="Medium close, 85mm, night: the squad leader crouches before his men behind the rampart and speaks in a low voice; Anh Tư listens, his face lit by a shaded lantern.",
                    final="Anh Tư listening by the lantern"),
    ("c9", 5): dict(text="Lệnh: / tuyệt đối im lặng. / Cả thuyền im phăng phắc… / trừ tim em. / Tim em đập / như đánh trống trận.",
                    shots="Close, 85mm, night: in the small boat Anh Tư presses both hands on his chest as if to muffle it and whispers to the camera; dark water, cloth-wrapped oars dipping; only Anh Tư speaks.",
                    final="Anh Tư pressing both hands on his chest"),
    ("c9", 8): dict(sc="TA", dem=True, text="Ngựa sổng qua mặt em. / Em túm một con, / định dắt về cày. / Cai đội lườm. / Em buông… / buông cả giấc mơ.",
                    shots="Medium, 50mm, handheld, night: a loose horse gallops past; Anh Tư grabs its halter and pats it, already dreaming, then sees the squad leader's glare off-screen, lets go at once, watches the horse run off and speaks to the camera with a sigh; only Anh Tư speaks.",
                    final="Anh Tư watching the horse run off"),
    ("c10", 2): dict(text="Đang thắng mà xin hòa? / Ở làng em / thắng ván cờ / là bắt người thua / khao rượu, / rửa bát ba ngày.",
                     shots="Medium, 50mm: on the rampart Anh Tư watches the envoys' boat, puzzled, counts on his fingers and speaks to the camera with a mild frown, gesturing toward the boat; only Anh Tư speaks.",
                     final="Anh Tư gesturing toward the boat"),
    ("c10", 8): dict(shots="Medium close, 85mm: Anh Tư alone on the rampart watches the far bank empty out, speaks softly, then raises a hand in a small, quiet wave; only Anh Tư speaks.",
                     final="Anh Tư raising a hand in a small wave"),
    ("c10", 11): dict(text="Sông Như Nguyệt / giờ hiền khô. / Ai qua sông Cầu thì nhớ: / gần nghìn năm trước, / có anh lính / cắm tre phồng tay.",
                      shots="Medium, 50mm: Anh Tư sits alone on the rampart and holds up his old blistered palms to the camera with a warm, proud smile; only Anh Tư speaks.",
                      final="Anh Tư showing his old palms on the rampart"),
}

# 07/12: tập 3 làm lại "thật hoành tráng" theo ngữ pháp máy quay mới (NGU-PHAP-MAY-QUAY-MUSE.md): mỗi clip một công thức,
# hoành tráng bằng tầm vóc (cẩu máy có mốc tiền cảnh, nhìn thẳng từ trên cao, time-lapse), đám đông chỉ ở xa trong khói,
# rõ hai phe; lời thoại cũ giữ nguyên (đã qua kiểm tra), chỉ thay hình.
NOI_DUNG["c3"] = dict(
    hook="Không trèo được tường… / thì đắp một quả đồi",
    chon=[K("UC", "tu", "Thành cao gấp năm lần em. / Cai đội bảo: / không trèo, mình đắp. / Đắp đến khi nào? / Đến khi… / em cao bằng nó.",
            "One continuous crane down, golden dawn: it starts as a high establishing wide over the siege, the tall grey walls of "
            "Ung Châu ringed on all sides by the Lý siege camp, thin columns of cooking smoke rising, two or three pale layers of "
            "mist in the valleys; the camera descends steadily along the outside of the wall, the bricks sliding past as "
            "foreground parallax, and settles at human scale at the foot of the wall, camera slightly below eye height, on "
            "Anh Tư with his shoulder pole; he looks all the way up, then measures himself against the wall with a flat hand "
            "over his head and speaks to the camera, deadpan; his voice begins as the camera comes down; only Anh Tư speaks.",
            "dawn wind along the wall, distant drums, a low choir swelling then dropping away for the voice",
            "Anh Tư with his hand flat over his head, the huge wall towering behind",
            "Function: Hook: the scale of the wall against one small soldier (plants the callback). Emotion: awe played lightly.",
            dem=False, label="Ung Châu · đầu năm 1076"),
          K("TT", "tre", "Ung Châu tường cao, / hào sâu, / có Tô Giám giữ. / Cứ để chúng vây / cho mỏi tay.",
            "Static, symmetrical frame within a frame, 50mm, seen through the open carved doorway of the hall: warm golden "
            "shafts of sun fall through the high windows, dust motes hanging in them; the young official leans back at ease "
            "with his teacup and speaks with a light smile while the red-robed men nod; in the near foreground, soft at first, "
            "the old minister's hand rests by his own cup; on the last words a rack focus over two seconds from the young "
            "official to the old minister's hand in the foreground, setting his cup down a little too hard.",
            "tea poured, an easy laugh, a cup set down hard", "the old minister's hand on his cup, sharp in the foreground",
            "Function: Song confidence, with one doubter. Emotion: complacency.", label=B),
          dict(K("UC", "narr", "Ngày đêm, / hàng vạn bao đất / chất sát chân tường. / Trên thành, / tên đá trút xuống, / ụ đất vẫn cao lên.",
                 "Bird's-eye view straight down from a great height, camera locked, time-lapse: long human chains of tiny Lý "
                 "soldiers in indigo pass earth sacks hand to hand toward the foot of the wall like ant trails, and the earth "
                 "ramp grows like a hill against the grey bricks; cloud shadows sweep across, the light cycles from golden day "
                 "to blue-hour night with pale torches and back to dawn; along the top edge of the frame the wall, with tiny "
                 "Song archers in red-brown, and only faint streaks falling onto a roof of round rattan shields; nobody is hit.",
                 "a work chant, thousands of footsteps, creaking poles, a deep drum pulse, arrows hissing far away",
                 "the ramp nearly at the crenellations seen from straight above",
                 "Function: The method, patience as a weapon, shown as scale. Emotion: grim endurance.", dem=False),
               an_toan=True, ro_phe=True),
          K("UC", "tu", "Bên kia bảo: / vây cho mỏi tay. / Đúng thế. / Tối về / em cầm bát cơm… / mà tay vẫn gánh.",
            "Medium, 50mm, low-key firelight from one small cooking fire beside him, most of the frame in deep shadow, steam "
            "rising from his bowl of rice: Anh Tư sits on an earth sack, but his arms rise on their own to shoulder height as "
            "if carrying a pole, lifting the bowl with them; he stares at the bowl, then at the camera; a very slow push-in to "
            "his deadpan face; only Anh Tư speaks.",
            "crackling fire, evening insects, a soft plucked string", "Anh Tư holding the rice bowl up like a shoulder pole",
            "Function: Comic relief (callback to the enemy's line). Emotion: exhausted humor.", dem=True),
          dict(K("CN", "narr", "Viện binh Tống / từ Quế Châu kéo xuống. / Ở ải Côn Lôn, / quân Lý đã chờ sẵn. / Ung Châu / chỉ còn một mình.",
                 [(0, 5, "Aerial, very high, slow and level, dawn: the Côn Lôn pass between steep green limestone ridges, two or "
                         "three pale layers of mist; the long Song relief column in red-brown coats winds up the road like a thin "
                         "thread, the men only specks."),
                  (5, 10, "Cut to. Low angle, 35mm, camera slightly below eye height: on the ridge line Lý soldiers in indigo "
                          "jackets rise out of the brush as dark silhouettes against the bright dawn sky, round rattan shields "
                          "raised, limbs clearly separated; far below, soft in the mist, the Song column halts; nobody is hurt.")],
                 "wind in the pass, a single war drum echoing off the cliffs, horses neighing far away, a low choir",
                 "the shield silhouettes on the ridge, the halted column far below in the mist",
                 "Function: The relief army is blocked; the city is alone. Emotion: awe, inevitability.",
                 label="Ải Côn Lôn", geo=True),
               ro_phe=True),
          dict(K("UA", "narr", "Ngày thứ 42, / ụ đất cao bằng mặt thành. / Trống trận nổi lên, / quân Lý tràn lên tường. / Ung Châu / thất thủ.",
                 "One continuous slow crane up, about 6 seconds, dawn: it starts low behind the rows of huge war drums, the "
                 "drummers' backs and the drum skins in silhouette against the low sun as the foreground anchor, dust jumping off "
                 "the skins at every beat; the camera rises over them and eases backward to reveal, far away in smoke and golden "
                 "dust, the dense wall of Lý rattan shields flowing up the long earth ramp toward the crenellations like a tide, "
                 "bamboo ladders rising on both sides; on the parapet the Song defenders, small and soft in the haze, step back "
                 "behind their spears; the sun breaks over the top of the wall; no contact, nobody falls.",
                 "huge war drums, a rising roar far away, wind, a low male choir",
                 "the shield wall reaching the top of the wall, the sun breaking behind it",
                 "Function: Climax, the final assault, as scale not violence. Emotion: overwhelming power, no celebration of death.",
                 slow=True),
               an_toan=True, ro_phe=True),
          K("TD", "lao", "Thành cao, hào sâu… / bốn mươi hai ngày / là mất. / Các ngài còn gọi họ / là nước nhỏ nữa không?",
            "Static, symmetrical wide tableau of the great hall in dim rainy evening light, low-key, the tall doors open behind, "
            "rain streaming down outside, backlit into silver streaks by the grey sky; the old minister sits at the centre and "
            "speaks very quietly without raising his eyes from his cup; both factions stand silent around him; a very slow "
            "push-in toward him; nobody answers.",
            "rain on the roof tiles, a very quiet voice, silence", "the old minister alone at the centre of the silent hall",
            "Function: Aftermath on the Song side. Emotion: sober respect.", label=B),
          dict(K("UT", "tu", "Bốn mươi hai ngày. / Em cao bằng thành rồi… / nhờ đứng trên / đống đất tự gánh. / Cai đội bảo: / mai gánh xuống.",
                 "Medium, 50mm, golden dawn, one continuous shot: Anh Tư stands on top of the finished earth ramp beside a stone "
                 "merlon (the foreground anchor), measures himself against the parapet with a flat hand over his head and smiles; "
                 "on the last words the squad leader below points down at the ramp, Anh Tư's smile freezes and he looks at the "
                 "camera; then a slow crane up and backward reveals the whole long ramp, the vast Lý camp, cooking smoke and "
                 "morning mist around the walls, Anh Tư tiny on top; only Anh Tư speaks.",
                 "wind on the wall, distant voices, the bamboo flute motif rising", "the vast siege seen from above, Anh Tư tiny on the wall",
                 "Function: Ending and callback to clip 1, with a tag. Emotion: tired pride, humor.", dem=False),
               ro_phe=True)],
    mach=["**Làm lại 07/12, bản hoành tráng theo ngữ pháp máy quay mới:** mỗi clip một công thức; hoành tráng bằng tầm vóc, không bằng đám đông gần; rõ hai phe; lời thoại giữ nguyên.",
          "Mở bằng **cẩu máy hạ xuống** từ toàn cảnh vây thành lúc bình minh xuống chân tường, nơi Anh Tư bé tí: \"đắp đến khi nào? đến khi em cao bằng nó\" → triều Tống nhìn qua khung cửa, **chuyển nét** sang bàn tay lão thần đặt chén mạnh.",
          "**Nhìn thẳng từ trên cao, time-lapse:** hàng vạn bao đất chuyền như đàn kiến, ngày sang đêm sang sáng, ụ đất mọc thành đồi → Anh Tư bên bếp lửa (**ánh lửa tối, hơi nước, tiến chậm vào mặt**): \"tay vẫn gánh\" → ải Côn Lôn: **bay cao** trên đèo sương, quân Lý hiện **bóng đen trên nền trời**, viện binh Tống dừng.",
          "Ngày 42: **cẩu lên từ sau hàng trống** (bóng đen, bụi nhảy trên mặt trống) lộ tường khiên tràn lên ụ đất như thủy triều, không ai ngã → triều Tống trong mưa (**bố cục cân đối, mưa bắt sáng**): \"còn gọi họ là nước nhỏ?\" → kết: Anh Tư \"cao bằng thành rồi… mai gánh xuống\", **cẩu lên** lộ cả trận vây, Anh Tư tí hon trên tường."],
    lich_su_them=["**Sử chép (A/B):** viện binh Tống từ Quế Châu bị quân Lý chặn ở ải Côn Lôn, không đến được Ung Châu (video không nêu tên, không nêu số người chết)."])
MAY_QUAY.add("c3")

# 09/12: anh bảo làm lại tập 5 "phải hoành tráng" → theo ngữ pháp máy quay (như c3) và khuôn time-lapse máy khóa của
# video 30 giây đang thắng (clip 6). Lời thoại cũ giữ nguyên (đã qua kiểm tra), chỉ thay hình. Cảnh biển không dùng
# RO_PHE (luật ấy nói về hai bờ sông); phân phe ghi thẳng trong hình: thuyền Tống to buồm cói, áo bông nâu đỏ; thuyền Lý
# thon, áo chàm nâu, khiên mây.
_THUYEN = ("Side clarity at sea: SONG ships are tall, heavy, many-decked wooden junks with brown matting sails, their men in "
           "dull red-brown padded coats and wide-brimmed hats; LÝ boats are long, slim, low war boats with many oars, their "
           "men in short indigo and brown jackets with topknots and round rattan shields. Never mix the two in one boat.")
NOI_DUNG["c5"] = dict(
    hook="Thuyền Tống to như nhà… / vẫn không vào được sông",
    chon=[K("BI", "narr", "Cùng lúc ấy, / thủy quân Tống / từ Lôi Châu / vượt biển xuống nam, / định chở quân / vào sông nước ta.",
            "Aerial, very high, slow and level, cold grey morning over the open sea: the Song fleet reads like a map, dozens of "
            "tall junks with brown matting sails in long V-shaped lines, each drawing a white wake across the dark water, "
            "cloud shadows sliding over them; the camera drifts forward with the fleet without ever descending; the ships are "
            "small, the sea is enormous, a misty coast far on the right. " + _THUYEN,
            "the narrator's voice, wind, heavy swell, a low drum pulse, a deep brass drone",
            "the fleet in long lines across the grey sea, seen from high above",
            "Function: Hook, the second Song arm arrives by sea, as scale. Emotion: threat.",
            label="Biển phía bắc · cuối năm 1076"),
          K("TX", "chien", "Thủy quân đi biển, / bộ binh đi núi. / Gặp nhau bên sông / là Thăng Long / chỉ còn một bước!",
            "Low angle, 35mm, camera slightly below eye height, cold grey winter light from the tall doors: the war-party "
            "minister stands over the map table and sweeps his hand down the painted coast, then brings both hands together "
            "on the river with a slap; a slow push-in on him as he looks up, certain; behind him the blurred figure of the "
            "emperor on the far throne.",
            "a confident voice, silk rustling, the slap of palms on the table, a distant gong", "the minister looking up, certain",
            "Function: The Song plan. Emotion: confidence.", label="Biện Kinh · cuối năm 1076 · dựng lại"),
          K("TX", "hoa", "Biển phương Nam / sóng to, đá ngầm. / Thuyền to chưa chắc đã / vào lọt / cửa sông nhỏ.",
            "Static, 85mm, cold grey light: across the table the peace-party minister speaks without looking up; in the near "
            "foreground, soft at first, his finger rests on the painted coastline full of tiny islands; on the last words a "
            "rack focus over two seconds from his face to an insert of his fingertip on one narrow river mouth between the "
            "painted islands, sharp, everything else soft.",
            "wind at the doors, a quiet voice", "his fingertip on the narrow painted river mouth, sharp",
            "Function: Foreshadowing (the planted object, paid off in clip 6). Emotion: weary doubt."),
          K("BI", "narr", "Nhưng ngoài biển, / Lý Kế Nguyên / đem thủy quân / chặn ở Đông Kênh, / đánh chặn nhiều trận.",
            "One continuous slow crane up, about 6 seconds, golden dawn: it starts low at the bow of a slim Lý war boat, a big "
            "war drum and the drummer's back in silhouette against the low sun as the foreground anchor, spray jumping off the "
            "drum skin at each beat; the camera rises over him and eases backward to reveal dozens of slim Lý boats gliding "
            "out from between towering limestone islands in a long line, oars rising and falling together, two or three pale "
            "layers of mist on the water; far ahead, soft in the mist, the tall dark shapes of the Song junks; the Lý "
            "commander is only a tiny far figure at one bow. " + _THUYEN,
            "war drums from the boats, oars in rhythm, a low male choir rising, gulls",
            "the long line of Lý boats between the limestone islands, the Song junks far in the mist",
            "Function: The Lý answer at sea. Emotion: rising pride. Lý Kế Nguyên is seen only far away.",
            label="Đông Kênh · đầu năm 1077"),
          dict(K("BI", "narr", "Thuyền Tống / to như nhà, / thuyền Lý / nhỏ mà nhanh. / Đánh rồi lui, / lui rồi lại đánh.",
                 "Bird's-eye view straight down from a great height, slow and level, golden morning: the channels between the "
                 "limestone islands look like a map; the tall Song junks move slowly like heavy blocks, while the slim Lý boats "
                 "dart out from behind the islands like a school of fish, strike along a junk's side, and slip back into the "
                 "narrow channels where the big ships cannot turn, their white wakes drawing curves on the green water; the "
                 "fighting is only heard, everyone is tiny, nobody is hit. " + _THUYEN,
                 "drums, oars, distant shouts, wood creaking, the narrator's voice",
                 "the slim boats curving back between the islands, the junks stuck in the channel",
                 "Function: How the small beat the big, shown as a pattern from above. Emotion: excitement. No blood, nobody falls."),
               an_toan=True),
          K("BI", "narr", "Thủy quân Tống / không vào được sông. / Kế gặp nhau bên sông / của triều Tống / gãy một nửa.",
            "High aerial, camera locked, time-lapse: the river mouth between the limestone islands seen from above, the slim Lý "
            "boats holding a line across it; over the hours the tall Song junks turn their brown matting sails one after "
            "another and head back out to the open sea, shrinking toward the horizon; the sun sinks from afternoon to a golden "
            "sunset, the islands' long shadows sweeping across the water; the river mouth, the islands and the Lý line never "
            "move. " + _THUYEN,
            "wind, waves, one deep drum, the choir resolving, the narrator's voice",
            "golden sunset, the Lý line still across the river mouth, the last Song sails tiny on the horizon",
            "Function: The result: the narrow river mouth from clip 3 pays off. Emotion: triumph without cruelty."),
          K("NB", "tu", "Đời là bể khổ… / mà em không biết bơi. / May mà / ông chài dạy rồi: / bơi như trâu. / Chậm, mà vẫn khổ.",
            "Medium, 50mm, golden daylight on the Như Nguyệt rampart, one continuous shot: a messenger runs past behind him "
            "shouting the news; Anh Tư looks out at the wide river, mimes the slow buffalo paddle with both arms, head held "
            "stiffly high, then drops his arms with a sigh; on the last words a comic snap zoom onto his dry, honest face; "
            "only Anh Tư speaks.",
            "a running messenger's footsteps, wind over the river, the bamboo flute motif", "Anh Tư's dry face after the snap zoom",
            "Function: Comic relief, relief he is not at sea (callback to the swimming lesson). Emotion: dry humor.",
            label="Lũy Như Nguyệt"),
          K("NB", "cai", "Thuyền không tới / thì giặc đi bộ tới. / Đừng mừng sớm! / Cắm thêm tre, / cắm dày vào!",
            "One continuous shot, golden dusk: medium, 50mm, the squad leader drops a big bundle of fresh bamboo stakes on the "
            "rampart and points at the empty river, stern; then a slow crane up and backward, with the bamboo bundle on Anh "
            "Tư's shoulder as the foreground anchor, reveals the whole long rampart curving along the river, endless rows of "
            "bamboo stakes, cooking smoke rising, Anh Tư tiny as he trudges along it.",
            "bamboo clattering, wind, a distant drum, the choir swelling", "the endless rampart at dusk, Anh Tư tiny with his bundle",
            "Function: Reality check and hook to the land war. Emotion: sternness, resolve.", chuyen="fadeblack:0.5")],
    mach=["**Làm lại 09/12, bản hoành tráng theo ngữ pháp máy quay:** mỗi clip một công thức; hoành tráng bằng tầm vóc; lời thoại giữ nguyên.",
          "Mở bằng **bay cao, ngang**: hạm đội Tống như bản đồ trên biển xám → triều Tống: quan chủ chiến **góc thấp, tiến chậm**, \"gặp nhau bên sông\" → quan chủ hòa: **kéo nét** sang đầu ngón tay đặt trên cửa sông hẹp (gài vật, trả ở clip 6).",
          "Đông Kênh: **cẩu lên từ sau mặt trống** ở mũi thuyền Lý (bóng đen, nước bắn trên mặt trống) lộ hàng thuyền thon giữa đảo đá vôi trong sương → **nhìn thẳng từ trên cao**: thuyền Lý như đàn cá luồn lách, thuyền Tống to như khối nhà mắc kẹt (đánh nhau chỉ nghe tiếng) → **time-lapse máy khóa** (khuôn video 30 giây đang thắng): thuyền Tống lần lượt quay buồm ra biển, nắng chiều tắt dần, hàng thuyền Lý giữ nguyên ở cửa sông.",
          "Anh Tư trên lũy (kho câu hài #9): \"bơi như trâu, chậm mà vẫn khổ\", **zoom giật** vào mặt → cai đội: \"cắm thêm tre\", **cẩu lên** lộ cả phòng tuyến lúc hoàng hôn, Anh Tư tí hon vác tre."],
    lich_su_them=["**Sử chép (A/B):** thủy quân Tống (Dương Tùng Tiên) bị Lý Kế Nguyên chặn ở vùng Đông Kênh (ven biển Quảng Ninh), không vào được sông để hội với bộ binh; video không nêu số trận, số thuyền, số người."])
MAY_QUAY.add("c5")

_CU = EPS
EPS = {}
for _k, _nd in NOI_DUNG.items():
    _new = []
    for _x in _nd["chon"]:
        if isinstance(_x, dict):
            _new.append(dict(_x))
            continue
        _src, _i, _sua = _x
        _sua = dict(_sua, **SUA_HAI.get((_src, _i), {}))
        _c = dict(_CU[_src]["clips"][_i - 1], chuyen=None)
        if {"text", "shots", "final"} & set(_sua):
            _c.update(K(_c["sc"], _c["who"], _sua.get("text", _c["text"]), _sua.get("shots", _c["shots"]), _c["audio"],
                        _sua.get("final", _c["final"]), _c["fn"], dem=_c["dem"], slow=_c["slow"], label=_c["label"],
                        geo=_c["geo"], combat=_c["combat"]))
        _c.update({x: v for x, v in _sua.items() if x not in ("text", "shots", "final")})
        _new.append(_c)
    for _c in _new[1:]:
        _c["chuyen"] = None if _c.get("chuyen") == "fadeblack:0.5" else _c.get("chuyen")
    _new[0]["chuyen"] = None
    _new[-1]["chuyen"] = "fadeblack:0.5"
    _so = int(_k[1:])
    _old = _CU.get(_k, {})
    EPS[_k] = dict(_old, clips=_new, clips_day_du=_old.get("clips", []), mach=_nd["mach"],
                   hook=_nd.get("hook", _old.get("hook")), era=_nd.get("era", _old.get("era")),
                   mo_ta=_nd.get("mo_ta", _old.get("mo_ta")), ghim=_ghim(_k),
                   lich_su_them=_nd.get("lich_su_them", []),
                   end="Hết loạt Như Nguyệt / Cảm ơn cả nhà!" if _so == 10 else f"Follow để xem / {TEN['c%d' % (_so + 1)]} →")

# 05/12: tập 7 làm lại cho rõ hai phe (prompt + chữ chú thích)
for _c in EPS["c7"]["clips"]:
    _c["ro_phe"] = True
EPS["c7"]["mach"] = EPS["c7"]["mach"] + ["**Làm lại 05/12 cho rõ hai phe:** mọi clip thêm luật màu áo và phía bờ (Tống áo bông nâu đỏ, nón, bờ bắc hoặc trên bè, ánh lửa cam; Lý áo chàm nâu, búi tó, khiên mây, lũy bờ nam, ánh đuốc nhạt); đuốc quân Lý ánh nhạt, lửa quân Tống màu cam; chữ chú thích phe trên màn hình (ô đỏ Tống, ô chàm Lý)."]

for _c in EPS["c10"]["clips"]:
    if _c["sc"] not in ("TT", "TX", "TD", "HK"):
        _c["ro_phe"] = True
for _c in EPS["c9"]["clips"]:
    if _c["sc"] not in ("TT", "TX", "TD"):
        _c["ro_phe"] = True

# Kiểm tra chặt: mọi cảnh phải có trong thư viện
for _k, _e in EPS.items():
    for _c in _e["clips"]:
        assert _c["sc"] in SC and _c["who"] in SP, (_k, _c["sc"], _c["who"])


# 05/12: chữ chú thích phe trên màn hình (từ tập 8): người xem biết bên nào là quân Tống, bên nào là quân Lý.
# {tập: {clip: [(giây đầu, giây cuối, chữ ≤25 ký tự, "tong"/"ly")]}}; tiktok.py vẽ ô đỏ sẫm (Tống) hoặc xanh chàm (Lý).
PHE = {
    # 09/12: tập 5 làm lại có chữ phe
    "c5": {1: [(0.8, 4.6, "Thủy quân Tống", "tong")],
           2: [(0.6, 4.0, "Triều Tống", "tong")],
           3: [(0.6, 4.0, "Triều Tống", "tong")],
           4: [(2.0, 5.6, "Thủy quân Lý", "ly"), (6.0, 9.4, "Thuyền Tống trong sương", "tong")],
           5: [(0.8, 4.6, "Thuyền to: quân Tống", "tong"), (5.0, 8.8, "Thuyền nhỏ: quân Lý", "ly")],
           6: [(0.8, 4.6, "Quân Lý giữ cửa sông", "ly"), (5.0, 8.8, "Thuyền Tống quay ra biển", "tong")],
           7: [(0.6, 4.0, "Quân Lý · lũy bờ nam", "ly")]},
    # 07/12: tập 3 làm lại có chữ phe
    "c3": {1: [(2.6, 6.0, "Thành Ung Châu · nhà Tống", "tong"), (2.6, 6.0, "Trại quân Lý vây quanh", "ly")],
           2: [(0.6, 4.0, "Triều Tống", "tong")],
           3: [(0.8, 4.6, "Quân Lý chuyền bao đất", "ly"), (5.0, 8.8, "Trên thành: quân Tống", "tong")],
           5: [(0.8, 4.6, "Viện binh Tống", "tong"), (5.2, 9.0, "Quân Lý chờ trên núi", "ly")],
           6: [(2.0, 5.6, "Quân Lý lên ụ đất", "ly"), (6.0, 9.4, "Quân Tống giữ thành", "tong")],
           7: [(0.6, 4.0, "Triều Tống", "tong")]},
    "c7": {1: [(0.6, 4.4, "Bờ bắc: máy bắn đá Tống", "tong"), (5.0, 9.0, "Bờ nam: lũy quân Lý", "ly")],
           3: [(0.6, 4.2, "Lều chỉ huy quân Tống", "tong")],
           4: [(0.6, 4.6, "Bè quân Tống vượt sông", "tong")],
           5: [(0.6, 4.2, "Quân Lý giữ hàng rào", "ly")],
           6: [(0.6, 4.6, "Quân Tống phá rào", "tong"), (5.0, 9.0, "Quân Lý lùi lại", "ly")],
           7: [(1.0, 5.4, "Hai cánh đuốc: quân Lý", "ly"), (1.0, 5.4, "Lửa ở giữa: quân Tống", "tong")],
           8: [(0.6, 4.2, "Lũy quân Lý · bờ nam", "ly")]},
    "c8": {1: [(2.6, 6.2, "Bờ bắc: lửa trại Tống", "tong"), (6.6, 9.6, "Bờ nam: đuốc quân Lý", "ly")],
           2: [(0.6, 4.2, "Quân Lý · lũy bờ nam", "ly")],
           3: [(0.6, 4.2, "Đền thờ phía quân Lý", "ly")],
           4: [(3.8, 6.8, "Phòng tuyến Lý đứng dậy", "ly")],
           5: [(0.6, 3.3, "Trống trận quân Lý", "ly"), (3.8, 6.8, "Bờ bắc: quân Tống", "tong")],
           7: [(0.6, 4.2, "Triều Tống", "tong")]},
    "c9": {1: [(0.6, 4.2, "Quân Lý · lũy bờ nam", "ly")],
           2: [(0.6, 4.2, "Triều Tống", "tong")],
           3: [(0.6, 4.2, "Thuyền quân Lý", "ly")],
           4: [(0.6, 4.6, "Quân Lý vượt sông", "ly"), (5.0, 9.0, "Bờ bắc: trại Tống", "tong")],
           5: [(0.6, 4.6, "Trại quân Tống bị đánh úp", "tong")],
           6: [(0.6, 4.2, "Anh Tư trong trại Tống", "tong")],
           7: [(0.6, 4.2, "Triều Tống", "tong")],
           8: [(0.6, 4.2, "Anh Tư lỡ thuyền · bờ bắc", "ly")]},
    "c10": {1: [(2.6, 6.6, "Thuyền sứ giả nhà Lý", "ly"), (7.2, 9.8, "Bờ bắc: quân Tống", "tong")],
            2: [(0.6, 4.2, "Quân Lý · lũy bờ nam", "ly")],
            3: [(0.6, 4.2, "Triều Tống", "tong")],
            4: [(0.6, 5.0, "Quân Tống rút về phía bắc", "tong"), (7.2, 9.8, "Quân Lý đứng nhìn", "ly")],
            6: [(0.6, 4.2, "Trại quân Lý", "ly")],
            7: [(0.6, 4.6, "Sứ thần nhà Lý", "ly")]},
}


def build(key):
    old = NG.EPS[key]
    e = EPS[key]
    base, clips = old["base"], e["clips"]
    n = len(clips)

    def joins(c):
        return 0.0 if c["chuyen"] == "cat" else float((c["chuyen"] or "fade:0.3").split(":")[1])

    # nối giữa hai phía (triều Tống ↔ nhà Lý) cắt thẳng kiểu trailer; còn lại hòa hình 0,3 giây
    for i in range(1, n):
        if clips[i]["chuyen"] is None and (clips[i]["sc"] in TONG) != (clips[i - 1]["sc"] in TONG):
            clips[i]["chuyen"] = "cat"
    # 03/12: trailer dồn dập dùng "giu"=(a, b): chỉ lấy một đoạn ngắn của mỗi clip 10 giây (tiktok.py: tiktok=a-b)
    cat_ngan = any(c.get("giu") for c in clips)
    total = sum((c["giu"][1] - c["giu"][0]) if c.get("giu") else 10 for c in clips) - sum(joins(c) for c in clips[1:])
    d = dict(old["dang"], mo_ta=e["mo_ta"], fb=e["mo_ta"], **({"ghim": e["ghim"]} if e.get("ghim") else {}))
    ep = dict(old, hook=e["hook"], end=e["end"], era=e["era"], dang=d, dat_xem=old.get("dat_xem_db") or f"tập chính, đăng 19h · {n} clip", key=key)
    ten_tap = f"{old['loai']} {old['so']}".strip()
    plan = [(f"# Dựng: python3 ../tools/tiktok.py --chi tiktok {base}.plan.txt {base}.mp4  (ra {base}-tiktok.mp4, bản ngắn dùng chung TikTok, YouTube, Facebook)"
             if cat_ngan else f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)"),
            f"hook: {e['hook']}", f"end: {e['end']}", "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6",
            f"chuyen: {e.get('chuyen_chung', 'fade 0.3')}", ""]
    subs, chus = [], []
    speakers = list(dict.fromkeys(SP[c["who"]][3] for c in clips))
    scenes = list(dict.fromkeys(c["sc"] for c in clips))
    md = [f"# Như Nguyệt 1077, {ten_tap}: {old['title']}", "",
          f"**Loạt:** Như Nguyệt 1077, {ten_tap}{'/10' if old['so'] else ''} · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, "
          f"một bản dùng chung TikTok, YouTube, Facebook · **{ep['dat_xem']}** · phong cách trailer bản 8", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Người nói:** " + ", ".join(speakers)
          + ". Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm; người triều Tống nói tiếng Việt hơi lơ lớ. "
          "Anh Tư đi một mình, nói thẳng với người xem. Nhân vật triều Tống đều không tên, hư cấu.", "",
          "**Phong cách:** cảnh triều Tống (phe chủ chiến áo đỏ sẫm bên trái, phe chủ hòa áo lục bên phải, lão thần áo xám "
          "cuối bàn; vua ngồi trên ngai sau rèm, xa và mờ) xen với phía nhà Lý, chỗ nối hai phía cắt thẳng. Ban ngày: nắng vàng bụi, ống tele; "
          "ban đêm: ánh đuốc. Cảnh lớn của dẫn chuyện quay chậm khoảng 4 lần, clip có lời thoại giữ tốc độ thường.", "",
          "## Mạch tập", ""] + [f"- {x}" for x in e["mach"]] + ["", "**Lịch sử:**"] + [f"- {x}" for x in old["lich_su"] + e.get("lich_su_them", [])] + [
          "- **Hư cấu (dựng lại):** các cuộc tranh cãi ở triều Tống và mọi lời của quan Tống, lính báo tin, quan quân Tống, "
          "lính Tống; cơ sở: triều Tống thời ấy chia phe chủ chiến và phe thận trọng, phía bắc có Liêu, phía tây có Tây Hạ.",
          "", "## Xem nhanh: toàn bộ hội thoại", "", "| Clip | Cảnh | Người nói (duy nhất) | Câu | Chức năng |",
          "|---|---|---|---|---|"]
    md += [f"| {i} | {c['sc']} · {SC[c['sc']]['name']} | {SP[c['who']][3]} | {loi_muse(c['text'])} | "
           f"{c['fn'].split('Function: ')[1].split('.')[0]} |" for i, c in enumerate(clips, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh; cảnh có Anh Tư kèm `anh_tu_ref.png`)", ""]
    for k in scenes:
        idx = ", ".join(str(i) for i, c in enumerate(clips, 1) if c["sc"] == k)
        md += [f"**Cảnh {k} · {SC[k]['name']}** (clip {idx}): lưu thành `{base}-canh-{k}.png`", "```",
               SC[k]["img"].format(FACE=FACE) + (NG.REF_SCOPE if "{FACE}" in SC[k]["img"] else ""), "```", ""]
    for i, c in enumerate(clips, 1):
        f = f"{base}-{i}.mp4"
        a, b = c["line"]
        prompt = video_prompt(ep, c)
        phe_i = PHE.get(key, {}).get(i, [])
        md += [f"## Clip {i} · cảnh {c['sc']} · {SC[c['sc']]['name']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{base}-canh-{c['sc']}.png`"
               + (" (tạo video: **không** đính kèm ảnh mẫu Anh Tư)" if FACE in prompt else ""), "",
               f"**Chỉ {SP[c['who']][3]} nói ({a:.1f}–{b:.1f}s):** \"{loi_muse(c['text'])}\" · "
               f"{'quay chậm' if c['slow'] else 'tốc độ thường'} · {'đêm, ánh đuốc' if c['dem'] else 'ngày, nắng vàng'}"
               + (f" · **trailer chỉ dùng đoạn {c['giu'][0]:g}–{c['giu'][1]:g}s**" if c.get("giu") else ""), "",
               "**Video (Muse)**", "```", prompt, "```", ""]
        if phe_i:
            md[-1:-1] = ["**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** " + " · ".join(
                f"\"{pt}\" ({'ô đỏ, Tống' if ps == 'tong' else 'ô chàm, Lý'}) {pa:g}–{pb:g}s" for pa, pb, pt, ps in phe_i), ""]
        plan.append(f"clip: {f} | {c['label']}" + (f" | chuyen={c['chuyen']}" if c["chuyen"] else "")
                    + (f" | tiktok={c['giu'][0]:g}-{c['giu'][1]:g}" if c.get("giu") else ""))
        subs.append(f"sub: {i} | {a}-{b} | {subtitle(c)}")
        chus += [f"chu: {i} | {pa}-{pb} | {pt} | {ps}" for pa, pb, pt, ps in PHE.get(key, {}).get(i, [])]
    plan += [""] + subs + ([""] + chus if chus else [])
    md += [dang_bai(ep), "", "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((base + ".md", md), (base + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(base, n, "clip", round(total, 1), "giây")
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    xuat_word.convert(os.path.join(HERE, base + ".md"))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), base + ".md", base], cwd=HERE,
                   check=True, capture_output=True)


if __name__ == "__main__":
    for k in (sys.argv[1:] or list(EPS)):
        build(k)
