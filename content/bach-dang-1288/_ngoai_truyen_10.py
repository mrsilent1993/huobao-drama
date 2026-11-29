#!/usr/bin/env python3
"""Bạch Đằng 1288: 10 ngoại truyện (nt01–nt10), cùng cuộc kháng chiến 1287–1289.
Chạy: python3 _ngoai_truyen_10.py [số tập ...] → mỗi tập một .md + .plan.txt + Word + zip prompt txt.
"""
import sys

from _nt_engine import EPIC, FELLOW, build

MIT = FELLOW  # đồng đội trẻ của Anh Tư, chỉ nghe, không nói


def S(name, lock, img, amb):
    return dict(name=name, lock=lock, img=img + ", realistic, vertical 9:16.", amb=amb)


def C(scene, who, a, b, text, cam, **kw):
    return dict(scene=scene, who=who, line=(a, b, text), cam=cam, **kw)


EPS = {}

# ───────────────────────── NT01 · Năm nay đánh giặc nhàn ─────────────────────────
EPS[1] = dict(
    so="01", base="bd1288-nt01-danh-giac-nhan", title="Năm nay đánh giặc nhàn",
    era="late 1287, the eve of the third Yuan invasion",
    hook="POV: Giặc sắp sang lần ba / mà tướng mình bảo / năm nay đánh nhàn",
    dat_xem="đăng TRƯỚC tập 1 (mở màn loạt) · cảnh hoành tráng ở clip 1, 4, 7, 10.",
    scenes={
        "C": S("Doanh trại chuẩn bị",
               "SCENE C (keep IDENTICAL in every clip of this scene): a huge Trần army camp by a river at dusk, rows of "
               "thatched barracks, smoke from forges, soldiers sharpening spears, cutting arrows and weaving rattan shields; "
               f"the squad leader in a dark tunic stands by a weapon rack; Anh Tư sits on a log with {MIT}.",
               "Epic cinematic shot of a huge army camp by a river at dusk, rows of thatched barracks, forge smoke, soldiers "
               "sharpening spears and weaving rattan shields, a gruff squad leader in a dark tunic by a weapon rack, {FACE}, "
               "sitting on a log with a thin young soldier",
               f"hammers on iron, whetstones, crackling forges, voices, {EPIC} low and building"),
        "T": S("Ngoài sảnh nghị việc ban đêm",
               "SCENE T (keep IDENTICAL in every clip of this scene): night outside a large wooden hall with a curved tiled "
               "roof, warm lamplight through the open doors; deep inside, far away and seen ONLY from behind, the young king "
               "and Hưng Đạo vương sit at a low table with a map; Anh Tư stands guard at the door with a spear beside Mít, "
               "in the foreground.",
               "Cinematic night shot outside a large wooden hall with a curved tiled roof, warm lamplight through the open "
               "doors, far inside two noble figures seen only from behind at a low table with a map, {FACE}, standing guard "
               "at the door with a spear beside a thin young soldier",
               "night insects, a soft lamp flame, distant low voices, quiet"),
        "D": S("Bến sông đêm gác",
               "SCENE D (keep IDENTICAL in every clip of this scene): a misty river landing at night, small boats tied up, a "
               "single torch on a pole; the squad leader stands by the torch; Anh Tư and Mít on guard on the bank.",
               "Cinematic night shot of a misty river landing, small wooden boats tied up, a single torch on a pole, a gruff "
               "squad leader by the torch, {FACE}, on guard on the bank with a thin young soldier",
               f"lapping water, frogs, a crackling torch, the bamboo flute motif of {EPIC}"),
    },
    clips=[
        C("C", "narr", 0.8, 9.2, "Cuối năm 1287, / quân Nguyên chuẩn bị / sang đánh Đại Việt / lần thứ ba. / Cả nước lại lo.",
          "grand aerial move, see the spectacle below", label="Đại Việt · cuối năm 1287",
          spec="0-4s the camera glides low past a forge where sparks fly from a red-hot spearhead; 4-10s it rises over the camp revealing thousands of soldiers drilling in rows by the river at dusk, columns of forge smoke, boats being caulked on the bank",
          end="high aerial of the vast camp at dusk"),
        C("C", "cai", 0.4, 9.2, "Giặc sang lần thứ ba. / Mài giáo, vót tên, / đan lại khiên mây. / Thằng nào ngủ gật / thì đi gác đêm.",
          "the squad leader walks along the weapon rack, slams a spear back into place and gives the order; Anh Tư is out of frame",
          end="the squad leader by the weapon rack"),
        C("C", "tu", 0.4, 9.2, "Lần một chạy, / lần hai chạy, / lần ba chắc cũng chạy. / Tao tập chạy / còn nhiều hơn tập giáo.",
          "medium shot of Anh Tư on the log whispering to Mít beside him while weaving a rattan shield badly; Mít stifles a smile; only Anh Tư speaks",
          end="Anh Tư holding up a lopsided rattan shield"),
        C("T", "narr", 0.8, 9.2, "Theo sử chép, / vua Trần Nhân Tông hỏi / Hưng Đạo vương: / thế giặc năm nay / ra sao?",
          "slow push-in from the guards at the door into the lamplit hall, see the spectacle below; the two figures stay far away and seen only from behind",
          spec="the camera moves slowly past Anh Tư and Mít standing stiff at the door, through the doorway, across the dark hall toward the two figures at the lamplit table; the young king leans toward the older general; on the table a hand-drawn map of rivers, lamp flames trembling",
          end="the two figures from behind at the lamplit table"),
        C("T", "narr", 0.8, 9.2, "Hưng Đạo vương đáp: / năm nay / đánh giặc nhàn. / Vì quân ta đã quen trận, / còn giặc thì đi xa, / mỏi mệt.",
          "the older general, seen only from behind, slowly rests his hand flat on the map; the king nods; nobody's lips are visible"),
        C("T", "tu", 0.4, 9.2, "Ông nói nhàn… / tao nghe mà thấy / chân tự nhiên khỏe hẳn. / Đánh nhàn thì / tao xin đứng hàng đầu.",
          "medium shot of Anh Tư at the door, he straightens his back proudly and whispers to Mít beside him; Mít rolls his eyes; the hall glows behind; only Anh Tư speaks",
          end="Anh Tư standing very straight with his spear"),
        C("C", "narr", 0.8, 9.2, "Quân dân nhà Trần / lại chuẩn bị / như hai lần trước: / giấu lương, bỏ trống / làng mạc, chờ giặc.",
          "aerial along the river at dawn, see the spectacle below", chuyen="fade:0.5",
          spec="lines of villagers and soldiers carry baskets of rice on shoulder poles up into the hills; boats piled with rice sacks row away upriver; empty villages with closed doors are left behind in the morning mist",
          end="a long line of people with baskets climbing into misty hills"),
        C("C", "tu", 0.4, 9.2, "Đánh nhàn / mà vác gạo / mỏi cả vai. / Chắc nhàn là / nhàn ở trận, / còn ở bếp thì không.",
          "medium shot of Anh Tư carrying two heavy rice baskets on a shoulder pole beside Mít, he stops, puffs and whispers to Mít; only Anh Tư speaks",
          end="Anh Tư rubbing his shoulder, the baskets on the ground"),
        C("D", "cai", 0.4, 9.2, "Nhàn hay không / là do từng đứa. / Giữ sức, nghe lệnh, / đừng tự ý xông lên… / thì trận nào cũng nhàn.",
          "the squad leader by the torch speaks firmly toward Anh Tư out of frame, then looks out at the dark river; Anh Tư is out of frame", chuyen="fadeblack:0.5",
          end="the squad leader looking at the dark river"),
        C("D", "tu", 1.4, 9.3, "Mấy tháng sau, / sông Bạch Đằng / thành rừng cọc. / Hóa ra ông ấy / nói đúng thật… / còn em thì vẫn mỏi.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot on the bank, looking at the camera, faint smile",
          spec="0-1.4s the drone rises off the misty landing and for a moment the river ahead seems filled with rows of dark stake logs in the moonlight, then it settles back on Anh Tư",
          end="Anh Tư on the bank, the dark river behind"),
    ],
    mach=["**Trò cười:** Anh Tư tự trêu mình: \"lần ba chắc cũng chạy, tao tập chạy nhiều hơn tập giáo\"; nghe \"đánh nhàn\" thì thấy chân khỏe hẳn, xin đứng hàng đầu; vác gạo mỏi vai: \"nhàn ở trận, còn ở bếp thì không\". Không đùa về Hưng Đạo vương.",
          "**Cảnh hoành tráng:** doanh trại hàng nghìn người lúc hoàng hôn (clip 1); đẩy máy vào sảnh nghị việc (clip 4); cả nước giấu lương, bỏ trống làng (clip 7).",
          "**Mỗi clip một người nói**; vua và Hưng Đạo vương chỉ thấy từ xa, từ phía sau, không mấp máy môi (người dẫn kể lại lời)."],
    lich_su=["**✱ Sử chép (A, đối chiếu nguyên văn trước khi quay):** cuối năm 1287, vua Trần Nhân Tông hỏi Hưng Đạo vương về thế giặc; Hưng Đạo vương đáp năm nay đánh giặc nhàn, vì quân ta quen việc chiến trận, còn giặc đi xa mỏi mệt (*Đại Việt sử ký toàn thư*; sách giáo khoa Lịch sử 7 có dẫn câu này).",
             "**Sử chép (A):** lần thứ ba quân dân nhà Trần lại giấu lương, bỏ trống kinh thành và làng mạc.",
             "**Hư cấu:** Anh Tư, Mít, cai đội, lời thoại, cảnh Anh Tư gác cửa sảnh."],
    dang=dict(tieu_de="Năm nay đánh giặc nhàn", icon="⚔️", tag_tt="#tranhungdao",
              hook_alt=["POV: Bạn gác cửa / lúc vua hỏi Hưng Đạo vương", "POV: Tập chạy / còn nhiều hơn tập giáo"],
              mo_ta="Cuối năm 1287, quân Nguyên chuẩn bị sang lần thứ ba. Vua hỏi thế giặc ra sao, Hưng Đạo vương đáp: năm nay đánh giặc nhàn ⚔️ Còn Anh Tư đứng gác cửa nghe trộm, thấy chân tự nhiên khỏe hẳn 😅",
              hoi="Theo bạn, vì sao Hưng Đạo vương dám nói \"năm nay đánh giặc nhàn\"?",
              ghim="Mấy tháng sau câu nói này là trận Bạch Đằng 1288. Xem đủ 10 tập ở danh sách phát nhé 👇",
              tra_loi=["(Về câu nói) \"Theo Toàn thư, Hưng Đạo vương đáp vua: năm nay đánh giặc nhàn, vì quân ta đã quen trận, còn giặc đi xa mỏi mệt.\"",
                       "(Về thời điểm) \"Câu này nói cuối năm 1287, ngay trước khi quân Nguyên sang lần thứ ba.\"",
                       "(Về Anh Tư) \"Anh Tư và lời thoại là hư cấu; câu của Hưng Đạo vương là sử chép.\""],
              nguon="Đại Việt sử ký toàn thư", the="năm nay đánh giặc nhàn, trần hưng đạo, trần nhân tông, 1287",
              fb="Giặc sắp sang lần ba, vua hỏi thế giặc ra sao. Hưng Đạo vương đáp gọn: năm nay đánh giặc nhàn 😎\n\nTui đứng gác cửa nghe được, tự nhiên thấy chân khỏe hẳn… cho đến lúc bị giao vác gạo 😅"),
)

