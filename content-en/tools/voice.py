"""English voice-over per clip via Gemini TTS (key injected by the proxy), plus captions timed to the real audio.

Usage: python3 content-en/tools/voice.py content-en/<ep>/ep.py [voice]
Writes <ep>/vo/<slug>-vo-1..N.wav, <slug>-vo.wav (full 60 s track, each line starting 0.3 s into its clip)
and <slug>-vo.srt (captions timed to the spoken audio). Stops if a line runs longer than the clip allows.
"""
import importlib.util
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402

MODEL = os.environ.get("TTS_MODEL", "gemini-2.5-flash-preview-tts")
STYLE = ("Read this as a calm, warm documentary narrator speaking directly to the listener, unhurried but not slow, "
         "clear American English: ")


def tts(text, voice, path):
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "dummy"})
    for attempt in range(6):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=180))
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5:
                raise
            wait = 30 * (attempt + 1)
            print(f"  rate limited, waiting {wait} s")
            time.sleep(wait)
    import base64
    pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(pcm)
    return len(pcm) / 2 / 24000


def main(ep_path, voice="Charon"):
    spec = importlib.util.spec_from_file_location("ep", ep_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ep = mod.EP
    build.CAP_LINE = 42 if ep.get("aspect", "16:9") == "16:9" else 32
    out = os.path.join(os.path.dirname(os.path.abspath(ep_path)), "vo")
    os.makedirs(out, exist_ok=True)
    slug, clips = ep["slug"], ep["clips"]
    pov = ep.get("format") == "pov"
    lead, room = (0.4, 8.8) if pov else (0.3, build.CLIP_SEC - 0.5)   # pov: Muse speaking window 0.4-9.2 s
    durs, srt, n = [], [], 1
    import characters
    for i, c in enumerate(clips, 1):
        v = characters.TTS.get(c.get("speaker"), characters.TTS_DEFAULT) if pov else voice
        p = os.path.join(out, f"{ep.get('vo_from', slug)}-vo-{i}.wav")   # variants share the spoken lines
        # trim TTS leading/trailing silence so timing is the spoken line only
        key = p + ".txt"                      # cache: skip lines already spoken with the same text and voice
        if not (os.path.exists(p) and os.path.exists(key) and open(key).read() == v + "|" + c["vo"]):
            raw = p + ".raw.wav"
            tts(c["vo"], v, raw)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse", p], check=True)
            os.remove(raw)
            open(key, "w").write(v + "|" + c["vo"])
        with wave.open(p) as w:
            d = w.getnframes() / w.getframerate()
        if room < d <= room * 1.12:          # slightly long: speed up (pitch kept) instead of re-writing the line
            fast = p + ".fast.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af",
                            f"atempo={d / (room - 0.1):.4f}", fast], check=True)
            os.replace(fast, p)
            with wave.open(p) as w:
                print(f"clip {i}: {d:.2f} s -> sped up", end=" ")
                d = w.getnframes() / w.getframerate()
        durs.append(d)
        print(f"clip {i}: {d:.2f} s")
        cards = build.captions(c["vo"])
        t0 = (i - 1) * build.CLIP_SEC + lead
        total = sum(build.words(x) for x in cards)
        for card in cards:
            dd = d * build.words(card) / total
            srt.append(f"{n}\n{build.ts(t0)} --> {build.ts(t0 + dd)}\n{card}\n")
            n, t0 = n + 1, t0 + dd
    over = [i for i, d in enumerate(durs, 1) if d > room]
    if over:
        print("too long for a 10 s clip:", over)
        sys.exit(1)
    open(os.path.join(out, f"{slug}-vo.srt"), "w").write("\n".join(srt))
    # full track: each line placed 0.3 s into its 10 s slot
    inputs, filt = [], []
    for i in range(len(clips)):
        inputs += ["-i", os.path.join(out, f"{ep.get('vo_from', slug)}-vo-{i + 1}.wav")]
        ms = int((i * build.CLIP_SEC + lead) * 1000)
        filt.append(f"[{i}:a]adelay={ms}|{ms}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(clips)))
    filt.append(f"{mix}amix=inputs={len(clips)}:normalize=0,apad,atrim=0:{len(clips) * build.CLIP_SEC}[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt),
                    "-map", "[out]", "-ar", "48000", os.path.join(out, f"{slug}-vo.wav")], check=True)
    print("ok ->", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
