#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" theo khung trailer "Mandate of Heaven" (Total War: Three Kingdoms) anh gửi (03/12/2026).

Giữ bố cục 6 clip của mẫu: câu trích mở đầu → triều đình bên kia (một màu nổi giữa nền xám) → làng quê dưới mưa bão
→ cái bát rỗng, triều đình cãi nhau, người cầm quân ngửa mặt lên trời → mưa tạnh, ánh vàng, bàn tay, đại quân, mặt trời
→ tựa phim trên nền mực. Không lời thoại; nhạc là một giọng nữ ngân không lời trên nền trầm, tiếng mưa gió.
Đổi cho hợp loạt kênh: dọc 9:16; hai màu nổi là đỏ thẫm (triều và quân Tống) và chàm (quân Lý); câu trích là lời Lý Thường
Kiệt theo sử chép; Lý Thường Kiệt chỉ quay từ phía sau; vua Tống chỉ thấy từ phía sau, nhỏ, xa, mờ; dân đói nhưng không ai
chết; không cờ, không chữ đọc được trong hình (câu trích và tựa phim chèn ở hậu kỳ bằng plan).
Mỗi clip Muse vẫn 10 giây, trailer lấy một đoạn (tiktok=a-b), tổng khoảng 33 giây.
Chạy: python3 _trailer_thien_menh.py → nn1077-tlm-trailer-thien-menh.md/.plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

import _nguon as NG

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "nn1077-tlm-trailer-thien-menh"

STYLE = ("Visual style, locked for every clip: photorealistic cinematic CGI in the style of a big historical strategy game "
         "reveal trailer, vertical 9:16, 24 fps, slow, solemn, tragic and grand. Near-monochrome, very low saturation, cold "
         "grey tones, rain and storm clouds; only TWO selective colours survive in the frame: DEEP CRIMSON (the Song court "
         "and the Song army) and DEEP INDIGO BLUE (the Lý army of Đại Việt); everything else stays grey. Chiaroscuro "
         "lighting, strong hard side light on faces, deep soft-focus backgrounds, rich film grain, anamorphic lens look, "
         "slow deliberate camera moves.")
AUDIO = ("NO DIALOGUE: nobody speaks, nobody moves their lips to talk, no narrator. Music: one single high, sad, slow solo "
         "female voice singing a WORDLESS lament (open vowels only, no words at all) in an old northern Vietnamese folk "
         "style, over a dark, minimal, low drone; {amb}.")
GUARD = ("Lý soldiers wear deep indigo or brown short cotton jackets, knee-length trousers, bare feet, topknots or cloth "
         "headbands, mostly no armor, round rattan shields, long spears, NO metal helmets. Song soldiers wear knee-length "
         "padded coats or dark iron lamellar with neck-guard helmets; Song officials wear round-collared silk robes and black "
         "winged hats. General Lý Thường Kiệt and every real general are seen ONLY from behind or far away, face never "
         "visible; the Song emperor, if shown, only from behind, small, far away and out of focus. No flags, banners or "
         "pennants, no readable writing anywhere (papers show only blurred ink marks), no on-screen text, no blood, no "
         "wounds, no dead bodies, nobody dies, no children.")

