#!/usr/bin/env python3
"""Bạch Đằng 1288, tập 10 (khép loạt) "Cơm nắm và hòm thư": nhà Trần giảng hòa, trả tù binh; đốt hòm thư xin hàng.
Mỗi clip một người nói, lời tiếng Việt đặt đầu prompt, khóa bối cảnh theo cảnh.
Chạy: python3 _tap10.py → bd1288-tap10-com-nam-hom-thu.md + bd1288-tap10.plan.txt + Word
"""
import os
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, EPIC, V_NARR, V_CAI, TECH
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

BASE = ("Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. "
        "Vietnam, Trần dynasty, after the victory of Bạch Đằng 1288, peaceful early spring: Trần soldiers with topknots, "
        "black-lacquered teeth, brown cotton tunics; Yuan prisoners in plain robes, their armor taken off. Trần kings and "
        "Trần Hưng Đạo never appear. Prisoners are treated with dignity: nobody mocks, hits or humiliates them. No text, no "
        "subtitles, no readable writing anywhere (papers show only blurred ink marks), NO FLAGS, BANNERS OR PENNANTS anywhere "
        "(also none on mast tops), no blood, no gore, no dead bodies, nobody hurt, no children.")

ENT = {
    "kitchen": ("KITCHEN: a long open-air army kitchen on the riverbank, about 100 m long: two rows of huge cast-iron rice "
                "pots, each about 1.2 m across and waist-high on a man, over wood fires; columns of white steam rising higher "
                "than the bamboo roofs; about two hundred cooks. Appearance and number only."),
    "pier": ("PIER: a long wooden pier on a wide river between limestone karsts; about thirty big Yuan wooden junks, each "
             "about 30 m long with a side rail about 5 m above the water, wait in a line to carry prisoners home; hundreds "
             "of prisoners walk in calm orderly lines toward them. Appearance and number only."),
    "fire": ("BONFIRE: a big bonfire about 3 m tall in the middle of a wide camp yard, ringed by stones, sparks rising high "
             "into the dusk sky; Trần soldiers stand in a wide circle at a respectful distance. Appearance only."),
}

