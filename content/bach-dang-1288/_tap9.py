#!/usr/bin/env python3
"""Bạch Đằng 1288, tập 9 "Canh một vị tướng": sáng hôm sau trận Bạch Đằng, Anh Tư canh Ô Mã Nhi;
Thoát Hoan rút qua Lạng Sơn, bị đày ra Dương Châu.
Mỗi clip một người nói, lời tiếng Việt đặt đầu prompt, khóa bối cảnh theo cảnh.
Chạy: python3 _tap9.py → bd1288-tap9-canh-tuong.md + bd1288-tap9.plan.txt + Word
"""
import os
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, EPIC, V_NARR, V_CAI, TECH, COMBAT
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

BASE = ("Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. "
        "Vietnam, Trần dynasty, April 1288, the day after the battle of Bạch Đằng, the river between towering limestone "
        "karsts: Trần soldiers with topknots, black-lacquered teeth, brown cotton tunics; captured Yuan war junks with "
        "matting sails. Trần kings and Trần Hưng Đạo never appear. Prisoners are treated with dignity: nobody mocks, hits "
        "or humiliates them; the captured admiral is always shown with respect, calm and dignified, never as a joke. No text, no subtitles, NO FLAGS, BANNERS OR PENNANTS anywhere (also none on mast tops), no "
        "blood, no gore, no dead or drowning bodies, nobody killed on screen, no children.")

OMN = ("the captured Yuan admiral: a broad-shouldered man in his mid-50s with a grey-streaked short beard, hair in a plain "
       "knot, his armor taken off, wearing a plain dark-blue robe, hands loosely tied in front with a soft rope; he sits "
       "upright, calm and silent, mouth CLOSED, he never speaks")

ENT = {
    "capt": ("CAPTURED FLEET: more than four hundred captured Yuan wooden war junks, each about 30 m long with a side rail "
             "about 5 m above the water, three times the height of a man standing beside it; sails furled or torn; they are "
             "moored side by side along both banks for kilometres, small 6 m Trần boats with six rowers towing more of them "
             "in; the nearest junk always has people beside it for scale. Appearance and number only."),
    "river": ("RIVER: the Bạch Đằng is about 600 m wide between 200 m tall limestone karst cliffs and mangroves. "
              "Environment only."),
    "pass": ("PASS: a narrow mountain road about 4 m wide winding through dense jungle between steep forested slopes about "
             "100 m high, mist in the valley; a long column of retreating Yuan foot soldiers in lamellar armor fills the "
             "road for hundreds of metres. Environment and number only."),
}

