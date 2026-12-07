"""Build one episode of the time-travel POV channel (Dave + period characters, one speaker per 10 s clip).

Usage:  python3 content-en/tools/build_pov.py content-en/<ep>/ep.py
Writes <slug>.md (sheet + every prompt, for anh), <slug>-prompts.txt (Muse), <slug>.srt, <slug>-post.txt.
Stops with `bad N` if the standard is broken.
"""
import glob
import importlib.util
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402  (captions, words, ts, ASPECT, SAFETY wording)
import characters as ch  # noqa: E402
from camera import GRADE, rules  # noqa: E402

CLIP = build.CLIP_SEC
SPEAK_FROM, SPEAK_TO = 0.4, 9.2
WORDS_MIN, WORDS_MAX = 10, 19          # 8.8 s speaking window; measured TTS ~2.1 words/s
JOKES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "KHO-CAU-HAI-DAVE.md")


def load(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP


def joke_bank():
    return {int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", open(JOKES, encoding="utf-8").read(), re.M)}


def jokes_used_elsewhere(path):
    used = {}
    root = os.path.dirname(os.path.dirname(os.path.abspath(path)))
    for f in glob.glob(os.path.join(root, "*", "ep*.py")):
        if os.path.abspath(f) == os.path.abspath(path):
            continue
        try:
            ep = load(f)
        except Exception:
            continue
        if ep.get("format") != "pov":
            continue
        for c in ep["clips"]:
            if c.get("joke"):
                used[c["joke"]] = ep["slug"]
    return used


def check(ep, path):
    bad, bank, used = [], joke_bank(), jokes_used_elsewhere(path)
    speakers = {"Dave", "Narrator", *ep.get("cast", {})}
    seen = set()
    for i, c in enumerate(ep["clips"], 1):
        n = build.words(c["vo"])
        if not WORDS_MIN <= n <= WORDS_MAX:
            bad.append(f"clip {i}: {n} words (want {WORDS_MIN}-{WORDS_MAX})")
        if c["speaker"] not in speakers:
            bad.append(f"clip {i}: unknown speaker {c['speaker']}")
        if c["scene"] not in ep["scenes"]:
            bad.append(f"clip {i}: unknown scene {c['scene']}")
        if c["grade"] not in ("A", "B", "C"):
            bad.append(f"clip {i}: grade must be A/B/C")
        if c["speaker"] == "Dave" and not c.get("dave", True):
            bad.append(f"clip {i}: Dave speaks but is marked off screen")
        j = c.get("joke")
        if j:
            if j not in bank:
                bad.append(f"clip {i}: joke {j} not in KHO-CAU-HAI-DAVE.md")
            if j in used:
                bad.append(f"clip {i}: joke {j} already used in {used[j]}")
            if j in seen:
                bad.append(f"clip {i}: joke {j} used twice")
            seen.add(j)
        for card in build.captions(c["vo"]):
            if any(len(l) > build.CAP_LINE for l in card.split("\n")):
                bad.append(f"clip {i}: caption line too long")
    if not any(c.get("joke") for c in ep["clips"]):
        bad.append("no joke from the bank in this episode")
    # Hook and gag density: short videos live or die on Dave's lines and the first seconds.
    clips = ep["clips"]
    if clips[0]["speaker"] != "Dave" or not clips[0].get("joke"):
        bad.append("clip 1 must be Dave saying a joke from the bank (hook in the first seconds)")
    if sum(c["speaker"] == "Dave" for c in clips) < 3:
        bad.append("Dave must speak in at least 3 clips")
    narr = sum(c["speaker"] == "Narrator" for c in clips)
    if narr > (1 if ep.get("no") == 0 else 0):
        bad.append(f"{narr} Narrator clips (period episodes: none, intro: max 1)")
    plot = 0
    for i, c in enumerate(clips, 1):
        if not c.get("joke") and c["grade"] not in ("A", "B"):
            if c.get("plot"):
                plot += 1
            else:
                bad.append(f"clip {i}: needs a joke or an A/B fact (or mark plot=True, max 1)")
    if plot > 1:
        bad.append(f"{plot} plot-only clips (max 1)")
    return bad


def speech(ep, c):
    who = c["speaker"]
    if who == "Narrator":
        head = (f"From {SPEAK_FROM}s to {SPEAK_TO}s ONLY the off-screen Narrator speaks, once, slowly and clearly, "
                f"exactly these English words and nothing else: \"{c['vo']}\" {ch.NARRATOR_VOICE} "
                "Nobody on screen speaks; every mouth stays closed.")
    else:
        voice = ch.DAVE_VOICE if who == "Dave" else ep["cast"][who]["voice"]
        head = (f"From {SPEAK_FROM}s to {SPEAK_TO}s ONLY {who.upper()} speaks, once, at a natural pace, exactly these "
                f"English words and nothing else: \"{c['vo']}\" {voice} Nobody else speaks; everyone else keeps their "
                "mouth closed.")
    return ("SPOKEN LANGUAGE: ENGLISH ONLY, clear natural pronunciation, never gibberish or invented words. " + head)


def look(ep, on_screen):
    parts = []
    if "Dave" in on_screen:
        parts.append(ch.DAVE_LOOK)
    for k in on_screen:
        if k in ep.get("cast", {}):
            parts.append(f"{k}: {ep['cast'][k]['look']}")
    return " ".join(parts)


def main(path):
    ep = load(path)
    aspect = ep.get("aspect", "9:16")
    build.CAP_LINE = 42 if aspect == "16:9" else 32
    bad = check(ep, path)
    print(f"bad {len(bad)}")
    for b in bad:
        print("  -", b)
    if bad:
        sys.exit(1)
    out = os.path.dirname(os.path.abspath(path))
    slug, clips = ep["slug"], ep["clips"]
    tail = " ".join([ep["style"], GRADE[ep.get("grade", "natural")], build.ASPECT[aspect] + "."])
    setting = ep.get("setting_rule", "- Everyone except Dave wears period-correct clothing; no modern objects anywhere "
                                     "except Dave's own hoodie, joggers, sneakers and red backpack.")
    hard = ("HARD RULES, highest priority, never break any of them:\n"
            "- One continuous 10-second shot, no cut, no fade, no still frame.\n"
            f"{setting}\n"
            "- No flags or banners, no on-screen text or letters, no blood, no injury, no violence, no children's "
            "faces.\n")

    frames, vids = [], []
    for k, s in ep["scenes"].items():
        who = s.get("on_screen", [])
        p = " ".join(x for x in [s["text"], look(ep, who), tail, ch.REF_RULE if "Dave" in who else ""] if x)
        used = [str(i) for i, c in enumerate(clips, 1) if c["scene"] == k]
        frames.append((k, used, "Dave" in who, p))
    for i, c in enumerate(clips, 1):
        who = c.get("on_screen", ep["scenes"][c["scene"]].get("on_screen", []))
        cam = rules(c["camera"], night=c.get("night", False), far_crowd=c.get("far_crowd", False))
        p = (hard + "\n" + speech(ep, c) + f" Camera: {c['camera']} {cam} Action: {c['action']} " + look(ep, who) +
             " " + tail + (" " + ch.REF_RULE if "Dave" in who else ""))
        vids.append((i, c, "Dave" in who, p))

    txt = [f"# {ep['title_en']} — Muse prompts\n", "## Dave reference photo (make once, reuse in every episode) -> "
           "dave_ref.png\n" + ch.DAVE_REF_PROMPT + "\n", "## Start frames\n"]
    txt += [f"### Scene {k} (clips {', '.join(u)}){' + attach dave_ref.png' if d else ''} -> {slug}-scene-{k}.png\n{p}\n"
            for k, u, d, p in frames]
    txt.append("## Clips\n")
    txt += [f"### Clip {i} -> {slug}-{i}.mp4 (start frame: scene {c['scene']}{'; attach dave_ref.png' if d else ''})\n"
            f"{p}\n" for i, c, d, p in vids]
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write("\n".join(txt))

    srt, n = [], 1
    for i, c in enumerate(clips):
        cards = build.captions(c["vo"])
        t0, total = i * CLIP + SPEAK_FROM, sum(build.words(x) for x in cards)
        for card in cards:
            d = (SPEAK_TO - SPEAK_FROM) * build.words(card) / total
            srt.append(f"{n}\n{build.ts(t0)} --> {build.ts(t0 + d)}\n{card}\n")
            n, t0 = n + 1, t0 + d
    open(os.path.join(out, f"{slug}.srt"), "w").write("\n".join(srt))
    open(os.path.join(out, f"{slug}-post.txt"), "w").write(ep["post"].strip() + "\n")

    m = [f"# Tập {ep['no']}: {ep['title_vi']}\n",
         f"**Tên tiếng Anh:** {ep['title_en']} · **{len(clips)} clip, {len(clips) * CLIP} giây** · {aspect} · "
         f"mỗi clip một người nói (0,4–9,2 giây), Muse tạo giọng và khớp môi\n",
         f"**Chữ mở đầu (0–2,6 giây):** {ep['hook']}  \n**Chữ cuối:** {ep['end_card']}\n",
         f"**Files:** `{slug}-1..{len(clips)}.mp4` · ảnh mẫu `dave_ref.png` (tạo một lần, dùng cho mọi tập)\n",
         "## Xem nhanh\n", "| # | Người nói | Câu | Số từ | Hình | Máy (Melies) | Câu hài | Sử liệu |",
         "|---|---|---|---|---|---|---|---|"]
    for i, c in enumerate(clips, 1):
        m.append(f"| {i} | {c['speaker']} | {c['vo']} | {build.words(c['vo'])} | {c['scene']} · {c['shot_vi']} | "
                 f"{c['camera_vi']} | {c.get('joke') or ''} | {c['grade']} |")
    m.append("\n## Nhân vật trong tập\n")
    m.append("- **Dave:** nhân vật chính cố định (xem `NHAN-VAT-DAVE.md`).")
    m += [f"- **{k}:** {v['vi']}" for k, v in ep.get("cast", {}).items()]
    m.append("\n## Nguồn và độ chắc\n")
    m += [f"- {s}" for s in ep["sources"]]
    m.append("\n## Lỗi cần soi khi duyệt clip\n")
    m += [f"- {s}" for s in ep["anachronisms"]]
    m.append("\n## Ảnh khung đầu\n")
    m += [f"**Cảnh {k}** (clip {', '.join(u)}){' · đính kèm `dave_ref.png`' if d else ''} → `{slug}-scene-{k}.png`\n"
          f"```\n{p}\n```\n" for k, u, d, p in frames]
    m.append("## Từng clip\n")
    for i, c, d, p in vids:
        m.append(f"### Clip {i} · cảnh {c['scene']} · {c['shot_vi']}\n")
        m.append(f"File Muse: `{slug}-{i}.mp4` · Ảnh khung đầu: `{slug}-scene-{c['scene']}.png`"
                 f"{' · đính kèm `dave_ref.png`' if d else ''}\n")
        m.append(f"**Chỉ {c['speaker']} nói (0,4–9,2 giây):** \"{c['vo']}\"\n")
        m.append(f"```\n{p}\n```\n")
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(m) + "\n")
    print("ok ->", out)


if __name__ == "__main__":
    main(sys.argv[1])
