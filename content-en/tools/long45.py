"""45-second battle episodes: one 45 s prompt, or (backup) three 15 s parts chained by the last frame.

Usage:
  python3 content-en/tools/long45.py build  content-en/shorts/<slug>/long.py
  python3 content-en/tools/long45.py finish content-en/shorts/<slug>/long.py
        -> uses clips/<slug>.mp4, or clips/<slug>-1.mp4 .. -3.mp4; burns hook, subtitles, end text, AI label
For the backup parts get each last frame with short20.py lastframe. Beat and line times in long.py are absolute (0-45).
"""
import importlib.util
import os
import subprocess
import sys
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import animatic  # noqa: E402
import finish  # noqa: E402
import short20 as s20  # noqa: E402

TOTAL, PART = 45, 15


def load(path):
    spec = importlib.util.spec_from_file_location("long", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.LONG


def audio(s, a0, a1):
    said = [x for x in s["lines"] if a0 <= x[0] < a1]
    if not said:
        return []
    lock = s20.LANG_LOCK if any(len(x) == 4 for x in said) else (
        "SPOKEN LANGUAGE: ENGLISH ONLY, clear natural English pronunciation. NEVER Vietnamese, never Latin, never any other "
        "language, never gibberish or invented words. Only the lines written below are spoken.")
    out = ["", lock, f"VOICE A, the same voice for the whole video: {s20.VOICE_EN}."]
    if any(len(x) == 4 for x in said):
        out.append(f"VOICE B: {s20.VOICE_LA}.")
    out.append("AUDIO (spoken lines, sound only):")
    for x in said:
        out.append(f'- {x[0] - a0:g}-{x[1] - a0:g}s, {"VOICE B (Latin)" if len(x) == 4 else "VOICE A"}: "{x[2]}"')
    return out + [s20.VOICE_RULES]


def prompt(s, k=None):
    a0, a1 = (0, TOTAL) if k is None else (k * PART, (k + 1) * PART)
    out = [f"Vertical 9:16 video, {a1 - a0} seconds, {s['head']}",
           "Structure: ONE continuous shot, no cuts, no fades; where a beat says time-lapse, time speeds up or slows down "
           "inside the same unbroken shot. Same soldier, same gear throughout."]
    if k:
        out.append("START FRAME: start exactly on the attached image, the last frame of the previous part, and simply carry on.")
    out.append("")
    out += [f"{a - a0}-{b - a0}s: {t}" for a, b, t in s["beats"] if a0 <= a < a1]
    out += ["", *[f"Camera {i * PART - a0}-{(i + 1) * PART - a0}s: {c}" for i, c in enumerate(s["camera"])
                  if a0 <= i * PART < a1],
            f"Style: {s['style']}", s20.HARD, s20.POV_HANDS]
    if k in (0, 1):
        out.append("FINAL FRAME: hold the last composition steady and sharp for the final half second; the next clip starts on it.")
    return "\n".join(out + audio(s, a0, a1) + [f"The video ends exactly at {a1 - a0} seconds, stable and clean."])


def check(s):
    bad, pos = [], 0
    for a, b, t in s["beats"]:
        if a != pos:
            bad.append(f"beat {a}-{b}: gap or overlap, expected start {pos}")
        if a // PART != (b - 1) // PART:
            bad.append(f"beat {a}-{b} crosses a {PART} s part border")
        pos = b
        bad += [f"beat {a}-{b}: banned word {w!r}" for w in s20.BANNED if w in t.lower()]
    if pos != TOTAL:
        bad.append(f"beats end at {pos}, want {TOTAL}")
    if len(s["camera"]) != 3:
        bad.append("want 3 camera entries")
    en = [x for x in s["lines"] if len(x) == 3]
    la = [x for x in s["lines"] if len(x) == 4]
    if not 5 <= len(en) <= 9 or not 1 <= len(la) <= 2:
        bad.append(f"voice: {len(en)} English, {len(la)} Latin; want 5-9 and 1-2")
    end = 0
    for x in s["lines"]:
        n = len(x[2].split())
        if n > (8 if len(x) == 3 else 3):
            bad.append(f"voice: too many words: {x[2]!r}")
        if x[0] < end:
            bad.append(f"voice: overlap at {x[0]}")
        if x[1] - x[0] < n / s20.WPS:
            bad.append(f"voice: {x[2]!r} needs {n / s20.WPS:.1f}s")
        if x[0] // PART != (x[1] - 0.01) // PART:
            bad.append(f"voice: {x[2]!r} crosses a part border")
        end = x[1]
    if len(s["hook"].replace("\\N", " ").split()) > 8:
        bad.append("hook over 8 words")
    bad += [f"line over 30 chars: {ln!r}" for key in ("hook", "end_text") for ln in s[key].split("\\N") if len(ln) > 30]
    p = s["post"]
    if len(p) > 280 or "#" in p or not p.endswith("AI-generated") or not p.split("\n\n")[-2].endswith("?"):
        bad.append(f"post: {len(p)} chars; needs <=280, no hashtag, a question, then AI-generated")
    if any(not x.startswith(("**A**", "**B**", "**C**")) for x in s["sources"]):
        bad.append("source not graded")
    return bad


def build(path):
    s = load(path)
    bad = check(s)
    out, slug = os.path.dirname(os.path.abspath(path)), s["slug"]
    one, parts = prompt(s), [prompt(s, k) for k in range(3)]
    if any(ord(c) > 0x2FF for t in [one, *parts] for c in t):
        bad.append("non-English characters in a prompt")
    print(f"bad {len(bad)}")
    for b in bad:
        print("  -", b)
    f1, f2 = (os.path.join(out, f"{slug}-{n}.txt") for n in ("prompt-45s", "prompts-3x15s"))
    open(f1, "w").write(f"===== ONE 45-SECOND CLIP ({slug}.mp4) =====\n{one}\n")
    open(f2, "w").write("\n\n".join(f"===== BACKUP PART {i} ({slug}-{i}.mp4) =====\n{p}" for i, p in enumerate(parts, 1)) + "\n")
    for i, p in enumerate(parts, 1):  # one file per 15 s clip, prompt only: paste the whole file
        open(os.path.join(out, f"{slug}-clip{i}-15s.txt"), "w").write(p + "\n")
    # one English-only .md per episode: three clips, then the on-screen text and the post
    m = [f"# {slug}", ""]
    for i, p in enumerate(parts, 1):
        m += [f"## CLIP {i} ({(i - 1) * PART}-{i * PART}s)", "", f"Save as: `{slug}-{i}.mp4`  ",
              "Start frame: none" if i == 1 else f"Start frame: last frame of `{slug}-{i - 1}.mp4`", "", "```", p, "```", ""]
    m += ["## ON-SCREEN TEXT (added in editing, not in the video model)", "", f"- Hook: {s['hook'].replace(chr(92) + 'N', ' / ')}",
          f"- End: {s['end_text'].replace(chr(92) + 'N', ' / ')}", "- Label: AI-generated", "", "## X POST", "", "```", s["post"], "```", ""]
    open(os.path.join(out, f"{slug}-3clips.md"), "w").write("\n".join(m))
    with zipfile.ZipFile(os.path.join(out, f"{slug}-muse.zip"), "w") as z:
        for f in (f1, f2):
            z.write(f, os.path.basename(f))
    md = [f"# {s['title_vi']}", "", f"**Chữ mở (0–2,6 giây):** {s['hook']}  ", f"**Chữ kết (3,5 giây cuối):** {s['end_text']}  ",
          "**Nhãn:** AI-generated, suốt video. Chữ do hậu kỳ chèn.", "", "## Ba hồi", "", *[f"- {x}" for x in s["acts_vi"]], "",
          "## Lời", "", "| Giây | Ai nói | Lời | Phụ đề |", "|---|---|---|---|",
          *[f"| {x[0]:g}–{x[1]:g} | {'Hô xa (Latin)' if len(x) == 4 else 'Lính'} | {x[2]} | {x[-1]} |" for x in s["lines"]],
          "", f"## Prompt 45 giây (file Muse: `clips/{slug}.mp4`)", "", "```", one, "```", "",
          "## Dự phòng: 3 đoạn × 15 giây", "", "Đoạn 2 và 3 tải khung cuối của đoạn trước lên làm khung đầu.", ""]
    for i, p in enumerate(parts, 1):
        md += [f"### Đoạn {i}", "", "```", p, "```", ""]
    md += ["## Bài đăng X", "", "```", s["post"], "```", "", "## Nguồn", "", *[f"- {x}" for x in s["sources"]], ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))


