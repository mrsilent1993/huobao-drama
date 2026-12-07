"""Build one English POV episode: script sheet (.md), Muse prompts (.txt), burned-in captions (.srt), X post (.txt).

Usage:  python3 content-en/tools/build.py content-en/ep01-great-pyramid/ep.py
The episode file defines EP = {...} (see ep01 for the shape). The build stops with errors if the standard is broken.
"""
import importlib.util
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from camera import GRADE, rules  # noqa: E402

CLIP_SEC = 10
WORDS_MIN, WORDS_MAX = 16, 22          # per 10 s clip; measured narrator TTS runs ~2.1 words/s, numbers slower
WPS_MAX = 2.4                          # words per second (written check; voice.py checks real audio)
CAP_LINE = 42                          # caption chars per line: 42 for 16:9, 32 for 9:16 (set per episode)
CAP_LINES = 2                          # lines per caption card
SAFETY = ("No blood, no injury, no death, no corpses, no whipping or violence; no children's faces; no flags or "
          "banners, no readable writing or letters anywhere; no modern objects; realistic, cinematic.")
ASPECT = {"16:9": "horizontal 16:9 widescreen frame, compose for the full width",
          "9:16": "vertical 9:16 frame, compose for the phone screen"}


def words(s):
    return len(re.findall(r"[A-Za-z0-9,'’.-]+", s.replace("—", " ")))


def _wrap(text):
    """One line if it fits; else the most even two-line split; else greedy lines."""
    if len(text) <= CAP_LINE:
        return [text]
    ws = text.split()
    best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if len(a) <= CAP_LINE and len(b) <= CAP_LINE and (best is None or max(len(a), len(b)) < max(map(len, best))):
            best = (a, b)
    if best:
        return list(best)
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + (1 if cur else 0) <= CAP_LINE:
            cur = f"{cur} {w}".strip()
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


def captions(text):
    """Caption cards of <= CAP_LINES lines of <= CAP_LINE chars, breaking at sentence ends first, then at
    commas/colons, so no card starts mid-phrase or holds an orphan word."""
    cards = []
    for sent in re.split(r"(?<=[.!?\"])\s+", text.strip()):
        if len(_wrap(sent)) <= CAP_LINES:
            cards.append("\n".join(_wrap(sent)))
            continue
        cards += _balanced(sent.split())
    return cards


def _balanced(ws):
    """Split a long sentence into the fewest cards of near-equal length; prefer breaks after , : ; when they fit."""
    for k in range(2, len(ws) + 1):
        total = sum(len(w) + 1 for w in ws)
        cuts, acc, target = [], 0, total / k
        for i, w in enumerate(ws[:-1]):
            acc += len(w) + 1
            if acc >= target * (len(cuts) + 1) and len(cuts) < k - 1:
                j = i + 1
                for d in (0, -1, 1, -2, 2):      # nudge to punctuation
                    if 0 < j + d < len(ws) and ws[j + d - 1][-1] in ",:;":
                        j += d
                        break
                cuts.append(j)
        bounds = [0] + sorted(set(cuts)) + [len(ws)]
        parts = [" ".join(ws[a:b]) for a, b in zip(bounds, bounds[1:]) if b > a]
        if all(len(_wrap(p)) <= CAP_LINES for p in parts):
            return ["\n".join(_wrap(p)) for p in parts]
    return ["\n".join(_wrap(" ".join(ws)))]


