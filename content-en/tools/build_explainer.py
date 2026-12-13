"""Tiny Engineer builder: check an episode and write its sheet, Muse prompts (with the character sheet) and post.

Usage: python3 content-en/tools/build_explainer.py content-en/tiny-engineer/<ep>/ep.py   (must print "bad 0")

Format (series standard, see content-en/tiny-engineer/README.md):
- 9:16, 5-6 clips x 10 s. In every clip THE TINY ENGINEER HIMSELF talks to the camera: Muse voices him and
  lip-syncs, one line of 10-19 words between 0.4 s and 9.2 s, fixed squeaky voice block.
- Every line carries one real fact AND one gag (the engineer is cheeky, dramatic, self-pitying).
- Clip 1 starts with "POV:" and states the surprising fact in its first sentence.
- Every sentence <= 12 words (fast captions). Grade A/B/C per clip; a grade-C line may not contain a number
  (jokes only on true numbers). The last clip ends on his face.
- finish_explainer.py joins the clips, highlights the spoken word in yellow and adds punch-in cuts.
"""
import importlib.util
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402
import camera  # noqa: E402

CLIP = 10
SPEAK_FROM, SPEAK_TO = 0.4, 9.2
WORDS_MIN, WORDS_MAX = 10, 19
SENT_MAX = 12
CLIPS = (5, 6)

LOOK = ("THE TINY ENGINEER (match the attached reference sheet exactly): a tiny boy-like engineer, round face with "
        "rosy cheeks and small round ears, big brown eyes behind huge round metal-rimmed goggles with blue lenses "
        "and a dark leather strap, messy spiky black hair; a bright yellow hooded raincoat with buttons, a red "
        "knitted scarf, green rubber boots; a boxy dark-blue mechanical backpack with round pressure gauges, "
        "silver pipes and valves and two thin antennas with small orange propeller tips; often holds a grey "
        "remote control with colourful buttons. Same face, outfit and colours in every clip. He is about the size "
        "of a thumb: every machine part around him is gigantic.")
VOICE = ("Voice: Tiny Engineer = a high, squeaky, fast-talking boyish cartoon voice around age 10, General American "
         "accent, dead serious like a worker filing an urgent report, big dramatic emphasis on the punchline, "
         "identical voice in every clip.")
STYLE = ("Hand-drawn storybook illustration in gouache and colored pencil with ink lines: visible dry-brush "
         "texture and fine pencil hatching on clean off-white paper, irregular hand-painted edges. Bold but "
         "controlled palette: the engineer's yellow raincoat, red scarf, green boots and blue backpack are the most "
         "saturated colors in frame; the machine interior uses muted steel greys, cool blues and warm light. Simple "
         "flat shading, soft contact shadows, readable silhouettes, asymmetric composition with clear space around "
         "the engineer. The machine interior is drawn in the same style, huge, detailed and believable, lit from "
         "inside the machine. Expressive cartoon acting. No yellowed filter, no grey haze, no anime face, no chibi, "
         "no glossy vector, no plastic 3D, no photorealism.")
REF_RULE = ("Reference image: attach tiny-engineer-ref.png. Copy the character design from it exactly (face, "
            "goggles, yellow raincoat, red scarf, green boots, blue backpack). Ignore the sheet's white background, "
            "its title and its text labels.")
HARD = ("HARD RULES:\n"
        "- Exactly ONE Tiny Engineer, always tiny next to giant machine parts; he is the only one who speaks.\n"
        "- The camera stays INSIDE the machine the whole time.\n"
        "- No readable text, letters, numbers, logos or brand names anywhere; labels and screens are blank or "
        "abstract.\n"
        "- No other people, no real faces, no injury; scary moments stay cartoon-funny.\n"
        "- No music, no background singing; machine sounds only, quiet under his voice.\n"
        "- No face drift: the same face, goggles and costume colours as the reference in every frame; the "
        "raincoat stays yellow, the scarf red, the boots green, the backpack blue.")


def load(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP


def sentences(text):
    return [s for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s]


NUM = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion)\b", re.I)


def check(ep):
    bad = []
    clips = ep["clips"]
    if not CLIPS[0] <= len(clips) <= CLIPS[1]:
        bad.append(f"{len(clips)} clips (want {CLIPS[0]}-{CLIPS[1]})")
    for i, c in enumerate(clips, 1):
        n = build.words(c["vo"])
        if not WORDS_MIN <= n <= WORDS_MAX:
            bad.append(f"clip {i}: {n} words (want {WORDS_MIN}-{WORDS_MAX})")
        for s in sentences(c["vo"]):
            if build.words(s) > SENT_MAX:
                bad.append(f"clip {i}: sentence over {SENT_MAX} words: {s}")
        if c.get("grade") not in ("A", "B", "C"):
            bad.append(f"clip {i}: grade must be A/B/C")
        if c.get("grade") == "C" and NUM.search(c["vo"]):
            bad.append(f"clip {i}: grade-C line with a number (jokes only on true numbers)")
        if not c.get("gag"):
            bad.append(f"clip {i}: no gag noted (every line needs one)")
    if not clips[0]["vo"].startswith("POV:"):
        bad.append("clip 1 must start with 'POV:'")
    if "face" not in clips[-1]["action"].lower():
        bad.append("last clip must end on the engineer's face")
    post = ep["post"]
    if post.count("#") > 1:
        bad.append("post: at most 1 hashtag (X no longer boosts them)")
    if "AI-generated" not in post:
        bad.append("post: missing 'AI-generated' label")
    if "?" not in post:
        bad.append("post: needs a question for replies")
    return bad


