#!/usr/bin/env python3
"""Bạch Đằng 1288, ngoại truyện "Ải Nội Bàng": cùng những ngày trận Bạch Đằng, Phạm Ngũ Lão phục kích đường rút của
Thoát Hoan ở ải Nội Bàng (Lạng Sơn). Anh Tư bị điều lên rừng, nhớ sông.
Mỗi clip một người nói, lời tiếng Việt đặt đầu prompt, khóa bối cảnh theo cảnh.
Chạy: python3 _ngoai_truyen_noi_bang.py → bd1288-ngoai-truyen-noi-bang.md + .plan.txt + Word
"""
import os
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, EPIC, V_NARR, V_CAI, TECH, COMBAT
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

BASE = ("Epic cinematic historical war film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. "
        "Vietnam, Trần dynasty, early April 1288, the jungle mountains of Lạng Sơn on the road to the northern border: "
        "Trần soldiers with topknots, black-lacquered teeth, brown cotton tunics, round rattan shields, crossbows and spears, "
        "leaves tucked into their clothes for camouflage; retreating Yuan foot soldiers in dusty lamellar armor. General "
        "Phạm Ngũ Lão and the Yuan prince are seen ONLY from behind or far away. Enemy soldiers are shown as tired men, "
        "never as a joke. No text, no subtitles, NO FLAGS, BANNERS OR PENNANTS anywhere, no blood, no gore, no wounds, no "
        "dead bodies, nobody killed on screen, no children.")

ENT = {
    "pass": ("PASS: the Nội Bàng pass, a narrow dirt road about 4 m wide winding between steep jungle slopes about 100 m "
             "high, limestone rocks and giant old trees; at the narrowest bend the road is pinched between two rock walls "
             "about 15 m tall. Environment only."),
    "column": ("COLUMN: a long column of retreating Yuan foot soldiers four abreast, filling the road for hundreds of "
               "metres, with some tired horses and ox carts; a man's height for scale against the 15 m rock walls. "
               "Appearance and number only."),
    "logs": ("LOGS: on the slopes above the road, piles of cut tree trunks, each about 40 cm thick and 4 m long, held back "
             "by rattan ropes and wooden stakes, so heavy that six men are needed to push one. Appearance only."),
}

SCENES = {
    "L": dict(name="Đường ải Nội Bàng",
              lock=("SCENE L (keep IDENTICAL in every clip of this scene): the narrow road of the Nội Bàng pass between steep "
                    "jungle slopes and rock walls, morning mist in the valley, shafts of sun through the canopy; the long "
                    "column of retreating Yuan foot soldiers in dusty lamellar armor hurries along it; on both slopes, "
                    "hidden among trees and rocks, Trần soldiers with crossbows and spears and piles of cut logs held by "
                    "ropes."),
              img=("Epic cinematic shot of a narrow mountain road winding through dense jungle between steep slopes and tall "
                   "rock walls, morning mist in the valley, sun shafts through the canopy, a long column of tired soldiers "
                   "in dusty lamellar armor on the road, hidden soldiers in brown tunics among the trees on both slopes, "
                   "piles of cut logs held by ropes above the road, realistic, vertical 9:16."),
              amb=f"tramping feet, horses, rustling leaves, cicadas, {EPIC} low and tense"),
    "A": dict(name="Đường mòn lên núi",
              lock=("SCENE A (keep IDENTICAL in every clip of this scene): a steep jungle footpath climbing the mountain at "
                    "dawn, roots and wet rocks, ferns, mist between giant trees; a line of Trần soldiers climbs in single "
                    "file with shields and crossbows on their backs; Anh Tư climbs among them, still carrying his long "
                    "bamboo measuring pole, beside his young fellow soldier, a thin Trần soldier about 20 who only listens "
                    "and never speaks; the squad leader in a dark tunic climbs just ahead."),
              img=("Cinematic shot of a steep jungle footpath at dawn, roots, wet rocks, ferns and mist between giant trees, "
                   "a line of soldiers in brown tunics climbing in single file with shields and crossbows on their backs, "
                   "{FACE}, climbing with a long bamboo measuring pole beside a thin young soldier, a gruff squad leader in a "
                   "dark tunic just ahead, realistic, vertical 9:16."),
              amb="birds, insects, heavy breathing, feet on wet rocks"),
    "R": dict(name="Chỗ nằm phục trên sườn núi",
              lock=("SCENE R (keep IDENTICAL in every clip of this scene): hidden on the jungle slope above the road, behind a "
                    "mossy rock and ferns, Trần soldiers lie flat with leaves tucked into their tunics, crossbows ready; "
                    "beside them a pile of cut logs held by rattan ropes; Anh Tư lies among them next to his young fellow "
                    "soldier; the squad leader crouches a little higher up; far below through the leaves, the road and the "
                    "Yuan column."),
              img=("Cinematic shot on a jungle slope behind a mossy rock and ferns, soldiers in brown tunics lying flat with "
                   "leaves tucked into their clothes and crossbows ready, a pile of cut logs held by rattan ropes beside them, "
                   "{FACE}, lying flat next to a thin young soldier, a gruff squad leader crouching higher up, a column of "
                   "soldiers visible far below on the road through the leaves, realistic, vertical 9:16."),
              amb="whispers, insects, a mosquito, distant tramping from the road below"),
    "N": dict(name="Đêm trong rừng sau trận",
              lock=("SCENE N (keep IDENTICAL in every clip of this scene): night in a jungle clearing on the mountain after "
                    "the ambush, small campfires among giant trees, Trần soldiers resting with their shields and crossbows, "
                    "eating rice balls; on a rock by the largest fire, seen ONLY from behind, sits General Phạm Ngũ Lão, a "
                    "broad-shouldered man with a spear upright beside him; Anh Tư sits by a small fire in front with his "
                    "young fellow soldier, his bamboo pole across his knees."),
              img=("Cinematic night shot of a jungle clearing on a mountain, small campfires among giant trees, soldiers in "
                   "brown tunics resting and eating rice balls, a broad-shouldered general seen only from behind on a rock "
                   "by the largest fire with a spear upright beside him, {FACE}, sitting by a small fire in front next to a "
                   "thin young soldier with a bamboo pole across his knees, realistic, vertical 9:16."),
              amb=f"crackling campfires, night insects, an owl, quiet voices, the bamboo flute motif of {EPIC}"),
}