CLIPS = [
    dict(k="M1", ten="Mở đầu: cổng thành Thăng Long, câu trích", giu=(0, 6),
         img="Dark silhouette of the great wooden gate tower of an 11th-century Vietnamese citadel (Thăng Long) with curved "
             "tiled roofs against a heavy grey storm sky, light rain, almost black and white, solemn, vertical 9:16",
         video=[(0, 10, "Very slow push-in on the dark silhouette of the great wooden gate tower of Thăng Long against a heavy grey "
                        "storm sky, light rain drifting across, nothing moves but the rain and the clouds; leave the centre of "
                        "the frame calm and empty for a title that will be added later.")],
         amb="only the wind and one deep low note, the voice not yet",
         ket="the dark gate tower against the grey sky",
         sub="Ngồi yên đợi giặc, / sao bằng / đem quân ra trước / chặn mũi nhọn của giặc. / Lý Thường Kiệt", sub_t=(1.2, 5.8)),
    dict(k="M2", ten="Triều Tống: áo đỏ thẫm giữa sân cung điện mưa", giu=(0, 5.5),
         img="A Song dynasty official in a vivid deep crimson silk robe and an ornate black winged hat raising his hand in a "
             "rainy grey palace courtyard, soldiers in black iron lamellar and loaded grain carts behind him, grey palace "
             "roofs, everything grey except the crimson robe, chiaroscuro, vertical 9:16",
         video=[(0, 5, "Medium, 85mm: a Song official in a vivid deep crimson silk robe and an ornate black winged hat raises his "
                       "hand and signals coldly to soldiers in black iron lamellar; behind him a line of loaded grain carts "
                       "rolls toward the grey palace in the rain; only the crimson robe keeps its colour."),
                (5, 10, "Cut to. High crane, very slow rise: one tiny crimson figure stands alone in the middle of a vast "
                        "rain-soaked palace courtyard, thousands of soldiers in black armor in perfect ranks on both sides, "
                        "palace roofs and mountains fading into the rain behind.")],
         amb="steady rain on stone, distant thunder, the solo voice entering softly",
         ket="the tiny crimson figure between the black ranks in the rain",
         sub="", sub_t=None),
    dict(k="M3", ten="Làng biên giới dưới mưa bão, người dán bố cáo", giu=(0, 5.5),
         img="A muddy village of thatched huts on the Song border under a storm, shafts of grey light through the trees, "
             "tired thin villagers in grey-brown rags sitting slumped by the road in the rain, a Lý soldier in a deep "
             "indigo jacket seen from behind walking slowly between them with a roll of paper, chiaroscuro, vertical 9:16",
         video=[(0, 4, "Slow tracking from behind: a Lý soldier in a deep indigo jacket, seen only from behind, walks slowly "
                       "down a muddy village lane under the storm, past tired, hungry villagers in grey rags sitting slumped "
                       "against the walls; they are weak but alive, they slowly lift their heads as he passes."),
                (4, 7.5, "Cut to. Close-up, 85mm: an old villager's face, hard side light from the left, dark background, "
                         "rain on his cheeks, grief and quiet hope in his eyes, his mouth closed."),
                (7.5, 10, "Cut to. Medium: the indigo soldier presses a paper with only blurred ink marks onto a wet village "
                          "gate post; in the blurred foreground a man in brown stands in a doorway watching.")],
         amb="heavy rain, wind through thatch, the solo voice",
         ket="the paper on the wet gate post, the man in the doorway",
         sub="", sub_t=None),
    dict(k="M4", ten="Cái bát rỗng, triều Tống cãi nhau, người cầm quân", giu=(0, 5.5),
         img="Low-angle close-up of an empty clay rice bowl lying upside down in a muddy puddle in the rain, a blurred "
             "wooden cart wheel rolling away behind it, near-monochrome grey, vertical 9:16",
         video=[(0, 3, "Low-angle close-up, 100mm: an empty clay rice bowl lies upside down in a muddy puddle, rain hitting the "
                       "water; behind it a blurred wooden grain-cart wheel rolls away."),
                (3, 6.5, "Cut to. Wide, from behind the throne, very dim: the Song emperor seen only from behind, small and "
                         "out of focus, sits powerless while crimson-robed ministers argue and scheme around him; two young "
                         "officials glare at each other across the map table."),
                (6.5, 10, "Cut to. Low angle from behind: General Lý Thường Kiệt, seen ONLY from behind, a dark silhouette in a "
                          "dark robe, slowly lifts his head toward the storm sky, rain on his shoulders, a thin warm rim of "
                          "light along his shoulders; his face is never visible.")],
         amb="rain, murmuring voices without words far away, one deep drum hit, the solo voice rising",
         ket="the general's silhouette from behind lifting his head to the sky",
         sub="", sub_t=None),
    dict(k="M5", ten="Mưa tạnh, ánh vàng: bàn tay, hạm đội, đại quân, mặt trời", giu=(0, 8),
         img="The rain stopping and warm golden light breaking through storm clouds over a dark forest, a soldier's open "
             "hand in a deep indigo sleeve palm up catching the golden light, dark soft background, vertical 9:16",
         video=[(0, 2, "The rain stops; golden light breaks through the clouds. Close-up, 100mm: an open hand in a deep indigo "
                       "sleeve turns palm up and catches the warm golden light against a dark blurred background."),
                (2, 4, "Cut to. Wide, 35mm, low over the water: the bows of the Lý war boats glide out of a golden sea mist "
                       "toward the camera, rowers in indigo, one after another."),
                (4, 7, "Cut to. Tracking pan with slight motion blur: the Lý army in deep indigo jackets with long spears marches "
                       "fast through a forest at golden sunset, sunbeams flickering between the trunks."),
                (7, 10, "Cut to. Low angle: a hand rises against the sky and reaches toward the blinding sun, lens flare, the "
                        "figure becomes a black silhouette in the light.")],
         amb="the music swelling, war drums entering, wind, oars",
         ket="the hand reaching for the blinding sun, lens flare",
         sub="", sub_t=None),
    dict(k="M6", ten="Tựa phim trên nền mực tàu", giu=(0, 4.5),
         img="A grey ink-wash paper background with black ink slowly bleeding and spreading, a blank square red seal stamp "
             "with no characters, a horizontal red-orange brush stroke across the middle, empty space for a title, no text, "
             "vertical 9:16",
         video=[(0, 10, "Grey ink-wash paper; black ink drops and spreads slowly in soft clouds; a blank square red seal "
                        "stamp (no characters) presses onto the paper; a single horizontal red-orange brush stroke sweeps "
                        "across the middle; the frame then holds still with empty space for a title added later.")],
         amb="the music rising gently, then fading out to silence",
         ket="the ink, the blank red seal and the red-orange brush stroke, holding still",
         sub="", sub_t=None),
]

