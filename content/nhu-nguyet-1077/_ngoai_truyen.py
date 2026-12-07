#!/usr/bin/env python3
"""Như Nguyệt 1077, 6 ngoại truyện hài có gắn link Shopee (07/12/2026, anh duyệt lời ở NGOAI-TRUYEN-CO-LINK.md).

Mỗi tập 4 clip, Anh Tư đi và nói liền mạch (lien_tuc), ngữ pháp máy quay may_quay; sau clip 4 ghép 5 giây đuôi sản phẩm
anh tự quay. Dùng lại khuôn tập nhỏ của _nguon.py (cảnh S, clip C, ep, dang).
Chạy: python3 _ngoai_truyen.py          → dựng cả 6 (nt1–nt6)
      python3 _ngoai_truyen.py nt1 nt3  → dựng tập chọn
"""
import sys

import _nguon as NG
from _nguon import S, C, ep, dang, build, CAI

# Bối cảnh làng quê: bỏ phần quân Tống, máy bay cẩu của BASE_LY; giữ luật cờ, chữ, máu, trẻ em.
BASE_LANG = ("Warm cinematic historical comedy film, live-action, photorealistic, vertical 9:16. "
             "Đại Việt, Lý dynasty, {era}. "
             "PEOPLE: villagers in brown and indigo cotton clothes, women in brown blouses with dark headscarves, men in "
             "short jackets and loose dark trousers, bare feet, topknots or cloth headbands, black-lacquered teeth; Lý "
             "soldiers in short brown or indigo cotton jackets, no metal helmets; thatched houses, bamboo hedges, earthen "
             "paths, earthenware pots, bamboo baskets. Gentle situational comedy: natural acting, small real reactions, "
             "nobody mugging or screaming. No text, no subtitles, no readable writing anywhere, NO FLAGS OR BANNERS, no "
             "blood, no packaging, no brand logos, no modern objects, no children anywhere (adults only).")
NHAN = "Tiếp thị liên kết · Video AI tái hiện."
LINK = "🛒 Link sản phẩm: [dán link Shopee]"
NGUON = "chuyện đời thường hư cấu, bối cảnh thời Lý quanh trận Như Nguyệt 1077"
CHUNG = dict(loai="ngoại truyện", tong="/6", gio="19h tối", tag="#ngoaitruyen", tag_fb="#NgoaiTruyen",
             base_t=BASE_LANG, lien_tuc=True, may_quay=True)
EPS = {}


def nt(key, so, slug, title, era, hook, end, scene, walk, lines, label, mach, lich_su, d, san_pham, duoi):
    clips = [C(scene, "tu", a, 9.2, t, (walk if w else "") + cam, end=e) for t, a, w, cam, e in lines]
    clips[0]["label"] = label
    clips[-1]["chuyen"] = "fadeblack:0.4"
    e = ep(key, so, slug, title, era, hook, end, clips,
           [f"Ngoại truyện {so}/6, có gắn link: **{san_pham}**."] + mach + [
               f"**Đuôi 5 giây (anh tự quay, ghép sau clip 4, trước chữ kết):** {duoi}",
               "Luật link: anh đã dùng thật món này; bài ghi \"" + NHAN + "\"; clip Muse không bao bì, không logo; "
               "không nói công dụng sức khỏe; nhân vật không chê sản phẩm."],
           lich_su, d, nho=True)
    e.update(CHUNG, dat_xem=f"ngoại truyện có gắn link, đăng 19h · 4 clip + 5 giây đuôi sản phẩm")
    EPS[key] = e


def dang_nt(tieu_de, mo_ta, hoi, tra_loi, the, icon, alt):
    mo = f"{NHAN} {mo_ta} {LINK}"
    return dang(tieu_de, mo, hoi, f"{LINK} (món Anh Tư thời nay, em dùng thật rồi mới gắn) 👇", tra_loi,
                the + ", ngoại truyện như nguyệt, đời sống người việt xưa", nguon=NGUON, icon=icon, alt=alt,
                tag_tt="#doisongxua")


# ───────────── Tập 1 · Đi lính để xây chuồng lợn (17/12) → heo đất Bát Tràng ─────────────
NG.SC["NT1"] = S("Đường làng cuối năm dẫn ra chợ Tết",
                 "SCENE NT1 (keep IDENTICAL in every clip of this scene): an earthen village path in the Red River "
                 "delta at the end of the year 1077, soft golden afternoon, bamboo hedges, thatched houses, a neighbour's "
                 "pigsty of bamboo and mud with two fat black pigs, a small roadside stall selling round rice crackers "
                 "(bánh đa) drying on bamboo racks, and at the end of the path a busy year-end market with pottery stalls; "
                 "Anh Tư, back home from the war, walks along the path holding a short bamboo money tube.",
                 "Cinematic golden-afternoon shot of an earthen village path between bamboo hedges and thatched houses, "
                 "a mud-and-bamboo pigsty with two fat black pigs, a roadside stall of round rice crackers drying on "
                 "bamboo racks, a busy year-end pottery market far at the end of the path, adults only, {FACE}, walking "
                 "along the path holding a short bamboo money tube",
                 "village birds, a rooster far away, pigs grunting, market chatter far ahead, light folk flute")