CLIPS = [
    dict(scene="L", who="narr", label="Ải Nội Bàng, Lạng Sơn · đầu tháng 4/1288", ent=["pass", "column"],
         line=(0.8, 9.2, "Cùng những ngày / trận Bạch Đằng, / Thoát Hoan dẫn bộ binh / rút về nước / theo đường Lạng Sơn."),
         cam="grand aerial move, see the spectacle below",
         spec="0-4s the drone flies low through the mist between two jungle ridges, a giant tree trunk sliding past the lens; 4-10s it rises over the ridge and reveals the narrow road far below, filled for hundreds of metres by the long column of Yuan foot soldiers, horses and ox carts winding toward the rock walls of the pass",
         end="high aerial of the column winding into the narrow pass"),
    dict(scene="A", who="tu",
         line=(0.4, 9.2, "Hôm qua tao còn / đứng dưới sông đo nước… / hôm nay leo núi. / Ở đây đo gì? / Tới công chuyện rồi!"),
         cam="medium shot of Anh Tư climbing the wet path with his long bamboo pole, out of breath; he turns to his young fellow soldier and whispers to HIM, holding up the useless pole; the fellow soldier stifles a smile; only Anh Tư speaks",
         end="Anh Tư holding up his bamboo pole on the steep path"),
    dict(scene="A", who="cai",
         line=(0.4, 9.2, "Đo đường. / Giặc đi qua ải Nội Bàng. / Phạm tướng quân dặn: / nằm im, / chưa có trống / thì chưa được động."),
         cam="the squad leader stops on the path, turns back and gives the order in a low voice, pointing down the slope toward the road; Anh Tư is out of frame",
         end="the squad leader pointing down the slope"),
    dict(scene="L", who="narr", chuyen="fade:0.5", ent=["logs"],
         line=(0.8, 9.2, "Phạm Ngũ Lão / đem quân phục sẵn / trên hai sườn / ải Nội Bàng, / chờ giặc đi vào / giữa đường hẹp."),
         cam="slow crane from behind the general down across the slope, see the spectacle below; the general is seen ONLY from behind",
         spec="0-4s seen only from behind, General Phạm Ngũ Lão stands on a rock high on the ridge, looking down at the road, and silently lowers his hand; 4-10s the camera glides down the slope revealing hundreds of Trần soldiers hidden among the ferns and rocks of both slopes, crossbows loaded, six men at each pile of cut logs holding the rattan ropes, all perfectly still",
         end="hundreds of hidden soldiers still among the ferns above the road"),
    dict(scene="R", who="tu",
         line=(0.4, 9.2, "Nằm phục / nửa ngày rồi. / Kiến bò lên lưng, / muỗi đốt tai… / ở sông / cua kẹp chân còn đỡ."),
         cam="close-up of Anh Tư lying flat behind the mossy rock, a line of ants climbing his sleeve and a mosquito on his ear; without moving his body he whispers to his young fellow soldier beside him; only Anh Tư speaks",
         end="Anh Tư lying still, an ant on his sleeve"),
    dict(scene="L", who="narr", ent=["pass", "column"],
         line=(0.8, 9.2, "Quân Nguyên / đi vào giữa ải. / Đường hẹp, / hai bên vách núi, / không còn chỗ dàn trận."),
         cam="low on the road then a slow rise, see the spectacle below",
         spec="the camera sits low at the narrowest bend between the 15 m rock walls as the column squeezes through, shoulders touching, carts scraping the rock; tired soldiers glance up nervously at the silent slopes; the camera rises slowly up the rock wall to the leaves where crossbow tips are barely visible",
         end="the column packed in the narrow bend, crossbow tips in the leaves above"),
    dict(scene="R", who="cai",
         line=(0.4, 9.2, "Chưa! Chờ đuôi đoàn / vào hết ải đã. / Thằng Tư, / bỏ cây sào xuống, / mày định đo đầu giặc à?"),
         cam="the squad leader, crouching, turns his head and whispers sharply toward Anh Tư out of frame, pressing a hand down to keep everyone still; Anh Tư is out of frame",
         end="the squad leader with his hand pressed down, waiting"),
    dict(scene="L", who="narr", chuyen="fadewhite:0.3", ent=["logs", "column"], combat=True,
         line=(0.8, 9.2, "Trống nổi. / Gỗ đá trên sườn núi / lăn xuống chặn đường. / Tên nỏ / bắn xuống từ hai bên / như mưa."),
         cam="handheld from the slope then down on the road, see the spectacle below",
         spec="a war drum booms from the ridge; on both slopes rattan ropes are cut and heavy logs and rocks roll and bounce down, crashing onto the road ahead of the column and behind it, blocking both ends with dust; volleys of crossbow bolts fly down and thud into shields and carts; the Yuan soldiers raise their shields, crouch and bunch together; nobody is crushed, no blood",
         end="the road blocked by logs at both ends, the column crouching under shields in the dust"),
    dict(scene="R", who="tu", combat=True,
         line=(0.4, 9.2, "Đẩy! Đẩy! / Cây gỗ này / còn to hơn cọc / dưới sông Bạch Đằng… / tao đẩy mà / run cả chân."),
         cam="handheld at shoulder height: Anh Tư and five fellow soldiers push a heavy 40 cm log with their shoulders and hands, feet slipping on wet leaves, faces red with effort; the log finally rolls over the edge; Anh Tư speaks in short breaths between pushes; only Anh Tư speaks",
         end="the log rolling away down the slope, Anh Tư on his knees catching his breath"),
    dict(scene="L", who="narr", ent=["column"], combat=True,
         line=(0.8, 9.2, "Quân Nguyên vỡ hàng, / phải chia từng toán nhỏ / chạy vào rừng. / Thoát Hoan / trốn được về nước."),
         cam="wide then handheld along the road, see the spectacle below",
         spec="the column breaks apart: small groups of Yuan soldiers leave the blocked road and scramble into the jungle in different directions; Trần soldiers come down the slopes with lowered spears and some Yuan soldiers drop their weapons and raise empty hands; far away on a narrow side trail, a mounted prince in a rich cloak, seen only from behind, rides off into the forest with a few guards; no blood, nobody killed",
         end="the empty road strewn with dropped shields, the side trail disappearing into the forest"),
    dict(scene="N", who="narr", chuyen="fadeblack:0.5",
         line=(0.8, 9.2, "Phạm Ngũ Lão / từng viết: / Ba quân khí mạnh / nuốt trôi trâu. / Trận Nội Bàng / đúng như thế."),
         cam="slow push-in across the campfires toward the general by the largest fire, seen ONLY from behind, his spear upright beside him; soldiers around him eat quietly; nobody on screen speaks"),
    dict(scene="N", who="tu",
         line=(0.4, 9.2, "Rừng thì đẹp thật, / nhưng tao nhớ sông. / Ở sông còn đo nước… / ở rừng / chỉ đo được muỗi."),
         cam="medium shot of Anh Tư by the small fire, his bamboo pole across his knees; he whispers to his young fellow soldier, slaps a mosquito on his own arm, then looks into the fire with a quiet faint smile; the fellow soldier nods; only Anh Tư speaks",
         end="Anh Tư looking into the fire, the bamboo pole across his knees"),
]
WHO = {"tu": "ANH TƯ", "cai": "THE SQUAD LEADER", "narr": "the NARRATOR (off-screen voice-over)"}
NAME = {"tu": "Anh Tư", "cai": "Cai đội", "narr": "Dẫn chuyện"}
VOICE = {"tu": V_TU, "cai": V_CAI, "narr": V_NARR}
PREFIX = {k: "" for k in NAME}


