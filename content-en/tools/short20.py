"""20-second visual shorts (no dialogue): two 10 s clips chained by the last frame, text added in post.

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
STYLES = """Style: Hook,Inter Display,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,6,2,8,70,70,300,1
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
    if k == 1:
        lines.append("START FRAME: use the last frame of clip 1 as the first frame (image-to-video).")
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
    for key, limit in (("hook", 30), ("end_text", 30)):
        for line in s[key].split("\\N"):
            if len(line) > limit:
                bad.append(f"{key}: line over {limit} chars: {line!r}")
    if "AI-generated" not in s["post"]:
        bad.append("post: missing AI-generated label")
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
    md = [f"# {s['title_vi']}", "",
          f"**Chữ mở (0–2,6 giây, hậu kỳ chèn):** {s['hook']}  ",
          f"**Chữ kết (3,5 giây cuối):** {s['end_text']}  ",
          "**Nhãn:** \"AI-generated\" nhỏ ở góc suốt video (hậu kỳ chèn).", "",
          "## Clip 1 (0–10 giây)", "", "```", ps[0], "```", "",
          "## Clip 2 (10–20 giây): dùng khung cuối clip 1 làm khung đầu", "",
          f"Chạy `python3 content-en/tools/short20.py lastframe content-en/shorts/{slug}/clips/{slug}-1.mp4` "
          "để lấy ảnh khung cuối, rồi tải ảnh đó vào ô ảnh đầu (image-to-video).", "",
          "```", ps[1], "```", "",
          "## Bài đăng X", "", "```", s["post"], "```", "",
          "## Nguồn", "", *[f"- {x}" for x in s["sources"]], ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))
    open(os.path.join(out, f"{slug}-prompts.txt"), "w").write(
        f"===== CLIP 1 ({slug}-1.mp4) =====\n{ps[0]}\n\n===== CLIP 2 ({slug}-2.mp4) =====\n{ps[1]}\n")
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
    files = [os.path.join(root, "clips", f"{slug}-{k}.mp4") for k in (1, 2)]
    for f in files:
        if not os.path.exists(f):
            sys.exit(f"missing {f}")
    total = sum(finish.duration(f) for f in files)
    ass = os.path.join(root, f"{slug}-final.ass")
    ev = [("Hook", 0.0, 2.6, s["hook"]), ("End", total - 3.5, total, s["end_text"]),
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
    graph = ";".join(parts) + f";[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a];[v]ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", graph, "-map", "[vout]",
                    "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total:.1f} s)")


if __name__ == "__main__":
    cmd, arg = sys.argv[1], sys.argv[2]
    {"build": build, "lastframe": lastframe, "finish": finish_short}[cmd](arg)
