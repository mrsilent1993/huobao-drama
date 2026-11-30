#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" bản điện ảnh (làm lại 30/11, theo skill shortfilm-prompt mẫu movie-trailer và cách làm của
trailer Bạch Đằng 1288). 8 clip Muse, khoảng 79 giây.
Nguyên tắc: một tông màu khóa cho cả trailer; lời dẫn ít chữ, ngắt dài như kể huyền sử; nhịp dồn dần (giữ lâu → cắt
nhanh → cắt đen im lặng); âm thanh viết cho từng nhịp; gợi chứ không kể hết; kết bằng một câu khô của Anh Tư.
Chạy: python3 _trailer.py → nn1077-trailer.md + nn1077-trailer.plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

from _tap3 import FACE, V_TU, SO_RULE  # noqa: E402
from _tap8 import V_NARR  # noqa: E402
from series import loi_muse, tieng_viet  # noqa: E402

BASE = "nn1077-trailer"

# Seedance (skill seedance-epic-fantasy-scifi, case mẫu E2: live-action, vị trí đo bằng mét, nguyên nhân và kết quả):
OPEN = "10-second shot of a photorealistic LIVE-ACTION historical war film trailer, vertical 9:16."
LIVE = ("LIVE-ACTION STYLE: everything looks like a finished theatrical film shot on real locations with real actors, "
        "real extras, full-size boats, real mud and real fire. Natural acting, realistic anatomy, weight and inertia in "
        "every movement. No game-engine look, no animated characters, no plastic skin, no repetitive crowd animation.")
ENT = {
    "song": ("SONG ARMY: thousands of Song Chinese foot soldiers in rusted iron lamellar armor with tall wooden shields and "
             "crossbows, tired faces, mud on their boots. Appearance only."),
    "ly": ("LÝ SOLDIERS: Vietnamese soldiers with topknots and black-lacquered teeth, brown and indigo cotton tunics patched "
           "at the elbows, frayed round rattan shields, spears, crossbows. Appearance only."),
    "ltk": ("THE GENERAL: Lý Thường Kiệt, a broad-shouldered man near sixty, dark cloak frayed at the hem over scratched "
            "armor, seen ONLY from behind, face never visible. Appearance only."),
    "wall": ("UNG CHÂU WALL: grey brick city wall about 10 m high, five times a man's height, with crenellations; men at "
             "its foot look tiny. Environment only."),
    "river": ("NHƯ NGUYỆT RIVER: a brown river about 100 m wide winding through a flat green plain; on the south bank an "
              "earth rampart about 3 m high fronted by rows of sharpened bamboo stakes, each stake taller than a man. "
              "Environment only."),
    "treb": ("TREBUCHET: a wooden counterweight trebuchet about 12 m tall, its throwing arm as long as four men lying end "
             "to end, hauled by a team of twenty men on ropes. Object only."),
    "fleet": ("LÝ FLEET: hundreds of wooden war boats about 15 m long with patched matting sails and twenty rowers each. "
              "Vehicles only."),
    "tu": "ANH TƯ: the face and clothes come from the reference photo, kept identical. Appearance only.",
}

# 1 · Chủ đề
CORE = ("Core theme: historical war film teaser trailer | Đại Việt, Lý dynasty, 1075 to 1077 | escalating multi-shot | "
        "one locked filmic grade | sound-design driven | restrained reveal, imply rather than explain.")
# 3 · Màu và chất hình (khóa chung cho cả 8 clip)
ATMOS = ("Shot on a simulated IMAX film camera with Panavision C-series anamorphic lenses (35mm, f/4) for wide shots and a "
         "Sony Venice with Canon K-35 lenses for close shots. ONE locked grade in every clip: desaturated steel-blue "
         "shadows, warm firelight highlights, low contrast, organic 35mm film grain. Real worn textures: wet mud, frayed "
         "rattan shields, rust spots on iron lamellar armor, soot, wood smoke, chipped lacquer.")
# 4 · Máy quay
CAMERA = "Handheld shot. Throughout, maintain an extremely subtle, breath-like camera float to enhance presence."
# Điều cấm (Muse không có ô phủ định riêng nên gộp vào prompt)
GUARD = ("The young Lý king never appears; General Lý Thường Kiệt is seen ONLY from behind or far away. No text, no "
         "subtitles, no logos, NO FLAGS OR BANNERS, no blood, no gore, no dead bodies, nobody killed on screen, no "
         "children, no lens-flare spam, no slow-motion hero poses, no sword fencing.")
