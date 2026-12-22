"""30-second one-take shorts: one prompt, one English-only .md per episode.

Usage: python3 content-en/tools/short30.py build|finish content-en/shorts/<slug>/s30.py
finish uses clips/<slug>.mp4. Reuses the checks, voices and finishing of long45.py.
"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import long45 as L  # noqa: E402

TOTAL = 30


def load(path):
    spec = importlib.util.spec_from_file_location("s30", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.S30


def prompt(s):
    out = [f"Vertical 9:16 video, {TOTAL} seconds, {s['head']}",
           "Structure: ONE continuous shot for the full 30 seconds, no cuts, no fades. Same character, same clothes throughout.", ""]
    out += [f"{a}-{b}s: {t}" for a, b, t in s["beats"]]
    out += ["", f"Camera 0-20s: {s['camera'][0]}", f"Camera 20-30s: {s['camera'][1]}", f"Style: {s['style']}", L.s20.HARD, L.s20.POV_HANDS]
    txt = "\n".join(out + L.audio(s, 0, TOTAL) + ["The video ends exactly at 30 seconds, stable and clean."])
    # these narrators are civilians, not soldiers
    return txt.replace("the POV soldier's own inner voice", "the POV character's own inner voice").replace(
        "a centurion shouting", "a man shouting")


def check(s):
    bad, pos = [], 0
    for a, b, t in s["beats"]:
        if a != pos:
            bad.append(f"beat {a}-{b}: expected start {pos}")
        pos = b
        bad += [f"beat {a}-{b}: banned word {w!r}" for w in L.s20.BANNED if w in t.lower()]
    if pos != TOTAL:
        bad.append(f"beats end at {pos}")
    en, la = [x for x in s["lines"] if len(x) == 3], [x for x in s["lines"] if len(x) == 4]
    if not 4 <= len(en) <= 6 or len(la) != 1:
        bad.append(f"voice: {len(en)} English, {len(la)} Latin; want 4-6 and 1")
    end = 0
    for x in s["lines"]:
        n = len(x[2].split())
        if n > (8 if len(x) == 3 else 3) or x[0] < end or x[1] > TOTAL or x[1] - x[0] < n / L.s20.WPS:
            bad.append(f"voice: length, overlap or timing: {x}")
        end = x[1]
    if len(s["hook"].replace("\\N", " ").split()) > 8:
        bad.append("hook over 8 words")
    bad += [f"line over 30 chars: {ln!r}" for k in ("hook", "end_text") for ln in s[k].split("\\N") if len(ln) > 30]
    p = s["post"]
    if len(p) > 280 or "#" in p or not p.endswith("\n\nAI-generated") or not p.split("\n\n")[-2].endswith("?"):
        bad.append(f"post: {len(p)} chars; <=280, no hashtag, question, label")
    if any(not x.startswith(("**A**", "**B**", "**C**")) for x in s["sources"]):
        bad.append("source not graded")
    if any(ord(c) > 0x2FF for c in prompt(s)):
        bad.append("non-English characters in the prompt")
    return bad


def build(path):
    s = load(path)
    bad = check(s)
    print(f"{s['slug']} bad {len(bad)}")
    for b in bad:
        print("  -", b)
    out, slug, br = os.path.dirname(os.path.abspath(path)), s["slug"], chr(92) + "N"
    md = [f"# {slug}", "", "## PROMPT (one 30-second clip)", "", f"Save as: `{slug}.mp4`", "", "```", prompt(s), "```", "",
          "## ON-SCREEN TEXT (added in editing, not in the video model)", "", f"- Hook: {s['hook'].replace(br, ' / ')}",
          f"- End: {s['end_text'].replace(br, ' / ')}", "- Label: AI-generated", "", "## X POST", "", "```", s["post"], "```", ""]
    open(os.path.join(out, f"{slug}.md"), "w").write("\n".join(md))
    vi = [f"# Nguồn: {s['title_vi']}", "", *[f"- {x}" for x in s["sources"]], ""]
    open(os.path.join(out, "NGUON.md"), "w").write("\n".join(vi))


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build(sys.argv[2])
    else:
        L.load = load
        L.finish_long(sys.argv[2])
