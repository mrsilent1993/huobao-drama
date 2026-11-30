#!/usr/bin/env python3
"""Bạch Đằng 1288, tập 7 (làm lại 30/11) "Thề thắng, đi thua": mở bằng Anh Tư tập diễn thua; hồi tưởng nồi nước thơm
(giải câu đố trailer) và lời thề sông Hóa; quân Thánh Dực của Nguyễn Khoái khiêu chiến, giả thua, nhử hạm đội vào sông;
dừng đúng lúc hạm đội đi qua bãi cọc còn ngập (nước rút để dành tập 8).
Chạy: python3 _tap7.py → bd1288-tap7-the-thang-di-thua.md + bd1288-tap7.plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, BASE, COMBAT, ENT, EPIC, TECH, V_CAI, V_NARR
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))

V_HD = ("a deep, resonant, unhurried male voice in his late 50s, Northern Vietnamese accent, grave and absolutely "
        "certain; he is seen ONLY from behind, his face and mouth never visible")

SCENES = {
    "T": dict(name="Thuyền nhẹ trong sương, Anh Tư tập diễn thua",
              lock=("SCENE T (keep IDENTICAL in every clip of this scene): pre-dawn blue light at the Bạch Đằng river mouth, "
                    "thick mist on the water, karst silhouettes; a small light Trần war boat, about 6 m long, with six "
                    "rowers; Anh Tư sits at an oar in the middle; other light boats wait in a line behind in the mist."),
              img=("Cinematic shot in pre-dawn blue light at a misty river mouth, limestone karst silhouettes, a small light "
                   "wooden war boat with six rowers, {FACE}, sitting at an oar in the middle, more small boats waiting in a "
                   "line behind in the mist, realistic, vertical 9:16."),
              amb="quiet water, creaking oars, distant gulls, very low drums"),
    "A": dict(name="Sân sau phủ, nồi nước thơm (hồi tưởng)",
              lock=("SCENE A (FLASHBACK, warm golden colours, soft edges; keep IDENTICAL in every clip of this scene): the back "
                    "courtyard of a great Trần prince's residence in late-afternoon light, dark wooden halls with red-lacquered "
                    "pillars, an old frangipani tree; a huge bronze cauldron steaming over a wood fire, pomelo leaves and herbs "
                    "floating in the fragrant water; a large wooden bathing tub on stone slabs; two Trần lords in dark silk "
                    "robes, seen ONLY from behind: one pours water with a wooden scoop over the shoulders of the other, who "
                    "sits fully robed; Anh Tư tends the fire with a long wooden ladle."),
              img=("Cinematic warm golden shot of the back courtyard of a great medieval Vietnamese residence, red-lacquered "
                   "pillars, an old frangipani tree, a huge steaming bronze cauldron with pomelo leaves and herbs, a large "
                   "wooden bathing tub, two lords in dark silk robes seen only from behind, {FACE}, tending the fire with a "
                   "long ladle, realistic, vertical 9:16."),
              amb="crackling wood fire, bubbling water, birds in the frangipani, a soft bamboo flute melody"),
    "B": dict(name="Vượt sông Hóa (hồi tưởng)",
              lock=("SCENE B (FLASHBACK, keep IDENTICAL in every clip of this scene): the Hóa river on a bright windy morning, "
                    "a wide brown river between green banks and karst hills; hundreds of boats carrying thousands of Trần "
                    "soldiers cross behind; in the foreground a small wooden ferry: Trần Hưng Đạo in a dark robe and black "
                    "sash stands at the prow, seen ONLY from behind; Anh Tư rows at the stern with a long oar."),
              img=("Epic shot of a wide brown river on a bright windy morning, hundreds of boats carrying thousands of "
                   "soldiers crossing behind, in the foreground a small wooden ferry with a general in a dark robe seen only "
                   "from behind at the prow, {FACE}, rowing at the stern with a long oar, realistic, vertical 9:16."),
              amb=f"wind, water, thousands of oars, {EPIC} rising slowly"),
    "D": dict(name="Cửa sông: khiêu chiến, giả thua, rượt đuổi",
              lock=("SCENE D (keep IDENTICAL in every clip of this scene): sunrise over the wide Bạch Đằng estuary between "
                    "towering karsts, sea mist lifting; a line of small light Trần war boats of the Thánh Dực army facing the "
                    "sea; out of the mist comes the vast Yuan fleet, more than a hundred big junks with matting sails in a wide "
                    "front. Anh Tư rows in one of the small boats."),
              img=("Epic sunrise shot over a wide estuary between towering limestone karsts, sea mist lifting, a line of small "
                   "light war boats facing a vast fleet of big wooden junks with matting sails emerging from the mist, "
                   "{FACE}, rowing in one of the small boats, realistic, vertical 9:16."),
              amb=f"rushing water, hundreds of oars, creaking sails, distant war drums, {EPIC} driving hard"),
    "E": dict(name="Nước lên che bãi cọc",
              lock=("SCENE E: late morning, full high tide on the Bạch Đằng river between karsts: smooth golden water covers "
                    "the whole hidden stake field, only faint ripples where the tips lie just beneath; the great Yuan fleet "
                    "sails deeper upriver right over them; on the far bank in the reeds, the small light boats are pulled up "
                    "and Anh Tư stands beside his boat, panting."),
              img=("Epic aerial at full high tide over a wide river between karsts, smooth golden water with faint ripples "
                   "over hidden stake tips, a great fleet of wooden junks sailing upriver over them, small boats pulled up in "
                   "the reeds on the far bank, {FACE}, standing beside his boat, realistic, vertical 9:16."),
              amb=f"calm water, creaking hulls, gulls, {EPIC} holding one long tense note"),
}


def C(scene, who, a, b, text, cam, **kw):
    return dict(scene=scene, who=who, line=(a, b, text), cam=cam, **kw)


CLIPS = [
    C("T", "tu", 0.4, 9.2, "Hôm nay được lệnh thua. / Tập lần cuối: / mặt hoảng, tay run, / làm rơi mái chèo… / Ơ, rơi thật rồi!",
      "medium shot of Anh Tư at his oar in the blue mist rehearsing a scared face for the camera, shaking his hands, then pretending to drop his oar, which really slips into the water; he grabs for it, too late; the rowers around him stare; only Anh Tư speaks",
      label="Cửa sông Bạch Đằng · rạng sáng 9/4/1288", end="Anh Tư leaning over the side reaching for the floating oar"),
    C("A", "narr", 0.8, 9.2, "Sử chép, / Hưng Đạo vương / với Quang Khải / vốn không hòa thuận. / Ông tự tay tắm / cho Quang Khải, làm lành.",
      "slow push-in from behind the two lords at the wooden tub: one gently pours a scoop of fragrant water over the shoulders of the other, steam rising in the golden light; no faces visible; nobody's lips move",
      chuyen="fadewhite:0.4", label="Hồi tưởng · nồi nước thơm", end="the two lords from behind in the steam"),
    C("A", "tu", 0.4, 9.2, "Giận nhau mấy chục năm… / làm lành bằng chậu nước. / Em với vợ giận nhau, / đun cả nồi, / vợ vẫn chưa thèm nhìn.",
      "medium shot of Anh Tư alone by the fire, ladle in hand, eyebrows raised, a faint smile; the lords are out of frame; only Anh Tư speaks",
      end="Anh Tư stirring the cauldron"),
    C("B", "narr", 0.8, 9.2, "Rồi Hưng Đạo vương / dẫn quân ra Bạch Đằng. / Qua sông Hóa, / trước hàng vạn quân, / ông thề.",
      "grand aerial, see the spectacle below; the general is seen only from behind", chuyen="fade:0.5", ent=["boats"],
      spec="0-5s a high aerial over the wide brown river: hundreds of boats packed with soldiers cross at once, their wakes weaving a pattern on the water; 5-10s the camera descends toward the small ferry in front, where the general stands alone at the prow, seen only from behind, his dark robe moving in the wind",
      end="the general from behind at the prow, the fleet crossing behind"),
    C("B", "hd", 1.2, 8.8, "Trận này không phá xong / giặc Nguyên… / thì ta không về / đến sông này nữa!",
      "from behind Trần Hưng Đạo at the prow as he raises his hand over the water and speaks each word slowly and gravely; one deep drum beat at the end; his face never visible; the oarsman is out of frame"),
    C("B", "tu", 0.4, 9.2, "Ông thề không về / khúc sông này… / còn em / tối phải chèo đò về. / Thề thì oai, / chèo thì mỏi.",
      "medium shot of Anh Tư alone at the stern, still rowing, swallowing, then glancing at the camera with a tired mild smile; the general is out of frame; only Anh Tư speaks",
      end="Anh Tư rowing on"),
    C("D", "narr", 0.8, 9.2, "Sáng 9 tháng 4, / từ phía biển, / hạm đội Ô Mã Nhi / hiện ra trong sương. / Quân Thánh Dực / của Nguyễn Khoái chờ sẵn.",
      "low on the water then rising, see the spectacle below", chuyen="fadewhite:0.4", ent=["fleet", "boats"],
      spec="0-4s close to the water among the small boats waiting in silence, oars raised, a man's breath visible in the cold air; 4-10s the camera rises as the sea mist lifts and, one after another, dozens of huge junk bows and 20 m sails loom out of the mist in a wide front, dwarfing the line of small boats",
      end="the vast fleet looming out of the mist over the small boats"),
    C("D", "tu", 0.4, 9.2, "Người ta đi đánh / thì hô xung phong… / bọn em đi đánh / để chuẩn bị chạy. / Căng đét!",
      "medium shot of Anh Tư rowing toward the fleet with the other rowers, glancing over his shoulder at the giant sails, then at the camera; only Anh Tư speaks",
      end="Anh Tư rowing toward the fleet"),
    C("D", "narr", 0.8, 9.2, "Bắn vài loạt tên, / quân Trần quay thuyền / giả thua bỏ chạy. / Hạm đội giặc / đuổi theo vào sông.",
      "racing camera on the water then a sweeping aerial, see the spectacle below", combat=True, ent=["fleet", "boats"],
      spec="the small boats close in and loose two quick volleys of arrows that thud into the junks' sails; then on a shout they all spin around together and flee upriver, oars flashing; the vast fleet surges after them, bow waves foaming, a few arrows splashing harmlessly behind the small boats; nobody is hit",
      end="the small boats fleeing upriver ahead of the wall of junks"),
    C("D", "tu", 0.4, 9.2, "Chạy chậm thôi các bác! / Chạy nhanh quá / giặc lại không theo. / Trăm thuyền đuổi / một thuyền em… / thua cũng phải có nghề.",
      "tracking shot alongside Anh Tư rowing hard, he glances back at the wall of sails closing in and waves at the other rowers to slow down a little; only Anh Tư speaks",
      end="Anh Tư rowing, the sails close behind"),
    C("E", "narr", 0.8, 9.2, "Nước triều đang lên, / che kín bãi cọc. / Cả hạm đội / đi qua / mà không ai biết / dưới mặt sông có gì.",
      "slow aerial descending to the water then underwater, see the spectacle below", chuyen="fade:0.5", ent=["stake", "fleet"],
      spec="0-5s a slow aerial descends as the great fleet glides over smooth golden water with faint ripples; 5-10s the camera dips below the surface: the dark hulls of 30 m junks pass silently just above the tips of thick stake logs hidden in the murky water",
      end="dark hulls passing just above the hidden stake tips"),
    C("E", "tu", 1.4, 9.3, "Được lệnh thua… / mà phải thua cho khéo. / Thua xong rồi đấy. / Giờ đến lượt / nước sông làm việc.",
      "drone rise and settle, see the spectacle below; when Anh Tư speaks he is in a medium shot beside his boat in the reeds, catching his breath, then looking at the camera, calm, a faint smile",
      chuyen="fadeblack:0.6", spec="0-1.4s the drone rises from the reeds showing the whole fleet sailing deeper into the river bend, then settles on Anh Tư",
      end="Anh Tư beside his boat, the fleet passing behind the reeds"),
]
WHO = {"tu": "ANH TƯ", "hd": "TRẦN HƯNG ĐẠO (seen only from behind)", "cai": "THE SQUAD LEADER",
       "narr": "the NARRATOR (off-screen voice-over)"}
NAME = {"tu": "Anh Tư", "hd": "Trần Hưng Đạo", "cai": "Cai đội", "narr": "Dẫn chuyện"}
VOICE = {"tu": V_TU, "hd": V_HD, "cai": V_CAI, "narr": V_NARR}
PREFIX = {"tu": "", "hd": "Trần Hưng Đạo: / ", "cai": "", "narr": ""}


def video_prompt(c):
    """Lời tiếng Việt đặt ĐẦU prompt, rồi mới tới bối cảnh, máy quay, âm thanh (Muse đọc rõ hơn)."""
    a, b, text = c["line"]
    sc = SCENES[c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] else ""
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
POV: Cả quân thề / phải thắng… / còn bạn được lệnh thua
```

Hook dự phòng:
```
POV: Tập diễn thua / rơi mái chèo thật
POV: Trăm thuyền đuổi / một thuyền bạn
```

**Tiêu đề:**
```
Thề thắng, đi thua: nhử hạm đội vào sông Bạch Đằng | Bạch Đằng 1288 tập 7
```

**Mô tả và hashtag:**
```
Cả quân thề phải thắng… còn Anh Tư được lệnh thua, mà phải thua cho khéo 😅 Qua sông Hóa, Hưng Đạo vương thề: trận này không phá xong giặc Nguyên thì không về sông này nữa. Sáng 9/4/1288, quân Thánh Dực của Nguyễn Khoái khiêu chiến rồi giả thua, nhử hạm đội Ô Mã Nhi vào sông lúc triều lên, ngay trên bãi cọc còn ngập. Đây là tập 7 của loạt Bạch Đằng 1288. Theo bạn, giả thua khó hơn hay đánh thật khó hơn? 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp #bachdang1288 #tranhungdao #nguyenkhoai #anhtu
```

**Bình luận ghim:**
```
Tập 8 ngày mai 19h: thủy triều đổi chiều 🌊 Follow để không lỡ tập nào!
```

**Mẫu trả lời 60 phút đầu:**
1. (Về lời thề) "Qua sông Hóa, Hưng Đạo vương thề: trận này không phá xong giặc Nguyên thì không về đến sông này nữa (Toàn thư)."
2. (Về giả thua) "Quân Thánh Dực của Nguyễn Khoái dùng thuyền nhẹ khiêu chiến rồi giả thua, nhử hạm đội Ô Mã Nhi vào sông lúc triều lên, che kín bãi cọc."
3. (Về nồi nước thơm) "Toàn thư chép Hưng Đạo vương và Trần Quang Khải vốn không hòa thuận; Hưng Đạo tự tay tắm cho Quang Khải bằng nước thơm để làm lành. Sử không ghi đúng ngày."
4. (Về Anh Tư) "Anh Tư tập diễn thua là hư cấu cho vui."

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
Thề thắng, đi thua: nhử hạm đội vào sông Bạch Đằng | tập 7 #Shorts
```

**Mô tả:**
```
Qua sông Hóa, Hưng Đạo vương thề không phá xong giặc thì không về. Sáng 9/4/1288, quân Thánh Dực của Nguyễn Khoái giả thua, nhử hạm đội Ô Mã Nhi vào sông Bạch Đằng lúc triều lên. Đây là tập 7 của loạt Bạch Đằng 1288.

Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư); nhân vật Anh Tư và lời thoại là hư cấu, trừ lời thề sông Hóa.

#Shorts #povlichsu #lichsuvietnam #bachdang1288 #tranhungdao #anhtu
```

**Thẻ:**
```
lời thề sông hóa, nguyễn khoái, quân thánh dực, giả thua nhử địch, trận bạch đằng 1288, trần hưng đạo, trần quang khải, nồi nước thơm, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, 19h tối nay có tập 7: thề thắng, đi thua 😅

Cả quân thề phải thắng, còn tui được lệnh… thua. Tập diễn thua lần cuối thì làm rơi mái chèo thật 🙈

Rồi trăm thuyền giặc đuổi theo một thuyền tui, mà còn phải chạy chậm cho giặc theo kịp…

Theo cả nhà, giả thua khó hơn hay đánh thật khó hơn? 👇

#BachDang1288 #TranHungDao #NguyenKhoai #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def main():
    base = "bd1288-tap7"
    md_name = base + "-the-thang-di-thua.md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            "hook: POV: Cả quân thề / phải thắng… / còn bạn được lệnh thua", "end: Follow để xem / Trận Bạch Đằng →",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs = []
    n = len(CLIPS)
    total = n * 10 - sum(float(c["chuyen"].split(":")[1]) if c.get("chuyen") else 0.3 for c in CLIPS[1:])
    md = ["# Bạch Đằng 1288, tập 7: Thề thắng, đi thua (làm lại 30/11)", "",
          f"**Loạt:** Bạch Đằng 1288, 10 tập · **{n} clip, khoảng {int(total // 60)} phút {int(total % 60)} giây**, một bản dùng "
          "chung TikTok, YouTube, Facebook · **cảnh lớn ở clip 4, 7, 9, 11, 12.**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Giọng:** Anh Tư giọng Bắc (một giọng cố định); Trần Hưng Đạo trầm, vang, "
          "chắc (chỉ quay từ phía sau); dẫn chuyện giọng Bắc trầm.", "",
          "## Mạch tập (làm lại)", "",
          "- **Mở bằng trò cười (clip 1):** rạng sáng 9/4, Anh Tư tập diễn thua: mặt hoảng, tay run, làm rơi mái chèo… rơi thật.",
          "- **Hồi tưởng (clip 2–6, màu ký ức):** nồi nước thơm (giải câu đố trailer): hai ông chỉ quay từ phía sau; lời thề sông Hóa trước hàng vạn quân; Anh Tư chèo đò: \"thề thì oai, chèo thì mỏi\".",
          "- **Đi thua (clip 7–10):** hạm đội Ô Mã Nhi hiện ra trong sương, sừng sững trên đoàn thuyền nhỏ; \"người ta đi đánh thì hô xung phong, bọn em đi đánh để chuẩn bị chạy\"; bắn vài loạt tên rồi quay thuyền giả thua; \"chạy nhanh quá giặc lại không theo, thua cũng phải có nghề\".",
          "- **Dừng ở bãi cọc còn ngập (clip 11–12):** máy quay lặn xuống thấy thân thuyền lướt sát đầu cọc; Anh Tư: \"thua xong rồi, giờ đến lượt nước sông làm việc\" → dẫn sang tập 8 (nước rút).",
          "- **So với bản cũ:** bỏ cai đội và câu \"dạ… gỗ lim ạ\" (sử không ghi loại gỗ); thêm cảnh hạm đội hiện ra trong sương, cảnh giả thua có bắn tên (giao tranh thực tế, không ai trúng), cảnh dưới nước; nêu tên quân Thánh Dực và Nguyễn Khoái.",
          "- **Câu trending (chỉ Anh Tư, mỗi clip tối đa một câu):** \"Căng đét!\" (clip 8).", "",
          "**Lịch sử:**",
          "- **Sử chép (B, *Toàn thư*):** Hưng Đạo vương và Thượng tướng Trần Quang Khải vốn không hòa thuận; Hưng Đạo tự tay tắm cho Quang Khải bằng nước thơm để làm lành. Sử không ghi đúng ngày, nên video không nêu thời điểm.",
          "- **✱ Sử chép (B, *Toàn thư*, đối chiếu nguyên văn trước khi quay):** đầu tháng 4/1288 Hưng Đạo vương dẫn quân ra Bạch Đằng, qua sông Hóa thề: trận này không phá xong giặc Nguyên thì không về đến sông này nữa.",
          "- **Sử chép (A):** sáng 9/4/1288 quân Thánh Dực của Nguyễn Khoái dùng thuyền nhẹ khiêu chiến, giả thua, nhử hạm đội Ô Mã Nhi vào sông lúc triều lên, che kín bãi cọc.",
          "- **Hư cấu:** Anh Tư, việc tập diễn thua, mọi lời thoại ngoài lời thề.", "",
          "## Xem nhanh: toàn bộ hội thoại", "", "| Clip | Cảnh | Người nói (duy nhất) | Câu |", "|---|---|---|---|"]
    md += [f"| {i} | {c['scene']} · {SCENES[c['scene']]['name']} | {NAME[c['who']]} | {spoken(c['line'][2])} |"
           for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)", ""]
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
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), md_name, base], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