WALK1 = ("walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, golden afternoon, while "
         "he walks along the village path with his bamboo money tube, talking to the camera like telling a friend; in the "
         "background villagers carry baskets, a woman sweeps a yard, smoke rises from a kitchen roof; ")
nt("nt1", "1", "di-linh-xay-chuong-lon", "Đi lính để xây chuồng lợn",
   "late 1077, after the war, a village in the Red River delta at the end of the year",
   "Đi lính / để xây chuồng lợn", "Tập sau: / Mẹ dặn chấm dè dè →", "NT1", WALK1, [
       ("Giặc rút rồi, / em được thưởng / mấy đồng tiền. / Em bỏ cả vào ống tre, / để dành / xây cái chuồng lợn.", 0.4, True,
        "medium shot, 50mm; he drops three bronze coins one by one into the slot of the bamboo tube, then shakes it by "
        "his ear and smiles at the jingle; only Anh Tư speaks",
        "Anh Tư shaking the bamboo tube by his ear, smiling"),
       ("Em đi lính / vì đam mê… / đam mê nuôi lợn. / Đá giặc ném / em còn định nhặt về / xây chuồng cơ mà.", 0.4, True,
        "he slows down beside the neighbour's pigsty and gazes at it with dreamy admiration as if it were a palace, "
        "hand on the bamboo rail, while a fat black pig grunts back at him; only Anh Tư speaks",
        "Anh Tư gazing dreamily at the pigsty, a pig grunting at him"),
       ("Cả mùa đông / em nhịn quà, / nhịn cả bánh đa. / Tối nào cũng lắc ống tre / nghe leng keng / cho đỡ thèm.", 0.4, True,
        "he passes the rice-cracker stall, slows, swallows hard staring at the round crackers, then turns his face away "
        "with effort, presses the bamboo tube to his ear and shakes it for comfort; only Anh Tư speaks",
        "Anh Tư walking away from the cracker stall, tube pressed to his ear"),
       ("Cuối Chạp chẻ ống ra, / đủ mua đúng một con lợn… / lợn đất nung. / Không ăn cám, / mà ăn hết tiền em.", 0.4, False,
        "medium shot, 50mm, golden afternoon, one continuous shot: Anh Tư stands at a pottery stall at the year-end "
        "market, the split bamboo tube in one hand; he lifts up a tiny unglazed brown terracotta pig the size of his "
        "palm, looks at it, then at the camera with a crumpled face; a comic snap zoom on his face at the last word; "
        "adults only around him; only Anh Tư speaks",
        "Anh Tư holding a tiny terracotta pig, face crumpled"),
   ], "Làng quê · cuối năm 1077",
   ["**Mạch (Anh Tư đi dọc đường làng ra chợ Tết, nói liền mạch):** được thưởng mấy đồng, bỏ ống tre để dành xây chuồng lợn "
    "(gieo) → kho câu hài #3 \"đi lính vì đam mê… đam mê nuôi lợn\", nhìn chuồng lợn hàng xóm như nhìn cung điện; callback "
    "n7 nhặt đá về xây chuồng → nhịn quà, nhịn bánh đa, lắc ống tre cho đỡ thèm → lật: chẻ ống chỉ đủ mua một con lợn đất "
    "nung, \"không ăn cám mà ăn hết tiền em\"."],
   ["**Hư cấu:** toàn bộ chuyện Anh Tư. **Đúng thời:** đồ đất nung thời Lý phổ biến; ống tre để dành tiền là đồ dân gian; "
    "tiền đồng thời Lý có lưu hành. Trong clip là lợn đất nung mộc, không phải heo đất kiểu bây giờ."],
   dang_nt("Đi lính để xây chuồng lợn",
           "Giặc rút, Anh Tư được thưởng mấy đồng, bỏ cả vào ống tre để dành xây chuồng lợn 🐷 Nhịn quà cả mùa đông, "
           "cuối Chạp chẻ ống ra… đủ mua đúng một con lợn đất nung. Lợn đất của Anh Tư năm 1077, lợn đất nhà mình bây giờ "
           "ở cuối video.",
           "Hồi bé bạn có nuôi lợn đất không, đập ra được bao nhiêu?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi thời Lý có lợn đất không) \"Đồ đất nung thời Lý rất phổ biến; con lợn trong video là đất nung mộc, "
            "dựng theo tinh thần thời đó, không phải hiện vật cụ thể.\""],
           "heo đất, lợn đất bát tràng, tiết kiệm, ống tre", "🐷", ["Đam mê đi lính… / đam mê nuôi lợn"]),
   "Heo đất Bát Tràng (~11%)",
   "\"Lợn đất của Anh Tư năm 1077 → lợn đất nhà mình bây giờ\": heo đất Bát Tràng thật trên bàn, tay anh thả một đồng xu vào, nghe keng.")

