#!/usr/bin/env python3
"""Đọc lời dẫn, lời thoại thành file mp3 riêng (Gemini TTS), để lồng vào clip Muse không có tiếng nói.

    python3 tools/giong_doc.py lam-son/*.loi.txt                 # tạo các câu chưa có file
    python3 tools/giong_doc.py lam-son/<tập>.loi.txt --lai 2,4   # đọc lại câu của clip 2 và 4
    python3 tools/giong_doc.py lam-son/*.loi.txt --kiem          # nghe lại, so từng chữ với lời gốc

Mỗi dòng .loi.txt:  <số clip> | <giọng> | <giây bắt đầu> | <file mp3> | <câu>
Giọng: dan (dẫn chuyện), tu (Anh Tư), cai (cai đội), leloi, chich, trien.
Mọi câu cùng một giọng được đọc trong một lượt rồi cắt ra: giọng giống nhau giữa các tập và đỡ tốn hạn mức
(gói miễn phí khoảng 10 lượt mỗi ngày cho mỗi mô hình; đổi mô hình bằng biến TTS_MODEL).
Khóa API lấy từ biến môi trường GEMINI_API_KEY, không truyền qua dòng lệnh.
"""
import base64, concurrent.futures, difflib, itertools, json, os, re, subprocess, sys, tempfile, time, unicodedata, urllib.error, urllib.request

API = "https://generativelanguage.googleapis.com/v1beta/models/"
TTS = os.environ.get("TTS_MODEL", "gemini-3.1-flash-tts-preview")
NGHE = os.environ.get("NGHE_MODEL", "gemini-flash-lite-latest")
# Lời chỉ đạo phải ngắn, bằng tiếng Anh, kết bằng dấu hai chấm; viết dài thì máy đọc luôn cả lời chỉ đạo.
GIONG = {
    "dan": ("Charon", "Say in a deep, calm, serious Northern Vietnamese male documentary narrator voice, clear diction, normal pace"),
    "tu": ("Achird", "Say in a calm, deadpan, clear Northern Vietnamese male voice, normal pace"),
    "cai": ("Fenrir", "Say firmly in a loud, clear, mature Northern Vietnamese male voice, every syllable distinct, normal pace"),
    "leloi": ("Orus", "Say in a deep, steady, commanding Northern Vietnamese male voice, clear diction, normal pace"),
    "chich": ("Rasalgethi", "Say in a firm, thoughtful Northern Vietnamese male voice, clear diction, normal pace"),
    "trien": ("Alnilam", "Say in a low, controlled, determined Northern Vietnamese male voice, clear diction, normal pace"),
}