def video_prompt(c):
    """Lời tiếng Việt đặt ĐẦU prompt, rồi mới tới bối cảnh, máy quay, âm thanh (Muse đọc rõ hơn)."""
    a, b, text = c["line"]
    sc = SCENES[c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] or "Anh Tư" in sc["lock"] else ""
    return " ".join(x for x in [
        tieng_viet(WHO[c["who"]], VOICE[c["who"]], loi_muse(text), a, b),
        "One continuous 10-second shot, no cut.", f"Camera: {c['cam']}.",
        (COMBAT if c.get("combat") else ""),
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ENT[k] for k in c.get("ent", [])), sc["lock"], face, BASE,
        AUDIO.format(amb=sc["amb"]), TECH if c.get("spec") else "",
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


DANG_BAI = """## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Hôm qua đo nước / ở Bạch Đằng / hôm nay lên rừng phục kích
```

Hook dự phòng:
```
POV: Nằm phục nửa ngày / chưa có trống thì chưa được động
POV: Bạch Đằng 1288 ngoại truyện: ải Nội Bàng
```

**Tiêu đề:**
```
Ải Nội Bàng: chặn đường Thoát Hoan | Bạch Đằng 1288 ngoại truyện
```

**Mô tả và hashtag:**
```
Cùng những ngày trận Bạch Đằng, ở Lạng Sơn còn một trận phục kích: Phạm Ngũ Lão đem quân phục sẵn ở ải Nội Bàng, chặn đường Thoát Hoan rút về nước 🌲 Anh Tư hôm qua còn đo nước dưới sông, hôm nay bị điều lên rừng: nằm phục nửa ngày, kiến bò lên lưng, muỗi đốt tai. Đây là ngoại truyện của loạt Bạch Đằng 1288. Bạn có biết câu thơ "Ba quân khí mạnh nuốt trôi trâu" là của ai không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #phamngulao #noibang #anhtu
```

**Bình luận ghim:**
```
Cả nhà muốn xem thêm ngoại truyện nào của Bạch Đằng 1288? Ngựa đá lấm bùn ở Chiêu Lăng, hay "Năm nay đánh giặc nhàn"? 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Về trận Nội Bàng) "Năm 1288, khi thủy quân Nguyên bị phá ở Bạch Đằng, bộ binh Thoát Hoan rút về theo đường Lạng Sơn và bị Phạm Ngũ Lão phục kích ở ải Nội Bàng; quân Nguyên phải chia nhỏ mà chạy, Thoát Hoan trốn được về nước."
2. (Về câu thơ) "'Ba quân khí mạnh nuốt trôi trâu' là câu trong bài Thuật hoài của Phạm Ngũ Lão (nguyên văn: Tam quân tì hổ khí thôn ngưu)."
3. (Về số quân) "Các sách chép thiệt hại của quân Nguyên ở trận này khác nhau, nên video không nêu con số."
4. (Về Anh Tư) "Anh Tư, cai đội và lời thoại là hư cấu; trận phục kích ở Nội Bàng là sử chép."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Ải Nội Bàng: chặn đường Thoát Hoan | Bạch Đằng 1288 ngoại truyện #Shorts
```

**Mô tả:**
```
Cùng những ngày trận Bạch Đằng năm 1288, Phạm Ngũ Lão phục kích bộ binh Thoát Hoan ở ải Nội Bàng (Lạng Sơn). Ngoại truyện của loạt Bạch Đằng 1288.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #phamngulao #anhtu
```

**Thẻ:**
```
ải nội bàng, phạm ngũ lão, thoát hoan, lạng sơn 1288, kháng chiến chống nguyên, nhà trần, thuật hoài, ba quân khí mạnh nuốt trôi trâu, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 12h trưa nay có ngoại truyện Bạch Đằng 1288: ải Nội Bàng 🌲

Hôm qua tui còn đứng dưới sông Bạch Đằng đo nước, hôm nay bị điều lên rừng Lạng Sơn nằm phục. Nằm nửa ngày, kiến bò lên lưng, muỗi đốt tai 😅

Rồi trống nổi, gỗ đá lăn xuống chặn đường, cây gỗ tui đẩy còn to hơn cọc Bạch Đằng 💪

Cả nhà có biết câu "Ba quân khí mạnh nuốt trôi trâu" là của ai không? 👇

#BachDang1288 #PhamNguLao #NoiBang #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-ngoai-truyen-noi-bang"
    md_name = base + ".md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: POV: Hôm qua đo nước / ở Bạch Đằng / hôm nay lên rừng phục kích",
            "end: Follow để xem thêm / ngoại truyện Bạch Đằng →",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    trans = sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    total = n * 10 - trans
    md = ["# Bạch Đằng 1288, ngoại truyện: Ải Nội Bàng", "",
          f"**Loạt:** Bạch Đằng 1288, ngoại truyện · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, một bản "
          "dùng chung TikTok, YouTube, Facebook · **cảnh hoành tráng ở clip 1, 4, 6, 8, 10; giao tranh thực tế ở clip 8, 9, 10.**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Giọng:** Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc "
          "trầm; cai đội gắt. Phạm Ngũ Lão không nói, chỉ quay từ phía sau.", "",
          "## Mạch tập", "",
          "- **Thời điểm:** cùng những ngày trận Bạch Đằng (đầu tháng 4/1288). Anh Tư vừa đo nước ở tập 8 thì bị điều lên rừng Lạng Sơn; đặt xem sau tập 8 hoặc sau tập 10 đều được.",
          "- **Trò cười chính (Anh Tư thì thầm với đồng đội trẻ, không đùa với ai khác):** cây sào đo nước mang lên núi chẳng biết đo gì (\"tới công chuyện rồi\"); nằm phục nửa ngày, kiến bò, muỗi đốt, \"ở sông cua kẹp chân còn đỡ\"; cai đội: \"bỏ cây sào xuống, mày định đo đầu giặc à?\"; đẩy cây gỗ \"to hơn cọc Bạch Đằng\"; kết: \"ở rừng chỉ đo được muỗi\".",
          "- **Cảnh hoành tráng:** bay qua núi lộ đoàn quân dài hàng trăm mét (clip 1); Phạm Ngũ Lão hạ tay, hàng trăm người nằm phục bất động (clip 4); đoàn quân chen qua khúc hẹp giữa vách đá 15 m (clip 6); trống nổi, gỗ đá lăn chặn hai đầu đường, tên nỏ như mưa (clip 8).",
          "- **Giao tranh thực tế như tập 8:** máy cầm tay ngang vai, gỗ nặng phải sáu người đẩy, trượt chân trên lá ướt; không ai bị đè, không máu, không ai chết; lính Nguyên chỉ là những người mệt mỏi, không bêu riếu.",
          "- **Câu trending:** \"Tới công chuyện rồi!\" (clip 2); mỗi clip nhiều nhất một câu.",
          "- **Mỗi clip một người nói**; cảnh R (chỗ nằm phục) khóa chung cho clip 5, 7, 9; cảnh A cho clip 2, 3; cảnh N cho clip 11, 12.", "",
          "**Lịch sử:**",
          "- **Sử chép (A):** năm 1288, khi thủy quân Nguyên bị phá ở Bạch Đằng, Thoát Hoan đem bộ binh rút về theo đường Lạng Sơn; Phạm Ngũ Lão phục kích ở ải Nội Bàng, quân Nguyên phải chia nhỏ mà chạy, Thoát Hoan trốn được về nước (*Đại Việt sử ký toàn thư*; Nguyên sử cũng chép việc bị chặn đánh trên đường rút). Thiệt hại các sách chép lệch nhau, video không nêu số.",
          "- **Câu thơ (A):** \"Tam quân tì hổ khí thôn ngưu\" trong bài *Thuật hoài* của Phạm Ngũ Lão; câu dịch quen dùng \"Ba quân khí mạnh nuốt trôi trâu\". Bài thơ không gắn với ngày trận, nên video nói \"từng viết\".",
          "- **Dựng lại:** cách bố trí gỗ đá, cung nỏ, chỗ nằm phục; đêm nghỉ trong rừng. **Hư cấu:** Anh Tư, cai đội, đồng đội trẻ, mọi lời thoại.", "",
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