# ───────────── Tập 2 · Mẹ dặn chấm dè dè (19/12) → muối tiêu lá chanh Tây Ninh ─────────────
NG.SC["NT2"] = S("Dọc lũy bờ nam giờ cơm trưa",
                 "SCENE NT2 (keep IDENTICAL in every clip of this scene): the top of the long earth rampart on the south "
                 "bank of the Như Nguyệt river in winter 1076-1077 at midday, soft grey-white light, rows of sharpened "
                 "bamboo fences; Lý soldiers sit in small groups along the rampart eating rice balls wrapped in banana "
                 f"leaves; the far bank is only pale mist; {CAI} sits eating at the far end; Anh Tư walks along the "
                 "rampart holding a small bamboo tube of roasted sesame salt and a rice ball.",
                 "Cinematic midday shot along the top of a long earth rampart on a misty river bank with rows of "
                 "sharpened bamboo fences, soldiers sitting in small groups eating rice balls from banana leaves, a gruff "
                 "squad leader eating at the far end, {FACE}, walking along the rampart holding a small bamboo tube and "
                 "a rice ball",
                 "soldiers chatting softly, chewing, the river, wind in the bamboo")
WALK2 = ("walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, soft midday light, while "
         "he walks along the rampart past the soldiers eating, talking to the camera like telling a friend; in the "
         "background soldiers pass rice balls, one mends a fence, steam rises from a small rice pot; ")
nt("nt2", "2", "me-dan-cham-de-de", "Mẹ dặn chấm dè dè",
   "winter 1076-1077, the Lý defence line on the south bank of the Như Nguyệt river, a quiet midday",
   "Mẹ dặn chấm dè dè… / em dè đến tối", "Tập sau: / Đêm dài nhất năm →", "NT2", WALK2, [
       ("Hôm đi lính, / mẹ em gói cho / một ống muối vừng rang. / Mẹ dặn: chấm dè dè, / đủ ăn / cả mùa trận.", 0.4, True,
        "medium shot, 50mm; he holds up the small bamboo tube of sesame salt with both hands like a treasure, then hugs "
        "it to his chest; only Anh Tư speaks",
        "Anh Tư hugging the bamboo tube to his chest"),
       ("Ngày đầu, / em chấm dè dè thật. / Dè dè… / đến tối thì hết ống. / Muối vừng mẹ rang / thơm quá thể.", 0.4, True,
        "he dabs the rice ball into the tube very carefully, takes a bite, then another dab, then tips the tube "
        "upside down over the rice and taps its bottom, empty, and sniffs the tube with a blissful face; only Anh Tư speaks",
        "Anh Tư sniffing the empty tube blissfully"),
       ("Hôm sau, em cầm cơm / đi xin khắp đội. / Đứa thì cho / một nhúm muối. / Đứa thì cho… / một cái lườm.", 0.4, True,
        "he holds out his plain rice ball to each seated soldier in turn as he walks: one sprinkles a tiny pinch of "
        "salt on it, the next only gives him a long flat stare; only Anh Tư speaks, the soldiers never speak",
        "Anh Tư backing away from a soldier's flat stare"),
       ("Hôm qua / muối của cai đội / tự nhiên vơi một nửa. / Ai lấy? / Em không biết. / Mà cơm em… mặn mặn.", 0.4, True,
        "behind him, softly out of focus, the squad leader frowns and shakes his own salt tube, half empty; Anh Tư in "
        "the foreground keeps walking, chewing his rice ball with a perfectly innocent face, then glances at the camera; "
        "focus racks from the squad leader to Anh Tư; only Anh Tư speaks, the squad leader never speaks",
        "Anh Tư chewing with an innocent face, the squad leader blurred behind"),
   ], "Lũy Như Nguyệt · mùa đông 1076",
   ["**Mạch (Anh Tư vừa đi dọc lũy giờ cơm vừa nói):** mẹ gói ống muối vừng, dặn chấm dè dè đủ cả mùa trận (gieo) → "
    "\"dè dè… đến tối thì hết ống\" → đi xin khắp đội: người cho nhúm muối, người cho cái lườm → kho câu hài #19 (biến thể): "
    "muối cai đội vơi một nửa, \"ai lấy? em không biết. mà cơm em… mặn mặn\"; callback n9 (nắm cơm)."],
   ["**Hư cấu:** toàn bộ. **Đúng thời:** trong clip là muối vừng (vừng rang giã muối), món dân dã lâu đời; không đưa hồ "
    "tiêu hay lá chanh vào clip vì chưa chắc thời Lý đã phổ biến."],
   dang_nt("Mẹ dặn chấm dè dè",
           "Đi lính, mẹ gói cho Anh Tư một ống muối vừng rang, dặn chấm dè dè đủ cả mùa trận 🧂 Ngày đầu chấm dè dè thật… "
           "dè đến tối thì hết ống. Hôm sau muối của cai đội tự nhiên vơi một nửa. Muối vừng của mẹ Anh Tư, hũ muối nhà "
           "mình bây giờ ở cuối video.",
           "Món chấm \"thần thánh\" của mẹ bạn là món gì?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi thời Lý có muối tiêu không) \"Trong video Anh Tư dùng muối vừng cho chắc đúng thời; muối tiêu lá chanh là "
            "món nhà mình bây giờ ở đoạn cuối.\""],
           "muối tiêu lá chanh, muối tây ninh, muối vừng, món chấm", "🧂", ["Chấm dè dè… / đến tối thì hết ống"]),
   "Muối tiêu lá chanh Tây Ninh (~14%)",
   "\"Muối vừng của mẹ Anh Tư → hũ muối nhà mình bây giờ\": hũ muối thật, chấm một quả trứng luộc bóc vỏ hoặc nắm cơm.")