# ───────────────────────── NT02 · Thuyền lương không đến ─────────────────────────
EPS[2] = dict(
    so="02", base="bd1288-nt02-thuyen-luong", title="Thuyền lương không đến",
    era="early 1288, during the third Yuan invasion, near the Yuan camp at Vạn Kiếp",
    hook="POV: Bạn đi trinh sát / nhưng chỉ được giao / đếm khói bếp",
    dat_xem="đăng sau tập 4 (Vân Đồn) · cảnh hoành tráng ở clip 1, 4, 6, 9.",
    scenes={
        "V": S("Trại Nguyên ở Vạn Kiếp",
               "SCENE V (keep IDENTICAL in every clip of this scene): a large Yuan army camp on low hills by a wide river at "
               "Vạn Kiếp, long wooden palisades, rows of grey felt-and-wood tents, cooking fires with thin smoke, tired Yuan "
               "soldiers in dusty lamellar armor; seen from a distance across the river.",
               "Epic cinematic wide shot of a large army camp on low hills by a wide river, long wooden palisades, rows of "
               "grey tents, cooking fires with thin smoke, soldiers in dusty lamellar armor",
               f"distant camp noise, wind, river, {EPIC} low and uneasy"),
        "H": S("Bụi rậm trên đồi trinh sát",
               "SCENE H (keep IDENTICAL in every clip of this scene): a hidden spot in thick bushes on a hill across the "
               f"river from the Yuan camp; Anh Tư lies flat with {MIT}, both with leaves tucked into their tunics; the squad "
               "leader crouches beside them at first; far below across the river, the camp and its cooking smoke.",
               "Cinematic shot from thick bushes on a hilltop, {FACE}, lying flat with leaves tucked into his tunic beside a "
               "thin young soldier, a gruff squad leader crouching beside them, far below across a wide river a large army "
               "camp with thin cooking smoke",
               "wind in leaves, insects, whispers"),
        "B": S("Bến của trại Nguyên",
               "SCENE B (keep IDENTICAL in every clip of this scene): the camp's river landing at Vạn Kiếp, a few empty supply "
               "boats, Yuan soldiers standing on the bank shading their eyes and looking downstream toward the sea; the river "
               "empty to the horizon.",
               "Epic cinematic shot of a river landing by an army camp, a few empty supply boats, soldiers in lamellar armor "
               "on the bank shading their eyes and looking downstream, the river empty to the horizon",
               f"water, wind, gulls, silence, a lonely line of {EPIC}"),
    },
    clips=[
        C("V", "narr", 0.8, 9.2, "Đầu năm 1288, / Thoát Hoan đóng quân / ở Vạn Kiếp, / chờ thuyền lương từ biển.",
          "grand aerial move, see the spectacle below", label="Vạn Kiếp · đầu năm 1288",
          spec="0-4s the drone flies low over the wide river at dawn; 4-10s it rises to reveal the huge Yuan camp spread over the low hills, palisades, tents and hundreds of cooking fires, soldiers drilling, horses in pens",
          end="aerial of the camp on the hills by the river"),
        C("H", "cai", 0.4, 9.2, "Nằm đây, đếm khói bếp. / Khói nhiều là có gạo, / khói ít là đói. / Về báo / cho tao từng ngày.",
          "the squad leader crouching in the bushes points down at the camp across the river and gives the order in a whisper; Anh Tư is out of frame",
          end="the squad leader pointing at the far camp"),
        C("H", "tu", 0.4, 9.2, "Người ta đi trinh sát / đếm quân, đếm ngựa… / còn tao / đếm khói bếp. / Nghề này / hít khói cũng no.",
          "medium shot of Anh Tư lying in the bushes, whispering to Mít beside him, sniffing the air dramatically; Mít shakes his head with a smile; only Anh Tư speaks",
          end="Anh Tư sniffing the air"),
        C("B", "narr", 0.8, 9.2, "Ngày nào / lính Nguyên cũng ra bến / ngóng về phía biển. / Nhưng đoàn thuyền lương / đã bị chặn ở Vân Đồn.",
          "long lens then low along the bank, see the spectacle below", chuyen="fade:0.5",
          spec="day after day in quick dissolves: the same group of Yuan soldiers stands at the landing at sunrise, at noon, at sunset, shading their eyes toward the empty river; the empty supply boats rock; the river stays empty to the horizon",
          end="the soldiers at sunset looking at the empty river"),
        C("H", "tu", 0.4, 9.2, "Hôm nay / khói bếp / chỉ còn vài sợi. / Tao đói / thì quen rồi… / bên đó chắc chưa quen.",
          "close-up of Anh Tư in the bushes, looking at the thin smoke across the river, serious for a moment, whispering to Mít; only Anh Tư speaks",
          end="Anh Tư looking at the thin smoke"),
        C("V", "narr", 0.8, 9.2, "Quân Nguyên / phải chia nhau / đi kiếm lương… / nhưng làng mạc / đã bỏ trống từ trước.",
          "handheld following a group, see the spectacle below",
          spec="a group of Yuan soldiers walks into an empty Vietnamese village, opens doors of empty houses, lifts the lids of empty rice jars, finds empty granaries; a dog barks far away; they stand silent in the empty yard",
          end="tired Yuan soldiers standing in an empty village yard"),
        C("H", "tu", 0.4, 9.2, "Mày nhìn kìa, / ông lính già / ngồi nhìn nồi không. / Giặc thì giặc… / đói thì ai cũng như nhau.",
          "Anh Tư points discreetly across the river and whispers to Mít, without smiling; far away an old Yuan soldier sits by an empty pot; only Anh Tư speaks",
          end="Anh Tư and Mít watching quietly"),
        C("H", "cai", 0.4, 9.2, "Thương thì thương, / nhưng việc là việc. / Đói thì nó rút. / Rút thì / ra sông Bạch Đằng, / đúng chỗ mình chờ.",
          "the squad leader puts a hand on the shoulder of Anh Tư out of frame and speaks low and firm, then looks toward the sea; Anh Tư is out of frame",
          end="the squad leader looking toward the sea"),
        C("V", "narr", 0.8, 9.2, "Đến tháng ba, / đói, ốm, / bị đánh tiêu hao, / Thoát Hoan quyết định / rút quân về nước.",
          "wide aerial, see the spectacle below", chuyen="fade:0.5",
          spec="the camp begins to break: tents come down, carts are loaded with almost nothing, long lines of tired soldiers start to form on the river road; the cooking fires go out one by one",
          end="the camp half dismantled, the cooking fires out"),
        C("H", "tu", 0.4, 9.2, "Khói bếp tắt rồi. / Tao về báo: / giặc sắp rút. / Còn tao / về ăn cơm đã, / đếm khói đói cả bụng.",
          "medium shot: Anh Tư crawls backward out of the bushes with Mít, rubbing his stomach, and whispers to him with a mild smile; only Anh Tư speaks", chuyen="fadeblack:0.5",
          end="Anh Tư and Mít crawling away through the bushes"),
    ],
    mach=["**Trò cười:** Anh Tư đi trinh sát mà chỉ được giao \"đếm khói bếp\"; \"nghề này hít khói cũng no\"; kết \"đếm khói đói cả bụng\". Lính Nguyên đói được dựng thông cảm (\"giặc thì giặc, đói thì ai cũng như nhau\"), không bêu riếu.",
          "**Cảnh hoành tráng:** trại Nguyên trên đồi Vạn Kiếp (clip 1); lính ngóng thuyền lương ngày này qua ngày khác (clip 4); làng bỏ trống (clip 6); trại dỡ dần, bếp tắt (clip 9).",
          "**Nối loạt:** kể từ phía bên kia chuyện tập 4 (Vân Đồn chặn đoàn thuyền lương) và tập 5 (vườn không nhà trống)."],
    lich_su=["**Sử chép (A):** đầu năm 1288 Thoát Hoan đóng quân ở Vạn Kiếp; đoàn thuyền lương của Trương Văn Hổ bị Trần Khánh Dư đánh ở Vân Đồn; quân Nguyên thiếu lương, đói, ốm, bị đánh tiêu hao, tháng 3/1288 quyết định rút (*Toàn thư*, *Nguyên sử*).",
             "**Hư cấu:** việc \"đếm khói bếp\", Anh Tư, Mít, cai đội, ông lính già, lời thoại."],
    dang=dict(tieu_de="Thuyền lương không đến", icon="🍚", tag_tt="#vankiep",
              hook_alt=["POV: Đi trinh sát / mà chỉ được giao đếm khói bếp", "POV: Giặc ngóng thuyền lương / ngày này qua ngày khác"],
              mo_ta="Đầu năm 1288, quân Nguyên ở Vạn Kiếp ngày nào cũng ra bến ngóng thuyền lương… nhưng thuyền đã bị chặn ở Vân Đồn 🍚 Anh Tư được giao trinh sát: nằm trên đồi đếm khói bếp bên kia sông.",
              hoi="Theo bạn, vì sao thiếu lương lại làm cả đạo quân lớn phải rút?",
              ghim="Khói bếp tắt là giặc sắp rút… và đường rút ra sông Bạch Đằng. Xem tập 7, 8 nhé 👇",
              tra_loi=["(Về lương) \"Đoàn thuyền lương của Trương Văn Hổ bị Trần Khánh Dư đánh ở Vân Đồn, nên quân Nguyên ở Vạn Kiếp thiếu lương.\"",
                       "(Về việc rút) \"Tháng 3/1288, đói, ốm, bị đánh tiêu hao, Thoát Hoan quyết định rút: thủy quân theo sông Bạch Đằng, bộ binh theo Lạng Sơn.\"",
                       "(Về Anh Tư) \"Chuyện đếm khói bếp là hư cấu cho vui.\""],
              nguon="Đại Việt sử ký toàn thư, Nguyên sử", the="vạn kiếp 1288, thoát hoan, thuyền lương, vân đồn, trương văn hổ",
              fb="Đi trinh sát tưởng oai lắm, ai ngờ tui được giao… đếm khói bếp bên trại giặc 😅\n\nNgày nào lính Nguyên cũng ra bến ngóng thuyền lương, mà thuyền đã bị chặn ở Vân Đồn rồi 🍚"),
)

