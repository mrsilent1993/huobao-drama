#!/usr/bin/env python3
"""Cắt khung hình cuối của clip Muse để làm ảnh khung đầu cho clip nối liền sau nó.

Dùng: python3 khung_cuoi.py a-1.mp4 a-2.mp4 ...  → a-1-cuoi.png, a-2-cuoi.png (cùng thư mục với clip)
Cần ffmpeg (dùng FFMPEG_BIN nếu có, không thì ffmpeg trong PATH).
"""
import os
import subprocess
import sys

FF = os.environ.get("FFMPEG_BIN", "ffmpeg")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for f in sys.argv[1:]:
        out = os.path.splitext(f)[0] + "-cuoi.png"
        # lấy khung gần cuối nhất (0,1 giây trước khi hết) cho chắc có hình, giữ nguyên độ phân giải
        r = subprocess.run([FF, "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", f, "-frames:v", "1", "-q:v", "1", out])
        print(("Đã cắt: " + out) if r.returncode == 0 and os.path.exists(out) else ("Lỗi với " + f))


if __name__ == "__main__":
    main()