# ───────────── Tập 3 · Đêm dài nhất năm (21/12, Đông chí) → khô gà ─────────────
NG.SC["NT3"] = S("Đêm gác trên lũy tháng Chạp, bên sông còn vắng",
                 "SCENE NT3 (keep IDENTICAL in every clip of this scene): night on top of the newly built earth rampart "
                 "on the south bank of the Như Nguyệt river in the last month of 1076, before any enemy has come: the far "
                 "bank is dark and EMPTY, only reeds and a cold sky with stars; a small guard fire in a ring of stones "
                 "beside a bamboo fence; Anh Tư on watch alone with a spear leaning beside him.",
                 "Cinematic night shot on top of a long earth rampart by a dark empty river, reeds and a starry cold sky "
                 "on the far bank, a small guard fire in a ring of stones beside a bamboo fence, {FACE}, on watch alone "
                 "beside the fire with a spear leaning next to him",
                 "crackling fire, crickets, the river, a cold wind, an owl far away")
WALK3 = ("Steadicam drifting slowly around him at night, 35mm, low-key firelight from the small guard fire as the one "
         "warm pool of light, deep shadow around, while he talks to the camera in a hushed voice like sharing a secret; ")
nt("nt3", "3", "dem-dai-nhat-nam", "Đêm dài nhất năm",
   "the last month of 1076, the winter solstice night, the Lý rampart on the Như Nguyệt river before the Song army arrived",
   "Đêm dài nhất năm / và miếng thịt khô", "Tập sau: / Bơi như rái cá →", "NT3", WALK3, [
       ("Đêm nay / là đêm dài nhất năm. / Gác một đêm / bằng gác hai đêm. / Em mang theo / một miếng thịt khô.", 0.4, True,
        "medium shot, 50mm; he glances left and right into the dark, then slowly pulls a strip of dried meat out of "
        "his jacket and shows it to the camera with a sly grin; only Anh Tư speaks",
        "Anh Tư showing the strip of dried meat with a sly grin"),
       ("Nướng lên / thơm cả bờ sông. / Em sợ hổ ngửi thấy… / à không, / em sợ cai đội / ngửi thấy.", 0.4, True,
        "he crouches and holds the meat on a bamboo skewer over the fire, a thin smoke rising, small embers; then he "
        "waves the smoke away with his free hand toward the river, glancing nervously behind him; only Anh Tư speaks",
        "Anh Tư crouched by the fire, waving the smoke away"),
       ("Vừa cắn miếng đầu, / có tiếng ho sau lưng. / Hổ thì không biết ho. / Cai đội… / thì ho rất to.", 0.4, True,
        "he takes the first bite and freezes mid-chew, eyes wide; behind him the squad leader steps into the firelight, "
        "arms crossed, and clears his throat loudly; Anh Tư does not turn round, only his eyes move; only Anh Tư "
        "speaks, the squad leader never speaks",
        "Anh Tư frozen mid-bite, the squad leader arms crossed behind him"),
       ("Hạnh phúc đơn giản lắm: / miếng thịt nướng, / không ai giành. / Đêm dài nhất năm… / em được đúng một nửa.", 0.4, True,
        "the two sit side by side by the small fire, the squad leader chewing contentedly on the bigger half; Anh Tư "
        "holds up his tiny half to the camera with a resigned smile; slow push-in; only Anh Tư speaks",
        "Anh Tư holding up the tiny half by the fire, the squad leader chewing beside him"),
   ], "Lũy Như Nguyệt · đêm Đông chí 1076",
   ["**Mạch (một đêm gác bên lửa, máy trôi quanh Anh Tư, nói liền mạch):** đêm dài nhất năm, gác một bằng hai, mang theo "
    "miếng thịt khô (gieo) → nướng thơm cả bờ sông, \"sợ hổ… à không, sợ cai đội ngửi thấy\" → lật: tiếng ho sau lưng, "
    "\"hổ không biết ho, cai đội thì ho rất to\" → kho câu hài #6 (biến thể) \"hạnh phúc đơn giản lắm: miếng thịt nướng, "
    "không ai giành\", và em được đúng một nửa; callback n8 (gác lũy).",
    "Bối cảnh tháng Chạp 1076, khi đắp lũy, **bên kia sông còn vắng** (chưa có trại Tống), nên không có chữ chú thích phe."],
   ["**Hư cấu:** toàn bộ. **Lịch:** Đông chí là đêm dài nhất năm ở Bắc bán cầu; quân Tống đến bờ bắc Như Nguyệt khoảng "
    "đầu năm 1077, nên đêm Đông chí 1076 lũy còn yên."],
   dang_nt("Đêm dài nhất năm",
           "Đêm Đông chí, đêm dài nhất năm: gác một đêm bằng gác hai đêm 🌙 Anh Tư lén nướng miếng thịt khô, sợ hổ ngửi thấy… "
           "à không, sợ cai đội ngửi thấy. Vừa cắn miếng đầu thì có tiếng ho sau lưng. Thịt khô của lính năm 1077, khô gà "
           "bây giờ ở cuối video.",
           "Đêm dài nhất năm, bạn thèm ăn món gì nhất?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi Đông chí) \"Năm nay Đông chí rơi vào khoảng 21–22/12, đêm dài nhất năm ở nước mình.\""],
           "khô gà, đông chí, đêm dài nhất năm, đồ ăn vặt", "🌙", ["Hổ thì không biết ho / cai đội thì ho rất to"]),
   "Khô gà (anh kiểm tra % trong app)",
   "\"Thịt khô của lính năm 1077 → khô gà bây giờ\": đĩa khô gà thật, tay anh xé một sợi, bên cạnh ấm trà nóng.")