SCENES = {
    "P": dict(name="Bến sông sáng hôm sau trận",
              lock=("SCENE P (keep IDENTICAL in every clip of this scene): the morning after the battle, calm high tide on the "
                    "Bạch Đằng river between towering karsts, soft mist and golden light; the captured Yuan junks are moored "
                    "side by side along the bank as far as the eye can see; small Trần boats tow more of them in with ropes; "
                    "on the bank, rows of Yuan prisoners sit calmly in the shade with hands loosely tied while Trần soldiers "
                    "give them water; thick stake logs still stick out of the shallows."),
              img=("Epic cinematic shot of a wide river between towering limestone karsts in soft morning mist, hundreds of "
                   "captured big wooden war junks moored side by side along the bank, small boats with rowers towing more in, "
                   "rows of prisoners sitting calmly on the bank being given water, {FACE}, standing on the bank in front "
                   "with a spear, realistic, vertical 9:16."),
              amb=f"calm water, creaking moored hulls, oars, distant voices, gulls, {EPIC} soft and proud"),
    "T": dict(name="Thuyền giam Ô Mã Nhi",
              lock=("SCENE T (keep IDENTICAL in every clip of this scene): inside a moored Trần wooden boat with a curved "
                    f"bamboo-mat roof, warm morning light through the matting; {OMN}, sitting cross-legged on a straw mat at "
                    "the back; Anh Tư sits on a low wooden stool near the opening, a spear leaning on his shoulder; beside Anh Tư sits his fellow guard, a thin young Trần soldier about 20 with a spear, who only listens and never speaks; through "
                    "the opening behind them, the line of captured junks on the river."),
              img=("Cinematic shot inside a moored wooden boat with a curved bamboo-mat roof, warm morning light through the "
                   f"matting, {OMN}, sitting cross-legged on a straw mat, {{FACE}}, sitting on a low wooden stool near the "
                   "opening with a spear on his shoulder, a thin young soldier with a spear beside him, captured war junks visible on the river through the opening, "
                   "realistic, vertical 9:16."),
              amb="water lapping on the hull, creaking rope, distant gulls, quiet"),
    "K": dict(name="Hồi tưởng năm 1285 trên biển",
              lock=("SCENE K (FLASHBACK, faded desaturated grey-sepia colours, soft vignette, like an old memory): the open sea "
                    "off the Đại Việt coast in 1285, grey waves and storm clouds; a Yuan fleet of big wooden war junks with "
                    "matting sails chases a few small boats that are only tiny dots far ahead on the horizon; on the bow of "
                    "the lead junk stands the Yuan admiral in full lamellar armor with a helmet, seen from behind and from "
                    "the side, pointing ahead."),
              img=("Epic cinematic flashback in faded grey-sepia colours: open sea with grey waves and storm clouds, a fleet "
                   "of big wooden war junks with matting sails chasing a few tiny boats far away on the horizon, an admiral "
                   "in lamellar armor seen from behind on the bow pointing ahead, realistic, vertical 9:16."),
              amb=f"wind, crashing waves, creaking sails, distant drums, {EPIC} dark and menacing"),
    "L": dict(name="Đường rừng Lạng Sơn",
              lock=("SCENE L (keep IDENTICAL in every clip of this scene): a narrow mountain road in the jungle of Lạng Sơn "
                    "between steep forested slopes, mist in the valley; a long column of retreating Yuan foot soldiers in "
                    "dusty lamellar armor, some on tired horses, hurries along it; Trần soldiers in brown tunics hide among "
                    "the trees and rocks on both slopes with crossbows and spears."),
              img=("Epic cinematic shot of a narrow mountain road winding through dense jungle between steep forested slopes, "
                   "mist in the valley, a long column of retreating soldiers in dusty lamellar armor and a few tired horses, "
                   "soldiers in brown tunics hidden among the trees on both slopes with crossbows, realistic, vertical 9:16."),
              amb=f"tramping feet, horses, rustling leaves, then sudden shouts and thudding arrows, {EPIC} tense"),
    "Y": dict(name="Đường về Dương Châu",
              lock=("SCENE Y (keep IDENTICAL in every clip of this scene): grey drizzle on a long straight road across flat "
                    "rice fields toward the distant grey walls of a big Chinese walled city; a lone Yuan prince in a plain "
                    "travel cloak rides slowly on a tired horse, seen ONLY from behind; a few guards ride far behind him."),
              img=("Cinematic shot in grey drizzle of a long straight road across flat rice fields toward the distant grey "
                   "walls of a big walled city, a lone rider in a plain travel cloak on a tired horse seen from behind, a few "
                   "guards far behind, realistic, vertical 9:16."),
              amb=f"rain, slow hooves on a wet road, a lonely low string line of {EPIC}"),
    "E": dict(name="Bến sông lúc hoàng hôn",
              lock=("SCENE E: sunset over the Bạch Đằng river, the sky burning orange behind the karsts, the captured junks "
                    "moored along the bank in silhouette, thick stake logs in the shallows; Anh Tư stands on the bank with his "
                    "spear on his shoulder, facing the camera."),
              img=("Epic wide shot at sunset over a wide river between limestone karsts, burning orange sky, hundreds of big "
                   "wooden junks moored along the bank in silhouette, thick stake logs in the shallows, {FACE}, standing on "
                   "the bank with a spear on his shoulder, realistic, vertical 9:16."),
              amb=f"calm water, gulls, the bamboo flute motif of {EPIC}, soft"),
}