# ───────────────────────── NT03 · Đêm quấy trại giặc ─────────────────────────
EPS[3] = dict(
    so="03", base="bd1288-nt03-dem-quay-trai", title="Đêm quấy trại giặc",
    era="February–March 1288, nights around the Yuan camp at Vạn Kiếp",
    hook="POV: Bạn được giao / gõ trống cả đêm / cho giặc mất ngủ",
    dat_xem="đăng sau tập 5 · cảnh hoành tráng ở clip 1, 4, 6, 8; giao tranh thực tế ở clip 6.",
    scenes={
        "K": S("Chỗ nấp trong rừng đêm",
               "SCENE K (keep IDENTICAL in every clip of this scene): night at the edge of a forest across a field from the "
               "Yuan camp, a big war drum about 1.2 m across half hidden behind bushes, Trần soldiers crouching in the dark; "
               f"the squad leader beside the drum; Anh Tư with drumsticks next to {MIT}; far away, the camp's torches.",
               "Cinematic night shot at the edge of a dark forest, a big war drum half hidden behind bushes, soldiers "
               "crouching, a gruff squad leader beside the drum, {FACE}, holding drumsticks next to a thin young soldier, far "
               "away across a field the torches of an army camp",
               "night insects, a distant camp, wind in the trees"),
        "V": S("Hàng rào trại Nguyên ban đêm",
               "SCENE V (keep IDENTICAL in every clip of this scene): night at the long wooden palisade of the Yuan camp at "
               "Vạn Kiếp, torches flaring, Yuan soldiers in lamellar armor rushing to the wall with spears and bows, peering "
               "into the dark field; a river landing with tied supply boats at one end.",
               "Epic cinematic night shot of a long wooden palisade of an army camp, torches flaring, soldiers in lamellar "
               "armor rushing to the wall and peering into the dark, a river landing with tied boats at one end",
               f"booming distant drums, shouts, torches crackling, {EPIC} tense"),
        "W": S("Bình minh sau đêm trắng",
               "SCENE W: grey dawn over the field between the forest and the Yuan camp, mist, the palisade far away with "
               "exhausted Yuan sentries leaning on spears; at the forest edge, Anh Tư sits by the big drum, Mít asleep on it.",
               "Cinematic grey dawn over a misty field, a far palisade with exhausted sentries leaning on spears, {FACE}, "
               "sitting by a big war drum at the forest edge, a thin young soldier asleep with his head on the drum",
               f"dawn birds, a rooster far away, the bamboo flute motif of {EPIC}"),
    },
    clips=[
        C("V", "narr", 0.8, 9.2, "Ở Vạn Kiếp, / quân Trần không đánh lớn. / Đêm đêm / đánh nhỏ, đánh nhanh, / rồi rút, / làm giặc không yên.",
          "grand night aerial, see the spectacle below", label="Vạn Kiếp · tháng 2/1288",
          spec="0-5s a high night aerial over the dark land: the Yuan camp is a ring of torches by the river; 5-10s small dark shapes of Trần squads move silently through the fields around it like shadows, then vanish into the forest",
          end="the ring of torches in the dark, the forest black around it"),
        C("K", "cai", 0.4, 9.2, "Đêm nay / mày gõ trống. / Gõ một hồi rồi nghỉ, / nghỉ một hồi lại gõ. / Đừng để nó ngủ.",
          "the squad leader crouching by the drum hands two drumsticks toward Anh Tư out of frame and whispers the order; Anh Tư is out of frame",
          end="the squad leader holding out the drumsticks"),
        C("K", "tu", 0.4, 9.2, "Gõ trống cả đêm / cho giặc mất ngủ… / mà cái trống / ngay cạnh tai tao. / Ai mất ngủ trước / còn chưa biết.",
          "medium shot of Anh Tư holding the drumsticks, whispering to Mít, pointing at his own ear and then at the huge drum; Mít covers his ears; only Anh Tư speaks",
          end="Anh Tư raising the drumsticks"),
        C("V", "narr", 0.8, 9.2, "Trống nổi / bốn phía. / Lính Nguyên / chạy ra hàng rào, / thức trắng / chờ một trận không đến.",
          "wide then along the palisade, see the spectacle below", chuyen="fade:0.3",
          spec="drums boom from the dark forest on all sides; inside the camp torches flare up, Yuan soldiers rush from tents half-dressed to the palisade with spears and bows and peer into the black field; nothing comes; the drums stop, then start again from another side",
          end="Yuan soldiers lined along the palisade staring into the dark"),
        C("K", "tu", 0.4, 9.2, "Gõ xong / tao trốn vào bụi. / Bên kia / đuốc sáng rực. / Tới công chuyện… / nhưng là của bên đó.",
          "Anh Tư drums a few heavy beats, then dives behind the bushes with Mít and peeks at the far camp lit up with torches, whispering to Mít; only Anh Tư speaks",
          end="Anh Tư peeking from the bushes at the bright camp"),
        C("V", "narr", 0.8, 9.2, "Có đêm, / thuyền nhỏ lặng lẽ / áp sát bến giặc, / cắt dây neo, / đốt mấy đống cỏ khô, / rồi rút ngay.",
          "low handheld on the water, see the spectacle below", combat=True,
          spec="two small dark boats glide silently to the camp's landing; Trần soldiers cut the mooring ropes of the supply boats, which drift away; one soldier sets fire to a pile of dry hay on the bank, flames leap up; Yuan sentries shout and run down with spears, but the small boats are already rowing back into the dark; nobody is hurt",
          end="the burning hay pile on the empty bank, the small boats gone into the dark"),
        C("K", "cai", 0.4, 9.2, "Rút ngay! / Không ai ở lại xem! / Đánh xong là đi, / thằng nào tham / là thằng ấy ở lại.",
          "the squad leader waves his men back into the forest in a sharp whisper, pushing one soldier by the shoulder; Anh Tư is out of frame",
          end="the squad leader waving his men back into the forest"),
        C("W", "narr", 0.8, 9.2, "Ngày thì nắng gắt, / đêm thì trống / không cho ngủ. / Quân Nguyên / mỗi ngày một mỏi, / mỗi ngày một ốm.",
          "slow long lens across the misty field, see the spectacle below", chuyen="fade:0.5",
          spec="at grey dawn the sentries on the far palisade lean on their spears, eyes closing; one sits down against the wall; smoke from a few cooking fires is thin; the morning mist drifts over the field",
          end="exhausted sentries on the palisade at dawn"),
        C("W", "tu", 0.4, 9.2, "Đánh kiểu này / giặc mỏi một, / tao mỏi hai. / Thằng Mít bên cạnh / ngủ gục trên trống rồi.",
          "medium shot of Anh Tư with red sleepy eyes yawning, then pointing at Mít asleep with his head on the drum, whispering; only Anh Tư speaks",
          end="Anh Tư yawning beside the sleeping Mít"),
        C("W", "tu", 1.4, 9.3, "Một tháng / gõ trống thâu đêm. / Đến trận Bạch Đằng / đứng ngâm nước cả ngày, / em vẫn tỉnh như sáo.",
          "drone glide and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot by the drum, looking at the camera, faint smile", chuyen="fadeblack:0.5",
          spec="0-1.4s the drone glides low over the misty field from the camp to the forest edge and settles on Anh Tư by the drum",
          end="Anh Tư by the drum in the dawn mist"),
    ],
    mach=["**Trò cười:** gõ trống cho giặc mất ngủ, mà trống ngay cạnh tai mình; \"tới công chuyện, nhưng là của bên đó\"; \"giặc mỏi một, tao mỏi hai\"; Mít ngủ gục trên trống; kết nối tập 8 \"đứng ngâm nước cả ngày vẫn tỉnh như sáo\".",
          "**Cảnh hoành tráng:** vòng đuốc trại giặc giữa đêm (clip 1); trống bốn phía, giặc thức trắng ở hàng rào (clip 4); thuyền nhỏ cắt dây neo, đốt cỏ khô (clip 6, giao tranh thực tế, không ai bị thương).",
          "**Tôn trọng:** lính Nguyên chỉ là những người mệt mỏi."],
    lich_su=["**Sử chép (A):** đầu năm 1288 quân Nguyên ở Vạn Kiếp bị đánh tiêu hao, đói, ốm, đến tháng 3 phải rút.",
             "**Dựng lại:** đánh nhỏ ban đêm, gõ trống, cắt dây thuyền, đốt cỏ là cách đánh tiêu hao được dựng lại, không khẳng định một trận cụ thể.",
             "**Hư cấu:** Anh Tư, Mít, cai đội, lời thoại."],
    dang=dict(tieu_de="Đêm quấy trại giặc", icon="🥁", tag_tt="#vankiep",
              hook_alt=["POV: Gõ trống cho giặc mất ngủ / mà trống cạnh tai mình", "POV: Giặc mỏi một / mình mỏi hai"],
              mo_ta="Ở Vạn Kiếp đầu năm 1288, quân Trần không đánh lớn: đêm đêm đánh nhỏ, đánh nhanh, rồi rút 🥁 Anh Tư được giao gõ trống cả đêm cho giặc mất ngủ… mà cái trống lại ngay cạnh tai mình.",
              hoi="Theo bạn, đánh nhỏ mà đánh mãi thì có hơn một trận đánh lớn không?",
              ghim="Đánh tiêu hao mỗi đêm là để chuẩn bị cho trận Bạch Đằng. Xem tập 8 nhé 👇",
              tra_loi=["(Về cách đánh) \"Quân Trần đánh tiêu hao quân Nguyên ở Vạn Kiếp, khiến giặc đói, ốm, mỏi mệt, đến tháng 3/1288 phải rút.\"",
                       "(Về chi tiết) \"Gõ trống, cắt dây thuyền là cảnh dựng lại cách đánh tiêu hao, không phải một trận cụ thể có ghi trong sử.\""],
              nguon="Đại Việt sử ký toàn thư", the="đánh tiêu hao, vạn kiếp 1288, đánh đêm, trống trận",
              fb="Tui được giao gõ trống cả đêm cho giặc mất ngủ 🥁 Mà cái trống ngay cạnh tai tui… ai mất ngủ trước còn chưa biết 😅"),
)

# ───────────────────────── NT04 · Ông lão chài và con nước ─────────────────────────
EPS[4] = dict(
    so="04", base="bd1288-nt04-ong-lao-chai", title="Ông lão chài và con nước",
    era="March 1288, the days before the battle of Bạch Đằng",
    hook="POV: Trước trận Bạch Đằng / bạn được gửi đi / học xem con nước",
    dat_xem="đăng sau tập 7, trước tập 8 · chuyện tưởng tượng (gắn nhãn) · cảnh hoành tráng ở clip 4, 7, 10.",
    scenes={
        "S": S("Lều chài bên sông lúc chiều",
               "SCENE S (keep IDENTICAL in every clip of this scene): late afternoon on the bank of the Bạch Đằng river "
               "between limestone karsts, a small stilt hut of a fisherman, fishing nets drying on bamboo poles, a small "
               "wooden boat pulled up on the mud; the old fisherman, a lean man in his 70s with a white goatee, brown "
               "clothes and a conical hat, sits mending a net; Anh Tư sits on a low stool opposite him.",
               "Cinematic late afternoon shot on a river bank between limestone karsts, a small stilt hut, fishing nets "
               "drying on bamboo poles, a small boat on the mud, a lean old fisherman with a white goatee and a conical hat "
               "mending a net, {FACE}, sitting on a low stool opposite him",
               f"water lapping, a net rustling, birds, {EPIC} soft and warm"),
        "N": S("Đêm trăng trên thuyền nhỏ",
               "SCENE N (keep IDENTICAL in every clip of this scene): a full-moon night on the wide Bạch Đằng river, a small "
               "wooden boat on silver water near a mud flat; a row of thin bamboo marker sticks stands in the shallows; the "
               "old fisherman sits at the stern with a paddle; Anh Tư sits in the bow.",
               "Cinematic full-moon night on a wide silver river, a small wooden boat near a mud flat, a row of thin bamboo "
               "marker sticks in the shallows, a lean old fisherman at the stern with a paddle, {FACE}, sitting in the bow",
               f"gentle water, night insects, a paddle dripping, the bamboo flute motif of {EPIC}"),
        "T": S("Rạng sáng nước rút",
               "SCENE T (keep IDENTICAL in every clip of this scene): dawn on the same mud flat, pink sky behind the karsts, "
               "the tide falling, the row of bamboo marker sticks appearing one by one from the water; the old fisherman and "
               "Anh Tư stand barefoot on the wet mud.",
               "Cinematic dawn shot of a wide mud flat by a river, pink sky behind limestone karsts, a row of thin bamboo "
               "marker sticks rising out of the falling tide, a lean old fisherman, {FACE}, standing barefoot on the wet mud",
               "draining water, dawn birds, crabs clicking"),
    },
    clips=[
        C("S", "narr", 0.8, 9.2, "Trước trận Bạch Đằng, / Anh Tư được gửi / đến một ông lão chài / để học xem con nước.",
          "slow crane down from the karsts to the hut", label="Sông Bạch Đằng · tháng 3/1288 · chuyện tưởng tượng",
          end="the old fisherman mending his net, Anh Tư arriving"),
        C("S", "lao", 0.4, 9.2, "Con nước / không ở trong sách. / Nó ở bọt nước, / ở con cua, / ở mặt trăng. / Ngồi xuống.",
          "medium shot of the old fisherman mending his net, he speaks without looking up, then points with his chin at the stool; Anh Tư is out of frame",
          end="the old fisherman pointing at the stool"),
        C("S", "tu", 0.4, 9.2, "Dạ… / con cua thì con biết. / Con biết nó ngon. / Còn nó báo nước / thì con chưa biết ạ.",
          "medium shot of Anh Tư sitting down politely on the stool, scratching his head, a mild smile; only Anh Tư speaks",
          end="Anh Tư on the stool, attentive"),
        C("N", "narr", 0.8, 9.2, "Đêm rằm, / trăng tròn, / nước lên cao nhất. / Ông lão chỉ: / nước lên đến đâu, / cắm cọc tre đánh dấu.",
          "grand moonlit aerial then low on the water, see the spectacle below", chuyen="fade:0.5",
          spec="0-4s a high aerial of the silver river between dark karsts under a full moon, the tiny boat alone on it; 4-10s low on the water, the tide flows in fast over the mud flat, the old fisherman pushes a thin bamboo stick into the mud at the water's edge, then another further up as the water rises",
          end="the row of bamboo sticks in the rising silver water"),
        C("N", "lao", 0.4, 9.2, "Trăng tròn thì nước lớn. / Trăng khuyết / thì nước ròng. / Nhớ lấy, / sai một canh / là hỏng việc.",
          "the old fisherman at the stern points up at the full moon, then down at the water, calm and slow; Anh Tư is out of frame",
          end="the old fisherman pointing at the moon"),
        C("N", "tu", 0.4, 9.2, "Nhìn trăng mà đoán nước… / ở quê con nhìn trăng / chỉ để đoán / mai có được / ăn bánh không.",
          "medium shot of Anh Tư in the bow looking up at the moon, then back at the old man, mild smile; only Anh Tư speaks",
          end="Anh Tư looking up at the moon"),
        C("T", "narr", 0.8, 9.2, "Rạng sáng, nước rút. / Từng cọc tre / lần lượt nhô lên. / Ông lão đếm / như đếm nhịp thở / của sông.",
          "wide then low, see the spectacle below", chuyen="fade:0.5",
          spec="at dawn the tide drains away across the wide mud flat; the bamboo marker sticks appear out of the water one after another in a long row; the old fisherman touches each stick as it appears, counting under his breath; behind them the pink sky and the karsts",
          end="the full row of bamboo sticks standing on the wet mud"),
        C("T", "lao", 0.4, 9.2, "Từ lúc nước đầy / đến lúc cạn, / chừng hai canh giờ. / Ai nhớ được / thì sông giúp người ấy.",
          "the old fisherman stands on the mud and speaks slowly toward Anh Tư out of frame, sweeping his hand along the row of sticks; Anh Tư is out of frame",
          end="the old fisherman beside the row of sticks"),
        C("T", "tu", 0.4, 9.2, "Hai canh giờ… / con nhớ không nổi. / Con buộc vải đỏ / vào đầu gối, / nước đến gối / là con hô.",
          "medium shot of Anh Tư tying a thin red cloth band around his knee, then showing it proudly to the old man; mild smile; only Anh Tư speaks",
          end="Anh Tư showing the red band on his knee"),
        C("S", "tu", 1.4, 9.3, "Mấy hôm sau, / cả trận Bạch Đằng / đánh đúng con nước. / Còn em / có thêm một ông thầy / không thu học phí.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot by the hut at sunset, looking at the camera, faint warm smile", chuyen="fadeblack:0.5",
          spec="0-1.4s the drone rises from the hut and reveals the whole Bạch Đằng river glowing at sunset between the karsts, then settles back on Anh Tư beside the old fisherman",
          end="Anh Tư and the old fisherman by the hut at sunset"),
    ],
    mach=["**Chuyện tưởng tượng (gắn nhãn ngay clip 1):** Anh Tư học xem con nước với một ông lão chài; đây là nơi Anh Tư nghĩ ra cách buộc vải đỏ vào đầu gối làm \"cây thước đo nước\" ở tập 8.",
          "**Trò cười:** cua thì biết ngon chứ chưa biết báo nước; nhìn trăng ở quê chỉ để đoán mai có bánh không; nhớ không nổi hai canh giờ thì buộc vải đỏ vào gối; kết: \"có thêm một ông thầy không thu học phí\". Đùa với chính mình, ông lão được kính trọng.",
          "**Cảnh hoành tráng:** sông Bạch Đằng đêm rằm từ trên cao (clip 4); nước rút, hàng cọc tre nhô lên lúc bình minh (clip 7); hoàng hôn cả khúc sông (clip 10)."],
    lich_su=["**Sử chép (A):** quân Trần tính đúng con nước để đánh trận Bạch Đằng năm 1288 (triều lên nhử giặc vào, triều rút thuyền mắc cọc).",
             "**Hư cấu:** ông lão chài, bài học xem trăng, cọc tre đánh dấu, \"hai canh giờ\", Anh Tư, lời thoại. Video ghi nhãn \"chuyện tưởng tượng\"."],
    dang=dict(tieu_de="Ông lão chài và con nước", icon="🌕", tag_tt="#connuoc",
              hook_alt=["POV: Thầy dạy bạn / xem nước bằng mặt trăng", "POV: Nguồn gốc / cây thước đo nước"],
              mo_ta="Trước trận Bạch Đằng, Anh Tư được gửi đến học xem con nước với một ông lão chài 🌕 Trăng tròn thì nước lớn, trăng khuyết thì nước ròng… còn Anh Tư nhớ không nổi, bèn buộc vải đỏ vào đầu gối. (Chuyện tưởng tượng.)",
              hoi="Ở quê bạn, các cụ xem con nước bằng cách nào?",
              ghim="Dải vải đỏ trên đầu gối Anh Tư ở tập 8 là từ đây mà ra 😄 Xem tập 8 nhé 👇",
              tra_loi=["(Về chuyện thật hay không) \"Ông lão chài là chuyện tưởng tượng; còn việc quân Trần tính đúng con nước để đánh Bạch Đằng là sử chép.\"",
                       "(Về con nước) \"Thủy triều ở cửa sông lên xuống theo tuần trăng; trận Bạch Đằng 1288 đánh đúng lúc triều rút.\""],
              nguon="Đại Việt sử ký toàn thư; phần ông lão chài là tưởng tượng", the="con nước, thủy triều bạch đằng, ông lão chài, trăng rằm",
              fb="Trước trận Bạch Đằng tui được gửi đi học xem con nước với một ông lão chài 🌕\n\nÔng bảo con nước ở bọt nước, ở con cua, ở mặt trăng… còn tui chỉ biết con cua thì ngon 😅 (chuyện tưởng tượng nha cả nhà)"),
)