def timeline(c):
    """Timed beats: each sentence gets a slice of the speech window by word count."""
    sents = sentences(c["vo"])
    total = sum(build.words(x) for x in sents)
    t, rows = SPEAK_FROM, [f"TIMELINE: 0-{SPEAK_FROM}s: already in action, mouth closed."]
    for x in sents:
        end = t + (SPEAK_TO - SPEAK_FROM) * build.words(x) / total
        rows.append(f"{t:.1f}-{end:.1f}s: says \"{x}\"")
        t = end
    rows.append(f"{SPEAK_TO}-{CLIP}s: holds the last expression, mouth closed.")
    return " ".join(rows)


def prompt(ep, c):
    speech = ("SPOKEN LANGUAGE: ENGLISH ONLY, clear natural pronunciation, never gibberish or invented words. "
              f"From {SPEAK_FROM}s to {SPEAK_TO}s ONLY THE TINY ENGINEER speaks, once, fast, straight to the "
              f"camera, exactly these English words and nothing else: \"{c['vo']}\" {VOICE} His lips match the "
              "words; before and after the line his mouth is closed.")
    return "\n".join([
        HARD,
        speech,
        timeline(c),
        f"SETTING: inside {ep['object_en']}.",
        f"ACTION (one continuous 10-second take): {c['action']}",
        f"CAMERA: {c['camera']} {camera.rules(c['camera'])}".strip(),
        f"CHARACTER: {LOOK}",
        f"STYLE: {STYLE} {build.ASPECT['9:16']}.",
        REF_RULE,
    ])


def main(path):
    ep = load(path)
    build.CAP_LINE = 26
    bad = check(ep)
    print(f"bad {len(bad)}  ({sum(build.words(c['vo']) for c in ep['clips'])} words, "
          f"{len(ep['clips']) * CLIP} s)")
    for b in bad:
        print("  -", b)
    if bad:
        sys.exit(1)
    out = os.path.dirname(os.path.abspath(path))
    slug = ep["slug"]
    prompts = [prompt(ep, c) for c in ep["clips"]]
    rows = [f"| {(k - 1) * CLIP}–{k * CLIP}s | {c['vo']} | {c['gag']} | {c['visual_vi']} | {c.get('tag') or '—'} | "
            f"{c['grade']} |" for k, c in enumerate(ep["clips"], 1)]
    md = [f"# {ep['title_vi']}", "",
          "![Nhân vật: đính kèm ảnh này vào mọi clip Muse](../tiny-engineer-ref.png){width=100%}", "",
          "**Muse không đọc được ảnh nằm trong file chữ.** Ở mỗi clip: tải ảnh `tiny-engineer-ref.png` lên ô "
          "ảnh tham chiếu của Muse, rồi dán prompt. Gói `" + slug + "-muse.zip` có sẵn ảnh và prompt tách riêng. "
          "Kỹ sư tự nói trong mọi clip: Muse tạo giọng và khớp môi theo khối giọng cố định.", "",
          f"**Hook:** {ep['clips'][0]['vo']}", "",
          "## Bảng clip", "",
          "| Thời gian | Kỹ sư nói | Miếng hài | Hình | Chữ to | Hạng |", "|---|---|---|---|---|---|", *rows,
          "", "## Nguồn", "", *[f"- {s}" for s in ep["sources"]], "",
          "## Bài đăng X", "", "```", ep["post"], "```", "",
          "## Prompt clip Muse (đính kèm tiny-engineer-ref.png)", ""]
    for k, p in enumerate(prompts, 1):
        md += [f"### Clip {k}", "", "```", p, "```", ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write(
        "\n\n".join(f"===== CLIP {k} ({slug}-{k}.mp4) =====\n{p}" for k, p in enumerate(prompts, 1)) + "\n")
    open(os.path.join(out, f"{slug}-lines.txt"), "w").write(
        "\n".join(f"{k}. {c['vo']}" for k, c in enumerate(ep["clips"], 1)) + "\n")
    open(os.path.join(out, f"{slug}-post.txt"), "w").write(ep["post"] + "\n")
    for old in (f"{slug}-narration.txt",):
        if os.path.exists(os.path.join(out, old)):
            os.remove(os.path.join(out, old))
    ref = os.path.join(os.path.dirname(out), "tiny-engineer-ref.png")
    with zipfile.ZipFile(os.path.join(out, f"{slug}-muse.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ref, "tiny-engineer-ref.png")
        z.writestr("HUONG-DAN.txt", "Moi clip: tai anh tiny-engineer-ref.png len o anh tham chieu cua Muse, "
                   "dan noi dung clip-N.txt vao o prompt, dat ten file video " + slug + "-N.mp4.\n"
                   "Ky su tu noi trong moi clip: Muse tao giong va khop moi.\n")
        for k, p in enumerate(prompts, 1):
            z.writestr(f"clip-{k}.txt", p + "\n")
    print(f"ok -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
