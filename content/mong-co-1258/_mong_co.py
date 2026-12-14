#!/usr/bin/env python3
"""Loạt "Mông Cổ lần 1 · 1258" (khung duyệt 09/12/2026, xem README.md).

Dùng chung khung dựng `../bach-dang-1288/_nt_engine.py` và các luật đầu prompt của loạt Như Nguyệt (HARD RULES, nối khung
cuối, ảnh mẫu). Mọi tập bật ngữ pháp máy quay (may_quay). Tập chính theo "Chuẩn hoành tráng" trong README.
Chạy: python3 _mong_co.py            → dựng mọi tập đã viết
      python3 _mong_co.py qb1 c1     → dựng tập chọn
Khóa: qb1–qb3 (video 30 giây quảng bá), c1–c10 (tập chính 19h), n1–n10 (tập nhỏ 12h).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "nhu-nguyet-1077"))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

import _nguon as NN  # noqa: E402  (luật HARD RULES, nối khung cuối, ảnh mẫu của loạt Như Nguyệt)
import _nt_engine as E  # noqa: E402
from _nt_engine import EPIC, build  # noqa: E402

BASE_MC = ("Epic cinematic historical film, live-action, photorealistic, vertical 9:16. Đại Việt, Trần dynasty, {era}. "
           "TRẦN ARMY 1257-1258: topknots, black-lacquered teeth, bare feet, short brown and indigo cotton jackets, loose dark "
           "trousers; mostly NO armor (a few officers: dark leather lamellar vest); long spears, single-edged sabres, "
           "crossbows, round rattan shields; NO metal helmets. "
           "MONGOL ARMY 1257-1258: long wrap-over deel robes in brown, grey and dark blue with fur trim, fur-trimmed hats or "
           "simple leather helmets, a few in leather lamellar armor, composite bows and quivers, small sturdy horses with "
           "thick manes; NO plate armor, NO writing on clothes. "
           "The Trần king is always only far away and out of focus, a small blurred figure, he never speaks; every real "
           "general and official (Trần Thủ Độ, Lê Phụ Trần, the Mongol commander) is seen ONLY from behind or far away. "
           "Mongol soldiers are shown as tired human beings far from home, never as a joke. No text, no subtitles, no "
           "readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere, no "
           "blood, no gore, no wounds, no dead bodies, nobody killed on screen, no children.")
QUAN_PHUC = (" Period costume, the same in every image of this series (1257-1258): Trần soldiers wear short brown or indigo "
             "cotton jackets, loose dark trousers, bare feet, topknots or cloth headbands, round rattan shields, spears, "
             "crossbows, NO metal helmets; Mongol riders wear long fur-trimmed deel robes in brown, grey or dark blue, fur "
             "hats or leather helmets, composite bows, small horses with thick manes; no flags or banners, no readable writing")
_CO_LINH = re.compile(r"soldier|squad leader|\{FACE\}|guards|army|camp|riders|horsemen|rowers|war boats|envoys", re.I)
CAI = ("the squad leader, a gruff Trần soldier in his 40s with a topknot, a short indigo cotton jacket under a dark leather "
       "lamellar vest, loose trousers, barefoot, with a sabre and a rattan shield, no helmet")
NOI_CAM = ("Steadicam floating backward in front of Anh Tư at walking pace, 35mm, while he walks and talks to the camera like "
           "telling a friend; ")


def S(name, lock, img, amb):
    them = QUAN_PHUC if _CO_LINH.search(img) else ""
    return dict(name=name, lock=lock, img=img + "," + them + (", " if them else " ") + "realistic, vertical 9:16.", amb=amb)


def C(scene, who, a, text, cam, end, **kw):
    return dict(scene=scene, who=who, line=(a, 9.2, text), cam=cam, end=end, **kw)


def dang(tieu_de, mo_ta, hoi, ghim, tra_loi, the, icon="⚔️", alt=None):
    return dict(tieu_de=tieu_de, icon=icon, tag_tt="#nhatran", hook_alt=alt or [tieu_de], mo_ta=mo_ta, hoi=hoi, ghim=ghim,
                tra_loi=tra_loi, nguon="Đại Việt sử ký toàn thư, Nguyên sử",
                the=the + ", nhà trần, kháng chiến chống mông cổ, đông bộ đầu", fb=mo_ta)


COMMON = dict(loat="Mông Cổ 1258", loat_tag="#mongco1258", loat_fb="#MongCo1258", tag="#khangchienchongmongco",
              tag_fb="#KhangChienChongMongCo", base_t=BASE_MC, dir=HERE, the_duoi="mông cổ 1258, trần thái tông, trần thủ độ",
              so_tieu_de=True, khong_mit=True, khong_anh_mau=NN.KHONG_ANH_MAU, cam_dau=NN.CAM_DAU,
              ref_scope=NN.REF_SCOPE, cam_noi=NN.CAM_NOI, may_quay=True, phe_ten=("Trần", "Mông Cổ"))
SC = {}
EPS = {}


def ep(key, so, slug, title, era, hook, end, clips, mach, lich_su, d, loai="tập", tong="/10", gio="19h tối",
       dat_xem=None, **kw):
    e = dict(COMMON, so=so, base=f"mc1258-{key}-{slug}", title=title, era=era, hook=hook, end=end, clips=clips,
             scenes={k: SC[k] for k in dict.fromkeys(c["scene"] for c in clips)}, mach=mach, lich_su=lich_su, dang=d,
             loai=loai, tong=tong, gio=gio, dat_xem=dat_xem or f"{loai}, đăng {gio[:3]} · {len(clips)} clip", **kw)
    EPS[key] = e
    return e


def phe(e, m):
    """Chữ chú thích phe: {clip: [(giây đầu, giây cuối, chữ ≤25 ký tự, "ly" = quân Trần ô chàm | "tong" = Mông Cổ ô đỏ)]}."""
    for i, v in m.items():
        e["clips"][i - 1]["phe"] = v


# ───────────────────────── Bối cảnh ─────────────────────────
SC["TLC"] = S("Thăng Long nhìn từ trên cao (một góc máy khóa cho cả video)",
              "SCENE TLC (keep IDENTICAL in every clip of this scene): the capital Thăng Long at the end of 1257 seen from "
              "high above, camera locked: the earth-and-brick citadel walls, curved tiled roofs of palaces and temples "
              "inside, streets of tiled and thatched houses with markets, the wide brown Red River along the bottom of the "
              "frame with a long riverside wharf (Đông Bộ Đầu) and many boats, one giant old banyan tree at the river gate "
              "as a permanent landmark, the lake to the upper left, low winter mist.",
              "Epic high aerial view of an ancient Vietnamese walled capital by a wide brown river, earth-and-brick citadel "
              "walls, curved tiled palace roofs, streets of tiled and thatched houses and markets, a long riverside wharf "
              "with many wooden boats, a giant old banyan tree at the river gate, a lake in the upper left, low winter mist, "
              "pale morning light",
              f"wind over the city, distant market voices, river water, {EPIC} low")
SC["SHB"] = S("Sông Hồng đêm cuối tháng Chạp, bến Đông Bộ Đầu phía trước",
              "SCENE SHB (keep IDENTICAL in every clip of this scene): the wide Red River at night at the end of the lunar "
              "year, seen from a high fixed point above the water looking upstream: a long column of slim Trần war boats "
              "with many rowers moves upstream in the dark, without torches; ahead on the right bank the long wharf of Đông "
              "Bộ Đầu below the dark walls of Thăng Long, a few far campfires of the Mongol camp; the giant banyan tree at "
              "the river gate as a landmark; thin mist on the water.",
              "Epic high aerial night view of a wide river with a long column of slim wooden war boats and many rowers "
              "moving upstream without torches, ahead on the right bank a long wharf below the dark walls of an ancient "
              "city, a few far campfires, a giant banyan tree at the river gate, thin mist on the water, deep blue night",
              f"oars dipping softly, water, a far dog barking, {EPIC} very low")
SC["CT"] = S("Cổng thành Thăng Long rạng sáng",
             "SCENE CT (keep IDENTICAL in every clip of this scene): the great wooden gate tower of the Thăng Long citadel "
             "at misty dawn in 1257, a curved tiled roof over a thick earth-and-brick wall, a stone-paved road leading in, "
             "Trần guards with spears and rattan shields on both sides; a small group of Mongol envoys on small sturdy "
             "horses rides in through the gate; Anh Tư stands guard on the left side of the gate.",
             "Cinematic misty dawn shot of a great wooden gate tower with a curved tiled roof on a thick earth-and-brick "
             "citadel wall, a stone road leading in, guards with spears and rattan shields on both sides, a small group of "
             "envoys in fur-trimmed robes on small sturdy horses riding in, {FACE}, standing guard on the left of the gate",
             "hooves on stone, horses snorting, dawn birds, a low gong far inside")
SC["DT"] = S("Điện triều Trần",
             "SCENE DT (keep IDENTICAL in every clip of this scene): a great wooden hall of the Trần court in 1257, "
             "red-lacquered columns in two long rows, golden morning shafts of light through high lattice windows, dust "
             "hanging in them; officials in dark robes kneel in rows on both sides; far at the end on a raised dais the "
             "king sits, small and blurred; in the middle of the hall a Mongol envoy in a fur-trimmed robe stands seen "
             "only from behind, holding an unrolled letter with only blurred marks.",
             "Cinematic wide shot of a great wooden royal hall with red-lacquered columns, golden shafts of morning light "
             "through high lattice windows with hanging dust, officials in dark robes kneeling in rows, a small blurred "
             "figure on a raised dais far away, an envoy in a fur-trimmed robe seen from behind in the middle of the hall",
             "silence, robes rustling, a far gong, a low drone")
SC["NG"] = S("Cổng ngục giam sứ",
             "SCENE NG (keep IDENTICAL in every clip of this scene): a small walled courtyard inside the citadel in "
             "autumn 1257: a heavy wooden door with a bar, a thatched guard shelter, a big old frangipani tree, a stone "
             f"water jar; {CAI} stands by the door; Anh Tư on guard with a spear.",
             "Cinematic shot of a small walled courtyard with a heavy barred wooden door, a thatched guard shelter, an old "
             "frangipani tree, a stone water jar, a gruff squad leader by the door, {FACE}, on guard with a spear",
             "crickets, wind in the tree, a far gong, footsteps")
SC["VN"] = S("Trại Mông Cổ ở thung lũng Vân Nam",
             "SCENE VN (keep IDENTICAL in every clip of this scene): a Mongol camp in a wide mountain valley of Yunnan at "
             "dusk in 1257: round felt tents in long rows, herds of small horses, cooking fires, layered blue mountain "
             "ridges fading into haze; on a rocky ridge above the camp the Mongol commander stands far away, seen only "
             "from behind, looking south.",
             "Epic aerial dusk shot of a vast camp of round felt tents in a wide mountain valley, herds of small horses, "
             "cooking fires, riders in fur-trimmed robes, layered blue mountain ridges fading into haze, a lone commander "
             "far away on a rocky ridge seen from behind",
             f"wind, horses, a far throat-song hum, {EPIC} low")
SC["TTL"] = S("Thành Thăng Long lúc hoàng hôn, trên mặt thành",
              "SCENE TTL (keep IDENTICAL in every clip of this scene): the top of the earth-and-brick citadel wall of Thăng "
              "Long at golden dusk in 1257, a walkway with a low parapet, torches being lit along it; below, the roofs of "
              "the capital and the wide Red River glowing; Anh Tư stands on the wall with his spear; the squad leader "
              "walks past behind him.",
              "Cinematic golden dusk shot on top of an ancient earth-and-brick citadel wall with a low parapet and torches "
              "being lit, the tiled roofs of a capital and a wide glowing river below, {FACE}, standing on the wall with "
              "his spear",
              "wind on the wall, torches catching, far bells, the bamboo flute motif")
SC["DTR"] = S("Doanh trại nhà Trần trong kinh thành, buổi sáng",
              "SCENE DTR (keep IDENTICAL in every clip of this scene): a Trần army camp inside Thăng Long in autumn 1257, "
              "soft golden morning light through thin mist: long thatched barracks, a packed-earth training yard where "
              "soldiers practise with crossbows at straw targets and drill with spears, weapon racks, a stone water jar; "
              f"{CAI} at the start; Anh Tư walks across the yard.",
              "Cinematic golden-morning shot of an army camp of long thatched barracks and a packed-earth training yard, "
              "soldiers practising with crossbows at straw targets and drilling with spears, weapon racks, thin mist, "
              "{FACE}, walking across the yard",
              "crossbow strings, wooden spears clacking, a drill chant, morning birds")


# ═════════════════ 3 video 30 giây quảng bá (time-lapse máy khóa, khuôn video đang thắng) ═════════════════
_KHOA = ("Time-lapse, LOCKED camera high above for all 10 seconds, the same view as the attached image: no zoom, no pan, "
         "no cut; the city walls, the river, the wharf and the giant banyan tree never move; ")
QB = dict(loai="video giới thiệu", tong="/3", gio="19h tối", lien_tuc=True, noi_tat_ca=True,
          dat_xem="video 30 giây quảng bá loạt Mông Cổ 1258 · 3 clip nối liền một góc máy")

ep("qb1", "1", "thang-long-bo-trong", "Thăng Long bỏ trống", "the end of 1257, the Mongol invasion",
   "Giặc vào kinh thành / không gặp một ai", "Loạt mới / Mông Cổ 1258 · 22/1 →", [
       C("TLC", "narr", 0.8, "Cuối năm 1257, / quân Mông Cổ / từ Vân Nam tràn xuống. / Triều Trần ra lệnh: / dân rời kinh thành.",
         _KHOA + "days flash by in pale winter light: at first the streets are crowded with tiny people, market stalls "
         "and carts; then long lines of people with shoulder poles and carts begin to stream out of the gates toward the "
         "river, and boats crowd the wharf being loaded",
         "long lines of tiny people streaming toward the crowded wharf", label="Thăng Long · cuối năm 1257"),
       C("TLC", "narr", 0.8, "Thuyền chở người, / chở lương, / xuôi sông Hồng. / Phố xá, cung điện… / bỏ lại / một thành trống không.",
         _KHOA + "the loaded boats push off from the wharf and stream downstream in long lines; the markets fold away, "
         "the streets thin out day by day, cooking smoke disappears from the roofs one by one, until the city lies still",
         "the empty city, the last boats far downstream"),
       C("TLC", "narr", 0.8, "Quân Mông Cổ / vào được kinh thành… / nhưng không gặp một ai, / không có gì ăn. / Chín ngày sau…",
         _KHOA + "the time-lapse slows to real time at golden dusk: far at the northern gate a soft haze of dust rises and "
         "small riders in fur-trimmed robes enter the empty streets, tiny and soft; they slow down and stop in the empty "
         "squares; the light turns to blue hour, deep cobalt still glowing; only a few Mongol campfires bloom in the vast "
         "dark city",
         "blue hour, a few campfires in the vast empty city, stable and clean", chuyen="fadeblack:0.5"),
   ], ["Video quảng bá 1/3 (đăng 15/1), khuôn time-lapse máy khóa của video 30 giây \"Dựng phòng tuyến Như Nguyệt\" đang thắng.",
       "**Cấu trúc:** Trước–Sau. Thành đông đúc → dân rời đi → giặc vào thành trống; câu cuối \"Chín ngày sau…\" để ngỏ, dẫn sang loạt."],
   ["**Sử chép (A):** cuối năm 1257 quân Mông Cổ (Ngột Lương Hợp Thai) từ Vân Nam tràn vào; triều Trần lui khỏi kinh thành, quân Mông Cổ vào Thăng Long.",
    "**Dựng hình:** cảnh dân rời kinh bằng thuyền; số người, số thuyền không nêu."],
   dang("Thăng Long bỏ trống", "Cuối năm 1257, quân Mông Cổ từ Vân Nam tràn xuống. Triều Trần ra lệnh rời kinh thành 🏯 Thuyền chở người, chở lương xuôi sông Hồng. Quân Mông Cổ vào được kinh thành… nhưng không gặp một ai, không có gì ăn.",
        "Bạn có biết chín ngày sau chuyện gì xảy ra không?", "Loạt mới \"Mông Cổ 1258\" bắt đầu 22/1 🔥",
        ["(Hỏi bỏ trống kinh thành) \"Sử chép triều Trần lui khỏi Thăng Long, quân Mông Cổ vào thành trống; cảnh trong video là dựng lại.\""],
        "thăng long 1258, vườn không nhà trống, mông cổ đánh đại việt", icon="🏯", alt=["Thăng Long / bỏ trống"]), **QB)

ep("qb2", "2", "chin-ngay-thanh-trong", "Chín ngày trong thành trống", "early 1258, the Mongol army inside the empty capital",
   "Chiếm được kinh thành… / mà không có gì ăn", "Loạt mới / Mông Cổ 1258 · 22/1 →", [
       C("TLC", "narr", 0.8, "Quân Mông Cổ / đóng trong thành trống. / Ngày đầu, / khói bếp của họ / bốc lên khắp phố.",
         _KHOA + "the city is empty of townspeople; Mongol riders and their small horses fill the squares, tiny and soft; "
         "on the first day many columns of cooking smoke rise from all over the city; clouds race across",
         "many columns of cooking smoke over the occupied city", label="Thăng Long · đầu năm 1258"),
       C("TLC", "narr", 0.8, "Nhưng kho đã hết lương, / đồng không còn lúa. / Ngựa đói / gặm trơ cả cỏ / ven đường.",
         _KHOA + "days flash by: the fields around the walls are bare stubble, the grass along the streets and the river "
         "bank turns from green to bare brown earth as the herds of horses graze it down; riders come back from the "
         "countryside with nothing on their saddles",
         "bare brown earth along the streets, the herds standing still"),
       C("TLC", "narr", 0.8, "Khói bếp / thưa dần mỗi ngày. / Còn ngoài sông, / thuyền quân Trần / đang lặng lẽ tụ về.",
         _KHOA + "the columns of smoke over the city grow fewer day by day; the time-lapse slows at golden dusk; far "
         "downstream at the bottom edge of the frame, in the mist on the river, a long column of slim Trần boats gathers "
         "silently without torches; the light turns to blue hour",
         "blue hour, only a few thin smokes over the city, the boats gathered far downstream", chuyen="fadeblack:0.5"),
   ], ["Video quảng bá 2/3 (đăng 18/1). Cùng góc máy với qb1 (cùng ảnh cảnh TLC), nên ba video xem liền như một câu chuyện."],
   ["**Sử chép (A/B):** quân Mông Cổ ở Thăng Long khoảng chín ngày (các sách ghi khác nhau), thiếu lương; rồi quân Trần phản công ở Đông Bộ Đầu.",
    "**Dựng hình:** ngựa gặm cỏ, khói bếp thưa dần."],
   dang("Chín ngày trong thành trống", "Quân Mông Cổ chiếm được Thăng Long… nhưng kho không còn lương, đồng không còn lúa 🐎 Ngựa đói gặm trơ cả cỏ ven đường, khói bếp thưa dần mỗi ngày. Còn ngoài sông, thuyền quân Trần đang lặng lẽ tụ về.",
        "Theo bạn, vì sao chiếm được kinh thành mà vẫn thua?", "Loạt mới \"Mông Cổ 1258\" bắt đầu 22/1 🔥",
        ["(Hỏi chín ngày) \"Sử Việt chép quân Mông Cổ ở Thăng Long khoảng chín ngày; các sách ghi khác nhau.\""],
        "mông cổ 1258, thăng long, chín ngày", icon="🐎", alt=["Chín ngày / trong thành trống"]), **QB)

ep("qb3", "3", "dong-bo-dau-rang-sang", "Đông Bộ Đầu rạng sáng", "the end of the lunar year, early 1258, the Trần counterattack",
   "Đêm cuối tháng Chạp / thuyền đi không một tiếng", "Loạt mới / Mông Cổ 1258 · 22/1 →", [
       C("SHB", "narr", 0.8, "Cuối tháng Chạp, / đoàn thuyền quân Trần / ngược sông Hồng / trong đêm. / Vua và Thái tử / cùng đi.",
         "Camera LOCKED high above the river for all 10 seconds, no zoom, no pan, no cut; the river, the wharf, the "
         "walls and the banyan tree never move; deep blue night: the long column of slim boats slides upstream through "
         "thin mist, oars moving together, no torches; one larger boat in the middle of the column, its people only "
         "small dark shapes",
         "the dark column of boats halfway up the frame", label="Sông Hồng · cuối tháng Chạp"),
       C("SHB", "narr", 0.8, "Mái chèo / nhấc lên, hạ xuống / đều đều, / không một tiếng động. / Trước mặt: / bến Đông Bộ Đầu.",
         "Camera LOCKED, same view, time-lapse: the night slowly turns to blue hour, the sky warming to deep cobalt at "
         "the horizon; the column of boats draws closer and closer to the wharf, the oars rising and falling in "
         "perfect rhythm, silver ripples behind each boat; the Mongol campfires on the bank burn low",
         "blue hour, the boats close to the wharf"),
       C("SHB", "narr", 0.8, "Rạng sáng / 24 tháng Chạp, / trống trận nổi lên. / Kinh thành / sắp trở về. / Loạt mới: Mông Cổ 1258.",
         "Camera LOCKED, same view, time-lapse slowing to real time: the sun rises behind the city, golden light breaks "
         "across the mist; the boats reach the wharf all along its length; the sound of war drums; far on the bank tiny "
         "riders turn their horses away from the river; no fighting is seen, nobody falls",
         "golden sunrise over the city, the boats along the whole wharf", chuyen="fadeblack:0.5"),
   ], ["Video quảng bá 3/3 (đăng 21/1, hôm trước khi loạt bắt đầu). Một góc máy khóa trên sông, đêm → giờ xanh → rạng sáng."],
   ["**Sử chép (A):** ngày 24 tháng Chạp năm Đinh Tỵ, vua Trần Thái Tông và Thái tử ngự thuyền tiến đến Đông Bộ Đầu đánh, quân Mông Cổ thua chạy.",
    "**Dựng hình:** đêm hôm trước thuyền ngược sông trong im lặng."],
   dang("Đông Bộ Đầu rạng sáng", "Cuối tháng Chạp, đoàn thuyền quân Trần ngược sông Hồng trong đêm, vua và Thái tử cùng đi 🌅 Mái chèo nhấc lên, hạ xuống, không một tiếng động. Rạng sáng 24 tháng Chạp, trống trận nổi lên ở bến Đông Bộ Đầu.",
        "Bạn đã nghe về trận Đông Bộ Đầu chưa?", "Loạt mới \"Mông Cổ 1258\" bắt đầu ngày mai, 22/1 🔥",
        ["(Hỏi ngày) \"Sử chép ngày 24 tháng Chạp năm Đinh Tỵ; năm nay 24 tháng Chạp rơi vào cuối tháng 1, tập cuối của loạt đăng đúng ngày ấy.\""],
        "đông bộ đầu, trần thái tông, mông cổ 1258", icon="🌅", alt=["Rạng sáng / 24 tháng Chạp"]), **QB)

# ═════════════════ Tập nhỏ 1 · Anh Tư lính nhà Trần (22/1, 12h) ═════════════════
_W1 = ("walk-and-talk: " + NOI_CAM + "soft golden morning light through thin mist; in the background soldiers shoot "
       "crossbows at straw targets, a pair drill with spears, a man carries a water jar; ")
ep("n1", "1", "anh-tu-linh-nha-tran", "Anh Tư lính nhà Trần", "autumn 1257, a Trần army camp in Thăng Long",
   "Đổi triều rồi / mà em vẫn đi lính", "Tối nay 19h / Sứ giả không về →", [
       C("DTR", "tu", 1.2, "Đổi triều rồi / mà em vẫn đi lính. / Nhà Lý xong, / giờ sang nhà Trần. / Áo đổi, / cai đội… vẫn thế.",
         "medium shot, 50mm, the first second: the squad leader tosses a rolled brown jacket at Anh Tư's chest and walks "
         "off without a word; then " + _W1 + "Anh Tư pulls the jacket on as he walks, looks back at the squad leader and "
         "then at the camera, resigned; only Anh Tư speaks",
         "Anh Tư in the new jacket, glancing back at the squad leader", label="Thăng Long · mùa thu năm 1257"),
       C("DTR", "tu", 0.4, "Lính nhà Trần / búi tóc, nhuộm răng đen. / Em nhuộm hôm qua, / cười một cái… / cả trại tưởng / em mất răng.",
         _W1 + "he taps his topknot, then gives the camera a wide proud grin showing his freshly lacquered black teeth; "
         "two soldiers behind him stop and stare; only Anh Tư speaks",
         "Anh Tư grinning with black teeth, two soldiers staring"),
       C("DTR", "tu", 0.4, "Nghe đồn / giặc lần này / là quân Mông Cổ, / đánh đâu thắng đấy, / ngựa chạy / nhanh như gió.",
         _W1 + "he lowers his voice like telling a secret, then gallops two fingers through the air fast like a horse; "
         "a gust of wind blows dust across the yard behind him; only Anh Tư speaks",
         "Anh Tư's two fingers galloping in the air, dust blowing behind"),
       C("DTR", "tu", 0.4, "Ngựa họ / chạy nhanh như gió. / Em không nhanh bằng ngựa… / nhưng chạy về nhà / thì em / thuộc đường hơn.",
         _W1 + "he stops at the camp gate, looks out at the road toward the city with a sly confident smile, taps his "
         "temple, then the squad leader's hand lands on his shoulder and turns him back toward the yard; Anh Tư looks "
         "at the camera, caught; then the camera cranes up slowly over the gate to reveal the whole camp and the roofs "
         "of Thăng Long in the morning mist; only Anh Tư speaks",
         "the whole camp and the roofs of Thăng Long in the morning mist, Anh Tư tiny at the gate", chuyen="fadeblack:0.4"),
   ], ["Tập nhỏ 12h ngày 22/1, mở loạt. Anh Tư đi dọc sân tập, nói liền mạch, kết bằng cẩu lên lộ cả doanh trại và mái nhà Thăng Long.",
       "**Mạch:** đổi triều mà vẫn đi lính, áo đổi mà cai đội vẫn thế (gài: Anh Tư lính lâu năm nhất kênh) → nhuộm răng đen, cười một cái cả trại tưởng mất răng → nghe đồn ngựa Mông Cổ nhanh như gió → \"em không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn\", bị cai đội xoay vai lại."],
   ["**Đúng thời:** búi tóc, nhuộm răng đen là phong tục người Việt thời ấy; lính Trần phần nhiều không giáp, không mũ sắt.",
    "**Hư cấu:** toàn bộ lời Anh Tư."],
   dang("Anh Tư lính nhà Trần", "Đổi triều rồi mà Anh Tư vẫn đi lính: nhà Lý xong, giờ sang nhà Trần 😅 Áo đổi, cai đội vẫn thế. Nghe đồn giặc lần này là quân Mông Cổ, ngựa chạy nhanh như gió… Anh Tư không nhanh bằng ngựa, nhưng chạy về nhà thì thuộc đường hơn.",
        "Bạn có biết vì sao người Việt xưa nhuộm răng đen không?", "Tối nay 19h: tập 1 \"Sứ giả không về\" 🐎",
        ["(Hỏi răng đen) \"Nhuộm răng đen là phong tục lâu đời của người Việt, vừa làm đẹp vừa giữ răng theo quan niệm xưa.\""],
        "lính nhà trần, nhuộm răng đen, mông cổ 1258", icon="😅", alt=["Áo đổi / cai đội vẫn thế"]),
   loai="tập nhỏ", gio="12h trưa", lien_tuc=True)
phe(EPS["n1"], {1: [(1.4, 5.0, "Quân Trần · Thăng Long", "ly")]})

# ═════════════════ Tập chính 1 · Sứ giả không về (22/1, 19h) ═════════════════
ep("c1", "1", "su-gia-khong-ve", "Sứ giả không về", "autumn 1257, before the Mongol invasion",
   "Sứ giặc đến đòi hàng… / vua sai giam lại", "Follow để xem / Sửa khí giới cả nước →", [
       C("CT", "narr", 0.8, "Năm 1257, / sứ giả Mông Cổ / phi ngựa đến Thăng Long, / mang lời đòi / vua Trần thần phục.",
         "One continuous crane up, about 6 seconds, misty dawn: it starts low on the stone road just behind the hooves of "
         "the envoys' small horses as the foreground anchor, dust and mist kicked up; the riders pass under the great "
         "gate tower; the camera rises over the gate roof and eases backward to reveal the whole citadel and the curved "
         "roofs of Thăng Long in layers of pale mist, the Red River glowing beyond, the riders now tiny on the road inside",
         "the whole capital in the dawn mist, the envoys tiny inside the gate", label="Thăng Long · năm 1257"),
       C("CT", "tu", 0.4, "Đoàn sứ đi qua, / ngựa thấp mà khỏe, / người ngồi trên / mặt lạnh như tiền. / Em đứng gác… / em cũng lạnh.",
         "medium shot, 50mm, golden dawn light from the side, rack focus: the last envoy rides past in the soft "
         "foreground; focus pulls to Anh Tư standing guard at the gate, stiff as a post, spear upright; he lets out a "
         "breath when the riders have passed, shivers, and speaks to the camera; in the background guards close a side "
         "door, a dog trots past; only Anh Tư speaks",
         "Anh Tư shivering at his post after the riders pass"),
       C("DT", "narr", 0.8, "Trong điện, / sứ giả đọc thư: / Đại Việt phải mở đường / và quy phục. / Cả điện / im phăng phắc.",
         "Static, perfectly symmetrical wide of the great hall, low-key with golden shafts of light through the high "
         "windows as the only source, dust hanging in the beams: the envoy, seen only from behind, holds the unrolled "
         "letter in the centre; the rows of kneeling officials do not move; the king far away on the dais, small and "
         "blurred; then a very slow push-in down the centre aisle toward the envoy's back",
         "the envoy from behind in the shaft of light, the silent hall", label="Điện triều Trần"),
       C("DT", "narr", 0.8, "Vua Trần / không nhận lời. / Sứ giả bị giam lại, / còn cả nước / được lệnh / sửa sang khí giới.",
         "Low angle, 35mm, camera slightly below eye height, golden shafts of light: two Trần guards step in from both "
         "sides of the frame and stand beside the envoy, who is seen only from behind; he slowly rolls up his letter; the "
         "officials rise from their knees together in silhouette against the bright windows; the king remains far and "
         "blurred; nobody is touched roughly",
         "the officials rising in silhouette, the envoy between two guards"),
       C("NG", "cai", 0.4, "Thằng Tư! / Từ hôm nay / mày canh ngục sứ giả. / Không cho ai vào, / không cho ai ra!",
         "medium shot, 50mm, dappled autumn light through the frangipani leaves: the squad leader slams the bar across "
         "the heavy door, turns and points two fingers at his own eyes and then at Anh Tư, stern; Anh Tư stays out of "
         "frame; only the squad leader speaks",
         "the squad leader pointing, the barred door behind him"),
       C("NG", "tu", 0.8, "Canh ngày, / canh đêm. / Sứ giả không trốn được… / còn em / thì không được về / ăn cơm nhà.",
         "Camera LOCKED, medium-wide of the courtyard, time-lapse: days and nights flash by, the frangipani drops its "
         "leaves, rain comes and goes, the shadows swing across the yard; the barred door never opens; Anh Tư stands by "
         "the door, sits, dozes against the wall, is woken by the squad leader, stands again, over and over; Anh Tư's "
         "voice is heard as an off-screen voice-over, his lips do not need to move",
         "Anh Tư dozing against the wall at dusk, the door still barred"),
       C("VN", "narr", 0.8, "Trong khi đó, / ở Vân Nam, / tướng Mông Cổ / Ngột Lương Hợp Thai / đợi mãi / không thấy sứ về.",
         "Aerial, very high, slow and level, golden dusk: the vast Mongol camp in the mountain valley reads like a map, "
         "rows of round felt tents, herds of horses moving like dark water, cooking smoke rising in many thin columns, "
         "layered blue ridges fading into haze to the south; at the end the camera drifts toward the lone commander far "
         "away on the rocky ridge, seen only from behind, a dark silhouette against the sunset, looking south",
         "the commander's silhouette on the ridge above the vast camp", label="Vân Nam · cuối năm 1257"),
       C("TTL", "tu", 0.4, "Sứ không về, / thì giặc sẽ tự đến. / Cai đội bảo: / mày canh ngục giỏi… / mai ra biên giới / canh tiếp.",
         "One continuous shot, golden dusk: medium, 50mm, Anh Tư stands on the citadel wall as torches are lit along the "
         "walkway; the squad leader walks past behind him and drops a travel bundle into his arms; Anh Tư looks at the "
         "bundle, then at the camera; then a slow crane up and backward, with the torch on the parapet as the foreground "
         "anchor, reveals the whole citadel, the roofs of Thăng Long and the glowing Red River, Anh Tư tiny on the wall; "
         "only Anh Tư speaks",
         "the whole capital at dusk with torches along the walls, Anh Tư tiny with his bundle", chuyen="fadeblack:0.5"),
   ], ["Tập chính 19h ngày 22/1, mở loạt. **Chuẩn hoành tráng:** clip 1 cẩu lên từ vó ngựa sứ qua cổng thành lộ cả kinh thành trong sương; clip 3 điện triều cân đối, tia nắng; clip 6 ⏱ time-lapse máy khóa cổng ngục; clip 7 bay cao trên trại Mông Cổ ở Vân Nam, tướng thành bóng đen; clip 8 cẩu lên lộ cả kinh thành lúc hoàng hôn.",
       "**Mạch:** sứ Mông Cổ phi ngựa đến đòi thần phục → Anh Tư gác cổng: \"mặt lạnh như tiền… em cũng lạnh\" → điện triều: sứ đọc thư, cả điện im → vua không nhận lời, giam sứ, cả nước sửa khí giới → cai đội giao Anh Tư canh ngục → ⏱ canh ngày canh đêm, \"không được về ăn cơm nhà\" → ở Vân Nam tướng Mông Cổ đợi mãi không thấy sứ về → kết: \"sứ không về thì giặc sẽ tự đến… mày canh ngục giỏi, mai ra biên giới canh tiếp\"."],
   ["**Sử chép (A):** năm 1257 Ngột Lương Hợp Thai sai sứ sang đòi thần phục; vua Trần Thái Tông sai giam sứ, xuống chiếu cho cả nước sửa sang khí giới (*Toàn thư*).",
    "**Không nói:** chuyện một sứ giả chết trong ngục (sử có chép), số quân.",
    "**Hư cấu:** Anh Tư canh ngục, lời cai đội."],
   dang("Sứ giả không về", "Năm 1257, sứ giả Mông Cổ phi ngựa đến Thăng Long đòi vua Trần thần phục 🐎 Vua Trần không nhận lời: giam sứ lại, cả nước sửa sang khí giới. Ở Vân Nam, tướng Mông Cổ đợi mãi không thấy sứ về… Còn Anh Tư: canh ngục giỏi quá, được thưởng ra biên giới canh tiếp.",
        "Nếu là vua Trần, bạn có giam sứ giả không?", "Tập 2: \"Sửa khí giới cả nước\" ⚔️",
        ["(Hỏi giam sứ) \"Toàn thư chép vua Trần Thái Tông sai giam sứ Mông Cổ năm 1257, rồi cho cả nước sửa sang khí giới.\"",
         "(Hỏi Ngột Lương Hợp Thai) \"Tướng Mông Cổ chỉ huy cuộc tiến quân từ Vân Nam năm 1257–1258.\""],
        "sứ giả mông cổ, trần thái tông, ngột lương hợp thai, 1257", icon="🐎", alt=["Sứ không về / thì giặc tự đến"]))
phe(EPS["c1"], {1: [(2.0, 5.6, "Sứ giả Mông Cổ", "tong")],
                3: [(0.6, 4.2, "Triều đình nhà Trần", "ly"), (4.6, 8.4, "Sứ giả Mông Cổ", "tong")],
                7: [(0.8, 4.6, "Quân Mông Cổ ở Vân Nam", "tong")],
                8: [(0.6, 4.0, "Kinh thành Thăng Long", "ly")]})

# ───────────── Bối cảnh ngày 23/1 ─────────────
SC["BG"] = S("Chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao",
             "SCENE BG (keep IDENTICAL in every clip of this scene): a Trần border watch post on a high ridge above the wide "
             "valley of the Thao river in late 1257, cold misty morning: a tall bamboo watchtower with a big war drum on its "
             "platform, a palisade of sharpened bamboo, a thatched hut, a narrow ridge trail; below, layers of mist in the "
             "valley and blue mountain ridges stretching north-west; a few Trần soldiers on guard; a local trader with a "
             f"laden pack horse walks the trail; {CAI}; Anh Tư walks along the ridge trail.",
             "Cinematic misty-morning shot of a border watch post on a high ridge above a wide river valley, a tall bamboo "
             "watchtower with a big war drum, a sharpened bamboo palisade, a thatched hut, layers of mist in the valley and "
             "blue mountain ridges, a few soldiers on guard, a trader with a laden pack horse on the trail, {FACE}, walking "
             "along the ridge trail",
             "wind on the ridge, a horse's bells, far birds, the bamboo creaking")
SC["LR"] = S("Lò rèn trong trại biên giới",
             "SCENE LR (keep IDENTICAL in every clip of this scene): a forge shed in the border camp in late 1257, night: "
             "an open thatched shed, a glowing charcoal forge, a big bamboo bellows, an anvil, spear heads cooling in a "
             "water trough, racks of new spears; a smith hammers red iron; Anh Tư works the bellows.",
             "Cinematic low-key firelight shot of an open thatched forge shed at night, a glowing charcoal forge, a big bamboo "
             "bellows, an anvil, spear heads cooling in a water trough, racks of new spears, a smith hammering red iron, "
             "{FACE}, working the bellows",
             "hammer on iron, the bellows breathing, hissing steam, crackling charcoal")
SC["DV"] = S("Đồng bằng sông Hồng từ trên cao, mùa thu 1257",
             "SCENE DV: the Red River delta seen from very high in golden autumn morning light: the wide brown river winding "
             "through green and yellow rice fields, villages in bamboo groves, and from many villages thin columns of forge "
             "smoke rising straight up into the still air; boats on the river.",
             "Epic very high aerial shot of a wide brown river winding through green and yellow rice fields and villages in "
             "bamboo groves, many thin columns of forge smoke rising from the villages, boats on the river, golden autumn morning",
             f"wind high up, far hammering from many villages, {EPIC} low")
SC["BV"] = S("Bãi sông luyện voi chiến",
             "SCENE BV: a wide sandy river flat at golden late afternoon in 1257: a line of Trần war elephants with mahouts "
             "on their necks wades through the shallow river in single file, Trần soldiers with spears and rattan shields "
             "drill in ranks on the sand beyond, stacks of crossbows and shields under thatched shelters.",
             "Epic golden late-afternoon shot of a line of war elephants with mahouts wading through a shallow river in "
             "single file, soldiers with spears and rattan shields drilling in ranks on a sandy flat beyond, stacks of "
             "crossbows and shields under thatched shelters",
             "elephants trumpeting, water splashing, a drill chant, drums")
SC["TS"] = S("Thượng nguồn sông Thao, tháng Chạp",
             "SCENE TS: the upper valley of the Thao river in the last lunar month of 1257, seen from very high at cold dawn: "
             "steep forested ridges, the river a silver thread, layers of mist in the valley; far up the valley a soft "
             "brown haze of dust rises where a long column of Mongol riders, only tiny dots, comes down the river road.",
             "Epic very high aerial shot at cold dawn of a deep mountain valley with steep forested ridges, a river like a "
             "silver thread, layers of mist, far up the valley a brown haze of dust over a long column of tiny riders",
             f"high wind, a far rumble of hooves, {EPIC} rising")

# ═════════════════ Tập nhỏ 2 · Kỵ binh trâu (23/1, 12h) ═════════════════
# 09/12: anh chê bản đầu không hài ("đi nói không thì phải nói hài") → viết lại hẳn: Anh Tư luyện "kỵ binh" bằng con
# trâu của đồn. Khung hài: gieo (giặc mấy ngựa, đồn mình một con trâu) → đẩy (cưỡi trâu luyện kỵ binh) → lật (trâu nằm
# xuống vũng bùn) → chốt (cai đội: kỵ binh trâu chưa đánh được giặc nhưng cày được ruộng).
SC["BGT"] = dict(SC["BG"], name="Chòi canh biên giới, con trâu của đồn",
                 lock=SC["BG"]["lock"].replace("SCENE BG", "SCENE BGT") + " A big sleepy grey water buffalo with a rope "
                 "through its nose is tied to a post beside a wide mud puddle near the hut.",
                 img=SC["BG"]["img"].replace(", {FACE}", ", a big sleepy grey water buffalo tied to a post beside a wide "
                                              "mud puddle, {FACE}"))
_W2 = ("walk-and-talk: " + NOI_CAM + "cold misty morning on the ridge; in the background soldiers sharpen bamboo stakes, "
       "one hangs washing on the palisade, mist rolls in the valley below; ")
ep("n2", "2", "ky-binh-trau", "Kỵ binh trâu", "late 1257, a Trần border watch post above the Thao river",
   "Giặc có ngựa… / đồn mình có một con trâu", "Tối nay 19h / Sửa khí giới cả nước →", [
       C("BGT", "tu", 0.4, "Nghe đồn lính Mông Cổ / mỗi người mấy con ngựa. / Đồn mình / cả chòi / có đúng… một con trâu.",
         "medium shot, 50mm; " + _W2 + "he counts several horses on his fingers with wide eyes, then stops beside the "
         "big sleepy buffalo tied at the post, which slowly turns its head and stares at him, chewing; he points at it "
         "with a flat face; only Anh Tư speaks",
         "Anh Tư pointing at the chewing buffalo, flat face", label="Biên giới · cuối năm 1257"),
       C("BGT", "tu", 0.4, "Em quyết / luyện thành kỵ binh. / Ngựa không có, / thì cưỡi trâu. / Trâu cũng bốn chân, / chỉ hơi… chậm.",
         "medium shot, 50mm, the camera keeps the same distance, one continuous shot: Anh Tư unties the rope, climbs "
         "onto the buffalo's broad back with great effort, sits up straight like a general, raises a bamboo stick like a "
         "sabre and speaks to the camera proudly during a slow push-in toward his proud face; the buffalo does not move at all; only Anh Tư speaks",
         "Anh Tư sitting proudly on the motionless buffalo, stick raised"),
       C("BGT", "tu", 0.4, "Hô một tiếng: xung phong! / Trâu nhìn em, / nhai cỏ, / rồi nằm xuống / giữa vũng bùn. / Cả đồn vỗ tay.",
         "medium-wide shot, 35mm, locked camera: Anh Tư kicks his heels and points the stick forward; the buffalo turns "
         "its head, looks back at him, keeps chewing, walks two slow steps into the mud puddle and lies down in it with a "
         "big splash, Anh Tư still on its back, sinking to the waist; behind him the soldiers stop working and clap; on the "
         "last words a comic snap zoom onto Anh Tư's mud-splattered face; only Anh Tư speaks",
         "Anh Tư in the mud on the lying buffalo, soldiers clapping"),
       C("BGT", "tu", 0.4, "Cai đội bảo: / kỵ binh trâu / chưa đánh được giặc… / nhưng cày được ruộng. / Từ mai / mày đi cày.",
         "one continuous shot: medium, 50mm, the squad leader walks into frame and drops a wooden plough yoke onto Anh "
         "Tư's muddy shoulder without a word; Anh Tư, covered in mud, looks at the yoke, then at the camera, deadpan; "
         "then a slow crane up and backward, the bamboo watchtower as the foreground anchor, reveals the whole ridge, Anh "
         "Tư and the buffalo tiny in the mud, and the vast Thao river valley in layers of mist; only Anh Tư speaks",
         "the vast misty valley, Anh Tư and the buffalo tiny in the mud", chuyen="fadeblack:0.4"),
   ], ["Tập nhỏ 12h ngày 23/1. Nối tập 1 (\"mai ra biên giới canh tiếp\"): Anh Tư đã ở chòi canh biên giới trên núi, nhìn xuống thung lũng sông Thao.",
       "**Làm lại 09/12 cho hài (anh dặn: đi nói thì phải nói hài).** Khung hài 4 nhịp, mỗi clip có một cái cười bằng hình:",
       "1. Gieo: lính Mông Cổ mỗi người mấy con ngựa, \"đồn mình cả chòi có đúng… một con trâu\" (trâu quay sang nhìn, nhai).",
       "2. Đẩy: \"em quyết luyện thành kỵ binh, ngựa không có thì cưỡi trâu… trâu cũng bốn chân, chỉ hơi chậm\" (ngồi oai như tướng, trâu không nhúc nhích).",
       "3. Lật: \"hô một tiếng xung phong! trâu nhìn em, nhai cỏ, rồi nằm xuống giữa vũng bùn, cả đồn vỗ tay\" (zoom giật vào mặt dính bùn).",
       "4. Chốt: \"cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng. Từ mai mày đi cày\" (cai đặt cái ách lên vai), cẩu lên lộ cả thung lũng."],
   ["**Sử và hiểu biết chung (B):** kỵ binh Mông Cổ thường mang nhiều ngựa dự bị mỗi người khi hành quân xa; quân Trần chủ yếu là bộ binh và thủy binh.",
    "**Hư cấu:** con trâu, toàn bộ lời Anh Tư."],
   dang("Kỵ binh trâu", "Nghe đồn lính Mông Cổ mỗi người mấy con ngựa, còn đồn của Anh Tư có đúng một con trâu 🐃 Anh Tư quyết luyện thành kỵ binh: hô xung phong, trâu nhìn, nhai cỏ, rồi nằm xuống giữa vũng bùn. Cai đội bảo: kỵ binh trâu chưa đánh được giặc… nhưng cày được ruộng.",
        "Bạn chọn cưỡi ngựa Mông Cổ hay trâu nhà mình?", "Tối nay 19h: tập 2 \"Sửa khí giới cả nước\" ⚒️",
        ["(Hỏi ngựa) \"Kỵ binh Mông Cổ hay mang nhiều ngựa dự bị khi đi xa; quân Trần mạnh về bộ binh và thủy binh.\""],
        "kỵ binh mông cổ, cưỡi trâu, lính nhà trần", icon="🐃", alt=["Kỵ binh trâu / chưa đánh được giặc"]),
   loai="tập nhỏ", gio="12h trưa", lien_tuc=True)
phe(EPS["n2"], {1: [(0.6, 4.0, "Đồn biên giới quân Trần", "ly")]})

# ═════════════════ Tập chính 2 · Sửa khí giới cả nước (23/1, 19h) ═════════════════
ep("c2", "2", "sua-khi-gioi-ca-nuoc", "Sửa khí giới cả nước", "autumn and winter 1257, Đại Việt prepares for the Mongol invasion",
   "Cả nước / mài giáo một lúc", "Follow để xem / Từ thượng nguồn →", [
       C("DV", "narr", 0.8, "Mùa thu năm 1257, / chiếu vua ban xuống: / cả nước / sửa sang khí giới, / chuẩn bị đánh giặc.",
         "Aerial, very high, slow and level, golden autumn morning: the delta reads like a map, the river a brown ribbon "
         "through green and yellow fields; from village after village thin columns of forge smoke rise straight up into "
         "the still air, dozens of them, like a forest of smoke; boats move on the river like specks; the camera drifts "
         "forward without ever descending",
         "a forest of thin forge smokes over the delta", label="Đại Việt · mùa thu năm 1257"),
       C("TLC", "narr", 0.8, "Lò rèn / đỏ lửa ngày đêm. / Dưới bến, / thuyền chiến / đóng xong chiếc này / hạ thủy chiếc khác.",
         "Time-lapse, LOCKED camera high above Thăng Long, the same view as the attached image, no zoom, no pan, no cut: "
         "days and nights flash by; along the riverside wharf new slim war boats appear one by one on the slipways and "
         "slide into the water, the line of finished boats growing along the whole wharf; at night the forges in the "
         "streets glow orange like embers; the walls, the river and the giant banyan tree never move",
         "the whole wharf lined with new war boats at dusk, forges glowing", label="Thăng Long"),
       C("LR", "tu", 0.4, "Em được giao / kéo bễ lò rèn. / Lửa lên thì / giáo thành giáo. / Lửa tắt thì… / cai đội nổi lửa.",
         "medium shot, 50mm, low-key firelight from the forge as the one warm pool of light, deep shadow around, embers "
         "drifting up, steam hissing from the water trough: Anh Tư pumps the big bamboo bellows with both arms, the coals "
         "flaring with each push; he slows down, the fire dims, and the squad leader's angry face appears in the glow "
         "behind him; Anh Tư pumps twice as fast and speaks to the camera; only Anh Tư speaks",
         "Anh Tư pumping the bellows fast, the squad leader glowering behind", label="Trại biên giới"),
       C("BV", "narr", 0.8, "Voi chiến / luyện ngoài bãi sông. / Nỏ, khiên, giáo / chất đầy kho. / Quân các lộ / kéo lên biên giới.",
         "One continuous slow crane up, about 6 seconds, golden late afternoon: it starts close behind a mahout on the "
         "neck of the first war elephant, his back and the elephant's huge ear as the foreground anchor, water dripping "
         "from its trunk; the camera rises over them and eases backward to reveal the whole line of elephants wading "
         "through the shining shallow river, the ranks of soldiers drilling on the sand beyond, the stacks of crossbows "
         "and shields, long shadows across the water",
         "the line of elephants in the shining river, the drilling ranks beyond"),
       C("BG", "cai", 0.4, "Thằng Tư! / Mày lên chòi canh / nhìn về phía Vân Nam. / Thấy bụi bốc lên / thì đánh trống ngay!",
         "over-the-shoulder, 50mm, cold misty morning: from behind Anh Tư's shoulder (soft in the foreground) onto the "
         "squad leader, sharp, who points hard up at the bamboo watchtower and then out at the mountains to the north-west; "
         "only the squad leader speaks",
         "the squad leader pointing at the watchtower", label="Biên giới · tháng Chạp"),
       C("BG", "tu", 0.4, "Em nhìn cả ngày. / Bụi thì không thấy… / chỉ thấy mây. / Mây trên núi / trông cứ như / quân giặc.",
         "medium shot, 50mm, on the watchtower platform beside the big drum: Anh Tư shades his eyes and stares at the "
         "valley, where cloud shadows race over the ridges and mist curls up like smoke; he lifts the drumstick, hesitates, "
         "lowers it, and speaks to the camera, unsure; only Anh Tư speaks",
         "Anh Tư with the drumstick half raised, mist curling in the valley"),
       C("TS", "narr", 0.8, "Rồi một sáng / tháng Chạp, / ở thượng nguồn sông Thao, / bụi bốc lên thật. / Không phải mây nữa.",
         "Aerial, very high, slow and level, cold dawn: the deep valley reads like a map, the river a silver thread between "
         "steep forested ridges, layers of mist; far up the valley a soft brown haze of dust rises and grows, and under it "
         "a long column of tiny riders comes down the river road, only dots; nothing sharp far away; the camera never "
         "descends",
         "the brown dust haze over the tiny column far up the valley", label="Thượng nguồn sông Thao"),
       C("BG", "tu", 0.4, "Em đánh trống / to nhất đời mình. / Cai đội bảo: / lần đầu tiên / mày nhìn đúng… / mà tao lại mong mày sai.",
         "one continuous shot, cold dawn: medium, 50mm, Anh Tư beats the big war drum on the watchtower with all his "
         "strength, then stops and speaks to the camera, serious for once; then a slow crane up and backward, the drum as "
         "the foreground anchor, reveals the whole ridge and the valley, and beyond it, ridge after ridge toward the "
         "delta, signal fires lighting one after another into the distance; Anh Tư tiny on the tower; only Anh Tư speaks",
         "signal fires lighting ridge after ridge, Anh Tư tiny on the tower", chuyen="fadeblack:0.5"),
   ], ["Tập chính 19h ngày 23/1. **Chuẩn hoành tráng:** clip 1 bay rất cao trên đồng bằng, khói lò rèn như rừng; clip 2 ⏱ time-lapse máy khóa bến Thăng Long (cùng góc máy video quảng bá): thuyền chiến hạ thủy kín bến; clip 4 cẩu lên sau lưng quản tượng lộ hàng voi lội sông; clip 7 bay cao trên thung lũng sông Thao, bụi giặc như sợi chỉ; clip 8 cẩu lên từ mặt trống lộ lửa hiệu cháy từ núi này sang núi khác.",
       "**Mạch:** chiếu vua: cả nước sửa khí giới → lò rèn đỏ lửa, thuyền hạ thủy (⏱) → Anh Tư kéo bễ: \"lửa tắt thì cai đội nổi lửa\" → luyện voi, kho đầy nỏ khiên giáo, quân các lộ lên biên giới → cai đội sai Anh Tư lên chòi: \"thấy bụi thì đánh trống\" → \"chỉ thấy mây… mây trên núi trông cứ như quân giặc\" (gài) → một sáng tháng Chạp, bụi bốc lên thật → trả: Anh Tư đánh trống to nhất đời, \"lần đầu tiên mày nhìn đúng… mà tao lại mong mày sai\"."],
   ["**Sử chép (A):** năm 1257 vua Trần Thái Tông xuống chiếu cho cả nước sửa sang khí giới, sai tướng đem quân lên giữ biên giới phía tây bắc (*Toàn thư*).",
    "**Sử chép (A):** tháng Chạp năm Đinh Tỵ (cuối 1257 – đầu 1258) quân Mông Cổ theo đường sông Thao tiến vào.",
    "**Dựng hình:** đóng thuyền ở bến Thăng Long, luyện voi, lửa hiệu trên núi (không thấy sử chép chi tiết, dựng cho rõ không khí chuẩn bị)."],
   dang("Sửa khí giới cả nước", "Mùa thu năm 1257, chiếu vua ban xuống: cả nước sửa sang khí giới ⚒️ Lò rèn đỏ lửa ngày đêm, thuyền chiến hạ thủy kín bến, voi chiến luyện ngoài bãi sông. Anh Tư lên chòi canh biên giới, nhìn mây cứ tưởng quân giặc… cho đến một sáng tháng Chạp, bụi bốc lên thật.",
        "Nếu ngồi trên chòi canh, bạn có dám đánh trống không?", "Tập 3: \"Từ thượng nguồn sông Thao\" 🐎",
        ["(Hỏi chiếu sửa khí giới) \"Toàn thư chép năm 1257 vua Trần xuống chiếu cho cả nước sửa sang khí giới.\"",
         "(Hỏi lửa hiệu) \"Lửa hiệu trên núi trong video là dựng lại cho rõ không khí, sử không chép chi tiết.\""],
        "sửa sang khí giới, nhà trần 1257, chuẩn bị chống mông cổ", icon="⚒️", alt=["Lần đầu mày nhìn đúng / mà tao mong mày sai"]))
phe(EPS["c2"], {4: [(2.0, 5.6, "Quân Trần luyện voi", "ly")],
                7: [(2.0, 5.6, "Quân Mông Cổ tiến vào", "tong")],
                8: [(0.6, 4.0, "Chòi canh quân Trần", "ly")]})

# ───────────── Ngày 24/1 ─────────────
E.WHO.update(mg="A YOUNG MONGOL SOLDIER (unnamed, fictional)")
E.NAME.update(mg="Lính Mông Cổ trẻ")
E.VOICE.update(mg=("a quiet, tired young male voice in his early 20s, speaking Vietnamese slowly with a slight foreign "
                   "accent, gentle and homesick, never comic"))
SC["DE"] = S("Đỉnh đèo biên giới, kỵ binh Mông Cổ",
             "SCENE DE: a high mountain pass on the border at golden dawn in the last lunar month of 1257: a bare rocky "
             "ridge line against a bright golden sky, a line of Mongol riders on small sturdy horses appears over the crest, "
             "seen from below; below them the deep valley of the Thao river full of mist.",
             "Epic low-angle golden dawn shot of a bare rocky ridge line against a bright golden sky, a line of riders in "
             "fur-trimmed robes on small sturdy horses appearing over the crest, a deep misty valley below",
             f"wind on the pass, hooves on rock, horses snorting, {EPIC} rising")
SC["MT"] = S("Trại đêm của quân Mông Cổ trong thung lũng ẩm",
             "SCENE MT (keep IDENTICAL in every clip of this scene): a Mongol night camp in a damp jungle valley by the Thao "
             "river, cold drizzle: small cooking fires under dripping trees, small horses with wet manes tethered in rows, "
             "round felt tents dark with rain; a YOUNG MONGOL SOLDIER, unnamed, in his early 20s, in a wet fur-trimmed deel "
             "robe, sits on a saddle by a small fire drying his bowstring.",
             "Cinematic night shot of a damp jungle valley camp in cold drizzle, small cooking fires under dripping trees, "
             "small horses with wet manes in rows, rain-dark round felt tents, a young soldier in a wet fur-trimmed robe "
             "sitting on a saddle by a small fire drying his bowstring",
             "drizzle on leaves, a small fire hissing, horses shifting, a far throat-song hum")
SC["LHI"] = S("Lửa hiệu trên các đỉnh núi, đêm",
              "SCENE LHI: the northern mountains of Đại Việt at blue hour, seen from very high: ridge after ridge fading "
              "toward the delta, and on the peaks one signal fire after another lighting up in a long chain toward the "
              "plains, each a warm point with a thin column of smoke against the deep cobalt sky.",
              "Epic very high aerial at blue hour of ridge after ridge of mountains fading toward a delta, a long chain "
              "of signal fires on the peaks with thin columns of smoke against a deep cobalt sky",
              f"high wind, far drums echoing, {EPIC} low")
SC["XQ"] = S("Đoàn quân vua rời Thăng Long rạng sáng",
             "SCENE XQ: the great gate of the Thăng Long citadel at misty dawn in 1257, seen from above and behind: a long "
             "column of Trần soldiers with spears and rattan shields and a line of war elephants march out of the gate and "
             "along the road north-west; in the middle of the column, far away and blurred, the king rides on a tall "
             "elephant under a plain parasol; townspeople line the road in silence.",
             "Epic misty-dawn shot from above and behind of a long column of soldiers with spears and rattan shields and a "
             "line of war elephants marching out of a great citadel gate along a road, far in the middle a blurred figure "
             "on a tall elephant under a plain parasol, townspeople lining the road",
             f"marching feet, elephants, a single deep drum, {EPIC}")
SC["DQ"] = S("Đường núi xuống Bình Lệ Nguyên lúc hoàng hôn",
             "SCENE DQ (keep IDENTICAL in every clip of this scene): a mountain trail descending toward a wide plain (Bình "
             "Lệ Nguyên) at golden dusk in 1257: a column of Trần soldiers from the border post walks down with spears and "
             f"bundles; at the end of the column Anh Tư leads the big grey water buffalo by its nose rope; {CAI}; far below "
             "on the plain the camp of the Trần army with war elephants and many campfires in the evening mist.",
             "Cinematic golden-dusk shot of a mountain trail descending toward a wide misty plain, a column of soldiers "
             "with spears and bundles walking down, at the end {FACE}, leading a big grey water buffalo by its nose rope, "
             "far below a vast army camp with war elephants and campfires",
             "footsteps on the trail, the buffalo's bell, evening insects, far drums")

# ═════════════════ Tập nhỏ 3 · Xa nhà ba tuần (24/1, 12h) ═════════════════
_W3 = ("walk-and-talk: " + NOI_CAM + "grey misty afternoon on the ridge; in the background the buffalo chews by its post, "
       "a soldier mends a sandal, another stirs a rice pot over a small fire; ")
ep("n3", "3", "xa-nha-ba-tuan", "Xa nhà ba tuần", "the last lunar month of 1257, a Trần border watch post above the Thao river",
   "Xa nhà ba tuần / em khóc hai lần", "Tối nay 19h / Từ thượng nguồn →", [
       C("BGT", "tu", 0.4, "Lên biên giới / được ba tuần, / em nhớ nhà / khóc hai lần. / Một lần nhớ mẹ, / một lần nhớ… nồi cơm.",
         "medium shot, 50mm; " + _W3 + "he holds up two fingers, then looks longingly at the rice pot bubbling on the "
         "fire as he passes and swallows; only Anh Tư speaks",
         "Anh Tư gazing longingly at the rice pot", label="Biên giới · tháng Chạp 1257"),
       C("BGT", "tu", 0.4, "Nghe người buôn kể: / lính Mông Cổ / đi từ thảo nguyên / đến đây / mất mấy năm trời.",
         _W3 + "he stops, turns to look north-west at the endless blue ridges, and counts on his fingers, then runs out "
         "of fingers and stares at his hands; only Anh Tư speaks",
         "Anh Tư staring at his hands, out of fingers"),
       C("BGT", "tu", 0.4, "Mấy năm… / em mới ba tuần / đã khóc hai lần. / Họ mà như em / thì thảo nguyên / ngập nước mắt rồi.",
         _W3 + "his lip trembles, he wipes his eyes dramatically with his sleeve; a soldier behind him silently hands him a "
         "rag, then takes it back to wipe the rice pot lid; only Anh Tư speaks",
         "Anh Tư wiping his eyes, a soldier taking the rag back"),
       C("BGT", "tu", 0.4, "Cai đội bảo: / nhớ nhà là tốt, / nhớ nhà thì / giữ nhà cho chặt. / Rồi giao em / gác thêm hai đêm.",
         "one continuous shot: medium, 50mm, the squad leader pats Anh Tư's shoulder kindly, then hands him the spear and "
         "points at the watchtower; Anh Tư's face falls and he looks at the camera; then a slow crane up and backward, "
         "the watchtower as the foreground anchor, reveals the whole ridge and the vast valley of the Thao river in grey "
         "mist, Anh Tư climbing the tower ladder, tiny; only Anh Tư speaks",
         "the vast misty valley, Anh Tư tiny climbing the watchtower", chuyen="fadeblack:0.4"),
   ], ["Tập nhỏ 12h ngày 24/1. Đi và nói, khung hài 4 nhịp:",
       "1. Gieo: lên biên giới ba tuần, khóc hai lần: \"một lần nhớ mẹ, một lần nhớ… nồi cơm\".",
       "2. Đẩy: lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời (Anh Tư đếm hết ngón tay).",
       "3. Lật: \"em mới ba tuần đã khóc hai lần, họ mà như em thì thảo nguyên ngập nước mắt rồi\" (lính đưa giẻ lau mắt rồi lấy lại lau vung nồi).",
       "4. Chốt: cai đội: \"nhớ nhà thì giữ nhà cho chặt\", rồi giao gác thêm hai đêm; cẩu lên lộ thung lũng.",
       "Lính Mông Cổ chỉ được nhắc tới, dựng thông cảm (người lính xa nhà); cái cười nhắm vào Anh Tư."],
   ["**Sử chép (A/B):** đạo quân Ngột Lương Hợp Thai đánh Đại Lý (Vân Nam) từ năm 1253 rồi mới xuống Đại Việt cuối năm 1257, nên lính đã xa thảo nguyên nhiều năm.",
    "**Hư cấu:** toàn bộ lời Anh Tư."],
   dang("Xa nhà ba tuần", "Lên biên giới ba tuần, Anh Tư nhớ nhà khóc hai lần: một lần nhớ mẹ, một lần nhớ… nồi cơm 🍚 Nghe kể lính Mông Cổ đi từ thảo nguyên đến đây mất mấy năm trời. Họ mà như Anh Tư thì thảo nguyên ngập nước mắt rồi. Cai đội bảo: nhớ nhà thì giữ nhà cho chặt… rồi giao gác thêm hai đêm.",
        "Bạn xa nhà lâu nhất bao lâu?", "Tối nay 19h: tập 3 \"Từ thượng nguồn sông Thao\" 🐎",
        ["(Hỏi mấy năm) \"Đạo quân này đánh Đại Lý từ năm 1253, cuối năm 1257 mới xuống Đại Việt.\""],
        "lính mông cổ, xa nhà, lính nhà trần", icon="🍚", alt=["Một lần nhớ mẹ / một lần nhớ nồi cơm"]),
   loai="tập nhỏ", gio="12h trưa", lien_tuc=True)

# ═════════════════ Tập chính 3 · Từ thượng nguồn sông Thao (24/1, 19h) ═════════════════
ep("c3", "3", "tu-thuong-nguon-song-thao", "Từ thượng nguồn sông Thao", "the last lunar month of 1257, the Mongol army comes down the Thao river",
   "Họ không đến từ phía bắc / mà từ thượng nguồn", "Follow để xem / Bình Lệ Nguyên →", [
       C("DE", "narr", 0.8, "Tháng Chạp năm 1257, / quân Mông Cổ / từ Vân Nam / theo sông Thao / tràn xuống Đại Việt.",
         "Low angle, 35mm, camera slightly below eye height, golden dawn: riders appear one after another over the bare "
         "crest as dark silhouettes against the bright golden sky, limbs and bows clearly separated, horses' breath "
         "misting in the cold air; a very slow push-in; the line of silhouettes stretches along the whole ridge; nobody's face is seen",
         "the line of rider silhouettes along the golden crest", label="Biên giới tây bắc · tháng Chạp 1257"),
       C("TS", "narr", 0.8, "Ngày đi, / đêm nghỉ, / đoàn ngựa / lần theo bờ sông / như một sợi chỉ / chạy dài qua núi.",
         "Time-lapse, LOCKED camera very high above the valley, no zoom, no pan, no cut: days and nights flash by, cloud "
         "shadows race over the ridges, mist fills and drains the valley; the thin dark column of tiny riders threads "
         "down along the river road from the top of the frame toward the bottom, the dust haze moving with it; at night "
         "small campfires appear along the river and vanish at dawn; the ridges and the river never move",
         "the thread of riders reaching the bottom of the valley at dusk"),
       C("MT", "mg", 0.4, "Ở nhà tôi, / cỏ mọc đến chân trời. / Ở đây / chỉ có núi, / rừng, / và mưa không dứt.",
         "Medium, 50mm, low-key firelight from the small fire as the one warm pool of light, deep shadow around, cold "
         "rain backlit into silver streaks, a thin vapour rising from his wet robe: the young Mongol soldier dries his "
         "bowstring over the fire and speaks quietly, looking into the dark trees, tired and human, with dignity, never "
         "mocked; a very slow push-in; only he speaks",
         "the young soldier looking into the dark rain, the small fire", label="Trại quân Mông Cổ · dựng lại"),
       C("LHI", "narr", 0.8, "Lửa hiệu / truyền từ núi này / sang núi khác. / Chỉ vài ngày, / tin giặc / đã về đến kinh thành.",
         "Aerial, very high, slow and level, blue hour: the mountains read like a map; on the nearest peak a signal fire "
         "flares, then the next ridge, then the next, a chain of warm points with thin smoke racing away toward the dim "
         "delta on the horizon; the camera drifts with the chain and never descends",
         "the chain of signal fires reaching the far delta"),
       C("XQ", "narr", 0.8, "Vua Trần Thái Tông / quyết định / thân chinh, / đem quân lên / chặn giặc / ở Bình Lệ Nguyên.",
         "One continuous slow crane up, about 6 seconds, misty dawn: it starts low behind the swaying grey back and ear of "
         "a war elephant as the foreground anchor; the camera rises over it and eases backward to reveal the long column "
         "of soldiers and elephants marching out of the citadel gate into the mist, the king far away on a tall elephant "
         "under a plain parasol, small and blurred, the silent townspeople lining the road",
         "the long column leaving the citadel into the mist, the king far and blurred", label="Thăng Long"),
       C("DQ", "tu", 0.4, "Đồn rút về / nhập đại quân. / Ai cũng mang / giáo với khiên, / riêng em / dắt theo… con trâu.",
         "follow shot then turn: the camera trails the column down the mountain trail at walking pace, golden dusk, then "
         "comes round to Anh Tư at the very end, pulling with both hands on the nose rope of the big grey buffalo, which "
         "plants its feet and refuses to move; he speaks to the camera, out of breath; only Anh Tư speaks",
         "Anh Tư pulling the stubborn buffalo on the trail", label="Đường về Bình Lệ Nguyên"),
       C("DQ", "cai", 0.4, "Thằng Tư! / Mày định / cưỡi trâu ra trận à? / Thả nó về làng, / nó còn phải cày!",
         "over-the-shoulder, 50mm, golden dusk: from behind Anh Tư's shoulder (soft in the foreground) onto the squad "
         "leader, sharp, who has walked back up the trail; he points at the buffalo, then back up the trail toward the "
         "villages; only the squad leader speaks",
         "the squad leader pointing back up the trail"),
       C("DQ", "tu", 0.4, "Em thả trâu về. / Nó đi một mạch, / không ngoái lại. / Hóa ra / nó mới là đứa / nhớ nhà nhất đồn.",
         "one continuous shot, golden dusk: medium, 50mm, Anh Tư unties the rope; the buffalo immediately turns and trots "
         "back up the trail without looking back; Anh Tư watches it go, then looks at the camera, betrayed; then a slow "
         "crane up and backward, the trail's pine tree as the foreground anchor, reveals the wide plain of Bình Lệ Nguyên "
         "below in the evening mist, the vast Trần camp with war elephants and campfires, and far to the north-west a "
         "brown dust haze rising; Anh Tư tiny on the trail; only Anh Tư speaks",
         "the vast camp on the misty plain, the dust haze far away, Anh Tư tiny on the trail", chuyen="fadeblack:0.5"),
   ], ["Tập chính 19h ngày 24/1. **Chuẩn hoành tráng:** clip 1 góc thấp, kỵ binh thành bóng đen trên đỉnh đèo vàng; clip 2 ⏱ time-lapse máy khóa: đoàn ngựa như sợi chỉ lần xuống thung lũng qua nhiều ngày; clip 4 bay cao, lửa hiệu nối nhau từ núi về đồng bằng lúc giờ xanh; clip 5 cẩu lên từ lưng voi lộ đoàn quân vua rời kinh trong sương; clip 8 cẩu lên lộ cả đồng Bình Lệ Nguyên, đại quân Trần và bụi giặc phía xa.",
       "**Mạch:** quân Mông Cổ theo sông Thao tràn xuống → ⏱ ngày đi đêm nghỉ, như sợi chỉ qua núi → lính Mông Cổ trẻ bên lửa trong mưa: \"ở nhà tôi cỏ mọc đến chân trời, ở đây chỉ có núi, rừng và mưa\" (dựng thông cảm) → lửa hiệu báo tin về kinh → vua Trần Thái Tông thân chinh lên Bình Lệ Nguyên → Anh Tư rút về nhập đại quân, \"ai cũng mang giáo với khiên, riêng em dắt theo con trâu\" (gọi lại tập nhỏ 2) → cai đội: \"thả nó về làng, nó còn phải cày\" → \"nó đi một mạch không ngoái lại, hóa ra nó mới là đứa nhớ nhà nhất đồn\" (gọi lại tập nhỏ 3)."],
   ["**Sử chép (A):** tháng Chạp năm Đinh Tỵ, quân Mông Cổ do Ngột Lương Hợp Thai từ Vân Nam theo sông Thao tiến xuống; vua Trần Thái Tông thân chinh, đóng quân chặn ở Bình Lệ Nguyên (*Toàn thư*).",
    "**Sử chép (A):** trước đó Trần Quốc Tuấn được giao đem quân giữ biên giới phía tây bắc (video không nêu tên, không đưa lên hình).",
    "**Dựng hình:** lửa hiệu trên núi, người lính Mông Cổ trẻ (hư cấu, không tên), con trâu."],
   dang("Từ thượng nguồn sông Thao", "Tháng Chạp năm 1257, quân Mông Cổ không đến từ phía bắc mà từ Vân Nam, theo sông Thao tràn xuống 🐎 Lửa hiệu truyền từ núi này sang núi khác, vua Trần Thái Tông thân chinh lên Bình Lệ Nguyên. Còn Anh Tư rút về nhập đại quân… dắt theo con trâu.",
        "Bạn có biết Bình Lệ Nguyên nay ở đâu không?", "Tập 4: \"Bình Lệ Nguyên\" ⚔️",
        ["(Hỏi đường tiến) \"Sử chép quân Mông Cổ từ Vân Nam theo sông Thao xuống; video không nêu số quân.\"",
         "(Hỏi Bình Lệ Nguyên) \"Các nhà nghiên cứu thường xác định ở vùng Vĩnh Phúc ngày nay, vẫn còn bàn.\""],
        "sông thao, ngột lương hợp thai, trần thái tông thân chinh, bình lệ nguyên", icon="🐎",
        alt=["Ai cũng mang giáo khiên / riêng em dắt con trâu"]))
phe(EPS["c3"], {1: [(2.0, 5.6, "Kỵ binh Mông Cổ", "tong")],
                3: [(0.6, 4.0, "Trại quân Mông Cổ", "tong")],
                4: [(2.0, 5.6, "Lửa hiệu quân Trần", "ly")],
                5: [(2.0, 5.6, "Vua Trần thân chinh", "ly")],
                8: [(2.6, 6.2, "Đại quân Trần", "ly"), (6.6, 9.4, "Bụi quân Mông Cổ", "tong")]})

# ───────────── Ngày 25/1 ─────────────
AN_TOAN = ("Battle-safe staging, strictly: ONE continuous camera move, no cuts; the fighting itself stays OFF-SCREEN and is "
           "only HEARD (drums, shouts, arrows whistling far away), never shown; at most 3 people clearly visible, all other "
           "people only far away, small, soft, in dust, mist or silhouette; the two sides never touch or clash; no arrow "
           "ever hits a person or an animal on screen; nobody falls; nothing morphs; slow, calm, heavy movement. ")
SC["TV"] = S("Trại voi chiến bên suối, gần Bình Lệ Nguyên",
             "SCENE TV (keep IDENTICAL in every clip of this scene): the war-elephant lines of the Trần army in a camp by a "
             "shallow stream near Bình Lệ Nguyên, cold misty morning in the last lunar month of 1257: four huge grey war "
             "elephants stand in a row in the shallow water, mahouts on their necks; a thatched feed shed piled with "
             "banana trunks and sugar cane on the bank; a small cooking fire with a big bronze rice pot; Trần soldiers "
             f"carry water; {CAI}; Anh Tư in the water with a big coconut-husk brush, scrubbing the nearest elephant's leg.",
             "Cinematic misty-morning shot of four huge grey war elephants standing in a row in a shallow stream with "
             "mahouts on their necks, a thatched feed shed piled with banana trunks and sugar cane on the bank, a small "
             "cooking fire with a big bronze rice pot, soldiers carrying water, {FACE}, standing knee-deep in the water "
             "scrubbing an elephant's huge leg with a coconut-husk brush",
             "water splashing, elephants rumbling and flapping their ears, a fire crackling, far drums")
SC["BLN"] = S("Cánh đồng Bình Lệ Nguyên buổi sáng ra trận",
              "SCENE BLN (keep IDENTICAL in every clip of this scene): the wide flat plain of Bình Lệ Nguyên on a golden "
              "winter morning in the last lunar month of 1257, dry harvested rice fields and low earthen dikes, golden dust "
              "hanging in the low sun: in the foreground the Trần battle line, a row of huge grey war elephants with "
              "mahouts and soldiers with spears and round rattan shields behind them; far across the plain, small and soft "
              "in the dust, the long line of Mongol riders on small horses; Anh Tư stands behind the elephants with a big "
              "bronze rice pot tied on his back.",
              "Epic golden-morning shot of a wide flat plain of dry rice fields and low dikes, golden dust in the low sun, "
              "in the foreground a row of huge grey war elephants with mahouts and soldiers with spears and round rattan "
              "shields behind them, far across the plain a long soft line of riders on small horses in the dust, {FACE}, "
              "standing behind the elephants with a big bronze rice pot tied on his back",
              f"wind, elephants rumbling, horses far away, war drums, {EPIC}")
SC["DN"] = S("Bình Lệ Nguyên đêm trước trận (một góc máy khóa)",
             "SCENE DN: the plain of Bình Lệ Nguyên seen from very high, camera locked, in the night before the battle: on "
             "the near side the Trần camp, on the far side the Mongol camp, the dark fields and dikes between them; low "
             "hills on the horizon.",
             "Epic very high locked view of a wide plain at dusk with two army camps facing each other across dark rice "
             "fields and low dikes, the first campfires appearing, low hills on the horizon, deep blue sky",
             f"night wind, far drums from both camps, crickets, {EPIC} very low")
SC["XA"] = S("Vua thân chinh giữa hàng quân",
             "SCENE XA: behind the Trần ranks on the plain of Bình Lệ Nguyên in the golden dust of the battle morning: rows "
             "of soldiers with spears and rattan shields seen from behind; in the middle of the ranks, far away, the king "
             "on a tall war elephant under a plain parasol, small and blurred, never facing the camera.",
             "Epic golden telephoto shot from behind rows of soldiers with spears and round rattan shields on a dusty "
             "plain, far in the middle of the ranks a small blurred figure on a tall war elephant under a plain parasol, "
             "seen from behind, golden dust and low sun",
             f"war drums, wind, far shouts, {EPIC}")
SC["CU"] = S("Cung thủ Mông Cổ trên gò thấp",
             "SCENE CU: a low grassy rise on the far side of the plain of Bình Lệ Nguyên, battle morning: a long line of "
             "Mongol horse archers in fur-trimmed robes on small horses stands along the crest, seen from behind and below "
             "as dark silhouettes against the bright golden dust; the Mongol commander far away at the end of the line, "
             "seen only from behind.",
             "Epic low-angle golden shot from behind and below of a long line of mounted archers in fur-trimmed robes on "
             "small horses along a grassy crest, dark silhouettes against bright golden dust, a commander far at the end "
             "of the line seen from behind",
             f"wind, horses snorting, bowstrings creaking, {EPIC}")
XUNG_AN_TOAN = ("Battle-safe staging, strictly: no cuts; the two armies never touch or clash, the enemy stays far away, "
                "small and soft in the dust; no arrow ever hits a person or an animal on screen; nobody falls; at most 3 "
                "people clearly visible, the rest far, soft, in dust; nothing morphs; no flags or banners. Style: "
                "photorealistic historical epic, warm golden dust light, real sweat and dirt on skin, motion blur on "
                "charging legs, no howdah, no armor on the elephants, no modern objects. ")
X0 = XUNG_AN_TOAN + "One continuous 10-second shot in three beats. "
SC["TRAI"] = S("Đại trại quân Trần ở Bình Lệ Nguyên",
               "SCENE TRAI (keep IDENTICAL in every clip of this scene): the great camp of the Trần army at the edge of the "
               "plain of Bình Lệ Nguyên in the last lunar month of 1257, golden dawn: a rough palisade of sharpened bamboo "
               "and wooden stakes around rows of thatched huts and long stilt sheds, tall bamboo watchtowers, cooking "
               "smoke rising, soldiers moving between the huts, war elephants in their lines, a big wooden gate facing the "
               "plain; outside, dry red-dirt rice fields, palm and bamboo clumps, and far across the plain a dark band of "
               "Mongol riders in the haze.",
               "Epic golden-dawn aerial view of a great army camp inside a rough palisade of sharpened bamboo and wooden "
               "stakes, rows of thatched huts and stilt sheds, tall bamboo watchtowers, cooking smoke rising, soldiers "
               "moving between huts, war elephants in lines, a big wooden gate facing a red-dirt plain with palm and bamboo "
               "clumps, a dark band of riders far away in the haze",
               f"camp noise, elephants rumbling, roosters, far drums, {EPIC}")
SC["TRT"] = S("Đại trại bỏ lại lúc hoàng hôn đỏ",
              "SCENE TRT: the same Trần camp at Bình Lệ Nguyên abandoned at a blood-red sunset: the rough palisade with "
              "broken and scorched stakes, collapsed thatched roofs, smouldering cooking fires, ash and embers drifting, "
              "thin smoke; in the foreground a broken round rattan shield and a single spear planted upright in the ash; "
              "no people inside; beyond the palisade a long earthen dike where the Trần column with war elephants "
              "withdraws as silhouettes against the huge red sun.",
              "Epic blood-red sunset shot of an abandoned army camp, a rough palisade with broken scorched stakes, "
              "collapsed thatched roofs, smouldering fires, ash and embers drifting, thin smoke, a broken round rattan "
              "shield and a single spear planted upright in the ash in the foreground, beyond it a column with war "
              "elephants in silhouette on a dike against a huge red sun",
              f"wind, crackling embers, a far elephant, a low lonely flute, {EPIC} low")
SC["TR"] = S("Trống trận rạng sáng trên đê Bình Lệ Nguyên",
             "SCENE TR: a low earthen dike at the edge of the plain of Bình Lệ Nguyên at golden dawn in the last lunar "
             "month of 1257: a row of huge war drums on wooden stands, shirtless Trần drummers with heavy sticks, sweat "
             "on their backs; behind them the line of huge grey war elephants with long white tusks and shirtless mahouts "
             "marching past through red dust toward the front; ranks of infantry with spears and round rattan shields "
             "beyond, golden dawn haze.",
             "Epic golden-dawn shot of a row of huge war drums on wooden stands on a low earthen dike, shirtless drummers "
             "with heavy sticks, a line of huge grey war elephants with long white tusks and shirtless mahouts marching "
             "past through red dust behind them, ranks of soldiers with spears and round rattan shields beyond",
             f"thundering war drums, elephants' feet, trumpeting, {EPIC}")
SC["XV"] = S("Voi chiến xung trận trên đồng bụi đỏ",
             "SCENE XV: the plain of Bình Lệ Nguyên in the battle morning, a dusty red-dirt field of harvested rice and "
             "low dikes, golden hazy sunlight, dust clouds everywhere: a line of huge grey Trần war elephants with long "
             "white tusks, each with two shirtless mahouts bareback on its neck and back, no howdah; Trần infantry with "
             "spears and round rattan shields behind them; the Mongol line only a soft dark band far away in the haze.",
             "Epic golden side view of a huge grey war elephant with long white tusks charging across a dusty red-dirt "
             "field, two shirtless mahouts bareback on its neck and back gripping ropes, no howdah, more elephants and "
             "soldiers with spears and round rattan shields behind in thick golden dust, a soft dark band of riders far "
             "away in the haze",
             f"elephants trumpeting, thundering feet, war drums, a far hiss of arrows, {EPIC}")
SC["VO"] = S("Hàng voi quay đầu, nhìn thẳng từ trên cao",
             "SCENE VO: the plain of Bình Lệ Nguyên seen straight down from very high in thick golden dust: a row of huge "
             "grey war elephants in the middle of the frame, ranks of Trần soldiers behind them as small dark dots with "
             "round shields; no arrows visible.",
             "Epic top-down view from very high of a row of huge grey war elephants on a dusty plain, ranks of tiny "
             "soldiers with round shields behind them, thick golden dust drifting",
             f"elephants trumpeting, a roar of wind and dust, drums, {EPIC}")
SC["RUT"] = S("Quân Trần lui khỏi Bình Lệ Nguyên lúc hoàng hôn",
              "SCENE RUT (keep IDENTICAL in every clip of this scene): the edge of the plain of Bình Lệ Nguyên at golden "
              "dusk in the last lunar month of 1257: a long earthen dike with one big old tamarind tree; the Trần army "
              "withdraws in a long orderly column along the dike toward a river, war elephants walking slowly among them; "
              f"far behind, a brown dust haze over the plain; {CAI}; Anh Tư walks at the end with the bronze rice pot in "
              "his arms.",
              "Cinematic golden-dusk shot of a long earthen dike with one big old tamarind tree, a long orderly column of "
              "soldiers with spears and rattan shields and slow war elephants withdrawing along it toward a river, a brown "
              "dust haze far behind over the plain, {FACE}, walking at the end of the column hugging a big bronze rice pot",
              "tired footsteps, elephants rumbling, wind, a far drum, a low flute")

# ═════════════════ Tập nhỏ 4 · Voi chiến nhà Trần (25/1, 12h) ═════════════════
_W4 = ("walk-and-talk: " + NOI_CAM + "cold misty morning by the stream; in the background mahouts wash the elephants, "
       "one elephant sprays water over its own back, a soldier stacks banana trunks; ")
ep("n4", "4", "voi-chien-nha-tran", "Voi chiến nhà Trần", "the last lunar month of 1257, the war-elephant camp of the Trần army near Bình Lệ Nguyên",
   "Voi to hơn ngựa giặc / chỉ sợ… voi sợ", "Tối nay 19h / Bình Lệ Nguyên →", [
       C("TV", "tu", 0.4, "Về đại quân, / em được giao / tắm cho voi chiến. / Voi to bằng / cái chòi canh, / em to bằng… cái chân voi.",
         "medium shot, 50mm; " + _W4 + "he scrubs the huge grey leg, then stands beside it and measures himself against "
         "it with his hand: he only reaches its knee; the elephant lifts its trunk and drips water on his head; only Anh "
         "Tư speaks",
         "Anh Tư measuring himself against the elephant's leg, water dripping on him", label="Bình Lệ Nguyên · tháng Chạp 1257"),
       C("TV", "tu", 0.4, "Ngựa giặc / thấp, bờm dày. / Đứng cạnh voi / chỉ cao bằng / cái bụng voi. / Em thấy mình thắng chắc.",
         _W4 + "he wades out, holds his hand flat at the height of a small horse, then raises it to the elephant's belly "
         "and grins proudly, puffing out his chest; only Anh Tư speaks",
         "Anh Tư grinning proudly, chest puffed out"),
       C("TV", "tu", 0.4, "Rồi em đánh rơi / cái nồi đồng. / Choang một tiếng, / voi rống lên, / lùi ba bước, / ngồi đè lên chòi.",
         _W4 + "he picks up the big bronze rice pot by the fire and it slips from his hands onto a stone with a loud "
         "clang; the nearest elephant trumpets, takes three heavy steps back and sits down slowly on the empty thatched "
         "feed shed, which sags flat under it like a cushion; nobody is near the shed, nobody is hurt; Anh Tư freezes, "
         "holding the pot lid; only Anh Tư speaks",
         "the elephant sitting on the flattened empty shed, Anh Tư frozen with the pot lid"),
       C("TV", "tu", 0.4, "Cai đội bảo: / voi to hơn ngựa giặc, / chẳng sợ gì… / chỉ sợ voi sợ. / Từ mai / mày cấm cầm nồi.",
         "one continuous shot: medium, 50mm, the squad leader takes the pot from Anh Tư's hands without a word and "
         "walks away with it; Anh Tư looks at his empty hands, then at the camera; then a slow crane up and backward, "
         "the elephant's huge ear as the foreground anchor, reveals the whole camp by the stream and, beyond the trees, "
         "the wide plain of Bình Lệ Nguyên in the morning mist with the far dust of the enemy; Anh Tư tiny by the "
         "elephants; only Anh Tư speaks",
         "the camp and the wide misty plain, Anh Tư tiny by the elephants", chuyen="fadeblack:0.4"),
   ], ["Tập nhỏ 12h ngày 25/1. Đi và nói, khung hài 4 nhịp:",
       "1. Gieo: được giao tắm cho voi chiến: \"voi to bằng cái chòi canh, em to bằng… cái chân voi\".",
       "2. Đẩy: ngựa giặc thấp, đứng cạnh voi chỉ cao bằng bụng voi, \"em thấy mình thắng chắc\".",
       "3. Lật: Anh Tư đánh rơi nồi đồng, \"choang\" một tiếng, voi rống, lùi ba bước, ngồi đè lên chòi trống (không ai ở gần).",
       "4. Chốt: cai đội: \"voi to hơn ngựa giặc, chẳng sợ gì… chỉ sợ voi sợ. Từ mai mày cấm cầm nồi\"; cẩu lên lộ đồng Bình Lệ Nguyên.",
       "**Gài cho tập chính 4:** voi giật mình vì tiếng động lớn, tối nay voi quay đầu giữa trận."],
   ["**Sử chép (A):** quân Trần có voi chiến; ở Bình Lệ Nguyên vua Trần Thái Tông dàn quân có voi.",
    "**Hư cấu:** toàn bộ lời Anh Tư, chuyện cái nồi."],
   dang("Voi chiến nhà Trần", "Anh Tư được giao tắm cho voi chiến: voi to bằng cái chòi canh, Anh Tư to bằng cái chân voi 🐘 Ngựa giặc đứng cạnh chỉ cao bằng bụng voi, thắng chắc rồi… cho đến khi Anh Tư đánh rơi cái nồi đồng. Cai đội bảo: voi chẳng sợ gì, chỉ sợ voi sợ.",
        "Voi chiến hay kỵ binh, bạn chọn bên nào?", "Tối nay 19h: tập 4 \"Bình Lệ Nguyên\" ⚔️",
        ["(Hỏi voi sợ tiếng động) \"Voi chiến được luyện nhiều năm, nhưng tiếng động lạ và tên bắn vẫn làm voi hoảng; tối nay xem chuyện ở Bình Lệ Nguyên.\""],
        "voi chiến, nhà trần, bình lệ nguyên", icon="🐘", alt=["Voi chẳng sợ gì / chỉ sợ voi sợ"]),
   loai="tập nhỏ", gio="12h trưa", lien_tuc=True, viet_tay=True)

# ═════════════════ Tập chính 4 · Bình Lệ Nguyên (25/1, 19h) ═════════════════
ep("c4", "4", "binh-le-nguyen", "Bình Lệ Nguyên", "the last lunar month of 1257, the battle of Bình Lệ Nguyên",
   "Vua đích thân ra trận / và… voi quay đầu", "Follow để xem / Lê Phụ Trần cứu vua →", [
       C("TRAI", "narr", 0.8, "Tháng Chạp năm 1257, / hai đạo quân / dàn trận đối mặt / trên cánh đồng rộng / Bình Lệ Nguyên.",
         X0 + "0-3s: aerial establishing shot high above the great Trần camp at golden dawn: the rough palisade, rows of "
         "thatched huts and stilt sheds, bamboo watchtowers, cooking smoke rising straight up, soldiers moving between "
         "the huts, red-dirt fields and palm clumps outside. 3-7s: the camera descends slowly over the watchtowers and "
         "the elephant lines toward the big gate facing the plain. 7-10s: still descending and gliding forward over the "
         "gate: the vast red-dust plain opens out, and far across it the long dark line of Mongol cavalry waits in the "
         "golden haze; the two armies never move toward each other, epic scale",
         "the camp gate and the vast plain with the far line of riders in the golden haze", label="Bình Lệ Nguyên · tháng Chạp 1257"),
       C("TRAI", "narr", 0.8, "Rạng sáng, / cổng trại mở toang, / trống trận dội khắp đồng. / Voi chiến nhà Trần / xông lên / hàng đầu.",
         X0 + "0-3s: low and close behind the big wooden gate of the camp: shirtless drummers pound huge war drums beside "
         "it, red dust jumping off the drum skins, sweat flying. 3-7s: the gate bursts open and the war elephants with "
         "long white tusks surge out shouldering past the camera, shirtless mahouts shouting on their necks, Trần "
         "infantry with spears and round rattan shields running out beside them, dust rising from hundreds of bare "
         "feet, motion blur on the legs. 7-10s: the camera rises over the gate and pulls back: the whole army pours out "
         "of the camp onto the golden red-dust plain, the elephant line taking the front; the enemy far away in the haze",
         "the army pouring out of the gate onto the plain, elephants in front"),
       C("BLN", "tu", 0.4, "Hàng voi / như núi di động. / Em đứng sau voi, / nồi cơm / buộc chặt sau lưng. / Cấm có tiếng choang nào.",
         X0 + "0-3s: low angle, close: Anh Tư behind the huge grey legs of the elephants tugs the rope of the bronze pot "
         "on his back twice and presses the lid down, whispering to the camera. 3-7s: the elephants start forward, huge "
         "legs and swinging tails passing right past him in slow motion, red dust rolling over his bare feet; he holds "
         "the lid tight. 7-10s: the camera rises behind him and reveals the whole line of elephants moving off into the "
         "golden dust ahead of thousands of soldiers, Anh Tư small at the bottom of the frame; only Anh Tư speaks",
         "Anh Tư small below the elephant line moving off into the golden dust"),
       C("XA", "narr", 0.8, "Vua Trần Thái Tông / đích thân ra trận, / đứng giữa hàng quân / đốc chiến, / tên bay sát người / vẫn không lùi.",
         X0 + "0-3s: telephoto, 135mm, through a forest of spear shafts in soft focus, golden backlight in the dust. "
         "3-7s: a slow push-in and rack focus finds, far in the middle of the ranks, the king on a tall elephant under a "
         "plain parasol, small and blurred, seen from behind; high above, thin dark streaks of arrows arc far overhead "
         "and vanish; nobody is hit. 7-10s: the camera pulls back and rises to reveal the king's elephant at the heart "
         "of the vast army, the battle dust rolling across the whole plain beyond",
         "the far small parasol at the heart of the vast army in golden dust", label="Vua Trần thân chinh"),
       C("CU", "narr", 0.8, "Tướng Mông Cổ / ra lệnh cho cung thủ: / dồn hết tên / vào chân / những con voi đi đầu.",
         X0 + "0-3s: side tracking shot at full gallop alongside a line of Mongol horse archers, fur-trimmed robes "
         "flapping, small horses with thick manes, motion blur on the galloping legs, dust everywhere. 3-7s: they rise in "
         "their stirrups and draw their bows all together, dark silhouettes against the low golden sun; the commander "
         "far behind, seen only from behind, lifts one arm. 7-10s: the camera rises and pulls back: hundreds of riders "
         "sweep across the plain in a great arc, and a cloud of arrows rises into the golden sky with one long hiss, "
         "never seen landing",
         "the great arc of riders and the cloud of arrows rising into the golden sky", label="Theo Nguyên sử"),
       C("XV", "narr", 0.8, "Voi trúng tên / hoảng loạn quay đầu, / lao ngược vào / hàng quân phía sau. / Trận tuyến / vỡ ra từng mảng.",
         X0 + "0-3s: side tracking shot at the elephant's pace, "
         "low and close: a huge grey war elephant with long white tusks charges across the dusty red-dirt field, two "
         "shirtless mahouts bareback on its neck and back gripping ropes, one raising a hooked goad overhead; more "
         "elephants charge in a line behind it, and behind them Trần infantry with spears and round rattan shields run "
         "through the dust, motion blur on the charging legs. 3-7s: far ahead, soft in the haze, thin dark streaks arc "
         "up from the distant Mongol line and fall short into the dust; the lead elephant brakes hard, throws up its "
         "head and trunk, trumpets and swings round, red dust exploding around its feet; the riders lean forward and "
         "cling to the ropes, shouting; nothing is seen hitting any animal or person. 7-10s: the camera pulls back and "
         "rises: the whole line of elephants turns back toward its own ranks, the infantry part to both sides like "
         "water around rocks, open lanes in the dust, nobody falls, round shields and spear tips filling the background, "
         "epic scale; the Mongol line stays far away and never comes close",
         "the turned elephants and the parted ranks in rising red-gold dust, seen from above"),
       C("BLN", "tu", 0.4, "Voi quay đầu, / cả hàng dạt ra. / Em ôm nồi chạy, / nhanh nhất đời em. / Hóa ra / không phải tại cái nồi.",
         X0 + "0-3s: chaotic handheld energy, low and close, tracking backward in front of Anh Tư as he sprints through "
         "mud and drifting smoke hugging the bronze pot, the rope trailing, dirt and sweat on his face, mud splashing "
         "from his bare feet. 3-7s: behind him, far and huge in the smoke and dust, the turned elephants thunder past and "
         "the ranks part around them like water around rocks; no one is near him, nobody falls, no fighting is shown. "
         "7-10s: he slows, glances back, then at the pot, and speaks to the camera out of breath, as the camera rises "
         "over him to reveal the whole plain churning with dust and smoke, elephants and soldiers scattering far away; "
         "only Anh Tư speaks",
         "Anh Tư small in the foreground, the whole smoky plain churning far behind him"),
       C("TRT", "tu", 0.4, "Chiều ấy, / cả đạo quân lui về. / Cai đội bảo: / thua một trận / chưa phải thua cả nước. / Em vẫn còn nồi.",
         X0 + "Somber and epic, golden light turned to a blood-red sunset. 0-3s: a slow low push-in over the ash of the "
         "abandoned camp toward the broken rattan shield and the single spear planted upright in the foreground, embers "
         "drifting, thin smoke, collapsed thatched roofs; no people. 3-7s: the camera rises slowly past the spear and "
         "over the scorched palisade stakes. 7-10s: still rising, it reveals beyond the palisade the long Trần column "
         "and the war elephants withdrawing along the dike as dark silhouettes against the huge blood-red sun, and at "
         "the very end of the column one small figure hugging a pot: Anh Tư, tiny. Anh Tư's voice is heard as an "
         "off-screen voice-over, tired but brave; only Anh Tư speaks",
         "the column and elephants in silhouette against the blood-red sun beyond the ruined camp, Anh Tư tiny at the end",
         chuyen="fadeblack:0.5", label="Quân Trần lui"),
   ], ["Tập chính 19h ngày 25/1. **Chuẩn hoành tráng:** **làm lại 09/12 (lần 2), ghép 2 khuôn prompt anh gửi (voi xung trận + trại Bang Rachan):** cả 8 clip đều là cảnh lớn, mỗi clip 3 nhịp (0–3s / 3–7s / 7–10s), đồng bụi đỏ, nắng vàng mờ bụi, mồ hôi bụi đất trên da, chân chạy nhòe chuyển động. **Tập này anh dặn bỏ time-lapse.** Clip 1 bay cao trên đại trại quân Trần (rào tre, nhà sàn, chòi canh, khói bếp) rồi hạ dần qua cổng lộ cả cánh đồng và quân Mông Cổ phía xa; clip 2 trống trận bên cổng → cổng mở toang, voi và quân xông ra, bụi từ hàng trăm bàn chân trần → bay lên lộ đại quân tràn ra đồng; clip 3 chân voi lướt qua Anh Tư → bay lên; clip 4 ống dài qua rừng giáo → tìm thấy vua xa mờ → bay lên; clip 5 máy chạy ngang theo kỵ cung Mông Cổ → giương cung → mây tên bay lên trời; clip 6 voi ngà trắng xông qua đồng bụi đỏ → tên rơi xa, voi phanh gấp quay đầu → kéo lùi bay lên; clip 7 máy cầm tay dồn dập, Anh Tư chạy trong bùn và khói → bay lên lộ cả cánh đồng; clip 8 ánh vàng chuyển đỏ như máu: đẩy máy chậm trên tro trại bỏ lại, khiên vỡ và ngọn giáo cắm trên tro, không người → bay lên qua rào → đạo quân và voi lui dọc đê thành bóng đen trên mặt trời đỏ, Anh Tư tí hon cuối hàng.",
       "**Luật cảnh trận an toàn** (mọi clip): hai bên không giáp nhau, quân Mông Cổ luôn ở xa; không tên nào trúng người hay voi trên hình, không ai ngã; không cờ.",
       "**Mạch:** hai đạo quân dàn trận → rạng sáng cổng trại mở toang, voi xông lên hàng đầu → Anh Tư buộc chặt nồi sau lưng \"cấm có tiếng choang nào\" (gọi lại tập nhỏ 4) → vua Trần Thái Tông đích thân ra trận, tên bay sát người vẫn không lùi → tướng Mông Cổ lệnh dồn tên vào chân voi → voi quay đầu, trận tuyến vỡ → Anh Tư ôm nồi chạy \"hóa ra không phải tại cái nồi\" → chiều lui quân, cai đội \"thua một trận chưa phải thua cả nước\", \"em vẫn còn nồi\"."],
   ["**Sử chép (A):** ngày 12 tháng Chạp năm Đinh Tỵ (1257), vua Trần Thái Tông thân chinh đốc chiến ở Bình Lệ Nguyên, xông pha tên đạn; quân Trần lui (*Toàn thư*).",
    "**Sử chép (B):** chuyện quân Mông Cổ bắn voi, voi quay đầu giẫm vào hàng quân Trần là theo *Nguyên sử* (sử phía Mông Nguyên chép); video gắn nhãn \"Theo Nguyên sử\".",
    "**Không nêu:** số quân, thương vong. Vị trí Bình Lệ Nguyên còn bàn (thường xác định ở vùng Vĩnh Phúc).",
    "**Dựng hình:** đại trại quân Trần và cảnh trại bỏ lại lúc hoàng hôn (không có ghi chép cụ thể), Anh Tư và cái nồi."],
   dang("Bình Lệ Nguyên", "Tháng Chạp năm 1257, vua Trần Thái Tông đích thân ra trận ở Bình Lệ Nguyên, tên bay sát người vẫn không lùi ⚔️ Sử Mông Nguyên chép: tướng Mông Cổ lệnh dồn tên vào hàng voi đi đầu, voi hoảng loạn quay đầu, trận tuyến vỡ. Chiều ấy quân Trần lui… nhưng thua một trận chưa phải thua cả nước.",
        "Nếu là bạn, bạn sẽ đặt voi ở hàng đầu hay hàng sau?", "Tập 5: \"Lê Phụ Trần cứu vua\" 🛡️",
        ["(Hỏi voi quay đầu) \"Chi tiết này theo Nguyên sử (sử phía Mông Nguyên); Toàn thư chép vua thân đốc chiến rồi lui quân.\"",
         "(Hỏi Bình Lệ Nguyên ở đâu) \"Thường xác định ở vùng Vĩnh Phúc ngày nay, vị trí cụ thể còn bàn.\""],
        "bình lệ nguyên, trần thái tông thân chinh, voi chiến, ngột lương hợp thai", icon="⚔️",
        alt=["Thua một trận / chưa phải thua cả nước"]), viet_tay=True)
phe(EPS["c4"], {1: [(2.0, 5.6, "Quân Trần", "ly"), (6.0, 9.4, "Quân Mông Cổ", "tong")],
                2: [(4.0, 7.6, "Voi chiến quân Trần", "ly")],
                4: [(2.0, 5.6, "Vua Trần thân chinh", "ly")],
                5: [(2.0, 5.6, "Cung thủ Mông Cổ", "tong")],
                6: [(2.0, 5.6, "Voi chiến quân Trần", "ly")],
                8: [(2.6, 6.2, "Quân Trần lui về sông", "ly")]})

# ───────────── Ngày 26/1 ─────────────
SC["PL"] = S("Cầu gỗ Phù Lỗ trong đêm mưa",
             "SCENE PL (keep IDENTICAL in every clip of this scene): a long wooden plank bridge on bamboo piles over a dark "
             "river at Phù Lỗ, night, steady cold rain in the last lunar month of 1257: the Trần army crosses in a long "
             "silent orderly column, soldiers holding round rattan shields over their heads against the rain, a few "
             "sheltered torches on the bridge posts hissing in the rain; a war elephant wades the shallows beside the "
             f"bridge; {CAI}; Anh Tư in the column.",
             "Cinematic night shot in steady rain of a long wooden plank bridge on bamboo piles over a dark river, a "
             "long silent column of soldiers crossing with round rattan shields held over their heads, a few sheltered "
             "torches hissing on the bridge posts, a war elephant wading the shallows beside it, {FACE}, walking in the "
             "column",
             "steady rain, footsteps on wet planks, torches hissing, the river rushing below")
SC["LT"] = S("Cánh đồng Bình Lệ Nguyên chiều tàn trận, nhìn từ trên cao",
             "SCENE LT: the plain of Bình Lệ Nguyên seen from high above in the late afternoon of the battle, thick golden "
             "dust in the low sun: the broken Trần lines and slow elephants far apart in the haze, the dust wall of the "
             "Mongol riders far away; one lone rider on a dark horse gallops along between them, small, seen from above "
             "and behind.",
             "Epic high aerial late-afternoon shot of a wide dusty plain in thick golden haze, broken lines of soldiers "
             "and slow war elephants far apart, a far wall of dust, one lone rider on a dark horse galloping between them "
             "seen from above and behind",
             f"wind, far drums, hooves, {EPIC}")
SC["LV"] = S("Lê Phụ Trần phi ngựa đến bên voi vua",
             "SCENE LV: behind the Trần ranks on the plain in golden dust, late afternoon: the king far away on a tall "
             "war elephant under a plain parasol, small and blurred, seen from behind; a general in a dark leather "
             "lamellar vest on a dark horse, seen ONLY from behind, rides up beside the elephant and raises one arm toward "
             "the river in the distance.",
             "Epic golden telephoto shot from behind of a general in a dark leather lamellar vest on a dark horse riding "
             "up beside a tall war elephant carrying a small blurred figure under a plain parasol, golden dust, rows of "
             "spears soft in the foreground, a shining river far away",
             f"war drums, hooves, wind, {EPIC}")
SC["BS"] = S("Bến sông nơi thuyền vua đậu",
             "SCENE BS (keep IDENTICAL in every clip of this scene): a muddy river landing at the edge of the plain at "
             "dusk, golden light through dust: slim Trần war boats tied to wooden mooring posts, one larger boat with a "
             "plain cloth canopy (the king's boat) at the end of the landing; Trần soldiers in a line along the bank "
             "holding round rattan shields; far across the fields a brown dust haze coming closer; Anh Tư in the shield "
             "line with the bronze rice pot tied on his back.",
             "Cinematic golden-dusk shot of a muddy river landing with slim wooden war boats tied to mooring posts, one "
             "larger boat with a plain cloth canopy at the end, soldiers in a line along the bank holding round rattan "
             "shields, a brown dust haze coming across the fields, {FACE}, in the shield line with a bronze rice pot tied "
             "on his back",
             "river water, oars knocking, wind, far drums and hooves coming closer")
SC["BSD"] = S("Thuyền vua rời bến, nhìn thẳng từ trên cao",
              "SCENE BSD: the river seen straight down from very high at golden dusk: the king's boat with a plain cloth "
              "canopy pulls away from the muddy landing into the brown current, rowers in two rows, a man standing in the "
              "boat holding a wide wooden plank up like a roof over a seated figure; other boats follow.",
              "Epic top-down view from very high of a wooden boat with a plain cloth canopy pulling away from a muddy "
              "landing into a brown river, two rows of rowers, a standing man holding a wide wooden plank like a roof "
              "over a seated figure, other boats following, golden dusk light on the water",
              f"oars, rushing water, a far hiss of arrows, {EPIC}")
SC["BSL"] = S("Bến sông (một góc máy khóa)",
              "SCENE BSL: the same muddy river landing seen from high above on the far bank, camera locked, from late "
              "afternoon into night: the landing with its mooring posts, the wide brown river, the fields beyond.",
              "Epic high locked view across a wide brown river onto a muddy landing with wooden mooring posts and boats, "
              "fields and a dust haze beyond, golden late afternoon",
              f"river, wind, far hooves, {EPIC} low")
SC["SD"] = S("Thuyền nhỏ trên sông đêm mưa",
             "SCENE SD (keep IDENTICAL in every clip of this scene): a wide dark river at night in cold rain easing into "
             "blue hour: a line of small Trần boats rows downstream without torches, rain dimpling the black water; in "
             f"the last small boat Anh Tư rows with {CAI} at the stern; the king's boat with a plain cloth canopy far ahead.",
             "Cinematic night shot of a wide dark river in cold rain, a line of small wooden boats rowing downstream "
             "without torches, rain dimpling the black water, in the last boat {FACE}, rowing, a gruff squad leader at the "
             "stern, a boat with a plain cloth canopy far ahead, deep blue light",
             "rain on water, oars, a low flute, far thunder")

# ═════════════════ Tập nhỏ 5 · Lui về Phù Lỗ (26/1, 12h) ═════════════════
_W5 = ("walk-and-talk: " + NOI_CAM + "night, steady rain on the bridge; in the background soldiers walk in silence with "
       "shields over their heads, rain streams off the shield rims, the elephant wades below; ")
ep("n5", "5", "lui-ve-phu-lo", "Lui về Phù Lỗ", "the last lunar month of 1257, the Trần army withdraws over the bridge at Phù Lỗ",
   "Lui có trật tự… / trừ em", "Tối nay 19h / Lê Phụ Trần cứu vua →", [
       C("PL", "tu", 0.4, "Lui quân / phải có trật tự. / Cai đội dặn: / không chạy, / không chen, / không ai được quay lại.",
         "medium shot, 50mm; " + _W5 + "he holds his shield over his head like everyone, counts the three rules on his "
         "fingers seriously, nodding to the camera; the squad leader passes in the background; only Anh Tư speaks",
         "Anh Tư counting the rules on three fingers under his shield", label="Cầu Phù Lỗ · tháng Chạp 1257"),
       C("PL", "tu", 0.4, "Cả đạo quân / qua cầu Phù Lỗ / im lặng, / đều bước / trong mưa. / Ai cũng làm đúng.",
         _W5 + "he marches in perfect step with the column, proud, glancing approvingly at the neat lines of shields "
         "in front and behind; only Anh Tư speaks",
         "Anh Tư marching proudly in step on the wet planks"),
       C("PL", "tu", 0.4, "Trừ em. / Đi đến giữa cầu, / em quay ngược lại… / vì để quên cái nồi / ở bờ bên kia.",
         _W5 + "in the middle of the bridge he suddenly stops, pats his empty back, his face drops; he turns round and "
         "squeezes back against the whole column, apologising, shields bumping gently over his head; the soldiers stare "
         "at him; only Anh Tư speaks",
         "Anh Tư squeezing back against the column on the bridge"),
       C("PL", "tu", 0.4, "Cai đội bảo: / cả nước lui, / mình mày tiến. / Gan thế / sao không ở lại / chặn giặc luôn?",
         "one continuous shot: medium, 50mm, Anh Tư comes back across the bridge last of all, hugging the bronze pot, "
         "soaked; the squad leader waits at the end with his arms crossed; Anh Tư grins weakly at the camera; then a slow "
         "crane up and backward, the wet bridge post with its hissing torch as the foreground anchor, reveals the long "
         "column with shields winding away in the steady rain along the dark river and the empty bank behind; Anh Tư tiny "
         "at the end; only Anh Tư speaks",
         "the long column with shields in the rainy dark, Anh Tư tiny at the end", chuyen="fadeblack:0.4"),
   ], ["Tập nhỏ 12h ngày 26/1. Đi và nói, khung hài 4 nhịp:",
       "1. Gieo: cai đội dặn lui quân phải có trật tự: không chạy, không chen, không ai được quay lại.",
       "2. Đẩy: cả đạo quân qua cầu Phù Lỗ im lặng, đều bước trong mưa, \"ai cũng làm đúng\".",
       "3. Lật: \"Trừ em\": đến giữa cầu quay ngược lại vì để quên cái nồi ở bờ bên kia (chen ngược cả đạo quân).",
       "4. Chốt: cai đội: \"cả nước lui, mình mày tiến. Gan thế sao không ở lại chặn giặc luôn?\"; cẩu lên lộ đoàn quân trong mưa.",
       "Gọi lại cái nồi của tập nhỏ 4 và tập chính 4."],
   ["**Sử chép (A):** sau trận Bình Lệ Nguyên, quân Trần lui về giữ Phù Lỗ (*Toàn thư*).",
    "**Hư cấu:** cây cầu, đêm mưa, toàn bộ lời Anh Tư."],
   dang("Lui về Phù Lỗ", "Lui quân phải có trật tự: không chạy, không chen, không ai được quay lại. Cả đạo quân qua cầu Phù Lỗ đều bước trong mưa… trừ Anh Tư, quay ngược lại giữa cầu vì quên cái nồi 🍲 Cai đội bảo: gan thế sao không ở lại chặn giặc luôn?",
        "Bạn từng quay lại lấy món gì lúc đang vội?", "Tối nay 19h: tập 5 \"Lê Phụ Trần cứu vua\" 🛡️",
        ["(Hỏi Phù Lỗ ở đâu) \"Phù Lỗ nay thuộc vùng Sóc Sơn, Hà Nội, bên sông Cà Lồ.\""],
        "phù lỗ, lui quân, nhà trần", icon="🍲", alt=["Cả nước lui / mình mày tiến"]),
   loai="tập nhỏ", gio="12h trưa", lien_tuc=True)

# ═════════════════ Tập chính 5 · Lê Phụ Trần cứu vua (26/1, 19h) ═════════════════
ep("c5", "5", "le-phu-tran-cuu-vua", "Lê Phụ Trần cứu vua", "the last lunar month of 1257, the end of the battle of Bình Lệ Nguyên",
   "Tên bay như mưa / một người lấy ván che vua", "Follow để xem / Thăng Long bỏ trống →", [
       C("LT", "narr", 0.8, "Giữa trận Bình Lệ Nguyên, / có một võ tướng / một mình một ngựa / ra vào trận giặc, / nét mặt không đổi.",
         AN_TOAN + "Aerial, high, slow and level, golden late afternoon in thick dust: the camera follows the lone rider "
         "from above and behind as he gallops along the gap between the far broken lines, a thin trail of dust behind "
         "his horse; he never meets anyone; the camera never descends",
         "the lone rider small in the golden dust", label="Bình Lệ Nguyên · tháng Chạp 1257"),
       C("LV", "narr", 0.8, "Đó là Lê Phụ Trần. / Thấy vua / vẫn đứng giữa hàng quân, / ông phi ngựa đến / khuyên vua lui.",
         AN_TOAN + "Telephoto, 135mm, compressed depth, golden backlight through the dust, a very slow push-in from "
         "behind the ranks: spears soft in the foreground; the general seen only from behind rides up beside the king's "
         "tall elephant, reins in his horse and raises his arm toward the far shining river; the king stays small and "
         "blurred under the parasol; no face is ever seen",
         "the general's raised arm pointing to the far river, the blurred king beside him"),
       C("BS", "narr", 0.8, "Vua nghe lời can, / rút về bến sông / xuống thuyền. / Quân Mông Cổ / đuổi đến sát bờ.",
         AN_TOAN + "One continuous slow crane up, about 6 seconds, golden dusk: it starts low behind a wet wooden mooring "
         "post with a coiled rope as the foreground anchor; the camera rises and eases backward to reveal the whole "
         "landing, the line of shields along the bank, the canopied boat at the end, a small blurred figure being helped "
         "aboard far away, and the brown dust haze rolling across the fields toward the river",
         "the landing with the shield line and the dust haze coming closer"),
       C("BS", "tu", 0.4, "Em giữ bến / cùng cả đội. / Khiên giơ trên đầu, / nồi buộc sau lưng. / Hóa ra cái nồi / cũng là áo giáp.",
         AN_TOAN + "Low angle, 35mm, golden dusk: Anh Tư crouches in the shield line with his rattan shield raised, the "
         "bronze pot tied on his back; thin dark streaks of arrows pass far overhead and fall into the river behind; a "
         "hollow 'tock' is heard from somewhere out of frame; he twists round to look at his pot, then at the camera "
         "with wide eyes; nobody is hit; only Anh Tư speaks",
         "Anh Tư looking at his pot with wide eyes in the shield line"),
       C("BSD", "narr", 0.8, "Tên giặc / bắn theo thuyền vua / như mưa. / Lê Phụ Trần / lấy ván thuyền / che cho vua.",
         AN_TOAN + "Bird's-eye view straight down from very high, golden dusk, locked height, slow drift with the boat: the canopied "
         "boat pulls away into the brown current, the man standing in it holds the wide plank up like a roof over the "
         "seated figure; thin streaks fall far around the boat into the water in a dense shower, tiny rings spread on the "
         "surface; nothing ever hits the boat or anyone",
         "the boat in mid-river under the raised plank, rings on the water", label="Thuyền vua"),
       C("BSL", "narr", 0.8, "Khi quân Mông Cổ / tràn tới bến, / thuyền vua / đã ra giữa dòng, / chỉ còn lại / mặt sông trống.",
         "Time-lapse, LOCKED camera high on the far bank, no zoom, no pan, no cut: golden late afternoon turns to dusk "
         "and night; the boats leave the landing one by one and slide away downstream; the dust haze reaches the bank "
         "and Mongol riders, small and soft, fill the landing and stop at the water's edge; at night their campfires "
         "dot the bank while the wide river stays dark and empty; the landing and the river never move",
         "the dark empty river and the far campfires on the bank"),
       C("SD", "cai", 0.4, "Thằng Tư! / Ngồi im mà chèo! / Vua qua được sông / là còn nước. / Nồi mày / tao không cứu đâu.",
         "One continuous slow crane down, night rain: it starts high above the black river with raindrops dimpling the "
         "water and descends to the last small boat; the squad leader at the stern points firmly forward while Anh Tư "
         "leans over the side reaching for the bronze pot floating away in the current; only the squad leader speaks",
         "Anh Tư's hand reaching after the floating pot, the squad leader pointing forward", label="Sông đêm"),
       C("SD", "tu", 0.4, "Đêm ấy / vua qua sông an toàn. / Còn em / mất cái nồi. / Nó che em cả ngày, / em không giữ nổi nó.",
         "one continuous shot, the rain easing into blue hour: medium, 50mm, Anh Tư rows on, watching the pot drift "
         "away and vanish into the dark; he gives it a small sad salute and looks at the camera; then a slow crane up "
         "and backward, the wet curved bow of the boat as the foreground anchor, reveals the wide river at blue hour, "
         "the long line of small boats following the far canopied boat downstream, the dark land on both banks; Anh "
         "Tư tiny in the last boat; only Anh Tư speaks",
         "the line of boats on the wide blue river, Anh Tư tiny in the last boat", chuyen="fadeblack:0.5"),
   ], ["Tập chính 19h ngày 26/1. **Chuẩn hoành tráng:** clip 1 bay cao theo một kỵ sĩ một mình giữa bụi vàng; clip 3 cẩu lên từ cọc buộc thuyền lộ bến sông và bụi giặc đang tới; clip 5 nhìn thẳng từ trên cao: thuyền vua rời bến, vệt tên như mưa rơi xuống nước, không trúng ai; clip 6 ⏱ time-lapse máy khóa: thuyền đi hết, giặc tới bến thì mặt sông đã trống; clip 7 cẩu xuống từ mặt sông mưa đến thuyền nhỏ; clip 8 cẩu lên lộ cả đoàn thuyền trên sông giờ xanh.",
       "**Luật cảnh trận an toàn** (clip 1–5): trận đánh ngoài khung, chỉ nghe tiếng; không ai trúng tên. Lê Phụ Trần chỉ quay từ phía sau, vua ở xa và mờ.",
       "**Mạch:** một võ tướng một mình một ngựa ra vào trận giặc → đó là Lê Phụ Trần, khuyên vua lui → vua xuống thuyền, giặc đuổi sát → Anh Tư giữ bến \"hóa ra cái nồi cũng là áo giáp\" → tên bắn như mưa, Lê Phụ Trần lấy ván che vua → ⏱ giặc tới bến thì mặt sông đã trống → cai đội \"vua qua được sông là còn nước, nồi mày tao không cứu đâu\" → \"nó che em cả ngày, em không giữ nổi nó\"."],
   ["**Sử chép (A):** ở trận Bình Lệ Nguyên, Lê Phụ Trần (Lê Tần) một mình một ngựa ra vào trận giặc, nét mặt không đổi; ông khuyên vua lui; khi vua xuống thuyền, quân giặc bắn như mưa, Lê Phụ Trần lấy ván thuyền che cho vua (*Toàn thư*).",
    "**Không nêu:** lời nguyên văn Lê Phụ Trần can vua (video chỉ kể việc, không dựng câu nói); số quân, thương vong.",
    "**Dựng hình:** bến sông, thuyền nhỏ đêm mưa, Anh Tư và cái nồi."],
   dang("Lê Phụ Trần cứu vua", "Giữa trận Bình Lệ Nguyên, một võ tướng một mình một ngựa ra vào trận giặc, nét mặt không đổi: Lê Phụ Trần 🛡️ Ông khuyên vua lui, đưa vua xuống thuyền. Tên giặc bắn như mưa, Lê Phụ Trần lấy ván thuyền che cho vua. Còn Anh Tư… mất cái nồi.",
        "Bạn biết gì thêm về Lê Phụ Trần?", "Tập 6: \"Thăng Long bỏ trống\" 🏯",
        ["(Hỏi Lê Phụ Trần là ai) \"Tên thật Lê Tần, sau được vua gả công chúa Chiêu Thánh và đổi tên là Lê Phụ Trần (Toàn thư).\"",
         "(Hỏi có thật lấy ván che vua) \"Toàn thư chép: khi vua xuống thuyền, giặc bắn như mưa, Phụ Trần lấy ván thuyền che cho vua.\""],
        "lê phụ trần, lê tần, bình lệ nguyên, cứu vua", icon="🛡️",
        alt=["Một người / một mình một ngựa / ra vào trận giặc"]))
phe(EPS["c5"], {2: [(2.0, 5.6, "Lê Phụ Trần", "ly")],
                3: [(2.0, 5.6, "Thuyền vua", "ly"), (6.0, 9.4, "Quân Mông Cổ đuổi tới", "tong")],
                5: [(2.0, 5.6, "Thuyền vua", "ly")],
                6: [(5.0, 8.6, "Quân Mông Cổ", "tong")]})

if __name__ == "__main__":
    # viet_tay: file md viết tay theo prompt mẫu anh gửi (c4, 09/12); chỉ dựng lại khi gọi đích danh.
    # BAN_2: các tập đã làm lại bản 2 viết tay (BANG-KE-LAM-LAI.md); chạy không tham số sẽ bỏ qua để không ghi đè.
    BAN_2 = {"n1", "c1", "n2", "c2", "n3", "c3", "n4", "c4", "n5", "c5", "n6", "c6"}
    for k in sys.argv[1:] or [k for k in EPS if not EPS[k].get("viet_tay") and k not in BAN_2]:
        build(EPS[k])