# ───────────── Tập 4 · Bơi như rái cá (23/12) → sốt Làng Chài Xưa ─────────────
NG.SC["NT4"] = S("Bến làng chài, bếp than nướng cá",
                 "SCENE NT4 (keep IDENTICAL in every clip of this scene): a small fishing wharf on a calm river in "
                 "spring 1077, warm late-afternoon light; wooden fishing boats tied to bamboo posts, nets drying on poles; "
                 "on the bank an old fisherman with white hair, a brown shirt and rolled trousers grills fish on a "
                 "bamboo grill over a clay charcoal stove, fragrant smoke rising; Anh Tư walks down the bank toward him.",
                 "Cinematic warm late-afternoon shot of a small fishing wharf on a calm river, wooden boats tied to "
                 "bamboo posts, nets drying on poles, an old white-haired fisherman grilling fish over a clay charcoal "
                 "stove with fragrant smoke, adults only, {FACE}, walking down the bank toward him",
                 "lapping water, sizzling fish, a few birds, wooden boats knocking softly")
WALK4 = ("walk-and-talk: Steadicam floating backward in front of Anh Tư at walking pace, 35mm, warm late-afternoon "
         "light, while he walks along the wharf toward the old fisherman, talking to the camera like telling a friend; in "
         "the background a woman mends a net, a boat drifts by, smoke curls from the grill; ")
