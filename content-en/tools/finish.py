"""Post-production: join the Muse clips of an episode and burn in the subtitles, hook title and end card.

Usage: python3 content-en/tools/finish.py content-en/<ep>/ep.py [clips_dir]
  clips_dir defaults to content-en/<ep>/clips/ and must hold <slug>-1.mp4 .. <slug>-N.mp4 (Muse naming).
Writes <ep>/<slug>-final.mp4 (ready to post) and <slug>-final.srt (the same captions as a file, for X's own
subtitle upload if wanted).

Captions follow the real speech in each clip: the speaking window is found from the clip's own audio
(silence before and after the line); if it can't be found cleanly, the planned 0.4–9.2 s window is used.
Clips keep their own audio (Muse voices + ambience). Hard cuts between clips.
"""
import importlib.util
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import animatic  # noqa: E402  (LAYOUT, ass_time, esc)
import build  # noqa: E402

FPS = 30


def load(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP


def duration(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True, check=True).stdout.strip())


def has_audio(f):
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


def speech_window(f, dur, default=(0.4, 9.2)):
    """Speech = louder part between the leading and trailing quiet stretches."""
    if not has_audio(f):
        return default, "no audio"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-32dB:d=0.3", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    quiet = [(s, ends[k] if k < len(ends) else dur) for k, s in enumerate(starts)]
    a, b = 0.0, dur
    if quiet and quiet[0][0] < 0.15:            # quiet at the very start: speech begins when it ends
        a = quiet[0][1]
    if quiet and quiet[-1][1] >= dur - 0.15 and quiet[-1][0] > a:   # quiet to the very end
        b = quiet[-1][0]
    if b - a < 2.5 or a > dur * 0.5:
        return default, "fallback"
    return (round(a, 2), round(min(b, dur), 2)), "detected"


def main(ep_path, clips_dir=None):
    ep = load(ep_path)
    root = os.path.dirname(os.path.abspath(ep_path))
    clips_dir = clips_dir or os.path.join(root, "clips")
    slug, clips = ep["slug"], ep["clips"]
    aspect = ep.get("aspect", "9:16")
    W, H, wrap, styles = animatic.LAYOUT[aspect]
    build.CAP_LINE = 42 if aspect == "16:9" else 32

    files = [os.path.join(clips_dir, f"{slug}-{i}.mp4") for i in range(1, len(clips) + 1)]
    missing = [os.path.basename(f) for f in files if not os.path.exists(f)]
    if missing:
        print("missing clips:", ", ".join(missing))
        sys.exit(1)

    ev, srt, t0, n = [], [], 0.0, 1
    for i, (c, f) in enumerate(zip(clips, files), 1):
        d = duration(f)
        (a, b), how = speech_window(f, d, (min(0.4, d), min(9.2, d)))
        print(f"clip {i}: {d:.2f} s, speech {a:.2f}-{b:.2f} ({how})")
        cards = build.captions(c["vo"])
        total = sum(build.words(x) for x in cards)
        s = t0 + a
        for card in cards:
            e = s + (b - a) * build.words(card) / total
            ev.append(("Caption", s, e, animatic.esc(card)))
            srt.append(f"{n}\n{build.ts(s)} --> {build.ts(e)}\n{card}\n")
            s, n = e, n + 1
        t0 += d
    total_len = t0
    ev.append(("Hook", 0.0, 2.6, animatic.esc(ep["hook"].replace(" · ", "\n"))))
    ev.append(("End", total_len - 3.5, total_len, animatic.esc(ep["end_card"].replace("👇", "").strip())))

    ass = os.path.join(root, f"{slug}-final.ass")
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: {wrap}\n\n"
                 "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
                 "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
                 "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + styles +
                 "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for st, a, b, txt in ev:
            pre = "{\\fad(300,300)}" if st in ("Hook", "End") else ""
            fh.write(f"Dialogue: 0,{animatic.ass_time(a)},{animatic.ass_time(b)},{st},,0,0,0,,{pre}{txt}\n")
    open(os.path.join(root, f"{slug}-final.srt"), "w").write("\n".join(srt))

    inputs, parts = [], []
    for i, f in enumerate(files):
        inputs += ["-i", f]
        parts.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                     f"setsar=1,format=yuv420p[v{i}]")
        if has_audio(f):
            parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        else:
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{duration(f)}[a{i}]")
    cat = "".join(f"[v{i}][a{i}]" for i in range(len(files)))
    graph = ";".join(parts) + f";{cat}concat=n={len(files)}:v=1:a=1[v][a];[v]ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", graph, "-map", "[vout]",
                    "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a",
                    "192k", "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total_len:.1f} s)")


if __name__ == "__main__":
    main(*sys.argv[1:])
