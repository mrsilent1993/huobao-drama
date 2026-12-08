"""Tiny Engineer explainer builder: check an episode and write its sheet, Muse prompts, narration and post.

Usage: python3 content-en/tools/build_explainer.py content-en/tiny-engineer/<ep>/ep.py   (must print "bad 0")

Format (series standard, see content-en/tiny-engineer/README.md):
- 9:16, 40-50 s, one fast voice-over (190 words/min), 130-155 words, every sentence <= 12 words.
- Hook = first beat, starts with "POV:", <= 12 words (about 3-4 s).
- Muse makes SILENT 10 s clips (no lip-sync); each clip covers 2-4 beats; finish_explainer.py adds the
  narration, word-by-word captions and punch-in cuts.
- Every beat has a source grade A/B/C. A grade-C beat (joke) may not contain a number: jokes only on true numbers.
"""
import importlib.util
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402
import camera  # noqa: E402

WPM = 190
WORDS = (130, 155)
SENT_MAX = 12
SECONDS = (40, 50)
CLIP = 10

LOOK = ("THE TINY ENGINEER (match the attached reference sheet exactly): a tiny boy-like engineer, round face with "
        "rosy cheeks and small round ears, big brown eyes behind huge round metal-rimmed goggles with blue lenses "
        "and a dark leather strap, messy spiky black hair; a bright yellow hooded raincoat with buttons, a red "
        "knitted scarf, green rubber boots; a boxy dark-blue mechanical backpack with round pressure gauges, "
        "silver pipes and valves and two thin antennas with small orange propeller tips; often holds a grey "
        "remote control with colourful buttons. Same face, outfit and colours in every clip. He is about the size "
        "of a thumb: every machine part around him is gigantic.")
STYLE = ("Hand-drawn colored-pencil and ink storybook illustration style, soft paper texture, warm hand-drawn "
         "lines, gently animated; the machine interior drawn in the same style, huge, detailed and believable, "
         "lit from inside the machine.")
REF_RULE = ("Reference image: attach tiny-engineer-ref.png. Copy the character design from it exactly (face, "
            "goggles, yellow raincoat, red scarf, green boots, blue backpack). Ignore the sheet's white background, "
            "its title and its text labels.")
HARD = ("HARD RULES:\n"
        "- SILENT CLIP: nobody speaks, sings or lip-syncs; the Tiny Engineer's mouth only reacts (closed, a gasp, "
        "a smile). The voice-over is added later. Machine sounds only.\n"
        "- Exactly ONE Tiny Engineer, always tiny next to giant machine parts.\n"
        "- The camera stays INSIDE the machine the whole time.\n"
        "- No readable text, letters, numbers, logos or brand names anywhere; labels and screens are blank or "
        "abstract.\n"
        "- No other people, no real faces, no injury; scary moments stay cartoon-funny.")


def load(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP


def sentences(text):
    return [s for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s]


def beats(ep):
    return [b for c in ep["clips"] for b in c["beats"]]


def narration(ep):
    return " ".join(b["vo"] for b in beats(ep))


def check(ep):
    bad = []
    bs = beats(ep)
    total = build.words(narration(ep))
    for i, b in enumerate(bs, 1):
        for s in sentences(b["vo"]):
            n = build.words(s)
            if n > SENT_MAX:
                bad.append(f"beat {i}: sentence of {n} words (max {SENT_MAX}): {s}")
        if b.get("grade") not in ("A", "B", "C"):
            bad.append(f"beat {i}: grade must be A/B/C")
        if b.get("grade") == "C" and re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|"
                                                r"hundred|thousand|million|billion)\b", b["vo"], re.I):
            bad.append(f"beat {i}: grade-C joke with a number (jokes only on true numbers)")
    if not WORDS[0] <= total <= WORDS[1]:
        bad.append(f"{total} words (want {WORDS[0]}-{WORDS[1]})")
    hook = bs[0]["vo"]
    if not hook.startswith("POV:") or build.words(hook) > 12:
        bad.append("beat 1 must start with 'POV:' and be <= 12 words")
    secs = total / WPM * 60
    if not SECONDS[0] <= secs <= SECONDS[1]:
        bad.append(f"{secs:.0f} s at {WPM} wpm (want {SECONDS[0]}-{SECONDS[1]})")
    if len(ep["clips"]) * CLIP < secs + 1.5:
        bad.append(f"{len(ep['clips'])} clips x {CLIP} s is shorter than {secs:.0f} s of narration")
    for k, c in enumerate(ep["clips"], 1):
        if not 2 <= len(c["beats"]) <= 4:
            bad.append(f"clip {k}: {len(c['beats'])} beats (want 2-4)")
    if "face" not in ep["clips"][-1]["action"].lower():
        bad.append("last clip must end on the engineer's face")
    return bad, total, secs