def goi(model, body):
    req = urllib.request.Request(API + model + ":generateContent", json.dumps(body).encode(),
                                 {"Content-Type": "application/json",
                                  "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "placeholder")})
    for lan in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            loi = e.read().decode(errors="replace")[:400]
            if e.code not in (429, 500, 503) or lan == 3:
                sys.exit(f"Gemini báo lỗi {e.code}: {loi}")
            time.sleep(8 * (lan + 1))


MOI_LUOT = int(os.environ.get("MOI_LUOT", 7))      # số câu tối đa đọc trong một lượt
NHIP = 2.3        # chữ/giây tối thiểu; chậm hơn thì tăng tốc nhẹ (không quá 1,25 lần, giữ nguyên cao độ)


def doc(giong, cac, model=None, ten=None, ta=None):
    """cac: [(câu, file ra)]. Đọc một lượt, cắt theo các quãng lặng dài nhất giữa câu."""
    ten, ta = ten or GIONG[giong][0], ta or GIONG[giong][1]
    chi = ta + (", with a long silent pause between paragraphs" if len(cac) > 1 else "")
    noi = "\n\n[long pause] [long pause]\n\n".join(c for c, _ in cac)
    j = goi(model or TTS, {"contents": [{"parts": [{"text": f"{chi}: {noi}"}]}],
                  "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                      "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": ten}}}}})
    try:
        p = j["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):       # thỉnh thoảng máy trả về rỗng: chạy lại lệnh là đọc tiếp câu còn thiếu
        print(f"⚠️ giọng {giong}: máy trả về rỗng ({j.get('candidates', [{}])[0].get('finishReason', '?')}), chạy lại lệnh")
        return
    raw = base64.b64decode(p["data"])
    rate = re.search(r"rate=(\d+)", p["mimeType"])
    vao = [] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", rate.group(1) if rate else "24000", "-ac", "1"]
    tmp = os.path.join(tempfile.mkdtemp(), "goc.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *vao, "-i", "pipe:0", tmp], input=raw, check=True)
    tong, moc = dai(tmp), [0.0]
    if len(cac) > 1:
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "silencedetect=n=-42dB:d=0.3", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        dau = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
        het = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
        lang = sorted(((b - a, (a + b) / 2) for a, b in zip(dau, het) if a > 0.5 and b < tong - 0.5), reverse=True)
        lang = sorted(lang[:3 * len(cac)], key=lambda x: x[1])
        n = [len(c.split()) for c, _ in cac]

        def lech(chon):      # đoạn nào cũng gần đúng tỉ lệ số chữ, và chỗ cắt là quãng lặng dài
            m = [0.0] + [x[1] for x in chon] + [tong]
            return (sum(abs((b - a) / tong - k / sum(n)) / (k / sum(n)) for a, b, k in zip(m, m[1:], n))
                    - 0.5 * sum(min(x[0], 2) for x in chon))
        cach = list(itertools.combinations(lang, len(cac) - 1))
        if cach:
            moc += [x[1] for x in min(cach, key=lech)]
    moc.append(tong)
    if len(moc) != len(cac) + 1:
        print(f"⚠️ giọng {giong}: không cắt được {len(cac)} câu, chạy lại hoặc giảm MOI_LUOT")
        return
    for (cau, ra), a, b in zip(cac, moc, moc[1:]):
        os.makedirs(os.path.dirname(ra), exist_ok=True)
        gon = tmp + ".gon.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", tmp, "-af",
                        "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,"
                        "silenceremove=stop_periods=-1:stop_duration=0.5:stop_threshold=-42dB:stop_silence=0.45", gon], check=True)
        toc = min(1.25, max(1.0, NHIP * dai(gon) / len(cau.split())))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", gon, "-af",
                        f"atempo={toc:.3f},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000", "-b:a", "160k", ra], check=True)


def dai(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True, check=True).stdout)


def chu(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.findall(r"\w+", s)


def nghe(f):
    j = goi(NGHE, {"contents": [{"parts": [
        {"text": "Chép lại đúng những gì nghe được bằng tiếng Việt có dấu. Chỉ trả về lời chép, số viết bằng chữ. Nghe sai dấu thì chép sai dấu, không tự sửa."},
        {"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f, "rb").read()).decode()}}]}]})
    return "".join(p.get("text", "") for p in j["candidates"][0].get("content", {}).get("parts", [])).strip()


def main():
    a = sys.argv[1:]
    lai = set()
    if "--lai" in a:
        k = a.index("--lai")
        lai = set(a[k + 1].split(","))
        del a[k:k + 2]
    kiem = "--kiem" in a
    viec = []
    for tep in [x for x in a if x != "--kiem"] or sys.exit(__doc__):
        for d in open(tep, encoding="utf-8"):
            if d.strip() and not d.startswith("#"):
                so, giong, bd, f, cau = [x.strip() for x in d.split("|", 4)]
                viec.append((so, giong, float(bd), os.path.join(os.path.dirname(os.path.abspath(tep)), f), cau))
    if not kiem:
        nhom = {}
        for so, giong, _, ra, cau in viec:
            if so in lai or not os.path.exists(ra):
                nhom.setdefault(giong, []).append((cau, ra))
        luot = [(g, v[i:i + MOI_LUOT]) for g, v in nhom.items() for i in range(0, len(v), MOI_LUOT)]
        with concurrent.futures.ThreadPoolExecutor(3) as ex:
            list(ex.map(lambda x: doc(*x), luot))

    def xem(v):
        so, giong, bd, ra, cau = v
        if not os.path.exists(ra):
            return f"{os.path.basename(ra)} · {giong} · CHƯA CÓ"
        d = dai(ra)
        kq = f"{os.path.basename(ra)} · {giong} · {d:.1f}s, dứt ở giây {bd + d:.1f}" + (" ⚠️ quá 14.6s" if bd + d > 14.6 else "")
        if kiem:
            n = nghe(ra)
            kq += f" · khớp {100 * difflib.SequenceMatcher(None, chu(cau), chu(n)).ratio():.0f}%" + ("" if chu(cau) == chu(n) else f"\n   gốc : {cau}\n   nghe: {n}")
        return kq

    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for kq in ex.map(xem, viec):
            print(kq, flush=True)


if __name__ == "__main__":
    main()