# ───────────────────────── NT05 · Dân làng chở cọc ─────────────────────────
EPS[5] = dict(
    so="05", base="bd1288-nt05-dan-lang-cho-coc", title="Dân làng chở cọc",
    era="March 1288, a village on the Bạch Đằng river before the battle",
    hook="POV: Bạn về làng / mượn con trâu / và bị sai cả ngày",
    dat_xem="đăng sau tập 6 · chuyện tưởng tượng (gắn nhãn) · cảnh hoành tráng ở clip 1, 4, 8.",
    scenes={
        "L": S("Làng ven sông",
               "SCENE L (keep IDENTICAL in every clip of this scene): a village on the bank of the Bạch Đằng river under a "
               "huge banyan tree, thatched houses, villagers cutting and trimming big tree trunks with axes, women cooking "
               "rice in big pots in a yard, a water buffalo tied to the banyan; the old village woman, a small woman in her "
               "60s in a brown blouse with a black headscarf, stands in the yard with her hands on her hips.",
               "Cinematic shot of a riverside village under a huge banyan tree, thatched houses, villagers trimming big tree "
               "trunks with axes, women cooking rice in big pots, a water buffalo tied to the banyan, a small bossy old woman "
               "in a brown blouse and black headscarf with her hands on her hips, {FACE}, standing in front of her",
               f"axes on wood, chickens, voices, a buffalo lowing, {EPIC} warm"),
        "R": S("Bè gỗ trên sông",
               "SCENE R (keep IDENTICAL in every clip of this scene): the wide Bạch Đằng river between karsts, villagers on "
               "bamboo rafts push long tree trunks tied together into a log raft, water buffaloes on the bank drag more "
               "trunks down to the water; Anh Tư stands waist-deep pushing a log.",
               "Epic cinematic shot of a wide river between limestone karsts, villagers on bamboo rafts pushing big tree "
               "trunks tied together into a log raft, water buffaloes dragging trunks down the bank, {FACE}, waist-deep in "
               "the water pushing a log",
               f"splashing, ropes creaking, buffaloes, villagers calling, {EPIC} building"),
        "K": S("Sân nhà bà cụ buổi tối",
               "SCENE K (keep IDENTICAL in every clip of this scene): evening in the old woman's small yard, an oil lamp on a "
               "low bamboo table with a big bowl of rice, vegetables and fish; three empty bowls set aside at the end of the "
               "table; Anh Tư sits on a low stool, the old woman opposite him.",
               "Cinematic evening shot of a small village yard, an oil lamp on a low bamboo table with rice, vegetables and "
               "fish, three empty bowls set aside, a small old woman in a brown blouse, {FACE}, sitting on a low stool "
               "opposite her",
               "crickets, a soft lamp flame, quiet"),
    },
    clips=[
        C("L", "narr", 0.8, 9.2, "Trước trận Bạch Đằng, / không chỉ quân lính. / Dân làng ven sông / cũng chặt gỗ, / chở cọc, nấu cơm.",
          "grand crane over the village, see the spectacle below", label="Làng ven sông Bạch Đằng · 1288 · chuyện tưởng tượng",
          spec="0-4s close on an axe biting into a thick tree trunk, chips flying past the lens; 4-10s the camera cranes up over the banyan to reveal the whole village at work: men trimming trunks, women at big steaming pots, buffaloes dragging logs toward the river, the karsts behind",
          end="high shot of the busy village by the river"),
        C("L", "tu", 0.4, 9.2, "Em về làng / mượn con trâu kéo gỗ… / chưa mượn được trâu, / đã bị bà cụ giao / ba việc rồi.",
          "medium shot of Anh Tư in the yard, already holding two water buckets on a shoulder pole, speaking to the camera with a mild helpless smile; only Anh Tư speaks",
          end="Anh Tư with the buckets, the buffalo behind"),
        C("L", "ba", 0.4, 9.2, "Gánh nước, / bổ củi, / trông nồi cơm. / Xong thì dắt trâu đi. / Quân thì quân, / ăn no mới đánh được.",
          "the old woman counts on her fingers and speaks briskly toward Anh Tư out of frame, then points at the wood pile; Anh Tư is out of frame",
          end="the old woman pointing at the wood pile"),
        C("R", "narr", 0.8, 9.2, "Từng bè gỗ / được thả trôi xuống / sông Bạch Đằng. / Trâu kéo, / người đẩy, / cả làng cùng làm.",
          "aerial along the river then low, see the spectacle below", chuyen="fade:0.5",
          spec="buffaloes strain on ropes and drag thick trunks down the muddy bank into the water; villagers tie them into long rafts and push them off with bamboo poles; a line of log rafts floats downstream between the karsts, a man standing on each for scale",
          end="a line of log rafts floating downstream"),
        C("R", "tu", 0.4, 9.2, "Em trượt chân / ngã ùm xuống sông. / Bà cụ không hỏi em… / bà hỏi / cây gỗ có sao không.",
          "Anh Tư, soaking wet, stands up in the waist-deep water next to the log and speaks to the camera with a mild smile; behind him on the bank the old woman checks the log; only Anh Tư speaks",
          end="Anh Tư soaking wet beside the log"),
        C("K", "ba", 0.4, 9.2, "Ăn đi cháu. / Nhà bà có ba đứa / đi đánh giặc rồi. / Cháu ăn / thay phần chúng nó.",
          "the old woman pushes the big bowl of rice toward Anh Tư out of frame, then glances at the three empty bowls at the end of the table, her voice softer; Anh Tư is out of frame", chuyen="fade:0.5",
          end="the old woman beside the three empty bowls"),
        C("K", "tu", 0.4, 9.2, "Bát cơm này / to hơn bát của cai đội. / Em ăn / mà thấy / mình nợ cả làng / một bữa cơm.",
          "medium shot of Anh Tư holding the big bowl with both hands, he looks at the three empty bowls and becomes quiet, then speaks softly; only Anh Tư speaks",
          end="Anh Tư holding the bowl, quiet"),
        C("R", "narr", 0.8, 9.2, "Đêm đêm, / thuyền dân chở gỗ / đến chỗ quân Trần / đóng cọc. / Không ai ghi tên họ / vào sử.",
          "night aerial, see the spectacle below",
          spec="a long line of small village boats, each with a small torch, carries logs downriver in the dark between black karsts; the torches reflect in the water like a chain of lights; on a far mud flat soldiers wait by torches to take the logs",
          end="the chain of torches on the dark river"),
        C("L", "ba", 0.4, 9.2, "Đây, dắt trâu đi. / Đánh xong thì nhớ / trả trâu cho bà… / trả cả người nữa. / Bà chờ cả hai.",
          "morning: the old woman unties the buffalo from the banyan and hands the rope toward Anh Tư out of frame, firm but with wet eyes; Anh Tư is out of frame", chuyen="fade:0.5",
          end="the old woman holding out the buffalo rope"),
        C("L", "tu", 1.4, 9.3, "Sử ghi tên tướng, / ghi tên trận. / Còn những bà cụ / nấu cơm cho quân… / em xin ghi vào đây.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot leading the buffalo out of the village, looking at the camera, calm and warm", chuyen="fadeblack:0.5",
          spec="0-1.4s the drone rises from the banyan, showing the village and the river with log rafts, then settles on Anh Tư leading the buffalo",
          end="Anh Tư leading the buffalo, the old woman small behind under the banyan"),
    ],
    mach=["**Chuyện tưởng tượng (gắn nhãn ngay clip 1):** dân làng ven sông góp sức chặt gỗ, chở cọc, nấu cơm; Anh Tư về mượn trâu, bị bà cụ sai cả ngày.",
          "**Trò cười:** chưa mượn được trâu đã bị giao ba việc; ngã ùm xuống sông, bà cụ không hỏi người mà hỏi cây gỗ; bát cơm to hơn bát của cai đội.",
          "**Lắng:** ba cái bát để không của ba người con đi đánh giặc; \"trả trâu, trả cả người, bà chờ cả hai\"; kết: \"sử ghi tên tướng… còn những bà cụ nấu cơm cho quân, em xin ghi vào đây\".",
          "**Cảnh hoành tráng:** cả làng làm việc dưới cây đa (clip 1); trâu kéo gỗ, bè gỗ trôi giữa núi đá (clip 4); chuỗi đuốc thuyền dân chở gỗ trong đêm (clip 8)."],
    lich_su=["**Sử chép (A):** quân Trần đóng cọc ở sông Bạch Đằng trước trận năm 1288.",
             "**Hư cấu:** việc dân một làng cụ thể chở gỗ, bà cụ, con trâu, Anh Tư, lời thoại. Video ghi nhãn \"chuyện tưởng tượng\"; không khẳng định cách đóng cọc hay số dân tham gia."],
    dang=dict(tieu_de="Dân làng chở cọc", icon="🐃", tag_tt="#quandan",
              hook_alt=["POV: Ngã xuống sông / bà cụ hỏi cây gỗ có sao không", "POV: Sử không ghi tên / những bà cụ nấu cơm cho quân"],
              mo_ta="Trước trận Bạch Đằng, không chỉ quân lính: dân làng ven sông cũng chặt gỗ, chở cọc, nấu cơm 🐃 Anh Tư về làng mượn con trâu, chưa mượn được đã bị bà cụ giao ba việc. (Chuyện tưởng tượng.)",
              hoi="Ông bà bạn có kể chuyện cả làng cùng góp sức thời chiến không?",
              ghim="Cây cọc ở tập 6, 8 có cả công sức của những người dân không ai ghi tên ❤️",
              tra_loi=["(Về chuyện thật hay không) \"Bà cụ và làng này là tưởng tượng; việc quân Trần đóng cọc ở Bạch Đằng là sử chép.\"",
                       "(Về dân góp sức) \"Sử không ghi tên từng người dân, nên tập này là cách mình nhớ đến họ.\""],
              nguon="Đại Việt sử ký toàn thư; phần làng và bà cụ là tưởng tượng", the="dân làng, bãi cọc bạch đằng, quân dân nhà trần, con trâu",
              fb="Tui về làng mượn con trâu kéo gỗ, chưa mượn được trâu đã bị bà cụ giao ba việc 😅\n\nNgã ùm xuống sông, bà không hỏi tui… bà hỏi cây gỗ có sao không 🐃 (chuyện tưởng tượng nha cả nhà)"),
)

