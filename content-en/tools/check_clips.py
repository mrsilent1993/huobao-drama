"""Check Muse clips before finishing: same size, and a contact sheet to spot face drift.

Usage: python3 content-en/tools/check_clips.py content-en/tiny-engineer/<ep>/ep.py

Reads clips/<slug>-N.mp4, prints each clip's size and length, and writes <slug>-kiem-tra.jpg:
one row per clip with the character sheet first, then frames at 1 s, 5 s and 9 s.
Look along each column: face, goggles, raincoat, scarf, boots, backpack must match the sheet.
Local ffmpeg/ffprobe only. Idea from masonmosen/muse-video-prompt-skill (read, not run).
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__))
from build_explainer import load  # noqa: E402

TIMES = (1, 5, 9)
W, H = 270, 480


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "csv=p=0:s=x", path],
                         capture_output=True, text=True).stdout.split()
    w, h = out[0].split("x")[:2]
    return int(w), int(h), float(out[-1])


def frame(src, t, dst, seek=True):
    cmd = ["ffmpeg", "-v", "error", "-y"] + (["-ss", str(t)] if seek else []) + ["-i", src, "-frames:v", "1",
           "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:white", dst]
    subprocess.run(cmd, check=True)


def main(path):
    ep = load(path)
    d = os.path.dirname(os.path.abspath(path))
    slug = ep["slug"]
    ref = os.path.join(d, "..", "tiny-engineer-ref.png")
    clips = sorted(f for f in os.listdir(os.path.join(d, "clips")) if f.startswith(slug + "-") and f.endswith(".mp4"))
    clips.sort(key=lambda f: int(f[len(slug) + 1:-4]))
    if not clips:
        sys.exit(f"no clips in {d}/clips")
    sizes, tiles = set(), []
    tmp = tempfile.mkdtemp()
    for k, f in enumerate(clips):
        src = os.path.join(d, "clips", f)
        w, h, dur = probe(src)
        sizes.add((w, h))
        print(f"{f}: {w}x{h}, {dur:.1f} s" + ("" if dur >= 9.5 else "  <- short"))
        row = [os.path.join(tmp, f"{k}-ref.png")]
        frame(ref, 0, row[0], seek=False)
        for t in TIMES:
            row.append(os.path.join(tmp, f"{k}-{t}.png"))
            frame(src, min(t, dur - 0.1), row[-1])
        tiles += row
    cols = 1 + len(TIMES)
    out = os.path.join(d, f"{slug}-kiem-tra.jpg")
    inputs = sum((["-i", t] for t in tiles), [])
    layout = "|".join(f"{(i % cols) * W}_{(i // cols) * H}" for i in range(len(tiles)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                    f"xstack=inputs={len(tiles)}:layout={layout}", "-frames:v", "1", out], check=True)
    print("sizes:", "OK" if len(sizes) == 1 else f"MIXED {sorted(sizes)} (finish will rescale, check framing)")
    print(f"ok -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
