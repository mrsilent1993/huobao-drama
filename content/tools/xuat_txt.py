#!/usr/bin/env python3
"""Xuất prompt từng clip và prompt ảnh từng cảnh của một file kịch bản .md ra các file .txt (kèm zip).
Dùng: python3 xuat_txt.py <file.md> <tên-bộ>   → content/xuat/txt/<tên-bộ>/ và <tên-bộ>-prompt-txt.zip
"""
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(md, name):
    s = open(md, encoding="utf-8").read()
    out = os.path.join(ROOT, "xuat", "txt", name)
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        os.remove(os.path.join(out, f))
    canh = []
    for m in re.finditer(r"## Clip (\d+) · cảnh (\w+)", s):
        n = int(m.group(1))
        j = s.index("**Video (Muse)**", m.end())
        k = s.index("```", j) + 3
        e = s.index("```", k)
        open(f"{out}/clip-{n:02d}.txt", "w", encoding="utf-8").write(s[k:e].strip() + "\n")
        canh.append(f"{n} {m.group(2)}")
    sec = s[s.index("## Ảnh khung đầu từng cảnh"):s.index("## Clip 1 ")]
    for m in re.finditer(r"\*\*Cảnh (\w+) · ([^*]+)\*\* \(clip ([^)]*)\)[^\n]*\n```\n(.*?)\n```", sec, re.S):
        open(f"{out}/anh-canh-{m.group(1)}.txt", "w", encoding="utf-8").write(
            f"# Cảnh {m.group(1)} · {m.group(2).strip()} · dùng cho clip {m.group(3)}\n{m.group(4).strip()}\n")
    title = s.splitlines()[0].lstrip("# ").strip()
    open(f"{out}/00-doc-truoc.txt", "w", encoding="utf-8").write(
        f"{title} · {len(canh)} clip × 10 giây (Muse)\n\n"
        "1. Tạo ảnh khung đầu từng cảnh trước (anh-canh-*.txt), mỗi cảnh một lần, dùng chung cho các clip cùng cảnh.\n"
        "1b. Cảnh có Anh Tư: đính kèm anh_tu_ref.jpg KHI TẠO ẢNH KHUNG ĐẦU (để Anh Tư đúng mặt, đúng áo).\n"
        "2. Mỗi clip: dán nội dung clip-NN.txt vào Muse, CHỈ đính kèm ảnh khung đầu của cảnh đó. KHÔNG đính kèm anh_tu_ref khi tạo video "
        "(Muse sẽ chèn nguyên ảnh mẫu vào chỗ chuyển cảnh). Anh Tư đã có sẵn trong ảnh khung đầu nên vẫn giữ đúng mặt.\n"
        "3. Clip có cọc: đính kèm thêm ảnh cọc mẫu để cọc ra đúng độ to.\n"
        f"4. Đặt tên file Muse đúng như kịch bản ({name}-1.mp4 …), bỏ vào một thư mục Drive mới rồi gửi link để kiểm tra.\n\n"
        "Cảnh của từng clip: " + " · ".join(canh) + "\n")
    # Có cảnh Anh Tư thì bỏ sẵn ảnh mẫu vào gói để đính kèm khi tạo ảnh khung đầu (không đính kèm khi tạo video)
    if "Anh Tư" in s:
        import shutil
        shutil.copy(os.path.join(ROOT, "nhan-vat", "anh_tu_ref.jpg"), os.path.join(out, "anh_tu_ref.jpg"))
    z = os.path.join(ROOT, "xuat", "txt", f"{name}-prompt-txt.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(out)):
            zf.write(os.path.join(out, f), f"{name}/{f}")
    print(z, len(os.listdir(out)), "file")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
