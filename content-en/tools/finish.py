"""Post-production: join the Muse clips of an episode and burn in the subtitles, hook title and end card.

Usage: python3 content-en/tools/finish.py content-en/<ep>/ep.py [clips_dir]
  clips_dir defaults to content-en/<ep>/clips/ and must hold <slug>-1.mp4 .. <slug>-N.mp4 (Muse naming).
Writes <ep>/<slug>-final.mp4 (ready to post) and <slug>-final.srt (the same captions as a file, for X's own
subtitle upload if wanted).

Captions follow the real speech in each clip: the speaking window is found from the clip's own audio
(silence before and after the line); if it can't be found cleanly, the planned 0.4–9.2 s window is used.
Clips keep their own audio (Muse voices + ambience). Hard cuts between clips.

Pacing (from the hit-vs-flop rule: short shots win): each 10 s Muse clip is cut into 3-4 shots of about
1.2-3.2 s by digital punch-ins (zoom 1.0 / 1.2 / 1.08 / 1.28), cut at caption breaks where possible, so the
picture changes every 2-3 s while the audio runs on unbroken. Pass --no-punch to keep each clip as one shot.
The episode ends on a face: the last frame of the last clip is held, tighter, for HOLD seconds, under the
end card, which appears once Dave has finished speaking.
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
ZOOMS = (1.0, 1.2, 1.08, 1.28)
SHOT_MIN, SHOT_MAX = 1.2, 3.2
HOLD = 1.5          # seconds of silent face at the very end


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


def shot_cuts(d, breaks):
    """Cut points inside one clip: caption breaks first, then split any shot longer than SHOT_MAX."""
    cuts = sorted(b for b in breaks if SHOT_MIN <= b <= d - SHOT_MIN)
    pts, out = [0.0, *cuts, d], [0.0]
    for p in pts[1:]:
        gap = p - out[-1]
        if gap < SHOT_MIN and p != d:
            continue
        n = max(1, round(gap / 2.6)) if gap > SHOT_MAX else 1
        out += [out[-1] + gap * k / n for k in range(1, n + 1)]
    if len(out) > 2 and out[-1] - out[-2] < SHOT_MIN:   # last shot too short: merge it into the one before
        del out[-2]
    return [round(x, 3) for x in out]


def punch(i, d, cuts, W, H, start, last):
    """Filter chain turning [b{i}] into [v{i}] made of punch-in shots."""
    k = len(cuts) - 1
    if k == 1 and not last:
        return f"[b{i}]null[v{i}]"
    seg = [f"[b{i}]split={k}" + "".join(f"[s{i}_{j}]" for j in range(k))]
    for j in range(k):
        z = ZOOMS[(start + j) % len(ZOOMS)]
        seg.append(f"[s{i}_{j}]trim=start={cuts[j]}:end={cuts[j + 1]},setpts=PTS-STARTPTS,"
                   f"scale=trunc(iw*{z}/2)*2:trunc(ih*{z}/2)*2,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.4,setsar=1"
                   f"[p{i}_{j}]")
    pieces = "".join(f"[p{i}_{j}]" for j in range(k))
    if last:   # end on a face: hold the final frame, tighter
        seg.append(f"[s{i}_hold]trim=start={max(cuts[-1] - 0.05, 0)},setpts=PTS-STARTPTS,"
                   f"scale=trunc(iw*1.35/2)*2:trunc(ih*1.35/2)*2,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.35,setsar=1,"
                   f"trim=end_frame=1,tpad=stop_mode=clone:stop_duration={HOLD}[ph{i}]")
        seg[0] = f"[b{i}]split={k + 1}" + "".join(f"[s{i}_{j}]" for j in range(k)) + f"[s{i}_hold]"
        pieces += f"[ph{i}]"
        k += 1
    seg.append(f"{pieces}concat=n={k}:v=1:a=0[v{i}]")
    return ";".join(seg)


def main(ep_path, clips_dir=None, *flags):
    if clips_dir and clips_dir.startswith("--"):
        flags, clips_dir = (clips_dir, *flags), None
    do_punch = "--no-punch" not in flags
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

    ev, srt, t0, n, plan, speech_end = [], [], 0.0, 1, [], 0.0
    for i, (c, f) in enumerate(zip(clips, files), 1):
        d = duration(f)
        breaks = []
        (a, b), how = speech_window(f, d, (min(0.4, d), min(9.2, d)))
        print(f"clip {i}: {d:.2f} s, speech {a:.2f}-{b:.2f} ({how})")
        cards = build.captions(c["vo"])
        total = sum(build.words(x) for x in cards)
        s = t0 + a
        for card in cards:
            e = s + (b - a) * build.words(card) / total
            ev.append(("Caption", s, e, animatic.esc(card)))
            srt.append(f"{n}\n{build.ts(s)} --> {build.ts(e)}\n{card}\n")
            breaks.append(e - t0)
            s, n = e, n + 1
        plan.append((d, shot_cuts(d, breaks[:-1]) if do_punch else [0.0, d]))
        speech_end = t0 + b
        t0 += d
    hold = HOLD if do_punch else 0.0
    total_len = t0 + hold
    ev.append(("Hook", 0.0, 2.6, animatic.esc(ep["hook"].replace(" · ", "\n"))))
    ev.append(("End", min(speech_end + 0.2, total_len - 2.0), total_len, animatic.esc(ep["end_card"].replace("👇", "").strip())))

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
    start = 0
    for i, f in enumerate(files):
        last = i == len(files) - 1
        d, cuts = plan[i]
        inputs += ["-i", f]
        parts.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                     f"setsar=1,format=yuv420p[b{i}]")
        parts.append(punch(i, d, cuts, W, H, start, last and do_punch))
        print(f"  clip {i + 1} shots: " + " | ".join(f"{cuts[j + 1] - cuts[j]:.1f}" for j in range(len(cuts) - 1)))
        start += len(cuts) - 1
        pad = f",apad=pad_dur={hold}" if last and hold else ""
        if has_audio(f):
            parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo{pad}[a{i}]")
        else:
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d + (hold if last else 0)}[a{i}]")
    cat = "".join(f"[v{i}][a{i}]" for i in range(len(files)))
    graph = ";".join(parts) + f";{cat}concat=n={len(files)}:v=1:a=1[v][a];[v]ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", graph, "-map", "[vout]",
                    "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a",
                    "192k", "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total_len:.1f} s, {sum(len(c) - 1 for _, c in plan)} shots"
          f"{', ends on a held face' if hold else ''})")


if __name__ == "__main__":
    main(*sys.argv[1:])
