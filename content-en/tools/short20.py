"""20-second POV shorts: one 20 s clip (or, as a backup, two 10 s clips chained by the last frame), text added in post.

Usage:
  python3 content-en/tools/short20.py build    content-en/shorts/<slug>/short.py   -> sheet .md + prompts .txt
  python3 content-en/tools/short20.py lastframe content-en/shorts/<slug>/clips/<slug>-1.mp4
        -> <slug>-1-last.png: upload it as the START FRAME (image-to-video) of clip 2
  python3 content-en/tools/short20.py finish   content-en/shorts/<slug>/short.py
        -> joins clips/<slug>-1.mp4 + -2.mp4, burns the hook (0-2.6 s), the end text (last 3.5 s)
           and a small permanent "AI-generated" label; keeps the clips' own sound. Writes <slug>-final.mp4.

Text is never written by the video model: every prompt forbids on-screen text; captions come from here.
"""
import importlib.util
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import animatic  # noqa: E402  (ass_time, esc)
import finish  # noqa: E402  (duration, has_audio)

W, H, FPS = 1080, 1920, 30
HARD = ("HARD RULES: no on-screen text, letters, numbers, subtitles, logos or watermarks anywhere; no modern objects; "
        "no blood or injury; distant people are small and simple with no visible faces.")
POV_HANDS = "First-person view: exactly two hands with five fingers each, no extra arms or legs."
# Voice formula: ~80% English inner voice of the POV soldier, ~20% one Latin command shouted off-screen.
VOICE_EN = ("voice-over, the POV soldier's own inner voice, never seen speaking: a deep, low, calm young male voice, "
            "quiet and tired, ENGLISH ONLY with a neutral American-English accent, short pauses between sentences")
VOICE_LA = ("a centurion shouting off-screen, far away, rough loud male voice, Latin pronounced classically "
            "(c always hard like k, v like w), only the exact Latin word(s) given, nothing else")
LANG_LOCK = ("SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation; the only exception is the single short "
             "Latin command written below. NEVER Vietnamese, never any other language, never gibberish or invented words.")
VOICE_RULES = ("AUDIO RULES: keep the natural sound of the scene under the voice; no music swelling over the voice; "
               "nobody on screen moves their lips; no narrator explaining history; nothing spoken is written on screen.")
EN_MAX_WORDS, LA_MAX_WORDS, WPS = 8, 3, 2.6  # words per second for a slow deep voice
STYLES = """Style: Sub,Inter,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,4,1,2,80,80,760,1
Style: Hook,Inter Display,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,6,2,8,70,70,300,1
Style: End,Inter Display,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,6,2,2,70,70,420,1
Style: Label,Inter,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,9,40,40,40,1"""


