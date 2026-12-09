"""Khung dựng chung cho ngoại truyện Bạch Đằng 1288: từ một dict tập → file .md + .plan.txt + Word + zip prompt txt.
Mỗi clip một người nói, lời tiếng Việt đặt đầu prompt, khóa bối cảnh theo cảnh, Anh Tư chỉ đùa với đồng đội hoặc tự trêu mình.
"""
import os
import re
import subprocess
import sys

from _tap3 import FACE, V_TU, SO_RULE, noi, spoken
from _tap8 import AUDIO, EPIC, V_NARR, V_CAI, TECH, COMBAT
from series import loi_muse, tieng_viet
import may_quay as MQ  # 07/12: ngữ pháp máy quay cho Muse (bật bằng ep['may_quay'])

HERE = os.path.dirname(os.path.abspath(__file__))

V_LAO = ("a slow, warm, slightly hoarse male voice of a man in his 70s, Northern Vietnamese countryside accent, calm and "
         "wise")
V_BA = "a warm, brisk female voice of a woman in her 60s, Northern Vietnamese countryside accent, kind but bossy"
V_SU = "a calm, soft, educated male voice of a scholar-official in his 50s, Northern Vietnamese accent, measured"

WHO = {"tu": "ANH TƯ", "cai": "THE SQUAD LEADER", "narr": "the NARRATOR (off-screen voice-over)",
       "lao": "THE OLD FISHERMAN", "cu": "THE OLD VILLAGE MAN", "ba": "THE OLD VILLAGE WOMAN", "su": "THE OLD ENVOY"}
NAME = {"tu": "Anh Tư", "cai": "Cai đội", "narr": "Dẫn chuyện", "lao": "Ông lão chài", "cu": "Cụ ông", "ba": "Bà cụ", "su": "Ông sứ thần"}
VOICE = {"tu": V_TU, "cai": V_CAI, "narr": V_NARR, "lao": V_LAO, "cu": V_LAO, "ba": V_BA, "su": V_SU}

BASE_T = ("Epic cinematic historical film, live-action, photorealistic, sweeping aerial and crane shots, vertical 9:16. "
          "Vietnam, Trần dynasty, {era}: Trần soldiers with topknots, black-lacquered teeth, brown cotton tunics; villagers "
          "in brown and indigo cotton clothes. Trần kings, Trần Hưng Đạo and every real general are seen ONLY from behind or "
          "far away. Yuan soldiers, when present, are shown as tired human beings, never as a joke. No text, no subtitles, no "
          "readable writing anywhere, NO FLAGS, BANNERS OR PENNANTS anywhere (also none on mast tops), no blood, no gore, no "
          "wounds, no dead bodies, nobody killed on screen, no children.")
FELLOW = ("his fellow soldier Mít, a thin young Trần soldier about 20, who only listens and reacts and never speaks")


GIA_TUONG = ("This shot is an IMAGINED alternate history, not real events: grade it cold and desaturated, blue-grey "
             "light, slightly hazy, clearly different from the warm real scenes.")


def noi_tiep(ep, i):
    """03/12 (Như Nguyệt): clip i (đếm từ 0) nối liền clip trước khi cùng cảnh và cả hai đều có Anh Tư: ảnh khung đầu là
    khung cuối của clip trước, prompt cấm quay lại đầu cảnh (Muse hay dựng lại từ ảnh khung đầu chung của cảnh)."""
    if not ep.get("lien_tuc") or i == 0:
        return None
    c, p = ep["clips"][i], ep["clips"][i - 1]
    if c["scene"] != p["scene"]:
        return None
    if ep.get("noi_tat_ca"):  # 09/12: video time-lapse máy khóa (không có Anh Tư) cũng nối khung cuối
        return p
    if not (face_in(c, ep["scenes"]) and face_in(p, ep["scenes"])):
        return None
    return p