# ───────────────────────── NT06 · Người chạy báo tin thắng ─────────────────────────
EPS[6] = dict(
    so="06", base="bd1288-nt06-chay-bao-tin", title="Người chạy báo tin thắng",
    era="the night and morning after the victory of Bạch Đằng, April 1288",
    hook="POV: Thắng trận rồi / bạn được giao / chạy đi báo tin",
    dat_xem="đăng sau tập 8 · chuyện tưởng tượng dựa trên chiến thắng có thật · cảnh hoành tráng ở clip 3, 5, 8, 10.",
    scenes={
        "E": S("Bờ Bạch Đằng tối sau trận",
               "SCENE E (keep IDENTICAL in every clip of this scene): evening after the battle on the bank of the Bạch Đằng "
               "river, the sky dark orange, stuck tilted junks among the stakes behind, soldiers resting; the squad leader "
               "stands on the bank; Anh Tư, muddy to the knees with red cloth bands on his knees, stands before him.",
               "Cinematic evening shot on a river bank after a battle, dark orange sky, big tilted wooden junks stuck among "
               "stake logs behind, soldiers resting, a gruff squad leader on the bank, {FACE}, muddy to the knees with red "
               "cloth bands on his knees, standing before him",
               f"calm water, tired voices, {EPIC} soft"),
        "D": S("Đường đê qua các làng",
               "SCENE D (keep IDENTICAL in every clip of this scene): a long earthen dike road across rice fields and past "
               "villages with bamboo hedges and village gates, night turning into dawn; Anh Tư runs along it with a small "
               "torch.",
               "Epic cinematic shot of a long earthen dike road across rice fields toward a village with a bamboo hedge and "
               "a village gate at dawn, {FACE}, running with a small torch",
               f"running feet, heavy breathing, dogs barking, roosters, {EPIC} rising"),
        "Q": S("Làng lánh nạn trên đồi",
               "SCENE Q (keep IDENTICAL in every clip of this scene): morning at a temporary hillside camp of villagers who "
               "fled the war, simple lean-to shelters, cooking fires, old men and women with baskets; an old man with a "
               "white beard and a walking stick stands at the front.",
               "Cinematic morning shot of a hillside refugee camp, simple lean-to shelters, cooking fires, old men and women "
               "with baskets, an old man with a white beard and a walking stick at the front, {FACE}, arriving out of breath",
               f"voices, cooking fires, birds, {EPIC} joyful"),
    },
    clips=[
        C("E", "cai", 0.4, 9.2, "Thằng Tư, / chạy về các làng / báo tin thắng trận. / Mày chân dài nhất đội, / đi ngay tối nay!",
          "the squad leader turns from the river and gives the order toward Anh Tư out of frame, pointing inland; Anh Tư is out of frame",
          label="Sông Bạch Đằng · tối 9/4/1288 · chuyện tưởng tượng",
          end="the squad leader pointing inland"),
        C("E", "tu", 0.4, 9.2, "Chân dài nhất đội à? / Chân em ngâm nước / từ sáng đến giờ / nhăn như quả táo. / Thôi, chạy thì chạy!",
          "medium shot of Anh Tư looking down at his wrinkled muddy legs, then shrugging to the camera and picking up a small torch; only Anh Tư speaks",
          end="Anh Tư lighting a small torch"),
        C("D", "narr", 0.8, 9.2, "Tin thắng trận / chạy theo bờ đê, / qua từng làng, / từng bến đò, / suốt đêm không nghỉ.",
          "grand aerial tracking shot, see the spectacle below", chuyen="fade:0.5",
          spec="a high aerial follows the single small torch running along the long dark dike across the rice fields; as it passes each village, lights come on one after another behind the bamboo hedges, a chain of lights spreading across the land toward the dawn",
          end="the chain of village lights across the dark land"),
        C("D", "tu", 0.4, 9.2, "Thắng rồi! / Bạch Đằng thắng rồi! / Thuyền giặc / mắc cọc cả sông! / Cho em / xin bát nước đã!",
          "Anh Tư stops at a village gate at dawn, shouts the news to villagers rushing out, then bends over panting and holds out his hand for water; only Anh Tư speaks",
          end="a villager handing Anh Tư a bowl of water"),
        C("Q", "narr", 0.8, 9.2, "Dân lánh giặc trên núi / nghe tin, / bỏ cả nồi cơm đang nấu, / ùa ra reo hò, / rồi gánh gồng về làng.",
          "handheld then a crane up, see the spectacle below",
          spec="the villagers in the hillside camp drop what they are doing, rush out of their shelters, raise their arms and cheer; then they pack baskets on shoulder poles and stream down the hill path in a long line toward the villages in the valley",
          end="a long line of villagers walking down toward the valley"),
        C("Q", "cu", 0.4, 9.2, "Thắng thật hả cháu? / Thế thì mai / cả làng về cấy lúa. / Ruộng bỏ / ba tháng nay rồi.",
          "the old man with the white beard leans on his stick, looks hard toward Anh Tư out of frame, then smiles and turns toward the valley; Anh Tư is out of frame",
          end="the old man smiling toward the valley"),
        C("Q", "tu", 0.4, 9.2, "Làng nào cũng / cho em ăn. / Báo tin mới năm làng / mà bụng em / no đến tận cổ rồi.",
          "medium shot of Anh Tư holding a rice ball in each hand and a third pushed on him by an old woman, speaking to the camera with a mild smile; only Anh Tư speaks",
          end="Anh Tư holding three rice balls"),
        C("D", "narr", 0.8, 9.2, "Người chạy tin / không cưỡi ngựa, / không có tên trong sử. / Nhưng tin thắng trận / đi nhanh hơn gió.",
          "low tracking along the dike, see the spectacle below", chuyen="fade:0.5",
          spec="the camera runs low beside Anh Tư's bare muddy feet on the dike, then rises to show him running past green rice fields where farmers straighten up and wave, the news running ahead of him from field to field",
          end="Anh Tư running along the dike past waving farmers"),
        C("D", "tu", 0.4, 9.2, "Tin thì vui… / mà chân em thì không. / Hai bàn chân / chạy hết năm làng, / giờ nó đòi về sông.",
          "medium shot of Anh Tư sitting on the dike rubbing his sore feet, talking to the camera with a tired mild smile; only Anh Tư speaks",
          end="Anh Tư rubbing his feet on the dike"),
        C("D", "tu", 1.4, 9.3, "Sáng nay, / khói bếp lại bốc lên / khắp các làng. / Thắng trận / là để có cái khói này.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot standing on the dike, looking at the camera, calm and warm", chuyen="fadeblack:0.5",
          spec="0-1.4s the drone rises over the dike and reveals thin cooking smoke rising from village after village across the green plain in the morning sun, then settles on Anh Tư",
          end="Anh Tư on the dike, cooking smoke rising from the villages behind"),
    ],
    mach=["**Chuyện tưởng tượng dựa trên chiến thắng có thật:** tối 9/4/1288 Anh Tư được giao chạy báo tin thắng về các làng.",
          "**Trò cười:** \"chân dài nhất đội\" nhưng ngâm nước nhăn như quả táo; hô thắng trận xong xin bát nước; báo tin năm làng mà no đến cổ; \"chân đòi về sông\".",
          "**Lắng:** kết \"thắng trận là để có cái khói bếp này\".",
          "**Cảnh hoành tráng:** chuỗi đèn các làng bật sáng theo ngọn đuốc (clip 3); dân lánh nạn ùa về (clip 5); tin chạy qua đồng lúa (clip 8); khói bếp khắp đồng bằng (clip 10)."],
    lich_su=["**Sử chép (A):** chiến thắng Bạch Đằng ngày 9/4/1288; trước đó quân dân nhà Trần bỏ trống làng mạc, lánh giặc.",
             "**Hư cấu:** người chạy tin, các làng, ông cụ, Anh Tư, lời thoại. Video ghi nhãn \"chuyện tưởng tượng\"."],
    dang=dict(tieu_de="Người chạy báo tin thắng", icon="🏃", tag_tt="#tinthangtran",
              hook_alt=["POV: Báo tin thắng trận / mà phải xin bát nước trước", "POV: Báo tin năm làng / no đến tận cổ"],
              mo_ta="Tối 9/4/1288, Bạch Đằng thắng rồi! Anh Tư được giao chạy về các làng báo tin 🏃 Đi đến đâu, đèn các làng bật sáng đến đó, dân lánh giặc trên núi gánh gồng về làng. (Chuyện tưởng tượng dựa trên chiến thắng có thật.)",
              hoi="Nếu bạn là người dân lúc ấy nghe tin thắng trận, việc đầu tiên bạn làm là gì?",
              ghim="Thắng trận là để có khói bếp khắp các làng ❤️ Xem trận Bạch Đằng ở tập 8 nhé 👇",
              tra_loi=["(Về chuyện thật hay không) \"Người chạy tin là tưởng tượng; chiến thắng Bạch Đằng ngày 9/4/1288 là sử chép.\""],
              nguon="Đại Việt sử ký toàn thư; phần người chạy tin là tưởng tượng", the="tin thắng trận, bạch đằng 9/4/1288, làng quê, khói bếp",
              fb="Thắng trận rồi, tui được giao chạy về các làng báo tin 🏃 Hô xong câu \"thắng rồi\" là phải xin bát nước ngay 😅\n\nBáo tin mới năm làng mà làng nào cũng cho ăn, no đến tận cổ… (chuyện tưởng tượng nha cả nhà)"),
)