def ts(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def check(ep):
    bad = []
    for i, c in enumerate(ep["clips"], 1):
        n = words(c["vo"])
        if not WORDS_MIN <= n <= WORDS_MAX:
            bad.append(f"clip {i}: {n} words (want {WORDS_MIN}-{WORDS_MAX})")
        if n / (CLIP_SEC - 0.6) > WPS_MAX:
            bad.append(f"clip {i}: too fast")
        if c["grade"] not in ("A", "B", "C"):
            bad.append(f"clip {i}: grade must be A/B/C")
        for card in captions(c["vo"]):
            if any(len(l) > CAP_LINE for l in card.split("\n")):
                bad.append(f"clip {i}: caption line too long: {card!r}")
        if c["scene"] not in ep["scenes"]:
            bad.append(f"clip {i}: unknown scene {c['scene']}")
    return bad


def build(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ep = mod.EP
    global CAP_LINE
    aspect = ep.get("aspect", "16:9")
    CAP_LINE = 42 if aspect == "16:9" else 32
    bad = check(ep)
    print(f"bad {len(bad)}")
    for b in bad:
        print("  -", b)
    if bad:
        sys.exit(1)

    out = os.path.dirname(os.path.abspath(path))
    slug, clips = ep["slug"], ep["clips"]
    style = " ".join([ep["style"], GRADE[ep.get("grade", "natural")], SAFETY, ASPECT[aspect] + "."])

    # prompts
    p = [f"# {ep['title_en']} — Muse prompts\n"]
    p.append("## Start frames (make once per scene)\n")
    for k, s in ep["scenes"].items():
        used = [str(i) for i, c in enumerate(clips, 1) if c["scene"] == k]
        p.append(f"### Scene {k} (clips {', '.join(used)}) -> {slug}-scene-{k}.png\n{s} {style}\n")
    p.append("## Clips (10 s each, start from the scene frame)\n")
    clip_prompts = []
    for i, c in enumerate(clips, 1):
        cam = rules(c["camera"], night=c.get("night", False), far_crowd=c.get("far_crowd", False))
        txt = f"{c['action']} Camera: {c['camera']} {cam} {style} No dialogue, no lip movement, ambient sound only."
        clip_prompts.append(txt)
        p.append(f"### Clip {i} -> {slug}-{i}.mp4 (scene {c['scene']})\n{txt}\n")
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write("\n".join(p))

    # srt: title card 0-2 s on clip 1, narration spread across each clip from 0.3 s to 9.7 s
    srt, n = [], 1
    for i, c in enumerate(clips):
        cards = captions(c["vo"])
        t0, span = i * CLIP_SEC + 0.3, CLIP_SEC - 0.6
        total = sum(words(x) for x in cards)
        for card in cards:
            d = span * words(card) / total
            srt.append(f"{n}\n{ts(t0)} --> {ts(t0 + d)}\n{card}\n")
            n, t0 = n + 1, t0 + d
    open(os.path.join(out, f"{slug}.srt"), "w").write("\n".join(srt))

    # post
    open(os.path.join(out, f"{slug}-post.txt"), "w").write(ep["post"].strip() + "\n")

    # sheet (Vietnamese notes for anh, English lines as spoken)
    m = [f"# Tập {ep['no']}: {ep['title_vi']}\n",
         f"**Tên tiếng Anh:** {ep['title_en']} · **{len(clips)} clip, {len(clips) * CLIP_SEC} giây** · 9:16 · "
         f"giọng đọc AI tiếng Anh, ngôi thứ hai (\"you\"), không hội thoại\n",
         f"**Chữ mở đầu (0–2 giây):** {ep['hook']}  \n**Chữ cuối:** {ep['end_card']}\n",
         f"**Files:** `{slug}-1..{len(clips)}.mp4` · `{slug}-prompts.txt` · `{slug}.srt` · `{slug}-post.txt`\n",
         "## Kịch bản\n",
         "| # | Lời đọc | Số từ | Hình | Máy (kỹ thuật Melies) | Sử liệu |", "|---|---|---|---|---|---|"]
    for i, c in enumerate(clips, 1):
        m.append(f"| {i} | {c['vo']} | {words(c['vo'])} | {c['scene']} · {c['shot_vi']} | {c['camera_vi']} | "
                 f"{c['grade']} |")
    m.append("\n## Nguồn và độ chắc\n")
    m += [f"- {s}" for s in ep["sources"]]
    m.append("\n## Lỗi lệch thời cần soi khi duyệt clip\n")
    m += [f"- {s}" for s in ep["anachronisms"]]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(m) + "\n")
    print("ok ->", out)


if __name__ == "__main__":
    build(sys.argv[1])