CLIPS = [
    dict(scene="P", who="narr", label="Sông Bạch Đằng · sáng hôm sau trận", ent=["capt", "river"],
         line=(0.8, 9.2, "Sáng hôm sau / trận Bạch Đằng. / Thủy triều lên lại, / quân Trần kéo từng chiếc / thuyền giặc vào bờ."),
         cam="grand aerial move, see the spectacle below",
         spec="0-4s the camera glides low over calm water past a thick stake log with a soldier standing on it for scale; 4-10s it rises slowly along the bank, revealing captured 30 m junks moored side by side for kilometres, small six-oar boats towing more in on ropes, rows of prisoners sitting on the bank in the mist",
         end="high aerial of the captured junks lining both banks between the karsts"),
    dict(scene="T", who="cai",
         line=(0.4, 9.2, "Mày canh ông này. / Đây là tướng Ô Mã Nhi. / Không được trêu, / không được bỏ đói. / Giữ lễ cho đàng hoàng."),
         cam="the squad leader in a dark tunic stands in the opening of the boat, speaking down toward the stool where Anh Tư sits off-screen, nodding toward the silent prisoner behind; the prisoner does not move; Anh Tư is out of frame",
         end="the squad leader in the opening, the silent prisoner behind"),
    dict(scene="T", who="tu",
         line=(0.4, 9.2, "Ủa alo, / canh tướng mà tim tao / đập như trống trận. / Ông ấy ngồi thẳng lưng / cả buổi, tao ngồi / năm phút đã mỏi."),
         cam="medium shot of Anh Tư on his stool; he leans toward his young fellow guard beside him and whispers to HIM, turned away from the prisoner, then rubs his own aching back; the fellow guard stifles a smile; the admiral sits calm and upright in the background, mouth closed; only Anh Tư speaks",
         end="Anh Tư rubbing his back, the fellow guard smiling, the admiral calm behind"),
    dict(scene="K", who="narr", chuyen="fadewhite:0.4", ent=["river"],
         line=(0.8, 9.2, "Ô Mã Nhi / là tướng thủy giỏi / nhà Nguyên. / Năm 1285, / ông đuổi vua Trần / ra biển."),
         cam="faded flashback, low over the waves then a crane up behind the admiral, see the spectacle below; the admiral is seen only from behind, his lips are not visible",
         spec="0-4s the camera races just above grey waves among the bows of big junks cutting through the sea, spray across the lens; 4-10s it cranes up behind the admiral on the lead bow as he points far ahead; dozens of junks spread out behind him across the grey sea, the small boats only tiny dots on the horizon",
         end="the admiral from behind pointing at the horizon, the fleet behind him"),
    dict(scene="T", who="tu", chuyen="fadewhite:0.4",
         line=(0.4, 9.2, "Ông ấy dám đuổi / theo vua ra tận biển, / gan thật đấy. / Còn tao thấy sóng to / là say lăn ra rồi."),
         cam="back to warm colour: medium shot of Anh Tư on his stool whispering to his young fellow guard beside him, with real respect in his face, then he mimes feeling seasick and the fellow guard shakes his head with a smile; the admiral sits calm and upright in the background; only Anh Tư speaks",
         end="Anh Tư and the fellow guard, the admiral calm behind"),
    dict(scene="P", who="narr", ent=["capt"],
         line=(0.8, 9.2, "Theo Toàn thư, / quân Trần bắt được / hơn 400 chiến thuyền, / bắt sống Ô Mã Nhi / cùng nhiều tướng giặc."),
         cam="top-down aerial then descending, see the spectacle below",
         spec="straight top-down view of the river: hundreds of captured junks lined up hull to hull along both banks like a wooden city; the camera descends to deck height, gliding past one moored junk where Trần soldiers coil ropes and carry captured spears off in bundles, a man on the deck for scale against the 5 m rail",
         end="low shot along the line of moored junks"),
    dict(scene="P", who="tu",
         line=(0.4, 9.2, "Một trăm… / hai trăm… / ba trăm… / thôi em đếm bằng mắt. / Đếm bằng tay / thì hết ngón từ lâu rồi."),
         cam="medium shot of Anh Tư standing on the bank in front of the moored junks next to two fellow soldiers, pointing at the junks one by one and counting, his finger stops in mid-air; he gives up, shows his ten fingers to his fellow soldiers and shrugs, mild smile; they laugh silently; only Anh Tư speaks",
         end="Anh Tư holding up his ten fingers, the junks behind him"),
    dict(scene="T", who="tu",
         line=(0.4, 9.2, "Mời ông uống nước ạ. / Nước đun sôi rồi, / còn ấm. / Đường còn dài, / ông giữ gìn sức khỏe."),
         cam="Anh Tư bows slightly and politely holds out a clay bowl of water with both hands to the admiral, serious and respectful, no smile; the prisoner looks at him for a moment, takes the bowl with his tied hands, nods once and drinks, mouth closed while Anh Tư speaks; only Anh Tư speaks",
         end="the prisoner holding the bowl, Anh Tư sitting back on his stool"),
    dict(scene="L", who="narr", chuyen="fade:0.5", ent=["pass"],
         line=(0.8, 9.2, "Còn Thoát Hoan / dẫn bộ binh / rút qua Lạng Sơn, / bị phục kích dọc đường, / phải chạy đường rừng / về nước."),
         cam="aerial down into the valley then handheld on the road, see the spectacle below",
         spec="0-4s aerial of the long column filling the winding road; 4-7s a drum sounds from the slope, logs and rocks roll down onto the road ahead and block it, volleys of arrows thud into shields, the column stops and bunches up; 7-10s handheld on the road: soldiers raise shields and push back, a mounted officer in a rich cloak turns his horse off the road, his helmet falls into the mud, and he rides into the jungle with a few guards; no blood, nobody killed",
         end="the helmet lying in the mud on the empty road, the jungle closing behind the riders"),
    dict(scene="Y", who="narr", chuyen="fade:0.5",
         line=(0.8, 9.2, "Về đến nơi, / Hốt Tất Liệt / đày Thoát Hoan / ra Dương Châu, / suốt đời / không cho gặp mặt."),
         cam="slow wide shot from behind the lone rider, then a slow crane up showing the long empty road and the grey city walls far ahead",
         end="the tiny rider on the long road toward the distant grey walls in the rain"),
    dict(scene="T", who="tu", chuyen="fade:0.5",
         line=(0.4, 9.2, "Thua một trận… / cả đời không được / về ăn cơm với bố. / Bố em mà thế, / em ở lại / đo nước luôn."),
         cam="medium shot of Anh Tư on his stool whispering to his young fellow guard beside him, shaking his head slowly, then a mild smile; the fellow guard nods; the admiral sits calm in the background; only Anh Tư speaks",
         end="Anh Tư shaking his head, the prisoner behind"),
    dict(scene="E", who="tu", chuyen="fadeblack:0.6", ent=["capt", "river"],
         line=(1.4, 9.3, "Ông ấy là tướng giỏi, / chỉ tiếc là / đánh nhầm sông. / Sông này em đo / từng tấc rồi. / Tập sau, em nấu cơm."),
         cam="drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot on the bank, spear on his shoulder, looking at the camera, calm, a faint smile",
         spec="0-1.4s the drone rises from behind Anh Tư on the bank, revealing kilometres of captured junks in silhouette along the river at sunset; then it settles back on him",
         end="medium shot of Anh Tư on the bank at sunset, the junks behind him"),
]
WHO = {"tu": "ANH TƯ", "cai": "THE SQUAD LEADER", "narr": "the NARRATOR (off-screen voice-over)"}
NAME = {"tu": "Anh Tư", "cai": "Cai đội", "narr": "Dẫn chuyện"}
VOICE = {"tu": V_TU, "cai": V_CAI, "narr": V_NARR}
PREFIX = {k: "" for k in NAME}