# ───────────────────────── NT07 · Ngựa đá lấm bùn ─────────────────────────
EPS[7] = dict(
    so="07", base="bd1288-nt07-ngua-da-lam-bun", title="Ngựa đá lấm bùn",
    era="spring 1288, right after the victory, at the Chiêu Lăng royal tomb",
    hook="POV: Thắng trận rồi / bạn được giao / lau bùn cho ngựa đá",
    dat_xem="đăng sau tập 10 (khép loạt đẹp nhất) · cảnh hoành tráng ở clip 1, 6, 7, 10.",
    scenes={
        "Z": S("Lăng Chiêu Lăng lúc sớm",
               "SCENE Z (keep IDENTICAL in every clip of this scene): early morning mist at the Chiêu Lăng royal tomb, a long "
               "stone path lined with life-size grey stone statues of horses, elephants and mandarins, old frangipani trees, "
               "a stone stele pavilion at the end; the stone horses have thick dried mud on their legs; Anh Tư kneels with a "
               "bucket and a cloth scrubbing a stone horse's leg beside Mít; the squad leader stands on the path.",
               "Epic cinematic shot in early morning mist of a royal tomb, a long stone path lined with life-size grey stone "
               "horses, elephants and mandarins, frangipani trees, the stone horses with dried mud on their legs, {FACE}, "
               "kneeling with a bucket and cloth scrubbing a stone horse's leg beside a thin young soldier, a gruff squad "
               "leader on the path",
               f"birds, dripping water, a cloth scrubbing stone, {EPIC} soft and solemn"),
        "Y": S("Đoàn lễ vào lăng",
               "SCENE Y (keep IDENTICAL in every clip of this scene): the wide approach to the Chiêu Lăng tomb, a long solemn "
               "procession of officials in dark robes with incense, drums and bells; at its head, far away and seen ONLY from "
               "behind, two royal figures walk slowly toward the tomb; soldiers line the path.",
               "Epic cinematic shot of a long solemn procession of officials in dark robes carrying incense toward a royal "
               "tomb with stone statues, two royal figures far away at its head seen only from behind, soldiers lining the "
               "path, morning mist",
               f"slow ceremonial drums, bells, footsteps, {EPIC} majestic"),
        "X": S("Lễ báo công trước lăng",
               "SCENE X (keep IDENTICAL in every clip of this scene): before the tomb, a stone altar with incense smoke "
               "rising in the morning light; officials kneel in rows; far away and seen ONLY from behind the two royal "
               "figures bow before the altar; at the side, among the soldiers, Anh Tư stands still beside Mít.",
               "Epic cinematic shot of a stone altar before a royal tomb, incense smoke rising in the morning light, rows of "
               "kneeling officials, two royal figures far away seen only from behind bowing, {FACE}, standing still among "
               "soldiers at the side beside a thin young soldier",
               f"incense crackle, a single bell, silence, {EPIC} majestic and quiet"),
    },
    clips=[
        C("Z", "narr", 0.8, 9.2, "Sau chiến thắng, / hai vua Trần / về Chiêu Lăng, / lăng vua Trần Thái Tông, / làm lễ báo công.",
          "grand slow crane through the mist, see the spectacle below", label="Chiêu Lăng · sau chiến thắng 1288",
          spec="0-4s close on a stone horse's eye wet with dew; 4-10s the camera cranes up and back through the mist, revealing the long path lined with stone horses, elephants and mandarins leading to the tomb, frangipani trees, and soldiers scrubbing the statues",
          end="high shot of the stone path in the mist"),
        C("Z", "cai", 0.4, 9.2, "Lau sạch tượng ngựa đá. / Mai hai vua về / làm lễ báo công. / Không được sót / một vết bùn nào.",
          "the squad leader walks along the stone horses, runs a finger over a muddy stone leg, frowns and gives the order; Anh Tư is out of frame",
          end="the squad leader beside a muddy stone horse"),
        C("Z", "tu", 0.4, 9.2, "Mày bảo / người ta đồn / ngựa đá / cũng đi đánh giặc… / thế mà về / chẳng ai lau chân cho nó.",
          "medium shot of Anh Tư kneeling, scrubbing the stone horse's muddy leg, whispering to Mít beside him; Mít glances up at the horse a bit nervously; only Anh Tư speaks",
          end="Anh Tư scrubbing, Mít looking up at the horse"),
        C("Z", "narr", 0.8, 9.2, "Tương truyền, / sau hai lần giặc sang, / ngựa đá ở lăng / chân lấm đầy bùn, / như vừa ra trận về.",
          "slow push-in on the stone horse's legs then up to its head, misty light"),
        C("Z", "tu", 0.4, 9.2, "Bùn này dày / như bùn Bạch Đằng. / Tao lau mà tay run, / không biết vì lạnh / hay vì sợ.",
          "close-up of Anh Tư's hands scrubbing the thick mud, then his face, he whispers to Mít with a nervous mild smile; only Anh Tư speaks",
          end="Anh Tư pausing with the cloth, looking up at the stone horse"),
        C("Y", "narr", 0.8, 9.2, "Trước đó, / quân Nguyên đã vào / phá lăng Chiêu Lăng. / Nay hai vua về, / lăng được sửa lại / trang nghiêm.",
          "grand aerial of the procession, see the spectacle below; the two royal figures stay far away and seen only from behind", chuyen="fade:0.5",
          spec="0-4s a high aerial of the long procession winding through the mist toward the tomb, drums and bells, incense smoke; 4-10s lower, along the line of soldiers standing at attention, toward the two royal figures far ahead seen only from behind, walking slowly",
          end="the procession reaching the stone path"),
        C("X", "narr", 0.8, 9.2, "Vua Nhân Tông / làm hai câu thơ: / Xã tắc hai phen / chồn ngựa đá, / non sông nghìn thuở / vững âu vàng.",
          "slow crane from the incense smoke up over the kneeling rows, see the spectacle below; the royal figures stay far away and seen only from behind",
          spec="incense smoke rises in a column through a shaft of morning sun; the rows of officials bow at once; the camera rises above them to the line of stone horses now clean and gleaming in the light",
          end="the clean stone horses gleaming in the sun"),
        C("X", "tu", 0.4, 9.2, "Hai phen… / là hai lần giặc sang, / hai lần mình giữ được. / Tao lau ngựa / mà không dám đùa nữa.",
          "medium shot of Anh Tư standing still among the soldiers, very serious, whispering to Mít without turning his head; Mít nods; only Anh Tư speaks",
          end="Anh Tư standing still, serious"),
        C("Z", "cai", 0.4, 9.2, "Ngựa đá chồn chân / thì người phải vững. / Lau xong, / đứng gác cho nghiêm. / Hôm nay / không ai được cười.",
          "the squad leader stands in front of the clean stone horse and speaks low toward Anh Tư out of frame, then straightens his own tunic; Anh Tư is out of frame", chuyen="fade:0.5",
          end="the squad leader straight beside the clean stone horse"),
        C("Z", "tu", 1.4, 9.3, "Người ta bảo / ngựa đá ra trận. / Em không biết thật không… / nhưng em biết / cả nước đã ra trận.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot standing guard beside the clean stone horse at sunset, looking at the camera, calm and serious, the faintest smile", chuyen="fadeblack:0.6",
          spec="0-1.4s the drone glides along the row of clean stone horses at sunset and settles on Anh Tư standing guard",
          end="Anh Tư on guard beside the stone horse at sunset"),
    ],
    mach=["**Trò cười nhẹ, đúng mực:** Anh Tư lau bùn ngựa đá, thì thầm với Mít: \"ngựa đá cũng đi đánh giặc, thế mà về chẳng ai lau chân cho nó\"; \"tay run không biết vì lạnh hay vì sợ\". Không đùa về vua, về lăng.",
          "**Lắng:** nghe câu thơ thì nghiêm lại: \"hai phen là hai lần giặc sang, hai lần mình giữ được\"; kết: \"em không biết ngựa đá có ra trận thật không, nhưng em biết cả nước đã ra trận\".",
          "**Cảnh hoành tráng:** đường đá với tượng ngựa, voi, quan trong sương (clip 1); đoàn lễ vào lăng (clip 6); khói hương, các hàng quan cúi lạy, ngựa đá sáng bóng (clip 7).",
          "**Hai vua chỉ thấy từ rất xa, từ phía sau.**"],
    lich_su=["**Sử chép (A):** sau chiến thắng 1288, hai vua về Chiêu Lăng (lăng vua Trần Thái Tông) làm lễ báo công; trước đó quân Nguyên đã phá Chiêu Lăng; vua Trần Nhân Tông làm hai câu thơ \"Xã tắc lưỡng hồi lao thạch mã, sơn hà thiên cổ điện kim âu\" (dịch: Xã tắc hai phen chồn ngựa đá, non sông nghìn thuở vững âu vàng) (*Đại Việt sử ký toàn thư*).",
             "**Truyền tụng (C):** chuyện ngựa đá lấm bùn như vừa ra trận; video nói \"tương truyền\".",
             "**Hư cấu:** việc lau ngựa đá, Anh Tư, Mít, cai đội, lời thoại."],
    dang=dict(tieu_de="Ngựa đá lấm bùn", icon="🐎", tag_tt="#chieulang",
              hook_alt=["POV: Người ta đồn / ngựa đá cũng đi đánh giặc", "POV: Xã tắc hai phen / chồn ngựa đá"],
              mo_ta="Sau chiến thắng 1288, hai vua Trần về Chiêu Lăng làm lễ báo công 🐎 Tương truyền ngựa đá ở lăng chân lấm đầy bùn như vừa ra trận về… và Anh Tư được giao lau sạch. Vua Nhân Tông làm hai câu thơ: \"Xã tắc hai phen chồn ngựa đá, non sông nghìn thuở vững âu vàng.\"",
              hoi="Bạn có thuộc hai câu thơ \"Xã tắc hai phen chồn ngựa đá\" không?",
              ghim="Hai phen là hai lần giặc Nguyên sang (1285 và 1288), hai lần Đại Việt giữ được ❤️",
              tra_loi=["(Về câu thơ) \"Toàn thư chép vua Trần Nhân Tông làm hai câu: Xã tắc lưỡng hồi lao thạch mã, sơn hà thiên cổ điện kim âu.\"",
                       "(Về ngựa đá) \"Chuyện ngựa đá lấm bùn như vừa ra trận là truyền tụng, video nói 'tương truyền'.\"",
                       "(Về Chiêu Lăng) \"Chiêu Lăng là lăng vua Trần Thái Tông; quân Nguyên từng phá lăng, sau chiến thắng hai vua về làm lễ báo công.\""],
              nguon="Đại Việt sử ký toàn thư", the="ngựa đá chiêu lăng, xã tắc hai phen chồn ngựa đá, trần nhân tông, lễ báo công",
              fb="Thắng trận rồi, tui được giao lau bùn cho… ngựa đá ở Chiêu Lăng 🐎 Người ta đồn ngựa đá cũng đi đánh giặc về, chân lấm đầy bùn.\n\nNghe vua đọc \"Xã tắc hai phen chồn ngựa đá\", tui không dám đùa nữa ❤️"),
)

