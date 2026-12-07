"""16:9 animatic (phim nháp) of an episode: real voice-over, captions timed to it, hook/end titles, and per-clip
shot + Melies technique cards on a rule-of-thirds guide. If <ep>/frames/<slug>-scene-<K>.png exist, they are used
as the clip backgrounds with a slow push-in; otherwise a plain card is shown.

Usage: python3 content-en/tools/animatic.py content-en/<ep>/ep.py   (run voice.py first)
"""
import importlib.util
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402

FPS = 25
# per aspect: frame size, wrap style and ASS styles (9:16 keeps captions above the phone app's bottom UI)
LAYOUT = {
    "16:9": (1920, 1080, 2, """Style: Caption,Inter,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,4,1,2,120,120,70,1
Style: Info,DejaVu Sans,30,&H00D8E6F0,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,3,2,0,7,48,48,40,1
Style: Hook,Inter Display,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,2,5,120,120,0,1
Style: End,Inter Display,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,2,6,140,180,0,1
Style: Note,DejaVu Sans,24,&H0080C0FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,9,40,40,30,1"""),
    "9:16": (1080, 1920, 0, """Style: Caption,Inter,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,4,1,2,70,70,430,1
Style: Info,DejaVu Sans,27,&H00D8E6F0,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,3,2,0,7,36,36,110,1
Style: Hook,Inter Display,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,2,5,70,70,0,1
Style: End,Inter Display,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,2,8,70,70,420,1
Style: Note,DejaVu Sans,22,&H0080C0FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,9,30,30,50,1"""),
}


def ass_time(s):
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{int(h)}:{int(m):02}:{s:05.2f}"


def esc(t):
    return t.replace("\n", "\\N").replace("{", "(").replace("}", ")")


def main(ep_path):
    spec = importlib.util.spec_from_file_location("ep", ep_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ep = mod.EP
    root = os.path.dirname(os.path.abspath(ep_path))
    aspect = ep.get("aspect", "16:9")
    W, H, wrap, styles = LAYOUT[aspect]
    slug, clips, N = ep["slug"], ep["clips"], len(ep["clips"])
    total = N * build.CLIP_SEC
    vo_srt = os.path.join(root, "vo", f"{slug}-vo.srt")
    vo_wav = os.path.join(root, "vo", f"{slug}-vo.wav")

    ev = []
    # captions from the audio-timed srt
    for blk in open(vo_srt).read().strip().split("\n\n"):
        ln = blk.split("\n")
        a, b = [sum(float(x) * f for x, f in zip(re.split("[:,]", t)[:3], (3600, 60, 1))) +
                int(re.split("[:,]", t)[3]) / 1000 for t in ln[1].split(" --> ")]
        ev.append(("Caption", a, b, esc("\n".join(ln[2:]))))
    for i, c in enumerate(clips):
        t0 = i * build.CLIP_SEC
        ev.append(("Info", t0, t0 + build.CLIP_SEC,
                   esc(f"CLIP {i + 1}/{N} · CẢNH {c['scene']} · SỬ LIỆU {c['grade']}"
                       + (f" · NÓI: {c['speaker']}" if c.get('speaker') else "")
                       + f"\n{c['shot_vi']}\n{c['camera_vi']}")))
    ev.append(("Hook", 0.0, 2.6, esc(ep["hook"].replace(" · ", "\n"))))
    ev.append(("End", total - 3.5, total, esc(ep["end_card"].replace("👇", "").strip())))
    if ep.get("format") == "pov":
        ev.append(("Note", 0.0, total, esc("\N\Ngiọng nháp TTS · giọng thật do Muse tạo")))
    ev.append(("Note", 0.0, total, esc("PHIM NHÁP · animatic · chưa phải clip Muse")))

    ass = os.path.join(root, f"{slug}-animatic.ass")
    with open(ass, "w") as f:
        f.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: {wrap}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{styles}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
        for st, a, b, txt in ev:
            pre = "{\\fad(300,300)}" if st in ("Hook", "End") else ""
            f.write(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{st},,0,0,0,,{pre}{txt}\n")

    # background: per clip either the scene frame with slow push-in, or a plain warm card
    parts, inputs = [], []
    for i, c in enumerate(clips):
        img = os.path.join(root, "frames", f"{slug}-scene-{c['scene']}.png")
        d = build.CLIP_SEC * FPS
        if os.path.exists(img):
            inputs += ["-loop", "1", "-t", str(build.CLIP_SEC), "-i", img]
            parts.append(f"[{len(inputs) // 6 - 1}:v]scale={W * 2}:-1,zoompan=z='1+0.06*on/{d}':d={d}:s={W}x{H}:"
                         f"fps={FPS}:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2',setsar=1[v{i}]")
        else:
            inputs += ["-f", "lavfi", "-t", str(build.CLIP_SEC), "-i",
                       f"color=c=0x2a2118:s={W}x{H}:r={FPS}"]
            parts.append(f"[{len(inputs) // 6 - 1}:v]drawgrid=w=iw/3:h=ih/3:t=2:c=white@0.10,"
                         f"vignette=PI/4,setsar=1[v{i}]")
    n_in = len(inputs) // 6
    chain = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(N)) + \
        f"concat=n={N}:v=1:a=0,format=yuv420p,ass='{ass}'[vout]"
    out = os.path.join(root, f"{slug}-animatic-{aspect.replace(':', 'x')}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", vo_wav, "-filter_complex", chain,
                    "-map", "[vout]", "-map", f"{n_in}:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-t", str(total), "-movflags", "+faststart", out], check=True)
    print("ok ->", out)


if __name__ == "__main__":
    main(sys.argv[1])
