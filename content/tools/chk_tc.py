import sys, re
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nhu-nguyet-1077"))
import _tap_chinh as T
bad = 0
for k, e in T.EPS.items():
    n = len(e["clips"]); words = []
    for i, c in enumerate(e["clips"], 1):
        s = T.subtitle(c); lines = s.split(" / ")
        a, b = c["line"]; w = len(re.findall(r"\w+", c["text"])); r = w / (b - a)
        prob = [l for l in lines if len(l) > 25]
        if prob or len(lines) > 6 or not (1.9 <= r <= 3.0):
            bad += 1; print(k, i, c["who"], round(r, 2), len(lines), prob)
        words.append(w)
    print(k, n, "clip, chữ", min(words), "-", max(words))
for k in ["hook", "end"]:
    for kk, e in T.EPS.items():
        for l in e[k].split(" / "):
            if len(l) > 25: print("DAI", kk, k, l)
print("bad", bad)
# tập nhỏ
import _nguon as NG
import _ngoai_truyen as NT
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mong-co-1258"))
import _mong_co as MC
for k, e in list(NG.EPS.items()) + list(NT.EPS.items()) + [("mc-" + k, v) for k, v in MC.EPS.items()]:
    if not k.startswith(("n", "mc-")): continue
    for i, c in enumerate(e["clips"], 1):
        a, b, t = c["line"]; lines = t.split(" / "); w = len(re.findall(r"\w+", t)); r = w / (b - a)
        prob = [l for l in lines if len(l) > 25]
        if prob or len(lines) > 6 or not (1.9 <= r <= 3.0):
            bad += 1; print("NHO", k, i, c["who"], round(r, 2), len(lines), prob)
    for f in ("hook", "end"):
        for l in e[f].split(" / "):
            if len(l) > 25: print("DAI", k, f, l)
print("bad (gồm tập nhỏ)", bad, "| tập nhỏ:", [k for k in list(NG.EPS) + list(NT.EPS) if k.startswith("n")])