CAM = NG.CAM_DAU


def prompt(c):
    timeline = " ".join(f"Shot {i}, {a:g}-{b:g}s: {t}" for i, (a, b, t) in enumerate(c["video"], 1))
    multi = len(c["video"]) > 1
    return CAM + "\n\n" + " ".join([
        AUDIO.format(amb=c["amb"]),
        ("Important direction: a clearly edited multi-shot sequence with visible hard cuts between the shots below, slow "
         "and solemn." if multi else "Important direction: one continuous slow take, no cuts."),
        "Generate a 10-second historical trailer clip, Đại Việt and Northern Song, 1075-1077.",
        STYLE, f"Timeline: {timeline}", GUARD, f"Final frame: {c['ket']}, stable and clean."])


def main():
    tong = sum(c["giu"][1] - c["giu"][0] for c in CLIPS) - 0.4 * (len(CLIPS) - 1)
    plan = [f"# Dựng: python3 ../tools/tiktok.py --chi tiktok {BASE}.plan.txt {BASE}.mp4  (ra {BASE}-tiktok.mp4)",
            "hook: ", "end: NHƯ NGUYỆT 1077 / Nam quốc sơn hà", "nhan: AI tái hiện", "end_giay: 4", "chuyen: fade 0.4", ""]
    subs = []
    md = ["# Như Nguyệt 1077, trailer: Thiên mệnh (theo khung Mandate of Heaven)", "",
          f"**{len(CLIPS)} clip Muse, trailer khoảng {int(tong)} giây** (mỗi clip tạo 10 giây, trailer lấy một đoạn) · dọc 9:16 · "
          "không lời thoại, nhạc giọng nữ ngân không lời · đăng ngày 0, ghim đầu trang", "",
          "## Mạch (theo khung trailer mẫu anh gửi)", "",
          "- **Clip 1:** màn đen, rồi cổng thành Thăng Long in bóng trên trời xám; câu trích chèn hậu kỳ: \"Ngồi yên đợi giặc, sao bằng đem quân ra trước chặn mũi nhọn của giặc.\" (Lý Thường Kiệt, theo sử chép).",
          "- **Clip 2:** triều Tống: quan áo đỏ thẫm (màu nổi duy nhất) ra hiệu cho lính giáp đen, xe lương chở đi; cẩu cao: một bóng đỏ nhỏ giữa sân mưa, hai bên hàng nghìn lính.",
          "- **Clip 3:** làng biên giới dưới mưa bão, dân đói ngồi gục (còn sống); người lính Lý áo chàm (quay lưng) đi qua, dán tờ bố cáo chữ mờ lên cột cổng làng.",
          "- **Clip 4:** cái bát rỗng úp trong vũng bùn, bánh xe lương lăn đi; vua Tống từ phía sau, nhỏ, mờ, quan lại cãi nhau; Lý Thường Kiệt (chỉ từ phía sau) ngửa mặt lên trời mưa.",
          "- **Clip 5:** mưa tạnh, ánh vàng: bàn tay áo chàm hứng nắng → thuyền Lý ra khỏi sương vàng → đại quân áo chàm hành quân trong rừng hoàng hôn → bàn tay vươn tới mặt trời chói lòa.",
          "- **Clip 6:** nền mực tàu, mực loang, con dấu đỏ trơn, nét cọ đỏ cam; tựa chèn hậu kỳ: \"NHƯ NGUYỆT 1077 / Nam quốc sơn hà\".", "",
          "**Đổi so với mẫu cho hợp kênh:** dọc 9:16; hai màu nổi là đỏ thẫm (Tống) và chàm (Lý) thay cho xanh lam và vàng; "
          "không cờ (mẫu có cờ đỏ); không chữ trong hình (câu trích và tựa chèn hậu kỳ, vì Muse viết chữ sai); dân đói nhưng "
          "không ai chết; tướng thật chỉ từ phía sau; vua Tống chỉ từ phía sau, nhỏ, mờ.", "",
          "## Xem nhanh", "", "| Clip | Cảnh | Trailer dùng | Chữ hậu kỳ |", "|---|---|---|---|"]
    md += [f"| {i} | {c['ten']} | {c['giu'][0]:g}–{c['giu'][1]:g}s | {c['sub'].replace(' / ', ' ') if c['sub'] else ''} |"
           for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh, tạo trước, không cần ảnh mẫu Anh Tư)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['k']} · {c['ten']}** (clip {i}): lưu thành `{BASE}-canh-{c['k']}.png`", "```",
               c["img"] + ", realistic.", "```", ""]
    for i, c in enumerate(CLIPS, 1):
        f = f"{BASE}-{i}.mp4"
        md += [f"## Clip {i} · cảnh {c['k']} · {c['ten']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{BASE}-canh-{c['k']}.png` · **trailer dùng đoạn "
               f"{c['giu'][0]:g}–{c['giu'][1]:g}s** · không lời thoại", "",
               "**Video (Muse)**", "```", prompt(c), "```", ""]
        plan.append(f"clip: {f} | " + (" | chuyen=fadeblack:0.5" if i == len(CLIPS) else "")
                    + f" | tiktok={c['giu'][0]:g}-{c['giu'][1]:g}")
        if c["sub"]:
            subs.append(f"sub: {i} | {c['sub_t'][0]}-{c['sub_t'][1]} | {c['sub']}")
    plan += [""] + subs
    md += ["## Đăng", "", "**Hook / ảnh bìa:**", "```", "NHƯ NGUYỆT 1077", "```", "",
           "**Mô tả:**", "```",
           "Ngồi yên đợi giặc, sao bằng đem quân ra trước chặn mũi nhọn của giặc. 🌧️⚔️ Năm 1075, nhà Lý không chờ giặc "
           "đến cửa. Loạt Như Nguyệt 1077: 10 tập lớn lúc 19h, 10 tập nhỏ lúc 12h. Xem tập 1 \"Ngồi yên đợi giặc?\" 👇",
           "#nhunguyet1077 #lythuongkiet #namquocsonha #lichsuvietnam #povdaiviet", "```", "",
           "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((BASE + ".md", md), (BASE + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(BASE, len(CLIPS), "clip", round(tong, 1), "giây")
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    xuat_word.convert(os.path.join(HERE, BASE + ".md"))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), BASE + ".md", BASE], cwd=HERE,
                   check=True, capture_output=True)


if __name__ == "__main__":
    main()