def load(path):
    spec = importlib.util.spec_from_file_location("short", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SHORT


def prompt(s, k):
    c = s["clips"][k]
    head = s["head"] if k == 0 else s["head"] + " Continue seamlessly from the attached start frame."
    lines = [f"Vertical 9:16 video, 10 seconds, {head}", ""]
    lines += [f"{t}: {d}" for t, d in c["beats"]]
    lines += ["", f"Camera: {c['camera']}", f"Style: {s['style']}", HARD]
    if s.get("pov"):
        lines.append(POV_HANDS)
    said = [ln for ln in s.get("lines", []) if ln["clip"] == k + 1]
    if said:
        lines += ["", LANG_LOCK, "AUDIO (spoken lines, sound only):"]
        for ln in said:
            a, b = ln["t"]
            who = VOICE_EN if ln["lang"] == "en" else VOICE_LA
            lines.append(f'- {a}-{b}s, {who}: "{ln["text"]}"')
        lines.append(VOICE_RULES)
    if k == 1:
        lines.append("START FRAME: use the last frame of clip 1 as the first frame (image-to-video).")
    return "\n".join(lines)


def shift(t, off):
    a, b = t.rstrip("s").split("-")
    f = lambda x: f"{float(x) + off:g}"
    return f"{f(a)}-{f(b)}s"


def prompt_single(s):
    """One 20-second prompt for models that make 20 s clips: clip 2's beats shifted by +10 s."""
    c1, c2 = s["clips"]
    if s.get("continuous"):
        structure = ("Structure: ONE continuous shot for the full 20 seconds, no cuts, no fades, no dissolves; "
                     "where a beat says time-lapse, time speeds up or slows down inside the same unbroken shot.")
    else:
        structure = ("Structure: shot 1 from 0 to 10s, shot 2 from 10 to 20s; same soldier, same place, same look and "
                     "light logic; one clean hard cut at 10s only, no other cuts, no fades.")
    lines = [f"Vertical 9:16 video, 20 seconds, {s['head']}", structure, ""]
    lines += [f"{shift(t, 0)}: {d}" for t, d in c1["beats"]]
    lines += [f"{shift(t, 10)}: {d}" for t, d in c2["beats"]]
    lines += ["", f"Camera 0-10s: {c1['camera']}", f"Camera 10-20s: {c2['camera']}", f"Style: {s['style']}", HARD]
    if s.get("pov"):
        lines.append(POV_HANDS)
    if s.get("lines"):
        lines += ["", LANG_LOCK, f"VOICE A, the same voice for the whole video: {VOICE_EN}.",
                  f"VOICE B: {VOICE_LA}.", "AUDIO (spoken lines, sound only):"]
        for ln in s["lines"]:
            a, b = ln["t"]
            off = 10 * (ln["clip"] - 1)
            who = "VOICE A" if ln["lang"] == "en" else "VOICE B (Latin)"
            lines.append(f'- {a + off:g}-{b + off:g}s, {who}: "{ln["text"]}"')
        lines.append(VOICE_RULES)
    lines.append("The video ends exactly at 20 seconds on the final wide shot, stable and clean.")
    return "\n".join(lines)


BANNED = ("text", "letters", "writing", "inscription", "blood", "corpse", "dead ", "flag", "child")


def check(s):
    """Return a list of problems; build prints `bad N` and must print `bad 0`."""
    bad = []
    if len(s.get("clips", [])) != 2:
        bad.append("need exactly 2 clips")
    for k, c in enumerate(s.get("clips", []), 1):
        end = max(int(t.split("-")[1].rstrip("s")) for t, _ in c["beats"])
        if end != 10:
            bad.append(f"clip {k}: beats end at {end}s, want 10s")
        body = " ".join(d for _, d in c["beats"]).lower()
        for w in BANNED:
            if w in body:
                bad.append(f"clip {k}: banned word in beats: {w.strip()!r}")
    hook_words = len(s["hook"].replace("\\N", " ").split())
    if hook_words > 8:
        bad.append(f"hook: {hook_words} words, max 8 (claim, odd number or a why-question)")
    first = s["post"].split("\n")[0]
    if first.lower().startswith(("day ", "pov")):
        bad.append("post: first line is a diary/POV opener; lead with the surprising claim")
    for key, limit in (("hook", 30), ("end_text", 30)):
        for line in s[key].split("\\N"):
            if len(line) > limit:
                bad.append(f"{key}: line over {limit} chars: {line!r}")
    ls = s.get("lines", [])
    en = [x for x in ls if x["lang"] == "en"]
    la = [x for x in ls if x["lang"] == "la"]
    if not 2 <= len(en) <= 4:
        bad.append(f"voice: {len(en)} English lines, want 2-4")
    if len(la) != 1:
        bad.append(f"voice: {len(la)} Latin commands, want exactly 1 (the 20%)")
    for x in ls:
        n = len(x["text"].split())
        a, b = x["t"]
        if x["lang"] == "en" and n > EN_MAX_WORDS:
            bad.append(f"voice: English line over {EN_MAX_WORDS} words: {x['text']!r}")
        if x["lang"] == "la":
            if n > LA_MAX_WORDS:
                bad.append(f"voice: Latin over {LA_MAX_WORDS} words: {x['text']!r}")
            if not x.get("sub", "").startswith("["):
                bad.append(f"voice: Latin needs a [bracketed] English subtitle: {x['text']!r}")
        if not 0 <= a < b <= 10:
            bad.append(f"voice: time {a}-{b} outside the 10 s clip: {x['text']!r}")
        elif b - a < n / WPS:
            bad.append(f"voice: {x['text']!r} needs {n / WPS:.1f}s, has {b - a:.1f}s")
    for k in (1, 2):
        ts = sorted(x["t"] for x in ls if x["clip"] == k)
        for (a1, b1), (a2, b2) in zip(ts, ts[1:]):
            if a2 < b1:
                bad.append(f"voice: clip {k} lines overlap at {a2}s")
    if "AI-generated" not in s["post"]:
        bad.append("post: missing AI-generated label")
    if s["post"].count("#") > 1:
        bad.append("post: more than 1 hashtag (2026 X: hashtags give no reach, 0 is best)")
    if not s["post"].rstrip().split("\n\n")[-2].rstrip().endswith("?"):
        bad.append("post: the line before the label must be a question (reply bait)")
    if len(s["post"]) > 280:
        bad.append(f"post: {len(s['post'])} chars > 280")
    for x in s["sources"]:
        if not x.startswith(("**A**", "**B**", "**C**")):
            bad.append(f"source not graded A/B/C: {x[:40]!r}")
    return bad


def build(path):
    s = load(path)
    bad = check(s)
    print(f"bad {len(bad)}")
    for b in bad:
        print("  -", b)
    out = os.path.dirname(os.path.abspath(path))
    slug = s["slug"]
    ps = [prompt(s, k) for k in range(2)]
    one = prompt_single(s)
    md = [f"# {s['title_vi']}", "",
          f"**Chữ mở (0–2,6 giây, hậu kỳ chèn):** {s['hook']}  ",
          f"**Chữ kết (3,5 giây cuối):** {s['end_text']}  ",
          "**Nhãn:** \"AI-generated\" nhỏ ở góc suốt video (hậu kỳ chèn).", "",
          "## Lời (80% tiếng Anh giọng lính trầm, 20% khẩu lệnh Latin)", "",
          "| Clip | Giây | Ai nói | Lời | Phụ đề |", "|---|---|---|---|---|",
          *[f"| {x['clip']} | {x['t'][0]}–{x['t'][1]} | {'Lính (giọng trong đầu)' if x['lang'] == 'en' else 'Centurion hô xa (Latin)'}"
            f" | {x['text']} | {x.get('sub', x['text'])} |" for x in s.get("lines", [])], "",
          f"## Prompt 20 giây (một clip liền, file Muse: `clips/{slug}.mp4`)", "", "```", one, "```", "",
          "## Dự phòng: 2 clip × 10 giây (khi Muse chỉ làm được 10 giây)", "",
          "### Clip 1 (0–10 giây)", "", "```", ps[0], "```", "",
          "### Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu", "",
          f"Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/{slug}/clips/{slug}-1.mp4` "
          "để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).", "",
          "```", ps[1], "```", "",
          "## Bài đăng X", "", "```", s["post"], "```", "",
          "## Nguồn", "", *[f"- {x}" for x in s["sources"]], ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))
    open(os.path.join(out, f"{slug}-prompt-20s.txt"), "w").write(f"===== ONE 20-SECOND CLIP ({slug}.mp4) =====\n{one}\n")
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write(
        f"===== BACKUP CLIP 1 ({slug}-1.mp4) =====\n{ps[0]}\n\n===== BACKUP CLIP 2 ({slug}-2.mp4) =====\n{ps[1]}\n")
    import zipfile
    txts = [os.path.join(out, f"{slug}-prompt-20s.txt"), os.path.join(out, f"{slug}-prompts.txt")]
    if any(ord(ch) > 0x2FF for t in txts for ch in open(t).read()):
        print("  - WARNING: non-English characters in the Muse prompts")
    with zipfile.ZipFile(os.path.join(out, f"{slug}-muse.zip"), "w") as z:
        for t in txts:
            z.write(t, os.path.basename(t))
    print(f"ok -> {out}")