def prompt(ep, c):
    beats_txt = " ".join(f"({j}) {b['visual']}" for j, b in enumerate(c["beats"], 1))
    rules = camera.rules(c["camera"])
    return "\n".join([
        HARD,
        f"SETTING: inside {ep['object_en']}.",
        f"ACTION (one continuous 10-second take, these moments in order): {beats_txt} {c['action']}",
        f"CAMERA: {c['camera']} {rules}".strip(),
        f"CHARACTER: {LOOK}",
        f"STYLE: {STYLE} {build.ASPECT['9:16']}.",
        REF_RULE,
    ])


def main(path):
    ep = load(path)
    build.CAP_LINE = 32
    bad, total, secs = check(ep)
    print(f"bad {len(bad)}  ({total} words, ~{secs:.0f} s)")
    for b in bad:
        print("  -", b)
    if bad:
        sys.exit(1)
    out = os.path.dirname(os.path.abspath(path))
    slug = ep["slug"]
    t = 0.0
    rows = []
    for k, c in enumerate(ep["clips"], 1):
        for b in c["beats"]:
            d = build.words(b["vo"]) / WPM * 60
            rows.append(f"| {t:.0f}–{t + d:.0f}s | {k} | {b['vo']} | {b['visual_vi']} | {b.get('tag') or '—'} | "
                        f"{b['grade']} |")
            t += d
    prompts = [prompt(ep, c) for c in ep["clips"]]
    ref = os.path.join(os.path.dirname(out), "tiny-engineer-ref.png")
    md = [f"# {ep['title_vi']}", "",
          "![Nhân vật: đính kèm ảnh này vào mọi clip Muse](../tiny-engineer-ref.png){width=100%}", "",
          "**Muse không đọc được ảnh nằm trong file chữ.** Ở mỗi clip: tải ảnh `tiny-engineer-ref.png` lên ô "
          "ảnh tham chiếu (reference / image) của Muse, rồi dán prompt. Gói `" + slug + "-muse.zip` có sẵn ảnh "
          "và 5 prompt tách riêng.", "",
          f"**Hook:** {ep['clips'][0]['beats'][0]['vo']}  ",
          f"**Độ dài:** {total} từ, khoảng {secs:.0f} giây ở {WPM} từ/phút; {len(ep['clips'])} clip Muse câm × 10 giây.",
          "", "## Bảng nhịp", "",
          "| Thời gian | Clip | Lời đọc | Hình | Chữ to | Hạng |", "|---|---|---|---|---|---|", *rows,
          "", "## Toàn văn lời đọc", "", narration(ep), "",
          "## Nguồn", "", *[f"- {s}" for s in ep["sources"]], "",
          "## Bài đăng X", "", "```", ep["post"], "```", "",
          "## Prompt clip Muse (đính kèm tiny-engineer-ref.png)", ""]
    for k, p in enumerate(prompts, 1):
        md += [f"### Clip {k}", "", "```", p, "```", ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write(
        "\n\n".join(f"===== CLIP {k} ({slug}-{k}.mp4) =====\n{p}" for k, p in enumerate(prompts, 1)) + "\n")
    open(os.path.join(out, f"{slug}-narration.txt"), "w").write(narration(ep) + "\n")
    open(os.path.join(out, f"{slug}-post.txt"), "w").write(ep["post"] + "\n")
    # Muse pack: the reference image next to one prompt file per clip, so each upload is image + text
    with zipfile.ZipFile(os.path.join(out, f"{slug}-muse.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ref, "tiny-engineer-ref.png")
        z.writestr("HUONG-DAN.txt", "Moi clip: tai anh tiny-engineer-ref.png len o anh tham chieu cua Muse, "
                   "dan noi dung clip-N.txt vao o prompt, dat ten file video " + slug + "-N.mp4.\n")
        for k, p in enumerate(prompts, 1):
            z.writestr(f"clip-{k}.txt", p + "\n")
    print(f"ok -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
