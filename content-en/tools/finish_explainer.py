"""Tiny Engineer post-production: voice-over + word-by-word captions + punch-in cuts + end on his face.

Usage:
  python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/<ep>/ep.py [--narration file.wav]
      [--clips dir] [--voice NAME] [--ambience]

- Narration: one TTS request for the whole script (cached in <ep>/vo/<slug>-narration.wav), then sped up to
  the series pace (190 wpm, 1.0-1.35x). --narration uses your own recording instead.
- Clips: <ep>/clips/<slug>-1.mp4 .. -N.mp4, silent Muse clips. Each clip is fitted to the time its beats take
  in the narration (trimmed, or slowed down at most 1.25x), cut into 2.5 s punch-in shots at beat breaks.
- Captions: the current sentence on screen, the word being spoken in yellow. Big tag text per beat on top.
- The last frame is held 1.5 s, tighter, on the engineer's face. --ambience mixes the clips' own sound low.
Writes <ep>/<slug>-final.mp4 and <slug>-final.srt.
"""
import importlib.util
import os
import re
import subprocess
import sys
import wave

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402
import build_explainer as bx  # noqa: E402
import finish  # noqa: E402  (shot_cuts, punch, duration, has_audio)

W, H, FPS = 1080, 1920, 30
HOLD = 1.5
YELLOW, WHITE = "&H0000E5FF&", "&H00FFFFFF&"
STYLES = """Style: Kara,Inter,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,2,60,60,420,1
Style: Tag,Inter Display,96,&H0000E5FF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,7,3,8,60,60,260,1"""


def tts_narration(text, wav, voice):
    import voice as v
    cache = wav + ".txt"
    key = f"{voice}|{text}"
    if os.path.exists(wav) and os.path.exists(cache) and open(cache).read() == key:
        return
    v.STYLE = ("Read this fast and dead serious, like a tiny engineer filing an urgent report from inside a "
               "machine, clear American English, crisp short sentences: ")
    raw = wav + ".raw.wav"
    v.tts(text, voice, raw)
    os.replace(raw, wav)
    open(cache, "w").write(key)


def speed_up(src, dst, words):
    """Trim silence at both ends, then atempo to the series pace (clamped 1.0-1.35x)."""
    trimmed = dst + ".trim.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af",
                    "silenceremove=start_periods=1:start_threshold=-40dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-40dB,areverse", trimmed], check=True)
    d = finish.duration(trimmed)
    target = words / bx.WPM * 60
    f = min(max(d / target, 1.0), 1.35)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", trimmed, "-af", f"atempo={f:.3f}", "-ar", "48000",
                    "-ac", "2", dst], check=True)
    os.remove(trimmed)
    print(f"narration {d:.1f} s -> x{f:.2f} -> {finish.duration(dst):.1f} s (target {target:.1f} s)")


def word_times(ep, total):
    """(word, start, end, beat index, sentence index) for every word, spread over the narration by length,
    with extra weight for the pauses after commas and full stops."""
    items, weights = [], []
    for bi, b in enumerate(bx.beats(ep)):
        for si, sent in enumerate(bx.sentences(b["vo"])):
            toks = sent.split()
            for k, w in enumerate(toks):
                pause = 0
                if k == len(toks) - 1:
                    pause = 7 if w[-1] in ".?!" else 0
                elif w[-1] in ",:;":
                    pause = 3
                items.append((w, bi, (bi, si)))
                weights.append(len(re.sub(r"[^\w]", "", w)) + 2 + pause)
    scale = total / sum(weights)
    out, t = [], 0.0
    for (w, bi, s), wt in zip(items, weights):
        d = wt * scale
        out.append((w, t, t + d, bi, s))
        t += d
    return out


def ass_time(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02}:{t % 60:05.2f}"


def esc(s):
    return s.replace("{", "(").replace("}", ")")


def captions(ep, words, lead):
    """Karaoke events: one event per word showing its sentence (wrapped), that word in yellow."""
    ev, srt = [], []
    sents = {}
    for i, (w, a, b, bi, s) in enumerate(words):
        sents.setdefault(s, []).append(i)
    for n, (s, idx) in enumerate(sorted(sents.items()), 1):
        toks = [words[i][0] for i in idx]
        lines = build._wrap(" ".join(toks))
        breaks, c = set(), 0
        for line in lines[:-1]:
            c += len(line.split())
            breaks.add(c)
        for k, i in enumerate(idx):
            parts = []
            for j, tok in enumerate(toks):
                if j in breaks:
                    parts.append("\\N")
                parts.append(f"{{\\c{YELLOW}}}{esc(tok)}{{\\c{WHITE}}}" if j == k else esc(tok))
            text = " ".join(parts).replace(" \\N ", "\\N")
            a = words[i][1] + lead
            b = (words[idx[k + 1]][1] if k + 1 < len(idx) else words[i][2]) + lead
            ev.append(("Kara", a, b, text))
        a, b = words[idx[0]][1] + lead, words[idx[-1]][2] + lead
        srt.append(f"{n}\n{build.ts(a)} --> {build.ts(b)}\n{chr(10).join(lines)}\n")
    for bi, b in enumerate(bx.beats(ep)):
        if b.get("tag"):
            ws = [w for w in words if w[3] == bi]
            ev.append(("Tag", ws[0][1] + lead, ws[-1][2] + lead, "{\\fad(120,120)}" + esc(b["tag"])))
    return ev, srt


