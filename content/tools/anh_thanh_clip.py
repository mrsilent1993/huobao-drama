#!/usr/bin/env python3
"""Biến ảnh tĩnh thành clip dọc 9:16 (1080x1920, 30fps, H.264 + tiếng im lặng AAC) mà không tốn lượt Muse.

Hai kiểu:
    # Một ảnh, đẩy máy vào chậm (khung kết, ảnh bìa động, poster):
    python3 anh_thanh_clip.py tinh anh.png out.mp4 --giay 2.5 --day 0.05

    # Ba lớp chuyển động lệch nhau (parallax, kỹ thuật A12): nền, lớp giữa, lớp trước
    python3 anh_thanh_clip.py lop nen.png giua.png truoc.png out.mp4 --giay 10
        Lớp giữa và lớp trước: PNG nền trong suốt, HOẶC nền xanh lá thuần #00FF00 (tự tách nền).
        Nền trôi chậm nhất, lớp trước trôi nhanh nhất, cùng chiều --huong (trai|phai|len|xuong).

Tùy chọn chung: --am file.wav (lấy tiếng từ file thay vì im lặng).
Dựng ở độ phân giải gấp đôi rồi thu nhỏ để chuyển động mượt, không giật từng điểm ảnh.
"""
import argparse
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
K = 2                      # dựng ở 2x cho mượt


def cover(w, h):
    """Bộ lọc phóng ảnh phủ kín khung w x h (cắt phần thừa ở giữa)."""
    return (f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={w}:{h}")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg lỗi:\n" + r.stderr[-2000:])


def audio_args(am, giay):
    if am:
        # tiếng lấy từ file: đệm im lặng cho đủ dài, nhỏ dần trong 1 giây cuối
        return ["-i", am], ["-map", "1:a:0", "-af",
                            f"apad,atrim=0:{giay},afade=t=out:st={max(0, giay - 1)}:d=1"]
    return ["-f", "lavfi", "-t", str(giay), "-i", "anullsrc=r=48000:cl=stereo"], ["-map", "1:a"]


def tinh(a):
    n = round(a.giay * FPS)
    vf = (f"{cover(W * K, H * K)},"
          f"zoompan=z='1+{a.day}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":d={n}:s={W}x{H}:fps={FPS},format=yuv420p")
    ain, amap = audio_args(a.am, a.giay)
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(a.giay), "-i", a.anh, *ain,
         "-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", *amap, "-t", str(a.giay),
         "-r", str(FPS), "-c:v", "libx264", "-crf", "17", "-preset", "slow",
         "-c:a", "aac", "-b:a", "192k", a.out])


def lop(a):
    giay = a.giay
    WW, HH = W * K, H * K
    # mỗi lớp trôi bao nhiêu điểm ảnh (ở 2x) trong cả clip: nền ít, trước nhiều
    tro = [int(x * K) for x in (a.nen_px, a.giua_px, a.truoc_px)]
    dx, dy = {"trai": (-1, 0), "phai": (1, 0), "len": (0, -1), "xuong": (0, 1)}[a.huong]
    parts, inputs = [], []
    for i, (f, p) in enumerate(zip((a.nen, a.giua, a.truoc), tro)):
        inputs += ["-loop", "1", "-t", str(giay), "-i", f]
        bw, bh = WW + p * abs(dx) + 8, HH + p * abs(dy) + 8
        # vị trí cắt chạy từ đầu này sang đầu kia theo thời gian
        x0 = f"(iw-{WW})/2" if not dx else (f"{p}*t/{giay}" if dx < 0 else f"{p}-{p}*t/{giay}")
        y0 = f"(ih-{HH})/2" if not dy else (f"{p}*t/{giay}" if dy < 0 else f"{p}-{p}*t/{giay}")
        key = ""
        if i and a.xanh:
            key = "chromakey=0x00FF00:0.18:0.06,despill=type=green,"
        parts.append(f"[{i}:v]format=rgba,{key}{cover(bw, bh)},crop={WW}:{HH}:'{x0}':'{y0}'[l{i}]")
    fc = ";".join(parts) + (f";[l0][l1]overlay=0:0[m];[m][l2]overlay=0:0,"
                            f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p[v]")
    ain, amap = audio_args(a.am, giay)
    # đầu vào tiếng nằm sau 3 ảnh
    amap = [x.replace("1:a", "3:a") for x in amap]
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, *ain, "-filter_complex", fc,
         "-map", "[v]", *amap, "-t", str(giay), "-c:v", "libx264", "-crf", "17", "-preset", "slow",
         "-c:a", "aac", "-b:a", "192k", a.out])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="kieu", required=True)
    t = sp.add_parser("tinh")
    t.add_argument("anh"); t.add_argument("out")
    t.add_argument("--giay", type=float, default=2.5)
    t.add_argument("--day", type=float, default=0.05, help="đẩy vào bao nhiêu (0.05 = 5%%)")
    t.add_argument("--am")
    l = sp.add_parser("lop")
    l.add_argument("nen"); l.add_argument("giua"); l.add_argument("truoc"); l.add_argument("out")
    l.add_argument("--giay", type=float, default=10)
    l.add_argument("--huong", default="trai", choices=["trai", "phai", "len", "xuong"])
    l.add_argument("--nen-px", type=int, default=24)
    l.add_argument("--giua-px", type=int, default=70)
    l.add_argument("--truoc-px", type=int, default=150)
    l.add_argument("--khong-xanh", dest="xanh", action="store_false",
                   help="lớp giữa/trước đã là PNG trong suốt, không tách nền xanh")
    l.add_argument("--am")
    a = ap.parse_args()
    (tinh if a.kieu == "tinh" else lop)(a)
    print("xong:", a.out)


if __name__ == "__main__":
    main()