def lastframe(clip):
    png = os.path.splitext(clip)[0] + "-last.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.2", "-i", clip, "-update", "1", "-q:v", "1",
                    png], check=True)
    print(f"ok -> {png}")


def finish_short(path):
    s = load(path)
    root = os.path.dirname(os.path.abspath(path))
    slug = s["slug"]
    single = os.path.join(root, "clips", f"{slug}.mp4")
    files = [single] if os.path.exists(single) else [os.path.join(root, "clips", f"{slug}-{k}.mp4") for k in (1, 2)]
    for f in files:
        if not os.path.exists(f):
            sys.exit(f"missing {single} (one 20 s clip) or {f}")
    total = sum(finish.duration(f) for f in files)
    ass = os.path.join(root, f"{slug}-final.ass")
    off = [0.0, 10.0] if len(files) == 1 else [0.0, finish.duration(files[0])]
    ev = [("Sub", off[x["clip"] - 1] + x["t"][0], off[x["clip"] - 1] + x["t"][1], x.get("sub", x["text"]))
          for x in s.get("lines", [])]
    ev += [("Hook", 0.0, 2.6, s["hook"]), ("End", total - 3.5, total, s["end_text"]),
          ("Label", 0.0, total, "AI-generated")]
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n"
                 "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
                 "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
                 "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + STYLES +
                 "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for st, a, b, t in ev:
            fade = "{\\fad(300,300)}" if st != "Label" else ""
            fh.write(f"Dialogue: 0,{animatic.ass_time(a)},{animatic.ass_time(b)},{st},,0,0,0,,{fade}"
                     f"{animatic.esc(t)}\n")
    inputs, parts = [], []
    for i, f in enumerate(files):
        inputs += ["-i", f]
        parts.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,"
                     f"format=yuv420p[v{i}]")
        parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]" if finish.has_audio(f) else
                     f"anullsrc=r=48000:cl=stereo,atrim=0:{finish.duration(f)}[a{i}]")
    joined = "".join(f"[v{i}][a{i}]" for i in range(len(files)))
    graph = ";".join(parts) + f";{joined}concat=n={len(files)}:v=1:a=1[v][a];[v]ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", graph, "-map", "[vout]",
                    "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total:.1f} s)")


if __name__ == "__main__":
    cmd, arg = sys.argv[1], sys.argv[2]
    {"build": build, "lastframe": lastframe, "finish": finish_short}[cmd](arg)