def video_prompt(ep, c, prev=None):
    a, b, text = c["line"]
    sc = ep["scenes"][c["scene"]]
    face = FACE + "." if c["who"] == "tu" or "Anh Tư" in c["cam"] or "Anh Tư" in sc["lock"] else ""
    dau = (ep["khong_anh_mau"] if face else ep["cam_dau"]) + "\n\n" if ep.get("cam_dau") else ""
    lock = sc["lock"]
    if prev is not None:
        dau = ep["cam_noi"] + "\n\n"
        lock = ("Setting, ALREADY ESTABLISHED in the previous clip, just keep going inside it (do not re-establish it, "
                "do not move anyone back to where the scene started): "
                + re.sub(r"^SCENE \w+ \([^)]*\): ", "", lock)
                + f" The previous clip ended on: {prev.get('end') or 'the same moment'}; this clip begins at exactly that "
                "moment and moves the action forward.")
    return dau + " ".join(x for x in [
        tieng_viet(WHO[c["who"]], VOICE[c["who"]], loi_muse(text), a, b),
        "One continuous 10-second shot, no cut.",
        f"Camera: {MQ.steadi(c['cam']) if ep.get('may_quay') else c['cam']}.",
        (MQ.luat(c["cam"], dem="night" in c["cam"].lower(), chien=bool(c.get("combat"))) if ep.get("may_quay") else ""),
        (COMBAT if c.get("combat") else ""),
        (GIA_TUONG if c.get("nhan") else ""),
        (f"THE ONE SPECTACLE of this clip, cause and effect in order: {c['spec']}." if c.get("spec") else ""),
        " ".join(ep.get("ent", {})[k] for k in c.get("ent", [])), lock, face, (ep.get("khong_anh_mau", "") if face and not ep.get("cam_dau") else ""), ep.get("base_t", BASE_T).format(era=ep["era"]),
        AUDIO.format(amb=sc["amb"]), TECH if c.get("spec") else "",
        (f"Final frame: {c['end']}, stable and clean." if c.get("end") else ""), SO_RULE] if x)


def dang_bai(ep):
    d = ep["dang"]
    loai, tag = ep.get("loai", "ngoại truyện"), ep.get("tag", "#ngoaitruyen")
    so = f" {ep['so']}{ep.get('tong', '')}" if ep.get("so_tieu_de") else ""  # Như Nguyệt: "tập 5/10"
    L, LT = ep.get("loat", "Bạch Đằng 1288"), ep.get("loat_tag", "#bachdang1288")
    tra_loi = "\n".join(f"{i}. {x}" for i, x in enumerate(d["tra_loi"], 1))
    alt = "\n".join(d["hook_alt"])
    return f"""## Đăng TikTok

**Hook** (chữ to ở giây đầu, dùng luôn làm chữ trên ảnh bìa):
```
{ep['hook']}
```

Hook dự phòng:
```
{alt}
```

**Tiêu đề:**
```
{d['tieu_de']} | {L} {loai}{so}
```

**Mô tả và hashtag:**
```
{d['mo_ta']} Đây là {loai}{so} của loạt {L}. {d['hoi']} 👇
#povlichsu #POV #lichsuvietnam #xuhuong #fyp {LT} {tag} #anhtu {d['tag_tt']}
```

**Bình luận ghim:**
```
{d['ghim']}
```

**Mẫu trả lời 60 phút đầu:**
{tra_loi}

Khi đăng: bật nhãn "Nội dung do AI tạo".

## Đăng YouTube Shorts

**Tiêu đề:**
```
{d['tieu_de']} | {L} {loai}{so} #Shorts
```

**Mô tả:**
```
{d['mo_ta']} {loai.capitalize()} của loạt {L}.

Video do AI tạo, dựa trên sử liệu ({d['nguon']}); nhân vật Anh Tư và lời thoại là hư cấu.

#Shorts #povlichsu #lichsuvietnam {LT} #anhtu {d['tag_tt']}
```

**Thẻ:**
```
{d['the']}, {ep.get('the_duoi', 'bạch đằng 1288, kháng chiến chống nguyên, nhà trần')}, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts
```

Mục **"Sử dụng AI"** (AI use) trong phần Thuộc tính chọn **Có**.

## Đăng Facebook

**Caption:**
```
Cả nhà ơi, {ep.get('gio', '12h trưa')} nay có {loai} {L}: {d['tieu_de'].lower()} {d['icon']}

{d['fb']}

{d['hoi']} 👇

{ep.get('loat_fb', '#BachDang1288')} {ep.get('tag_fb', '#NgoaiTruyen')} #POVMotNgayODaiViet #LichSuVietNam
```

Đăng dạng **Reel**, cùng một bản với TikTok và YouTube. Bật "Thông tin về AI"."""