NARR = V_NARR + "; a grave legend-teller who leaves long silences between phrases, the SAME narrator voice in every clip"
CHANT = ("a deep, echoing, solemn male voice reciting slowly like a temple chant, OFF-SCREEN; nobody on screen moves "
         "their lips")

# Mỗi clip một cảnh riêng: name, label (thẻ địa danh chèn hậu kỳ), chuyen, who, voice, lời (a, b, text) cho Muse,
# subs (các đoạn phụ đề), img (ảnh khung đầu), beat (2 · nhân vật và bối cảnh + 5 · kịch bản từng nhịp), sound.
CLIPS = [
    dict(k="A", ents=['song'], spec='a single hammer strike on a red-hot spearhead throws one orange spark, and the pull-back reveals that this forge is only one of hundreds lighting a whole valley', end='the valley full of torches to the horizon', name="Phương Bắc mài gươm", label="Năm 1075", who="the NARRATOR (off-screen voice-over)", voice=NARR,
         line=(1.0, 9.4, "Năm 1075… phương Bắc mài gươm. Họ nhìn xuống phương Nam."),
         subs=[(1.0, 4.8, "Năm 1075… / phương Bắc mài gươm."), (5.6, 9.4, "Họ nhìn xuống / phương Nam.")],
         img=("Night in a mountain valley, thousands of torches of a vast Song army camp stretching to the horizon, mountains "
              "of grain sacks in the foreground under a thatched roof, steel-blue shadows and warm torchlight, film grain, "
              "realistic, vertical 9:16."),
         beat=("Scene: night, a mountain valley on the Song side of the border. 0-3s: black, then one orange spark as a "
               "hammer strikes a red-hot spearhead on an anvil, extreme close-up, the smith's scarred hand. 3-10s: slow crane "
               "up and back: the forge is one of hundreds; the valley fills with the torches of a vast camp stretching to the "
               "horizon, granaries piled with grain sacks, rows of soldiers sleeping in their armor. Imply the size, no "
               "action."),
         sound="near silence, wind, one hammer on an anvil, a very low sub-bass hum begins under the voice"),
    dict(k="B", ents=['ltk', 'fleet'], spec="the camera rises past the general's shoulder and the empty grey sea behind him turns out to be full of boats, line after line coming out of the mist", end='the general from behind, the fleet filling the sea behind him', name="Ông đi trước một bước", label="", chuyen="cat", who="the NARRATOR (off-screen voice-over)", voice=NARR,
         line=(0.8, 9.2, "Có một người… không đợi giặc đến cửa. Ông đi trước… một bước."),
         subs=[(0.8, 5.0, "Có một người… / không đợi giặc đến cửa."), (5.8, 9.2, "Ông đi trước… / một bước.")],
         img=("Grey dawn on a choppy sea, the prow of a wooden war boat cutting the waves, a broad general in a dark cloak "
              "over worn armor seen only from behind at the prow, hundreds of boats with matting sails behind in the mist, "
              "realistic, vertical 9:16."),
         beat=("Scene: grey dawn on the open sea. 0-5s: close behind a broad general in a dark cloak over worn, scratched "
               "armor standing at the prow, seen ONLY from behind, the cloak frayed at the hem and soaked with spray; he does "
               "not move. 5-10s: the camera rises past his shoulder to reveal hundreds of Lý war boats with patched matting "
               "sails following in long lines out of the mist, oars dipping in rhythm."),
         sound="waves on the hull, hundreds of oars in rhythm, low strings enter softly"),
    dict(k="C", ents=['wall', 'ly'], spec='night after night the earth ramp of sacks grows against the wall until a line of torches crests the top; on the last words the image cuts to black', end='black', name="Bốn mươi hai ngày", label="Ung Châu", chuyen="cat", who="the NARRATOR (off-screen voice-over)",
         voice=NARR, line=(1.0, 8.6, "Bốn mươi hai ngày… một tòa thành đứng vững… rồi đổ."),
         subs=[(1.0, 3.6, "Bốn mươi hai ngày…"), (4.0, 6.6, "một tòa thành đứng vững…"), (7.2, 8.6, "rồi đổ.")],
         img=("Night at the foot of tall grey brick city walls with crenellations, a roof of frayed rattan shields below, "
              "torches, an earth ramp rising against the wall, smoke, realistic, vertical 9:16."),
         beat=("Scene: night siege of a walled Song city. 0-6s: low angle at the foot of the 10 m brick wall; arrows and "
               "stones fall; below, a tight roof of frayed rattan shields takes the hits with dull thuds; in quick dissolves "
               "an earth ramp of piled sacks rises higher against the wall, night after night. 6-8.6s: a line of torches "
               "finally crests the top of the wall. 8.6-10s: hard cut to black. Nobody is shown hurt."),
         sound="thuds on rattan, shovels, a rising sub-bass; one deep impact (braam) exactly on \"rồi đổ\", then silence"),
    dict(k="D", ents=['river', 'ly'], spec='no spectacle on purpose: the quietest shot of the trailer, scale shown by the rampart following every bend of the river into the mist', end='the rampart following the river into the mist', name="Chọn một dòng sông", label="Sông Như Nguyệt", chuyen="cat", who="the NARRATOR (off-screen voice-over)",
         voice=NARR, line=(1.2, 7.4, "Rồi ông trở về… và chọn một dòng sông."),
         subs=[(1.2, 3.8, "Rồi ông trở về…"), (4.4, 7.4, "và chọn một dòng sông.")],
         img=("Dawn mist over a winding river about 100 m wide through a green plain, on the south bank lines of men "
              "silently driving sharpened bamboo stakes into an earth rampart, steel-blue light, realistic, vertical 9:16."),
         beat=("Scene: dawn on the Như Nguyệt river. 0-10s: the longest, quietest shot of the trailer: a slow drone glide "
               "low over the misty brown river, then rising along the south bank where long lines of men, muddy to the "
               "knees, silently drive sharpened bamboo stakes into a new earth rampart, row after row, following every bend "
               "of the river into the mist. Calm before the storm."),
         sound="almost silent: water, birds, the soft knock of mallets on bamboo; a lonely bamboo flute plays a few notes"),
    dict(k="E", ents=['song', 'treb', 'river'], spec='twenty men haul the ropes, the 12 m arm swings up and releases, and a stone the size of a cooking pot flies across the 100 m river straight toward the camera', end='the stone in mid-air coming toward the camera', name="Như mây đen", label="", chuyen="cat", who="the NARRATOR (off-screen voice-over)", voice=NARR,
         line=(1.0, 7.0, "Họ kéo đến… như mây đen. Bên kia sông."),
         subs=[(1.0, 4.4, "Họ kéo đến… / như mây đen."), (5.4, 7.0, "Bên kia sông.")],
         img=("A grey winter sky over a river, on the far bank a vast Song army in iron lamellar armor pouring over a ridge, "
              "huge wooden trebuchets being raised, realistic, vertical 9:16."),
         beat=("Scene: a grey winter day on the north bank. 0-5s: from the rampart across the river: a vast Song army in "
               "rusted iron lamellar armor pours over the ridge like a dark cloud, column after column. 5-10s: closer, "
               "handheld: teams haul on the ropes of a huge wooden trebuchet, its long arm swings up and a stone the size of "
               "a cooking pot flies out across the river toward the camera; cut on the release."),
         sound="marching like distant thunder, creaking timber, the trebuchet's whoosh; drums and choir rise sharply"),
    dict(k="F", ents=['song', 'ly', 'river'], spec='the two shield lines meet at the bamboo fence and push against each other with their whole weight; at 8.5s everything cuts to black and silence', end='black', name="Một đêm, họ vượt sông", label="", chuyen="cat", who="the NARRATOR (off-screen voice-over)", voice=NARR,
         line=(0.8, 3.6, "Một đêm… họ vượt sông."), subs=[(0.8, 3.6, "Một đêm… / họ vượt sông.")],
         img=("Night on a river, bamboo rafts crowded with soldiers holding tall shields crossing toward an earth rampart "
              "with bamboo fences lit by torches, realistic, vertical 9:16."),
         beat=("Scene: night on the Như Nguyệt. 0-4s: in the dark, bamboo rafts crowded with Song soldiers holding tall "
               "shields pole silently across the river. 4-8.5s: handheld at chest height like documentary footage: torches "
               "flare along the rampart, two shield lines press against each other through the bamboo fence, spear shafts "
               "knock on shields, men slip in the mud and push back; close shots hold only a few men; no fencing, no weapon "
               "touching a body. 8.5-10s: hard cut to black and total silence."),
         sound="water, the creak of rafts, then a sudden roar, drums at full power, shields knocking; at 8.5s everything "
               "stops dead: total silence"),
    dict(k="G", ents=['ly', 'river'], spec='out of black one candle flame, the chant, and at dawn the whole line of soldiers along the river is standing again with shields up', end='the line of soldiers standing along the river at dawn', name="Nam quốc sơn hà", label="Theo truyền tụng", chuyen="cat", who="a SOLEMN OFF-SCREEN VOICE reciting a poem",
         voice=CHANT, line=(2.0, 7.0, "Nam quốc sơn hà, Nam đế cư."), subs=[(2.0, 7.0, "Nam quốc sơn hà / Nam đế cư.")],
         img=("Night, a small old temple with a curved tiled roof on a river bank, incense smoke drifting out of open doors "
              "in warm candlelight, soldiers kneeling outside, realistic, vertical 9:16."),
         beat=("Scene: after the silence. 0-2s: black, then a single candle flame appears. 2-7s: slow push through drifting "
               "incense smoke out of the doors of a small old temple at night; soldiers with soot on their faces kneel "
               "outside and slowly lift their heads. 7-10s: the dawn light rises on the rampart: the whole line of soldiers "
               "is standing again, shields up, along the river."),
         sound="silence, then one temple bell; the chant echoes; at the dawn reveal the full choir swells once and holds"),
    dict(k="H", ents=['tu'], spec='none, one quiet deadpan line', end='Anh Tư on the rampart, mist over the river', name="Anh Tư", label="", chuyen="fadeblack:0.6", who="ANH TƯ", voice=V_TU,
         line=(1.6, 7.6, "Em không biết chữ Hán… mà câu đó, em nghe là hiểu."),
         subs=[(1.6, 7.6, "Em không biết chữ Hán… / mà câu đó, / em nghe là hiểu.")],
         img=("Quiet misty dawn on an earth rampart by a river, {FACE}, sitting on the rampart with soot on his face and a "
              "frayed rattan shield beside him, a wooden mallet in his hand, calm dry expression, realistic, vertical 9:16."),
         beat=("Scene: a quiet misty dawn after the battle. 0-10s: medium shot of Anh Tư sitting on the rampart, soot on "
               "his face, a torn sleeve, a frayed rattan shield beside him, a wooden mallet in his hand; he looks out at the "
               "calm river, then at the camera and speaks, deadpan and quiet, the faintest smile. Close: no dialogue after "
               "his line, no explosion, no music swell. Just Anh Tư on the rampart, mist drifting over the river."),
         sound="birdsong, gentle water, the bamboo flute returns softly"),
]