nt("nt4", "4", "boi-nhu-rai-ca", "Bơi như rái cá",
   "spring 1077, after the war, a fishing village on the river",
   "Giờ em bơi / như rái cá rồi!", "Tập sau: / Được cái chân gà →", "NT4", WALK4, [
       ("Về qua làng chài, / gặp lại ông chài / dạy em bơi hồi trước. / Ông đang nướng cá, / thơm lừng / cả bến.", 0.4, True,
        "medium shot, 50mm; he waves happily toward the old fisherman at the grill, then sniffs the smoke with closed "
        "eyes; only Anh Tư speaks, the fisherman never speaks",
        "Anh Tư sniffing the grill smoke, the fisherman behind him"),
       ("Ông hỏi: / bơi được chưa? / Em bảo: được rồi, / giờ em bơi / như rái cá. / Không còn như trâu nữa.", 0.4, True,
        "he stops beside the fisherman, who looks him up and down; Anh Tư puffs out his chest and mimes a proud "
        "front-crawl swimming stroke on dry land; only Anh Tư speaks, the fisherman never speaks",
        "Anh Tư miming a proud swimming stroke, chest out"),
       ("Để chứng minh, / em nhảy từ mũi thuyền. / Rái cá thì lặn êm. / Em thì… tõm một cái, / ướt cả bếp cá.", 0.4, False,
        "medium-wide shot, 35mm, warm light, one continuous shot, locked camera on the bank: Anh Tư runs along a moored "
        "boat and jumps from its bow in a clumsy belly-flop; a big splash of water sweeps over the bank, the charcoal "
        "stove hisses into a puff of white steam and the old fisherman stands there soaked, still holding the grill; "
        "only Anh Tư speaks, his voice heard over the scene",
        "the soaked fisherman holding the grill, white steam over the stove"),
       ("Bạn tốt / là người kéo em dậy… / sau khi cười đủ lâu. / Ông chài cười xong, / kéo em lên, / bắt nướng lại.", 0.4, False,
        "medium shot, 50mm, warm light, one continuous shot: the old fisherman bends over laughing silently, holding his "
        "belly, then holds out an oar; Anh Tư, dripping wet in the water by the bank, grabs it and is pulled up; the "
        "fisherman pushes the bamboo grill of fish into his hands; Anh Tư, wet and sheepish, looks at the camera; only "
        "Anh Tư speaks, the fisherman never speaks",
        "dripping Anh Tư holding the bamboo grill of fish, sheepish"),
   ], "Làng chài · mùa xuân 1077",
   ["**Mạch (Anh Tư đi dọc bến tới bếp cá, nói liền mạch):** gặp lại ông chài dạy bơi, cá nướng thơm cả bến (gieo) → khoe "
    "\"giờ em bơi như rái cá, không còn như trâu nữa\" (callback n2 học bơi, c9 \"bơi như trâu\") → lật: nhảy từ mũi "
    "thuyền, \"tõm một cái, ướt cả bếp cá\" → kho câu hài #10 (biến thể) \"bạn tốt là người kéo em dậy… sau khi cười đủ "
    "lâu\", bị bắt nướng lại.",
    "Clip 3, 4 khung đầu là khung cuối clip trước nhưng máy đổi sang góc đứng yên trên bờ (cú nhảy và cú kéo cần máy "
    "khóa), nếu Muse giữ máy lùi thì vẫn dùng được."],
   ["**Hư cấu:** toàn bộ. Không nói công dụng của sốt; chỉ khen thơm, ngon."],
   dang_nt("Bơi như rái cá",
           "Về qua làng chài, Anh Tư khoe với ông chài: giờ em bơi như rái cá rồi, không còn như trâu nữa 🐟 Để chứng minh, "
           "nhảy từ mũi thuyền… tõm một cái, ướt cả bếp cá. Cá nướng làng chài năm 1077, sốt chấm nhà mình bây giờ ở cuối "
           "video.",
           "Bạn bơi kiểu gì: rái cá, trâu, hay… cục đá?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi tập học bơi) \"Anh Tư học bơi ở tập nhỏ 2 loạt Như Nguyệt 1077 nhé.\""],
           "sốt làng chài xưa, cá nướng, sốt chấm, làng chài", "🐟", ["Rái cá thì lặn êm / em thì… tõm một cái"]),
   "Sốt Làng Chài Xưa (~15%)",
   "Cá nướng hoặc đĩa mì trộn, tay anh rưới sốt, chấm một miếng; chỉ khen thơm ngon.")

# ───────────── Tập 5 · Giữ sông cả mùa, được cái chân gà (25/12) → chân gà Bà Tuyết ─────────────
NG.SC["NT5"] = S("Cỗ mừng ở sân đình",
                 "SCENE NT5 (keep IDENTICAL in every clip of this scene): the brick courtyard of a village communal hall "
                 "(đình) with a curved tiled roof in spring 1077, warm midday light; adult villagers sit cross-legged on "
                 "long straw mats around low wooden trays of a celebration feast: a whole boiled chicken on each tray, "
                 "sticky rice, bowls of soup steaming; a white-bearded village elder in a brown robe holds chopsticks "
                 "to share out the chicken; Anh Tư sits down at the end of one tray.",
                 "Cinematic warm midday shot of the brick courtyard of a village communal hall with a curved tiled roof, "
                 "adult villagers sitting on long straw mats around low wooden trays of a feast with whole boiled "
                 "chickens, sticky rice and steaming soup, a white-bearded elder holding chopsticks, adults only, {FACE}, "
                 "sitting down at the end of a tray",
                 "village chatter, laughter, chopsticks on bowls, a light folk tune")
WALK5 = ("slow push-in along the feast tray toward Anh Tư, 50mm, warm midday light, steam from the soup bowls, he talks "
         "to the camera like telling a friend; in the background villagers pour drinks, pass rice, laugh quietly; ")
