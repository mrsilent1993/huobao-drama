#!/usr/bin/env python3
"""Tạo video hàng loạt cho một file tập (md) qua useapi.net Muse API.

Script này tự viết, chỉ dùng thư viện chuẩn Python, không chạy code nào của repo useapi.

Dùng:
    export USEAPI_TOKEN='user:...'      # token useapi, KHÔNG truyền qua tham số dòng lệnh
    python3 tools/useapi_muse.py nhu-nguyet-1077/nn1077-ngoai-truyen-ung-chau-nho.md --dry-run
    python3 tools/useapi_muse.py nhu-nguyet-1077/nn1077-ngoai-truyen-ung-chau-nho.md --clips 1
    python3 tools/useapi_muse.py <file.md> [--dir THU_MUC] [--clips 1,3] [--email TK@...] [--redo 2]

Script đọc từ md:
- các mục "## Clip N";
- tên file Muse `….mp4`;
- "Ảnh khung đầu" `….png`;
- "Đính kèm" `…ref.png`;
- khối prompt ``` đầu tiên của mục.

Ảnh khung đầu, ảnh mẫu và video tải về nằm trong --dir (mặc định là thư mục chứa file md).
Ảnh mẫu không có trong --dir thì script tìm thêm trong thư mục content/.

An toàn quota:
- Mỗi clip đã gửi được ghi jobid vào `.useapi-<tên tập>.json`. Chạy lại thì script chỉ hỏi tiếp job cũ, không tạo job mới nên không trừ quota hai lần.
- Job thất bại không tự gửi lại. Muốn làm lại clip N thì thêm `--redo N`.
- Chỉ chờ và gửi lại khi useapi báo job chưa được tạo (429 hết chỗ, 503 lỗi tạm).

Clip nối liền:
- Clip có ảnh khung đầu dạng `<clip trước>-cuoi.png` mà file chưa có sẽ đợi clip trước tải xong.
- Sau đó script tự cắt khung cuối bằng ffmpeg rồi mới gửi.
"""
import argparse
import json
import mimetypes
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.useapi.net/v1/muse"
FF = os.environ.get("FFMPEG_BIN", "ffmpeg")
CONTENT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEN_ANH = {"anh_tu_ref": "Anh Tư", "linh_tong_ref": "the Song crossbowman",
           "cai_doi_sheet": "the squad leader", "anh_tu_sheet": "Anh Tư",
           "linh_mong_co_sheet": "the young Mongol soldier", "ngua_mong_co_sheet": "the thin Mongol horse",
           "lam_son_quan_sheet": "the Lam Sơn army (Vietnamese soldiers)", "minh_quan_sheet": "the Ming army (enemy soldiers)",
           "voi_chien_sheet": "the Lam Sơn war elephants"}


class LoiDung(Exception):
    """Lỗi cần người xử lý (hết quota, tài khoản cần kiểm tra, token sai…): dừng hẳn, không thử lại."""


# ---------- đọc file tập ----------

def doc_tap(path):
    txt = open(path, encoding="utf-8").read()
    clips = []
    # câu dặn chung kiểu "Mọi clip (đều) đính kèm `anh_tu_ref.png`" ở đầu file
    chung = []
    for d in re.findall(r"Mọi clip (?:đều )?đính kèm([^\n]*)", txt):
        chung += re.findall(r"`([^`]+\.png)`", d)
    phan = re.split(r"^## ", txt, flags=re.M)
    for p in phan:
        m = re.match(r"Clip (\d+)\b", p)
        if not m:
            continue
        so = int(m.group(1))
        mp4 = re.search(r"File Muse:\**\s*`([^`]+\.mp4)`", p)
        khoi = re.search(r"```\n(.*?)\n```", p, flags=re.S)
        if not mp4 or not khoi:
            continue
        dau = re.search(r"Ảnh khung đầu[^\n`]*`([^`]+\.png)`", p)
        kem_dong = re.search(r"Đính kèm:?\**:?\s*([^\n]*)", p)
        kem = re.findall(r"`([^`]+\.png)`", kem_dong.group(1)) if kem_dong else []
        kem += [x for x in chung if x not in kem]
        clips.append({"so": so, "mp4": mp4.group(1), "dau": dau.group(1) if dau else None,
                      "kem": kem, "prompt": khoi.group(1).strip()})
    return clips