HOOK = "Hai trăm năm / trước Bạch Đằng…"
END = "NHƯ NGUYỆT 1077 / Follow để xem tập 1 →"


def video_prompt(c):
    a, b, text = c["line"]
    face = FACE + ". " if c["k"] == "H" else ""
    return " ".join(x for x in [
        tieng_viet(c["who"], c["voice"], loi_muse(text), a, b),
        OPEN, CORE, " ".join(ENT[e] for e in c["ents"]), LIVE, face + c["beat"],
        f"THE ONE MOMENT of this clip, cause and effect: {c['spec']}.", ATMOS, CAMERA,
        "Volumetric fog and smoke, photorealistic film visual effects.",
        f"Sound: no song, trailer sound design only: {c['sound']}; the music always stays under the voice.",
        GUARD, "References are appearance only; keep every face and costume consistent.",
        f"Final frame: {c['end']}, stable and clean.", SO_RULE] if x)


def main():
    plan = [f"# Dựng: python3 ../tools/tiktok.py {BASE}.plan.txt {BASE}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            f"hook: {HOOK}", f"end: {END}", "end_giay: 2.0", "nhan: AI tái hiện · dựa trên sử liệu", ""]
    subs = []
    md = ["# Trailer \"Như Nguyệt 1077\" (làm lại, bản điện ảnh)", "",
          f"**{len(CLIPS)} clip Muse, khoảng 79 giây.** Làm lại 30/11 theo skill *shortfilm-prompt* (mẫu movie-trailer) và "
          "cách làm của trailer Bạch Đằng 1288:", "",
          "- **Một tông màu khóa** cho cả 8 clip (bóng xanh thép, ánh lửa ấm, hạt phim), ghi rõ máy quay và ống kính.",
          "- **Lời dẫn như kể huyền sử:** ít chữ, ngắt dài (trailer không theo quy định 20–24 chữ mỗi clip).",
          "- **Nhịp dồn:** giữ lâu (clip 1, 2) → cắt đen sau \"rồi đổ\" (clip 3) → **clip lặng nhất** (4, dòng sông lúc bình minh) "
          "→ dồn nhanh (5, 6) → **cắt đen, im lặng** giữa trận đêm → bài thơ vang lên từ im lặng (7) → Anh Tư chốt (8).",
          "- **Âm thanh viết cho từng nhịp** (không để Muse tự chèn nhạc nền).",
          "- **Gợi chứ không kể hết:** không nêu quân số, không cảnh chết, Lý Thường Kiệt chỉ thấy từ phía sau.",
          "- **Chữ mở đầu \"Hai trăm năm trước Bạch Đằng…\"** kéo khán giả của loạt Bạch Đằng 1288 sang.",
          "- **Thêm cấu trúc skill Seedance** (*seedance-epic-fantasy-scifi*, case mẫu E2 trên goodcase.ai): mở đầu ghi rõ phim người đóng; "
          "mỗi thực thể một khối riêng có phạm vi (quân Tống, quân Lý, tướng chỉ từ phía sau, tường Ung Châu 10 m, sông 100 m, "
          "máy bắn đá 12 m…); đoạn phong cách live-action; **một khoảnh khắc chính mỗi clip** viết theo nguyên nhân → kết quả; "
          "đo tầm vóc bằng vật so sánh; câu **Final frame** chốt khung cuối để đuôi clip không rung, nhòe.", "",
          "**Lịch sử:** 1075 nhà Tống chuẩn bị đánh Đại Việt; Lý Thường Kiệt đem quân đánh trước; Ung Châu bị vây khoảng 42 ngày "
          "rồi thất thủ; phòng tuyến sông Như Nguyệt; quân Tống vượt sông ban đêm. Bài thơ: theo truyền tụng (mức C), có nhãn. "
          "Anh Tư và lời của Anh Tư là hư cấu.", "",
          "## Xem nhanh", "", "| Clip | Cảnh | Lời | Âm thanh |", "|---|---|---|---|"]
    md += [f"| {i} | {c['name']} | {c['line'][2]} | {c['sound']} |" for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh; clip 8 kèm `anh_tu_ref.png`)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['k']} · {c['name']}** (clip {i}): lưu thành `{BASE}-canh-{c['k']}.png`", "```",
               c["img"].format(FACE=FACE), "```", ""]
    for i, c in enumerate(CLIPS, 1):
        f = f"{BASE}-{i}.mp4"
        md += [f"## Clip {i} · cảnh {c['k']} · {c['name']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{BASE}-canh-{c['k']}.png`" + (" + `anh_tu_ref.png`" if c["k"] == "H" else ""),
               "", "**Video (Muse)**", "```", video_prompt(c), "```", ""]
        plan.append(f"clip: {f} | {c['label']}" + (f" | chuyen={c['chuyen']}" if c.get("chuyen") else ""))
        subs += [f"sub: {i} | {a}-{b} | {t}" for a, b, t in c["subs"]]
    plan += [""] + subs
    cap = ("Hai trăm năm trước Bạch Đằng 1288… có một người không đợi giặc đến cửa. Ông đi trước một bước, rồi trở về và "
           "chọn một dòng sông 🌊 Như Nguyệt 1077: 8 tập chính 19h, 8 tập nhỏ 12h, bắt đầu từ ngày mai. Bạn đoán xem người "
           "ấy là ai? 👇")
    md += ["## Đăng TikTok", "", "**Mô tả và hashtag:**", "```", cap,
           "#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #namquocsonha #anhtu", "```", "",
           "**Bình luận ghim:**", "```", "Mai 12h tập nhỏ đầu tiên, 19h tập 1 \"Ngồi yên đợi giặc?\" ⚔️ Follow để không lỡ tập nào!", "```", "",
           "Không trả lời đáp án \"người ấy là ai\" trong bình luận. Bật nhãn \"Nội dung do AI tạo\".", "",
           "## Đăng YouTube Shorts", "", "**Tiêu đề:**", "```", "NHƯ NGUYỆT 1077 | Trailer | Hai trăm năm trước Bạch Đằng #Shorts", "```", "",
           "**Mô tả:**", "```", cap, "",
           "Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); bài thơ theo truyền tụng; nhân vật Anh Tư là hư cấu.",
           "", "#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #lythuongkiet #anhtu", "```", "",
           "**Thẻ:**", "```", "trailer như nguyệt 1077, lý thường kiệt, sông như nguyệt, nam quốc sơn hà, kháng chiến chống tống, nhà lý, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts", "```", "",
           "Mục **\"Sử dụng AI\"** (AI use) trong phần Thuộc tính chọn **Có**.", "",
           "## Đăng Facebook", "", "Dùng mô tả TikTok, bỏ `#fyp #xuhuong`; đăng 19h ngày 0, ghim lên đầu trang; bật \"Thông tin về AI\".", "",
           "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((BASE + ".md", md), (BASE + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(name)
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(os.path.join(HERE, BASE + ".md")))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), BASE + ".md", BASE], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