nt("nt5", "5", "duoc-cai-chan-ga", "Giữ sông cả mùa, được cái chân gà",
   "spring 1077, after the Song army withdrew, a village celebration feast",
   "Giữ sông cả mùa / được… một cái chân gà", "Tập sau: / Kể chuyện bên bếp lửa →", "NT5", WALK5, [
       ("Giặc rút, / làng làm cỗ mừng, / chia phần theo công lao. / Em giữ sông cả mùa… / chắc phải được / cái đùi gà.", 0.4, True,
        "he sits down cross-legged at the tray rubbing his hands together, eyeing the big chicken leg with confidence; "
        "only Anh Tư speaks",
        "Anh Tư rubbing his hands, eyeing the chicken"),
       ("Cụ già nhất làng / được cái đầu. / Bác thợ cả / được cái đùi to nhất. / Bà hàng xóm / được cánh.", 0.4, True,
        "the elder's chopsticks lift piece after piece and carry them past in front of Anh Tư to other bowls; his eyes "
        "follow every piece, his head turning a little more each time; only Anh Tư speaks, nobody else speaks",
        "Anh Tư's eyes following a chicken wing to another bowl"),
       ("Đến lượt em, / cả làng im lặng. / Cụ gắp / đặt vào bát em… / một cái chân gà. / Cụ bảo: chân chạy giỏi.", 0.4, False,
        "medium shot, 50mm, warm light, one continuous shot: the whole tray falls silent and watches; the elder places "
        "one chicken foot into Anh Tư's bowl; insert: extreme close-up of the single chicken foot lying in the middle of "
        "the bowl; the villagers press their lips together holding in their laughter; only Anh Tư speaks",
        "the villagers holding in laughter, Anh Tư staring into his bowl"),
       ("Đúng thì em nhận. / Sai thì em cãi. / Cãi không lại cả làng… / thì em gặm / chân gà. / Mà… ngon thật.", 0.4, False,
        "medium close-up, 50mm, warm light, one continuous shot: Anh Tư picks up the chicken foot with a sulky face, "
        "bites it, chews, and his sulk melts into pure delight; he nods to the camera; the villagers burst out laughing "
        "behind him; only Anh Tư speaks",
        "Anh Tư chewing the chicken foot with delight, villagers laughing"),
   ], "Sân đình · mùa xuân 1077",
   ["**Mạch (cỗ mừng ở sân đình, máy đẩy chậm, nói liền mạch):** chia phần theo công lao, \"giữ sông cả mùa chắc phải được "
    "cái đùi gà\" (gieo) → đũa gắp đầu, đùi, cánh đi qua trước mặt → lật: cả làng im lặng, một cái chân gà, \"cụ bảo: chân "
    "chạy giỏi\" (callback c7 chạy lùi, c8 \"chuồng gà\") → kho câu hài #18 \"đúng thì em nhận, sai thì em cãi… cãi không "
    "lại cả làng thì em gặm chân gà\", mà ngon thật.",
    "Chỉ người lớn ở mâm cỗ, không có trẻ em."],
   ["**Hư cấu:** toàn bộ. **Lịch sử:** quân Tống rút khỏi bờ bắc Như Nguyệt khoảng tháng 3/1077 sau khi giảng hòa; "
    "làng mở cỗ mừng là chi tiết dựng."],
   dang_nt("Giữ sông cả mùa, được cái chân gà",
           "Giặc rút, làng làm cỗ mừng chia phần theo công lao 🍗 Anh Tư giữ sông cả mùa, chắc mẩm được cái đùi gà… cả làng im "
           "lặng, cụ gắp cho đúng một cái chân gà: \"chân chạy giỏi\". Chân gà của Anh Tư năm 1077, chân gà bây giờ ở cuối "
           "video.",
           "Đi cỗ, bạn hay được phần gì: đùi, cánh hay… chân?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi chân chạy giỏi) \"Anh Tư từng chạy lùi ở tập 7 loạt Như Nguyệt nhé 😅\""],
           "chân gà, chân gà bà tuyết, cỗ làng, đồ ăn vặt", "🍗", ["Cụ bảo: / chân chạy giỏi"]),
   "Chân gà Bà Tuyết (~11%)",
   "\"Chân gà Anh Tư năm 1077 → chân gà bây giờ\": bát chân gà thật trên bàn, tay anh gắp một cái, gật gù.")

# ───────────── Tập 6 · Kể chuyện bên bếp lửa (28/12) → sách Truyện kể Anh Hùng Lịch Sử Việt Nam ─────────────
NG.SC["NT6"] = S("Bếp lửa nhà tranh tối rét",
                 "SCENE NT6 (keep IDENTICAL in every clip of this scene): inside a thatched house on a cold winter evening "
                 "after the war, 1077; a hearth fire on the earthen floor with a clay pot steaming on three stones; adult "
                 "villagers only sit on low stools and straw mats in a circle around the fire, wrapped in brown cloth; an "
                 "old man with a thin white beard sits closest to the fire; Anh Tư sits among them telling a story with "
                 "big gestures.",
                 "Cinematic low-key firelight shot inside a thatched house on a cold evening, a hearth fire on the "
                 "earthen floor with a steaming clay pot on three stones, adult villagers only sitting on low stools in "
                 "a circle around the fire wrapped in brown cloth, an old man with a thin white beard closest to the fire, "
                 "{FACE}, sitting among them telling a story with big gestures",
                 "crackling fire, the pot bubbling, wind outside, quiet listening")
