#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" nhịp nhanh, khoảng 40 giây (04/12/2026, anh: "30-40s, nhịp nhanh, cắt đôi 5s cho mỗi clip";
sau đó: "tập trung vào đoạn cuối, phải nói chính xác câu Nam quốc sơn hà, Nam đế cư").

Clip 1-4 x 10 giây; mỗi clip là HAI NỬA 5 giây (hai khoảnh khắc trong cùng một cảnh, cắt thẳng ở giây 5). Khi dựng,
mỗi clip bị cắt đôi thành 2 đoạn khoảng 4,4 giây xếp XEN KẼ (triều Tống ↔ chiến trường), nối bằng cắt thẳng. Clip 5
riêng cho câu thơ: một cú máy, tướng quay lưng, đọc đúng 6 âm tiết, có hướng dẫn thanh điệu từng chữ. Một giọng duy nhất: giọng Lý Thường Kiệt ngoài hình (không khẩu hình); mỗi nửa một câu rất ngắn.
Chạy: python3 _trailer_nhanh.py; dựng: python3 ../tools/tiktok.py --chi tiktok nn1077-tln-trailer-nhanh.plan.txt x.mp4
"""
import os
import re
import subprocess
import sys

import _nguon as NG
import _tap_chinh as T
import _tap_dac_biet  # noqa: F401  (nạp cảnh HK)
from series import loi_muse  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "nn1077-tln-trailer-nhanh"
A = (0.0, 4.4)    # đoạn dùng của nửa đầu
B = (5.4, 9.8)    # đoạn dùng của nửa sau (bỏ khoảng giây quanh chỗ cắt giữa clip)
B_DEN = (5.2, 7.4)  # clip 4 nửa sau: 2,2 giây đền thờ lặng, dẫn vào câu thơ
THO = (0.0, 6.6)  # clip 5 (riêng câu thơ): dùng 6,6 giây đầu (đọc xong + tiếng hô)
# 04/12: anh muốn tập trung đoạn cuối, phải nói CHÍNH XÁC "Nam quốc sơn hà, Nam đế cư" → câu thơ tách thành clip 5 riêng,
# một cú máy, chỉ một câu, đọc chậm từng âm tiết, nhạc lặng hẳn khi đọc, hướng dẫn thanh điệu từng chữ.
CAU_THO = "Nam quốc sơn hà, / Nam đế cư."
DOC_THO = ("PRONUNCIATION, the most important rule of this clip: the line is Vietnamese (Sino-Vietnamese reading, Hán-Việt), "
           "NOT Mandarin, NOT Cantonese; never say \"nán guó shān hé\". Exactly SIX syllables, no more, no less, nothing "
           "before or after: \"Nam\" (flat level tone) · \"quốc\" (sharp rising tone, short, ends with a clipped k sound) · "
           "\"sơn\" (flat level tone) · \"hà\" (low falling tone) · a short breath pause · \"Nam\" (flat level tone) · "
           "\"đế\" (sharp rising tone) · \"cư\" (flat level tone, held long and echoing). Spoken slowly and clearly, each "
           "syllable struck like a war drum, standard Northern Vietnamese (Hà Nội) pronunciation.")

VOICE = ("a deep, steady, commanding male voice in his late fifties, Northern Vietnamese accent, an OFF-SCREEN voice-over "
         "like the narrator of an epic war trailer, heavy, certain, each word struck hard, the SAME voice in both halves; "
         "nobody on screen moves their lips")

# Mỗi clip: cảnh, hai nửa (hình, câu), âm thanh, khung cuối. Câu: dấu / là xuống dòng phụ đề.
CLIPS = [
    dict(sc="TT", ten="Triều Tống", dem=False,
         nua=[("Fast and sharp. Extreme close-up, 100mm: a brush handle slams on the painted map three times. Snap to medium, "
               "85mm, fast push-in: the young war-party official in a dark-red robe smiles with contempt, mouth closed, the "
               "emperor a tiny blurred figure on the far golden throne behind him.",
               "Họ bảo ta / chỉ có ba đường."),
              ("Fast and sharp. Close, 85mm: an old general's hand, seen from behind, sweeps across the painted map toward the "
               "south, ink marks blurred. Snap to wide, 24mm, whip pan: the whole hall bows toward the far blurred throne, "
               "a heavy gong shakes the air.",
               "Họ kéo đại quân / sang đánh trả.")],
         audio="three hard taps on wood, a war drum hit on every cut, a heavy gong",
         ket="the hall bowing toward the far blurred throne"),
    dict(sc="HK", ten="Biển Khâm Châu", dem=True,
         nua=[("Fast and sharp. Aerial, 24mm, fast dive through the white sea mist; snap zoom as the first bow of the Lý fleet "
               "bursts out of the mist, then dozens more in long lines racing toward the dark coast.",
               "Ta chọn / đường thứ tư."),
              ("Fast and sharp. Medium, 50mm, handheld at water level: Lý soldiers leap from the bows into the chest-deep surf "
               "one after another. Snap to low tracking, 35mm: a wall of rattan shields over heads wades fast toward the open "
               "brick gate of Khâm Châu at grey dawn.",
               "Không chờ giặc / đến cửa.")],
         audio="one huge drum hit, oars, surf, splashing, running feet, drums faster",
         ket="the wall of shields wading toward the open gate"),
    dict(sc="UA", ten="Ung Châu", dem=True,
         nua=[("Fast and sharp. Aerial, top-down, fast: thousands of men pass earth sacks hand to hand, the ramp rising against "
               "the tall grey wall. Snap to close, 85mm: rows of drummers strike the huge war drums at once, dust jumping off "
               "the skins.",
               "Thành họ cao… / ta đắp đất cao hơn."),
              ("Fast and sharp. Wide, 24mm, fast tracking up the earth ramp at dawn: the wall of Lý rattan shields surges over "
               "the crenellations. Snap to crane rising: the Song defenders step back and lower their spears, the sun breaks "
               "over the wall; no weapon touches a body, nobody falls.",
               "Ung Châu / thất thủ.")],
         audio="huge war drums, a rising roar, a low choir", ket="the shield wall on top of the wall at sunrise"),
    dict(sc="NS", ten="Sông Như Nguyệt", dem=True,
         nua=[("Fast and sharp. Aerial, 24mm, night, fast push: on the north bank the vast Song army halted in a sea of torches "
               "at the river's edge. Snap to low, 35mm: rows of sharpened bamboo stakes on the dark south rampart, the torches "
               "reflected in the black water, a silent line of Lý shields and crossbows behind them.",
               "Giặc muốn qua sông… / phải qua chúng ta."),
              ("Slow and silent, no speech. Night, slow push-in: a small old temple behind the rampart glows with "
               "candlelight, incense smoke drifting out of its doors; inside, kneeling Lý soldiers slowly lift their heads, "
               "candlelight on their faces.",
               "")],
         audio="drums suddenly stopping, wind over the water, then total silence and one deep temple bell",
         ket="the kneeling soldiers in the candlelit temple"),
]

THO_CLIP = dict(sc="NB", ten="Câu thơ: Nam quốc sơn hà, Nam đế cư", dem=True)
THO_LOI = (1.6, 4.6)  # đọc 6 âm tiết trong 3 giây, có ngắt sau "hà"

# Thứ tự dựng: 9 đoạn (số clip, nửa; nửa None = clip câu thơ)
THU_TU = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (1, 1), (4, 0), (4, 1), (5, None)]


def doan(k, h):
    return THO if h is None else (B_DEN if (k, h) == (4, 1) else (A if h == 0 else B))


def prompt_tho():
    a, b = THO_LOI
    return NG.CAM_DAU + "\n\n" + " ".join([
        f"SPOKEN LANGUAGE: VIETNAMESE ONLY. From {a:.1f}s to {b:.1f}s ONE VOICE speaks, once, exactly: \"Nam quốc sơn hà, "
        "Nam đế cư.\" and nothing else. " + DOC_THO + " Voice: " + VOICE.replace(", the SAME voice in both halves", "") + "; deep, thunderous, from the chest, proud and "
        "absolutely certain, the last syllable \"cư\" held and echoing off the river. The general is seen ONLY from behind, "
        "so his face and mouth are never visible; nobody else speaks. After the line, from 4.8s, the whole army answers "
        "with ONE huge WORDLESS roar (no words at all).",
        "Important direction: one continuous take, no cuts, slow and grand; the climax of an epic historical war trailer.",
        "Timeline: 0-1.6s: wide, 24mm, low angle from behind: at dawn on top of the long earth rampart by the wide misty "
        "river, General Lý Thường Kiệt, seen ONLY from behind (a broad-shouldered man near sixty in a dark robe over dark "
        "leather lamellar, topknot, no helmet), stands alone facing the vast Lý army below; wind whips his robe; silence "
        "and one deep drum hit. 1.6-4.6s: he raises his right arm high as the line is spoken; the camera slowly rises "
        "over his shoulder. 4.8-10s: the endless ranks below slam their spears on the ground and lift their round rattan "
        "shields with one wordless roar; the camera keeps rising to reveal the whole army, the rampart line and the river "
        "in the golden dawn mist.",
        "Setting: at dawn, the long earth rampart along the south bank of the wide Như Nguyệt river, about 3 m high, "
        "fronted by rows of sharpened bamboo stakes; the vast Lý army in ranks on the flat ground below it; golden mist "
        "over the water. Period: Đại Việt, Lý dynasty, 1077.", T.STYLE_NIGHT,
        "Audio, in order: wind, one deep drum hit; during the line the music drops to almost silence so every syllable "
        "is perfectly clear; then the army's wordless roar, war drums and a full low male choir.",
        "Final frame: the general from behind with his arm raised, the army roaring below in the golden dawn, stable and clean.",
        T.guard(dict(sc="NB"), "Lý")])


def cua(nua_idx, text):
    """Khung giờ lời trong clip 10 giây: nửa đầu bắt đầu 0,5 s, nửa sau 5,6 s; 2,5 chữ mỗi giây."""
    n = len(re.findall(r"\w+", text))
    a = 0.5 if nua_idx == 0 else 5.6
    return a, round(a + max(n / 2.5, 0.9), 1)


def prompt(c):
    sc = T.SC[c["sc"]]
    loi = [(cua(i, t), t) for i, (_h, t) in enumerate(c["nua"]) if t]
    noi = " ".join(f"From {a:.1f}s to {b:.1f}s exactly these words and nothing else: \"{loi_muse(t)}\"" for (a, b), t in loi)
    noi += "" if len(loi) == 2 else " In the second half nobody speaks at all."
    return NG.CAM_DAU + "\n\n" + " ".join([
        "SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear Northern Vietnamese pronunciation, every syllable and tone "
        "clear, never English, never Chinese, never invented words (\"Nam quốc sơn hà, Nam đế cư\" is a Sino-Vietnamese "
        "reading, NOT Mandarin). ONLY ONE VOICE speaks, an off-screen voice-over: " + noi + f" Voice: {VOICE}. "
        "Nobody on screen speaks or moves their lips.",
        "Important direction: this 10-second clip is TWO HALVES of exactly 5 seconds each, inside the same scene: a hard "
        "cut at 5.0s from the first moment to the second. Each half is a fast trailer burst of quick snap cuts and sharp "
        "camera moves (whip pans, snap zooms, fast push-ins), an epic historical war trailer.",
        f"First half, 0-5s: {c['nua'][0][0]}", f"Second half, 5-10s: {c['nua'][1][0]}",
        f"Setting: {sc['lock']} Period: Đại Việt and Northern Song, 1075-1077.",
        T.STYLE_NIGHT if c["dem"] else T.STYLE_DAY,
        T.COMBAT if c["sc"] == "UA" else "",
        f"Audio, in order: {c['audio']}; under it {sc['amb']}; the music always stays under the voice.",
        f"Final frame: {c['ket']}, stable and clean.",
        T.guard(dict(sc=c["sc"]), "Lý Song")])


def main():
    tong = sum(doan(k, h)[1] - doan(k, h)[0] for k, h in THU_TU)
    plan = [f"# Dựng: python3 ../tools/tiktok.py --chi tiktok {BASE}.plan.txt {BASE}.mp4  (ra {BASE}-tiktok.mp4; mỗi clip dùng hai lần: nửa đầu và nửa sau)",
            "hook: Như Nguyệt 1077", "end: Như Nguyệt 1077 / 19h mỗi tối →", "nhan: AI tái hiện",
            "end_giay: 2", "chuyen: cat", ""]
    subs = []
    for j, (k, h) in enumerate(THU_TU, 1):
        a, b = doan(k, h)
        nhan = {1: "Biện Kinh · 1075", 2: "Khâm Châu · 1075", 4: "Ung Châu · 1076", 7: "Sông Như Nguyệt · 1077"}.get(j, "")
        plan.append(f"clip: {BASE}-{k}.mp4 | {nhan}" + (" | chuyen=fadeblack:0.5" if j == len(THU_TU) else "")
                    + f" | tiktok={a:g}-{b:g}")
        if h is None:
            subs.append(f"sub: {j} | {THO_LOI[0]}-{THO_LOI[1]} | {CAU_THO}")
            continue
        text = CLIPS[k - 1]["nua"][h][1]
        if text:
            sa, sb = cua(h, text)
            subs.append(f"sub: {j} | {sa}-{sb} | {text}")
    plan += [""] + subs
    md = [f"# Như Nguyệt 1077, trailer nhịp nhanh (khoảng {tong:.0f} giây)", "",
          f"**5 clip Muse × 10 giây: 4 clip cắt đôi thành các đoạn ~4,4 giây xếp xen kẽ, clip 5 riêng cho câu thơ (6,6 giây), "
          f"tổng khoảng {tong:.0f} giây** · "
          "cắt thẳng · một giọng: Lý Thường Kiệt ngoài hình (không khẩu hình) · đăng ngày 0, ghim đầu trang", "",
          "## Mạch", "",
          "Họ bảo ta chỉ có ba đường (triều Tống) → ta chọn đường thứ tư (hạm đội ra khỏi sương) → không chờ giặc đến cửa (đổ bộ) "
          "→ thành họ cao, ta đắp đất cao hơn (Ung Châu) → Ung Châu thất thủ → họ kéo đại quân sang đánh trả (triều Tống) → "
          "giặc muốn qua sông phải qua chúng ta (Như Nguyệt) → đền thờ lặng, trống tắt → **clip 5: tướng quay lưng trên thành, "
          "đọc đúng một câu \"Nam quốc sơn hà, Nam đế cư\"**, đại quân hô vang không lời, chữ kết.", "",
          "## Đoạn cuối: câu thơ phải đọc chính xác", "",
          "- Tách hẳn thành **clip 5 riêng**, một cú máy, chỉ một câu, không lời nào khác trong clip.",
          f"- Đọc từ {THO_LOI[0]:.1f} đến {THO_LOI[1]:.1f} giây, chậm, mỗi âm tiết như một nhịp trống; nhạc lặng hẳn khi đọc.",
          "- Prompt ghi rõ thanh điệu từng chữ: Nam (ngang) · quốc (sắc, tắc) · sơn (ngang) · hà (huyền) · ngắt · Nam (ngang) · "
          "đế (sắc) · cư (ngang, ngân dài); cấm đọc kiểu Hán phổ thông \"nán guó shān hé\".",
          "- Tướng chỉ quay từ phía sau nên không lo khẩu hình.",
          "- Kiểm tra khi nhận clip: nghe đủ **6 âm tiết, đúng thứ tự**, không thêm \"tiệt nhiên…\", không lẫn tiếng Trung. "
          "Sai thì tạo lại; tạo 3 lần vẫn sai thì tạo clip 5 **không lời** (xóa đoạn SPOKEN, ghi \"no speech\") rồi lồng "
          "giọng đọc thu sẵn hoặc giọng đọc máy vào hậu kỳ (gửi em file tiếng, em ghép).", "",
          "## Thứ tự dựng (9 đoạn)", "", "| Đoạn | Lấy từ | Lời |", "|---|---|---|"]
    for j, (k, h) in enumerate(THU_TU, 1):
        a, b = doan(k, h)
        if h is None:
            md.append(f"| {j} | **clip 5 ({a:g}–{b:g} s) · {THO_CLIP['ten']}** | **{CAU_THO.replace(' / ', ' ')}** |")
        else:
            t = CLIPS[k - 1]['nua'][h][1].replace(' / ', ' ') or "(không lời)"
            md.append(f"| {j} | clip {k}, {'nửa đầu' if h == 0 else 'nửa sau'} ({a:g}–{b:g} s) · {CLIPS[k - 1]['ten']} | {t} |")
    md += [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh, tạo trước)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['sc']} · {T.SC[c['sc']]['name']}** (clip {i}): lưu thành `{BASE}-canh-{c['sc']}.png`", "```",
               T.SC[c["sc"]]["img"], "```", ""]
    md += [f"**Cảnh NB · tướng quay lưng trên thành lúc rạng sáng** (clip 5): lưu thành `{BASE}-canh-tho.png`", "```",
           "At dawn on top of a long earth rampart by a wide misty river, a broad-shouldered Lý general near sixty seen ONLY "
           "from behind, dark robe over dark leather lamellar armor, topknot, no helmet, a long sabre at his side, standing "
           "alone facing a vast Lý army in perfect ranks below: foot soldiers in short brown and indigo cotton jackets and "
           "knee-length trousers, bare feet, topknots, round rattan shields, long spears upright like a forest, golden sunrise "
           "mist, low angle from behind, photorealistic cinematic, vertical 9:16, no flags, no writing, realistic.", "```", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"## Clip {i} · cảnh {c['sc']} · {c['ten']} (hai nửa)",
               f"File Muse đặt tên: `{BASE}-{i}.mp4` · Ảnh khung đầu: `{BASE}-canh-{c['sc']}.png` · trailer dùng **cả hai nửa** "
               f"(0–4,4 s và 5,4–9,8 s), đặt ở hai chỗ khác nhau", "",
               "**Lời:** " + " · ".join(f"{cua(h, t)[0]:.1f}–{cua(h, t)[1]:.1f}s \"{loi_muse(t)}\"" if t else "nửa sau không lời"
                                       for h, (_x, t) in enumerate(c["nua"])), "",
               "**Video (Muse)**", "```", prompt(c), "```", ""]
    md += [f"## Clip 5 · cảnh NB · {THO_CLIP['ten']} (đoạn kết, quan trọng nhất)",
           f"File Muse đặt tên: `{BASE}-5.mp4` · Ảnh khung đầu: `{BASE}-canh-tho.png` · trailer dùng {THO[0]:g}–{THO[1]:g} s", "",
           f"**Lời:** {THO_LOI[0]:.1f}–{THO_LOI[1]:.1f}s \"Nam quốc sơn hà, Nam đế cư.\" (đúng 6 âm tiết, một lần)", "",
           "**Video (Muse)**", "```", prompt_tho(), "```", ""]
    md += ["## Đăng", "", "**Hook / ảnh bìa:**", "```", "Họ bảo ta / chỉ có ba đường", "```", "", "**Mô tả:**", "```",
           "Họ bảo Đại Việt chỉ có ba đường. Ta chọn đường thứ tư ⚔️ Khâm Châu, Ung Châu, sông Như Nguyệt… Nam quốc sơn hà, "
           "Nam đế cư! Loạt Như Nguyệt 1077: 10 tập lớn lúc 19h, 10 tập nhỏ lúc 12h. Xem tập 1 \"Ngồi yên đợi giặc?\" 👇",
           "#nhunguyet1077 #lythuongkiet #namquocsonha #lichsuvietnam #povdaiviet", "```", "",
           "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((BASE + ".md", md), (BASE + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(BASE, len(THU_TU), "đoạn", round(tong, 1), "giây")
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    xuat_word.convert(os.path.join(HERE, BASE + ".md"))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), BASE + ".md", BASE], cwd=HERE,
                   check=True, capture_output=True)


if __name__ == "__main__":
    main()