def video_prompt(c):
    """Lời tiếng Việt đặt ĐẦU prompt, rồi mới tới bối cảnh, máy quay, âm thanh (Muse đọc rõ hơn)."""
    a, b, text = c["line"]
    sc = SCENES[c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] or c["scene"] in ("T", "E") else ""
    return " ".join(x for x in [
        tieng_viet(WHO[c["who"]], VOICE[c["who"]], loi_muse(text), a, b),
        "One continuous 10-second shot, no cut.", f"Camera: {c['cam']}.",
        (COMBAT if c["scene"] == "L" else ""),
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ENT[k] for k in c.get("ent", [])), sc["lock"], face, BASE,
        AUDIO.format(amb=sc["amb"]), TECH if c.get("spec") else "",
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


DANG_BAI = """## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
POV: Bạn được giao canh / một vị tướng giặc / bị bắt sống
```

Hook dự phòng:
```
POV: Canh tướng mà tim / đập như trống trận
POV: Đếm thuyền giặc bắt được / hết cả ngón tay
```

**Tiêu đề:**
```
Sau trận Bạch Đằng: canh tướng Ô Mã Nhi | Bạch Đằng 1288 tập 9
```

**Mô tả và hashtag:**
```
Sáng hôm sau trận Bạch Đằng, Anh Tư được giao canh tướng Ô Mã Nhi, vị tướng thủy giỏi của nhà Nguyên. Cai đội dặn: "không được trêu, giữ lễ cho đàng hoàng" 🙏 Hơn 400 chiến thuyền bị bắt, đếm bằng tay hết cả ngón. Còn Thoát Hoan chạy đường rừng về nước, bị đày ra Dương Châu cả đời. Đây là tập 9 của loạt Bạch Đằng 1288. Theo bạn, đối xử tử tế với tướng giặc bị bắt có đúng không? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #omanhi #thoathoan #anhtu
```

**Bình luận ghim:**
```
Tập 10 (tập cuối) ngày mai 19h: thắng rồi, Anh Tư được giao… nấu cơm cho giặc 🍙 Follow để xem trọn loạt!
```

**Mẫu trả lời 60 phút đầu:**
1. (Về Ô Mã Nhi) "Ô Mã Nhi là tướng thủy giỏi của nhà Nguyên; năm 1285 ông từng đem thủy quân đuổi theo vua Trần ra biển. Năm 1288 ông bị bắt sống ở trận Bạch Đằng."
2. (Về số thuyền) "Toàn thư chép quân Trần bắt được hơn 400 chiến thuyền và bắt sống Ô Mã Nhi cùng nhiều tướng Nguyên trong trận Bạch Đằng năm 1288."
3. (Về Thoát Hoan) "Theo Nguyên sử, Hốt Tất Liệt giận vì thua trận, cho Thoát Hoan ra trấn Dương Châu và suốt đời không cho vào chầu."
4. (Về Anh Tư) "Anh Tư, cai đội và mọi lời thoại là hư cấu cho vui; việc bắt tướng, bắt thuyền và Thoát Hoan bị đày là sử chép."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Sau trận Bạch Đằng: canh tướng Ô Mã Nhi | tập 9 #Shorts
```

**Mô tả:**
```
Sáng hôm sau trận Bạch Đằng, Anh Tư được giao canh tướng Ô Mã Nhi bị bắt sống. Hơn 400 chiến thuyền bị bắt; Thoát Hoan chạy đường rừng về nước và bị đày ra Dương Châu. Đây là tập 9 của loạt Bạch Đằng 1288.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Nguyên sử); nhân vật Anh Tư và lời thoại là hư cấu. Đăng ký kênh để xem đủ 10 tập.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #omanhi #anhtu
```

**Thẻ:**
```
trận bạch đằng 1288, ô mã nhi, thoát hoan, hốt tất liệt, dương châu, kháng chiến chống nguyên, trần hưng đạo, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục "Nội dung bị thay đổi" chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có tập 9: canh tướng Ô Mã Nhi 🙏

Sáng hôm sau trận Bạch Đằng, tui được giao canh một vị tướng Nguyên bị bắt sống. Cai đội dặn: không được trêu, giữ lễ cho đàng hoàng. Ông ấy ngồi thẳng lưng cả buổi, còn tui ngồi năm phút đã mỏi 😅

Thuyền giặc bắt được thì hơn 400 chiếc, tui đếm bằng tay hết cả ngón 🖐️

Cả nhà thấy đối xử tử tế với tướng giặc bị bắt có đúng không? 👇

#BachDang1288 #OMaNhi #ThoatHoan #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-tap9"
    md_name = base + "-canh-tuong.md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: POV: Bạn được giao canh / một vị tướng giặc / bị bắt sống", "end: Follow để xem tập cuối / Cơm nắm và hòm thư →",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    trans = sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    total = n * 10 - trans
    md = ["# Bạch Đằng 1288, tập 9: Canh một vị tướng (bản sửa: tôn trọng Ô Mã Nhi)", "",
          f"**Loạt:** Bạch Đằng 1288, 10 tập · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, một bản dùng "
          "chung TikTok, YouTube, Facebook · **cảnh hoành tráng ở clip 1, 4, 6, 9, 12.**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Giọng:** Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc "
          "trầm; cai đội gắt. **Ô Mã Nhi không nói câu nào** (ngậm miệng suốt tập).", "",
          "## Mạch tập", "",
          "- **Sửa 29/11 theo góp ý của anh:** Ô Mã Nhi được tôn trọng như một vị tướng giỏi; cai đội dặn \"giữ lễ cho đàng hoàng\"; Anh Tư mời nước nghiêm túc, không đùa. **Mọi câu đùa của Anh Tư là thì thầm với đồng đội** (một lính trẻ canh cùng, chỉ nghe, không nói) hoặc tự trêu mình, không bao giờ đùa trực tiếp với Ô Mã Nhi. Bỏ câu \"lên trời cũng đuổi\" khỏi lời thoại.",
          "- **Trò cười chính:** canh tướng mà tim đập như trống trận, ông ấy ngồi thẳng lưng cả buổi còn mình ngồi năm phút đã mỏi (clip 3); khâm phục ông dám đuổi ra tận biển, còn mình thấy sóng to là say (clip 5); đếm thuyền bắt được hết cả ngón tay (clip 7); nghe chuyện Thoát Hoan bị đày: \"bố em mà thế, em ở lại đo nước luôn\" (clip 11).",
          "- **Cảnh hoành tráng:** bãi thuyền bắt được dài hàng cây số (clip 1, 6); hồi tưởng năm 1285 hạm đội đuổi trên biển, màu bạc như ký ức (clip 4); phục kích đường rừng Lạng Sơn, gỗ đá lăn chặn đường, Thoát Hoan bỏ đường chính chạy vào rừng, rơi mũ (clip 9, giao tranh thực tế như tập 8); con đường mưa về Dương Châu (clip 10).",
          "- **Câu trending:** \"Ủa alo\" (clip 3); mỗi clip nhiều nhất một câu, chỉ Anh Tư nói.",
          "- **Mỗi clip một người nói**; cảnh T (thuyền giam) khóa chung bối cảnh cho clip 2, 3, 5, 8, 11.",
          "- **Tôn trọng tù binh:** không trêu, không đánh, không bêu riếu; không nhắc chuyện Ô Mã Nhi chết đuối về sau. Vua Trần, Hưng Đạo vương không xuất hiện; Thoát Hoan chỉ thấy từ sau lưng.", "",
          "**Lịch sử:**",
          "- **Sử chép (A):** trận Bạch Đằng tháng 4/1288 quân Trần bắt được hơn 400 chiến thuyền, bắt sống Ô Mã Nhi cùng nhiều tướng (*Đại Việt sử ký toàn thư*). Thoát Hoan đem bộ binh rút qua Lạng Sơn, bị chặn đánh dọc đường, chạy về nước; Hốt Tất Liệt cho ra trấn Dương Châu, suốt đời không cho vào chầu (*Nguyên sử*).",
          "- **Sử chép (A):** năm 1285 Ô Mã Nhi đem thủy quân đuổi theo vua Trần ra biển. Câu truyền tụng \"lên trời cũng đuổi\" (chưa thấy nguyên văn trong *Toàn thư*, mức C) **không dùng** trong bản sửa.",
          "- **Dựng lại:** cách kéo thuyền vào bờ, cảnh phục kích gỗ đá lăn, con đường về Dương Châu. **Hư cấu:** Anh Tư, cai đội, mọi lời thoại, bát nước.", "",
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
