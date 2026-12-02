#!/usr/bin/env python3
"""Trailer ngắn "Như Nguyệt 1077" (khoảng 40 giây, 02/12): 4 clip lấy nguyên từ trailer bản 8 (`_trailer.py`):
C (ba đường) → D (đường thứ tư?) → E (bàn tay Lý Thường Kiệt, hạm đội ra khơi) → O (đại quân dừng trước hàng cọc tre).
Chạy: python3 _trailer_ngan.py → nn1077-trailer-ngan.md + .plan.txt + Word + zip prompt txt
"""
import _trailer as T

CHON = {"C": dict(label="Biện Kinh · năm 1075 · dựng lại"), "D": {}, "E": {},
        "O": dict(chuyen="fadeblack:0.5")}

if __name__ == "__main__":
    clips = [dict(c, **CHON[c["k"]]) for c in T.CLIPS if c["k"] in CHON]
    T.main(clips, "nn1077-trailer-ngan", ngan=True)