SCENES = {
    "K": dict(name="Bếp quân bên bến sông",
              lock=("SCENE K (keep IDENTICAL in every clip of this scene): early spring morning in a long open-air army kitchen "
                    "on the riverbank under bamboo-and-thatch roofs; two rows of huge iron rice pots steaming over wood fires, "
                    "stacks of fresh green banana leaves and baskets of cooked rice on long bamboo tables; soldiers cook and "
                    "shape rice balls; the squad leader in a dark tunic stands by the nearest pot; Anh Tư works at the table "
                    "in front."),
              img=("Cinematic shot of a long open-air army kitchen on a riverbank under bamboo and thatch roofs in early "
                   "spring morning light, two rows of huge iron rice pots steaming over wood fires, stacks of green banana "
                   "leaves and baskets of rice on long bamboo tables, a gruff squad leader in a dark tunic by the nearest "
                   "pot, {FACE}, at the table in front shaping a rice ball, realistic, vertical 9:16."),
              amb=f"crackling fires, bubbling pots, steam hissing, wooden ladles, quiet voices, {EPIC} soft and warm"),
    "L": dict(name="Bãi lau giấu chum gạo",
              lock=("SCENE L (keep IDENTICAL in every clip of this scene): a wide field of tall reeds on the riverbank in the "
                    "morning, the reeds taller than a man; Anh Tư stands in a muddy patch he has dug with a hoe, small heaps "
                    "of fresh earth all around him."),
              img=("Cinematic shot of a wide field of tall reeds on a riverbank in morning light, {FACE}, standing with a hoe "
                   "in a muddy patch surrounded by small heaps of freshly dug earth, realistic, vertical 9:16."),
              amb="rustling reeds, birds, a hoe hitting earth"),
    "B": dict(name="Bến trả tù binh",
              lock=("SCENE B (keep IDENTICAL in every clip of this scene): a bright spring morning at a long wooden pier on the "
                    "wide river between limestone karsts; a line of big Yuan junks waits; hundreds of Yuan prisoners in plain "
                    "robes, hands free, walk in calm orderly lines toward them; Trần soldiers stand at the pier and hand each "
                    "man a rice ball wrapped in green banana leaf; Anh Tư stands at the front of the pier with a basket of "
                    "rice balls."),
              img=("Epic cinematic shot of a long wooden pier on a wide river between limestone karsts on a bright spring "
                   "morning, a line of big wooden junks waiting, hundreds of men in plain robes walking in calm orderly lines "
                   "toward them, soldiers in brown tunics handing out rice balls wrapped in banana leaves, {FACE}, at the "
                   "front of the pier with a basket of rice balls, realistic, vertical 9:16."),
              amb=f"footsteps on wooden planks, water, creaking ropes, gulls, {EPIC} gentle and noble"),
    "F": dict(name="Sân doanh trại, đống lửa lúc chập tối",
              lock=("SCENE F (keep IDENTICAL in every clip of this scene): dusk in a wide camp yard, a big bonfire burning in a "
                    "ring of stones, orange light on everyone; a heavy old wooden box with a brass lock sits on the ground; "
                    "the squad leader in a dark tunic and Anh Tư stand by it; soldiers stand in a wide circle behind."),
              img=("Cinematic shot at dusk in a wide camp yard, a big bonfire in a ring of stones, orange light, a heavy old "
                   "wooden box with a brass lock on the ground, a gruff squad leader in a dark tunic, {FACE}, standing by "
                   "the box, soldiers in a wide circle behind, realistic, vertical 9:16."),
              amb=f"crackling bonfire, wind, distant insects, {EPIC} low and solemn"),
    "D": dict(name="Bình minh trên sông Bạch Đằng",
              lock=("SCENE D: dawn over the Bạch Đằng river between towering karsts, pink and gold sky, mist on the calm "
                    "water, a few old stake logs in the shallows; a small grey heap of cold ashes on the bank with one thin "
                    "line of smoke; Anh Tư sits on a rock beside it facing the camera, his spear lying next to him."),
              img=("Epic wide shot at dawn over a wide calm river between towering limestone karsts, pink and gold sky, mist "
                   "on the water, a few old stake logs in the shallows, a small heap of cold ashes with a thin line of smoke "
                   "on the bank, {FACE}, sitting on a rock beside it with his spear lying next to him, realistic, vertical 9:16."),
              amb=f"calm water, dawn birds, the bamboo flute motif of {EPIC}, soft and full"),
}