WALK6 = ("Steadicam drifting slowly around the circle at the height of the seated people, 35mm, low-key firelight from "
         "the hearth as the one warm pool of light, steam from the clay pot, small embers; he talks to the camera and to "
         "the listeners like a storyteller; ")
nt("nt6", "6", "ke-chuyen-ben-bep-lua", "Kể chuyện bên bếp lửa",
   "winter 1077, after the war, a cold evening in a village house",
   "Hôm qua chặt một bó tre… / hôm nay cắm hết bờ sông", "Follow để xem / Anh Tư đi trận tiếp →", "NT6", WALK6, [
       ("Tối rét, cả xóm / ngồi quanh bếp / nghe em kể / chuyện giữ sông. / Em là người kể / hay nhất xóm.", 0.4, True,
        "medium shot, 50mm; he leans toward the fire, pulls his cloth tighter, then puffs up proudly as the listeners "
        "lean in; only Anh Tư speaks",
        "Anh Tư puffed up proudly, listeners leaning in"),
       ("Hôm đầu, em chặt / một bó tre. / Hôm sau, mười bó. / Hôm nay… / em một mình / cắm hết bờ sông.", 0.4, True,
        "his arms open wider with every sentence until he spreads them as wide as he can; behind him the listeners "
        "exchange doubtful looks; only Anh Tư speaks, nobody else speaks",
        "Anh Tư with arms spread wide, listeners exchanging looks"),
       ("Ông lão hỏi: / thế Thái úy làm gì? / Em nghĩ mãi, bảo: / Thái úy… đưa tre cho em.", 0.4, True,
        "the old man by the fire narrows his eyes at him; Anh Tư's arms freeze in the air, he slowly lowers them, "
        "scratches his head, thinks hard, then answers with a hopeful grin; only Anh Tư speaks, the old man never speaks",
        "Anh Tư scratching his head with a hopeful grin, the old man squinting"),
       ("Ông lão cười: / chuyện thật / đã đủ hay rồi, / khỏi cần bịa. / Từ hôm ấy / em kể đúng sách.", 0.4, True,
        "the old man laughs silently and the whole circle laughs with him; Anh Tư sits back down on his stool, hands on "
        "his knees, like a good pupil, and gives the camera a small sheepish smile; slow push-in; only Anh Tư speaks",
        "Anh Tư sitting like a good pupil by the fire, the circle laughing"),
   ], "Bên bếp lửa · mùa đông 1077",
   ["**Mạch (máy trôi quanh vòng người bên bếp lửa, nói liền mạch):** cả xóm ngồi nghe, \"em là người kể hay nhất xóm\" "
    "(gieo) → bó tre phình dần: một bó, mười bó, \"một mình cắm hết bờ sông\" (callback c4 cắm tre) → lật: \"thế Thái úy "
    "làm gì?\" … \"Thái úy đưa tre cho em\" (callback n10 Thái úy) → \"chuyện thật đã đủ hay rồi, khỏi cần bịa\", từ đó kể "
    "đúng sách.",
    "Chỉ người lớn quanh bếp, không có trẻ em. Không câu nào chê sách hay nói sách \"chữa\" được gì."],
   ["**Hư cấu:** toàn bộ. Lý Thường Kiệt chỉ được nhắc tên (\"Thái úy\"), không xuất hiện."],
   dang_nt("Kể chuyện bên bếp lửa",
           "Tối rét, cả xóm ngồi quanh bếp nghe Anh Tư kể chuyện giữ sông 🔥 Hôm đầu chặt một bó tre, hôm sau mười bó, hôm "
           "nay một mình cắm hết bờ sông… Ông lão hỏi: thế Thái úy làm gì? Chuyện thật đã đủ hay rồi, khỏi cần bịa. Cuốn "
           "sách chuyện thật ở cuối video.",
           "Bạn muốn Anh Tư kể tiếp chuyện anh hùng nào?",
           ["(Hỏi link) \"Link ở bình luận ghim nhé, em dùng thật rồi mới gắn.\"",
            "(Hỏi Thái úy là ai) \"Thái úy Lý Thường Kiệt, người chỉ huy phòng tuyến sông Như Nguyệt năm 1077.\""],
           "sách lịch sử, truyện kể anh hùng lịch sử việt nam, sách cho gia đình", "🔥",
           ["Thái úy làm gì? / Thái úy… đưa tre cho em"]),
   "Sách Truyện kể Anh Hùng Lịch Sử Việt Nam (~10%)",
   "\"Chuyện thật đã đủ hay\": cuốn sách mở trên bàn, tay anh lật vài trang; không quay bìa có logo nếu không cần.")


if __name__ == "__main__":
    for k in sys.argv[1:] or list(EPS):
        build(EPS[k])