def tim_anh(ten, thu_muc):
    for d in (thu_muc, CONTENT):
        f = os.path.join(d, ten)
        if os.path.exists(f):
            return f
    for goc, _, files in os.walk(CONTENT):
        if ten in files:
            return os.path.join(goc, ten)
    return None


def dung_prompt(c):
    """Gọi tên từng ảnh trong prompt (useapi bắt buộc), ép khung 9:16."""
    dong, i = [], 1
    if c["dau"]:
        dong.append("image_1 is the exact first frame. Animate image_1, keeping exactly 9:16 vertical aspect ratio.")
        i = 2
    for k in c["kem"]:
        goc = os.path.splitext(k)[0]
        ten = TEN_ANH.get(goc, goc)
        if goc.endswith("-khung-giao"):
            # khung giao hai clip: bố cục cảnh cuối clip 1, không phải ảnh mặt người
            dong.append(f"image_{i} is the handoff frame: the last 2 seconds must match its camera position, framing, composition and light exactly; it is not a face reference.")
        elif "-canh" in goc or goc.endswith(("-dong", "-trong")):
            # ảnh bối cảnh (vd khung "trống" của cú cắt khớp hình): không coi là ảnh người
            dong.append(f"image_{i} is a reference image of the setting ({ten}): match its camera position, framing and look exactly where the prompt names image_{i}.")
        elif goc.startswith("anh_tu_") and goc != "anh_tu_ref":
            # ảnh mẫu nhân vật theo phong cách riêng của tập (mực, bóng, 3D, sa bàn, Đông Hồ)
            dong.append(f"image_{i} is the character reference sheet of Anh Tư in this film's art style: keep exactly that design, "
                        f"face, proportions, headband and costume in every shot, and keep the same art style; no face drift.")
        elif goc.endswith("_quan_sheet"):
            # ảnh mẫu trang phục cả một đạo quân (Lam Sơn, Minh): không phải mặt một người cụ thể
            dong.append(f"image_{i} is the costume reference sheet of {ten}: dress every soldier of that army exactly like the figures in image_{i} "
                        f"(clothes, headgear, hair, weapons, shields, colours); it shows no main character, so do not copy its faces onto Anh Tư or the squad leader.")
        elif goc.startswith("voi_") and goc.endswith("_sheet"):
            dong.append(f"image_{i} is the equipment reference sheet of {ten}: every war elephant has exactly that howdah, rope harness and mahout; no other decoration.")
        elif goc.startswith("ngua"):
            dong.append(f"image_{i} is the reference photo of {ten}: keep that horse's coat, build and bridle identical.")
        else:
            dong.append(f"image_{i} is the reference photo of {ten}: it must be the SAME person, with face shape, eyes, "
                        f"eyebrow spacing, nose-to-mouth proportions, jaw line, build and costume matching image_{i} "
                        f"exactly, with no face drift at any moment of the video.")
        i += 1
    if not c["dau"]:
        dong.append("Output in exactly 9:16 vertical aspect ratio.")
    return " ".join(dong) + "\n\n" + c["prompt"]


# ---------- gọi API ----------

