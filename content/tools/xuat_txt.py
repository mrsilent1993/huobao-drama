#!/usr/bin/env python3
"""Xuất prompt trong file .md thành .txt mỗi dòng một video, không cần ảnh tham chiếu.

    python3 tools/xuat_txt.py lam-son/ls-c13-ruong-lay-tot-dong.md [...]   # ra lam-son/txt/Tap-14-....txt
"""
import os, re, sys

TU = "lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot"
CAI = "stocky Vietnamese man around 45, weathered face, short greying beard, small topknot under a dark indigo headband, indigo cotton tunic, barefoot"
LS = "Vietnamese peasant fighters with topknots, brown or indigo headbands, short brown or indigo jackets, bare feet, no metal helmets"


def chu(p):
    p = p.replace(", starting exactly on image_1", "")
    # mỗi dòng là một video riêng, không được nhắc "cùng chỗ" với video khác
    for a, b in (("The same mountain pass, early morning after the battle", "A narrow forested mountain pass in north-central Vietnam, early morning after a battle"),
                 ("The same citadel gate, late morning", "The big dark timber gate of a hill citadel in north-central Vietnam, late morning"),
                 ("In front of the broken gate of the citadel, sunrise", "In front of the broken gate of a large earth-walled citadel in northern Vietnam, sunrise")):
        p = p.replace(a, b)
    p = re.sub(r"(ANH TƯ|Anh Tư) is the same man as image_\d: lean [^.]*?barefoot", lambda m: f"{m[1]} is a {TU}", p)
    p = re.sub(r"(ANH TƯ|Anh Tư) is the same man as image_\d", lambda m: f"{m[1]} is a {TU}", p)
    p = re.sub(r"(THE SQUAD LEADER|The squad leader) is the same man as image_\d: stocky[^.]*?barefoot", lambda m: f"{m[1]} is a {CAI}", p)
    p = re.sub(r"(THE SQUAD LEADER|The squad leader) is the same man as image_\d(, seen from behind[^:.]*): stocky[^.]*", lambda m: f"{m[1]} is a {CAI}{m[2]}", p)
    p = re.sub(r"(THE SQUAD LEADER|The squad leader) is the same man as image_\d", lambda m: f"{m[1]} is a {CAI}", p)
    p = p.replace("one Ming soldier like image_4", "one Ming soldier in a wet red quilted coat")
    p = re.sub(r"(ONE (?:war )?elephant(?: only)?),? like image_\d", r"\1, a grey Asian elephant with a rope harness and one mahout", p)
    p = re.sub(r"dressed like image_\d", f"{LS}", p) if "Vietnamese peasant fighters" not in p else re.sub(r",? (?:who are )?dressed like image_\d", "", p)
    p = re.sub(r",? like image_\d", "", p)
    return re.sub(r"\s+", " ", p).strip()


def ten(md):
    m = re.search(r"tập (\d+): (.*?) \(", md)
    return m and (int(m[1]), m[2])


def ascii_(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return re.sub(r"[^A-Za-z0-9]+", "-", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip("-")


for f in sys.argv[1:]:
    md = open(f).read(); n, t = ten(md)
    P = re.findall(r"^## Clip \d+.*?\n```\n(.*?)\n```", md, re.S | re.M)
    L = [f"Cảnh {i}: {chu(p)}" for i, p in enumerate(P, 1)]
    con = [i for i, x in enumerate(L, 1) if "image_" in x]
    if con: sys.exit(f"{f}: cảnh {con} còn nhắc ảnh tham chiếu: " + str(re.findall(r".{40}image_\d.{10}", " ".join(L))))
    d = os.path.join(os.path.dirname(f) or ".", "txt"); os.makedirs(d, exist_ok=True)
    o = os.path.join(d, f"Tap-{n:02d}-{ascii_(t)}.txt")
    open(o, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(o, len(L), "dòng ·", [len(x) for x in L], "ký tự")