# ───────────────────────── NT08 · Lá thư của bên thắng ─────────────────────────
EPS[8] = dict(
    so="08", base="bd1288-nt08-la-thu-ben-thang", title="Lá thư của bên thắng",
    era="late 1288 to 1289, the peace embassy after the victory",
    hook="POV: Thắng trận rồi / mà vẫn phải viết thư / thật nhẹ nhàng",
    dat_xem="đăng sau tập 10 · cảnh hoành tráng ở clip 1, 4, 8, 9.",
    scenes={
        "S": S("Sân chuẩn bị sứ đoàn",
               "SCENE S (keep IDENTICAL in every clip of this scene): a stone-paved courtyard before a palace gate in the "
               "morning, an embassy getting ready: lacquered gift chests on carrying poles, horses, envoys in dark scholar "
               "robes with black hats; the squad leader stands by the chests; Anh Tư with a carrying pole beside Mít.",
               "Epic cinematic shot of a stone-paved courtyard before a palace gate in the morning, lacquered gift chests on "
               "carrying poles, horses, envoys in dark scholar robes and black hats, a gruff squad leader by the chests, "
               "{FACE}, holding a carrying pole beside a thin young soldier",
               f"hooves, voices, wood creaking, {EPIC} dignified"),
        "Đ": S("Đường núi lên phương Bắc",
               "SCENE Đ (keep IDENTICAL in every clip of this scene): a winding mountain road toward the northern border "
               "through huge limestone peaks and clouds; the small embassy column with horses and porters carrying gift "
               "chests walks along it; Anh Tư carries a chest on a pole with Mít.",
               "Epic cinematic shot of a winding mountain road through huge limestone peaks and clouds, a small embassy "
               "column with horses and porters carrying gift chests, {FACE}, carrying a chest on a pole with a thin young "
               "soldier",
               f"wind, hooves, footsteps on stone, {EPIC} wide and noble"),
        "H": S("Quán trọ đêm trên đường",
               "SCENE H (keep IDENTICAL in every clip of this scene): night in a simple wooden roadside inn, an oil lamp, "
               "the gift chests stacked by the wall; the old envoy, a calm thin scholar in his 50s in a dark robe, sits "
               "writing with a brush on paper with only blurred marks; Anh Tư and Mít sit on a mat nearby.",
               "Cinematic night shot inside a simple wooden roadside inn, an oil lamp, gift chests stacked by the wall, a "
               "calm thin old scholar-envoy in a dark robe writing with a brush, {FACE}, sitting on a mat nearby with a thin "
               "young soldier",
               "a lamp flame, a brush on paper, crickets, quiet"),
    },
    clips=[
        C("S", "narr", 0.8, 9.2, "Thắng trận rồi, / nhà Trần vẫn sai sứ / sang nhà Nguyên, / lời lẽ mềm mỏng, / xin giữ hòa hiếu.",
          "grand crane over the courtyard, see the spectacle below", label="Đại Việt · cuối năm 1288",
          spec="0-4s close on a sealed letter case being placed into a lacquered chest; 4-10s the camera rises over the courtyard as the embassy forms up: envoys mount horses, porters lift the gift chests on their poles, the palace gate opens",
          end="the embassy column leaving through the palace gate"),
        C("S", "cai", 0.4, 9.2, "Mày khiêng hòm lễ / theo sứ đoàn. / Đi đường / không được nói to, / không được khoe gì hết.",
          "the squad leader taps a gift chest and gives the order sternly toward Anh Tư out of frame; Anh Tư is out of frame",
          end="the squad leader beside the gift chest"),
        C("S", "tu", 0.4, 9.2, "Thắng thì phải khoe chứ? / Ở quê tao, / thắng một ván cờ / là khao cả xóm / ba ngày.",
          "medium shot of Anh Tư lifting the carrying pole with Mít, whispering to him with a puzzled mild smile; only Anh Tư speaks",
          end="Anh Tư and Mít lifting the chest"),
        C("Đ", "narr", 0.8, 9.2, "Đường lên phương Bắc / dài hàng tháng trời. / Sứ đoàn mang thư, / mang lễ, / và mang theo / cả hòa bình.",
          "grand aerial, see the spectacle below", chuyen="fade:0.5",
          spec="0-5s a high aerial over a sea of limestone peaks and clouds, a thin road winding between them; 5-10s the camera descends to find the tiny embassy column, horses and porters with chests, small against the huge mountains",
          end="the tiny column on the mountain road among the peaks"),
        C("H", "tu", 0.4, 9.2, "Tao nghĩ mãi: / mình thắng / mà viết thư nhẹ nhàng / như đi xin lỗi. / Thế là sao hả mày?",
          "medium shot of Anh Tư on the mat whispering to Mít, glancing at the old envoy writing; only Anh Tư speaks", chuyen="fade:0.5",
          end="Anh Tư looking at the envoy"),
        C("H", "su", 0.4, 9.2, "Thắng một trận / thì dễ. / Giữ cho con cháu / không phải đánh nữa / mới khó. / Thư mềm là vì thế.",
          "the old envoy, who heard, puts down his brush, turns kindly toward Anh Tư out of frame and speaks slowly; Anh Tư is out of frame",
          end="the old envoy smiling kindly, brush laid down"),
        C("H", "tu", 0.4, 9.2, "Dạ, con hiểu rồi. / Đánh bằng giáo, / giữ bằng chữ. / Tiếc là chữ / con không biết cái nào.",
          "medium shot of Anh Tư bowing his head respectfully to the envoy, then a mild embarrassed smile; only Anh Tư speaks",
          end="Anh Tư bowing his head"),
        C("Đ", "narr", 0.8, 9.2, "Sau đó, / nhà Trần trả tù binh, / đều đặn sai sứ, / giữ lễ với nhà Nguyên. / Từ đó, / giặc không sang nữa.",
          "aerial over the border mountains, see the spectacle below", chuyen="fade:0.5",
          spec="seasons pass in slow dissolves over the same mountain road: rain, sun, mist; embassy columns come and go on it, small and peaceful among the huge peaks",
          end="an empty peaceful mountain road in golden light"),
        C("Đ", "tu", 0.4, 9.2, "Đứng trên đèo / nhìn về hai phía. / Bên này nhà mình, / bên kia nhà người. / Không ai đánh ai / là đẹp nhất.",
          "Anh Tư stands on a mountain pass beside Mít, the chest set down, looking out over the peaks in both directions, then speaks to him quietly; only Anh Tư speaks",
          end="Anh Tư and Mít on the pass looking out"),
        C("S", "tu", 1.4, 9.3, "Đi một chuyến mới hiểu: / thắng trận / không cần khoe. / Cứ để / mấy trăm năm sau / người ta kể lại.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot back in the courtyard, looking at the camera, calm, faint smile", chuyen="fadeblack:0.6",
          spec="0-1.4s the drone glides over the palace gate at sunset and settles on Anh Tư in the empty courtyard",
          end="Anh Tư in the courtyard at sunset"),
    ],
    mach=["**Trò cười:** \"thắng thì phải khoe chứ, ở quê tao thắng ván cờ là khao cả xóm ba ngày\"; \"đánh bằng giáo, giữ bằng chữ, tiếc là chữ con không biết cái nào\" (nối tập 10 Anh Tư không biết chữ).",
          "**Lắng:** ông sứ thần: \"thắng một trận thì dễ, giữ cho con cháu không phải đánh nữa mới khó\"; kết \"thắng trận không cần khoe\".",
          "**Cảnh hoành tráng:** sứ đoàn ra cổng (clip 1); biển núi đá, sứ đoàn nhỏ bé (clip 4); bốn mùa trên đường sứ (clip 8)."],
    lich_su=["**Sử chép (A):** sau chiến thắng 1288 nhà Trần chủ động sai sứ sang nhà Nguyên, lời lẽ mềm mỏng, giảng hòa, trả tù binh (1288–1289); từ đó nhà Nguyên không sang đánh Đại Việt nữa (*Toàn thư*).",
             "**Hư cấu:** ông sứ thần (không nêu tên), quán trọ, Anh Tư khiêng hòm lễ, lời thoại."],
    dang=dict(tieu_de="Lá thư của bên thắng", icon="✉️", tag_tt="#ngoaigiao",
              hook_alt=["POV: Thắng trận / mà không được khoe", "POV: Đánh bằng giáo / giữ bằng chữ"],
              mo_ta="Thắng trận rồi, nhà Trần vẫn sai sứ sang nhà Nguyên, lời lẽ mềm mỏng, xin giữ hòa hiếu ✉️ Anh Tư khiêng hòm lễ theo sứ đoàn, cứ thắc mắc: thắng mà sao phải viết thư nhẹ nhàng thế?",
              hoi="Theo bạn, thắng trận rồi vẫn mềm mỏng là khôn hay là yếu?",
              ghim="Sau năm 1288, nhà Nguyên không sang đánh Đại Việt nữa. Xem tập 10 nhé 👇",
              tra_loi=["(Về ngoại giao) \"Sau chiến thắng, nhà Trần chủ động sai sứ, giảng hòa, trả tù binh để giữ hòa bình lâu dài.\"",
                       "(Về ông sứ thần) \"Ông sứ thần trong video là nhân vật tưởng tượng, không phải một người cụ thể trong sử.\""],
              nguon="Đại Việt sử ký toàn thư", the="ngoại giao nhà trần, sứ thần, giảng hòa 1289, trả tù binh",
              fb="Thắng trận rồi, tui được giao khiêng hòm lễ theo sứ đoàn sang nhà Nguyên ✉️ Cai đội dặn: không được khoe thắng trận 😅\n\nÔng sứ thần bảo: thắng một trận thì dễ, giữ cho con cháu không phải đánh nữa mới khó ❤️"),
)

# ───────────────────────── NT09 · Ngày bình công ─────────────────────────
EPS[9] = dict(
    so="09", base="bd1288-nt09-ngay-binh-cong", title="Ngày bình công",
    era="1289, the day of the victory awards",
    hook="POV: Ngày ban thưởng / bạn đứng cuối hàng / đếm công mình",
    dat_xem="đăng sau NT05 (bà cụ và con trâu) · cảnh hoành tráng ở clip 1, 4, 8.",
    scenes={
        "P": S("Sân xét công",
               "SCENE P (keep IDENTICAL in every clip of this scene): a vast stone courtyard before a palace hall on a clear "
               "morning, hundreds of soldiers standing in long straight rows, officials in dark robes on the steps with "
               "scrolls showing only blurred marks; the squad leader stands at the front of his squad; Anh Tư stands in the "
               "back row beside Mít.",
               "Epic cinematic shot of a vast stone courtyard before a palace hall on a clear morning, hundreds of soldiers "
               "in long straight rows, officials in dark robes on the steps with scrolls, a gruff squad leader at the front "
               "of his squad, {FACE}, in the back row beside a thin young soldier",
               f"a ceremonial drum, wind, a herald's distant voice, {EPIC} proud"),
        "V": S("Cổng làng bà cụ",
               "SCENE V (keep IDENTICAL in every clip of this scene): the village gate under the huge banyan tree by the "
               "Bạch Đằng river, late afternoon; the small old village woman in a brown blouse and black headscarf stands at "
               "the gate; Anh Tư arrives leading a water buffalo.",
               "Cinematic late afternoon shot of a village gate under a huge banyan tree by a river, a small old woman in a "
               "brown blouse and black headscarf at the gate, {FACE}, arriving leading a water buffalo",
               f"birds, a buffalo lowing, wind in the banyan, {EPIC} warm"),
    },
    clips=[
        C("P", "narr", 0.8, 9.2, "Năm 1289, / triều đình / xét công dẹp giặc, / ban thưởng / cho người có công.",
          "grand aerial over the courtyard, see the spectacle below", label="Đại Việt · năm 1289",
          spec="0-4s close on a ceremonial drum being struck, the skin trembling; 4-10s the camera rises over the vast courtyard revealing hundreds of soldiers in perfectly straight rows before the palace hall, officials on the steps unrolling scrolls",
          end="high aerial of the rows of soldiers before the hall"),
        C("P", "cai", 0.4, 9.2, "Đứng thẳng! / Đọc đến tên ai / thì bước lên. / Không đọc đến / thì đứng yên, / không được hỏi.",
          "the squad leader turns to face his squad and gives the order in a low firm voice; Anh Tư is out of frame",
          end="the squad leader facing his squad"),
        C("P", "tu", 0.4, 9.2, "Tao đếm công tao rồi: / đo nước, đẩy gỗ, / nấu cơm, gõ trống, / lau ngựa đá… / chắc được / con gà.",
          "medium shot of Anh Tư in the back row counting on his fingers and whispering to Mít beside him without moving his head; Mít suppresses a smile; only Anh Tư speaks",
          end="Anh Tư with five fingers counted"),
        C("P", "narr", 0.8, 9.2, "Từ tướng / đến lính, / ai có công / đều được ghi lại. / Ai theo giặc / thì bị xét tội.",
          "wide then along the steps, see the spectacle below; the generals are seen only from behind",
          spec="officials read from scrolls; generals, seen only from behind, step forward one by one and bow; rows of soldiers step out when called; at the side, a few men in plain robes stand with bowed heads before a stern official",
          end="the generals bowing before the hall, seen from behind"),
        C("P", "tu", 0.4, 9.2, "Đọc đến chữ T rồi… / Tuấn, Tùng, Tú… / tao nín thở. / Mày nghe thấy / tim tao đập không?",
          "close-up of Anh Tư holding his breath, eyes wide, whispering to Mít; only Anh Tư speaks",
          end="Anh Tư holding his breath"),
        C("P", "cai", 0.4, 9.2, "Thằng Tư, bước lên! / Sổ ghi: / người đo nước / trận Bạch Đằng, / ngâm nước / từ sáng đến trưa.",
          "the squad leader turns, looks straight toward Anh Tư out of frame and calls him, almost smiling for the first time; Anh Tư is out of frame",
          end="the squad leader almost smiling"),
        C("P", "tu", 0.4, 9.2, "Có tên em thật ạ? / Thưởng một tấm lụa… / Lụa thì đẹp, / nhưng em xin đổi / lấy con trâu cho bà cụ.",
          "medium shot of Anh Tư stepping forward, stunned, receiving a folded bolt of silk with both hands and bowing, then speaking with a shy mild smile; only Anh Tư speaks",
          end="Anh Tư holding the silk"),
        C("V", "narr", 0.8, 9.2, "Có người được phong tước, / có người được ghi tên. / Còn rất nhiều người / chỉ được nhớ / trong lòng làng xóm.",
          "grand aerial over the river and villages, see the spectacle below", chuyen="fade:0.5",
          spec="a high aerial over the Bạch Đằng plain at golden hour: villages, rice fields being planted again, boats on the river; the camera descends toward the village gate under the banyan where a small figure leads a buffalo",
          end="Anh Tư leading a buffalo toward the village gate"),
        C("V", "ba", 0.4, 9.2, "Bà chỉ bảo / trả trâu, trả người. / Người về rồi, / trâu về rồi… / thế là đủ, cháu ạ.",
          "the old woman takes the buffalo's rope, strokes its neck, then looks toward Anh Tư out of frame with wet eyes and a warm smile; Anh Tư is out of frame",
          end="the old woman with the buffalo, smiling"),
        C("V", "tu", 1.4, 9.3, "Phần thưởng to nhất / không phải tấm lụa. / Là được về làng, / ăn bát cơm / bà cụ nấu.",
          "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot at the gate under the banyan, looking at the camera, calm and warm", chuyen="fadeblack:0.6",
          spec="0-1.4s the drone drifts down through the banyan leaves to Anh Tư at the gate",
          end="Anh Tư at the village gate, the old woman behind"),
    ],
    mach=["**Trò cười:** Anh Tư đếm công mình (đo nước tập 8, đẩy gỗ ngoại truyện Nội Bàng, nấu cơm tập 10, gõ trống NT03, lau ngựa đá NT07): \"chắc được con gà\"; nín thở khi đọc đến chữ T; sổ ghi \"người đo nước, ngâm nước từ sáng đến trưa\".",
          "**Lắng:** xin đổi tấm lụa lấy con trâu cho bà cụ (nối NT05); bà cụ: \"người về rồi, trâu về rồi, thế là đủ\"; kết \"phần thưởng to nhất là được về làng ăn bát cơm bà cụ nấu\".",
          "**Cảnh hoành tráng:** sân xét công hàng trăm người (clip 1); các tướng bước lên, người theo giặc bị xét tội (clip 4); đồng bằng cấy lại lúa (clip 8). Các tướng chỉ thấy từ phía sau."],
    lich_su=["**✱ Sử chép (A, đối chiếu nguyên văn trước khi quay):** năm 1289 triều Trần xét công dẹp giặc, ban thưởng; người theo giặc bị xét tội (*Toàn thư*, Trùng Hưng năm thứ 5).",
             "**Hư cấu:** tấm lụa, việc Anh Tư được ghi tên, bà cụ, con trâu, lời thoại."],
    dang=dict(tieu_de="Ngày bình công", icon="🎖️", tag_tt="#binhcong",
              hook_alt=["POV: Đếm công mình / chắc được con gà", "POV: Được thưởng lụa / xin đổi lấy con trâu"],
              mo_ta="Năm 1289, triều đình xét công dẹp giặc 🎖️ Anh Tư đứng cuối hàng đếm công mình: đo nước, đẩy gỗ, nấu cơm, gõ trống, lau ngựa đá… chắc được con gà. Ai ngờ sổ có tên thật!",
              hoi="Nếu được thưởng, bạn sẽ chọn tấm lụa hay con trâu?",
              ghim="Con trâu của bà cụ là ở ngoại truyện 05 \"Dân làng chở cọc\" nhé 🐃",
              tra_loi=["(Về bình công) \"Năm 1289, triều Trần xét công dẹp giặc Nguyên, ban thưởng người có công và xét tội người theo giặc.\"",
                       "(Về Anh Tư) \"Việc Anh Tư được ghi tên là hư cấu cho vui.\""],
              nguon="Đại Việt sử ký toàn thư", the="bình công 1289, ban thưởng, nhà trần, xét công dẹp giặc",
              fb="Ngày bình công, tui đứng cuối hàng đếm công mình: đo nước, đẩy gỗ, nấu cơm, gõ trống, lau ngựa đá… chắc được con gà 😅\n\nAi ngờ sổ có tên tui thật! Mà tấm lụa đẹp thì đẹp, tui xin đổi lấy con trâu cho bà cụ 🐃"),
)