def face_in(c, scenes):
    return c["who"] == "tu" or "Anh Tư" in c["cam"] or "{FACE}" in scenes[c["scene"]]["img"]


def build(ep):
    base, clips, scenes = ep["base"], ep["clips"], ep["scenes"]
    out_dir = ep.get("dir", HERE)
    md_name = base + ".md"
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            f"hook: {ep['hook']}", f"end: {ep.get('end', 'Follow để xem thêm / ngoại truyện Bạch Đằng →')}",
            "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: fade 0.3", ""]
    subs, chus = [], []
    n = len(clips)
    prevs = [noi_tiep(ep, i) for i in range(n)]
    for i, p in enumerate(prevs):              # clip nối liền: cắt thẳng, không hòa hình (hòa hình làm lộ chỗ nối)
        if p is not None and not clips[i].get("chuyen"):
            clips[i]["chuyen"] = "cat"
    total = n * 10 - sum((float(c["chuyen"].split(":")[1]) if ":" in c["chuyen"] else 0.0) if c.get("chuyen") else 0.3
                         for c in clips[1:])
    speakers = sorted({c["who"] for c in clips}, key=list(NAME).index)
    loai = ep.get("loai", "ngoại truyện")
    L = ep.get("loat", "Bạch Đằng 1288")
    md = [f"# {L}, {loai} {ep['so']}: {ep['title']}", "",
          f"**Loạt:** {L}, {loai} {ep['so']}{ep.get('tong', '/10')} · **{n} clip, khoảng {int(total // 60)} phút "
          f"{int(total % 60)} giây**, một bản dùng chung TikTok, YouTube, Facebook · **{ep['dat_xem']}**", "",
          f"**File Muse đặt tên:** `{base}-1..{n}.mp4` · **Người nói:** " + ", ".join(NAME[s] for s in speakers)
          + ". Anh Tư giọng Bắc (một giọng cố định); dẫn chuyện giọng Bắc trầm. "
          + ("Anh Tư đi một mình, nói thẳng với người xem." if ep.get("khong_mit") else "Mít (đồng đội trẻ) không bao giờ nói."), "",
          "## Mạch tập", ""] + [f"- {x}" for x in ep["mach"]] + ["", "**Lịch sử:**"] + [f"- {x}" for x in ep["lich_su"]] + [
          "", "## Xem nhanh: toàn bộ hội thoại", "", "| Clip | Cảnh | Người nói (duy nhất) | Câu |", "|---|---|---|---|"]
    md += [f"| {i}{' (giả tưởng)' if c.get('nhan') else ''} | {c['scene']} · {scenes[c['scene']]['name']} | {NAME[c['who']]} | {spoken(c['line'][2])} |"
           for i, c in enumerate(clips, 1)] + [""]
    if any(x is not None for x in prevs):
        md += ["## Làm liên tục (đọc trước khi tạo)", "",
               "Các clip ghi **nối liền clip trước** phải tạo **lần lượt**: tạo xong clip trước, cắt **khung cuối** của nó làm "
               "ảnh khung đầu cho clip sau (không dùng lại ảnh cảnh chung, vì Muse sẽ quay lại từ đầu cảnh). Cắt khung cuối:", "",
               "```", f"python3 ../tools/khung_cuoi.py {base}-1.mp4 {base}-2.mp4 {base}-3.mp4", "```", "",
               f"(ra `{base}-1-cuoi.png`, `{base}-2-cuoi.png`…; hoặc gửi clip cho em cắt hộ). Nếu Muse có chức năng "
               "\"nối tiếp / extend từ khung cuối\" thì dùng chức năng đó cũng được, vẫn dán prompt của clip sau.", ""]
    md += ["## Ảnh khung đầu từng cảnh (tạo một lần, dùng chung cho các clip cùng cảnh, kèm `anh_tu_ref.png`)", ""]
    for k, sc in scenes.items():
        idx = ", ".join(str(i) for i, c in enumerate(clips, 1) if c["scene"] == k and prevs[i - 1] is None)
        md += [f"**Cảnh {k} · {sc['name']}** (clip {idx}): lưu thành `{base}-canh-{k}.png`", "```",
               sc["img"].format(FACE=FACE) + (ep.get("ref_scope", "") if "{FACE}" in sc["img"] else ""), "```", ""]
    for i, c in enumerate(clips, 1):
        f = f"{base}-{i}.mp4"
        a, b, text = c["line"]
        p = prevs[i - 1]
        anh = (f"**khung cuối của clip {i - 1}** `{base}-{i - 1}-cuoi.png` (KHÔNG dùng ảnh cảnh chung; tạo clip "
               f"{i - 1} xong mới cắt khung cuối rồi tạo clip này)" if p is not None else f"`{base}-canh-{c['scene']}.png`")
        md += [f"## Clip {i} · cảnh {c['scene']} · {scenes[c['scene']]['name']}" + (" · nối liền clip trước" if p is not None else ""),
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: {anh}"
               + ("" if ep.get("khong_anh_mau") else (" + `anh_tu_ref.png`" if c["who"] == "tu" or "{FACE}" in scenes[c["scene"]]["img"] else ""))
               + (" (tạo video: **không** đính kèm ảnh mẫu Anh Tư)" if ep.get("khong_anh_mau") and face_in(c, scenes) else ""), "",
               f"**Chỉ {NAME[c['who']]} nói ({a:.1f}–{b:.1f}s):** \"{spoken(text)}\""
               + (f" · *Muse đọc:* \"{noi(text)}\"" if noi(text) != spoken(text) else ""), "",
               "**Video (Muse)**", "```", video_prompt(ep, c, p), "```", ""]
        if c.get("phe"):                       # chữ chú thích phe (Tống/Lý), hậu kỳ chèn
            md[-1:-1] = ["**Chữ chú thích phe (hậu kỳ chèn, Muse không tạo chữ):** " + " · ".join(
                f"\"{pt}\" ({'ô đỏ, ' + ep.get('phe_ten', ('Lý', 'Tống'))[1] if ps == 'tong' else 'ô chàm, ' + ep.get('phe_ten', ('Lý', 'Tống'))[0]}) {pa:g}–{pb:g}s" for pa, pb, pt, ps in c["phe"]), ""]
        extra = (f" | chuyen={c['chuyen']}" if c.get("chuyen") else "") + (f" | nhan={c['nhan']}" if c.get("nhan") else "")
        plan.append(f"clip: {f} | {c.get('label', '')}{extra}")
        subs.append(f"sub: {i} | {a}-{b} | {text}")
        chus += [f"chu: {i} | {pa}-{pb} | {pt} | {ps}" for pa, pb, pt, ps in c.get("phe", [])]
    plan += [""] + subs + ([""] + chus if chus else [])
    md += [dang_bai(ep), "", "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((md_name, md), (base + ".plan.txt", plan)):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(base, round(total, 1))
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    xuat_word.convert(os.path.join(out_dir, md_name))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), md_name, base], cwd=out_dir,
                   check=True, capture_output=True)