def finish_long(path):
    s = load(path)
    root, slug = os.path.dirname(os.path.abspath(path)), s["slug"]
    single = os.path.join(root, "clips", f"{slug}.mp4")
    files = [single] if os.path.exists(single) else [os.path.join(root, "clips", f"{slug}-{k}.mp4") for k in (1, 2, 3)]
    for f in files:
        if not os.path.exists(f):
            sys.exit(f"missing {single} or {f}")
    durs = [finish.duration(f) for f in files]
    total = sum(durs)
    # with three parts, shift each line by the real length of the parts before it
    at = (lambda t, k: t) if len(files) == 1 else (lambda t, k: t - k * PART + sum(durs[:k]))
    ev = [("Sub", at(x[0], int(x[0] // PART)), at(x[1], int(x[0] // PART)), x[-1]) for x in s["lines"]]
    ev += [("Hook", 0, 2.6, s["hook"]), ("End", total - 3.5, total, s["end_text"]), ("Label", 0, total, "AI-generated")]
    ass = os.path.join(root, f"{slug}-final.ass")
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {s20.W}\nPlayResY: {s20.H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
                 "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
                 "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
                 "MarginR, MarginV, Encoding\n" + s20.STYLES + "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, "
                 "MarginL, MarginR, MarginV, Effect, Text\n")
        for st, a, b, t in ev:
            fade = "" if st == "Label" else "{\\fad(200,200)}"
            fh.write(f"Dialogue: 0,{animatic.ass_time(a)},{animatic.ass_time(b)},{st},,0,0,0,,{fade}{animatic.esc(t)}\n")
    inputs, g = [], []
    for i, f in enumerate(files):
        inputs += ["-i", f]
        g.append(f"[{i}:v]scale={s20.W}:{s20.H}:force_original_aspect_ratio=increase,crop={s20.W}:{s20.H},fps={s20.FPS},"
                 f"setsar=1,format=yuv420p[v{i}]")
        g.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]" if finish.has_audio(f) else
                 f"anullsrc=r=48000:cl=stereo,atrim=0:{durs[i]}[a{i}]")
    j = "".join(f"[v{i}][a{i}]" for i in range(len(files)))
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex",
                    ";".join(g) + f";{j}concat=n={len(files)}:v=1:a=1[v][a];[v]ass='{ass}'[o]", "-map", "[o]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total:.1f} s)")


if __name__ == "__main__":
    {"build": build, "finish": finish_long}[sys.argv[1]](sys.argv[2])