def main(ep_path, *args):
    args = list(args)
    opt = {}
    for flag in ("--narration", "--clips", "--voice"):
        if flag in args:
            k = args.index(flag)
            opt[flag] = args[k + 1]
            del args[k:k + 2]
    ambience = "--ambience" in args
    ep = bx.load(ep_path)
    build.CAP_LINE = 26
    root = os.path.dirname(os.path.abspath(ep_path))
    slug = ep["slug"]
    text = bx.narration(ep)
    nwords = build.words(text)

    os.makedirs(os.path.join(root, "vo"), exist_ok=True)
    src = opt.get("--narration") or os.path.join(root, "vo", f"{slug}-narration.wav")
    if "--narration" not in opt:
        tts_narration(text, src, opt.get("--voice", "Fenrir"))
    voice_wav = os.path.join(root, "vo", f"{slug}-narration-fast.wav")
    speed_up(src, voice_wav, nwords)
    total = finish.duration(voice_wav)
    lead = 0.15
    words = word_times(ep, total)

    clips_dir = opt.get("--clips") or os.path.join(root, "clips")
    files = [os.path.join(clips_dir, f"{slug}-{k}.mp4") for k in range(1, len(ep["clips"]) + 1)]
    missing = [os.path.basename(f) for f in files if not os.path.exists(f)]
    if missing:
        print("missing clips:", ", ".join(missing))
        sys.exit(1)

    # time each clip covers = its beats' narration time
    spans, bi0 = [], 0
    for c in ep["clips"]:
        ws = [w for w in words if bi0 <= w[3] < bi0 + len(c["beats"])]
        firsts = {}
        for w in ws:
            firsts.setdefault(w[3], w[1])
        spans.append((ws[0][1], ws[-1][2], [t for b, t in sorted(firsts.items()) if b != bi0]))
        bi0 += len(c["beats"])
    starts = [0.0] + [lead + s[0] for s in spans[1:]]
    ends = starts[1:] + [lead + total + 0.3]
    parts, inputs, pieces, start = [], [], [], 0
    for k, (f, (a, b, beat_starts)) in enumerate(zip(files, spans)):
        need = ends[k] - starts[k]
        d = finish.duration(f)
        slow = max(need / d, 1.0)
        if slow > 1.25:
            print(f"  clip {k + 1}: needs {need:.1f} s but is {d:.1f} s; slowing to 1.25x, last frame held")
        f_slow = min(slow, 1.25)
        inputs += ["-i", f]
        pad = max(need - d * f_slow, 0) + 0.05
        parts.append(f"[{k}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                     f"setpts={f_slow:.4f}*PTS,fps={FPS},tpad=stop_mode=clone:stop_duration={pad:.2f},"
                     f"trim=end={need:.3f},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[b{k}]")
        breaks = [lead + t - starts[k] for t in beat_starts]
        cuts = finish.shot_cuts(need, breaks)
        parts.append(finish.punch(k, need, cuts, W, H, start, False))
        start += len(cuts) - 1
        pieces.append(f"[v{k}]")
        print(f"  clip {k + 1}: {need:.1f} s, shots " + " | ".join(f"{cuts[j + 1] - cuts[j]:.1f}"
                                                                 for j in range(len(cuts) - 1)))
    n = len(files)
    parts.append("".join(pieces) + f"concat=n={n}:v=1:a=0[cat]")
    parts.append(f"[cat]split=2[main][tail];[tail]trim=start={max(ends[-1] - 0.06, 0):.3f},setpts=PTS-STARTPTS,"
                 f"trim=end_frame=1,"
                 f"scale=trunc(iw*1.3/2)*2:trunc(ih*1.3/2)*2,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.35,setsar=1,"
                 f"tpad=stop_mode=clone:stop_duration={HOLD}[hold];[main][hold]concat=n=2:v=1:a=0[vcat]")
    out_len = ends[-1] + HOLD

    ev, srt = captions(ep, words, lead)
    ass = os.path.join(root, f"{slug}-final.ass")
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\n\n"
                 "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
                 "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
                 "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + STYLES +
                 "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for st, a, b, t in ev:
            fh.write(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{t}\n")
    open(os.path.join(root, f"{slug}-final.srt"), "w").write("\n".join(srt))
    parts.append(f"[vcat]ass='{ass}'[vout]")

    voice_in = len(files)
    inputs += ["-i", voice_wav]
    vo = f"[{voice_in}:a]adelay={int(lead * 1000)}|{int(lead * 1000)},apad=whole_dur={out_len:.3f}[vo]"
    if ambience and all(finish.has_audio(f) for f in files):
        amb = "".join(f"[{k}:a]" for k in range(n))
        parts.append(f"{amb}concat=n={n}:v=0:a=1,volume=0.12,apad=whole_dur={out_len:.3f}[amb]")
        parts.append(vo)
        parts.append("[vo][amb]amix=inputs=2:normalize=0[aout]")
    else:
        parts.append(vo.replace("[vo]", "[aout]"))
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(parts),
                    "-map", "[vout]", "-map", "[aout]", "-t", f"{out_len:.3f}", "-c:v", "libx264", "-preset",
                    "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
                   check=True)
    os.remove(ass)
    print(f"ok -> {out} ({out_len:.1f} s)")


if __name__ == "__main__":
    main(*sys.argv[1:])