CLIPS = [
    dict(scene="K", who="cai", label="Đại Việt · sau trận Bạch Đằng",
         line=(0.4, 9.2, "Nấu cơm. / Nhiều vào. / Nồi to nhất / mang hết ra đây. / Hôm nay cả bếp / không ai được nghỉ."),
         cam="the squad leader by a huge steaming pot slaps its rim and gives the order, pointing down the long row of pots; Anh Tư is out of frame",
         end="the squad leader by the steaming pot, the long kitchen behind"),
    dict(scene="K", who="tu",
         line=(0.4, 9.2, "Nấu nhiều thế này / cho quân mình ạ? / Hay là có tiệc? / Em xin trước / miếng cơm cháy nhé."),
         cam="medium shot of Anh Tư at the table, rice on his hands, he looks at the many pots, then asks hopefully; nobody else speaks",
         end="Anh Tư holding a half-shaped rice ball, hopeful"),
    dict(scene="K", who="cai",
         line=(0.4, 9.2, "Không phải tiệc. / Nấu cho người về nhà. / Mỗi người một nắm, / gói lá chuối, / không được thiếu ai."),
         cam="the squad leader shakes his head, picks up a banana leaf and puts it firmly on the table; Anh Tư is out of frame",
         end="the squad leader holding up a banana leaf"),
    dict(scene="L", who="tu", chuyen="fade:0.5",
         line=(0.4, 9.2, "Gạo nhà em / chôn từ hồi / bỏ kinh thành… / đào cả bãi lau / mới thấy. / Đỉnh nóc, kịch trần!"),
         cam="Anh Tư digs with his hoe among the tall reeds, out of breath, then his hoe hits something with a clunk; he kneels and pulls the rim of a clay jar out of the mud, then grins at the camera, mild smile",
         end="Anh Tư kneeling with the muddy clay jar of rice"),
    dict(scene="K", who="narr", chuyen="fade:0.5", ent=["kitchen"],
         line=(0.8, 9.2, "Nhà Trần / chủ động giảng hòa, / trả tù binh về nước. / Cả bếp quân / nấu cơm tiễn người đi."),
         cam="grand crane move over the kitchen, see the spectacle below",
         spec="0-4s close on a 1.2 m pot as its heavy wooden lid is lifted by two men and a cloud of steam bursts up past the lens; 4-10s the camera cranes up through the steam above the bamboo roofs, revealing the 100 m kitchen with two rows of steaming pots and long tables where two hundred soldiers shape rice balls and wrap them in banana leaves, the river and karsts beyond",
         end="high shot of the whole kitchen under columns of white steam"),
    dict(scene="K", who="tu",
         line=(0.4, 9.2, "Năm ngoái họ / gửi gạo sang… / năm nay em / gửi cơm về. / Gói kỹ vào, / đi đường xa đấy."),
         cam="close on Anh Tư's hands carefully wrapping a rice ball in a green banana leaf and tying it with a thin strip, then medium shot as he speaks to the camera, mild smile; nobody else speaks",
         end="Anh Tư placing the wrapped rice ball on a big stack"),
    dict(scene="B", who="narr", chuyen="fade:0.5", ent=["pier"],
         line=(0.8, 9.2, "Từng hàng tù binh / xuống thuyền về nước. / Mỗi người / mang theo một nắm cơm / gói lá chuối."),
         cam="aerial along the pier then down to the planks, see the spectacle below",
         spec="0-5s a slow aerial along the river: hundreds of men in plain robes walk in calm lines along the pier to the waiting 30 m junks, a man beside each hull for scale; 5-10s the camera descends to plank level: one Trần soldier after another hands a banana-leaf rice ball to each prisoner as he passes; the junks raise their matting sails one by one",
         end="the first junks raising their sails, the lines of men still boarding"),
    dict(scene="B", who="tu",
         line=(0.4, 9.2, "Đi đường xa, / ăn cho chắc dạ. / Về đến nhà / thì ở nhà nhé… / đừng quay lại nhé."),
         cam="medium shot: Anh Tư hands a rice ball with both hands to a tired adult Yuan prisoner in a plain robe; the man takes it, looks at him for a moment and bows his head, mouth closed; only Anh Tư speaks",
         end="the prisoner bowing his head with the rice ball, Anh Tư nodding"),
    dict(scene="F", who="cai", chuyen="fadeblack:0.5",
         line=(0.4, 9.2, "Hòm này / đem đốt ngay. / Không được mở, / không được đọc, / một chữ thôi / cũng không được nhìn."),
         cam="the squad leader taps the heavy wooden box with his foot and gives the order, firm, looking straight down toward Anh Tư out of frame; the bonfire burns behind him",
         end="the squad leader beside the box, the bonfire behind"),
    dict(scene="F", who="tu",
         line=(0.4, 9.2, "Dạ, em có biết chữ đâu ạ. / Cầm ngược / em cũng không biết. / Việc này / em làm tốt nhất đội."),
         cam="a loose sheet of paper with only blurred ink marks has slipped out of the box; Anh Tư picks it up, holds it upside down, turns it, squints, shrugs, then speaks to the camera with a mild smile; nobody else speaks",
         end="Anh Tư holding the paper upside down"),
    dict(scene="F", who="narr", ent=["fire"],
         line=(0.8, 9.2, "Theo Toàn thư, / đó là hòm thư / xin hàng giặc. / Thượng hoàng cho đốt hết… / để yên lòng người."),
         cam="low angle near the fire then a slow rise into the night sky, see the spectacle below",
         spec="0-4s two soldiers lift the heavy box and tip it into the bonfire, the bundles of papers spill into the flames unopened; 4-7s the fire roars up, a great column of sparks rises; 7-10s the camera rises with the sparks above the circle of silent soldiers into the dark blue sky until the yard is a small glowing ring",
         end="a small ring of firelight far below in the dark camp"),
    dict(scene="D", who="tu", chuyen="fadeblack:0.6", ent=[],
         line=(1.4, 9.3, "Đốt đi… / để khỏi phải biết / ai từng run sợ. / Giặc không sang nữa, / loạt Bạch Đằng hết rồi. / Cảm ơn các bác!"),
         cam="drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot on his rock by the ashes, looking at the camera, calm and warm, a faint smile, and at the end he raises one hand in a small goodbye",
         spec="0-1.4s the drone glides low over the calm misty river at dawn past the old stake logs and settles on Anh Tư sitting by the ashes",
         end="Anh Tư raising one hand in goodbye, the dawn river behind him"),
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
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ENT[k] for k in c.get("ent", [])), sc["lock"], face, BASE,
        AUDIO.format(amb=sc["amb"]), TECH if c.get("spec") else "",
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