# ───────────────────────── NT10 · Những lần Anh Tư làm hỏng ─────────────────────────
EPS[10] = dict(
    so="10", base="bd1288-nt10-nhung-lan-lam-hong", title="Những lần Anh Tư làm hỏng",
    era="1288, funny mishaps from the whole Bạch Đằng series",
    hook="POV: Những lần Anh Tư / làm hỏng việc / mà sử không ghi",
    dat_xem="đăng cuối cùng, khép cả loạt và ngoại truyện · chuyện tưởng tượng · mỗi clip một cảnh hỏng, có nhãn tập gốc.",
    end="Cảm ơn cả nhà / đã theo Anh Tư!",
    scenes={
        "R": S("Mép sông đo nước (như tập 8)",
               "SCENE R (keep IDENTICAL in every clip of this scene): the muddy edge of the Bạch Đằng river behind tall reeds "
               "at dawn; Anh Tư stands chest-deep in the cold water, red cloth bands on his knees, shivering; the squad "
               "leader crouches in the reeds on the bank.",
               "Cinematic dawn shot at the muddy edge of a wide river behind tall reeds, {FACE}, standing chest-deep in cold "
               "water shivering, a gruff squad leader crouching in the reeds on the bank",
               "lapping water, rustling reeds, teeth chattering"),
        "B": S("Bãi thuyền bắt được (như tập 9)",
               "SCENE B (keep IDENTICAL in every clip of this scene): the riverbank lined with captured wooden junks moored "
               "side by side for kilometres; Anh Tư stands on the bank counting them with Mít.",
               "Epic cinematic shot of a riverbank lined with captured big wooden junks moored side by side for kilometres, "
               "{FACE}, standing on the bank counting them with a thin young soldier",
               f"water, creaking hulls, gulls, {EPIC} light and playful"),
        "F": S("Bãi lau và sân doanh trại (như tập 10)",
               "SCENE F (keep IDENTICAL in every clip of this scene): a field of tall reeds next to a village garden with a "
               "bamboo fence, morning; Anh Tư with a hoe among heaps of dug earth; Mít watching.",
               "Cinematic morning shot of a field of tall reeds next to a village garden with a bamboo fence, {FACE}, with a "
               "hoe among heaps of freshly dug earth, a thin young soldier watching",
               "birds, a hoe on earth, a dog barking far away"),
        "J": S("Rừng Nội Bàng (như ngoại truyện)",
               "SCENE J (keep IDENTICAL in every clip of this scene): hidden on a jungle slope behind a mossy rock and ferns, "
               "Trần soldiers lying flat with leaves tucked into their tunics; Anh Tư lies among them next to Mít; the squad "
               "leader crouches higher up.",
               "Cinematic shot on a jungle slope behind a mossy rock and ferns, soldiers lying flat with leaves tucked into "
               "their tunics, {FACE}, lying next to a thin young soldier, a gruff squad leader crouching higher up",
               "insects, a mosquito, whispers"),
        "Z": S("Đường tượng đá Chiêu Lăng (như NT07)",
               "SCENE Z (keep IDENTICAL in every clip of this scene): misty morning on the stone path of the Chiêu Lăng tomb "
               "lined with life-size grey stone horses; Anh Tư with a cloth and a bucket beside Mít.",
               "Cinematic misty morning shot of a stone path lined with life-size grey stone horses at a royal tomb, {FACE}, "
               "with a cloth and a bucket beside a thin young soldier",
               "birds, dripping water, a cloth on stone"),
        "E": S("Bến sông hoàng hôn",
               "SCENE E: sunset over the Bạch Đằng river between karsts, a few old stake logs in the shallows; Anh Tư sits on "
               "the bank with Mít, his bamboo measuring pole across his knees.",
               "Epic wide shot at sunset over a wide river between limestone karsts, a few old stake logs in the shallows, "
               "{FACE}, sitting on the bank with a thin young soldier, a bamboo measuring pole across his knees",
               f"calm water, gulls, the bamboo flute motif of {EPIC}, warm"),
    },
    clips=[
        C("R", "tu", 0.4, 9.2, "Nước đến ngực rồi… / lạnh quá các bác ơi… / em hô sớm / có được không? / Không à? Dạ…",
          "medium shot of Anh Tư chest-deep in the cold water, teeth chattering, turning hopefully toward the reeds, then slumping; only Anh Tư speaks",
          label="Cảnh hỏng · tập 8", end="Anh Tư shivering, slumped"),
        C("R", "cai", 0.4, 9.2, "Ai cho mày hô? / Mới đến thắt lưng! / Hô sớm một lần nữa / là tao cho mày / ngâm đến tối.",
          "the squad leader in the reeds glares and hisses toward the river; Anh Tư is out of frame",
          end="the squad leader glaring from the reeds"),
        C("B", "tu", 0.4, 9.2, "Ba trăm lẻ một, / ba trăm lẻ hai… / ơ, chiếc này / đếm rồi à? / Thôi, / đếm lại từ đầu.",
          "medium shot of Anh Tư counting the junks with his finger, then freezing, looking at Mít, who nods; he sighs and points back at the first junk; only Anh Tư speaks",
          label="Cảnh hỏng · tập 9", chuyen="fade:0.3", end="Anh Tư pointing back at the first junk"),
        C("F", "tu", 0.4, 9.2, "Thấy rồi, chum gạo! / Ơ… cái chum này / của nhà ai thế? / Chết, đào nhầm / vườn hàng xóm rồi.",
          "Anh Tư pulls a clay jar out of the earth, grins, then notices he is on the wrong side of the bamboo fence; Mít points at the fence; Anh Tư freezes; only Anh Tư speaks",
          label="Cảnh hỏng · tập 10", end="Anh Tư holding the jar on the wrong side of the fence"),
        C("F", "tu", 0.4, 9.2, "Em cầm ngược à? / Thế cầm xuôi / là bên nào ạ? / Bên nào / cũng thấy giống nhau.",
          "Anh Tư holds a sheet of paper with only blurred marks, turns it around and around, then shows both sides to Mít; only Anh Tư speaks",
          label="Cảnh hỏng · tập 10", end="Anh Tư holding the paper sideways"),
        C("J", "tu", 0.4, 9.2, "Nằm im… nằm im… / muỗi đốt vào mũi… / không được động… / không được… / hắt xì! / Xin lỗi cả đội.",
          "close-up of Anh Tư lying flat, a mosquito on his nose, eyes crossing, trying not to sneeze, then a big sneeze that shakes the ferns; everyone around turns to look at him; only Anh Tư speaks",
          label="Cảnh hỏng · ngoại truyện Nội Bàng", chuyen="fade:0.3", end="all the soldiers staring at Anh Tư"),
        C("J", "cai", 0.4, 9.2, "Cả ải nghe thấy rồi! / Mày hắt xì / to hơn cả trống trận. / Lần sau / nhét lá vào mũi.",
          "the squad leader crawls down, whispers furiously toward Anh Tư out of frame and pushes a leaf at him; Anh Tư is out of frame",
          end="the squad leader holding out a leaf"),
        C("B", "tu", 0.4, 9.2, "Nắm cơm tròn quá / lăn xuống sông rồi… / đứa nào bắt hộ… / thôi, / cá ăn trước, / người ăn sau.",
          "a round rice ball rolls off Anh Tư's hand, bounces down the bank and plops into the river; Anh Tư reaches, too late, then waves goodbye to it; only Anh Tư speaks",
          label="Cảnh hỏng · tập 10", chuyen="fade:0.3", end="ripples where the rice ball sank"),
        C("Z", "tu", 0.4, 9.2, "Em lau ngựa đá / sạch bóng rồi đây… / ơ, / ngựa này / em lau ba lần rồi. / Ngựa kia chưa ai lau.",
          "Anh Tư proudly polishes a shining stone horse with a cloth beside Mít, then Mít turns his head toward a row of still muddy stone horses; Anh Tư's smile freezes; only Anh Tư speaks",
          label="Cảnh hỏng · ngoại truyện 07", end="Anh Tư staring at the row of muddy stone horses"),
        C("E", "tu", 0.4, 9.2, "Hỏng thì hỏng, / em chưa bỏ việc nào. / Cảm ơn các bác / đã theo Anh Tư. / Muốn xem gì tiếp / thì bình luận nhé!",
          "medium shot of Anh Tư on the bank at sunset beside Mít, looking at the camera, warm faint smile; at the end he raises his bamboo pole in a small goodbye; only Anh Tư speaks", chuyen="fadeblack:0.6",
          end="Anh Tư raising his bamboo pole, the sunset river behind"),
    ],
    mach=["**Chuyện tưởng tượng, tập vui khép loạt:** mỗi clip một \"cảnh hỏng\" có nhãn tập gốc (tập 8, 9, 10, ngoại truyện Nội Bàng, NT07).",
          "**Trò cười:** ngâm nước lạnh xin hô sớm; đếm thuyền đến ba trăm lẻ hai thì quên, đếm lại; đào nhầm vườn hàng xóm; cầm tờ giấy chẳng biết xuôi ngược; hắt xì lúc nằm phục; nắm cơm lăn xuống sông \"cá ăn trước, người ăn sau\"; lau một con ngựa đá ba lần.",
          "**Kết:** cảm ơn khán giả, mời bình luận chọn loạt tiếp theo. Không đùa về ai ngoài Anh Tư."],
    lich_su=["**Hư cấu hoàn toàn** (gắn nhãn \"chuyện tưởng tượng\" khi đăng); chỉ nhắc lại bối cảnh các tập đã có nguồn."],
    dang=dict(tieu_de="Những lần Anh Tư làm hỏng", icon="😂", tag_tt="#canhhong",
              hook_alt=["POV: Đếm thuyền giặc / đến ba trăm lẻ hai thì quên", "POV: Hắt xì / lúc đang nằm phục"],
              mo_ta="Khép loạt Bạch Đằng 1288 bằng những lần Anh Tư làm hỏng việc mà sử không ghi 😂 Ngâm nước xin hô sớm, đếm thuyền quên đếm lại, đào nhầm vườn hàng xóm, hắt xì lúc nằm phục… Cảm ơn cả nhà đã theo Anh Tư! (Chuyện tưởng tượng.)",
              hoi="Cảnh hỏng nào làm bạn cười nhất? Và bạn muốn Anh Tư xuyên về sự kiện nào tiếp theo?",
              ghim="Bình luận sự kiện lịch sử bạn muốn xem tiếp, bình luận nhiều like nhất sẽ thành loạt mới 👇",
              tra_loi=["(Về chuyện thật hay không) \"Tập này là chuyện tưởng tượng cho vui, khép lại loạt Bạch Đằng 1288.\""],
              nguon="chuyện tưởng tượng, dựa trên bối cảnh các tập trước", the="cảnh hỏng, hậu trường, anh tư, hài lịch sử",
              fb="Khép loạt Bạch Đằng 1288 bằng những lần tui làm hỏng việc mà sử không ghi 😂\n\nĐếm thuyền giặc đến ba trăm lẻ hai thì quên, hắt xì lúc đang nằm phục, lau một con ngựa đá ba lần… Cảm ơn cả nhà đã theo tui!"),
)


if __name__ == "__main__":
    for k in ([int(x) for x in sys.argv[1:]] or sorted(EPS)):
        build(EPS[k])
