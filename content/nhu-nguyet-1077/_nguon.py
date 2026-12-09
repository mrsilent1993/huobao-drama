#!/usr/bin/env python3
"""Loạt "Như Nguyệt 1075–1077", lịch 10 ngày (03/12): 10 tập chính (19h, 6–8 clip, 50–80 giây) + 10 tập nhỏ (12h, 4 clip, khoảng 39 giây).
Dùng chung khung dựng `../bach-dang-1288/_nt_engine.py`.
Tập chính c1–c10 làm lại 02–03/12 theo kiểu trailer: nội dung clip ở `_tap_chinh.py` (phần c1–c10 dưới đây chỉ còn
dùng cho nguồn sử, đăng bài, tên file).
Chạy: python3 _nguon.py            → dựng 10 tập nhỏ n1–n10
      python3 _nguon.py c3 n5       → tập chính 3 (qua _tap_chinh.py) và tập nhỏ 5
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

import _nt_engine as E  # noqa: E402
from _nt_engine import EPIC, build  # noqa: E402

E.WHO.update(lk="LÝ THƯỜNG KIỆT (seen only from behind)", than="a SOLEMN OFF-SCREEN VOICE reciting a poem")
E.NAME.update(lk="Lý Thường Kiệt", than="Giọng đọc thơ")
E.VOICE.update(
    lk=("a deep, steady, commanding male voice in his late 50s, Northern Vietnamese accent, calm and absolutely certain; "
        "he is seen ONLY from behind, his face and mouth never visible"),
    than=("a deep, echoing, solemn male voice reciting slowly like a temple chant, OFF-SCREEN; nobody on screen moves "
          "their lips"))

BASE_LY = ("Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. "
           "Đại Việt, Lý dynasty, {era}. "
           "LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, knee-length or loose dark trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. "
           "SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. "
           "In court scenes the king is always present but only far away and out of focus: a small blurred figure in a yellow robe on a raised golden throne at the far end of the hall, face never sharp or visible, he does not speak; "
           "General Lý Thường Kiệt and every real general are seen ONLY from behind or far away. Song soldiers are shown "
           "as tired human beings, never as a joke. No text, no subtitles, no readable writing anywhere (papers and "
           "boards show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no "
           "dead bodies, nobody killed on screen, no children (except the boy king of Lý, only as that far, blurred figure on the throne).")
# 03/12: bỏ nhân vật Mít; Anh Tư không có đồng đội đi kèm, nói thẳng với người xem.
# 03/12: Muse chèn ảnh mẫu Anh Tư vào chỗ chuyển cảnh → chỉ dùng ảnh mẫu lúc tạo ảnh khung đầu, và cấm trong prompt.
KHONG_ANH_MAU = ("Frame rule: the video starts exactly on the attached first-frame image of this scene and stays inside this scene for all 10 seconds. Never insert a still photo or a posed portrait: never show Anh Tư standing still full-body facing the camera holding a spear, never cut or fade to a riverbank with reeds and a grey sky; at every cut the next shot continues in the same scene, same light, same action.")
# 03/12 tối (mẹo từ muse-video-prompt-skill): luật cấm tách thành đoạn riêng đặt ĐẦU prompt video (Muse hay bỏ qua
# lệnh nằm lẫn trong đoạn dài); prompt ảnh khung đầu khai báo ảnh mẫu chỉ dùng để lấy mặt và trang phục.
_CAM = ("HARD RULES, highest priority, never break any of them:\n"
        "- The video starts exactly on the attached first-frame image and stays inside this one scene for all 10 seconds; "
        "at every cut the next shot continues in the same place, same light, same action.\n"
        "- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.\n")
CAM_DAU_TU = (_CAM + "- Never show Anh Tư standing still full-body facing the camera holding a spear; never show a riverbank "
              "with reeds and a grey sky unless this scene is one.\n- No flags or banners, no on-screen text, no blood.")
CAM_DAU = _CAM + "- No flags or banners, no on-screen text, no blood."
KHONG_ANH_MAU = CAM_DAU_TU
# 03/12 tối: anh báo Muse cứ quay lại cảnh đầu ở mỗi clip tập nhỏ → clip cùng cảnh có Anh Tư nối liền nhau: ảnh khung đầu
# là khung cuối của clip trước, luật riêng cấm dựng lại cảnh từ đầu.
CAM_NOI = ("HARD RULES, highest priority, never break any of them:\n"
           "- This clip is the DIRECT CONTINUATION of the previous clip, one unbroken moment: the attached image is the LAST "
           "FRAME of the previous clip. The video starts exactly on it: same place, same light, same camera position and "
           "distance, same people in the same positions, same props in the same hands, same walking direction; then the "
           "action simply carries on forward.\n"
           "- Never go back to the beginning of the scene, never re-establish the scene, never reset Anh Tư to where he "
           "started, never open with a new establishing shot.\n"
           "- Never insert a still photo, a posed portrait or a frozen frame; never cut or fade to another place.\n"
           "- No flags or banners, no on-screen text, no blood.")
REF_SCOPE = (" Reference photo rule: use the attached photo of Anh Tư ONLY for his face, hair, headband and clothes. Do NOT "
             "copy its background (no riverbank, no reeds, no grey sky), do NOT copy its pose (he is not standing still "
             "holding a spear), do NOT copy its framing or light: place him inside THIS scene, doing what this prompt describes.")
CAI = ("the squad leader, a gruff Lý soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather "
       "lamellar vest, knee-length trousers, barefoot, with a short sabre and a rattan shield, no helmet")
LTK = ("General Lý Thường Kiệt, a broad-shouldered man near sixty in a dark robe over armor, seen ONLY from behind, "
       "his face never visible")


# 03/12 tối: anh hỏi đồng nhất quân phục đúng thời → luật quân phục trước chỉ có trong prompt video, ảnh khung đầu
# (quyết định trang phục cả clip) chưa có; nay mọi ảnh có lính đều kèm câu quân phục ngắn, giống hệt nhau.
QUAN_PHUC = (" Period costume, the same in every image of this series (1075-1077): Lý soldiers wear short brown or indigo "
             "cotton jackets, knee-length or loose dark trousers, bare feet, topknots or cloth headbands, mostly no armor "
             "(only officers: a dark leather lamellar vest), round rattan shields, long spears, sabres, crossbows, NO metal "
             "helmets; Song soldiers wear knee-length padded cloth coats in dull red-brown, brown or grey with a sash, "
             "wide-brimmed hats or soft cloth caps, only a few in dark iron lamellar with neck-guard helmets; no plate "
             "armor, no flags or banners, no readable writing")
_CO_LINH = re.compile(r"soldier|squad leader|\{FACE\}|column|defenders|guards|army|camp|garrison|troops|horsemen|aide|rowers|war boats", re.I)


def S(name, lock, img, amb):
    them = QUAN_PHUC if _CO_LINH.search(img) else ""
    return dict(name=name, lock=lock, img=img + "," + them + (", " if them else " ") + "realistic, vertical 9:16.", amb=amb)


def C(scene, who, a, b, text, cam, **kw):
    return dict(scene=scene, who=who, line=(a, b, text), cam=cam, **kw)


# ───────────────────────── Thư viện bối cảnh ─────────────────────────
SC = {
    "TR": S("Doanh trại Thăng Long năm 1075",
            f"SCENE TR (keep IDENTICAL in every clip of this scene): a Lý army camp outside Thăng Long in 1075, thatched "
            f"barracks, weapon racks, soldiers sharpening spears in warm afternoon light; {CAI} stands by a weapon rack; "
            "Anh Tư sits alone on a log.",
            "Cinematic shot of an army camp of thatched barracks and weapon racks in warm afternoon light, soldiers "
            "sharpening spears, a gruff squad leader in a dark leather lamellar vest by a weapon rack, {FACE}, sitting on a log beside a "
            "",
            f"whetstones on iron, voices, birds, {EPIC} low"),
    "CD": S("Điện triều Lý",
            f"SCENE CD (keep IDENTICAL in every clip of this scene): a great wooden hall of the Lý court with red-lacquered "
            f"pillars and a tiled roof, morning light through the doors, rows of officials in dark robes kneeling on mats "
            f"on both sides; in the middle {LTK} steps forward and bows toward the raised dais at the far end, where the young Lý king, a boy of about ten in a yellow robe, sits on a golden throne, very small, far away and out of focus, a soft blur, his face never visible.",
            "Epic cinematic shot of a great wooden hall with red-lacquered pillars, morning light through the doors, rows "
            "of officials in dark robes kneeling on both sides, a broad general in a dark robe over armor seen only from "
            "behind stepping forward in the middle toward a raised dais at the far end where a small boy king in a yellow robe sits on a golden throne, far away, out of focus, a soft blur",
            f"silence, rustling robes, a single bell, {EPIC} solemn"),
    "BT": S("Cửa biển, thủy quân lên đường",
            "SCENE BT: a wide river mouth at dawn opening to the sea, hundreds of Lý wooden war boats with rowers and "
            "matting sails pushing off from the beach in long lines, mist on the water, green mountains behind.",
            "Epic cinematic shot of a wide river mouth at dawn opening to the sea, hundreds of wooden war boats with rowers "
            "and matting sails pushing off from the beach in long lines, mist, green mountains behind",
            f"surf, hundreds of oars, shouted commands, {EPIC} rising"),
    "SB": S("Trên thuyền giữa biển",
            f"SCENE SB (keep IDENTICAL in every clip of this scene): on board a Lý war boat about 15 m long on a choppy grey "
            f"sea, rowers pulling, spray over the side, other boats around; {CAI} stands at the bow; Anh Tư sits at an oar "
            f"looking seasick.",
            "Cinematic shot on board a wooden war boat on a choppy grey sea, rowers pulling, spray over the side, other "
            "boats around, a gruff squad leader at the bow, {FACE}, at an oar looking seasick",
            "waves, creaking oars, wind"),
    "KC": S("Khâm Châu lúc rạng sáng",
            "SCENE KC (keep IDENTICAL in every clip of this scene): the walled port town of Khâm Châu on the Song coast at "
            "grey dawn, a beach with landed Lý war boats, a brick town gate standing open, a few Song guards in red-brown padded "
            "coats half asleep; Lý soldiers wade ashore with shields and spears.",
            "Epic cinematic shot at grey dawn of a walled Chinese port town with an open brick gate, a beach with landed "
            "wooden war boats, a few sleepy guards in padded coats, soldiers with rattan shields wading ashore",
            f"surf, footsteps in sand, a startled dog, {EPIC} tense"),
    "DN": S("Đường núi biên giới",
            f"SCENE DN (keep IDENTICAL in every clip of this scene): a mountain road through green limestone hills on the "
            f"northern border, a long column of Lý foot soldiers marching; at the roadside a wooden notice board with a "
            f"sheet of paper showing only blurred ink marks; Anh Tư at the roadside with a pot of glue and a "
            f"roll of papers; {CAI} nearby.",
            "Cinematic shot of a mountain road through green limestone hills, a long column of foot soldiers marching, a "
            "wooden notice board at the roadside with a paper showing only blurred marks, {FACE}, with a pot of glue and a "
            "roll of papers, a gruff squad leader nearby",
            f"marching feet, birds, wind, {EPIC} steady"),
    "UC": S("Chân thành Ung Châu",
            f"SCENE UC (keep IDENTICAL in every clip of this scene): the foot of the tall grey brick walls of Ung Châu, "
            f"about 10 m high, five times a man's height, with crenellations; the Lý siege camp spread before it, piles of "
            f"earth sacks, siege ladders on wheels, soldiers behind rattan shields; {CAI} directs the work; Anh Tư carries "
            f"earth sacks on a shoulder pole.",
            "Epic cinematic shot at the foot of tall grey brick city walls about 10 m high with crenellations, a siege "
            "camp before it with piles of earth sacks and wheeled siege ladders, soldiers behind rattan shields, a gruff "
            "squad leader, {FACE}, carrying earth sacks on a shoulder pole",
            f"shovels, shouted orders, distant drums, {EPIC} grim"),
    "UT": S("Trên mặt thành Ung Châu",
            "SCENE UT: dawn on top of the brick wall of Ung Châu after the siege, the long earth ramp reaching up to the "
            "crenellations, the Lý camp below, smoke from the town; Anh Tư stands on the wall, exhausted.",
            "Cinematic dawn shot on top of a brick city wall, a long earth ramp reaching up to the crenellations, a siege "
            "camp below, smoke from the town, {FACE}, standing exhausted on the wall",
            f"wind, distant voices, the bamboo flute motif of {EPIC}"),
    "NS": S("Sông Như Nguyệt nhìn từ trên cao",
            "SCENE NS: the Như Nguyệt river (a stretch of the Cầu river) winding through a green plain, about 100 m wide; "
            "along the whole south bank a long earth rampart with many rows of sharpened bamboo fences; on the north bank "
            "the vast Song camp with tents and wooden traction trebuchets.",
            "Epic aerial of a winding river about 100 m wide through a green plain, a long earth rampart with many rows of "
            "sharpened bamboo fences along the south bank, a vast army camp with tents and wooden traction trebuchets on the north "
            "bank",
            f"wind, distant drums from both banks, {EPIC} wide and tense"),
    "NB": S("Lũy bờ nam Như Nguyệt",
            f"SCENE NB (keep IDENTICAL in every clip of this scene): on the earth rampart along the south bank of the Như "
            f"Nguyệt river, about 3 m high, topped and fronted by many rows of sharpened bamboo fences; Lý soldiers with "
            f"rattan shields and crossbows behind it; across the 100 m river the Song camp; {CAI} on the rampart; Anh Tư "
            f"stands among them.",
            "Cinematic shot on a 3 m earth rampart along a river bank fronted by rows of sharpened bamboo fences, soldiers "
            "with rattan shields and crossbows behind it, an army camp across the river, a gruff squad leader, {FACE}",
            f"wind in bamboo, river, distant camp noise, {EPIC} low"),
    "TB": S("Trại Tống bờ bắc",
            "SCENE TB (keep IDENTICAL in every clip of this scene): the large Song army camp on the north bank of the Như "
            "Nguyệt, rows of grey tents, horse lines, wooden traction trebuchets aimed across the river, Song soldiers in red-brown "
            "padded coats, some tired and sick sitting by small cooking fires.",
            "Epic cinematic shot of a large army camp on a river bank, rows of grey tents, horse lines, wooden traction trebuchets "
            "aimed across the river, soldiers in dull red-brown padded coats (a few dark iron lamellar vests), some tired and sick by small cooking fires",
            f"creaking trebuchets, horses, coughing, wind, {EPIC} heavy"),
    "BI": S("Biển, thủy quân Lý Kế Nguyên",
            "SCENE BI: the open sea off the northern coast, grey waves, a line of Lý war boats commanded by Lý Kế Nguyên "
            "(seen only from far away) blocking a fleet of big Song ships with matting sails.",
            "Epic cinematic shot of the open sea with grey waves, a line of wooden war boats blocking a fleet of big ships "
            "with matting sails",
            f"wind, waves, drums, {EPIC} driving"),
    "DT": S("Đền bên sông ban đêm",
            f"SCENE DT (keep IDENTICAL in every clip of this scene): night at a small old temple on the river bank behind "
            f"the rampart, a curved tiled roof, incense smoke drifting out of the open doors in warm candlelight, an altar "
            f"inside with no statue visible; Lý soldiers kneel quietly outside listening; Anh Tư kneels among them.",
            "Cinematic night shot of a small old temple with a curved tiled roof on a river bank, incense smoke drifting "
            "out of open doors in warm candlelight, soldiers kneeling quietly outside, {FACE}, kneeling among them",
            f"crickets, the river, a faint temple bell, {EPIC} very soft and sacred"),
    "GH": S("Bến sông giảng hòa",
            f"SCENE GH (keep IDENTICAL in every clip of this scene): a misty spring morning on the Như Nguyệt river, a "
            f"small Lý boat with two envoys in dark robes crossing toward the north bank; on the south rampart {CAI}, "
            f"and Anh Tư watch.",
            "Cinematic misty spring morning on a river, a small boat with two envoys in dark robes crossing toward the far "
            "bank, on the near rampart a gruff squad leader and {FACE}, watching",
            f"soft water, birds, {EPIC} gentle"),
    "HB": S("Bờ biển nước nông, học bơi",
            f"SCENE HB (keep IDENTICAL in every clip of this scene): a calm shallow beach at sunset, waist-deep water; "
            f"Anh Tư tries to learn to swim alone; war boats pulled up on the sand behind.",
            "Cinematic sunset shot of a calm shallow beach, {FACE}, waist-deep in the water trying to swim alone, wooden war boats pulled up on the sand behind",
            "gentle surf, splashing, gulls"),
}


def scenes_for(clips):
    return {k: SC[k] for k in dict.fromkeys(c["scene"] for c in clips)}


def dang(tieu_de, mo_ta, hoi, ghim, tra_loi, the, nguon="Đại Việt sử ký toàn thư, Việt sử lược, Tống sử",
         icon="⚔️", alt=None, fb=None, tag_tt="#lythuongkiet"):
    return dict(tieu_de=tieu_de, icon=icon, tag_tt=tag_tt, hook_alt=alt or [tieu_de], mo_ta=mo_ta, hoi=hoi, ghim=ghim,
                tra_loi=tra_loi, nguon=nguon, the=the + ", lý thường kiệt, nhà lý, kháng chiến chống tống",
                fb=fb or mo_ta)


COMMON = dict(loat="Như Nguyệt 1077", loat_tag="#nhunguyet1077", loat_fb="#NhuNguyet1077", tag="#lythuongkiet",
              tag_fb="#LyThuongKiet", base_t=BASE_LY, dir=HERE,
              the_duoi="như nguyệt 1077, sông như nguyệt", so_tieu_de=True, khong_mit=True, khong_anh_mau=KHONG_ANH_MAU,
              cam_dau=CAM_DAU, ref_scope=REF_SCOPE, cam_noi=CAM_NOI)


def ep(key, so, slug, title, era, hook, end, clips, mach, lich_su, d, nho=False):
    e = dict(COMMON, so=so, base=f"nn1077-{key}-{slug}", title=title, era=era, hook=hook, end=end, clips=clips,
             scenes=scenes_for(clips), mach=mach, lich_su=lich_su, dang=d,
             loai="tập nhỏ" if nho else "tập", tong="/10", gio="12h trưa" if nho else "19h tối",
             dat_xem=("tập nhỏ, đăng 12h" if nho else "tập chính, đăng 19h") + f" · {len(clips)} clip")
    return e


EPS = {}

# ═════════════════════════ TẬP CHÍNH ═════════════════════════
EPS["c1"] = ep("c1", "1", "ngoi-yen-doi-giac", "Ngồi yên đợi giặc?", "1075, the eve of the war with the Song",
               "POV: Giặc sắp sang / mà tướng mình bảo / sang đánh trước", "Follow để xem / Khâm Châu, Liêm Châu →", [
    C("TR", "cai", 0.4, 9.2, "Có tin từ biên giới: / nhà Tống tích lương, / luyện quân, / đóng thuyền. / Sắp sang đánh mình rồi.",
      "the squad leader by the weapon rack gives the news to the soldiers in a low, grim voice; Anh Tư is out of frame",
      label="Thăng Long · năm 1075", end="the squad leader by the weapon rack"),
    C("TR", "tu", 0.4, 9.2, "Giặc sắp sang / thì mình đóng cửa, / giấu gạo, / chạy lên núi… / em thuộc bài này rồi / các bác ạ.",
      "medium shot of Anh Tư on the log whispering to Mít, counting the steps on his fingers with a confident mild smile; only Anh Tư speaks",
      end="Anh Tư counting on his fingers"),
    C("CD", "narr", 0.8, 9.2, "Nhưng Thái úy / Lý Thường Kiệt / không chờ giặc đến. / Ông tâu với triều đình / một câu / mà sử còn chép lại.",
      "slow push-in down the hall between the kneeling officials toward the general, see the spectacle below; he is seen only from behind",
      chuyen="fade:0.5", spec="0-4s close on rows of officials' hands resting on their knees, utterly still; 4-10s the camera glides down the length of the hall as the general steps forward alone into a shaft of morning light and bows toward the dais, where the boy king sits far away on the golden throne, a small blurred figure",
      end="the general from behind in the shaft of light"),
    C("CD", "lk", 1.2, 8.8, "Ngồi yên đợi giặc / không bằng / đem quân ra trước / để chặn / mũi nhọn của giặc.",
      "from behind Lý Thường Kiệt as he raises his head and speaks each word slowly and firmly to the hall; the officials look up; his face never visible"),
    C("TR", "tu", 0.4, 9.2, "Đánh sang trước à? / Em tưởng / chỉ được giữ nhà. / Hóa ra giữ nhà / cũng có nhiều kiểu. / Căng đét!",
      "medium shot of Anh Tư jumping up from the log, eyes wide, whispering to Mít, then a mild excited smile; only Anh Tư speaks",
      chuyen="fade:0.3", end="Anh Tư standing, excited"),
    C("BT", "narr", 0.8, 9.2, "Cuối năm 1075, / quân Lý chia hai đường: / thủy quân vượt biển, / bộ binh / vượt núi biên giới.",
      "grand aerial at dawn, see the spectacle below", chuyen="fade:0.5",
      spec="0-4s low over the surf as the bows of war boats push off the sand one after another; 4-10s the drone rises to reveal hundreds of boats in long lines heading out to sea, and far inland a long column of foot soldiers winding into the mountains",
      end="the fleet heading out to sea, the column in the mountains"),
    C("SB", "cai", 0.4, 9.2, "Thằng Tư / theo thuyền đi biển. / Say sóng / thì nôn ra ngoài mạn, / đừng nôn vào thuyền!",
      "the squad leader at the bow turns and points sternly over the side, then back at the deck; Anh Tư is out of frame",
      end="the squad leader pointing over the side"),
    C("SB", "tu", 0.4, 9.2, "Trên bờ / em đánh giặc giỏi lắm… / lên thuyền / em đánh nhau / với chính cái bụng mình.",
      "medium shot of Anh Tư pale at his oar, clutching his stomach, speaking weakly to the camera while Mít pats his back; only Anh Tư speaks",
      end="Anh Tư clutching his stomach"),
    C("BT", "narr", 0.8, 9.2, "Hàng trăm chiến thuyền / rẽ sóng lên phía bắc. / Đích đến: / Khâm Châu, Liêm Châu, / rồi Ung Châu.",
      "sweeping aerial over the sea, see the spectacle below",
      spec="the fleet in long lines cuts through grey waves along a green coast, the sun breaking through clouds; the camera races low between two boats as rowers pull in rhythm, then climbs high to show the coast stretching north",
      end="the fleet along the coast heading north"),
    C("SB", "tu", 0.4, 9.2, "Đi đánh / mà như đi cứu nhà mình. / Chặn từ cửa / thì trong nhà / mới yên. / Mai em kể tiếp.",
      "medium shot of Anh Tư at his oar, recovered, looking out at the coast, then at the camera, calm, faint smile; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư at his oar looking out to sea"),
], ["**Mở bằng cai đội** báo tin nhà Tống chuẩn bị đánh; Anh Tư tưởng lại \"giấu gạo, chạy lên núi\"; Lý Thường Kiệt (chỉ từ phía sau) tâu câu nổi tiếng; Anh Tư: \"hóa ra giữ nhà cũng có nhiều kiểu\".",
    "**Cảnh lớn:** điện triều (clip 3); thủy quân lên đường, bộ binh vào núi (clip 6); hạm đội dọc bờ biển (clip 9).",
    "**Trò cười:** say sóng: \"lên thuyền em đánh nhau với chính cái bụng mình\"."],
   ["**✱ Sử chép (B, đối chiếu nguyên văn trước khi quay):** Lý Thường Kiệt chủ trương \"ngồi yên đợi giặc không bằng đem quân ra trước để chặn mũi nhọn của giặc\" (*Việt sử lược*, *Toàn thư*).",
    "**Sử chép (A):** cuối năm 1075 quân Lý chia đường thủy, đường bộ đánh sang đất Tống (Khâm Châu, Liêm Châu, Ung Châu); sử Tống cũng chép. Số quân các nguồn ghi khác nhau, video không nêu số.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại ngoài câu của Lý Thường Kiệt."],
   dang("Ngồi yên đợi giặc?", "Năm 1075, có tin nhà Tống tích lương, luyện quân chuẩn bị đánh Đại Việt. Thái úy Lý Thường Kiệt không chờ: \"ngồi yên đợi giặc không bằng đem quân ra trước để chặn mũi nhọn của giặc\" ⚔️ Anh Tư thì… say sóng ngay chuyến đầu.",
        "Theo bạn, đánh trước để giữ nhà là đúng hay liều?", "Tập 2 ngày mai 19h: Khâm Châu, Liêm Châu. 12h trưa mai có tập nhỏ: dán bố cáo dọc đường 📜",
        ["(Về câu nói) \"Câu 'ngồi yên đợi giặc không bằng đem quân ra trước để chặn mũi nhọn của giặc' được sử chép là chủ trương của Lý Thường Kiệt năm 1075.\"",
         "(Về số quân) \"Các nguồn ghi số quân khác nhau nên video không nêu con số.\""],
        "ngồi yên đợi giặc, tiên phát chế nhân, 1075", alt=["Ngồi yên đợi giặc / không bằng / đánh trước", "POV: Lần đầu đi biển / đánh nhau với cái bụng"]))

EPS["c2"] = ep("c2", "2", "kham-chau-liem-chau", "Khâm Châu, Liêm Châu", "late 1075 to early 1076, on the Song coast",
               "Đến trước giờ giặc dậy / là thắng một nửa", "Follow để xem / 42 ngày vây Ung Châu →", [
    C("KC", "narr", 0.8, 9.2, "Cuối năm 1075, / thủy quân Lý / đổ bộ Khâm Châu / lúc trời chưa sáng.",
      "low on the water then rising, see the spectacle below", label="Khâm Châu · cuối năm 1075",
      spec="0-4s close on the water as dozens of boat bows slide silently onto the sand in the grey mist; 4-10s the camera rises as hundreds of soldiers jump into the shallows and wade ashore holding shields over their heads toward the dark town walls",
      end="soldiers wading ashore toward the town walls"),
    C("KC", "tu", 0.4, 9.2, "Nhảy xuống nước / sâu đến ngực… / quen rồi. / Hai trăm năm nữa / em còn ngâm / ở Bạch Đằng cơ.",
      "medium shot of Anh Tư wading chest-deep toward the beach holding his shield up, speaking to the camera with a mild knowing smile; Mít beside him; only Anh Tư speaks",
      end="Anh Tư wading ashore"),
    C("KC", "narr", 0.8, 9.2, "Quân Tống không ngờ / giặc đến từ biển. / Thành Khâm Châu / bị chiếm gần như / không kịp chống cự.",
      "handheld through the open gate, see the spectacle below", combat=True,
      spec="Lý soldiers run through the open brick gate; the half-asleep Song guards stand up, see the shields and spears filling the street and slowly put down their weapons; Song officials come out of a hall in sleeping robes and stop, stunned; nobody is hurt",
      end="Song guards laying down their spears in the street"),
    C("KC", "cai", 0.4, 9.2, "Không ai được / cướp nhà dân! / Kho lương thì giữ, / dân thì để yên. / Đứa nào làm trái, / tao xử.",
      "the squad leader stands in the street of the captured town and gives the order firmly to his men; Anh Tư is out of frame",
      end="the squad leader in the street"),
    C("KC", "tu", 0.4, 9.2, "Em tưởng / đánh thành là khó lắm. / Hóa ra / đến sớm hơn giặc dậy / là thắng một nửa.",
      "medium shot of Anh Tư standing in the quiet street at sunrise, yawning, then speaking to the camera; only Anh Tư speaks",
      end="Anh Tư yawning in the street"),
    C("KC", "narr", 0.8, 9.2, "Ba ngày sau, / Liêm Châu cũng thất thủ. / Hai thành ven biển / đã nằm trong tay quân Lý.",
      "aerial along the coast, see the spectacle below", chuyen="fade:0.5",
      spec="a high aerial follows the coast from one walled town to the next, the Lý war boats now lining both beaches, smoke from cooking fires, the sea calm",
      end="two walled towns on the coast, boats on the beaches"),
    C("DN", "narr", 0.8, 9.2, "Bộ binh của Tông Đản / vượt núi từ biên giới. / Hai đạo quân / hẹn nhau / vây Ung Châu.",
      "grand aerial over the mountains, see the spectacle below", chuyen="fade:0.5",
      spec="a long column of foot soldiers winds through green limestone mountains; the drone follows it over a ridge where, in the valley beyond, a second column from the coast comes to meet it at a river crossing",
      end="the two columns meeting at the river crossing"),
    C("DN", "tu", 0.4, 9.2, "Thủy quân / đi bộ lên núi… / Mít ơi, / chân tao quen chèo, / chưa quen leo dốc / chút nào.",
      "medium shot of Anh Tư climbing the mountain road beside Mít, panting, rubbing his calves; only Anh Tư speaks",
      end="Anh Tư rubbing his calves on the road"),
    C("DN", "cai", 0.4, 9.2, "Ung Châu / thành cao, hào sâu. / Tướng giữ thành / là Tô Giám, / không dễ đâu. / Chuẩn bị đánh lâu.",
      "the squad leader stops on the road and points ahead toward the distant valley, grim; Anh Tư is out of frame",
      end="the squad leader pointing ahead"),
    C("DN", "tu", 0.4, 9.2, "Hai thành đầu / dễ như ăn kẹo. / Thành thứ ba… / cai đội bảo / chuẩn bị đánh lâu. / Mai em kể.",
      "medium shot of Anh Tư on the road looking toward the distant valley, the smile fading, then speaking to the camera; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư looking ahead, serious"),
], ["**Mở bằng cảnh lớn** đổ bộ lúc trời chưa sáng; câu nối loạt cũ: \"hai trăm năm nữa em còn ngâm ở Bạch Đằng cơ\".",
    "**Không bạo lực:** chiếm thành gần như không kịp chống cự, lính Tống hạ vũ khí; cai đội cấm cướp nhà dân (hư cấu, hợp tinh thần bố cáo).",
    "**Kết bằng mồi:** \"thành thứ ba… chuẩn bị đánh lâu\"."],
   ["**Sử chép (A):** cuối năm 1075 quân Lý chiếm Khâm Châu, vài ngày sau chiếm Liêm Châu; bộ binh do Tông Đản chỉ huy tiến từ biên giới; hai đạo hội lại vây Ung Châu (*Việt sử lược*, *Toàn thư*, *Tống sử*). Nhiều tài liệu ghi Khâm Châu mất ngày 30/12/1075, Liêm Châu ngày 2/1/1076.",
    "**Hư cấu:** lệnh của cai đội, Anh Tư, lời thoại."],
   dang("Khâm Châu, Liêm Châu", "Cuối năm 1075, thủy quân Lý đổ bộ Khâm Châu lúc trời chưa sáng; ba ngày sau Liêm Châu cũng thất thủ 🌊 Anh Tư: hóa ra đến sớm hơn giặc dậy là thắng một nửa.",
        "Bạn có biết Khâm Châu, Liêm Châu nay thuộc tỉnh nào của Trung Quốc không?", "Tập 3 ngày mai 19h: 42 ngày vây Ung Châu. 12h trưa mai: tập nhỏ \"thang mây\" 🪜",
        ["(Về thời gian) \"Nhiều tài liệu ghi Khâm Châu mất ngày 30/12/1075, Liêm Châu ngày 2/1/1076.\"",
         "(Về địa danh) \"Khâm Châu, Liêm Châu, Ung Châu nay thuộc Quảng Tây, Trung Quốc.\""],
        "khâm châu, liêm châu, tông đản, 1075", alt=["POV: Đổ bộ / lúc giặc còn ngủ", "Hai thành / trong ba ngày"]))

EPS["c3"] = ep("c3", "3", "42-ngay-ung-chau", "42 ngày vây Ung Châu", "early 1076, the siege of Ung Châu",
               "POV: Bạn gánh đất / 42 ngày liền / để leo một bức tường", "Follow để xem / Ba mặt giáp công →", [
    C("UC", "tu", 0.4, 9.2, "Đây là / thành Ung Châu. / Tường cao gấp năm lần em. / Em đứng / ngửa cổ nhìn / mỏi cả gáy.",
      "medium shot of Anh Tư at the foot of the wall, tilting his head far back to look up at the crenellations, rubbing his neck, then speaking to the camera; only Anh Tư speaks",
      label="Ung Châu · đầu năm 1076", end="Anh Tư rubbing his neck under the wall"),
    C("UC", "narr", 0.8, 9.2, "Đầu năm 1076, / quân Lý / vây kín Ung Châu. / Tô Giám / đóng chặt cổng, / quyết giữ thành.",
      "grand aerial around the city, see the spectacle below",
      spec="a slow circling aerial: the square walled city with its gates shut tight, the Lý siege camp ringing it completely, tents and smoke on every side, soldiers on the walls watching",
      end="the walled city completely ringed by the siege camp"),
    C("UC", "narr", 0.8, 9.2, "Thành cao, / quân Lý / dựng thang mây, / chất từng bao đất / sát chân tường / cao dần lên mỗi ngày.",
      "time-lapse feel at the foot of the wall, see the spectacle below",
      spec="day after day in quick dissolves, lines of soldiers carry earth sacks on shoulder poles and stack them against the wall; the earth ramp grows higher with each dissolve; wheeled siege ladders are pushed up beside it",
      end="a tall earth ramp against the wall"),
    C("UC", "tu", 0.4, 9.2, "Ngày nào cũng gánh đất. / Hôm qua gánh ba mươi bao… / hôm nay / tay em / tự giơ lên / như đang gánh.",
      "medium shot of Anh Tư with no load at all, his arms still raised in the carrying position by habit, Mít staring at him; only Anh Tư speaks",
      end="Anh Tư's arms raised with nothing to carry"),
    C("UC", "cai", 0.4, 9.2, "Gánh tiếp! / Ụ đất cao bằng tường / là leo được. / Thấp một gang / là leo… / không tới.",
      "the squad leader on the ramp measures the gap to the wall top with his hand and shouts down; Anh Tư is out of frame",
      end="the squad leader measuring the gap with his hand"),
    C("UC", "narr", 0.8, 9.2, "Trên tường, quân Tống / bắn tên, thả đá / ngày đêm. / Hai bên giằng co / suốt hơn một tháng.",
      "handheld at the foot of the ramp, see the spectacle below", combat=True,
      spec="from the wall Song soldiers shoot crossbows and drop stones; the Lý soldiers raise rattan shields over their heads in a tight roof, stones bounce off with dull thuds, men keep stacking sacks under the shields; nobody is hurt on screen",
      end="a roof of rattan shields under falling stones"),
    C("UC", "tu", 0.4, 9.2, "Đá rơi cộp cộp / lên khiên. / Em đếm / được hai mươi viên… / rồi chuyển sang / đếm sao cho đỡ sợ.",
      "night, under the roof of shields: Anh Tư crouches with his shield over his head, flinching at each thud, then looks up at the stars between the shields; only Anh Tư speaks",
      combat=True, end="Anh Tư looking at the stars under his shield"),
    C("UC", "narr", 0.8, 9.2, "Ngày thứ 42, / ụ đất / đã cao bằng mặt thành. / Quân Lý / leo lên được.",
      "low angle up the ramp, see the spectacle below", chuyen="fade:0.5", combat=True,
      spec="at dawn the earth ramp finally reaches the crenellations; Lý soldiers with shields charge up the ramp and over the top in a thick column; the Song defenders step back from the wall and lower their weapons; nobody is hurt on screen",
      end="Lý soldiers pouring over the top of the wall"),
    C("UT", "narr", 0.8, 9.2, "Thành Ung Châu thất thủ. / Quân Lý phá kho, / phá lũy, / nơi quân Tống / tích lương / để đánh sang.",
      "aerial from the wall over the town, see the spectacle below",
      spec="from the top of the wall the camera rises over the town: Lý soldiers open great granaries and carry out supplies, workers pull down wooden siege stores and stockades, smoke rising; the townspeople watch from doorways, unharmed",
      end="granaries opened and stockades pulled down"),
    C("UT", "tu", 0.4, 9.2, "Bốn mươi hai ngày / gánh đất… / đứng trên tường rồi / mới thấy / mình gánh / cả một quả đồi.",
      "medium shot of Anh Tư on top of the wall at dawn, looking down at the huge ramp, then at his own shoulders, then at the camera; only Anh Tư speaks",
      end="Anh Tư on the wall looking down at the ramp"),
    C("UT", "narr", 0.8, 9.2, "Đánh xong, / quân Lý rút về nước. / Lý Thường Kiệt biết: / nhà Tống / sẽ sang báo thù.",
      "slow wide shot of the Lý army marching away south from the town, then the general far away on a hill seen only from behind looking north",
      chuyen="fadeblack:0.6", end="the general far away on a hill, seen from behind"),
], ["**Mở bằng Anh Tư** ngửa cổ nhìn tường thành (khác tập 1, 2).",
    "**Trò cười:** \"tường cao gấp năm lần em\"; gánh đất quen tay, không gánh gì tay vẫn giơ lên; \"thấp một gang là leo… không tới\"; đếm đá rơi rồi chuyển sang đếm sao.",
    "**Cảnh lớn:** vây kín thành (clip 2); ụ đất cao dần (clip 3); mái khiên dưới mưa đá (clip 6); leo qua mặt thành (clip 8). Không cảnh chết, không nhắc số người chết."],
   ["**Sử chép (A):** quân Lý vây Ung Châu khoảng 42 ngày (nhiều tài liệu ghi từ 18/1 đến 1/3/1076); tướng giữ thành là Tô Giám; thành thất thủ (*Việt sử lược*, *Toàn thư*, *Tống sử*).",
    "**✱ Dựng lại (B/C):** thang mây và chất bao đất làm ụ leo thành theo các bài viết dẫn sử Tống; đối chiếu thêm trước khi quay. Mục đích phá kho tàng, căn cứ chuẩn bị đánh sang là cách hiểu phổ biến của sử học Việt Nam.",
    "**Không nêu:** số người chết (sử Tống chép con số rất lớn, có tranh cãi), cái chết của Tô Giám.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("42 ngày vây Ung Châu", "Ung Châu thành cao, hào sâu, Tô Giám quyết giữ. Quân Lý vây 42 ngày, chất từng bao đất làm ụ cao bằng mặt thành 🧱 Anh Tư gánh đất quen tay đến mức không gánh gì tay vẫn giơ lên.",
        "Nếu là bạn, bạn chọn leo thang mây hay leo ụ đất?", "Tập 4 ngày mai 19h: phòng tuyến sông Như Nguyệt. 12h trưa mai: tập nhỏ \"sông Như Nguyệt bây giờ ở đâu?\" 🗺️",
        ["(Về thời gian vây) \"Nhiều tài liệu ghi quân Lý vây Ung Châu khoảng 42 ngày, từ 18/1 đến 1/3/1076.\"",
         "(Về cách đánh) \"Cảnh chất bao đất làm ụ là dựng lại theo sử chép về cách công thành; chi tiết từng ngày là hình dung.\""],
        "ung châu, tô giám, vây thành, 1076", alt=["Tường cao / gấp năm lần em", "42 ngày / gánh cả một quả đồi"]))

EPS["c4"] = ep("c4", "4", "phong-tuyen-nhu-nguyet", "Phòng tuyến sông Như Nguyệt", "1076, the Như Nguyệt (Cầu) river defense line",
               "POV: Bạn được giao / chặt tre / cho cả một phòng tuyến", "Follow để xem / Đêm quân Tống vượt sông →", [
    C("NS", "narr", 0.8, 9.2, "Về nước, Lý Thường Kiệt / chọn sông Như Nguyệt / làm phòng tuyến, / chặn đường quân Tống / xuống Thăng Long.",
      "grand aerial along the river, see the spectacle below", label="Sông Như Nguyệt · năm 1076",
      spec="0-4s the drone skims low over the brown river; 4-10s it rises to reveal the south bank: a long earth rampart following every bend of the river as far as the eye can see, crowded with workers and soldiers, the plain and Thăng Long's direction behind it",
      end="the rampart following the river bends"),
    C("NB", "tu", 0.4, 9.2, "Sông Như Nguyệt / bây giờ gọi là sông Cầu. / Người ta / hát quan họ ở đây… / còn em / đắp lũy ở đây.",
      "medium shot of Anh Tư on the half-built rampart with a basket of earth, gesturing at the river, speaking to the camera with a mild smile; only Anh Tư speaks",
      end="Anh Tư with a basket of earth on the rampart"),
    C("NS", "narr", 0.8, 9.2, "Dọc bờ nam, / quân dân / đắp lũy đất cao, / cắm nhiều lớp rào tre, / chặn mọi bến đò.",
      "crane down to the bank, see the spectacle below", chuyen="fade:0.5",
      spec="soldiers and villagers in long lines pass baskets of earth up the rampart; others drive rows of sharpened bamboo stakes into the slope in tight layers; at an old ferry landing the boats are dragged away and the landing is blocked with stakes",
      end="rows of sharpened bamboo along the rampart"),
    C("NB", "cai", 0.4, 9.2, "Tư, Mít! / Cắm dày vào! / Thưa một gang / là giặc lách qua được. / Tre đâu, / chặt thêm tre!",
      "the squad leader shakes a loose bamboo stake, frowns and shouts toward Anh Tư and Mít out of frame; Anh Tư is out of frame",
      end="the squad leader shaking a loose stake"),
    C("NB", "tu", 0.4, 9.2, "Em chặt tre / cả buổi sáng, / tay phồng như bánh bao. / Tre làng em / chắc trọc hết rồi.",
      "medium shot of Anh Tư showing his blistered palms to the camera, a big pile of cut bamboo behind him, Mít still chopping; only Anh Tư speaks",
      end="Anh Tư showing his blistered palms"),
    C("BI", "narr", 0.8, 9.2, "Ngoài biển, / Lý Kế Nguyên / chặn thủy quân Tống, / để quân bộ của giặc / không có thuyền / vượt sông.",
      "grand sea aerial, see the spectacle below", chuyen="fade:0.5",
      spec="on the open sea a line of Lý war boats spreads across a channel between islands; the big Song ships with matting sails appear, slow and turn back as the line closes; the camera rises to show the channel blocked",
      end="the Song ships turning back before the line of boats"),
    C("NS", "narr", 0.8, 9.2, "Cuối năm 1076, / Quách Quỳ, Triệu Tiết / dẫn quân Tống / kéo đến bờ bắc.",
      "grand aerial over the north bank, see the spectacle below", chuyen="fade:0.5",
      spec="a vast Song army in dull red-brown padded coats (a few dark iron lamellar vests) marches out of the hills onto the north bank, column after column, horses and carts, and begins pitching rows of grey tents and raising wooden traction trebuchets facing the rampart across the river",
      end="the Song camp spreading along the north bank"),
    C("NB", "tu", 0.4, 9.2, "Bên kia / trại giặc san sát / như cái chợ. / Bên này / tụi em nấp sau lũy / như nấp sau quầy hàng.",
      "medium shot of Anh Tư peeking over the rampart at the camp across the river, then ducking down beside Mít and speaking to the camera; only Anh Tư speaks",
      end="Anh Tư ducking behind the rampart"),
    C("NB", "cai", 0.4, 9.2, "Không ai / được bơi sang / khiêu khích! / Giữ lũy. / Giặc muốn qua sông / thì để nó tự tìm thuyền.",
      "the squad leader walks along the rampart behind his men and gives the order in a low voice; Anh Tư is out of frame",
      end="the squad leader walking along the rampart"),
    C("NB", "tu", 1.4, 9.3, "Hai bên / nhìn nhau qua sông. / Ai sang trước / người ấy thiệt. / Thế là / cả hai cùng… chờ.",
      "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot on the rampart at sunset, chin on his hands, looking across the river, then at the camera",
      chuyen="fadeblack:0.5", spec="0-1.4s the drone rises over the river at sunset showing the two banks facing each other, then settles on Anh Tư",
      end="Anh Tư on the rampart at sunset"),
], ["**Mở bằng cảnh lớn** dọc phòng tuyến; Anh Tư nói từ góc nhìn hôm nay: \"sông Như Nguyệt bây giờ gọi là sông Cầu… người ta hát quan họ ở đây, còn em đắp lũy ở đây\".",
    "**Trò cười:** chặt tre tay phồng như bánh bao, tre làng trọc hết; trại giặc như cái chợ, bên này nấp sau lũy như nấp sau quầy hàng; \"ai sang trước người ấy thiệt, thế là cả hai cùng… chờ\".",
    "**Cảnh lớn:** lũy theo khúc sông (clip 1, 3); Lý Kế Nguyên chặn thủy quân ngoài biển (clip 6); quân Tống kéo đến bờ bắc (clip 7)."],
   ["**Sử chép (A):** Lý Thường Kiệt lập phòng tuyến dọc sông Như Nguyệt (một khúc sông Cầu); Lý Kế Nguyên chặn thủy quân Tống ngoài biển; cuối năm 1076 quân Tống do Quách Quỳ, Triệu Tiết chỉ huy kéo đến bờ bắc (*Toàn thư*, *Việt sử lược*, *Tống sử*).",
    "**Dựng lại:** hình dáng lũy đất, các lớp rào tre (sử nói có đắp lũy, đóng cọc; chi tiết là hình dung).",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("Phòng tuyến sông Như Nguyệt", "Về nước, Lý Thường Kiệt chọn sông Như Nguyệt (nay là sông Cầu) làm phòng tuyến chặn đường quân Tống xuống Thăng Long 🎋 Quân dân đắp lũy, cắm rào tre nhiều lớp; Anh Tư chặt tre đến phồng cả tay.",
        "Quê bạn có gần sông Cầu không?", "Tập 5 ngày mai 19h: đêm quân Tống vượt sông. 12h trưa mai: tập nhỏ \"lính gác hai bờ\" 👀",
        ["(Về vị trí) \"Sông Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh.\"",
         "(Về Lý Kế Nguyên) \"Lý Kế Nguyên chỉ huy thủy quân chặn đường thủy quân Tống ngoài biển, nên quân Tống trên bộ thiếu thuyền vượt sông.\""],
        "sông như nguyệt, sông cầu, phòng tuyến, lý kế nguyên, quách quỳ, 1076", alt=["POV: Chặt tre / cho cả một phòng tuyến", "Bên kia như cái chợ / bên này như quầy hàng"]))

EPS["c7"] = ep("c7", "7", "dem-vuot-song", "Đêm quân Tống vượt sông", "early 1077, the Song crossing of the Như Nguyệt",
               "Đá to bằng cái nồi / bay qua sông / suốt ngày đêm", "Follow để xem / Nam quốc sơn hà →", [
    C("TB", "narr", 0.8, 9.2, "Quân Tống / dựng máy bắn đá / bờ bắc, / ném đá / sang lũy bên này / suốt ngày đêm.",
      "grand shot along the trebuchets, see the spectacle below", label="Như Nguyệt · đầu năm 1077",
      spec="a row of huge wooden traction trebuchets on the north bank; teams of Song soldiers haul on the ropes, the long arms swing up and hurl stones the size of cooking pots high across the river; the camera follows one stone arcing over the water toward the rampart",
      end="a stone arcing across the river"),
    C("NB", "tu", 0.4, 9.2, "Đá to bằng cái nồi / bay qua sông. / Em nấp sau lũy / mà nghe / như trời đang ném / cả cái bếp.",
      "medium shot of Anh Tư crouching behind the rampart with his hands over his head as stones thud into the earth nearby, then peeking at the camera; only Anh Tư speaks",
      combat=True, end="Anh Tư crouching, a stone embedded in the earth nearby"),
    C("TB", "narr", 0.8, 9.2, "Rồi một đêm, / quân Tống / kết bè, bắc cầu, / lặng lẽ / vượt sông Như Nguyệt, / đánh thẳng vào lũy.",
      "night, low on the water, see the spectacle below", chuyen="fadeblack:0.4", combat=True,
      spec="in the dark Song soldiers push bamboo rafts and a floating bridge of lashed boats across the river; hundreds cross silently, shields raised, and climb the south bank toward the bamboo fences; torches flare up on the rampart as the alarm is raised",
      end="Song soldiers reaching the bamboo fences in the torchlight"),
    C("NB", "cai", 0.4, 9.2, "Giặc lên bờ rồi! / Giữ hàng rào! / Khiên lên trước, / giáo theo sau! / Không ai được lùi!",
      "night, torchlight: the squad leader on the rampart raises his shield and shouts the order, pushing his men into line; Anh Tư is out of frame",
      combat=True, end="the squad leader with his shield raised in the torchlight"),
    C("NB", "narr", 0.8, 9.2, "Quân Tống / phá được mấy lớp rào, / tràn qua lũy. / Quân Lý / phải lùi lại / một đoạn.",
      "handheld at shoulder height in the dark, see the spectacle below", combat=True,
      spec="the Song soldiers hack through the bamboo fences and push over the rampart with tall shields; the Lý line bends and steps back in order, shields locked, spears forward; torches fall and flicker on the ground; heavy, clumsy, realistic; nobody is shown hurt",
      end="the Lý shield line stepping back in order"),
    C("NB", "tu", 0.4, 9.2, "Lùi! Lùi! / Không phải chạy, / là lùi có hàng lối. / Cai đội dặn: / lùi mà không vỡ / mới là lùi giỏi.",
      "handheld close on Anh Tư in the shield line, stepping backward with Mít shoulder to shoulder, out of breath; only Anh Tư speaks",
      combat=True, end="Anh Tư and Mít stepping back shoulder to shoulder"),
    C("NB", "narr", 0.8, 9.2, "Lý Thường Kiệt / tung quân / đánh vào hai bên sườn. / Quân Tống / bị dồn / ra sát bờ sông.",
      "wide night shot from above, see the spectacle below; the general is seen only from behind, far away", combat=True,
      spec="from both flanks fresh Lý troops with torches pour along the rampart and close in on the Song force like two arms; the general, seen only from behind, points with his sword from a mound; the Song soldiers are pressed back toward the water's edge",
      end="the Song force pressed against the river"),
    C("TB", "narr", 0.8, 9.2, "Quân Tống / phải xuống bè / rút về bờ bắc / trước khi trời sáng. / Lũy / lại về tay quân Lý.",
      "dawn over the river, see the spectacle below", chuyen="fade:0.5", combat=True,
      spec="in the grey dawn the Song soldiers climb back onto the rafts and pole across to the north bank; the floating bridge is cut loose and drifts; on the south bank the Lý soldiers stand along the broken fences; nobody falls into the water",
      end="rafts reaching the north bank at dawn"),
    C("NB", "tu", 0.4, 9.2, "Sáng ra / lại cắm tre. / Đêm qua / giặc nhổ mười cây, / sáng nay / em cắm hai mươi.",
      "morning: Anh Tư hammers new bamboo stakes into the broken fence beside Mít, then turns to the camera; only Anh Tư speaks",
      end="Anh Tư hammering a new stake"),
    C("NB", "cai", 0.4, 9.2, "Cắm thêm tre, / đắp lại lũy. / Nó qua được một lần / thì sẽ thử lần nữa. / Đêm nay / không ai được ngủ say.",
      "the squad leader walks along the repaired fence, checks each stake, and speaks low and grim; Anh Tư is out of frame",
      end="the squad leader checking the repaired fence"),
    C("NB", "tu", 0.4, 9.2, "Đánh đêm / chẳng thấy mặt ai. / Sáng ra chỉ thấy / tre gãy, khiên mẻ… / và chân em / vẫn còn đủ hai.",
      "medium shot of Anh Tư sitting on the rampart, looking at his dented shield, then checking his own two feet, then at the camera with a tired mild smile; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư looking at his feet"),
], ["**Mở bằng máy bắn đá** (cảnh lớn); giao tranh thực tế như tập 8 Bạch Đằng: máy cầm tay ngang vai, nặng, vụng, không máu, không ai chết.",
    "**Trung thực với sử:** quân Tống có lúc phá được rào, tràn qua lũy, quân Lý phải lùi rồi mới phản công (không tô hồng).",
    "**Trò cười:** đá to bằng cái nồi \"như trời đang ném cả cái bếp\"; \"lùi mà không vỡ mới là lùi giỏi\"; giặc nhổ mười cây, em cắm hai mươi; \"chân em vẫn còn đủ hai\"."],
   ["**Sử chép (A):** quân Tống dùng máy bắn đá, làm cầu, bè vượt sông Như Nguyệt, có lúc phá được phòng tuyến; quân Lý phản công đẩy lui (*Toàn thư*, *Việt sử lược*, *Tống sử*; các nguồn chép chi tiết khác nhau).",
    "**Dựng lại:** diễn biến từng giờ trong đêm, cách vượt sông bằng bè và cầu thuyền.",
    "**Không nêu:** tên và cái chết của các tướng hai bên trong các trận này.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("Đêm quân Tống vượt sông", "Quân Tống ném đá sang suốt ngày đêm, rồi một đêm kết bè, bắc cầu vượt sông Như Nguyệt, phá được mấy lớp rào… Lý Thường Kiệt tung quân đánh hai bên sườn, dồn giặc về bè trước khi trời sáng 🌙",
        "Theo bạn, giữ phòng tuyến khó nhất là lúc nào?", "Tập 6 ngày mai 19h: Nam quốc sơn hà. 12h trưa mai: tập nhỏ \"nhặt đá giặc ném\" 🪨",
        ["(Về diễn biến) \"Sử chép quân Tống có lúc vượt sông phá được phòng tuyến, quân Lý phải phản công mới đẩy lui được; các nguồn chép chi tiết khác nhau.\""],
        "vượt sông như nguyệt, máy bắn đá, cầu phao, 1077", alt=["Đá to bằng cái nồi / bay qua sông", "Lùi mà không vỡ / mới là lùi giỏi"]))

EPS["c8"] = ep("c8", "8", "nam-quoc-son-ha", "Nam quốc sơn hà", "early 1077, a night on the Như Nguyệt front",
               "Bài thơ / vang lên giữa đêm / bên sông Như Nguyệt", "Follow để xem / Đêm vượt sông tập kích →", [
    C("NB", "tu", 0.4, 9.2, "Đêm nay / quân mình đang mỏi. / Người ta đồn / trong đền bên sông / có tiếng đọc thơ. / Em đi xem.",
      "night on the rampart: Anh Tư whispers to Mít, nodding toward a faint glow of a temple behind the rampart, then gets up; only Anh Tư speaks",
      label="Như Nguyệt · đầu năm 1077 · theo truyền tụng", end="Anh Tư getting up and looking toward the temple glow"),
    C("DT", "narr", 0.8, 9.2, "Tương truyền, / giữa lúc giằng co, / trong đền thờ / Trương Hống, Trương Hát / bên sông / vang lên bài thơ.",
      "slow push-in from the kneeling soldiers toward the open temple doors and the drifting incense smoke; nobody's lips move", chuyen="fade:0.5",
      end="incense smoke drifting out of the temple doors"),
    C("DT", "than", 1.5, 8.5, "Nam quốc sơn hà / Nam đế cư. / Tiệt nhiên định phận / tại thiên thư.",
      "very slow push-in through the incense smoke into the candlelit temple, the altar glowing, no statue visible; the kneeling soldiers outside lift their heads; nobody on screen moves their lips"),
    C("DT", "than", 1.5, 8.5, "Như hà nghịch lỗ / lai xâm phạm? / Nhữ đẳng hành khan / thủ bại hư.",
      "the camera turns from the altar to the soldiers kneeling outside in the dark, faces lit by candlelight, perfectly still, listening; nobody on screen moves their lips"),
    C("DT", "narr", 0.8, 9.2, "Nghĩa là: / sông núi nước Nam / vua Nam ở, / sách trời đã định. / Giặc nào xâm phạm / sẽ chuốc lấy bại vong.",
      "slow crane up from the temple roof over the rampart and the river in the moonlight, the enemy camp fires on the far bank; nobody's lips move",
      end="the rampart and the river in the moonlight"),
    C("DT", "tu", 0.4, 9.2, "Tao không biết chữ Hán… / nhưng nghe đến đâu / nổi da gà đến đó. / Mày nhìn tay tao này.",
      "medium shot of Anh Tư kneeling, whispering to Mít and showing him the goosebumps on his forearm, very serious; only Anh Tư speaks",
      end="Anh Tư showing his forearm"),
    C("NB", "narr", 0.8, 9.2, "Tương truyền / nghe bài thơ, / quân Lý / ai cũng phấn chấn. / Quân Tống / thì thêm lo sợ.",
      "dawn, grand slow aerial along the rampart, see the spectacle below", chuyen="fade:0.5",
      spec="at sunrise the whole length of the rampart is lined with Lý soldiers standing straight, shields up; across the river the Song sentries look over at them uneasily; mist lifts off the water between",
      end="the rampart lined with soldiers at sunrise"),
    C("NB", "narr", 0.8, 9.2, "Bài thơ / được gọi là / bản tuyên ngôn độc lập / đầu tiên. / Còn ai là tác giả, / sử học vẫn đang bàn.",
      "slow push-in on an old bamboo stake in the rampart with the river behind, morning light"),
    C("NB", "cai", 0.4, 9.2, "Thơ thì để đền đọc. / Còn mình / giữ lũy cho chắc. / Thơ hay đến mấy / mà lũy vỡ / thì cũng thành thơ buồn.",
      "the squad leader, gruff but moved, walks past his men on the rampart and slaps a shoulder; Anh Tư is out of frame",
      end="the squad leader on the rampart"),
    C("NB", "tu", 0.4, 9.2, "Từ hôm ấy, / mỗi lần cắm tre / em lại lẩm nhẩm: / Nam quốc sơn hà… / rồi quên mất câu sau.",
      "medium shot of Anh Tư hammering a bamboo stake, mouthing the first words, then stopping, frowning, scratching his head, then a mild smile to the camera; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư scratching his head"),
], ["**Tập trang nghiêm nhất loạt:** bài thơ đọc bằng nguyên văn Hán Việt (giọng vang, không ai mấp máy môi), rồi người dẫn giảng nghĩa bằng lời phỏng ý (không dùng bản dịch có bản quyền).",
    "**Gắn nhãn truyền tụng** ngay clip 1 và nói \"tương truyền\" ở clip 2, 7; clip 8 nói rõ tác giả còn đang bàn.",
    "**Trò cười nhẹ, đúng mực:** chỉ ở clip cuối (\"lẩm nhẩm Nam quốc sơn hà… rồi quên mất câu sau\") và câu cai đội \"thơ hay đến mấy mà lũy vỡ thì cũng thành thơ buồn\"."],
   ["**Truyền tụng (C):** chuyện bài thơ vang lên từ đền thờ Trương Hống, Trương Hát bên sông Như Nguyệt trong cuộc kháng chiến chống Tống (các sách như *Việt điện u linh*, *Lĩnh Nam chích quái* chép; có bản gắn với thời Lê Hoàn).",
    "**Nguyên văn bài thơ** (Hán Việt) là văn bản cổ, không có bản quyền. Lời giảng nghĩa trong video là phỏng ý.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("Nam quốc sơn hà", "Tương truyền, giữa lúc giằng co trên sông Như Nguyệt, trong đền thờ bên sông vang lên bài thơ: \"Nam quốc sơn hà Nam đế cư…\" 🇻🇳 Anh Tư không biết chữ Hán, nhưng nghe đến đâu nổi da gà đến đó.",
        "Bạn còn thuộc nguyên văn bài Nam quốc sơn hà không? Viết thử câu thứ ba nhé!", "Tập 7 ngày mai 19h: đêm vượt sông tập kích. 12h trưa mai: tập nhỏ \"bài thơ ai viết?\" 📜",
        ["(Về tác giả) \"Bài thơ thường được gắn với Lý Thường Kiệt, nhưng sách cũ không ghi tên người viết và có bản gắn với thời Lê Hoàn; video nói 'tương truyền'.\"",
         "(Về nguyên văn) \"Nam quốc sơn hà Nam đế cư / Tiệt nhiên định phận tại thiên thư / Như hà nghịch lỗ lai xâm phạm / Nhữ đẳng hành khan thủ bại hư.\""],
        "nam quốc sơn hà, bài thơ thần, tuyên ngôn độc lập đầu tiên, đền trương hống trương hát", icon="📜",
        alt=["Nam quốc sơn hà / Nam đế cư", "Không biết chữ Hán / mà nổi da gà"],
        nguon="Việt điện u linh, Lĩnh Nam chích quái (truyền tụng); Đại Việt sử ký toàn thư"))

EPS["c9"] = ep("c9", "9", "tap-kich-dem", "Đêm vượt sông tập kích", "early 1077, the Lý night raid across the Như Nguyệt",
               "Gần sáu mươi tuổi / ông vẫn đích thân / vượt sông đánh đêm", "Follow để xem / tập cuối: Giảng hòa →", [
    C("TB", "narr", 0.8, 9.2, "Bờ bắc, / trại Tống / ngày một im lặng. / Thuyền không tới, / lương cạn dần, / bệnh dịch lan ra.",
      "slow sad crane over the Song camp, see the spectacle below", label="Bờ bắc Như Nguyệt · đầu năm 1077",
      spec="the once crowded camp is quiet: soldiers sit wrapped in blankets coughing by tiny fires, empty rice sacks, thin horses, a long line waiting at a small pot; on the river no boats arrive",
      end="tired Song soldiers by tiny fires"),
    C("NB", "tu", 0.4, 9.2, "Mày thấy không, / khói bếp bên kia / mỗi ngày một ít. / Hồi ở Ung Châu / tao cũng đói thế. / Thương thì thương…",
      "medium shot of Anh Tư on the rampart beside Mít, looking at the thin smoke across the river, serious, whispering; only Anh Tư speaks",
      end="Anh Tư looking at the thin smoke across the river"),
    C("NB", "cai", 0.4, 9.2, "Đêm nay / Thái úy / đích thân dẫn quân / vượt sông / đánh vào trại giặc. / Đội mình đi theo.",
      "dusk: the squad leader gathers his men behind the rampart and gives the order in a low voice, pointing across the river; Anh Tư is out of frame",
      chuyen="fade:0.5", end="the squad leader pointing across the river"),
    C("NB", "tu", 0.4, 9.2, "Đi đánh đêm / phải im lặng. / Mà tim em / đập to quá… / chắc bên kia / nghe thấy mất.",
      "night, in a small boat crossing the dark river: close on Anh Tư pressing a hand on his own chest, whispering to the camera; Mít rows silently; only Anh Tư speaks",
      end="Anh Tư with his hand on his chest in the boat"),
    C("TB", "narr", 0.8, 9.2, "Quân Lý / vượt sông trong đêm, / đánh thẳng vào trại / của Triệu Tiết / khi quân Tống còn ngủ.",
      "night, low on the water then over the palisade, see the spectacle below; the general is seen only from behind", combat=True, chuyen="fadeblack:0.4",
      spec="dozens of small dark boats slide onto the north bank; Lý soldiers climb the camp palisade in silence; the general, seen only from behind, raises his sword; drums suddenly boom and torches flare all along the palisade",
      end="torches flaring along the palisade"),
    C("TB", "narr", 0.8, 9.2, "Trại giặc rối loạn. / Lửa cháy kho cỏ, / ngựa sổng chuồng, / quân Tống / chạy ra / mà không thấy địch đâu.",
      "handheld through the camp at shoulder height, see the spectacle below", combat=True,
      spec="hay stores catch fire and light up the tents, horses break loose and gallop between the rows, half-dressed Song soldiers stumble out with spears looking in every direction; the Lý raiders move fast in small groups and vanish into the smoke; nobody is shown hurt",
      end="loose horses galloping through the smoky camp"),
    C("TB", "tu", 0.4, 9.2, "Ngựa sổng / chạy qua mặt em. / Em định bắt / một con về cày ruộng… / cai đội lườm, / em buông.",
      "handheld: a loose horse rushes past Anh Tư, he grabs its halter by reflex, then sees the squad leader glaring off-screen and lets go sheepishly; only Anh Tư speaks",
      combat=True, end="Anh Tư letting go of the horse"),
    C("TB", "cai", 0.4, 9.2, "Đánh xong rút ngay! / Không lấy ngựa, / không lấy đồ! / Lấy được / bao nhiêu lo sợ của giặc / là đủ.",
      "the squad leader in the firelight waves his men back toward the boats; Anh Tư is out of frame", combat=True,
      end="the squad leader waving his men back"),
    C("NS", "narr", 0.8, 9.2, "Sau trận ấy, / quân Tống / ngày càng mỏi, càng đói. / Đánh không được, / rút về thì mất mặt.",
      "dawn aerial over the river, see the spectacle below", chuyen="fade:0.5",
      spec="at dawn the camera rises over the river: thin smoke from the burnt stores on the north bank, the Song camp quiet and battered; on the south bank the rampart stands intact, small boats pulled up behind it",
      end="the battered Song camp and the intact rampart at dawn"),
    C("NB", "tu", 0.4, 9.2, "Đánh không được, / rút thì sợ mất mặt… / Thế khó nhất / là thế này đây. / Mai xem / Thái úy gỡ thế nào.",
      "medium shot of Anh Tư back on the rampart at dawn, soot on his face, looking across the river, then at the camera; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư with soot on his face"),
], ["**Mở bằng trại Tống** đói, bệnh (dựng thông cảm, không bêu riếu): Anh Tư \"hồi ở Ung Châu tao cũng đói thế, thương thì thương…\".",
    "**Cảnh lớn:** vượt sông tập kích, đuốc bùng dọc hàng rào (clip 5); trại giặc rối loạn, ngựa sổng (clip 6). Giao tranh thực tế, không máu.",
    "**Trò cười:** tim đập to sợ bên kia nghe thấy; định bắt ngựa về cày ruộng, cai đội lườm thì buông; \"lấy được bao nhiêu lo sợ của giặc là đủ\"."],
   ["**Sử chép (A):** quân Tống ở bờ bắc thiếu lương, thủy quân không tới, bệnh dịch, khí hậu khắc nghiệt (*Tống sử*, *Toàn thư*).",
    "**✱ Sử chép (B, đối chiếu trước khi quay):** Lý Thường Kiệt dẫn quân vượt sông đánh vào doanh trại Triệu Tiết (theo các bài nghiên cứu dẫn sử cũ); chi tiết đốt kho cỏ, ngựa sổng là dựng lại.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("Đêm vượt sông tập kích", "Bờ bắc, trại Tống ngày một im lặng: thuyền không tới, lương cạn, bệnh dịch lan. Một đêm, Lý Thường Kiệt đích thân dẫn quân vượt sông đánh vào trại giặc 🔥 Anh Tư thì suýt bắt một con ngựa sổng về cày ruộng.",
        "Theo bạn, đánh mà không được, rút thì mất mặt: nếu là tướng Tống bạn làm gì?", "Tập cuối ngày mai 19h: giảng hòa. 12h trưa mai: tập nhỏ \"Thái úy gần sáu mươi tuổi\" 💪",
        ["(Về trại Tống) \"Sử Tống cũng chép quân Tống ở Như Nguyệt thiếu lương, bệnh dịch, thủy quân không tới được.\"",
         "(Về trận tập kích) \"Chi tiết đốt kho cỏ, ngựa sổng là dựng lại cho dễ hình dung.\""],
        "tập kích đêm, triệu tiết, quách quỳ, trại tống, 1077", icon="🔥",
        alt=["POV: Đi đánh đêm / mà tim đập to quá", "Ngựa sổng / định bắt về cày ruộng"]))

EPS["c10"] = ep("c10", "10", "giang-hoa", "Giảng hòa", "spring 1077 to 1079, the end of the war with the Song",
               "Đang thắng thế / mà xin hòa?", "Hết loạt Như Nguyệt / Cảm ơn cả nhà!", [
    C("GH", "narr", 0.8, 9.2, "Mùa xuân 1077, / Lý Thường Kiệt / sai người / sang trại Tống / xin giảng hòa.",
      "misty river, slow tracking beside the envoys' boat, see the spectacle below", label="Như Nguyệt · mùa xuân năm 1077",
      spec="a small boat with two envoys in dark robes glides across the misty river; on the south rampart hundreds of Lý soldiers watch in silence; on the north bank Song soldiers gather at the water's edge to see it come",
      end="the envoys' boat nearing the north bank"),
    C("GH", "tu", 0.4, 9.2, "Đang thắng thế / mà xin hòa? / Ở làng em / thắng ván cờ / là bắt người thua / khao một chầu.",
      "medium shot of Anh Tư on the rampart, puzzled, whispering to Mít while watching the envoys' boat; only Anh Tư speaks",
      end="Anh Tư puzzled on the rampart"),
    C("GH", "cai", 0.4, 9.2, "Mày ngốc lắm! / Giặc thua / mà không có đường về / thì nó liều. / Mở cho nó / một con đường.",
      "the squad leader taps Anh Tư on the head out of frame and explains in a low gruff voice, looking at the far bank; Anh Tư is out of frame",
      end="the squad leader looking at the far bank"),
    C("TB", "narr", 0.8, 9.2, "Quách Quỳ / nhận lời ngay. / Quân Tống / được rút về nước / mà vẫn giữ được thể diện.",
      "inside the Song camp, see the spectacle below; the Song generals are seen only from far away", chuyen="fade:0.5",
      spec="at the edge of the Song camp the envoys bow to a group of Song officers far away; a commander nods; word spreads down the rows of tents and tired soldiers stand up, looking at each other with relief",
      end="tired Song soldiers standing up with relief"),
    C("NS", "narr", 0.8, 9.2, "Quân Tống nhổ trại, / rút lên phía bắc. / Thăng Long / vẫn yên, / quân Tống / không qua được sông.",
      "grand aerial over the north bank, see the spectacle below", chuyen="fade:0.5",
      spec="the vast camp comes down tent by tent; long columns of Song soldiers, carts and thin horses wind away north into the hills; the trebuchets stand abandoned; on the south bank the rampart lined with Lý soldiers watches them go",
      end="long columns winding away north, the rampart watching"),
    C("GH", "tu", 0.4, 9.2, "Nhìn họ đi / mà thấy… / cũng mệt như mình. / Về nhà đi các bác, / ở nhà / có người chờ.",
      "medium shot of Anh Tư on the rampart watching the columns leave, quiet and kind, speaking softly; Mít nods beside him; only Anh Tư speaks",
      end="Anh Tư watching the columns leave"),
    C("NS", "narr", 0.8, 9.2, "Nhưng quân Tống / vẫn chiếm Quảng Nguyên / ở biên giới. / Nhà Lý / kiên trì đòi lại / bằng ngoại giao.",
      "slow aerial over green border mountains, a small walled town in a valley, then an envoy column on a mountain road", chuyen="fadeblack:0.5",
      end="an envoy column on a mountain road"),
    C("NS", "narr", 0.8, 9.2, "Năm 1079, / sau nhiều lần đi sứ, / nhà Tống / trả lại Quảng Nguyên.",
      "the same small walled town in the valley at sunrise; Lý soldiers walk in through its gate peacefully as Song soldiers walk out the other way"),
    C("GH", "tu", 0.4, 9.2, "Đánh thì / mấy tháng, / đòi đất / thì mấy năm. / Ông cha mình / kiên nhẫn thật các bác ạ.",
      "medium shot of Anh Tư on the rampart, counting months and years on his fingers, then speaking to the camera with respect; only Anh Tư speaks",
      end="Anh Tư counting on his fingers"),
    C("NS", "tu", 1.4, 9.3, "Sông Như Nguyệt / giờ hiền khô. / Có ai qua sông Cầu / thì nhớ: / gần nghìn năm trước, / ở đây có một bài thơ.",
      "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot on the old rampart at sunset, the calm river behind, looking at the camera, warm faint smile",
      chuyen="fadeblack:0.6", spec="0-1.4s the drone glides along the calm river at sunset past the old rampart and settles on Anh Tư",
      end="Anh Tư on the rampart at sunset, the calm river behind"),
], ["**Kết loạt trung thực:** Lý Thường Kiệt chủ động giảng hòa, mở đường cho quân Tống rút mà giữ thể diện; nói rõ quân Tống còn chiếm Quảng Nguyên và nhà Lý đòi lại bằng ngoại giao (không tô hồng).",
    "**Trò cười:** \"đang thắng thế mà xin hòa? ở làng em thắng ván cờ là bắt người thua khao một chầu\"; cai đội: \"mày ngốc lắm\".",
    "**Tôn trọng:** quân Tống rút đi là những người mệt mỏi: \"về nhà đi các bác, ở nhà có người chờ\".",
    "**Kết:** \"có ai qua sông Cầu thì nhớ: gần nghìn năm trước, ở đây có một bài thơ\"."],
   ["**Sử chép (A):** mùa xuân 1077 Lý Thường Kiệt chủ động đề nghị giảng hòa, Quách Quỳ chấp nhận, quân Tống rút; quân Tống vẫn giữ một số vùng biên giới như Quảng Nguyên (*Toàn thư*, *Việt sử lược*, *Tống sử*).",
    "**✱ Sử chép (A, đối chiếu năm trước khi quay):** sau các lần đi sứ, khoảng năm 1079 nhà Tống trả lại Quảng Nguyên (đổi tù binh); việc định biên giới còn kéo đến năm 1084.",
    "**Lưu ý:** một số sách nước ngoài coi kết cục là chưa ngã ngũ; video chỉ nói điều chắc chắn: quân Tống không qua được sông, phải rút.",
    "**Hư cấu:** Anh Tư, cai đội, lời thoại."],
   dang("Giảng hòa", "Mùa xuân 1077, đang thắng thế, Lý Thường Kiệt lại chủ động sai người sang xin giảng hòa 🤝 Quân Tống rút về mà vẫn giữ thể diện; Quảng Nguyên thì nhà Lý kiên trì đòi lại bằng ngoại giao. Tập cuối loạt Như Nguyệt 1077.",
        "Theo bạn, đang thắng mà chủ động giảng hòa là khôn hay là hiền?", "Cảm ơn cả nhà đã theo loạt Như Nguyệt 🙏 12h trưa mai: tập nhỏ cuối \"Anh Tư hỏi cả nhà\" 👇",
        ["(Về giảng hòa) \"Lý Thường Kiệt chủ động đề nghị giảng hòa, Quách Quỳ chấp nhận ngay vì quân Tống đói, bệnh, không qua được sông.\"",
         "(Về Quảng Nguyên) \"Quân Tống còn chiếm Quảng Nguyên; nhà Lý đòi lại bằng ngoại giao, khoảng năm 1079 nhà Tống trả lại.\"",
         "(Về kết cục) \"Có sách nước ngoài coi kết cục là chưa ngã ngũ; điều chắc chắn là quân Tống không qua được sông Như Nguyệt và phải rút.\""],
        "giảng hòa 1077, quảng nguyên, quách quỳ, ngoại giao nhà lý", icon="🤝",
        alt=["Đang thắng thế / mà xin hòa?", "Thắng ván cờ / thì bắt người thua khao"]))

# ═════════════════════════ TẬP NHỎ (4 clip) ═════════════════════════
# ═════════════ Lịch 10 ngày (03/12): bối cảnh, người nói thêm cho tập nhỏ mới và hai tập chính mới ═════════════
SONG_GEN = ("two Song generals in dark iron lamellar with neck-guard helmets, seen ONLY FROM BEHIND (their faces are never "
            "visible)")
E.WHO.update(pt="THE YOUNG SONG AIDE (an unnamed fictional officer)")
E.NAME.update(pt="Lính hầu Tống")
E.VOICE.update(pt=("a tired, quiet male voice of a young Song soldier in his 20s speaking Vietnamese with a slight "
                   "foreign accent, every word clear, homesick"))
SC.update({
    "CB": S("Chợ biên giới bị đóng",
            f"SCENE CB (keep IDENTICAL in every clip of this scene): a small border market in a green limestone valley in "
            f"1074, a wooden palisade gate being closed by a few Song border guards in red-brown padded coats and soft "
            f"cloth caps, empty bamboo stalls, a few sacks of salt stacked behind the gate on the Song side; Anh Tư stands "
            f"outside the gate with an empty shoulder pole and two baskets.",
            "Cinematic shot of a small border market in a green limestone valley, a wooden palisade gate being closed by "
            "guards in red-brown padded coats, empty bamboo stalls, sacks of salt behind the gate, {FACE}, outside the "
            "gate with an empty shoulder pole and two baskets",
            "wooden gate creaking, murmuring villagers, wind, a low pulse"),
    "BM": S("Bến sông biên giới, thuyền muối bị thu",
            "SCENE BM: a river landing on the Song side of the border in 1074, a row of small wooden salt boats of the "
            "border villages tied up and guarded by Song soldiers in red-brown padded coats; local villagers in indigo "
            "cotton watch from the bank; further down the river, the same boats being refitted with oars while Song "
            "soldiers practise rowing.",
            "Cinematic shot of a river landing, a row of small wooden salt boats tied up and guarded by soldiers in "
            "red-brown padded coats, villagers in indigo cotton watching from the bank, further down soldiers practising "
            "rowing in the same boats",
            "water lapping, oars, shouted counts, a low drum"),
    "TQ": S("Lều tướng Tống trên đường hành quân",
            f"SCENE TQ (keep IDENTICAL in every clip of this scene): night inside a Song command tent on a mountain march "
            f"in early 1077: oil lamps, a low table with a map showing only blurred ink marks, {SONG_GEN}, standing on "
            f"opposite sides of the table; a YOUNG SONG AIDE, an unnamed fictional soldier in his 20s in a red-brown padded "
            f"coat, holds a lamp by the tent flap.",
            "Cinematic night shot inside an army command tent, oil lamps, a low table with a map showing only blurred "
            "marks, two generals in dark iron lamellar seen only from behind on opposite sides of the table, a young aide "
            "in a red-brown padded coat holding a lamp by the tent flap",
            "canvas flapping, lamp hiss, wind in the mountains, a low drum"),
    "VO": S("Trại voi chiến trên đường lên ải",
            f"SCENE VO (keep IDENTICAL in every clip of this scene): a Lý army stop in a green valley below the northern "
            f"limestone mountains in early 1077, EXACTLY THREE war elephants with Lý mahouts in brown cotton sitting on "
            f"their necks, piles of banana trunks and grass; Anh Tư holds a basket of cut banana trunk; "
            f"{CAI} watches with his arms crossed.",
            "Cinematic shot of an army stop in a green valley below limestone mountains, exactly three war elephants with "
            "mahouts in brown cotton on their necks, piles of banana trunks and grass, {FACE}, holding a basket of cut "
            "banana trunk, a gruff squad leader watching with crossed arms",
            f"elephants rumbling and flapping ears, birds, mahouts' calls, {EPIC} low"),
    "AQ": S("Ải biên giới phía bắc",
            "SCENE AQ (keep IDENTICAL in every clip of this scene): dawn mist in a narrow pass between steep limestone "
            "mountains on the northern border in early 1077, a long Song column marching south down the stone road: "
            "infantry in red-brown and grey padded coats with long spears and large crossbows, a few horsemen, ox carts "
            "of grain; at the roadside on horseback the SONG STAFF OFFICER, an unnamed fictional officer in his 50s with a "
            "grey-streaked beard in a dark padded coat over dark iron lamellar.",
            "Epic cinematic shot at dawn mist of a narrow pass between steep limestone mountains, a long column of "
            "soldiers in red-brown and grey padded coats with long spears marching south down a stone road, ox carts of "
            "grain, an officer in his 50s with a grey-streaked beard on horseback at the roadside",
            f"thousands of feet, ox carts creaking, horses, wind, {EPIC} heavy"),
    "CL": S("Thung lũng Chi Lăng",
            "SCENE CL: a long green valley between steep limestone walls (Chi Lăng) in early 1077, morning mist; far away "
            "on the valley floor a line of Lý war elephants with mahouts and foot soldiers with rattan shields blocking "
            "the road; the Lý commander is seen ONLY from behind and far away.",
            "Epic aerial of a long green valley between steep limestone walls in morning mist, far away on the valley "
            "floor a line of war elephants with mahouts and foot soldiers with rattan shields blocking the road",
            f"elephants trumpeting far away, wind, drums echoing off the cliffs, {EPIC} rising"),
})

# ───── Hai tập chính mới (nội dung clip ở _tap_chinh.py; ở đây giữ nguồn sử, đăng bài, tên file) ─────
EPS["c5"] = ep("c5", "5", "thuy-chien-dong-kenh", "Thủy chiến Đông Kênh", "late 1076 to early 1077, the naval war off the coast",
               "", "", [], [],
               ["**Sử chép (A/B):** thủy quân Tống (tướng Dương Tùng Tiên) từ Quảng Đông, Lôi Châu theo đường biển định vào sông Bạch Đằng, chở quân và lương tiếp ứng đại quân bộ; tướng Lý Kế Nguyên đem thủy quân chặn đánh ở Đông Kênh (vùng cửa biển Quảng Ninh), thuyền Tống không vào được sông, phải lui. Số trận \"hơn mười\" theo một số sách hiện đại tổng hợp từ sử Tống, mức B.",
                "**Sử chép (A):** kế hoạch của Tống là bộ binh qua đường núi, thủy quân theo đường biển, gặp nhau ở sông rồi tiến về Thăng Long; thủy quân bị chặn nên bộ binh đến Như Nguyệt mà không có thuyền qua sông.",
                "**Hư cấu:** Anh Tư ôm cọc tre, lời cai đội, lời quan chủ chiến (dựng lại)."],
               dang("Thủy chiến Đông Kênh", "",
                    "Theo bạn, nếu thủy quân Tống vào được sông thì trận Như Nguyệt sẽ ra sao?", "",
                    ["(Về Lý Kế Nguyên) \"Lý Kế Nguyên là tướng thủy quân nhà Lý, chặn thủy quân Tống ở vùng Đông Kênh, cửa biển Quảng Ninh.\"",
                     "(Về số trận) \"Con số hơn mười trận là theo sách hiện đại tổng hợp từ sử Tống, nên chỉ coi là mức tham khảo.\""],
                    "thủy chiến đông kênh, lý kế nguyên, thủy quân nhà lý", icon="🌊",
                    alt=["Thuyền Tống định vào sông / ngoài biển có người chặn"]))
EPS["c6"] = ep("c6", "6", "chi-lang-duong-den-song", "Chi Lăng, đường đến sông", "January 1077, the Song march from the border to the Như Nguyệt",
               "", "", [], [],
               ["**Sử chép (A/B):** khoảng ngày 8 tháng 1 năm 1077 (dương lịch) đại quân Tống do Quách Quỳ, Triệu Tiết chỉ huy vượt biên giới vào Lạng Sơn; tướng Thân Cảnh Phúc dùng voi chiến chặn ở ải Quyết Lý, rồi lui về Chi Lăng, sau đó rút vào rừng đánh du kích; khoảng ngày 18 tháng 1 quân Tống đến bờ bắc sông Như Nguyệt.",
                "**Lưu ý:** tên \"ải Nam Quan\" dùng theo cách gọi quen thuộc ngày nay; ngày tháng các sách quy đổi có chênh vài ngày.",
                "**Hư cấu:** lời quan quân Tống (không tên), lời cai đội và Anh Tư."],
               dang("Chi Lăng, đường đến sông", "",
                    "Bạn đã từng đi qua Chi Lăng, Lạng Sơn chưa?", "",
                    ["(Về Thân Cảnh Phúc) \"Thân Cảnh Phúc là tù trưởng vùng Lạng Sơn, phò mã nhà Lý, chỉ huy đánh chặn quân Tống ở biên giới.\"",
                     "(Về ngày tháng) \"Ngày quân Tống vượt biên và đến sông Như Nguyệt là quy đổi sang dương lịch, các sách chênh nhau vài ngày.\""],
                    "chi lăng, thân cảnh phúc, voi chiến, ải quyết lý, 1077", icon="🐘",
                    alt=["Voi chiến chặn đường núi / rồi biến vào rừng"]))

# ═════════════════ TẬP NHỎ (12h trưa, 4 clip, khoảng 39 giây), lịch 10 ngày ═════════════════
EPS["n1"] = ep("n1", "1", "cho-bien-gioi", "Chợ biên giới đóng cửa", "1074, the border markets closed by the Song",
               "POV: Đi chợ mua muối / mà chợ biên giới / đóng cửa", "Tối nay 19h / Ngồi yên đợi giặc? →", [
    C("CB", "tu", 0.4, 9.2, "Em xuống chợ biên giới / mua muối cho cả đội. / Đến nơi… / chợ đóng cửa. / Muối thì / bên kia giữ hết.",
      "medium shot of Anh Tư arriving at the closing palisade gate with his empty baskets, looking at the salt sacks behind it, then turning to the camera with a resigned shrug; Mít beside him; only Anh Tư speaks",
      label="Chợ biên giới · năm 1074", end="Anh Tư shrugging at the closed gate"),
    C("BM", "narr", 0.8, 9.2, "Từ năm 1073, / quan Tống ở biên giới / cấm dân hai bên / buôn bán, / thu cả thuyền muối / của các động.",
      "slow wide shot along the row of seized salt boats tied up at the landing, Song guards standing by, villagers watching quietly from the bank; nobody is hurt",
      end="the row of seized salt boats"),
    C("BM", "narr", 0.8, 9.2, "Thuyền thu được / đem về luyện thủy quân. / Ai cũng hiểu: / bên kia đang chuẩn bị / một trận lớn.",
      "slow push down the river to the same small boats now fitted with new oars, Song soldiers practising rowing in lines to a drum",
      end="Song soldiers rowing in lines"),
    C("CB", "tu", 0.4, 9.2, "Cơm không muối / thì em vẫn ăn. / Nhưng chợ đóng, / thuyền bị thu… / thì em hiểu: / sắp có chuyện lớn rồi.",
      "medium shot of Anh Tư walking away from the closed gate with his empty baskets, then stopping, turning back and speaking to the camera seriously; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư looking back at the closed gate"),
], ["Tập nhỏ mở loạt, đăng 12h ngày 1: nguyên nhân gần của cuộc chiến (Tống cấm chợ, thu thuyền muối), dẫn vào tập chính 19h \"Ngồi yên đợi giặc?\"."],
   ["**Sử chép (B):** những năm 1073–1075, quan Tống ở biên giới (Thẩm Khởi, rồi Lưu Di) cấm dân hai bên buôn bán, thu thuyền của các động để luyện thủy quân, chuẩn bị đánh Đại Việt; sử Việt và *Tống sử* đều nhắc đây là một nguyên nhân dẫn đến cuộc chiến.",
    "**Hư cấu:** Anh Tư đi mua muối, lời thoại."],
   dang("Chợ biên giới đóng cửa", "Năm 1074, Anh Tư xuống chợ biên giới mua muối… thì chợ đóng cửa 🧂 Quan Tống ở biên giới cấm dân hai bên buôn bán, thu cả thuyền muối của các động đem về luyện thủy quân. Ai cũng hiểu: bên kia đang chuẩn bị một trận lớn.",
        "Theo bạn, đóng chợ biên giới thì ai thiệt nhất?", "Tối nay 19h: tập 1 \"Ngồi yên đợi giặc?\" ⚔️",
        ["(Về chuyện cấm chợ) \"Những năm 1073–1075, quan Tống ở biên giới cấm buôn bán và thu thuyền của các động để luyện thủy quân; sử hai bên đều nhắc.\""],
        "cấm chợ biên giới, thẩm khởi, lưu di, nguyên nhân chiến tranh tống việt", icon="🧂",
        alt=["Chợ đóng, thuyền bị thu / sắp có chuyện lớn"]),
   nho=True)

EPS["n2"] = ep("n2", "2", "hoc-boi", "Học bơi trước khi ra biển", "1075, before the sea expedition",
               "POV: Mai đi đánh / bằng đường biển / mà chưa biết bơi", "Tối nay 19h / Khâm Châu, Liêm Châu →", [
    C("HB", "tu", 0.4, 9.2, "Mai lên thuyền / vượt biển đánh Tống… / mà em / chưa biết bơi. / Mít ơi, / dạy tao bơi nhanh!",
      "medium shot of Anh Tư standing waist-deep in the calm water at sunset, panicking a little, grabbing Mít's arm; only Anh Tư speaks",
      label="Bờ biển · năm 1075", end="Anh Tư grabbing Mít's arm"),
    C("HB", "narr", 0.8, 9.2, "Đánh bằng đường biển / cần lính quen sóng nước. / Cả bãi biển / tập chèo, / tập bơi / từ sáng đến tối.",
      "wide sunset shot: further along the beach, rows of soldiers practise rowing in boats pulled up on the sand, others swim in lines in the shallows",
      end="soldiers practising in the shallows at sunset"),
    C("HB", "tu", 0.4, 9.2, "Mít bảo: / nằm ngửa, thả lỏng / là tự nổi lên. / Tao nằm ngửa, / thả lỏng hết cỡ… / tao chìm.",
      "Anh Tư lies back in the water as Mít holds him, Mít lets go, Anh Tư sinks slowly with a resigned face, then splutters up; shallow water, safe; only Anh Tư speaks",
      end="Anh Tư spluttering up from the water"),
    C("HB", "tu", 0.4, 9.2, "Thôi, / tao không bơi nữa. / Tao ôm chặt mái chèo. / Mái chèo nổi / thì tao nổi. / Đơn giản!",
      "medium shot of Anh Tư dripping, hugging a long wooden oar tightly with both arms, nodding firmly to the camera; Mít laughs silently; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư hugging the oar"),
], ["Tập nhỏ đăng 12h ngày 2, trước tập chính \"Khâm Châu, Liêm Châu\" (thủy quân đổ bộ)."],
   ["**Dựng lại:** việc luyện thủy quân trước khi vượt biển là hình dung, sử không ghi chi tiết.", "**Hư cấu:** toàn bộ tình huống."],
   dang("Học bơi trước khi ra biển", "Mai lên thuyền vượt biển đánh Tống… mà Anh Tư chưa biết bơi 😅 Mít dạy: nằm ngửa thả lỏng là nổi. Anh Tư nằm ngửa… và chìm.",
        "Bạn biết bơi từ năm mấy tuổi?", "Tối nay 19h: tập 2 \"Khâm Châu, Liêm Châu\" 🌊",
        ["(Về chuyện thật hay không) \"Tập nhỏ này là tình huống tưởng tượng cho vui trước chuyến vượt biển năm 1075.\""],
        "học bơi, thủy quân nhà lý, 1075", icon="🏊", nguon="tình huống tưởng tượng", alt=["Nằm ngửa thả lỏng / là nổi… / tao chìm"]),
   nho=True)

EPS["n3"] = ep("n3", "3", "dan-bo-cao", "Dán bố cáo dọc đường", "early 1076, on the march to Ung Châu",
               "POV: Bạn được giao / dán bố cáo / mà không biết chữ", "Tối nay 19h / 42 ngày vây Ung Châu →", [
    C("DN", "cai", 0.4, 9.2, "Dán cái này / dọc đường đi. / Dân Tống / đọc được / thì họ biết / mình sang làm gì.",
      "the squad leader hands a roll of papers toward Anh Tư out of frame and points at the roadside board; Anh Tư is out of frame",
      label="Đường sang Ung Châu · năm 1076", end="the squad leader pointing at the board"),
    C("DN", "tu", 0.4, 9.2, "Em dán mà / không đọc được chữ nào. / Lỡ dán ngược / thì dân người ta / đọc kiểu gì?",
      "Anh Tư brushes glue on the board, sticks the paper on, tilts his head, turns the paper around, tilts his head the other way; Mít watches; only Anh Tư speaks",
      end="Anh Tư tilting his head at the paper"),
    C("DN", "narr", 0.8, 9.2, "Đó là / Phạt Tống lộ bố văn. / Lý Thường Kiệt / sai yết dọc đường, / nói rõ lý do / đem quân sang.",
      "slow push-in on the paper on the board, only blurred ink marks visible, the column marching past behind",
      end="the paper on the board"),
    C("DN", "tu", 0.4, 9.2, "Đánh trận / mà còn viết / thư giải thích / cho dân bên kia. / Ông cha mình / lịch sự thật.",
      "medium shot of Anh Tư smoothing the paper flat with respect, then speaking to the camera with a mild smile; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư smoothing the paper"),
], ["Tập nhỏ đăng 12h ngày 3, trước tập chính \"42 ngày vây Ung Châu\"."],
   ["**Sử chép (A/B):** Lý Thường Kiệt cho yết bài *Phạt Tống lộ bố văn* dọc đường, nêu lý do đem quân sang (sử Tống và sử Việt đều nhắc).", "**Hư cấu:** Anh Tư dán ngược, lời thoại."],
   dang("Dán bố cáo dọc đường", "Anh Tư được giao dán bố cáo dọc đường… mà không biết chữ 😅 Đó là Phạt Tống lộ bố văn: Lý Thường Kiệt sai yết dọc đường để nói rõ lý do đem quân sang.",
        "Bạn có biết Phạt Tống lộ bố văn nói gì không?", "Tối nay 19h: tập 3 \"42 ngày vây Ung Châu\" 🧱",
        ["(Về bố cáo) \"Phạt Tống lộ bố văn được yết dọc đường quân Lý đi qua, nói rõ lý do đem quân sang đất Tống.\""],
        "phạt tống lộ bố văn, bố cáo, 1076", icon="📜", alt=["Dán bố cáo / mà dán ngược"]),
   nho=True)

EPS["n4"] = ep("n4", "4", "nhu-nguyet-bay-gio", "Sông Như Nguyệt bây giờ ở đâu?", "1076, the Như Nguyệt river",
               "Sông Như Nguyệt / bây giờ / ở đâu?", "Tối nay 19h / Phòng tuyến / sông Như Nguyệt →", [
    C("NS", "narr", 0.8, 9.2, "Sông Như Nguyệt / là một khúc sông Cầu, / nay thuộc đất Bắc Ninh. / Ngày ấy, đây là / cửa ngõ Thăng Long.",
      "grand slow aerial along the winding river through the green plain, the rampart on the south bank",
      label="Sông Như Nguyệt · sông Cầu", end="the winding river through the plain"),
    C("NB", "tu", 0.4, 9.2, "Từ đây / về Thăng Long / gần lắm. / Giặc qua được sông này / là chỉ còn / một ngày đường.",
      "medium shot of Anh Tư on the rampart pointing south behind him, then at the river, speaking to the camera; only Anh Tư speaks",
      end="Anh Tư pointing south"),
    C("NS", "narr", 0.8, 9.2, "Vì thế / Lý Thường Kiệt / chọn chặn ở đây: / giặc muốn về kinh / thì buộc phải / vượt qua khúc sông này.",
      "aerial from the north bank across the river to the rampart and the plain beyond, showing the river as the last barrier",
      end="the river as the last barrier before the plain"),
    C("NB", "tu", 0.4, 9.2, "Lần sau / các bác qua sông Cầu / thì vẫy tay / chào mấy cái lũy cũ / giùm em nhé.",
      "medium shot of Anh Tư on the rampart waving at the camera with a warm mild smile, Mít waving too; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư and Mít waving"),
], ["Tập nhỏ đăng 12h ngày 4, trước tập chính \"Phòng tuyến sông Như Nguyệt\"."],
   ["**Sử chép (A):** sông Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh; phòng tuyến chặn đường quân Tống về Thăng Long.",
    "**Lưu ý:** \"một ngày đường\" là ước lượng cho dễ hình dung."],
   dang("Sông Như Nguyệt bây giờ ở đâu?", "Sông Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh 🗺️ Ngày ấy, đây là cửa ngõ cuối cùng trước Thăng Long.",
        "Bạn đã từng đi qua sông Cầu chưa?", "Tối nay 19h: tập 4 \"Phòng tuyến sông Như Nguyệt\" 🎋",
        ["(Về vị trí) \"Như Nguyệt là một khúc sông Cầu, nay thuộc đất Bắc Ninh.\""],
        "sông như nguyệt ở đâu, sông cầu, bắc ninh", icon="🗺️", alt=["Qua sông Cầu / nhớ vẫy tay chào lũy cũ"]),
   nho=True)

EPS["n5"] = ep("n5", "5", "hai-tuong-tong", "Hai tướng Tống bất hòa", "early 1077, the Song command on the march",
               "Hai tướng cầm quân / mỗi người / một ý", "Tối nay 19h / Thủy chiến Đông Kênh →", [
    C("TQ", "narr", 0.8, 9.2, "Trong trại Tống, / hai tướng cầm quân / không cùng một ý. / Chủ tướng Quách Quỳ / muốn đi chậm mà chắc.",
      "slow push-in from the tent flap toward the two generals seen only from behind on opposite sides of the map table; one taps the map slowly, the other folds his arms",
      label="Trại Tống · đầu năm 1077 · dựng lại", end="the two generals from behind at the map table"),
    C("TQ", "narr", 0.8, 9.2, "Phó tướng Triệu Tiết / muốn đánh nhanh, / vượt núi / tiến thẳng về Thăng Long / trước khi cạn lương.",
      "slow sideways move: one general, seen only from behind, sweeps his hand across the map toward the south; the other, also from behind, shakes his head; the aide by the flap lowers his eyes",
      end="the aide lowering his eyes by the tent flap"),
    C("TQ", "pt", 0.4, 9.2, "Một người muốn nhanh, / một người muốn chắc. / Lính như tôi / chỉ biết đứng giữa… / và chờ lệnh.",
      "medium shot of the young aide just outside the tent in the cold night, holding the lamp, speaking quietly to a fellow Song soldier; tired and human, never a joke; only the aide speaks",
      end="the young aide with the lamp in the cold night"),
    C("NB", "tu", 0.4, 9.2, "Nghe đồn bên kia / hai tướng không hợp nhau. / Bên này, / cai đội với em / cũng không hợp… / chuyện cắm tre.",
      "medium shot of Anh Tư on the rampart planting a bamboo stake, glancing sideways at the squad leader, then speaking to the camera with a mild sheepish smile; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư planting a bamboo stake"),
], ["Tập nhỏ đăng 12h ngày 5, trước tập chính \"Thủy chiến Đông Kênh\". Hai tướng Tống là người thật nên chỉ quay từ phía sau; lính hầu là nhân vật hư cấu, dựng thông cảm."],
   ["**Sử chép (B):** sử Tống chép chủ tướng Quách Quỳ và phó tướng Triệu Tiết bất đồng về cách tiến quân: Quách Quỳ thận trọng, chờ thủy quân và lương; Triệu Tiết muốn tiến nhanh.",
    "**Hư cấu:** lính hầu Tống và lời của anh ta, lời Anh Tư."],
   dang("Hai tướng Tống bất hòa", "Trong trại Tống, chủ tướng Quách Quỳ muốn đi chậm mà chắc, phó tướng Triệu Tiết muốn đánh nhanh về Thăng Long ⚖️ Hai tướng không cùng một ý… còn lính thì đứng giữa.",
        "Nếu là bạn, bạn chọn đánh nhanh hay đi chắc?", "Tối nay 19h: tập 5 \"Thủy chiến Đông Kênh\" 🌊",
        ["(Về hai tướng) \"Sử Tống chép Quách Quỳ và Triệu Tiết bất đồng về cách tiến quân; lời lính hầu trong video là hư cấu.\""],
        "quách quỳ, triệu tiết, tướng tống, 1077", icon="⚖️", alt=["Một người muốn nhanh / một người muốn chắc"]),
   nho=True)

EPS["n6"] = ep("n6", "6", "nuoi-voi-chien", "Nuôi voi chiến", "early 1077, on the road north to the border passes",
               "POV: Được giao / cho voi chiến ăn", "Tối nay 19h / Chi Lăng, / đường đến sông →", [
    C("VO", "tu", 0.4, 9.2, "Hôm nay em được giao / cho voi ăn. / Một con voi / ăn bằng / cả đội em / ăn ba ngày.",
      "medium shot of Anh Tư holding up a heavy basket of cut banana trunk toward the nearest elephant, staggering a little, then speaking to the camera; only Anh Tư speaks",
      label="Đường lên ải · đầu năm 1077 · dựng lại", end="Anh Tư holding the basket up to the elephant"),
    C("VO", "narr", 0.8, 9.2, "Voi chiến / được đưa lên biên giới / cho quân Thân Cảnh Phúc / giữ các cửa ải / phía bắc.",
      "slow wide shot: the three elephants with their mahouts walk out of the valley in a line toward the misty mountains in the north; seen from behind",
      end="the three elephants walking toward the mountains"),
    C("VO", "cai", 0.4, 9.2, "Voi không phải trâu! / Đứng xa ra, / đưa chuối / bằng sào! / Nó giẫm một cái / là mày thành bánh đa.",
      "the squad leader pulls an imaginary person back by the collar and hands a long bamboo pole toward Anh Tư out of frame; Anh Tư is out of frame",
      end="the squad leader holding out the bamboo pole"),
    C("VO", "tu", 0.4, 9.2, "Con voi nhìn em / bằng con mắt / rất hiền. / Mong là / lúc gặp giặc / nó bớt hiền đi một chút.",
      "close shot of Anh Tư offering banana trunk on the end of a long bamboo pole; the elephant takes it gently with its trunk; Anh Tư turns to the camera with a mild smile; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="the elephant taking the banana trunk"),
], ["Tập nhỏ đăng 12h ngày 6, trước tập chính \"Chi Lăng, đường đến sông\". Voi đi ngang trại trên đường lên ải (dựng lại)."],
   ["**Sử chép (B):** sử Tống chép quân Lý dùng voi chiến chặn quân Tống ở ải Quyết Lý, Lạng Sơn; tướng chỉ huy là Thân Cảnh Phúc.",
    "**Hư cấu:** Anh Tư cho voi ăn, đoàn voi đi qua trại, lời thoại."],
   dang("Nuôi voi chiến", "Anh Tư được giao cho voi chiến ăn 🐘 Một con voi ăn bằng cả đội ba ngày. Đoàn voi này lên biên giới cho quân Thân Cảnh Phúc giữ các cửa ải phía bắc.",
        "Bạn đã từng đứng gần một con voi chưa?", "Tối nay 19h: tập 6 \"Chi Lăng, đường đến sông\" 🐘",
        ["(Về voi chiến) \"Sử Tống chép quân Lý dùng voi chặn ở ải Quyết Lý; cảnh cho voi ăn là tưởng tượng.\""],
        "voi chiến, thân cảnh phúc, quân nhà lý", icon="🐘", alt=["Mong là gặp giặc / nó bớt hiền đi"]),
   nho=True)

EPS["n7"] = ep("n7", "7", "nhat-da", "Nhặt đá giặc ném", "early 1077, the Như Nguyệt front under bombardment",
               "POV: Giặc ném đá sang / bạn nhặt về / xây chuồng lợn", "Tối nay 19h / Đêm quân Tống vượt sông →", [
    C("TB", "narr", 0.8, 9.2, "Máy bắn đá của quân Tống / ngày nào cũng ném sang / bờ nam / từng tảng đá to / bằng cái cối giã gạo.",
      "the trebuchets on the north bank swing and hurl stones across the river in a slow arc",
      label="Như Nguyệt · đầu năm 1077", end="a stone arcing across the river"),
    C("NB", "tu", 0.4, 9.2, "Đá rơi xong / em đi nhặt. / Đá giặc gửi sang / đem về xây chuồng lợn… / đá tốt lắm.",
      "Anh Tư walks behind the rampart with a basket, picking up the thrown stones one by one with satisfaction, showing one to the camera; only Anh Tư speaks",
      end="Anh Tư showing a stone to the camera"),
    C("NB", "cai", 0.4, 9.2, "Chuồng lợn để sau! / Nhặt đá / về đắp lũy! / Giặc gửi đá sang, / mình lấy đá ấy / chặn chính nó.",
      "the squad leader grabs the basket from Anh Tư out of frame and points at a gap in the rampart; Anh Tư is out of frame",
      end="the squad leader pointing at the gap"),
    C("NB", "tu", 0.4, 9.2, "Thế là / lũy nhà mình / cao thêm một gang. / Cảm ơn / quân Tống / đã gửi vật liệu.",
      "Anh Tư and Mít stack the stones into the gap of the rampart, then Anh Tư pats the new stones and bows slightly toward the far bank with a mild smile; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư patting the new stones"),
], ["Tập nhỏ đăng 12h ngày 7, trước tập chính \"Đêm quân Tống vượt sông\"."],
   ["**Sử chép (A):** quân Tống dùng máy bắn đá ở Như Nguyệt.", "**Hư cấu:** nhặt đá đắp lũy, lời thoại."],
   dang("Nhặt đá giặc ném", "Máy bắn đá quân Tống ngày nào cũng ném sang những tảng đá to bằng cái cối 🪨 Anh Tư định nhặt về xây chuồng lợn, cai đội bắt đem đắp lũy: lấy đá giặc chặn chính nó.",
        "Nếu được nhặt đá giặc ném sang, bạn sẽ đem về làm gì?", "Tối nay 19h: tập 7 \"Đêm quân Tống vượt sông\" 🌙",
        ["(Về máy bắn đá) \"Sử chép quân Tống dùng máy bắn đá ở Như Nguyệt; việc nhặt đá đắp lũy là tưởng tượng cho vui.\""],
        "máy bắn đá, quân tống, như nguyệt", icon="🪨", alt=["Cảm ơn quân Tống / đã gửi vật liệu"]),
   nho=True)

EPS["n8"] = ep("n8", "8", "ai-ban-danh-se-chem", "Ai bàn đánh sẽ chém!", "early 1077, the Song camp after the failed crossing",
               "Ai bàn đánh / sẽ chém!", "Tối nay 19h / Nam quốc sơn hà →", [
    C("TB", "narr", 0.8, 9.2, "Sau trận vượt sông / không thành, / chủ tướng Quách Quỳ / ra lệnh cả quân / đóng trại, / không đánh nữa.",
      "slow wide shot over the Song camp at dawn: soldiers drive tent pegs deeper, stack spears, the trebuchets stand idle; heavy, quiet mood",
      label="Trại Tống · đầu năm 1077 · dựng lại", end="the idle trebuchets in the quiet camp"),
    C("TQ", "narr", 0.8, 9.2, "Sử chép, / ông còn hạ lệnh: / ai bàn đánh / sẽ chém. / Cả đại quân / chuyển sang chờ đợi.",
      "slow push-in on the map table; one general, seen only from behind, slowly rolls up the map; the young aide by the flap stands very still",
      end="the rolled-up map on the table"),
    C("TB", "pt", 0.4, 9.2, "Không được đánh, / không được rút. / Ngày nào cũng / ngồi nhìn sông… / nhìn đến thuộc / từng con sóng.",
      "medium shot of the young aide sitting on a crate at the river edge of the Song camp, staring at the water, speaking quietly to the camera; tired and human, never a joke; only the aide speaks",
      end="the young aide staring at the river"),
    C("NB", "tu", 0.4, 9.2, "Bên kia / ai bàn đánh thì bị chém. / Bên này / ai bàn nghỉ / thì bị cai đội… / bắt cắm tre.",
      "medium shot of Anh Tư on the rampart starting to sit down for a rest, then the squad leader's hand drops a bundle of bamboo stakes into his arms; Anh Tư sighs to the camera; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư holding the bundle of stakes"),
], ["Tập nhỏ đăng 12h ngày 8, sau tập \"Đêm quân Tống vượt sông\", trước tập chính \"Nam quốc sơn hà\". Quách Quỳ là người thật nên chỉ quay từ phía sau; lính hầu Tống hư cấu."],
   ["**Sử chép (A/B):** sau khi cánh quân vượt sông bị đánh lui, Quách Quỳ không cho đánh tiếp, ra lệnh \"ai bàn đánh sẽ chém\" (sử Tống chép), đóng quân chờ thủy quân và lương.",
    "**Hư cấu:** lính hầu Tống, lời thoại."],
   dang("Ai bàn đánh sẽ chém!", "Sau trận vượt sông không thành, chủ tướng Quách Quỳ ra lệnh cả quân đóng trại, không đánh nữa: \"ai bàn đánh sẽ chém!\" ⛺ Không được đánh, không được rút… cả đại quân ngồi nhìn sông.",
        "Theo bạn, lệnh ấy là khôn ngoan hay sai lầm?", "Tối nay 19h: tập 8 \"Nam quốc sơn hà\" 📜",
        ["(Về câu lệnh) \"Sử Tống chép Quách Quỳ cấm bàn chuyện đánh tiếp sau khi cánh quân vượt sông bị đánh lui.\""],
        "quách quỳ, ai bàn đánh sẽ chém, như nguyệt 1077", icon="⛺", alt=["Không được đánh / không được rút"]),
   nho=True)

EPS["n9"] = ep("n9", "9", "khoi-bep-ben-kia-song", "Khói bếp bên kia sông", "early 1077, hunger and sickness in the Song camp",
               "Khói bếp bên kia / mỗi ngày / một thưa", "Tối nay 19h / Đêm vượt sông tập kích →", [
    C("NB", "tu", 0.4, 9.2, "Sáng nào em cũng / đếm khói bếp / bên kia sông. / Hôm qua hai mươi đám. / Hôm nay… / còn mười hai.",
      "medium shot of Anh Tư on the rampart at dawn counting on his fingers while looking across the river at thin columns of cooking smoke over the far camp, then speaking to the camera; only Anh Tư speaks",
      label="Như Nguyệt · đầu năm 1077", end="Anh Tư counting on his fingers"),
    C("TB", "narr", 0.8, 9.2, "Trại Tống / thiếu lương, / lại gặp khí hậu / nóng ẩm phương nam. / Dịch bệnh / lan trong trại.",
      "slow push through the Song camp: half-empty grain sacks, soldiers sitting tired and coughing by small cooking fires, a medic carrying a pot of herbs; tired human beings, no bodies",
      end="tired soldiers by a small cooking fire"),
    C("TB", "narr", 0.8, 8.0, "Lính phương bắc / chưa quen / nắng ẩm, nước độc. / Lính ốm / nằm kín các lều.",
      "slow sideways move along the open flaps of grey tents where sick soldiers lie wrapped in blankets, comrades bringing them water; respectful, no bodies",
      end="a comrade bringing water to a sick soldier"),
    C("NB", "tu", 0.4, 9.2, "Khói bếp ít đi / là bên kia đói. / Em cũng từng đói / ở Ung Châu… / nên em không vui / như em tưởng.",
      "medium shot of Anh Tư lowering his hand, looking across the river quietly, then at the camera without smiling; Mít beside him; only Anh Tư speaks",
      chuyen="fadeblack:0.4", end="Anh Tư looking across the river quietly"),
], ["Tập nhỏ đăng 12h ngày 9, trước tập chính \"Đêm vượt sông tập kích\". Lính Tống dựng thông cảm, không bêu riếu, không nêu số người chết."],
   ["**Sử chép (A):** quân Tống ở bờ bắc thiếu lương, không quen khí hậu, dịch bệnh lan trong trại (sử Tống chép).",
    "**Hư cấu:** Anh Tư đếm khói bếp, lời thoại."],
   dang("Khói bếp bên kia sông", "Sáng nào Anh Tư cũng đếm khói bếp bên trại Tống: hôm qua hai mươi đám, hôm nay còn mười hai 🔥 Trại Tống thiếu lương, không quen nắng ẩm phương nam, dịch bệnh lan trong trại. Anh Tư từng đói ở Ung Châu… nên không vui như mình tưởng.",
        "Theo bạn, điều gì đáng sợ nhất với một đạo quân xa nhà?", "Tối nay 19h: tập 9 \"Đêm vượt sông tập kích\" 🔥",
        ["(Về dịch bệnh) \"Sử Tống chép quân Tống ở Như Nguyệt thiếu lương và bị dịch bệnh; video không nêu con số.\""],
        "khói bếp, trại tống, dịch bệnh, như nguyệt 1077", icon="🔥", alt=["Khói bếp ít đi / là bên kia đói"]),
   nho=True)

EPS["n10"] = ep("n10", "10", "thai-uy-60-tuoi", "Thái úy gần sáu mươi tuổi", "1077 and after, about Lý Thường Kiệt",
                "Gần sáu mươi tuổi / vẫn vượt sông / đánh đêm", "Tối nay 19h / tập cuối: Giảng hòa →", [
    C("NB", "tu", 0.4, 9.2, "Các bác biết không, / hồi trận Như Nguyệt, / Thái úy Lý Thường Kiệt / đã gần sáu mươi tuổi rồi.",
      "medium shot of Anh Tư on the rampart, leaning toward the camera as if sharing a secret; only Anh Tư speaks",
      label="Anh Tư kể chuyện", end="Anh Tư leaning toward the camera"),
    C("NS", "narr", 0.8, 9.2, "Ông sống / đến năm 1105, / thọ hơn tám mươi tuổi, / làm tướng / qua ba đời vua.",
      "slow wide shot: the general far away on a hill above the river at sunrise, seen ONLY from behind, his cloak moving in the wind",
      end="the general from behind on the hill"),
    C("NB", "tu", 0.4, 9.2, "Gần sáu mươi tuổi / còn vượt sông đánh đêm. / Tao mới hai mươi mấy / leo cái thang / đã run.",
      "medium shot of Anh Tư whispering to Mít, then mimicking his own shaking hands on a ladder, embarrassed mild smile; only Anh Tư speaks",
      end="Anh Tư mimicking shaking hands"),
    C("NB", "tu", 0.4, 9.2, "Tối nay / là tập cuối rồi. / Các bác muốn / Anh Tư đi tiếp / trận nào nữa, / bình luận nhé!",
      "medium shot of Anh Tư on the rampart at sunset with Mít, looking at the camera, warm faint smile, pointing at the camera then raising his hand in a small wave; only Anh Tư speaks",
      chuyen="fadeblack:0.5", end="Anh Tư raising his hand in a small wave"),
], ["Tập nhỏ đăng 12h ngày 10, trước tập cuối \"Giảng hòa\"; kêu gọi bình luận chọn loạt tiếp theo."],
   ["**✱ Sử chép (A/B):** Lý Thường Kiệt mất năm 1105, thọ hơn tám mươi (năm sinh thường ghi 1019, có tài liệu khác); làm quan qua ba đời vua Lý Thái Tông, Lý Thánh Tông, Lý Nhân Tông."],
   dang("Thái úy gần sáu mươi tuổi", "Trận Như Nguyệt, Lý Thường Kiệt đã gần sáu mươi tuổi, vẫn đích thân vượt sông đánh đêm 💪 Ông sống đến năm 1105, thọ hơn tám mươi, làm tướng qua ba đời vua.",
        "Bạn muốn Anh Tư đi tiếp trận nào? Bình luận nhé!", "Tối nay 19h: tập cuối \"Giảng hòa\" 🤝",
        ["(Về tuổi) \"Năm sinh của Lý Thường Kiệt thường ghi là 1019 (có tài liệu khác), mất năm 1105.\""],
        "lý thường kiệt bao nhiêu tuổi, tiểu sử lý thường kiệt", icon="💪", alt=["Hai mươi mấy tuổi / leo thang đã run"]),
   nho=True)


# ═════════════ 03/12: Anh Tư hài hơn, bỏ Mít (anh duyệt) ═════════════
# (tập, clip): (lời mới, cảnh quay mới, khung cuối). Mỗi câu Anh Tư có một cú chốt ở cuối; không còn đồng đội đi kèm.
SUA_HAI = {
    ("n1", 1): ("Ba ngày đi mua muối. / Ngày một: phồng chân. / Ngày hai: lạc đường. / Ngày ba: tới nơi… / chợ vừa đóng.",
                "medium shot of Anh Tư, sweaty and dusty, limping up to the palisade gate with his empty baskets and counting one, two, three on his fingers as he walks; the gate swings shut right in front of him; he stares through the gaps at the salt sacks behind it, then slowly turns to the camera, deadpan; only Anh Tư speaks",
                "Anh Tư turning to the camera with empty baskets"),
    ("n1", 3): ("Về trại, / cả đội hỏi: muối đâu? / Em chìa cái áo / ướt mồ hôi ba ngày. / Cai đội ngửi… / bảo: mặn thật.",
                "medium shot in the camp: Anh Tư holds out his sweat-soaked shirt with both hands toward the squad leader standing by the weapon rack; the squad leader leans in, sniffs once, pauses, and nods gravely; Anh Tư turns to the camera, deadpan; only Anh Tư speaks",
                "the squad leader nodding gravely at the shirt"),
    ("n1", 4): ("Cơm nhạt / em chịu được. / Nhưng bên kia / thu thuyền luyện quân… / Họ đang dọn mâm, / muối để nêm mình.",
                "medium shot of Anh Tư sitting on a log in the camp in the evening, chewing a mouthful of plain rice with a shrug, then stopping, looking down at his bowl, then north toward the mountains, and speaking to the camera, half joking, half serious; only Anh Tư speaks",
                "Anh Tư looking north with his bowl of plain rice"),
    ("n2", 1): ("Mai vượt biển. / Cả đội biết bơi, / riêng em biết chìm. / Còn một đêm / để học… / hoặc để khấn.",
                "medium shot of Anh Tư standing alone waist-deep in the calm water at sunset, arms stiff, eyeing the small waves nervously, then pressing his palms together toward the sky; only Anh Tư speaks",
                "Anh Tư with his palms pressed together"),
    ("n2", 3): ("Người ta bảo: / nằm ngửa, thả lỏng / là tự nổi. / Em nằm ngửa, / thả lỏng hết cỡ… / em chìm rất thả lỏng.",
                "Anh Tư lies back in the shallow water, arms spread, eyes shut, perfectly relaxed, and sinks slowly and calmly out of sight, then splutters up; shallow water, safe; only Anh Tư speaks",
                "Anh Tư spluttering up from the water"),
    ("n2", 4): ("Thôi, em ôm mái chèo. / Chèo nổi thì em nổi. / Cả đội biết bơi, / riêng em… / biết bám.",
                "medium shot of Anh Tư dripping, hugging a long wooden oar tightly with both arms, floating on it in the shallows, nodding to the camera with calm confidence; only Anh Tư speaks",
                "Anh Tư hugging the oar"),
    ("n3", 2): ("Em không biết chữ. / Dán xong, xoay ba kiểu, / kiểu nào cũng đẹp. / Chắc bố cáo này / đọc ngược / cũng ra ý.",
                "Anh Tư brushes glue on the board, sticks the paper on, steps back, turns it sideways, then upside down, admiring each way with satisfaction; only Anh Tư speaks",
                "Anh Tư admiring the upside-down paper"),
    ("n3", 4): ("Đánh trận / mà còn viết thư / giải thích cho dân. / Lịch sự đến thế… / em đi đánh nhau / còn phải chải đầu.",
                "medium shot of Anh Tư smoothing the paper flat with respect, then hastily combing his messy hair with his fingers and speaking to the camera; only Anh Tư speaks",
                "Anh Tư combing his hair with his fingers"),
    ("n4", 2): ("Từ đây / về Thăng Long / một ngày đường. / Em đi thì một ngày, / giặc đi… / thì không có ngày đó.",
                "medium shot of Anh Tư on the rampart pointing south behind him, then at the river, speaking to the camera with a firm half-smile; only Anh Tư speaks",
                "Anh Tư pointing at the river"),
    ("n4", 4): ("Lần sau / các bác qua sông Cầu / thì vẫy tay chào lũy cũ. / Lũy không vẫy lại đâu, / em đắp chắc lắm.",
                "medium shot of Anh Tư on the rampart waving at the camera, then slapping the packed earth of the rampart proudly; only Anh Tư speaks",
                "Anh Tư slapping the rampart"),
    ("n5", 4): ("Nghe đồn bên kia / hai tướng cãi nhau. / Bên này / em với cai đội / không bao giờ cãi. / Cai đội nói, em… cắm.",
                "medium shot of Anh Tư on the rampart opening his mouth to argue as the squad leader's finger points at a pile of bamboo; Anh Tư closes his mouth, picks up a stake and plants it, deadpan to the camera; only Anh Tư speaks",
                "Anh Tư planting a stake, deadpan"),
    ("n6", 1): ("Voi ăn một bữa / bằng cả đội em / ăn ba ngày. / Thế mà nhìn nó / vẫn có vẻ / chưa no.",
                "medium shot of Anh Tư staggering under a huge basket of cut banana trunk; the nearest elephant empties it in a few mouthfuls and looks at him expectantly; Anh Tư turns to the camera; only Anh Tư speaks",
                "the elephant looking at Anh Tư expectantly"),
    ("n6", 4): ("Con voi nhìn em / hiền khô. / Mong là gặp giặc / nó bớt hiền… / chứ hiền thế này / em sợ nó xin hàng.",
                "close shot of Anh Tư offering banana trunk on the end of a long bamboo pole; the elephant takes it gently with its trunk and blinks slowly; Anh Tư turns to the camera, a little worried; only Anh Tư speaks",
                "the elephant blinking slowly"),
    ("n7", 2): ("Đá giặc ném sang / em nhặt về / xây chuồng lợn. / Đá này / vừa to vừa đều. / Lợn nhà em ở sướng.",
                "Anh Tư walks behind the rampart with a basket, picking up the thrown stones one by one, weighing them like a buyer at a market, then showing a perfect one to the camera; only Anh Tư speaks",
                "Anh Tư showing a stone to the camera"),
    ("n7", 4): ("Thế là / lũy cao thêm một gang, / chuồng lợn / vẫn chưa có. / Lợn nhà em / chờ trận sau nhé.",
                "Anh Tư stacks the stones into the gap of the rampart, sighs at the last stone in his hand, places it on the rampart too and shrugs at the camera; only Anh Tư speaks",
                "Anh Tư shrugging beside the new stones"),
    ("n8", 4): ("Bên kia / ai bàn đánh thì bị chém. / Bên này / em vừa bàn nghỉ… / được thưởng / thêm hai bó tre.",
                "medium shot of Anh Tư on the rampart starting to sit down for a rest; the squad leader drops two bundles of bamboo stakes into his arms; Anh Tư speaks to the camera, deadpan; only Anh Tư speaks",
                "Anh Tư holding two bundles of stakes"),
    ("n9", 1): ("Sáng sáng em / đếm khói bên kia. / Hôm qua hai mươi. / Nay còn mười hai. / Em đếm giỏi lên… / mà chẳng vui gì.",
                "medium shot of Anh Tư on the rampart at dawn counting on his fingers while looking across the river at thin columns of cooking smoke over the far camp, then lowering his hand, not smiling; only Anh Tư speaks",
                "Anh Tư lowering his hand"),
    ("n9", 4): (None,
                "medium shot of Anh Tư alone on the rampart, looking across the river quietly, then at the camera without smiling; only Anh Tư speaks",
                "Anh Tư looking across the river quietly"),
    ("n10", 3): ("Gần sáu mươi tuổi / còn vượt sông đánh đêm. / Em hai mươi mấy / leo cái thang / mà chân run / như cầy sấy.",
                 "medium shot of Anh Tư mimicking his own shaking knees on a ladder, then an embarrassed grin to the camera; only Anh Tư speaks",
                 "Anh Tư mimicking shaking knees"),
    ("n10", 4): (None,
                 "medium shot of Anh Tư alone on the rampart at sunset, looking at the camera, warm faint smile, pointing at the camera then raising his hand in a small wave; only Anh Tư speaks",
                 "Anh Tư raising his hand in a small wave"),
}
# n1 clip 3: thay lời dẫn chuyện bằng Anh Tư về trại (cảnh TR); ý "thu thuyền luyện thủy quân" chuyển sang clip 4
EPS["n1"]["clips"][2] = C("TR", "tu", 0.4, 9.2, "", "", end="")
EPS["n1"]["clips"][3]["scene"] = "TR"
for (_k, _i), (_t, _cam, _end) in SUA_HAI.items():
    _c = EPS[_k]["clips"][_i - 1]
    if _t:
        _c["line"] = (_c["line"][0], _c["line"][1], _t)
    _c.update(cam=_cam, end=_end)
EPS["n1"].update(scenes=scenes_for(EPS["n1"]["clips"]), hook="POV: Đi ba ngày mua muối / mà chợ biên giới / đóng cửa",
                 mach=["Tập nhỏ mở loạt, đăng 12h ngày 1: nguyên nhân gần của cuộc chiến (Tống cấm chợ, thu thuyền muối), dẫn vào tập chính 19h \"Ngồi yên đợi giặc?\".",
                       "**Mạch đùa:** \"ngày một phồng chân, ngày hai lạc đường, ngày ba tới nơi… chợ vừa đóng\" (quy tắc 3) → chìa áo mồ hôi, cai đội ngửi: \"mặn thật\" (lạc hướng) → \"họ đang dọn mâm, muối để nêm mình\" (đảo kỳ vọng + callback về muối ở clip 1, dẫn sang tập 19h)."])
EPS["n1"]["dang"].update(mo_ta="Năm 1074, Anh Tư đi ba ngày đường xuống chợ biên giới mua muối cho cả đội… thì chợ đóng cửa 🧂 Quan Tống ở biên giới cấm dân hai bên buôn bán, thu cả thuyền muối của các động đem về luyện thủy quân. Muối duy nhất Anh Tư mang về được là… trên cái áo.",
                         hook_alt=["Ngày ba tới nơi… / chợ vừa đóng", "Muối đâu? / Em chìa cái áo"])
EPS["n1"]["dang"]["fb"] = EPS["n1"]["dang"]["mo_ta"]
EPS["n2"]["dang"].update(mo_ta="Mai vượt biển đánh Tống. Cả đội biết bơi, riêng Anh Tư biết… chìm 😅 Người ta bảo nằm ngửa thả lỏng là nổi. Anh Tư nằm ngửa, thả lỏng hết cỡ… và chìm rất thả lỏng.",
                         hook_alt=["Nằm ngửa thả lỏng / là nổi… / em chìm"])
EPS["n2"]["dang"]["fb"] = EPS["n2"]["dang"]["mo_ta"]
EPS["n2"]["mach"] = ["Tập nhỏ 12h ngày 2: đêm trước khi thủy quân ra khơi, cả bãi biển tập chèo, tập bơi.",
                    "**Mạch đùa (funny-reels + standup):** \"cả đội biết bơi, riêng em biết chìm\" (tương phản) → \"em chìm rất thả lỏng\" (lạc hướng) → kết gọi lại câu mở: \"cả đội biết bơi, riêng em… biết bám\" (callback)."]
EPS["n7"]["dang"]["hook_alt"] = ["Lợn nhà em / chờ trận sau nhé"]
# 03/12 tối: ngày 3 viết lại theo funny-reels + standup-script
# 03/12 tối (bản 3, anh duyệt hướng): làm mới hoàn toàn; cả 4 clip là Anh Tư vừa đi vừa nói ngay sau khi được giao việc
WALK = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, while he "
        "walks along the mountain road beside the marching column with a roll of papers under one arm and a glue pot in "
        "the other hand, talking to the camera like telling a friend; ")
N3 = [
    ("Cai đội giao em / bó giấy với nồi hồ. / Làng nào cũng một tờ. / Hỏi giấy viết gì… / cai bảo: đi đi.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader shoves a roll of papers and a glue pot into Anh Tư's arms and "
     "waves him off down the road without a word; Anh Tư turns toward the camera and sets off; then " + WALK +
     "on the last words he imitates the squad leader's dismissive wave; only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư walking off with the papers, imitating the wave"),
    ("Em không biết chữ. / Dán tờ đầu, / dân xúm lại đọc / rồi gật gù. / Em cũng gật gù… / cho đỡ quê.", 0.4,
     WALK + "he slaps a paper onto a roadside board as he passes; behind him a few Song villagers in plain brown tunics and "
     "conical hats gather, read it and nod slowly; Anh Tư walks backward a step, nods along with them very seriously, then "
     "turns back to the camera with a sheepish look; only Anh Tư speaks",
     "Anh Tư nodding along seriously, villagers nodding behind"),
    ("Một cụ đọc to: / quân Lý sang / hỏi tội phép mới / làm khổ dân Tống. / Em nghe xong… / dán thẳng hẳn lên.", 0.4,
     WALK + "he passes a village gate where a grey-bearded old villager stands by a freshly pasted paper, tracing the lines with his finger, "
     "the others leaning in around him; Anh Tư walks on with his chest puffed out, then stops at the next board and presses a "
     "paper on with great care, smoothing it with both hands; only Anh Tư speaks",
     "Anh Tư smoothing a paper with great care, chest puffed out"),
    ("Tờ nào cũng / thẳng tắp. / Đến làng thứ ba, / dân nghiêng đầu đọc… / em mới biết / mình dán ngược.", 0.4,
     WALK + "he walks proudly past his own pasted paper where three villagers stand reading it with their heads tilted far to "
     "one side; he slows, follows their tilted heads with his eyes, tilts his own head the same way, freezes, looks at the "
     "camera; then turns and jogs back down the road with the glue pot; only Anh Tư speaks",
     "Anh Tư jogging back down the road with the glue pot"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N3):
    EPS["n3"]["clips"][_i].update(who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n3"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n3"]["clips"][2]["label"] = "Phạt Tống lộ bố văn"
EPS["n3"]["mach"] = ["Tập nhỏ đăng 12h ngày 3, trước tập chính \"42 ngày vây Ung Châu\".",
                     "**Mạch (bản 3, cả 4 clip Anh Tư vừa đi vừa nói):** vừa bị cai đội dúi giấy, phẩy tay đuổi đi: \"hỏi giấy viết gì… cai bảo: đi đi\" (gieo) → dân đọc rồi gật gù, \"em cũng gật gù cho đỡ quê\" (tự trào) → một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, \"em nghe xong dán thẳng hẳn lên\" (gieo: thẳng) → kết: \"tờ nào cũng thẳng tắp… dân nghiêng đầu đọc, em mới biết mình dán ngược\" (callback gật gù + thẳng, gag bằng hình)."]
EPS["n3"]["dang"].update(mo_ta="Anh Tư bị dúi cho bó giấy với nồi hồ, hỏi giấy viết gì thì cai bảo: đi đi 😅 Dân đọc xong gật gù, Anh Tư cũng gật gù cho đỡ quê. Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, đó là Phạt Tống lộ bố văn. Anh Tư dán tờ nào cũng thẳng tắp… đến làng thứ ba mới biết mình dán ngược.",
                         hook_alt=["Dân nghiêng đầu đọc… / em mới biết / mình dán ngược"])
EPS["n3"]["dang"]["fb"] = EPS["n3"]["dang"]["mo_ta"]
# 04/12: anh bảo cảnh phải đi vào LÀNG MẠC CỦA DÂN NHÀ TỐNG mới hợp lý (bố văn yết cho dân Tống đọc) → cảnh mới LT.
DAN_TONG = ("Song villagers of the far south (Quảng Nam Tây lộ, 1076): plain undyed hemp or ramie clothes, men in "
            "cross-collared knee-length tunics with a cloth sash and their hair in a topknot wrapped in a black cloth "
            "kerchief, women in plain jackets and long skirts with hair in a simple bun, straw sandals or barefoot; "
            "calm and curious, not afraid")
SC["LT"] = S("Làng Tống bên đường sang Ung Châu",
             f"SCENE LT (keep IDENTICAL in every clip of this scene): a Song farming village in the far south, early 1076: "
             f"a packed-earth lane between low mud-brick houses with grey tile or thatch roofs, bamboo fences, a wooden "
             f"village gate with a plank notice board, an old banyan tree and a stone well in a small square, banana "
             f"trees, terraced rice fields and green limestone peaks behind; misty morning light; {DAN_TONG}; a column "
             f"of Lý foot soldiers passes calmly along the lane without entering the houses; Anh Tư walks the lane with a "
             f"roll of papers and a glue pot; {CAI} at the village gate at the start. Nothing is burned or broken.",
             "Cinematic misty-morning shot of a Song farming village in the far south of China in 1076: a packed-earth lane "
             "between low mud-brick houses with grey tile and thatch roofs, a wooden village gate with a plank notice board, "
             "an old banyan tree and a stone well, banana trees, limestone peaks behind; a few villagers in plain undyed "
             "hemp tunics with black cloth kerchiefs over their topknots watching curiously; {FACE}, with a roll of papers "
             "under one arm and a glue pot in the other hand, walking down the lane while a column of Lý foot soldiers "
             "passes calmly behind",
             "village morning: roosters, a dog barking far away, murmuring villagers, the soft tramp of a marching column")
WALK3 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, misty "
         "morning light, while he walks down the packed-earth lane of the Song village with a roll of papers under one "
         "arm and a glue pot in the other hand, talking to the camera like telling a friend; the Lý column passes calmly "
         "in the background; ")
N3B = [
    ("Sang đất Tống, / cai giao em / bó giấy, nồi hồ: / làng nào cũng dán. / Hỏi viết gì… / cai bảo: đi đi.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: at the wooden gate of the Song village the squad leader shoves a roll of "
     "papers and a glue pot into Anh Tư's arms and waves him toward the village without a word; Anh Tư turns toward the "
     "camera and walks in through the gate; then " + WALK3 + "villagers peek out from doorways; on the last words he "
     "imitates the squad leader's dismissive wave; only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư walking into the village lane, imitating the wave"),
    ("Em không biết chữ. / Dán tờ đầu, / dân xúm lại đọc / rồi gật gù. / Em cũng gật gù… / cho đỡ quê.", 0.4,
     WALK3 + "he slaps a paper onto the plank notice board by a house as he passes; behind him a few Song villagers gather, "
     "read it and nod slowly; Anh Tư walks backward a step, nods along with them very seriously, then turns back to the "
     "camera with a sheepish look; only Anh Tư speaks",
     "Anh Tư nodding along seriously, villagers nodding behind"),
    ("Một cụ đọc to: / quân Lý sang / hỏi tội phép mới / làm khổ dân Tống. / Em nghe xong… / dán thẳng hẳn lên.", 0.4,
     WALK3 + "he reaches the little square with the banyan tree and the stone well, where a grey-bearded old Song villager "
     "stands by a freshly pasted paper on the tree, tracing the lines with his finger and reading aloud without sound, the "
     "others leaning in; Anh Tư walks on with his chest puffed out, then stops at the next house wall and presses a paper on "
     "with great care, smoothing it with both hands; only Anh Tư speaks",
     "Anh Tư smoothing a paper with great care, chest puffed out"),
    ("Tờ nào cũng / thẳng tắp. / Đến làng thứ ba, / dân nghiêng đầu đọc… / em mới biết / mình dán ngược.", 0.4,
     WALK3 + "he walks proudly past his own pasted paper on a house wall where three villagers stand reading it with their "
     "heads tilted far to one side; he slows, follows their tilted heads with his eyes, tilts his own head the same way, "
     "freezes, looks at the camera; then turns and jogs back up the lane with the glue pot as the villagers smile; only "
     "Anh Tư speaks",
     "Anh Tư jogging back up the village lane with the glue pot"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N3B):
    EPS["n3"]["clips"][_i].update(scene="LT", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end)
EPS["n3"]["clips"][0]["label"] = "Làng Tống, đường sang Ung Châu · năm 1076"
EPS["n3"]["scenes"] = scenes_for(EPS["n3"]["clips"])
EPS["n3"]["title"] = "Dán bố cáo làng Tống"
EPS["n3"]["hook"] = "POV: Vào làng Tống / dán bố cáo / mà không biết chữ"
EPS["n3"]["mach"][1] = EPS["n3"]["mach"][1].replace("(bản 3, cả 4 clip Anh Tư vừa đi vừa nói)",
                                                    "(bản 4: Anh Tư vừa đi vừa nói qua các làng của dân Tống, nơi bố văn được yết cho dân đọc)")
EPS["n3"]["lich_su"] = ["**Sử chép (A/B):** đầu năm 1076 quân Lý vào đất Quảng Nam Tây lộ; Lý Thường Kiệt cho yết bài "
                        "*Phạt Tống lộ bố văn* ở các nơi quân đi qua, nói quân sang để hỏi tội kẻ đặt phép mới (tân pháp) "
                        "làm khổ dân, không nhằm hại dân Tống (sử Tống và sử Việt đều nhắc).",
                        "**Hư cấu:** làng cụ thể, cụ đọc to, Anh Tư dán ngược, lời thoại."]
EPS["n3"]["dang"].update(tieu_de="Dán bố cáo làng Tống",
                         mo_ta="Sang đất Tống, Anh Tư bị dúi cho bó giấy với nồi hồ: làng nào cũng dán. Hỏi giấy viết gì thì cai bảo: đi đi 😅 Dân làng đọc xong gật gù, Anh Tư cũng gật gù cho đỡ quê. Một cụ đọc to: quân Lý sang hỏi tội phép mới làm khổ dân Tống, đó là Phạt Tống lộ bố văn. Anh Tư dán tờ nào cũng thẳng tắp… đến làng thứ ba mới biết mình dán ngược.")
EPS["n3"]["dang"]["fb"] = EPS["n3"]["dang"]["mo_ta"]

# 03/12 tối: anh bảo làm lại tập nhỏ 2, cùng kiểu tập nhỏ 3 đã duyệt: cai đội giao việc xong, Anh Tư vừa đi dọc bãi vừa nói.
# Gieo "bơi như trâu" để tập 2 (clip "cả đội lướt như cá, em như trâu tắm") gọi lại.
SC["HB"] = S("Bãi biển hoàng hôn, trước ngày vượt biển",
             f"SCENE HB (keep IDENTICAL in every clip of this scene): a long calm beach at sunset on the Đại Việt coast in 1075; "
             f"wooden war boats pulled up on the sand in a long row; further out, lines of Lý soldiers practise rowing and "
             f"swimming in the shallows; Anh Tư, wet to the waist, walks along the waterline; {CAI} at the start.",
             "Cinematic sunset shot of a long calm beach with a row of wooden war boats pulled up on the sand, lines of "
             "soldiers practising rowing and swimming in the shallows, {FACE}, wet to the waist, walking along the waterline",
             "gentle surf, oars and splashing far away, gulls, a work chant")
WALK2 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, golden "
         "sunset light, while he walks barefoot along the wet sand at the waterline past the row of war boats and talks "
         "to the camera like telling a friend; ")
N2 = [
    ("Cai đội bảo: / mai đổ bộ, / nước ngập đến ngực. / Ai chưa biết bơi… / tối nay học. / Em đang đi học đây.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: by the boats the squad leader points at Anh Tư, then at the sea, and gives "
     "him a hard push toward the water without a word; Anh Tư turns toward the camera and sets off along the waterline; "
     "then " + WALK2 + "only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư setting off along the waterline toward the sea"),
    ("Thầy dạy em / là một ông chài. / Ông bảo: bơi như cá. / Em bơi thử… / ông bảo: / thôi, bơi như trâu.", 0.4,
     WALK2 + "behind him in the shallows a grey-haired Đại Việt fisherman in a plain brown tunic shows the soldiers a smooth "
     "fish-like stroke; Anh Tư glances back at him, mimes the smooth stroke with one arm, then shrugs and mimes a heavy "
     "clumsy paddle on the last words; only Anh Tư speaks",
     "Anh Tư miming a clumsy paddle, the fisherman behind"),
    ("Bơi như trâu / thì chậm, / nhưng chắc. / Trâu nhà em / qua sông mấy lần / chưa chìm lần nào.", 0.4,
     WALK2 + "he wades a few steps into the knee-deep water while walking, demonstrates the buffalo paddle with his head held "
     "stiffly high above the water and his arms pawing slowly, then steps back onto the sand, dripping and proud; shallow "
     "water, safe; only Anh Tư speaks",
     "Anh Tư dripping and proud, head held high"),
    ("Mai đổ bộ, / cả đội lướt như cá, / em bơi như trâu. / Cai đội gật gù: / được, / mai mày đi cuối.", 0.4,
     WALK2 + "he walks back toward the boats where the squad leader stands with folded arms; the squad leader nods slowly and "
     "points to the last boat in the row; Anh Tư's proud face drops, he looks at the camera and trudges toward the last boat; "
     "only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư trudging toward the last boat in the row"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N2):
    EPS["n2"]["clips"][_i].update(scene="HB", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n2"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n2"]["clips"][0]["label"] = "Bờ biển Đại Việt · cuối năm 1075"
EPS["n2"]["scenes"] = scenes_for(EPS["n2"]["clips"])
EPS["n2"]["lien_tuc"] = EPS["n3"]["lien_tuc"] = True  # vừa đi vừa nói: 4 clip nối liền một mạch
EPS["n2"]["hook"] = "POV: Mai đổ bộ / mà chưa biết bơi"
EPS["n2"]["mach"] = ["Tập nhỏ 12h ngày 2: chiều trước ngày thủy quân ra khơi, cả bãi biển tập chèo, tập bơi.",
                     "**Mạch (bản mới, cả 4 clip Anh Tư vừa đi dọc bãi vừa nói, như tập nhỏ 3):** cai đội đẩy ra biển: \"ai chưa biết bơi, tối nay học; em đang đi học đây\" → ông chài dạy bơi như cá, \"em bơi thử… ông bảo: thôi, bơi như trâu\" (lạc hướng) → \"bơi như trâu thì chậm nhưng chắc; trâu nhà em chưa chìm lần nào\" (tự an ủi) → kết: \"cả đội lướt như cá, em bơi như trâu; cai đội gật gù: được, mai mày đi cuối\" (callback). Gieo sẵn cho tập 2: \"cả đội lướt như cá, em như trâu tắm\"."]
EPS["n2"]["dang"].update(mo_ta="Mai đổ bộ, nước ngập đến ngực… mà Anh Tư chưa biết bơi 😅 Ông chài dạy bơi như cá, Anh Tư bơi thử xong ông bảo: thôi, bơi như trâu. Chậm nhưng chắc! Cai đội gật gù: được, mai mày đi cuối.",
                         hook_alt=["Ông chài bảo: / thôi, bơi như trâu"])
EPS["n2"]["dang"]["fb"] = EPS["n2"]["dang"]["mo_ta"]

for _k, _e in EPS.items():
    if _k.startswith("n"):
        for _c in _e["clips"]:
            assert "Mít" not in _c["cam"] + _c.get("end", "") + _c["line"][2], (_k, _c["cam"])

# Trailer: xem _trailer.py (làm lại 30/11 theo kiểu trailer điện ảnh).

# 04/12: anh bảo làm 2 tập ngày 4 → tập nhỏ 4 làm mới theo kiểu đã duyệt (n2, n3): cai đội giao việc xong, Anh Tư vừa đi
# dọc lũy đang đắp vừa kể sông Như Nguyệt bây giờ ở đâu; kết bằng câu hài #2 trong kho-cau-hai-anh-tu.md.
SC["LN"] = S("Đi dọc lũy Như Nguyệt đang đắp",
             f"SCENE LN (keep IDENTICAL in every clip of this scene): the top of the half-built earth rampart along the south "
             f"bank of the Như Nguyệt river in 1076, a packed-earth path about 2 m wide; on the river side rows of sharpened "
             f"bamboo stakes, some rows still with gaps; the wide brown river on one side, the green rice plain on the other; "
             f"soldiers and villagers in brown and indigo cotton carry baskets of earth and hammer stakes along the whole "
             f"line; bright late-morning light; the north bank is still EMPTY; {CAI} at the start.",
             "Cinematic late-morning shot along the top of a long half-built earth rampart beside a wide brown river in "
             "Vietnam, rows of sharpened bamboo stakes with some gaps, soldiers and villagers carrying baskets of earth and "
             "hammering stakes, green rice plain on the other side, {FACE}, holding a notched bamboo tally stick, walking "
             "along the rampart",
             "mallets on wood all along the line, a work chant, wind over the river, birds")
WALK4 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, bright "
         "late-morning light, while he walks along the top of the half-built rampart with a notched bamboo tally stick in "
         "his hand, past workers and rows of bamboo stakes, the river on one side, talking to the camera like telling a "
         "friend; ")
N4 = [
    ("Cai đội bảo em / đi dọc lũy / đếm xem / thiếu bao nhiêu cọc. / Đếm đến đâu… / thiếu đến đấy.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader slaps a notched bamboo tally stick into Anh Tư's hand and "
     "points down the long rampart without a word; Anh Tư turns toward the camera and sets off; then " + WALK4 +
     "he glances at each gap in the stake rows and cuts a notch with a small knife, more and more notches; on the last words "
     "he holds up the tally stick, now covered in notches; only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư holding up the tally stick covered in notches"),
    ("Sông này / là sông Như Nguyệt, / sau này / gọi là sông Cầu, / chảy qua đất / Bắc Ninh bây giờ.", 0.4,
     WALK4 + "he points with the tally stick at the wide brown river beside him, where small boats of villagers ferry "
     "baskets of earth along the bank, then sweeps it along the bend of the river toward the far hills; only Anh Tư speaks",
     "Anh Tư pointing the tally stick along the river bend"),
    ("Từ đây về Thăng Long / chỉ một ngày đường. / Em đi thì một ngày, / giặc đi… / thì không có / ngày đó.", 0.4,
     WALK4 + "he points behind him over the green rice plain toward the south, then turns the tally stick toward the empty "
     "north bank across the river and taps the nearest bamboo stake with it, with a firm half-smile; only Anh Tư speaks",
     "Anh Tư tapping a bamboo stake, the empty north bank behind"),
    ("Em không lười. / Em đang để dành sức. / Mai cai đội / bắt cắm tre… / em còn sức / mà than.", 0.4,
     WALK4 + "he slows down, sits on a bundle of cut bamboo by the path and stretches lazily, speaking to the camera with a "
     "dry, honest face; on the last words the squad leader appears far down the rampart, Anh Tư jumps up and walks on "
     "briskly, pretending to count; only Anh Tư speaks",
     "Anh Tư walking on briskly, pretending to count"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N4):
    EPS["n4"]["clips"][_i].update(scene="LN", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n4"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n4"]["clips"][0]["label"] = "Sông Như Nguyệt · năm 1076"
EPS["n4"]["clips"][1]["label"] = "Nay là sông Cầu, Bắc Ninh"
EPS["n4"]["scenes"] = scenes_for(EPS["n4"]["clips"])
EPS["n4"]["lien_tuc"] = True
EPS["n4"]["hook"] = "POV: Đi dọc lũy / Như Nguyệt / đếm cọc tre"
EPS["n4"]["mach"] = ["Tập nhỏ 12h ngày 4, trước tập chính \"Phòng tuyến sông Như Nguyệt\".",
                     "**Mạch (cả 4 clip Anh Tư vừa đi dọc lũy vừa nói):** cai đội dúi que đếm: \"đếm đến đâu thiếu đến đấy\" (gieo, gag bằng hình: que đầy vết khắc) → sông này nay là sông Cầu, Bắc Ninh → \"em đi thì một ngày, giặc đi thì không có ngày đó\" (chốt ý phòng tuyến) → kết (kho câu hài #2): \"em không lười, em để dành sức… mai còn sức mà than\", thấy cai đội liền đứng dậy giả vờ đếm."]
EPS["n4"]["dang"].update(mo_ta="Anh Tư được giao đi dọc lũy đếm xem thiếu bao nhiêu cọc tre… đếm đến đâu thiếu đến đấy 😅 Sông Như Nguyệt ngày ấy, sau này gọi là sông Cầu, chảy qua đất Bắc Ninh bây giờ. Từ đây về Thăng Long chỉ một ngày đường: em đi thì một ngày, giặc đi thì không có ngày đó.",
                         hook_alt=["Em không lười. / Em đang để dành sức"])
EPS["n4"]["dang"]["fb"] = EPS["n4"]["dang"]["mo_ta"]

# 04/12: tập 5 → tập nhỏ 5 nối với tập chính "Thủy chiến Đông Kênh": lính hầu chạy giữa hai lều, một bên "chờ thuyền",
# một bên "chờ thì cạn lương" (đúng sử: Quách Quỳ chờ thủy quân, Triệu Tiết muốn tiến nhanh). Dựng thông cảm, không chế giễu.
EPS["n5"]["clips"][2].update(
    line=(0.4, 9.2, "Chủ tướng bảo: / chờ thuyền. / Phó tướng bảo: / chờ thì cạn lương. / Tôi chạy giữa hai lều… / cả đêm."),
    cam="walk-and-talk in the cold night camp: the camera tracks backward in front of the young Song aide, 35mm, smooth "
        "handheld, as he walks quickly with a paper lantern between two lit command tents, the generals' silhouettes on "
        "the canvas (seen only as shadows); he glances back at one tent, then ahead at the other, and speaks quietly to the "
        "camera, tired and human, with dignity, never mocked; only the aide speaks",
    end="the aide with his lantern between the two lit tents")
EPS["n5"]["mach"] = ["Tập nhỏ 12h ngày 5, trước tập chính \"Thủy chiến Đông Kênh\". Hai tướng Tống là người thật nên chỉ quay từ phía sau; lính hầu là nhân vật hư cấu, dựng thông cảm.",
                     "**Mạch:** Quách Quỳ muốn đi chậm mà chắc → Triệu Tiết muốn đánh nhanh trước khi cạn lương → lính hầu cầm đèn chạy giữa hai lều: \"chủ tướng bảo chờ thuyền, phó tướng bảo chờ thì cạn lương\" (nối sang tập 5: thuyền ấy bị chặn ngoài biển) → Anh Tư: \"cai đội nói, em… cắm\"."]

# 05/12: anh thấy chủ đề tập 4 (đắp lũy) chưa hay → chọn hướng 1 "Ba mặt giáp công": năm 1076 nhà Tống kêu gọi Chiêm
# Thành, Chân Lạp cùng đánh Đại Việt từ phía nam. Tập 4 và tập nhỏ 4 đổi chủ đề (tên file đổi theo).
SC["NP"] = S("Biên giới phía nam, ba châu mới",
             "SCENE NP (keep IDENTICAL in every clip of this scene): the southern frontier of Đại Việt in 1076, the three "
             "prefectures taken from Champa in 1069: a steep green mountain range running down into the sea, a narrow "
             "pass with a small Lý wooden watch post and a thatched guard hut on top; below, along the coast and the "
             "river valleys, new villages of thatched houses, young rice fields, fishing boats pulled up on the sand; "
             "Lý soldiers on the pass looking south.",
             "Epic aerial of a steep green mountain range running down into the sea on the southern frontier of Đại Việt "
             "in 1076, a narrow pass with a small wooden watch post and thatched guard hut, Lý soldiers looking south, "
             "below new villages of thatched houses, young rice fields and fishing boats on the sand",
             "wind over the pass, surf far below, a buffalo, a distant work song")
SC["VT"] = S("Hàng rào gỗ doanh trại Thăng Long",
             f"SCENE VT (keep IDENTICAL in every clip of this scene): the inner walkway along the tall wooden palisade of a "
             f"Lý army camp outside Thăng Long in late 1076, wooden watch platforms at the corners, thatched barracks and "
             f"weapon racks on one side, soldiers sharpening spears and carrying bundles of arrows; cool overcast "
             f"afternoon light; {CAI} at the start.",
             "Cinematic overcast-afternoon shot along the inner walkway of a tall wooden palisade of an army camp in "
             "Vietnam in 1076, wooden watch platforms at the corners, thatched barracks and weapon racks, soldiers "
             "sharpening spears, {FACE}, walking along the palisade",
             "spears on whetstones, footsteps on packed earth, wind in the palisade, a distant drum")
EPS["c4"].update(base="nn1077-c4-ba-mat-giap-cong", title="Ba mặt giáp công", era="1076, the Song plan to attack Đại Việt from north and south")
EPS["c4"]["lich_su"] = [
    "**Sử chép (A/B):** năm 1076 nhà Tống chuẩn bị đại quân do Quách Quỳ, Triệu Tiết chỉ huy, đồng thời kêu gọi Chiêm Thành "
    "và Chân Lạp cùng đánh Đại Việt từ phía nam. Không thấy sử chép quân hai nước tiến đánh phối hợp với quân Tống.",
    "**Sử chép (A):** năm 1069 Chiêm Thành nhường ba châu Địa Lý, Ma Linh, Bố Chính cho Đại Việt; năm 1075 Lý Thường Kiệt "
    "cho vẽ bản đồ ba châu, đổi tên, chiêu mộ dân vào ở.",
    "**Sử chép (A):** Lý Thường Kiệt chọn sông Như Nguyệt làm phòng tuyến chính chặn quân Tống.",
    "**Hư cấu:** lời quan lại triều Tống (nhân vật không tên), lời Anh Tư. Video không nêu số quân."]
EPS["c4"]["dang"].update(tieu_de="Ba mặt giáp công", icon="🗺️",
    hoi="Nếu bị đánh cả hai đầu, bạn sẽ giữ đầu nào trước?",
    ghim="Tập 5 tối mai 19h: Thủy chiến Đông Kênh 🌊 12h trưa mai: tập nhỏ \"Hai tướng Tống bất hòa\"",
    tra_loi=["(Về Chiêm Thành, Chân Lạp) \"Sử Tống chép năm 1076 nhà Tống kêu gọi hai nước cùng đánh Đại Việt; không thấy sử chép hai nước tiến đánh phối hợp.\"",
             "(Về ba châu) \"Năm 1069 Chiêm Thành nhường ba châu Địa Lý, Ma Linh, Bố Chính; năm 1075 Lý Thường Kiệt cho chiêu mộ dân vào ở.\""],
    the="ba mặt giáp công, chiêm thành, chân lạp, quách quỳ, 1076, lý thường kiệt, nhà lý, kháng chiến chống tống",
    hook_alt=["Họ không đánh một mình… / họ rủ thêm hai nước", "Phía bắc có giặc / phía nam cũng có giặc"])

EPS["n4"].update(base="nn1077-n4-canh-hai-dau", title="Canh cả hai đầu", era="late 1076, a Lý camp outside Thăng Long")
EPS["n4"]["end"] = "Tối nay 19h / Ba mặt giáp công →"
N4B = [
    ("Cai đội bảo em: / canh phía bắc. / Lát sau lại bảo: / canh cả phía nam. / Cổ em / chỉ có một cái.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader points Anh Tư north along the palisade, then, as Anh "
     "Tư turns, points south as well, without a word; Anh Tư sets off along the palisade; then WALK and he keeps turning "
     "his head left and right, north and south, faster and faster, then rubs his stiff neck on the last words; only Anh "
     "Tư speaks, the squad leader never speaks",
     "Anh Tư rubbing his stiff neck"),
    ("Nghe nói nhà Tống / rủ Chiêm Thành, Chân Lạp / cùng đánh mình. / Giặc rủ nhau / như rủ đi ăn cỗ.", 0.4,
     "WALK and he passes two soldiers who have scratched a rough map in the dirt with a stick, one arrow from the top, "
     "two from the bottom; he steps carefully around it, glances down at it, then back at the camera with raised "
     "eyebrows; only Anh Tư speaks",
     "Anh Tư stepping around the dirt map, eyebrows raised"),
    ("Nhưng phía nam / có người giữ rồi. / Ba châu ấy / dân mình đã vào ở, / làng mạc / đông vui.", 0.4,
     "WALK and he passes a messenger in a dusty jacket handing a rolled report to an officer at the gate; Anh Tư nods "
     "toward them knowingly, as if he had read the report himself, and speaks with quiet pride; only Anh Tư speaks",
     "Anh Tư nodding toward the messenger at the gate"),
    ("Cuối cùng / phía nam yên ắng. / Cổ em được nghỉ. / Giờ chỉ còn / một hướng để nhìn… / và tre để cắm.", 0.4,
     "WALK and he climbs onto the corner watch platform, faces north only, stretches his neck with relief and a small "
     "smile; then the squad leader below drops a big bundle of bamboo stakes at the foot of the ladder; Anh Tư looks down "
     "at it, then at the camera; only Anh Tư speaks",
     "Anh Tư on the watch platform looking down at the bamboo bundle"),
]
WALK5 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, cool "
         "overcast light, while he walks along the inner walkway of the camp palisade with a spear on his shoulder, past "
         "soldiers sharpening spears, talking to the camera like telling a friend; ")
for _i, (_t, _a, _cam, _end) in enumerate(N4B):
    EPS["n4"]["clips"][_i].update(scene="VT", who="tu", line=(_a, 9.2, _t), cam=_cam.replace("WALK and ", WALK5), end=_end,
                                  chuyen=None, label="")
EPS["n4"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n4"]["clips"][0]["label"] = "Doanh trại Thăng Long · cuối năm 1076"
EPS["n4"]["scenes"] = scenes_for(EPS["n4"]["clips"])
EPS["n4"]["lien_tuc"] = True
EPS["n4"]["hook"] = "POV: Được giao / canh cả hai đầu / mà chỉ có một cái cổ"
EPS["n4"]["mach"] = ["Tập nhỏ 12h ngày 4, trước tập chính \"Ba mặt giáp công\".",
                     "**Mạch (cả 4 clip Anh Tư vừa đi dọc hàng rào trại vừa nói):** cai đội chỉ phía bắc rồi chỉ luôn phía nam: \"cổ em chỉ có một cái\" (gieo, gag bằng hình: quay đầu hai bên) → Tống rủ Chiêm Thành, Chân Lạp \"như rủ đi ăn cỗ\" → phía nam có người giữ, ba châu dân đã vào ở → kết (callback cái cổ): \"cổ em được nghỉ, giờ chỉ còn một hướng để nhìn… và tre để cắm\" (móc sang Như Nguyệt)."]
EPS["n4"]["lich_su"] = ["**Sử chép (A/B):** năm 1076 nhà Tống kêu gọi Chiêm Thành, Chân Lạp cùng đánh Đại Việt; không thấy sử chép hai nước tiến đánh phối hợp. Năm 1075 Lý Thường Kiệt cho chiêu mộ dân vào ở ba châu phía nam.",
                        "**Hư cấu:** Anh Tư, cai đội, bản đồ vẽ dưới đất, lời thoại."]
EPS["n4"]["dang"].update(tieu_de="Canh cả hai đầu", icon="👀",
    mo_ta="Cai đội bảo Anh Tư canh phía bắc, lát sau bảo canh cả phía nam… cổ em chỉ có một cái 😅 Năm 1076, nhà Tống rủ cả Chiêm Thành, Chân Lạp cùng đánh Đại Việt. Nhưng phía nam đã có người giữ, ba châu dân mình đã vào ở.",
    hoi="Bạn đã từng bị giao hai việc cùng lúc chưa?", ghim="Tối nay 19h: tập 4 \"Ba mặt giáp công\" 🗺️",
    tra_loi=["(Về Chiêm Thành, Chân Lạp) \"Sử Tống chép nhà Tống kêu gọi hai nước cùng đánh; không thấy sử chép hai nước tiến đánh phối hợp.\""],
    the="chiêm thành, chân lạp, 1076, canh gác, lý thường kiệt, nhà lý, kháng chiến chống tống",
    hook_alt=["Cổ em / chỉ có một cái"])
EPS["n4"]["dang"]["fb"] = EPS["n4"]["dang"]["mo_ta"]

# 05/12: tập 6 → tập nhỏ 6 làm mới theo kiểu đã duyệt: cai đội giao dắt voi lên ải, Anh Tư vừa đi cạnh voi vừa kể;
# kết bằng câu hài #17 (thánh nhân đãi kẻ khù khờ).
SC["VD"] = S("Đường núi lên ải, dắt voi chiến",
             f"SCENE VD (keep IDENTICAL in every clip of this scene): a winding dirt road through a green valley climbing "
             f"toward the misty limestone mountains of the northern border in early 1077; EXACTLY ONE big war elephant "
             f"with a Lý mahout in brown cotton sitting on its neck walks slowly along the road; Anh Tư walks beside it "
             f"carrying two baskets of cut banana trunk on a bamboo shoulder pole; further back a small column of Lý "
             f"foot soldiers and two more elephants; {CAI} at the start.",
             "Cinematic shot of a winding dirt road through a green valley climbing toward misty limestone mountains, one "
             "big war elephant with a mahout in brown cotton on its neck walking slowly, {FACE}, walking beside it with two "
             "baskets of cut banana trunk on a bamboo shoulder pole, a small column of foot soldiers and two more elephants "
             "further back",
             "heavy slow elephant steps, the shoulder pole creaking, birds, wind in the grass")
WALK6 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, soft morning "
         "light, while he walks along the valley road beside the big war elephant with two baskets of banana trunk on his "
         "shoulder pole, talking to the camera like telling a friend; ")
N6 = [
    ("Cai đội giao em / dắt voi lên ải. / Thật ra… / voi dắt em. / Nó đi đâu, / em theo đấy.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader slaps the shoulder pole with the two banana baskets onto "
     "Anh Tư's shoulder and points up the road toward the mountains without a word; Anh Tư sets off beside the elephant; "
     "then " + WALK6 + "the elephant suddenly turns toward a bush by the road and Anh Tư is pulled along after it, then "
     "it turns back to the road and he follows again; only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư following the elephant back onto the road"),
    ("Voi ăn một bữa / bằng cả đội em / ăn ba ngày. / Em gánh hai sọt chuối… / đến trưa / còn hai cái sọt.", 0.4,
     WALK6 + "as he talks the elephant's trunk keeps reaching back over his shoulder and pulling banana trunk out of the "
     "baskets one piece after another; on the last words he tilts the baskets toward the camera: both are empty; only Anh "
     "Tư speaks",
     "Anh Tư showing the two empty baskets"),
    ("Đoàn voi này / lên ải Quyết Lý / cho quân Thân Cảnh Phúc. / Giặc mà gặp voi… / chắc phải / nghĩ lại đường về.", 0.4,
     WALK6 + "the road climbs and opens on a view of the misty limestone passes ahead; Anh Tư points up toward the passes, "
     "then looks up at the huge elephant beside him with respect and nods; only Anh Tư speaks",
     "Anh Tư looking up at the elephant with respect, the passes ahead"),
    ("Voi chiến / không thèm nhìn ai, / chỉ ăn chuối của em. / Thánh nhân / đãi kẻ khù khờ… / voi cũng thế.", 0.4,
     WALK6 + "a soldier walking past holds out a banana trunk to the elephant, which ignores him completely; then the "
     "elephant gently takes the last piece from Anh Tư's hand and pats his head once with its trunk; the mahout shrugs; "
     "Anh Tư looks at the camera with a small proud smile; only Anh Tư speaks",
     "the elephant patting Anh Tư's head, his small proud smile"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N6):
    EPS["n6"]["clips"][_i].update(scene="VD", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n6"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n6"]["clips"][0]["label"] = "Đường lên ải · đầu năm 1077 · dựng lại"
EPS["n6"]["clips"][2]["label"] = "Ải Quyết Lý"
EPS["n6"]["scenes"] = scenes_for(EPS["n6"]["clips"])
EPS["n6"]["lien_tuc"] = True
EPS["n6"]["hook"] = "POV: Được giao / dắt voi chiến lên ải"
EPS["n6"]["mach"] = ["Tập nhỏ 12h ngày 6, trước tập chính \"Chi Lăng, đường đến sông\". Đoàn voi lên ải là dựng lại.",
                     "**Mạch (cả 4 clip Anh Tư vừa đi cạnh voi vừa nói):** \"cai giao em dắt voi… thật ra voi dắt em\" (đảo ngược, gag bằng hình) → \"gánh hai sọt chuối, đến trưa còn hai cái sọt\" (vòi voi lấy dần) → đoàn voi lên ải Quyết Lý cho quân Thân Cảnh Phúc → kết (kho câu hài #17): \"voi không thèm nhìn ai, chỉ ăn chuối của em… thánh nhân đãi kẻ khù khờ, voi cũng thế\"."]
EPS["n6"]["dang"].update(mo_ta="Anh Tư được giao dắt voi chiến lên ải… thật ra là voi dắt Anh Tư 😅 Gánh hai sọt chuối, đến trưa còn hai cái sọt. Đoàn voi này lên ải Quyết Lý cho quân Thân Cảnh Phúc chặn giặc. Voi không thèm nhìn ai, chỉ ăn chuối của Anh Tư: thánh nhân đãi kẻ khù khờ.",
                         hook_alt=["Thánh nhân / đãi kẻ khù khờ… / voi cũng thế"])
EPS["n6"]["dang"]["fb"] = EPS["n6"]["dang"]["mo_ta"]

# 05/12: tập 7 → tập nhỏ 7 làm mới theo kiểu đã duyệt: cai đội dúi sọt, Anh Tư vừa đi nhặt đá sau lũy vừa kể;
# câu hài #1 (đá không đáng sợ, đáng sợ là nhặt trước bữa cơm) và #4 (vở chèo, vai người gánh đạo cụ).
SC["ND"] = S("Bãi sau lũy, nhặt đá giặc ném",
             f"SCENE ND (keep IDENTICAL in every clip of this scene): the open trampled ground just behind the earth rampart "
             f"of the Như Nguyệt in early 1077, bright hazy daylight; big round grey stones the size of a rice mortar lie "
             f"scattered in the mud and in shallow craters; the back of the rampart with its bamboo fences on one side; a "
             f"few Lý soldiers carry baskets of earth in the distance; Anh Tư walks with a big bamboo basket on his back; "
             f"{CAI} at the start.",
             "Cinematic hazy-daylight shot of trampled muddy ground behind a long earth rampart with bamboo fences, big "
             "round grey stones the size of a rice mortar scattered in the mud and in shallow craters, a few soldiers "
             "carrying baskets of earth far away, {FACE}, walking with a big bamboo basket on his back",
             "far thuds across the river, mud squelching, wind, a crow")
WALK7 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, hazy "
         "daylight, while he walks across the muddy ground behind the rampart with the big bamboo basket on his back, "
         "picking up stones as he goes and talking to the camera like telling a friend; ")
N7 = [
    ("Cai đội dúi em / cái sọt. / Đá giặc ném sang / phải nhặt bằng hết, / không để / vướng chân lính.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader shoves the big empty bamboo basket onto Anh Tư's back "
     "and points at the stones scattered across the ground without a word; Anh Tư sets off; then " + WALK7 + "he heaves "
     "the first heavy stone into the basket and staggers under the weight; only Anh Tư speaks, the squad leader never "
     "speaks",
     "Anh Tư staggering under the first stone"),
    ("Đá này / to bằng cái cối. / Em nhặt mãi… / định mang về nhà / xây cái chuồng lợn.", 0.4,
     WALK7 + "he weighs a round stone in both hands like a buyer at a market, turns it over admiringly, then mimes "
     "stacking stones into a little pen with his hands and smiles dreamily; only Anh Tư speaks",
     "Anh Tư admiring a round stone dreamily"),
    ("Đá giặc ném / không đáng sợ. / Đáng sợ là / cai đội bắt em / nhặt hết… / trước bữa cơm.", 0.4,
     WALK7 + "far behind him a new stone lands in the empty mud with a dull thud and a splash of mud, far from anyone; "
     "Anh Tư barely glances back, then looks worriedly at the sun and at the many stones still on the ground, and "
     "speeds up; only Anh Tư speaks",
     "Anh Tư hurrying, many stones still on the ground"),
    ("Đời em / như một vở chèo. / Tiếc là em / không đóng vai chính… / em đóng vai / người gánh đạo cụ.", 0.4,
     WALK7 + "he reaches a gap in the rampart where the squad leader stands pointing at it; Anh Tư sighs, tips the "
     "whole basket of stones into the gap to fill the rampart, looks at his dream pen gone, then at the camera; only "
     "Anh Tư speaks",
     "Anh Tư with the empty basket beside the filled gap"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N7):
    EPS["n7"]["clips"][_i].update(scene="ND", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n7"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n7"]["clips"][0]["label"] = "Lũy Như Nguyệt · tháng 1 năm 1077"
EPS["n7"]["scenes"] = scenes_for(EPS["n7"]["clips"])
EPS["n7"]["lien_tuc"] = True
EPS["n7"]["mach"] = ["Tập nhỏ 12h ngày 7, trước tập chính \"Đêm quân Tống vượt sông\".",
                     "**Mạch (cả 4 clip Anh Tư vừa đi nhặt đá sau lũy vừa nói):** cai đội dúi sọt, \"nhặt bằng hết\" → \"đá to bằng cái cối, định mang về xây chuồng lợn\" (gieo) → kho câu hài #1: \"đá không đáng sợ, đáng sợ là nhặt hết trước bữa cơm\" (đá rơi xa phía sau, không trúng ai) → kho câu hài #4: \"đời em như vở chèo… em đóng vai người gánh đạo cụ\", đổ cả sọt đá lấp chỗ lũy hở (callback chuồng lợn)."]
EPS["n7"]["dang"].update(mo_ta="Giặc ném đá sang bờ nam, cai đội dúi cho Anh Tư cái sọt: nhặt bằng hết 😅 Đá to bằng cái cối, Anh Tư định mang về xây chuồng lợn. Đá giặc ném không đáng sợ, đáng sợ là phải nhặt hết trước bữa cơm… rồi đổ cả sọt lấp chỗ lũy hở.",
                         hook_alt=["Đá giặc ném / không đáng sợ"])
EPS["n7"]["dang"]["fb"] = EPS["n7"]["dang"]["mo_ta"]

# 05/12: tập nhỏ 8 làm mới theo kiểu đi và nói liên tục: Anh Tư gánh tre dọc lũy, nhìn sang trại Tống im ắng;
# kho câu hài #8 (mỗi sáng hai lựa chọn) rồi callback "bàn nghỉ được thưởng hai bó tre".
SC["LN"] = S("Dọc lũy bờ nam buổi sáng, trại Tống im ắng",
             f"SCENE LN (keep IDENTICAL in every clip of this scene): the top of the long earth rampart on the south bank of "
             f"the Như Nguyệt river in early 1077, pale morning light and thin mist; rows of sharpened bamboo fences on the "
             f"river side; across the 100 m wide river the Song camp on the north bank lies QUIET and far away: grey tents, "
             f"idle wooden trebuchets, thin columns of cooking smoke, nobody moving toward the river; a few Lý soldiers mend "
             f"fences in the distance; Anh Tư walks along the rampart with a bundle of bamboo stakes on his shoulder; {CAI} "
             f"at the start.",
             "Cinematic pale-morning shot along the top of a long earth rampart on a river bank with rows of sharpened "
             "bamboo fences, across a wide misty river a quiet far army camp of grey tents with idle wooden trebuchets and "
             "thin cooking smoke, a few soldiers mending fences far away, {FACE}, walking along the rampart with a bundle "
             "of bamboo stakes on his shoulder",
             "morning birds, the river, wind in the bamboo, a mallet far away")
WALK8 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, pale "
         "morning light, while he walks along the top of the rampart with bamboo stakes on his shoulder, the quiet Song "
         "camp far across the river behind him, talking to the camera like telling a friend; ")
N8 = [
    ("Mấy hôm nay / bên kia sông / im như tờ. / Không ném đá, / không kết bè, / chỉ ngồi nhìn sang.", 1.5,
     "medium shot, 50mm, the first 1.5 seconds: the squad leader drops a bundle of bamboo stakes onto Anh Tư's shoulder "
     "and points along the rampart without a word; Anh Tư sets off; then " + WALK8 + "he nods across the river at the "
     "quiet far camp; only Anh Tư speaks, the squad leader never speaks",
     "Anh Tư walking, nodding at the quiet far camp"),
    ("Nghe đồn / tướng Tống Quách Quỳ / ra lệnh: / ai bàn đánh sẽ chém. / Cả trại / im thin thít.", 0.4,
     WALK8 + "he leans in and lowers his voice as if telling a secret, draws a finger across the air like a blade, then "
     "glances across the river at the silent camp and presses his lips shut; only Anh Tư speaks",
     "Anh Tư with his lips pressed shut, glancing across the river"),
    ("Mỗi sáng / em có hai lựa chọn: / ngủ tiếp, / hoặc nằm nghĩ / ngủ tiếp bao lâu. / Rồi cai đội chọn hộ.", 0.4,
     WALK8 + "he counts the two choices on two fingers with a dreamy smile, yawns, then hears a cough behind him, "
     "straightens up at once and walks faster; only Anh Tư speaks",
     "Anh Tư walking faster, straightened up"),
    ("Bên kia / ai bàn đánh thì bị chém. / Bên này / em vừa bàn nghỉ… / được thưởng / thêm hai bó tre.", 0.4,
     WALK8 + "he stops and starts to sit down for a rest; the squad leader steps into frame and drops two more bundles "
     "of bamboo stakes into his arms; Anh Tư staggers, then speaks to the camera, deadpan; only Anh Tư speaks",
     "Anh Tư holding three bundles of stakes, deadpan"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N8):
    EPS["n8"]["clips"][_i].update(scene="LN", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n8"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n8"]["clips"][0]["label"] = "Lũy Như Nguyệt · đầu năm 1077"
EPS["n8"]["scenes"] = scenes_for(EPS["n8"]["clips"])
EPS["n8"]["lien_tuc"] = True
EPS["n8"]["mach"] = ["Tập nhỏ 12h ngày 8, trước tập chính \"Nam quốc sơn hà\".",
                     "**Mạch (cả 4 clip Anh Tư gánh tre dọc lũy vừa đi vừa nói):** bên kia sông im như tờ, không ném đá, không kết bè → nghe đồn Quách Quỳ ra lệnh \"ai bàn đánh sẽ chém\", cả trại im thin thít (Việt sử lược, Tống sử: sau trận vượt sông không thành, Quách Quỳ cấm bàn đánh) → kho câu hài #8: \"mỗi sáng em có hai lựa chọn… rồi cai đội chọn hộ\" → callback: \"bên kia ai bàn đánh thì bị chém, bên này em vừa bàn nghỉ… được thưởng thêm hai bó tre\".",
                     "Chữ chú thích phe: lũy bờ nam (ô chàm, Lý), trại bên kia sông (ô đỏ, Tống)."]
EPS["n8"]["dang"].update(mo_ta="Sau trận vượt sông không thành, bên kia sông im như tờ: nghe đồn tướng Tống Quách Quỳ ra lệnh ai bàn đánh sẽ chém 😶 Bên này Anh Tư vừa bàn nghỉ… được thưởng thêm hai bó tre.",
                         hook_alt=["Bên kia bàn đánh bị chém / bên này bàn nghỉ / được thưởng tre"])
EPS["n8"]["dang"]["fb"] = EPS["n8"]["dang"]["mo_ta"]

# 06/12: tập nhỏ 9 làm mới theo kiểu đi và nói liên tục: Anh Tư ăn nắm cơm dọc lũy lúc rạng sáng, đếm khói bếp bên kia;
# kho câu hài #13 (lớn lên nhờ những lần hết cơm); kết nhân hậu, không giễu quân Tống đói.
SC["LS"] = S("Lũy bờ nam rạng sáng, nhìn khói bếp bên kia",
             "SCENE LS (keep IDENTICAL in every clip of this scene): grey-gold dawn on top of the long earth rampart on the "
             "south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences on the river side; across "
             "the 100 m wide misty river the Song camp on the north bank, far and soft: grey tents and only a few thin "
             "columns of cooking smoke rising into the pale sky; a few Lý soldiers far along the rampart; Anh Tư walks "
             "along the rampart holding a rice ball wrapped in a banana leaf.",
             "Cinematic grey-gold dawn shot along the top of a long earth rampart on a river bank with rows of sharpened "
             "bamboo fences, across a wide misty river a far army camp of grey tents with only a few thin columns of "
             "cooking smoke, a few soldiers far along the rampart, {FACE}, walking along the rampart holding a rice ball "
             "wrapped in a banana leaf",
             "dawn birds, the river, wind in the bamboo, a far cough across the water")
WALK9 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, grey-gold "
         "dawn light, while he walks along the top of the rampart with a rice ball in a banana leaf in his hand, the few "
         "thin smoke columns of the far camp behind him across the river, talking to the camera like telling a friend; ")
N9 = [
    ("Sáng sáng em / đếm khói bên kia. / Hôm qua hai mươi. / Nay còn mười hai. / Em đếm giỏi lên… / mà chẳng vui gì.", 0.4,
     WALK9 + "he points across the river with the rice ball, counting the thin smoke columns on his fingers, then lowers "
     "his hand, not smiling; only Anh Tư speaks",
     "Anh Tư lowering his counting hand"),
    ("Nghe nói bên ấy / thiếu lương, / lại gặp nắng ẩm, / nước độc. / Lính phương bắc / ốm la liệt.", 0.4,
     WALK9 + "he lowers his voice, wipes sweat from his forehead and squints at the damp heat rising off the river, "
     "then glances across at the quiet camp with a serious face; only Anh Tư speaks",
     "Anh Tư glancing across at the quiet camp, serious"),
    ("Người ta / lớn lên nhờ trận mạc. / Em lớn lên / nhờ những lần hết cơm. / Ung Châu / là lần thứ ba.", 0.4,
     WALK9 + "he holds up three fingers with a crooked proud grin, bites a big piece of his rice ball and chews happily; "
     "only Anh Tư speaks",
     "Anh Tư chewing his rice ball with a crooked grin"),
    ("Đói thì ai / cũng như ai. / Em ăn nắm cơm này / mà nhìn sang bên ấy… / tự nhiên / nuốt không trôi.", 0.4,
     WALK9 + "he stops, looks across the river at the thin smoke for a long moment, then slowly wraps the rest of his "
     "rice ball back in the banana leaf and looks at the camera without smiling; only Anh Tư speaks",
     "Anh Tư wrapping the rest of his rice ball, quiet"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N9):
    EPS["n9"]["clips"][_i].update(scene="LS", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n9"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n9"]["clips"][0]["label"] = "Lũy Như Nguyệt · đầu năm 1077"
EPS["n9"]["scenes"] = scenes_for(EPS["n9"]["clips"])
EPS["n9"]["lien_tuc"] = True
EPS["n9"]["mach"] = ["Tập nhỏ 12h ngày 9, trước tập chính \"Đêm vượt sông tập kích\".",
                     "**Mạch (cả 4 clip Anh Tư vừa ăn nắm cơm dọc lũy lúc rạng sáng vừa nói):** đếm khói bếp bên kia, \"hôm qua hai mươi, nay còn mười hai… em đếm giỏi lên mà chẳng vui gì\" → \"nghe nói bên ấy thiếu lương, gặp nắng ẩm, nước độc, lính ốm la liệt\" (sử Tống chép) → kho câu hài #13: \"người ta lớn lên nhờ trận mạc, em lớn lên nhờ những lần hết cơm; Ung Châu là lần thứ ba\" → kết nhân hậu: \"đói thì ai cũng như ai… tự nhiên nuốt không trôi\", gói lại nắm cơm.",
                     "Chữ chú thích phe: lũy bờ nam (ô chàm, Lý), khói bếp và trại bên kia sông (ô đỏ, Tống). Không giễu quân Tống đói, ốm."]
EPS["n9"]["dang"].update(mo_ta="Sáng nào Anh Tư cũng đếm khói bếp bên trại Tống: hôm qua hai mươi, nay còn mười hai 🔥 Bên ấy thiếu lương, không quen nắng ẩm phương nam, lính ốm la liệt. Anh Tư lớn lên nhờ những lần hết cơm… nên nhìn sang bên ấy, tự nhiên nuốt không trôi.",
                         hook_alt=["Đói thì ai / cũng như ai"])
EPS["n9"]["dang"]["fb"] = EPS["n9"]["dang"]["mo_ta"]

# 06/12: tập nhỏ 10 làm mới theo kiểu đi và nói liên tục: Anh Tư đi dọc lũy lúc hoàng hôn kể về Thái úy, leo chòi canh run chân.
SC["LH"] = S("Lũy bờ nam lúc hoàng hôn, chòi canh tre",
             "SCENE LH (keep IDENTICAL in every clip of this scene): warm golden sunset on top of the long earth rampart on "
             "the south bank of the Như Nguyệt river in early 1077; rows of sharpened bamboo fences; a tall bamboo watchtower "
             "with a ladder a little further along the rampart; across the wide river the Song camp far and soft in the "
             "haze; a few Lý soldiers resting far away; Anh Tư walks along the rampart with his spear on his shoulder.",
             "Cinematic golden sunset along the top of a long earth rampart on a river bank with rows of sharpened bamboo "
             "fences, a tall bamboo watchtower with a ladder further along, a far army camp soft in the haze across the wide "
             "river, {FACE}, walking along the rampart with a spear on his shoulder",
             "evening birds, the river, wind in the bamboo, a far drum")
WALK10 = ("walk-and-talk: the camera tracks backward in front of Anh Tư at walking pace, 35mm, smooth handheld, warm golden "
          "sunset light, while he walks along the top of the rampart with his spear on his shoulder, the far camp soft in "
          "the haze across the river behind him, talking to the camera like telling a friend; ")
N10 = [
    ("Các bác biết không, / hồi trận Như Nguyệt, / Thái úy Lý Thường Kiệt / đã gần sáu mươi tuổi.", 0.4,
     WALK10 + "he leans toward the camera as if sharing a secret and holds up five fingers and then nearly a sixth, "
     "eyes wide with admiration; only Anh Tư speaks",
     "Anh Tư holding up his fingers, eyes wide"),
    ("Hơn tám mươi tuổi, / ông vẫn còn / cầm quân / đánh Chiêm Thành. / Làm tướng / qua ba đời vua.", 0.4,
     WALK10 + "he counts the three reigns on three fingers, shakes his head in wonder and straightens his own back "
     "proudly as he walks; only Anh Tư speaks",
     "Anh Tư walking with his back straight, three fingers raised"),
    ("Gần sáu mươi tuổi / còn vượt sông đánh đêm. / Em hai mươi mấy / leo cái thang / mà chân run / như cầy sấy.", 0.4,
     WALK10 + "he reaches the bamboo watchtower, puts his foot on the ladder, climbs two rungs, then his knees start "
     "to shake; he clings to the ladder and gives the camera an embarrassed grin; only Anh Tư speaks",
     "Anh Tư clinging to the ladder with shaking knees"),
    ("Tối nay / là tập cuối rồi. / Các bác muốn / Anh Tư đi tiếp / trận nào nữa, / bình luận nhé!", 0.4,
     "medium shot, 50mm, warm golden sunset, one continuous shot: Anh Tư climbs carefully back down the ladder, stands "
     "on the rampart with the sunset behind him, looks at the camera with a warm faint smile, points at the camera, "
     "then raises his hand in a small wave; only Anh Tư speaks",
     "Anh Tư waving at the camera with the sunset behind"),
]
for _i, (_t, _a, _cam, _end) in enumerate(N10):
    EPS["n10"]["clips"][_i].update(scene="LH", who="tu", line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n10"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n10"]["clips"][0]["label"] = "Lũy Như Nguyệt · đầu năm 1077"
EPS["n10"]["scenes"] = scenes_for(EPS["n10"]["clips"])
EPS["n10"]["lien_tuc"] = True
# 07/12: ngữ pháp máy quay cho Muse (tools/may_quay.py) bật từ tập nhỏ 7
for _k in ("n7", "n8", "n9", "n10"):
    EPS[_k]["may_quay"] = True
EPS["n10"]["lich_su"] = EPS["n10"]["lich_su"] + ["**✱ Sử chép (A/B, đối chiếu trước khi đăng):** năm 1104, khi đã ngoài tám mươi, Lý Thường Kiệt còn cầm quân đánh Chiêm Thành, vua Chiêm phải trả lại đất ba châu (*Toàn thư*)."]
EPS["n10"]["mach"] = ["Tập nhỏ 12h ngày 10, trước tập cuối \"Giảng hòa\".",
                      "**Mạch (cả 4 clip Anh Tư đi dọc lũy lúc hoàng hôn vừa nói, nối liền):** \"hồi trận Như Nguyệt, Thái úy đã gần sáu mươi tuổi\" → \"hơn tám mươi tuổi ông vẫn cầm quân đánh Chiêm Thành, làm tướng qua ba đời vua\" → leo chòi canh: \"gần sáu mươi còn vượt sông đánh đêm, em hai mươi mấy leo cái thang mà chân run như cầy sấy\" → \"tối nay là tập cuối, các bác muốn Anh Tư đi tiếp trận nào, bình luận nhé\".",
                      "Chữ chú thích phe: lũy bờ nam (ô chàm, Lý)."]

# 05/12: chữ chú thích phe trên màn hình từ tập 8 (xem PHE trong _tap_chinh.py)
for _k, _m in {"n8": {1: [(1.6, 5.2, "Quân Lý · lũy bờ nam", "ly"), (5.6, 9.0, "Bên kia sông: trại Tống", "tong")],
                      2: [(0.6, 4.2, "Trại quân Tống · bờ bắc", "tong")]},
               "n9": {1: [(0.6, 4.2, "Quân Lý · lũy bờ nam", "ly"), (4.6, 8.4, "Khói bếp: trại Tống", "tong")],
                      2: [(0.6, 4.2, "Bên kia sông: trại Tống", "tong")]},
               "n10": {1: [(0.6, 4.2, "Quân Lý · lũy bờ nam", "ly")]}}.items():
    for _i, _v in _m.items():
        EPS[_k]["clips"][_i - 1]["phe"] = _v

# 09/12: anh bảo làm lại tập 5 lớn và nhỏ "phải hoành tráng". Tập nhỏ 5 giữ chủ đề hai tướng bất hòa, chuyển sang bờ bắc
# Như Nguyệt: cả đạo quân chờ thủy quân không đến (nối thẳng tập chính 5 tối cùng ngày). Clip 1 theo khuôn time-lapse máy
# khóa của video 30 giây đang thắng; clip 2 cẩu lên sau lưng hai tướng; clip 3 lính hầu đi giữa hai lều; clip 4 Anh Tư.
SC["TN"] = S("Bờ bắc Như Nguyệt, đại quân Tống chờ thuyền",
             "SCENE TN (keep IDENTICAL in every clip of this scene): the north bank of the Như Nguyệt river in January 1077 "
             "seen from high above: flat winter fields, the wide brown river curving away east toward the distant sea, the "
             "long Lý earth rampart with bamboo fences along the south bank at the bottom edge of the frame; on the north "
             "bank the Song army camps: rows of grey tents, wooden traction trebuchets, cooking smoke; a tall wooden "
             f"watchtower at the river's edge where {SONG_GEN} stand looking downstream.",
             "Epic high aerial shot of a wide brown river curving east through flat winter fields, a long earth rampart "
             "with bamboo fences along the near bank, on the far bank a vast camp of grey tents with wooden traction "
             "trebuchets and cooking smoke, a tall wooden watchtower at the water's edge, soldiers in padded red-brown coats",
             f"wind over the plain, a far camp murmur, a deep drum pulse, {EPIC} low")
EPS["n5"]["hook"] = "Cả đạo quân / đứng bên sông… / chờ một chiếc thuyền"
N5 = [
    ("TN", "narr", 0.8, "Quân Tống đến / bờ bắc sông Như Nguyệt. / Chủ tướng Quách Quỳ / ra lệnh: / dựng trại, / chờ thủy quân.",
     "High aerial, camera locked, time-lapse: over the days the Song camp spreads across the north bank like a grey "
     "tide, rows of tents and wooden trebuchets appear, cooking smoke thickens; cloud shadows race across, the light "
     "cycles from pale day to blue-hour torches and back; the wide river downstream to the east stays EMPTY, not a "
     "single sail ever arrives; the river, the watchtower and the Lý rampart on the south bank never move",
     "the vast camp on the north bank, the empty river winding east"),
    ("TN", "narr", 0.8, "Phó tướng Triệu Tiết / muốn đánh ngay. / Quách Quỳ lắc đầu: / không có thuyền, / không qua được sông.",
     "one continuous slow crane up, golden dusk: it starts close behind the two Song generals on the wooden watchtower, "
     "seen ONLY from behind, the tower's railing as the foreground anchor; one points hard across the river, the other "
     "shakes his head and turns to look downstream; the camera rises over them and eases backward to reveal the endless "
     "camp glowing with orange fires and the empty river winding east toward the sea, no sail on it",
     "the two generals tiny on the tower, the empty river at dusk"),
    ("TQ", "pt", 0.4, "Chủ tướng bảo: / chờ thuyền. / Phó tướng bảo: / chờ thì cạn lương. / Tôi chạy giữa hai lều… / cả đêm.",
     "walk-and-talk in the cold night camp: Steadicam floating backward in front of the young Song aide, 35mm, as he walks "
     "quickly with an oil lamp between two lit command tents, the generals' silhouettes on the canvas (only as shadows); "
     "the oil lamp is the key light on his tired face; in the background sentries warm their hands at a fire, a horse "
     "stamps, smoke drifts; he glances back at one tent, then ahead at the other, and speaks quietly to the camera, tired "
     "and human, with dignity, never mocked; only the aide speaks",
     "the aide with his oil lamp between the two lit tents"),
    ("NB", "tu", 0.4, "Bên kia / ngóng thuyền. / Bên này / em ngóng cơm. / Thuyền bị chặn ở biển… / cơm bị cai đội chặn.",
     "one continuous shot, golden dusk on the south rampart: medium, 50mm, Anh Tư holds an empty rice bowl and gazes "
     "downstream exactly like the far Song generals, then turns to look at the squad leader sitting on the rice pot with "
     "his arms crossed; Anh Tư speaks to the camera, deadpan; then a slow crane up and backward, the rice pot as the "
     "foreground anchor, reveals both banks: the long Lý rampart with its bamboo fences, the wide river, and the vast "
     "Song camp glowing with orange fires on the far bank, Anh Tư tiny with his bowl; only Anh Tư speaks",
     "both banks at dusk, Anh Tư tiny with his empty bowl"),
]
for _i, (_sc, _who, _a, _t, _cam, _end) in enumerate(N5):
    EPS["n5"]["clips"][_i].update(scene=_sc, who=_who, line=(_a, 9.2, _t), cam=_cam, end=_end, chuyen=None)
EPS["n5"]["clips"][-1]["chuyen"] = "fadeblack:0.4"
EPS["n5"]["clips"][0]["label"] = "Như Nguyệt · tháng 1 năm 1077"
EPS["n5"]["scenes"] = scenes_for(EPS["n5"]["clips"])
EPS["n5"]["may_quay"] = True
for _i in (0, 1):
    EPS["n5"]["clips"][_i]["ro_phe"] = True
EPS["n5"]["mach"] = ["Tập nhỏ 12h ngày 5, trước tập chính \"Thủy chiến Đông Kênh\". Hai tướng Tống là người thật nên chỉ quay từ phía sau; lính hầu là nhân vật hư cấu, dựng thông cảm.",
                     "**Làm lại 09/12, bản hoành tráng:** **time-lapse máy khóa** từ trên cao (khuôn video 30 giây đang thắng): trại Tống lan kín bờ bắc như thủy triều xám, ngày đêm trôi, khúc sông về phía biển vẫn trống, không một cánh buồm → **cẩu lên sau lưng hai tướng** trên chòi gỗ: một người chỉ sang sông, một người lắc đầu nhìn về phía biển (\"không có thuyền, không qua được sông\") → lính hầu cầm đèn dầu đi giữa hai lều (**Steadicam, đèn dầu là nguồn sáng**) → Anh Tư: \"bên kia ngóng thuyền, bên này em ngóng cơm… thuyền bị chặn ở biển, cơm bị cai đội chặn\", **cẩu lên** lộ cả hai bờ lúc hoàng hôn (móc sang tập chính tối nay: thuyền ấy bị chặn ở Đông Kênh).",
                     "Câu hài mới (thêm vào kho): \"bên kia ngóng thuyền, bên này em ngóng cơm\"."]
EPS["n5"]["lich_su"] = ["**Sử chép (B):** quân Tống đến bờ bắc sông Như Nguyệt khoảng giữa tháng 1/1077; chủ tướng Quách Quỳ thận trọng, chờ thủy quân và lương, phó tướng Triệu Tiết muốn đánh nhanh (sử Tống chép).",
                        "**Sử chép (A/B):** thủy quân Tống bị Lý Kế Nguyên chặn ngoài biển, không đến được (tập chính 5).",
                        "**Hư cấu:** lính hầu Tống và lời của anh ta, lời Anh Tư, cảnh chòi gỗ."]
EPS["n5"]["dang"].update(mo_ta="Quân Tống kéo đến bờ bắc sông Như Nguyệt. Chủ tướng Quách Quỳ ra lệnh dựng trại, chờ thủy quân; phó tướng Triệu Tiết muốn đánh ngay ⚖️ Cả đạo quân đứng bên sông… chờ một chiếc thuyền không bao giờ đến. Bên này, Anh Tư cũng ngóng: ngóng cơm.",
                         hook_alt=["Bên kia ngóng thuyền / bên này em ngóng cơm"])
EPS["n5"]["dang"]["fb"] = EPS["n5"]["dang"]["mo_ta"]
EPS["n5"]["clips"][0]["phe"] = [(0.8, 4.6, "Bờ bắc: đại quân Tống", "tong"), (5.0, 8.8, "Bờ nam: lũy quân Lý", "ly")]
EPS["n5"]["clips"][1]["phe"] = [(0.6, 4.2, "Hai tướng Tống", "tong")]
EPS["n5"]["clips"][3]["phe"] = [(0.6, 4.0, "Quân Lý · lũy bờ nam", "ly")]

if __name__ == "__main__":
    # Tập chính c1–c10 làm lại theo kiểu trailer (02–03/12): dựng bằng _tap_chinh.py; ở đây chỉ còn giữ nguồn sử,
    # phần đăng bài, tên file của tập chính để _tap_chinh.py dùng lại.
    keys = sys.argv[1:] or [k for k in EPS if k.startswith("n")]
    for k in keys:
        if k.startswith("c"):
            import _tap_chinh
            _tap_chinh.build(k)
        else:
            build(EPS[k])