DANG_BAI = """## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Thắng rồi / bạn được giao / nấu cơm cho giặc
```

Hook dự phòng:
```
POV: Được giao đốt một hòm thư / mà không được đọc
POV: Tập cuối Bạch Đằng 1288
```

**Tiêu đề:**
```
Thắng rồi, nấu cơm tiễn giặc về | Bạch Đằng 1288 tập 10 (tập cuối)
```

**Mô tả và hashtag:**
```
Tập cuối loạt Bạch Đằng 1288 🍙 Thắng rồi, Anh Tư được giao… nấu cơm cho tù binh về nước. Rồi cai đội đưa một hòm thư: "đốt, không được đọc". Theo Toàn thư, đó là hòm thư xin hàng giặc, Thượng hoàng cho đốt hết để yên lòng người. Cảm ơn cả nhà đã theo Anh Tư suốt 10 tập! Theo bạn, đốt hòm thư mà không đọc là đúng hay sai? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #nhatran #anhtu
```

**Bình luận ghim:**
```
Hết loạt Bạch Đằng 1288 rồi 🙏 Cả nhà muốn Anh Tư xuyên về sự kiện nào tiếp theo? Bình luận để em làm loạt mới nhé 👇
```

**Mẫu trả lời 60 phút đầu:**
1. (Về hòm thư) "Theo Đại Việt sử ký toàn thư, khi giặc thua, quân ta thu được một hòm biểu xin hàng của những người từng theo giặc; Thượng hoàng sai đốt đi để yên lòng những người còn phân vân (nguyên văn chữ Hán: 以安反側)."
2. (Về trả tù binh) "Sau chiến thắng, nhà Trần chủ động giảng hòa và trả tù binh về nước, để giữ hòa bình lâu dài với nhà Nguyên."
3. (Về kết cục) "Sau năm 1288 nhà Nguyên không sang đánh Đại Việt nữa."
4. (Về Anh Tư) "Anh Tư, cai đội và lời thoại là hư cấu; việc trả tù binh và đốt hòm thư là sử chép."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Thắng rồi, nấu cơm tiễn giặc về | Bạch Đằng 1288 tập cuối #Shorts
```

**Mô tả:**
```
Tập cuối loạt Bạch Đằng 1288: nhà Trần giảng hòa, trả tù binh về nước, và đốt hòm thư xin hàng giặc mà không đọc để yên lòng người. Cảm ơn mọi người đã xem đủ 10 tập!

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #nhatran #anhtu
```

**Thẻ:**
```
trận bạch đằng 1288, trả tù binh, đốt hòm thư, thượng hoàng trần thánh tông, nhà trần, kháng chiến chống nguyên, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục "Nội dung bị thay đổi" chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay là tập cuối loạt Bạch Đằng 1288 🍙

Thắng rồi, tui tưởng được ăn tiệc… ai ngờ được giao nấu cơm cho tù binh mang về nước 😅

Rồi cai đội đưa tui một hòm thư: "Đốt. Không được đọc." May mà tui không biết chữ 😎

Cảm ơn cả nhà đã theo tui suốt 10 tập! Cả nhà muốn tui xuyên về sự kiện nào tiếp theo? 👇

#BachDang1288 #NhaTran #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-tap10"
    md_name = base + "-com-nam-hom-thu.md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: POV: Thắng rồi / bạn được giao / nấu cơm cho giặc", "end: Hết loạt Bạch Đằng 1288 / Cảm ơn cả nhà!",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    trans = sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    total = n * 10 - trans
    md = ["# Bạch Đằng 1288, tập 10 (tập cuối): Cơm nắm và hòm thư", "",
          f"**Loạt:** Bạch Đằng 1288, 10 tập · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, một bản dùng "
          "chung TikTok, YouTube, Facebook · **cảnh hoành tráng ở clip 5, 7, 11, 12.**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Giọng:** Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc "
          "trầm; cai đội gắt. Tù binh không nói câu nào.", "",
          "## Mạch tập", "",
          "- **Trò cười chính:** thắng rồi, Anh Tư tưởng có tiệc, xin trước miếng cơm cháy… hóa ra nấu cơm cho tù binh về nhà. Đào cả bãi lau mới thấy chum gạo chôn từ hồi bỏ kinh thành (nối tập 5). \"Năm ngoái họ gửi gạo sang, năm nay em gửi cơm về\" (nối tập 4, đoàn thuyền lương bị bắt). Hòm thư \"không được đọc\": Anh Tư cầm ngược tờ giấy, \"việc này em làm tốt nhất đội\".",
          "- **Cảnh hoành tráng:** bếp quân dài 100 m, hai dãy nồi lớn bốc hơi (clip 5); bến trả tù binh, hàng trăm người xuống thuyền, thuyền kéo buồm (clip 7); hòm thư đổ vào lửa, cột tia lửa bay lên trời đêm (clip 11); bình minh trên sông Bạch Đằng, cọc cũ còn trong nước (clip 12).",
          "- **Câu trending:** \"Đỉnh nóc, kịch trần!\" (clip 4); mỗi clip nhiều nhất một câu, chỉ Anh Tư nói.",
          "- **Mỗi clip một người nói**; cảnh K (bếp quân) khóa chung cho clip 1, 2, 3, 5, 6; cảnh F (đống lửa) cho clip 9, 10, 11.",
          "- **Khép loạt:** clip 12 Anh Tư nói câu chốt rồi chào khán giả, giơ tay tạm biệt. Bình luận ghim hỏi khán giả muốn xem sự kiện nào tiếp theo.",
          "- **Tôn trọng tù binh:** không trêu, không bêu riếu; giấy trong hòm không có chữ đọc được; Thượng hoàng không xuất hiện.", "",
          "**Lịch sử:**",
          "- **Sử chép (A):** sau chiến thắng 1288, nhà Trần chủ động giảng hòa, trả tù binh về nước; từ đó nhà Nguyên không sang đánh Đại Việt nữa.",
          "- **Sử chép (A, Toàn thư):** khi giặc thua, quân ta thu được một hòm (tráp) biểu xin hàng của những người từng theo giặc; Thượng hoàng sai đốt đi \"để yên lòng kẻ phản trắc\" (以安反側). Soát ngày 29/11/2026 qua bản chữ Hán và phiên âm; nên đối chiếu thêm bản dịch Nxb. Khoa học xã hội trước khi trích nguyên câu tiếng Việt.",
          "- **Dựng lại:** bếp quân, cơm nắm gói lá chuối, cách tiễn tù binh ở bến, đống lửa. **Hư cấu:** Anh Tư, cai đội, mọi lời thoại, chum gạo.", "",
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