def goi(method, duong, token, du_lieu=None, kieu=None, lay_byte=False):
    h = {"Authorization": "Bearer " + token}
    if du_lieu is not None and kieu:
        h["Content-Type"] = kieu
        h["Content-Length"] = str(len(du_lieu))
    req = urllib.request.Request(BASE + duong, data=du_lieu, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            b = r.read()
            return r.status, (b if lay_byte else (json.loads(b) if b else {})), r.headers
    except urllib.error.HTTPError as e:
        b = e.read()
        try:
            j = json.loads(b)
        except Exception:
            j = {"raw": b[:300].decode("utf-8", "replace")}
        return e.code, j, e.headers


def bao_loi(code, j):
    goi_y = {401: "token sai hoặc thiếu (kiểm tra USEAPI_TOKEN, phải có tiền tố user:)",
             402: "gói useapi chưa kích hoạt hoặc hết hạn",
             403: "Meta đã tắt video cho tài khoản này theo khu vực (videoRegionBlocked)",
             412: "hết quota tuần của tài khoản Muse, chờ resetsAt",
             596: "tài khoản Muse cần kiểm tra: vào muse.ai xử lý rồi thêm lại tài khoản"}
    return f"HTTP {code}: {goi_y.get(code, '')} | {json.dumps(j, ensure_ascii=False)[:400]}"


def tai_len(f, token, email, cache):
    if f in cache:
        return cache[f]
    data = open(f, "rb").read()
    kieu = mimetypes.guess_type(f)[0] or "image/png"
    q = "?email=" + urllib.parse.quote(email) if email else ""
    code, j, _ = goi("POST", "/assets" + q, token, data, kieu)
    if code != 200:
        raise LoiDung("Tải ảnh " + os.path.basename(f) + " lỗi. " + bao_loi(code, j))
    cache[f] = j["assetId"]
    return j["assetId"]


def tao_job(body, token):
    """Chỉ thử lại khi job chắc chắn CHƯA được tạo (429, 503)."""
    while True:
        code, j, h = goi("POST", "/jobs/video", token, json.dumps(body).encode(), "application/json")
        if code in (200, 201, 202):
            return j
        if code in (429, 503):
            cho = 60
            ra = (j.get("error") or {}).get("retryAt") if isinstance(j, dict) else None
            if h and h.get("Retry-After", "").isdigit():
                cho = int(h["Retry-After"])
            elif ra:
                try:
                    cho = max(30, int(time.mktime(time.strptime(ra[:19], "%Y-%m-%dT%H:%M:%S")) - time.mktime(time.gmtime())))
                except Exception:
                    pass
            print(f"   HTTP {code}: chưa tạo được job, chờ {cho} giây rồi gửi lại…")
            time.sleep(min(cho, 3600))
            continue
        raise LoiDung(bao_loi(code, j))


def cat_khung_cuoi(mp4):
    out = os.path.splitext(mp4)[0] + "-cuoi.png"
    subprocess.run([FF, "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", mp4, "-frames:v", "1", "-q:v", "1", out])
    return out if os.path.exists(out) else None


# ---------- chạy ----------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("md")
    ap.add_argument("--dir", help="thư mục ảnh vào và video ra (mặc định: thư mục của file md)")
    ap.add_argument("--clips", help="chỉ làm các clip này, vd 1,2")
    ap.add_argument("--email", help="ghim vào một tài khoản Muse (mặc định để useapi tự chọn)")
    ap.add_argument("--redo", default="", help="xóa jobid cũ của các clip này để gửi lại, vd 3")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in kế hoạch, không gọi API")
    a = ap.parse_args()

    thu_muc = os.path.abspath(a.dir or os.path.dirname(os.path.abspath(a.md)))
    clips = doc_tap(a.md)
    if a.clips:
        chon = {int(x) for x in a.clips.split(",")}
        clips = [c for c in clips if c["so"] in chon]
    if not clips:
        sys.exit("Không thấy mục '## Clip N' nào có File Muse và khối prompt.")

    tep_tt = os.path.join(thu_muc, ".useapi-" + os.path.splitext(os.path.basename(a.md))[0] + ".json")
    tt = json.load(open(tep_tt)) if os.path.exists(tep_tt) else {}
    for x in filter(None, a.redo.split(",")):
        tt.pop(x, None)

    def luu():
        json.dump(tt, open(tep_tt, "w"), ensure_ascii=False, indent=1)

    se_ra = {c["mp4"]: c for c in clips}
    print(f"{len(clips)} clip · thư mục: {thu_muc}")
    for c in clips:
        thieu = [k for k in c["kem"] if not tim_anh(k, thu_muc)]
        dau = c["dau"]
        dau_tt = "—" if not dau else (dau if tim_anh(dau, thu_muc) else dau + " (chờ cắt từ clip trước)" if dau.endswith("-cuoi.png") and dau[:-9] + ".mp4" in se_ra else dau + " ⚠️ THIẾU")
        print(f" Clip {c['so']}: {c['mp4']} | khung đầu: {dau_tt} | kèm: {c['kem'] or '—'}" + (f" ⚠️ thiếu {thieu}" if thieu else "") + (f" | đã có job {tt[str(c['so'])]['jobid']}" if str(c["so"]) in tt else ""))
    if a.dry_run:
        print("\n--- Prompt gửi đi (clip đầu) ---\n" + dung_prompt(clips[0])[:1200])
        return

    token = os.environ.get("USEAPI_TOKEN", "").strip()
    if not token.startswith("user:"):
        sys.exit("Chưa đặt biến môi trường USEAPI_TOKEN (dạng user:...). Không truyền token qua tham số.")

    cache, cho = {}, list(clips)
    try:
        while cho:
            tien = False
            for c in list(cho):
                k = str(c["so"])
                ra = os.path.join(thu_muc, c["mp4"])
                if os.path.exists(ra) and k not in tt:
                    print(f" Clip {k}: đã có {c['mp4']}, bỏ qua."); cho.remove(c); tien = True; continue
                if k not in tt:
                    anh = []
                    if c["dau"]:
                        f = tim_anh(c["dau"], thu_muc)
                        if not f:
                            goc = os.path.join(thu_muc, c["dau"][:-9] + ".mp4") if c["dau"].endswith("-cuoi.png") else None
                            if goc and os.path.exists(goc):
                                f = cat_khung_cuoi(goc)
                            if not f:
                                dang_lam = any(x["mp4"] == c["dau"][:-9] + ".mp4" for x in cho)
                                if not dang_lam:
                                    print(f" ❌ Clip {k}: thiếu ảnh khung đầu {c['dau']} (clip trước chưa có video). Bỏ qua.")
                                    cho.remove(c); tien = True
                                continue  # đợi clip trước
                        anh.append(f)
                    for x in c["kem"]:
                        f = tim_anh(x, thu_muc)
                        if not f:
                            raise LoiDung(f"Thiếu ảnh {x} cho clip {k}.")
                        anh.append(f)
                    body = {"prompt": dung_prompt(c), "async": True}
                    if a.email:
                        body["email"] = a.email
                    for i, f in enumerate(anh, 1):
                        body[f"image_{i}"] = tai_len(f, token, a.email, cache)
                    j = tao_job(body, token)
                    tt[k] = {"jobid": j["jobid"], "mp4": c["mp4"]}; luu()
                    print(f" Clip {k}: đã gửi, jobid {j['jobid']}"); tien = True
                code, j, _ = goi("GET", "/jobs/" + urllib.parse.quote(tt[k]["jobid"], safe=""), token)
                if code != 200:
                    if code in (429, 503):
                        continue
                    raise LoiDung(f"Hỏi job clip {k} lỗi. " + bao_loi(code, j))
                st = j.get("status")
                if st == "failed":
                    print(f" ❌ Clip {k} thất bại: {json.dumps(j.get('error'), ensure_ascii=False)}. Làm lại: --redo {k}")
                    cho.remove(c); tien = True; continue
                if st != "completed":
                    continue
                vid = [x for x in (j.get("result") or {}).get("assets", []) if x.get("type") == "video"]
                if not vid:
                    print(f" ❌ Clip {k}: job xong nhưng không có video. Lời agent: {(j.get('result') or {}).get('text', '')[:300]}")
                    cho.remove(c); tien = True; continue
                code, b, _ = goi("GET", "/assets/" + urllib.parse.quote(vid[0]["assetId"], safe=""), token, lay_byte=True)
                if code != 200:
                    raise LoiDung(f"Tải video clip {k} lỗi. " + bao_loi(code, b))
                open(ra, "wb").write(b)
                tt.pop(k); luu()
                print(f" ✅ Clip {k}: {c['mp4']} ({len(b) // 1024} KB)")
                cho.remove(c); tien = True
            if cho and not tien:
                time.sleep(10)
    except LoiDung as e:
        luu()
        sys.exit("DỪNG: " + str(e))
    print("Xong.")


if __name__ == "__main__":
    main()
