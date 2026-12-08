"""Tiny Engineer post-production: join the talking Muse clips, word-by-word captions, punch-ins, end on his face.

Usage:
  python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/<ep>/ep.py [--clips dir]
  python3 content-en/tools/finish_explainer.py content-en/tiny-engineer/<ep>/ep.py --draft-voice [--voice NAME]

- Clips: <ep>/clips/<slug>-1.mp4 .. -N.mp4 from Muse, the engineer speaking in each. Their own audio is kept.
- Each clip's speaking window is found from its audio (silence before/after the line); the line's words are
  spread over it, and the word being spoken is shown in yellow inside its sentence. A big tag per clip on top.
- Each clip is cut into ~2.5 s punch-in shots at sentence breaks; the last frame is held 1.5 s on his face.
- --draft-voice: one TTS request for all lines (squeaky, comic), saved as <slug>-giong-nhap.mp3, to hear the
  jokes before making clips. Muse makes the real voice.
Writes <ep>/<slug>-final.mp4 and <slug>-final.srt.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402
import build_explainer as bx  # noqa: E402
import finish  # noqa: E402  (shot_cuts, punch, duration, has_audio, speech_window)

W, H, FPS = 1080, 1920, 30
HOLD = 1.5
YELLOW, WHITE = "&H0000E5FF&", "&H00FFFFFF&"
STYLES = """Style: Kara,Inter,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,2,60,60,420,1
Style: Tag,Inter Display,96,&H0000E5FF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,7,3,8,60,60,260,1"""
DRAFT_STYLE = ("Read these lines as a tiny cartoon engineer with a high, squeaky, fast voice, dead serious like an "
               "urgent report, with big dramatic comic timing on each punchline; leave a short pause between "
               "numbered lines and do not read the numbers: ")


def draft_voice(ep, root, voice):
    import voice as v
    v.STYLE = DRAFT_STYLE
    text = " ".join(f"{k}. {c['vo']}" for k, c in enumerate(ep["clips"], 1))
    wav = os.path.join(root, "vo", f"{ep['slug']}-giong-nhap.wav")
    os.makedirs(os.path.dirname(wav), exist_ok=True)
    cache = wav + ".txt"
    key = f"{voice}|{text}"
    if not (os.path.exists(wav) and os.path.exists(cache) and open(cache).read() == key):
        v.tts(text, voice, wav)
        open(cache, "w").write(key)
    mp3 = os.path.join(root, f"{ep['slug']}-giong-nhap.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", mp3], check=True)
    print(f"ok -> {mp3} ({finish.duration(mp3):.1f} s)")


def spread(text, a, b):
    """(word, start, end, sentence index) for one line spoken between a and b, weighted by word length and by
    the pauses after punctuation."""
    items, weights = [], []
    for si, sent in enumerate(bx.sentences(text)):
        toks = sent.split()
        for k, w in enumerate(toks):
            pause = 7 if k == len(toks) - 1 and w[-1] in ".?!" else 3 if w[-1] in ",:;" else 0
            items.append((w, si))
            weights.append(len(re.sub(r"[^\w]", "", w)) + 2 + pause)
    scale = (b - a) / sum(weights)
    out, t = [], a
    for (w, si), wt in zip(items, weights):
        out.append((w, t, t + wt * scale, si))
        t += wt * scale
    return out


def ass_time(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02}:{t % 60:05.2f}"


def esc(s):
    return s.replace("{", "(").replace("}", ")")


def karaoke(words):
    """One event per word: its sentence (wrapped to 2 lines max), that word in yellow."""
    ev, cards = [], []
    by_sent = {}
    for i, w in enumerate(words):
        by_sent.setdefault(w[3], []).append(i)
    for idx in by_sent.values():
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
            end = words[idx[k + 1]][1] if k + 1 < len(idx) else words[i][2]
            ev.append(("Kara", words[i][1], end, " ".join(parts).replace(" \\N ", "\\N")))
        cards.append((words[idx[0]][1], words[idx[-1]][2], "\n".join(lines)))
    return ev, cards


def main(ep_path, *args):
    args = list(args)
    opt = {}
    for flag in ("--clips", "--voice"):
        if flag in args:
            k = args.index(flag)
            opt[flag] = args[k + 1]
            del args[k:k + 2]
    ep = bx.load(ep_path)
    build.CAP_LINE = 32
    root = os.path.dirname(os.path.abspath(ep_path))
    slug = ep["slug"]
    if "--draft-voice" in args:
        draft_voice(ep, root, opt.get("--voice", "Fenrir"))
        return

    clips_dir = opt.get("--clips") or os.path.join(root, "clips")
    files = [os.path.join(clips_dir, f"{slug}-{k}.mp4") for k in range(1, len(ep["clips"]) + 1)]
    missing = [os.path.basename(f) for f in files if not os.path.exists(f)]
    if missing:
        print("missing clips:", ", ".join(missing))
        sys.exit(1)

    ev, srt, parts, inputs, t0, start = [], [], [], [], 0.0, 0
    n = len(files)
    for k, (c, f) in enumerate(zip(ep["clips"], files)):
        d = finish.duration(f)
        (a, b), how = finish.speech_window(f, d, (min(bx.SPEAK_FROM, d), min(bx.SPEAK_TO, d)))
        words = spread(c["vo"], a, b)
        kev, cards = karaoke(words)
        ev += [(st, s + t0, e + t0, txt) for st, s, e, txt in kev]
        srt += [(s + t0, e + t0, txt) for s, e, txt in cards]
        if c.get("tag"):
            # hook tag from the first word; later tags land with the punchline (last sentence), not before it
            ts = a if k == 0 else next(w[1] for w in words if w[3] == words[-1][3])
            ev.append(("Tag", t0 + ts, t0 + b + 0.4, "{\\fad(120,120)}" + esc(c["tag"])))
        sent_starts = [w[1] for j, w in enumerate(words) if j > 0 and w[3] != words[j - 1][3]]
        cuts = finish.shot_cuts(d, sent_starts)
        inputs += ["-i", f]
        parts.append(f"[{k}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                     f"setsar=1,format=yuv420p[b{k}]")
        parts.append(finish.punch(k, d, cuts, W, H, start, k == n - 1))
        start += len(cuts) - 1
        pad = f",apad=pad_dur={HOLD}" if k == n - 1 else ""
        if finish.has_audio(f):
            parts.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo{pad}[a{k}]")
        else:
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d + (HOLD if k == n - 1 else 0)}[a{k}]")
        print(f"clip {k + 1}: {d:.1f} s, speech {a:.2f}-{b:.2f} ({how}), shots "
              + " | ".join(f"{cuts[j + 1] - cuts[j]:.1f}" for j in range(len(cuts) - 1)))
        t0 += d
    total = t0 + HOLD
    cat = "".join(f"[v{k}][a{k}]" for k in range(n))
    ass = os.path.join(root, f"{slug}-final.ass")
    with open(ass, "w") as fh:
        fh.write(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\n\n"
                 "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
                 "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
                 "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + STYLES +
                 "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for st, a, b, txt in ev:
            fh.write(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{txt}\n")
    open(os.path.join(root, f"{slug}-final.srt"), "w").write(
        "\n".join(f"{i}\n{build.ts(a)} --> {build.ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(srt, 1)))
    graph = ";".join(parts) + f";{cat}concat=n={n}:v=1:a=1[v][a];[v]ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-final.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", graph, "-map", "[vout]",
                    "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a",
                    "192k", "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"ok -> {out} ({total:.1f} s)")


if __name__ == "__main__":
    main(*sys.argv[1:])
