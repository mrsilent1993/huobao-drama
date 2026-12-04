#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" nhịp nhanh, khoảng 37 giây (04/12/2026, anh: "30-40s, nhịp nhanh, cắt đôi 5s cho mỗi clip").

4 clip Muse x 10 giây; mỗi clip là HAI NỬA 5 giây (hai khoảnh khắc trong cùng một cảnh, cắt thẳng ở giây 5). Khi dựng,
mỗi clip bị cắt đôi thành 2 đoạn khoảng 4,6 giây và 8 đoạn được xếp XEN KẼ (triều Tống ↔ chiến trường), nối bằng cắt
thẳng. Một giọng duy nhất: giọng Lý Thường Kiệt ngoài hình (không khẩu hình); mỗi nửa một câu rất ngắn.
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
A = (0.0, 4.6)    # đoạn dùng của nửa đầu
B = (5.2, 9.8)    # đoạn dùng của nửa sau (bỏ 0,2 giây quanh chỗ cắt giữa clip)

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
              ("Slower and grand. Night, push-in: a small old temple behind the rampart glows with candlelight, incense smoke "
               "drifting out of its doors. Cut to aerial, rising: the whole river line at dawn, mist, the endless Lý ranks "
               "raising their spears in silence.",
               "Nam quốc sơn hà, / Nam đế cư!")],
         audio="drums suddenly stopping, wind over the water, a deep temple bell, then the choir and one final drum",
         ket="the river line at dawn, the Lý ranks raising their spears"),
]

# Thứ tự dựng: 8 đoạn xen kẽ (số clip, nửa)
THU_TU = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (1, 1), (4, 0), (4, 1)]


def cua(nua_idx, text):
    """Khung giờ lời trong clip 10 giây: nửa đầu bắt đầu 0,5 s, nửa sau 5,6 s; 2,5 chữ mỗi giây."""
    n = len(re.findall(r"\w+", text))
    a = 0.5 if nua_idx == 0 else 5.6
    return a, round(a + max(n / 2.5, 0.9), 1)


def prompt(c):
    sc = T.SC[c["sc"]]
    loi = [(cua(i, t), t) for i, (_h, t) in enumerate(c["nua"])]
    noi = " ".join(f"From {a:.1f}s to {b:.1f}s exactly these words and nothing else: \"{loi_muse(t)}\"" for (a, b), t in loi)
    return NG.CAM_DAU + "\n\n" + " ".join([
        "SPOKEN LANGUAGE: VIETNAMESE ONLY (tiếng Việt), clear Northern Vietnamese pronunciation, every syllable and tone "
        "clear, never English, never Chinese, never invented words (\"Nam quốc sơn hà, Nam đế cư\" is a Sino-Vietnamese "
        "reading, NOT Mandarin). ONLY ONE VOICE speaks, an off-screen voice-over, twice: " + noi + f" Voice: {VOICE}. "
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
    tong = sum((A if h == 0 else B)[1] - (A if h == 0 else B)[0] for _k, h in THU_TU)
    plan = [f"# Dựng: python3 ../tools/tiktok.py --chi tiktok {BASE}.plan.txt {BASE}.mp4  (ra {BASE}-tiktok.mp4; mỗi clip dùng hai lần: nửa đầu và nửa sau)",
            "hook: Như Nguyệt 1077", "end: Như Nguyệt 1077 / 19h mỗi tối →", "nhan: AI tái hiện",
            "end_giay: 2", "chuyen: cat", ""]
    subs = []
    for j, (k, h) in enumerate(THU_TU, 1):
        c = CLIPS[k - 1]
        a, b = A if h == 0 else B
        nhan = {1: "Biện Kinh · 1075", 2: "Khâm Châu · 1075", 4: "Ung Châu · 1076", 7: "Sông Như Nguyệt · 1077"}.get(j, "")
        plan.append(f"clip: {BASE}-{k}.mp4 | {nhan}" + (" | chuyen=fadeblack:0.5" if j == len(THU_TU) else "")
                    + f" | tiktok={a:g}-{b:g}")
        (sa, sb), text = cua(h, c["nua"][h][1]), c["nua"][h][1]
        subs.append(f"sub: {j} | {sa}-{sb} | {text}")
    plan += [""] + subs
    md = ["# Như Nguyệt 1077, trailer nhịp nhanh (khoảng 37 giây)", "",
          f"**4 clip Muse × 10 giây, mỗi clip cắt đôi thành 2 đoạn ~4,6 giây → 8 đoạn xếp xen kẽ, tổng khoảng {tong:.0f} giây** · "
          "cắt thẳng · một giọng: Lý Thường Kiệt ngoài hình (không khẩu hình) · đăng ngày 0, ghim đầu trang", "",
          "## Mạch", "",
          "Họ bảo ta chỉ có ba đường (triều Tống) → ta chọn đường thứ tư (hạm đội ra khỏi sương) → không chờ giặc đến cửa (đổ bộ) "
          "→ thành họ cao, ta đắp đất cao hơn (Ung Châu) → Ung Châu thất thủ → họ kéo đại quân sang đánh trả (triều Tống) → "
          "giặc muốn qua sông phải qua chúng ta (Như Nguyệt) → \"Nam quốc sơn hà, Nam đế cư!\" (đền bên sông, đại quân giơ giáo), chữ kết.", "",
          "## Thứ tự dựng (8 đoạn)", "", "| Đoạn | Lấy từ | Lời |", "|---|---|---|"]
    md += [f"| {j} | clip {k}, {'nửa đầu (0–4,6 s)' if h == 0 else 'nửa sau (5,2–9,8 s)'} · {CLIPS[k - 1]['ten']} | "
           f"{CLIPS[k - 1]['nua'][h][1].replace(' / ', ' ')} |" for j, (k, h) in enumerate(THU_TU, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh, tạo trước)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['sc']} · {T.SC[c['sc']]['name']}** (clip {i}): lưu thành `{BASE}-canh-{c['sc']}.png`", "```",
               T.SC[c["sc"]]["img"], "```", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"## Clip {i} · cảnh {c['sc']} · {c['ten']} (hai nửa)",
               f"File Muse đặt tên: `{BASE}-{i}.mp4` · Ảnh khung đầu: `{BASE}-canh-{c['sc']}.png` · trailer dùng **cả hai nửa** "
               f"(0–4,6 s và 5,2–9,8 s), đặt ở hai chỗ khác nhau", "",
               "**Lời:** " + " · ".join(f"{cua(h, t)[0]:.1f}–{cua(h, t)[1]:.1f}s \"{loi_muse(t)}\"" for h, (_x, t) in enumerate(c["nua"])), "",
               "**Video (Muse)**", "```", prompt(c), "```", ""]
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
