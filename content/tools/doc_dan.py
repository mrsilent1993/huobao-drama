"""Đọc lời dẫn tiếng Việt bằng giọng dẫn của kênh (VieNeu-TTS học giọng từ mẫu), chạy trên máy, không giới hạn lượt.

Cài một lần vào môi trường riêng:
    uv venv -p 3.12 env
    uv pip install -p env/bin/python vieneu

Chạy:
    env/bin/python doc_dan.py mau.wav loi.txt ra-1.wav:1 ra-2.wav:2 ra-3.wav:3   (số cuối: hạt giống)

Giọng dẫn chuẩn (tập 14): lam-son/giong/mau/Dan-chuyen.mp3
Đọc 3 bản, chép lời lại, chọn bản đúng từng chữ. Số viết bằng chữ ("một nghìn bốn trăm mười tám").
Chỉ dùng với giọng AI của kênh hoặc giọng của người đã đồng ý.
"""
import random
import sys


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    import numpy as np
    from vieneu import Vieneu

    loi = open(sys.argv[2], encoding="utf-8").read().strip()
    may = Vieneu()
    for viec in sys.argv[3:]:
        ra, hat = viec.rsplit(":", 1)
        random.seed(int(hat))
        np.random.seed(int(hat))
        may.save(may.infer(loi, ref_audio=sys.argv[1]), ra)
        print(ra, flush=True)


if __name__ == "__main__":
    main()
